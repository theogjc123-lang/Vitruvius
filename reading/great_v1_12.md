# Giant maps, chapter by chapter, page 12 of 30

### 171

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Aftermath, in the Dead manner, with saboteur, wall and monastery. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 73 names
> 2. before the first section: 142 names
> 3. before the first section: 144 names
> 4. before the first section: 227 names
> 5. before the first section: 165 names
> 6. before the first section: 250 names
> 7. before the first section: 301 names
> 8. PLAYER_SETUP: 10 names
> 9. PLAYER_SETUP: 19 names
> 10. LAND_GENERATION: 2 names
> 11. ELEVATION_GENERATION: hills
> 12. TERRAIN_GENERATION: 46 names
> 13. TERRAIN_GENERATION: 30 patches of ground
> 14. TERRAIN_GENERATION: 32 patches of ground
> 15. TERRAIN_GENERATION: 10 patches of ground
> 16. TERRAIN_GENERATION: 7 patches of ground
> 17. TERRAIN_GENERATION: 54 patches of ground
> 18. TERRAIN_GENERATION: 81 patches of ground
> 19. CONNECTION_GENERATION: roads
> 20. OBJECTS_GENERATION: remarks and small settings
> 21. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
> 22. OBJECTS_GENERATION: 24 objects
> 23. OBJECTS_GENERATION: 49 objects
> 24. OBJECTS_GENERATION: 22 objects (REVEALER_TEMPORARY, SPECIAL_BUILDING, PH_GENERIC_ON, PH_GENERIC_OFF, WALL, SABOTEUR); asks for CENTRALISE_OBJECT, NOMAD_START, EMPIRE_WARS, REGICIDE and 6 more
> 25. OBJECTS_GENERATION: 21 objects (PH_GENERIC_ON, PH_GENERIC_OFF, MONASTERY, SHRUB, GOLD); asks for REGICIDE, CENTRALISE_OBJECT, REGICIDE_BUILDING, NOMAD_START and 6 more
> 26. OBJECTS_GENERATION: 17 objects (PH_GENERIC_OFF, STONE, PH_GENERIC_ON, HERDABLE_A, LUREABLE_A); asks for DEBUG_MODE, EW_FEUDAL, DEATH_MATCH, INFINITE_RESOURCES and 9 more
> 27. OBJECTS_GENERATION: 4 objects (PREDATOR_A, O_STRAGGLER, X_STRAGGLER, RELIC); asks for DEATH_MATCH, NOMAD_START, EMPIRE_WARS, LEGACY_RELICS and 7 more
> 28. OBJECTS_GENERATION: 10 objects (GOLD, PH_GENERIC_OFF, STONE, SHRUB, UNGULATE_B, NERITIC_A and 1 more); asks for INFINITE_RESOURCES
> 29. OBJECTS_GENERATION: 1 name (EXTRA_STUFF); 3 objects (PH_WATER_OFF, TREE_REEDS)
> 30. OBJECTS_GENERATION: 12 names (LM_A, LF_A, LM_B, LF_B and 8 more); 21 objects (LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF, VILLAGER, PH_COMPOSITE_OFF, HOUSE); asks for EXTRA_STUFF, EMPIRE_WARS, CENTRALISE_OBJECT, LM_A and 13 more
> 31. OBJECTS_GENERATION: 12 objects (FARM, PH_GENERIC_OFF, MILL, VILLAGER, PH_GENERIC_ON); asks for EW_FEUDAL, ENABLE_FORAGERS, ENABLE_HUNTERS, ENABLE_FISHERMEN and 1 more
> 32. OBJECTS_GENERATION: 9 objects (PH_GENERIC_OFF, MINING_CAMP, VILLAGER, LUMBER_CAMP)
> 33. OBJECTS_GENERATION: 1 name
> 34. OBJECTS_GENERATION: 3 objects
>
> The script has 167,506 characters so far and stands in <OBJECTS_GENERATION>. Still open: `the else of TERRAIN_DEBUGGING`.
>
> Names that exist: PH_WATER_OFF = 630, PH_GENERIC_OFF = 649, AQUATIC_A = 457, NERITIC_A = 69, UNGULATE_B = 1239, SHRUB = 59, INVALID_FOREST, VALID_FOREST, EIGHT_GENERATION, SEVEN_GENERATION, SIX_GENERATION, FIVE_GENERATION, FOUR_GENERATION, THREE_GENERATION, TWO_GENERATION, ONE_GENERATION, INDEPENDENT_FOREST, PLAYER_HILLS, MIDDLE_HILLS, SPECIAL_BUILDING = 1378, SILENT_EXPLOSION = 94, LAZY_FEMALE = 851, LAZY_MALE = 1285, LAZY_VILLAGER = 1285, and 830 more.
>
> Actor areas that are taken: 80 (GOLD), 802 (PH_GENERIC_OFF), 800 (PH_GENERIC_OFF), 801 (PH_GENERIC_OFF), 803 (PH_GENERIC_OFF), 90 (STONE), 900 (PH_GENERIC_OFF), 901 (PH_GENERIC_OFF), 5100 (PH_GENERIC_OFF), 5101 (PH_GENERIC_OFF), 5102 (PH_GENERIC_OFF), 5103 (PH_GENERIC_OFF), 2000 (PH_GENERIC_OFF), 20 (HERDABLE_A), 21 (HERDABLE_A), 22 (HERDABLE_A), 30 (LUREABLE_A), 50 (PREDATOR_A), 60 (O_STRAGGLER), 100 (RELIC).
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
>
> 				avoid_actor_area 5020 /* Map Edge */
> 			}
> 		endif
> ```
>
> Write chapter 28 of 34, and only that: OBJECTS_GENERATION: 10 objects (GOLD, PH_GENERIC_OFF, STONE, SHRUB, UNGULATE_B, NERITIC_A and 1 more); asks for INFINITE_RESOURCES
> Close every block that you open.

**Vitruvius:** > *[Map of 6,467 characters, whole in the lesson itself.]*

---

### 172

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Soul: water, forest and med water, with boar, sheep and oaktree.
>
> The table of contents:
> 1. PLAYER_SETUP and LAND_GENERATION and TERRAIN_GENERATION: 1 name (LR_SOUL); the lands of the players; 4 other lands; 9 patches of ground (WATER, FOREST, MED_WATER, DEEP_WATER); asks for LR_SOUL
> 2. OBJECTS_GENERATION: 12 objects (TOWN_CENTER, VILLAGER, SCOUT, KING, CASTLE, SHEEP and 2 more); asks for REGICIDE, LR_BORDERDISPUTE, LR_HAMBURGER, LR_MEATBALLS and 1 more
> 3. OBJECTS_GENERATION: 12 objects (GOLD, STONE, RELIC, FORAGE); asks for LR_GOLDENHILL, LR_MEATBALLS, LR_ATLANTEANRELICS, LR_DOUBLEMIGRATION and 11 more
> 4. OBJECTS_GENERATION: 11 objects (BOAR, OAKTREE, DORADO, TUNA); asks for LR_BORDERDISPUTE, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 4 more
> 5. ELEVATION_GENERATION and CONNECTION_GENERATION: 5 names (STORMY_DOG, AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE and 1 more); hills; roads; 9 objects (SNAPPER, MARLIN2, SHORE_FISH, HAWK, MACAW, STORMY_DOG); asks for AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE, AVIAN_SQUAD_FOUR and 14 more
>
> The script has 5,883 characters so far and stands in <OBJECTS_GENERATION>. No `if` is open.
>
> Names that exist: LR_SOUL.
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

### 173

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Hollow Woodlands, in the African manner, with wall and monastery. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 5 names (THEME_AFRICAN, COLLAPSE, ENABLE_FORAGERS, DECREASE_HERDABLE and 1 more)
> 2. before the first section: 61 names (S_STRAGGLER, O_STRAGGLER, BEACH_TERRAIN, SPAWN_TERRAIN and 57 more); asks for OVERWRITES, MAP_CONSTANTS
> 3. before the first section: 142 names (WATER_A, WATER_B, WATER_C, TERRAIN_SHALLOWS and 23 more); asks for THEME_CONSTANTS, THEME_CUSTOM, THEME_EUROPEAN, TWO_A and 13 more
> 4. before the first section: 144 names (PREDATOR_A, PREDATOR_B, NERITIC_A, AQUATIC_A and 24 more); asks for SIX_A, SIX_B, SIX_C, SIX_D and 10 more
> 5. before the first section: 230 names (UNGULATE_A, UNGULATE_B, LUREABLE_A, LUREABLE_B and 24 more); asks for THREE_A, THREE_B, THREE_C, TWO_A and 12 more
> 6. before the first section: 165 names (ORIGIN_PLACEHOLDER, PLACEHOLDER_TERRAIN, PLACEHOLDER_FOREST, REPLACE_A and 160 more); asks for CUSTOM_CONSTANTS, SECURE_FOREST, TERRAIN_CONSTANTS, WILD_ANIMALS
> 7. before the first section: 250 names
> 8. before the first section: 302 names
> 9. PLAYER_SETUP: 12 names
> 10. PLAYER_SETUP: 18 names
> 11. LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION and TERRAIN_GENERATION: the lands of the players
> 12. OBJECTS_GENERATION: remarks and small settings
> 13. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
> 14. OBJECTS_GENERATION: 27 objects
> 15. OBJECTS_GENERATION: 48 objects
> 16. OBJECTS_GENERATION: 2 names
> 17. OBJECTS_GENERATION: 17 objects
> 18. OBJECTS_GENERATION: 12 objects
> 19. OBJECTS_GENERATION: 11 objects
> 20. OBJECTS_GENERATION: 1 name
> 21. OBJECTS_GENERATION: 1 name
> 22. OBJECTS_GENERATION: 12 names
> 23. OBJECTS_GENERATION: 11 objects
> 24. OBJECTS_GENERATION: 6 objects
> 25. OBJECTS_GENERATION: 4 names
> 26. OBJECTS_GENERATION: 9 names
> 27. OBJECTS_GENERATION: 2 objects
> 28. OBJECTS_GENERATION: 1 object
>
> The script has 1,564 characters so far and stands in no section yet. No `if` is open.
>
> Names that exist: SIGHT_INCREASE, DECREASE_HERDABLE, ENABLE_FORAGERS, COLLAPSE, THEME_AFRICAN.
>
> The last lines:
> ```rms
> 	/* #define ENABLE_CLIFFS */
> 	/* #define ENABLE_WALLS */
>
> /* ---------------------------------------- */
> /* ------------ Nomad Settings ------------ */
> /* ---------------------------------------- */
>
> 	/* #define NOMAD_MAP */
> 	/* #define SCATTERED_VILLAGERS */
> 	/* #define NOMAD_UNIT */
> 	/* #define ENABLE_TREATY */
>
> /* ---------------------------------------------- */
> /* ------------ Empire Wars Settings ------------ */
> /* ---------------------------------------------- */
>
> 	#define ENABLE_FORAGERS
> 	/* #define ENABLE_HUNTERS */
> 	/* #define ENABLE_FISHERMEN */
> 	/* #define ENABLE_DOCK */
>
> /* -------------------------------------------------- */
> /* ------------ Escalation Mode Settings ------------ */
> /* -------------------------------------------------- */
>
> 	/* #define ESCALATION_MODE */
> 	/* #define STARTING_LUMBER */
> 	#define DECREASE_HERDABLE
> 	#define SIGHT_INCREASE
> ```
>
> Write chapter 2 of 28, and only that: before the first section: 61 names (S_STRAGGLER, O_STRAGGLER, BEACH_TERRAIN, SPAWN_TERRAIN and 57 more); asks for OVERWRITES, MAP_CONSTANTS
> Close every block that you open.

**Vitruvius:** ```rms
/* ------------------------------------------------ */
/* ------------ Miscellaneous Settings ------------ */
/* ------------------------------------------------ */

	#define REGICIDE_BUILDING
	#define LEGACY_RELICS
	/* #define SAFE_LUREABLE */
	/* #define MAJOR_UNGULATE */
	/* #define LEGACY_CODE */

start_random
	percent_chance 50 #define TWO_A
	percent_chance 50 #define TWO_B
end_random

start_random
	percent_chance 33 #define THREE_A
	percent_chance 34 #define THREE_B
	percent_chance 33 #define THREE_C
end_random

start_random
	percent_chance 25 #define FOUR_A
	percent_chance 25 #define FOUR_B
	percent_chance 25 #define FOUR_C
	percent_chance 25 #define FOUR_D
end_random

start_random
	percent_chance 20 #define FIVE_A
	percent_chance 20 #define FIVE_B
	percent_chance 20 #define FIVE_C
	percent_chance 20 #define FIVE_D
	percent_chance 20 #define FIVE_E
end_random

start_random
	percent_chance 17 #define SIX_A
	percent_chance 16 #define SIX_B
	percent_chance 17 #define SIX_C
	percent_chance 17 #define SIX_D
	percent_chance 16 #define SIX_E
	percent_chance 17 #define SIX_F
end_random

start_random
	percent_chance 14 #define SEVEN_A
	percent_chance 15 #define SEVEN_B
	percent_chance 14 #define SEVEN_C
	percent_chance 14 #define SEVEN_D
	percent_chance 14 #define SEVEN_E
	percent_chance 15 #define SEVEN_F
	percent_chance 14 #define SEVEN_G
end_random

start_random
	percent_chance 12 #define EIGHT_A
	percent_chance 13 #define EIGHT_B
	percent_chance 12 #define EIGHT_C
	percent_chance 13 #define EIGHT_D
	percent_chance 13 #define EIGHT_E
	percent_chance 12 #define EIGHT_F
	percent_chance 13 #define EIGHT_G
	percent_chance 12 #define EIGHT_H
end_random

#define OVERWRITES
if OVERWRITES
	#const S_STRAGGLER 1052
	#const O_STRAGGLER 351
endif

#define MAP_CONSTANTS
if MAP_CONSTANTS
	#const BEACH_TERRAIN 51

	#const SPAWN_TERRAIN 0
	#const SPAWN_FOREST 10

	#const BASE_FOREST 49
	#const BASE_FOREST_VARIATION_A 19
	#const BASE_FOREST_VARIATION_B 104
	#const BASE_FOREST_BLEND 3

	#const BASE_TERRAIN 0
	#const BASE_BLEND_A 42
	#const BASE_BLEND_B 3
	#const BASE_BLEND_C 12

	#const STRAGGLER_FOREST 19
	#const STRAGGLER_FOREST_VARIATION 71

	#const FIRST_TRANSITION 3
	#const SECOND_TRANSITION 11

	#const OUTSIDE_FOREST 13
	#const OUTSIDE_TERRAIN 14
	#const OUTSIDE_TERRAIN_BLEND 46

	#const SALT_TERRAIN 1
endif

#define THEME_CONSTANTS
```

---

### 174

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Lake Nomad Sp: shallow, water and deep water, with transport ship and fishing ship.
>
> Write no script yet. Give the table of contents: 6 numbered lines, in the order of the file. Each names its section, a colon, and what the chapter holds. The names of the map come first, then the sections in the order of the game: PLAYER_SETUP, LAND_GENERATION, ELEVATION_GENERATION, CLIFF_GENERATION, TERRAIN_GENERATION, CONNECTION_GENERATION, OBJECTS_GENERATION. Every player must get a Town Center, villagers and a king for Regicide.

**Vitruvius:** 1. before the first section: 11 names (SINGLE_PLAYER_VERSION, DLC, DLC_NO_WK, WOLOLOKINGDOMS and 5 more); asks for DE_AVAILABLE, DLC_TIGER, UP_EXTENSION, DLC_COW and 1 more
2. before the first section: 183 names (PRIMARY_LAND_TYPE, SECONDARY_LAND_TYPE, TERTIARY_LAND_TYPE, QUATERNARY_LAND_TYPE and 25 more); asks for TEMPERATE_BIOME, WOLOLOKINGDOMS, DE_AVAILABLE, HIGHLAND_BIOME and 8 more
3. before the first section: 104 names (BERRY_TYPE, SHEEP_TYPE, BOAR_TYPE, DEER_TYPE and 6 more); asks for TEMPERATE_ANIMALS, DLC, DE_AVAILABLE, SNOW_ANIMALS and 2 more
4. PLAYER_SETUP: 82 names (FISH_TYPE, SECONDARY_FISH_TYPE, SHORE_FISH_TYPE, DEEP_FISH_TYPE and 10 more); asks for DLC, DE_AVAILABLE, TROPICAL_ANIMALS, SAVANNAH_ANIMALS and 6 more
5. LAND_GENERATION and ELEVATION_GENERATION and TERRAIN_GENERATION and CONNECTION_GENERATION: 1 name (BEACH_ICY); the lands of the players; 13 other lands; 16 patches of ground (ISLAND_LAND_TYPE, PRIMARY_FOREST_TYPE, SECONDARY_LAND_TYPE, SECONDARY_FOREST_TYPE, TERTIARY_FOREST_TYPE, TERTIARY_LAND_TYPE and 5 more); roads; asks for SINGLE_PLAYER_VERSION, SNOWY_BIOME, SAVANNAH_BIOME, JUNGLE_BIOME and 1 more
6. OBJECTS_GENERATION: 28 objects (KING, VILLAGER, TRANSPORT_SHIP, FISHING_SHIP, RELIC, BERRY_TYPE and 13 more); asks for REGICIDE, SINGLE_PLAYER_VERSION, TINY_MAP, SMALL_MAP and 3 more

---

### 175

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Wade, in the Tropical manner, with wall and monastery. It should also work as Empire Wars.
>
> Write no script yet. Give the table of contents: 33 numbered lines, in the order of the file. Each names its section, a colon, and what the chapter holds. The names of the map come first, then the sections in the order of the game: PLAYER_SETUP, LAND_GENERATION, ELEVATION_GENERATION, CLIFF_GENERATION, TERRAIN_GENERATION, CONNECTION_GENERATION, OBJECTS_GENERATION. Every player must get a Town Center, villagers and a king for Regicide.

**Vitruvius:** 1. before the first section: 67 names (LUREABLE_A, LUREABLE_B, BEACH_TERRAIN, SPAWN_FOREST_PLACEHOLDER and 63 more); asks for OVERWRITES, MAP_CONSTANTS
2. before the first section: 142 names (WATER_A, WATER_B, WATER_C, TERRAIN_SHALLOWS and 23 more); asks for THEME_CONSTANTS, THEME_CUSTOM, THEME_EUROPEAN, TWO_A and 13 more
3. before the first section: 144 names (PREDATOR_A, PREDATOR_B, NERITIC_A, AQUATIC_A and 24 more); asks for SIX_A, SIX_B, SIX_C, SIX_D and 10 more
4. before the first section: 227 names (UNGULATE_A, UNGULATE_B, LUREABLE_A, LUREABLE_B and 24 more); asks for THREE_A, THREE_B, THREE_C, TWO_A and 12 more
5. before the first section: 165 names (ORIGIN_PLACEHOLDER, PLACEHOLDER_TERRAIN, PLACEHOLDER_FOREST, REPLACE_A and 160 more); asks for CUSTOM_CONSTANTS, SECURE_FOREST, TERRAIN_CONSTANTS, WILD_ANIMALS
6. before the first section: 250 names (TREE_OAK, TREE_PALM, TREE_JUNGLE, TREE_BAMBOO and 246 more); asks for RESOURCE_OBJECTS, UNIT_CONSTANTS
7. before the first section: 301 names (BARRACKS, ARCHERY_RANGE, STABLE, SIEGE_WORKSHOP and 297 more); asks for BUILDING_CONSTANTS, DEFENSIVE_STRUCTURES, HOUSE_OBJECTS, DECAYING_OBJECT and 3 more
8. PLAYER_SETUP: 10 names (PRELIMINARIES, EMPIRE_WARS, FEUDAL_AGE_START, EW_FEUDAL and 3 more); 105 changes to the game with `effect_amount`; asks for PRELIMINARIES, LEGACY_CODE, EW_TESTING, NOMAD_MAP and 6 more
9. PLAYER_SETUP: 18 names (PH_GENERIC_ON, PH_GENERIC_OFF, PH_LAND_ON, PH_LAND_OFF and 14 more); 87 changes to the game with `effect_amount`
10. LAND_GENERATION and ELEVATION_GENERATION: the lands of the players; 1 other land; asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 3 more
11. TERRAIN_GENERATION: 48 names (DYNAMIC_SIZE, ENABLE_AVOIDANCE, AVOID_SPAWN, ONE_GENERATION and 9 more); 20 patches of ground (BASE_TERRAIN, REPLACE_A, REPLACE_B, REPLACE_C, REPLACE_D, REPLACE_E and 4 more); asks for THEME_AMERICAN, THEME_COLD, THEME_AFRICAN, THEME_EASTERN and 32 more
12. TERRAIN_GENERATION: 53 patches of ground (ORIGIN_PLACEHOLDER, PLACEHOLDER_TERRAIN); asks for INVALID_FOREST
13. TERRAIN_GENERATION: 10 patches of ground (SPAWN_FOREST, EXTRA_CLUMP_TERRAIN); asks for VALID_FOREST, TEAMS_CONNECTED, DYNAMIC_SIZE, MEDIUM_MAP and 7 more
14. TERRAIN_GENERATION: 7 patches of ground (SPAWN_FOREST, EXTRA_CLUMP_TERRAIN); asks for TEAMS_CONNECTED, DYNAMIC_SIZE, MEDIUM_MAP, LARGE_MAP and 9 more
15. TERRAIN_GENERATION: 54 patches of ground (SPAWN_TERRAIN); asks for DEBUG_MODE, ORIGIN_CONSTANT
16. TERRAIN_GENERATION: 54 patches of ground (SPAWN_TERRAIN, SPAWN_FOREST_PLACEHOLDER, SPAWN_FOREST_VARIATION)
17. TERRAIN_GENERATION: 30 patches of ground (SPAWN_TERRAIN, SPAWN_BLEND_A, SPAWN_BLEND_B, SPAWN_BLEND_C, BASE_FOREST, BASE_FOREST_VARIATION and 5 more)
18. TERRAIN_GENERATION: 42 patches of ground (SPAWN_TERRAIN); asks for COLLAPSE
19. CONNECTION_GENERATION: 37 patches of ground (SPAWN_TERRAIN, ISLAND_BLEND_A, ISLAND_BLEND_B); roads
20. OBJECTS_GENERATION: remarks and small settings
21. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
22. OBJECTS_GENERATION: 24 objects (PH_GENERIC_OFF); asks for PRELIMINARIES, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 9 more
23. OBJECTS_GENERATION: 29 objects (PH_GENERIC_OFF)
24. OBJECTS_GENERATION: 28 objects (PH_GENERIC_OFF, EW_REVEALER, DOCK_BLOCKER, PH_GENERIC_ON); asks for EW_DARK, CENTRALISE_OBJECT, NOMAD_START, EMPIRE_WARS and 3 more
25. OBJECTS_GENERATION: 15 objects (PH_GENERIC_ON, PH_GENERIC_OFF, WALL, CORNER_PIECE, MONASTERY, S_STRAGGLER); asks for CENTRALISE_OBJECT, EMPIRE_WARS, REGICIDE, NOMAD_START and 11 more
26. OBJECTS_GENERATION: 13 objects (PH_GENERIC_OFF, GOLD, STONE); asks for INFINITE_RESOURCES, CLOSE_PROXIMITY, DEBUG_MODE, EW_FEUDAL
27. OBJECTS_GENERATION: 17 objects (PH_GENERIC_OFF, GOLD, STONE); asks for CLOSE_PROXIMITY, DEBUG_MODE, EW_FEUDAL
28. OBJECTS_GENERATION: 14 objects (PH_GENERIC_OFF, PH_GENERIC_ON, HERDABLE_A, LUREABLE_A, O_STRAGGLER); asks for DEATH_MATCH, INFINITE_RESOURCES, EMPIRE_WARS, DEBUG_MODE and 5 more
29. OBJECTS_GENERATION: 1 name (EXTRA_STUFF); 9 objects (RELIC, GOLD, SHRUB, UNGULATE_B, LUREABLE_B, PH_GENERIC_ON); asks for LEGACY_RELICS, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 5 more
30. OBJECTS_GENERATION: 12 names (LM_A, LF_A, LM_B, LF_B and 8 more); 21 objects (LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF, VILLAGER, PH_COMPOSITE_OFF, HOUSE); asks for EXTRA_STUFF, EMPIRE_WARS, CENTRALISE_OBJECT, LM_A and 13 more
31. OBJECTS_GENERATION: 2 names (PLACEMENT_A, PLACEMENT_B); 15 objects (FARM, PH_GENERIC_OFF, MILL, VILLAGER, PH_GENERIC_ON, MINING_CAMP); asks for EW_FEUDAL, ENABLE_FORAGERS, ENABLE_HUNTERS, ENABLE_FISHERMEN and 1 more
32. OBJECTS_GENERATION: 12 objects (LUMBER_CAMP, VILLAGER, PH_GENERIC_OFF, HOUSE, BARRACKS, BLACKSMITH)
33. OBJECTS_GENERATION: 1 name (AESTHETICS); 10 objects (BIRD_A, BIRD_B, FLOWERS_A, FLOWERS_B, FLOWERS_C, FLOWERS_D and 2 more); asks for AESTHETICS, BALANCED_RELICS, LUDIKRIS_MAP, 2_PLAYER_GAME and 12 more

---

### 176

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Sacred Springs, in the Asian manner, with wall and monastery. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 3 names
> 2. before the first section: 22 names
> 3. before the first section: 145 names
> 4. before the first section: 152 names
> 5. before the first section: 139 names
> 6. before the first section: 103 names
> 7. before the first section: 164 names
> 8. before the first section: 250 names (TREE_OAK, TREE_PALM, TREE_JUNGLE, TREE_BAMBOO and 246 more); asks for RESOURCE_OBJECTS, UNIT_CONSTANTS
> 9. before the first section: 301 names (BARRACKS, ARCHERY_RANGE, STABLE, SIEGE_WORKSHOP and 297 more); asks for BUILDING_CONSTANTS, DEFENSIVE_STRUCTURES, HOUSE_OBJECTS, DECAYING_OBJECT and 3 more
> 10. PLAYER_SETUP: 15 names (PRELIMINARIES, EMPIRE_WARS, EW_FEUDAL, FEUDAL_AGE_START and 5 more); 65 changes to the game with `effect_amount`; asks for PRELIMINARIES, LEGACY_CODE, EW_TESTING, EMPIRE_WARS and 9 more
> 11. PLAYER_SETUP: 17 names (PH_GENERIC_ON, PH_GENERIC_OFF, PH_LAND_ON, PH_LAND_OFF and 13 more); 130 changes to the game with `effect_amount`
> 12. LAND_GENERATION and ELEVATION_GENERATION and TERRAIN_GENERATION: 1 name (DOUBLE_FISH_LAND); the lands of the players; 9 other lands; 25 patches of ground (FISH_CENTER, FISH_WATER, FISH_TERRAIN, BASE_FOREST, BASE_BLEND_A, BASE_BLEND_B and 5 more); asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 19 more
> 13. CONNECTION_GENERATION: roads
> 14. OBJECTS_GENERATION: remarks and small settings
> 15. OBJECTS_GENERATION: 8 objects (PH_GENERIC_OFF); asks for TERRAIN_DEBUGGING, PRELIMINARIES, TINY_MAP, SMALL_MAP and 9 more
> 16. OBJECTS_GENERATION: 29 objects (PH_GENERIC_OFF); asks for COLLAPSE
> 17. OBJECTS_GENERATION: 37 objects
> 18. OBJECTS_GENERATION: 19 objects
> 19. OBJECTS_GENERATION: 19 objects
> 20. OBJECTS_GENERATION: 13 objects
> 21. OBJECTS_GENERATION: 1 name
> 22. OBJECTS_GENERATION: 12 names
> 23. OBJECTS_GENERATION: 2 names
> 24. OBJECTS_GENERATION: 9 objects
> 25. OBJECTS_GENERATION: 1 name
> 26. OBJECTS_GENERATION: 3 objects
>
> The script has 67,812 characters so far and stands in <PLAYER_SETUP>. No `if` is open.
>
> Names that exist: TERRAIN_SHALLOWS = 4, WATER_C = 22, WATER_A = 1, CORNER_TERRAIN = 19, MIDDLE_BLEND = 18, MIDDLE_TERRAIN = 104, FISH_WATER = 15, FISH_CENTER = 70, FISH_TERRAIN = 76, BASE_BLEND_C = 9, BASE_BLEND_B = 71, BASE_BLEND_A = 5, BASE_TERRAIN = 100, BASE_FOREST = 18, SPAWN_TERRAIN = 100, CORNER_PIECE = 1093, LAZY_FEMALE = 851, LAZY_MALE = 1285, LAZY_VILLAGER = 1285, REVEALER_REMOVABLE = 201, REVEALER_TEMPORARY = 127, REVEALER_PERMANENT = 0, PH_WATER_OFF = 630, PH_WATER_ON = 604, and 798 more.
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
> Write chapter 12 of 26, and only that: LAND_GENERATION and ELEVATION_GENERATION and TERRAIN_GENERATION: 1 name (DOUBLE_FISH_LAND); the lands of the players; 9 other lands; 25 patches of ground (FISH_CENTER, FISH_WATER, FISH_TERRAIN, BASE_FOREST, BASE_BLEND_A, BASE_BLEND_B and 5 more); asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 19 more
> Close every block that you open.

**Vitruvius:** > *[Map of 7,256 characters, whole in the lesson itself.]*

---

### 177

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Mountain Dunes, in the Eastern manner, with wall and monastery. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 5 names
> 2. before the first section: 58 names
> 3. before the first section: 142 names
> 4. before the first section: 144 names
> 5. before the first section: 230 names
> 6. before the first section: 165 names
> 7. before the first section: 250 names (TREE_OAK, TREE_PALM, TREE_JUNGLE, TREE_BAMBOO and 246 more); asks for RESOURCE_OBJECTS, UNIT_CONSTANTS
> 8. before the first section: 302 names (BARRACKS, ARCHERY_RANGE, STABLE, SIEGE_WORKSHOP and 298 more); asks for BUILDING_CONSTANTS, DEFENSIVE_STRUCTURES, HOUSE_OBJECTS, DECAYING_OBJECT and 3 more
> 9. PLAYER_SETUP: 12 names (PRELIMINARIES, ESCALATION_MODE, EMPIRE_WARS_MODE, FEUDAL_AGE_START and 4 more); 67 changes to the game with `effect_amount`; asks for PRELIMINARIES, LEGACY_CODE, EMPIRE_WARS, EW_TESTING and 8 more
> 10. PLAYER_SETUP: 17 names (PH_GENERIC_ON, PH_GENERIC_OFF, PH_LAND_ON, PH_LAND_OFF and 13 more); 125 changes to the game with `effect_amount`
> 11. LAND_GENERATION: 2 names (MIDDLE_HILLS, PLAYER_HILLS); the lands of the players; 38 other lands; asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 12 more
> 12. ELEVATION_GENERATION and CLIFF_GENERATION: hills; cliffs; asks for MAPSIZE_MINI, MAPSIZE_TINY, MAPSIZE_SMALL, MAPSIZE_MEDIUM and 18 more
> 13. TERRAIN_GENERATION: 56 patches of ground (BASE_TERRAIN, PLACEHOLDER_TERRAIN, SLOPE_TERRAIN, BASE_FOREST, SPAWN_TERRAIN, SLOPE_FOREST and 5 more); asks for THEME_AMERICAN, THEME_COLD, THEME_AFRICAN, THEME_EASTERN and 13 more
> 14. OBJECTS_GENERATION: remarks and small settings
> 15. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
> 16. OBJECTS_GENERATION: 28 objects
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
> The script has 68,309 characters so far and stands in <PLAYER_SETUP>. No `if` is open.
>
> Names that exist: RESOURCE_TERRAIN = 45, BASE_TERRAIN = 14, SPAWN_TERRAIN = 3, LAZY_FEMALE = 851, LAZY_MALE = 1285, LAZY_VILLAGER = 1285, ESCALATION_REVEALER = 1775, REVEALER_REMOVABLE = 201, REVEALER_TEMPORARY = 127, REVEALER_PERMANENT = 0, PH_WATER_OFF = 630, PH_WATER_ON = 604, PH_HYBRID_OFF = 633, PH_HYBRID_ON = 603, PH_COMPOSITE_OFF = 645, PH_COMPOSITE_ON = 602, PH_LAND_OFF = 643, PH_LAND_ON = 601, PH_GENERIC_OFF = 649, PH_GENERIC_ON = 600, CENTRALISE_OBJECT, FAR_MONASTERY, NOMAD_START, EW_FEUDAL, and 809 more.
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
> Write chapter 11 of 30, and only that: LAND_GENERATION: 2 names (MIDDLE_HILLS, PLAYER_HILLS); the lands of the players; 38 other lands; asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 12 more
> Close every block that you open.

**Vitruvius:** > *[Map of 7,438 characters, whole in the lesson itself.]*

---

### 178

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Bf Rivers Lr: water, med water and deep water, with rock and outlaw.
>
> The table of contents:
> 1. before the first section: 188 names (PLACEHOLDER_TERRAIN, LAND_A, LAND_B, LAND_C and 37 more); asks for DE_AVAILABLE, DLC_TIGER, UP_EXTENSION, DLC_COW and 11 more
> 2. before the first section: 157 names (BEACH_TYPE, BERRY_TYPE, SHEEP_TYPE, BOAR_TYPE and 6 more); asks for USE_RANDOM_BEACHES, DE_AVAILABLE, DLC_NO_WK, TEMPERATE_ANIMALS and 5 more
> 3. PLAYER_SETUP and LAND_GENERATION and ELEVATION_GENERATION and TERRAIN_GENERATION: 7 names (ROAD_KOTH, ISLAND_25, ISLAND_26, ISLAND_27 and 1 more); 8 changes to the game with `effect_amount`; the lands of the players; 4 other lands; hills; 18 patches of ground (MED_WATER, DEEP_WATER, LAND_A, PLACEHOLDER_TERRAIN, FOREST_A, LAND_B and 5 more); asks for UP_EXTENSION, SUNNY_WEATHER, RAINY_WEATHER, THUNDERSTORM_WEATHER and 21 more
> 4. CONNECTION_GENERATION and OBJECTS_GENERATION: 4 names (BEACH_ICY, REED_TREE, OUTLAW, MASKING_UNIT); roads; 14 objects (REED_TREE, ROCK, TOWN_CENTER, VILLAGER, SCOUT, KING and 7 more); asks for FIXED_POSITIONS, DE_AVAILABLE, REGICIDE, SPECIAL_CENTER and 6 more
> 5. OBJECTS_GENERATION: 18 objects (GOLD, STONE, SHEEP_TYPE, DEER_TYPE, BOAR_TYPE, PREDATOR_TYPE and 2 more); asks for DEATH_MATCH, DEFEND_WONDER, DE_AVAILABLE
> 6. OBJECTS_GENERATION: 14 objects (GOLD, STONE, BERRY_TYPE, STRAGGLER_A, STRAGGLER_B, STRAGGLER_C and 7 more); asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 3 more
>
> The script has 28,344 characters so far and stands in <TERRAIN_GENERATION>. No `if` is open.
>
> Names that exist: ROAD_KOTH = 40, SPECIAL_CENTER, BERRY_TYPE = 59, BEACH_TYPE = 2, FOREST_C = 10, FOREST_B = 10, FOREST_A = 13, ROAD_TYPE = 25, LEAF_TYPE = 14, LAND_D = 9, LAND_C = 6, LAND_B = 3, LAND_A = 14, PLACEHOLDER_TERRAIN = 8, ISLAND_27, ISLAND_26, ISLAND_25, SHORE_FISH_TYPE = 69, SECONDARY_FISH_TYPE = 455, FISH_TYPE = 458, BIRD_TYPE = 816, PREDATOR_TYPE = 126, DEER_TYPE = 65, BOAR_TYPE = 48, and 31 more.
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

**Vitruvius:** > *[Map of 4,930 characters, whole in the lesson itself.]*

> **They ask:** This chapter cannot be joined yet:
> - a block `{ }` or a lot `start_random` is left open at the end: the chapter was cut off or not closed
>
> Write the whole chapter again, mended.

**Vitruvius:** > *[Map of 6,382 characters, whole in the lesson itself.]*

---

### 179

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
> 32. LAND_GENERATION: 10 other lands; asks for ENORMOUS_MOUNTAIN_B
> 33. LAND_GENERATION: 10 other lands (part 8)
> 34. LAND_GENERATION: 10 other lands (part 9)
> 35. LAND_GENERATION: 10 other lands (part 10)
> 36. LAND_GENERATION: 10 other lands (part 11)
> 37. LAND_GENERATION: 10 other lands; asks for ENORMOUS_MOUNTAIN_C
> 38. LAND_GENERATION: 10 other lands (part 12)
> 39. LAND_GENERATION: 10 other lands (part 13)
> 40. LAND_GENERATION: 10 other lands (part 14)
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
> The script has 212,680 characters so far and stands in <LAND_GENERATION>. Still open: `if ENORMOUS_MOUNTAIN_B`.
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
> 			land_position rnd(44,46) 77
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
> 			land_position rnd(44,46) 79
> 			land_id 500
> 		}
> ```
>
> Write chapter 36 of 78, and only that: LAND_GENERATION: 10 other lands (part 11)
> Close every block that you open.

**Vitruvius:** > *[Map of 6,535 characters, whole in the lesson itself.]*

---

### 180

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Sacred Springs, in the Asian manner, with wall and monastery. It should also work as Empire Wars.
>
> Write no script yet. Give the table of contents: 26 numbered lines, in the order of the file. Each names its section, a colon, and what the chapter holds. The names of the map come first, then the sections in the order of the game: PLAYER_SETUP, LAND_GENERATION, ELEVATION_GENERATION, CLIFF_GENERATION, TERRAIN_GENERATION, CONNECTION_GENERATION, OBJECTS_GENERATION. Every player must get a Town Center, villagers and a king for Regicide.

**Vitruvius:** 1. before the first section: 3 names (THEME_ASIAN, COLLAPSE, NOMAD_UNIT)
2. before the first section: 22 names (BEACH_TERRAIN, SPAWN_TERRAIN, SPAWN_RING, SPAWN_RING_BLEND and 18 more); asks for OVERWRITES, MAP_CONSTANTS
3. before the first section: 145 names (WATER_A, WATER_B, WATER_C, TERRAIN_SHALLOWS and 48 more); asks for THEME_CONSTANTS, THEME_CUSTOM, THEME_EUROPEAN, TWO_A and 13 more
4. before the first section: 152 names (TERRAIN_RESTRICT, TERRAIN_ROAD, S_STRAGGLER, O_STRAGGLER and 24 more); asks for SIX_A, SIX_B, SIX_C, SIX_D and 9 more
5. before the first section: 139 names (NOMAD_SCOUT, WILDLIFE, WATER_A, WATER_B and 24 more); asks for THREE_A, THREE_B, THREE_C, THEME_AFRICAN and 11 more
6. before the first section: 103 names (NERITIC_A, AQUATIC_A, AQUATIC_B, BIRD_A and 23 more); asks for TWO_A, TWO_B, THREE_A, THREE_B and 9 more
7. before the first section: 164 names (ORIGIN_PLACEHOLDER, PLACEHOLDER_TERRAIN, PLACEHOLDER_FOREST, REPLACE_A and 159 more); asks for CUSTOM_CONSTANTS, SECURE_FOREST, TERRAIN_CONSTANTS, WILD_ANIMALS
8. before the first section: 250 names (TREE_OAK, TREE_PALM, TREE_JUNGLE, TREE_BAMBOO and 246 more); asks for RESOURCE_OBJECTS, UNIT_CONSTANTS
9. before the first section: 301 names (BARRACKS, ARCHERY_RANGE, STABLE, SIEGE_WORKSHOP and 297 more); asks for BUILDING_CONSTANTS, DEFENSIVE_STRUCTURES, HOUSE_OBJECTS, DECAYING_OBJECT and 3 more
10. PLAYER_SETUP: 15 names (PRELIMINARIES, EMPIRE_WARS, EW_FEUDAL, FEUDAL_AGE_START and 5 more); 65 changes to the game with `effect_amount`; asks for PRELIMINARIES, LEGACY_CODE, EW_TESTING, EMPIRE_WARS and 9 more
11. PLAYER_SETUP: 17 names (PH_GENERIC_ON, PH_GENERIC_OFF, PH_LAND_ON, PH_LAND_OFF and 13 more); 130 changes to the game with `effect_amount`
12. LAND_GENERATION and ELEVATION_GENERATION and TERRAIN_GENERATION: 1 name (DOUBLE_FISH_LAND); the lands of the players; 9 other lands; 25 patches of ground (FISH_CENTER, FISH_WATER, FISH_TERRAIN, BASE_FOREST, BASE_BLEND_A, BASE_BLEND_B and 5 more); asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 19 more
13. CONNECTION_GENERATION: roads
14. OBJECTS_GENERATION: remarks and small settings
15. OBJECTS_GENERATION: 8 objects (PH_GENERIC_OFF); asks for TERRAIN_DEBUGGING, PRELIMINARIES, TINY_MAP, SMALL_MAP and 9 more
16. OBJECTS_GENERATION: 29 objects (PH_GENERIC_OFF); asks for COLLAPSE
17. OBJECTS_GENERATION: 37 objects (PH_GENERIC_OFF, EW_REVEALER); asks for EW_DARK
18. OBJECTS_GENERATION: 19 objects (PH_GENERIC_ON, PH_GENERIC_OFF, WALL, CORNER_PIECE, MONASTERY); asks for CENTRALISE_OBJECT, NOMAD_START, EMPIRE_WARS, REGICIDE and 9 more
19. OBJECTS_GENERATION: 19 objects (GOLD, S_STRAGGLER, PH_GENERIC_OFF, STONE); asks for INFINITE_RESOURCES, DEATH_MATCH, EW_FEUDAL, DEBUG_MODE
20. OBJECTS_GENERATION: 13 objects (PH_GENERIC_OFF, PH_GENERIC_ON, HERDABLE_A, LUREABLE_A); asks for DEATH_MATCH, INFINITE_RESOURCES, EMPIRE_WARS, DEBUG_MODE and 11 more
21. OBJECTS_GENERATION: 1 name (EXTRA_STUFF); 8 objects (PREDATOR_A, O_STRAGGLER, RELIC, STONE, PH_WATER_ON); asks for DEATH_MATCH, NOMAD_START, EMPIRE_WARS, LEGACY_RELICS and 8 more
22. OBJECTS_GENERATION: 12 names (LM_A, LF_A, LM_B, LF_B and 8 more); 21 objects (LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF, VILLAGER, PH_COMPOSITE_OFF, HOUSE); asks for EXTRA_STUFF, EMPIRE_WARS, CENTRALISE_OBJECT, LM_A and 13 more
23. OBJECTS_GENERATION: 2 names (PLACEMENT_A, PLACEMENT_B); 12 objects (FARM, PH_GENERIC_OFF, MILL, VILLAGER, PH_GENERIC_ON); asks for EW_FEUDAL, ENABLE_FORAGERS, ENABLE_HUNTERS, ENABLE_FISHERMEN and 4 more
24. OBJECTS_GENERATION: 9 objects (PH_GENERIC_OFF, MINING_CAMP, VILLAGER, LUMBER_CAMP)
25. OBJECTS_GENERATION: 1 name (AESTHETICS); 20 objects (LUMBER_CAMP, VILLAGER, PH_GENERIC_OFF, HOUSE, BARRACKS, BLACKSMITH and 9 more); asks for AESTHETICS
26. OBJECTS_GENERATION: 3 objects (RELIC); asks for BALANCED_RELICS, LUDIKRIS_MAP, 2_PLAYER_GAME, 3_PLAYER_GAME and 11 more

---

### 181

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Mired. It should also work as Empire Wars.
>
> Write no script yet. Give the table of contents: 7 numbered lines, in the order of the file. Each names its section, a colon, and what the chapter holds. The names of the map come first, then the sections in the order of the game: PLAYER_SETUP, LAND_GENERATION, ELEVATION_GENERATION, CLIFF_GENERATION, TERRAIN_GENERATION, CONNECTION_GENERATION, OBJECTS_GENERATION. Every player must get a Town Center, villagers and a king for Regicide.

**Vitruvius:** 1. PLAYER_SETUP and LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION: 41 names (MAPSCALE_MODIFIER, LUREABLE_A, LUREABLE_B, STRAGGLER_SPAWN and 36 more); 1 change to the game with `effect_amount`; the lands of the players; 5 other lands; hills; asks for OVERWRITES, MAP_CONSTANTS, CONFINED_SETUP, MAPSIZE_MINI and 13 more
2. TERRAIN_GENERATION: 74 patches of ground (BEACH_TERRAIN, MIDDLE_TERRAIN, PLACEHOLDER_TERRAIN_A, BASE_TERRAIN, BEACH_VARIATION, BASE_FOREST and 21 more); asks for NOMAD_START, COLLAPSE, DEATH_MATCH
3. CONNECTION_GENERATION: roads
4. OBJECTS_GENERATION: 4 names (RESOURCE_SPACING_DEFAULT, RESOURCE_SPACING_FAR, RESOURCE_RESTRICTION, PRELIMINARIES); 6 objects (PLACEHOLDER_GENERIC, LUREABLE_A, GOLD); asks for TERRAIN_DEBUGGING, PRELIMINARIES
5. OBJECTS_GENERATION: 4 objects (GOLD, PLACEHOLDER_GENERIC, STONE); asks for INFINITE_RESOURCES
6. OBJECTS_GENERATION: 3 objects (HERDABLE_B, HUNTABLE_B, FURBEARER_B)
7. OBJECTS_GENERATION: 8 names (PREDATOR_GROUPS, FRESHWATER_COUNT, SALTWATER_COUNT, RELIC_DISTANCE and 4 more); 17 objects (ROCK_A, GRASS_SINGLE_GREEN, PLANT_SHRUB, PLANT_FLOWERS, SEA_ROCKS_A, SEA_ROCKS_B and 1 more); asks for DEATH_MATCH, EXTRA_STUFF, EMPIRE_WARS_MODE, ESCALATION_MODE and 1 more

---

### 182

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: The Unknown: water, grass3 and grass, with forage, deer and palmtree.
>
> The table of contents:
> 1. PLAYER_SETUP: 98 names (WATER_MAP, FOREST_MAP, LAND_MAP, GRASS_TILE and 94 more)
> 2. PLAYER_SETUP: 121 names (STANDARD_FOREST, HIGH_FOREST, EXTRA_HIGH_FOREST, LOW_FOREST and 67 more); asks for LAND_MAP, LAND1, LAND2, LAND3 and 5 more
> 3. PLAYER_SETUP: 67 names (STANDARD_SHORE_FISH, HIGH_SHORE_FISH, EXTRA_HIGH_SHORE_FISH, LOW_SHORE_FISH and 63 more)
> 4. LAND_GENERATION: 4 other lands; asks for WATER_MAP, LAND_MAP, GRASS_TILE, TROPICAL_TILE and 20 more
> 5. LAND_GENERATION: 4 other lands; asks for OTHERSMALL_1, WATER_MAP, GRASS_TILE, TROPICAL_TILE and 20 more
> 6. LAND_GENERATION: the lands of the players; 7 other lands; asks for OTHERSMALL_5, WATER_MAP, GRASS_TILE, TROPICAL_TILE and 70 more
> 7. TERRAIN_GENERATION: 7 patches of ground (MED_WATER, DEEP_WATER, FOREST, JUNGLE, SNOW_FOREST, PALM_DESERT); asks for GRASS_TILE, TROPICAL_TILE, SNOW_TILE, DESERT_TILE and 18 more
> 8. TERRAIN_GENERATION: 13 patches of ground (SNOW_FOREST, DIRT, GRASS_SNOW, DIRT3, FOREST, JUNGLE and 4 more); asks for SNOW_TILE, LAND1, STANDARD_FOREST, HIGH_FOREST and 26 more
> 9. OBJECTS_GENERATION: 15 objects (TOWN_CENTER, VILLAGER, SCOUT, RELIC, KING, CASTLE and 4 more); asks for NO_TC, ONE_TC, ONE_SCOUT, TWO_SCOUT and 31 more
> 10. OBJECTS_GENERATION: 11 objects
> 11. OBJECTS_GENERATION: 7 objects
> 12. OBJECTS_GENERATION: 6 objects
> 13. OBJECTS_GENERATION: 12 objects
> 14. OBJECTS_GENERATION: 21 objects
> 15. ELEVATION_GENERATION and CLIFF_GENERATION and CONNECTION_GENERATION: hills
>
> The script has 22,720 characters so far and stands in <LAND_GENERATION>. No `if` is open.
>
> Names that exist: XLARGE_OTHER_LAND_SIZE, LARGE_OTHER_LAND_SIZE, MEDIUM_OTHER_LAND_SIZE, SMALL_OTHER_LAND_SIZE, FROZEN_LAKES, OTHERSMALL_4, OTHERSMALL_3, OTHERSMALL_2, OTHERSMALL_1, CLUMPING4, CLUMPING3, CLUMPING2, CLUMPING1, BORDER4, BORDER3, BORDER2, BORDER1, DESERT_TILE, SNOW_TILE, TROPICAL_TILE, GRASS_TILE, LAND_MAP, FOREST_MAP, WATER_MAP, and 212 more.
>
> The last lines:
> ```rms
>             terrain_type ICE
>          else
>             terrain_type WATER
>          endif
>       else
>       terrain_type WATER
>       endif
>    endif
>
>    if SMALL_OTHER_LAND_SIZE
>       land_percent  12
>    elseif MEDIUM_OTHER_LAND_SIZE
>       land_percent  10
>    elseif LARGE_OTHER_LAND_SIZE
>       land_percent  16
>    elseif XLARGE_OTHER_LAND_SIZE
>       land_percent  14
>    endif
>
>    if BORDER1
>       border_fuzziness                 4
>    elseif BORDER2
>       border_fuzziness                 7
>    elseif BORDER3
>       border_fuzziness                 10
>    elseif BORDER4
>       border_fuzziness                 13
>    endif
>
>    if CLUMPING1
>       clumping_factor                  3
>    elseif CLUMPING2
>       clumping_factor                  6
>    elseif CLUMPING3
>       clumping_factor                  9
>    elseif CLUMPING4
>       clumping_factor                  12
>    endif
> }
> endif
> ```
>
> Write chapter 5 of 15, and only that: LAND_GENERATION: 4 other lands; asks for OTHERSMALL_1, WATER_MAP, GRASS_TILE, TROPICAL_TILE and 20 more
> Close every block that you open.

**Vitruvius:** > *[Map of 5,834 characters, whole in the lesson itself.]*

---

### 183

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
> 43. LAND_GENERATION: 10 other lands (part 16)
> 44. LAND_GENERATION: 10 other lands (part 17)
> 45. LAND_GENERATION: 10 other lands (part 18)
> 46. LAND_GENERATION: 10 other lands (part 19)
> 47. LAND_GENERATION: 10 other lands; asks for ENORMOUS_MOUNTAIN_E
> 48. LAND_GENERATION: 10 other lands (part 20)
> 49. LAND_GENERATION: 10 other lands (part 21)
> 50. LAND_GENERATION: 10 other lands (part 22)
> 51. LAND_GENERATION: 10 other lands (part 23)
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
> The script has 284,569 characters so far and stands in <LAND_GENERATION>. No `if` is open.
>
> Names that exist: ENORMOUS_MOUNTAIN_E, MOUNTAIN_TERRAIN = 32, MOUNTAIN_SIZE_JF, MOUNTAIN_SIZE_JE, MOUNTAIN_SIZE_JD, MOUNTAIN_SIZE_JC, MOUNTAIN_SIZE_JB, MOUNTAIN_SIZE_JA, MOUNTAIN_SIZE_IF, MOUNTAIN_SIZE_IE, MOUNTAIN_SIZE_ID, MOUNTAIN_SIZE_IC, MOUNTAIN_SIZE_IB, MOUNTAIN_SIZE_IA, MOUNTAIN_SIZE_HF, MOUNTAIN_SIZE_HE, MOUNTAIN_SIZE_HD, MOUNTAIN_SIZE_HC, MOUNTAIN_SIZE_HB, MOUNTAIN_SIZE_HA, MOUNTAIN_SIZE_GF, MOUNTAIN_SIZE_GE, MOUNTAIN_SIZE_GD, MOUNTAIN_SIZE_GC, and 879 more.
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
> 			land_position rnd(51,52) 97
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
> 			land_position rnd(51,52) 99
> 			land_id 500
> 		}
> 	endif
> ```
>
> Write chapter 47 of 78, and only that: LAND_GENERATION: 10 other lands; asks for ENORMOUS_MOUNTAIN_E
> Close every block that you open.

**Vitruvius:** > *[Map of 6,547 characters, whole in the lesson itself.]*

---

### 184

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Aftermath, in the Dead manner, with saboteur, wall and monastery. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 73 names
> 2. before the first section: 142 names
> 3. before the first section: 144 names
> 4. before the first section: 227 names
> 5. before the first section: 165 names
> 6. before the first section: 250 names
> 7. before the first section: 301 names
> 8. PLAYER_SETUP: 10 names
> 9. PLAYER_SETUP: 19 names
> 10. LAND_GENERATION: 2 names
> 11. ELEVATION_GENERATION: hills
> 12. TERRAIN_GENERATION: 46 names
> 13. TERRAIN_GENERATION: 30 patches of ground
> 14. TERRAIN_GENERATION: 32 patches of ground
> 15. TERRAIN_GENERATION: 10 patches of ground
> 16. TERRAIN_GENERATION: 7 patches of ground
> 17. TERRAIN_GENERATION: 54 patches of ground
> 18. TERRAIN_GENERATION: 81 patches of ground
> 19. CONNECTION_GENERATION: roads
> 20. OBJECTS_GENERATION: remarks and small settings
> 21. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
> 22. OBJECTS_GENERATION: 24 objects
> 23. OBJECTS_GENERATION: 49 objects
> 24. OBJECTS_GENERATION: 22 objects
> 25. OBJECTS_GENERATION: 21 objects
> 26. OBJECTS_GENERATION: 17 objects
> 27. OBJECTS_GENERATION: 4 objects
> 28. OBJECTS_GENERATION: 10 objects (GOLD, PH_GENERIC_OFF, STONE, SHRUB, UNGULATE_B, NERITIC_A and 1 more); asks for INFINITE_RESOURCES
> 29. OBJECTS_GENERATION: 1 name (EXTRA_STUFF); 3 objects (PH_WATER_OFF, TREE_REEDS)
> 30. OBJECTS_GENERATION: 12 names (LM_A, LF_A, LM_B, LF_B and 8 more); 21 objects (LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF, VILLAGER, PH_COMPOSITE_OFF, HOUSE); asks for EXTRA_STUFF, EMPIRE_WARS, CENTRALISE_OBJECT, LM_A and 13 more
> 31. OBJECTS_GENERATION: 12 objects (FARM, PH_GENERIC_OFF, MILL, VILLAGER, PH_GENERIC_ON); asks for EW_FEUDAL, ENABLE_FORAGERS, ENABLE_HUNTERS, ENABLE_FISHERMEN and 1 more
> 32. OBJECTS_GENERATION: 9 objects (PH_GENERIC_OFF, MINING_CAMP, VILLAGER, LUMBER_CAMP)
> 33. OBJECTS_GENERATION: 1 name (AESTHETICS); 19 objects (LUMBER_CAMP, VILLAGER, PH_GENERIC_OFF, BARRACKS, HOUSE, BLACKSMITH and 9 more); asks for TINY_MAP, AESTHETICS
> 34. OBJECTS_GENERATION: 3 objects (RELIC); asks for BALANCED_RELICS, LUDIKRIS_MAP, 2_PLAYER_GAME, 3_PLAYER_GAME and 11 more
>
> The script has 187,420 characters so far and stands in <OBJECTS_GENERATION>. Still open: `the else of TERRAIN_DEBUGGING`, then `if EXTRA_STUFF`, then `if EMPIRE_WARS`, then `if EW_FEUDAL`.
>
> Names that exist: PH_GENERIC_OFF = 649, MINING_CAMP = 584, LUMBER_CAMP = 562, VILLAGER = 83, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF, INVALID_FOREST, VALID_FOREST, EIGHT_GENERATION, SEVEN_GENERATION, SIX_GENERATION, FIVE_GENERATION, FOUR_GENERATION, and 843 more.
>
> Actor areas that are taken: 100 (RELIC), 110 (GOLD), 111 (PH_GENERIC_OFF), 120 (STONE), 121 (PH_GENERIC_OFF), 130 (SHRUB), 131 (PH_GENERIC_OFF), 140 (UNGULATE_B), 400 (NERITIC_A), 401 (NERITIC_A), 410 (PH_WATER_OFF), 411 (PH_WATER_OFF), 420 (TREE_REEDS), 421 (TREE_REEDS), 1000 (PH_GENERIC_OFF), 1300 (HOUSE), 1001 (MILL), 1100 (VILLAGER), 1030 (PH_GENERIC_ON), 1130 (PH_GENERIC_ON).
>
> The last lines:
> ```rms
> 							min_distance_group_placement 3
> 							max_distance_to_other_zones 2
> 							avoid_forest_zone 2
> 							avoid_cliff_zone 2
>
> 							actor_area 1030
> 							actor_area_radius 8
>
> 							avoid_actor_area 802 /* Minimum Primary Gold Divider */
> 							avoid_actor_area 812 /* Minimum Secondary Gold Divider */
> 							avoid_actor_area 822 /* Minimum Tertiary Gold Divider */
> 							avoid_actor_area 902 /* Minimum Primary Stone Divider */
> 							avoid_actor_area 912 /* Minimum Secondary Stone Divider */
> 						}
>
> 						create_object PH_GENERIC_ON
> 						{
> 							second_object FISHING_SHIP
> 							set_place_for_every_player
> 							number_of_objects 4
> 							find_closest
> 							terrain_to_place_on WATER_B
> 							actor_area_to_place_in 1030 /* Dock */
>
> 							actor_area 1130
> 							actor_area_radius 1
>
> 							avoid_actor_area 1130 /* Fishing Ship */
> 						}
> 					endif
> ```
>
> Write chapter 32 of 34, and only that: OBJECTS_GENERATION: 9 objects (PH_GENERIC_OFF, MINING_CAMP, VILLAGER, LUMBER_CAMP)
> Close every block that you open.

**Vitruvius:** > *[Map of 6,505 characters, whole in the lesson itself.]*

---

[Next page](great_v1_13.md)
