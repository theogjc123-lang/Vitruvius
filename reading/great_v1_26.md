# Giant maps, chapter by chapter, page 26 of 30

### 384

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Lake Nomad: shallow, water and deep water, with transport ship and fishing ship.
>
> The table of contents:
> 1. before the first section: 10 names
> 2. before the first section: 183 names (PRIMARY_LAND_TYPE, SECONDARY_LAND_TYPE, TERTIARY_LAND_TYPE, QUATERNARY_LAND_TYPE and 25 more); asks for TEMPERATE_BIOME, WOLOLOKINGDOMS, DE_AVAILABLE, HIGHLAND_BIOME and 8 more
> 3. before the first section: 104 names (BERRY_TYPE, SHEEP_TYPE, BOAR_TYPE, DEER_TYPE and 6 more); asks for TEMPERATE_ANIMALS, DLC, DE_AVAILABLE, SNOW_ANIMALS and 2 more
> 4. PLAYER_SETUP: 82 names (FISH_TYPE, SECONDARY_FISH_TYPE, SHORE_FISH_TYPE, DEEP_FISH_TYPE and 10 more); asks for DLC, DE_AVAILABLE, TROPICAL_ANIMALS, SAVANNAH_ANIMALS and 6 more
> 5. LAND_GENERATION and ELEVATION_GENERATION and TERRAIN_GENERATION and CONNECTION_GENERATION: 1 name (BEACH_ICY); the lands of the players; 13 other lands; 16 patches of ground (ISLAND_LAND_TYPE, PRIMARY_FOREST_TYPE, SECONDARY_LAND_TYPE, SECONDARY_FOREST_TYPE, TERTIARY_FOREST_TYPE, TERTIARY_LAND_TYPE and 5 more); roads; asks for SINGLE_PLAYER_VERSION, SNOWY_BIOME, SAVANNAH_BIOME, JUNGLE_BIOME and 1 more
> 6. OBJECTS_GENERATION: 28 objects (KING, VILLAGER, TRANSPORT_SHIP, FISHING_SHIP, RELIC, BERRY_TYPE and 13 more); asks for REGICIDE, SINGLE_PLAYER_VERSION, TINY_MAP, SMALL_MAP and 3 more
>
> The script has 32,567 characters so far and stands in <CONNECTION_GENERATION>. No `if` is open.
>
> Names that exist: DEEP_FISH_TYPE = 451, SHORE_FISH_TYPE = 69, SECONDARY_FISH_TYPE = 455, FISH_TYPE = 458, BIRD_TYPE = 816, DEER_TYPE = 65, BOAR_TYPE = 48, SHEEP_TYPE = 594, BERRY_TYPE = 59, TERTIARY_STRAGGLER_TREE_TYPE = 411, SECONDARY_STRAGGLER_TREE_TYPE = 349, PRIMARY_STRAGGLER_TREE_TYPE = 351, ISLAND_LAND_TYPE = 0, BEACH_ICY = 37, SHEEP_IS_COW, SAVANNAH_ANIMALS, TROPICAL_ANIMALS, ASIAN_JUNGLE, TEMPERATE_JUNGLE, JUNGLE_ANIMALS, SNOWY_WEATHER, SNOW_ANIMALS, THUNDERSTORM_WEATHER, RAINY_WEATHER, and 24 more.
>
> The last lines:
> ```rms
> 	terrain_cost TERTIARY_FOREST_TYPE 15
>
> 	terrain_size PRIMARY_LAND_TYPE 3 1
> 	terrain_size SECONDARY_LAND_TYPE 3 1
> 	terrain_size TERTIARY_LAND_TYPE 3 1
> 	terrain_size QUATERNARY_LAND_TYPE 3 1
> 	terrain_size PRIMARY_FOREST_TYPE 2 0
> 	terrain_size SECONDARY_FOREST_TYPE 2 0
> 	terrain_size TERTIARY_FOREST_TYPE 2 0
> }
>
> create_connect_all_lands {
> 	replace_terrain WATER SHALLOW
> 	replace_terrain MED_WATER SHALLOW
>
> 	terrain_cost WATER 12
> 	terrain_cost MED_WATER 12
> 	terrain_cost DEEP_WATER 0
> 	terrain_cost BEACH 12
> 	terrain_cost BEACH_ICY 12
> 	terrain_cost PRIMARY_LAND_TYPE 1
> 	terrain_cost SECONDARY_LAND_TYPE 1
> 	terrain_cost TERTIARY_LAND_TYPE 1
> 	terrain_cost QUATERNARY_LAND_TYPE 1
> 	terrain_cost ISLAND_LAND_TYPE 1
> 	terrain_cost PRIMARY_FOREST_TYPE 1
> 	terrain_cost SECONDARY_FOREST_TYPE 1
> 	terrain_cost TERTIARY_FOREST_TYPE 1
>
> 	terrain_size WATER 3 1
> 	terrain_size MED_WATER 3 1
> }
> ```
>
> Write chapter 6 of 6, and only that: OBJECTS_GENERATION: 28 objects (KING, VILLAGER, TRANSPORT_SHIP, FISHING_SHIP, RELIC, BERRY_TYPE and 13 more); asks for REGICIDE, SINGLE_PLAYER_VERSION, TINY_MAP, SMALL_MAP and 3 more
> Close every block that you open.

**Vitruvius:** > *[Map of 8,248 characters, whole in the lesson itself.]*

---

### 385

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Lake Nomad Sp: shallow, water and deep water, with transport ship and fishing ship.
>
> The table of contents:
> 1. before the first section: 11 names (SINGLE_PLAYER_VERSION, DLC, DLC_NO_WK, WOLOLOKINGDOMS and 5 more); asks for DE_AVAILABLE, DLC_TIGER, UP_EXTENSION, DLC_COW and 1 more
> 2. before the first section: 183 names (PRIMARY_LAND_TYPE, SECONDARY_LAND_TYPE, TERTIARY_LAND_TYPE, QUATERNARY_LAND_TYPE and 25 more); asks for TEMPERATE_BIOME, WOLOLOKINGDOMS, DE_AVAILABLE, HIGHLAND_BIOME and 8 more
> 3. before the first section: 104 names (BERRY_TYPE, SHEEP_TYPE, BOAR_TYPE, DEER_TYPE and 6 more); asks for TEMPERATE_ANIMALS, DLC, DE_AVAILABLE, SNOW_ANIMALS and 2 more
> 4. PLAYER_SETUP: 82 names (FISH_TYPE, SECONDARY_FISH_TYPE, SHORE_FISH_TYPE, DEEP_FISH_TYPE and 10 more); asks for DLC, DE_AVAILABLE, TROPICAL_ANIMALS, SAVANNAH_ANIMALS and 6 more
> 5. LAND_GENERATION and ELEVATION_GENERATION and TERRAIN_GENERATION and CONNECTION_GENERATION: 1 name (BEACH_ICY); the lands of the players; 13 other lands; 16 patches of ground (ISLAND_LAND_TYPE, PRIMARY_FOREST_TYPE, SECONDARY_LAND_TYPE, SECONDARY_FOREST_TYPE, TERTIARY_FOREST_TYPE, TERTIARY_LAND_TYPE and 5 more); roads; asks for SINGLE_PLAYER_VERSION, SNOWY_BIOME, SAVANNAH_BIOME, JUNGLE_BIOME and 1 more
> 6. OBJECTS_GENERATION: 28 objects (KING, VILLAGER, TRANSPORT_SHIP, FISHING_SHIP, RELIC, BERRY_TYPE and 13 more); asks for REGICIDE, SINGLE_PLAYER_VERSION, TINY_MAP, SMALL_MAP and 3 more
>
> The script has 24,308 characters so far and stands in <PLAYER_SETUP>. No `if` is open.
>
> Names that exist: AUTUMN_BIOME, TERTIARY_FOREST_TYPE = 10, SECONDARY_FOREST_TYPE = 10, PRIMARY_FOREST_TYPE = 13, ISLAND_LAND_TYPE = 0, QUATERNARY_LAND_TYPE = 9, TERTIARY_LAND_TYPE = 6, SECONDARY_LAND_TYPE = 3, PRIMARY_LAND_TYPE = 14, SAVANNAH_BIOME, JUNGLE_BIOME, SNOWY_BIOME, SINGLE_PLAYER_VERSION, DEEP_FISH_TYPE = 451, SHORE_FISH_TYPE = 69, SECONDARY_FISH_TYPE = 455, FISH_TYPE = 458, BIRD_TYPE = 816, DEER_TYPE = 65, BOAR_TYPE = 48, SHEEP_IS_COW, SHEEP_TYPE = 594, BERRY_TYPE = 59, SAVANNAH_ANIMALS, and 24 more.
>
> The last lines:
> ```rms
> <PLAYER_SETUP>
>
> random_placement
> nomad_resources
> ai_info_map_type CUSTOM 1 0 0
> behavior_version 1
>
> start_random
> 	percent_chance 75	#define SUNNY_WEATHER
> 	percent_chance 10	#define RAINY_WEATHER
> 	percent_chance 10	#define THUNDERSTORM_WEATHER
> 	percent_chance 5	#define SNOWY_WEATHER
> end_random
>
> if UP_EXTENSION
> 	if SUNNY_WEATHER		weather_type 0 0 0 0
> 	elseif RAINY_WEATHER
> 		start_random
> 			percent_chance 50	weather_type 2 0 0 1
> 			percent_chance 50	weather_type -2 0 0 -1
> 		end_random
> 	elseif THUNDERSTORM_WEATHER
> 		start_random
> 			percent_chance 50	weather_type -3 0 0 -1
> 			percent_chance 50	weather_type 3 0 0 1
> 		end_random
> 	elseif SNOWY_WEATHER
> 		start_random
> 			percent_chance 50	weather_type 4 0 0 1
> 			percent_chance 50	weather_type -4 0 0 -1
> 		end_random
> 	else	weather_type 0 0 0 0	/* fall-back here */
> 	endif
> endif
> ```
>
> Write chapter 5 of 6, and only that: LAND_GENERATION and ELEVATION_GENERATION and TERRAIN_GENERATION and CONNECTION_GENERATION: 1 name (BEACH_ICY); the lands of the players; 13 other lands; 16 patches of ground (ISLAND_LAND_TYPE, PRIMARY_FOREST_TYPE, SECONDARY_LAND_TYPE, SECONDARY_FOREST_TYPE, TERTIARY_FOREST_TYPE, TERTIARY_LAND_TYPE and 5 more); roads; asks for SINGLE_PLAYER_VERSION, SNOWY_BIOME, SAVANNAH_BIOME, JUNGLE_BIOME and 1 more
> Close every block that you open.

**Vitruvius:** > *[Map of 8,253 characters, whole in the lesson itself.]*

---

### 386

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Linear Arena: grass other, leaves and underbrush, with forage, sheep and wolf.
>
> The table of contents:
> 1. PLAYER_SETUP: 54 names (GRASS_OTHER, UNDERBRUSH, FALCON, BASE_FOREST and 21 more); asks for ALPINE_MAP, ASIAN_MAP, 2_PLAYER_GAME, 4_PLAYER_GAME and 12 more
> 2. LAND_GENERATION: the lands of the players; 21 other lands; asks for USE_RANDOM_PLACEMENT, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 15 more
> 3. TERRAIN_GENERATION and CONNECTION_GENERATION and OBJECTS_GENERATION: 11 patches of ground (FOREST_PATCH, LAND_BASE_TILE, LEAVES, UNDERBRUSH, PRIMARY_LAND_PATCH, SECONDARY_LAND_PATCH and 1 more); roads; 17 objects (TOWN_CENTER, STONE_WALL, VILLAGER, SCOUT, KING, CASTLE and 5 more); asks for LUDIKRIS_MAP, REGICIDE, TINY_MAP, SMALL_MAP and 2 more
> 4. OBJECTS_GENERATION: 17 objects (BOAR, DEER, STRAGGLER_A, STRAGGLER_B, FORAGE, GOLD and 6 more); asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 3 more
>
> The script has 2,990 characters so far and stands in <PLAYER_SETUP>. No `if` is open.
>
> Names that exist: USE_RANDOM_PLACEMENT, USE_DIRECT_PLACEMENT, LAND_BASE_TILE = 9, BASE_FOREST = 10, GRASS_OTHER = 16, Team2_first, Team1_first, Left-Right, Up-Down, UpLeft-LowRight, LowLeft-UpRight, 4v3or4v4, 3v2or3v3, 2v2, 1v1, TERTIARY_LAND_PATCH = 3, SECONDARY_LAND_PATCH = 9, PRIMARY_LAND_PATCH = 6, STRAGGLER_B = 349, FOREST_PATCH = 10, STRAGGLER_A = 349, FALCON = 1056, UNDERBRUSH = 71, ALPINE_MAP, and 1 more.
>
> The last lines:
> ```rms
> 		if TEAM1_SIZE4
> 			#define USE_DIRECT_PLACEMENT
> 			#define 4v3or4v4
> 		endif
> 	endif
> endif
>
>
> /* orientation of the parallel teams */
> if 1v1
> start_random
> 	percent_chance 25
> 		#define LowLeft-UpRight
> 	percent_chance 35
> 		#define UpLeft-LowRight
> 	percent_chance 25
> 		#define Up-Down
> 	percent_chance 25
> 		#define Left-Right
> end_random
> else
> start_random
> 	percent_chance 50
> 		#define LowLeft-UpRight
> 	percent_chance 50
> 		#define UpLeft-LowRight
> end_random
> endif
>
> /* which team goes on top */
> if 2_TEAM_GAME
> 	start_random
> 		percent_chance 50
> 			#define Team1_first
> 		percent_chance 50
> 			#define Team2_first
> 	end_random
> endif
>
> /* =================================================================================================== */
> <PLAYER_SETUP>
> if USE_DIRECT_PLACEMENT
> 	direct_placement
> else
> 	#define USE_RANDOM_PLACEMENT
> 	random_placement
> endif
>
> ai_info_map_type ARENA 0 0 0
> behavior_version 2
> ```
>
> Write chapter 2 of 4, and only that: LAND_GENERATION: the lands of the players; 21 other lands; asks for USE_RANDOM_PLACEMENT, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 15 more
> Close every block that you open.

**Vitruvius:** > *[Map of 8,671 characters, whole in the lesson itself.]*

---

### 387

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
> 8. LAND_GENERATION: 70 other lands (part 6)
> 9. LAND_GENERATION: 70 other lands (part 7)
> 10. LAND_GENERATION: 69 other lands
> 11. LAND_GENERATION: 69 other lands (part 2)
> 12. LAND_GENERATION: 69 other lands (part 3)
> 13. LAND_GENERATION: 69 other lands (part 4)
> 14. LAND_GENERATION: 69 other lands (part 5)
> 15. LAND_GENERATION: 69 other lands (part 6)
> 16. LAND_GENERATION: 69 other lands (part 7)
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
> The script has 67,807 characters so far and stands in <LAND_GENERATION>. Still open: `if TRUE`.
>
> Names that exist: EW_DEFAULT, EW_POST, EW_IMPERIAL, EW_CASTLE, EW_FEUDAL, EW_DARK, EW_REVEALER = 851, LUMBERJACK_MALE = 123, LUMBERJACK_FEMALE = 218, LAZY_VILLAGER = 1285, BLANKOBJECT = 647, PH_PLAYER_OFF = 647, PH_NEUTRAL_OFF = 346, ONGRID_PLACEHOLDER = 278, S_STRAGGLER = 1250, HERDABLE_B = 1060, HERDABLE_A = 1245, ROCK2 = 1323, FALCON = 1056, SHEEP_DEAD = 595, BUSH_FOREST = 89, WET_ROCK = 82, WET_GRAVEL = 81, UNDERBURSH = 71, and 5 more.
>
> The last lines:
> ```rms
>   land_position 42 2
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 42 3
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 42 4
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 42 5
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 42 6
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 42 7
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 42 8
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 42 93
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 42 94
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 42 95
>   base_size 1
>   number_of_tiles 0
> }
> ```
>
> Write chapter 12 of 29, and only that: LAND_GENERATION: 69 other lands (part 3)
> Close every block that you open.

**Vitruvius:** > *[Map of 6,453 characters, whole in the lesson itself.]*

---

### 388

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Canals: shallows and water shallow, with oysters. It should also work as Empire Wars.
>
> The table of contents:
> 1. PLAYER_SETUP: 28 names (MAPSCALE_MODIFIER, STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, BEACH_TERRAIN and 23 more); asks for OVERWRITES, MAP_CONSTANTS, CONFINED_SETUP
> 2. LAND_GENERATION: 11 names (FOREST_BASE, FOREST_CLUMPING, FOREST_AVOIDANCE, FOREST_ELEVATION and 2 more); 23 other lands; asks for MAPSIZE_ABOVE_LARGE, MAPSIZE_ABOVE_NORMAL, MAPSIZE_ABOVE_MEDIUM, MAPSIZE_ABOVE_SMALL and 3 more
> 3. LAND_GENERATION: 22 other lands
> 4. LAND_GENERATION: 22 other lands (part 2)
> 5. LAND_GENERATION: 22 other lands (part 3)
> 6. LAND_GENERATION: 22 other lands (part 4)
> 7. LAND_GENERATION: 22 other lands
> 8. LAND_GENERATION: 22 other lands
> 9. LAND_GENERATION: 22 other lands
> 10. LAND_GENERATION: 22 other lands
> 11. LAND_GENERATION: 22 other lands
> 12. LAND_GENERATION: 22 other lands
> 13. CLIFF_GENERATION: the lands of the players
> 14. TERRAIN_GENERATION: 42 patches of ground
> 15. TERRAIN_GENERATION: 41 patches of ground
> 16. TERRAIN_GENERATION: 65 patches of ground
> 17. CONNECTION_GENERATION: remarks and small settings
> 18. OBJECTS_GENERATION: 35 names
>
> The script has 1,776 characters so far and stands in <PLAYER_SETUP>. No `if` is open.
>
> Names that exist: OUTSIDE_FOREST = 19, SPAWN_TERRAIN = 76, CONFINED_INCREASE = 1, WATER_POND, MIDDLE_TERRAIN = 100, OUTSIDE_FOREST_VARIATION = 21, EDGE_TERRAIN = 5, BASE_BLEND_D = 76, BASE_BLEND_C = 122, BASE_BLEND_B = 5, BASE_BLEND_A = 3, BASE_TERRAIN = 0, BASE_FOREST_VARIATION = 20, BASE_FOREST = 20, SPAWN_BLEND_B = 122, SPAWN_BLEND_A = 100, SPAWN_FOREST = 48, SEABED_TERRAIN = 2, BEACH_TERRAIN = 2, STRAGGLER_NEUTRAL = 349, STRAGGLER_SPAWN = 349, MAP_CONSTANTS, OVERWRITES, NOMAD_TREATY, and 3 more.
>
> The last lines:
> ```rms
> 	#const BEACH_TERRAIN 2
> 	#const SEABED_TERRAIN 2
>
> 	#const SPAWN_FOREST 48
> 	#const SPAWN_TERRAIN 76
> 	#const SPAWN_BLEND_A 100
> 	#const SPAWN_BLEND_B 122
>
> 	#const BASE_FOREST 20
> 	#const BASE_FOREST_VARIATION 20
>
> 	#const BASE_TERRAIN 0
> 	#const BASE_BLEND_A 3
> 	#const BASE_BLEND_B 5
> 	#const BASE_BLEND_C 122
> 	#const BASE_BLEND_D 76
>
> 	#const EDGE_TERRAIN 5
> 	#const OUTSIDE_FOREST 19
> 	#const OUTSIDE_FOREST_VARIATION 21
>
> 	#const MIDDLE_TERRAIN 100
> endif
>
> #include_drs includes/themes.inc
> #include_drs includes/constants.inc
> #include_drs includes/decay.inc
>
> <PLAYER_SETUP>
> 	#include_drs includes/preliminaries.inc
> 	#include_drs includes/gaia_civilisation.inc
>
> 	#define WATER_POND
> 	#include_drs includes/water_preset.inc
> 	water_definition WATER_PRESET
>
> 	random_placement
> 	ai_info_map_type ARABIA 0 0
>
> 	if CONFINED_SETUP
> 		#const CONFINED_INCREASE 1.2
> 	else
> 		#const CONFINED_INCREASE 1
> 	endif
> ```
>
> Write chapter 2 of 18, and only that: LAND_GENERATION: 11 names (FOREST_BASE, FOREST_CLUMPING, FOREST_AVOIDANCE, FOREST_ELEVATION and 2 more); 23 other lands; asks for MAPSIZE_ABOVE_LARGE, MAPSIZE_ABOVE_NORMAL, MAPSIZE_ABOVE_MEDIUM, MAPSIZE_ABOVE_SMALL and 3 more
> Close every block that you open.

**Vitruvius:** > *[Map of 6,550 characters, whole in the lesson itself.]*

---

### 389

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
> 12. LAND_GENERATION: 69 other lands (part 3)
> 13. LAND_GENERATION: 69 other lands (part 4)
> 14. LAND_GENERATION: 69 other lands (part 5)
> 15. LAND_GENERATION: 69 other lands (part 6)
> 16. LAND_GENERATION: 69 other lands (part 7)
> 17. LAND_GENERATION: 69 other lands (part 8)
> 18. LAND_GENERATION: 69 other lands (part 9)
> 19. LAND_GENERATION: 70 other lands (part 8)
> 20. LAND_GENERATION: 70 other lands (part 9)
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
> The script has 93,627 characters so far and stands in <LAND_GENERATION>. Still open: `if TRUE`.
>
> Names that exist: EW_DEFAULT, EW_POST, EW_IMPERIAL, EW_CASTLE, EW_FEUDAL, EW_DARK, EW_REVEALER = 851, LUMBERJACK_MALE = 123, LUMBERJACK_FEMALE = 218, LAZY_VILLAGER = 1285, BLANKOBJECT = 647, PH_PLAYER_OFF = 647, PH_NEUTRAL_OFF = 346, ONGRID_PLACEHOLDER = 278, S_STRAGGLER = 1250, HERDABLE_B = 1060, HERDABLE_A = 1245, ROCK2 = 1323, FALCON = 1056, SHEEP_DEAD = 595, BUSH_FOREST = 89, WET_ROCK = 82, WET_GRAVEL = 81, UNDERBURSH = 71, and 5 more.
>
> The last lines:
> ```rms
>   land_position 58 0
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 58 1
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 58 2
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 58 3
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 58 4
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 58 5
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 58 6
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 58 7
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 58 8
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 58 93
>   base_size 1
>   number_of_tiles 0
> }
> ```
>
> Write chapter 16 of 29, and only that: LAND_GENERATION: 69 other lands (part 7)
> Close every block that you open.

**Vitruvius:** > *[Map of 6,454 characters, whole in the lesson itself.]*

---

### 390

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
> 14. OBJECTS_GENERATION: 29 objects
> 15. OBJECTS_GENERATION: 21 objects
> 16. OBJECTS_GENERATION: 27 objects (STRANGETRADE, MAP_REVEALER, STRANGETORCH, ROMAN_RUINS, SKELETON, GOODSIES and 4 more); asks for ACTIVATE_TRADE_MEDIUM
> 17. OBJECTS_GENERATION: 5 names (ACTIVATE_MIL_SMALL, ACTIVATE_MIL_MEDIUM); 28 objects (SKELETON, GOODSIES, BROKENCARTIE, CYPRESS_TREE, OLIVE_TREE, GUARD_TOWER and 7 more); asks for MAPSIZE_TINY, MAPSIZE_SMALL, MAPSIZE_MEDIUM
> 18. OBJECTS_GENERATION: 31 objects (MRLEGGO, STABLE, MAP_REVEALER, STRANGETORCH, ROMAN_RUINS, SKELETON and 6 more)
> 19. OBJECTS_GENERATION: 31 objects (PEKNASOCHA, BARRACKS, CYPRESS_TREE, OLIVE_TREE, GUARD_TOWER, MRLEGGO and 6 more)
> 20. OBJECTS_GENERATION: 23 objects (MAP_REVEALER, STRANGETORCH, ROMAN_RUINS, SKELETON, PEKNASOCHA, ARCHERY_RANGE and 5 more)
> 21. OBJECTS_GENERATION: 29 objects (STABLE, MAP_REVEALER, STRANGETORCH, ROMAN_RUINS, SKELETON, PEKNASOCHA and 6 more); asks for ACTIVATE_MIL_SMALL
> 22. OBJECTS_GENERATION: 19 objects (SKELETON, PEKNASOCHA, BARRACKS, CYPRESS_TREE, OLIVE_TREE, GUARD_TOWER and 5 more)
> 23. OBJECTS_GENERATION: 28 objects (STABLE, MAP_REVEALER, STRANGETORCH, ROMAN_RUINS, SKELETON, PEKNASOCHA and 5 more); asks for ACTIVATE_MIL_MEDIUM
> 24. OBJECTS_GENERATION: 8 names (FOR_CASTLEPUSH16, FOR_CASTLEPUSH18, FOR_CASTLEPUSH20); 27 objects (ROMAN_RUINS, SKELETON, PEKNASOCHA, BARRACKS, CYPRESS_TREE, OLIVE_TREE and 10 more); asks for MAPSIZE_MINI, MAPSIZE_TINY, MAPSIZE_SMALL, MAPSIZE_MEDIUM and 9 more
> 25. OBJECTS_GENERATION: 38 objects
> 26. OBJECTS_GENERATION: 42 objects
>
> The script has 121,483 characters so far and stands in <OBJECTS_GENERATION>. No `if` is open.
>
> Names that exist: PEKNASOCHA = 1279, STRANGETORCH = 1377, MRLEGGO = 1, ACTIVATE_MIL_MEDIUM, ACTIVATE_MIL_SMALL, ACTIVATE_TRADE_MEDIUM, ACTIVATE_TRADE_SMALL, BLANKOBJECT = 647, SOMEBARRELS = 1330, NICEPAV_C = 626, NICEPAV_B = 625, NICEPAV_A = 624, GOODSIES = 1321, BROKENCARTIE = 858, NOVASOCHA = 1279, STRANGETRADE = 1647, ALARIC_THE_GOTH = 223, BR_HIGHERELEVATION, FOR_SPACINGROAD4, BR_BIGGERMAP, BR_MEDIUMMAP, BR_SMALLMAP, BR_TINYMAP, TEREN_D = 25, and 18 more.
>
> Actor areas that are taken: 412 (MAP_REVEALER), 411 (STRANGETORCH), 413 (MAP_REVEALER), 420 (STABLE), 422 (MAP_REVEALER), 421 (STRANGETORCH), 423 (MAP_REVEALER), 430 (ARCHERY_RANGE), 432 (MAP_REVEALER), 431 (STRANGETORCH), 433 (MAP_REVEALER), 440 (STABLE), 442 (MAP_REVEALER), 441 (STRANGETORCH), 443 (MAP_REVEALER), 450 (STABLE), 452 (MAP_REVEALER), 451 (STRANGETORCH), 453 (MAP_REVEALER), 460 (BARRACKS).
>
> The last lines:
> ```rms
>   set_loose grouping
>   actor_area_to_place_in 453
>   avoid_actor_area 450
>   temp_min_distance_group_placement 4
>   min_distance_group_placement 1
> }
>
> create_object GUARD_TOWER
> {
>   number_of_objects 1
>   number_of_groups 2
>   set_gaia_object_only
>   actor_area_to_place_in 453
>   avoid_actor_area 452
>   temp_min_distance_group_placement 4
> }
>
> create_object MRLEGGO
> {
>   number_of_objects 2
>   number_of_groups 1
>   set_gaia_object_only
>   actor_area_to_place_in 453
>   temp_min_distance_group_placement 2
>   set_gaia_unconvertible
>   terrain_to_place_on ROAD2
> }
>
>
>
>
>
>
>
> create_object BARRACKS
> {
>   number_of_objects 1
>   number_of_groups 1
>   set_gaia_object_only
>   building_architecture 2
>   actor_area 460
>   actor_area_radius 2
>   terrain_to_place_on ROAD2
>   avoid_actor_area 401
>   avoid_actor_area 411
>   avoid_actor_area 421
>   avoid_actor_area 431
>   avoid_actor_area 441
>   avoid_actor_area 451
> }
> ```
>
> Write chapter 20 of 26, and only that: OBJECTS_GENERATION: 23 objects (MAP_REVEALER, STRANGETORCH, ROMAN_RUINS, SKELETON, PEKNASOCHA, ARCHERY_RANGE and 5 more)
> Close every block that you open.

**Vitruvius:** > *[Map of 4,853 characters, whole in the lesson itself.]*

> **They ask:** This chapter cannot be joined yet:
> - these names exist neither in the game nor in the script so far: CYPRESS_TREE_SACRED
>
> Write the whole chapter again, mended.

**Vitruvius:** > *[Map of 4,846 characters, whole in the lesson itself.]*

---

### 391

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
> 8. before the first section: 302 names (BARRACKS, ARCHERY_RANGE, STABLE, SIEGE_WORKSHOP and 298 more); asks for BUILDING_CONSTANTS, DEFENSIVE_STRUCTURES, HOUSE_OBJECTS, DECAYING_OBJECT and 3 more
> 9. PLAYER_SETUP: 12 names (PRELIMINARIES, ESCALATION_MODE, EMPIRE_WARS_MODE, FEUDAL_AGE_START and 4 more); 67 changes to the game with `effect_amount`; asks for PRELIMINARIES, LEGACY_CODE, EMPIRE_WARS, EW_TESTING and 8 more
> 10. PLAYER_SETUP: 17 names (PH_GENERIC_ON, PH_GENERIC_OFF, PH_LAND_ON, PH_LAND_OFF and 13 more); 127 changes to the game with `effect_amount`
> 11. LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION: the lands of the players; 1 other land; hills; cliffs; asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 11 more
> 12. TERRAIN_GENERATION: 46 names (INDEPENDENT_FOREST, ONE_GENERATION, TWO_GENERATION, THREE_GENERATION and 7 more); 17 patches of ground (BASE_FOREST, BOG_TERRAIN, REPLACE_A, REPLACE_B, REPLACE_C, REPLACE_D and 5 more); asks for THEME_AMERICAN, THEME_COLD, THEME_AFRICAN, THEME_EASTERN and 32 more
> 13. TERRAIN_GENERATION: 57 patches of ground (ORIGIN_PLACEHOLDER, PLACEHOLDER_TERRAIN); asks for INVALID_FOREST
> 14. TERRAIN_GENERATION: 10 patches of ground (SPAWN_FOREST, EXTRA_CLUMP_TERRAIN); asks for VALID_FOREST, TEAMS_CONNECTED, DYNAMIC_SIZE, MEDIUM_MAP and 7 more
> 15. TERRAIN_GENERATION: 7 patches of ground (SPAWN_FOREST, EXTRA_CLUMP_TERRAIN); asks for TEAMS_CONNECTED, DYNAMIC_SIZE, MEDIUM_MAP, LARGE_MAP and 9 more
> 16. TERRAIN_GENERATION: 54 patches of ground (SPAWN_TERRAIN); asks for DEBUG_MODE, ORIGIN_CONSTANT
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
> The script has 70,801 characters so far and stands in <CLIFF_GENERATION>. No `if` is open.
>
> Names that exist: REPLACE_H = 62, REPLACE_G = 44, REPLACE_F = 34, REPLACE_E = 33, REPLACE_D = 87, REPLACE_C = 86, REPLACE_B = 85, REPLACE_A = 84, PLACEHOLDER_TERRAIN = 64, ORIGIN_PLACEHOLDER = 68, SECURE_FOREST, BOG_TERRAIN = 101, BASE_TERRAIN = 12, BASE_FOREST = 88, LAZY_FEMALE = 851, LAZY_MALE = 1285, LAZY_VILLAGER = 1285, ESCALATION_REVEALER = 1775, REVEALER_REMOVABLE = 201, REVEALER_TEMPORARY = 127, REVEALER_PERMANENT = 0, PH_WATER_OFF = 630, PH_WATER_ON = 604, PH_HYBRID_OFF = 633, and 804 more.
>
> The last lines:
> ```rms
> 			number_of_clumps 0
> 		elseif 7_PLAYER_GAME
> 			number_of_tiles 0
> 			number_of_clumps 0
> 		elseif 8_PLAYER_GAME
> 			number_of_tiles 0
> 			number_of_clumps 0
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
> Write chapter 12 of 35, and only that: TERRAIN_GENERATION: 46 names (INDEPENDENT_FOREST, ONE_GENERATION, TWO_GENERATION, THREE_GENERATION and 7 more); 17 patches of ground (BASE_FOREST, BOG_TERRAIN, REPLACE_A, REPLACE_B, REPLACE_C, REPLACE_D and 5 more); asks for THEME_AMERICAN, THEME_COLD, THEME_AFRICAN, THEME_EASTERN and 32 more
> Close every block that you open.

**Vitruvius:** > *[Map of 6,446 characters, whole in the lesson itself.]*

---

### 392

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Perfect Forest: underbrush, forest and leaves, with sheep, oaktree and forage. It should also work as Empire Wars.
>
> The table of contents:
> 1. PLAYER_SETUP and LAND_GENERATION and TERRAIN_GENERATION: 7 names (UNDERBRUSH, OAK_BUSH_FOREST, NO_CLEARINGS, YES_CLEARINGS and 2 more); the lands of the players; 1 other land; 47 patches of ground (UNDERBRUSH, FOREST); asks for YES_CLEARINGS, KING_OT_HILL, BATTLE_ROYALE, SPECIAL_CENTER
> 2. TERRAIN_GENERATION: 59 patches of ground (FOREST, UNDERBRUSH)
> 3. TERRAIN_GENERATION: 59 patches of ground (UNDERBRUSH, FOREST)
> 4. TERRAIN_GENERATION: 84 patches of ground (FOREST, UNDERBRUSH, GRASS, WATER, LEAVES, DLC_JUNGLEGRASS and 4 more); asks for YES_CLEARINGS, GIGANTIC_MAP, LUDIKRIS_MAP, CLEARINGS_AND_PONDS and 1 more
> 5. OBJECTS_GENERATION: 29 objects (TOWN_CENTER, VILLAGER, SCOUT, KING, CASTLE, RELIC and 11 more); asks for REGICIDE, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 5 more
>
> The script has 6,498 characters so far and stands in <TERRAIN_GENERATION>. No `if` is open.
>
> Names that exist: UNDERBRUSH = 71, SPECIAL_CENTER, OAK_BUSH_FOREST = 20, CLEARINGS_AND_PONDS, YES_CLEARINGS, NO_CLEARINGS.
>
> The last lines:
> ```rms
> create_terrain FOREST { base_terrain UNDERBRUSH land_percent 100 number_of_clumps 9320 spacing_to_other_terrain_types 0 }
> create_terrain UNDERBRUSH { base_terrain LEAVES land_percent 1 spacing_to_other_terrain_types 4 }
> create_terrain FOREST { base_terrain UNDERBRUSH land_percent 100 number_of_clumps 9320 spacing_to_other_terrain_types 0 }
> create_terrain UNDERBRUSH { base_terrain LEAVES land_percent 1 spacing_to_other_terrain_types 4 }
> create_terrain FOREST { base_terrain UNDERBRUSH land_percent 100 number_of_clumps 9320 spacing_to_other_terrain_types 0 }
> create_terrain UNDERBRUSH { base_terrain LEAVES land_percent 1 spacing_to_other_terrain_types 4 }
> create_terrain FOREST { base_terrain UNDERBRUSH land_percent 100 number_of_clumps 9320 spacing_to_other_terrain_types 0 }
> create_terrain UNDERBRUSH { base_terrain LEAVES land_percent 1 spacing_to_other_terrain_types 4 }
> ```
>
> Write chapter 2 of 5, and only that: TERRAIN_GENERATION: 59 patches of ground (FOREST, UNDERBRUSH)
> Close every block that you open.

**Vitruvius:** > *[Map of 6,501 characters, whole in the lesson itself.]*

---

### 393

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Migration: dirt, grass and grass2, with forage, pinetree and palmtree.
>
> The table of contents:
> 1. PLAYER_SETUP and LAND_GENERATION and TERRAIN_GENERATION: 2 names (DESERT_MAP, ALPINE_MAP); the lands of the players; 1 other land; 17 patches of ground (MED_WATER, DEEP_WATER, PALM_DESERT, PINE_FOREST, FOREST, DESERT and 4 more); asks for DESERT_MAP, ALPINE_MAP
> 2. OBJECTS_GENERATION: 34 objects (TOWN_CENTER, VILLAGER, SCOUT, PALMTREE, PINETREE, BAMBOO_TREE and 16 more); asks for DESERT_MAP, ALPINE_MAP, ASIAN_MAP, REGICIDE
> 3. ELEVATION_GENERATION and CLIFF_GENERATION: hills; cliffs; 16 objects (RELIC, BOAR, SHEEP, GOLD, STONE, FORAGE and 1 more); asks for LARGE_MAP, HUGE_MAP, GIGANTIC_MAP, DESERT_MAP and 1 more
>
> Write chapter 1 of 3, and only that: PLAYER_SETUP and LAND_GENERATION and TERRAIN_GENERATION: 2 names (DESERT_MAP, ALPINE_MAP); the lands of the players; 1 other land; 17 patches of ground (MED_WATER, DEEP_WATER, PALM_DESERT, PINE_FOREST, FOREST, DESERT and 4 more); asks for DESERT_MAP, ALPINE_MAP
> Close every block that you open.

**Vitruvius:** > *[Map of 5,449 characters, whole in the lesson itself.]*

---

### 394

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: New Forest Maze 256X, with red fox, shore fish and elephant.
>
> The table of contents:
> 1. PLAYER_SETUP: 160 names
> 2. PLAYER_SETUP: 250 names (看看鸟, 初始情趣小物品, 林间情趣小物品, 大块地情趣物品 and 40 more); asks for 暖温带半干旱区, 中温带湿润区, 中温带干旱区, 寒温带 and 2 more
> 3. LAND_GENERATION and ELEVATION_GENERATION and TERRAIN_GENERATION and CONNECTION_GENERATION: the lands of the players; 4 other lands; hills; 14 patches of ground (林间空地, 小块空地, 初始森林, 林间森林, 林间林间, 初始水洼 and 8 more); roads; asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 5 more
> 4. OBJECTS_GENERATION: 31 objects (TOWN_CENTER, VILLAGER, SCOUT, KING, CASTLE, SHORE_FISH and 10 more); asks for REGICIDE
> 5. OBJECTS_GENERATION: 35 objects (STONE, RELIC, 看看鸟, 家禽甲, 家禽乙, 家禽丙 and 8 more); asks for 解放生产力
> 6. OBJECTS_GENERATION: 30 objects (一号树木, 二号树木, 三号树木, 四号树木, 野人, 唧唧 and 11 more); asks for 吃鸡, 吃兔, 吃草泥马, 吃牛牛 and 4 more
>
> The script has 30,293 characters so far and stands in <OBJECTS_GENERATION>. No `if` is open.
>
> Names that exist: 吃牛牛, 林间森林装饰 = 110, 主题森林装饰 = 21, 层林尽染, 吃草泥马, 群居野马, 大楚兴, 吃兔, 吃鸡, 小块地情趣物品 = 710, 大块地情趣物品 = 859, 林间情趣小物品 = 1366, 初始情趣小物品 = 1091, 看看鸟 = 1056, 野人 = 835, 四号树木 = 1539, 三号树木 = 1250, 二号树木 = 350, 一号树木 = 413, 野兽丁 = 486, 野兽丙 = 2091, 野兽乙 = 1241, 野兽甲 = 126, 牲畜丙 = 1796, and 34 more.
>
> The last lines:
> ```rms
> create_object 野兽乙 { number_of_objects 2 number_of_groups 1 set_gaia_object_only min_distance_to_players 20 set_loose_grouping set_scaling_to_map_size }
> create_object 野兽丙 { number_of_objects 2 set_gaia_object_only min_distance_to_players 24 set_loose_grouping set_scaling_to_map_size }
> create_object 野兽丁 { number_of_objects 2 number_of_groups 1 set_gaia_object_only min_distance_to_players 25 set_loose_grouping set_scaling_to_map_size }
>
> /* 小树，但远离森林 */
> create_object 一号树木 { resource_delta rnd(-99,99) number_of_objects 3 set_place_for_every_player set_gaia_object_only min_distance_to_players 4 max_distance_to_players 8 min_distance_group_placement 1 avoid_forest_zone 0 }
> create_object 一号树木 { resource_delta rnd(-99,1900) number_of_objects 3 set_place_for_every_player set_gaia_object_only min_distance_to_players 6 max_distance_to_players 15 min_distance_group_placement 1 avoid_forest_zone 1 }
> ```
>
> Write chapter 6 of 6, and only that: OBJECTS_GENERATION: 30 objects (一号树木, 二号树木, 三号树木, 四号树木, 野人, 唧唧 and 11 more); asks for 吃鸡, 吃兔, 吃草泥马, 吃牛牛 and 4 more
> Close every block that you open.

**Vitruvius:** > *[Map of 5,758 characters, whole in the lesson itself.]*

> **They ask:** This chapter cannot be joined yet:
> - these names exist neither in the game nor in the script so far: RED_FOX_SACRED
>
> Write the whole chapter again, mended.

**Vitruvius:** > *[Map of 5,751 characters, whole in the lesson itself.]*

---

### 395

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Special Map Snakeforest: med water, dirt and road.
>
> The table of contents:
> 1. before the first section: 248 names (LAYER_A, LAYER_B, WOODIES, WOODIES_B and 27 more); asks for PH_ALPINE, PH_SPRING, PH_TROPHICALSOUTH, PH_TROPHICALEAST and 5 more
> 2. TERRAIN_GENERATION: 44 patches of ground (WOODIES, VODA, LAYER_A, CESTA, MED_WATER, DLC_WATER4 and 5 more); asks for PH_DESERT, PH_AFRICAN, PH_TROPHICALSOUTH, PH_TROPHICALEAST and 2 more
> 3. OBJECTS_GENERATION: 35 names (GNR_NORMALTC, GNR_STARTVILLS, GNR_CLASSICSCOUT, GNR_REGICIDE_SPECIALTOWER and 31 more)
>
> Write chapter 1 of 3, and only that: before the first section: 248 names (LAYER_A, LAYER_B, WOODIES, WOODIES_B and 27 more); asks for PH_ALPINE, PH_SPRING, PH_TROPHICALSOUTH, PH_TROPHICALEAST and 5 more
> Close every block that you open.

**Vitruvius:** > *[Map of 7,492 characters, whole in the lesson itself.]*

---

### 396

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: River Divide, in the European manner, with wall, monastery and transport ship. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 5 names
> 2. before the first section: 74 names
> 3. before the first section: 142 names
> 4. before the first section: 144 names
> 5. before the first section: 230 names
> 6. before the first section: 165 names
> 7. before the first section: 250 names
> 8. before the first section: 302 names
> 9. PLAYER_SETUP: 12 names
> 10. PLAYER_SETUP: 17 names
> 11. LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION: the lands of the players
> 12. TERRAIN_GENERATION: 61 patches of ground
> 13. CONNECTION_GENERATION: remarks and small settings
> 14. OBJECTS_GENERATION: remarks and small settings
> 15. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
> 16. OBJECTS_GENERATION: 27 objects
> 17. OBJECTS_GENERATION: 43 objects (PH_GENERIC_OFF)
> 18. OBJECTS_GENERATION: 2 names (TOWN_HERDABLE); 17 objects (PH_GENERIC_ON, PH_GENERIC_OFF, ESCALATION_REVEALER, PH_COMPOSITE_OFF, PH_COMPOSITE_ON, WALL); asks for CENTRALISE_OBJECT, NOMAD_START, EMPIRE_WARS_MODE, ESCALATION_MODE and 16 more
> 19. OBJECTS_GENERATION: 25 objects (PH_COMPOSITE_ON, MONASTERY, PH_COMPOSITE_OFF, TRANSPORT_SHIP, S_STRAGGLER, AFRICANHUT_A and 9 more); asks for CAPTURE_THE_RELIC, CENTRALISE_OBJECT, FAR_MONASTERY, NOMAD_START and 11 more
> 20. OBJECTS_GENERATION: 12 objects (PH_GENERIC_OFF, STONE, GOLD); asks for DEBUG_MODE, EMPIRE_WARS_MODE
> 21. OBJECTS_GENERATION: 11 objects (PH_GENERIC_OFF, STONE, GOLD); asks for DEBUG_MODE, EMPIRE_WARS_MODE
> 22. OBJECTS_GENERATION: 1 name (LIMIT_GENERATION); 14 objects (PH_GENERIC_OFF, PH_GENERIC_ON, HERDABLE_A, LUREABLE_A); asks for DEATH_MATCH, INFINITE_RESOURCES, TOWN_HERDABLE, DEBUG_MODE and 14 more
> 23. OBJECTS_GENERATION: 7 objects (PREDATOR_A, O_STRAGGLER, PH_LAND_ON, RELIC, GOLD, STONE and 1 more); asks for DEATH_MATCH, LEGACY_RELICS, INFINITE_RESOURCES
> 24. OBJECTS_GENERATION: 13 names (EXTRA_STUFF, LM_A, LF_A, LM_B and 9 more); 25 objects (NERITIC_A, PH_WATER_ON, TREE_REEDS, LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF and 1 more); asks for EXTRA_STUFF, EMPIRE_WARS_MODE, CENTRALISE_OBJECT, LM_A and 11 more
> 25. OBJECTS_GENERATION: 14 objects (PH_GENERIC_OFF, MILL, VILLAGER, PH_GENERIC_ON, MINING_CAMP); asks for ENABLE_FORAGERS, ENABLE_HUNTERS, ENABLE_FISHERMEN, ENABLE_DOCK
> 26. OBJECTS_GENERATION: 6 objects
> 27. OBJECTS_GENERATION: 4 names
> 28. OBJECTS_GENERATION: 9 names
> 29. OBJECTS_GENERATION: 2 objects
> 30. OBJECTS_GENERATION: 1 object
>
> The script has 117,222 characters so far and stands in <OBJECTS_GENERATION>. Still open: `the else of TERRAIN_DEBUGGING`, then `the else of NOMAD_START`, then `the else of INFINITE_RESOURCES`.
>
> Names that exist: PH_GENERIC_OFF = 649, EMPIRE_WARS_MODE, FLAG_A = 600, TOWN_HERDABLE, LAZY_FEMALE = 851, LAZY_MALE = 1285, LAZY_VILLAGER = 1285, ESCALATION_REVEALER = 1775, REVEALER_REMOVABLE = 201, REVEALER_TEMPORARY = 127, REVEALER_PERMANENT = 0, PH_WATER_OFF = 630, PH_WATER_ON = 604, PH_HYBRID_OFF = 633, PH_HYBRID_ON = 603, PH_COMPOSITE_OFF = 645, PH_COMPOSITE_ON = 602, PH_LAND_OFF = 643, PH_LAND_ON = 601, PH_GENERIC_ON = 600, CENTRALISE_OBJECT, FAR_MONASTERY, NOMAD_START, EW_FEUDAL, and 826 more.
>
> Actor areas that are taken: 10 (S_STRAGGLER), 11 (S_STRAGGLER), 5000 (PH_GENERIC_OFF), 70 (SHRUB), 702 (PH_GENERIC_OFF), 700 (PH_GENERIC_OFF), 701 (PH_GENERIC_OFF), 80 (GOLD), 802 (PH_GENERIC_OFF), 800 (PH_GENERIC_OFF), 801 (PH_GENERIC_OFF), 803 (PH_GENERIC_OFF), 90 (STONE), 902 (PH_GENERIC_OFF), 900 (PH_GENERIC_OFF), 901 (PH_GENERIC_OFF), 81 (GOLD), 812 (PH_GENERIC_OFF), 810 (PH_GENERIC_OFF), 811 (PH_GENERIC_OFF).
>
> The last lines:
> ```rms
> 						actor_area_radius 2
> 						actor_area_to_place_in 81
> 					}
>
> 					create_object PH_GENERIC_OFF /* Default Secondary Gold Spacer */
> 					{
> 						set_place_for_every_player
> 						set_gaia_object_only
> 						number_of_objects 32
>
> 						actor_area 810
> 						actor_area_radius 8
> 						actor_area_to_place_in 81
> 					}
>
> 					create_object PH_GENERIC_OFF /* Far Secondary Gold Spacer */
> 					{
> 						set_place_for_every_player
> 						set_gaia_object_only
> 						number_of_objects 32
>
> 						actor_area 811
> 						actor_area_radius 18
> 						actor_area_to_place_in 81
> 					}
> 				else
> 					create_object PH_GENERIC_OFF /* RM Far Secondary Gold Spacer */
> 					{
> 						set_place_for_every_player
> 						set_gaia_object_only
> 						number_of_objects 1024
> 						temp_min_distance_group_placement 4
>
> 						actor_area 811
> 						actor_area_radius 10
> 						actor_area_to_place_in 81
> 					}
> 				endif
> ```
>
> Write chapter 21 of 30, and only that: OBJECTS_GENERATION: 11 objects (PH_GENERIC_OFF, STONE, GOLD); asks for DEBUG_MODE, EMPIRE_WARS_MODE
> Close every block that you open.

**Vitruvius:** > *[Map of 5,099 characters, whole in the lesson itself.]*

---

### 397

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Wi C Coastal: grass2, grass and dirt, with snapper, forage and palmtree.
>
> The table of contents:
> 1. PLAYER_SETUP and LAND_GENERATION and TERRAIN_GENERATION: 5 names (DESERT_MAP, ALPINE_MAP, ASIAN_MAP, FROZEN_MAP and 1 more); the lands of the players; 32 patches of ground (MED_WATER, DEEP_WATER, WATER, PALM_DESERT, PINE_FOREST, SNOW_FOREST and 11 more); asks for DESERT_MAP, ALPINE_MAP, ASIAN_MAP, FROZEN_MAP and 1 more
> 2. OBJECTS_GENERATION: 25 objects (TOWN_CENTER, VILLAGER, SCOUT, RELIC, KING, CASTLE and 3 more); asks for REGICIDE, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 3 more
> 3. OBJECTS_GENERATION: 8 names (STORMY_DOG, RELICCOOL, RELICFEW, RELICBAD and 4 more); 33 objects (FORAGE, WOLF, SHEEP, DEER, BOAR, RELIC and 12 more); asks for LARGE_MAP, HUGE_MAP, GIGANTIC_MAP, GOLDENHILL and 12 more
> 4. ELEVATION_GENERATION and CLIFF_GENERATION and CONNECTION_GENERATION: hills; cliffs; roads; 13 objects (SHORE_FISH, MARLIN1, MARLIN2, PALMTREE, PINETREE, SNOWPINETREE and 2 more); asks for DESERT_MAP, ALPINE_MAP, FROZEN_MAP, TROPICAL_MAP and 1 more
>
> The script has 15,205 characters so far and stands in <OBJECTS_GENERATION>. No `if` is open.
>
> Names that exist: TROPICAL_MAP, FROZEN_MAP, ASIAN_MAP, ALPINE_MAP, DESERT_MAP.
>
> The last lines:
> ```rms
>   min_distance_group_placement  9
> }
> endif
>
> if LARGE_MAP
> create_object STONE
> {
>   number_of_groups           3
>   number_of_objects          4
>   group_variance             1
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players       40
>   min_distance_group_placement  9
> }
> endif
>
> if HUGE_MAP
> create_object STONE
> {
>   number_of_groups           4
>   number_of_objects          4
>   group_variance             1
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players       40
>   min_distance_group_placement  9
> }
> endif
>
> if GIGANTIC_MAP
> create_object STONE
> {
>   number_of_groups           5
>   number_of_objects          4
>   group_variance             1
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players       40
>   min_distance_group_placement  9
> }
> endif
> ```
>
> Write chapter 3 of 4, and only that: OBJECTS_GENERATION: 8 names (STORMY_DOG, RELICCOOL, RELICFEW, RELICBAD and 4 more); 33 objects (FORAGE, WOLF, SHEEP, DEER, BOAR, RELIC and 12 more); asks for LARGE_MAP, HUGE_MAP, GIGANTIC_MAP, GOLDENHILL and 12 more
> Close every block that you open.

**Vitruvius:** > *[Map of 6,726 characters, whole in the lesson itself.]*

---

### 398

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Random World: med water, water and leaves, with oaktree, transport ship and rock.
>
> The table of contents:
> 1. PLAYER_SETUP: 40 names (MAINLAND, TERRAIN_BLOCKER, HERDABLE, BIRD and 7 more); asks for LUDIKRIS_MAP, GIGANTIC_MAP, HUGE_MAP, LARGE_MAP and 4 more
> 2. LAND_GENERATION: 72 other lands
> 3. LAND_GENERATION: 73 other lands
> 4. LAND_GENERATION: the lands of the players; 54 other lands; asks for TINY_MAP, GIGANTIC_MAP, HUGE_MAP, LARGE_MAP and 2 more
> 5. ELEVATION_GENERATION: 11 other lands; hills; asks for GIGANTIC_MAP, HUGE_MAP, LARGE_MAP, MEDIUM_MAP and 2 more
> 6. TERRAIN_GENERATION: 24 patches of ground
> 7. TERRAIN_GENERATION: 24 patches of ground
> 8. TERRAIN_GENERATION: asks for DRYLAND
> 9. OBJECTS_GENERATION: 35 patches of ground
>
> Write chapter 1 of 9, and only that: PLAYER_SETUP: 40 names (MAINLAND, TERRAIN_BLOCKER, HERDABLE, BIRD and 7 more); asks for LUDIKRIS_MAP, GIGANTIC_MAP, HUGE_MAP, LARGE_MAP and 4 more
> Close every block that you open.

**Vitruvius:** ```rms
/* ***** RANDOM WORLD *******| 
|     by HenkDeSuperNerd     |
|         04-2024            |
|************************** */


#include_drs random_map.def 

if LUDIKRIS_MAP override_map_size 350
	#define GIGANTIC_MAP
elseif GIGANTIC_MAP override_map_size 300
elseif HUGE_MAP override_map_size 256
elseif LARGE_MAP override_map_size 220
elseif MEDIUM_MAP override_map_size 190
elseif SMALL_MAP override_map_size 170
elseif TINY_MAP override_map_size 150
endif


start_random
percent_chance 40
#const MAINLAND 0 /* grass */
percent_chance 20
#const MAINLAND 9 /* grass3 */
percent_chance 20
#const MAINLAND 6 /* dirt */
#define DRYLAND
percent_chance 10
#const MAINLAND 3 /* dirt 3 becomes savannah straggler spawn less */ 
#define DRYLAND
#define SAVANNAHLAND
percent_chance 10
#const MAINLAND 76 /* mud */
#define DRYLAND
end_random

#const TERRAIN_BLOCKER 1613

start_random
percent_chance 20
#const HERDABLE 594
percent_chance 15
#const HERDABLE 1245
percent_chance 15
#const HERDABLE 833
percent_chance 15
#const HERDABLE 1243
percent_chance 5
#const HERDABLE 705
percent_chance 5
#const HERDABLE 1596
percent_chance 5
#const HERDABLE 1142
percent_chance 20
#const HERDABLE 1060
end_random

start_random
percent_chance 40
#const BIRD 96
percent_chance 20
#const BIRD 1056
percent_chance 20
#const BIRD 816
percent_chance 20
#const BIRD 1028
end_random

start_random
percent_chance 25
#const BIG_FISH 458
percent_chance 25
#const BIG_FISH 457
percent_chance 25
#const BIG_FISH 456
percent_chance 25
#const BIG_FISH 455
end_random

start_random
percent_chance 25
#const BIG_FISH2 458
percent_chance 25
#const BIG_FISH2 457
percent_chance 25
#const BIG_FISH2 456
percent_chance 25
#const BIG_FISH2 455
end_random


if DRYLAND
	start_random
	percent_chance 30
	#const SMALL_HUNT 65
	percent_chance 35
	#const SMALL_HUNT 1026
	percent_chance 35
	#const SMALL_HUNT 1019
	end_random
else
	start_random
	percent_chance 60
	#const SMALL_HUNT 65
	percent_chance 40
	#const SMALL_HUNT 1239
	end_random
endif

if DRYLAND
	start_random
	percent_chance 30
	#const LARGE_HUNT 48
	percent_chance 35
	#const LARGE_HUNT 936
	percent_chance 35
	#const LARGE_HUNT 1139
	end_random
else
	#const LARGE_HUNT 48
endif

<PLAYER_SETUP>
random_placement 
nomad_resources
	ai_info_map_type NOMAD 0 0 0
```

---

### 399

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
> 46. LAND_GENERATION: 10 other lands
> 47. LAND_GENERATION: 10 other lands
> 48. LAND_GENERATION: 10 other lands
> 49. LAND_GENERATION: 10 other lands
> 50. LAND_GENERATION: 10 other lands
> 51. LAND_GENERATION: 10 other lands
> 52. LAND_GENERATION: 10 other lands; asks for ENORMOUS_MOUNTAIN_F
> 53. LAND_GENERATION: 10 other lands (part 24)
> 54. LAND_GENERATION: 10 other lands (part 25)
> 55. LAND_GENERATION: 10 other lands (part 26)
> 56. LAND_GENERATION: 10 other lands (part 27)
> 57. LAND_GENERATION: 43 names (UNEVEN_TEAMS, EVEN_TEAMS, SWITCH_A, SWITCH_B and 8 more); 8 other lands; asks for 2_PLAYER_GAME, 2_TEAM_GAME, 4_PLAYER_GAME, 6_PLAYER_GAME and 23 more
> 58. ELEVATION_GENERATION: remarks and small settings
> 59. TERRAIN_GENERATION: 45 names (ONE_GENERATION, TWO_GENERATION, THREE_GENERATION, FOUR_GENERATION and 6 more); 23 patches of ground (SLOPE_TERRAIN, TRANSITION_TERRAIN, PLACEHOLDER_TERRAIN, TRANSITION_PLACEHOLDER, BASE_TERRAIN, REPLACE_A and 8 more); asks for THEME_AMERICAN, THEME_COLD, THEME_AFRICAN, THEME_EASTERN and 32 more
> 60. TERRAIN_GENERATION: 56 patches of ground (ORIGIN_PLACEHOLDER, PLACEHOLDER_TERRAIN); asks for INVALID_FOREST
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
> The script has 343,384 characters so far and stands in <LAND_GENERATION>. Still open: `if ENORMOUS_MOUNTAIN_F`.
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
> 			land_position rnd(58,60) 77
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
> 			land_position rnd(58,60) 79
> 			land_id 500
> 		}
> ```
>
> Write chapter 56 of 78, and only that: LAND_GENERATION: 10 other lands (part 27)
> Close every block that you open.

**Vitruvius:** > *[Map of 6,535 characters, whole in the lesson itself.]*

---

### 400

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
> 8. TERRAIN_GENERATION: 17 patches of ground (OUTER_TERRAIN, DLC_ROCK, DLC_BLACK, ICE, MED_WATER, MAINLAND and 1 more); asks for SAVANNAHLAND, FROZEN_MAP, DRYLAND, GIGANTIC_MAP and 5 more
> 9. TERRAIN_GENERATION: asks for FROZEN_MAP
> 10. OBJECTS_GENERATION: 2 names
>
> The script has 24,611 characters so far and stands in <LAND_GENERATION>. No `if` is open.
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

[Next page](great_v1_27.md)
