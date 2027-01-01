# Giant maps, chapter by chapter, page 23 of 30

### 338

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Random World: med water, water and ice, with rock, oaktree and transport ship.
>
> The table of contents:
> 1. PLAYER_SETUP: 50 names (MAINLAND, TERRAIN_BLOCKER, HERDABLE, BIRD and 14 more); 1 change to the game with `effect_amount`; asks for BATTLE_ROYALE, LUDIKRIS_MAP, GIGANTIC_MAP, HUGE_MAP and 7 more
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
> Write chapter 1 of 10, and only that: PLAYER_SETUP: 50 names (MAINLAND, TERRAIN_BLOCKER, HERDABLE, BIRD and 14 more); 1 change to the game with `effect_amount`; asks for BATTLE_ROYALE, LUDIKRIS_MAP, GIGANTIC_MAP, HUGE_MAP and 7 more
> Close every block that you open.

**Vitruvius:** > *[Map of 4,958 characters, whole in the lesson itself.]*

---

### 339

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
> 12. LAND_GENERATION: 22 other lands
> 13. CLIFF_GENERATION: the lands of the players
> 14. TERRAIN_GENERATION: 42 patches of ground
> 15. TERRAIN_GENERATION: 41 patches of ground
> 16. TERRAIN_GENERATION: 65 patches of ground
> 17. CONNECTION_GENERATION: remarks and small settings
> 18. OBJECTS_GENERATION: 35 names
>
> The script has 33,846 characters so far and stands in <LAND_GENERATION>. No `if` is open.
>
> Names that exist: FOREST_ZONE = 0, FOREST_IDENTIFICATION = 500, FOREST_ELEVATION = 0, FOREST_AVOIDANCE = 0, FOREST_CLUMPING = 15, FOREST_BASE = 2, OUTSIDE_FOREST = 19, CONFINED_INCREASE = 1, WATER_POND, MIDDLE_TERRAIN = 100, OUTSIDE_FOREST_VARIATION = 21, EDGE_TERRAIN = 5, BASE_BLEND_D = 76, BASE_BLEND_C = 122, BASE_BLEND_B = 5, BASE_BLEND_A = 3, BASE_TERRAIN = 0, BASE_FOREST_VARIATION = 20, BASE_FOREST = 20, SPAWN_BLEND_B = 122, SPAWN_BLEND_A = 100, SPAWN_TERRAIN = 76, SPAWN_FOREST = 48, SEABED_TERRAIN = 2, and 9 more.
>
> The last lines:
> ```rms
> 	create_land { terrain_type OUTSIDE_FOREST number_of_tiles rnd(16,32) base_size FOREST_BASE set_circular_base clumping_factor FOREST_CLUMPING base_elevation FOREST_ELEVATION zone FOREST_ZONE other_zone_avoidance_distance FOREST_AVOIDANCE land_id FOREST_IDENTIFICATION land_position 11 78 }
> 	create_land { terrain_type OUTSIDE_FOREST number_of_tiles rnd(16,32) base_size FOREST_BASE set_circular_base clumping_factor FOREST_CLUMPING base_elevation FOREST_ELEVATION zone FOREST_ZONE other_zone_avoidance_distance FOREST_AVOIDANCE land_id FOREST_IDENTIFICATION land_position 10 77 }
> 	create_land { terrain_type OUTSIDE_FOREST number_of_tiles rnd(16,32) base_size FOREST_BASE set_circular_base clumping_factor FOREST_CLUMPING base_elevation FOREST_ELEVATION zone FOREST_ZONE other_zone_avoidance_distance FOREST_AVOIDANCE land_id FOREST_IDENTIFICATION land_position 9 76 }
> ```
>
> Write chapter 7 of 18, and only that: LAND_GENERATION: 22 other lands (part 5)
> Close every block that you open.

**Vitruvius:** > *[Map of 6,357 characters, whole in the lesson itself.]*

---

### 340

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Wi C Islands: dirt, grass2 and grass, with snapper, palmtree and pinetree.
>
> The table of contents:
> 1. PLAYER_SETUP and LAND_GENERATION: 3 names (MEGARANDOM_MODE, DESERT_MAP, ALPINE_MAP); the lands of the players; 11 other lands; asks for DESERT_MAP, ALPINE_MAP, MEDIUM_MAP, LARGE_MAP and 2 more
> 2. TERRAIN_GENERATION and OBJECTS_GENERATION: 11 patches of ground (MED_WATER, DEEP_WATER, PALM_DESERT, PINE_FOREST, FOREST, DESERT and 3 more); 19 objects (DORADO, SNAPPER, SALMON, TUNA, SHORE_FISH, MARLIN1 and 3 more); asks for DESERT_MAP, ALPINE_MAP, MEDIUM_MAP, LARGE_MAP
> 3. OBJECTS_GENERATION: 8 names (STORMY_DOG, RELICCOOL, RELICFEW, RELICBAD and 4 more); 25 objects (GOLD, STONE, PALMTREE, PINETREE, OAKTREE, RELIC and 3 more); asks for HUGE_MAP, GIGANTIC_MAP, DESERT_MAP, ALPINE_MAP and 8 more
> 4. OBJECTS_GENERATION: 36 names (SCOUTS, SPEARMAN_, VEZICKA, MALAVEZICKA and 27 more); 16 objects (TOWN_CENTER, SCOUT, SPEARMAN, WATCH_TOWER, OUTPOST, VILLAGER and 7 more); asks for MEGARANDOM_MODE, SCOUTS, SPEARMAN_, VEZICKA and 33 more
> 5. OBJECTS_GENERATION: 28 names (APPLESROTTEN, APPLESHUGE, APPLESBIG, APPLESCOOL and 21 more); 6 objects (FORAGE, GOLD, STONE); asks for DEATH_MATCH, APPLESHUGE, APPLESBIG, APPLESCOOL and 17 more
>
> Write chapter 1 of 5, and only that: PLAYER_SETUP and LAND_GENERATION: 3 names (MEGARANDOM_MODE, DESERT_MAP, ALPINE_MAP); the lands of the players; 11 other lands; asks for DESERT_MAP, ALPINE_MAP, MEDIUM_MAP, LARGE_MAP and 2 more
> Close every block that you open.

**Vitruvius:** > *[Map of 7,218 characters, whole in the lesson itself.]*

---

### 341

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Wi C Atacama: desert, grass2 and palm desert, with sheep, hawk and macaw.
>
> Write no script yet. Give the table of contents: 3 numbered lines, in the order of the file. Each names its section, a colon, and what the chapter holds. The names of the map come first, then the sections in the order of the game: PLAYER_SETUP, LAND_GENERATION, ELEVATION_GENERATION, CLIFF_GENERATION, TERRAIN_GENERATION, CONNECTION_GENERATION, OBJECTS_GENERATION. Every player must get a Town Center, villagers and a king for Regicide.

**Vitruvius:** 1. PLAYER_SETUP and LAND_GENERATION and TERRAIN_GENERATION: 1 name (MEGARANDOM_MODE); the lands of the players; 1 other land; 3 patches of ground (PALM_DESERT, JUNGLE, WATER)
2. OBJECTS_GENERATION: 36 names (SCOUTS, SPEARMAN_, VEZICKA, MALAVEZICKA and 27 more); 16 objects (TOWN_CENTER, SCOUT, SPEARMAN, WATCH_TOWER, OUTPOST, VILLAGER and 7 more); asks for MEGARANDOM_MODE, SCOUTS, SPEARMAN_, VEZICKA and 33 more
3. OBJECTS_GENERATION: 36 names (STORMY_DOG, APPLESROTTEN, APPLESHUGE, APPLESBIG and 29 more); 17 objects (FORAGE, GOLD, STONE, RELIC, HAWK, MACAW and 4 more); asks for DEATH_MATCH, APPLESHUGE, APPLESBIG, APPLESCOOL and 26 more

---

### 342

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Ring Fortress: snow light, with monastery. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 3 names
> 2. before the first section: 27 names
> 3. before the first section: 145 names
> 4. before the first section: 152 names
> 5. before the first section: 139 names
> 6. before the first section: 103 names
> 7. before the first section: 164 names
> 8. before the first section: 250 names
> 9. before the first section: 301 names
> 10. PLAYER_SETUP: 15 names
> 11. PLAYER_SETUP: 17 names (PH_GENERIC_ON, PH_GENERIC_OFF, PH_LAND_ON, PH_LAND_OFF and 13 more); 130 changes to the game with `effect_amount`
> 12. LAND_GENERATION and ELEVATION_GENERATION and TERRAIN_GENERATION and CONNECTION_GENERATION: the lands of the players; 1 other land; hills; 12 patches of ground (BASE_FOREST, BASE_FOREST_VARIATION_A, BASE_FOREST_VARIATION_B, BASE_BLEND_A, BASE_BLEND_B, BASE_BLEND_C and 4 more); roads; asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 12 more
> 13. OBJECTS_GENERATION: remarks and small settings
> 14. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
> 15. OBJECTS_GENERATION: 24 objects (PH_GENERIC_OFF); asks for PRELIMINARIES, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 9 more
> 16. OBJECTS_GENERATION: 47 objects (PH_GENERIC_OFF, EW_REVEALER); asks for EW_DARK
> 17. OBJECTS_GENERATION: 1 name (WALL_PLACEHOLDER); 18 objects (PH_GENERIC_OFF, PH_GENERIC_ON, WALL_PLACEHOLDER, CORNER_PIECE); asks for CENTRALISE_OBJECT, NOMAD_START, EMPIRE_WARS, REGICIDE and 7 more
> 18. OBJECTS_GENERATION: 20 objects (PH_GENERIC_ON, PH_GENERIC_OFF, MONASTERY, S_STRAGGLER, SHRUB, GOLD); asks for REGICIDE, CENTRALISE_OBJECT, REGICIDE_BUILDING, NOMAD_START and 7 more
> 19. OBJECTS_GENERATION: 20 objects (PH_GENERIC_OFF, STONE, PH_GENERIC_ON, HERDABLE_A, LUREABLE_A); asks for CLOSE_PROXIMITY, DEBUG_MODE, EW_FEUDAL, DEATH_MATCH and 7 more
> 20. OBJECTS_GENERATION: 7 objects
> 21. OBJECTS_GENERATION: 1 name
> 22. OBJECTS_GENERATION: 12 names
> 23. OBJECTS_GENERATION: 12 objects
> 24. OBJECTS_GENERATION: 9 objects
> 25. OBJECTS_GENERATION: 1 name
> 26. OBJECTS_GENERATION: 3 objects
>
> The script has 71,340 characters so far and stands in <OBJECTS_GENERATION>. Still open: `the else of TERRAIN_DEBUGGING`.
>
> Names that exist: PH_GENERIC_OFF = 649, PRELIMINARIES, FLAG_E = 604, ENABLE_EDGE, SAFE_LUREABLE, CLOSE_PROXIMITY, COLLAPSE, CORNER_PIECE = 1093, LAZY_FEMALE = 851, LAZY_MALE = 1285, LAZY_VILLAGER = 1285, REVEALER_REMOVABLE = 201, REVEALER_TEMPORARY = 127, REVEALER_PERMANENT = 0, PH_WATER_OFF = 630, PH_WATER_ON = 604, PH_HYBRID_OFF = 633, PH_HYBRID_ON = 603, PH_COMPOSITE_OFF = 645, PH_COMPOSITE_ON = 602, PH_LAND_OFF = 643, PH_LAND_ON = 601, PH_GENERIC_ON = 600, CENTRALISE_OBJECT, and 802 more.
>
> The last lines:
> ```rms
> 		terrain_mask 1
> 	}
>
> 	create_terrain SNOW_LIGHT
> 	{
> 		base_terrain BASE_TERRAIN
> 		land_percent 4
> 		number_of_clumps 32
> 		clumping_factor -20
> 		set_scale_by_groups
> 		terrain_mask 1
> 	}
>
> 	create_terrain SNOW_LIGHT
> 	{
> 		base_terrain BASE_TERRAIN
> 		land_percent 4
> 		number_of_clumps 64
> 		set_scale_by_groups
> 		terrain_mask 1
> 	}
>
> 	create_terrain BASE_TERRAIN
> 	{
> 		base_terrain TRELLE_TERRAIN
> 		land_percent 100
> 		number_of_clumps 512
> 		terrain_mask 1
> 		height_limits 0 0
> 	}
>
> 	create_terrain BASE_TERRAIN
> 	{
> 		base_terrain TRELLE_TERRAIN
> 		land_percent 1
> 		number_of_clumps 24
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
> Write chapter 15 of 26, and only that: OBJECTS_GENERATION: 24 objects (PH_GENERIC_OFF); asks for PRELIMINARIES, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 9 more
> Close every block that you open.

**Vitruvius:** > *[Map of 6,558 characters, whole in the lesson itself.]*

---

### 343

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
> 9. OBJECTS_GENERATION: 35 patches of ground
>
> The script has 8,794 characters so far and stands in <LAND_GENERATION>. No `if` is open.
>
> Names that exist: LARGE_HUNT = 48, SMALL_HUNT = 1239, BIG_FISH2 = 455, BIG_FISH = 455, BIRD = 1028, HERDABLE = 1060, TERRAIN_BLOCKER = 1613, SAVANNAHLAND, DRYLAND, MAINLAND = 76, GIGANTIC_MAP.
>
> The last lines:
> ```rms
> create_land {	terrain_type MED_WATER	base_size 3	number_of_tiles 5	land_position 	86	12	}
> create_land {	terrain_type MED_WATER	base_size 3	number_of_tiles 5	land_position 	84	11	}
> create_land {	terrain_type MED_WATER	base_size 3	number_of_tiles 5	land_position 	83	10	}
> create_land {	terrain_type MED_WATER	base_size 3	number_of_tiles 5	land_position 	82	9	}
> create_land {	terrain_type MED_WATER	base_size 3	number_of_tiles 5	land_position 	81	8	}
> create_land {	terrain_type MED_WATER	base_size 3	number_of_tiles 5	land_position 	79	7	}
> create_land {	terrain_type MED_WATER	base_size 3	number_of_tiles 5	land_position 	78	6	}
> create_land {	terrain_type MED_WATER	base_size 3	number_of_tiles 5	land_position 	76	5	}
> create_land {	terrain_type MED_WATER	base_size 3	number_of_tiles 5	land_position 	75	4	}
> create_land {	terrain_type MED_WATER	base_size 3	number_of_tiles 5	land_position 	74	4	}
> ```
>
> Write chapter 3 of 9, and only that: LAND_GENERATION: 73 other lands
> Close every block that you open.

**Vitruvius:** > *[Map of 6,508 characters, whole in the lesson itself.]*

---

### 344

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Isthmus, in the Eastern manner, with wall and monastery. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 5 names
> 2. before the first section: 59 names
> 3. before the first section: 142 names
> 4. before the first section: 144 names
> 5. before the first section: 230 names
> 6. before the first section: 165 names
> 7. before the first section: 250 names
> 8. before the first section: 302 names (BARRACKS, ARCHERY_RANGE, STABLE, SIEGE_WORKSHOP and 298 more); asks for BUILDING_CONSTANTS, DEFENSIVE_STRUCTURES, HOUSE_OBJECTS, DECAYING_OBJECT and 3 more
> 9. PLAYER_SETUP: 13 names (NEW_PYRAMID, PRELIMINARIES, ESCALATION_MODE, EMPIRE_WARS_MODE and 5 more); 65 changes to the game with `effect_amount`; asks for PRELIMINARIES, LEGACY_CODE, EMPIRE_WARS, EW_TESTING and 8 more
> 10. PLAYER_SETUP: 17 names (PH_GENERIC_ON, PH_GENERIC_OFF, PH_LAND_ON, PH_LAND_OFF and 13 more); 130 changes to the game with `effect_amount`
> 11. LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION: the lands of the players; 1 other land; hills; cliffs; asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 4 more
> 12. TERRAIN_GENERATION: 2 names (PLACEHOLDER_WATER_A, PLACEHOLDER_WATER_B); 37 patches of ground (BEACH_TERRAIN, BASE_TERRAIN, PLACEHOLDER_WATER_A, PLACEHOLDER_WATER_B, ISLAND_TERRAIN, WATER_A and 1 more); asks for THEME_AMERICAN, THEME_COLD, THEME_AFRICAN, THEME_EASTERN and 6 more
> 13. TERRAIN_GENERATION: 42 patches of ground (BEACH_TERRAIN, WATER_A, PLACEHOLDER_TERRAIN, BEACH_DARK, WATER_B, WATER_C and 7 more); asks for COLLAPSE
> 14. OBJECTS_GENERATION: remarks and small settings
> 15. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
> 16. OBJECTS_GENERATION: 27 objects (PH_GENERIC_OFF, NEW_PYRAMID); asks for PRELIMINARIES, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 6 more
> 17. OBJECTS_GENERATION: 41 objects
> 18. OBJECTS_GENERATION: 2 names
> 19. OBJECTS_GENERATION: 17 objects
> 20. OBJECTS_GENERATION: 12 objects
> 21. OBJECTS_GENERATION: 11 objects
> 22. OBJECTS_GENERATION: 5 names
> 23. OBJECTS_GENERATION: 1 name
> 24. OBJECTS_GENERATION: 12 names
> 25. OBJECTS_GENERATION: 11 objects
> 26. OBJECTS_GENERATION: 6 objects
> 27. OBJECTS_GENERATION: 4 names
> 28. OBJECTS_GENERATION: 9 names
> 29. OBJECTS_GENERATION: 3 objects
>
> The script has 70,891 characters so far and stands in <CLIFF_GENERATION>. No `if` is open.
>
> Names that exist: PLACEHOLDER_TERRAIN = 64, WATER_A = 1, RESTRICTION_TERRAIN = 40, ISLAND_TERRAIN = 41, BASE_TERRAIN = 14, BEACH_TERRAIN = 2, COLLAPSE, THEME_EASTERN, LAZY_FEMALE = 851, LAZY_MALE = 1285, LAZY_VILLAGER = 1285, ESCALATION_REVEALER = 1775, REVEALER_REMOVABLE = 201, REVEALER_TEMPORARY = 127, REVEALER_PERMANENT = 0, PH_WATER_OFF = 630, PH_WATER_ON = 604, PH_HYBRID_OFF = 633, PH_HYBRID_ON = 603, PH_COMPOSITE_OFF = 645, PH_COMPOSITE_ON = 602, PH_LAND_OFF = 643, PH_LAND_ON = 601, PH_GENERIC_OFF = 649, and 810 more.
>
> The last lines:
> ```rms
> 			number_of_clumps 230
> 		elseif GIGANTIC_MAP
> 			number_of_tiles 1485
> 			number_of_clumps 278
> 		elseif LUDIKRIS_MAP
> 			number_of_tiles 5888
> 			number_of_clumps 1104
> 		endif
> 	}
>
> <CLIFF_GENERATION>
> 	if ENABLE_CLIFFS
>
> 		if TINY_MAP
> 			min_number_of_cliffs 4
> 			max_number_of_cliffs 7
> 		elseif SMALL_MAP
> 			min_number_of_cliffs 6
> 			max_number_of_cliffs 11
> 		elseif MEDIUM_MAP
> 			min_number_of_cliffs 8
> 			max_number_of_cliffs 14
> 		elseif LARGE_MAP
> 			min_number_of_cliffs 12
> 			max_number_of_cliffs 20
> 		elseif HUGE_MAP
> 			min_number_of_cliffs 14
> 			max_number_of_cliffs 24
> 		elseif GIGANTIC_MAP
> 			min_number_of_cliffs 17
> 			max_number_of_cliffs 29
> 		elseif LUDIKRIS_MAP
> 			min_number_of_cliffs 69
> 			max_number_of_cliffs 115
> 		endif
>
> 		min_length_of_cliff 4
> 		max_length_of_cliff 6
> 		cliff_curliness 10
> 		min_distance_cliffs 2
> 	else
> 		min_number_of_cliffs 0
> 		max_number_of_cliffs 0
> 	endif
> ```
>
> Write chapter 12 of 29, and only that: TERRAIN_GENERATION: 2 names (PLACEHOLDER_WATER_A, PLACEHOLDER_WATER_B); 37 patches of ground (BEACH_TERRAIN, BASE_TERRAIN, PLACEHOLDER_WATER_A, PLACEHOLDER_WATER_B, ISLAND_TERRAIN, WATER_A and 1 more); asks for THEME_AMERICAN, THEME_COLD, THEME_AFRICAN, THEME_EASTERN and 6 more
> Close every block that you open.

**Vitruvius:** > *[Map of 6,472 characters, whole in the lesson itself.]*

---

### 345

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Fallof Axum: desert, road2 and road, with siege workshop, skeleton and shotelwarrior.
>
> The table of contents:
> 1. PLAYER_SETUP: remarks and small settings
> 2. LAND_GENERATION: 1 name
> 3. LAND_GENERATION: 5 names
> 4. TERRAIN_GENERATION: 51 patches of ground
> 5. ELEVATION_GENERATION and OBJECTS_GENERATION: 28 names
> 6. OBJECTS_GENERATION: 33 objects (BAOBAB_TREE, ACACIA_TREE, MAP_REVEALER, DLC_STELAE_C, STRANGETRADE, SIEGE_WORKSHOP and 5 more); asks for STRANGEROOM, MAPSIZE_TINY, MAPSIZE_SMALL
> 7. OBJECTS_GENERATION: 32 objects (DLC_SHOTELWARRIOR, BAOBAB_TREE, ACACIA_TREE, MAP_REVEALER, DLC_STELAE_C, STRANGETRADE and 5 more); asks for STRANGEROOM, MAPSIZE_TINY, MAPSIZE_SMALL
> 8. OBJECTS_GENERATION: 32 objects (GOODSIES, SOMEBARRELS, DLC_SHOTELWARRIOR, BAOBAB_TREE, ACACIA_TREE, MAP_REVEALER and 5 more); asks for STRANGEROOM, MAPSIZE_TINY, MAPSIZE_SMALL
> 9. OBJECTS_GENERATION: 32 objects (SKELETON, MRTORCH, GOODSIES, SOMEBARRELS, DLC_SHOTELWARRIOR, BAOBAB_TREE and 5 more); asks for STRANGEROOM
> 10. OBJECTS_GENERATION: 32 objects (SIEGE_WORKSHOP, MAP_REVEALER, SKELETON, MRTORCH, GOODSIES, SOMEBARRELS and 5 more); asks for STRANGEROOM
> 11. OBJECTS_GENERATION: 10 names (AXUM_8OUTSIDE, AXUM_12MEDIUM, AXUM_12OUTSIDE, AXUM_12FAR and 1 more); 28 objects (MAP_REVEALER, STRANGETRADE, SIEGE_WORKSHOP, SKELETON, MRTORCH, GOODSIES and 5 more); asks for STRANGEROOM, MAPSIZE_MINI, MAPSIZE_TINY, MAPSIZE_SMALL and 6 more
> 12. OBJECTS_GENERATION: 10 names (8_MILITARYBUILD, 13_MILITARYBUILD, 18_MILITARYBUILD); 22 objects (BARRACKS, ARCHERY_RANGE, STABLE, FLAG_C, BLANKOBJECT, GUARD_TOWER and 4 more); asks for AXUM_8OUTSIDE, AXUM_12MEDIUM, AXUM_12OUTSIDE, AXUM_12FAR and 10 more
> 13. OBJECTS_GENERATION: 15 objects (ARCHERY_RANGE, STABLE, BARRACKS, MONASTERY, CASTLE, DLC_CAMELARCHER and 1 more); asks for 13_MILITARYBUILD, 8_MILITARYBUILD, 18_MILITARYBUILD
>
> The script has 56,339 characters so far and stands in <OBJECTS_GENERATION>. No `if` is open.
>
> Names that exist: STRANGEROOM, ECOCAMPTERRAIN = 46, SOMEBARRELS = 1330, GOODSIES = 1321, MRTORCH = 1377, STRANGETRADE = 1647, BAOBAB_TREE = 1052, ACACIA_TREE = 1063, CENTRALBUILDING = 1378, BLANKOBJECT = 647, PEKNASOCHA = 1279, NICEPAV_C = 626, NICEPAV_B = 625, NICEPAV_A = 624, BROKENCARTIE = 1094, NOVASOCHA = 1279, GUARD_BATTLEELEPHANT = 1132, GUARD_KARAMBIT = 1123, GUARD_AMAZONARCHER = 850, GUARD_AMAZONWARRIOR = 825, MRJAYAVIRA = 1164, MRGAJAH = 1157, MRYEKUNO = 1064, MSYODIT = 1066, and 6 more.
>
> Actor areas that are taken: 82 (MAP_REVEALER), 83 (MAP_REVEALER), 81 (DLC_STELAE_C), 84 (MAP_REVEALER), 87 (MAP_REVEALER), 85 (MAP_REVEALER), 90 (MAP_REVEALER), 92 (MAP_REVEALER), 93 (MAP_REVEALER), 91 (DLC_STELAE_C), 94 (MAP_REVEALER), 97 (MAP_REVEALER), 95 (MAP_REVEALER), 100 (MAP_REVEALER), 102 (MAP_REVEALER), 103 (MAP_REVEALER), 101 (DLC_STELAE_C), 104 (MAP_REVEALER), 107 (MAP_REVEALER), 105 (MAP_REVEALER).
>
> The last lines:
> ```rms
>   number_of_groups 1
>   set_gaia_object_only
>   actor_area_to_place_in 100
>   actor_area 101
>   actor_area_radius 14
>   min_distance_group_placement 1
> }
>
> create_object MAP_REVEALER
> {
>   number_of_objects 1
>   number_of_groups 1
>   set_gaia_object_only
>   actor_area_to_place_in 102
>   avoid_actor_area 103
>   actor_area 104
>   actor_area_radius 0
> }
>
> create_object MAP_REVEALER
> {
>   number_of_objects 1
>   number_of_groups 1
>   set_gaia_object_only
>   actor_area_to_place_in 104
>   actor_area 107
> if STRANGEROOM
>   actor_area_radius 4
> else
>   actor_area_radius 2
> endif
> }
>
> create_object MAP_REVEALER
> {
>   number_of_objects 1
>   number_of_groups 1
>   set_gaia_object_only
>   actor_area_to_place_in 104
>   actor_area 105
>   actor_area_radius 3
> }
>
> create_object STRANGETRADE
> {
>   number_of_objects 1
>   number_of_groups 1
>   set_gaia_object_only
>   actor_area_to_place_in 107
>   min_distance_group_placement 4
> }
> ```
>
> Write chapter 10 of 13, and only that: OBJECTS_GENERATION: 32 objects (SIEGE_WORKSHOP, MAP_REVEALER, SKELETON, MRTORCH, GOODSIES, SOMEBARRELS and 5 more); asks for STRANGEROOM
> Close every block that you open.

**Vitruvius:** > *[Map of 6,601 characters, whole in the lesson itself.]*

---

### 346

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Sheepfold: grass, ice and gravel default, with deadtree, africanbush and granary. It should also work as Empire Wars.
>
> The table of contents:
> 1. PLAYER_SETUP: 29 names
> 2. LAND_GENERATION: the lands of the players
> 3. LAND_GENERATION: 70 other lands
> 4. LAND_GENERATION: 70 other lands
> 5. LAND_GENERATION: 70 other lands
> 6. LAND_GENERATION: 70 other lands
> 7. LAND_GENERATION: 70 other lands (part 5)
> 8. LAND_GENERATION: 70 other lands (part 6)
> 9. LAND_GENERATION: 70 other lands (part 7)
> 10. LAND_GENERATION: 69 other lands
> 11. LAND_GENERATION: 69 other lands (part 2)
> 12. LAND_GENERATION: 69 other lands (part 3)
> 13. LAND_GENERATION: 69 other lands (part 4)
> 14. LAND_GENERATION: 69 other lands (part 5)
> 15. LAND_GENERATION: 69 other lands (part 6)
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
> The script has 61,343 characters so far and stands in <LAND_GENERATION>. Still open: `if TRUE`.
>
> Names that exist: EW_DEFAULT, EW_POST, EW_IMPERIAL, EW_CASTLE, EW_FEUDAL, EW_DARK, EW_REVEALER = 851, LUMBERJACK_MALE = 123, LUMBERJACK_FEMALE = 218, LAZY_VILLAGER = 1285, BLANKOBJECT = 647, PH_PLAYER_OFF = 647, PH_NEUTRAL_OFF = 346, ONGRID_PLACEHOLDER = 278, S_STRAGGLER = 1250, HERDABLE_B = 1060, HERDABLE_A = 1245, ROCK2 = 1323, FALCON = 1056, SHEEP_DEAD = 595, BUSH_FOREST = 89, WET_ROCK = 82, WET_GRAVEL = 81, UNDERBURSH = 71, and 5 more.
>
> The last lines:
> ```rms
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 12 81
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 12 82
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 12 83
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 12 84
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 12 85
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 12 86
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 12 87
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 12 88
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 12 89
>   base_size 1
>   number_of_tiles 0
> }
> ```
>
> Write chapter 11 of 29, and only that: LAND_GENERATION: 69 other lands (part 2)
> Close every block that you open.

**Vitruvius:** > *[Map of 6,463 characters, whole in the lesson itself.]*

---

### 347

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Vulpine, with felled tree. It should also work as Empire Wars.
>
> The table of contents:
> 1. PLAYER_SETUP and LAND_GENERATION and ELEVATION_GENERATION: 44 names (MAPSCALE_MODIFIER, STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, BEACH_TERRAIN and 39 more); 8 changes to the game with `effect_amount`; 17 other lands; hills; asks for OVERWRITES, MAP_CONSTANTS, CONFINED_SETUP
> 2. CLIFF_GENERATION and TERRAIN_GENERATION: 43 patches of ground (MIDDLE_TERRAIN, PLACEHOLDER_TERRAIN_A, BASE_TERRAIN, BASE_FOREST, BASE_TERRAIN_VARIATION_A, BASE_TERRAIN_VARIATION_B and 12 more)
> 3. OBJECTS_GENERATION: remarks and small settings
> 4. OBJECTS_GENERATION: 21 names (RESOURCE_SPACING_DEFAULT, RESOURCE_SPACING_FAR, RESOURCE_RESTRICTION, HUNTABLE_SMALL_COUNT and 17 more); 3 objects (PLACEHOLDER_GENERIC, REVEALER_SMALL, SPECIAL_BUILDING); asks for TERRAIN_DEBUGGING, PRELIMINARIES, NOMAD_START, DEATH_MATCH and 2 more
> 5. OBJECTS_GENERATION: 4 objects (FORAGE_BUSH, PLACEHOLDER_GENERIC, GOLD); asks for INFINITE_RESOURCES
> 6. OBJECTS_GENERATION: 3 objects
> 7. OBJECTS_GENERATION: 3 objects
> 8. OBJECTS_GENERATION: 10 names
>
> Write chapter 1 of 8, and only that: PLAYER_SETUP and LAND_GENERATION and ELEVATION_GENERATION: 44 names (MAPSCALE_MODIFIER, STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, BEACH_TERRAIN and 39 more); 8 changes to the game with `effect_amount`; 17 other lands; hills; asks for OVERWRITES, MAP_CONSTANTS, CONFINED_SETUP
> Close every block that you open.

**Vitruvius:** > *[Map of 6,467 characters, whole in the lesson itself.]*

---

### 348

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Kilimanjaro: water shallow, snow and snow strong, with cactus and skeleton. It should also work as Empire Wars.
>
> Write no script yet. Give the table of contents: 6 numbered lines, in the order of the file. Each names its section, a colon, and what the chapter holds. The names of the map come first, then the sections in the order of the game: PLAYER_SETUP, LAND_GENERATION, ELEVATION_GENERATION, CLIFF_GENERATION, TERRAIN_GENERATION, CONNECTION_GENERATION, OBJECTS_GENERATION. Every player must get a Town Center, villagers and a king for Regicide.

**Vitruvius:** 1. PLAYER_SETUP: 26 names (MAPSCALE_MODIFIER, STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, BEACH_TERRAIN and 21 more); asks for OVERWRITES, MAP_CONSTANTS, CONFINED_SETUP
2. LAND_GENERATION: 17 names (CIRCLE_TERRAIN, CIRCLE_TILES, CIRCLE_BASE, CIRCLE_CLUMPING and 3 more); 24 other lands; asks for MAPSIZE_MINI, MAPSIZE_TINY, MAPSIZE_ENORMOUS, MAPSIZE_COLOSSAL and 3 more
3. LAND_GENERATION: the lands of the players; 45 other lands
4. ELEVATION_GENERATION and CLIFF_GENERATION and TERRAIN_GENERATION: 10 names (PLAYER_FOREST_TILES, PLAYER_FOREST_CLUMPS, PLAYER_FOREST_AVOIDANCE, PLAYER_FOREST_AVOIDANCE_EXTERNAL and 6 more); hills; 36 patches of ground (MOUNTAIN_TERRAIN, SNOW_STRONG, SNOW, SNOW_LIGHT, BASE_FOREST, BASE_TERRAIN and 11 more); asks for MAPSIZE_MINI, MAPSIZE_TINY, MAPSIZE_SMALL, MAPSIZE_MEDIUM and 10 more
5. OBJECTS_GENERATION: 32 names (RESOURCE_SPACING_DEFAULT, RESOURCE_SPACING_FAR, RESOURCE_RESTRICTION, GOLD_PRIMARY_SIZE and 23 more); 8 objects (PLACEHOLDER_GENERIC, GOLD, STONE); asks for TERRAIN_DEBUGGING, PRELIMINARIES, NOMAD_START, DEATH_MATCH and 1 more
6. OBJECTS_GENERATION: 10 names (FRESHWATER_COUNT, SALTWATER_COUNT, STRAGGLER_CAA_A, STRAGGLER_CAA_B and 6 more); 21 objects (ROCK_A, PLANT_DEAD, PLANT, SKELETON, FLAG_FE, FLAG_N and 5 more); asks for DEATH_MATCH, EXTRA_STUFF, EMPIRE_WARS_MODE, ESCALATION_MODE and 3 more

---

### 349

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Random World: med water, water and leaves, with oaktree, transport ship and rock.
>
> Write no script yet. Give the table of contents: 9 numbered lines, in the order of the file. Each names its section, a colon, and what the chapter holds. The names of the map come first, then the sections in the order of the game: PLAYER_SETUP, LAND_GENERATION, ELEVATION_GENERATION, CLIFF_GENERATION, TERRAIN_GENERATION, CONNECTION_GENERATION, OBJECTS_GENERATION. Every player must get a Town Center, villagers and a king for Regicide.

**Vitruvius:** 1. PLAYER_SETUP: 40 names (MAINLAND, TERRAIN_BLOCKER, HERDABLE, BIRD and 7 more); asks for LUDIKRIS_MAP, GIGANTIC_MAP, HUGE_MAP, LARGE_MAP and 4 more
2. LAND_GENERATION: 72 other lands
3. LAND_GENERATION: 73 other lands
4. LAND_GENERATION: the lands of the players; 54 other lands; asks for TINY_MAP, GIGANTIC_MAP, HUGE_MAP, LARGE_MAP and 2 more
5. ELEVATION_GENERATION: 11 other lands; hills; asks for GIGANTIC_MAP, HUGE_MAP, LARGE_MAP, MEDIUM_MAP and 2 more
6. TERRAIN_GENERATION: 24 patches of ground (DEEP_WATER, DLC_BLACK, MAINLAND, MED_WATER, SHALLOW, DLC_MANGROVESHALLOW and 4 more); asks for GIGANTIC_MAP, HUGE_MAP, LARGE_MAP, MEDIUM_MAP and 2 more
7. TERRAIN_GENERATION: 24 patches of ground (SHALLOW, MAINLAND, LEAVES, DESERT, SNOW, ICE); asks for GIGANTIC_MAP, HUGE_MAP, LARGE_MAP, MEDIUM_MAP and 2 more
8. TERRAIN_GENERATION: asks for DRYLAND
9. OBJECTS_GENERATION: 35 patches of ground (GRASS, DLC_JUNGLEGRASS, GRASS2, DLC_JUNGLELEAVES, DLC_SAVANNAH, DIRT3 and 16 more); 24 objects (TRANSPORT_SHIP, TERRAIN_BLOCKER, ROCK, VILLAGER, KING, HORSE and 13 more); asks for GIGANTIC_MAP, HUGE_MAP, LARGE_MAP, MEDIUM_MAP and 5 more

---

### 350

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Eye: shallow, water brown and underbrush leaves, with goat, mangrove tree and orangebush. It should also work as Empire Wars.
>
> Write no script yet. Give the table of contents: 6 numbered lines, in the order of the file. Each names its section, a colon, and what the chapter holds. The names of the map come first, then the sections in the order of the game: PLAYER_SETUP, LAND_GENERATION, ELEVATION_GENERATION, CLIFF_GENERATION, TERRAIN_GENERATION, CONNECTION_GENERATION, OBJECTS_GENERATION. Every player must get a Town Center, villagers and a king for Regicide.

**Vitruvius:** 1. PLAYER_SETUP and LAND_GENERATION: 15 names (WATER_BROWN, EVIL_FOG, UNDERBRUSH_LEAVES, WET_ROCK and 11 more); 32 other lands
2. LAND_GENERATION: 55 other lands
3. LAND_GENERATION: 59 other lands
4. ELEVATION_GENERATION and TERRAIN_GENERATION: 23 other lands; 20 patches of ground (DLC_MANGROVESHALLOW, DLC_MANGROVEFOREST, DLC_FORESTAUTUMN, UNDERBRUSH_LEAVES, DLC_ROCK, DESERT and 5 more); asks for 4_PLAYER_GAME, SINGLE_EYE, DOUBLE_EYE
5. CONNECTION_GENERATION and OBJECTS_GENERATION: roads; 30 objects (BLACK_TILE, ONGRID_PLACEHOLDER_2, FLAME4, ONGRID_PLACEHOLDER, TOWN_CENTER, VILLAGER and 7 more); asks for REGICIDE, SINGLE_EYE, EMPIRE_WARS
6. OBJECTS_GENERATION: 20 objects (GOLD, STONE, ONGRID_PLACEHOLDER_2, DLC_ELEPHANT, DLC_IBEX, DLC_GOAT and 7 more)

---

### 351

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Karsts, in the European manner, with wall and monastery. It should also work as Empire Wars.
>
> Write no script yet. Give the table of contents: 35 numbered lines, in the order of the file. Each names its section, a colon, and what the chapter holds. The names of the map come first, then the sections in the order of the game: PLAYER_SETUP, LAND_GENERATION, ELEVATION_GENERATION, CLIFF_GENERATION, TERRAIN_GENERATION, CONNECTION_GENERATION, OBJECTS_GENERATION. Every player must get a Town Center, villagers and a king for Regicide.

**Vitruvius:** 1. before the first section: 5 names (THEME_EUROPEAN, COLLAPSE, ENABLE_FORAGERS, DECREASE_HERDABLE and 1 more)
2. before the first section: 55 names (S_STRAGGLER, O_STRAGGLER, BEACH_TERRAIN, SPAWN_TERRAIN and 51 more); asks for OVERWRITES, MAP_CONSTANTS
3. before the first section: 142 names (WATER_A, WATER_B, WATER_C, TERRAIN_SHALLOWS and 23 more); asks for THEME_CONSTANTS, THEME_CUSTOM, THEME_EUROPEAN, TWO_A and 13 more
4. before the first section: 144 names (PREDATOR_A, PREDATOR_B, NERITIC_A, AQUATIC_A and 24 more); asks for SIX_A, SIX_B, SIX_C, SIX_D and 10 more
5. before the first section: 230 names (UNGULATE_A, UNGULATE_B, LUREABLE_A, LUREABLE_B and 24 more); asks for THREE_A, THREE_B, THREE_C, TWO_A and 12 more
6. before the first section: 165 names (ORIGIN_PLACEHOLDER, PLACEHOLDER_TERRAIN, PLACEHOLDER_FOREST, REPLACE_A and 160 more); asks for CUSTOM_CONSTANTS, SECURE_FOREST, TERRAIN_CONSTANTS, WILD_ANIMALS
7. before the first section: 250 names (TREE_OAK, TREE_PALM, TREE_JUNGLE, TREE_BAMBOO and 246 more); asks for RESOURCE_OBJECTS, UNIT_CONSTANTS
8. before the first section: 302 names (BARRACKS, ARCHERY_RANGE, STABLE, SIEGE_WORKSHOP and 298 more); asks for BUILDING_CONSTANTS, DEFENSIVE_STRUCTURES, HOUSE_OBJECTS, DECAYING_OBJECT and 3 more
9. PLAYER_SETUP: 12 names (PRELIMINARIES, ESCALATION_MODE, EMPIRE_WARS_MODE, FEUDAL_AGE_START and 4 more); 67 changes to the game with `effect_amount`; asks for PRELIMINARIES, LEGACY_CODE, EMPIRE_WARS, EW_TESTING and 8 more
10. PLAYER_SETUP: 17 names (PH_GENERIC_ON, PH_GENERIC_OFF, PH_LAND_ON, PH_LAND_OFF and 13 more); 127 changes to the game with `effect_amount`
11. LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION: the lands of the players; 1 other land; hills; cliffs; asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 11 more
12. TERRAIN_GENERATION: 46 names (INDEPENDENT_FOREST, ONE_GENERATION, TWO_GENERATION, THREE_GENERATION and 7 more); 17 patches of ground (BASE_FOREST, BOG_TERRAIN, REPLACE_A, REPLACE_B, REPLACE_C, REPLACE_D and 5 more); asks for THEME_AMERICAN, THEME_COLD, THEME_AFRICAN, THEME_EASTERN and 32 more
13. TERRAIN_GENERATION: 57 patches of ground (ORIGIN_PLACEHOLDER, PLACEHOLDER_TERRAIN); asks for INVALID_FOREST
14. TERRAIN_GENERATION: 10 patches of ground (SPAWN_FOREST, EXTRA_CLUMP_TERRAIN); asks for VALID_FOREST, TEAMS_CONNECTED, DYNAMIC_SIZE, MEDIUM_MAP and 7 more
15. TERRAIN_GENERATION: 7 patches of ground (SPAWN_FOREST, EXTRA_CLUMP_TERRAIN); asks for TEAMS_CONNECTED, DYNAMIC_SIZE, MEDIUM_MAP, LARGE_MAP and 9 more
16. TERRAIN_GENERATION: 54 patches of ground (SPAWN_TERRAIN); asks for DEBUG_MODE, ORIGIN_CONSTANT
17. TERRAIN_GENERATION: 52 patches of ground (SPAWN_TERRAIN, BASE_TERRAIN_VARIATION)
18. TERRAIN_GENERATION: 56 patches of ground (PLACEHOLDER_TERRAIN, BASE_TERRAIN, BASE_TERRAIN_VARIATION); asks for COLLAPSE
19. TERRAIN_GENERATION: 37 patches of ground (BASE_TERRAIN, BASE_TERRAIN_VARIATION, BASE_BLEND_B, BASE_BLEND_C, ROCK_TERRAIN); asks for COLLAPSE
20. OBJECTS_GENERATION: remarks and small settings
21. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
22. OBJECTS_GENERATION: 28 objects (PH_GENERIC_OFF); asks for PRELIMINARIES, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 6 more
23. OBJECTS_GENERATION: 38 objects (PH_GENERIC_OFF)
24. OBJECTS_GENERATION: 2 names (TOWN_HERDABLE); 22 objects (ROCK_A, ROCK_B, PH_GENERIC_ON, PH_GENERIC_OFF, ESCALATION_REVEALER, PH_COMPOSITE_OFF and 1 more); asks for CENTRALISE_OBJECT, NOMAD_START, EMPIRE_WARS_MODE, ESCALATION_MODE and 13 more
25. OBJECTS_GENERATION: 10 objects (PH_COMPOSITE_ON, PH_COMPOSITE_OFF, WALL, MONASTERY); asks for CENTRALISE_OBJECT, NOMAD_START, REGICIDE, CAPTURE_THE_RELIC and 4 more
26. OBJECTS_GENERATION: 22 objects (S_STRAGGLER, PH_GENERIC_OFF, SHRUB, GOLD, STONE); asks for NOMAD_START, DEATH_MATCH, INFINITE_RESOURCES, EMPIRE_WARS_MODE and 1 more
27. OBJECTS_GENERATION: 1 name (LIMIT_GENERATION); 14 objects (PH_GENERIC_OFF, PH_GENERIC_ON, HERDABLE_A, LUREABLE_A); asks for DEATH_MATCH, INFINITE_RESOURCES, TOWN_HERDABLE, DEBUG_MODE and 14 more
28. OBJECTS_GENERATION: 10 objects (PREDATOR_A, O_STRAGGLER, RELIC, GOLD, STONE, UNGULATE_B and 1 more); asks for DEATH_MATCH, NOMAD_START, EMPIRE_WARS_MODE, LEGACY_RELICS and 8 more
29. OBJECTS_GENERATION: 13 names (EXTRA_STUFF, LM_A, LF_A, LM_B and 9 more); 25 objects (NERITIC_A, PH_WATER_ON, TREE_REEDS, LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF and 1 more); asks for EXTRA_STUFF, EMPIRE_WARS_MODE, CENTRALISE_OBJECT, LM_A and 11 more
30. OBJECTS_GENERATION: 14 objects (PH_GENERIC_OFF, MILL, VILLAGER, PH_GENERIC_ON, MINING_CAMP); asks for ENABLE_FORAGERS, ENABLE_HUNTERS, ENABLE_FISHERMEN, ENABLE_DOCK
31. OBJECTS_GENERATION: 6 objects (LUMBER_CAMP, VILLAGER, PH_GENERIC_OFF)
32. OBJECTS_GENERATION: 4 names (LM_A, LF_A, LM_B, LF_B); 9 objects (LUMBER_CAMP, VILLAGER, PH_GENERIC_OFF, HOUSE, BARRACKS, BLACKSMITH and 2 more); asks for ESCALATION_MODE, CENTRALISE_OBJECT, LM_A, LF_A
33. OBJECTS_GENERATION: 9 names (LM_C, LF_C, LM_D, LF_D and 5 more); 25 objects (LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF, LUMBER_CAMP, VILLAGER, HOUSE and 4 more); asks for CENTRALISE_OBJECT, LM_B, LF_B, LM_C and 9 more
34. OBJECTS_GENERATION: 2 objects (RELIC); asks for BALANCED_RELICS, LUDIKRIS_MAP, 1_PLAYER_GAME, 2_PLAYER_GAME and 12 more
35. OBJECTS_GENERATION: 1 object (RELIC); asks for 1_PLAYER_GAME, 2_PLAYER_GAME, TINY_MAP, 3_PLAYER_GAME and 10 more

---

### 352

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Umm-Al-Samim: shallow, water green and desert, with crater, goat and archer. It should also work as Empire Wars.
>
> The table of contents:
> 1. PLAYER_SETUP and LAND_GENERATION and ELEVATION_GENERATION: 22 names (GRAVEL, MUD, BEACH_BUILDABLE, WATER_GREEN and 18 more); 9 changes to the game with `effect_amount`; the lands of the players; 1 other land; hills; asks for EMPIRE_WARS, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 4 more
> 2. TERRAIN_GENERATION: 51 patches of ground (DLC_CRACKED, DLC_NEWSHALLOW, SHALLOW, WATER_GREEN, DESERT, DLC_SAVANNAH and 4 more)
> 3. OBJECTS_GENERATION: 41 objects (SEAGULLS, DLC_ANIMALSKELETON, CRACKS, CRATER, BLANKOBJECT, TOWN_CENTER and 13 more); asks for EMPIRE_WARS, REGICIDE
> 4. OBJECTS_GENERATION: 26 objects (DRY_BUSH, VILLAGER, MULE_CART, KING, CAMEL_SCOUT, DLC_GOAT and 15 more); asks for EMPIRE_WARS, REGICIDE
> 5. OBJECTS_GENERATION: 9 objects (ARCHER, EASTERN_SWORDSMAN, GOLD, STONE, DLC_WILD_CAMEL, DLC_VULTURE); asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 3 more
>
> The script has 24,665 characters so far and stands in <OBJECTS_GENERATION>. No `if` is open.
>
> Names that exist: EASTERN_SWORDSMAN = 894, MULE_CART = 1808, DRY_BUSH = 1365, REED_TREE = 1350, LUMBER = 1320, OX_WAGON = 1273, TENT_E = 1101, TENT_D = 1100, TENT_C = 1099, TENT_B = 1098, TENT_A = 1097, CAMEL_SCOUT = 897, SEAGULLS = 303, BLOCKER = 1776, ONGRID_PLACEHOLDER_2 = 1613, ON_GRID = 1291, BLANKOBJECT = 647, ONGRID_PLACEHOLDER_1 = 278, WATER_GREEN = 95, BEACH_BUILDABLE = 79, MUD = 76, GRAVEL = 70.
>
> Actor areas that are taken: 71 (VILLAGER), 9 (LUMBER_CAMP), 72 (VILLAGER), 99 (LUMBER_CAMP), 73 (VILLAGER), 61 (GOLD), 12 (GOLD), 10 (MINING_CAMP), 171 (VILLAGER), 80 (BLACKSMITH), 51 (BARRACKS), 1 (VILLAGER), 2 (MULE_CART), 3 (CAMEL_SCOUT), 4 (DLC_GOAT), 5 (DLC_GOAT), 62 (STONE), 606 (CRATER), 6666 (RELIC), 6667 (TENT_A).
>
> The last lines:
> ```rms
> }
>
> create_object LIGHT_CAVALRY {
> 	number_of_groups 8
> 	set_gaia_object_only
> 	set_gaia_unconvertible
> 	actor_area_to_place_in 6667
> 	temp_min_distance_group_placement 25
> 	min_distance_group_placement 1
> 	avoid_actor_area 606
> }
> create_object LIGHT_CAVALRY {
> 	number_of_groups 8
> 	set_gaia_object_only
> 	set_gaia_unconvertible
> 	actor_area_to_place_in 6667
> 	temp_min_distance_group_placement 25
> 	min_distance_group_placement 1
> 	avoid_actor_area 606
> }
> create_object CAVALRY_ARCHER {
> 	number_of_groups 8
> 	set_gaia_object_only
> 	set_gaia_unconvertible
> 	actor_area_to_place_in 6666
> 	temp_min_distance_group_placement 25
> 	min_distance_group_placement 1
> 	avoid_actor_area 606
> }
> create_object EASTERN_SWORDSMAN {
> 	number_of_groups 8
> 	set_gaia_object_only
> 	set_gaia_unconvertible
> 	actor_area_to_place_in 6666
> 	temp_min_distance_group_placement 25
> 	min_distance_group_placement 1
> 	avoid_actor_area 606
> }
> ```
>
> Write chapter 5 of 5, and only that: OBJECTS_GENERATION: 9 objects (ARCHER, EASTERN_SWORDSMAN, GOLD, STONE, DLC_WILD_CAMEL, DLC_VULTURE); asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 3 more
> Close every block that you open.

**Vitruvius:** > *[Map of 3,439 characters, whole in the lesson itself.]*

---

### 353

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Sheepfold: grass, ice and gravel default, with deadtree, africanbush and granary. It should also work as Empire Wars.
>
> The table of contents:
> 1. PLAYER_SETUP: 29 names
> 2. LAND_GENERATION: the lands of the players
> 3. LAND_GENERATION: 70 other lands
> 4. LAND_GENERATION: 70 other lands
> 5. LAND_GENERATION: 70 other lands
> 6. LAND_GENERATION: 70 other lands (part 4)
> 7. LAND_GENERATION: 70 other lands (part 5)
> 8. LAND_GENERATION: 70 other lands (part 6)
> 9. LAND_GENERATION: 70 other lands (part 7)
> 10. LAND_GENERATION: 69 other lands
> 11. LAND_GENERATION: 69 other lands (part 2)
> 12. LAND_GENERATION: 69 other lands (part 3)
> 13. LAND_GENERATION: 69 other lands (part 4)
> 14. LAND_GENERATION: 69 other lands (part 5)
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
> The script has 54,861 characters so far and stands in <LAND_GENERATION>. Still open: `if TRUE`.
>
> Names that exist: EW_DEFAULT, EW_POST, EW_IMPERIAL, EW_CASTLE, EW_FEUDAL, EW_DARK, EW_REVEALER = 851, LUMBERJACK_MALE = 123, LUMBERJACK_FEMALE = 218, LAZY_VILLAGER = 1285, BLANKOBJECT = 647, PH_PLAYER_OFF = 647, PH_NEUTRAL_OFF = 346, ONGRID_PLACEHOLDER = 278, S_STRAGGLER = 1250, HERDABLE_B = 1060, HERDABLE_A = 1245, ROCK2 = 1323, FALCON = 1056, SHEEP_DEAD = 595, BUSH_FOREST = 89, WET_ROCK = 82, WET_GRAVEL = 81, UNDERBURSH = 71, and 5 more.
>
> The last lines:
> ```rms
>   land_position 9 85
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 9 86
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 9 87
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 9 88
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 9 89
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 9 90
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 9 91
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 9 92
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 9 93
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 9 94
>   base_size 1
>   number_of_tiles 0
> }
> ```
>
> Write chapter 10 of 29, and only that: LAND_GENERATION: 69 other lands
> Close every block that you open.

**Vitruvius:** > *[Map of 6,481 characters, whole in the lesson itself.]*

---

### 354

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
> 18. LAND_GENERATION: 10 other lands; asks for LARGE_MOUNTAIN_A
> 19. LAND_GENERATION: 10 other lands
> 20. LAND_GENERATION: 5 other lands
> 21. LAND_GENERATION: 10 other lands; asks for LARGE_MOUNTAIN_B
> 22. LAND_GENERATION: 10 other lands (part 2)
> 23. LAND_GENERATION: 5 other lands (part 2)
> 24. LAND_GENERATION: 10 other lands; asks for LARGE_MOUNTAIN_C
> 25. LAND_GENERATION: 10 other lands (part 3)
> 26. LAND_GENERATION: 5 other lands (part 3)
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
> The script has 127,712 characters so far and stands in <LAND_GENERATION>. Still open: `if LARGE_MOUNTAIN_B`.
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
> 			land_position rnd(40,44) 34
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
> 			land_position rnd(40,44) 38
> 			land_id 500
> 		}
> ```
>
> Write chapter 22 of 78, and only that: LAND_GENERATION: 10 other lands (part 2)
> Close every block that you open.

**Vitruvius:** > *[Map of 6,528 characters, whole in the lesson itself.]*

---

### 355

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: New Forest Maze 256X, with red fox, shore fish and elephant.
>
> The table of contents:
> 1. PLAYER_SETUP: 160 names (有好果子吃, 主题森林, 初始空地, 林间空地 and 49 more); 15 changes to the game with `effect_amount`; asks for 热带, 南亚热带, 北亚热带, 暖温带半湿润区
> 2. PLAYER_SETUP: 250 names (看看鸟, 初始情趣小物品, 林间情趣小物品, 大块地情趣物品 and 40 more); asks for 暖温带半干旱区, 中温带湿润区, 中温带干旱区, 寒温带 and 2 more
> 3. LAND_GENERATION and ELEVATION_GENERATION and TERRAIN_GENERATION and CONNECTION_GENERATION: the lands of the players; 4 other lands; hills; 14 patches of ground (林间空地, 小块空地, 初始森林, 林间森林, 林间林间, 初始水洼 and 8 more); roads; asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 5 more
> 4. OBJECTS_GENERATION: 31 objects (TOWN_CENTER, VILLAGER, SCOUT, KING, CASTLE, SHORE_FISH and 10 more); asks for REGICIDE
> 5. OBJECTS_GENERATION: 35 objects (STONE, RELIC, 看看鸟, 家禽甲, 家禽乙, 家禽丙 and 8 more); asks for 解放生产力
> 6. OBJECTS_GENERATION: 30 objects
>
> Write chapter 1 of 6, and only that: PLAYER_SETUP: 160 names (有好果子吃, 主题森林, 初始空地, 林间空地 and 49 more); 15 changes to the game with `effect_amount`; asks for 热带, 南亚热带, 北亚热带, 暖温带半湿润区
> Close every block that you open.

**Vitruvius:** > *[Map of 6,500 characters, whole in the lesson itself.]*

---

### 356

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
> 10. LAND_GENERATION: 2 names (MIDDLE_HILLS, PLAYER_HILLS); the lands of the players; 38 other lands; asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 12 more
> 11. ELEVATION_GENERATION: hills; asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 10 more
> 12. TERRAIN_GENERATION: 46 names (INDEPENDENT_FOREST, ONE_GENERATION, TWO_GENERATION, THREE_GENERATION and 7 more); 20 patches of ground (ROCK_TERRAIN, SPAWN_TERRAIN, WALL_TERRAIN_BLEND, BASE_FOREST, BASE_FOREST_VARIATION_A, FALLEN_FOREST and 12 more); asks for THEME_AMERICAN, THEME_COLD, THEME_AFRICAN, THEME_EASTERN and 33 more
> 13. TERRAIN_GENERATION: 30 patches of ground (ORIGIN_PLACEHOLDER)
> 14. TERRAIN_GENERATION: 32 patches of ground (PLACEHOLDER_TERRAIN); asks for INVALID_FOREST
> 15. TERRAIN_GENERATION: 10 patches of ground (SPAWN_FOREST, EXTRA_CLUMP_TERRAIN); asks for VALID_FOREST, TEAMS_CONNECTED, DYNAMIC_SIZE, MEDIUM_MAP and 7 more
> 16. TERRAIN_GENERATION: 7 patches of ground (SPAWN_FOREST, EXTRA_CLUMP_TERRAIN); asks for TEAMS_CONNECTED, DYNAMIC_SIZE, MEDIUM_MAP, LARGE_MAP and 9 more
> 17. TERRAIN_GENERATION: 54 patches of ground (SPAWN_TERRAIN); asks for DEBUG_MODE, ORIGIN_CONSTANT
> 18. TERRAIN_GENERATION: 81 patches of ground (SPAWN_TERRAIN, BASE_BLEND_A, BASE_BLEND_B, BASE_BLEND_C, BASE_BLEND_D, OUTPOST_TERRAIN_BLEND and 3 more); asks for COLLAPSE
> 19. CONNECTION_GENERATION: roads
> 20. OBJECTS_GENERATION: remarks and small settings
> 21. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
> 22. OBJECTS_GENERATION: 24 objects
> 23. OBJECTS_GENERATION: 49 objects
> 24. OBJECTS_GENERATION: 22 objects
> 25. OBJECTS_GENERATION: 21 objects
> 26. OBJECTS_GENERATION: 17 objects
> 27. OBJECTS_GENERATION: 4 objects
> 28. OBJECTS_GENERATION: 10 objects
> 29. OBJECTS_GENERATION: 1 name
> 30. OBJECTS_GENERATION: 12 names
> 31. OBJECTS_GENERATION: 12 objects
> 32. OBJECTS_GENERATION: 9 objects
> 33. OBJECTS_GENERATION: 1 name
> 34. OBJECTS_GENERATION: 3 objects
>
> The script has 89,157 characters so far and stands in <TERRAIN_GENERATION>. Still open: `if SECURE_FOREST`.
>
> Names that exist: INVALID_FOREST, REPLACE_H = 62, REPLACE_G = 44, REPLACE_F = 34, REPLACE_E = 33, REPLACE_D = 87, REPLACE_C = 86, REPLACE_B = 85, REPLACE_A = 84, PLACEHOLDER_TERRAIN = 64, VALID_FOREST, EIGHT_GENERATION, SEVEN_GENERATION, SIX_GENERATION, FIVE_GENERATION, FOUR_GENERATION, THREE_GENERATION, TWO_GENERATION, ONE_GENERATION, INDEPENDENT_FOREST, PLAYER_HILLS, MIDDLE_HILLS, SPECIAL_BUILDING = 1378, SILENT_EXPLOSION = 94, and 830 more.
>
> The last lines:
> ```rms
> 		{
> 			base_terrain REPLACE_G
> 			land_percent 100
> 			number_of_clumps 512
> 			spacing_to_other_terrain_types 6
> 		}
>
> 		create_terrain ORIGIN_PLACEHOLDER
> 		{
> 			base_terrain REPLACE_G
> 			land_percent 100
> 			number_of_clumps 512
> 			spacing_to_other_terrain_types 6
> 		}
>
> 		create_terrain ORIGIN_PLACEHOLDER
> 		{
> 			base_terrain REPLACE_H
> 			land_percent 100
> 			number_of_clumps 512
> 			spacing_to_other_terrain_types 6
> 		}
>
> 		create_terrain ORIGIN_PLACEHOLDER
> 		{
> 			base_terrain REPLACE_H
> 			land_percent 100
> 			number_of_clumps 512
> 			spacing_to_other_terrain_types 6
> 		}
>
> 		create_terrain ORIGIN_PLACEHOLDER
> 		{
> 			base_terrain REPLACE_H
> 			land_percent 100
> 			number_of_clumps 512
> 			spacing_to_other_terrain_types 6
> 		}
>
> 		create_terrain ORIGIN_PLACEHOLDER
> 		{
> 			base_terrain REPLACE_H
> 			land_percent 100
> 			number_of_clumps 512
> 			spacing_to_other_terrain_types 6
> 		}
> ```
>
> Write chapter 14 of 34, and only that: TERRAIN_GENERATION: 32 patches of ground (PLACEHOLDER_TERRAIN); asks for INVALID_FOREST
> Close every block that you open.

**Vitruvius:** > *[Map of 3,796 characters, whole in the lesson itself.]*

> **They ask:** This chapter cannot be joined yet:
> - a block `{ }` or a lot `start_random` is left open at the end: the chapter was cut off or not closed
>
> Write the whole chapter again, mended.

**Vitruvius:** > *[Map of 4,791 characters, whole in the lesson itself.]*

---

[Next page](great_v1_24.md)
