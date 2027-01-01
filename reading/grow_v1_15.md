# For the next class: a finished map grows, piece by piece, page 15 of 34

### 300

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: It is too safe out there. Add wild beasts.
>
> The script has 26,460 characters in 1,399 lines. What stands where:
> 1-56 before the first section: 0 blocks, 4 `if`
> 57-65 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 66-414 <LAND_GENERATION>: 12 blocks, 0 `if`
> 415-480 <ELEVATION_GENERATION>: 0 blocks, 6 `if`
> 481-513 <CLIFF_GENERATION>: 0 blocks, 1 `if`
> 514-691 <TERRAIN_GENERATION>: 18 blocks, 0 `if`
> 692-709 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 710-1399 <OBJECTS_GENERATION>: 68 blocks, 2 `if`
>   714-721 create_object TRANSPORT_SHIP for every player
>   723-729 create_object TOWN_CENTER for every player
>   731-740 if REGICIDE: KING
>   742-750 create_object LUMBER_CAMP for every player
>   752-763 create_object OAK_FOREST_TREE for every player
>   765-773 create_object MILL for every player
>   775-783 create_object YURT3 for every player
>   785-793 create_object SCOUT for every player
>   795-802 create_object M_LUMBERJACK for every player
>   804-811 create_object F_LUMBERJACK for every player
>   813-821 create_object JUNK_SHIP for every player
>   825-835 create_object GOLD
>   837-847 create_object STONE
>   850-860 create_object ROCK
>   862-868 create_object SKELETON
>   872-880 create_object MOUNTAIN_1
>   882-890 create_object MOUNTAIN_2
>   894-901 create_object OAK_FOREST_TREE
>   903-910 create_object PINE_FOREST_TREE
>   912-919 create_object DESERT_TREE_A
>   921-928 create_object DESERT_TREE_B
>   930-937 create_object SNOW_PINE_TREE
>   939-946 create_object SNOW_TREE_A
>   950-969 create_object RELIC
>   971-979 create_object FORAGE
>   980-988 create_object FORAGE
>   989-997 create_object ORANGE_BUSH
>   999-1005 create_object GOLD
>   1007-1013 create_object STONE
>   1015-1025 create_object SHEEP
>   1027-1037 create_object TURKEY
>   1038-1048 create_object COW
>   1049-1059 create_object GOAT
>   1061-1067 create_object SEA_ROCKS_1
>   1069-1075 create_object SEA_ROCKS_2
>   1077-1085 create_object SHIPWRECK
>   1087-1095 create_object SHIPWRECK2
>   1097-1103 create_object FLOWERS_2
>   1105-1111 create_object FLOWERS_4
>   1113-1119 create_object FLOWERS_3
>   1121-1127 create_object FLOWERS_1
>   1129-1135 create_object FLOWER_BED
>   1137-1143 create_object GRASS_PATCH
>   1147-1153 create_object MARLIN1
>   1155-1161 create_object MARLIN2
>   ... more ...
>
> Names that exist: RND_AVAILABLE, GRASS_PATCH = 709, WILD_CAMEL = 835, ZEBRA = 65, GOAT = 594, ORANGE_BUSH = 59, DESERT_TREE_B = 351, DESERT_TREE_A = 351, IBEX = 65, COW = 594, SNOW_TREE_A = 413, SNOW_LEAVES = 34, JUNK_SHIP = 15, OUTLAW = 158, PERCH = 53, M_LUMBERJACK = 123.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 848:
```rms
create_object WOLF
{
  number_of_objects 6
  number_of_groups 250
  group_variance 2
  set_scaling_to_map_size
  set_gaia_object_only
  terrain_to_place_on DIRT
  temp_min_distance_group_placement 25
  group_placement_radius 4
  set_loose_grouping
  if RND_AVAILABLE
    resource_delta 100
  endif
}
```

---

### 301

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The herds are missing. Add them for every player. I think of this: turkey: 4 for every player, at least 6 tiles from the players.
>
> The script has 15,246 characters in 650 lines. What stands where:
> 1-6 before the first section: 0 blocks, 0 `if`
> 7-13 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 14-42 <LAND_GENERATION>: 2 blocks, 0 `if`
> 43-120 <TERRAIN_GENERATION>: 17 blocks, 0 `if`
> 121-218 <CONNECTION_GENERATION>: 5 blocks, 0 `if`
> 219-650 <OBJECTS_GENERATION>: 28 blocks, 1 `if`
>   221 #const REED_TREE 1350
>   222 #const BLANKOBJECT 647
>   224-230 create_object REED_TREE
>   232-239 create_object BLANKOBJECT
>   240-247 create_object BLANKOBJECT
>   249-252 create_object TOWN_CENTER for every player
>   254-260 create_object VILLAGER for every player
>   262-268 create_object SCOUT for every player
>   270-292 if REGICIDE: KING, VILLAGER, CASTLE
>   295-307 create_object FORAGE for every player
>   310-324 create_object GOLD for every player
>   327-339 create_object STONE for every player
>   342-362 create_object GOLD for every player
>   365-379 create_object STONE for every player
>   382-393 create_object JAVELINA for every player
>   396-409 create_object TURKEY for every player
>   412-420 create_object PALMTREE for every player
>   421-429 create_object PALMTREE for every player
>   434-459 create_object RELIC
>   462-493 create_object GOLD
>   496-531 create_object STONE
>   534-548 create_object FORAGE
>   550-559 create_object DEER
>   562-575 create_object DLC_TIGER
>   577-583 create_object SHORE_FISH
>   585-599 create_object DORADO for every player
>   601-610 create_object DORADO
>   612-622 create_object PALMTREE
>   623-633 create_object DLC_RAINTREE
>   634-644 create_object DLC_MANGROVE_TREE
>   647-650 create_object MACAW
>
> Names that exist: BLANKOBJECT = 647, REED_TREE = 1350, DIRT_MUD = 76, UNDERBRUSH = 71.
>
> Actor areas that are taken: 999 (BLANKOBJECT), 998 (BLANKOBJECT).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

After line 380:
```rms
/* starting sheep */
create_object TURKEY {
  number_of_objects 4
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 6
  find_closest
  set_circular_placement
}
```

---

### 302

> **They ask:** Add loose trees.
>
> > *[Map of 10,926 characters, whole in the lesson itself.]*

**Vitruvius:** After the line `#define BAMBOO__`, put this in:

```rms
create_object BAMBOO_TREE
{
  number_of_objects             2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players       4
  max_distance_to_players       5
  min_distance_group_placement  2
}
create_object BAMBOO_TREE
{
  number_of_objects             3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players       6
  max_distance_to_players       8
  min_distance_group_placement  2
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player. I have read it, not played it.

---

### 303

> **They ask:** Add woods.
>
> > *[Map of 7,490 characters, whole in the lesson itself.]*

**Vitruvius:** After the block `create_terrain WATER`, put this in:

```rms
create_terrain SNOW_FOREST /* player primary forest */
{
  base_terrain GRASS_SNOW
  land_percent 15
  number_of_clumps 16
  set_avoid_player_start_areas
  spacing_to_other_terrain_types 3
  set_scale_by_groups
}
```

Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`. `set_avoid_player_start_areas` keeps it away from the towns. I have read it, not played it.

---

### 304

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add the connections between the lands.
>
> The script has 108,662 characters in 1,158 lines. What stands where:
> 1-74 before the first section: 0 blocks, 2 `if`
> 75-91 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 92-468 <LAND_GENERATION>: 262 blocks, 1 `if`
> 469-472 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 473-865 <TERRAIN_GENERATION>: 73 blocks, 13 `if`
> 866-1158 <OBJECTS_GENERATION>: 8 blocks, 5 `if`
>
> Names that exist: OUTSIDE_FOREST = 19, EDGE_TERRAIN = 5, BASE_TERRAIN = 0, BASE_FOREST_VARIATION = 20, BASE_FOREST = 20, BEACH_TERRAIN = 2, AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_TYPE_BALANCED, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 0, PREDATOR_GROUPS = 0, LUREABLE_ADDITIONAL_FOREST_DISTANCE = 2, LUREABLE_ADDITIONAL_DISTANCE = 38, LUREABLE_ADDITIONAL_GROUPS = 2.
>
> Actor areas that are taken: 1200 (PLACEHOLDER_GENERIC_TILE), 1210 (OYSTERS), 8000 (STUMP), 8001 (PLACEHOLDER_HYBRID_TILE).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 864:
> *[Map of 3,726 characters, whole in the lesson itself.]*

---

### 305

> **They ask:** Add fish, please. I think of this: snapper: 190; dorado: 10; tuna: 10; snapper: 10; shore fish: 25.
>
> > *[Map of 6,777 characters, whole in the lesson itself.]*

**Vitruvius:** After the block `create_object STONE`, put this in:

```rms
create_object SNAPPER
{
  number_of_objects 190
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 5
     temp_min_distance_group_placement 9
}

create_object DORADO
{
  number_of_objects                   10
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones         4
}
create_object TUNA
{
  number_of_objects                   10
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones         4
}
create_object SNAPPER
{
  number_of_objects                   10
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones         4
}

create_object SHORE_FISH
{
  number_of_objects 25
     set_scaling_to_map_size
     min_distance_group_placement 5
     set_gaia_object_only
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

> **They ask:** Now this: Every builder needs a little wood at hand. Add single trees. I think of this: palmtree: 2 for every player, at least 4 tiles from the players; palmtree: 3 for every player, at least 6 tiles from the players; jungletree: 12, at least 8 tiles from the players; palmtree: 18, at least 8 tiles from the players.

**Vitruvius:** After the second block `create_object SHEEP`, put this in:

```rms
create_object PALMTREE
{
  number_of_objects        2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      4
  max_distance_to_players      5
  min_distance_group_placement  2
}
create_object PALMTREE
{
  number_of_objects        3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      6
  max_distance_to_players      8
  min_distance_group_placement  2
}

create_object JUNGLETREE
{
  number_of_objects        12
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players      8
  min_distance_group_placement  2
  terrain_to_place_on        GRASS2
}

create_object PALMTREE
{
  number_of_objects        18
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players      8
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

> **They ask:** Now this: Add hunting for each player. I think of this: deer: 2 groups of 3 for every player, at least 12 tiles from the players; deer: 4 for every player, at least 40 tiles from the players.

**Vitruvius:** After the second block `create_object SHEEP`, put this in:

```rms
create_object DEER
{
  number_of_objects        3
  number_of_groups  2
  group_placement_radius      3
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      12
  max_distance_to_players      20
  temp_min_distance_group_placement  6
}

create_object DEER
{
  number_of_objects        4
  group_variance          1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      40
  min_distance_group_placement  9
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

> **They ask:** Good. There is too little forest. Add more. I think of this: jungle, 12 percent in 20 clumps; palm desert, 3 percent in 12 clumps.

**Vitruvius:** Right below the line `<TERRAIN_GENERATION>`, put this in:

```rms
create_terrain JUNGLE
{
     base_terrain GRASS2
     spacing_to_other_terrain_types 4
     land_percent 12
     number_of_clumps 20
     set_avoid_player_start_areas
     set_scale_by_groups
}

create_terrain PALM_DESERT
{
     base_terrain DIRT
     spacing_to_other_terrain_types 3
     land_percent 3
     number_of_clumps 12
     set_avoid_player_start_areas
     set_scale_by_groups
}
```

Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`. `set_avoid_player_start_areas` keeps it away from the towns.

> **They ask:** Now the whole file, with everything in it.

**Vitruvius:** Here it is, with fish, loose trees, game near every town and the woods in their places:

> *[Map of 9,225 characters, whole in the lesson itself.]*

I have read it, not played it. Make it a few times and look at it before you show it to friends.

---

### 306

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The ground looks painted with one brush. Mix it. I think of this: spawn terrain; spawn terrain; hill terrain.
>
> The script has 41,128 characters in 1,468 lines. What stands where:
> 1-78 before the first section: 0 blocks, 2 `if`
> 79-95 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 96-296 <LAND_GENERATION>: 7 blocks, 0 `if`
> 297-306 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 307-310 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 311-511 <TERRAIN_GENERATION>: 22 blocks, 0 `if`
>   312 #include_drs includes/colour.inc
>   313 color_correction COLOUR_MOOD
>   315-322 create_terrain WATER_SHALLOW
>   324-331 create_terrain HILL_TERRAIN
>   333-340 create_terrain HILL_TERRAIN
>   342-349 create_terrain BASE_BLEND_A
>   351-359 create_terrain BASE_TERRAIN
>   361-368 create_terrain BASE_TERRAIN
>   370-377 create_terrain BASE_BLEND_A
>   379-386 create_terrain BASE_BLEND_B
>   388-395 create_terrain BASE_BLEND_A
>   397-404 create_terrain BASE_BLEND_B
>   406-413 create_terrain SPAWN_TERRAIN
>   415-423 create_terrain SPAWN_TERRAIN
>   426-433 create_terrain BASE_FOREST
>   435-442 create_terrain BASE_BLEND_A
>   444-451 create_terrain BASE_BLEND_B
>   453-460 create_terrain BASE_BLEND_C
>   462-469 create_terrain BASE_BLEND_D
>   471-477 create_terrain SPAWN_BLEND_A
>   479-485 create_terrain SPAWN_BLEND_B
>   487-493 create_terrain SPAWN_BLEND_C
>   495-502 create_terrain WATER_MEDIUM
>   504-510 create_terrain WATER_SHALLOW
> 512-523 <CONNECTION_GENERATION>: 0 blocks, 1 `if`
> 524-1468 <OBJECTS_GENERATION>: 36 blocks, 5 `if`
>
> Names that exist: HILL_TERRAIN = 76, SPAWN_TERRAIN = 0, AESTHETICS, LUMBER_CAMP_DISTANCE = 30, LUMBER_CAMP_ACTOR_AREA = 4, LUMBER_CAMP_SPACING = 4, LUMBERJACK_COUNT = 4, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 1024, PREDATOR_DISTANCE = 46, HERDABLE_STARTING_COUNT_FOUR, STONE_PRIMARY, STONE_PRIMARY_CAA_A = 7000, GOLD_PRIMARY.
>
> Actor areas that are taken: 1045 (HUNTABLE_B), 1210 (OYSTERS), 1211 (OYSTERS), 1500 (RELIC), 5030 (LUMBER_CAMP), 5031 (VILLAGER), 15030 (PLACEHOLDER_GENERIC), 5032 (LUMBER_CAMP), 5033 (VILLAGER), 15032 (PLACEHOLDER_GENERIC), 5034 (LUMBER_CAMP), 5035 (VILLAGER), 15034 (PLACEHOLDER_GENERIC), 8000 (SEA_ROCKS_A), 8001 (BARRELS), 8002 (PLANT_SHRUB).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

After line 424:
```rms
  create_terrain SPAWN_TERRAIN
  {
    base_terrain HILL_TERRAIN
    number_of_tiles (128 * MAPSCALE_SIDE)
    number_of_clumps (64 * MAPSCALE_SIDE)
    height_limits 0 6
    terrain_mask 1
  }

  create_terrain SPAWN_TERRAIN
  {
    base_terrain HILL_TERRAIN
    number_of_tiles (128 * MAPSCALE_SIDE)
    number_of_clumps (64 * MAPSCALE_SIDE)
    height_limits 4 5
    terrain_mask 1
  }

  create_terrain HILL_TERRAIN
  {
    base_terrain SPAWN_TERRAIN
    number_of_tiles (128 * MAPSCALE_SIDE)
    number_of_clumps (64 * MAPSCALE_SIDE)
    height_limits 2 2
    terrain_mask 1
  }
```

---

### 307

> **They ask:** Add fish, please. I think of this: snapper, as many as find room. Give me the whole map.
>
> > *[Map of 6,943 characters, whole in the lesson itself.]*

**Vitruvius:** > *[Map of 7,168 characters, whole in the lesson itself.]*

Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart. The rest is as it was. I have read it, not played it.

---

### 308

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add patches of other ground. I think of this: shallow in 42 clumps; water medium in 12 clumps; water deep in 12 clumps.
>
> The script has 28,657 characters in 940 lines. What stands where:
> 1-79 before the first section: 0 blocks, 2 `if`
> 80-96 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 97-118 <LAND_GENERATION>: 2 blocks, 0 `if`
> 119-131 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 132-135 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 136-305 <TERRAIN_GENERATION>: 16 blocks, 0 `if`
>   137 #include_drs includes/colour.inc
>   138 color_correction COLOUR_MOOD
>   140-147 create_terrain BASE_TERRAIN
>   149-158 create_terrain SPAWN_FOREST
>   160-169 create_terrain SPAWN_FOREST
>   171-179 create_terrain SPAWN_FOREST_VARIATION_A
>   181-188 create_terrain SPAWN_FOREST_VARIATION_B
>   190-197 create_terrain SPAWN_FOREST
>   200-208 create_terrain SHALLOWS_MANGROVE
>   210-218 create_terrain WATER_AZURE
>   220-228 create_terrain SPAWN_BLEND_A
>   230-238 create_terrain SPAWN_BLEND_A
>   240-249 create_terrain SPAWN_BLEND_B
>   251-260 create_terrain SPAWN_BLEND_C
>   262-270 create_terrain SPAWN_BLEND_D
>   272-280 create_terrain SPAWN_BLEND_E
>   282-292 create_terrain SPAWN_BLEND_F
>   294-304 create_terrain SPAWN_BLEND_F
> 306-940 <OBJECTS_GENERATION>: 15 blocks, 4 `if`
>
> Names that exist: SPAWN_TERRAIN = 60, BEACH_TERRAIN = 52, AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_TYPE_BALANCED, STRAGGLER_GROUPS = 16, PREDATOR_GROUPS = 8, REEDS_SPACING = 12, LUREABLE_ADDITIONAL_COUNT = 2, LUREABLE_COUNT = 3, HUNTABLE_DISTANCE = 16, HUNTABLE_GROUPS = 2, HUNTABLE_COUNT = 4, HERDABLE_GROUPS = 3, HERDABLE_COUNT = 3.
>
> Actor areas that are taken: 7000 (PLACEHOLDER_GENERIC), 1000 (FORAGE_BUSH), 11000 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1040 (HUNTABLE_SMALL_B), 1045 (HUNTABLE_B), 1300 (FELLED_TREE), 0 (STUMP), 8000 (OLD_STONE_HEAD).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

After line 198:
```rms
  create_terrain SPAWN_TERRAIN
  {
    base_terrain WATER_SHALLOW

    if 2_PLAYER_GAME
      number_of_tiles (196 * PLAYER_COUNT)
    else
      number_of_tiles (314 * PLAYER_COUNT)
    endif

    number_of_clumps (5 * PLAYER_COUNT)
    beach_terrain BEACH_TERRAIN
  }

  create_terrain SHALLOW
  {
    base_terrain WATER_SHALLOW
    number_of_tiles 88
    number_of_clumps 42
    set_scale_by_groups
    terrain_mask 2
    beach_terrain BEACH_TERRAIN
  }

  create_terrain WATER_MEDIUM
  {
    base_terrain WATER_SHALLOW
    number_of_tiles 24
    number_of_clumps 12
    set_scale_by_groups
    terrain_mask 1
    beach_terrain BEACH_TERRAIN
  }

  create_terrain WATER_DEEP
  {
    base_terrain WATER_SHALLOW
    number_of_tiles 24
    number_of_clumps 12
    set_scale_by_groups
    spacing_to_other_terrain_types 1
    terrain_mask 1
    beach_terrain BEACH_TERRAIN
  }
```

---

### 309

> **They ask:** We also want to play this on Tiny and on the largest maps. Let the numbers follow the size.
>
> > *[Map of 13,258 characters, whole in the lesson itself.]*

**Vitruvius:** Take this out:

```rms
create_player_lands {
  terrain_type GRASS
  land_percent 55
  base_size 9
    left_border 14
    right_border 14
    top_border 14
    bottom_border 14

  border_fuzziness 8
  clumping_factor 10
  other_zone_avoidance_distance 15
}
```

and put this in its place:

```rms
create_player_lands {
  terrain_type GRASS
  land_percent 55
  base_size 9
if TINY_MAP
    left_border 18
    right_border 18
    top_border 18
    bottom_border 18
elseif SMALL_MAP
    left_border 16
    right_border 16
    top_border 16
    bottom_border 16
elseif MEDIUM_MAP
    left_border 14
    right_border 14
    top_border 14
    bottom_border 14
elseif LARGE_MAP
    left_border 11
    right_border 11
    top_border 11
    bottom_border 11
else
    left_border 10
    right_border 10
    top_border 10
    bottom_border 10
endif

  border_fuzziness 8
  clumping_factor 10
  other_zone_avoidance_distance 15
}
```

The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes. I have read it, not played it.

---

### 310

> **They ask:** Add cliffs.
>
> > *[Map of 14,508 characters, whole in the lesson itself.]*

**Vitruvius:** After the block `create_elevation 7`, put this in:

```rms
<CLIFF_GENERATION>
/* as many as will fit */
min_number_of_cliffs 9320
max_number_of_cliffs 9320
min_length_of_cliff 3
max_length_of_cliff 8
cliff_curliness 25
min_distance_cliffs 1
min_terrain_distance 0
cliff_type CT_SNOW
```

It is a section of its own, and it stands where the game expects it. I have read it, not played it.

---

### 311

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make this fit for every map size.
>
> The script has 42,201 characters in 1,282 lines. What stands where:
> 1-81 before the first section: 0 blocks, 2 `if`
> 82-101 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 102-154 <LAND_GENERATION>: 4 blocks, 0 `if`
>   103 base_terrain ELEVATION_TERRAIN
>   105-114 create_land
>   116-123 create_land
>   125 #const BORDER_CONSTRAINT 28
>   127-139 create_player_lands
>   141-153 create_player_lands
> 155-163 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>   156-162 create_elevation 7
> 164-167 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 168-421 <TERRAIN_GENERATION>: 29 blocks, 0 `if`
> 422-1282 <OBJECTS_GENERATION>: 18 blocks, 5 `if`
>
> Names that exist: BORDER_CONSTRAINT = 28, ELEVATION_TERRAIN = 100, SPAWN_TERRAIN = 76, AESTHETICS, EMPIRE_WARS_STONE_MINERS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_EDGE_DISTANCE = 2, RELIC_TYPE_UNRESTRICTED, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 0, LUREABLE_DISTANCE = 10, LUREABLE_GROUPS = 1, HUNTABLE_DISTANCE = 10, HUNTABLE_GROUPS = 1, HUNTABLE_COUNT = 3.
>
> Actor areas that are taken: 8000 (PAGODA_A), 1000 (FORAGE_BUSH), 11000 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1040 (HUNTABLE_SMALL_B), 1045 (HUNTABLE_B), 1060 (FURBEARER_B), 1061 (FURBEARER_B), 8001 (SKELETON), 8002 (GRAVE), 8003 (RUGS), 8004 (PLANT_SHRUB).
>
> Lines 125 to 125:
> ```rms
> #const BORDER_CONSTRAINT 28
> ```
>
> Lines 127 to 139:
> ```rms
> create_player_lands
>   {
>     terrain_type SPAWN_TERRAIN
>     land_percent 100
>     base_size 0
>     clumping_factor 15
>     top_border BORDER_CONSTRAINT
>     left_border BORDER_CONSTRAINT
>     right_border BORDER_CONSTRAINT
>     bottom_border BORDER_CONSTRAINT
>     base_elevation 1
>       circle_radius 19 0
>   }
> ```
>
> Lines 156 to 162:
> ```rms
> create_elevation 7
>   {
>     base_terrain ELEVATION_TERRAIN
>     number_of_clumps 64
>     number_of_tiles 1000000
>       spacing 4
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 125 to 125:
```rms
  if MAPSIZE_MINI
    #const BORDER_CONSTRAINT 31
  elseif MAPSIZE_TINY
    #const BORDER_CONSTRAINT 30
  elseif MAPSIZE_SMALL
    #const BORDER_CONSTRAINT 29
  elseif MAPSIZE_MEDIUM
    #const BORDER_CONSTRAINT 28
  elseif MAPSIZE_NORMAL
    #const BORDER_CONSTRAINT 27
  elseif MAPSIZE_LARGE
    #const BORDER_CONSTRAINT 26
  elseif MAPSIZE_HUGE
    #const BORDER_CONSTRAINT 25
  elseif MAPSIZE_GIANT
    #const BORDER_CONSTRAINT 24
  elseif MAPSIZE_MASSIVE
    #const BORDER_CONSTRAINT 24
  elseif MAPSIZE_ENORMOUS
    #const BORDER_CONSTRAINT 24
  elseif MAPSIZE_COLOSSAL
    #const BORDER_CONSTRAINT 23
  elseif MAPSIZE_INCREDIBLE
    #const BORDER_CONSTRAINT 23
  elseif MAPSIZE_MONSTROUS
    #const BORDER_CONSTRAINT 22
  elseif MAPSIZE_LUDICROUS
    #const BORDER_CONSTRAINT 22
  endif
```

Instead of lines 127 to 139:
```rms
  create_player_lands
  {
    terrain_type SPAWN_TERRAIN
    land_percent 100
    base_size 0
    clumping_factor 15
    top_border BORDER_CONSTRAINT
    left_border BORDER_CONSTRAINT
    right_border BORDER_CONSTRAINT
    bottom_border BORDER_CONSTRAINT
    base_elevation 1

    if MAPSIZE_MINI
      circle_radius 14 0
    elseif MAPSIZE_TINY
      circle_radius 15 0
    elseif MAPSIZE_SMALL
      circle_radius 17 0
    elseif MAPSIZE_MEDIUM
      circle_radius 19 0
    elseif MAPSIZE_NORMAL
      circle_radius 20 0
    elseif MAPSIZE_LARGE
      circle_radius 22 0
    elseif MAPSIZE_HUGE
      circle_radius 22 0
    elseif MAPSIZE_GIANT
      circle_radius 23 0
    elseif MAPSIZE_MASSIVE
      circle_radius 24 0
    elseif MAPSIZE_ENORMOUS
      circle_radius 25 0
    elseif MAPSIZE_COLOSSAL
      circle_radius 26 0
    elseif MAPSIZE_INCREDIBLE
      circle_radius 26 0
    elseif MAPSIZE_MONSTROUS
      circle_radius 27 0
    elseif MAPSIZE_LUDICROUS
      circle_radius 28 0
    endif
  }
```

Instead of lines 156 to 162:
```rms
  create_elevation 7
  {
    base_terrain ELEVATION_TERRAIN
    number_of_clumps 64
    number_of_tiles 1000000

    if MAPSIZE_MINI
      spacing 2
    elseif MAPSIZE_TINY
      spacing 3
    elseif MAPSIZE_SMALL
      spacing 4
    elseif MAPSIZE_MEDIUM
      spacing 4
    elseif MAPSIZE_NORMAL
      spacing 5
    elseif MAPSIZE_LARGE
      spacing 5
    elseif MAPSIZE_HUGE
      spacing 5
    elseif MAPSIZE_GIANT
      spacing 5
    elseif MAPSIZE_MASSIVE
      spacing 6
    elseif MAPSIZE_ENORMOUS
      spacing 6
    elseif MAPSIZE_COLOSSAL
      spacing 6
    elseif MAPSIZE_INCREDIBLE
      spacing 7
    elseif MAPSIZE_MONSTROUS
      spacing 8
    elseif MAPSIZE_LUDICROUS
      spacing 8
    endif
  }
```

---

### 312

> **They ask:** Make this fit for every map size.
>
> > *[Map of 11,813 characters, whole in the lesson itself.]*

**Vitruvius:** Take this out:

```rms
create_terrain GRASS2
{
  base_terrain DESERT
  land_percent 100
    spacing_to_other_terrain_types 14

}
```

and put this in its place:

```rms
create_terrain GRASS2
{
  base_terrain DESERT
  land_percent 100
if TINY_MAP
    spacing_to_other_terrain_types 10
elseif SMALL_MAP
    spacing_to_other_terrain_types 12
elseif MEDIUM_MAP
    spacing_to_other_terrain_types 14
elseif LARGE_MAP
    spacing_to_other_terrain_types 16
elseif HUGE_MAP
    spacing_to_other_terrain_types 18
elseif GIGANTIC_MAP
    spacing_to_other_terrain_types 20
endif

}
```

The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes. I have read it, not played it.

---

### 313

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The early food is thin. Add game near every town.
>
> The script has 23,204 characters in 973 lines. What stands where:
> 1-112 before the first section: 0 blocks, 4 `if`
> 113-124 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 125-496 <LAND_GENERATION>: 21 blocks, 1 `if`
> 497-567 <TERRAIN_GENERATION>: 11 blocks, 0 `if`
> 568-579 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 580-973 <OBJECTS_GENERATION>: 27 blocks, 2 `if`
>   582-585 create_object TOWN_CENTER for every player
>   587-596 create_object STONE_WALL for every player
>   598-604 create_object VILLAGER for every player
>   606-612 create_object SCOUT for every player
>   614-637 if REGICIDE: KING, VILLAGER, CASTLE
>   639-658 if LUDIKRIS_MAP / else: RELIC
>   661-674 create_object FORAGE for every player
>   677-690 create_object GOLD for every player
>   693-707 create_object GOLD for every player
>   710-724 create_object GOLD for every player
>   727-743 create_object STONE for every player
>   746-762 create_object STONE for every player
>   765-773 create_object SHEEP for every player
>   776-786 create_object SHEEP for every player
>   790-798 create_object STRAGGLER_A for every player
>   799-807 create_object STRAGGLER_B for every player
>   809-816 create_object STRAGGLER_A for every player
>   818-825 create_object STRAGGLER_B for every player
>   830-839 create_object FORAGE
>   842-878 create_object GOLD
>   881-917 create_object STONE
>   919-927 create_object WOLF
>   929-942 create_object WOLF
>   944-949 create_object STRAGGLER_A
>   951-956 create_object STRAGGLER_B
>   958-961 create_object HAWK
>   962-965 create_object DLC_STORK
>   966-969 create_object DLC_VULTURE
>   970-973 create_object FALCON
>
> Names that exist: USE_RANDOM_PLACEMENT, Team2_first, Team1_first, Left-Right, Up-Down, UpLeft-LowRight, LowLeft-UpRight, 4v3or4v4, 3v2or3v3, 2v2, 1v1, USE_DIRECT_PLACEMENT, TERTIARY_LAND_PATCH = 3, SECONDARY_LAND_PATCH = 9, PRIMARY_LAND_PATCH = 6, LAND_BASE_TILE = 9.
>
> Actor areas that are taken: 11 (FORAGE), 2001 (GOLD), 2002 (GOLD), 2003 (GOLD), 2004 (STONE), 2005 (STONE).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 787:
```rms
create_object BOAR {
  number_of_groups 2
  set_gaia_object_only
  set_place_for_every_player
  avoid_forest_zone 2
  min_distance_to_players 16
  max_distance_to_players 18
  min_distance_group_placement 1
  temp_min_distance_group_placement 6
}

create_object DEER {
  start_random
    percent_chance 50  number_of_objects 4
    percent_chance 50  number_of_objects 3
  end_random
  number_of_groups 1
  group_placement_radius 3
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  avoid_forest_zone 2
  min_distance_to_players 16
  max_distance_to_players 18
  min_distance_group_placement 1
  avoid_actor_area 11 /* forage */
}
```

---

### 314

> **They ask:** Add cliffs.
>
> > *[Map of 5,670 characters, whole in the lesson itself.]*

**Vitruvius:** After the block `create_elevation 7`, put this in:

```rms
<CLIFF_GENERATION>
min_number_of_cliffs 5
max_number_of_cliffs 10
min_length_of_cliff 4
max_length_of_cliff 8
min_distance_cliffs 6
```

It is a section of its own, and it stands where the game expects it. I have read it, not played it.

---

### 315

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make fishing worth the boats. I think of this: shore fish: 30; salmon: 20.
>
> The script has 4,865 characters in 308 lines. What stands where:
> 5-8 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 9-80 <LAND_GENERATION>: 1 blocks, 1 `if`
> 81-111 <TERRAIN_GENERATION>: 3 blocks, 0 `if`
> 112-308 <OBJECTS_GENERATION>: 16 blocks, 1 `if`
>   114-120 create_object TOWN_CENTER for every player
>   122-127 create_object VILLAGER for every player
>   129-135 create_object SCOUT for every player
>   137-145 create_object PINETREE for every player
>   147-155 create_object PINETREE for every player
>   157-181 if REGICIDE: VILLAGER, KING, CASTLE
>   183-191 create_object SHEEP for every player
>   193-202 create_object SHEEP for every player
>   204-213 create_object DEER for every player
>   215-222 create_object BOAR for every player
>   224-231 create_object BOAR for every player
>   233-239 create_object RELIC
>   242-254 create_object FORAGE for every player
>   256-268 create_object GOLD for every player
>   270-282 create_object STONE for every player
>   284-295 create_object GOLD
>   297-308 create_object STONE
>
> Names that exist: LEFTRIGHT, TOPBOTTOM.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 240:
```rms
create_object SHORE_FISH
{
number_of_objects 30
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 4
min_distance_group_placement 3
}

create_object SALMON
{
number_of_objects 20
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 5
min_distance_group_placement 3
terrain_to_place_on MED_WATER
}
```

---

### 316

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make this fit for every map size.
>
> The script has 57,589 characters in 2,705 lines. What stands where:
> 1-8 before the first section: 0 blocks, 0 `if`
> 9-12 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 13-2200 <LAND_GENERATION>: 130 blocks, 10 `if`
>   ... more ...
>     1557-1572 create_land
>     1574-1589 create_land
>     1591-1606 create_land
>     1608-1623 create_land
>     1625-1640 create_land
>   1642 elseif POS_4V2
>     1644-1659 create_land
>     1661-1676 create_land
>     1678-1693 create_land
>     1695-1710 create_land
>     1712-1727 create_land
>     1729-1744 create_land
>     1746-1761 create_land
>     1763-1778 create_land
>   1780 elseif POS_2V4
>     1782-1797 create_land
>     1799-1814 create_land
>     1816-1831 create_land
>     1833-1848 create_land
>     1850-1865 create_land
>     1867-1882 create_land
>     1884-1899 create_land
>     1901-1916 create_land
>   1918 elseif POS_7FFA
>     1920-1931 create_land
>     1933-1944 create_land
>     1946-1957 create_land
>     1959-1976 if LNR_ATEAMLEFT / else
>     1978-1989 create_land
>     1991-2002 create_land
>     2004-2015 create_land
>     2017-2033 if LNR_ATEAMLEFT / else
>   2035 elseif POS_8FFA
>     2037-2048 create_land
>     2050-2061 create_land
>     2063-2074 create_land
>     2076-2087 create_land
>     2089-2100 create_land
>     2102-2113 create_land
>     2115-2126 create_land
>     2128-2139 create_land
>   2141 endif of POS_4V4
>   2145-2166 create_land
>   2168-2189 create_land
>   2191-2199 create_land
> 2201-2602 <TERRAIN_GENERATION>: 43 blocks, 0 `if`
> 2603-2698 <OBJECTS_GENERATION>: 1 blocks, 1 `if`
> 2699-2705 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
>
> Names that exist: GNRELEV_LAY_A, GNRELEV_INTENSITY_I, GNRELEV_HEIGHT02, GNR_STANDARDFISH, GNR_NORMALBIRDS, GNR_HOMESTRAGGLE, GNR_CLASSICPRED, GNR_CLASSICLURES, GNR_GIVELURES, GNR_HUNT4MODERN, GNR_GIVEHUNT, GNR_HERD22CLASSIC_B, GNR_HERD4CLASSIC_A, GNR_GIVEHERD_B, GNR_GIVEHERD_A, GNR_RESCLOSE.
>
> Actor areas that are taken: 66 (GOLD).
>
> Lines 2191 to 2199:
> ```rms
> create_land
> {
>   terrain_type                     BEACH
>   land_percent                     0
>   border_fuzziness                 20
>   land_position        99 1
>   base_size 14
>
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 2191 to 2199:
```rms
create_land
{
  terrain_type                     BEACH
  land_percent                     0
  border_fuzziness                 20
  land_position        99 1

if TINY_MAP
  base_size 12
elseif SMALL_MAP
  base_size 13
elseif MEDIUM_MAP
  base_size 14
elseif LARGE_MAP
  base_size 15
elseif HUGE_MAP
  base_size 18
elseif GIGANTIC_MAP
  base_size 21
elseif LUDIKRIS_MAP
  base_size 25
endif

}
```

---

### 317

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: There is too little forest. Add more.
>
> The script has 194,954 characters in 6,952 lines. What stands where:
> 1-1987 before the first section: 0 blocks, 81 `if`
> 1988-2276 <PLAYER_SETUP>: 0 blocks, 5 `if`
> 2277-2486 <LAND_GENERATION>: 6 blocks, 0 `if`
> 2487-2546 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 2547-3078 <TERRAIN_GENERATION>: 56 blocks, 2 `if`
>   2548-2564 if THEME_AMERICAN / THEME_COLD / THEME_AFRICAN / THEME_EASTERN / THEME_TROPICAL / ...
>   2566-2572 create_terrain MARKET_PLACEHOLDER
>   2574-2580 create_terrain BASE_TERRAIN
>   2582-2587 create_terrain MARKET_TERRAIN
>   2589-2597 create_terrain BASE_FOREST
>   2599 if COLLAPSE
>     2600-2605 create_terrain MIDDLE_FOREST
>     2607-2612 create_terrain MIDDLE_FOREST
>     2614-2619 create_terrain MIDDLE_FOREST
>     2621-2626 create_terrain MIDDLE_FOREST
>     2628-2633 create_terrain MIDDLE_FOREST
>     2635-2640 create_terrain MIDDLE_FOREST
>     2643-2648 create_terrain MIDDLE_FOREST
>     2650-2655 create_terrain MIDDLE_FOREST
>     2657-2662 create_terrain MIDDLE_FOREST
>     2664-2669 create_terrain MIDDLE_FOREST
>   2670 endif of COLLAPSE
>   2672 if KING_OT_HILL
>     2673-2694 create_terrain KOTH_TERRAIN
>     2696-2709 create_terrain ROCK_TERRAIN
>     2711-2724 create_terrain MIDDLE_FOREST
>     2726-2732 create_terrain KOTH_TERRAIN
>   2733 endif of KING_OT_HILL
>   2735-2748 create_terrain MIDDLE_FOREST_VARIATION_A
>   2750-2763 create_terrain MIDDLE_FOREST_VARIATION_B
>   2765 if COLLAPSE
>     2766-2772 create_terrain MARKET_BLEND_A
>     2774-2780 create_terrain MARKET_BLEND_B
>     2782-2788 create_terrain MARKET_BLEND_A
>     2790-2796 create_terrain MARKET_BLEND_B
>     2798-2804 create_terrain MARKET_BLEND_A
>     2806-2812 create_terrain MARKET_BLEND_B
>     2814-2820 create_terrain MARKET_BLEND_A
>     2822-2828 create_terrain MARKET_BLEND_B
>     2830-2836 create_terrain MARKET_BLEND_A
>     2838-2844 create_terrain MARKET_BLEND_B
>     2846-2852 create_terrain MARKET_BLEND_A
>     2854-2860 create_terrain MARKET_BLEND_B
>     2862-2868 create_terrain MARKET_BLEND_A
>     2870-2876 create_terrain MARKET_BLEND_B
>     2878-2884 create_terrain MARKET_BLEND_A
>     2886-2892 create_terrain MARKET_BLEND_B
>     2894-2900 create_terrain MARKET_BLEND_A
>     2902-2908 create_terrain MARKET_BLEND_B
>     2910-2916 create_terrain MARKET_BLEND_A
>   ... more ...
> 3079-3089 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 3090-6952 <OBJECTS_GENERATION>: 122 blocks, 55 `if`
>
> Names that exist: MIDDLE_FOREST = 10, BASE_FOREST = 19, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF.
>
> Actor areas that are taken: 1010 (PH_GENERIC_OFF), 1011 (MINING_CAMP), 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1300 (HOUSE), 1310 (BARRACKS), 1320 (BLACKSMITH), 101 (RELIC).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

After line 2641:
```rms
    create_terrain MIDDLE_FOREST
    {
      base_terrain BASE_FOREST
      land_percent 100
      number_of_clumps 512
    }

    create_terrain MIDDLE_FOREST
    {
      base_terrain BASE_FOREST
      land_percent 100
      number_of_clumps 512
    }

    create_terrain MIDDLE_FOREST
    {
      base_terrain BASE_FOREST
      land_percent 100
      number_of_clumps 512
    }

    create_terrain MIDDLE_FOREST
    {
      base_terrain BASE_FOREST
      land_percent 100
      number_of_clumps 512
    }

    create_terrain MIDDLE_FOREST
    {
      base_terrain BASE_FOREST
      land_percent 100
      number_of_clumps 512
    }

    create_terrain MIDDLE_FOREST
    {
      base_terrain BASE_FOREST
      land_percent 100
      number_of_clumps 512
    }
```

---

### 318

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Connect the players.
>
> The script has 16,324 characters in 843 lines. What stands where:
> 38-44 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 45-49 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 50-114 <LAND_GENERATION>: 1 blocks, 1 `if`
> 115-179 <TERRAIN_GENERATION>: 7 blocks, 0 `if`
> 180-841 <OBJECTS_GENERATION>: 33 blocks, 5 `if`
> 842-843 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
>
> Names that exist: CAPTAINFINOUCH, CAPTAINFINBAD, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONELIKESHIT, RANOUTOFGOLDDAMMIT, GOLDALMOSTGONE, GOLDTOOLITTLE, GOLDNOTSOGOOD, GOLDGOOD, GOLDENOUGH, GOLDLIKESHIT.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 843:
```rms
<CONNECTION_GENERATION>
create_connect_all_lands
{
  replace_terrain WATER SHALLOW
  replace_terrain MED_WATER SHALLOW
  replace_terrain DEEP_WATER SHALLOW
  terrain_cost WATER 7
  terrain_cost MED_WATER 9
  terrain_cost DEEP_WATER 15
  terrain_cost GRASS 2
  terrain_cost FOREST 7
  terrain_cost PINE_FOREST 7
  terrain_cost BEACH 7
  terrain_size WATER 4 1
  terrain_size MED_WATER 4 1
  terrain_size DEEP_WATER 4 1
  terrain_size GRASS 0 0
  terrain_size FOREST 0 0
  terrain_size PINE_FOREST 0 0
}
```

---

### 319

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: I want relics on this map, out in the open.
>
> The script has 37,355 characters in 2,093 lines. What stands where:
> 1-10 before the first section: 0 blocks, 0 `if`
> 11-19 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 20-1584 <LAND_GENERATION>: 191 blocks, 0 `if`
> 1585-1839 <TERRAIN_GENERATION>: 14 blocks, 5 `if`
> 1840-2086 <OBJECTS_GENERATION>: 6 blocks, 3 `if`
>   ... more ...
>     1855 #define GNR_STARTSTONE54CL
>     1857 #define GNR_GIVEHERD_A
>     1858 #define GNR_GIVEHERD_B
>     1860 #define GNR_HERD4CLASSIC_A
>     1861 #define GNR_HERD22CLASSIC_B
>     1863 #define GNR_GIVEHUNT
>     1864 #define GNR_HUNT4MODERN
>     1866 #define GNR_GIVELURES
>     1867 #define GNR_CLASSICLURES
>     1869 #define GNR_FARGORIG_GIVE
>     1870 #define GNR_FARSORIG_GIVE
>     1872 #define GNR_FARGORIG_TYPE7
>     1873 #define GNR_FARSORIG_TYPE7
>     1875 #define GNR_HOMESTRAGGLE
>     1876 #define GNR_NORMALBIRDS
>     1878 #include_drs GeneratingObjects.inc
>     1880-1931 if 2_PLAYER_GAME / else: RELIC
>   1933 else
>     1935 #define NOEWMODE_STAYNOMADIC
>   1937 endif of EMPIRE_WARS
>   1939-1944 create_object MELKARYBA
>   1946-1964 if NOEWMODE_STAYNOMADIC: VILLAGER
>   1967-1997 if NOEWMODE_STAYNOMADIC: KING, VILLAGER
>   1999 if NOEWMODE_STAYNOMADIC
>     2001-2006 dice: 2 chances
>     2007 {
>     2008 number_of_objects 2
>     2009 number_of_groups 999
>     2010 set_loose_grouping
>     2011 set_gaia_object_only
>     2012 temp_min_distance_group_placement 23
>     2013 avoid_forest_zone 3
>     2014 min_distance_group_placement 3
>     2015 }
>     2017-2026 create_object HUNTABLE
>     2028-2033 dice: 2 chances
>     2034 {
>     2035 number_of_objects 1
>     2036 number_of_groups 999
>     2037 set_loose_grouping
>     2038 set_gaia_object_only
>     2039 temp_min_distance_group_placement 24
>     2040 avoid_forest_zone 3
>     2041 min_distance_group_placement 3
>     2042 }
>   ... more ...
> 2087-2093 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
>
> Names that exist: NOEWMODE_STAYNOMADIC, GNRELEV_LAY_A, GNRELEV_INTENSITY_I, GNRELEV_HEIGHT02, GNR_NORMALBIRDS, GNR_HOMESTRAGGLE, GNR_FARSORIG_TYPE7, GNR_FARGORIG_TYPE7, GNR_FARSORIG_GIVE, GNR_FARGORIG_GIVE, GNR_CLASSICLURES, GNR_GIVELURES, GNR_HUNT4MODERN, GNR_GIVEHUNT, GNR_HERD22CLASSIC_B, GNR_HERD4CLASSIC_A.
>
> Actor areas that are taken: 66 (GOLD).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 1965:
```rms
if NOEWMODE_STAYNOMADIC

create_object RELIC
{

    if TINY_MAP
   number_of_objects            5
   temp_min_distance_group_placement 40
    elseif SMALL_MAP
   number_of_objects            5
   temp_min_distance_group_placement 45
    elseif MEDIUM_MAP
   number_of_objects            5
   temp_min_distance_group_placement 65
    elseif LARGE_MAP
   number_of_objects            7
   temp_min_distance_group_placement 60
    elseif HUGE_MAP
   number_of_objects            8
   temp_min_distance_group_placement 65
    else
   number_of_objects            999
   temp_min_distance_group_placement 70
    endif
   min_distance_group_placement 3
}

endif
```

---

### 320

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: On Medium it is right, but it does not change with the size of the map. Mend that.
>
> The script has 15,368 characters in 705 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-54 <LAND_GENERATION>: 3 blocks, 0 `if`
>   8 base_terrain WATER
>   10-23 create_player_lands
>   24-37 create_land
>   39-52 create_land
> 55-68 <TERRAIN_GENERATION>: 1 blocks, 0 `if`
> 69-684 <OBJECTS_GENERATION>: 28 blocks, 16 `if`
> 685-705 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: BAMBOO__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 24 to 37:
> ```rms
> create_land
> {
>   terrain_type  GRASS
>   land_percent                     1
>   base_size                        3
>   left_border                      25
>   right_border                     25
>   top_border                       25
>   bottom_border                    25
>   border_fuzziness                 15
>   clumping_factor                  11
>   other_zone_avoidance_distance    7
>   land_id                          290
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 24 to 37:
```rms
if TINY_MAP
else
create_land
{
  terrain_type  GRASS
  land_percent                     1
  base_size                        3
  left_border                      25
  right_border                     25
  top_border                       25
  bottom_border                    25
  border_fuzziness                 15
  clumping_factor                  11
  other_zone_avoidance_distance    7
  land_id                          290
}
endif
```

---

### 321

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make this fit for every map size.
>
> The script has 37,820 characters in 2,112 lines. What stands where:
> 1-10 before the first section: 0 blocks, 0 `if`
> 11-19 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 20-1584 <LAND_GENERATION>: 191 blocks, 0 `if`
> 1585-1839 <TERRAIN_GENERATION>: 14 blocks, 5 `if`
> 1840-2105 <OBJECTS_GENERATION>: 6 blocks, 4 `if`
>   ... more ...
>     1854 #define GNR_STARTGOLD744CL
>     1855 #define GNR_STARTSTONE54CL
>     1857 #define GNR_GIVEHERD_A
>     1858 #define GNR_GIVEHERD_B
>     1860 #define GNR_HERD4CLASSIC_A
>     1861 #define GNR_HERD22CLASSIC_B
>     1863 #define GNR_GIVEHUNT
>     1864 #define GNR_HUNT4MODERN
>     1866 #define GNR_GIVELURES
>     1867 #define GNR_CLASSICLURES
>     1869 #define GNR_FARGORIG_GIVE
>     1870 #define GNR_FARSORIG_GIVE
>     1872 #define GNR_FARGORIG_TYPE7
>     1873 #define GNR_FARSORIG_TYPE7
>     1875 #define GNR_HOMESTRAGGLE
>     1876 #define GNR_NORMALBIRDS
>     1878 #include_drs GeneratingObjects.inc
>     1880-1931 if 2_PLAYER_GAME / else: RELIC
>   1933 else
>     1935 #define NOEWMODE_STAYNOMADIC
>   1937 endif of EMPIRE_WARS
>   1939-1944 create_object MELKARYBA
>   1946-1955 if NOEWMODE_STAYNOMADIC: VILLAGER
>   1957-1984 if NOEWMODE_STAYNOMADIC: RELIC
>   1986-2016 if NOEWMODE_STAYNOMADIC: KING, VILLAGER
>   2018 if NOEWMODE_STAYNOMADIC
>     2020-2025 dice: 2 chances
>     2026 {
>     2027 number_of_objects 2
>     2028 number_of_groups 999
>     2029 set_loose_grouping
>     2030 set_gaia_object_only
>     2031 temp_min_distance_group_placement 23
>     2032 avoid_forest_zone 3
>     2033 min_distance_group_placement 3
>     2034 }
>     2036-2045 create_object HUNTABLE
>     2047-2052 dice: 2 chances
>     2053 {
>     2054 number_of_objects 1
>     2055 number_of_groups 999
>     2056 set_loose_grouping
>     2057 set_gaia_object_only
>     2058 temp_min_distance_group_placement 24
>     2059 avoid_forest_zone 3
>   ... more ...
> 2106-2112 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
>
> Names that exist: NOEWMODE_STAYNOMADIC, GNRELEV_LAY_A, GNRELEV_INTENSITY_I, GNRELEV_HEIGHT02, GNR_NORMALBIRDS, GNR_HOMESTRAGGLE, GNR_FARSORIG_TYPE7, GNR_FARGORIG_TYPE7, GNR_FARSORIG_GIVE, GNR_FARGORIG_GIVE, GNR_CLASSICLURES, GNR_GIVELURES, GNR_HUNT4MODERN, GNR_GIVEHUNT, GNR_HERD22CLASSIC_B, GNR_HERD4CLASSIC_A.
>
> Actor areas that are taken: 66 (GOLD).
>
> Lines 1946 to 1955:
> ```rms
> if NOEWMODE_STAYNOMADIC
>
> create_object VILLAGER
> {
>   set_place_for_every_player
>   temp_min_distance_group_placement  40
>   avoid_forest_zone 2
>   min_distance_group_placement 2
>  }
> endif
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes. `temp_min_distance_group_placement` keeps the groups of one block apart.

Instead of lines 1946 to 1955:
```rms
if NOEWMODE_STAYNOMADIC

create_object VILLAGER
{
  set_place_for_every_player
  if LUDIKRIS_MAP
  temp_min_distance_group_placement  45
  elseif TINY_MAP
  temp_min_distance_group_placement  28
  elseif SMALL_MAP
  temp_min_distance_group_placement  34
  else
  temp_min_distance_group_placement  40
  endif
  avoid_forest_zone 2
  min_distance_group_placement 2
 }

endif
```

---

### 322

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Give the players something in the field to fight for. I think of this: gold: 3; stone: 3; gold: 2 groups of 3; gold: 3.
>
> The script has 17,919 characters in 809 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-148 <LAND_GENERATION>: 2 blocks, 3 `if`
> 149-190 <TERRAIN_GENERATION>: 0 blocks, 1 `if`
> 191-789 <OBJECTS_GENERATION>: 26 blocks, 16 `if`
>   ... more ...
>   240-264 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / AVIAN_SQUAD_FOUR: HAWK, MACAW, STORMY_DOG
>   266-272 create_object DORADO
>   273-279 create_object TUNA
>   280-286 create_object SNAPPER
>   287-304 dice: 2 chances
>   306-312 create_object SHORE_FISH
>   313-319 dice: CAPTAINFINGRAND, CAPTAINFINGOOD, CAPTAINFINDECENT, CAPTAINFINBAD, CAPTAINFINOUCH
>   321-339 create_object DORADO
>   340-358 create_object TUNA
>   359-377 create_object SNAPPER
>   378-419 dice: 2 chances
>   421-427 create_object SHORE_FISH
>   428-433 create_object RELIC
>   434-437 dice: AMERICANSTYLE, EUROPEANSTYLE
>   439-447 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE and 1 more
>   449-451 if SPLITNOMAD / STANDARD_RESOURCES
>   453-468 if DEATH_MATCH / else
>   470-472 if SPLITNOMAD / STANDARD_RESOURCES
>   474-497 if DEATH_MATCH / else
>   499-501 if SPLITNOMAD / STANDARD_RESOURCES
>   503-517 if DEATH_MATCH / else
>   519-521 if SPLITNOMAD / STANDARD_RESOURCES
>   523-537 if DEATH_MATCH / else
>   539-541 if SPLITNOMAD / STANDARD_RESOURCES
>   543-555 if DEATH_MATCH / else
>   557-559 if SPLITNOMAD / STANDARD_RESOURCES
>   561-566 create_object SCOUT for every player
>   569-579 create_object FORAGE for every player
>   580-592 if LARGE_MAP: FORAGE
>   594-606 if HUGE_MAP: FORAGE
>   608-620 if GIGANTIC_MAP: FORAGE
>   626-637 create_object GOLD for every player
>   640-651 create_object GOLD for every player
>   654-666 create_object GOLD for every player
>   669-680 create_object STONE for every player
>   683-695 create_object STONE for every player
>   698-708 create_object FORAGE for every player
>   711-719 create_object SHEEP for every player
>   722-731 create_object SHEEP for every player
>   734-744 create_object DEER for every player
>   747-754 create_object BOAR for every player
>   757 #define PINE__
>   759-766 create_object PINETREE
>   769-777 create_object PINE_FOREST_TREE for every player
>   778-786 create_object PINE_FOREST_TREE for every player
> 790-809 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: PINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground.

After line 623:
```rms
/* RESOURCES FOR BONUS ISLANDS */
create_object GOLD
{
  number_of_objects          3
  number_of_groups           1
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  min_distance_group_placement  7
  max_distance_to_other_zones  0
  place_on_specific_land_id 20
}

create_object STONE
{
  number_of_objects          3
  number_of_groups           1
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  min_distance_group_placement  7
  max_distance_to_other_zones  0
  place_on_specific_land_id 20
}

create_object GOLD
{
  number_of_objects          3
  number_of_groups           2
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  min_distance_group_placement  7
  max_distance_to_other_zones  0
  place_on_specific_land_id 21
}

create_object GOLD
{
  number_of_objects          3
  number_of_groups           1
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  min_distance_group_placement  7
  max_distance_to_other_zones  0
  place_on_specific_land_id 22
}
```

---

### 323

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add loose trees. I think of this: snowpinetree: 50, at least 18 tiles from the players; snowpinetree: 50, at least 18 tiles from the players; snowpinetree: 50, at least 18 tiles from the players; snowpinetree: 50, at least 18 tiles from the players.
>
> The script has 17,042 characters in 853 lines. What stands where:
> 8-12 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 13-90 <LAND_GENERATION>: 3 blocks, 0 `if`
> 91-126 <ELEVATION_GENERATION>: 0 blocks, 1 `if`
> 127-454 <TERRAIN_GENERATION>: 18 blocks, 3 `if`
> 455-848 <OBJECTS_GENERATION>: 32 blocks, 2 `if`
>   457-463 create_object TOWN_CENTER for every player
>   465-470 create_object VILLAGER for every player
>   472-478 create_object SCOUT for every player
>   482-503 if ALPINE_MAP / ASIAN_MAP / else: MAP_REVEALER
>   505-510 create_object RELIC
>   513-520 if REGICIDE: KING
>   525-532 create_object BOAR for every player
>   535-542 create_object BOAR for every player
>   545-553 create_object SHEEP for every player
>   555-564 create_object SHEEP for every player
>   566-574 create_object MARLIN1 for every player
>   576-584 create_object MARLIN1 for every player
>   586-594 create_object MARLIN1 for every player
>   598 if ASIAN_MAP
>     600-609 create_object BAMBOO_TREE
>     611-620 create_object BAMBOO_TREE
>     622-631 create_object BAMBOO_TREE
>     633-642 create_object BAMBOO_TREE
>   643 elseif ALPINE_MAP
>   645 else
>     647-656 create_object OAKTREE
>     658-667 create_object OAKTREE
>     669-678 create_object OAKTREE
>     680-689 create_object OAKTREE
>   690 endif of ASIAN_MAP
>   692-701 create_object OAKTREE for every player
>   703-707 create_object HAWK
>   709-719 create_object SALMON
>   721-731 create_object SNAPPER
>   733-743 create_object SALMON
>   745-755 create_object SNAPPER
>   757-764 create_object SHORE_FISH
>   768 if ALPINE_MAP
>     769-780 create_object STONE
>     782-793 create_object GOLD
>   794 elseif ASIAN_MAP
>     795-806 create_object STONE
>     808-819 create_object GOLD
>   820 else
>     821-832 create_object STONE
>     834-845 create_object GOLD
>   846 endif of ALPINE_MAP
> 849-853 <CLIFF_GENERATION>: 0 blocks, 0 `if`
>
> Names that exist: ALPINE_MAP, ASIAN_MAP.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground.

After line 644:
```rms
create_object SNOWPINETREE
{
  number_of_objects          50
  set_gaia_object_only
  group_variance             1
  group_placement_radius     1
  min_distance_to_players    18
  set_scale_by_groups
  set_scale_by_size
}

create_object SNOWPINETREE
{
  number_of_objects          50
  set_gaia_object_only
  group_variance             1
  group_placement_radius     1
  min_distance_to_players    18
  set_scale_by_groups
  set_scale_by_size
}

create_object SNOWPINETREE
{
  number_of_objects          50
  set_gaia_object_only
  group_variance             1
  group_placement_radius     1
  min_distance_to_players    18
  set_scale_by_groups
  set_scale_by_size
}

create_object SNOWPINETREE
{
  number_of_objects          50
  set_gaia_object_only
  group_variance             1
  group_placement_radius     1
  min_distance_to_players    18
  set_scale_by_groups
  set_scale_by_size
}
```

---

[Next page](grow_v1_16.md)
