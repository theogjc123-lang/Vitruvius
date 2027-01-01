# Giant maps, chapter by chapter, page 29 of 30

### 431

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Wi C Atacama: desert, grass2 and palm desert, with sheep, hawk and macaw.
>
> The table of contents:
> 1. PLAYER_SETUP and LAND_GENERATION and TERRAIN_GENERATION: 1 name (MEGARANDOM_MODE); the lands of the players; 1 other land; 3 patches of ground (PALM_DESERT, JUNGLE, WATER)
> 2. OBJECTS_GENERATION: 36 names (SCOUTS, SPEARMAN_, VEZICKA, MALAVEZICKA and 27 more); 16 objects (TOWN_CENTER, SCOUT, SPEARMAN, WATCH_TOWER, OUTPOST, VILLAGER and 7 more); asks for MEGARANDOM_MODE, SCOUTS, SPEARMAN_, VEZICKA and 33 more
> 3. OBJECTS_GENERATION: 36 names (STORMY_DOG, APPLESROTTEN, APPLESHUGE, APPLESBIG and 29 more); 17 objects (FORAGE, GOLD, STONE, RELIC, HAWK, MACAW and 4 more); asks for DEATH_MATCH, APPLESHUGE, APPLESBIG, APPLESCOOL and 26 more
>
> Write chapter 1 of 3, and only that: PLAYER_SETUP and LAND_GENERATION and TERRAIN_GENERATION: 1 name (MEGARANDOM_MODE); the lands of the players; 1 other land; 3 patches of ground (PALM_DESERT, JUNGLE, WATER)
> Close every block that you open.

**Vitruvius:** ```rms
/* WiC_Map_Pack 2014 made by HJ. Version 1.0 21 maps.  */
/* To be used in War is Coming AoC Tournament and for community after the event. */

/* ************************************ */
<PLAYER_SETUP>
  random_placement

/* ****************************************************** */

#define MEGARANDOM_MODE

<LAND_GENERATION>

/* Random Terrain Types */

base_terrain DESERT

create_player_lands
{
     terrain_type DESERT
     land_percent 50
     base_size 20
     border_fuzziness 20
     clumping_factor 20
     left_border 5
     right_border 5
     top_border 5
     bottom_border 5
     /* no zone given, each player in seperate zone */
     other_zone_avoidance_distance 0
}

create_land
{
     terrain_type GRASS2
     land_percent 25
     border_fuzziness 10
     clumping_factor 15
     land_id 3
     left_border 26
     right_border 26
     top_border 26
     bottom_border 26
}

/* **************************************** */
<TERRAIN_GENERATION>

/* FOREST */

create_terrain PALM_DESERT
{
     base_terrain DESERT
     spacing_to_other_terrain_types 5
     land_percent 5
     number_of_clumps 100
     set_avoid_player_start_areas
     set_scale_by_groups
}

create_terrain JUNGLE
{
     base_terrain GRASS2
     spacing_to_other_terrain_types 0
     land_percent 3
     number_of_clumps 20
}

/* Water */

create_terrain WATER
{
     base_terrain GRASS2
     number_of_clumps 10
     spacing_to_other_terrain_types 0
     number of tiles 150
}
```

---

### 432

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Elysium Nomad: water, med water and deep water, with goose, horse and transport ship.
>
> The table of contents:
> 1. before the first section: 145 names
> 2. before the first section: 154 names
> 3. before the first section: 155 names (PLAYER_LAND_LAYER_3, PLAYER_LAND_LAYER_4, PLAYER_LAND_LAYER_5, NEUTRAL_LAYER_1 and 64 more); asks for JUNGLE_MAP, AUTUMN_MAP
> 4. before the first section: 175 names (PLAYER_BOAR, PLAYER_SHEEP, PLAYER_DEER, NEUTRAL_BOAR and 72 more); asks for ASIAN_MAP
> 5. PLAYER_SETUP and LAND_GENERATION and ELEVATION_GENERATION: 17 names (TOO_MANY_PLAYERS); 1 change to the game with `effect_amount`; the lands of the players; 9 other lands; hills; asks for NOMAD_VERSION, 8_PLAYER_GAME, TINY_MAP, SMALL_MAP and 9 more
> 6. TERRAIN_GENERATION: 41 patches of ground (SWAMP_TERRAIN, SWAMP_LAYER_1, HILL_TERRAIN, HILL_MED_LAYER, HILL_TOP_LAYER, PLAYER_LAND_FOREST and 21 more); asks for DESERT_MAP, SAVANNAH_MAP, TROPICAL_MAP, FROZEN_MAP and 2 more
> 7. CONNECTION_GENERATION and OBJECTS_GENERATION: roads; 16 objects (SWAMP_FILLER_TREE, REED_TREE, VILLAGER, HORSE, KING, TRANSPORT_SHIP and 3 more); asks for FROZEN_MAP, DESERT_MAP, SAVANNAH_MAP, TROPICAL_MAP and 9 more
> 8. OBJECTS_GENERATION: 20 objects (COMMON_FORAGE, GOLD, STONE, DLC_PIG, PLAYER_BOAR, PLAYER_SHEEP and 8 more); asks for NOMAD_VERSION
> 9. OBJECTS_GENERATION: 26 objects (STONE, GOLD, HILL_SHEEP, HILL_DEER, HILL_PREDATOR, HILL_TREE and 17 more); asks for NOMAD_VERSION
> 10. OBJECTS_GENERATION: 18 objects (SWAMP_FORAGE, ONGRID_PLACEHOLDER_1, DLC_GOOSE, BOAR, SWAMP_PREDATOR, SWAMP_FOREST_UPGRADE and 9 more); asks for NOMAD_VERSION
>
> The script has 39,564 characters so far and stands in <TERRAIN_GENERATION>. No `if` is open.
>
> Names that exist: REED_TREE = 1350, REED_SHALLOWS = 90, SWAMP_FOREST = 55, SWAMP_TERRAIN = 54, RIVER_TERRAIN = 58, LAKE_TERRAIN = 1, SWAMP_FILLER_TREE = 1250, MAP_BASE_FOREST = 88, NEUTRAL_LAND_FOREST = 19, PLAYER_LAND_FOREST = 20, LOW_MAP_BASE_TERRAIN = 100, SANDBANK_TERRAIN = 107, SHALLOWS_TYPE = 4, HILL_TERRAIN = 70, NEUTRAL_LAND_TERRAIN = 0, PLAYER_LAND_TERRAIN = 12, MAP_BASE_TERRAIN = 9, FROZEN_MAP, TROPICAL_MAP, SAVANNAH_MAP, DESERT_MAP, NOMAD_VERSION, TOO_MANY_PLAYERS, ONGRID_PLACEHOLDER_1 = 278, and 62 more.
>
> The last lines:
> ```rms
> 	number_of_clumps rnd(4,8)
> 	set_scale_by_groups
> 	terrain_mask 1
> }
> create_terrain NEUTRAL_LAYER_2 {
> 	base_terrain NEUTRAL_LAND_TERRAIN
> 	land_percent rnd(2,4)
> 	number_of_clumps rnd(4,8)
> 	set_scale_by_groups
> 	terrain_mask 1
> }
>
> /* map base terrain forests */
> create_terrain MAP_BASE_FOREST {
> 	base_terrain LOW_MAP_BASE_TERRAIN
> 	base_layer MAP_BASE_LAYER_1
> 	land_percent rnd(1,2)
> 	number_of_clumps rnd(6,16)
> 	set_scale_by_groups
> 	spacing_to_other_terrain_types 0
> 	terrain_mask 2
> }
> create_terrain MAP_BASE_FOREST {
> 	base_terrain LOW_MAP_BASE_TERRAIN
> 	base_layer MAP_BASE_LAYER_1
> 	land_percent 1
> 	number_of_clumps rnd(4,14)
> 	set_scale_by_groups
> 	spacing_to_other_terrain_types 0
> 	terrain_mask 2
> }
>
> create_terrain MAP_BASE_LAYER_2 {
> 	base_terrain LOW_MAP_BASE_TERRAIN
> 	base_layer MAP_BASE_LAYER_1
> 	land_percent rnd(4,8)
> 	number_of_clumps rnd(6,10)
> 	set_scale_by_groups
> 	terrain_mask 1
> }
> ```
>
> Write chapter 7 of 10, and only that: CONNECTION_GENERATION and OBJECTS_GENERATION: roads; 16 objects (SWAMP_FILLER_TREE, REED_TREE, VILLAGER, HORSE, KING, TRANSPORT_SHIP and 3 more); asks for FROZEN_MAP, DESERT_MAP, SAVANNAH_MAP, TROPICAL_MAP and 9 more
> Close every block that you open.

**Vitruvius:** > *[Map of 5,548 characters, whole in the lesson itself.]*

---

### 433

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
> 17. OBJECTS_GENERATION: 38 objects
> 18. OBJECTS_GENERATION: 2 names
> 19. OBJECTS_GENERATION: 10 objects
> 20. OBJECTS_GENERATION: 14 objects
> 21. OBJECTS_GENERATION: 8 objects
> 22. OBJECTS_GENERATION: 1 name
> 23. OBJECTS_GENERATION: 9 objects
> 24. OBJECTS_GENERATION: 13 names (EXTRA_STUFF, LM_A, LF_A, LM_B and 9 more); 22 objects (PH_WATER_ON, TREE_REEDS, LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF, FARM); asks for EXTRA_STUFF, EMPIRE_WARS_MODE, CENTRALISE_OBJECT, LM_A and 11 more
> 25. OBJECTS_GENERATION: 14 objects (PH_GENERIC_OFF, MILL, VILLAGER, PH_GENERIC_ON, MINING_CAMP); asks for ENABLE_FORAGERS, ENABLE_HUNTERS, ENABLE_FISHERMEN, ENABLE_DOCK
> 26. OBJECTS_GENERATION: 6 objects (LUMBER_CAMP, VILLAGER, PH_GENERIC_OFF)
> 27. OBJECTS_GENERATION: 4 names (LM_A, LF_A, LM_B, LF_B); 9 objects (LUMBER_CAMP, VILLAGER, PH_GENERIC_OFF, HOUSE, BARRACKS, BLACKSMITH and 2 more); asks for ESCALATION_MODE, CENTRALISE_OBJECT, LM_A, LF_A
> 28. OBJECTS_GENERATION: 8 names (LM_C, LF_C, LM_D, LF_D and 4 more); 19 objects (LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF, LUMBER_CAMP, VILLAGER, HOUSE); asks for CENTRALISE_OBJECT, LM_B, LF_B, LM_C and 8 more
> 29. OBJECTS_GENERATION: 1 name (AESTHETICS); 16 objects (BIRD_A, BIRD_B, BOULDER_A, BOULDER_B, TREE_ACACIA, PH_GENERIC_ON and 1 more); asks for AESTHETICS
> 30. OBJECTS_GENERATION: 3 objects (RELIC); asks for BALANCED_RELICS, LUDIKRIS_MAP, 1_PLAYER_GAME, 2_PLAYER_GAME and 12 more
>
> The script has 157,129 characters so far and stands in <OBJECTS_GENERATION>. Still open: `the else of TERRAIN_DEBUGGING`, then `if EXTRA_STUFF`, then `elseif ESCALATION_MODE`.
>
> Names that exist: LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LAZY_FEMALE = 851, LAZY_MALE = 1285, PH_GENERIC_OFF = 649, CENTRALISE_OBJECT, LUMBER_CAMP = 562, HOUSE = 70, VILLAGER = 83, LF_A, LM_A, EXTRA_STUFF, LIMIT_GENERATION, TOWN_HERDABLE, VILLAGER_BLOCKER = 623, LAZY_VILLAGER = 1285, and 832 more.
>
> Actor areas that are taken: 1000 (PH_GENERIC_OFF), 1001 (MILL), 1100 (VILLAGER), 1030 (PH_GENERIC_ON), 1130 (PH_GENERIC_ON), 1010 (PH_GENERIC_OFF), 1011 (MINING_CAMP), 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1300 (HOUSE), 1310 (BARRACKS), 1320 (BLACKSMITH).
>
> The last lines:
> ```rms
> 				  percent_chance 50 #define LF_A
> 				end_random
>
> 				if CENTRALISE_OBJECT
> 				  if LM_A
> 				   create_object LAZY_MALE
> 				  elseif LF_A
> 				   create_object LAZY_FEMALE
> 				  endif
> 				else
> 				  create_object PH_GENERIC_OFF
> 				endif
> 				{
> 				  set_place_for_every_player
> 				  min_distance_to_players 1
> 				  actor_area_to_place_in 2000 /* EW Herdable */
>
> 				  actor_area 1000
> 				  actor_area_radius 0
>
> 				  avoid_actor_area 1000 /* Villager */
> 				  avoid_actor_area 5102 /* Villager Avoider */
> 				  avoid_actor_area 5103 /* Blocking Seventh Villager */
>
> 				  if CENTRALISE_OBJECT
> 				  else
> 				    if LM_A
> 				     second_object LAZY_MALE
> 				    elseif LF_A
> 				      second_object LAZY_FEMALE
> 				    endif
> 				  endif
> 				}
>
> 				start_random
> 				  percent_chance 50 #define LM_B
> 				  percent_chance 50 #define LF_B
> 				end_random
> ```
>
> Write chapter 28 of 30, and only that: OBJECTS_GENERATION: 8 names (LM_C, LF_C, LM_D, LF_D and 4 more); 19 objects (LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF, LUMBER_CAMP, VILLAGER, HOUSE); asks for CENTRALISE_OBJECT, LM_B, LF_B, LM_C and 8 more
> Close every block that you open.

**Vitruvius:** > *[Map of 6,927 characters, whole in the lesson itself.]*

---

### 434

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Ring Fortress: snow light, with monastery. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 3 names (THEME_COLD, COLLAPSE, NOMAD_UNIT)
> 2. before the first section: 27 names (S_STRAGGLER, LUMBERJACK_TERRAIN, BEACH_TERRAIN, SPAWN_FOREST and 23 more); asks for OVERWRITES, MAP_CONSTANTS
> 3. before the first section: 145 names (WATER_A, WATER_B, WATER_C, TERRAIN_SHALLOWS and 48 more); asks for THEME_CONSTANTS, THEME_CUSTOM, THEME_EUROPEAN, TWO_A and 13 more
> 4. before the first section: 152 names (TERRAIN_RESTRICT, TERRAIN_ROAD, S_STRAGGLER, O_STRAGGLER and 24 more); asks for SIX_A, SIX_B, SIX_C, SIX_D and 9 more
> 5. before the first section: 139 names (NOMAD_SCOUT, WILDLIFE, WATER_A, WATER_B and 24 more); asks for THREE_A, THREE_B, THREE_C, THEME_AFRICAN and 11 more
> 6. before the first section: 103 names (NERITIC_A, AQUATIC_A, AQUATIC_B, BIRD_A and 23 more); asks for TWO_A, TWO_B, THREE_A, THREE_B and 9 more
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
> 21. OBJECTS_GENERATION: 1 name
> 22. OBJECTS_GENERATION: 12 names
> 23. OBJECTS_GENERATION: 12 objects
> 24. OBJECTS_GENERATION: 9 objects
> 25. OBJECTS_GENERATION: 1 name
> 26. OBJECTS_GENERATION: 3 objects
>
> The script has 612 characters so far and stands in no section yet. No `if` is open.
>
> Names that exist: NOMAD_UNIT, COLLAPSE, THEME_COLD.
>
> The last lines:
> ```rms
> /*
>
> 	Ring Fortress by Chrazini
> 	Created: 12-04-2021
> 	Updated: 02-12-2021
>
> 	Version: 2.4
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
> Write chapter 2 of 26, and only that: before the first section: 27 names (S_STRAGGLER, LUMBERJACK_TERRAIN, BEACH_TERRAIN, SPAWN_FOREST and 23 more); asks for OVERWRITES, MAP_CONSTANTS
> Close every block that you open.

**Vitruvius:** ```rms
/* ----------------------------------------------------- */
/* ------------ Spawn & Generation Settings ------------ */
/* ----------------------------------------------------- */

	/* #define CENTRALISE_SPAWN */
	/* #define RESTRICTED_SPAWN */
	#define CLOSE_PROXIMITY

	#define ENABLE_WALLS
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
	#define ENABLE_FORAGERS
	/* #define ENABLE_HUNTERS */
	/* #define ENABLE_DOCK */

#define OVERWRITES
if OVERWRITES
	#const S_STRAGGLER 1250
endif

#define MAP_CONSTANTS
if MAP_CONSTANTS
	#const LUMBERJACK_TERRAIN 0
	#const BEACH_TERRAIN 2

	#const SPAWN_FOREST 20
	#const SPAWN_TERRAIN 76
	#const SPAWN_BLEND_A 100
	#const SPAWN_BLEND_B 0

	#const BASE_FOREST 19
	#const BASE_FOREST_VARIATION_A 21
	#const BASE_FOREST_VARIATION_B 106
	#const BASE_TERRAIN 0
	#const BASE_BLEND_A 5
	#const BASE_BLEND_B 100
	#const BASE_BLEND_C 9

	#const STRAGGLER_FOREST 19

	#const TRELLE_TERRAIN 100
endif

#define THEME_CONSTANTS
```

---

### 435

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Wade, in the Tropical manner, with wall and monastery. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 67 names (LUREABLE_A, LUREABLE_B, BEACH_TERRAIN, SPAWN_FOREST_PLACEHOLDER and 63 more); asks for OVERWRITES, MAP_CONSTANTS
> 2. before the first section: 142 names (WATER_A, WATER_B, WATER_C, TERRAIN_SHALLOWS and 23 more); asks for THEME_CONSTANTS, THEME_CUSTOM, THEME_EUROPEAN, TWO_A and 13 more
> 3. before the first section: 144 names (PREDATOR_A, PREDATOR_B, NERITIC_A, AQUATIC_A and 24 more); asks for SIX_A, SIX_B, SIX_C, SIX_D and 10 more
> 4. before the first section: 227 names (UNGULATE_A, UNGULATE_B, LUREABLE_A, LUREABLE_B and 24 more); asks for THREE_A, THREE_B, THREE_C, TWO_A and 12 more
> 5. before the first section: 165 names (ORIGIN_PLACEHOLDER, PLACEHOLDER_TERRAIN, PLACEHOLDER_FOREST, REPLACE_A and 160 more); asks for CUSTOM_CONSTANTS, SECURE_FOREST, TERRAIN_CONSTANTS, WILD_ANIMALS
> 6. before the first section: 250 names
> 7. before the first section: 301 names
> 8. PLAYER_SETUP: 10 names
> 9. PLAYER_SETUP: 18 names
> 10. LAND_GENERATION and ELEVATION_GENERATION: the lands of the players
> 11. TERRAIN_GENERATION: 48 names
> 12. TERRAIN_GENERATION: 53 patches of ground
> 13. TERRAIN_GENERATION: 10 patches of ground
> 14. TERRAIN_GENERATION: 7 patches of ground
> 15. TERRAIN_GENERATION: 54 patches of ground
> 16. TERRAIN_GENERATION: 54 patches of ground
> 17. TERRAIN_GENERATION: 30 patches of ground
> 18. TERRAIN_GENERATION: 42 patches of ground
> 19. CONNECTION_GENERATION: 37 patches of ground
> 20. OBJECTS_GENERATION: remarks and small settings
> 21. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
> 22. OBJECTS_GENERATION: 24 objects
> 23. OBJECTS_GENERATION: 29 objects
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
> Write chapter 1 of 33, and only that: before the first section: 67 names (LUREABLE_A, LUREABLE_B, BEACH_TERRAIN, SPAWN_FOREST_PLACEHOLDER and 63 more); asks for OVERWRITES, MAP_CONSTANTS
> Close every block that you open.

**Vitruvius:** > *[Map of 3,694 characters, whole in the lesson itself.]*

---

### 436

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Dunesprings, in the African manner, with wall and monastery. It should also work as Empire Wars.
>
> Write no script yet. Give the table of contents: 31 numbered lines, in the order of the file. Each names its section, a colon, and what the chapter holds. The names of the map come first, then the sections in the order of the game: PLAYER_SETUP, LAND_GENERATION, ELEVATION_GENERATION, CLIFF_GENERATION, TERRAIN_GENERATION, CONNECTION_GENERATION, OBJECTS_GENERATION. Every player must get a Town Center, villagers and a king for Regicide.

**Vitruvius:** 1. before the first section: 5 names (THEME_AFRICAN, COLLAPSE, ENABLE_FISHERMEN, DECREASE_HERDABLE and 1 more)
2. before the first section: 65 names (S_STRAGGLER, O_STRAGGLER, BEACH_TERRAIN, SPAWN_TERRAIN and 61 more); asks for OVERWRITES, MAP_CONSTANTS
3. before the first section: 142 names (WATER_A, WATER_B, WATER_C, TERRAIN_SHALLOWS and 23 more); asks for THEME_CONSTANTS, THEME_CUSTOM, THEME_EUROPEAN, TWO_A and 13 more
4. before the first section: 144 names (PREDATOR_A, PREDATOR_B, NERITIC_A, AQUATIC_A and 24 more); asks for SIX_A, SIX_B, SIX_C, SIX_D and 10 more
5. before the first section: 230 names (UNGULATE_A, UNGULATE_B, LUREABLE_A, LUREABLE_B and 24 more); asks for THREE_A, THREE_B, THREE_C, TWO_A and 12 more
6. before the first section: 165 names (ORIGIN_PLACEHOLDER, PLACEHOLDER_TERRAIN, PLACEHOLDER_FOREST, REPLACE_A and 160 more); asks for CUSTOM_CONSTANTS, SECURE_FOREST, TERRAIN_CONSTANTS, WILD_ANIMALS
7. before the first section: 250 names (TREE_OAK, TREE_PALM, TREE_JUNGLE, TREE_BAMBOO and 246 more); asks for RESOURCE_OBJECTS, UNIT_CONSTANTS
8. before the first section: 302 names (BARRACKS, ARCHERY_RANGE, STABLE, SIEGE_WORKSHOP and 298 more); asks for BUILDING_CONSTANTS, DEFENSIVE_STRUCTURES, HOUSE_OBJECTS, DECAYING_OBJECT and 3 more
9. PLAYER_SETUP: 12 names (PRELIMINARIES, ESCALATION_MODE, EMPIRE_WARS_MODE, FEUDAL_AGE_START and 4 more); 67 changes to the game with `effect_amount`; asks for PRELIMINARIES, LEGACY_CODE, EMPIRE_WARS, EW_TESTING and 8 more
10. PLAYER_SETUP: 17 names (PH_GENERIC_ON, PH_GENERIC_OFF, PH_LAND_ON, PH_LAND_OFF and 13 more); 125 changes to the game with `effect_amount`
11. LAND_GENERATION: 7 other lands; asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 3 more
12. ELEVATION_GENERATION and CLIFF_GENERATION: the lands of the players; 6 other lands; hills; cliffs; asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 4 more
13. TERRAIN_GENERATION: 31 patches of ground (PLACEHOLDER_TERRAIN, BASE_TERRAIN, MIDDLE_TERRAIN, WATER_A, FIRST_TRANSITION, SECOND_TRANSITION and 2 more); asks for THEME_AMERICAN, THEME_COLD, THEME_AFRICAN, THEME_EASTERN and 11 more
14. TERRAIN_GENERATION: 59 patches of ground (POND_TERRAIN, POND_OVERLAY, MIDDLE_TERRAIN_BLEND, WATER_B, BEACH_TERRAIN, WATER_A and 11 more); asks for COLLAPSE
15. OBJECTS_GENERATION: remarks and small settings
16. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
17. OBJECTS_GENERATION: 28 objects (PH_GENERIC_OFF); asks for PRELIMINARIES, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 6 more
18. OBJECTS_GENERATION: 42 objects (PH_GENERIC_OFF)
19. OBJECTS_GENERATION: 2 names (TOWN_HERDABLE); 17 objects (PH_GENERIC_ON, PH_GENERIC_OFF, ESCALATION_REVEALER, PH_COMPOSITE_OFF, PH_COMPOSITE_ON, WALL); asks for CENTRALISE_OBJECT, NOMAD_START, EMPIRE_WARS_MODE, ESCALATION_MODE and 16 more
20. OBJECTS_GENERATION: 17 objects (PH_COMPOSITE_ON, MONASTERY, PH_COMPOSITE_OFF, S_STRAGGLER, PH_GENERIC_OFF, SHRUB and 1 more); asks for CAPTURE_THE_RELIC, CENTRALISE_OBJECT, FAR_MONASTERY, NOMAD_START and 4 more
21. OBJECTS_GENERATION: 18 objects (PH_GENERIC_OFF, STONE, GOLD); asks for DEBUG_MODE, EMPIRE_WARS_MODE
22. OBJECTS_GENERATION: 1 name (LIMIT_GENERATION); 14 objects (PH_GENERIC_OFF, PH_GENERIC_ON, HERDABLE_A, LUREABLE_A); asks for DEATH_MATCH, INFINITE_RESOURCES, TOWN_HERDABLE, DEBUG_MODE and 14 more
23. OBJECTS_GENERATION: 5 objects (O_STRAGGLER, RELIC, GOLD, STONE, UNGULATE_B); asks for DEATH_MATCH, LEGACY_RELICS, TINY_MAP, SMALL_MAP and 8 more
24. OBJECTS_GENERATION: 13 names (EXTRA_STUFF, LM_A, LF_A, LM_B and 9 more); 24 objects (PH_GENERIC_ON, PH_WATER_ON, TREE_REEDS, LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF and 1 more); asks for EXTRA_STUFF, EMPIRE_WARS_MODE, CENTRALISE_OBJECT, LM_A and 11 more
25. OBJECTS_GENERATION: 14 objects (PH_GENERIC_OFF, MILL, VILLAGER, PH_GENERIC_ON, MINING_CAMP); asks for ENABLE_FORAGERS, ENABLE_HUNTERS, ENABLE_FISHERMEN, ENABLE_DOCK
26. OBJECTS_GENERATION: 6 objects (LUMBER_CAMP, VILLAGER, PH_GENERIC_OFF)
27. OBJECTS_GENERATION: 4 names (LM_A, LF_A, LM_B, LF_B); 9 objects (LUMBER_CAMP, VILLAGER, PH_GENERIC_OFF, HOUSE, BARRACKS, BLACKSMITH and 2 more); asks for ESCALATION_MODE, CENTRALISE_OBJECT, LM_A, LF_A
28. OBJECTS_GENERATION: 8 names (LM_C, LF_C, LM_D, LF_D and 4 more); 19 objects (LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF, LUMBER_CAMP, VILLAGER, HOUSE); asks for CENTRALISE_OBJECT, LM_B, LF_B, LM_C and 8 more
29. OBJECTS_GENERATION: 1 name (AESTHETICS); 15 objects (BIRD_A, BIRD_B, PH_LAND_ON, PH_WATER_ON, MOUNTAIN_GRASS_A, MOUNTAIN_GRASS_B and 1 more); asks for AESTHETICS
30. OBJECTS_GENERATION: 2 objects (RELIC); asks for BALANCED_RELICS, LUDIKRIS_MAP, 1_PLAYER_GAME, 2_PLAYER_GAME and 12 more
31. OBJECTS_GENERATION: 1 object (RELIC); asks for 1_PLAYER_GAME, 2_PLAYER_GAME, TINY_MAP, 3_PLAYER_GAME and 10 more

---

### 437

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
> 9. TERRAIN_GENERATION: 4 names (BR_TINYMAP, BR_SMALLMAP, BR_MEDIUMMAP, BR_BIGGERMAP); 39 patches of ground (MEDITERRANEAN_FOREST, DLC_DESERTGRAVEL, DLC_ROCK, DLC_DRYGRASS, DIRT, ROAD2 and 1 more); asks for MAPSIZE_TINY, MAPSIZE_SMALL, MAPSIZE_MEDIUM, 8_PLAYER_GAME and 3 more
> 10. TERRAIN_GENERATION: 1 name (FOR_SPACINGROAD4); 39 patches of ground (DLC_ROCK, DLC_DRYGRASS, DLC_DESERTGRAVEL, ROAD, GRASS); asks for MAPSIZE_TINY, MAPSIZE_SMALL, MAPSIZE_MEDIUM, FOR_SPACINGROAD4
> 11. ELEVATION_GENERATION and OBJECTS_GENERATION: 18 names (ALARIC_THE_GOTH, STRANGETRADE, STRANGETORCH, NOVASOCHA and 11 more); hills; 26 objects (ATTILA_THE_HUN, ALARIC_THE_GOTH, KING, BLANKOBJECT, CASTLE, STRANGETRADE and 9 more); asks for MAPSIZE_MINI, MAPSIZE_TINY, MAPSIZE_SMALL, MAPSIZE_MEDIUM and 2 more
> 12. OBJECTS_GENERATION: 32 objects (OLIVE_TREE, GUARD_TOWER, STRANGETRADE, MAP_REVEALER, STRANGETORCH, ROMAN_RUINS and 4 more)
> 13. OBJECTS_GENERATION: 30 objects (CYPRESS_TREE, OLIVE_TREE, GUARD_TOWER, STRANGETRADE, MAP_REVEALER, STRANGETORCH and 4 more)
> 14. OBJECTS_GENERATION: 29 objects (SKELETON, GOODSIES, BROKENCARTIE, CYPRESS_TREE, OLIVE_TREE, GUARD_TOWER and 4 more); asks for ACTIVATE_TRADE_SMALL
> 15. OBJECTS_GENERATION: 21 objects (MAP_REVEALER, STRANGETORCH, ROMAN_RUINS, SKELETON, GOODSIES, BROKENCARTIE and 4 more)
> 16. OBJECTS_GENERATION: 27 objects (STRANGETRADE, MAP_REVEALER, STRANGETORCH, ROMAN_RUINS, SKELETON, GOODSIES and 4 more); asks for ACTIVATE_TRADE_MEDIUM
> 17. OBJECTS_GENERATION: 5 names (ACTIVATE_MIL_SMALL, ACTIVATE_MIL_MEDIUM); 28 objects (SKELETON, GOODSIES, BROKENCARTIE, CYPRESS_TREE, OLIVE_TREE, GUARD_TOWER and 7 more); asks for MAPSIZE_TINY, MAPSIZE_SMALL, MAPSIZE_MEDIUM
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
> The script has 77,924 characters so far and stands in <OBJECTS_GENERATION>. No `if` is open.
>
> Names that exist: GOODSIES = 1321, BROKENCARTIE = 858, STRANGETORCH = 1377, STRANGETRADE = 1647, ACTIVATE_TRADE_MEDIUM, ACTIVATE_TRADE_SMALL, BLANKOBJECT = 647, PEKNASOCHA = 1279, SOMEBARRELS = 1330, NICEPAV_C = 626, NICEPAV_B = 625, NICEPAV_A = 624, NOVASOCHA = 1279, ALARIC_THE_GOTH = 223, BR_HIGHERELEVATION, FOR_SPACINGROAD4, BR_BIGGERMAP, BR_MEDIUMMAP, BR_SMALLMAP, BR_TINYMAP, TEREN_D = 25, TEREN_C = 6, TEREN_B = 25, TEREN_A = 6, and 16 more.
>
> Actor areas that are taken: 20 (STRANGETRADE), 22 (MAP_REVEALER), 21 (STRANGETORCH), 23 (MAP_REVEALER), 30 (STRANGETRADE), 32 (MAP_REVEALER), 31 (STRANGETORCH), 33 (MAP_REVEALER), 40 (STRANGETRADE), 42 (MAP_REVEALER), 41 (STRANGETORCH), 43 (MAP_REVEALER), 50 (STRANGETRADE), 52 (MAP_REVEALER), 51 (STRANGETORCH), 53 (MAP_REVEALER), 60 (STRANGETRADE), 62 (MAP_REVEALER), 61 (STRANGETORCH), 63 (MAP_REVEALER).
>
> The last lines:
> ```rms
>   actor_area 63
>   actor_area_radius 5
>   min_distance_group_placement 2
> }
>
>
> create_object ROMAN_RUINS
> {
>   number_of_objects 1
>   number_of_groups 1
>   set_gaia_object_only
>   set_loose grouping
>   actor_area_to_place_in 62
>   avoid_actor_area 60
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
>   actor_area_to_place_in 62
>   temp_min_distance_group_placement 2
>   min_distance_group_placement 1
> }
>
> create_object GOODSIES
> {
>   number_of_objects 2
>   number_of_groups 1
>   set_gaia_object_only
>   actor_area_to_place_in 63
>   terrain_to_place_on DIRT
>   temp_min_distance_group_placement 4
> }
>
> create_object BROKENCARTIE
> {
>   number_of_objects 1
>   number_of_groups 1
>   set_gaia_object_only
>   actor_area_to_place_in 63
>   terrain_to_place_on DIRT
> }
> ```
>
> Write chapter 13 of 26, and only that: OBJECTS_GENERATION: 30 objects (CYPRESS_TREE, OLIVE_TREE, GUARD_TOWER, STRANGETRADE, MAP_REVEALER, STRANGETORCH and 4 more)
> Close every block that you open.

**Vitruvius:** > *[Map of 6,478 characters, whole in the lesson itself.]*

---

### 438

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: The Passage, in the European manner, with watch tower, wall and monastery. It should also work as Empire Wars.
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
> 10. PLAYER_SETUP: 17 names
> 11. LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION: the lands of the players
> 12. TERRAIN_GENERATION: 13 patches of ground
> 13. TERRAIN_GENERATION: 48 names
> 14. TERRAIN_GENERATION: 53 patches of ground
> 15. TERRAIN_GENERATION: 9 patches of ground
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
> 28. OBJECTS_GENERATION: 11 objects (PH_GENERIC_OFF, STONE, GOLD); asks for DEBUG_MODE, EMPIRE_WARS_MODE
> 29. OBJECTS_GENERATION: 1 name (LIMIT_GENERATION); 13 objects (PH_GENERIC_OFF, PH_GENERIC_ON, HERDABLE_A); asks for DEATH_MATCH, INFINITE_RESOURCES, TOWN_HERDABLE, DEBUG_MODE and 13 more
> 30. OBJECTS_GENERATION: 5 names (SYMBIOSIS_A, SYMBIOSIS_B, SYMBIOSIS_C, SYMBIOSIS_D and 1 more); 16 objects (LUREABLE_A, REVEALER_TEMPORARY, PH_GENERIC_OFF, UNGULATE_B, UNGULATE_A, CROCODILE and 3 more); asks for EMPIRE_WARS_MODE, SAFE_LUREABLE, COMBINE_UNGULATE, SYMBIOSIS_A and 7 more
> 31. OBJECTS_GENERATION: 13 names (EXTRA_STUFF, LM_A, LF_A, LM_B and 9 more); 23 objects (PH_HYBRID_ON, TREE_REEDS, LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF, FARM); asks for EXTRA_STUFF, EMPIRE_WARS_MODE, CENTRALISE_OBJECT, LM_A and 11 more
> 32. OBJECTS_GENERATION: 13 objects (PH_GENERIC_OFF, MILL, VILLAGER, PH_GENERIC_ON, MINING_CAMP); asks for ENABLE_FORAGERS, ENABLE_HUNTERS, ENABLE_FISHERMEN, ENABLE_DOCK
> 33. OBJECTS_GENERATION: 6 objects (LUMBER_CAMP, VILLAGER, PH_GENERIC_OFF)
> 34. OBJECTS_GENERATION: 4 names (LM_A, LF_A, LM_B, LF_B); 9 objects (LUMBER_CAMP, VILLAGER, PH_GENERIC_OFF, HOUSE, BARRACKS, BLACKSMITH and 2 more); asks for ESCALATION_MODE, CENTRALISE_OBJECT, LM_A, LF_A
> 35. OBJECTS_GENERATION: 8 names (LM_C, LF_C, LM_D, LF_D and 4 more); 19 objects (LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF, LUMBER_CAMP, VILLAGER, HOUSE); asks for CENTRALISE_OBJECT, LM_B, LF_B, LM_C and 8 more
> 36. OBJECTS_GENERATION: 1 name (AESTHETICS); 17 objects (BIRD_A, BIRD_B, PH_GENERIC_ON, PH_LAND_ON, TREE_DEAD, PH_HYBRID_ON); asks for AESTHETICS
> 37. OBJECTS_GENERATION: 2 objects
> 38. OBJECTS_GENERATION: 1 object
>
> The script has 186,246 characters so far and stands in <OBJECTS_GENERATION>. Still open: `the else of TERRAIN_DEBUGGING`, then `if EXTRA_STUFF`, then `if EMPIRE_WARS_MODE`.
>
> Names that exist: PH_GENERIC_OFF = 649, PH_GENERIC_ON = 600, MINING_CAMP = 584, MILL = 68, FISHING_SHIP = 13, VILLAGER = 83, WATER_A = 1, ENABLE_DOCK, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF, MAJOR_UNGULATE, SYMBIOSIS_D, SYMBIOSIS_C, and 843 more.
>
> Actor areas that are taken: 2000 (PH_GENERIC_OFF), 20 (HERDABLE_A), 21 (HERDABLE_A), 22 (HERDABLE_A), 23 (HERDABLE_A), 24 (HERDABLE_A), 25 (HERDABLE_A), 30 (LUREABLE_A), 4000 (PH_GENERIC_OFF), 40 (UNGULATE_A), 50 (CROCODILE), 60 (O_STRAGGLER), 100 (PH_COMPOSITE_ON), 400 (NERITIC_A), 401 (NERITIC_A), 410 (PH_HYBRID_ON), 411 (PH_HYBRID_ON), 420 (TREE_REEDS), 421 (TREE_REEDS), 1000 (PH_GENERIC_OFF).
>
> The last lines:
> ```rms
> 					   create_object LAZY_MALE
> 					  elseif LF_F
> 					   create_object LAZY_FEMALE
> 					  endif
> 					else
> 					  create_object PH_GENERIC_OFF
> 					endif
> 					{
> 					  set_place_for_every_player
> 					  min_distance_to_players 1
> 					  actor_area_to_place_in 2000 /* EW Herdable */
>
> 					  actor_area 1000
> 					  actor_area_radius 0
>
> 					  avoid_actor_area 1000 /* Villager */
> 					  avoid_actor_area 5102 /* Villager Avoider */
> 					  avoid_actor_area 5103 /* Blocking Seventh Villager */
>
> 					  if CENTRALISE_OBJECT
> 					  else
> 					    if LM_F
> 					     second_object LAZY_MALE
> 					    elseif LF_F
> 					      second_object LAZY_FEMALE
> 					    endif
> 					  endif
> 					}
>
> 					create_object FARM
> 					{
> 						second_object VILLAGER
> 						set_place_for_every_player
> 						number_of_objects 2
> 						find_closest
>
> 						avoid_actor_area 10 /* Straggler Trees */
> 					}
> ```
>
> Write chapter 32 of 38, and only that: OBJECTS_GENERATION: 13 objects (PH_GENERIC_OFF, MILL, VILLAGER, PH_GENERIC_ON, MINING_CAMP); asks for ENABLE_FORAGERS, ENABLE_HUNTERS, ENABLE_FISHERMEN, ENABLE_DOCK
> Close every block that you open.

**Vitruvius:** > *[Map of 6,431 characters, whole in the lesson itself.]*

---

### 439

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: The Unknown: water, grass3 and grass, with forage, deer and palmtree.
>
> The table of contents:
> 1. PLAYER_SETUP: 98 names
> 2. PLAYER_SETUP: 121 names
> 3. PLAYER_SETUP: 67 names
> 4. LAND_GENERATION: 4 other lands
> 5. LAND_GENERATION: 4 other lands
> 6. LAND_GENERATION: the lands of the players; 7 other lands; asks for OTHERSMALL_5, WATER_MAP, GRASS_TILE, TROPICAL_TILE and 70 more
> 7. TERRAIN_GENERATION: 7 patches of ground (MED_WATER, DEEP_WATER, FOREST, JUNGLE, SNOW_FOREST, PALM_DESERT); asks for GRASS_TILE, TROPICAL_TILE, SNOW_TILE, DESERT_TILE and 18 more
> 8. TERRAIN_GENERATION: 13 patches of ground (SNOW_FOREST, DIRT, GRASS_SNOW, DIRT3, FOREST, JUNGLE and 4 more); asks for SNOW_TILE, LAND1, STANDARD_FOREST, HIGH_FOREST and 26 more
> 9. OBJECTS_GENERATION: 15 objects (TOWN_CENTER, VILLAGER, SCOUT, RELIC, KING, CASTLE and 4 more); asks for NO_TC, ONE_TC, ONE_SCOUT, TWO_SCOUT and 31 more
> 10. OBJECTS_GENERATION: 11 objects (STONE, GOLD, DEER, JAVELINA, BOAR, JAGUAR and 2 more); asks for NO_PLAYER_STONE, EXTRA_LOW_PLAYER_STONE, LOW_PLAYER_STONE, STANDARD_PLAYER_STONE and 41 more
> 11. OBJECTS_GENERATION: 7 objects (DEER, BOAR, GOLD); asks for LARGE_MAP, STANDARD_DEER, HIGH_DEER, EXTRA_HIGH_DEER and 17 more
> 12. OBJECTS_GENERATION: 6 objects (GOLD, STONE); asks for MEDIUM_MAP, NO_RANDOM_GOLD, EXTRA_LOW_RANDOM_GOLD, LOW_RANDOM_GOLD and 14 more
> 13. OBJECTS_GENERATION: 12 objects (STONE, OAKTREE, JUNGLE_TREE, SNOW_PINE_TREE, PALMTREE); asks for MEDIUM_MAP, NO_RANDOM_STONE, EXTRA_LOW_RANDOM_STONE, LOW_RANDOM_STONE and 15 more
> 14. OBJECTS_GENERATION: 21 objects (MARLIN1, SNAPPER, SHORE_FISH, MACAW, HAWK, JAGUAR and 8 more); asks for WATER_MAP, NO_MARLIN, EXTRA_LOW_MARLIN, LOW_MARLIN and 37 more
> 15. ELEVATION_GENERATION and CLIFF_GENERATION and CONNECTION_GENERATION: hills
>
> The script has 58,833 characters so far and stands in <OBJECTS_GENERATION>. No `if` is open.
>
> Names that exist: NO_PLAYER_STONE, EXTRA_LOW_PLAYER_STONE, LOW_PLAYER_STONE, EXTRA_HIGH_PLAYER_STONE, HIGH_PLAYER_STONE, STANDARD_PLAYER_STONE, NO_PLAYER_GOLD, EXTRA_LOW_PLAYER_GOLD, LOW_PLAYER_GOLD, EXTRA_HIGH_PLAYER_GOLD, HIGH_PLAYER_GOLD, STANDARD_PLAYER_GOLD, NO_WOLVES, EXTRA_LOW_WOLVES, LOW_WOLVES, EXTRA_HIGH_WOLVES, HIGH_WOLVES, STANDARD_WOLVES, EXTRA_LOW_BOAR, LOW_BOAR, EXTRA_HIGH_BOAR, HIGH_BOAR, STANDARD_BOAR, NO_BOAR_GROUPS, EXTRA_LOW_DEER, LOW_DEER, EXTRA_HIGH_DEER, HIGH_DEER, STANDARD_DEER, NO_DEER_GROUPS, EXTRA_LOW_DEER_GROUPS, LOW_DEER_GROUPS, EXTRA_HIGH_DEER_GROUPS, HIGH_DEER_GROUPS, STANDARD_DEER_GROUPS, EXTRA_LOW_RANDOM_FORAGE, LOW_RANDOM_FORAGE, EXTRA_HIGH_RANDOM_FORAGE, HIGH_RANDOM_FORAGE, STANDARD_RANDOM_FORAGE, NO_FORAGE_GROUPS, TROPICAL_TILE, and 194 more.
>
> The last lines:
> ```rms
>   min_distance_group_placement  7
>   max_distance_to_other_zones  7
> }
> endif
>
> /* MEDIUM GOLD */
>
> if NO_PLAYER_GOLD
> else
>    create_object GOLD
>    {
>    if EXTRA_LOW_PLAYER_GOLD
>      number_of_objects          2
>      group_placement_radius     1
>    elseif LOW_PLAYER_GOLD
>      number_of_objects          3
>      group_placement_radius     2
>    elseif STANDARD_PLAYER_GOLD
>      number_of_objects          4
>      group_placement_radius     2
>    elseif HIGH_PLAYER_GOLD
>      number_of_objects          5
>      group_placement_radius     3
>    elseif EXTRA_HIGH_PLAYER_GOLD
>      number_of_objects          6
>      group_placement_radius     3
>    endif
>
>    number_of_groups 1
>    set_tight_grouping
>    set_gaia_object_only
>    set_place_for_every_player
>    min_distance_to_players    15
>    max_distance_to_players    20
>    min_distance_group_placement  7
>    max_distance_to_other_zones  7
> }
> endif
> ```
>
> Write chapter 10 of 15, and only that: OBJECTS_GENERATION: 11 objects (STONE, GOLD, DEER, JAVELINA, BOAR, JAGUAR and 2 more); asks for NO_PLAYER_STONE, EXTRA_LOW_PLAYER_STONE, LOW_PLAYER_STONE, STANDARD_PLAYER_STONE and 41 more
> Close every block that you open.

**Vitruvius:** > *[Map of 7,588 characters, whole in the lesson itself.]*

---

### 440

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
> 21. LAND_GENERATION: 10 other lands; asks for LARGE_MOUNTAIN_B
> 22. LAND_GENERATION: 10 other lands (part 2)
> 23. LAND_GENERATION: 5 other lands (part 2)
> 24. LAND_GENERATION: 10 other lands; asks for LARGE_MOUNTAIN_C
> 25. LAND_GENERATION: 10 other lands (part 3)
> 26. LAND_GENERATION: 5 other lands (part 3)
> 27. LAND_GENERATION: 10 other lands; asks for ENORMOUS_MOUNTAIN_A
> 28. LAND_GENERATION: 10 other lands (part 4)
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
> The script has 137,514 characters so far and stands in <LAND_GENERATION>. No `if` is open.
>
> Names that exist: LARGE_MOUNTAIN_C, MOUNTAIN_TERRAIN = 32, MOUNTAIN_SIZE_JF, MOUNTAIN_SIZE_JE, MOUNTAIN_SIZE_JD, MOUNTAIN_SIZE_JC, MOUNTAIN_SIZE_JB, MOUNTAIN_SIZE_JA, MOUNTAIN_SIZE_IF, MOUNTAIN_SIZE_IE, MOUNTAIN_SIZE_ID, MOUNTAIN_SIZE_IC, MOUNTAIN_SIZE_IB, MOUNTAIN_SIZE_IA, MOUNTAIN_SIZE_HF, MOUNTAIN_SIZE_HE, MOUNTAIN_SIZE_HD, MOUNTAIN_SIZE_HC, MOUNTAIN_SIZE_HB, MOUNTAIN_SIZE_HA, MOUNTAIN_SIZE_GF, MOUNTAIN_SIZE_GE, MOUNTAIN_SIZE_GD, MOUNTAIN_SIZE_GC, and 879 more.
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
> 			land_position rnd(40,44) 94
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
> 			land_position rnd(40,44) 98
> 			land_id 500
> 		}
> 	endif
> ```
>
> Write chapter 24 of 78, and only that: LAND_GENERATION: 10 other lands; asks for LARGE_MOUNTAIN_C
> Close every block that you open.

**Vitruvius:** > *[Map of 6,547 characters, whole in the lesson itself.]*

---

### 441

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Nile Delta: med water, water and road, with transport ship, dorado and shore fish. It should also work as Empire Wars.
>
> The table of contents:
> 1. PLAYER_SETUP: 30 names (POS_DEFAULT, POS_1V1, POS_2V1, POS_2V2 and 10 more); asks for 1_PLAYER_GAME, 2_PLAYER_GAME, 3_PLAYER_GAME, 1_TEAM_GAME and 12 more
> 2. LAND_GENERATION: 6 names (SAVANNAH, MOORLAND, CRACKEDIT, ACACIA_FOREST and 2 more)
> 3. LAND_GENERATION: 3 names (NILEDELTA_PATCHTOP); the lands of the players; 15 other lands; asks for POS_DEFAULT, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 7 more
> 4. LAND_GENERATION: 15 other lands; asks for LNR_ATEAMLEFT, POS, POS_3V3, POS_4V3
> 5. LAND_GENERATION: 30 other lands; asks for LNR_ATEAMLEFT, POS_3V4, POS_4V4, LUDIKRIS_MAP
> 6. TERRAIN_GENERATION: 1 name (WMASK_NOSEASONS); 14 patches of ground (SAVANNAH, WATER, ACACIA_FOREST, DIRT4, ROAD, GRASSDRY)
> 7. OBJECTS_GENERATION and ELEVATION_GENERATION: 15 names (GOATEE, ZEBRA, OSTRICH, ELEPHANT and 11 more); 28 objects (VILLAGER, TRANSPORT_SHIP, RELIC, KING, GOATEE, OSTRICH and 12 more); asks for EMPIRE_WARS, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 5 more
> 8. CONNECTION_GENERATION: roads
>
> The script has 8,584 characters so far and stands in <LAND_GENERATION>. Still open: `the else of POS_DEFAULT`, then `elseif POS_3V2`.
>
> Names that exist: CRACKEDIT = 45, LNR_ATEAMLEFT, POS_4V3, POS_3V3, GRASSDRY = 100, DIRT4 = 42, ACACIA_FOREST = 50, MOORLAND = 44, SAVANNAH = 41, NILEDELTA_PATCHTOP, POS_4V4, POS_3V4, POS_2V4, POS_4V2, POS_2V3, POS_3V2, POS_2V2, POS_2V1, POS_1V1, POS_DEFAULT.
>
> The last lines:
> ```rms
>   zone 741
> }
>
>
> create_land
> {
>   terrain_type                     CRACKEDIT
>   number_of_tiles				   200
>   land_position 				   67 24
>   base_size                        6
>   border_fuzziness                 15
>   clumping_factor                  100
> 	if LNR_ATEAMLEFT
>   assign_to AT_TEAM 1 0 0
> 	else
>   assign_to AT_TEAM 2 0 0
> 	endif
>   bottom_border 70
>   left_border 70
>   top_border 3
>   right_border 3
>   other_zone_avoidance_distance 3
>   zone 742
> }
>
>
>
> create_land
> {
>   terrain_type                     CRACKEDIT
>   number_of_tiles				   200
>   land_position 				   95 16
>   base_size                        6
>   border_fuzziness                 15
>   clumping_factor                  100
> 	if LNR_ATEAMLEFT
>   assign_to AT_TEAM 2 0 0
> 	else
>   assign_to AT_TEAM 1 0 0
> 	endif
>   bottom_border 70
>   left_border 70
>   top_border 3
>   right_border 3
>   other_zone_avoidance_distance 3
>   zone 743
> }
> ```
>
> Write chapter 4 of 8, and only that: LAND_GENERATION: 15 other lands; asks for LNR_ATEAMLEFT, POS, POS_3V3, POS_4V3
> Close every block that you open.

**Vitruvius:** > *[Map of 6,504 characters, whole in the lesson itself.]*

---

### 442

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Frigid Lake: snow light, snow and snow strong, with wall and monastery. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 3 names (THEME_AUTUMN_COLD, COLLAPSE, NOMAD_UNIT)
> 2. before the first section: 27 names (LUMBERJACK_TERRAIN, BEACH_TERRAIN, SPAWN_TERRAIN, SPAWN_BLEND and 22 more); asks for EMPIRE_WARS, OVERWRITES, MAP_CONSTANTS, BIRCH_FOREST
> 3. before the first section: 145 names (WATER_A, WATER_B, WATER_C, TERRAIN_SHALLOWS and 48 more); asks for THEME_CONSTANTS, THEME_CUSTOM, THEME_EUROPEAN, TWO_A and 13 more
> 4. before the first section: 152 names (TERRAIN_RESTRICT, TERRAIN_ROAD, S_STRAGGLER, O_STRAGGLER and 24 more); asks for SIX_A, SIX_B, SIX_C, SIX_D and 9 more
> 5. before the first section: 139 names (NOMAD_SCOUT, WILDLIFE, WATER_A, WATER_B and 24 more); asks for THREE_A, THREE_B, THREE_C, THEME_AFRICAN and 11 more
> 6. before the first section: 103 names (NERITIC_A, AQUATIC_A, AQUATIC_B, BIRD_A and 23 more); asks for TWO_A, TWO_B, THREE_A, THREE_B and 9 more
> 7. before the first section: 164 names
> 8. before the first section: 250 names
> 9. before the first section: 301 names
> 10. PLAYER_SETUP: 15 names
> 11. PLAYER_SETUP: 17 names
> 12. LAND_GENERATION and ELEVATION_GENERATION and TERRAIN_GENERATION and CONNECTION_GENERATION: the lands of the players
> 13. OBJECTS_GENERATION: remarks and small settings
> 14. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
> 15. OBJECTS_GENERATION: 24 objects
> 16. OBJECTS_GENERATION: 48 objects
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
> The script has 617 characters so far and stands in no section yet. No `if` is open.
>
> Names that exist: NOMAD_UNIT, COLLAPSE, THEME_AUTUMN_COLD.
>
> The last lines:
> ```rms
> /*
>
> 	Frigid Lake by Chrazini
> 	Created: 24-03-2020
> 	Updated: 02-12-2021
>
> 	Version: 2.6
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
> 	#define THEME_AUTUMN_COLD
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
> Write chapter 2 of 28, and only that: before the first section: 27 names (LUMBERJACK_TERRAIN, BEACH_TERRAIN, SPAWN_TERRAIN, SPAWN_BLEND and 22 more); asks for EMPIRE_WARS, OVERWRITES, MAP_CONSTANTS, BIRCH_FOREST
> Close every block that you open.

**Vitruvius:** ```rms
/* ----------------------------------------------------- */
/* ------------ Spawn & Generation Settings ------------ */
/* ----------------------------------------------------- */

	if EMPIRE_WARS
	else
		#define CENTRALISE_SPAWN
	endif
endif
	
	#define RESTRICTED_SPAWN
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
	/* #define ENABLE_FISHERMEN */
	/* #define ENABLE_DOCK */

#define OVERWRITES
if OVERWRITES
endif

#define MAP_CONSTANTS
if MAP_CONSTANTS
	#const LUMBERJACK_TERRAIN 100
	#const BEACH_TERRAIN 2

	#const SPAWN_TERRAIN 4
	#const SPAWN_BLEND 37

	#const BASE_FOREST 105
	#const BASE_FOREST_VARIATION_A 106
	#const BASE_FOREST_VARIATION_B 104

	if BIRCH_FOREST
		#const BASE_FOREST_VARIATION_C 110
	else
		#const BASE_FOREST_VARIATION_C 104
	endif

	#const BASE_PLACEHOLDER 6
	#const BASE_EDGE 32
	#const BASE_TERRAIN 100
	#const BASE_BLEND_A 76
	#const BASE_BLEND_B 0
	#const BASE_BLEND_C 70

	#const MIDDLE_TERRAIN 4
	#const MIDDLE_BLEND 59
endif

#define THEME_CONSTANTS
```

> **They ask:** This chapter cannot be joined yet:
> - there is an `endif` too many
>
> Write the whole chapter again, mended.

**Vitruvius:** ```rms
/* ----------------------------------------------------- */
/* ------------ Spawn & Generation Settings ------------ */
/* ----------------------------------------------------- */

	if EMPIRE_WARS
	else
		#define CENTRALISE_SPAWN
	endif
	
	#define RESTRICTED_SPAWN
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
	/* #define ENABLE_FISHERMEN */
	/* #define ENABLE_DOCK */

#define OVERWRITES
if OVERWRITES
endif

#define MAP_CONSTANTS
if MAP_CONSTANTS
	#const LUMBERJACK_TERRAIN 100
	#const BEACH_TERRAIN 2

	#const SPAWN_TERRAIN 4
	#const SPAWN_BLEND 37

	#const BASE_FOREST 105
	#const BASE_FOREST_VARIATION_A 106
	#const BASE_FOREST_VARIATION_B 104

	if BIRCH_FOREST
		#const BASE_FOREST_VARIATION_C 110
	else
		#const BASE_FOREST_VARIATION_C 104
	endif

	#const BASE_PLACEHOLDER 6
	#const BASE_EDGE 32
	#const BASE_TERRAIN 100
	#const BASE_BLEND_A 76
	#const BASE_BLEND_B 0
	#const BASE_BLEND_C 70

	#const MIDDLE_TERRAIN 4
	#const MIDDLE_BLEND 59
endif

#define THEME_CONSTANTS
```

---

### 443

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
> 33. LAND_GENERATION: 10 other lands (part 8)
> 34. LAND_GENERATION: 10 other lands (part 9)
> 35. LAND_GENERATION: 10 other lands (part 10)
> 36. LAND_GENERATION: 10 other lands (part 11)
> 37. LAND_GENERATION: 10 other lands; asks for ENORMOUS_MOUNTAIN_C
> 38. LAND_GENERATION: 10 other lands (part 12)
> 39. LAND_GENERATION: 10 other lands (part 13)
> 40. LAND_GENERATION: 10 other lands (part 14)
> 41. LAND_GENERATION: 10 other lands (part 15)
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
> The script has 219,217 characters so far and stands in <LAND_GENERATION>. No `if` is open.
>
> Names that exist: ENORMOUS_MOUNTAIN_C, MOUNTAIN_TERRAIN = 32, MOUNTAIN_SIZE_JF, MOUNTAIN_SIZE_JE, MOUNTAIN_SIZE_JD, MOUNTAIN_SIZE_JC, MOUNTAIN_SIZE_JB, MOUNTAIN_SIZE_JA, MOUNTAIN_SIZE_IF, MOUNTAIN_SIZE_IE, MOUNTAIN_SIZE_ID, MOUNTAIN_SIZE_IC, MOUNTAIN_SIZE_IB, MOUNTAIN_SIZE_IA, MOUNTAIN_SIZE_HF, MOUNTAIN_SIZE_HE, MOUNTAIN_SIZE_HD, MOUNTAIN_SIZE_HC, MOUNTAIN_SIZE_HB, MOUNTAIN_SIZE_HA, MOUNTAIN_SIZE_GF, MOUNTAIN_SIZE_GE, MOUNTAIN_SIZE_GD, MOUNTAIN_SIZE_GC, and 879 more.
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
> 			land_position rnd(44,46) 97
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
> 			land_position rnd(44,46) 99
> 			land_id 500
> 		}
> 	endif
> ```
>
> Write chapter 37 of 78, and only that: LAND_GENERATION: 10 other lands; asks for ENORMOUS_MOUNTAIN_C
> Close every block that you open.

**Vitruvius:** > *[Map of 6,547 characters, whole in the lesson itself.]*

---

[Next page](great_v1_30.md)
