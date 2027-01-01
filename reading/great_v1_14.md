# Giant maps, chapter by chapter, page 14 of 30

### 197

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Cliffbound, in the African manner, with wall and monastery. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 6 names
> 2. before the first section: 61 names
> 3. before the first section: 142 names
> 4. before the first section: 144 names
> 5. before the first section: 230 names
> 6. before the first section: 165 names
> 7. before the first section: 250 names (TREE_OAK, TREE_PALM, TREE_JUNGLE, TREE_BAMBOO and 246 more); asks for RESOURCE_OBJECTS, UNIT_CONSTANTS
> 8. before the first section: 302 names (BARRACKS, ARCHERY_RANGE, STABLE, SIEGE_WORKSHOP and 298 more); asks for BUILDING_CONSTANTS, DEFENSIVE_STRUCTURES, HOUSE_OBJECTS, DECAYING_OBJECT and 3 more
> 9. PLAYER_SETUP: 12 names (PRELIMINARIES, ESCALATION_MODE, EMPIRE_WARS_MODE, FEUDAL_AGE_START and 4 more); 67 changes to the game with `effect_amount`; asks for PRELIMINARIES, LEGACY_CODE, EMPIRE_WARS, EW_TESTING and 8 more
> 10. PLAYER_SETUP: 18 names (PH_GENERIC_ON, PH_GENERIC_OFF, PH_LAND_ON, PH_LAND_OFF and 14 more); 126 changes to the game with `effect_amount`
> 11. LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION: the lands of the players; 1 other land; hills; cliffs; asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 13 more
> 12. TERRAIN_GENERATION: 78 patches of ground (SPAWN_TERRAIN, MIDDLE_TERRAIN, PLACEHOLDER_TERRAIN, BASE_TERRAIN, BASE_FOREST, BASE_TERRAIN_VARIATION and 3 more); asks for THEME_AMERICAN, THEME_COLD, THEME_AFRICAN, THEME_EASTERN and 6 more
> 13. OBJECTS_GENERATION: remarks and small settings
> 14. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
> 15. OBJECTS_GENERATION: 29 objects (PH_GENERIC_OFF, VILLAGER_BLOCKER, PH_LAND_OFF); asks for PRELIMINARIES, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 7 more
> 16. OBJECTS_GENERATION: 29 objects
> 17. OBJECTS_GENERATION: 22 objects
> 18. OBJECTS_GENERATION: 2 names
> 19. OBJECTS_GENERATION: 17 objects
> 20. OBJECTS_GENERATION: 18 objects
> 21. OBJECTS_GENERATION: 1 name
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
> The script has 68,482 characters so far and stands in <PLAYER_SETUP>. No `if` is open.
>
> Names that exist: PLACEHOLDER_TERRAIN = 64, WATER_A = 1, BASE_TERRAIN = 41, ENABLE_CLIFFS, THEME_AFRICAN, VILLAGER_BLOCKER = 623, LAZY_FEMALE = 851, LAZY_MALE = 1285, LAZY_VILLAGER = 1285, ESCALATION_REVEALER = 1775, REVEALER_REMOVABLE = 201, REVEALER_TEMPORARY = 127, REVEALER_PERMANENT = 0, PH_WATER_OFF = 630, PH_WATER_ON = 604, PH_HYBRID_OFF = 633, PH_HYBRID_ON = 603, PH_COMPOSITE_OFF = 645, PH_COMPOSITE_ON = 602, PH_LAND_OFF = 643, PH_LAND_ON = 601, PH_GENERIC_OFF = 649, PH_GENERIC_ON = 600, CENTRALISE_OBJECT, and 813 more.
>
> The last lines:
> ```rms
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
> 	#const VILLAGER_BLOCKER 623
> 	effect_amount SET_ATTRIBUTE VILLAGER_BLOCKER ATTR_HITPOINTS 0
> ```
>
> Write chapter 11 of 30, and only that: LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION: the lands of the players; 1 other land; hills; cliffs; asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 13 more
> Close every block that you open.

**Vitruvius:** ```rms
<LAND_GENERATION>
	base_terrain BASE_TERRAIN
	enable_waves 0

	create_land
	{
		terrain_type WATER_A
		land_percent 100
		base_size 4
		top_border 24
		left_border 24
		right_border 24
		bottom_border 24
		land_position 50 50
		land_id 420
	}

							
	create_player_lands
	{
		terrain_type PLACEHOLDER_TERRAIN
		number_of_tiles 1200
		base_size 12
		clumping_factor 15
		other_zone_avoidance_distance 2

		if TINY_MAP
			circle_radius 22 1
		elseif SMALL_MAP
			circle_radius 22 1
		elseif MEDIUM_MAP
			circle_radius 23 2
		elseif LARGE_MAP
			circle_radius 24 3
		elseif HUGE_MAP
			circle_radius 25 4
		elseif GIGANTIC_MAP
			circle_radius 26 5
		elseif LUDIKRIS_MAP
			circle_radius 28 6
		endif
	}

<ELEVATION_GENERATION>
			
	create_elevation 1
	{
		enable_balanced_elevation
		base_terrain PLACEHOLDER_TERRAIN

		if 2_PLAYER_GAME
			number_of_tiles 128
			number_of_clumps 64
		elseif 3_PLAYER_GAME
			number_of_tiles 192
			number_of_clumps 96
		elseif 4_PLAYER_GAME
			number_of_tiles 256
			number_of_clumps 128
		elseif 5_PLAYER_GAME
			number_of_tiles 320
			number_of_clumps 160
		elseif 6_PLAYER_GAME
			number_of_tiles 384
			number_of_clumps 192
		elseif 7_PLAYER_GAME
			number_of_tiles 448
			number_of_clumps 224
		elseif 8_PLAYER_GAME
			number_of_tiles 512
			number_of_clumps 256
		endif
	}

<CLIFF_GENERATION>
	if THEME_AFRICAN
		cliff_type CT_DESERT
	elseif THEME_EASTERN
		cliff_type CT_DESERT
	endif

	if ENABLE_CLIFFS
						
		if TINY_MAP
			min_number_of_cliffs 2867
			max_number_of_cliffs 2867
		elseif SMALL_MAP
			min_number_of_cliffs 4301
			max_number_of_cliffs 4301
		elseif MEDIUM_MAP
			min_number_of_cliffs 5734
			max_number_of_cliffs 5734
		elseif LARGE_MAP
			min_number_of_cliffs 8192
			max_number_of_cliffs 8192
		elseif HUGE_MAP
			min_number_of_cliffs 9830
			max_number_of_cliffs 9830
		elseif GIGANTIC_MAP
			min_number_of_cliffs 11878
			max_number_of_cliffs 11878
		elseif LUDIKRIS_MAP
			min_number_of_cliffs 47104
			max_number_of_cliffs 47104
		endif

		min_length_of_cliff 1
		max_length_of_cliff 4
		cliff_curliness 80
		min_distance_cliffs 0
	else
		min_number_of_cliffs 0
		max_number_of_cliffs 0
	endif
```

---

### 198

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Elysium: water, med water and deep water, with goose, horse and transport ship.
>
> Write no script yet. Give the table of contents: 10 numbered lines, in the order of the file. Each names its section, a colon, and what the chapter holds. The names of the map come first, then the sections in the order of the game: PLAYER_SETUP, LAND_GENERATION, ELEVATION_GENERATION, CLIFF_GENERATION, TERRAIN_GENERATION, CONNECTION_GENERATION, OBJECTS_GENERATION. Every player must get a Town Center, villagers and a king for Regicide.

**Vitruvius:** 1. before the first section: 144 names (MAP_BASE_TERRAIN, PLAYER_LAND_TERRAIN, NEUTRAL_LAND_TERRAIN, HILL_TERRAIN and 72 more); asks for DESERT_MAP, SAVANNAH_MAP, TROPICAL_MAP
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

### 199

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Water Wars: dirt2, dirt and med water, with forage, cow and sea tower.
>
> The table of contents:
> 1. before the first section: 12 names
> 2. PLAYER_SETUP: 6 names (ABGAL, AT_PLAYER, AT_COLOR, AT_TEAM and 2 more); 3 changes to the game with `effect_amount`; asks for RND_AVAILABLE
> 3. PLAYER_SETUP: 3 changes to the game with `effect_amount`; asks for DE_AVAILABLE
> 4. LAND_GENERATION: 22 names (50%_A, 50%_B, 25%_A, 25%_B and 18 more); 18 other lands; asks for RND_AVAILABLE, 1_PLAYER_GAME, 25%_A, 25%_B and 22 more
> 5. LAND_GENERATION: 2 names (4v4, 2v2v2v2); the lands of the players; 19 other lands; asks for 50%_A, 50%_B, 3v3, 17%_A and 31 more
> 6. ELEVATION_GENERATION and TERRAIN_GENERATION and CONNECTION_GENERATION and OBJECTS_GENERATION: 10 names (DLC_WETBEACH, SEA_TOWER, JUNK_SHIP, PERCH_FISH and 5 more); hills; 9 patches of ground (WATER, FOREST, DIRT2, MED_WATER, DEEP_WATER); roads; 19 objects (REED_TREE, DLC_COW, TOWN_CENTER, SEA_TOWER, VILLAGER, ABGAL and 7 more); asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 10 more
> 7. OBJECTS_GENERATION: 1 name (ROCK_KOTH); 10 objects (BOAR, DORADO, MARLIN1, MAP_REVEALER, GOLD, OUTLAW and 3 more); asks for NO_CENTER
> 8. OBJECTS_GENERATION: 2 objects (SEA_ROCKS_2, SEA_ROCKS_1); asks for DE_AVAILABLE
> 9. OBJECTS_GENERATION: 2 objects (SHIPWRECK, SHIPWRECK2)
>
> The script has 19,161 characters so far and stands in <LAND_GENERATION>. Still open: `if DE_AVAILABLE`.
>
> Names that exist: ABGAL = 536, 2v2v2v2, 4v4, 2v2v2, 3v3, 12%_H, 12%_G, 12%_F, 12%_E, 12%_D, 12%_C, 12%_B, 12%_A, 17%_F, 17%_E, 17%_D, 17%_C, 17%_B, 17%_A, 25%_D, 25%_C, 25%_B, 25%_A, 50%_B, and 15 more.
>
> The last lines:
> ```rms
> 		endif
> 	else
> 		assign_to AT_TEAM -10 0 0
> 	endif
> }
> endif
>
> else /* no direct placement */
> create_player_lands
> {
> 	terrain_type DIRT2
> 	number_of_tiles 0
> 	base_size 20
> 	if DE_AVAILABLE
> 		if LUDIKRIS_MAP
> 			circle_radius 40 0
> 		elseif GIGANTIC_MAP
> 			circle_radius 39 0
> 		elseif HUGE_MAP
> 			circle_radius 38 0
> 		elseif LARGE_MAP
> 			circle_radius 35 0
> 		else
> 			circle_radius 33 0
> 		endif
> 	elseif TINY_MAP
> 		left_border 3
> 		right_border 3
> 		top_border 3
> 		bottom_border 3
> 		other_zone_avoidance_distance 15
> 	elseif SMALL_MAP
> 		left_border 2
> 		right_border 2
> 		top_border 2
> 		bottom_border 2
> 		other_zone_avoidance_distance 15
> 	elseif MEDIUM_MAP
> 		left_border 2
> 		right_border 2
> 		top_border 2
> 		bottom_border 2
> 		other_zone_avoidance_distance 15
> 	else
> 		left_border 1
> 		right_border 1
> 		top_border 1
> 		bottom_border 1
> 		other_zone_avoidance_distance 15
> 	endif
> }
> endif
>
> create_land
> {
> ```
>
> Write chapter 6 of 9, and only that: ELEVATION_GENERATION and TERRAIN_GENERATION and CONNECTION_GENERATION and OBJECTS_GENERATION: 10 names (DLC_WETBEACH, SEA_TOWER, JUNK_SHIP, PERCH_FISH and 5 more); hills; 9 patches of ground (WATER, FOREST, DIRT2, MED_WATER, DEEP_WATER); roads; 19 objects (REED_TREE, DLC_COW, TOWN_CENTER, SEA_TOWER, VILLAGER, ABGAL and 7 more); asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 10 more
> Close every block that you open.

**Vitruvius:** > *[Map of 7,324 characters, whole in the lesson itself.]*

---

### 200

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Ring Nothing3: leaves, with forage.
>
> The table of contents:
> 1. PLAYER_SETUP and LAND_GENERATION: the lands of the players
> 2. OBJECTS_GENERATION: 1 name (REED_TREE); 30 objects (TOWN_CENTER, VILLAGER, KING, REED_TREE, FORAGE, GOLD and 1 more); asks for REGICIDE
> 3. OBJECTS_GENERATION: 29 objects (STONE, REED_TREE, FORAGE, GOLD)
> 4. OBJECTS_GENERATION: 33 objects (REED_TREE, FORAGE, GOLD, STONE)
>
> The script has 7,048 characters so far and stands in <OBJECTS_GENERATION>. No `if` is open.
>
> Names that exist: REED_TREE = 1350.
>
> The last lines:
> ```rms
> }
> create_object STONE
> {
> 	number_of_objects 9320
> 	set_place_for_every_player
> 	set_gaia_object_only
> 	set_scaling_to_map_size
> 	min_distance_to_players 28
> 	max_distance_to_players 29
> 	set_circular_placement
> 	resource_delta -250
> }
> create_object REED_TREE
> {
> 	number_of_objects 9320
> 	set_place_for_every_player
> 	set_gaia_object_only
> 	set_scaling_to_map_size
> 	min_distance_to_players 29
> 	max_distance_to_players 30
> 	set_circular_placement
> 	resource_delta 50
> }
> create_object FORAGE
> {
> 	number_of_objects 9320
> 	set_place_for_every_player
> 	set_gaia_object_only
> 	set_scaling_to_map_size
> 	min_distance_to_players 30
> 	max_distance_to_players 31
> 	set_circular_placement
> 	resource_delta -25
> }
> create_object GOLD
> {
> 	number_of_objects 9320
> 	set_place_for_every_player
> 	set_gaia_object_only
> 	set_scaling_to_map_size
> 	min_distance_to_players 31
> 	max_distance_to_players 32
> 	set_circular_placement
> 	resource_delta -700
> }
> ```
>
> Write chapter 3 of 4, and only that: OBJECTS_GENERATION: 29 objects (STONE, REED_TREE, FORAGE, GOLD)
> Close every block that you open.

**Vitruvius:** > *[Map of 6,502 characters, whole in the lesson itself.]*

---

### 201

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
> 12. LAND_GENERATION: 79 names (THIN_MOUNTAIN, MEDIUM_MOUNTAIN_A, MEDIUM_MOUNTAIN_B, LARGE_MOUNTAIN_A and 68 more); 1 other land; asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 3 more
> 13. LAND_GENERATION: 14 other lands; asks for THIN_MOUNTAIN
> 14. LAND_GENERATION: 10 other lands; asks for MEDIUM_MOUNTAIN_A
> 15. LAND_GENERATION: 8 other lands
> 16. LAND_GENERATION: 10 other lands; asks for MEDIUM_MOUNTAIN_B
> 17. LAND_GENERATION: 8 other lands (part 2)
> 18. LAND_GENERATION: 10 other lands; asks for LARGE_MOUNTAIN_A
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
> The script has 93,031 characters so far and stands in <LAND_GENERATION>. No `if` is open.
>
> Names that exist: MEDIUM_MOUNTAIN_B, MOUNTAIN_TERRAIN = 32, MOUNTAIN_SIZE_JF, MOUNTAIN_SIZE_JE, MOUNTAIN_SIZE_JD, MOUNTAIN_SIZE_JC, MOUNTAIN_SIZE_JB, MOUNTAIN_SIZE_JA, MOUNTAIN_SIZE_IF, MOUNTAIN_SIZE_IE, MOUNTAIN_SIZE_ID, MOUNTAIN_SIZE_IC, MOUNTAIN_SIZE_IB, MOUNTAIN_SIZE_IA, MOUNTAIN_SIZE_HF, MOUNTAIN_SIZE_HE, MOUNTAIN_SIZE_HD, MOUNTAIN_SIZE_HC, MOUNTAIN_SIZE_HB, MOUNTAIN_SIZE_HA, MOUNTAIN_SIZE_GF, MOUNTAIN_SIZE_GE, MOUNTAIN_SIZE_GD, MOUNTAIN_SIZE_GC, and 879 more.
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
> 			land_position rnd(45,48) 20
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
> 			land_position rnd(45,48) 98
> 			land_id 500
> 		}
> 	endif
> ```
>
> Write chapter 16 of 78, and only that: LAND_GENERATION: 10 other lands; asks for MEDIUM_MOUNTAIN_B
> Close every block that you open.

**Vitruvius:** > *[Map of 6,548 characters, whole in the lesson itself.]*

---

### 202

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Mountain Pass: snow strong, snow and snow light. It should also work as Empire Wars.
>
> Write no script yet. Give the table of contents: 7 numbered lines, in the order of the file. Each names its section, a colon, and what the chapter holds. The names of the map come first, then the sections in the order of the game: PLAYER_SETUP, LAND_GENERATION, ELEVATION_GENERATION, CLIFF_GENERATION, TERRAIN_GENERATION, CONNECTION_GENERATION, OBJECTS_GENERATION. Every player must get a Town Center, villagers and a king for Regicide.

**Vitruvius:** 1. PLAYER_SETUP and LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION: 63 names (MAPSCALE_MODIFIER, STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, BEACH_TERRAIN and 30 more); 1 change to the game with `effect_amount`; 9 other lands; hills; asks for OVERWRITES, MAP_CONSTANTS, CONFINED_SETUP, 1_PLAYER_GAME and 15 more
2. TERRAIN_GENERATION and CONNECTION_GENERATION: 31 patches of ground (SNOW_STRONG, SNOW, SNOW_LIGHT, SPAWN_TERRAIN, MOUNTAIN_FOREST, SPAWN_FOREST and 3 more); roads
3. OBJECTS_GENERATION: 12 names (RESOURCE_SPACING_DEFAULT, RESOURCE_SPACING_FAR, RESOURCE_RESTRICTION, PRELIMINARIES and 8 more); 9 objects (PLACEHOLDER_GENERIC, TREE_PINE); asks for TERRAIN_DEBUGGING, PRELIMINARIES, NOMAD_START, DEATH_MATCH and 1 more
4. OBJECTS_GENERATION: 4 objects (FORAGE_BUSH, PLACEHOLDER_GENERIC, GOLD); asks for INFINITE_RESOURCES
5. OBJECTS_GENERATION: 4 objects (GOLD, PLACEHOLDER_GENERIC, STONE)
6. OBJECTS_GENERATION: 3 objects (STONE, PLACEHOLDER_GENERIC, HERDABLE_B)
7. OBJECTS_GENERATION: 4 names (PREDATOR_GROUPS, RELIC_TYPE_UNRESTRICTED, EXTRA_STUFF, AESTHETICS); 3 objects (HUNTABLE_SMALL_B, HUNTABLE_B, LUREABLE_B); asks for DEATH_MATCH, EXTRA_STUFF, EMPIRE_WARS_MODE, ESCALATION_MODE and 1 more

---

### 203

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Elysium Nomad: water, med water and deep water, with goose, horse and transport ship.
>
> The table of contents:
> 1. before the first section: 145 names
> 2. before the first section: 154 names
> 3. before the first section: 155 names
> 4. before the first section: 175 names (PLAYER_BOAR, PLAYER_SHEEP, PLAYER_DEER, NEUTRAL_BOAR and 72 more); asks for ASIAN_MAP
> 5. PLAYER_SETUP and LAND_GENERATION and ELEVATION_GENERATION: 17 names (TOO_MANY_PLAYERS); 1 change to the game with `effect_amount`; the lands of the players; 9 other lands; hills; asks for NOMAD_VERSION, 8_PLAYER_GAME, TINY_MAP, SMALL_MAP and 9 more
> 6. TERRAIN_GENERATION: 41 patches of ground (SWAMP_TERRAIN, SWAMP_LAYER_1, HILL_TERRAIN, HILL_MED_LAYER, HILL_TOP_LAYER, PLAYER_LAND_FOREST and 21 more); asks for DESERT_MAP, SAVANNAH_MAP, TROPICAL_MAP, FROZEN_MAP and 2 more
> 7. CONNECTION_GENERATION and OBJECTS_GENERATION: roads; 16 objects (SWAMP_FILLER_TREE, REED_TREE, VILLAGER, HORSE, KING, TRANSPORT_SHIP and 3 more); asks for FROZEN_MAP, DESERT_MAP, SAVANNAH_MAP, TROPICAL_MAP and 9 more
> 8. OBJECTS_GENERATION: 20 objects (COMMON_FORAGE, GOLD, STONE, DLC_PIG, PLAYER_BOAR, PLAYER_SHEEP and 8 more); asks for NOMAD_VERSION
> 9. OBJECTS_GENERATION: 26 objects (STONE, GOLD, HILL_SHEEP, HILL_DEER, HILL_PREDATOR, HILL_TREE and 17 more); asks for NOMAD_VERSION
> 10. OBJECTS_GENERATION: 18 objects (SWAMP_FORAGE, ONGRID_PLACEHOLDER_1, DLC_GOOSE, BOAR, SWAMP_PREDATOR, SWAMP_FOREST_UPGRADE and 9 more); asks for NOMAD_VERSION
>
> The script has 45,114 characters so far and stands in <OBJECTS_GENERATION>. No `if` is open.
>
> Names that exist: NEUTRAL_PREDATOR = 126, NEUTRAL_DEER = 65, NEUTRAL_SHEEP = 594, NEUTRAL_BOAR = 822, PLAYER_DEER = 65, PLAYER_SHEEP = 594, PLAYER_BOAR = 48, COMMON_FORAGE = 59, COMMON_STRAGGELR_C = 1717, COMMON_STRAGGELR_B = 350, COMMON_STRAGGELR_A = 349, PLAYER_LAND_TERRAIN = 12, MAP_BASE_TERRAIN = 9, NOMAD_VERSION, TOO_MANY_PLAYERS, ONGRID_PLACEHOLDER_1 = 278, REED_TREE = 1350, REED_SHALLOWS = 90, BEACH_WHITE = 53, SWAMP_FOREST = 55, SWAMP_TERRAIN = 54, RIVER_TERRAIN = 58, LAKE_TERRAIN = 1, BIRD_TYPE_E = 1305, and 62 more.
>
> Actor areas that are taken: 1 (VILLAGER), 2 (HORSE), 3 (KING).
>
> The last lines:
> ```rms
> 		create_object CASTLE {
> 			set_place_for_every_player
> 			min_distance_to_players 9
> 			max_distance_to_players 11
> 			set_circular_placement
> 			min_distance_group_placement 2
> 		}
> 	endif
> 	create_object TRANSPORT_SHIP {
> 		set_place_for_every_player
> 		terrain_to_place_on DEEP_WATER
> 		min_distance_group_placement 1
> 		ignore_terrain_restrictions
> 		find_closest
> 	}
> endif
>
> create_object RELIC {
> 	min_distance_group_placement 1
> 	temp_min_distance_group_placement 25
> 	min_distance_to_players 25
> 	set_circular_placement
> 	if TINY_MAP
> 		number_of_objects rnd(5,7)
> 	elseif SMALL_MAP
> 		number_of_objects rnd(6,8)
> 	elseif MEDIUM_MAP
> 		number_of_objects rnd(7,9)
> 	elseif LARGE_MAP
> 		number_of_objects rnd(8,10)
> 	elseif HUGE_MAP
> 		number_of_objects rnd(9,11)
> 	elseif GIGANTIC_MAP
> 		number_of_objects rnd(10,14)
> 	elseif LUDIKRIS_MAP
> 		number_of_objects rnd(20,30)
> 		temp_min_distance_group_placement 49
> 	endif
> }
> ```
>
> Write chapter 8 of 10, and only that: OBJECTS_GENERATION: 20 objects (COMMON_FORAGE, GOLD, STONE, DLC_PIG, PLAYER_BOAR, PLAYER_SHEEP and 8 more); asks for NOMAD_VERSION
> Close every block that you open.

**Vitruvius:** > *[Map of 5,591 characters, whole in the lesson itself.]*

---

### 204

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Marketplace: snow light, with wall, monastery and market. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 4 names
> 2. before the first section: 44 names
> 3. before the first section: 146 names (WATER_A, WATER_B, WATER_C, TERRAIN_SHALLOWS and 48 more); asks for THEME_CONSTANTS, THEME_CUSTOM, THEME_EUROPEAN, TWO_A and 13 more
> 4. before the first section: 147 names (WATER_C, TERRAIN_SHALLOWS, TERRAIN_RESTRICT, TERRAIN_ROAD and 23 more); asks for TWO_A, TWO_B, THREE_A, THREE_B and 10 more
> 5. before the first section: 143 names (HERDABLE_A, HERDABLE_B, UNGULATE_A, UNGULATE_B and 23 more); asks for SIX_A, SIX_B, SIX_C, SIX_D and 10 more
> 6. before the first section: 138 names (NOMAD_SCOUT, WILDLIFE, WATER_A, WATER_B and 24 more); asks for THREE_A, THREE_B, THREE_C, THEME_MANGROVE and 10 more
> 7. before the first section: 164 names (ORIGIN_PLACEHOLDER, PLACEHOLDER_TERRAIN, PLACEHOLDER_FOREST, REPLACE_A and 159 more); asks for CUSTOM_CONSTANTS, SECURE_FOREST, TERRAIN_CONSTANTS, WILD_ANIMALS
> 8. before the first section: 250 names (TREE_OAK, TREE_PALM, TREE_JUNGLE, TREE_BAMBOO and 246 more); asks for RESOURCE_OBJECTS, UNIT_CONSTANTS
> 9. before the first section: 301 names (BARRACKS, ARCHERY_RANGE, STABLE, SIEGE_WORKSHOP and 297 more); asks for BUILDING_CONSTANTS, DEFENSIVE_STRUCTURES, HOUSE_OBJECTS, DECAYING_OBJECT and 3 more
> 10. PLAYER_SETUP: 8 names (PRELIMINARIES, EMPIRE_WARS, FEUDAL_AGE_START, NOMAD_START and 2 more); 105 changes to the game with `effect_amount`; asks for PRELIMINARIES, LEGACY_CODE, EW_TESTING, NOMAD_MAP and 5 more
> 11. PLAYER_SETUP: 16 names (PH_GENERIC_ON, PH_GENERIC_OFF, PH_LAND_ON, PH_LAND_OFF and 12 more); 84 changes to the game with `effect_amount`
> 12. LAND_GENERATION and ELEVATION_GENERATION: the lands of the players
> 13. TERRAIN_GENERATION: 64 patches of ground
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
> The script has 28,759 characters so far and stands in no section yet. No `if` is open.
>
> Names that exist: CUSTOM_CONSTANTS, INDICATOR_PLANT, COMBINE_UNGULATE, INDICATOR_SKELETON, FAT_HERDABLE, WILDLIFE = 835, NOMAD_SCOUT = 1606, BIRD_B = 1056, BIRD_A = 96, AQUATIC_B = 456, AQUATIC_A = 457, NERITIC_A = 69, PREDATOR_B = 126, PREDATOR_A = 486, INDICATOR_GRASS, LUREABLE_B = 48, LUREABLE_A = 48, UNGULATE_B = 1239, UNGULATE_A = 65, HERDABLE_B = 1243, HERDABLE_A = 1245, SHRUB = 59, O_STRAGGLER = 1248, S_STRAGGLER = 1248, and 63 more.
>
> The last lines:
> ```rms
> 		#define INDICATOR_GRASS
>
> 		if TWO_A
> 			#const PREDATOR_A 126 /* Wolf */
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
> 	endif
> endif
> #define CUSTOM_CONSTANTS
> ```
>
> Write chapter 7 of 28, and only that: before the first section: 164 names (ORIGIN_PLACEHOLDER, PLACEHOLDER_TERRAIN, PLACEHOLDER_FOREST, REPLACE_A and 159 more); asks for CUSTOM_CONSTANTS, SECURE_FOREST, TERRAIN_CONSTANTS, WILD_ANIMALS
> Close every block that you open.

**Vitruvius:** > *[Map of 5,543 characters, whole in the lesson itself.]*

---

### 205

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Lake Nomad: shallow, water and deep water, with transport ship and fishing ship.
>
> Write no script yet. Give the table of contents: 6 numbered lines, in the order of the file. Each names its section, a colon, and what the chapter holds. The names of the map come first, then the sections in the order of the game: PLAYER_SETUP, LAND_GENERATION, ELEVATION_GENERATION, CLIFF_GENERATION, TERRAIN_GENERATION, CONNECTION_GENERATION, OBJECTS_GENERATION. Every player must get a Town Center, villagers and a king for Regicide.

**Vitruvius:** 1. before the first section: 10 names (DLC, DLC_NO_WK, WOLOLOKINGDOMS, HD_EDITION_DLC and 4 more); asks for DE_AVAILABLE, DLC_TIGER, UP_EXTENSION, DLC_COW and 1 more
2. before the first section: 183 names (PRIMARY_LAND_TYPE, SECONDARY_LAND_TYPE, TERTIARY_LAND_TYPE, QUATERNARY_LAND_TYPE and 25 more); asks for TEMPERATE_BIOME, WOLOLOKINGDOMS, DE_AVAILABLE, HIGHLAND_BIOME and 8 more
3. before the first section: 104 names (BERRY_TYPE, SHEEP_TYPE, BOAR_TYPE, DEER_TYPE and 6 more); asks for TEMPERATE_ANIMALS, DLC, DE_AVAILABLE, SNOW_ANIMALS and 2 more
4. PLAYER_SETUP: 82 names (FISH_TYPE, SECONDARY_FISH_TYPE, SHORE_FISH_TYPE, DEEP_FISH_TYPE and 10 more); asks for DLC, DE_AVAILABLE, TROPICAL_ANIMALS, SAVANNAH_ANIMALS and 6 more
5. LAND_GENERATION and ELEVATION_GENERATION and TERRAIN_GENERATION and CONNECTION_GENERATION: 1 name (BEACH_ICY); the lands of the players; 13 other lands; 16 patches of ground (ISLAND_LAND_TYPE, PRIMARY_FOREST_TYPE, SECONDARY_LAND_TYPE, SECONDARY_FOREST_TYPE, TERTIARY_FOREST_TYPE, TERTIARY_LAND_TYPE and 5 more); roads; asks for SINGLE_PLAYER_VERSION, SNOWY_BIOME, SAVANNAH_BIOME, JUNGLE_BIOME and 1 more
6. OBJECTS_GENERATION: 28 objects (KING, VILLAGER, TRANSPORT_SHIP, FISHING_SHIP, RELIC, BERRY_TYPE and 13 more); asks for REGICIDE, SINGLE_PLAYER_VERSION, TINY_MAP, SMALL_MAP and 3 more

---

### 206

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
> 8. TERRAIN_GENERATION: 17 patches of ground
> 9. TERRAIN_GENERATION: asks for FROZEN_MAP
> 10. OBJECTS_GENERATION: 2 names
>
> The script has 11,607 characters so far and stands in <LAND_GENERATION>. No `if` is open.
>
> Names that exist: SWAMP_SHALLOW = 111, ICE_CROSSING = 26, ICE_BEACH = 37, OUTER_TERRAIN = 23, LARGE_HUNT = 48, SMALL_HUNT = 1239, BIG_FISH2 = 455, BIG_FISH = 455, BIRD = 1028, HERDABLE = 1060, TERRAIN_BLOCKER = 1613, FROZEN_MAP, SAVANNAHLAND, DIRTLAND, DRYLAND, FROZEN_MAP_CHANCE, MAINLAND = 76, GIGANTIC_MAP.
>
> The last lines:
> ```rms
> create_land {	terrain_type MED_WATER	base_size 4	number_of_tiles 1	land_position 	99	41	clumping_factor 40 }
> create_land {	terrain_type MED_WATER	base_size 4	number_of_tiles 1	land_position 	98	40	clumping_factor 40 }
> create_land {	terrain_type MED_WATER	base_size 4	number_of_tiles 1	land_position 	98	38	clumping_factor 40 }
> create_land {	terrain_type MED_WATER	base_size 4	number_of_tiles 1	land_position 	98	36	clumping_factor 40 }
> create_land {	terrain_type MED_WATER	base_size 5	number_of_tiles 1	land_position 	98	35	clumping_factor 40 }
> create_land {	terrain_type MED_WATER	base_size 5	number_of_tiles 1	land_position 	98	33	clumping_factor 40 }
> create_land {	terrain_type MED_WATER	base_size 5	number_of_tiles 1	land_position 	97	32	clumping_factor 40 }
> create_land {	terrain_type MED_WATER	base_size 5	number_of_tiles 1	land_position 	97	30	clumping_factor 40 }
> ```
>
> Write chapter 3 of 10, and only that: LAND_GENERATION: 60 other lands
> Close every block that you open.

**Vitruvius:** > *[Map of 6,501 characters, whole in the lesson itself.]*

---

### 207

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Bogland. It should also work as Empire Wars.
>
> The table of contents:
> 1. PLAYER_SETUP: 147 names (MAPSCALE_MODIFIER, STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, BEACH_TERRAIN and 34 more); 15 changes to the game with `effect_amount`; asks for OVERWRITES, MAP_CONSTANTS, AFROTROPICAL_TROPICAL, NEARCTIC_TEMPERATE and 4 more
> 2. LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION: 36 names (GENERATE_LAND_1, GENERATE_LAND_2, GENERATE_LAND_3, GENERATE_LAND_4 and 4 more); 9 other lands; hills; asks for MAPSIZE_MINI, MAPSIZE_TINY, MAPSIZE_SMALL, MAPSIZE_MEDIUM and 26 more
> 3. TERRAIN_GENERATION: 42 patches of ground (OUTSIDE_FOREST, SPAWN_TERRAIN, OUTSIDE_TERRAIN_BLEND, SPAWN_FOREST_EDGE, SPAWN_FOREST, SPAWN_FOREST_VARIATION and 5 more); asks for SPARSE_FOREST
> 4. CONNECTION_GENERATION: roads
> 5. OBJECTS_GENERATION: 2 names (PRELIMINARIES, REGICIDE_SAFE); 16 objects (TREE_FOREST, TREE_FOREST_EDGE, TREE_FOREST_VARIATION); asks for TERRAIN_DEBUGGING, PRELIMINARIES, NOMAD_START, DEATH_MATCH and 1 more
> 6. OBJECTS_GENERATION: 4 objects (FORAGE_BUSH, PLACEHOLDER_GENERIC, GOLD); asks for INFINITE_RESOURCES
> 7. OBJECTS_GENERATION: 5 objects (STONE, PLACEHOLDER_GENERIC, HERDABLE_B, HUNTABLE_SMALL_B)
> 8. OBJECTS_GENERATION: 4 names (RELIC_DISTANCE, RELIC_TYPE_UNRESTRICTED, EXTRA_STUFF, AESTHETICS); 4 objects (HUNTABLE_SMALL_B, HUNTABLE_B, LUREABLE_B); asks for DEATH_MATCH, EXTRA_STUFF, EMPIRE_WARS_MODE, ESCALATION_MODE and 1 more
>
> The script has 17,892 characters so far and stands in <CONNECTION_GENERATION>. No `if` is open.
>
> Names that exist: TREE_FOREST_VARIATION = 414, TREE_FOREST_EDGE = 1053, TREE_FOREST = 1146, SPAWN_FOREST_VARIATION = 110, SPAWN_FOREST_EDGE = 19, SPAWN_FOREST = 10, GENERATE_LAND_8, GENERATE_LAND_7, GENERATE_LAND_6, GENERATE_LAND_5, GENERATE_LAND_4, GENERATE_LAND_3, GENERATE_LAND_2, GENERATE_LAND_1, CONFINED_INCREASE = 1, WATER_POND, OUTSIDE_FOREST_VARIATION = 101, OUTSIDE_FOREST = 55, OUTSIDE_TERRAIN_BLEND = 101, OUTSIDE_TERRAIN = 4, RESTRICTIVE_TERRAIN = 101, BASE_TERRAIN = 101, BASE_FOREST_VARIATION = 48, BASE_FOREST = 50, and 22 more.
>
> The last lines:
> ```rms
> 	create_terrain SPAWN_TERRAIN { base_terrain SPAWN_FOREST land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
> 	create_terrain SPAWN_TERRAIN { base_terrain SPAWN_FOREST_EDGE land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
> 	create_terrain SPAWN_TERRAIN { base_terrain SPAWN_FOREST_VARIATION land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
>
> <CONNECTION_GENERATION>
> 	create_connect_all_players_land
> 	{
> 		replace_terrain WATER_SHALLOW SHALLOWS
> 		replace_terrain WATER_MEDIUM SHALLOWS
> 		replace_terrain WATER_DEEP SHALLOWS
>
> 		terrain_cost BASE_TERRAIN 1
> 		terrain_cost WATER_SHALLOW 2
> 		terrain_cost WATER_MEDIUM 3
> 		terrain_cost WATER_DEEP 4
>
> 		terrain_size WATER_SHALLOW 1 0
> 		terrain_size WATER_MEDIUM 1 0
> 		terrain_size WATER_DEEP 1 0
> 	}
> ```
>
> Write chapter 5 of 8, and only that: OBJECTS_GENERATION: 2 names (PRELIMINARIES, REGICIDE_SAFE); 16 objects (TREE_FOREST, TREE_FOREST_EDGE, TREE_FOREST_VARIATION); asks for TERRAIN_DEBUGGING, PRELIMINARIES, NOMAD_START, DEATH_MATCH and 1 more
> Close every block that you open.

**Vitruvius:** > *[Map of 3,696 characters, whole in the lesson itself.]*

---

### 208

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Fallof Axum: desert, road2 and road, with siege workshop, skeleton and shotelwarrior.
>
> The table of contents:
> 1. PLAYER_SETUP: remarks and small settings
> 2. LAND_GENERATION: 1 name
> 3. LAND_GENERATION: 5 names (AXUMLARGERMAP); 29 other lands; asks for MAPSIZE_NORMAL, MAPSIZE_LARGE, MAPSIZE_HUGE, MAPSIZE_GIANT and 2 more
> 4. TERRAIN_GENERATION: 51 patches of ground (DLC_DIRT4, DLC_DESERTGRAVEL, DLC_ACACIAFOREST, DLC_QUICKSAND, DLC_CRACKED, DESERT and 7 more); asks for MAPSIZE_MINI, MAPSIZE_TINY, MAPSIZE_SMALL, MAPSIZE_MEDIUM and 5 more
> 5. ELEVATION_GENERATION and OBJECTS_GENERATION: 28 names (MRNEVSKI, MRBOYAR, MRFRANCISCO, MRGONZALO and 24 more); hills; 26 objects (KING, MSYODIT, MRYEKUNO, BLANKOBJECT, STONE_WALL, CENTRALBUILDING and 9 more); asks for MAPSIZE_MINI, MAPSIZE_TINY, MAPSIZE_SMALL, MAPSIZE_MEDIUM and 7 more
> 6. OBJECTS_GENERATION: 33 objects (BAOBAB_TREE, ACACIA_TREE, MAP_REVEALER, DLC_STELAE_C, STRANGETRADE, SIEGE_WORKSHOP and 5 more); asks for STRANGEROOM, MAPSIZE_TINY, MAPSIZE_SMALL
> 7. OBJECTS_GENERATION: 32 objects (DLC_SHOTELWARRIOR, BAOBAB_TREE, ACACIA_TREE, MAP_REVEALER, DLC_STELAE_C, STRANGETRADE and 5 more); asks for STRANGEROOM, MAPSIZE_TINY, MAPSIZE_SMALL
> 8. OBJECTS_GENERATION: 32 objects (GOODSIES, SOMEBARRELS, DLC_SHOTELWARRIOR, BAOBAB_TREE, ACACIA_TREE, MAP_REVEALER and 5 more); asks for STRANGEROOM, MAPSIZE_TINY, MAPSIZE_SMALL
> 9. OBJECTS_GENERATION: 32 objects (SKELETON, MRTORCH, GOODSIES, SOMEBARRELS, DLC_SHOTELWARRIOR, BAOBAB_TREE and 5 more); asks for STRANGEROOM
> 10. OBJECTS_GENERATION: 32 objects (SIEGE_WORKSHOP, MAP_REVEALER, SKELETON, MRTORCH, GOODSIES, SOMEBARRELS and 5 more); asks for STRANGEROOM
> 11. OBJECTS_GENERATION: 10 names (AXUM_8OUTSIDE, AXUM_12MEDIUM, AXUM_12OUTSIDE, AXUM_12FAR and 1 more); 28 objects (MAP_REVEALER, STRANGETRADE, SIEGE_WORKSHOP, SKELETON, MRTORCH, GOODSIES and 5 more); asks for STRANGEROOM, MAPSIZE_MINI, MAPSIZE_TINY, MAPSIZE_SMALL and 6 more
> 12. OBJECTS_GENERATION: 10 names
> 13. OBJECTS_GENERATION: 15 objects
>
> The script has 36,871 characters so far and stands in <OBJECTS_GENERATION>. No `if` is open.
>
> Names that exist: STRANGEROOM, ECOCAMPTERRAIN = 46, SOMEBARRELS = 1330, GOODSIES = 1321, MRTORCH = 1377, STRANGETRADE = 1647, BAOBAB_TREE = 1052, ACACIA_TREE = 1063, CENTRALBUILDING = 1378, BLANKOBJECT = 647, PEKNASOCHA = 1279, NICEPAV_C = 626, NICEPAV_B = 625, NICEPAV_A = 624, BROKENCARTIE = 1094, NOVASOCHA = 1279, GUARD_BATTLEELEPHANT = 1132, GUARD_KARAMBIT = 1123, GUARD_AMAZONARCHER = 850, GUARD_AMAZONWARRIOR = 825, MRJAYAVIRA = 1164, MRGAJAH = 1157, MRYEKUNO = 1064, MSYODIT = 1066, and 6 more.
>
> Actor areas that are taken: 23 (MAP_REVEALER), 21 (DLC_STELAE_C), 24 (MAP_REVEALER), 27 (MAP_REVEALER), 25 (MAP_REVEALER), 3373 (MAP_REVEALER), 30 (MAP_REVEALER), 32 (MAP_REVEALER), 33 (MAP_REVEALER), 31 (DLC_STELAE_C), 34 (MAP_REVEALER), 37 (MAP_REVEALER), 35 (MAP_REVEALER), 40 (MAP_REVEALER), 42 (MAP_REVEALER), 43 (MAP_REVEALER), 41 (DLC_STELAE_C), 44 (MAP_REVEALER), 47 (MAP_REVEALER), 45 (MAP_REVEALER).
>
> The last lines:
> ```rms
>   actor_area_to_place_in 42
>   avoid_actor_area 43
> /*  min_distance_group_placement 3 */
>   actor_area 3373
>   actor_area_radius 5
> }
>
> create_object SKELETON
> {
>   number_of_objects 1
>   number_of_groups 5
>   set_gaia_object_only
>   actor_area_to_place_in 43
>   temp_min_distance_group_placement 2
>   avoid_actor_area 3373
> }
>
> create_object MRTORCH
> {
>   number_of_objects 1
>   set_gaia_object_only
>   set_loose grouping
>   actor_area_to_place_in 43
>   avoid_actor_area 46
>   min_distance_group_placement 1
>   avoid_actor_area 3373
> }
>
> create_object GOODSIES
> {
>   number_of_objects 1
>   number_of_groups 1
>   set_gaia_object_only
>   actor_area_to_place_in 45
>   temp_min_distance_group_placement 1
>   avoid_actor_area 3373
> }
>
> create_object SOMEBARRELS
> {
>   number_of_objects 1
>   number_of_groups 1
>   set_gaia_object_only
>   actor_area_to_place_in 45
>   temp_min_distance_group_placement 1
>   avoid_actor_area 3373
> }
> ```
>
> Write chapter 7 of 13, and only that: OBJECTS_GENERATION: 32 objects (DLC_SHOTELWARRIOR, BAOBAB_TREE, ACACIA_TREE, MAP_REVEALER, DLC_STELAE_C, STRANGETRADE and 5 more); asks for STRANGEROOM, MAPSIZE_TINY, MAPSIZE_SMALL
> Close every block that you open.

**Vitruvius:** > *[Map of 6,490 characters, whole in the lesson itself.]*

---

### 209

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
> 8. before the first section: 250 names
> 9. before the first section: 301 names
> 10. PLAYER_SETUP: 15 names
> 11. PLAYER_SETUP: 17 names
> 12. LAND_GENERATION and ELEVATION_GENERATION: the lands of the players
> 13. TERRAIN_GENERATION: 3 names
> 14. TERRAIN_GENERATION: 45 names
> 15. TERRAIN_GENERATION: 48 patches of ground
> 16. TERRAIN_GENERATION: 9 patches of ground
> 17. TERRAIN_GENERATION: 54 patches of ground
> 18. TERRAIN_GENERATION: 64 patches of ground
> 19. CONNECTION_GENERATION: roads
> 20. OBJECTS_GENERATION: remarks and small settings
> 21. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
> 22. OBJECTS_GENERATION: 24 objects
> 23. OBJECTS_GENERATION: 47 objects (PH_GENERIC_OFF, EW_REVEALER); asks for EW_DARK
> 24. OBJECTS_GENERATION: 19 objects (PH_GENERIC_ON, PH_GENERIC_OFF, WALL, CORNER_PIECE, PH_LAND_ON, PH_LAND_OFF and 1 more); asks for CENTRALISE_OBJECT, NOMAD_START, EMPIRE_WARS, REGICIDE and 9 more
> 25. OBJECTS_GENERATION: 6 names (GENERATE_HUT_A, GENERATE_HUT_B, GENERATE_HUT_C, GENERATE_HUT_D and 2 more); 20 objects (PH_GENERIC_ON, S_STRAGGLER, AFRICANHUT_A, AFRICANHUT_B, AFRICANHUT_D, AFRICANHUT_E and 5 more); asks for DEATH_MATCH, INFINITE_RESOURCES, EW_FEUDAL, EMPIRE_WARS and 8 more
> 26. OBJECTS_GENERATION: 12 objects (PH_GENERIC_OFF, STONE, GOLD); asks for CLOSE_PROXIMITY, DEBUG_MODE, EW_FEUDAL
> 27. OBJECTS_GENERATION: 11 objects (PH_GENERIC_OFF, STONE, GOLD); asks for CLOSE_PROXIMITY, DEBUG_MODE, EW_FEUDAL
> 28. OBJECTS_GENERATION: 4 names (SYMBIOSIS_A, SYMBIOSIS_B, SYMBIOSIS_C, SYMBIOSIS_D); 30 objects (PH_GENERIC_OFF, PH_GENERIC_ON, HERDABLE_A, LUREABLE_A, UNGULATE_B, UNGULATE_A); asks for DEATH_MATCH, INFINITE_RESOURCES, EMPIRE_WARS, DEBUG_MODE and 13 more
> 29. OBJECTS_GENERATION: 11 objects (PREDATOR_A, O_STRAGGLER, RELIC, GOLD, STONE, NERITIC_A and 1 more); asks for DEATH_MATCH, NOMAD_START, LEGACY_RELICS, TINY_MAP and 8 more
> 30. OBJECTS_GENERATION: 1 name (EXTRA_STUFF); 2 objects (TREE_REEDS)
> 31. OBJECTS_GENERATION: 12 names (LM_A, LF_A, LM_B, LF_B and 8 more); 21 objects (LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF, VILLAGER, PH_COMPOSITE_OFF, HOUSE); asks for EXTRA_STUFF, EMPIRE_WARS, CENTRALISE_OBJECT, LM_A and 13 more
> 32. OBJECTS_GENERATION: 12 objects
> 33. OBJECTS_GENERATION: 9 objects
> 34. OBJECTS_GENERATION: 1 name
> 35. OBJECTS_GENERATION: 4 objects
>
> The script has 147,106 characters so far and stands in <OBJECTS_GENERATION>. Still open: `the else of TERRAIN_DEBUGGING`, then `the else of INFINITE_RESOURCES`.
>
> Names that exist: PH_GENERIC_OFF = 649, EW_FEUDAL, FLAG_A = 600, CLOSE_PROXIMITY, GENERATE_HUT_F, GENERATE_HUT_E, GENERATE_HUT_D, GENERATE_HUT_C, GENERATE_HUT_B, GENERATE_HUT_A, INVALID_FOREST, VALID_FOREST, EIGHT_GENERATION, SEVEN_GENERATION, SIX_GENERATION, FIVE_GENERATION, FOUR_GENERATION, THREE_GENERATION, TWO_GENERATION, ONE_GENERATION, AVOID_SPAWN_SPECIFIC, ENABLE_AVOIDANCE, DYNAMIC_SIZE, CORNER_PIECE = 1093, and 824 more.
>
> Actor areas that are taken: 10 (S_STRAGGLER), 11 (S_STRAGGLER), 5 (AFRICANHUT_G), 5000 (PH_GENERIC_OFF), 70 (SHRUB), 702 (PH_GENERIC_OFF), 700 (PH_GENERIC_OFF), 701 (PH_GENERIC_OFF), 80 (GOLD), 802 (PH_GENERIC_OFF), 800 (PH_GENERIC_OFF), 801 (PH_GENERIC_OFF), 90 (STONE), 902 (PH_GENERIC_OFF), 900 (PH_GENERIC_OFF), 901 (PH_GENERIC_OFF), 81 (GOLD), 812 (PH_GENERIC_OFF), 810 (PH_GENERIC_OFF), 811 (PH_GENERIC_OFF).
>
> The last lines:
> ```rms
> 					set_gaia_object_only
> 					number_of_objects 32
>
> 					actor_area 812
> 					actor_area_radius 2
> 					actor_area_to_place_in 81
> 				}
>
> 				create_object PH_GENERIC_OFF /* Default Secondary Gold Spacer */
> 				{
> 					set_place_for_every_player
> 					set_gaia_object_only
> 					number_of_objects 32
>
> 					actor_area 810
> 					actor_area_radius 8
> 					actor_area_to_place_in 81
> 				}
>
> 				create_object PH_GENERIC_OFF /* Far Secondary Gold Spacer */
> 				{
> 					set_place_for_every_player
> 					set_gaia_object_only
> 					number_of_objects 32
>
> 					actor_area 811
> 					actor_area_radius 18
> 					actor_area_to_place_in 81
> 				}
> 			else
> 				create_object PH_GENERIC_OFF /* RM Far Secondary Gold Spacer */
> 				{
> 					set_place_for_every_player
> 					set_gaia_object_only
> 					number_of_objects 128
>
> 					actor_area 811
> 					actor_area_radius 10
> 					actor_area_to_place_in 81
> 				}
> 			endif
> ```
>
> Write chapter 27 of 35, and only that: OBJECTS_GENERATION: 11 objects (PH_GENERIC_OFF, STONE, GOLD); asks for CLOSE_PROXIMITY, DEBUG_MODE, EW_FEUDAL
> Close every block that you open.

**Vitruvius:** > *[Map of 4,807 characters, whole in the lesson itself.]*

> **They ask:** This chapter cannot be joined yet:
> - a block `{ }` or a lot `start_random` is left open at the end: the chapter was cut off or not closed
>
> Write the whole chapter again, mended.

**Vitruvius:** > *[Map of 4,808 characters, whole in the lesson itself.]*

---

### 210

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Random River: water and med water, with salmon. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 80 names (FOREST_A, STRAGGLER_A, FOREST_B, STRAGGLER_B and 16 more); asks for TEMPERATE_BIOME, AUTMUMN_BIOME, MEDITERANEAN_BIOME, JUNGLE_BIOME and 4 more
> 2. PLAYER_SETUP: 96 names (BERRY_TYPE, SHEEP_TYPE, BOAR_TYPE, DEER_TYPE and 8 more); asks for TEMPERATE_ANIMALS, JUNGLE_ANIMALS, ARID_ANIMALS, ALPINE_ANIMALS
> 3. LAND_GENERATION and ELEVATION_GENERATION and TERRAIN_GENERATION: the lands of the players; 9 other lands; hills; 47 patches of ground (LAND_A2, HILL_A, FOREST_A, PLACEHOLDER_1, PLACEHOLDER_2, LAND_A1 and 3 more); asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 17 more
> 4. CONNECTION_GENERATION and OBJECTS_GENERATION: roads; 25 objects (TOWN_CENTER, ONGRID_PLACEHOLDER_2, VILLAGER, SCOUT, KING, CASTLE and 7 more); asks for REGICIDE, EMPIRE_WARS, DEATH_MATCH, DEFEND_WONDER and 1 more
> 5. OBJECTS_GENERATION: 15 objects (RELIC, SHOREFISH_TYPE, SALMON, BERRY_TYPE, GOLD, STONE and 7 more); asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 3 more
>
> The script has 18,393 characters so far and stands in <TERRAIN_GENERATION>. No `if` is open.
>
> Names that exist: ONGRID_PLACEHOLDER_2 = 1613, PLACEHOLDER_2 = 69, PREDATOR_TYPE = 126, DEER_TYPE = 65, BOAR_TYPE = 48, SHEEP_IS_COW, SHEEP_TYPE = 1245, BERRY_TYPE = 59, HILL_A = 76, LAND_B = 77, LAND_A2 = 71, LAND_A1 = 5, FOREST_B = 20, FOREST_A = 56, ONGRID_PLACEHOLDER = 278, PLACEHOLDER_1 = 68, SHOREFISH_TYPE = 69, BIRD_TYPE = 1056, ALPINE_ANIMALS, ARID_ANIMALS, JUNGLE_ANIMALS, STRAGGLER_B = 349, STRAGGLER_A = 1146, TEMPERATE_ANIMALS, and 8 more.
>
> The last lines:
> ```rms
> create_terrain LAND_A1 { base_terrain PLACEHOLDER_2 land_percent 100 number_of_clumps 9320 }
>
> create_terrain LAND_A2 {
> 	base_terrain LAND_A1
> 	land_percent 100
> 	number_of_clumps 9320
> 	terrain_mask 1
> }
>
> create_terrain LAND_B {
> 	base_terrain LAND_A2
> 	land_percent 10
> 	number_of_clumps 15
> 	set_scale_by_groups
> 	terrain_mask 1
> }
> create_terrain LAND_B {
> 	base_layer LAND_A2
> 	land_percent 3
> 	number_of_clumps 4
> 	set_scale_by_groups
> 	terrain_mask 1
> }
>
>
> create_terrain MED_WATER {
> 	base_terrain WATER
> 	land_percent 100
> 	number_of_clumps 9320
> 	spacing_to_other_terrain_types 1
> 	terrain_mask 1
> }
> create_terrain MED_WATER {
> 	base_terrain WATER
> 	land_percent 100
> 	number_of_clumps 9320
> 	spacing_to_other_terrain_types 2
> }
>
> create_terrain FOREST_B {
> 	base_terrain FOREST_A
> 	land_percent 4
> 	number_of_clumps 9320
> 	set_scale_by_groups
> }
> ```
>
> Write chapter 4 of 5, and only that: CONNECTION_GENERATION and OBJECTS_GENERATION: roads; 25 objects (TOWN_CENTER, ONGRID_PLACEHOLDER_2, VILLAGER, SCOUT, KING, CASTLE and 7 more); asks for REGICIDE, EMPIRE_WARS, DEATH_MATCH, DEFEND_WONDER and 1 more
> Close every block that you open.

**Vitruvius:** > *[Map of 7,817 characters, whole in the lesson itself.]*

---

### 211

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Islands, with oysters. It should also work as Empire Wars.
>
> The table of contents:
> 1. PLAYER_SETUP and LAND_GENERATION: 17 names
> 2. TERRAIN_GENERATION: 2 names
> 3. TERRAIN_GENERATION: 18 names
> 4. TERRAIN_GENERATION: 41 patches of ground (LAYER_A, LAYER_C, WOODIES); asks for ISL_PERPLAYERFOREST5, ISL_PERPLAYERFOREST6
> 5. TERRAIN_GENERATION: 41 patches of ground (LAYER_A, LAYER_C, WOODIES); asks for ISL_PERPLAYERFOREST7, ISL_PERPLAYERFOREST8
> 6. TERRAIN_GENERATION: 41 patches of ground (LAYER_C, WOODIES, LAYER_A); asks for ISL_PERPLAYERFOREST8B
> 7. TERRAIN_GENERATION: 34 patches of ground (WOODIES, LAYER_A, LAYER_C, LAYER_B, LAYER_E, LAYER_F)
> 8. OBJECTS_GENERATION: 32 names (GNR_NORMALTC, GNR_STARTVILLS, GNR_CLASSICSCOUT, GNR_GIVERELICS and 28 more); 11 objects (STONE, GOLD, RELIC, OYSTERS); asks for TINY_MAP, LUDIKRIS_MAP, INFINITE_RESOURCES, GNR_SPLITSTARTSTONES and 3 more
> 9. OBJECTS_GENERATION: 22 objects (GOLD, STONE); asks for MEDIUM_MAP, INFINITE_RESOURCES, LARGE_MAP, HUGE_MAP and 2 more
>
> The script has 44,849 characters so far and stands in <TERRAIN_GENERATION>. No `if` is open.
>
> Names that exist: ISL_PERPLAYERFOREST8B, ISL_PERPLAYERFOREST8, ISL_PERPLAYERFOREST7, ISL_PERPLAYERFOREST6, ISL_PERPLAYERFOREST5, ISL_PERPLAYERFOREST4, ISL_PERPLAYERFOREST3, ISL_MIDISLANDSWOOD, ISL_PERPLAYERFOREST2, WMASK_VODA, ICY_SHORE = 37, PH_ASIAN, PH_TROPHICALEAST, PH_TROPHICALSOUTH, PH_MEDISOUTH, PH_FROZEN, PH_AUTUMN, PH_AFRICAN_E, PH_DESERT, PH_ALPINE, PH_SPRING.
>
> The last lines:
> ```rms
> create_terrain LAYER_B
> {
>   base_terrain                   LAYER_A
>   number_of_clumps               10
>   spacing_to_other_terrain_types 1
>   land_percent                   4
>   set_scale_by_size
>   terrain_mask 1
> }
>
> /* SECONDARY PATCH */
>
> create_terrain LAYER_C
> {
>   base_terrain                   LAYER_A
>   number_of_clumps               24
>   spacing_to_other_terrain_types 1
>   land_percent                   2
>   set_scale_by_size
>   terrain_mask 1
> }
>
>
>
> /* LAYER E+F Patch */
>
>    create_terrain LAYER_E
> {
>   base_terrain                   LAYER_A
>   number_of_clumps               20
>   spacing_to_other_terrain_types 0
>   land_percent                   2
>   set_scale_by_size
> terrain_mask 1
> }
>
>    create_terrain LAYER_F
> {
>   base_terrain                   LAYER_A
>   number_of_clumps               14
>   spacing_to_other_terrain_types 0
>   land_percent                   1
>   set_scale_by_size
> terrain_mask 1
> }
> ```
>
> Write chapter 8 of 9, and only that: OBJECTS_GENERATION: 32 names (GNR_NORMALTC, GNR_STARTVILLS, GNR_CLASSICSCOUT, GNR_GIVERELICS and 28 more); 11 objects (STONE, GOLD, RELIC, OYSTERS); asks for TINY_MAP, LUDIKRIS_MAP, INFINITE_RESOURCES, GNR_SPLITSTARTSTONES and 3 more
> Close every block that you open.

**Vitruvius:** > *[Map of 6,584 characters, whole in the lesson itself.]*

---

### 212

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Aftermath, in the Dead manner, with saboteur, wall and monastery. It should also work as Empire Wars.
>
> Write no script yet. Give the table of contents: 34 numbered lines, in the order of the file. Each names its section, a colon, and what the chapter holds. The names of the map come first, then the sections in the order of the game: PLAYER_SETUP, LAND_GENERATION, ELEVATION_GENERATION, CLIFF_GENERATION, TERRAIN_GENERATION, CONNECTION_GENERATION, OBJECTS_GENERATION. Every player must get a Town Center, villagers and a king for Regicide.

**Vitruvius:** 1. before the first section: 73 names (S_STRAGGLER, O_STRAGGLER, X_STRAGGLER, BEACH_TERRAIN and 69 more); asks for OVERWRITES, MAP_CONSTANTS
2. before the first section: 142 names (WATER_A, WATER_B, WATER_C, TERRAIN_SHALLOWS and 23 more); asks for THEME_CONSTANTS, THEME_CUSTOM, THEME_EUROPEAN, TWO_A and 13 more
3. before the first section: 144 names (PREDATOR_A, PREDATOR_B, NERITIC_A, AQUATIC_A and 24 more); asks for SIX_A, SIX_B, SIX_C, SIX_D and 10 more
4. before the first section: 227 names (UNGULATE_A, UNGULATE_B, LUREABLE_A, LUREABLE_B and 24 more); asks for THREE_A, THREE_B, THREE_C, TWO_A and 12 more
5. before the first section: 165 names (ORIGIN_PLACEHOLDER, PLACEHOLDER_TERRAIN, PLACEHOLDER_FOREST, REPLACE_A and 160 more); asks for CUSTOM_CONSTANTS, SECURE_FOREST, TERRAIN_CONSTANTS, WILD_ANIMALS
6. before the first section: 250 names (TREE_OAK, TREE_PALM, TREE_JUNGLE, TREE_BAMBOO and 246 more); asks for RESOURCE_OBJECTS, UNIT_CONSTANTS
7. before the first section: 301 names (BARRACKS, ARCHERY_RANGE, STABLE, SIEGE_WORKSHOP and 297 more); asks for BUILDING_CONSTANTS, DEFENSIVE_STRUCTURES, HOUSE_OBJECTS, DECAYING_OBJECT and 3 more
8. PLAYER_SETUP: 10 names (PRELIMINARIES, EMPIRE_WARS, FEUDAL_AGE_START, EW_FEUDAL and 3 more); 105 changes to the game with `effect_amount`; asks for PRELIMINARIES, LEGACY_CODE, EW_TESTING, NOMAD_MAP and 6 more
9. PLAYER_SETUP: 19 names (PH_GENERIC_ON, PH_GENERIC_OFF, PH_LAND_ON, PH_LAND_OFF and 15 more); 106 changes to the game with `effect_amount`; asks for REPRESSED_SUPREMACY
10. LAND_GENERATION: 2 names (MIDDLE_HILLS, PLAYER_HILLS); the lands of the players; 38 other lands; asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 12 more
11. ELEVATION_GENERATION: hills; asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 10 more
12. TERRAIN_GENERATION: 46 names (INDEPENDENT_FOREST, ONE_GENERATION, TWO_GENERATION, THREE_GENERATION and 7 more); 20 patches of ground (ROCK_TERRAIN, SPAWN_TERRAIN, WALL_TERRAIN_BLEND, BASE_FOREST, BASE_FOREST_VARIATION_A, FALLEN_FOREST and 12 more); asks for THEME_AMERICAN, THEME_COLD, THEME_AFRICAN, THEME_EASTERN and 33 more
13. TERRAIN_GENERATION: 30 patches of ground (ORIGIN_PLACEHOLDER)
14. TERRAIN_GENERATION: 32 patches of ground (PLACEHOLDER_TERRAIN); asks for INVALID_FOREST
15. TERRAIN_GENERATION: 10 patches of ground (SPAWN_FOREST, EXTRA_CLUMP_TERRAIN); asks for VALID_FOREST, TEAMS_CONNECTED, DYNAMIC_SIZE, MEDIUM_MAP and 7 more
16. TERRAIN_GENERATION: 7 patches of ground (SPAWN_FOREST, EXTRA_CLUMP_TERRAIN); asks for TEAMS_CONNECTED, DYNAMIC_SIZE, MEDIUM_MAP, LARGE_MAP and 9 more
17. TERRAIN_GENERATION: 54 patches of ground (SPAWN_TERRAIN); asks for DEBUG_MODE, ORIGIN_CONSTANT
18. TERRAIN_GENERATION: 81 patches of ground (SPAWN_TERRAIN, BASE_BLEND_A, BASE_BLEND_B, BASE_BLEND_C, BASE_BLEND_D, OUTPOST_TERRAIN_BLEND and 3 more); asks for COLLAPSE
19. CONNECTION_GENERATION: roads
20. OBJECTS_GENERATION: remarks and small settings
21. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
22. OBJECTS_GENERATION: 24 objects (PH_GENERIC_OFF); asks for PRELIMINARIES, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 10 more
23. OBJECTS_GENERATION: 49 objects (PH_GENERIC_OFF, EW_REVEALER); asks for EW_DARK
24. OBJECTS_GENERATION: 22 objects (REVEALER_TEMPORARY, SPECIAL_BUILDING, PH_GENERIC_ON, PH_GENERIC_OFF, WALL, SABOTEUR); asks for CENTRALISE_OBJECT, NOMAD_START, EMPIRE_WARS, REGICIDE and 6 more
25. OBJECTS_GENERATION: 21 objects (PH_GENERIC_ON, PH_GENERIC_OFF, MONASTERY, SHRUB, GOLD); asks for REGICIDE, CENTRALISE_OBJECT, REGICIDE_BUILDING, NOMAD_START and 6 more
26. OBJECTS_GENERATION: 17 objects (PH_GENERIC_OFF, STONE, PH_GENERIC_ON, HERDABLE_A, LUREABLE_A); asks for DEBUG_MODE, EW_FEUDAL, DEATH_MATCH, INFINITE_RESOURCES and 9 more
27. OBJECTS_GENERATION: 4 objects (PREDATOR_A, O_STRAGGLER, X_STRAGGLER, RELIC); asks for DEATH_MATCH, NOMAD_START, EMPIRE_WARS, LEGACY_RELICS and 7 more
28. OBJECTS_GENERATION: 10 objects (GOLD, PH_GENERIC_OFF, STONE, SHRUB, UNGULATE_B, NERITIC_A and 1 more); asks for INFINITE_RESOURCES
29. OBJECTS_GENERATION: 1 name (EXTRA_STUFF); 3 objects (PH_WATER_OFF, TREE_REEDS)
30. OBJECTS_GENERATION: 12 names (LM_A, LF_A, LM_B, LF_B and 8 more); 21 objects (LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF, VILLAGER, PH_COMPOSITE_OFF, HOUSE); asks for EXTRA_STUFF, EMPIRE_WARS, CENTRALISE_OBJECT, LM_A and 13 more
31. OBJECTS_GENERATION: 12 objects (FARM, PH_GENERIC_OFF, MILL, VILLAGER, PH_GENERIC_ON); asks for EW_FEUDAL, ENABLE_FORAGERS, ENABLE_HUNTERS, ENABLE_FISHERMEN and 1 more
32. OBJECTS_GENERATION: 9 objects (PH_GENERIC_OFF, MINING_CAMP, VILLAGER, LUMBER_CAMP)
33. OBJECTS_GENERATION: 1 name (AESTHETICS); 19 objects (LUMBER_CAMP, VILLAGER, PH_GENERIC_OFF, BARRACKS, HOUSE, BLACKSMITH and 9 more); asks for TINY_MAP, AESTHETICS
34. OBJECTS_GENERATION: 3 objects (RELIC); asks for BALANCED_RELICS, LUDIKRIS_MAP, 2_PLAYER_GAME, 3_PLAYER_GAME and 11 more

---

[Next page](great_v1_15.md)
