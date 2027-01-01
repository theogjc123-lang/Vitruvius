# Giant maps, chapter by chapter, page 9 of 30

### 126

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
> 9. before the first section: 301 names (BARRACKS, ARCHERY_RANGE, STABLE, SIEGE_WORKSHOP and 297 more); asks for BUILDING_CONSTANTS, DEFENSIVE_STRUCTURES, HOUSE_OBJECTS, DECAYING_OBJECT and 3 more
> 10. PLAYER_SETUP: 15 names (PRELIMINARIES, EMPIRE_WARS, EW_FEUDAL, FEUDAL_AGE_START and 5 more); 65 changes to the game with `effect_amount`; asks for PRELIMINARIES, LEGACY_CODE, EW_TESTING, EMPIRE_WARS and 9 more
> 11. PLAYER_SETUP: 18 names (PH_GENERIC_ON, PH_GENERIC_OFF, PH_LAND_ON, PH_LAND_OFF and 14 more); 132 changes to the game with `effect_amount`
> 12. LAND_GENERATION and ELEVATION_GENERATION: 1 name (NO_SECOND_FOREST); the lands of the players; 5 other lands; hills; asks for LARGE_MAP, HUGE_MAP, LUDIKRIS_MAP, TINY_MAP and 4 more
> 13. TERRAIN_GENERATION: 47 patches of ground (MEADOW_PLACEHOLDER_A, MEADOW_PLACEHOLDER_B, MEADOW_PLACEHOLDER_C, MEADOW_PLACEHOLDER_D, MEADOW_PLACEHOLDER_E, MEADOW_PLACEHOLDER_F and 12 more); asks for THEME_AMERICAN, THEME_COLD, THEME_AFRICAN, THEME_EASTERN and 5 more
> 14. TERRAIN_GENERATION: 64 patches of ground (MEADOW_TERRAIN, SLOPE_TERRAIN, STRAGGLER_FOREST, SPAWN_TERRAIN, FARMLAND, BASE_BLEND_A and 5 more); asks for KING_OT_HILL
> 15. CONNECTION_GENERATION: roads
> 16. OBJECTS_GENERATION: remarks and small settings
> 17. OBJECTS_GENERATION: 1 name (RANDOM_FOREST_SELECTION); 11 objects (PH_GENERIC_OFF, MEADOW_REVEALER); asks for TERRAIN_DEBUGGING, PRELIMINARIES, TINY_MAP, SMALL_MAP and 12 more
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
> The script has 71,833 characters so far and stands in <ELEVATION_GENERATION>. No `if` is open.
>
> Names that exist: MEADOW_PLACEHOLDER_P = 50, MEADOW_PLACEHOLDER_O = 49, MEADOW_PLACEHOLDER_N = 48, MEADOW_PLACEHOLDER_M = 45, MEADOW_PLACEHOLDER_L = 42, MEADOW_PLACEHOLDER_K = 41, MEADOW_PLACEHOLDER_J = 25, MEADOW_PLACEHOLDER_I = 24, MEADOW_PLACEHOLDER_H = 19, MEADOW_PLACEHOLDER_G = 18, MEADOW_PLACEHOLDER_F = 17, MEADOW_PLACEHOLDER_E = 14, MEADOW_PLACEHOLDER_D = 13, MEADOW_PLACEHOLDER_C = 11, MEADOW_PLACEHOLDER_B = 6, MEADOW_PLACEHOLDER_A = 5, MEADOW_TERRAIN = 0, MEADOW_FOREST = 10, COLLAPSE, THEME_AMERICAN, NO_SECOND_FOREST, MEADOW_REVEALER = 162, CORNER_PIECE = 1093, LAZY_FEMALE = 851, and 819 more.
>
> The last lines:
> ```rms
> 		land_percent 100
> 		base_size 0
> 		top_border -10
> 		left_border 92
> 		right_border -10
> 		bottom_border 92
> 		base_elevation 0
> 		land_position 99 1
> 	}
>
> 	create_land
> 	{
> 		terrain_type CORNER_TERRAIN
> 		land_percent 100
> 		base_size 0
> 		top_border -10
> 		left_border -10
> 		right_border 92
> 		bottom_border 92
> 		base_elevation 0
> 		land_position 1 1
> 	}
>
> <ELEVATION_GENERATION>
> 	create_elevation 2
> 	{
> 		enable_balanced_elevation
> 		base_terrain BASE_TERRAIN
> 		number_of_tiles 400000
> 		number_of_clumps 4
> 	}
>
> 	create_elevation 2
> 	{
> 		enable_balanced_elevation
> 		base_terrain BASE_TERRAIN
> 		number_of_tiles 400000
> 		number_of_clumps 4
> 	}
>
> 	create_elevation 2
> 	{
> 		enable_balanced_elevation
> 		base_terrain BASE_TERRAIN
> 		number_of_tiles 400000
> 		number_of_clumps 4
> 	}
>
> 	create_elevation 2
> 	{
> 		enable_balanced_elevation
> 		base_terrain BASE_TERRAIN
> 		number_of_tiles 400000
> 		number_of_clumps 4
> 	}
> ```
>
> Write chapter 13 of 30, and only that: TERRAIN_GENERATION: 47 patches of ground (MEADOW_PLACEHOLDER_A, MEADOW_PLACEHOLDER_B, MEADOW_PLACEHOLDER_C, MEADOW_PLACEHOLDER_D, MEADOW_PLACEHOLDER_E, MEADOW_PLACEHOLDER_F and 12 more); asks for THEME_AMERICAN, THEME_COLD, THEME_AFRICAN, THEME_EASTERN and 5 more
> Close every block that you open.

**Vitruvius:** > *[Map of 6,555 characters, whole in the lesson itself.]*

---

### 127

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Forest Breach. It should also work as Empire Wars.
>
> The table of contents:
> 1. PLAYER_SETUP: 29 names (MAPSCALE_MODIFIER, STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, BEACH_TERRAIN and 24 more); asks for OVERWRITES, MAP_CONSTANTS, CONFINED_SETUP
> 2. LAND_GENERATION: 110 names (ANGLE_A, HORIZONTAL_SPAWNS, ANGLE_B, VERTICAL_SPAWNS and 30 more); 13 other lands; asks for FIXED_POSITIONS, 2_PLAYER_GAME, 3_PLAYER_GAME, 4_PLAYER_GAME and 57 more
> 3. ELEVATION_GENERATION and CLIFF_GENERATION and TERRAIN_GENERATION: hills; 75 patches of ground (CORNER_TERRAIN, PLACEHOLDER_TERRAIN_A, CORNER_EDGE, BASE_TERRAIN, BASE_EDGE, CORNER_FOREST and 8 more)
> 4. CONNECTION_GENERATION and OBJECTS_GENERATION: 26 names (RESOURCE_SPACING_DEFAULT, RESOURCE_SPACING_FAR, RESOURCE_RESTRICTION, GOLD_SECONDARY_DISTANCE and 22 more); roads; asks for TERRAIN_DEBUGGING, PRELIMINARIES, NOMAD_START, DEATH_MATCH and 5 more
>
> The script has 21,833 characters so far and stands in <TERRAIN_GENERATION>. No `if` is open.
>
> Names that exist: BASE_TERRAIN = 0, GENERATE_LAND_8, GENERATE_LAND_7, GENERATE_LAND_6, GENERATE_LAND_5, GENERATE_LAND_4, GENERATE_LAND_3, ROTATE_D, ROTATE_C, ROTATE_B, ROTATE_A, GENERATE_LAND_2, L8_T1, L7_T2, L6_T1, L5_T2, L4_T1, L3_T2, L2_T1, L1_T2, L8_T2, L7_T1, L6_T2, L5_T1, and 38 more.
>
> The last lines:
> ```rms
> 	{
> 		base_terrain BASE_TERRAIN
> 		land_percent 2
> 		number_of_clumps 12
> 		clumping_factor -10
> 		set_scale_by_groups
> 		terrain_mask 1
> 	}
>
> 	create_terrain BASE_BLEND_C
> 	{
> 		base_terrain BASE_TERRAIN
> 		land_percent 8
> 		number_of_clumps 12
> 		set_scale_by_groups
> 		terrain_mask 1
> 	}
>
> 	create_terrain BASE_BLEND_D
> 	{
> 		base_terrain BASE_TERRAIN
> 		land_percent 12
> 		number_of_clumps 24
> 		set_scale_by_groups
> 		terrain_mask 1
> 	}
>
> 	create_terrain CORNER_BLEND_A
> 	{
> 		base_terrain CORNER_TERRAIN
> 		land_percent 4
> 		number_of_clumps 16
> 		set_scale_by_groups
> 		terrain_mask 1
> 	}
>
> 	create_terrain CORNER_BLEND_B
> 	{
> 		base_terrain CORNER_TERRAIN
> 		land_percent 2
> 		number_of_clumps 12
> 		clumping_factor -10
> 		set_scale_by_groups
> 		terrain_mask 1
> 	}
>
> 	create_terrain CORNER_BLEND_C
> 	{
> 		base_terrain CORNER_TERRAIN
> 		land_percent 8
> 		number_of_clumps 32
> 		set_scale_by_groups
> 		terrain_mask 1
> 	}
> ```
>
> Write chapter 4 of 4, and only that: CONNECTION_GENERATION and OBJECTS_GENERATION: 26 names (RESOURCE_SPACING_DEFAULT, RESOURCE_SPACING_FAR, RESOURCE_RESTRICTION, GOLD_SECONDARY_DISTANCE and 22 more); roads; asks for TERRAIN_DEBUGGING, PRELIMINARIES, NOMAD_START, DEATH_MATCH and 5 more
> Close every block that you open.

**Vitruvius:** > *[Map of 3,014 characters, whole in the lesson itself.]*

> **They ask:** This chapter cannot be joined yet:
> - a block `{ }` or a lot `start_random` is left open at the end: the chapter was cut off or not closed
>
> Write the whole chapter again, mended.

**Vitruvius:** > *[Map of 3,015 characters, whole in the lesson itself.]*

---

### 128

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Chaos Pit, with skeleton, grave and rugs. It should also work as Empire Wars.
>
> The table of contents:
> 1. PLAYER_SETUP and LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION: 45 names (MAPSCALE_MODIFIER, STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, BEACH_TERRAIN and 27 more); 2 changes to the game with `effect_amount`; the lands of the players; 2 other lands; hills; asks for OVERWRITES, MAP_CONSTANTS, CONFINED_SETUP, MAPSIZE_MINI and 13 more
> 2. TERRAIN_GENERATION: 29 patches of ground (DIVIDER_TERRAIN, BASE_TERRAIN, SPAWN_TERRAIN, ELEVATION_FOREST, BASE_FOREST, ELEVATION_TERRAIN_BLEND_A and 7 more); asks for COLLAPSE
> 3. OBJECTS_GENERATION: remarks and small settings
> 4. OBJECTS_GENERATION: 21 names (RESOURCE_SPACING_DEFAULT, RESOURCE_SPACING_FAR, RESOURCE_RESTRICTION, FORAGE_BUSH_PRIMARY_DISTANCE and 17 more); 4 objects (PAGODA_A, FORAGE_BUSH, PLACEHOLDER_GENERIC, GOLD); asks for TERRAIN_DEBUGGING, PRELIMINARIES, NOMAD_START, DEATH_MATCH and 1 more
> 5. OBJECTS_GENERATION: 4 objects (PLACEHOLDER_GENERIC, STONE, HUNTABLE_SMALL_B)
> 6. OBJECTS_GENERATION: 2 objects (HUNTABLE_B, FURBEARER_B)
> 7. OBJECTS_GENERATION: 3 objects
> 8. OBJECTS_GENERATION: 8 names
>
> The script has 5,042 characters so far and stands in <CLIFF_GENERATION>. No `if` is open.
>
> Names that exist: DIVIDER_TERRAIN = 104, ELEVATION_TERRAIN_BLEND_B = 76, ELEVATION_TERRAIN_BLEND_A = 5, ELEVATION_TERRAIN = 100, ELEVATION_FOREST = 20, BASE_BLEND_C = 12, BASE_BLEND_B = 9, BASE_BLEND_A = 100, BASE_TERRAIN = 5, BASE_FOREST_VARIATION = 20, BASE_FOREST = 10, SPAWN_TERRAIN_BLEND_B = 5, SPAWN_TERRAIN_BLEND_A = 100, SPAWN_TERRAIN = 76, COLLAPSE, BORDER_CONSTRAINT = 22, CONFINED_INCREASE = 1, WATER_POND, RELIC_TERRAIN = 5, PREDATOR_TERRAIN = 5, PIT_TERRAIN = 76, SPAWN_FOREST = 10, SEABED_TERRAIN = 2, BEACH_TERRAIN = 2, and 7 more.
>
> The last lines:
> ```rms
> 		left_border BORDER_CONSTRAINT
> 		right_border BORDER_CONSTRAINT
> 		bottom_border BORDER_CONSTRAINT
> 		base_elevation 1
> 		land_id 500
> 	}
>
> <ELEVATION_GENERATION>
> 	create_elevation 7
> 	{
> 		base_terrain ELEVATION_TERRAIN
> 		number_of_clumps 64
> 		number_of_tiles 1000000
>
> 		if MAPSIZE_MINI
> 			spacing 2
> 		elseif MAPSIZE_TINY
> 			spacing 3
> 		elseif MAPSIZE_SMALL
> 			spacing 4
> 		elseif MAPSIZE_MEDIUM
> 			spacing 4
> 		elseif MAPSIZE_NORMAL
> 			spacing 5
> 		elseif MAPSIZE_LARGE
> 			spacing 5
> 		elseif MAPSIZE_HUGE
> 			spacing 5
> 		elseif MAPSIZE_GIANT
> 			spacing 5
> 		elseif MAPSIZE_MASSIVE
> 			spacing 6
> 		elseif MAPSIZE_ENORMOUS
> 			spacing 6
> 		elseif MAPSIZE_COLOSSAL
> 			spacing 6
> 		elseif MAPSIZE_INCREDIBLE
> 			spacing 7
> 		elseif MAPSIZE_MONSTROUS
> 			spacing 8
> 		elseif MAPSIZE_LUDICROUS
> 			spacing 8
> 		endif
> 	}
>
> <CLIFF_GENERATION>
> 	#include_drs includes/cliffs.inc
> 	cliff_type CLIFF_TYPE
> ```
>
> Write chapter 2 of 8, and only that: TERRAIN_GENERATION: 29 patches of ground (DIVIDER_TERRAIN, BASE_TERRAIN, SPAWN_TERRAIN, ELEVATION_FOREST, BASE_FOREST, ELEVATION_TERRAIN_BLEND_A and 7 more); asks for COLLAPSE
> Close every block that you open.

**Vitruvius:** > *[Map of 4,394 characters, whole in the lesson itself.]*

---

### 129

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
> 37. LAND_GENERATION: 10 other lands; asks for ENORMOUS_MOUNTAIN_C
> 38. LAND_GENERATION: 10 other lands (part 12)
> 39. LAND_GENERATION: 10 other lands (part 13)
> 40. LAND_GENERATION: 10 other lands (part 14)
> 41. LAND_GENERATION: 10 other lands (part 15)
> 42. LAND_GENERATION: 10 other lands; asks for ENORMOUS_MOUNTAIN_D
> 43. LAND_GENERATION: 10 other lands (part 16)
> 44. LAND_GENERATION: 10 other lands (part 17)
> 45. LAND_GENERATION: 10 other lands (part 18)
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
> The script has 245,356 characters so far and stands in <LAND_GENERATION>. Still open: `if ENORMOUS_MOUNTAIN_C`.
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
> 			land_position rnd(40,42) 77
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
> 			land_position rnd(40,42) 79
> 			land_id 500
> 		}
> ```
>
> Write chapter 41 of 78, and only that: LAND_GENERATION: 10 other lands (part 15)
> Close every block that you open.

**Vitruvius:** > *[Map of 6,535 characters, whole in the lesson itself.]*

---

### 130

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
> 11. LAND_GENERATION: 69 other lands (part 2)
> 12. LAND_GENERATION: 69 other lands (part 3)
> 13. LAND_GENERATION: 69 other lands (part 4)
> 14. LAND_GENERATION: 69 other lands (part 5)
> 15. LAND_GENERATION: 69 other lands (part 6)
> 16. LAND_GENERATION: 69 other lands (part 7)
> 17. LAND_GENERATION: 69 other lands (part 8)
> 18. LAND_GENERATION: 69 other lands (part 9)
> 19. LAND_GENERATION: 70 other lands (part 8)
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
> The script has 87,173 characters so far and stands in <LAND_GENERATION>. Still open: `if TRUE`.
>
> Names that exist: EW_DEFAULT, EW_POST, EW_IMPERIAL, EW_CASTLE, EW_FEUDAL, EW_DARK, EW_REVEALER = 851, LUMBERJACK_MALE = 123, LUMBERJACK_FEMALE = 218, LAZY_VILLAGER = 1285, BLANKOBJECT = 647, PH_PLAYER_OFF = 647, PH_NEUTRAL_OFF = 346, ONGRID_PLACEHOLDER = 278, S_STRAGGLER = 1250, HERDABLE_B = 1060, HERDABLE_A = 1245, ROCK2 = 1323, FALCON = 1056, SHEEP_DEAD = 595, BUSH_FOREST = 89, WET_ROCK = 82, WET_GRAVEL = 81, UNDERBURSH = 71, and 5 more.
>
> The last lines:
> ```rms
>   land_position 53 99
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 53 100
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 54 0
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 54 1
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 54 2
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 54 3
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 54 4
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 54 5
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 54 6
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 54 7
>   base_size 1
>   number_of_tiles 0
> }
> ```
>
> Write chapter 15 of 29, and only that: LAND_GENERATION: 69 other lands (part 6)
> Close every block that you open.

**Vitruvius:** > *[Map of 6,452 characters, whole in the lesson itself.]*

> **They ask:** This chapter cannot be joined yet:
> - a block `{ }` or a lot `start_random` is left open at the end: the chapter was cut off or not closed
>
> Write the whole chapter again, mended.

**Vitruvius:** > *[Map of 6,453 characters, whole in the lesson itself.]*

---

### 131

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
> 11. LAND_GENERATION: 69 other lands (part 2)
> 12. LAND_GENERATION: 69 other lands (part 3)
> 13. LAND_GENERATION: 69 other lands (part 4)
> 14. LAND_GENERATION: 69 other lands (part 5)
> 15. LAND_GENERATION: 69 other lands (part 6)
> 16. LAND_GENERATION: 69 other lands (part 7)
> 17. LAND_GENERATION: 69 other lands (part 8)
> 18. LAND_GENERATION: 69 other lands (part 9)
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
> The script has 80,717 characters so far and stands in <LAND_GENERATION>. Still open: `if TRUE`.
>
> Names that exist: EW_DEFAULT, EW_POST, EW_IMPERIAL, EW_CASTLE, EW_FEUDAL, EW_DARK, EW_REVEALER = 851, LUMBERJACK_MALE = 123, LUMBERJACK_FEMALE = 218, LAZY_VILLAGER = 1285, BLANKOBJECT = 647, PH_PLAYER_OFF = 647, PH_NEUTRAL_OFF = 346, ONGRID_PLACEHOLDER = 278, S_STRAGGLER = 1250, HERDABLE_B = 1060, HERDABLE_A = 1245, ROCK2 = 1323, FALCON = 1056, SHEEP_DEAD = 595, BUSH_FOREST = 89, WET_ROCK = 82, WET_GRAVEL = 81, UNDERBURSH = 71, and 5 more.
>
> The last lines:
> ```rms
>   land_position 49 98
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 49 99
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 49 100
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 50 0
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 50 1
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 50 2
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 50 3
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 50 4
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 50 5
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 50 6
>   base_size 1
>   number_of_tiles 0
> }
> ```
>
> Write chapter 14 of 29, and only that: LAND_GENERATION: 69 other lands (part 5)
> Close every block that you open.

**Vitruvius:** > *[Map of 6,455 characters, whole in the lesson itself.]*

---

### 132

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Mountain Dunes, in the Eastern manner, with wall and monastery. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 5 names
> 2. before the first section: 58 names
> 3. before the first section: 142 names
> 4. before the first section: 144 names
> 5. before the first section: 230 names
> 6. before the first section: 165 names
> 7. before the first section: 250 names
> 8. before the first section: 302 names
> 9. PLAYER_SETUP: 12 names
> 10. PLAYER_SETUP: 17 names
> 11. LAND_GENERATION: 2 names
> 12. ELEVATION_GENERATION and CLIFF_GENERATION: hills
> 13. TERRAIN_GENERATION: 56 patches of ground
> 14. OBJECTS_GENERATION: remarks and small settings
> 15. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
> 16. OBJECTS_GENERATION: 28 objects
> 17. OBJECTS_GENERATION: 38 objects
> 18. OBJECTS_GENERATION: 2 names
> 19. OBJECTS_GENERATION: 17 objects (PH_COMPOSITE_ON, MONASTERY, PH_COMPOSITE_OFF, S_STRAGGLER, PH_GENERIC_OFF, SHRUB and 1 more); asks for CAPTURE_THE_RELIC, CENTRALISE_OBJECT, FAR_MONASTERY, NOMAD_START and 4 more
> 20. OBJECTS_GENERATION: 13 objects (PH_GENERIC_OFF, STONE, GOLD); asks for DEBUG_MODE, EMPIRE_WARS_MODE
> 21. OBJECTS_GENERATION: 1 name (LIMIT_GENERATION); 13 objects (PH_GENERIC_OFF, PH_GENERIC_ON, HERDABLE_A); asks for DEATH_MATCH, INFINITE_RESOURCES, TOWN_HERDABLE, DEBUG_MODE and 13 more
> 22. OBJECTS_GENERATION: 5 names (SYMBIOSIS_A, SYMBIOSIS_B, SYMBIOSIS_C, SYMBIOSIS_D and 1 more); 13 objects (LUREABLE_A, REVEALER_TEMPORARY, PH_GENERIC_OFF, UNGULATE_B, UNGULATE_A, PREDATOR_A and 1 more); asks for EMPIRE_WARS_MODE, SAFE_LUREABLE, COMBINE_UNGULATE, SYMBIOSIS_A and 15 more
> 23. OBJECTS_GENERATION: 6 objects (GOLD, STONE, SHRUB, UNGULATE_B, HERDABLE_B, LUREABLE_B); asks for INFINITE_RESOURCES
> 24. OBJECTS_GENERATION: 13 names (EXTRA_STUFF, LM_A, LF_A, LM_B and 9 more); 25 objects (NERITIC_A, PH_WATER_ON, TREE_REEDS, LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF and 1 more); asks for EXTRA_STUFF, EMPIRE_WARS_MODE, CENTRALISE_OBJECT, LM_A and 11 more
> 25. OBJECTS_GENERATION: 14 objects (PH_GENERIC_OFF, MILL, VILLAGER, PH_GENERIC_ON, MINING_CAMP); asks for ENABLE_FORAGERS, ENABLE_HUNTERS, ENABLE_FISHERMEN, ENABLE_DOCK
> 26. OBJECTS_GENERATION: 6 objects (LUMBER_CAMP, VILLAGER, PH_GENERIC_OFF)
> 27. OBJECTS_GENERATION: 4 names (LM_A, LF_A, LM_B, LF_B); 9 objects (LUMBER_CAMP, VILLAGER, PH_GENERIC_OFF, HOUSE, BARRACKS, BLACKSMITH and 2 more); asks for ESCALATION_MODE, CENTRALISE_OBJECT, LM_A, LF_A
> 28. OBJECTS_GENERATION: 9 names
> 29. OBJECTS_GENERATION: 2 objects
> 30. OBJECTS_GENERATION: 1 object
>
> The script has 134,615 characters so far and stands in <OBJECTS_GENERATION>. Still open: `the else of TERRAIN_DEBUGGING`.
>
> Names that exist: LUREABLE_B = 48, UNGULATE_B = 1239, HERDABLE_B = 1243, SHRUB = 59, BASE_TERRAIN = 14, MAJOR_UNGULATE, SYMBIOSIS_D, SYMBIOSIS_C, SYMBIOSIS_B, SYMBIOSIS_A, LIMIT_GENERATION, TOWN_HERDABLE, PLAYER_HILLS, MIDDLE_HILLS, LAZY_FEMALE = 851, LAZY_MALE = 1285, LAZY_VILLAGER = 1285, ESCALATION_REVEALER = 1775, REVEALER_REMOVABLE = 201, REVEALER_TEMPORARY = 127, REVEALER_PERMANENT = 0, PH_WATER_OFF = 630, PH_WATER_ON = 604, PH_HYBRID_OFF = 633, and 818 more.
>
> Actor areas that are taken: 81 (GOLD), 812 (PH_GENERIC_OFF), 810 (PH_GENERIC_OFF), 811 (PH_GENERIC_OFF), 5100 (PH_GENERIC_OFF), 5101 (PH_GENERIC_OFF), 5102 (PH_GENERIC_OFF), 5103 (PH_GENERIC_OFF), 2000 (PH_GENERIC_OFF), 20 (HERDABLE_A), 21 (HERDABLE_A), 22 (HERDABLE_A), 23 (HERDABLE_A), 24 (HERDABLE_A), 25 (HERDABLE_A), 30 (LUREABLE_A), 4000 (PH_GENERIC_OFF), 40 (UNGULATE_A), 50 (PREDATOR_A), 100 (RELIC).
>
> The last lines:
> ```rms
> 				elseif HUGE_MAP
> 					number_of_objects 8
> 					temp_min_distance_group_placement 40
> 				elseif GIGANTIC_MAP
> 					number_of_objects 9
> 					temp_min_distance_group_placement 42
> 				elseif LUDIKRIS_MAP
> 					number_of_objects 20
> 					temp_min_distance_group_placement 84
> 				endif
>
> 				min_distance_to_players 24
>
> 				min_distance_group_placement 1
> 				max_distance_to_other_zones 4
> 				avoid_forest_zone 2
> 				avoid_cliff_zone 2
> 				min_distance_to_map_edge 2
>
> 				actor_area 100
> 				actor_area_radius 4
>
> 				avoid_actor_area 702 /* Minimum Shrubbery Gold Divider */
> 				avoid_actor_area 802 /* Minimum Primary Gold Divider */
> 				avoid_actor_area 812 /* Minimum Secondary Gold Divider */
> 				avoid_actor_area 822 /* Minimum Tertiary Gold Divider */
> 				avoid_actor_area 902 /* Minimum Primary Stone Divider */
> 				avoid_actor_area 912 /* Minimum Secondary Stone Divider */
> 			}
> 		endif
> ```
>
> Write chapter 23 of 30, and only that: OBJECTS_GENERATION: 6 objects (GOLD, STONE, SHRUB, UNGULATE_B, HERDABLE_B, LUREABLE_B); asks for INFINITE_RESOURCES
> Close every block that you open.

**Vitruvius:** > *[Map of 7,195 characters, whole in the lesson itself.]*

---

### 133

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Yucatan: water shallow, shallow and water medium, with felled tree, old stone head and skeleton. It should also work as Empire Wars.
>
> The table of contents:
> 1. PLAYER_SETUP and LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION and TERRAIN_GENERATION: 32 names (MAPSCALE_MODIFIER, STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, BEACH_TERRAIN and 27 more); the lands of the players; 1 other land; hills; 20 patches of ground (BASE_TERRAIN, SPAWN_FOREST, SPAWN_FOREST_VARIATION_A, SPAWN_FOREST_VARIATION_B, SPAWN_TERRAIN, SHALLOW and 10 more); asks for OVERWRITES, MAP_CONSTANTS, NEOTROPICAL_TROPICAL, CONFINED_SETUP and 1 more
> 2. OBJECTS_GENERATION: remarks and small settings
> 3. OBJECTS_GENERATION: 24 names (RESOURCE_SPACING_DEFAULT, RESOURCE_SPACING_FAR, RESOURCE_RESTRICTION, FORAGE_BUSH_SECONDARY_DISTANCE and 20 more); 3 objects (PLACEHOLDER_GENERIC); asks for TERRAIN_DEBUGGING, PRELIMINARIES, NOMAD_START, DEATH_MATCH and 1 more
> 4. OBJECTS_GENERATION: 4 objects (FORAGE_BUSH, PLACEHOLDER_GENERIC, GOLD); asks for INFINITE_RESOURCES
> 5. OBJECTS_GENERATION: 4 objects (STONE, PLACEHOLDER_GENERIC, HUNTABLE_SMALL_B, HUNTABLE_B)
> 6. OBJECTS_GENERATION: 7 names
>
> Write chapter 1 of 6, and only that: PLAYER_SETUP and LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION and TERRAIN_GENERATION: 32 names (MAPSCALE_MODIFIER, STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, BEACH_TERRAIN and 27 more); the lands of the players; 1 other land; hills; 20 patches of ground (BASE_TERRAIN, SPAWN_FOREST, SPAWN_FOREST_VARIATION_A, SPAWN_FOREST_VARIATION_B, SPAWN_TERRAIN, SHALLOW and 10 more); asks for OVERWRITES, MAP_CONSTANTS, NEOTROPICAL_TROPICAL, CONFINED_SETUP and 1 more
> Close every block that you open.

**Vitruvius:** > *[Map of 6,530 characters, whole in the lesson itself.]*

---

### 134

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Canals: shallows and water shallow, with oysters. It should also work as Empire Wars.
>
> The table of contents:
> 1. PLAYER_SETUP: 28 names
> 2. LAND_GENERATION: 11 names
> 3. LAND_GENERATION: 22 other lands
> 4. LAND_GENERATION: 22 other lands (part 2)
> 5. LAND_GENERATION: 22 other lands (part 3)
> 6. LAND_GENERATION: 22 other lands (part 4)
> 7. LAND_GENERATION: 22 other lands (part 5)
> 8. LAND_GENERATION: 22 other lands (part 6)
> 9. LAND_GENERATION: 22 other lands (part 7)
> 10. LAND_GENERATION: 22 other lands (part 8)
> 11. LAND_GENERATION: 22 other lands (part 9)
> 12. LAND_GENERATION: 22 other lands (part 10)
> 13. CLIFF_GENERATION: the lands of the players
> 14. TERRAIN_GENERATION: 42 patches of ground
> 15. TERRAIN_GENERATION: 41 patches of ground
> 16. TERRAIN_GENERATION: 65 patches of ground
> 17. CONNECTION_GENERATION: remarks and small settings
> 18. OBJECTS_GENERATION: 35 names
>
> The script has 40,204 characters so far and stands in <LAND_GENERATION>. No `if` is open.
>
> Names that exist: FOREST_ZONE = 0, FOREST_IDENTIFICATION = 500, FOREST_ELEVATION = 0, FOREST_AVOIDANCE = 0, FOREST_CLUMPING = 15, FOREST_BASE = 2, OUTSIDE_FOREST = 19, CONFINED_INCREASE = 1, WATER_POND, MIDDLE_TERRAIN = 100, OUTSIDE_FOREST_VARIATION = 21, EDGE_TERRAIN = 5, BASE_BLEND_D = 76, BASE_BLEND_C = 122, BASE_BLEND_B = 5, BASE_BLEND_A = 3, BASE_TERRAIN = 0, BASE_FOREST_VARIATION = 20, BASE_FOREST = 20, SPAWN_BLEND_B = 122, SPAWN_BLEND_A = 100, SPAWN_TERRAIN = 76, SPAWN_FOREST = 48, SEABED_TERRAIN = 2, and 9 more.
>
> The last lines:
> ```rms
> 	create_land { terrain_type OUTSIDE_FOREST number_of_tiles rnd(16,32) base_size FOREST_BASE set_circular_base clumping_factor FOREST_CLUMPING base_elevation FOREST_ELEVATION zone FOREST_ZONE other_zone_avoidance_distance FOREST_AVOIDANCE land_id FOREST_IDENTIFICATION land_position 2 54 }
> 	create_land { terrain_type OUTSIDE_FOREST number_of_tiles rnd(16,32) base_size FOREST_BASE set_circular_base clumping_factor FOREST_CLUMPING base_elevation FOREST_ELEVATION zone FOREST_ZONE other_zone_avoidance_distance FOREST_AVOIDANCE land_id FOREST_IDENTIFICATION land_position 2 52 }
> 	create_land { terrain_type OUTSIDE_FOREST number_of_tiles rnd(16,32) base_size FOREST_BASE set_circular_base clumping_factor FOREST_CLUMPING base_elevation FOREST_ELEVATION zone FOREST_ZONE other_zone_avoidance_distance FOREST_AVOIDANCE land_id FOREST_IDENTIFICATION land_position 2 51 }
> ```
>
> Write chapter 8 of 18, and only that: LAND_GENERATION: 22 other lands (part 6)
> Close every block that you open.

**Vitruvius:** > *[Map of 6,357 characters, whole in the lesson itself.]*

---

### 135

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Linear Arena: grass other, leaves and underbrush, with forage, sheep and wolf.
>
> Write no script yet. Give the table of contents: 4 numbered lines, in the order of the file. Each names its section, a colon, and what the chapter holds. The names of the map come first, then the sections in the order of the game: PLAYER_SETUP, LAND_GENERATION, ELEVATION_GENERATION, CLIFF_GENERATION, TERRAIN_GENERATION, CONNECTION_GENERATION, OBJECTS_GENERATION. Every player must get a Town Center, villagers and a king for Regicide.

**Vitruvius:** 1. PLAYER_SETUP: 54 names (GRASS_OTHER, UNDERBRUSH, FALCON, BASE_FOREST and 21 more); asks for ALPINE_MAP, ASIAN_MAP, 2_PLAYER_GAME, 4_PLAYER_GAME and 12 more
2. LAND_GENERATION: the lands of the players; 21 other lands; asks for USE_RANDOM_PLACEMENT, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 15 more
3. TERRAIN_GENERATION and CONNECTION_GENERATION and OBJECTS_GENERATION: 11 patches of ground (FOREST_PATCH, LAND_BASE_TILE, LEAVES, UNDERBRUSH, PRIMARY_LAND_PATCH, SECONDARY_LAND_PATCH and 1 more); roads; 17 objects (TOWN_CENTER, STONE_WALL, VILLAGER, SCOUT, KING, CASTLE and 5 more); asks for LUDIKRIS_MAP, REGICIDE, TINY_MAP, SMALL_MAP and 2 more
4. OBJECTS_GENERATION: 17 objects (BOAR, DEER, STRAGGLER_A, STRAGGLER_B, FORAGE, GOLD and 6 more); asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 3 more

---

### 136

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Marketplace: snow light, with wall, monastery and market. It should also work as Empire Wars.
>
> Write no script yet. Give the table of contents: 28 numbered lines, in the order of the file. Each names its section, a colon, and what the chapter holds. The names of the map come first, then the sections in the order of the game: PLAYER_SETUP, LAND_GENERATION, ELEVATION_GENERATION, CLIFF_GENERATION, TERRAIN_GENERATION, CONNECTION_GENERATION, OBJECTS_GENERATION. Every player must get a Town Center, villagers and a king for Regicide.

**Vitruvius:** 1. before the first section: 4 names (THEME_MEDI, THEME_AUTUMN, COLLAPSE, NOMAD_UNIT); asks for ANTIQUITY_MODE
2. before the first section: 44 names (LUMBERJACK_TERRAIN, BEACH_TERRAIN, SPAWN_FOREST, SPAWN_TERRAIN and 22 more); asks for OVERWRITES, MAP_CONSTANTS, THEME_MEDI
3. before the first section: 146 names (WATER_A, WATER_B, WATER_C, TERRAIN_SHALLOWS and 48 more); asks for THEME_CONSTANTS, THEME_CUSTOM, THEME_EUROPEAN, TWO_A and 13 more
4. before the first section: 147 names (WATER_C, TERRAIN_SHALLOWS, TERRAIN_RESTRICT, TERRAIN_ROAD and 23 more); asks for TWO_A, TWO_B, THREE_A, THREE_B and 10 more
5. before the first section: 143 names (HERDABLE_A, HERDABLE_B, UNGULATE_A, UNGULATE_B and 23 more); asks for SIX_A, SIX_B, SIX_C, SIX_D and 10 more
6. before the first section: 138 names (NOMAD_SCOUT, WILDLIFE, WATER_A, WATER_B and 24 more); asks for THREE_A, THREE_B, THREE_C, THEME_MANGROVE and 10 more
7. before the first section: 164 names (ORIGIN_PLACEHOLDER, PLACEHOLDER_TERRAIN, PLACEHOLDER_FOREST, REPLACE_A and 159 more); asks for CUSTOM_CONSTANTS, SECURE_FOREST, TERRAIN_CONSTANTS, WILD_ANIMALS
8. before the first section: 250 names (TREE_OAK, TREE_PALM, TREE_JUNGLE, TREE_BAMBOO and 246 more); asks for RESOURCE_OBJECTS, UNIT_CONSTANTS
9. before the first section: 301 names (BARRACKS, ARCHERY_RANGE, STABLE, SIEGE_WORKSHOP and 297 more); asks for BUILDING_CONSTANTS, DEFENSIVE_STRUCTURES, HOUSE_OBJECTS, DECAYING_OBJECT and 3 more
10. PLAYER_SETUP: 8 names (PRELIMINARIES, EMPIRE_WARS, FEUDAL_AGE_START, NOMAD_START and 2 more); 105 changes to the game with `effect_amount`; asks for PRELIMINARIES, LEGACY_CODE, EW_TESTING, NOMAD_MAP and 5 more
11. PLAYER_SETUP: 16 names (PH_GENERIC_ON, PH_GENERIC_OFF, PH_LAND_ON, PH_LAND_OFF and 12 more); 84 changes to the game with `effect_amount`
12. LAND_GENERATION and ELEVATION_GENERATION: the lands of the players; 5 other lands; hills; asks for LUDIKRIS_MAP, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 10 more
13. TERRAIN_GENERATION: 64 patches of ground (MARKET_PLACEHOLDER, BASE_TERRAIN, MARKET_TERRAIN, BASE_FOREST, MIDDLE_FOREST, KOTH_TERRAIN and 9 more); asks for THEME_AMERICAN, THEME_COLD, THEME_AFRICAN, THEME_EASTERN and 14 more
14. CONNECTION_GENERATION: roads
15. OBJECTS_GENERATION: remarks and small settings
16. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
17. OBJECTS_GENERATION: 24 objects (PH_GENERIC_OFF); asks for PRELIMINARIES, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 9 more
18. OBJECTS_GENERATION: 46 objects (PH_GENERIC_OFF)
19. OBJECTS_GENERATION: 19 objects (PH_GENERIC_ON, PH_GENERIC_OFF, WALL, CORNER_PIECE, MONASTERY); asks for CENTRALISE_OBJECT, NOMAD_START, EMPIRE_WARS, REGICIDE and 9 more
20. OBJECTS_GENERATION: 15 objects (PAVILION_BIG, S_STRAGGLER, MARKET, PH_GENERIC_OFF, SHRUB, GOLD); asks for EMPIRE_WARS, DEATH_MATCH, INFINITE_RESOURCES, CLOSE_PROXIMITY and 1 more
21. OBJECTS_GENERATION: 12 objects (PH_GENERIC_OFF, STONE, GOLD); asks for CLOSE_PROXIMITY, DEBUG_MODE, EMPIRE_WARS
22. OBJECTS_GENERATION: 13 objects (PH_GENERIC_OFF, STONE, GOLD); asks for CLOSE_PROXIMITY, DEBUG_MODE, EMPIRE_WARS, SMALL_MAP and 1 more
23. OBJECTS_GENERATION: 4 names (SYMBIOSIS_A, SYMBIOSIS_B, SYMBIOSIS_C, SYMBIOSIS_D); 21 objects (PH_GENERIC_OFF, PH_GENERIC_ON, HERDABLE_A, LUREABLE_A, UNGULATE_B, UNGULATE_A); asks for DEATH_MATCH, INFINITE_RESOURCES, EMPIRE_WARS, DEBUG_MODE and 11 more
24. OBJECTS_GENERATION: 6 objects (O_STRAGGLER, RELIC, GOLD, STONE, SHRUB, UNGULATE_B); asks for DEATH_MATCH, LEGACY_RELICS, TINY_MAP, SMALL_MAP and 6 more
25. OBJECTS_GENERATION: 13 names (EXTRA_STUFF, LM_A, LF_A, LM_B and 9 more); 25 objects (NERITIC_A, PH_WATER_OFF, TREE_REEDS, LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF and 1 more); asks for EXTRA_STUFF, EMPIRE_WARS, CENTRALISE_OBJECT, LM_A and 11 more
26. OBJECTS_GENERATION: 14 objects (PH_GENERIC_OFF, MILL, VILLAGER, PH_GENERIC_ON, MINING_CAMP); asks for ENABLE_FORAGERS, ENABLE_HUNTERS, ENABLE_FISHERMEN, ENABLE_DOCK
27. OBJECTS_GENERATION: 1 name (AESTHETICS); 17 objects (LUMBER_CAMP, VILLAGER, PH_GENERIC_OFF, HOUSE, BARRACKS, BLACKSMITH and 5 more); asks for AESTHETICS
28. OBJECTS_GENERATION: 3 objects (RELIC); asks for BALANCED_RELICS, LUDIKRIS_MAP, 2_PLAYER_GAME, 3_PLAYER_GAME and 11 more

---

### 137

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Border Dispute: snow light. It should also work as Empire Wars.
>
> Write no script yet. Give the table of contents: 8 numbered lines, in the order of the file. Each names its section, a colon, and what the chapter holds. The names of the map come first, then the sections in the order of the game: PLAYER_SETUP, LAND_GENERATION, ELEVATION_GENERATION, CLIFF_GENERATION, TERRAIN_GENERATION, CONNECTION_GENERATION, OBJECTS_GENERATION. Every player must get a Town Center, villagers and a king for Regicide.

**Vitruvius:** 1. PLAYER_SETUP and LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION: 108 names (MAPSCALE_MODIFIER, STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, BEACH_TERRAIN and 27 more); 1 change to the game with `effect_amount`; the lands of the players; 1 other land; hills; asks for OVERWRITES, MAP_CONSTANTS, NEOTROPICAL_DESERT, NEARCTIC_TEMPERATE and 18 more
2. TERRAIN_GENERATION: 43 patches of ground (OUTSIDE_TERRAIN, TRANSITION_TERRAIN, SPAWN_PLACEHOLDER, BASE_TERRAIN, OUTSIDE_FOREST, TRANSITION_FOREST and 4 more)
3. CONNECTION_GENERATION: 35 patches of ground (TRANSITION_TERRAIN, BASE_TERRAIN, OUTSIDE_TERRAIN, MIDDLE_TERRAIN, SPAWN_PLACEHOLDER, BEACH_TERRAIN and 3 more); roads; asks for NEARCTIC_TEMPERATE
4. OBJECTS_GENERATION: 29 names (RESOURCE_SPACING_DEFAULT, RESOURCE_SPACING_FAR, RESOURCE_RESTRICTION, REGICIDE_SAFE and 25 more); 5 objects (PLACEHOLDER_GENERIC, LUREABLE_A); asks for TERRAIN_DEBUGGING, PRELIMINARIES, NOMAD_START, DEATH_MATCH and 2 more
5. OBJECTS_GENERATION: 4 objects (GOLD, PLACEHOLDER_GENERIC, STONE); asks for INFINITE_RESOURCES, 2_PLAYER_GAME
6. OBJECTS_GENERATION: 2 objects (HUNTABLE_SMALL_B, HUNTABLE_B); asks for 2_PLAYER_GAME
7. OBJECTS_GENERATION: 3 objects (LUREABLE_A, FURBEARER_B, PLACEHOLDER_GENERIC_TILE); asks for 2_PLAYER_GAME, DEATH_MATCH
8. OBJECTS_GENERATION: 5 names (RELIC_EDGE_DISTANCE, RELIC_TYPE_UNRESTRICTED, EXTRA_STUFF, EMPIRE_WARS_FORAGERS and 1 more); 23 objects (AESTHETIC_OBJECT_A, AESTHETIC_OBJECT_B, AESTHETIC_OBJECT_C, GRASS_SINGLE_GREEN, PLACEHOLDER_HYBRID_TILE); asks for EXTRA_STUFF, EMPIRE_WARS_MODE, ESCALATION_MODE, AESTHETICS

---

### 138

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Arabia: snow, water shallow and snow light. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 100 names
> 2. before the first section: 52 names
> 3. before the first section: 211 names
> 4. PLAYER_SETUP and LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION: 40 names
> 5. TERRAIN_GENERATION: 24 names (PLAYER_FOREST_CLUMPS, PLAYER_FOREST_BASE_COUNT, PLAYER_FOREST_TILES, PLAYER_FOREST_AVOIDANCE and 7 more); 49 patches of ground (FOREST_PLACEHOLDER, WATER_SHALLOW, STRAGGLER_FOREST, STRAGGLER_FOREST_VARIATION, BASE_FOREST, BASE_FOREST_VARIATION_A and 8 more); asks for RND_GLOBAL_FOREST_SIZE_SMALL, RND_GLOBAL_FOREST_SIZE_MEDIUM, RND_GLOBAL_FOREST_SIZE_LARGE, RND_GLOBAL_FOREST_AMOUNT_FEW and 25 more
> 6. OBJECTS_GENERATION: remarks and small settings
> 7. OBJECTS_GENERATION: 31 names (RESOURCE_SPACING_DEFAULT, RESOURCE_SPACING_FAR, RESOURCE_RESTRICTION, GOLD_ADDITIONAL_PLACEMENT_ID and 23 more); asks for TERRAIN_DEBUGGING, PRELIMINARIES, NOMAD_START, 2_PLAYER_GAME and 5 more
> 8. OBJECTS_GENERATION: 2 names (EMPIRE_WARS_FORAGERS, AESTHETICS); 4 objects (WILD_ANIMAL, AESTHETIC_FLAT, AESTHETIC_GROUPED, AESTHETIC_SCATTER); asks for EXTRA_STUFF, EMPIRE_WARS_MODE, ESCALATION_MODE, AESTHETICS and 8 more
> 9. OBJECTS_GENERATION: 3 objects (SOLID_OBJECT, SOLID_SURROUND)
>
> The script has 43,898 characters so far and stands in <OBJECTS_GENERATION>. Still open: `the else of TERRAIN_DEBUGGING`, then `if EXTRA_STUFF`, then `if AESTHETICS`.
>
> Names that exist: SOLID_SURROUND = 1330, SOLID_UNDERBRUSH = 859, SOLID_OBJECT = 623, AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_TYPE_BALANCED, HUNTABLE_ADDITIONAL_DISTANCE = rnd(36,40), HUNTABLE_ADDITIONAL_GROUPS = 1, HUNTABLE_DISTANCE = rnd(20,28), HUNTABLE_SMALL_DISTANCE = 18, HUNTABLE_SMALL_GROUPS = 1, HUNTABLE_SMALL_COUNT = 8, HUNTABLE_GROUPS = 1, HUNTABLE_COUNT = 4, GAME_CHICKEN, GAME_HUNTABLE, HERDABLE_STARTING_COUNT_FOUR, STONE_ADDITIONAL, STONE_ADDITIONAL_PLACEMENT_ID = 2010, GOLD_ADDITIONAL, GOLD_ADDITIONAL_PLACEMENT_ID = 2010, STONE_SECONDARY, STONE_PRIMARY, and 131 more.
>
> Actor areas that are taken: 8000 (WILD_ANIMAL), 8001 (AESTHETIC_FLAT), 8002 (AESTHETIC_GROUPED), 8003 (AESTHETIC_SCATTER).
>
> The last lines:
> ```rms
> 					avoid_actor_area 710 /* Lureable, Additional */
> 					avoid_actor_area 720 /* Lureable, Custom */
> 					avoid_actor_area 730 /* Lureable, Custom */
> 					avoid_actor_area 740 /* Lureable, Custom */
>
> 					avoid_actor_area 1100 /* Predators */
> 					avoid_actor_area 1110 /* Riparian */
>
> 					avoid_actor_area 1300 /* Neutral Stragglers */
> 					avoid_actor_area 1310 /* Coastal Stragglers */
> 					avoid_actor_area 1320 /* Reeds */
>
> 					avoid_actor_area 1500 /* Relics */
>
> 					avoid_actor_area 8000 /* Wildlife */
> 					avoid_actor_area 8001 /* Aesthetic Objects A */
> 					avoid_actor_area 8002 /* Aesthetic Objects B */
> 					avoid_actor_area 8003 /* Aesthetic Objects C */
>
> 					avoid_actor_area 10102 /* Minimum Primary Forage Bush - Spacer */
> 					avoid_actor_area 10202 /* Minimum Primary Gold - Spacer */
> 					avoid_actor_area 10302 /* Minimum Primary Stone - Spacer */
> 				}
> ```
>
> Write chapter 9 of 9, and only that: OBJECTS_GENERATION: 3 objects (SOLID_OBJECT, SOLID_SURROUND)
> Close every block that you open.

**Vitruvius:** > *[Map of 4,868 characters, whole in the lesson itself.]*

---

### 139

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Mountain Dunes, in the Eastern manner, with wall and monastery. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 5 names
> 2. before the first section: 58 names
> 3. before the first section: 142 names
> 4. before the first section: 144 names
> 5. before the first section: 230 names
> 6. before the first section: 165 names
> 7. before the first section: 250 names
> 8. before the first section: 302 names (BARRACKS, ARCHERY_RANGE, STABLE, SIEGE_WORKSHOP and 298 more); asks for BUILDING_CONSTANTS, DEFENSIVE_STRUCTURES, HOUSE_OBJECTS, DECAYING_OBJECT and 3 more
> 9. PLAYER_SETUP: 12 names (PRELIMINARIES, ESCALATION_MODE, EMPIRE_WARS_MODE, FEUDAL_AGE_START and 4 more); 67 changes to the game with `effect_amount`; asks for PRELIMINARIES, LEGACY_CODE, EMPIRE_WARS, EW_TESTING and 8 more
> 10. PLAYER_SETUP: 17 names (PH_GENERIC_ON, PH_GENERIC_OFF, PH_LAND_ON, PH_LAND_OFF and 13 more); 125 changes to the game with `effect_amount`
> 11. LAND_GENERATION: 2 names (MIDDLE_HILLS, PLAYER_HILLS); the lands of the players; 38 other lands; asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 12 more
> 12. ELEVATION_GENERATION and CLIFF_GENERATION: hills; cliffs; asks for MAPSIZE_MINI, MAPSIZE_TINY, MAPSIZE_SMALL, MAPSIZE_MEDIUM and 18 more
> 13. TERRAIN_GENERATION: 56 patches of ground (BASE_TERRAIN, PLACEHOLDER_TERRAIN, SLOPE_TERRAIN, BASE_FOREST, SPAWN_TERRAIN, SLOPE_FOREST and 5 more); asks for THEME_AMERICAN, THEME_COLD, THEME_AFRICAN, THEME_EASTERN and 13 more
> 14. OBJECTS_GENERATION: remarks and small settings
> 15. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
> 16. OBJECTS_GENERATION: 28 objects (PH_GENERIC_OFF); asks for PRELIMINARIES, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 6 more
> 17. OBJECTS_GENERATION: 38 objects
> 18. OBJECTS_GENERATION: 2 names
> 19. OBJECTS_GENERATION: 17 objects
> 20. OBJECTS_GENERATION: 13 objects
> 21. OBJECTS_GENERATION: 1 name
> 22. OBJECTS_GENERATION: 5 names
> 23. OBJECTS_GENERATION: 6 objects
> 24. OBJECTS_GENERATION: 13 names
> 25. OBJECTS_GENERATION: 14 objects
> 26. OBJECTS_GENERATION: 6 objects
> 27. OBJECTS_GENERATION: 4 names
> 28. OBJECTS_GENERATION: 9 names
> 29. OBJECTS_GENERATION: 2 objects
> 30. OBJECTS_GENERATION: 1 object
>
> The script has 75,749 characters so far and stands in <LAND_GENERATION>. No `if` is open.
>
> Names that exist: BASE_TERRAIN = 14, PLAYER_HILLS, MIDDLE_HILLS, LAZY_FEMALE = 851, LAZY_MALE = 1285, LAZY_VILLAGER = 1285, ESCALATION_REVEALER = 1775, REVEALER_REMOVABLE = 201, REVEALER_TEMPORARY = 127, REVEALER_PERMANENT = 0, PH_WATER_OFF = 630, PH_WATER_ON = 604, PH_HYBRID_OFF = 633, PH_HYBRID_ON = 603, PH_COMPOSITE_OFF = 645, PH_COMPOSITE_ON = 602, PH_LAND_OFF = 643, PH_LAND_ON = 601, PH_GENERIC_OFF = 649, PH_GENERIC_ON = 600, CENTRALISE_OBJECT, FAR_MONASTERY, NOMAD_START, EW_FEUDAL, and 811 more.
>
> The last lines:
> ```rms
> 				}
>
> 				create_land
> 				{
> 					terrain_type RESOURCE_TERRAIN
> 					number_of_tiles 212
> 					base_size 6
> 					clumping_factor 15
> 					land_position 36 64
> 					land_id 500
> 				}
>
> 				create_land
> 				{
> 					terrain_type RESOURCE_TERRAIN
> 					number_of_tiles 212
> 					base_size 6
> 					clumping_factor 15
> 					land_position 30 50
> 					land_id 500
> 				}
>
> 				create_land
> 				{
> 					terrain_type RESOURCE_TERRAIN
> 					number_of_tiles 212
> 					base_size 6
> 					clumping_factor 15
> 					land_position 36 36
> 					land_id 500
> 				}
>
> 				create_land
> 				{
> 					terrain_type RESOURCE_TERRAIN
> 					number_of_tiles 212
> 					base_size 6
> 					clumping_factor 15
> 					land_position 50 30
> 					land_id 500
> 				}
>
> 				create_land
> 				{
> 					terrain_type RESOURCE_TERRAIN
> 					number_of_tiles 212
> 					base_size 6
> 					clumping_factor 15
> 					land_position 64 36
> 					land_id 500
> 				}
> 			endif
> 		endif
> 	endif
> ```
>
> Write chapter 12 of 30, and only that: ELEVATION_GENERATION and CLIFF_GENERATION: hills; cliffs; asks for MAPSIZE_MINI, MAPSIZE_TINY, MAPSIZE_SMALL, MAPSIZE_MEDIUM and 18 more
> Close every block that you open.

**Vitruvius:** ```rms
<ELEVATION_GENERATION>
	create_elevation 4
	{
		enable_balanced_elevation
		base_terrain BASE_TERRAIN

		if MAPSIZE_MINI
			number_of_tiles 910
			number_of_clumps 455
		elseif MAPSIZE_TINY
			number_of_tiles 2048
			number_of_clumps 1024
		elseif MAPSIZE_SMALL
			number_of_tiles 2949
			number_of_clumps 1474
		elseif MAPSIZE_MEDIUM
			number_of_tiles 4013
			number_of_clumps 2007
		elseif MAPSIZE_NORMAL
			number_of_tiles 5688
			number_of_clumps 2844
		elseif MAPSIZE_LARGE
			number_of_tiles 6882
			number_of_clumps 3441
		elseif MAPSIZE_HUGE
			number_of_tiles 8191
			number_of_clumps 4095
		elseif MAPSIZE_GIANT
			number_of_tiles 9030
			number_of_clumps 4515
		elseif MAPSIZE_MASSIVE
			number_of_tiles 10832
			number_of_clumps 5416
		elseif MAPSIZE_ENORMOUS
			number_of_tiles 12798
			number_of_clumps 6399
		elseif MAPSIZE_COLOSSAL
			number_of_tiles 14561
			number_of_clumps 7281
		elseif MAPSIZE_INCREDIBLE
			number_of_tiles 18429
			number_of_clumps 9215
		elseif MAPSIZE_MONSTROUS
			number_of_tiles 22752
			number_of_clumps 11376
		elseif MAPSIZE_LUDICROUS
			number_of_tiles 32763
			number_of_clumps 16381
		endif
	}

<CLIFF_GENERATION>
	if ENABLE_CLIFFS
						
		if TINY_MAP
			min_number_of_cliffs 4
			max_number_of_cliffs 7
		elseif SMALL_MAP
			min_number_of_cliffs 6
			max_number_of_cliffs 11
		elseif MEDIUM_MAP
			min_number_of_cliffs 8
			max_number_of_cliffs 14
		elseif LARGE_MAP
			min_number_of_cliffs 12
			max_number_of_cliffs 20
		elseif HUGE_MAP
			min_number_of_cliffs 14
			max_number_of_cliffs 24
		elseif GIGANTIC_MAP
			min_number_of_cliffs 17
			max_number_of_cliffs 29
		elseif LUDIKRIS_MAP
			min_number_of_cliffs 69
			max_number_of_cliffs 115
		endif

		min_length_of_cliff 4
		max_length_of_cliff 6
		cliff_curliness 10
		min_distance_cliffs 2
	else
		min_number_of_cliffs 0
		max_number_of_cliffs 0
	endif
```

---

### 140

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
> 11. ELEVATION_GENERATION and OBJECTS_GENERATION: 18 names
> 12. OBJECTS_GENERATION: 32 objects
> 13. OBJECTS_GENERATION: 30 objects
> 14. OBJECTS_GENERATION: 29 objects (SKELETON, GOODSIES, BROKENCARTIE, CYPRESS_TREE, OLIVE_TREE, GUARD_TOWER and 4 more); asks for ACTIVATE_TRADE_SMALL
> 15. OBJECTS_GENERATION: 21 objects (MAP_REVEALER, STRANGETORCH, ROMAN_RUINS, SKELETON, GOODSIES, BROKENCARTIE and 4 more)
> 16. OBJECTS_GENERATION: 27 objects (STRANGETRADE, MAP_REVEALER, STRANGETORCH, ROMAN_RUINS, SKELETON, GOODSIES and 4 more); asks for ACTIVATE_TRADE_MEDIUM
> 17. OBJECTS_GENERATION: 5 names (ACTIVATE_MIL_SMALL, ACTIVATE_MIL_MEDIUM); 28 objects (SKELETON, GOODSIES, BROKENCARTIE, CYPRESS_TREE, OLIVE_TREE, GUARD_TOWER and 7 more); asks for MAPSIZE_TINY, MAPSIZE_SMALL, MAPSIZE_MEDIUM
> 18. OBJECTS_GENERATION: 31 objects (MRLEGGO, STABLE, MAP_REVEALER, STRANGETORCH, ROMAN_RUINS, SKELETON and 6 more)
> 19. OBJECTS_GENERATION: 31 objects (PEKNASOCHA, BARRACKS, CYPRESS_TREE, OLIVE_TREE, GUARD_TOWER, MRLEGGO and 6 more)
> 20. OBJECTS_GENERATION: 23 objects (MAP_REVEALER, STRANGETORCH, ROMAN_RUINS, SKELETON, PEKNASOCHA, ARCHERY_RANGE and 5 more)
> 21. OBJECTS_GENERATION: 29 objects (STABLE, MAP_REVEALER, STRANGETORCH, ROMAN_RUINS, SKELETON, PEKNASOCHA and 6 more); asks for ACTIVATE_MIL_SMALL
> 22. OBJECTS_GENERATION: 19 objects (SKELETON, PEKNASOCHA, BARRACKS, CYPRESS_TREE, OLIVE_TREE, GUARD_TOWER and 5 more)
> 23. OBJECTS_GENERATION: 28 objects
> 24. OBJECTS_GENERATION: 8 names
> 25. OBJECTS_GENERATION: 38 objects
> 26. OBJECTS_GENERATION: 42 objects
>
> The script has 108,400 characters so far and stands in <OBJECTS_GENERATION>. No `if` is open.
>
> Names that exist: PEKNASOCHA = 1279, STRANGETORCH = 1377, MRLEGGO = 1, ACTIVATE_MIL_MEDIUM, ACTIVATE_MIL_SMALL, ACTIVATE_TRADE_MEDIUM, ACTIVATE_TRADE_SMALL, BLANKOBJECT = 647, SOMEBARRELS = 1330, NICEPAV_C = 626, NICEPAV_B = 625, NICEPAV_A = 624, GOODSIES = 1321, BROKENCARTIE = 858, NOVASOCHA = 1279, STRANGETRADE = 1647, ALARIC_THE_GOTH = 223, BR_HIGHERELEVATION, FOR_SPACINGROAD4, BR_BIGGERMAP, BR_MEDIUMMAP, BR_SMALLMAP, BR_TINYMAP, TEREN_D = 25, and 18 more.
>
> Actor areas that are taken: 140 (STRANGETRADE), 142 (MAP_REVEALER), 141 (STRANGETORCH), 143 (MAP_REVEALER), 150 (STRANGETRADE), 152 (MAP_REVEALER), 151 (STRANGETORCH), 153 (MAP_REVEALER), 160 (STRANGETRADE), 162 (MAP_REVEALER), 161 (STRANGETORCH), 163 (MAP_REVEALER), 170 (STRANGETRADE), 172 (MAP_REVEALER), 171 (STRANGETORCH), 173 (MAP_REVEALER), 400 (STABLE), 402 (MAP_REVEALER), 401 (STRANGETORCH), 403 (MAP_REVEALER).
>
> The last lines:
> ```rms
>   terrain_to_place_on ROAD2
>   temp_min_distance_group_placement 4
> }
>
> create_object ARCHERY_RANGE
> {
>   number_of_objects 1
>   number_of_groups 1
>   set_gaia_object_only
>   actor_area_to_place_in 403
>   terrain_to_place_on ROAD2
> }
>
> create_object CYPRESS_TREE
> {
>   number_of_objects 1
>   number_of_groups 3
>   set_gaia_object_only
>   set_loose grouping
>   actor_area_to_place_in 403
>   avoid_actor_area 400
>   temp_min_distance_group_placement 3
>   min_distance_group_placement 1
> }
>
> create_object OLIVE_TREE
> {
>   number_of_objects 1
>   number_of_groups 3
>   set_gaia_object_only
>   set_loose grouping
>   actor_area_to_place_in 403
>   avoid_actor_area 400
>   temp_min_distance_group_placement 4
>   min_distance_group_placement 1
> }
>
> create_object GUARD_TOWER
> {
>   number_of_objects 1
>   number_of_groups 2
>   set_gaia_object_only
>   actor_area_to_place_in 403
>   avoid_actor_area 402
>   temp_min_distance_group_placement 4
> }
> ```
>
> Write chapter 18 of 26, and only that: OBJECTS_GENERATION: 31 objects (MRLEGGO, STABLE, MAP_REVEALER, STRANGETORCH, ROMAN_RUINS, SKELETON and 6 more)
> Close every block that you open.

**Vitruvius:** > *[Map of 6,447 characters, whole in the lesson itself.]*

---

[Next page](great_v1_10.md)
