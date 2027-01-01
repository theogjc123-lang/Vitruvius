# For the next class: a finished map grows, piece by piece, page 29 of 34

### 589

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Reward good scouting with animals out on the map.
>
> The script has 17,910 characters in 801 lines. What stands where:
> 2-7 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 8-115 <LAND_GENERATION>: 2 blocks, 7 `if`
> 116-134 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 135-246 <TERRAIN_GENERATION>: 14 blocks, 0 `if`
> 247-258 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 259-801 <OBJECTS_GENERATION>: 37 blocks, 2 `if`
>   261 #const REED_TREE 1350
>   262-268 create_object REED_TREE
>   271-275 create_object TOWN_CENTER for every player
>   277-283 create_object VILLAGER for every player
>   285-292 create_object SCOUT for every player
>   294-302 if REGICIDE: KING
>   304-306 if EMPIRE_WARS
>   309-323 create_object DLC_ORANGEBUSH for every player
>   326-338 create_object GOLD for every player
>   341-353 create_object GOLD for every player
>   356-368 create_object GOLD for every player
>   371-383 create_object STONE for every player
>   386-398 create_object STONE for every player
>   402-411 create_object SHEEP for every player
>   412-424 create_object DLC_GOAT for every player
>   426-437 create_object GAZELLE for every player
>   439-451 create_object BOAR for every player
>   453-461 create_object WOLF for every player
>   463-471 create_object PALMTREE for every player
>   473-498 create_object RELIC
>   500-503 create_object DLC_VULTURE
>   505-519 create_object WOLF
>   521-525 create_object FISH
>   526-531 create_object SHORE_FISH
>   534-566 create_object GOLD
>   569-605 create_object STONE
>   607-619 create_object GOLD
>   621-633 create_object STONE
>   636-645 create_object DLC_ACACIATREE
>   646-655 create_object DLC_DEADTREE
>   659-676 create_object DLC_ORANGEBUSH
>   679-696 create_object GAZELLE
>   698-713 create_object BOAR
>   715-730 create_object WOLF
>   734-745 create_object PYRAMID
>   747-756 create_object MOUNTAIN_3
>   758-767 create_object MOUNTAIN_4
>   769-781 create_object DLC_BOULDER_A
>   783-791 create_object SKELETON
>   793-801 create_object CACTUS
>
> Names that exist: REED_TREE = 1350, OASIS_8, OASIS_7, OASIS_6, OASIS_5, OASIS_4, OASIS_3.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 677:
```rms
create_object DLC_GOAT {
  if TINY_MAP  number_of_groups 2
  elseif SMALL_MAP  number_of_groups 3
  elseif MEDIUM_MAP  number_of_groups 5
  elseif LARGE_MAP  number_of_groups 7
  elseif HUGE_MAP  number_of_groups 9
  elseif GIGANTIC_MAP  number_of_groups 12
  elseif LUDIKRIS_MAP  number_of_groups 16
  endif
  number_of_objects 2
  set_loose_grouping
  set_gaia_object_only
  terrain_to_place_on DIRT3
  temp_min_distance_group_placement 8
  min_distance_group_placement 2
}
```

---

### 590

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Put game into the open country.
>
> The script has 23,839 characters in 1,199 lines. What stands where:
> 4-14 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 15-30 <LAND_GENERATION>: 1 blocks, 0 `if`
> 31-203 <TERRAIN_GENERATION>: 17 blocks, 0 `if`
> 204-853 <OBJECTS_GENERATION>: 24 blocks, 4 `if`
>   ... more ...
>   223-229 create_object SCOUT for every player
>   231-254 if REGICIDE: VILLAGER, KING, CASTLE
>   256-270 create_object SHEEP for every player
>   272-292 create_object SHEEP for every player
>   294-314 create_object SHEEP for every player
>   316-344 create_object DEER for every player
>   346-371 create_object BOAR for every player
>   373-398 create_object BOAR for every player
>   400 if LR_GOLDENHILL
>     402-414 create_object GOLD for every player
>     416-428 create_object STONE for every player
>     430-439 create_object GOLD
>     441-450 create_object STONE
>     452-461 create_object RELIC
>   463 else
>     467-506 create_object GOLD for every player
>     510-581 create_object GOLD
>     585-621 create_object STONE for every player
>     625-674 create_object STONE
>     676-695 if LR_ATLANTEANRELICS / else: RELIC
>   697 endif of LR_GOLDENHILL
>   701-725 create_object FORAGE for every player
>   728-736 create_object OAKTREE for every player
>   738-746 create_object OAKTREE for every player
>   748-761 if LR_MEATBALLS: OAKTREE
>   765-772 create_object DORADO
>   773 create_object TUNA
>   774 number_of_objects 19
>   775 set_scaling_to_map_size
>   776 set_gaia_object_only
>   777 max_distance_to_other_zones 4
>   778 min_distance_group_placement 4
>   779 }
>   780-789 create_object SNAPPER
>   790 number_of_objects 6
>   791 set_scaling_to_map_size
>   792 set_gaia_object_only
>   793 min_distance_group_placement 10
>   794 max_distance_to_other_zones 7
>   795 }
>   797-803 create_object SHORE_FISH
>   807-812 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE, AVIAN_SQUAD_FOUR
>   813 #const STORMY_DOG 862
>   814-846 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / AVIAN_SQUAD_FOUR: HAWK, MACAW, STORMY_DOG
>   852 if LR_GOLDENHILL
> 854-864 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 865-879 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 880-909 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 910-967 <ELEVATION_GENERATION>: 1 blocks, 1 `if`
> 968-988 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 989-1001 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 1002-1026 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 1027-1049 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 1050-1065 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 1066-1088 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 1089-1111 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 1112-1155 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 1156-1178 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 1179-1199 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: STORMY_DOG = 862, AVIAN_SQUAD_FOUR, AVIAN_SQUAD_THREE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_ONE, LR_LANDOFLAKES.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground.

After line 726:
```rms
if LR_BORDERDISPUTE

if TINY_MAP
create_object BOAR
{
     number_of_objects 4
     set_gaia_object_only
terrain_to_place_on LEAVES
}
endif
if SMALL_MAP
create_object BOAR
{
     number_of_objects 6
     set_gaia_object_only
terrain_to_place_on LEAVES
}
endif
if MEDIUM_MAP
create_object BOAR
{
     number_of_objects 8
     set_gaia_object_only
terrain_to_place_on LEAVES
}
endif
if LARGE_MAP
create_object BOAR
{
     number_of_objects 12
     set_gaia_object_only
terrain_to_place_on LEAVES
}
endif
if HUGE_MAP
create_object BOAR
{
     number_of_objects 16
     set_gaia_object_only
terrain_to_place_on LEAVES
}
endif
if GIGANTIC_MAP
create_object BOAR
{
     number_of_objects 16
     set_gaia_object_only
terrain_to_place_on LEAVES
}
endif

endif
```

---

### 591

> **They ask:** Make the ground more varied. I think of this: grass snow, 100 percent in 1000 clumps.
>
> > *[Map of 12,262 characters, whole in the lesson itself.]*

**Vitruvius:** Right below the line `<TERRAIN_GENERATION>`, put this in:

```rms
create_terrain GRASS_SNOW
{
  base_terrain WATER
  land_percent 100
  number_of_clumps 1000
  height_limits 1 7
}
```

Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`. I have read it, not played it.

---

### 592

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add hills, so that high ground counts.
>
> The script has 238,567 characters in 5,423 lines. What stands where:
> 1-139 before the first section: 0 blocks, 1 `if`
> 140-188 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 189-192 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 193-2190 <TERRAIN_GENERATION>: 825 blocks, 14 `if`
> 2191-5423 <OBJECTS_GENERATION>: 96 blocks, 3 `if`
>
> Names that exist: XIANGNING_PLACEHOLDER = 60, SOUTHERN_PLACEHOLDER = 41, KOREA_PLACEHOLDER = 42, CHINA_PLACEHOLDER = 0, MONGOLIA_PLACEHOLDER = 11, AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_TYPE_UNRESTRICTED, SALTWATER_CAA_A = 2500, SALTWATER_COUNT = 1024, FRESHWATER_CAA_A = 2502, FRESHWATER_ZONE_DISTANCE = 2, FRESHWATER_COUNT = 1024, LUREABLE_DISTANCE = 12, HUNTABLE_SMALL_GROUPS = 1.
>
> Actor areas that are taken: 1001 (FORAGE_BUSH), 11001 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1021 (STONE), 11021 (PLACEHOLDER_GENERIC), 1030 (WILD_CHICKEN_BLACK), 1035 (HERDABLE_B), 1045 (HUNTABLE_B), 1050 (LUREABLE_B), 180 (TIGER), 190 (TREE_PINE), 1190 (PLACEHOLDER_GENERIC), 8000 (SEA_ROCKS_A).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 187:
```rms
<ELEVATION_GENERATION>
  create_elevation 3
  {
    enable_balanced_elevation
    base_terrain MONGOLIA_PLACEHOLDER

    number_of_tiles 1536
    number_of_clumps 48
  }

  create_elevation 3
  {
    enable_balanced_elevation
    base_terrain CHINA_PLACEHOLDER

    number_of_tiles 512
    number_of_clumps 42
  }

  create_elevation 3
  {
    enable_balanced_elevation
    base_terrain KOREA_PLACEHOLDER

    number_of_tiles 256
    number_of_clumps 20
  }

  create_elevation 3
  {
    enable_balanced_elevation
    base_terrain SOUTHERN_PLACEHOLDER

    number_of_tiles 512
    number_of_clumps 42
  }

  create_elevation 3
  {
    enable_balanced_elevation
    base_terrain XIANGNING_PLACEHOLDER

    number_of_tiles 256
    number_of_clumps 16
  }
```

---

### 593

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Connect the players.
>
> The script has 23,574 characters in 990 lines. What stands where:
> 1-112 before the first section: 0 blocks, 4 `if`
> 113-124 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 125-496 <LAND_GENERATION>: 21 blocks, 1 `if`
> 497-569 <TERRAIN_GENERATION>: 11 blocks, 0 `if`
> 570-990 <OBJECTS_GENERATION>: 29 blocks, 2 `if`
>
> Names that exist: LAND_BASE_TILE = 9, FOREST_PATCH = 10, BASE_FOREST = 10, USE_RANDOM_PLACEMENT, Team2_first, Team1_first, Left-Right, Up-Down, UpLeft-LowRight, LowLeft-UpRight, 4v3or4v4, 3v2or3v3, 2v2, 1v1, USE_DIRECT_PLACEMENT, TERTIARY_LAND_PATCH = 3.
>
> Actor areas that are taken: 11 (FORAGE), 2001 (GOLD), 2002 (GOLD), 2003 (GOLD), 2004 (STONE), 2005 (STONE).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 567:
```rms
<CONNECTION_GENERATION>
create_connect_all_players_land
{
  replace_terrain  BASE_FOREST LAND_BASE_TILE
  replace_terrain  FOREST_PATCH LAND_BASE_TILE
  terrain_cost  BASE_FOREST 10
  terrain_cost  FOREST_PATCH 10
    terrain_size  BASE_FOREST  6 0
  terrain_size  FOREST_PATCH 6 0
}
```

---

### 594

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Look at `if 2_PLAYER_GAME / 3_PLAYER_GAME / 4_PLAYER_GAME / 5_PLAYER_GAME / 6_PLAYER_GAME / ...`. It is made for one number of players only. Make it fit for the others.
>
> The script has 55,211 characters in 2,672 lines. What stands where:
> 1-34 before the first section: 0 blocks, 1 `if`
> 35-39 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 40-305 <LAND_GENERATION>: 3 blocks, 5 `if`
> 306-2028 <TERRAIN_GENERATION>: 221 blocks, 2 `if`
>   ... more ...
>     402-407 create_terrain LAYER_C
>     408-413 create_terrain LAYER_C
>     414-419 create_terrain LAYER_C
>     420-425 create_terrain LAYER_C
>   427 endif of PH_FROZEN
>   429-435 create_terrain VODA
>   437-443 create_terrain VODA
>   445-451 create_terrain VODA
>   453-459 create_terrain VODA
>   461-467 create_terrain VODA
>   469-475 create_terrain VODA
>   477-483 create_terrain LAYER_B
>   485-491 create_terrain LAYER_B
>   493-499 create_terrain LAYER_B
>   501-507 create_terrain LAYER_B
>   509-515 create_terrain LAYER_B
>   517-523 create_terrain LAYER_B
>   525-531 create_terrain LAYER_B
>   533-539 create_terrain LAYER_B
>   541 #include_drs F_ColorCorrection.inc
>   543 #define WMASK_VODA
>   544 #include_drs F_WaterMasking.inc
>   546-549 if MEDIUM_MAP
>   551-563 if ISL_MIDISLANDSWOOD: WOODIES
>   565 if ISL_PERPLAYERFOREST2
>     567-572 create_terrain LAYER_C
>     574-581 create_terrain WOODIES
>     583-588 create_terrain LAYER_A
>     590-595 create_terrain LAYER_A
>     597-602 create_terrain LAYER_C
>     604-611 create_terrain WOODIES
>     613-618 create_terrain LAYER_A
>     620-625 create_terrain LAYER_A
>   627 elseif ISL_PERPLAYERFOREST3
>     629-634 create_terrain LAYER_C
>     636-643 create_terrain WOODIES
>     645-650 create_terrain LAYER_A
>     652-657 create_terrain LAYER_A
>     659-664 create_terrain LAYER_C
>     666-673 create_terrain WOODIES
>     675-680 create_terrain LAYER_A
>     682-687 create_terrain LAYER_A
>     689-694 create_terrain LAYER_C
>     696-703 create_terrain WOODIES
>     705-710 create_terrain LAYER_A
>   ... more ...
> 2029-2672 <OBJECTS_GENERATION>: 2 blocks, 12 `if`
>
> Names that exist: ISL_MIDISLANDSWOOD, ISL_PERPLAYERFOREST4, GNR_FARS_CLASSIC, GNR_FARG_CLASSIC, GNR_FARSMODERN_GIVE, GNR_FARGMODERN_GIVE, GNR_MAP15STRAGGLE, GNR_MAPSTRAGGLE, GNR_STANDARDFISH, GNR_NORMALBIRDS, GNR_HOMESTRAGGLE, GNR_CLASSICLURES, GNR_GIVELURES, GNR_HUNTABLE_AVOID_BERRIES, GNR_HUNT3OR4CLASSIC, GNR_GIVEHUNT.
>
> Actor areas that are taken: 63 (STONE), 61 (GOLD), 62 (GOLD), 64 (STONE).
>
> Lines 546 to 549:
> ```rms
> if MEDIUM_MAP
>     #define ISL_PERPLAYERFOREST4
>     #define ISL_MIDISLANDSWOOD
> endif
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the numbers of players in order and takes the first that is true. For four players nothing changes.

Instead of lines 546 to 549:
```rms
if 2_PLAYER_GAME
  if TINY_MAP
    #define ISL_PERPLAYERFOREST2
    #define ISL_MIDISLANDSWOOD
  endif
elseif 3_PLAYER_GAME
  if SMALL_MAP
    #define ISL_PERPLAYERFOREST3
    #define ISL_MIDISLANDSWOOD
  endif
elseif 4_PLAYER_GAME
  if MEDIUM_MAP
    #define ISL_PERPLAYERFOREST4
    #define ISL_MIDISLANDSWOOD
  endif
elseif 5_PLAYER_GAME
  if LARGE_MAP
    #define ISL_PERPLAYERFOREST5
    #define ISL_MIDISLANDSWOOD
  endif
elseif 6_PLAYER_GAME
  if LARGE_MAP
    #define ISL_PERPLAYERFOREST6
    #define ISL_MIDISLANDSWOOD
  endif
elseif 7_PLAYER_GAME
  if HUGE_MAP
    #define ISL_PERPLAYERFOREST7
    #define ISL_MIDISLANDSWOOD
  endif
elseif 8_PLAYER_GAME
  if HUGE_MAP
    #define ISL_PERPLAYERFOREST8
    #define ISL_MIDISLANDSWOOD
  elseif GIGANTIC_MAP
    #define ISL_PERPLAYERFOREST8
    #define ISL_MIDISLANDSWOOD
  elseif LUDIKRIS_MAP
    #define ISL_PERPLAYERFOREST8B
    #define ISL_MIDISLANDSWOOD
  endif
endif
```

---

### 595

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make the ground more varied. I think of this: spawn terrain, 100 percent in 512 clumps; spawn terrain, 100 percent in 512 clumps; spawn terrain, 100 percent in 512 clumps; spawn terrain, 100 percent in 512 clumps; spawn terrain, 100 percent in 512 clumps.
>
> The script has 44,013 characters in 1,276 lines. What stands where:
> 1-69 before the first section: 0 blocks, 2 `if`
> 70-88 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 89-234 <LAND_GENERATION>: 1 blocks, 9 `if`
> 235-244 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 245-248 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 249-376 <TERRAIN_GENERATION>: 25 blocks, 0 `if`
>   250 #include_drs includes/colour.inc
>   251 color_correction COLOUR_MOOD
>   253-260 create_terrain SNOW_STRONG
>   262-270 create_terrain SNOW_STRONG
>   272-280 create_terrain SNOW
>   282-290 create_terrain SNOW_LIGHT
>   292 create_terrain SPAWN_TERRAIN
>   293 create_terrain SPAWN_TERRAIN
>   294 create_terrain SPAWN_TERRAIN
>   295 create_terrain SPAWN_TERRAIN
>   297-305 create_terrain SPAWN_TERRAIN
>   307-315 create_terrain SPAWN_TERRAIN
>   317-324 create_terrain MOUNTAIN_FOREST
>   326-333 create_terrain SPAWN_FOREST
>   335-343 create_terrain BASE_TERRAIN
>   345-353 create_terrain SPAWN_BLEND_A
>   355-363 create_terrain SPAWN_BLEND_B
>   365 create_terrain SNOW_STRONG
>   366 create_terrain SNOW_STRONG
>   367 create_terrain SNOW_STRONG
>   368 create_terrain SNOW_STRONG
>   369 create_terrain SNOW_STRONG
>   370 create_terrain SNOW_STRONG
>   371 create_terrain SNOW_STRONG
>   372 create_terrain SNOW_STRONG
>   374 create_terrain SPAWN_TERRAIN
>   375 create_terrain SPAWN_TERRAIN
> 377-393 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 394-1276 <OBJECTS_GENERATION>: 23 blocks, 4 `if`
>
> Names that exist: SPAWN_TERRAIN = 0, SPAWN_FOREST = 20, AESTHETICS, EXTRA_STUFF, RELIC_TYPE_UNRESTRICTED, PREDATOR_GROUPS = 0, STONE_SECONDARY, STONE_PRIMARY, GOLD_TERTIARY, GOLD_SECONDARY, GOLD_PRIMARY, FORAGE_BUSH_PRIMARY, CAPTURE_RANDOM, REGICIDE_SAFE, RESOURCE_RESTRICTION = 2, RESOURCE_SPACING_FAR = 20.
>
> Actor areas that are taken: 7001 (PLACEHOLDER_GENERIC), 7002 (PLACEHOLDER_GENERIC), 1000 (FORAGE_BUSH), 11000 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1011 (GOLD), 11011 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1021 (STONE), 11021 (PLACEHOLDER_GENERIC), 1035 (HERDABLE_B), 1040 (HUNTABLE_SMALL_B), 1045 (HUNTABLE_B), 1050 (LUREABLE_B).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

After line 374:
```rms
  create_terrain SPAWN_TERRAIN { base_terrain SPAWN_FOREST land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
  create_terrain SPAWN_TERRAIN { base_terrain SPAWN_FOREST land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
  create_terrain SPAWN_TERRAIN { base_terrain SPAWN_FOREST land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
  create_terrain SPAWN_TERRAIN { base_terrain SPAWN_FOREST land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
  create_terrain SPAWN_TERRAIN { base_terrain SPAWN_FOREST land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
  create_terrain SPAWN_TERRAIN { base_terrain SPAWN_FOREST land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
```

---

### 596

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: There is too little forest. Add more.
>
> The script has 19,338 characters in 843 lines. What stands where:
> 1-48 before the first section: 0 blocks, 3 `if`
> 49-65 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 66-107 <LAND_GENERATION>: 0 blocks, 1 `if`
> 108-134 <ELEVATION_GENERATION>: 0 blocks, 1 `if`
> 135-152 <CLIFF_GENERATION>: 0 blocks, 1 `if`
> 153-277 <TERRAIN_GENERATION>: 13 blocks, 1 `if`
>   156-160 create_terrain DESERT
>   162 if ECL_STYLE
>     164-171 create_terrain LEAVES
>     173-178 create_terrain PALM_DESERT
>     180-188 create_terrain LEAVES
>     190-195 create_terrain PALM_DESERT
>     197-205 create_terrain LEAVES
>     207-212 create_terrain PALM_DESERT
>     214-219 create_terrain PALM_DESERT
>     222-230 create_terrain PALM_DESERT
>   233 endif of ECL_STYLE
>   236-240 create_terrain BEACH
>   241-245 create_terrain BEACH
>   246-250 create_terrain BEACH
>   253-260 create_terrain DIRT
>   263-275 if DE_AVAILABLE: DLC_DESERTGRAVEL
> 278-289 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 290-843 <OBJECTS_GENERATION>: 28 blocks, 8 `if`
>
> Names that exist: DIRT_FOUNDATION = 27, ECL_STYLE, ATTR_LINE_OF_SIGHT = 1, SET_ATTRIBUTE = 0, MASKING_UNIT = 127, DLC_DESERTGRAVEL = 102, GRASS_CLIFFS = 16, BIRD_TYPE = 96, BERRY_TYPE = 59, SHEEP_TYPE = 594, CONQUERORS_CD, USERPATCH_1.4, USERPATCH_1.5, HD_EDITION_BASE, HD_EDITION_DLC, WOLOLOKINGDOMS.
>
> Actor areas that are taken: 1 (VILLAGER).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`. `set_avoid_player_start_areas` keeps it away from the towns.

After line 261:
```rms
/* Places trees surrounding the cliffs. */
create_terrain PALM_DESERT {
  base_terrain DIRT_FOUNDATION
  if ECL_STYLE  land_percent 23
  else       land_percent 30
  endif
  number_of_clumps 40
  set_scale_by_groups
  spacing_to_other_terrain_types 0
  set_avoid_player_start_areas
}

create_terrain PALM_DESERT {
  base_terrain DIRT_FOUNDATION
  if ECL_STYLE  land_percent 23
  else       land_percent 30
  endif
  number_of_clumps 40
  set_scale_by_groups
  spacing_to_other_terrain_types 0
  set_avoid_player_start_areas
}
```

---

### 597

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make the sky alive. I think of this: falcon: 1.
>
> The script has 23,783 characters in 996 lines. What stands where:
> 1-112 before the first section: 0 blocks, 4 `if`
> 113-124 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 125-496 <LAND_GENERATION>: 21 blocks, 1 `if`
> 497-567 <TERRAIN_GENERATION>: 11 blocks, 0 `if`
> 568-579 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 580-996 <OBJECTS_GENERATION>: 28 blocks, 2 `if`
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
>   788-797 create_object BOAR for every player
>   799-814 create_object DEER for every player
>   817-825 create_object STRAGGLER_A for every player
>   826-834 create_object STRAGGLER_B for every player
>   836-843 create_object STRAGGLER_A for every player
>   845-852 create_object STRAGGLER_B for every player
>   857-866 create_object FORAGE
>   869-905 create_object GOLD
>   908-944 create_object STONE
>   946-954 create_object WOLF
>   956-969 create_object WOLF
>   971-976 create_object STRAGGLER_A
>   978-983 create_object STRAGGLER_B
>   985-988 create_object HAWK
>   989-992 create_object DLC_STORK
>   993-996 create_object DLC_VULTURE
>
> Names that exist: FALCON = 1056, USE_RANDOM_PLACEMENT, Team2_first, Team1_first, Left-Right, Up-Down, UpLeft-LowRight, LowLeft-UpRight, 4v3or4v4, 3v2or3v3, 2v2, 1v1, USE_DIRECT_PLACEMENT, TERTIARY_LAND_PATCH = 3, SECONDARY_LAND_PATCH = 9, PRIMARY_LAND_PATCH = 6.
>
> Actor areas that are taken: 11 (FORAGE), 2001 (GOLD), 2002 (GOLD), 2003 (GOLD), 2004 (STONE), 2005 (STONE).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_scaling_to_map_size` makes the number grow with the map.

After line 996:
```rms
create_object FALCON {
   number_of_objects 1
   set_scaling_to_map_size
}
```

---

### 598

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Every builder needs a little wood at hand. Add single trees.
>
> The script has 7,260 characters in 412 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-9 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 10-42 <LAND_GENERATION>: 2 blocks, 0 `if`
> 43-95 <TERRAIN_GENERATION>: 5 blocks, 0 `if`
> 96-114 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 115-412 <OBJECTS_GENERATION>: 14 blocks, 2 `if`
>   116-122 create_object TOWN_CENTER for every player
>   124-129 create_object VILLAGER for every player
>   131-137 create_object SCOUT for every player
>   138-160 if REGICIDE: VILLAGER, KING, CASTLE
>   162-167 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE, WHAT_IS_THAT
>   169-218 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / WHAT_IS_THAT: HAWK, MACAW, STORMY_DOG
>   220-224 dice: RELICCOOL, RELICFEW, RELICBAD
>   226-256 create_object RELIC
>   260-269 create_object SHEEP for every player
>   271-280 create_object SHEEP for every player
>   282-291 create_object SHEEP for every player
>   293-302 create_object DEER for every player
>   304-313 create_object BOAR for every player
>   315-325 create_object GOLD
>   327-337 create_object STONE
>   339-342 dice: CAPTAINFINBAD, CAPTAINFINOUCH
>   344-356 create_object DORADO
>   357-369 create_object TUNA
>   370-382 create_object SNAPPER
>   383-412 dice: 2 chances
>
> Names that exist: CAPTAINFINOUCH, CAPTAINFINBAD, RELICBAD, RELICFEW, RELICCOOL, STORMY_DOG = 862, WHAT_IS_THAT, AVIAN_SQUAD_THREE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_ONE, SEIZE_THE_HUMP.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

After line 338:
```rms
create_object PINETREE
{
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 5
  min_distance_group_placement 2
}

create_object PINETREE
{
  number_of_objects 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
  min_distance_group_placement 2
}
```

---

### 599

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: With infinite resources nobody needs the part with gold. Take it away there, but only there.
>
> The script has 197,321 characters in 6,948 lines. What stands where:
> 1-1920 before the first section: 0 blocks, 75 `if`
> 1921-2241 <PLAYER_SETUP>: 0 blocks, 7 `if`
> 2242-2295 <LAND_GENERATION>: 3 blocks, 0 `if`
> 2296-2326 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 2327-2361 <CLIFF_GENERATION>: 0 blocks, 1 `if`
> 2362-3084 <TERRAIN_GENERATION>: 79 blocks, 1 `if`
> 3085-6948 <OBJECTS_GENERATION>: 128 blocks, 68 `if`
>   ... more ...
>         5298 max_distance_to_other_zones 2
>         5299 avoid_forest_zone 4
>         5300 avoid_cliff_zone 2
>         5301 min_distance_to_map_edge 4
>         5303 actor_area 4000
>         5304 actor_area_radius 1
>         5306 avoid_actor_area 30
>         5307 avoid_actor_area 40
>         5308 avoid_actor_area 70
>         5309 avoid_actor_area 700
>         5310 avoid_actor_area 802
>         5311 avoid_actor_area 812
>         5312 avoid_actor_area 822
>         5313 avoid_actor_area 902
>         5314 avoid_actor_area 912
>         5316 avoid_actor_area 5000
>         5318-5322 if EMPIRE_WARS_MODE / else
>         5323 }
>       5324 endif of DEATH_MATCH
>     5325 endif of NOMAD_START
>     5327-5357 if DEATH_MATCH / else: O_STRAGGLER
>     5359-5403 if LEGACY_RELICS: RELIC
>     5405-5422 create_object GOLD
>     5424-5438 create_object PH_GENERIC_ON
>     5440-5450 create_object NERITIC_A
>     5452-5463 create_object NERITIC_A
>     5465-5479 create_object PH_WATER_ON
>     5481-5497 create_object PH_WATER_ON
>     5499-5513 create_object TREE_REEDS
>     5515-5531 create_object TREE_REEDS
>     5533 #define EXTRA_STUFF
>     5534 if EXTRA_STUFF
>       5535 if EMPIRE_WARS_MODE
>         5537-5540 dice: LM_A, LF_A
>         5542-5550 if CENTRALISE_OBJECT / else: LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF
>         5551 {
>         5552 set_place_for_every_player
>         5553 min_distance_to_players 1
>         5554 actor_area_to_place_in 2000
>         5556 actor_area 1000
>         5557 actor_area_radius 0
>         5559 avoid_actor_area 1000
>         5560 avoid_actor_area 5102
>         5561 avoid_actor_area 5103
>         5563-5570 if CENTRALISE_OBJECT / else
>   ... more ...
>
> Names that exist: PH_GENERIC_ON = 600, ISLAND_TERRAIN = 41, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF.
>
> Actor areas that are taken: 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1300 (HOUSE), 1310 (BARRACKS), 1320 (BLACKSMITH), 502 (TREE_PALM), 503 (BOULDER_A), 504 (PH_WATER_ON), 505 (PH_COMPOSITE_ON), 101 (RELIC).
>
> Lines 5405 to 5438:
> ```rms
> create_object GOLD
>       {
>         place_on_specific_land_id 420
>         number_of_objects 2
>         number_of_groups 2
>         set_tight_grouping
>         group_placement_radius 1
>         max_distance_to_players 10
>         set_circular_placement
>         set_scaling_to_player_number
>         temp_min_distance_group_placement 6
>
>         actor_area 110
>         actor_area_radius 1
>
>         avoid_actor_area 500 /* Pyramids */
>         avoid_actor_area 501 /* Pyramids */
>       }
>
>       create_object PH_GENERIC_ON
>       {
>         second_object STONE
>         number_of_objects 1024
>         temp_min_distance_group_placement 2
>         terrain_to_place_on ISLAND_TERRAIN
>
>         min_distance_group_placement 1
>         max_distance_to_other_zones 0
>         avoid_forest_zone 0
>         avoid_cliff_zone 1
>
>         actor_area 120
>         actor_area_radius 12
>       }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** There is no word for "not", so the first half after `if INFINITE_RESOURCES` stays empty, and `else` serves every other game. They stay as they were. `temp_min_distance_group_placement` keeps the groups of one block apart.

Instead of lines 5405 to 5438:
```rms
    if INFINITE_RESOURCES
    else
      create_object GOLD
      {
        place_on_specific_land_id 420
        number_of_objects 2
        number_of_groups 2
        set_tight_grouping
        group_placement_radius 1
        max_distance_to_players 10
        set_circular_placement
        set_scaling_to_player_number
        temp_min_distance_group_placement 6

        actor_area 110
        actor_area_radius 1

        avoid_actor_area 500 /* Pyramids */
        avoid_actor_area 501 /* Pyramids */
      }

      create_object PH_GENERIC_ON
      {
        second_object STONE
        number_of_objects 1024
        temp_min_distance_group_placement 2
        terrain_to_place_on ISLAND_TERRAIN

        min_distance_group_placement 1
        max_distance_to_other_zones 0
        avoid_forest_zone 0
        avoid_cliff_zone 1

        actor_area 120
        actor_area_radius 12
      }
    endif
```

---

### 600

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add patches of other ground. I think of this: base blend d, 4 percent in 18 clumps; base blend a, 2 percent in 24 clumps; base blend b, 2 percent in 18 clumps; base blend c, 1 percent in 16 clumps; base blend d, 1 percent in 18 clumps.
>
> The script has 34,464 characters in 721 lines. What stands where:
> 1-76 before the first section: 0 blocks, 2 `if`
> 77-93 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 94-228 <LAND_GENERATION>: 57 blocks, 2 `if`
> 229-238 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 239-242 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 243-389 <TERRAIN_GENERATION>: 14 blocks, 0 `if`
>   244 #include_drs includes/colour.inc
>   245 color_correction COLOUR_MOOD
>   247-254 create_terrain HILL_FOREST
>   256-263 create_terrain BASE_TERRAIN
>   265-273 create_terrain HILL_TERRAIN
>   275-283 create_terrain HILL_FOREST
>   285-296 create_terrain BASE_FOREST
>   298-310 create_terrain BLOCK_TERRAIN
>   312-321 create_terrain BASE_TERRAIN_VARIATION_A
>   323-332 create_terrain BASE_TERRAIN_VARIATION_B
>   334-341 create_terrain BASE_BLEND_A
>   343-351 create_terrain BASE_BLEND_B
>   353-360 create_terrain BASE_BLEND_C
>   363-370 create_terrain BASE_BLEND_C
>   372-379 create_terrain BASE_BLEND_D
>   381-388 create_terrain HILL_TERRAIN
> 390-406 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 407-721 <OBJECTS_GENERATION>: 12 blocks, 6 `if`
>
> Names that exist: BASE_BLEND_D = 100, BASE_BLEND_C = 12, BASE_BLEND_B = 9, BASE_BLEND_A = 0, BASE_TERRAIN_VARIATION_B = 123, BASE_TERRAIN_VARIATION_A = 122, BASE_TERRAIN = 0, AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_TYPE_UNRESTRICTED, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 0, HUNTABLE_SMALL_PLACEMENT_ID = 10205, HUNTABLE_SMALL_TIGHT_GROUPING, HUNTABLE_SMALL_GROUPS = 1.
>
> Actor areas that are taken: 7000 (ROCK_A), 7001 (PLACEHOLDER_GENERIC), 1500 (RELIC).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

After line 361:
```rms
  create_terrain BASE_BLEND_D
  {
    base_terrain BASE_TERRAIN_VARIATION_A
    land_percent 4
    number_of_clumps 18
    set_scale_by_groups
    terrain_mask 1
  }

  create_terrain BASE_BLEND_A
  {
    base_terrain BASE_TERRAIN_VARIATION_B
    land_percent 2
    number_of_clumps 24
    set_scale_by_groups
    terrain_mask 1
  }

  create_terrain BASE_BLEND_B
  {
    base_terrain BASE_TERRAIN_VARIATION_B
    land_percent 2
    number_of_clumps 18
    clumping_factor -10
    set_scale_by_groups
    terrain_mask 1
  }

  create_terrain BASE_BLEND_C
  {
    base_terrain BASE_TERRAIN_VARIATION_B
    land_percent 1
    number_of_clumps 16
    set_scale_by_groups
    terrain_mask 1
  }

  create_terrain BASE_BLEND_D
  {
    base_terrain BASE_TERRAIN_VARIATION_B
    land_percent 1
    number_of_clumps 18
    set_scale_by_groups
    terrain_mask 1
  }

  create_terrain BASE_BLEND_B
  {
    base_terrain BASE_TERRAIN
    land_percent 12
    number_of_clumps 18
    clumping_factor -10
    set_scale_by_groups
    terrain_mask 1
  }
```

---

### 601

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: It always looks the same. Let the game choose between several looks.
>
> The script has 15,237 characters in 758 lines. What stands where:
> 2-4 <PLAYER_SETUP>: 0 blocks, 0 `if`
>   3 random_placement #define GIGA_PACK10 #define SHELLSHOCKED
> 5-24 <LAND_GENERATION>: 1 blocks, 0 `if`
>   6 base_terrain BEACH
>   8-22 create_player_lands
> 25-122 <TERRAIN_GENERATION>: 12 blocks, 0 `if`
> 123-758 <OBJECTS_GENERATION>: 26 blocks, 16 `if`
>
> Names that exist: PINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 8 to 22:
> ```rms
> create_player_lands
> {
>   terrain_type GRASS
>   land_percent 40
>   base_size 14
>   set_zone_randomly
>
>   left_border 4
>   right_border 4
>   top_border 4
>   bottom_border 4
>   border_fuzziness 7
>   other_zone_avoidance_distance 7
>
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The dice are thrown once, at the top. Every place below asks for the same name, so the ground and the woods always belong together.

After line 3:
```rms
start_random
percent_chance 50 #define SHIFTAA
percent_chance 50 #define SHIFTYY
end_random
```

Instead of lines 8 to 22:
```rms
create_player_lands
{
  terrain_type GRASS
  land_percent 40
  base_size 14
if SHIFTAA
  set_zone_randomly
elseif SHIFTYY
set_zone_by_team
endif

  left_border 4
  right_border 4
  top_border 4
  bottom_border 4
  border_fuzziness 7
if SHIFTAA
  other_zone_avoidance_distance 7
elseif SHIFTYY
  other_zone_avoidance_distance 14
endif

}
```

---

### 602

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: On Medium it is right, but it does not change with the size of the map. Mend that.
>
> The script has 204,418 characters in 7,106 lines. What stands where:
> 1-1940 before the first section: 0 blocks, 75 `if`
> 1941-2253 <PLAYER_SETUP>: 0 blocks, 7 `if`
> 2254-2308 <LAND_GENERATION>: 3 blocks, 0 `if`
> 2309-2339 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 2340-2374 <CLIFF_GENERATION>: 0 blocks, 1 `if`
> 2375-2963 <TERRAIN_GENERATION>: 61 blocks, 1 `if`
> 2964-2975 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 2976-7106 <OBJECTS_GENERATION>: 132 blocks, 64 `if`
>   2977 if TERRAIN_DEBUGGING
>   2978 else
>     2979 if PRELIMINARIES
>       2980-2988 create_object PH_GENERIC_OFF
>       2990-2999 create_object PH_GENERIC_OFF
>       3001-3010 create_object PH_GENERIC_OFF
>       3012-3021 create_object PH_GENERIC_OFF
>       3023-3034 create_object PH_GENERIC_OFF
>       3036 if COLLAPSE
>         3037-3046 create_object PH_GENERIC_OFF for every player
>         3048-3057 create_object PH_GENERIC_OFF for every player
>         3059-3068 create_object PH_GENERIC_OFF for every player
>         3070-3079 create_object PH_GENERIC_OFF for every player
>         3081-3090 create_object PH_GENERIC_OFF for every player
>         3092-3101 create_object PH_GENERIC_OFF for every player
>         3103-3112 create_object PH_GENERIC_OFF for every player
>         3114-3123 create_object PH_GENERIC_OFF for every player
>         3125-3134 create_object PH_GENERIC_OFF for every player
>         3136-3145 create_object PH_GENERIC_OFF for every player
>         3147-3156 create_object PH_GENERIC_OFF for every player
>         3158-3167 create_object PH_GENERIC_OFF for every player
>         3169-3178 create_object PH_GENERIC_OFF for every player
>         3180-3189 create_object PH_GENERIC_OFF for every player
>         3191-3200 create_object PH_GENERIC_OFF for every player
>         3202-3211 create_object PH_GENERIC_OFF for every player
>         3213-3222 create_object PH_GENERIC_OFF for every player
>         3224-3233 create_object PH_GENERIC_OFF for every player
>         3235-3244 create_object PH_GENERIC_OFF for every player
>         3246-3255 create_object PH_GENERIC_OFF for every player
>         3257-3266 create_object PH_GENERIC_OFF for every player
>         3268-3277 create_object PH_GENERIC_OFF for every player
>         3279-3288 create_object PH_GENERIC_OFF for every player
>         3290-3299 create_object PH_GENERIC_OFF for every player
>         3301-3310 create_object PH_GENERIC_OFF for every player
>         3312-3321 create_object PH_GENERIC_OFF for every player
>         3323-3332 create_object PH_GENERIC_OFF for every player
>         3334-3343 create_object PH_GENERIC_OFF for every player
>         3345-3354 create_object PH_GENERIC_OFF for every player
>         3356-3365 create_object PH_GENERIC_OFF for every player
>         3367-3376 create_object PH_GENERIC_OFF for every player
>         3378-3387 create_object PH_GENERIC_OFF for every player
>         3389-3398 create_object PH_GENERIC_OFF for every player
>         3400-3409 create_object PH_GENERIC_OFF for every player
>         3411-3420 create_object PH_GENERIC_OFF for every player
>         3422-3431 create_object PH_GENERIC_OFF for every player
>   ... more ...
>
> Names that exist: PH_GENERIC_OFF = 649, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF, LIMIT_GENERATION.
>
> Actor areas that are taken: 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1300 (HOUSE), 1310 (BARRACKS), 1320 (BLACKSMITH), 500 (PH_LAND_ON), 501 (WELL), 502 (BARRELS), 503 (PH_WATER_ON), 101 (RELIC).
>
> Lines 2980 to 2988:
> ```rms
> create_object PH_GENERIC_OFF /* Avoid Front Generation */
>       {
>         min_distance_to_players 0
>         max_distance_to_players 0
>         place_on_specific_land_id 420
>
>         actor_area 5030
>           actor_area_radius 59
>       }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 2980 to 2988:
```rms
      create_object PH_GENERIC_OFF /* Avoid Front Generation */
      {
        min_distance_to_players 0
        max_distance_to_players 0
        place_on_specific_land_id 420

        actor_area 5030

        if TINY_MAP
          actor_area_radius 41
        elseif SMALL_MAP
          actor_area_radius 49
        elseif MEDIUM_MAP
          actor_area_radius 59
        elseif LARGE_MAP
          actor_area_radius 73
        elseif HUGE_MAP
          actor_area_radius 82
        elseif GIGANTIC_MAP
          actor_area_radius 91
        elseif LUDIKRIS_MAP
          if CLOSE_PROXIMITY
            actor_area_radius 192
          else
            actor_area_radius 0
          endif
        endif
      }
```

---

### 603

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: I want relics on this map, out in the open.
>
> The script has 28,585 characters in 1,013 lines. What stands where:
> 1-9 before the first section: 0 blocks, 0 `if`
> 10-217 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 218-327 <LAND_GENERATION>: 9 blocks, 0 `if`
> 328-337 <TERRAIN_GENERATION>: 1 blocks, 0 `if`
> 338-464 <CONNECTION_GENERATION>: 7 blocks, 0 `if`
> 465-1013 <OBJECTS_GENERATION>: 49 blocks, 2 `if`
>   467-470 create_object TOWN_CENTER for every player
>   473-479 create_object VILLAGER for every player
>   481-487 create_object SCOUT for every player
>   489-512 if REGICIDE: KING, VILLAGER, CASTLE
>   514-523 create_object SHEEP for every player
>   525-530 create_object FARM for every player
>   532-540 create_object HOUSE for every player
>   543-562 create_object GOLD for every player
>   565-582 create_object STONE for every player
>   584-612 create_object DLC_PIG for every player
>   614-645 create_object DEER for every player
>   647-657 create_object BOAR for every player
>   660-672 create_object FORAGE
>   674-683 create_object DEER
>   685-694 create_object WOLF
>   698-703 create_object MAP_REVEALER for every player
>   705-717 if KING_OT_HILL / else: MONUMENT
>   719-725 create_object LONG_SWORDSMAN
>   728-737 create_object SPAWN_MONASTERY
>   738-745 create_object SPAWN_MARKET_C
>   746-753 create_object SPAWN_TRADE_WORKSHOP
>   754-761 create_object SPAWN_FORTRESS_CASTLE
>   762-769 create_object SPAWN_UNIVERSITY
>   770-777 create_object SPAWN_SIEGE_WORKSHOP
>   778-785 create_object SPAWN_BLACKSMITH
>   786-793 create_object SPAWN_BARRACKS_C
>   794-801 create_object SPAWN_STABLE_C
>   804-811 create_object SPAWN_TRADE_WORKSHOP
>   812-819 create_object SPAWN_BLACKSMITH_F
>   820-827 create_object SPAWN_STABLE_F
>   828-835 create_object SPAWN_BARRACKS_F
>   836-843 create_object SPAWN_ARCHERY_RANGE
>   846-854 create_object SPAWN_MARKET
>   855-863 create_object SPAWN_BARRACKS
>   864-872 create_object SPAWN_STABLE
>   874-882 create_object FOLWARK
>   883-891 create_object SPAWN_MILL_F
>   892-900 create_object SPAWN_MILL
>   904-911 create_object SPAWN_HOUSE_C
>   912-919 create_object SPAWN_HOUSE_F
>   920-927 create_object SPAWN_GUARD_TOWER
>   929-935 create_object SPAWN_HOUSE_F
>   936-944 create_object SPAWN_WATCH_TOWER
>   946-954 create_object SPAWN_HOUSE_F
>   955-963 create_object SPAWN_HOUSE
>   ... more ...
>
> Names that exist: RUBBLE_OUTPOST = 1405, SPAWN_OUTPOST = 1700, RUBBLE_WATCH_TOWER = 1436, SPAWN_WATCH_TOWER = 1696, RUBBLE_GUARD_TOWER = 1437, SPAWN_GUARD_TOWER = 1695, RUBBLE_MILL = 1404, SPAWN_MILL = 1694, RUBBLE_MILL_F = 1411, SPAWN_MILL_F = 1693, RUBBLE_FOLWARK = 1528, SPAWN_FOLWARK = 1654, FOLWARK = 1734, RUBBLE_BARRACKS = 1402, SPAWN_BARRACKS = 1645, RUBBLE_ARCHERY_RANGE = 1415.
>
> Actor areas that are taken: 87 (GOLD), 89 (STONE), 2 (SPAWN_MONASTERY).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

After line 737:
```rms
create_object RELIC {
  set_place_for_every_player
  find_closest
  set_gaia_object_only
  actor_area_to_place_in 2
  min_distance_group_placement 1
}
```

---

### 604

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Give every player something to hunt. I think of this: deer: 4 for every player, at least 14 tiles from the players; boar: 1 for every player, at least 8 tiles from the players; boar: 1 for every player, at least 8 tiles from the players.
>
> The script has 16,559 characters in 859 lines. What stands where:
> 38-42 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 43-80 <LAND_GENERATION>: 3 blocks, 0 `if`
> 81-121 <TERRAIN_GENERATION>: 5 blocks, 0 `if`
> 122-859 <OBJECTS_GENERATION>: 28 blocks, 17 `if`
>   ... more ...
>   131-136 create_object VILLAGER for every player
>   138-144 create_object SCOUT for every player
>   145-167 if REGICIDE: VILLAGER, KING, CASTLE
>   169-173 dice: RELICCOOL, RELICFEW, RELICBAD
>   175-205 create_object RELIC
>   206-211 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE, WHAT_IS_THAT
>   213-262 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / WHAT_IS_THAT: HAWK, MACAW, STORMY_DOG
>   264-271 create_object BOAR for every player
>   272-284 if DEATH_MATCH / else
>   288-321 create_object FORAGE for every player
>   322-333 if DEATH_MATCH / else
>   337-361 create_object GOLD for every player
>   365-389 create_object GOLD for every player
>   391-415 create_object GOLD for every player
>   416-427 if DEATH_MATCH / else
>   431-455 create_object STONE for every player
>   459-482 create_object STONE for every player
>   486-494 create_object OAKTREE for every player
>   495-503 create_object OAKTREE for every player
>   505-514 create_object SHEEP for every player
>   516-525 create_object SHEEP for every player
>   527-536 create_object SHEEP for every player
>   541-552 create_object GOLD for every player
>   556-567 create_object GOLD for every player
>   571-582 create_object GOLD for every player
>   586-597 create_object STONE for every player
>   601-612 create_object STONE for every player
>   615-625 create_object FORAGE for every player
>   626-637 if TINY_MAP: GOLD
>   639-650 if SMALL_MAP: GOLD
>   652-664 if MEDIUM_MAP: GOLD
>   666-678 if LARGE_MAP: GOLD
>   680-692 if HUGE_MAP: GOLD
>   694-706 if GIGANTIC_MAP: GOLD
>   708-720 if TINY_MAP: STONE
>   722-734 if SMALL_MAP: STONE
>   736-748 if MEDIUM_MAP: STONE
>   750-762 if LARGE_MAP: STONE
>   764-776 if HUGE_MAP: STONE
>   778-790 if GIGANTIC_MAP: STONE
>   792-800 create_object WOLF for every player
>   802-812 create_object WOLF
>   814-820 create_object SHORE_FISH
>   822-829 create_object DORADO
>   830-837 create_object TUNA
>   ... more ...
>
> Names that exist: RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONELIKESHIT, RANOUTOFGOLDDAMMIT, GOLDALMOSTGONE, GOLDTOOLITTLE, GOLDNOTSOGOOD, GOLDGOOD, GOLDENOUGH, GOLDLIKESHIT, APPLESTERRIBLE, APPLESBAD.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

After line 537:
```rms
create_object DEER
{
  number_of_objects 4
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 25
}

create_object BOAR
{
  number_of_objects 1
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 8
  max_distance_to_players 16
}

create_object BOAR
{
  number_of_objects 1
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 8
  max_distance_to_players 16
}
```

---

### 605

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Give Antiquity Mode its own version of the part with stone, oysters, gold.
>
> The script has 55,470 characters in 2,679 lines. What stands where:
> 1-34 before the first section: 0 blocks, 1 `if`
> 35-39 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 40-305 <LAND_GENERATION>: 3 blocks, 5 `if`
> 306-2066 <TERRAIN_GENERATION>: 221 blocks, 2 `if`
> 2067-2679 <OBJECTS_GENERATION>: 2 blocks, 12 `if`
>   2069 #define GNR_NORMALTC
>   2070 #define GNR_STARTVILLS
>   2071 #define GNR_CLASSICSCOUT
>   2073 #define GNR_GIVERELICS
>   2075-2081 if TINY_MAP / else
>   2083 #define GNR_REGICIDECLASSIC
>   2084 #define GNR_6KER
>   2086 #define GNR_STARTINGGOLD
>   2088 #define GNR_STARTGOLD7M
>   2091 #define GNR_SPLITSTARTGOLDS
>   2092 #define GNR_SPLITSTARTSTONES
>   2096 #define GNR_GIVEHERD_A
>   2097 #define GNR_GIVEHERD_B
>   2098 #define GNR_HERD4CLASSIC_A
>   2099 #define GNR_HERD22CLASSIC_B
>   2101 #define GNR_HERDBDIST_CL
>   2103 #define GNR_GIVEHUNT
>   2105 #define GNR_HUNT3OR4CLASSIC
>   2106 #define GNR_HUNTABLE_AVOID_BERRIES
>   2108 #define GNR_GIVELURES
>   2109 #define GNR_CLASSICLURES
>   2111 #define GNR_HOMESTRAGGLE
>   2113 #define GNR_NORMALBIRDS
>   2115 #define GNR_STANDARDFISH
>   2117 #define GNR_MAPSTRAGGLE
>   2118 #define GNR_MAP15STRAGGLE
>   2120-2128 if LUDIKRIS_MAP
>   2130 #include_drs GeneratingObjects.inc
>   2134-2176 if INFINITE_RESOURCES / else: STONE
>   2180-2225 if INFINITE_RESOURCES / else: GOLD
>   2229-2275 if INFINITE_RESOURCES / else: GOLD
>   2279 if INFINITE_RESOURCES
>   2280 else
>     2282-2325 create_object STONE for every player
>     2327-2370 create_object STONE for every player
>   2372 endif of INFINITE_RESOURCES
>   2377-2386 if TINY_MAP: RELIC
>   2388-2408 if INFINITE_RESOURCES / else: GOLD, STONE
>   2411-2447 if MEDIUM_MAP: GOLD, STONE
>   2450-2496 if LARGE_MAP: GOLD, STONE
>   2499-2555 if HUGE_MAP: GOLD, STONE
>   2558-2614 if GIGANTIC_MAP: GOLD, STONE
>   2617-2677 if LUDIKRIS_MAP: GOLD, STONE
>
> Names that exist: GNR_FARS_CLASSIC, GNR_FARG_CLASSIC, GNR_FARSMODERN_GIVE, GNR_FARGMODERN_GIVE, GNR_MAP15STRAGGLE, GNR_MAPSTRAGGLE, GNR_STANDARDFISH, GNR_NORMALBIRDS, GNR_HOMESTRAGGLE, GNR_CLASSICLURES, GNR_GIVELURES, GNR_HUNTABLE_AVOID_BERRIES, GNR_HUNT3OR4CLASSIC, GNR_GIVEHUNT, GNR_HERDBDIST_CL, GNR_HERD22CLASSIC_B.
>
> Actor areas that are taken: 63 (STONE), 61 (GOLD), 62 (GOLD), 64 (STONE).
>
> Lines 2388 to 2408:
> ```rms
> if INFINITE_RESOURCES
> else
> create_object GOLD
> {
>   number_of_groups           2
>   number_of_objects          3
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   place_on_specific_land_id 20
> }
>
> create_object STONE
> {
>   number_of_objects          2
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   place_on_specific_land_id 23
> }
> endif
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** What stands after `if ANTIQUITY_MODE` counts in that mode, and what stands after `else` in all other games. They stay as they were. `set_place_for_every_player` gives the same to each player.

Instead of lines 2388 to 2408:
```rms
if INFINITE_RESOURCES
else
if ANTIQUITY_MODE
create_object STONE
{
  number_of_objects          2
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  place_on_specific_land_id 23
}

create_object OYSTERS
{
  number_of_objects          2
  set_place_for_every_player
  number_of_groups 3
  min_distance_group_placement 9
  set_gaia_object_only
  find_closest_to_map_center
}
create_object OYSTERS
{
  number_of_objects          2
  set_place_for_every_player
  set_gaia_object_only
  set_tight_grouping
  find_closest
  terrain_to_place_on BEACH
  ignore_terrain_restrictions
}
else
create_object GOLD
{
  number_of_groups           2
  number_of_objects          3
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  place_on_specific_land_id 20
}

create_object STONE
{
  number_of_objects          2
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  place_on_specific_land_id 23
}
endif
endif
```

---

### 606

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add hills, so that high ground counts.
>
> The script has 15,764 characters in 775 lines. What stands where:
> 2-9 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 10-28 <LAND_GENERATION>: 2 blocks, 0 `if`
> 29-83 <TERRAIN_GENERATION>: 7 blocks, 0 `if`
> 84-767 <OBJECTS_GENERATION>: 26 blocks, 28 `if`
> 768-775 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: FOREST__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 27:
```rms
<ELEVATION_GENERATION>
create_elevation 2
{
  base_terrain GRASS3
  number_of_tiles 1250
  number_of_clumps 24
  set_scale_by_groups
}
```

---

### 607

> **They ask:** Give the players something in the field to fight for.
>
> > *[Map of 9,868 characters, whole in the lesson itself.]*

**Vitruvius:** After the block `create_object GRAVE`, put this in:

```rms
create_object GOLD
{
  number_of_objects 5
  number_of_groups 100
  set_tight_grouping
  set_scaling_to_map_size
  min_distance_group_placement 15
  temp_min_distance_group_placement 30
  terrain_to_place_on GRASS
}
create_object STONE
{
  number_of_objects 4
  number_of_groups 100
  set_tight_grouping
  set_scaling_to_map_size
  min_distance_group_placement 15
  temp_min_distance_group_placement 30
  terrain_to_place_on GRASS
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart. I have read it, not played it.

---

[Next page](grow_v1_30.md)
