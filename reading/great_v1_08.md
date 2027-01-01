# Giant maps, chapter by chapter, page 8 of 30

### 110

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Extraterrestrial: water, gravel default and road gravel, with rock, waterbuffalo and orangebush.
>
> The table of contents:
> 1. PLAYER_SETUP and LAND_GENERATION and ELEVATION_GENERATION and TERRAIN_GENERATION and CONNECTION_GENERATION: 12 names (EVIL_FOG, GRAVEL_DEFAULT, ROAD_GRAVEL, WET_GRAVEL and 8 more); 27 changes to the game with `effect_amount`; the lands of the players; hills; 24 patches of ground (EVIL_FOG, DLC_WATER4, ROAD_GRAVEL, WET_GRAVEL, DLC_DESERTGRAVEL); roads; asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 3 more
> 2. OBJECTS_GENERATION: 10 objects (ROCK_PILE, ROCK, DOCK, MERCHANT); asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 3 more
> 3. OBJECTS_GENERATION: 18 objects (VILLAGER, KING, DLC_WATERBUFFALO, PHOTONMAN, DLC_ORANGEBUSH, GOLD and 8 more); asks for REGICIDE, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 2 more
>
> The script has 7,745 characters so far and stands in <CONNECTION_GENERATION>. No `if` is open.
>
> Names that exist: MERCHANT = 1572, ROCK_PILE = 1323, PHOTONMAN = 1577, STORMY_DOG = 862, BUSH_A = 302, DLC_ROADGRAVEL = 103, DLC_DESERTGRAVEL = 102, WET_ROCK = 82, WET_GRAVEL = 81, ROAD_GRAVEL = 78, GRAVEL_DEFAULT = 70, EVIL_FOG = 69.
>
> The last lines:
> ```rms
> 	land_percent 100
> 	height_limits 0 0
> 	number_of_clumps 9320
> 	spacing_to_other_terrain_types 1
> 	set_flat_terrain_only
> }
>
>
> /* forests */
> /*
> #const BUSH_FOREST 89
> create_terrain BUSH_FOREST {
> 	base_terrain WET_GRAVEL
> 	land_percent 4
> 	number_of_clumps 16
> 	set_scale_by_groups
> 	set_avoid_player_start_areas
> }
> create_terrain BUSH_FOREST {
> 	base_terrain GRAVEL_DEFAULT
> 	land_percent 4
> 	number_of_clumps 16
> 	set_scale_by_groups
> 	set_avoid_player_start_areas
> }
>
> create_terrain WET_GRAVEL {
> 	base_terrain BUSH_FOREST
> 	land_percent 100
> 	number_of_clumps 9320
> 	terrain_mask 1
> }
> */
>
>
> /* =================================================================================================== */
> <CONNECTION_GENERATION>
>
> accumulate_connections
>
> create_connect_all_lands {
> 	replace_terrain BEACH DLC_WETBEACH
> 	terrain_size GRAVEL_DEFAULT 999 0
> 	terrain_size WET_GRAVEL 999 0
> 	terrain_size DLC_DESERTGRAVEL 999 0
> }
> ```
>
> Write chapter 2 of 3, and only that: OBJECTS_GENERATION: 10 objects (ROCK_PILE, ROCK, DOCK, MERCHANT); asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 3 more
> Close every block that you open.

**Vitruvius:** > *[Map of 3,561 characters, whole in the lesson itself.]*

---

### 111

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
> 8. before the first section: 302 names
> 9. PLAYER_SETUP: 13 names
> 10. PLAYER_SETUP: 17 names
> 11. LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION: the lands of the players
> 12. TERRAIN_GENERATION: 2 names (PLACEHOLDER_WATER_A, PLACEHOLDER_WATER_B); 37 patches of ground (BEACH_TERRAIN, BASE_TERRAIN, PLACEHOLDER_WATER_A, PLACEHOLDER_WATER_B, ISLAND_TERRAIN, WATER_A and 1 more); asks for THEME_AMERICAN, THEME_COLD, THEME_AFRICAN, THEME_EASTERN and 6 more
> 13. TERRAIN_GENERATION: 42 patches of ground (BEACH_TERRAIN, WATER_A, PLACEHOLDER_TERRAIN, BEACH_DARK, WATER_B, WATER_C and 7 more); asks for COLLAPSE
> 14. OBJECTS_GENERATION: remarks and small settings
> 15. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
> 16. OBJECTS_GENERATION: 27 objects (PH_GENERIC_OFF, NEW_PYRAMID); asks for PRELIMINARIES, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 6 more
> 17. OBJECTS_GENERATION: 41 objects (PH_GENERIC_OFF)
> 18. OBJECTS_GENERATION: 2 names (TOWN_HERDABLE); 17 objects (PH_GENERIC_ON, PH_GENERIC_OFF, ESCALATION_REVEALER, PH_COMPOSITE_OFF, PH_COMPOSITE_ON, WALL); asks for CENTRALISE_OBJECT, NOMAD_START, EMPIRE_WARS_MODE, ESCALATION_MODE and 16 more
> 19. OBJECTS_GENERATION: 17 objects (PH_COMPOSITE_ON, MONASTERY, PH_COMPOSITE_OFF, S_STRAGGLER, PH_GENERIC_OFF, SHRUB and 1 more); asks for CAPTURE_THE_RELIC, CENTRALISE_OBJECT, FAR_MONASTERY, NOMAD_START and 4 more
> 20. OBJECTS_GENERATION: 12 objects (PH_GENERIC_OFF, STONE, GOLD); asks for DEBUG_MODE, EMPIRE_WARS_MODE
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
> The script has 83,594 characters so far and stands in <OBJECTS_GENERATION>. Still open: `the else of TERRAIN_DEBUGGING`.
>
> Names that exist: PH_GENERIC_OFF = 649, PRELIMINARIES, NEW_PYRAMID = 1562, COLLAPSE, PLACEHOLDER_WATER_B = 74, PLACEHOLDER_WATER_A = 73, LAZY_FEMALE = 851, LAZY_MALE = 1285, LAZY_VILLAGER = 1285, ESCALATION_REVEALER = 1775, REVEALER_REMOVABLE = 201, REVEALER_TEMPORARY = 127, REVEALER_PERMANENT = 0, PH_WATER_OFF = 630, PH_WATER_ON = 604, PH_HYBRID_OFF = 633, PH_HYBRID_ON = 603, PH_COMPOSITE_OFF = 645, PH_COMPOSITE_ON = 602, PH_LAND_OFF = 643, PH_LAND_ON = 601, PH_GENERIC_ON = 600, CENTRALISE_OBJECT, FAR_MONASTERY, and 812 more.
>
> The last lines:
> ```rms
> 			terrain_mask 1
> 		}
>
> 		create_terrain BASE_TERRAIN
> 		{
> 			base_terrain RESTRICTION_TERRAIN
> 			land_percent 100
> 			number_of_clumps 512
> 			set_scale_by_groups
> 			terrain_mask 1
> 		}
>
> 		create_terrain BASE_TERRAIN
> 		{
> 			base_terrain RESTRICTION_TERRAIN
> 			land_percent 100
> 			number_of_clumps 512
> 			set_scale_by_groups
> 			terrain_mask 1
> 		}
>
> 		create_terrain BASE_TERRAIN
> 		{
> 			base_terrain RESTRICTION_TERRAIN
> 			land_percent 100
> 			number_of_clumps 512
> 			set_scale_by_groups
> 			terrain_mask 1
> 		}
>
> 		create_terrain BASE_TERRAIN
> 		{
> 			base_terrain RESTRICTION_TERRAIN
> 			land_percent 100
> 			number_of_clumps 512
> 			set_scale_by_groups
> 			terrain_mask 1
> 		}
>
> 		create_terrain BASE_TERRAIN
> 		{
> 			base_terrain RESTRICTION_TERRAIN
> 			land_percent 100
> 			number_of_clumps 512
> 			set_scale_by_groups
> 			terrain_mask 1
> 		}
> 	endif
>
> <OBJECTS_GENERATION>
> 	if TERRAIN_DEBUGGING
> 	else
> ```
>
> Write chapter 16 of 29, and only that: OBJECTS_GENERATION: 27 objects (PH_GENERIC_OFF, NEW_PYRAMID); asks for PRELIMINARIES, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 6 more
> Close every block that you open.

**Vitruvius:** > *[Map of 6,509 characters, whole in the lesson itself.]*

---

### 112

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Bf Rivers: water, med water and deep water, with rock and outlaw.
>
> The table of contents:
> 1. before the first section: 187 names
> 2. before the first section: 157 names (BEACH_TYPE, BERRY_TYPE, SHEEP_TYPE, BOAR_TYPE and 6 more); asks for USE_RANDOM_BEACHES, DE_AVAILABLE, DLC_NO_WK, TEMPERATE_ANIMALS and 5 more
> 3. PLAYER_SETUP and LAND_GENERATION and ELEVATION_GENERATION and TERRAIN_GENERATION: 7 names (ROAD_KOTH, ISLAND_25, ISLAND_26, ISLAND_27 and 1 more); 8 changes to the game with `effect_amount`; the lands of the players; 4 other lands; hills; 18 patches of ground (MED_WATER, DEEP_WATER, LAND_A, PLACEHOLDER_TERRAIN, FOREST_A, LAND_B and 5 more); asks for UP_EXTENSION, SUNNY_WEATHER, RAINY_WEATHER, THUNDERSTORM_WEATHER and 21 more
> 4. CONNECTION_GENERATION and OBJECTS_GENERATION: 4 names (BEACH_ICY, REED_TREE, OUTLAW, MASKING_UNIT); roads; 14 objects (REED_TREE, ROCK, TOWN_CENTER, VILLAGER, SCOUT, KING and 7 more); asks for FIXED_POSITIONS, DE_AVAILABLE, REGICIDE, SPECIAL_CENTER and 6 more
> 5. OBJECTS_GENERATION: 18 objects (GOLD, STONE, SHEEP_TYPE, DEER_TYPE, BOAR_TYPE, PREDATOR_TYPE and 2 more); asks for DEATH_MATCH, DEFEND_WONDER, DE_AVAILABLE
> 6. OBJECTS_GENERATION: 14 objects (GOLD, STONE, BERRY_TYPE, STRAGGLER_A, STRAGGLER_B, STRAGGLER_C and 7 more); asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 3 more
>
> The script has 40,784 characters so far and stands in <OBJECTS_GENERATION>. No `if` is open.
>
> Names that exist: SHORE_FISH_TYPE = 69, SECONDARY_FISH_TYPE = 455, FISH_TYPE = 458, BIRD_TYPE = 816, PREDATOR_TYPE = 126, DEER_TYPE = 65, SHEEP_TYPE = 594, BERRY_TYPE = 59, STRAGGLER_C = 411, STRAGGLER_B = 349, STRAGGLER_A = 351, LAND_A = 14, MASKING_UNIT = 127, OUTLAW = 158, REED_TREE = 1350, BEACH_ICY = 37, ROAD_KOTH = 40, SPECIAL_CENTER, ISLAND_27, ISLAND_26, ISLAND_25, BOAR_TYPE = 48, SAVANNAH_ANIMALS, ASIAN_JUNGLE, and 34 more.
>
> The last lines:
> ```rms
> 	min_distance_group_placement 6
> 	avoid_forest_zone 1
> }
>
> create_object GOLD
> {
> 	number_of_groups 2
> 	number_of_objects 5
> 	group_variance 1
> 	set_tight_grouping
> 	set_gaia_object_only
> 	place_on_specific_land_id 26
> 	min_distance_group_placement 6
> 	avoid_forest_zone 1
> }
>
> create_object STONE
> {
> 	number_of_groups 2
> 	number_of_objects 4
> 	group_variance 1
> 	set_tight_grouping
> 	set_gaia_object_only
> 	place_on_specific_land_id 26
> 	min_distance_group_placement 6
> 	avoid_forest_zone 1
> }
>
> create_object GOLD
> {
> 	number_of_groups 2
> 	number_of_objects 5
> 	group_variance 1
> 	set_tight_grouping
> 	set_gaia_object_only
> 	place_on_specific_land_id 27
> 	min_distance_group_placement 6
> 	avoid_forest_zone 1
> }
>
> create_object STONE
> {
> 	number_of_groups 2
> 	number_of_objects 4
> 	group_variance 1
> 	set_tight_grouping
> 	set_gaia_object_only
> 	place_on_specific_land_id 27
> 	min_distance_group_placement 6
> 	avoid_forest_zone 1
> }
> ```
>
> Write chapter 6 of 6, and only that: OBJECTS_GENERATION: 14 objects (GOLD, STONE, BERRY_TYPE, STRAGGLER_A, STRAGGLER_B, STRAGGLER_C and 7 more); asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 3 more
> Close every block that you open.

**Vitruvius:** > *[Map of 4,187 characters, whole in the lesson itself.]*

---

### 113

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Namib: desert, grass and palm desert, with goat, ostrich and lion. It should also work as Empire Wars.
>
> The table of contents:
> 1. PLAYER_SETUP and LAND_GENERATION and ELEVATION_GENERATION and TERRAIN_GENERATION: 7 names (PLACEHOLDER_1, SAND, REED_TREE, DRY_BUSH and 3 more); 1 change to the game with `effect_amount`; the lands of the players; 5 other lands; hills; 42 patches of ground (DLC_DRYGRASS, GRASS3, DLC_RAINFOREST, DLC_WATER5, PLACEHOLDER_1, PALM_DESERT and 5 more); asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 3 more
> 2. CONNECTION_GENERATION and OBJECTS_GENERATION: 2 names (DEATH_MATCH); roads; 27 objects (REED_TREE, DLC_ELEPHANT, TOWN_CENTER, BLANKOBJECT, VILLAGER, SCOUT and 8 more); asks for FIXED_POSITIONS, REGICIDE, EMPIRE_WARS, INFINITE_RESOURCES and 2 more
> 3. OBJECTS_GENERATION: 15 objects (RELIC, SHORE_FISH, SALMON, GOLD, STONE, DLC_GOAT and 8 more); asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 2 more
>
> The script has 8,806 characters so far and stands in <TERRAIN_GENERATION>. No `if` is open.
>
> Names that exist: BLANKOBJECT = 647, REED_TREE = 1350, ONGRID_PLACEHOLDER_2 = 1613, FALCON = 1056, DRY_BUSH = 1365, SAND = 79, PLACEHOLDER_1 = 16.
>
> The last lines:
> ```rms
> create_terrain DESERT { base_terrain PLACEHOLDER_1 land_percent 100 number_of_clumps 9320 }
>
>
> create_terrain DIRT { base_terrain DESERT land_percent 100 number_of_clumps 9320 height_limits 3 7 }
> create_terrain DIRT { base_terrain DESERT land_percent 100 number_of_clumps 9320 terrain_mask 2 height_limits 1 7 }
>
>
> /* cosmetic terrain mixing */
> create_terrain SAND {
> 	base_terrain DESERT
> 	number_of_clumps 20
> 	spacing_to_other_terrain_types 1
> 	land_percent 9
> 	set_scale_by_size
> 	terrain_mask 1
> 	height_limits 0 0
> }
> create_terrain DLC_DESERTGRAVEL {
> 	base_terrain DESERT
> 	number_of_clumps 20
> 	spacing_to_other_terrain_types 1
> 	land_percent 9
> 	set_scale_by_size
> 	terrain_mask 1
> 	height_limits 0 0
> }
> create_terrain DLC_QUICKSAND {
> 	base_terrain DESERT
> 	number_of_clumps 20
> 	spacing_to_other_terrain_types 1
> 	land_percent 9
> 	set_scale_by_size
> 	terrain_mask 1
> 	height_limits 0 0
> }
> ```
>
> Write chapter 2 of 3, and only that: CONNECTION_GENERATION and OBJECTS_GENERATION: 2 names (DEATH_MATCH); roads; 27 objects (REED_TREE, DLC_ELEPHANT, TOWN_CENTER, BLANKOBJECT, VILLAGER, SCOUT and 8 more); asks for FIXED_POSITIONS, REGICIDE, EMPIRE_WARS, INFINITE_RESOURCES and 2 more
> Close every block that you open.

**Vitruvius:** > *[Map of 8,125 characters, whole in the lesson itself.]*

---

### 114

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
> 13. OBJECTS_GENERATION: 30 objects (CYPRESS_TREE, OLIVE_TREE, GUARD_TOWER, STRANGETRADE, MAP_REVEALER, STRANGETORCH and 4 more)
> 14. OBJECTS_GENERATION: 29 objects (SKELETON, GOODSIES, BROKENCARTIE, CYPRESS_TREE, OLIVE_TREE, GUARD_TOWER and 4 more); asks for ACTIVATE_TRADE_SMALL
> 15. OBJECTS_GENERATION: 21 objects (MAP_REVEALER, STRANGETORCH, ROMAN_RUINS, SKELETON, GOODSIES, BROKENCARTIE and 4 more)
> 16. OBJECTS_GENERATION: 27 objects (STRANGETRADE, MAP_REVEALER, STRANGETORCH, ROMAN_RUINS, SKELETON, GOODSIES and 4 more); asks for ACTIVATE_TRADE_MEDIUM
> 17. OBJECTS_GENERATION: 5 names (ACTIVATE_MIL_SMALL, ACTIVATE_MIL_MEDIUM); 28 objects (SKELETON, GOODSIES, BROKENCARTIE, CYPRESS_TREE, OLIVE_TREE, GUARD_TOWER and 7 more); asks for MAPSIZE_TINY, MAPSIZE_SMALL, MAPSIZE_MEDIUM
> 18. OBJECTS_GENERATION: 31 objects (MRLEGGO, STABLE, MAP_REVEALER, STRANGETORCH, ROMAN_RUINS, SKELETON and 6 more)
> 19. OBJECTS_GENERATION: 31 objects (PEKNASOCHA, BARRACKS, CYPRESS_TREE, OLIVE_TREE, GUARD_TOWER, MRLEGGO and 6 more)
> 20. OBJECTS_GENERATION: 23 objects (MAP_REVEALER, STRANGETORCH, ROMAN_RUINS, SKELETON, PEKNASOCHA, ARCHERY_RANGE and 5 more)
> 21. OBJECTS_GENERATION: 29 objects (STABLE, MAP_REVEALER, STRANGETORCH, ROMAN_RUINS, SKELETON, PEKNASOCHA and 6 more); asks for ACTIVATE_MIL_SMALL
> 22. OBJECTS_GENERATION: 19 objects
> 23. OBJECTS_GENERATION: 28 objects
> 24. OBJECTS_GENERATION: 8 names
> 25. OBJECTS_GENERATION: 38 objects
> 26. OBJECTS_GENERATION: 42 objects
>
> The script has 101,942 characters so far and stands in <OBJECTS_GENERATION>. Still open: `if ACTIVATE_TRADE_MEDIUM`.
>
> Names that exist: PEKNASOCHA = 1279, GOODSIES = 1321, BROKENCARTIE = 858, STRANGETORCH = 1377, STRANGETRADE = 1647, ACTIVATE_TRADE_MEDIUM, ACTIVATE_TRADE_SMALL, BLANKOBJECT = 647, SOMEBARRELS = 1330, NICEPAV_C = 626, NICEPAV_B = 625, NICEPAV_A = 624, NOVASOCHA = 1279, ALARIC_THE_GOTH = 223, BR_HIGHERELEVATION, FOR_SPACINGROAD4, BR_BIGGERMAP, BR_MEDIUMMAP, BR_SMALLMAP, BR_TINYMAP, TEREN_D = 25, TEREN_C = 6, TEREN_B = 25, TEREN_A = 6, and 16 more.
>
> Actor areas that are taken: 120 (STRANGETRADE), 122 (MAP_REVEALER), 121 (STRANGETORCH), 123 (MAP_REVEALER), 130 (STRANGETRADE), 132 (MAP_REVEALER), 131 (STRANGETORCH), 133 (MAP_REVEALER), 140 (STRANGETRADE), 142 (MAP_REVEALER), 141 (STRANGETORCH), 143 (MAP_REVEALER), 150 (STRANGETRADE), 152 (MAP_REVEALER), 151 (STRANGETORCH), 153 (MAP_REVEALER), 160 (STRANGETRADE), 162 (MAP_REVEALER), 161 (STRANGETORCH), 163 (MAP_REVEALER).
>
> The last lines:
> ```rms
>   avoid_actor_area 121
>   avoid_actor_area 131
>   avoid_actor_area 141
>   avoid_actor_area 151
> }
>
> create_object MAP_REVEALER
> {
>   number_of_objects 1
>   set_gaia_object_only
>   set_loose grouping
>   actor_area_to_place_in 160
>   actor_area 162
>   actor_area_radius 4
> }
>
> create_object STRANGETORCH
> {
>   number_of_objects 1
>   set_gaia_object_only
>   set_loose grouping
>   actor_area_to_place_in 160
>   actor_area 161
>   actor_area_radius 14
> }
>
> create_object MAP_REVEALER
> {
>   number_of_objects 1
>   set_gaia_object_only
>   set_loose grouping
>   actor_area_to_place_in 160
>   actor_area 163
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
>   actor_area_to_place_in 162
>   avoid_actor_area 160
>   temp_min_distance_group_placement 6
>   min_distance_group_placement 1
>   terrain_to_place_on DIRT
> }
> ```
>
> Write chapter 17 of 26, and only that: OBJECTS_GENERATION: 5 names (ACTIVATE_MIL_SMALL, ACTIVATE_MIL_MEDIUM); 28 objects (SKELETON, GOODSIES, BROKENCARTIE, CYPRESS_TREE, OLIVE_TREE, GUARD_TOWER and 7 more); asks for MAPSIZE_TINY, MAPSIZE_SMALL, MAPSIZE_MEDIUM
> Close every block that you open.

**Vitruvius:** > *[Map of 6,456 characters, whole in the lesson itself.]*

---

### 115

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Elysium Nomad: water, med water and deep water, with goose, horse and transport ship.
>
> The table of contents:
> 1. before the first section: 145 names (MAP_BASE_TERRAIN, PLAYER_LAND_TERRAIN, NEUTRAL_LAND_TERRAIN, HILL_TERRAIN and 73 more); asks for DESERT_MAP, SAVANNAH_MAP, TROPICAL_MAP
> 2. before the first section: 154 names (MAP_BASE_TERRAIN, PLAYER_LAND_TERRAIN, NEUTRAL_LAND_TERRAIN, HILL_TERRAIN and 64 more); asks for MEDITERRANEAN_MAP, FROZEN_MAP
> 3. before the first section: 155 names (PLAYER_LAND_LAYER_3, PLAYER_LAND_LAYER_4, PLAYER_LAND_LAYER_5, NEUTRAL_LAYER_1 and 64 more); asks for JUNGLE_MAP, AUTUMN_MAP
> 4. before the first section: 175 names (PLAYER_BOAR, PLAYER_SHEEP, PLAYER_DEER, NEUTRAL_BOAR and 72 more); asks for ASIAN_MAP
> 5. PLAYER_SETUP and LAND_GENERATION and ELEVATION_GENERATION: 17 names (TOO_MANY_PLAYERS); 1 change to the game with `effect_amount`; the lands of the players; 9 other lands; hills; asks for NOMAD_VERSION, 8_PLAYER_GAME, TINY_MAP, SMALL_MAP and 9 more
> 6. TERRAIN_GENERATION: 41 patches of ground (SWAMP_TERRAIN, SWAMP_LAYER_1, HILL_TERRAIN, HILL_MED_LAYER, HILL_TOP_LAYER, PLAYER_LAND_FOREST and 21 more); asks for DESERT_MAP, SAVANNAH_MAP, TROPICAL_MAP, FROZEN_MAP and 2 more
> 7. CONNECTION_GENERATION and OBJECTS_GENERATION: roads
> 8. OBJECTS_GENERATION: 20 objects
> 9. OBJECTS_GENERATION: 26 objects
> 10. OBJECTS_GENERATION: 18 objects
>
> The script has 6,486 characters so far and stands in no section yet. Still open: `elseif TROPICAL_MAP`.
>
> Names that exist: BIRD_TYPE_E = 1305, BIRD_TYPE_D = 1056, BIRD_TYPE_C = 1028, BIRD_TYPE_B = 1056, BIRD_TYPE_A = 96, GREAT_FISH_TYPE = 61, STANDARD_FISH_TYPE = 458, COMMON_CROCODILE = 1031, SWAMP_PREDATOR = 1031, SWAMP_FORAGE = 59, SWAMP_FISH = 1141, OTHER_NEUTRAL_PREDATOR = 1029, OTHER_NEUTRAL_DEER = 1026, OTHER_NEUTRAL_SHEEP = 1596, OTHER_NEUTRAL_BOAR = 1139, OTHER_NEUTRAL_FORAGE = 59, LOWLAND_PREDATOR = 1029, LOWLAND_DEER = 1019, LOWLAND_SHEEP = 1142, LOWLAND_BOAR = 1301, LOWLAND_FORAGE = 1059, HILL_DEER = 1239, HILL_PREDATOR = 126, HILL_SHEEP = 1060, NEUTRAL_PREDATOR = 1029, NEUTRAL_DEER = 1796, NEUTRAL_SHEEP = 1060, NEUTRAL_BOAR = 1139, PLAYER_DEER = 1026, PLAYER_SHEEP = 1060, PLAYER_BOAR = 1301, COMMON_FORAGE = 1059, LOWLAND_STRAGGELR_C = 1348, LOWLAND_STRAGGELR_B = 1347, LOWLAND_STRAGGELR_A = 1349, HILL_TOP_TREE = 623, HILL_TREE = 1323, COMMON_STRAGGELR_C = 1063, COMMON_STRAGGELR_B = 1052, COMMON_STRAGGELR_A = 1051, SWAMP_LAYER_5 = 45, SWAMP_LAYER_4 = 45, SWAMP_LAYER_3 = 111, SWAMP_LAYER_2 = 76, SWAMP_LAYER_1 = 111, NEUTRAL_LAYER_2 = 100, NEUTRAL_LAYER_1 = 41, PLAYER_LAND_LAYER_5 = 14, PLAYER_LAND_LAYER_4 = 3, PLAYER_LAND_LAYER_3 = 9, PLAYER_LAND_LAYER_2 = 100, PLAYER_LAND_LAYER_1 = 41, HILL_TOP_LAYER = 81, HILL_MED_LAYER = 70, MAP_BASE_LAYER_2 = 100, MAP_BASE_LAYER_1 = 41, SWAMP_FILLER_TREE = 351, SWAMP_FOREST_UPGRADE = 1053, MAP_BASE_FOREST = 50, NEUTRAL_LAND_FOREST = 49, PLAYER_LAND_FOREST = 89, LOW_MAP_BASE_TERRAIN = 41, SANDBANK_TERRAIN = 107, SHALLOWS_TYPE = 4, HILL_TERRAIN = 102, NEUTRAL_LAND_TERRAIN = 6, PLAYER_LAND_TERRAIN = 11, MAP_BASE_TERRAIN = 3, FROZEN_MAP, and 8 more.
>
> The last lines:
> ```rms
> #const LOWLAND_FORAGE 1059	/* fruit bush */
> #const LOWLAND_BOAR 1301	/* elephant */
> #const LOWLAND_SHEEP 1142 /* water buffalo */
> #const LOWLAND_DEER 1019	/* zebra */
> #const LOWLAND_PREDATOR 1029 /* lion */
> #const OTHER_NEUTRAL_FORAGE 59	/* berries */
> #const OTHER_NEUTRAL_BOAR 1139	/* rhino */
> #const OTHER_NEUTRAL_SHEEP 1596 /* cow black */
> #const OTHER_NEUTRAL_DEER 1026	/* ostrich */
> #const OTHER_NEUTRAL_PREDATOR 1029 /* lion */
> #const SWAMP_FISH 1141 /* boxturtles */
> #const SWAMP_FORAGE 59 /* berries */
> #const SWAMP_PREDATOR 1031	/* crocodile */
> #const COMMON_CROCODILE 1031	/* crocodile */
> #const STANDARD_FISH_TYPE 458	/* snapper */
> #const GREAT_FISH_TYPE 61	/* dolphin */
> #const BIRD_TYPE_A 96	/* hawk */
> #const BIRD_TYPE_B 1056	/* falcon */
> #const BIRD_TYPE_C 1028	/* stork */
> #const BIRD_TYPE_D 1056	/* falcon */
> #const BIRD_TYPE_E 1305	/* vulture */
>
>
> elseif TROPICAL_MAP
> ```
>
> Write chapter 2 of 10, and only that: before the first section: 154 names (MAP_BASE_TERRAIN, PLAYER_LAND_TERRAIN, NEUTRAL_LAND_TERRAIN, HILL_TERRAIN and 64 more); asks for MEDITERRANEAN_MAP, FROZEN_MAP
> Close every block that you open.

**Vitruvius:** > *[Map of 6,475 characters, whole in the lesson itself.]*

---

### 116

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
> 16. LAND_GENERATION: 69 other lands (part 7)
> 17. LAND_GENERATION: 69 other lands (part 8)
> 18. LAND_GENERATION: 69 other lands (part 9)
> 19. LAND_GENERATION: 70 other lands (part 8)
> 20. LAND_GENERATION: 70 other lands (part 9)
> 21. LAND_GENERATION: 70 other lands (part 10)
> 22. LAND_GENERATION: 69 other lands (part 10)
> 23. LAND_GENERATION: 69 other lands (part 11)
> 24. ELEVATION_GENERATION: 49 other lands; hills
> 25. TERRAIN_GENERATION: 62 patches of ground
> 26. TERRAIN_GENERATION: 56 patches of ground
> 27. CONNECTION_GENERATION and OBJECTS_GENERATION: 1 name
> 28. OBJECTS_GENERATION: 37 objects
> 29. OBJECTS_GENERATION: 5 names
>
> The script has 119,519 characters so far and stands in <LAND_GENERATION>. Still open: `if TRUE`.
>
> Names that exist: EW_DEFAULT, EW_POST, EW_IMPERIAL, EW_CASTLE, EW_FEUDAL, EW_DARK, EW_REVEALER = 851, LUMBERJACK_MALE = 123, LUMBERJACK_FEMALE = 218, LAZY_VILLAGER = 1285, BLANKOBJECT = 647, PH_PLAYER_OFF = 647, PH_NEUTRAL_OFF = 346, ONGRID_PLACEHOLDER = 278, S_STRAGGLER = 1250, HERDABLE_B = 1060, HERDABLE_A = 1245, ROCK2 = 1323, FALCON = 1056, SHEEP_DEAD = 595, BUSH_FOREST = 89, WET_ROCK = 82, WET_GRAVEL = 81, UNDERBURSH = 71, and 5 more.
>
> The last lines:
> ```rms
>   land_position 83 2
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 83 3
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 83 4
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 83 5
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 83 6
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 84 0
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 84 1
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 84 2
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 84 3
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 84 4
>   base_size 1
>   number_of_tiles 0
> }
> ```
>
> Write chapter 20 of 29, and only that: LAND_GENERATION: 70 other lands (part 9)
> Close every block that you open.

**Vitruvius:** > *[Map of 6,509 characters, whole in the lesson itself.]*

---

### 117

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: The Passage, in the European manner, with watch tower, wall and monastery. It should also work as Empire Wars.
>
> Write no script yet. Give the table of contents: 38 numbered lines, in the order of the file. Each names its section, a colon, and what the chapter holds. The names of the map come first, then the sections in the order of the game: PLAYER_SETUP, LAND_GENERATION, ELEVATION_GENERATION, CLIFF_GENERATION, TERRAIN_GENERATION, CONNECTION_GENERATION, OBJECTS_GENERATION. Every player must get a Town Center, villagers and a king for Regicide.

**Vitruvius:** 1. before the first section: 5 names (THEME_EUROPEAN, COLLAPSE, ENABLE_DOCK, DECREASE_HERDABLE and 1 more)
2. before the first section: 61 names (S_STRAGGLER, O_STRAGGLER, BEACH_TERRAIN, SPAWN_TERRAIN and 57 more); asks for OVERWRITES, MAP_CONSTANTS
3. before the first section: 142 names (WATER_A, WATER_B, WATER_C, TERRAIN_SHALLOWS and 23 more); asks for THEME_CONSTANTS, THEME_CUSTOM, THEME_EUROPEAN, TWO_A and 13 more
4. before the first section: 144 names (PREDATOR_A, PREDATOR_B, NERITIC_A, AQUATIC_A and 24 more); asks for SIX_A, SIX_B, SIX_C, SIX_D and 10 more
5. before the first section: 230 names (UNGULATE_A, UNGULATE_B, LUREABLE_A, LUREABLE_B and 24 more); asks for THREE_A, THREE_B, THREE_C, TWO_A and 12 more
6. before the first section: 165 names (ORIGIN_PLACEHOLDER, PLACEHOLDER_TERRAIN, PLACEHOLDER_FOREST, REPLACE_A and 160 more); asks for CUSTOM_CONSTANTS, SECURE_FOREST, TERRAIN_CONSTANTS, WILD_ANIMALS
7. before the first section: 250 names (TREE_OAK, TREE_PALM, TREE_JUNGLE, TREE_BAMBOO and 246 more); asks for RESOURCE_OBJECTS, UNIT_CONSTANTS
8. before the first section: 302 names (BARRACKS, ARCHERY_RANGE, STABLE, SIEGE_WORKSHOP and 298 more); asks for BUILDING_CONSTANTS, DEFENSIVE_STRUCTURES, HOUSE_OBJECTS, DECAYING_OBJECT and 3 more
9. PLAYER_SETUP: 12 names (PRELIMINARIES, ESCALATION_MODE, EMPIRE_WARS_MODE, FEUDAL_AGE_START and 4 more); 67 changes to the game with `effect_amount`; asks for PRELIMINARIES, LEGACY_CODE, EMPIRE_WARS, EW_TESTING and 8 more
10. PLAYER_SETUP: 17 names (PH_GENERIC_ON, PH_GENERIC_OFF, PH_LAND_ON, PH_LAND_OFF and 13 more); 125 changes to the game with `effect_amount`
11. LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION: the lands of the players; 1 other land; hills; cliffs; asks for 2_PLAYER_GAME, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 11 more
12. TERRAIN_GENERATION: 13 patches of ground (WATER_B, WATER_A, MIDDLE_TERRAIN_VARIATION, SPAWN_TERRAIN, PLACEHOLDER_TERRAIN, SHORE_TERRRAIN); asks for THEME_AMERICAN, THEME_COLD, THEME_AFRICAN, THEME_EASTERN and 4 more
13. TERRAIN_GENERATION: 48 names (DYNAMIC_SIZE, ENABLE_AVOIDANCE, AVOID_SPAWN_SPECIFIC, ONE_GENERATION and 9 more); 19 patches of ground (REPLACE_A, REPLACE_B, REPLACE_C, REPLACE_D, REPLACE_E, REPLACE_F and 3 more); asks for TOURNAMENT_VERSION, SECURE_FOREST, 1_PLAYER_GAME, 2_PLAYER_GAME and 25 more
14. TERRAIN_GENERATION: 53 patches of ground (ORIGIN_PLACEHOLDER, PLACEHOLDER_TERRAIN); asks for INVALID_FOREST
15. TERRAIN_GENERATION: 9 patches of ground (SPAWN_FOREST, EXTRA_CLUMP_TERRAIN); asks for VALID_FOREST, TEAMS_CONNECTED, DYNAMIC_SIZE, MEDIUM_MAP and 7 more
16. TERRAIN_GENERATION: 8 patches of ground (EXTRA_CLUMP_TERRAIN, SPAWN_FOREST); asks for ENABLE_EXTRA_CLUMP, AVOID_SPAWN, AVOID_SPAWN_SPECIFIC, ENABLE_AVOIDANCE and 9 more
17. TERRAIN_GENERATION: 51 patches of ground (SPAWN_TERRAIN); asks for DEBUG_MODE, ORIGIN_CONSTANT
18. TERRAIN_GENERATION: 71 patches of ground (SPAWN_TERRAIN, SPAWN_FOREST)
19. TERRAIN_GENERATION: 77 patches of ground (WATER_B, BEACH_TERRAIN, WATER_A, WATER_C, PLACEHOLDER_TERRAIN, TERRAIN_SHALLOWS and 3 more); asks for COLLAPSE
20. OBJECTS_GENERATION: remarks and small settings
21. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
22. OBJECTS_GENERATION: 28 objects (PH_GENERIC_OFF); asks for PRELIMINARIES, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 6 more
23. OBJECTS_GENERATION: 41 objects (PH_GENERIC_OFF, PH_COMPOSITE_OFF)
24. OBJECTS_GENERATION: 2 names (TOWN_HERDABLE); 15 objects (PH_GENERIC_ON, WATCH_TOWER, PH_GENERIC_OFF, ESCALATION_REVEALER, PH_COMPOSITE_OFF, PH_COMPOSITE_ON and 1 more); asks for EMPIRE_WARS_MODE, CENTRALISE_OBJECT, NOMAD_START, ESCALATION_MODE and 15 more
25. OBJECTS_GENERATION: 7 objects (PH_COMPOSITE_ON, PH_COMPOSITE_OFF, MONASTERY); asks for REGICIDE, CENTRALISE_OBJECT, REGICIDE_BUILDING, NOMAD_START and 2 more
26. OBJECTS_GENERATION: 14 objects (S_STRAGGLER, PH_GENERIC_OFF, SHRUB, GOLD); asks for NOMAD_START, DEATH_MATCH, INFINITE_RESOURCES, EMPIRE_WARS_MODE and 1 more
27. OBJECTS_GENERATION: 12 objects (PH_GENERIC_OFF, STONE, GOLD); asks for DEBUG_MODE, EMPIRE_WARS_MODE
28. OBJECTS_GENERATION: 11 objects (PH_GENERIC_OFF, STONE, GOLD); asks for DEBUG_MODE, EMPIRE_WARS_MODE
29. OBJECTS_GENERATION: 1 name (LIMIT_GENERATION); 13 objects (PH_GENERIC_OFF, PH_GENERIC_ON, HERDABLE_A); asks for DEATH_MATCH, INFINITE_RESOURCES, TOWN_HERDABLE, DEBUG_MODE and 13 more
30. OBJECTS_GENERATION: 5 names (SYMBIOSIS_A, SYMBIOSIS_B, SYMBIOSIS_C, SYMBIOSIS_D and 1 more); 16 objects (LUREABLE_A, REVEALER_TEMPORARY, PH_GENERIC_OFF, UNGULATE_B, UNGULATE_A, CROCODILE and 3 more); asks for EMPIRE_WARS_MODE, SAFE_LUREABLE, COMBINE_UNGULATE, SYMBIOSIS_A and 7 more
31. OBJECTS_GENERATION: 13 names (EXTRA_STUFF, LM_A, LF_A, LM_B and 9 more); 23 objects (PH_HYBRID_ON, TREE_REEDS, LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF, FARM); asks for EXTRA_STUFF, EMPIRE_WARS_MODE, CENTRALISE_OBJECT, LM_A and 11 more
32. OBJECTS_GENERATION: 13 objects (PH_GENERIC_OFF, MILL, VILLAGER, PH_GENERIC_ON, MINING_CAMP); asks for ENABLE_FORAGERS, ENABLE_HUNTERS, ENABLE_FISHERMEN, ENABLE_DOCK
33. OBJECTS_GENERATION: 6 objects (LUMBER_CAMP, VILLAGER, PH_GENERIC_OFF)
34. OBJECTS_GENERATION: 4 names (LM_A, LF_A, LM_B, LF_B); 9 objects (LUMBER_CAMP, VILLAGER, PH_GENERIC_OFF, HOUSE, BARRACKS, BLACKSMITH and 2 more); asks for ESCALATION_MODE, CENTRALISE_OBJECT, LM_A, LF_A
35. OBJECTS_GENERATION: 8 names (LM_C, LF_C, LM_D, LF_D and 4 more); 19 objects (LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF, LUMBER_CAMP, VILLAGER, HOUSE); asks for CENTRALISE_OBJECT, LM_B, LF_B, LM_C and 8 more
36. OBJECTS_GENERATION: 1 name (AESTHETICS); 17 objects (BIRD_A, BIRD_B, PH_GENERIC_ON, PH_LAND_ON, TREE_DEAD, PH_HYBRID_ON); asks for AESTHETICS
37. OBJECTS_GENERATION: 2 objects (RELIC); asks for BALANCED_RELICS, LUDIKRIS_MAP, 1_PLAYER_GAME, 2_PLAYER_GAME and 12 more
38. OBJECTS_GENERATION: 1 object (RELIC); asks for 1_PLAYER_GAME, 2_PLAYER_GAME, TINY_MAP, 3_PLAYER_GAME and 10 more

---

### 118

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Loch Ness: water shallow, snow and shallows. It should also work as Empire Wars.
>
> The table of contents:
> 1. PLAYER_SETUP: 31 names (MAPSCALE_MODIFIER, STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, BEACH_TERRAIN and 26 more); asks for OVERWRITES, MAP_CONSTANTS, CONFINED_SETUP
> 2. LAND_GENERATION: 29 names (LOCH_TILES, LOCH_BASE, LOCH_CLUMPING, LOCH_ORIENTATION_A and 1 more); 47 other lands; asks for MAPSIZE_BELOW_SMALL, MAPSIZE_BELOW_MEDIUM, MAPSIZE_BELOW_NORMAL, MAPSIZE_BELOW_LARGE and 6 more
> 3. LAND_GENERATION: 46 names (SPAWN_TILES, UNEVEN_TEAMS, EVEN_TEAMS, SWITCH_A and 11 more); 4 other lands; asks for 2_PLAYER_GAME, 2_TEAM_GAME, 4_PLAYER_GAME, 6_PLAYER_GAME and 20 more
> 4. ELEVATION_GENERATION and CLIFF_GENERATION: 5 other lands; hills; asks for GENERATE_LAND_D, 4_PLAYER_GAME, LOCH_ORIENTATION_B, LOCH_ORIENTATION_A and 13 more
> 5. TERRAIN_GENERATION: 44 patches of ground (BASE_TERRAIN, LOCH_TERRAIN, PLACEHOLDER_TERRAIN_E, SHALLOWS, WATER_SHALLOW, PLACEHOLDER_TERRAIN_A and 1 more)
> 6. OBJECTS_GENERATION: 28 patches of ground
> 7. OBJECTS_GENERATION: 19 names
> 8. OBJECTS_GENERATION: 5 names
>
> Write chapter 1 of 8, and only that: PLAYER_SETUP: 31 names (MAPSCALE_MODIFIER, STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, BEACH_TERRAIN and 26 more); asks for OVERWRITES, MAP_CONSTANTS, CONFINED_SETUP
> Close every block that you open.

**Vitruvius:** ```rms
/*

	Loch Ness by Chrazini

	Created: 23/08/2025
	Updated: N/A
	
	Version: 1.0

*/

#const MAPSCALE_MODIFIER 1
#include_drs includes/scaling.inc

/* ----------------------------------- Debug Settings */

/* #define DEBUG_MODE */
/* #define TERRAIN_DEBUGGING */
/* #define EMPIRE_WARS_TESTING */
#define COLLAPSE

/* ----------------------------------- Generation Settings */

#define PALAEARCTIC_EUROPE_TEMPERATE
/* #define CENTRALISE_SPAWN */
/* #define RESTRICTED_SPAWN */

/* ----------------------------------- Nomad Settings */

/* #define NOMAD_MAP */
/* #define NOMAD_SCATTERED */
/* #define NOMAD_UNIT */
#define NOMAD_TREATY
/* #define NOMAD_HERDABLE */

/* ----------------------------------- Themes & Overwrites */

#define OVERWRITES
if OVERWRITES
endif

#define MAP_CONSTANTS
if MAP_CONSTANTS
	#const STRAGGLER_SPAWN 350 /* Pine Tree */
	#const STRAGGLER_NEUTRAL 350 /* Pine Tree */

	#const BEACH_TERRAIN 108
	#const SEABED_TERRAIN 108
	
	#const SPAWN_FOREST 48
	#const SPAWN_TERRAIN 6

	#const BASE_FOREST 19
	#const BASE_FOREST_VARIATION 20

	#const BASE_TERRAIN 0
	#const BASE_BLEND_A 100
	#const BASE_BLEND_B 122
	#const BASE_BLEND_C 5
	#const BASE_BLEND_D 121
	#const BASE_BLEND_E 120

	#const MIDDLE_TERRAIN 32

	#const LOCH_FOREST 20
	#const LOCH_TERRAIN 5
	#const LOCH_BLEND_A 100
	#const LOCH_BLEND_B 122
	#const LOCH_BLEND_C 76
	#const LOCH_BLEND_D 0

	#const RELIC_TERRAIN 115
endif

#include_drs includes/themes.inc
#include_drs includes/constants.inc
#include_drs includes/decay.inc

<PLAYER_SETUP>
	#include_drs includes/preliminaries.inc
	#include_drs includes/gaia_civilisation.inc

	#define WATER_POND
	#include_drs includes/water_preset.inc
	water_definition WATER_PRESET

	direct_placement
	ai_info_map_type ARABIA 0 0

	if CONFINED_SETUP
		#const CONFINED_INCREASE 1.2
	else
		#const CONFINED_INCREASE 1
	endif
```

---

### 119

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Lowland: snow light, with wall and monastery. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 3 names (THEME_ALPINE, COLLAPSE, NOMAD_UNIT)
> 2. before the first section: 24 names (LUMBERJACK_TERRAIN, BEACH_TERRAIN, BASE_TERRAIN, SPAWN_TERRAIN and 20 more); asks for OVERWRITES, MAP_CONSTANTS
> 3. before the first section: 145 names (WATER_A, WATER_B, WATER_C, TERRAIN_SHALLOWS and 48 more); asks for THEME_CONSTANTS, THEME_CUSTOM, THEME_EUROPEAN, TWO_A and 13 more
> 4. before the first section: 152 names (TERRAIN_RESTRICT, TERRAIN_ROAD, S_STRAGGLER, O_STRAGGLER and 24 more); asks for SIX_A, SIX_B, SIX_C, SIX_D and 9 more
> 5. before the first section: 139 names (NOMAD_SCOUT, WILDLIFE, WATER_A, WATER_B and 24 more); asks for THREE_A, THREE_B, THREE_C, THEME_AFRICAN and 11 more
> 6. before the first section: 103 names (NERITIC_A, AQUATIC_A, AQUATIC_B, BIRD_A and 23 more); asks for TWO_A, TWO_B, THREE_A, THREE_B and 9 more
> 7. before the first section: 164 names
> 8. before the first section: 250 names
> 9. before the first section: 301 names
> 10. PLAYER_SETUP: 8 names
> 11. PLAYER_SETUP: 16 names
> 12. LAND_GENERATION and ELEVATION_GENERATION and TERRAIN_GENERATION and CONNECTION_GENERATION: the lands of the players
> 13. OBJECTS_GENERATION: remarks and small settings
> 14. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
> 15. OBJECTS_GENERATION: 24 objects
> 16. OBJECTS_GENERATION: 47 objects
> 17. OBJECTS_GENERATION: 19 objects
> 18. OBJECTS_GENERATION: 13 objects
> 19. OBJECTS_GENERATION: 18 objects
> 20. OBJECTS_GENERATION: 4 names
> 21. OBJECTS_GENERATION: 7 objects
> 22. OBJECTS_GENERATION: 1 name
> 23. OBJECTS_GENERATION: 12 names
> 24. OBJECTS_GENERATION: 12 objects
> 25. OBJECTS_GENERATION: 9 objects
> 26. OBJECTS_GENERATION: 1 name
> 27. OBJECTS_GENERATION: 3 objects
>
> The script has 608 characters so far and stands in no section yet. No `if` is open.
>
> Names that exist: NOMAD_UNIT, COLLAPSE, THEME_ALPINE.
>
> The last lines:
> ```rms
> /*
>
> 	Lowland by Chrazini
> 	Created: 19-01-2020
> 	Updated: 08-03-2022
>
> 	Version: 2.6
> 	BSV: 9.1.1
> 	Compatibility: Definitive Edition
>
> */
>
> /* ------------------------------------------ */
> /* ------------ General Settings ------------ */
> /* ------------------------------------------ */
>
> 	#define THEME_ALPINE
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
> Write chapter 2 of 27, and only that: before the first section: 24 names (LUMBERJACK_TERRAIN, BEACH_TERRAIN, BASE_TERRAIN, SPAWN_TERRAIN and 20 more); asks for OVERWRITES, MAP_CONSTANTS
> Close every block that you open.

**Vitruvius:** ```rms
/* ----------------------------------------------------- */
/* ------------ Spawn & Generation Settings ------------ */
/* ----------------------------------------------------- */

	/* #define CENTRALISE_SPAWN */
	/* #define RESTRICTED_SPAWN */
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
	#const LUMBERJACK_TERRAIN 0
	#const BEACH_TERRAIN 2

	#const BASE_TERRAIN 0
	#const SPAWN_TERRAIN 0

	#const FOREST_BASE 19
	#const FOREST_MIDDLE 10

	#const BASE_TOP 9
	#const BASE_BLEND_A 100
	#const BASE_BLEND_B 9
	#const BASE_BLEND_C 5

	#const MIDDLE_SLOPE 76
	#const SLOPE_BLEND 0

	#const MIDDLE_TERRAIN 100
	#const MIDDLE_BLEND_A 0
	#const MIDDLE_BLEND_B 9
	#const MIDDLE_BLEND_C 12
endif

#define THEME_CONSTANTS
```

---

### 120

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Bogland. It should also work as Empire Wars.
>
> The table of contents:
> 1. PLAYER_SETUP: 147 names (MAPSCALE_MODIFIER, STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, BEACH_TERRAIN and 34 more); 15 changes to the game with `effect_amount`; asks for OVERWRITES, MAP_CONSTANTS, AFROTROPICAL_TROPICAL, NEARCTIC_TEMPERATE and 4 more
> 2. LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION: 36 names (GENERATE_LAND_1, GENERATE_LAND_2, GENERATE_LAND_3, GENERATE_LAND_4 and 4 more); 9 other lands; hills; asks for MAPSIZE_MINI, MAPSIZE_TINY, MAPSIZE_SMALL, MAPSIZE_MEDIUM and 26 more
> 3. TERRAIN_GENERATION: 42 patches of ground (OUTSIDE_FOREST, SPAWN_TERRAIN, OUTSIDE_TERRAIN_BLEND, SPAWN_FOREST_EDGE, SPAWN_FOREST, SPAWN_FOREST_VARIATION and 5 more); asks for SPARSE_FOREST
> 4. CONNECTION_GENERATION: roads
> 5. OBJECTS_GENERATION: 2 names (PRELIMINARIES, REGICIDE_SAFE); 16 objects (TREE_FOREST, TREE_FOREST_EDGE, TREE_FOREST_VARIATION); asks for TERRAIN_DEBUGGING, PRELIMINARIES, NOMAD_START, DEATH_MATCH and 1 more
> 6. OBJECTS_GENERATION: 4 objects
> 7. OBJECTS_GENERATION: 5 objects
> 8. OBJECTS_GENERATION: 4 names
>
> Write chapter 1 of 8, and only that: PLAYER_SETUP: 147 names (MAPSCALE_MODIFIER, STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, BEACH_TERRAIN and 34 more); 15 changes to the game with `effect_amount`; asks for OVERWRITES, MAP_CONSTANTS, AFROTROPICAL_TROPICAL, NEARCTIC_TEMPERATE and 4 more
> Close every block that you open.

**Vitruvius:** > *[Map of 6,842 characters, whole in the lesson itself.]*

---

### 121

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Canals: shallows and water shallow, with oysters. It should also work as Empire Wars.
>
> The table of contents:
> 1. PLAYER_SETUP: 28 names
> 2. LAND_GENERATION: 11 names
> 3. LAND_GENERATION: 22 other lands
> 4. LAND_GENERATION: 22 other lands
> 5. LAND_GENERATION: 22 other lands
> 6. LAND_GENERATION: 22 other lands
> 7. LAND_GENERATION: 22 other lands
> 8. LAND_GENERATION: 22 other lands (part 6)
> 9. LAND_GENERATION: 22 other lands (part 7)
> 10. LAND_GENERATION: 22 other lands (part 8)
> 11. LAND_GENERATION: 22 other lands (part 9)
> 12. LAND_GENERATION: 22 other lands (part 10)
> 13. CLIFF_GENERATION: the lands of the players; 18 other lands; asks for MAPSIZE_MINI, MAPSIZE_TINY, MAPSIZE_SMALL, MAPSIZE_MEDIUM and 10 more
> 14. TERRAIN_GENERATION: 42 patches of ground (PLACEHOLDER_TERRAIN_A, OUTSIDE_FOREST, SPAWN_TERRAIN); asks for MAPSIZE_ABOVE_MONSTROUS, MAPSIZE_ABOVE_INCREDIBLE, MAPSIZE_ABOVE_COLOSSAL, MAPSIZE_ABOVE_ENORMOUS and 2 more
> 15. TERRAIN_GENERATION: 41 patches of ground (PLACEHOLDER_TERRAIN_A, OUTSIDE_FOREST, SPAWN_TERRAIN); asks for MAPSIZE_ABOVE_HUGE, MAPSIZE_ABOVE_LARGE, MAPSIZE_ABOVE_NORMAL, MAPSIZE_ABOVE_MEDIUM and 3 more
> 16. TERRAIN_GENERATION: 65 patches of ground (SPAWN_TERRAIN, BASE_TERRAIN, BASE_FOREST, PLACEHOLDER_TERRAIN_A, EDGE_TERRAIN, BASE_BLEND_A and 7 more)
> 17. CONNECTION_GENERATION: remarks and small settings
> 18. OBJECTS_GENERATION: 35 names
>
> The script has 65,653 characters so far and stands in <LAND_GENERATION>. No `if` is open.
>
> Names that exist: FOREST_ZONE = 0, FOREST_IDENTIFICATION = 500, FOREST_ELEVATION = 0, FOREST_AVOIDANCE = 0, FOREST_CLUMPING = 15, FOREST_BASE = 2, OUTSIDE_FOREST = 19, CONFINED_INCREASE = 1, WATER_POND, MIDDLE_TERRAIN = 100, OUTSIDE_FOREST_VARIATION = 21, EDGE_TERRAIN = 5, BASE_BLEND_D = 76, BASE_BLEND_C = 122, BASE_BLEND_B = 5, BASE_BLEND_A = 3, BASE_TERRAIN = 0, BASE_FOREST_VARIATION = 20, BASE_FOREST = 20, SPAWN_BLEND_B = 122, SPAWN_BLEND_A = 100, SPAWN_TERRAIN = 76, SPAWN_FOREST = 48, SEABED_TERRAIN = 2, and 9 more.
>
> The last lines:
> ```rms
> 	create_land { terrain_type OUTSIDE_FOREST number_of_tiles rnd(16,32) base_size FOREST_BASE set_circular_base clumping_factor FOREST_CLUMPING base_elevation FOREST_ELEVATION zone FOREST_ZONE other_zone_avoidance_distance FOREST_AVOIDANCE land_id FOREST_IDENTIFICATION land_position 74 8 }
> 	create_land { terrain_type OUTSIDE_FOREST number_of_tiles rnd(16,32) base_size FOREST_BASE set_circular_base clumping_factor FOREST_CLUMPING base_elevation FOREST_ELEVATION zone FOREST_ZONE other_zone_avoidance_distance FOREST_AVOIDANCE land_id FOREST_IDENTIFICATION land_position 75 9 }
> 	create_land { terrain_type OUTSIDE_FOREST number_of_tiles rnd(16,32) base_size FOREST_BASE set_circular_base clumping_factor FOREST_CLUMPING base_elevation FOREST_ELEVATION zone FOREST_ZONE other_zone_avoidance_distance FOREST_AVOIDANCE land_id FOREST_IDENTIFICATION land_position 76 9 }
> ```
>
> Write chapter 12 of 18, and only that: LAND_GENERATION: 22 other lands (part 10)
> Close every block that you open.

**Vitruvius:** > *[Map of 6,379 characters, whole in the lesson itself.]*

---

### 122

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Canals: shallows and water shallow, with oysters. It should also work as Empire Wars.
>
> The table of contents:
> 1. PLAYER_SETUP: 28 names
> 2. LAND_GENERATION: 11 names (FOREST_BASE, FOREST_CLUMPING, FOREST_AVOIDANCE, FOREST_ELEVATION and 2 more); 23 other lands; asks for MAPSIZE_ABOVE_LARGE, MAPSIZE_ABOVE_NORMAL, MAPSIZE_ABOVE_MEDIUM, MAPSIZE_ABOVE_SMALL and 3 more
> 3. LAND_GENERATION: 22 other lands
> 4. LAND_GENERATION: 22 other lands (part 2)
> 5. LAND_GENERATION: 22 other lands (part 3)
> 6. LAND_GENERATION: 22 other lands (part 4)
> 7. LAND_GENERATION: 22 other lands (part 5)
> 8. LAND_GENERATION: 22 other lands (part 6)
> 9. LAND_GENERATION: 22 other lands (part 7)
> 10. LAND_GENERATION: 22 other lands (part 8)
> 11. LAND_GENERATION: 22 other lands
> 12. LAND_GENERATION: 22 other lands
> 13. CLIFF_GENERATION: the lands of the players
> 14. TERRAIN_GENERATION: 42 patches of ground
> 15. TERRAIN_GENERATION: 41 patches of ground
> 16. TERRAIN_GENERATION: 65 patches of ground
> 17. CONNECTION_GENERATION: remarks and small settings
> 18. OBJECTS_GENERATION: 35 names
>
> The script has 27,467 characters so far and stands in <LAND_GENERATION>. No `if` is open.
>
> Names that exist: FOREST_ZONE = 0, FOREST_IDENTIFICATION = 500, FOREST_ELEVATION = 0, FOREST_AVOIDANCE = 0, FOREST_CLUMPING = 15, FOREST_BASE = 2, OUTSIDE_FOREST = 19, CONFINED_INCREASE = 1, WATER_POND, MIDDLE_TERRAIN = 100, OUTSIDE_FOREST_VARIATION = 21, EDGE_TERRAIN = 5, BASE_BLEND_D = 76, BASE_BLEND_C = 122, BASE_BLEND_B = 5, BASE_BLEND_A = 3, BASE_TERRAIN = 0, BASE_FOREST_VARIATION = 20, BASE_FOREST = 20, SPAWN_BLEND_B = 122, SPAWN_BLEND_A = 100, SPAWN_TERRAIN = 76, SPAWN_FOREST = 48, SEABED_TERRAIN = 2, and 9 more.
>
> The last lines:
> ```rms
> 	create_land { terrain_type OUTSIDE_FOREST number_of_tiles rnd(16,32) base_size FOREST_BASE set_circular_base clumping_factor FOREST_CLUMPING base_elevation FOREST_ELEVATION zone FOREST_ZONE other_zone_avoidance_distance FOREST_AVOIDANCE land_id FOREST_IDENTIFICATION land_position 31 94 }
> 	create_land { terrain_type OUTSIDE_FOREST number_of_tiles rnd(16,32) base_size FOREST_BASE set_circular_base clumping_factor FOREST_CLUMPING base_elevation FOREST_ELEVATION zone FOREST_ZONE other_zone_avoidance_distance FOREST_AVOIDANCE land_id FOREST_IDENTIFICATION land_position 29 93 }
> 	create_land { terrain_type OUTSIDE_FOREST number_of_tiles rnd(16,32) base_size FOREST_BASE set_circular_base clumping_factor FOREST_CLUMPING base_elevation FOREST_ELEVATION zone FOREST_ZONE other_zone_avoidance_distance FOREST_AVOIDANCE land_id FOREST_IDENTIFICATION land_position 28 93 }
> ```
>
> Write chapter 6 of 18, and only that: LAND_GENERATION: 22 other lands (part 4)
> Close every block that you open.

**Vitruvius:** > *[Map of 6,378 characters, whole in the lesson itself.]*

---

### 123

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Karsts, in the European manner, with wall and monastery. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 5 names
> 2. before the first section: 55 names
> 3. before the first section: 142 names
> 4. before the first section: 144 names
> 5. before the first section: 230 names
> 6. before the first section: 165 names
> 7. before the first section: 250 names
> 8. before the first section: 302 names
> 9. PLAYER_SETUP: 12 names
> 10. PLAYER_SETUP: 17 names
> 11. LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION: the lands of the players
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
> 30. OBJECTS_GENERATION: 14 objects (PH_GENERIC_OFF, MILL, VILLAGER, PH_GENERIC_ON, MINING_CAMP); asks for ENABLE_FORAGERS, ENABLE_HUNTERS, ENABLE_FISHERMEN, ENABLE_DOCK
> 31. OBJECTS_GENERATION: 6 objects (LUMBER_CAMP, VILLAGER, PH_GENERIC_OFF)
> 32. OBJECTS_GENERATION: 4 names (LM_A, LF_A, LM_B, LF_B); 9 objects (LUMBER_CAMP, VILLAGER, PH_GENERIC_OFF, HOUSE, BARRACKS, BLACKSMITH and 2 more); asks for ESCALATION_MODE, CENTRALISE_OBJECT, LM_A, LF_A
> 33. OBJECTS_GENERATION: 9 names (LM_C, LF_C, LM_D, LF_D and 5 more); 25 objects (LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF, LUMBER_CAMP, VILLAGER, HOUSE and 4 more); asks for CENTRALISE_OBJECT, LM_B, LF_B, LM_C and 9 more
> 34. OBJECTS_GENERATION: 2 objects (RELIC); asks for BALANCED_RELICS, LUDIKRIS_MAP, 1_PLAYER_GAME, 2_PLAYER_GAME and 12 more
> 35. OBJECTS_GENERATION: 1 object (RELIC); asks for 1_PLAYER_GAME, 2_PLAYER_GAME, TINY_MAP, 3_PLAYER_GAME and 10 more
>
> The script has 207,204 characters so far and stands in <OBJECTS_GENERATION>. No `if` is open.
>
> Names that exist: BALANCED_RELICS, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF, LIMIT_GENERATION, TOWN_HERDABLE, INVALID_FOREST, VALID_FOREST, EIGHT_GENERATION, SEVEN_GENERATION, SIX_GENERATION, FIVE_GENERATION, FOUR_GENERATION, and 831 more.
>
> Actor areas that are taken: 1001 (MILL), 1100 (VILLAGER), 1030 (PH_GENERIC_ON), 1130 (PH_GENERIC_ON), 1010 (PH_GENERIC_OFF), 1011 (MINING_CAMP), 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1300 (HOUSE), 1310 (BARRACKS), 1320 (BLACKSMITH), 500 (PH_GENERIC_ON).
>
> The last lines:
> ```rms
> 					number_of_objects 16
> 					set_scaling_to_map_size
> 					temp_min_distance_group_placement 2
>
> 					actor_area 500
> 					actor_area_radius 0
>
> 					avoid_actor_area 500 /* Various Plants */
> 				}
>
> 				create_object PH_GENERIC_ON
> 				{
> 					second_object PLANT_FLOWERS
> 					number_of_objects 16
> 					set_scaling_to_map_size
> 					temp_min_distance_group_placement 2
>
> 					actor_area 500
> 					actor_area_radius 0
>
> 					avoid_actor_area 500 /* Various Plants */
> 				}
>
> 				create_object ROCK_A
> 				{
> 					second_object FLOWER_BED
> 					number_of_objects 16
> 					set_scaling_to_map_size
> 					temp_min_distance_group_placement 2
>
> 					avoid_forest_zone 1
>
> 					actor_area 500
> 					actor_area_radius 0
>
> 					avoid_actor_area 500 /* Various Plants */
> 					avoid_actor_area 5041 /* Resource Clusters */
> 					avoid_actor_area 6024 /* Player Distance */
> 				}
> 			endif
> 		endif
> ```
>
> Write chapter 34 of 35, and only that: OBJECTS_GENERATION: 2 objects (RELIC); asks for BALANCED_RELICS, LUDIKRIS_MAP, 1_PLAYER_GAME, 2_PLAYER_GAME and 12 more
> Close every block that you open.

**Vitruvius:** > *[Map of 4,657 characters, whole in the lesson itself.]*

> **They ask:** This chapter cannot be joined yet:
> - a block `{ }` or a lot `start_random` is left open at the end: the chapter was cut off or not closed
>
> Write the whole chapter again, mended.

**Vitruvius:** > *[Map of 4,658 characters, whole in the lesson itself.]*

---

### 124

> **They ask:** What goes wrong most when a long map is written in pieces?

**Vitruvius:** Four things, and each has its remedy:

- **An `if` that is never closed.** Everything after it is then part of it. Note what is open at the end of each chapter.
- **A name that nobody defined.** Put all `#const` and `#define` into the first chapters, and look there before you use one.
- **The same number for two actor areas.** Then mines avoid things that they should not. Keep a list of the numbers.
- **A section that comes back.** The order is fixed: players, land, hills, cliffs, terrain, roads, objects.

---

### 125

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Haboob, in the Eastern manner, with wall, monastery and cactus. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 3 names (THEME_EASTERN, COLLAPSE, NOMAD_UNIT)
> 2. before the first section: 22 names (BEACH_TERRAIN, SPAWN_FOREST, SPAWN_FOREST_BLEND, SPAWN_TERRAIN and 18 more); asks for OVERWRITES, MAP_CONSTANTS
> 3. before the first section: 145 names (WATER_A, WATER_B, WATER_C, TERRAIN_SHALLOWS and 48 more); asks for THEME_CONSTANTS, THEME_CUSTOM, THEME_EUROPEAN, TWO_A and 13 more
> 4. before the first section: 152 names (TERRAIN_RESTRICT, TERRAIN_ROAD, S_STRAGGLER, O_STRAGGLER and 24 more); asks for SIX_A, SIX_B, SIX_C, SIX_D and 9 more
> 5. before the first section: 139 names (NOMAD_SCOUT, WILDLIFE, WATER_A, WATER_B and 24 more); asks for THREE_A, THREE_B, THREE_C, THEME_AFRICAN and 11 more
> 6. before the first section: 103 names (NERITIC_A, AQUATIC_A, AQUATIC_B, BIRD_A and 23 more); asks for TWO_A, TWO_B, THREE_A, THREE_B and 9 more
> 7. before the first section: 164 names
> 8. before the first section: 250 names
> 9. before the first section: 301 names
> 10. PLAYER_SETUP: 15 names
> 11. PLAYER_SETUP: 17 names
> 12. LAND_GENERATION and ELEVATION_GENERATION and TERRAIN_GENERATION: the lands of the players
> 13. CONNECTION_GENERATION: roads
> 14. OBJECTS_GENERATION: remarks and small settings
> 15. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
> 16. OBJECTS_GENERATION: 24 objects
> 17. OBJECTS_GENERATION: 48 objects
> 18. OBJECTS_GENERATION: 19 objects
> 19. OBJECTS_GENERATION: 14 objects
> 20. OBJECTS_GENERATION: 12 objects
> 21. OBJECTS_GENERATION: 13 objects
> 22. OBJECTS_GENERATION: 4 names
> 23. OBJECTS_GENERATION: 7 objects
> 24. OBJECTS_GENERATION: 1 name
> 25. OBJECTS_GENERATION: 12 names
> 26. OBJECTS_GENERATION: 12 objects
> 27. OBJECTS_GENERATION: 10 objects
> 28. OBJECTS_GENERATION: 1 name
> 29. OBJECTS_GENERATION: 3 objects
>
> The script has 609 characters so far and stands in no section yet. No `if` is open.
>
> Names that exist: NOMAD_UNIT, COLLAPSE, THEME_EASTERN.
>
> The last lines:
> ```rms
> /*
>
> 	Haboob by Chrazini
> 	Created: 08-02-2020
> 	Updated: 02-12-2021
>
> 	Version: 2.4
> 	BSV: 9.3.0
> 	Compatibility: Definitive Edition
>
> */
>
>
>
>
>
> /* ------------------------------------------ */
> /* ------------ General Settings ------------ */
> /* ------------------------------------------ */
>
> 	#define THEME_EASTERN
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
> Write chapter 2 of 29, and only that: before the first section: 22 names (BEACH_TERRAIN, SPAWN_FOREST, SPAWN_FOREST_BLEND, SPAWN_TERRAIN and 18 more); asks for OVERWRITES, MAP_CONSTANTS
> Close every block that you open.

**Vitruvius:** ```rms
/* ----------------------------------------------------- */
/* ------------ Spawn & Generation Settings ------------ */
/* ----------------------------------------------------- */

	/* #define CENTRALISE_SPAWN */
	/* #define RESTRICTED_SPAWN */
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
	#const BEACH_TERRAIN 2

	#const SPAWN_FOREST 13
	#const SPAWN_FOREST_BLEND 46
	#const SPAWN_TERRAIN 14

	#const BASE_TERRAIN 14
	#const BASE_BLEND_A 46
	#const BASE_BLEND_B 46

	#const OUTSIDE_FOREST 48
	#const OUTSIDE_FOREST_VARIATION 17
	#const OUTSIDE_TERRAIN 6
	#const OUTSIDE_BLEND 14
	#const OUTSIDE_RING 40
	#const OUTSIDE_RING_BLEND 6


	#const PYRAMID_TERRAIN 46
endif

#define THEME_CONSTANTS
```

---

[Next page](great_v1_09.md)
