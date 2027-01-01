# Giant maps, chapter by chapter, page 30 of 30

### 444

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
> 17. OBJECTS_GENERATION: 22 objects
> 18. OBJECTS_GENERATION: 2 names
> 19. OBJECTS_GENERATION: 17 objects
> 20. OBJECTS_GENERATION: 18 objects
> 21. OBJECTS_GENERATION: 1 name
> 22. OBJECTS_GENERATION: 12 objects
> 23. OBJECTS_GENERATION: 1 name
> 24. OBJECTS_GENERATION: 12 names
> 25. OBJECTS_GENERATION: 11 objects
> 26. OBJECTS_GENERATION: 6 objects (LUMBER_CAMP, VILLAGER, PH_GENERIC_OFF)
> 27. OBJECTS_GENERATION: 4 names (LM_A, LF_A, LM_B, LF_B); 9 objects (LUMBER_CAMP, VILLAGER, PH_GENERIC_OFF, HOUSE, BARRACKS, BLACKSMITH and 2 more); asks for ESCALATION_MODE, CENTRALISE_OBJECT, LM_A, LF_A
> 28. OBJECTS_GENERATION: 9 names (LM_C, LF_C, LM_D, LF_D and 5 more); 26 objects (LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF, LUMBER_CAMP, VILLAGER, HOUSE and 5 more); asks for CENTRALISE_OBJECT, LM_B, LF_B, LM_C and 9 more
> 29. OBJECTS_GENERATION: 2 objects (RELIC); asks for BALANCED_RELICS, LUDIKRIS_MAP, 1_PLAYER_GAME, 2_PLAYER_GAME and 12 more
> 30. OBJECTS_GENERATION: 1 object (RELIC); asks for 1_PLAYER_GAME, 2_PLAYER_GAME, TINY_MAP, 3_PLAYER_GAME and 10 more
>
> The script has 174,894 characters so far and stands in <OBJECTS_GENERATION>. Still open: `the else of TERRAIN_DEBUGGING`, then `if BALANCED_RELICS`, then `the else of LUDIKRIS_MAP`.
>
> Names that exist: AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF, LIMIT_GENERATION, TOWN_HERDABLE, VILLAGER_BLOCKER = 623, LAZY_FEMALE = 851, LAZY_MALE = 1285, LAZY_VILLAGER = 1285, ESCALATION_REVEALER = 1775, REVEALER_REMOVABLE = 201, REVEALER_TEMPORARY = 127, REVEALER_PERMANENT = 0, and 829 more.
>
> Actor areas that are taken: 1030 (PH_GENERIC_ON), 1130 (PH_GENERIC_ON), 1010 (PH_GENERIC_OFF), 1011 (MINING_CAMP), 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1300 (HOUSE), 1310 (BARRACKS), 1320 (BLACKSMITH), 500 (BOULDER_A), 501 (BOULDER_A), 502 (PLANT_DEAD).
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
> Write chapter 30 of 30, and only that: OBJECTS_GENERATION: 1 object (RELIC); asks for 1_PLAYER_GAME, 2_PLAYER_GAME, TINY_MAP, 3_PLAYER_GAME and 10 more
> Close every block that you open.

**Vitruvius:** > *[Map of 3,309 characters, whole in the lesson itself.]*

> **They ask:** This chapter cannot be joined yet:
> - a block `{ }` or a lot `start_random` is left open at the end: the chapter was cut off or not closed
>
> Write the whole chapter again, mended.

**Vitruvius:** > *[Map of 6,464 characters, whole in the lesson itself.]*

---

### 445

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Bf Random River: water and med water, with salmon. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 91 names (FOREST_A, STRAGGLER_A, FOREST_B, STRAGGLER_B and 18 more); asks for TEMPERATE_BIOME, AUTMUMN_BIOME, MEDITERANEAN_BIOME, JUNGLE_BIOME and 3 more
> 2. PLAYER_SETUP: 93 names (BERRY_TYPE, SHEEP_TYPE, BOAR_TYPE, DEER_TYPE and 7 more); asks for TEMPERATE_ANIMALS, JUNGLE_ANIMALS, ARID_ANIMALS, SNOW_ANIMALS
> 3. LAND_GENERATION and ELEVATION_GENERATION and TERRAIN_GENERATION and CONNECTION_GENERATION: the lands of the players; 9 other lands; hills; 12 patches of ground (LAND_C, LAND_B, FOREST_A, LAND_A, LAND_E, LAND_D and 3 more); roads; asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 9 more
> 4. OBJECTS_GENERATION: 30 objects (REED_TREE, TOWN_CENTER, ONGRID_PLACEHOLDER_2, VILLAGER, SCOUT, KING and 11 more); asks for REGICIDE, EMPIRE_WARS, DEATH_MATCH, DEFEND_WONDER and 1 more
> 5. OBJECTS_GENERATION: 14 objects (RELIC, SHOREFISH_TYPE, SALMON, BERRY_TYPE, GOLD, STONE and 8 more); asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 3 more
>
> The script has 4,992 characters so far and stands in no section yet. No `if` is open.
>
> Names that exist: SNOW_ANIMALS, ARID_ANIMALS, JUNGLE_ANIMALS, TEMPERATE_ANIMALS, LAND_E = 72, LAND_D = 72, LAND_C = 37, LAND_B = 32, LAND_A = 74, STRAGGLER_C = 1250, FOREST_C = 106, STRAGGLER_B = 1249, FOREST_B = 105, STRAGGLER_A = 413, FOREST_A = 21, SNOWY_BIOME, ARID_BIOME, MUD_BIOME, JUNGLE_BIOME, MEDITERANEAN_BIOME, AUTMUMN_BIOME, TEMPERATE_BIOME.
>
> The last lines:
> ```rms
> 	#const LAND_C 100 /* dry grass */ /* cosmetic mixing */
> 	#const LAND_D 11 /* dirt 2 */ /* mix in some cosmetic patches */
> 	#const LAND_E 3 /* dirt 3 */ /* use without layering - also use in connections */
> elseif SNOWY_BIOME	#define SNOW_ANIMALS
> 	#const FOREST_A 21 /* snow pine */
> 	#const STRAGGLER_A 413 /* snow pine */
> 	#const FOREST_B 105	/* snow autumn forest */
> 	#const STRAGGLER_B 1249	/* snow autumn tree */
> 	#const FOREST_C 106 /* dead snow forest */
> 	#const STRAGGLER_C 1250 /* dead snow tree */
>
> 	#const LAND_A 74 /* snow heavy */ /* becomes the main terrain for player lands */
> 	#const LAND_B 32 /* snow */ /* tops of hills */
> 	#const LAND_C 37 /* ice beach */ /* cosmetic mixing */
> 	#const LAND_D 72 /* snow underbrush */ /* mix in some cosmetic patches */
> 	#const LAND_E 72 /* snow underbrush */ /* use without layering - also use in connections */
> endif
> ```
>
> Write chapter 2 of 5, and only that: PLAYER_SETUP: 93 names (BERRY_TYPE, SHEEP_TYPE, BOAR_TYPE, DEER_TYPE and 7 more); asks for TEMPERATE_ANIMALS, JUNGLE_ANIMALS, ARID_ANIMALS, SNOW_ANIMALS
> Close every block that you open.

**Vitruvius:** > *[Map of 5,816 characters, whole in the lesson itself.]*

---

### 446

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: River Divide, in the European manner, with wall, monastery and transport ship. It should also work as Empire Wars.
>
> Write no script yet. Give the table of contents: 30 numbered lines, in the order of the file. Each names its section, a colon, and what the chapter holds. The names of the map come first, then the sections in the order of the game: PLAYER_SETUP, LAND_GENERATION, ELEVATION_GENERATION, CLIFF_GENERATION, TERRAIN_GENERATION, CONNECTION_GENERATION, OBJECTS_GENERATION. Every player must get a Town Center, villagers and a king for Regicide.

**Vitruvius:** 1. before the first section: 5 names (THEME_EUROPEAN, COLLAPSE, ENABLE_FORAGERS, DECREASE_HERDABLE and 1 more)
2. before the first section: 74 names (BEACH_TERRAIN, WATER_BLEND_A, WATER_BLEND_B, SPAWN_FOREST and 70 more); asks for OVERWRITES, MAP_CONSTANTS
3. before the first section: 142 names (WATER_A, WATER_B, WATER_C, TERRAIN_SHALLOWS and 23 more); asks for THEME_CONSTANTS, THEME_CUSTOM, THEME_EUROPEAN, TWO_A and 13 more
4. before the first section: 144 names (PREDATOR_A, PREDATOR_B, NERITIC_A, AQUATIC_A and 24 more); asks for SIX_A, SIX_B, SIX_C, SIX_D and 10 more
5. before the first section: 230 names (UNGULATE_A, UNGULATE_B, LUREABLE_A, LUREABLE_B and 24 more); asks for THREE_A, THREE_B, THREE_C, TWO_A and 12 more
6. before the first section: 165 names (ORIGIN_PLACEHOLDER, PLACEHOLDER_TERRAIN, PLACEHOLDER_FOREST, REPLACE_A and 160 more); asks for CUSTOM_CONSTANTS, SECURE_FOREST, TERRAIN_CONSTANTS, WILD_ANIMALS
7. before the first section: 250 names (TREE_OAK, TREE_PALM, TREE_JUNGLE, TREE_BAMBOO and 246 more); asks for RESOURCE_OBJECTS, UNIT_CONSTANTS
8. before the first section: 302 names (BARRACKS, ARCHERY_RANGE, STABLE, SIEGE_WORKSHOP and 298 more); asks for BUILDING_CONSTANTS, DEFENSIVE_STRUCTURES, HOUSE_OBJECTS, DECAYING_OBJECT and 3 more
9. PLAYER_SETUP: 12 names (PRELIMINARIES, ESCALATION_MODE, EMPIRE_WARS_MODE, FEUDAL_AGE_START and 4 more); 67 changes to the game with `effect_amount`; asks for PRELIMINARIES, LEGACY_CODE, EMPIRE_WARS, EW_TESTING and 8 more
10. PLAYER_SETUP: 17 names (PH_GENERIC_ON, PH_GENERIC_OFF, PH_LAND_ON, PH_LAND_OFF and 13 more); 125 changes to the game with `effect_amount`
11. LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION: the lands of the players; 1 other land; hills; cliffs; asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 4 more
12. TERRAIN_GENERATION: 61 patches of ground (WATER_A, SPAWN_TERRAIN, PLACEHOLDER_TERRAIN, NEUTRAL_TRANSITION, NEUTRAL_TERRAIN, SPAWN_TRANSITION and 13 more); asks for THEME_AMERICAN, THEME_COLD, THEME_AFRICAN, THEME_EASTERN and 5 more
13. CONNECTION_GENERATION: remarks and small settings
14. OBJECTS_GENERATION: remarks and small settings
15. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
16. OBJECTS_GENERATION: 27 objects (PH_GENERIC_OFF); asks for PRELIMINARIES, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 6 more
17. OBJECTS_GENERATION: 43 objects (PH_GENERIC_OFF)
18. OBJECTS_GENERATION: 2 names (TOWN_HERDABLE); 17 objects (PH_GENERIC_ON, PH_GENERIC_OFF, ESCALATION_REVEALER, PH_COMPOSITE_OFF, PH_COMPOSITE_ON, WALL); asks for CENTRALISE_OBJECT, NOMAD_START, EMPIRE_WARS_MODE, ESCALATION_MODE and 16 more
19. OBJECTS_GENERATION: 25 objects (PH_COMPOSITE_ON, MONASTERY, PH_COMPOSITE_OFF, TRANSPORT_SHIP, S_STRAGGLER, AFRICANHUT_A and 9 more); asks for CAPTURE_THE_RELIC, CENTRALISE_OBJECT, FAR_MONASTERY, NOMAD_START and 11 more
20. OBJECTS_GENERATION: 12 objects (PH_GENERIC_OFF, STONE, GOLD); asks for DEBUG_MODE, EMPIRE_WARS_MODE
21. OBJECTS_GENERATION: 11 objects (PH_GENERIC_OFF, STONE, GOLD); asks for DEBUG_MODE, EMPIRE_WARS_MODE
22. OBJECTS_GENERATION: 1 name (LIMIT_GENERATION); 14 objects (PH_GENERIC_OFF, PH_GENERIC_ON, HERDABLE_A, LUREABLE_A); asks for DEATH_MATCH, INFINITE_RESOURCES, TOWN_HERDABLE, DEBUG_MODE and 14 more
23. OBJECTS_GENERATION: 7 objects (PREDATOR_A, O_STRAGGLER, PH_LAND_ON, RELIC, GOLD, STONE and 1 more); asks for DEATH_MATCH, LEGACY_RELICS, INFINITE_RESOURCES
24. OBJECTS_GENERATION: 13 names (EXTRA_STUFF, LM_A, LF_A, LM_B and 9 more); 25 objects (NERITIC_A, PH_WATER_ON, TREE_REEDS, LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF and 1 more); asks for EXTRA_STUFF, EMPIRE_WARS_MODE, CENTRALISE_OBJECT, LM_A and 11 more
25. OBJECTS_GENERATION: 14 objects (PH_GENERIC_OFF, MILL, VILLAGER, PH_GENERIC_ON, MINING_CAMP); asks for ENABLE_FORAGERS, ENABLE_HUNTERS, ENABLE_FISHERMEN, ENABLE_DOCK
26. OBJECTS_GENERATION: 6 objects (LUMBER_CAMP, VILLAGER, PH_GENERIC_OFF)
27. OBJECTS_GENERATION: 4 names (LM_A, LF_A, LM_B, LF_B); 9 objects (LUMBER_CAMP, VILLAGER, PH_GENERIC_OFF, HOUSE, BARRACKS, BLACKSMITH and 2 more); asks for ESCALATION_MODE, CENTRALISE_OBJECT, LM_A, LF_A
28. OBJECTS_GENERATION: 9 names (LM_C, LF_C, LM_D, LF_D and 5 more); 28 objects (LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF, LUMBER_CAMP, VILLAGER, HOUSE and 7 more); asks for CENTRALISE_OBJECT, LM_B, LF_B, LM_C and 9 more
29. OBJECTS_GENERATION: 2 objects (RELIC); asks for BALANCED_RELICS, LUDIKRIS_MAP, 1_PLAYER_GAME, 2_PLAYER_GAME and 12 more
30. OBJECTS_GENERATION: 1 object (RELIC); asks for 1_PLAYER_GAME, 2_PLAYER_GAME, TINY_MAP, 3_PLAYER_GAME and 10 more

---

[Back to the list](README.md)
