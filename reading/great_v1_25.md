# Giant maps, chapter by chapter, page 25 of 30

### 370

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
> 44. LAND_GENERATION: 10 other lands (part 17)
> 45. LAND_GENERATION: 10 other lands (part 18)
> 46. LAND_GENERATION: 10 other lands (part 19)
> 47. LAND_GENERATION: 10 other lands; asks for ENORMOUS_MOUNTAIN_E
> 48. LAND_GENERATION: 10 other lands (part 20)
> 49. LAND_GENERATION: 10 other lands (part 21)
> 50. LAND_GENERATION: 10 other lands (part 22)
> 51. LAND_GENERATION: 10 other lands (part 23)
> 52. LAND_GENERATION: 10 other lands; asks for ENORMOUS_MOUNTAIN_F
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
> The script has 291,118 characters so far and stands in <LAND_GENERATION>. Still open: `if ENORMOUS_MOUNTAIN_E`.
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
> 			land_position rnd(54,56) 17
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
> 			land_position rnd(54,56) 19
> 			land_id 500
> 		}
> ```
>
> Write chapter 48 of 78, and only that: LAND_GENERATION: 10 other lands (part 20)
> Close every block that you open.

**Vitruvius:** > *[Map of 6,528 characters, whole in the lesson itself.]*

---

### 371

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
> 15. OBJECTS_GENERATION: 29 objects (PH_GENERIC_OFF, VILLAGER_BLOCKER, PH_LAND_OFF); asks for PRELIMINARIES, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 7 more
> 16. OBJECTS_GENERATION: 29 objects (PH_GENERIC_OFF)
> 17. OBJECTS_GENERATION: 22 objects (PH_GENERIC_OFF, PH_LAND_OFF, PH_GENERIC_ON, ESCALATION_REVEALER); asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 8 more
> 18. OBJECTS_GENERATION: 2 names (TOWN_HERDABLE); 14 objects (PH_COMPOSITE_OFF, PH_GENERIC_OFF, PH_COMPOSITE_ON, WALL); asks for NOMAD_START, SCATTERED_VILLAGERS, ESCALATION_MODE, TINY_MAP and 15 more
> 19. OBJECTS_GENERATION: 17 objects (PH_COMPOSITE_ON, MONASTERY, PH_COMPOSITE_OFF, S_STRAGGLER, PH_GENERIC_OFF, SHRUB and 1 more); asks for CAPTURE_THE_RELIC, CENTRALISE_OBJECT, FAR_MONASTERY, NOMAD_START and 4 more
> 20. OBJECTS_GENERATION: 18 objects (PH_GENERIC_OFF, STONE, GOLD); asks for DEBUG_MODE, EMPIRE_WARS_MODE
> 21. OBJECTS_GENERATION: 1 name (LIMIT_GENERATION); 14 objects (PH_GENERIC_OFF, PH_GENERIC_ON, HERDABLE_A, LUREABLE_A); asks for DEATH_MATCH, INFINITE_RESOURCES, TOWN_HERDABLE, DEBUG_MODE and 14 more
> 22. OBJECTS_GENERATION: 12 objects
> 23. OBJECTS_GENERATION: 1 name
> 24. OBJECTS_GENERATION: 12 names
> 25. OBJECTS_GENERATION: 11 objects
> 26. OBJECTS_GENERATION: 6 objects
> 27. OBJECTS_GENERATION: 4 names
> 28. OBJECTS_GENERATION: 9 names
> 29. OBJECTS_GENERATION: 2 objects
> 30. OBJECTS_GENERATION: 1 object
>
> The script has 94,279 characters so far and stands in <OBJECTS_GENERATION>. Still open: `the else of TERRAIN_DEBUGGING`, then `if PRELIMINARIES`, then `if COLLAPSE`.
>
> Names that exist: ESCALATION_REVEALER = 1775, PH_LAND_OFF = 643, PH_GENERIC_OFF = 649, PH_GENERIC_ON = 600, CENTRALISE_OBJECT, NOMAD_START, EMPIRE_WARS_MODE, ESCALATION_MODE, TOWN_CENTER = 109, MIDDLE_TERRAIN = 45, SIGHT_INCREASE, VILLAGER_BLOCKER = 623, LAZY_FEMALE = 851, LAZY_MALE = 1285, LAZY_VILLAGER = 1285, REVEALER_REMOVABLE = 201, REVEALER_TEMPORARY = 127, REVEALER_PERMANENT = 0, PH_WATER_OFF = 630, PH_WATER_ON = 604, PH_HYBRID_OFF = 633, PH_HYBRID_ON = 603, PH_COMPOSITE_OFF = 645, PH_COMPOSITE_ON = 602, and 813 more.
>
> Actor areas that are taken: 6028 (PH_GENERIC_OFF), 6029 (PH_GENERIC_OFF), 6030 (PH_GENERIC_OFF), 6031 (PH_GENERIC_OFF), 6032 (PH_GENERIC_OFF), 6033 (PH_GENERIC_OFF), 6034 (PH_GENERIC_OFF), 6035 (PH_GENERIC_OFF), 6036 (PH_GENERIC_OFF), 6037 (PH_GENERIC_OFF), 6038 (PH_GENERIC_OFF), 6039 (PH_GENERIC_OFF), 6040 (PH_GENERIC_OFF), 6041 (PH_GENERIC_OFF), 6042 (PH_GENERIC_OFF), 6043 (PH_GENERIC_OFF), 6044 (PH_GENERIC_OFF), 6045 (PH_GENERIC_OFF), 6046 (PH_GENERIC_OFF), 6047 (PH_GENERIC_OFF).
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
> 					actor_area 6044
> 					actor_area_radius 44
> 				}
>
> 				create_object PH_GENERIC_OFF
> 				{
> 					set_place_for_every_player
> 					set_gaia_object_only
> 					min_distance_to_players 0
> 					max_distance_to_players 0
>
> 					actor_area 6045
> 					actor_area_radius 45
> 				}
>
> 				create_object PH_GENERIC_OFF
> 				{
> 					set_place_for_every_player
> 					set_gaia_object_only
> 					min_distance_to_players 0
> 					max_distance_to_players 0
>
> 					actor_area 6046
> 					actor_area_radius 46
> 				}
>
> 				create_object PH_GENERIC_OFF
> 				{
> 					set_place_for_every_player
> 					set_gaia_object_only
> 					min_distance_to_players 0
> 					max_distance_to_players 0
>
> 					actor_area 6047
> 					actor_area_radius 47
> 				}
> ```
>
> Write chapter 17 of 30, and only that: OBJECTS_GENERATION: 22 objects (PH_GENERIC_OFF, PH_LAND_OFF, PH_GENERIC_ON, ESCALATION_REVEALER); asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 8 more
> Close every block that you open.

**Vitruvius:** > *[Map of 5,402 characters, whole in the lesson itself.]*

---

### 372

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Elysium Nomad: water, med water and deep water, with goose, horse and transport ship.
>
> Write no script yet. Give the table of contents: 10 numbered lines, in the order of the file. Each names its section, a colon, and what the chapter holds. The names of the map come first, then the sections in the order of the game: PLAYER_SETUP, LAND_GENERATION, ELEVATION_GENERATION, CLIFF_GENERATION, TERRAIN_GENERATION, CONNECTION_GENERATION, OBJECTS_GENERATION. Every player must get a Town Center, villagers and a king for Regicide.

**Vitruvius:** 1. before the first section: 145 names (MAP_BASE_TERRAIN, PLAYER_LAND_TERRAIN, NEUTRAL_LAND_TERRAIN, HILL_TERRAIN and 73 more); asks for DESERT_MAP, SAVANNAH_MAP, TROPICAL_MAP
2. before the first section: 154 names (MAP_BASE_TERRAIN, PLAYER_LAND_TERRAIN, NEUTRAL_LAND_TERRAIN, HILL_TERRAIN and 64 more); asks for MEDITERRANEAN_MAP, FROZEN_MAP
3. before the first section: 155 names (PLAYER_LAND_LAYER_3, PLAYER_LAND_LAYER_4, PLAYER_LAND_LAYER_5, NEUTRAL_LAYER_1 and 64 more); asks for JUNGLE_MAP, AUTUMN_MAP
4. before the first section: 175 names (PLAYER_BOAR, PLAYER_SHEEP, PLAYER_DEER, NEUTRAL_BOAR and 72 more); asks for ASIAN_MAP
5. PLAYER_SETUP and LAND_GENERATION and ELEVATION_GENERATION: 17 names (TOO_MANY_PLAYERS); 1 change to the game with `effect_amount`; the lands of the players; 9 other lands; hills; asks for NOMAD_VERSION, 8_PLAYER_GAME, TINY_MAP, SMALL_MAP and 9 more
6. TERRAIN_GENERATION: 41 patches of ground (SWAMP_TERRAIN, SWAMP_LAYER_1, HILL_TERRAIN, HILL_MED_LAYER, HILL_TOP_LAYER, PLAYER_LAND_FOREST and 21 more); asks for DESERT_MAP, SAVANNAH_MAP, TROPICAL_MAP, FROZEN_MAP and 2 more
7. CONNECTION_GENERATION and OBJECTS_GENERATION: roads; 16 objects (SWAMP_FILLER_TREE, REED_TREE, VILLAGER, HORSE, KING, TRANSPORT_SHIP and 3 more); asks for FROZEN_MAP, DESERT_MAP, SAVANNAH_MAP, TROPICAL_MAP and 9 more
8. OBJECTS_GENERATION: 20 objects (COMMON_FORAGE, GOLD, STONE, DLC_PIG, PLAYER_BOAR, PLAYER_SHEEP and 8 more); asks for NOMAD_VERSION
9. OBJECTS_GENERATION: 26 objects (STONE, GOLD, HILL_SHEEP, HILL_DEER, HILL_PREDATOR, HILL_TREE and 17 more); asks for NOMAD_VERSION
10. OBJECTS_GENERATION: 18 objects (SWAMP_FORAGE, ONGRID_PLACEHOLDER_1, DLC_GOOSE, BOAR, SWAMP_PREDATOR, SWAMP_FOREST_UPGRADE and 9 more); asks for NOMAD_VERSION

---

### 373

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
> 27. LAND_GENERATION: 10 other lands; asks for ENORMOUS_MOUNTAIN_A
> 28. LAND_GENERATION: 10 other lands (part 4)
> 29. LAND_GENERATION: 10 other lands (part 5)
> 30. LAND_GENERATION: 10 other lands (part 6)
> 31. LAND_GENERATION: 10 other lands (part 7)
> 32. LAND_GENERATION: 10 other lands; asks for ENORMOUS_MOUNTAIN_B
> 33. LAND_GENERATION: 10 other lands (part 8)
> 34. LAND_GENERATION: 10 other lands (part 9)
> 35. LAND_GENERATION: 10 other lands (part 10)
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
> The script has 180,004 characters so far and stands in <LAND_GENERATION>. Still open: `if ENORMOUS_MOUNTAIN_A`.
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
> 			land_position rnd(48,49) 77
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
> 			land_position rnd(48,49) 79
> 			land_id 500
> 		}
> ```
>
> Write chapter 31 of 78, and only that: LAND_GENERATION: 10 other lands (part 7)
> Close every block that you open.

**Vitruvius:** > *[Map of 6,535 characters, whole in the lesson itself.]*

---

### 374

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
> 14. OBJECTS_GENERATION: 29 objects
> 15. OBJECTS_GENERATION: 26 objects
> 16. OBJECTS_GENERATION: 27 objects (STRANGETRADE, MAP_REVEALER, STRANGETORCH, PEKNASOCHA, SKELETON, GOODSIES and 3 more); asks for ACTIVATE_TRADE_MEDIUM
> 17. OBJECTS_GENERATION: 5 names (ACTIVATE_MIL_SMALL, ACTIVATE_MIL_MEDIUM); 28 objects (SKELETON, GOODSIES, BROKENCARTIE, SNOWPINETREE, GUARD_TOWER, STRANGETRADE and 7 more); asks for MAPSIZE_TINY, MAPSIZE_SMALL, MAPSIZE_MEDIUM
> 18. OBJECTS_GENERATION: 32 objects (STABLE, MAP_REVEALER, FLAG_A, SKELETON, PEKNASOCHA, BARRACKS and 4 more)
> 19. OBJECTS_GENERATION: 31 objects (MRLEGGO, STABLE, MAP_REVEALER, FLAG_A, SKELETON, PEKNASOCHA and 4 more)
> 20. OBJECTS_GENERATION: 30 objects (SNOWPINETREE, GUARD_TOWER, MRLEGGO, ARCHERY_RANGE, MAP_REVEALER, FLAG_A and 4 more); asks for ACTIVATE_MIL_SMALL
> 21. OBJECTS_GENERATION: 28 objects (PEKNASOCHA, ARCHERY_RANGE, SNOWPINETREE, GUARD_TOWER, MRLEGGO, STABLE and 4 more)
> 22. OBJECTS_GENERATION: 29 objects (STABLE, MAP_REVEALER, FLAG_A, SKELETON, PEKNASOCHA, ARCHERY_RANGE and 4 more); asks for ACTIVATE_MIL_MEDIUM
> 23. OBJECTS_GENERATION: 27 objects (SNOWPINETREE, GUARD_TOWER, MRLEGGO, ARCHERY_RANGE, MAP_REVEALER, FLAG_A and 15 more)
>
> The script has 120,658 characters so far and stands in <OBJECTS_GENERATION>. No `if` is open.
>
> Names that exist: ACTIVATE_MIL_SMALL, PEKNASOCHA = 1279, MRLEGGO = 25, ACTIVATE_MIL_MEDIUM, ECOCAMPTERRAIN = 6, ACTIVATE_TRADE_MEDIUM, ACTIVATE_TRADE_SMALL, STRANGETORCH = 1377, TEMPOBJECT = 278, BRCAMPS_ECOGRASS2, BLANKOBJECT = 647, SOMEBARRELS = 1330, NICEPAV_C = 626, NICEPAV_B = 625, NICEPAV_A = 624, GOODSIES = 1321, BROKENCARTIE = 858, NOVASOCHA = 1279, STRANGETRADE = 1647, GUARD_BATTLEELEPHANT = 1132, GUARD_KARAMBIT = 1123, GUARD_AMAZONARCHER = 850, GUARD_AMAZONWARRIOR = 825, MRJAYAVIRA = 1164, and 37 more.
>
> Actor areas that are taken: 420 (STABLE), 422 (MAP_REVEALER), 421 (FLAG_A), 423 (MAP_REVEALER), 430 (ARCHERY_RANGE), 432 (MAP_REVEALER), 431 (FLAG_A), 433 (MAP_REVEALER), 440 (STABLE), 442 (MAP_REVEALER), 441 (FLAG_A), 443 (MAP_REVEALER), 450 (STABLE), 452 (MAP_REVEALER), 451 (FLAG_A), 453 (MAP_REVEALER), 460 (BARRACKS), 462 (MAP_REVEALER), 461 (FLAG_A), 463 (MAP_REVEALER).
>
> The last lines:
> ```rms
>   actor_area 463
>   actor_area_radius 5
>   min_distance_group_placement 2
> }
>
> create_object SKELETON
> {
>   number_of_objects 1
>   number_of_groups 3
>   set_gaia_object_only
>   set_loose grouping
>   actor_area_to_place_in 462
>   temp_min_distance_group_placement 2
>   min_distance_group_placement 1
> }
>
> create_object PEKNASOCHA
> {
>   number_of_objects 2
>   number_of_groups 1
>   set_gaia_object_only
>   actor_area_to_place_in 463
>   terrain_to_place_on ROAD2
>   temp_min_distance_group_placement 4
> }
>
> create_object ARCHERY_RANGE
> {
>   number_of_objects 1
>   number_of_groups 1
>   set_gaia_object_only
>   actor_area_to_place_in 463
>   terrain_to_place_on ROAD2
> }
>
> create_object SNOWPINETREE
> {
>   number_of_objects 1
>   number_of_groups 3
>   set_gaia_object_only
>   set_loose grouping
>   actor_area_to_place_in 463
>   avoid_actor_area 460
>   temp_min_distance_group_placement 3
>   min_distance_group_placement 1
> }
> ```
>
> Write chapter 20 of 23, and only that: OBJECTS_GENERATION: 30 objects (SNOWPINETREE, GUARD_TOWER, MRLEGGO, ARCHERY_RANGE, MAP_REVEALER, FLAG_A and 4 more); asks for ACTIVATE_MIL_SMALL
> Close every block that you open.

**Vitruvius:** > *[Map of 6,476 characters, whole in the lesson itself.]*

---

### 375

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
> 8. LAND_GENERATION: 48 other lands
> 9. TERRAIN_GENERATION: 4 names
> 10. TERRAIN_GENERATION: 1 name
> 11. ELEVATION_GENERATION and OBJECTS_GENERATION: 18 names (ALARIC_THE_GOTH, STRANGETRADE, STRANGETORCH, NOVASOCHA and 11 more); hills; 26 objects (ATTILA_THE_HUN, ALARIC_THE_GOTH, KING, BLANKOBJECT, CASTLE, STRANGETRADE and 9 more); asks for MAPSIZE_MINI, MAPSIZE_TINY, MAPSIZE_SMALL, MAPSIZE_MEDIUM and 2 more
> 12. OBJECTS_GENERATION: 32 objects (OLIVE_TREE, GUARD_TOWER, STRANGETRADE, MAP_REVEALER, STRANGETORCH, ROMAN_RUINS and 4 more)
> 13. OBJECTS_GENERATION: 30 objects (CYPRESS_TREE, OLIVE_TREE, GUARD_TOWER, STRANGETRADE, MAP_REVEALER, STRANGETORCH and 4 more)
> 14. OBJECTS_GENERATION: 29 objects (SKELETON, GOODSIES, BROKENCARTIE, CYPRESS_TREE, OLIVE_TREE, GUARD_TOWER and 4 more); asks for ACTIVATE_TRADE_SMALL
> 15. OBJECTS_GENERATION: 21 objects (MAP_REVEALER, STRANGETORCH, ROMAN_RUINS, SKELETON, GOODSIES, BROKENCARTIE and 4 more)
> 16. OBJECTS_GENERATION: 27 objects (STRANGETRADE, MAP_REVEALER, STRANGETORCH, ROMAN_RUINS, SKELETON, GOODSIES and 4 more); asks for ACTIVATE_TRADE_MEDIUM
> 17. OBJECTS_GENERATION: 5 names (ACTIVATE_MIL_SMALL, ACTIVATE_MIL_MEDIUM); 28 objects (SKELETON, GOODSIES, BROKENCARTIE, CYPRESS_TREE, OLIVE_TREE, GUARD_TOWER and 7 more); asks for MAPSIZE_TINY, MAPSIZE_SMALL, MAPSIZE_MEDIUM
> 18. OBJECTS_GENERATION: 31 objects (MRLEGGO, STABLE, MAP_REVEALER, STRANGETORCH, ROMAN_RUINS, SKELETON and 6 more)
> 19. OBJECTS_GENERATION: 31 objects (PEKNASOCHA, BARRACKS, CYPRESS_TREE, OLIVE_TREE, GUARD_TOWER, MRLEGGO and 6 more)
> 20. OBJECTS_GENERATION: 23 objects
> 21. OBJECTS_GENERATION: 29 objects
> 22. OBJECTS_GENERATION: 19 objects
> 23. OBJECTS_GENERATION: 28 objects
> 24. OBJECTS_GENERATION: 8 names
> 25. OBJECTS_GENERATION: 38 objects
> 26. OBJECTS_GENERATION: 42 objects
>
> The script has 90,974 characters so far and stands in <OBJECTS_GENERATION>. Still open: `if ACTIVATE_TRADE_SMALL`.
>
> Names that exist: GOODSIES = 1321, BROKENCARTIE = 858, STRANGETORCH = 1377, STRANGETRADE = 1647, ACTIVATE_TRADE_MEDIUM, ACTIVATE_TRADE_SMALL, BLANKOBJECT = 647, PEKNASOCHA = 1279, SOMEBARRELS = 1330, NICEPAV_C = 626, NICEPAV_B = 625, NICEPAV_A = 624, NOVASOCHA = 1279, ALARIC_THE_GOTH = 223, BR_HIGHERELEVATION, FOR_SPACINGROAD4, BR_BIGGERMAP, BR_MEDIUMMAP, BR_SMALLMAP, BR_TINYMAP, TEREN_D = 25, TEREN_C = 6, TEREN_B = 25, TEREN_A = 6, and 16 more.
>
> Actor areas that are taken: 72 (MAP_REVEALER), 71 (STRANGETORCH), 73 (MAP_REVEALER), 80 (STRANGETRADE), 82 (MAP_REVEALER), 81 (STRANGETORCH), 83 (MAP_REVEALER), 90 (STRANGETRADE), 92 (MAP_REVEALER), 91 (STRANGETORCH), 93 (MAP_REVEALER), 100 (STRANGETRADE), 102 (MAP_REVEALER), 101 (STRANGETORCH), 103 (MAP_REVEALER), 110 (STRANGETRADE), 112 (MAP_REVEALER), 111 (STRANGETORCH), 113 (MAP_REVEALER), 120 (STRANGETRADE).
>
> The last lines:
> ```rms
> }
>
> create_object OLIVE_TREE
> {
>   number_of_objects 1
>   number_of_groups 3
>   set_gaia_object_only
>   set_loose grouping
>   actor_area_to_place_in 113
>   avoid_actor_area 110
>   temp_min_distance_group_placement 4
>   min_distance_group_placement 1
> }
>
> create_object GUARD_TOWER
> {
>   number_of_objects 1
>   number_of_groups 2
>   set_gaia_object_only
>   actor_area_to_place_in 113
>   avoid_actor_area 112
>   temp_min_distance_group_placement 4
>   building_architecture 1
> }
>
>
>
>
>
>
>
>
> create_object STRANGETRADE
> {
>   number_of_objects 1
>   number_of_groups 1
>   set_gaia_object_only
>   building_architecture 2
>   actor_area 120
>   actor_area_radius 2
>   terrain_to_place_on DIRT
>   avoid_actor_area 21
>   avoid_actor_area 31
>   avoid_actor_area 41
>   avoid_actor_area 51
>   avoid_actor_area 61
>   avoid_actor_area 71
>   avoid_actor_area 81
>   avoid_actor_area 91
>   avoid_actor_area 101
>   avoid_actor_area 111
> }
> ```
>
> Write chapter 15 of 26, and only that: OBJECTS_GENERATION: 21 objects (MAP_REVEALER, STRANGETORCH, ROMAN_RUINS, SKELETON, GOODSIES, BROKENCARTIE and 4 more)
> Close every block that you open.

**Vitruvius:** > *[Map of 4,561 characters, whole in the lesson itself.]*

---

### 376

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Loch Ness: water shallow, snow and shallows. It should also work as Empire Wars.
>
> The table of contents:
> 1. PLAYER_SETUP: 31 names (MAPSCALE_MODIFIER, STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, BEACH_TERRAIN and 26 more); asks for OVERWRITES, MAP_CONSTANTS, CONFINED_SETUP
> 2. LAND_GENERATION: 29 names (LOCH_TILES, LOCH_BASE, LOCH_CLUMPING, LOCH_ORIENTATION_A and 1 more); 47 other lands; asks for MAPSIZE_BELOW_SMALL, MAPSIZE_BELOW_MEDIUM, MAPSIZE_BELOW_NORMAL, MAPSIZE_BELOW_LARGE and 6 more
> 3. LAND_GENERATION: 46 names (SPAWN_TILES, UNEVEN_TEAMS, EVEN_TEAMS, SWITCH_A and 11 more); 4 other lands; asks for 2_PLAYER_GAME, 2_TEAM_GAME, 4_PLAYER_GAME, 6_PLAYER_GAME and 20 more
> 4. ELEVATION_GENERATION and CLIFF_GENERATION: 5 other lands; hills; asks for GENERATE_LAND_D, 4_PLAYER_GAME, LOCH_ORIENTATION_B, LOCH_ORIENTATION_A and 13 more
> 5. TERRAIN_GENERATION: 44 patches of ground (BASE_TERRAIN, LOCH_TERRAIN, PLACEHOLDER_TERRAIN_E, SHALLOWS, WATER_SHALLOW, PLACEHOLDER_TERRAIN_A and 1 more)
> 6. OBJECTS_GENERATION: 28 patches of ground (SHALLOWS, WATER_SHALLOW, WATER_MEDIUM, PLACEHOLDER_TERRAIN_A, LOCH_TERRAIN, SPAWN_TERRAIN and 10 more)
> 7. OBJECTS_GENERATION: 19 names (RESOURCE_SPACING_DEFAULT, RESOURCE_SPACING_FAR, RESOURCE_RESTRICTION, NESSIE and 15 more); 9 objects (NESSIE, PLACEHOLDER_GENERIC, GOLD, STONE); asks for TERRAIN_DEBUGGING, PRELIMINARIES, NOMAD_START, DEATH_MATCH and 2 more
> 8. OBJECTS_GENERATION: 5 names (FRESHWATER_COUNT, SALTWATER_COUNT, EXTRA_STUFF, EMPIRE_WARS_FORAGERS and 1 more); 14 objects (RELIC, ROCK_A, PLACEHOLDER_GENERIC); asks for DEATH_MATCH, MAPSIZE_MINI, MAPSIZE_TINY, MAPSIZE_SMALL and 15 more
>
> The script has 17,983 characters so far and stands in <LAND_GENERATION>. No `if` is open.
>
> Names that exist: SPAWN_TILES = 0, TWO_B, TWO_A, GENERATE_LAND_H, GENERATE_LAND_G, GENERATE_LAND_F, GENERATE_LAND_E, GENERATE_LAND_D, SWITCH_B, SWITCH_A, UNEVEN_TEAMS, LOCH_ORIENTATION_B, LOCH_ORIENTATION_A, BASE_TERRAIN = 0, SPAWN_TERRAIN = 6, GENERATE_LAND_C, GENERATE_LAND_B, GENERATE_LAND_A, EVEN_TEAMS, LOCH_CLUMPING = 15, LOCH_BASE = 24, LOCH_TILES = 2688, CONFINED_INCREASE = 1, WATER_POND, and 26 more.
>
> The last lines:
> ```rms
> 						land_position 30 50
> 					elseif LOCH_ORIENTATION_A
> 						land_position 50 30
> 					endif
> 				endif
> 			elseif 6_PLAYER_GAME
> 				if LOCH_ORIENTATION_B
> 					land_position 40 40
> 				elseif LOCH_ORIENTATION_A
> 					land_position 60 40
> 				endif
> 			elseif 7_PLAYER_GAME
> 				if TWO_A
> 					if LOCH_ORIENTATION_B
> 						land_position 50 30
> 					elseif LOCH_ORIENTATION_A
> 						land_position 70 50
> 					endif
> 				elseif TWO_B
> 					if LOCH_ORIENTATION_B
> 						land_position 50 70
> 					elseif LOCH_ORIENTATION_A
> 						land_position 30 50
> 					endif
> 				endif
> 			elseif 8_PLAYER_GAME
> 				if LOCH_ORIENTATION_B
> 					land_position 35 45
> 				elseif LOCH_ORIENTATION_A
> 					land_position 55 35
> 				endif
> 			endif
>
> 			if UNEVEN_TEAMS
> 				assign_to AT_TEAM -10 0 0
> 			else
> 				if SWITCH_A
> 					assign_to AT_TEAM 1 0 0
> 				elseif SWITCH_B
> 					assign_to AT_TEAM 2 0 0
> 				endif
> 			endif
> 		}
> 	endif
> ```
>
> Write chapter 4 of 8, and only that: ELEVATION_GENERATION and CLIFF_GENERATION: 5 other lands; hills; asks for GENERATE_LAND_D, 4_PLAYER_GAME, LOCH_ORIENTATION_B, LOCH_ORIENTATION_A and 13 more
> Close every block that you open.

**Vitruvius:** > *[Map of 5,323 characters, whole in the lesson itself.]*

---

### 377

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Arabia: snow, water shallow and snow light. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 100 names
> 2. before the first section: 52 names
> 3. before the first section: 211 names (STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, BEACH_TERRAIN, SPAWN_TERRAIN and 27 more); asks for OVERWRITES, MAP_CONSTANTS, AFROTROPICAL_TROPICAL, NEOTROPICAL_TROPICAL and 6 more
> 4. PLAYER_SETUP and LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION: 40 names (CONFINED_INCREASE, SPAWN_ELEVATION_TILES, SPAWN_ELEVATION_CLUMPS, BASE_ELEVATION_TILES and 5 more); 1 change to the game with `effect_amount`; the lands of the players; 1 other land; hills; asks for CONFINED_SETUP, DEBUG_MODE, RND_SPAWN_FOREST_NEAR, RND_SPAWN_FOREST_MEDIUM and 33 more
> 5. TERRAIN_GENERATION: 24 names (PLAYER_FOREST_CLUMPS, PLAYER_FOREST_BASE_COUNT, PLAYER_FOREST_TILES, PLAYER_FOREST_AVOIDANCE and 7 more); 49 patches of ground (FOREST_PLACEHOLDER, WATER_SHALLOW, STRAGGLER_FOREST, STRAGGLER_FOREST_VARIATION, BASE_FOREST, BASE_FOREST_VARIATION_A and 8 more); asks for RND_GLOBAL_FOREST_SIZE_SMALL, RND_GLOBAL_FOREST_SIZE_MEDIUM, RND_GLOBAL_FOREST_SIZE_LARGE, RND_GLOBAL_FOREST_AMOUNT_FEW and 25 more
> 6. OBJECTS_GENERATION: remarks and small settings
> 7. OBJECTS_GENERATION: 31 names (RESOURCE_SPACING_DEFAULT, RESOURCE_SPACING_FAR, RESOURCE_RESTRICTION, GOLD_ADDITIONAL_PLACEMENT_ID and 23 more); asks for TERRAIN_DEBUGGING, PRELIMINARIES, NOMAD_START, 2_PLAYER_GAME and 5 more
> 8. OBJECTS_GENERATION: 2 names (EMPIRE_WARS_FORAGERS, AESTHETICS); 4 objects (WILD_ANIMAL, AESTHETIC_FLAT, AESTHETIC_GROUPED, AESTHETIC_SCATTER); asks for EXTRA_STUFF, EMPIRE_WARS_MODE, ESCALATION_MODE, AESTHETICS and 8 more
> 9. OBJECTS_GENERATION: 3 objects (SOLID_OBJECT, SOLID_SURROUND)
>
> The script has 33,704 characters so far and stands in <OBJECTS_GENERATION>. No `if` is open.
>
> Names that exist: PLAYER_FOREST_POND_CLUMPS = 2, PLAYER_FOREST_POND_TILES = 16, PLAYER_FOREST_TEAM_DEDUCTION = 0.72, PLAYER_FOREST_SPAWN_AVOIDANCE = 0, PLAYER_FOREST_MAX_HEIGHT = 7, PLAYER_FOREST_MIN_HEIGHT = 0, PLAYER_FOREST_AVOIDANCE_EXTERNAL = 0, PLAYER_FOREST_AVOIDANCE = 9, PLAYER_FOREST_TILES = (PLAYER_FOREST_BASE_COUNT, PLAYER_FOREST_BASE_COUNT = 100, PLAYER_FOREST_CLUMPS = 5, MAX_CLIFF_NUMBER = 7, MIN_CLIFF_NUMBER = 5, CLIFF_ENABLE, BASE_ELEVATION_CLUMPS = 168, BASE_ELEVATION_TILES = 3072, SPAWN_ELEVATION_CLUMPS = 22, SPAWN_ELEVATION_TILES = 456, CONFINED_INCREASE = 1, WATER_POND, SEASON_SUMMER, SEASON_AUTUMN, SEASON_SPRING, SEASON_WINTER, and 102 more.
>
> The last lines:
> ```rms
> 	create_terrain BASE_FOREST_BLEND { base_terrain BASE_FOREST_VARIATION_B land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
> 	create_terrain BASE_FOREST_BLEND { base_terrain BASE_FOREST_VARIATION_B land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
> 	create_terrain BASE_FOREST_BLEND { base_terrain BASE_FOREST_VARIATION_B land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
> 	create_terrain BASE_FOREST_BLEND { base_terrain BASE_FOREST_VARIATION_B land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
>
> 	if NEARCTIC_TEMPERATE
> 		create_terrain SNOW_LIGHT
> 		{
> 			base_terrain BASE_TERRAIN
> 			land_percent 6
> 			number_of_clumps 24
> 			clumping_factor -10
> 			set_scale_by_groups
> 			terrain_mask 1
> 		}
> 	endif
>
> <OBJECTS_GENERATION>
> ```
>
> Write chapter 7 of 9, and only that: OBJECTS_GENERATION: 31 names (RESOURCE_SPACING_DEFAULT, RESOURCE_SPACING_FAR, RESOURCE_RESTRICTION, GOLD_ADDITIONAL_PLACEMENT_ID and 23 more); asks for TERRAIN_DEBUGGING, PRELIMINARIES, NOMAD_START, 2_PLAYER_GAME and 5 more
> Close every block that you open.

**Vitruvius:** ```rms
	if TERRAIN_DEBUGGING
	else
		#define PRELIMINARIES
		if PRELIMINARIES
			#const RESOURCE_SPACING_DEFAULT 12
			#const RESOURCE_SPACING_FAR 18
			#const RESOURCE_RESTRICTION 1

			#include_drs includes/object_setup.inc
			#include_drs includes/market_objects.inc
		endif

		#include_drs includes/town_centres.inc
		#include_drs includes/villagers.inc
		#include_drs includes/scouts.inc
		#include_drs includes/walls.inc
		
		#include_drs includes/defend_wonder.inc
		#include_drs includes/regicide.inc
		#include_drs includes/capture_relic.inc

		if NOMAD_START
		else
			#include_drs includes/stragglers.inc

			#define FORAGE_BUSH_PRIMARY
			#define GOLD_PRIMARY
			#define GOLD_SECONDARY
			#define GOLD_TERTIARY
			#define STONE_PRIMARY
			#define STONE_SECONDARY

			if 2_PLAYER_GAME
				#const GOLD_ADDITIONAL_PLACEMENT_ID 2010
			endif

			#define GOLD_ADDITIONAL

			if 2_PLAYER_GAME
				#const STONE_ADDITIONAL_PLACEMENT_ID 2010
			endif

			#define STONE_ADDITIONAL

			#include_drs includes/starting_resources.inc

			if DEATH_MATCH
			elseif INFINITE_RESOURCES
			else
				#define HERDABLE_STARTING_COUNT_FOUR

				#include_drs includes/herdable_starting.inc
				#include_drs includes/herdable.inc

				start_random
					percent_chance 50 #define GAME_HUNTABLE
					percent_chance 50 #define GAME_CHICKEN
				end_random

				if GAME_HUNTABLE
					start_random
						percent_chance 20
							#const HUNTABLE_COUNT 2
						percent_chance 45
							#const HUNTABLE_COUNT 3
						percent_chance 35
							#const HUNTABLE_COUNT 4
					end_random

					#const HUNTABLE_GROUPS 1
				endif

				if GAME_CHICKEN
					start_random
						percent_chance 20
							#const HUNTABLE_SMALL_COUNT 6
						percent_chance 45
							#const HUNTABLE_SMALL_COUNT 7
						percent_chance 35
							#const HUNTABLE_SMALL_COUNT 8
					end_random

					#const HUNTABLE_SMALL_GROUPS 1
				endif

				#const HUNTABLE_SMALL_DISTANCE 18
				#const HUNTABLE_DISTANCE rnd(20,28)

				#const HUNTABLE_ADDITIONAL_GROUPS 1
				#const HUNTABLE_ADDITIONAL_DISTANCE rnd(36,40)

				#include_drs includes/huntable.inc
				#include_drs includes/lureable.inc
				#include_drs includes/furbearers.inc
			endif
		endif

		if DEATH_MATCH
		else
			#include_drs includes/predators.inc
			#include_drs includes/riparian.inc
		endif

		#include_drs includes/neritic.inc
		#include_drs includes/oysters.inc
		#include_drs includes/aquatic_freshwater.inc
		#include_drs includes/aquatic_saltwater.inc

		if DEATH_MATCH
		else
			#include_drs includes/stragglers_neutral.inc
			#include_drs includes/stragglers_coastal.inc
			#include_drs includes/reeds.inc
		endif

		#define RELIC_TYPE_BALANCED

		#include_drs includes/relics.inc

		if SPACIOUS_SETUP
			#include_drs includes/remote_resources.inc
		endif

		#define EXTRA_STUFF
```

---

### 378

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Lowland: snow light, with wall and monastery. It should also work as Empire Wars.
>
> Write no script yet. Give the table of contents: 27 numbered lines, in the order of the file. Each names its section, a colon, and what the chapter holds. The names of the map come first, then the sections in the order of the game: PLAYER_SETUP, LAND_GENERATION, ELEVATION_GENERATION, CLIFF_GENERATION, TERRAIN_GENERATION, CONNECTION_GENERATION, OBJECTS_GENERATION. Every player must get a Town Center, villagers and a king for Regicide.

**Vitruvius:** 1. before the first section: 3 names (THEME_ALPINE, COLLAPSE, NOMAD_UNIT)
2. before the first section: 24 names (LUMBERJACK_TERRAIN, BEACH_TERRAIN, BASE_TERRAIN, SPAWN_TERRAIN and 20 more); asks for OVERWRITES, MAP_CONSTANTS
3. before the first section: 145 names (WATER_A, WATER_B, WATER_C, TERRAIN_SHALLOWS and 48 more); asks for THEME_CONSTANTS, THEME_CUSTOM, THEME_EUROPEAN, TWO_A and 13 more
4. before the first section: 152 names (TERRAIN_RESTRICT, TERRAIN_ROAD, S_STRAGGLER, O_STRAGGLER and 24 more); asks for SIX_A, SIX_B, SIX_C, SIX_D and 9 more
5. before the first section: 139 names (NOMAD_SCOUT, WILDLIFE, WATER_A, WATER_B and 24 more); asks for THREE_A, THREE_B, THREE_C, THEME_AFRICAN and 11 more
6. before the first section: 103 names (NERITIC_A, AQUATIC_A, AQUATIC_B, BIRD_A and 23 more); asks for TWO_A, TWO_B, THREE_A, THREE_B and 9 more
7. before the first section: 164 names (ORIGIN_PLACEHOLDER, PLACEHOLDER_TERRAIN, PLACEHOLDER_FOREST, REPLACE_A and 159 more); asks for CUSTOM_CONSTANTS, SECURE_FOREST, TERRAIN_CONSTANTS, WILD_ANIMALS
8. before the first section: 250 names (TREE_OAK, TREE_PALM, TREE_JUNGLE, TREE_BAMBOO and 246 more); asks for RESOURCE_OBJECTS, UNIT_CONSTANTS
9. before the first section: 301 names (BARRACKS, ARCHERY_RANGE, STABLE, SIEGE_WORKSHOP and 297 more); asks for BUILDING_CONSTANTS, DEFENSIVE_STRUCTURES, HOUSE_OBJECTS, DECAYING_OBJECT and 3 more
10. PLAYER_SETUP: 8 names (PRELIMINARIES, EMPIRE_WARS, FEUDAL_AGE_START, NOMAD_START and 2 more); 105 changes to the game with `effect_amount`; asks for PRELIMINARIES, LEGACY_CODE, EW_TESTING, NOMAD_MAP and 5 more
11. PLAYER_SETUP: 16 names (PH_GENERIC_ON, PH_GENERIC_OFF, PH_LAND_ON, PH_LAND_OFF and 12 more); 83 changes to the game with `effect_amount`
12. LAND_GENERATION and ELEVATION_GENERATION and TERRAIN_GENERATION and CONNECTION_GENERATION: the lands of the players; 1 other land; hills; 18 patches of ground (MIDDLE_SLOPE, BASE_TOP, FOREST_BASE, MIDDLE_TERRAIN, FOREST_MIDDLE, BASE_BLEND_A and 7 more); roads; asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 11 more
13. OBJECTS_GENERATION: remarks and small settings
14. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
15. OBJECTS_GENERATION: 24 objects (PH_GENERIC_OFF); asks for PRELIMINARIES, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 9 more
16. OBJECTS_GENERATION: 47 objects (PH_GENERIC_OFF, EW_REVEALER); asks for EW_DARK
17. OBJECTS_GENERATION: 19 objects (PH_GENERIC_ON, PH_GENERIC_OFF, WALL, CORNER_PIECE, MONASTERY); asks for CENTRALISE_OBJECT, NOMAD_START, EMPIRE_WARS, REGICIDE and 9 more
18. OBJECTS_GENERATION: 13 objects (S_STRAGGLER, PH_GENERIC_OFF, SHRUB, GOLD); asks for DEATH_MATCH, INFINITE_RESOURCES, EMPIRE_WARS, CLOSE_PROXIMITY and 1 more
19. OBJECTS_GENERATION: 18 objects (PH_GENERIC_OFF, STONE, GOLD); asks for CLOSE_PROXIMITY, DEBUG_MODE, EMPIRE_WARS
20. OBJECTS_GENERATION: 4 names (SYMBIOSIS_A, SYMBIOSIS_B, SYMBIOSIS_C, SYMBIOSIS_D); 22 objects (PH_GENERIC_OFF, PH_GENERIC_ON, HERDABLE_A, LUREABLE_A, UNGULATE_B, UNGULATE_A); asks for DEATH_MATCH, INFINITE_RESOURCES, EMPIRE_WARS, DEBUG_MODE and 12 more
21. OBJECTS_GENERATION: 7 objects (PREDATOR_A, O_STRAGGLER, RELIC, GOLD, STONE, SHRUB and 1 more); asks for DEATH_MATCH, NOMAD_START, EMPIRE_WARS, LEGACY_RELICS and 8 more
22. OBJECTS_GENERATION: 1 name (EXTRA_STUFF)
23. OBJECTS_GENERATION: 12 names (LM_A, LF_A, LM_B, LF_B and 8 more); 21 objects (LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF, VILLAGER, PH_COMPOSITE_OFF, HOUSE); asks for EXTRA_STUFF, EMPIRE_WARS, CENTRALISE_OBJECT, LM_A and 13 more
24. OBJECTS_GENERATION: 12 objects (FARM, PH_GENERIC_OFF, MILL, VILLAGER, PH_GENERIC_ON); asks for EMPIRE_WARS, ENABLE_FORAGERS, ENABLE_HUNTERS, ENABLE_FISHERMEN and 1 more
25. OBJECTS_GENERATION: 9 objects (PH_GENERIC_OFF, MINING_CAMP, VILLAGER, LUMBER_CAMP)
26. OBJECTS_GENERATION: 1 name (AESTHETICS); 8 objects (LUMBER_CAMP, VILLAGER, PH_GENERIC_OFF, HOUSE, BARRACKS, BLACKSMITH and 2 more); asks for AESTHETICS
27. OBJECTS_GENERATION: 3 objects (RELIC); asks for BALANCED_RELICS, LUDIKRIS_MAP, 2_PLAYER_GAME, 3_PLAYER_GAME and 11 more

---

### 379

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Manchuria: rice farm, black and water shallow, with fortified wall and wolf. It should also work as Empire Wars.
>
> The table of contents:
> 1. PLAYER_SETUP and ELEVATION_GENERATION and CLIFF_GENERATION: 86 names
> 2. TERRAIN_GENERATION: 59 names
> 3. TERRAIN_GENERATION: 65 patches of ground
> 4. TERRAIN_GENERATION: 64 patches of ground
> 5. TERRAIN_GENERATION: 64 patches of ground (CHINA_PLACEHOLDER, XIANGNING_PLACEHOLDER, MONGOLIA_PLACEHOLDER)
> 6. TERRAIN_GENERATION: 63 patches of ground (XIANGNING_PLACEHOLDER, MONGOLIA_PLACEHOLDER, CHINA_PLACEHOLDER, CORNER_TERRAIN)
> 7. TERRAIN_GENERATION: 59 patches of ground (PLACEHOLDER_TERRAIN_A, DESERT_MOUNTAIN_TERRAIN, CORNER_TERRAIN, CORNER_BLEND, SHALLOWS, WATER_SHALLOW and 4 more)
> 8. TERRAIN_GENERATION: 60 patches of ground (WALL_BLEND, CHINA_TERRAIN)
> 9. TERRAIN_GENERATION: 59 patches of ground (CHINA_TERRAIN, MONGOLIA_TERRAIN, KOREA_TERRAIN, SOUTHERN_TERRAIN, WATER_DEEP)
> 10. TERRAIN_GENERATION: 56 patches of ground (PLACEHOLDER_TERRAIN_A, WATER_MEDIUM, PLACEHOLDER_TERRAIN_B, WATER_SHALLOW, WATER_DEEP, CHINA_FOREST_EDGE and 2 more)
> 11. TERRAIN_GENERATION: 51 patches of ground (SNOW_STRONG, SNOW, SNOW_LIGHT, DESERT_MOUNTAIN_TERRAIN)
> 12. TERRAIN_GENERATION: 52 patches of ground (SNOW_STRONG, SNOW, SNOW_LIGHT, PLACEHOLDER_TERRAIN_A, MONGOLIA_TRANSITION, PLACEHOLDER_TERRAIN_B and 2 more)
> 13. TERRAIN_GENERATION: 53 patches of ground (PLACEHOLDER_TERRAIN_A, KOREA_TRANSITION, PLACEHOLDER_TERRAIN_B, CHINA_TERRAIN, KOREA_TERRAIN, SOUTHERN_TRANSITION)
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
> The script has 51,091 characters so far and stands in <TERRAIN_GENERATION>. No `if` is open.
>
> Names that exist: SOUTHERN_TERRAIN = 77, CHINA_TERRAIN = 100, KOREA_TERRAIN = 12, MONGOLIA_TERRAIN = 6, SOUTHERN_PLACEHOLDER = 41, KOREA_PLACEHOLDER = 42, CHINA_PLACEHOLDER = 0, MONGOLIA_PLACEHOLDER = 11, CONNECTION_D, CONNECTION_C, CONNECTION_B, CONNECTION_A, SHALLOW_CLUMPS_TEN, SHALLOW_CLUMPS_NINE, SHALLOW_CLUMPS_EIGHT, SHALLOW_CLUMPS_SEVEN, SHALLOW_CLUMPS_SIX, SHALLOW_CLUMPS_FIVE, SHALLOW_CLUMPS_FOUR, SHALLOW_CLUMPS_THREE, SHALLOW_CLUMPS_TWO, SHALLOW_CLUMPS_ONE, CONFINED_INCREASE = 1, TERRAIN_STAMPER = 1174, and 75 more.
>
> The last lines:
> ```rms
> 	create_terrain CHINA_TERRAIN { base_terrain CHINA_PLACEHOLDER land_percent 100 number_of_clumps 512 }
> 	create_terrain CHINA_TERRAIN { base_terrain CHINA_PLACEHOLDER land_percent 100 number_of_clumps 512 }
> 	create_terrain CHINA_TERRAIN { base_terrain CHINA_PLACEHOLDER land_percent 100 number_of_clumps 512 }
> 	create_terrain CHINA_TERRAIN { base_terrain CHINA_PLACEHOLDER land_percent 100 number_of_clumps 512 }
> 	create_terrain CHINA_TERRAIN { base_terrain CHINA_PLACEHOLDER land_percent 100 number_of_clumps 512 }
> 	create_terrain CHINA_TERRAIN { base_terrain CHINA_PLACEHOLDER land_percent 100 number_of_clumps 512 }
> 	create_terrain CHINA_TERRAIN { base_terrain CHINA_PLACEHOLDER land_percent 100 number_of_clumps 512 }
> 	create_terrain CHINA_TERRAIN { base_terrain CHINA_PLACEHOLDER land_percent 100 number_of_clumps 512 }
> ```
>
> Write chapter 9 of 34, and only that: TERRAIN_GENERATION: 59 patches of ground (CHINA_TERRAIN, MONGOLIA_TERRAIN, KOREA_TERRAIN, SOUTHERN_TERRAIN, WATER_DEEP)
> Close every block that you open.

**Vitruvius:** > *[Map of 6,481 characters, whole in the lesson itself.]*

---

### 380

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Trade Winds: water, road and med water, with palmtree, sea tower and fence.
>
> Write no script yet. Give the table of contents: 3 numbered lines, in the order of the file. Each names its section, a colon, and what the chapter holds. The names of the map come first, then the sections in the order of the game: PLAYER_SETUP, LAND_GENERATION, ELEVATION_GENERATION, CLIFF_GENERATION, TERRAIN_GENERATION, CONNECTION_GENERATION, OBJECTS_GENERATION. Every player must get a Town Center, villagers and a king for Regicide.

**Vitruvius:** 1. PLAYER_SETUP and LAND_GENERATION: 44 names (BEACH_SAND, WET_BEACH, ONGRID_PLACEHOLDER, SEA_WALL and 20 more); 30 changes to the game with `effect_amount`; the lands of the players; 4 other lands; asks for TINY_MAP, SMALL_MAP, 1_PLAYER_GAME, 2_PLAYER_GAME and 28 more
2. ELEVATION_GENERATION and TERRAIN_GENERATION and CONNECTION_GENERATION and OBJECTS_GENERATION: 18 patches of ground (DLC_MANGROVESHALLOW, DLC_JUNGLEGRASS, BEACH_SAND, DESERT, PALM_DESERT, DIRT2 and 6 more); roads; 20 objects (ONGRID_PLACEHOLDER, DOCK, SEA_TOWER, SEA_WALL, CITY_WALL, FORTRESS_CASTLE and 8 more); asks for REGICIDE
3. OBJECTS_GENERATION: 12 objects (RELIC, DLC_ORANGEBUSH, GOLD, STONE, DLC_PIG, DLC_GOOSE and 5 more); asks for 2_PLAYER_GAME, 3_PLAYER_GAME

---

### 381

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Shrubland, in the African manner, with wall and monastery. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 6 names
> 2. before the first section: 66 names
> 3. before the first section: 142 names
> 4. before the first section: 144 names
> 5. before the first section: 230 names
> 6. before the first section: 165 names
> 7. before the first section: 250 names
> 8. before the first section: 302 names
> 9. PLAYER_SETUP: 12 names
> 10. PLAYER_SETUP: 18 names
> 11. LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION: the lands of the players
> 12. TERRAIN_GENERATION: 28 patches of ground
> 13. TERRAIN_GENERATION: 38 patches of ground
> 14. OBJECTS_GENERATION: remarks and small settings
> 15. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
> 16. OBJECTS_GENERATION: 28 objects
> 17. OBJECTS_GENERATION: 38 objects (PH_GENERIC_OFF)
> 18. OBJECTS_GENERATION: 2 names (TOWN_HERDABLE); 28 objects (VILLAGER_BLOCKER, ROCK_B, SHRUB, PH_GENERIC_OFF, PH_GENERIC_ON, ESCALATION_REVEALER and 2 more); asks for EMPIRE_WARS_MODE, CENTRALISE_OBJECT, NOMAD_START, ESCALATION_MODE and 13 more
> 19. OBJECTS_GENERATION: 10 objects (PH_COMPOSITE_ON, PH_COMPOSITE_OFF, WALL, MONASTERY); asks for CENTRALISE_OBJECT, NOMAD_START, REGICIDE, CAPTURE_THE_RELIC and 4 more
> 20. OBJECTS_GENERATION: 14 objects (S_STRAGGLER, PH_GENERIC_OFF, SHRUB, GOLD); asks for NOMAD_START, DEATH_MATCH, INFINITE_RESOURCES, EMPIRE_WARS_MODE and 1 more
> 21. OBJECTS_GENERATION: 8 objects (PH_GENERIC_OFF, STONE); asks for DEBUG_MODE, EMPIRE_WARS_MODE
> 22. OBJECTS_GENERATION: 1 name (LIMIT_GENERATION); 14 objects (PH_GENERIC_OFF, PH_GENERIC_ON, HERDABLE_A, LUREABLE_A); asks for DEATH_MATCH, INFINITE_RESOURCES, TOWN_HERDABLE, DEBUG_MODE and 14 more
> 23. OBJECTS_GENERATION: 9 objects (PREDATOR_A, O_STRAGGLER, RELIC, GOLD, STONE, UNGULATE_B and 2 more); asks for DEATH_MATCH, NOMAD_START, EMPIRE_WARS_MODE, LEGACY_RELICS and 8 more
> 24. OBJECTS_GENERATION: 13 names (EXTRA_STUFF, LM_A, LF_A, LM_B and 9 more); 22 objects (PH_WATER_ON, TREE_REEDS, LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF, FARM); asks for EXTRA_STUFF, EMPIRE_WARS_MODE, CENTRALISE_OBJECT, LM_A and 11 more
> 25. OBJECTS_GENERATION: 14 objects (PH_GENERIC_OFF, MILL, VILLAGER, PH_GENERIC_ON, MINING_CAMP); asks for ENABLE_FORAGERS, ENABLE_HUNTERS, ENABLE_FISHERMEN, ENABLE_DOCK
> 26. OBJECTS_GENERATION: 6 objects
> 27. OBJECTS_GENERATION: 4 names
> 28. OBJECTS_GENERATION: 8 names
> 29. OBJECTS_GENERATION: 1 name
> 30. OBJECTS_GENERATION: 3 objects
>
> The script has 115,372 characters so far and stands in <OBJECTS_GENERATION>. Still open: `the else of TERRAIN_DEBUGGING`, then `the else of NOMAD_START`, then `the else of INFINITE_RESOURCES`.
>
> Names that exist: PH_GENERIC_OFF = 649, EMPIRE_WARS_MODE, FLAG_A = 600, TOWN_HERDABLE, VILLAGER_BLOCKER = 623, LAZY_FEMALE = 851, LAZY_MALE = 1285, LAZY_VILLAGER = 1285, ESCALATION_REVEALER = 1775, REVEALER_REMOVABLE = 201, REVEALER_TEMPORARY = 127, REVEALER_PERMANENT = 0, PH_WATER_OFF = 630, PH_WATER_ON = 604, PH_HYBRID_OFF = 633, PH_HYBRID_ON = 603, PH_COMPOSITE_OFF = 645, PH_COMPOSITE_ON = 602, PH_LAND_OFF = 643, PH_LAND_ON = 601, PH_GENERIC_ON = 600, CENTRALISE_OBJECT, FAR_MONASTERY, NOMAD_START, and 818 more.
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
> Write chapter 21 of 30, and only that: OBJECTS_GENERATION: 8 objects (PH_GENERIC_OFF, STONE); asks for DEBUG_MODE, EMPIRE_WARS_MODE
> Close every block that you open.

**Vitruvius:** > *[Map of 3,267 characters, whole in the lesson itself.]*

---

### 382

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Wi C El Dorado: leaves, dirt3 and forest, with oaktree, bamboo tree and snowpinetree.
>
> The table of contents:
> 1. LAND_GENERATION and ELEVATION_GENERATION and TERRAIN_GENERATION: 5 names (MEGARANDOM_MODE, EL_DORADO, ASIAN_MAP, ALPINE_MAP); the lands of the players; 2 other lands; hills; 29 patches of ground (DIRT3, SNOW, GRASS2, LEAVES, DIRT2, BAMBOO and 6 more); asks for EL_DORADO, ASIAN_MAP, ALPINE_MAP, TINY_MAP
> 2. OBJECTS_GENERATION: 37 names (SCOUTS, SPEARMAN_, VEZICKA, MALAVEZICKA and 27 more); 16 objects (TOWN_CENTER, SCOUT, SPEARMAN, WATCH_TOWER, OUTPOST, VILLAGER and 7 more); asks for MEGARANDOM_MODE, SCOUTS, SPEARMAN_, VEZICKA and 33 more
> 3. OBJECTS_GENERATION: 18 names (APPLESROTTEN, APPLESHUGE, APPLESBIG, APPLESCOOL and 12 more); 3 objects (FORAGE, GOLD); asks for DEATH_MATCH, APPLESHUGE, APPLESBIG, APPLESCOOL and 19 more
> 4. OBJECTS_GENERATION: 10 names (STONELIKESHIT, STONELIKECRAP, STONEALOT, STONEENOUGH and 5 more); 2 objects (STONE); asks for DEATH_MATCH, EL_DORADO, STONELIKESHIT, STONELIKECRAP and 12 more
> 5. OBJECTS_GENERATION: 5 names (STORMY_DOG, AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE and 1 more); 38 objects (RELIC, OAKTREE, GOLD, STONE, MAP_REVEALER, BAMBOO_TREE and 8 more); asks for EL_DORADO, ALPINE_MAP, ASIAN_MAP, AVIAN_SQUAD_ONE and 3 more
> 6. CONNECTION_GENERATION: roads
>
> The script has 17,937 characters so far and stands in <OBJECTS_GENERATION>. No `if` is open.
>
> Names that exist: EL_DORADO, PIGCOOL, PIGBAD, PIGNORMAL, JELENSUCKS, JELENBAD, JELENNORMAL, JELENCOOL, JELENNOTSOBIG, JELENULTRA, JELENROCKS, FOODTERRIBLE, FOODBAD, FOODNORMAL, FOODCOOL, FOODBIG, FOODHUGE, NONE_GG, STABLE_GG, ARCHERY_GG, BARRACKS_GG, HOUSE_GG, NORMALVILLS, MOREVILLS, and 11 more.
>
> The last lines:
> ```rms
> start_random
> 	percent_chance 35 #define PIGNORMAL
> 	percent_chance 65 #define PIGBAD
> end_random
> endif
> elseif JELENULTRA
> start_random
> 	percent_chance 35 #define PIGNORMAL
> 	percent_chance 65 #define PIGBAD
> end_random
> elseif EL_DORADO
> start_random
> 	percent_chance 35 #define PIGNORMAL
> 	percent_chance 65 #define PIGBAD
> end_random
> else
> start_random
> 	percent_chance 15 #define PIGCOOL
> 	percent_chance 50 #define PIGNORMAL
> 	percent_chance 35 #define PIGBAD
> end_random
> endif
> endif
>
> create_object BOAR
> {
> if PIGCOOL
>    number_of_objects 3
> number_of_groups 1
> 	elseif PIGNORMAL
>    number_of_objects 2
> number_of_groups 1
> 	elseif PIGBAD
>    number_of_objects 1
> number_of_groups 1
> endif
> set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   if EL_DORADO
>   min_distance_to_players 9
>   max_distance_to_players 12
>   else
>   min_distance_to_players 12
>   max_distance_to_players 22
> endif
> }
> ```
>
> Write chapter 3 of 6, and only that: OBJECTS_GENERATION: 18 names (APPLESROTTEN, APPLESHUGE, APPLESBIG, APPLESCOOL and 12 more); 3 objects (FORAGE, GOLD); asks for DEATH_MATCH, APPLESHUGE, APPLESBIG, APPLESCOOL and 19 more
> Close every block that you open.

**Vitruvius:** > *[Map of 6,270 characters, whole in the lesson itself.]*

> **They ask:** This chapter cannot be joined yet:
> - there is an `endif` too many
>
> Write the whole chapter again, mended.

**Vitruvius:** > *[Map of 6,264 characters, whole in the lesson itself.]*

---

### 383

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Random World: med water, water and leaves, with oaktree, transport ship and rock.
>
> The table of contents:
> 1. PLAYER_SETUP: 40 names
> 2. LAND_GENERATION: 72 other lands
> 3. LAND_GENERATION: 73 other lands
> 4. LAND_GENERATION: the lands of the players; 54 other lands; asks for TINY_MAP, GIGANTIC_MAP, HUGE_MAP, LARGE_MAP and 2 more
> 5. ELEVATION_GENERATION: 11 other lands; hills; asks for GIGANTIC_MAP, HUGE_MAP, LARGE_MAP, MEDIUM_MAP and 2 more
> 6. TERRAIN_GENERATION: 24 patches of ground (DEEP_WATER, DLC_BLACK, MAINLAND, MED_WATER, SHALLOW, DLC_MANGROVESHALLOW and 4 more); asks for GIGANTIC_MAP, HUGE_MAP, LARGE_MAP, MEDIUM_MAP and 2 more
> 7. TERRAIN_GENERATION: 24 patches of ground (SHALLOW, MAINLAND, LEAVES, DESERT, SNOW, ICE); asks for GIGANTIC_MAP, HUGE_MAP, LARGE_MAP, MEDIUM_MAP and 2 more
> 8. TERRAIN_GENERATION: asks for DRYLAND
> 9. OBJECTS_GENERATION: 35 patches of ground (GRASS, DLC_JUNGLEGRASS, GRASS2, DLC_JUNGLELEAVES, DLC_SAVANNAH, DIRT3 and 16 more); 24 objects (TRANSPORT_SHIP, TERRAIN_BLOCKER, ROCK, VILLAGER, KING, HORSE and 13 more); asks for GIGANTIC_MAP, HUGE_MAP, LARGE_MAP, MEDIUM_MAP and 5 more
>
> The script has 35,545 characters so far and stands in <TERRAIN_GENERATION>. No `if` is open.
>
> Names that exist: MAINLAND = 76, GIGANTIC_MAP, LARGE_HUNT = 48, SMALL_HUNT = 1239, BIG_FISH2 = 455, BIG_FISH = 455, BIRD = 1028, HERDABLE = 1060, TERRAIN_BLOCKER = 1613, SAVANNAHLAND, DRYLAND.
>
> The last lines:
> ```rms
> spacing_to_other_terrain_types 2
> }
> create_terrain LEAVES
> {
> base_terrain MAINLAND
> land_percent 100
> number_of_clumps 999
> spacing_to_other_terrain_types 2
> }
> create_terrain BEACH
> {
> base_terrain MAINLAND
> land_percent rnd(1,2)
> if GIGANTIC_MAP
> number_of_clumps rnd(100,300)
> elseif HUGE_MAP
> number_of_clumps rnd(100,300)
> elseif LARGE_MAP
> number_of_clumps rnd(80,250)
> elseif MEDIUM_MAP
> number_of_clumps rnd(60,220)
> elseif SMALL_MAP
> number_of_clumps rnd(40,150)
> elseif TINY_MAP
> number_of_clumps rnd(30,100)
> endif
> height_limits 0 0
> }
> create_terrain DESERT
> {
> base_terrain MAINLAND
> land_percent rnd(2,3)
> if GIGANTIC_MAP
> number_of_clumps rnd(100,300)
> elseif HUGE_MAP
> number_of_clumps rnd(100,300)
> elseif LARGE_MAP
> number_of_clumps rnd(80,250)
> elseif MEDIUM_MAP
> number_of_clumps rnd(60,220)
> elseif SMALL_MAP
> number_of_clumps rnd(40,150)
> elseif TINY_MAP
> number_of_clumps rnd(30,100)
> endif
> height_limits 0 0
> }
> ```
>
> Write chapter 7 of 9, and only that: TERRAIN_GENERATION: 24 patches of ground (SHALLOW, MAINLAND, LEAVES, DESERT, SNOW, ICE); asks for GIGANTIC_MAP, HUGE_MAP, LARGE_MAP, MEDIUM_MAP and 2 more
> Close every block that you open.

**Vitruvius:** > *[Map of 5,628 characters, whole in the lesson itself.]*

---

[Next page](great_v1_26.md)
