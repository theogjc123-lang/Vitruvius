# Giant maps, chapter by chapter, page 4 of 30

### 49

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: The Passage, in the European manner, with watch tower, wall and monastery. It should also work as Empire Wars.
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
> 11. LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION: the lands of the players; 1 other land; hills; cliffs; asks for 2_PLAYER_GAME, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 11 more
> 12. TERRAIN_GENERATION: 13 patches of ground (WATER_B, WATER_A, MIDDLE_TERRAIN_VARIATION, SPAWN_TERRAIN, PLACEHOLDER_TERRAIN, SHORE_TERRRAIN); asks for THEME_AMERICAN, THEME_COLD, THEME_AFRICAN, THEME_EASTERN and 4 more
> 13. TERRAIN_GENERATION: 48 names (DYNAMIC_SIZE, ENABLE_AVOIDANCE, AVOID_SPAWN_SPECIFIC, ONE_GENERATION and 9 more); 19 patches of ground (REPLACE_A, REPLACE_B, REPLACE_C, REPLACE_D, REPLACE_E, REPLACE_F and 3 more); asks for TOURNAMENT_VERSION, SECURE_FOREST, 1_PLAYER_GAME, 2_PLAYER_GAME and 25 more
> 14. TERRAIN_GENERATION: 53 patches of ground (ORIGIN_PLACEHOLDER, PLACEHOLDER_TERRAIN); asks for INVALID_FOREST
> 15. TERRAIN_GENERATION: 9 patches of ground (SPAWN_FOREST, EXTRA_CLUMP_TERRAIN); asks for VALID_FOREST, TEAMS_CONNECTED, DYNAMIC_SIZE, MEDIUM_MAP and 7 more
> 16. TERRAIN_GENERATION: 8 patches of ground
> 17. TERRAIN_GENERATION: 51 patches of ground
> 18. TERRAIN_GENERATION: 71 patches of ground
> 19. TERRAIN_GENERATION: 77 patches of ground
> 20. OBJECTS_GENERATION: remarks and small settings
> 21. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
> 22. OBJECTS_GENERATION: 28 objects
> 23. OBJECTS_GENERATION: 41 objects
> 24. OBJECTS_GENERATION: 2 names
> 25. OBJECTS_GENERATION: 7 objects
> 26. OBJECTS_GENERATION: 14 objects
> 27. OBJECTS_GENERATION: 12 objects
> 28. OBJECTS_GENERATION: 11 objects
> 29. OBJECTS_GENERATION: 1 name
> 30. OBJECTS_GENERATION: 5 names
> 31. OBJECTS_GENERATION: 13 names
> 32. OBJECTS_GENERATION: 13 objects
> 33. OBJECTS_GENERATION: 6 objects
> 34. OBJECTS_GENERATION: 4 names
> 35. OBJECTS_GENERATION: 8 names
> 36. OBJECTS_GENERATION: 1 name
> 37. OBJECTS_GENERATION: 2 objects
> 38. OBJECTS_GENERATION: 1 object
>
> The script has 68,391 characters so far and stands in <PLAYER_SETUP>. No `if` is open.
>
> Names that exist: PLACEHOLDER_TERRAIN = 64, WATER_A = 1, MIDDLE_TERRAIN = 2, SHORE_TERRRAIN = 14, LAZY_FEMALE = 851, LAZY_MALE = 1285, LAZY_VILLAGER = 1285, ESCALATION_REVEALER = 1775, REVEALER_REMOVABLE = 201, REVEALER_TEMPORARY = 127, REVEALER_PERMANENT = 0, PH_WATER_OFF = 630, PH_WATER_ON = 604, PH_HYBRID_OFF = 633, PH_HYBRID_ON = 603, PH_COMPOSITE_OFF = 645, PH_COMPOSITE_ON = 602, PH_LAND_OFF = 643, PH_LAND_ON = 601, PH_GENERIC_OFF = 649, PH_GENERIC_ON = 600, CENTRALISE_OBJECT, FAR_MONASTERY, NOMAD_START, and 810 more.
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
> Write chapter 11 of 38, and only that: LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION: the lands of the players; 1 other land; hills; cliffs; asks for 2_PLAYER_GAME, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 11 more
> Close every block that you open.

**Vitruvius:** ```rms
<LAND_GENERATION>
	base_terrain SHORE_TERRRAIN
	enable_waves 0

	create_land
	{
		if 2_PLAYER_GAME
			if TINY_MAP
				terrain_type MIDDLE_TERRAIN
			else
				terrain_type WATER_A
			endif
		else
			terrain_type WATER_A
		endif

		number_of_tiles 1024
		base_size 12
		land_position 50 50
		other_zone_avoidance_distance 7
		zone 1
		land_id 420
	}

							
	create_player_lands
	{
		terrain_type WATER_A
		land_percent 100
		base_size 8
		clumping_factor 15
		other_zone_avoidance_distance 7
		zone 1
		land_id 600
	}

	if 2_PLAYER_GAME
		create_player_lands
		{
			terrain_type SHORE_TERRRAIN
			land_percent 100
			base_size 0
			clumping_factor 15
			other_zone_avoidance_distance 7
			zone 2
			land_id 500
		}
	endif

	create_player_lands
	{
		terrain_type SHORE_TERRRAIN
		land_percent 100
		base_size 8
		clumping_factor 15
		other_zone_avoidance_distance 7
		zone 2

		if TINY_MAP
			circle_radius 34 1
		elseif SMALL_MAP
			circle_radius 34 1
		elseif MEDIUM_MAP
			circle_radius 35 2
		elseif LARGE_MAP
			circle_radius 37 3
		elseif HUGE_MAP
			circle_radius 38 4
		elseif GIGANTIC_MAP
			circle_radius 39 5
		elseif LUDIKRIS_MAP
			circle_radius 40 6
		endif
	}
	
<ELEVATION_GENERATION>
			
	create_elevation 2
	{
		enable_balanced_elevation
		base_terrain PLACEHOLDER_TERRAIN

		if 2_PLAYER_GAME
			number_of_tiles 160
			number_of_clumps 24
		elseif 3_PLAYER_GAME
			number_of_tiles 240
			number_of_clumps 36
		elseif 4_PLAYER_GAME
			number_of_tiles 320
			number_of_clumps 48
		elseif 5_PLAYER_GAME
			number_of_tiles 400
			number_of_clumps 60
		elseif 6_PLAYER_GAME
			number_of_tiles 480
			number_of_clumps 72
		elseif 7_PLAYER_GAME
			number_of_tiles 560
			number_of_clumps 84
		elseif 8_PLAYER_GAME
			number_of_tiles 640
			number_of_clumps 96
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

### 50

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Moats: snow light, snow and ice. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 214 names (MAPSCALE_MODIFIER, STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, BEACH_TERRAIN and 34 more); asks for ANTIQUITY_MODE, THEME_SELECTION, OVERWRITES, MAP_CONSTANTS and 9 more
> 2. PLAYER_SETUP and LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION and TERRAIN_GENERATION: 24 names (CONFINED_INCREASE, PLAYER_FOREST_TILES, PLAYER_FOREST_CLUMPS, PLAYER_FOREST_AVOIDANCE and 10 more); 1 change to the game with `effect_amount`; the lands of the players; 1 other land; hills; 49 patches of ground (SPAWN_PLACEHOLDER, COASTAL_TERRAIN, PLACEHOLDER_TERRAIN_A, BASE_TERRAIN, BASE_FOREST, BASE_FOREST_VARIATION and 12 more); asks for ANTARCTIC_TUNDRA, CONFINED_SETUP, MAPSIZE_MINI, MAPSIZE_TINY and 15 more
> 3. CONNECTION_GENERATION: remarks and small settings
> 4. OBJECTS_GENERATION: remarks and small settings
> 5. OBJECTS_GENERATION: 18 names (RESOURCE_SPACING_DEFAULT, RESOURCE_SPACING_FAR, RESOURCE_RESTRICTION, REGICIDE_BUILDING and 14 more); 2 objects (PLACEHOLDER_GENERIC); asks for TERRAIN_DEBUGGING, PRELIMINARIES, NOMAD_START, DEATH_MATCH and 1 more
> 6. OBJECTS_GENERATION: 4 objects
> 7. OBJECTS_GENERATION: 4 names
>
> Write chapter 1 of 7, and only that: before the first section: 214 names (MAPSCALE_MODIFIER, STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, BEACH_TERRAIN and 34 more); asks for ANTIQUITY_MODE, THEME_SELECTION, OVERWRITES, MAP_CONSTANTS and 9 more
> Close every block that you open.

**Vitruvius:** > *[Map of 7,945 characters, whole in the lesson itself.]*

---

### 51

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Lowland: snow light, with wall and monastery. It should also work as Empire Wars.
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
> 10. PLAYER_SETUP: 8 names
> 11. PLAYER_SETUP: 16 names (PH_GENERIC_ON, PH_GENERIC_OFF, PH_LAND_ON, PH_LAND_OFF and 12 more); 83 changes to the game with `effect_amount`
> 12. LAND_GENERATION and ELEVATION_GENERATION and TERRAIN_GENERATION and CONNECTION_GENERATION: the lands of the players; 1 other land; hills; 18 patches of ground (MIDDLE_SLOPE, BASE_TOP, FOREST_BASE, MIDDLE_TERRAIN, FOREST_MIDDLE, BASE_BLEND_A and 7 more); roads; asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 11 more
> 13. OBJECTS_GENERATION: remarks and small settings
> 14. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
> 15. OBJECTS_GENERATION: 24 objects (PH_GENERIC_OFF); asks for PRELIMINARIES, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 9 more
> 16. OBJECTS_GENERATION: 47 objects (PH_GENERIC_OFF, EW_REVEALER); asks for EW_DARK
> 17. OBJECTS_GENERATION: 19 objects (PH_GENERIC_ON, PH_GENERIC_OFF, WALL, CORNER_PIECE, MONASTERY); asks for CENTRALISE_OBJECT, NOMAD_START, EMPIRE_WARS, REGICIDE and 9 more
> 18. OBJECTS_GENERATION: 13 objects (S_STRAGGLER, PH_GENERIC_OFF, SHRUB, GOLD); asks for DEATH_MATCH, INFINITE_RESOURCES, EMPIRE_WARS, CLOSE_PROXIMITY and 1 more
> 19. OBJECTS_GENERATION: 18 objects (PH_GENERIC_OFF, STONE, GOLD); asks for CLOSE_PROXIMITY, DEBUG_MODE, EMPIRE_WARS
> 20. OBJECTS_GENERATION: 4 names
> 21. OBJECTS_GENERATION: 7 objects
> 22. OBJECTS_GENERATION: 1 name
> 23. OBJECTS_GENERATION: 12 names
> 24. OBJECTS_GENERATION: 12 objects
> 25. OBJECTS_GENERATION: 9 objects
> 26. OBJECTS_GENERATION: 1 name
> 27. OBJECTS_GENERATION: 3 objects
>
> The script has 71,752 characters so far and stands in <OBJECTS_GENERATION>. Still open: `the else of TERRAIN_DEBUGGING`.
>
> Names that exist: PH_GENERIC_OFF = 649, PRELIMINARIES, FLAG_E = 604, ENABLE_EDGE, COLLAPSE, LAZY_FEMALE = 851, LAZY_MALE = 1285, LAZY_VILLAGER = 1285, REVEALER_REMOVABLE = 201, REVEALER_TEMPORARY = 127, REVEALER_PERMANENT = 0, PH_WATER_OFF = 630, PH_WATER_ON = 604, PH_HYBRID_OFF = 633, PH_HYBRID_ON = 603, PH_COMPOSITE_OFF = 645, PH_COMPOSITE_ON = 602, PH_LAND_OFF = 643, PH_LAND_ON = 601, PH_GENERIC_ON = 600, CENTRALISE_OBJECT, FAR_MONASTERY, NOMAD_START, FEUDAL_AGE_START, and 796 more.
>
> The last lines:
> ```rms
> 		set_scale_by_groups
> 		height_limits 0 0
> 		terrain_mask 1
> 	}
>
> 	create_terrain SLOPE_BLEND
> 	{
> 		base_terrain MIDDLE_SLOPE
> 		land_percent 4
> 		number_of_clumps 32
> 		set_scale_by_groups
> 		terrain_mask 1
> 	}
>
> 	create_terrain MIDDLE_TERRAIN
> 	{
> 		base_terrain MIDDLE_SLOPE
> 		land_percent 4
> 		number_of_clumps 32
> 		set_scale_by_groups
> 		terrain_mask 1
> 	}
>
> 	create_terrain SNOW_LIGHT
> 	{
> 		base_terrain BASE_TOP
> 		land_percent 2
> 		number_of_clumps 32
> 		set_scale_by_groups
> 		terrain_mask 1
> 	}
>
> 	create_terrain SNOW_LIGHT
> 	{
> 		base_terrain FOREST_BASE
> 		land_percent 1
> 		number_of_clumps 16
> 		set_scale_by_groups
> 		terrain_mask 1
> 	}
>
> <CONNECTION_GENERATION>
> 	create_connect_all_lands
> 	{
> 		terrain_size BASE_TERRAIN 1000 0
> 		terrain_size SPAWN_TERRAIN 1000 0
>
> 		replace_terrain BEACH BEACH_TERRAIN
> 		terrain_cost BEACH 1
> 		terrain_size BEACH 1000 0
> 	}
>
> <OBJECTS_GENERATION>
> 	if TERRAIN_DEBUGGING
> 	else
> ```
>
> Write chapter 15 of 27, and only that: OBJECTS_GENERATION: 24 objects (PH_GENERIC_OFF); asks for PRELIMINARIES, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 9 more
> Close every block that you open.

**Vitruvius:** > *[Map of 6,558 characters, whole in the lesson itself.]*

---

### 52

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Hollow Woodlands, in the African manner, with wall and monastery. It should also work as Empire Wars.
>
> Write no script yet. Give the table of contents: 28 numbered lines, in the order of the file. Each names its section, a colon, and what the chapter holds. The names of the map come first, then the sections in the order of the game: PLAYER_SETUP, LAND_GENERATION, ELEVATION_GENERATION, CLIFF_GENERATION, TERRAIN_GENERATION, CONNECTION_GENERATION, OBJECTS_GENERATION. Every player must get a Town Center, villagers and a king for Regicide.

**Vitruvius:** 1. before the first section: 5 names (THEME_AFRICAN, COLLAPSE, ENABLE_FORAGERS, DECREASE_HERDABLE and 1 more)
2. before the first section: 61 names (S_STRAGGLER, O_STRAGGLER, BEACH_TERRAIN, SPAWN_TERRAIN and 57 more); asks for OVERWRITES, MAP_CONSTANTS
3. before the first section: 142 names (WATER_A, WATER_B, WATER_C, TERRAIN_SHALLOWS and 23 more); asks for THEME_CONSTANTS, THEME_CUSTOM, THEME_EUROPEAN, TWO_A and 13 more
4. before the first section: 144 names (PREDATOR_A, PREDATOR_B, NERITIC_A, AQUATIC_A and 24 more); asks for SIX_A, SIX_B, SIX_C, SIX_D and 10 more
5. before the first section: 230 names (UNGULATE_A, UNGULATE_B, LUREABLE_A, LUREABLE_B and 24 more); asks for THREE_A, THREE_B, THREE_C, TWO_A and 12 more
6. before the first section: 165 names (ORIGIN_PLACEHOLDER, PLACEHOLDER_TERRAIN, PLACEHOLDER_FOREST, REPLACE_A and 160 more); asks for CUSTOM_CONSTANTS, SECURE_FOREST, TERRAIN_CONSTANTS, WILD_ANIMALS
7. before the first section: 250 names (TREE_OAK, TREE_PALM, TREE_JUNGLE, TREE_BAMBOO and 246 more); asks for RESOURCE_OBJECTS, UNIT_CONSTANTS
8. before the first section: 302 names (BARRACKS, ARCHERY_RANGE, STABLE, SIEGE_WORKSHOP and 298 more); asks for BUILDING_CONSTANTS, DEFENSIVE_STRUCTURES, HOUSE_OBJECTS, DECAYING_OBJECT and 3 more
9. PLAYER_SETUP: 12 names (PRELIMINARIES, ESCALATION_MODE, EMPIRE_WARS_MODE, FEUDAL_AGE_START and 4 more); 67 changes to the game with `effect_amount`; asks for PRELIMINARIES, LEGACY_CODE, EMPIRE_WARS, EW_TESTING and 8 more
10. PLAYER_SETUP: 18 names (PH_GENERIC_ON, PH_GENERIC_OFF, PH_LAND_ON, PH_LAND_OFF and 14 more); 126 changes to the game with `effect_amount`
11. LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION and TERRAIN_GENERATION: the lands of the players; 1 other land; hills; cliffs; 47 patches of ground (SALT_TERRAIN, BASE_TERRAIN, TERRAIN_SHALLOWS, PLACEHOLDER_TERRAIN, FIRST_TRANSITION, SECOND_TRANSITION and 5 more); asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 13 more
12. OBJECTS_GENERATION: remarks and small settings
13. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
14. OBJECTS_GENERATION: 27 objects (PH_GENERIC_OFF, VILLAGER_BLOCKER); asks for PRELIMINARIES, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 7 more
15. OBJECTS_GENERATION: 48 objects (PH_GENERIC_OFF)
16. OBJECTS_GENERATION: 2 names (TOWN_HERDABLE); 17 objects (PH_GENERIC_ON, PH_GENERIC_OFF, ESCALATION_REVEALER, PH_COMPOSITE_OFF, PH_COMPOSITE_ON, WALL); asks for CENTRALISE_OBJECT, NOMAD_START, EMPIRE_WARS_MODE, ESCALATION_MODE and 16 more
17. OBJECTS_GENERATION: 17 objects (PH_COMPOSITE_ON, MONASTERY, PH_COMPOSITE_OFF, S_STRAGGLER, PH_GENERIC_OFF, SHRUB and 1 more); asks for CAPTURE_THE_RELIC, CENTRALISE_OBJECT, FAR_MONASTERY, NOMAD_START and 4 more
18. OBJECTS_GENERATION: 12 objects (PH_GENERIC_OFF, STONE, GOLD); asks for DEBUG_MODE, EMPIRE_WARS_MODE
19. OBJECTS_GENERATION: 11 objects (PH_GENERIC_OFF, STONE, GOLD); asks for DEBUG_MODE, EMPIRE_WARS_MODE
20. OBJECTS_GENERATION: 1 name (LIMIT_GENERATION); 14 objects (PH_GENERIC_OFF, PH_GENERIC_ON, HERDABLE_A, LUREABLE_A); asks for DEATH_MATCH, INFINITE_RESOURCES, TOWN_HERDABLE, DEBUG_MODE and 14 more
21. OBJECTS_GENERATION: 1 name (EXTRA_STUFF); 11 objects (PREDATOR_A, O_STRAGGLER, RELIC, SHRUB, UNGULATE_B, NERITIC_A and 2 more); asks for DEATH_MATCH, NOMAD_START, EMPIRE_WARS_MODE, LEGACY_RELICS and 8 more
22. OBJECTS_GENERATION: 12 names (LM_A, LF_A, LM_B, LF_B and 8 more); 22 objects (LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF, FARM, MILL, VILLAGER); asks for EXTRA_STUFF, EMPIRE_WARS_MODE, CENTRALISE_OBJECT, LM_A and 12 more
23. OBJECTS_GENERATION: 11 objects (PH_GENERIC_OFF, MILL, VILLAGER, PH_GENERIC_ON, MINING_CAMP); asks for ENABLE_HUNTERS, ENABLE_FISHERMEN, ENABLE_DOCK
24. OBJECTS_GENERATION: 6 objects (LUMBER_CAMP, VILLAGER, PH_GENERIC_OFF)
25. OBJECTS_GENERATION: 4 names (LM_A, LF_A, LM_B, LF_B); 9 objects (LUMBER_CAMP, VILLAGER, PH_GENERIC_OFF, HOUSE, BARRACKS, BLACKSMITH and 2 more); asks for ESCALATION_MODE, CENTRALISE_OBJECT, LM_A, LF_A
26. OBJECTS_GENERATION: 9 names (LM_C, LF_C, LM_D, LF_D and 5 more); 21 objects (LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF, LUMBER_CAMP, VILLAGER, HOUSE and 2 more); asks for CENTRALISE_OBJECT, LM_B, LF_B, LM_C and 9 more
27. OBJECTS_GENERATION: 2 objects (RELIC); asks for BALANCED_RELICS, LUDIKRIS_MAP, 1_PLAYER_GAME, 2_PLAYER_GAME and 12 more
28. OBJECTS_GENERATION: 1 object (RELIC); asks for 1_PLAYER_GAME, 2_PLAYER_GAME, TINY_MAP, 3_PLAYER_GAME and 10 more

---

### 53

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Sheepfold: grass, ice and gravel default, with deadtree, africanbush and granary. It should also work as Empire Wars.
>
> The table of contents:
> 1. PLAYER_SETUP: 29 names (OAK_BUSH_FOREST, FARM_DEAD, FARM_33%, GRAVEL_DEFAULT and 25 more); 17 changes to the game with `effect_amount`; asks for ACTIVATE_TREE_OUTLINES, EMPIRE_WARS, DARK_AGE_START, FEUDAL_AGE_START and 3 more
> 2. LAND_GENERATION: the lands of the players; 65 other lands; asks for TRUE
> 3. LAND_GENERATION: 70 other lands
> 4. LAND_GENERATION: 70 other lands (part 2)
> 5. LAND_GENERATION: 70 other lands (part 3)
> 6. LAND_GENERATION: 70 other lands (part 4)
> 7. LAND_GENERATION: 70 other lands (part 5)
> 8. LAND_GENERATION: 70 other lands (part 6)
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
> The script has 15,793 characters so far and stands in <LAND_GENERATION>. Still open: `if TRUE`.
>
> Names that exist: EW_DEFAULT, EW_POST, EW_IMPERIAL, EW_CASTLE, EW_FEUDAL, EW_DARK, EW_REVEALER = 851, LUMBERJACK_MALE = 123, LUMBERJACK_FEMALE = 218, LAZY_VILLAGER = 1285, BLANKOBJECT = 647, PH_PLAYER_OFF = 647, PH_NEUTRAL_OFF = 346, ONGRID_PLACEHOLDER = 278, S_STRAGGLER = 1250, HERDABLE_B = 1060, HERDABLE_A = 1245, ROCK2 = 1323, FALCON = 1056, SHEEP_DEAD = 595, BUSH_FOREST = 89, WET_ROCK = 82, WET_GRAVEL = 81, UNDERBURSH = 71, and 5 more.
>
> The last lines:
> ```rms
>   land_position 1 57
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 1 58
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 1 59
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 1 60
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 1 61
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 1 62
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 1 63
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 1 64
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 1 65
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 1 66
>   base_size 1
>   number_of_tiles 0
> }
> ```
>
> Write chapter 4 of 29, and only that: LAND_GENERATION: 70 other lands (part 2)
> Close every block that you open.

**Vitruvius:** > *[Map of 6,510 characters, whole in the lesson itself.]*

---

### 54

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
> 16. OBJECTS_GENERATION: 27 objects
> 17. OBJECTS_GENERATION: 5 names
> 18. OBJECTS_GENERATION: 32 objects
> 19. OBJECTS_GENERATION: 31 objects (MRLEGGO, STABLE, MAP_REVEALER, FLAG_A, SKELETON, PEKNASOCHA and 4 more)
> 20. OBJECTS_GENERATION: 30 objects (SNOWPINETREE, GUARD_TOWER, MRLEGGO, ARCHERY_RANGE, MAP_REVEALER, FLAG_A and 4 more); asks for ACTIVATE_MIL_SMALL
> 21. OBJECTS_GENERATION: 28 objects (PEKNASOCHA, ARCHERY_RANGE, SNOWPINETREE, GUARD_TOWER, MRLEGGO, STABLE and 4 more)
> 22. OBJECTS_GENERATION: 29 objects (STABLE, MAP_REVEALER, FLAG_A, SKELETON, PEKNASOCHA, ARCHERY_RANGE and 4 more); asks for ACTIVATE_MIL_MEDIUM
> 23. OBJECTS_GENERATION: 27 objects (SNOWPINETREE, GUARD_TOWER, MRLEGGO, ARCHERY_RANGE, MAP_REVEALER, FLAG_A and 15 more)
>
> The script has 139,711 characters so far and stands in <OBJECTS_GENERATION>. Still open: `if ACTIVATE_MIL_MEDIUM`.
>
> Names that exist: STRANGETORCH = 1377, PEKNASOCHA = 1279, STRANGETRADE = 1647, MRLEGGO = 25, ACTIVATE_MIL_MEDIUM, ACTIVATE_MIL_SMALL, ECOCAMPTERRAIN = 6, ACTIVATE_TRADE_MEDIUM, ACTIVATE_TRADE_SMALL, TEMPOBJECT = 278, BRCAMPS_ECOGRASS2, BLANKOBJECT = 647, SOMEBARRELS = 1330, NICEPAV_C = 626, NICEPAV_B = 625, NICEPAV_A = 624, GOODSIES = 1321, BROKENCARTIE = 858, NOVASOCHA = 1279, GUARD_BATTLEELEPHANT = 1132, GUARD_KARAMBIT = 1123, GUARD_AMAZONARCHER = 850, GUARD_AMAZONWARRIOR = 825, MRJAYAVIRA = 1164, and 37 more.
>
> Actor areas that are taken: 500 (STABLE), 502 (MAP_REVEALER), 501 (FLAG_A), 503 (MAP_REVEALER), 510 (ARCHERY_RANGE), 512 (MAP_REVEALER), 511 (FLAG_A), 513 (MAP_REVEALER), 520 (STABLE), 522 (MAP_REVEALER), 521 (FLAG_A), 523 (MAP_REVEALER), 530 (STABLE), 532 (MAP_REVEALER), 531 (FLAG_A), 533 (MAP_REVEALER), 540 (STABLE), 542 (MAP_REVEALER), 541 (FLAG_A), 543 (MAP_REVEALER).
>
> The last lines:
> ```rms
> {
>   number_of_objects 1
>   set_gaia_object_only
>   set_loose grouping
>   actor_area_to_place_in 540
>   actor_area 541
>   actor_area_radius 16
> }
>
> create_object MAP_REVEALER
> {
>   number_of_objects 1
>   set_gaia_object_only
>   set_loose grouping
>   actor_area_to_place_in 540
>   actor_area 543
>   actor_area_radius 5
>   min_distance_group_placement 2
> }
>
>
>
> create_object SKELETON
> {
>   number_of_objects 1
>   number_of_groups 3
>   set_gaia_object_only
>   set_loose grouping
>   actor_area_to_place_in 542
>   temp_min_distance_group_placement 2
>   min_distance_group_placement 1
> }
>
> create_object PEKNASOCHA
> {
>   number_of_objects 2
>   number_of_groups 1
>   set_gaia_object_only
>   actor_area_to_place_in 543
>   terrain_to_place_on ROAD2
>   temp_min_distance_group_placement 4
> }
>
> create_object BARRACKS
> {
>   number_of_objects 1
>   number_of_groups 1
>   set_gaia_object_only
>   actor_area_to_place_in 543
>   terrain_to_place_on ROAD2
> }
> ```
>
> Write chapter 23 of 23, and only that: OBJECTS_GENERATION: 27 objects (SNOWPINETREE, GUARD_TOWER, MRLEGGO, ARCHERY_RANGE, MAP_REVEALER, FLAG_A and 15 more)
> Close every block that you open.

**Vitruvius:** > *[Map of 5,569 characters, whole in the lesson itself.]*

---

### 55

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
> 13. LAND_GENERATION: 69 other lands (part 4)
> 14. LAND_GENERATION: 69 other lands (part 5)
> 15. LAND_GENERATION: 69 other lands (part 6)
> 16. LAND_GENERATION: 69 other lands (part 7)
> 17. LAND_GENERATION: 69 other lands (part 8)
> 18. LAND_GENERATION: 69 other lands (part 9)
> 19. LAND_GENERATION: 70 other lands (part 8)
> 20. LAND_GENERATION: 70 other lands (part 9)
> 21. LAND_GENERATION: 70 other lands (part 10)
> 22. LAND_GENERATION: 69 other lands
> 23. LAND_GENERATION: 69 other lands
> 24. ELEVATION_GENERATION: 49 other lands
> 25. TERRAIN_GENERATION: 62 patches of ground
> 26. TERRAIN_GENERATION: 56 patches of ground
> 27. CONNECTION_GENERATION and OBJECTS_GENERATION: 1 name
> 28. OBJECTS_GENERATION: 37 objects
> 29. OBJECTS_GENERATION: 5 names
>
> The script has 100,082 characters so far and stands in <LAND_GENERATION>. Still open: `if TRUE`.
>
> Names that exist: EW_DEFAULT, EW_POST, EW_IMPERIAL, EW_CASTLE, EW_FEUDAL, EW_DARK, EW_REVEALER = 851, LUMBERJACK_MALE = 123, LUMBERJACK_FEMALE = 218, LAZY_VILLAGER = 1285, BLANKOBJECT = 647, PH_PLAYER_OFF = 647, PH_NEUTRAL_OFF = 346, ONGRID_PLACEHOLDER = 278, S_STRAGGLER = 1250, HERDABLE_B = 1060, HERDABLE_A = 1245, ROCK2 = 1323, FALCON = 1056, SHEEP_DEAD = 595, BUSH_FOREST = 89, WET_ROCK = 82, WET_GRAVEL = 81, UNDERBURSH = 71, and 5 more.
>
> The last lines:
> ```rms
>   land_position 62 0
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 62 1
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 62 2
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 62 3
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 62 4
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 62 5
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 62 6
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 62 7
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 62 92
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 62 93
>   base_size 1
>   number_of_tiles 0
> }
> ```
>
> Write chapter 17 of 29, and only that: LAND_GENERATION: 69 other lands (part 8)
> Close every block that you open.

**Vitruvius:** > *[Map of 6,463 characters, whole in the lesson itself.]*

---

### 56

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
> The script has 11,792 characters so far and stands in no section yet. No `if` is open.
>
> Names that exist: JUNGLE_ANIMALS, SNOW_ANIMALS, TEMPERATE_ANIMALS, WOLOLOKINGDOMS, DLC, SAVANNAH_ANIMALS, TROPICAL_ANIMALS, ASIAN_JUNGLE, TEMPERATE_JUNGLE, SNOWY_WEATHER, THUNDERSTORM_WEATHER, RAINY_WEATHER, SUNNY_WEATHER, TERTIARY_STRAGGLER_TREE_TYPE = 411, SECONDARY_STRAGGLER_TREE_TYPE = 349, PRIMARY_STRAGGLER_TREE_TYPE = 351, AUTUMN_BIOME, TERTIARY_FOREST_TYPE = 10, SECONDARY_FOREST_TYPE = 10, PRIMARY_FOREST_TYPE = 13, ISLAND_LAND_TYPE = 0, QUATERNARY_LAND_TYPE = 9, TERTIARY_LAND_TYPE = 6, SECONDARY_LAND_TYPE = 3, and 13 more.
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

### 57

> **They ask:** How do the people of the studio write maps of 200,000 characters? Nobody can think of so much.

**Vitruvius:** They do not think of so much. I measured 28 of their large maps. Sandrift has 228,699 characters. Only about 18,279 of them are its own; the rest stands in other maps of the studio too. In Acclivity it is 11,905 of 176,497. In the middle one, about 11,905 characters are its own.

The rest is one machine that they all share: switches at the top, blocks under `if`, and the same order in every file. So a giant is built in two parts:

1. **The machine**, written once and tested well: start, food, mines, animals, Empire Wars, Death Match, Regicide.
2. **The map**: its lands, its woods, its ground, its looks.

---

### 58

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
> 46. LAND_GENERATION: 10 other lands (part 19)
> 47. LAND_GENERATION: 10 other lands; asks for ENORMOUS_MOUNTAIN_E
> 48. LAND_GENERATION: 10 other lands (part 20)
> 49. LAND_GENERATION: 10 other lands (part 21)
> 50. LAND_GENERATION: 10 other lands (part 22)
> 51. LAND_GENERATION: 10 other lands (part 23)
> 52. LAND_GENERATION: 10 other lands; asks for ENORMOUS_MOUNTAIN_F
> 53. LAND_GENERATION: 10 other lands (part 24)
> 54. LAND_GENERATION: 10 other lands (part 25)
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
> The script has 304,178 characters so far and stands in <LAND_GENERATION>. Still open: `if ENORMOUS_MOUNTAIN_E`.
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
> 			land_position rnd(54,56) 57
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
> 			land_position rnd(54,56) 59
> 			land_id 500
> 		}
> ```
>
> Write chapter 50 of 78, and only that: LAND_GENERATION: 10 other lands (part 22)
> Close every block that you open.

**Vitruvius:** > *[Map of 6,528 characters, whole in the lesson itself.]*

---

### 59

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Shipwreck: shallows azure, water medium and water shallow, with nine bands. It should also work as Empire Wars.
>
> Write no script yet. Give the table of contents: 18 numbered lines, in the order of the file. Each names its section, a colon, and what the chapter holds. The names of the map come first, then the sections in the order of the game: PLAYER_SETUP, LAND_GENERATION, ELEVATION_GENERATION, CLIFF_GENERATION, TERRAIN_GENERATION, CONNECTION_GENERATION, OBJECTS_GENERATION. Every player must get a Town Center, villagers and a king for Regicide.

**Vitruvius:** 1. before the first section: 159 names (MAPSCALE_MODIFIER, STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, M_STRAGGLER and 37 more); asks for ANTIQUITY_MODE, THEME_SELECTION, OVERWRITES, MAP_CONSTANTS and 5 more
2. PLAYER_SETUP: 3 names (CONFINED_INCREASE, WATER_DEFAULT); 4 changes to the game with `effect_amount`; asks for CONFINED_SETUP
3. LAND_GENERATION: 34 names (CIRCLE_TILES, CIRCLE_BASE, CIRCLE_CLUMPING, CIRCLE_AVOIDANCE and 4 more); 20 other lands; asks for MAPSIZE_MINI, MAPSIZE_TINY, MAPSIZE_SMALL, MAPSIZE_MEDIUM and 13 more
4. LAND_GENERATION: 25 other lands; asks for SHALLOW_GENERATION_B
5. LAND_GENERATION: 24 other lands; asks for SHALLOW_GENERATION_A, SHALLOW_GENERATION_B
6. LAND_GENERATION: 25 other lands; asks for SHALLOW_GENERATION_A
7. LAND_GENERATION: the lands of the players; 40 other lands; asks for SHALLOW_GENERATION_B, SHALLOW_GENERATION_A, MAPSIZE_BELOW_SMALL, MAPSIZE_SMALL and 2 more
8. ELEVATION_GENERATION and CLIFF_GENERATION and TERRAIN_GENERATION: hills; 37 patches of ground (BASE_TERRAIN, PLACEHOLDER_TERRAIN_A, MIDDLE_TERRAIN, MIDDLE_EDGE); asks for COLLAPSE
9. TERRAIN_GENERATION: 33 patches of ground (MIDDLE_TERRAIN, PLACEHOLDER_TERRAIN_A, MIDDLE_EDGE, COASTAL_TERRAIN, CENTRE_TERRAIN); asks for COLLAPSE, MAPSIZE_MINI, MAPSIZE_TINY, MAPSIZE_SMALL and 11 more
10. TERRAIN_GENERATION: 40 patches of ground (PLACEHOLDER_TERRAIN_A, MIDDLE_TERRAIN, CENTRE_TERRAIN, CENTRE_BLEND, BASE_FOREST_EDGE, BASE_FOREST and 14 more); asks for MAPSIZE_ABOVE_TINY
11. TERRAIN_GENERATION: 48 patches of ground (BASE_TERRAIN, MIDDLE_TERRAIN); asks for COLLAPSE
12. OBJECTS_GENERATION: remarks and small settings
13. OBJECTS_GENERATION: 16 names (RESOURCE_SPACING_DEFAULT, RESOURCE_SPACING_FAR, RESOURCE_RESTRICTION, VILLAGER_DISTANCE and 12 more); 8 objects (PLACEHOLDER_GENERIC, REVEALER_TEMPORARY_MEDIUM); asks for TERRAIN_DEBUGGING, PRELIMINARIES
14. OBJECTS_GENERATION: 4 objects (FORAGE_BUSH, PLACEHOLDER_GENERIC, GOLD); asks for INFINITE_RESOURCES
15. OBJECTS_GENERATION: 3 objects (STONE, PLACEHOLDER_GENERIC, HERDABLE_B)
16. OBJECTS_GENERATION: 2 objects (HERDABLE_A, HUNTABLE_SMALL_B)
17. OBJECTS_GENERATION: 6 objects (HUNTABLE_B, LUREABLE_B, FURBEARER_B)
18. OBJECTS_GENERATION: 11 names (PREDATOR_GROUPS, SALTWATER_COUNT, STRAGGLER_CAA_A, RELIC_ZONE_DISTANCE and 7 more); 19 objects (M_STRAGGLER, PLACEHOLDER_GENERIC_TILE, SHIPWRECK_TRANSPORT, PLACEHOLDER_HYBRID_TILE, BARRELS, TARGET_A and 8 more); asks for DEATH_MATCH, EXTRA_STUFF, EMPIRE_WARS_MODE, ESCALATION_MODE and 1 more

---

### 60

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Murkwood: shallows yellow, water shallow and bogland. It should also work as Empire Wars.
>
> The table of contents:
> 1. PLAYER_SETUP: 36 names (MAPSCALE_MODIFIER, HERDABLE_A, HERDABLE_B, S_STRAGGLER and 31 more); 2 changes to the game with `effect_amount`; asks for OVERWRITES, MAP_CONSTANTS, INDOMALAYAN_TROPICAL, EMPIRE_WARS_MODE and 1 more
> 2. LAND_GENERATION: 37 names (MAINLAND_LOCK_CHANCE, GENERATE_LAND_1, GENERATE_LAND_2, GENERATE_LAND_3 and 5 more); the lands of the players; 9 other lands; asks for NOMAD_START, 1_PLAYER_GAME, 2_PLAYER_GAME, 3_PLAYER_GAME and 27 more
> 3. ELEVATION_GENERATION and CLIFF_GENERATION and TERRAIN_GENERATION: hills; 37 patches of ground (SHALLOWS_SWAMP, PLACEHOLDER_TERRAIN_A, PLACEHOLDER_TERRAIN_B, SHALLOWS_YELLOW, OUTSIDE_FOREST, PLACEHOLDER_TERRAIN_C)
> 4. TERRAIN_GENERATION: 52 patches of ground (PLACEHOLDER_TERRAIN_C, SHALLOWS_YELLOW, OUTSIDE_FOREST, OUTSIDE_FOREST_VARIATION_A, BOULDER_TERRAIN, OUTSIDE_FOREST_VARIATION_B and 15 more); asks for COLLAPSE, EMPIRE_WARS_MODE
> 5. OBJECTS_GENERATION: 4 names (RESOURCE_SPACING_DEFAULT, RESOURCE_SPACING_FAR, RESOURCE_RESTRICTION, PRELIMINARIES); 27 objects (PLACEHOLDER_GENERIC_TILE, TREE_REEDS, GRASS_SINGLE_GREEN, PLACEHOLDER_HYBRID_TILE, PLACEHOLDER_GENERIC); asks for TERRAIN_DEBUGGING, PRELIMINARIES
> 6. OBJECTS_GENERATION: 16 names
> 7. OBJECTS_GENERATION: 4 objects
> 8. OBJECTS_GENERATION: 6 objects
> 9. OBJECTS_GENERATION: 9 names
>
> Write chapter 1 of 9, and only that: PLAYER_SETUP: 36 names (MAPSCALE_MODIFIER, HERDABLE_A, HERDABLE_B, S_STRAGGLER and 31 more); 2 changes to the game with `effect_amount`; asks for OVERWRITES, MAP_CONSTANTS, INDOMALAYAN_TROPICAL, EMPIRE_WARS_MODE and 1 more
> Close every block that you open.

**Vitruvius:** ```rms
/*

	Murkwood by Forgotten Empires
	Idea by LaochraGael

	Created: 06/01/2025
	Updated: N/A
	
	Version: 1.0

*/

#const MAPSCALE_MODIFIER 1.15
#include_drs includes/scaling.inc

/* ----------------------------------- Debug Settings */

/* #define DEBUG_MODE */
/* #define TERRAIN_DEBUGGING */
/* #define EMPIRE_WARS_TESTING */
#define COLLAPSE

/* ----------------------------------- Generation Settings */

#define INDOMALAYAN_TROPICAL
/* #define CENTRALISE_SPAWN */
/* #define RESTRICTED_SPAWN */

/* ----------------------------------- Nomad Settings */

#define NOMAD_MAP
#define NOMAD_SCATTERED
/* #define NOMAD_UNIT */
#define NOMAD_TREATY
#define NOMAD_HERDABLE

/* ----------------------------------- Themes & Overwrites */

#define OVERWRITES
if OVERWRITES
	#const HERDABLE_A 1142 /* Water Buffalo */
	#const HERDABLE_B 1142 /* Water Buffalo */
endif

#define MAP_CONSTANTS
if MAP_CONSTANTS
	if INDOMALAYAN_TROPICAL
		#const S_STRAGGLER 1984 /* Lush Bamboo */
		#const O_STRAGGLER 1984 /* Lush Bamboo */
		#const COAST_STRAGGLER 2025 /* Willow Tree */
		
		#const BEACH_TERRAIN 52

		#const BASE_FOREST 113
		#const BASE_FOREST_INSIDE_A 10
		#const BASE_FOREST_INSIDE_B 104
		#const BASE_FOREST_VARIATION 18

		#const BASE_TERRAIN 76
		#const BASE_BLEND_A 0
		#const BASE_BLEND_B 60
		#const BASE_BLEND_C 5
		#const BASE_BLEND_D 3

		#const COASTAL_TERRAIN 0
		#const BOULDER_TERRAIN 107

		#const OUTSIDE_FOREST 18
		#const OUTSIDE_FOREST_VARIATION_A 10
		#const OUTSIDE_FOREST_VARIATION_B 104
		#const OUTSIDE_FOREST_EDGE_A 113
		#const OUTSIDE_FOREST_EDGE_B 19

		#const AESTHETIC_A 1366 /* Flower Plant */
		#const AESTHETIC_B 820 /* Grave */
	endif
endif
endif

#include_drs includes/themes.inc
#include_drs includes/constants.inc
#include_drs includes/decay.inc

<PLAYER_SETUP>
	#include_drs includes/preliminaries.inc
	#include_drs includes/gaia_civilisation.inc

	#define WATER_DEFAULT
	#include_drs includes/water_preset.inc
	water_definition WD_SWAMP

	if EMPIRE_WARS_MODE
		random_placement
	else
		direct_placement
	endif

	ai_info_map_type NOMAD 1 0

	effect_amount GAIA_UPGRADE_UNIT TREE_OAK_FOREST TREE_MAPLE_AUTUMN 0
	effect_amount GAIA_UPGRADE_UNIT TREE_PINE TREE_WILLOW 0

	if CONFINED_SETUP
		#const CONFINED_INCREASE 1.2
	else
		#const CONFINED_INCREASE 1
	endif
```

> **They ask:** This chapter cannot be joined yet:
> - there is an `endif` too many
>
> Write the whole chapter again, mended.

**Vitruvius:** ```rms
/*

	Murkwood by Forgotten Empires
	Idea by LaochraGael

	Created: 06/01/2025
	Updated: N/A
	
	Version: 1.0

*/

#const MAPSCALE_MODIFIER 1.15
#include_drs includes/scaling.inc

/* ----------------------------------- Debug Settings */

/* #define DEBUG_MODE */
/* #define TERRAIN_DEBUGGING */
/* #define EMPIRE_WARS_TESTING */
#define COLLAPSE

/* ----------------------------------- Generation Settings */

#define INDOMALAYAN_TROPICAL
/* #define CENTRALISE_SPAWN */
/* #define RESTRICTED_SPAWN */

/* ----------------------------------- Nomad Settings */

#define NOMAD_MAP
#define NOMAD_SCATTERED
/* #define NOMAD_UNIT */
#define NOMAD_TREATY
#define NOMAD_HERDABLE

/* ----------------------------------- Themes & Overwrites */

#define OVERWRITES
if OVERWRITES
	#const HERDABLE_A 1142 /* Water Buffalo */
	#const HERDABLE_B 1142 /* Water Buffalo */
endif

#define MAP_CONSTANTS
if MAP_CONSTANTS
	if INDOMALAYAN_TROPICAL
		#const S_STRAGGLER 1984 /* Lush Bamboo */
		#const O_STRAGGLER 1984 /* Lush Bamboo */
		#const COAST_STRAGGLER 2025 /* Willow Tree */
		
		#const BEACH_TERRAIN 52

		#const BASE_FOREST 113
		#const BASE_FOREST_INSIDE_A 10
		#const BASE_FOREST_INSIDE_B 104
		#const BASE_FOREST_VARIATION 18

		#const BASE_TERRAIN 76
		#const BASE_BLEND_A 0
		#const BASE_BLEND_B 60
		#const BASE_BLEND_C 5
		#const BASE_BLEND_D 3

		#const COASTAL_TERRAIN 0
		#const BOULDER_TERRAIN 107

		#const OUTSIDE_FOREST 18
		#const OUTSIDE_FOREST_VARIATION_A 10
		#const OUTSIDE_FOREST_VARIATION_B 104
		#const OUTSIDE_FOREST_EDGE_A 113
		#const OUTSIDE_FOREST_EDGE_B 19

		#const AESTHETIC_A 1366 /* Flower Plant */
		#const AESTHETIC_B 820 /* Grave */
	endif
endif

#include_drs includes/themes.inc
#include_drs includes/constants.inc
#include_drs includes/decay.inc

<PLAYER_SETUP>
	#include_drs includes/preliminaries.inc
	#include_drs includes/gaia_civilisation.inc

	#define WATER_DEFAULT
	#include_drs includes/water_preset.inc
	water_definition WD_SWAMP

	if EMPIRE_WARS_MODE
		random_placement
	else
		direct_placement
	endif

	ai_info_map_type NOMAD 1 0

	effect_amount GAIA_UPGRADE_UNIT TREE_OAK_FOREST TREE_MAPLE_AUTUMN 0
	effect_amount GAIA_UPGRADE_UNIT TREE_PINE TREE_WILLOW 0

	if CONFINED_SETUP
		#const CONFINED_INCREASE 1.2
	else
		#const CONFINED_INCREASE 1
	endif
```

---

### 61

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Northern Isles: snow light, with wall and monastery. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 3 names (THEME_COLD, COLLAPSE, NOMAD_UNIT)
> 2. before the first section: 31 names (PREDATOR_A, PREDATOR_B, LUMBERJACK_TERRAIN, BEACH_TERRAIN and 27 more); asks for OVERWRITES, MAP_CONSTANTS
> 3. before the first section: 145 names (WATER_A, WATER_B, WATER_C, TERRAIN_SHALLOWS and 48 more); asks for THEME_CONSTANTS, THEME_CUSTOM, THEME_EUROPEAN, TWO_A and 13 more
> 4. before the first section: 152 names (TERRAIN_RESTRICT, TERRAIN_ROAD, S_STRAGGLER, O_STRAGGLER and 24 more); asks for SIX_A, SIX_B, SIX_C, SIX_D and 9 more
> 5. before the first section: 139 names (NOMAD_SCOUT, WILDLIFE, WATER_A, WATER_B and 24 more); asks for THREE_A, THREE_B, THREE_C, THEME_AFRICAN and 11 more
> 6. before the first section: 103 names (NERITIC_A, AQUATIC_A, AQUATIC_B, BIRD_A and 23 more); asks for TWO_A, TWO_B, THREE_A, THREE_B and 9 more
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
> The script has 613 characters so far and stands in no section yet. No `if` is open.
>
> Names that exist: NOMAD_UNIT, COLLAPSE, THEME_COLD.
>
> The last lines:
> ```rms
> /*
>
> 	Northern Isles by Chrazini
> 	Created: 24-04-2021
> 	Updated: 02-12-2021
>
> 	Version: 2.5
> 	BSV: 9.1.1
> 	Compatibility: Definitive Edition
>
> */
>
>
>
>
> /* ------------------------------------------ */
> /* ------------ General Settings ------------ */
> /* ------------------------------------------ */
>
> 	#define THEME_COLD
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
> Write chapter 2 of 35, and only that: before the first section: 31 names (PREDATOR_A, PREDATOR_B, LUMBERJACK_TERRAIN, BEACH_TERRAIN and 27 more); asks for OVERWRITES, MAP_CONSTANTS
> Close every block that you open.

**Vitruvius:** ```rms
/* ----------------------------------------------------- */
/* ------------ Spawn & Generation Settings ------------ */
/* ----------------------------------------------------- */

	/* #define CENTRALISE_SPAWN */
	/* #define RESTRICTED_SPAWN */
	#define CLOSE_PROXIMITY

	/* #define ENABLE_WALLS */
	/* #define CORNER_PIECES */

/* ------------------------------------------------ */
/* ------------ Miscellaneous Settings ------------ */
/* ------------------------------------------------ */

	#define REGICIDE_BUILDING
	/* #define REGICIDE_QUEEN */
	#define BALANCED_RELICS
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
	/* #define ENABLE_FORAGERS */
	/* #define ENABLE_HUNTERS */
	/* #define ENABLE_FISHERMEN */
	#define ENABLE_DOCK

#define OVERWRITES
if OVERWRITES
	#const PREDATOR_A 486
	#const PREDATOR_B 486
endif

#define MAP_CONSTANTS
if MAP_CONSTANTS
	#const LUMBERJACK_TERRAIN 100
	#const BEACH_TERRAIN 108

	#const SPAWN_FOREST 19
	#const SPAWN_FOREST_VARIATION_A 21
	#const SPAWN_FOREST_VARIATION_B 106
	#const SPAWN_TERRAIN 100
	#const SPAWN_BLEND_A 5
	#const SPAWN_BLEND_B 0
	#const SPAWN_BLEND_C 3

	#const BASE_PLACEHOLDER 32
	#const BASE_FOREST 10
	#const BASE_TERRAIN 0
	#const BASE_BLEND_A 5
	#const BASE_BLEND_B 100
	#const BASE_BLEND_C 9

	#const STRAGGLER_FOREST 19

	#const ISLAND_TERRAIN 76
	#const ISLAND_BLEND 100

	#const EDGE_TERRAIN 40
endif

#define THEME_CONSTANTS
```

---

### 62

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
> 8. OBJECTS_GENERATION: 4 names
>
> The script has 11,192 characters so far and stands in <CLIFF_GENERATION>. No `if` is open.
>
> Names that exist: OUTSIDE_FOREST = 55, OUTSIDE_TERRAIN_BLEND = 101, OUTSIDE_TERRAIN = 4, RESTRICTIVE_TERRAIN = 101, SPAWN_BLEND_D = 76, SPAWN_BLEND_C = 5, SPAWN_BLEND_B = 0, SPAWN_BLEND_A = 77, SPAWN_TERRAIN = 60, SPAWN_FOREST_VARIATION = 110, SPAWN_FOREST_EDGE = 19, SPAWN_FOREST = 10, SPARSE_FOREST, BEACH_TERRAIN = 52, GENERATE_LAND_8, GENERATE_LAND_7, GENERATE_LAND_6, GENERATE_LAND_5, GENERATE_LAND_4, GENERATE_LAND_3, GENERATE_LAND_2, GENERATE_LAND_1, CONFINED_INCREASE = 1, WATER_POND, and 22 more.
>
> The last lines:
> ```rms
> 			land_position rnd(15,85) rnd(15,85)
> 			assign_to AT_TEAM -10 0 0
> 		}
> 	endif
>
> 	if GENERATE_LAND_6
> 		create_land
> 		{
> 			terrain_type BEACH_TERRAIN
> 			number_of_tiles 0
> 			base_size 0
> 			land_position rnd(15,85) rnd(15,85)
> 			assign_to AT_TEAM -10 0 0
> 		}
> 	endif
>
> 	if GENERATE_LAND_7
> 		create_land
> 		{
> 			terrain_type BEACH_TERRAIN
> 			number_of_tiles 0
> 			base_size 0
> 			land_position rnd(15,85) rnd(15,85)
> 			assign_to AT_TEAM -10 0 0
> 		}
> 	endif
>
> 	if GENERATE_LAND_8
> 		create_land
> 		{
> 			terrain_type BEACH_TERRAIN
> 			number_of_tiles 0
> 			base_size 0
> 			land_position rnd(15,85) rnd(15,85)
> 			assign_to AT_TEAM -10 0 0
> 		}
> 	endif
>
> <ELEVATION_GENERATION>
> 	create_elevation 5
> 	{
> 		enable_balanced_elevation
> 		base_terrain BEACH_TERRAIN
>
> 		number_of_tiles (512 * MAPSCALE_AREA)
> 		number_of_clumps (32 * MAPSCALE_AREA)
> 	}
>
> <CLIFF_GENERATION>
> 	#include_drs includes/cliffs.inc
> 	cliff_type CLIFF_TYPE
> ```
>
> Write chapter 3 of 8, and only that: TERRAIN_GENERATION: 42 patches of ground (OUTSIDE_FOREST, SPAWN_TERRAIN, OUTSIDE_TERRAIN_BLEND, SPAWN_FOREST_EDGE, SPAWN_FOREST, SPAWN_FOREST_VARIATION and 5 more); asks for SPARSE_FOREST
> Close every block that you open.

**Vitruvius:** > *[Map of 6,299 characters, whole in the lesson itself.]*

---

### 63

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Pag: leaves, grass and mediterranean forest, with sheep, dragontree and orangebush.
>
> The table of contents:
> 1. PLAYER_SETUP and LAND_GENERATION: 43 names (GRAVEL, BEACH_BUILDABLE, T1_UP, T1_DOWN and 10 more); 7 other lands; asks for 2_TEAM_GAME, FIXED_POSITIONS, 4_PLAYER_GAME, TEAM1_SIZE2 and 24 more
> 2. ELEVATION_GENERATION: 12 other lands; hills; asks for TINY_MAP, SMALL_MAP, ASSIGN_LAND_8, BALANCED_TEAMS and 10 more
> 3. TERRAIN_GENERATION and CONNECTION_GENERATION: 45 patches of ground (GRAVEL, DLC_BEACH2, DLC_DESERTGRAVEL, LEAVES, MEDITERRANEAN_FOREST, DIRT and 6 more); roads; asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 4 more
> 4. OBJECTS_GENERATION: 27 objects (DLC_DRAGONTREE, TOWN_CENTER, VILLAGER, SCOUT, KING, DLC_ORANGEBUSH and 15 more); asks for REGICIDE
>
> The script has 6,725 characters so far and stands in <LAND_GENERATION>. No `if` is open.
>
> Names that exist: ASSIGN_LAND_9, ASSIGN_LAND_8, BALANCED_TEAMS, T1_DOWN, T1_UP, BEACH_BUILDABLE = 80, ASSIGN_LAND_1, ASSIGN_LAND_6, ASSIGN_LAND_4, ASSIGN_LAND_2, ASSIGN_LAND_7, ASSIGN_LAND_3, ASSIGN_LAND_5, GRAVEL = 70.
>
> The last lines:
> ```rms
> 			if T1_UP
> 				if TEAM_POSITIONS assign_to AT_COLOR 2 0 0
> 				else assign_to AT_TEAM 2 0 0
> 				endif
> 			elseif T1_DOWN
> 				if TEAM_POSITIONS assign_to AT_COLOR 1 0 0
> 				else assign_to AT_TEAM 1 0 0
> 				endif
> 			endif
> 		else assign_to AT_TEAM -10 0 0
> 		endif
> 	endif
> }
> create_land {
> 	terrain_type DESERT
> 	if TINY_MAP land_percent 5
> 	elseif SMALL_MAP land_percent 5
> 	else land_percent 4
> 	endif
> 	base_size 12
> 	land_position 30 70
> 	right_border 50
> 	top_border 50
> 	left_border 10
> 	bottom_border 10
> 	border_fuzziness 5
> 	clumping_factor 5
> 	zone 1
> 	other_zone_avoidance_distance 6
> 	if ASSIGN_LAND_7
> 		if BALANCED_TEAMS
> 			if T1_UP
> 				if TEAM_POSITIONS assign_to AT_COLOR 4 0 0
> 				else assign_to AT_TEAM 2 0 0
> 				endif
> 			elseif T1_DOWN
> 				if TEAM_POSITIONS assign_to AT_COLOR 3 0 0
> 				else assign_to AT_TEAM 1 0 0
> 				endif
> 			endif
> 		else assign_to AT_TEAM -10 0 0
> 		endif
> 	endif
> }
> ```
>
> Write chapter 2 of 4, and only that: ELEVATION_GENERATION: 12 other lands; hills; asks for TINY_MAP, SMALL_MAP, ASSIGN_LAND_8, BALANCED_TEAMS and 10 more
> Close every block that you open.

**Vitruvius:** > *[Map of 3,670 characters, whole in the lesson itself.]*

> **They ask:** This chapter cannot be joined yet:
> - a block `{ }` or a lot `start_random` is left open at the end: the chapter was cut off or not closed
>
> Write the whole chapter again, mended.

**Vitruvius:** > *[Map of 4,395 characters, whole in the lesson itself.]*

---

[Next page](great_v1_05.md)
