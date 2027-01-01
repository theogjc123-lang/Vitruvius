# For the next class: a finished map grows, piece by piece, page 5 of 34

### 82

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make the ground prettier with small things.
>
> The script has 187,324 characters in 11,964 lines. What stands where:
> 1-43 before the first section: 0 blocks, 0 `if`
> 44-87 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 88-11119 <LAND_GENERATION>: 1574 blocks, 0 `if`
> 11120-11128 <ELEVATION_GENERATION>: 5 blocks, 0 `if`
> 11129-11283 <TERRAIN_GENERATION>: 138 blocks, 0 `if`
> 11284-11294 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 11295-11964 <OBJECTS_GENERATION>: 37 blocks, 12 `if`
>   ... more ...
>     11664 place_on_forest_zone
>     11665 actor_area 2
>     11666 actor_area_radius 0
>     11667 avoid_actor_area 2
>     11668 }
>     11669-11671 if EQUALITY_B / else: LUMBERJACK_MALE, LUMBERJACK_FEMALE
>     11672 {
>     11673 set_place_for_every_player
>     11674 actor_area_to_place_in 11
>     11675 place_on_forest_zone
>     11676 actor_area 2
>     11677 actor_area_radius 0
>     11678 avoid_actor_area 2
>     11679 }
>     11680-11682 if EQUALITY_C / else: LUMBERJACK_MALE, LUMBERJACK_FEMALE
>     11683 {
>     11684 set_place_for_every_player
>     11685 actor_area_to_place_in 11
>     11686 place_on_forest_zone
>     11687 actor_area 2
>     11688 actor_area_radius 0
>     11689 avoid_actor_area 2
>     11690 min_distance_group_placement 3
>     11691 }
>     11693-11708 create_object HOUSE for every player
>   11709 endif of EW_DARK
>   11711-11722 if EW_DARK / else: DLC_PIG
>   11724-11727 dice: FRONT_FORAGE, FRONT_GOLD
>   11730-11746 create_object FORAGE for every player
>   11749-11765 create_object GOLD for every player
>   11768-11785 create_object GOLD for every player
>   11788-11803 create_object GOLD for every player
>   11806-11814 create_object DLC_DEADTREE for every player
>   11816-11825 create_object DLC_DEADTREE for every player
>   11827-11853 create_object RELIC
>   11855-11865 create_object DEER
>   11867-11879 create_object ONGRID_PLACEHOLDER
>   11882-11911 create_object GOLD
>   11913-11922 create_object WOLF
>   11925-11935 create_object DLC_DEADTREE
>   11936-11946 create_object OAKTREE
>   11949-11952 create_object FALCON
>   11953-11956 create_object HAWK
>   11957-11960 create_object DLC_VULTURE
>   11961-11964 create_object DLC_STORK
>
> Names that exist: FARM_DEAD = 8, FRONT_GOLD, FRONT_FORAGE, EQUALITY_C, EQUALITY_B, EQUALITY_A, GRASS_PATCH_GREEN = 301, EW_DEFAULT, EW_POST, EW_IMPERIAL, EW_CASTLE, EW_FEUDAL, EW_DARK, EW_REVEALER = 851, LUMBERJACK_MALE = 123, LUMBERJACK_FEMALE = 218.
>
> Actor areas that are taken: 6013 (PH_NEUTRAL_OFF), 6022 (PH_NEUTRAL_OFF), 6040 (PH_NEUTRAL_OFF), 5100 (PH_NEUTRAL_OFF), 5101 (PH_NEUTRAL_OFF), 5103 (PH_NEUTRAL_OFF), 5104 (PH_NEUTRAL_OFF), 20 (PH_NEUTRAL_OFF), 1113 (HERDABLE_A), 21 (HERDABLE_B), 30 (BOAR), 2 (PH_PLAYER_OFF), 11 (S_STRAGGLER), 1300 (HOUSE), 87 (GOLD), 88 (GOLD).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 11935:
```rms
create_object DLC_AFRICANBUSH {
  number_of_objects 10
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 9
  set_circular_placement
  min_distance_group_placement 1
  temp_min_distance_group_placement 12
  avoid_forest_zone 1
  terrain_to_place_on DIRT3
  layer_to_place_on FARM_DEAD
}
create_object DLC_AFRICANBUSH {
  number_of_objects 10
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 9
  set_circular_placement
  min_distance_group_placement 1
  temp_min_distance_group_placement 12
  avoid_forest_zone 1
  terrain_to_place_on DIRT3
  layer_to_place_on DIRT2
}
```

---

### 83

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The open ground is too bare. Scatter single trees. I think of this: felled tree: 8.
>
> The script has 44,672 characters in 1,298 lines. What stands where:
> 1-81 before the first section: 0 blocks, 2 `if`
> 82-121 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 122-158 <LAND_GENERATION>: 17 blocks, 0 `if`
> 159-170 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 171-174 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 175-436 <TERRAIN_GENERATION>: 43 blocks, 0 `if`
> 437-1298 <OBJECTS_GENERATION>: 16 blocks, 5 `if`
>   ... more ...
>     474 #include_drs includes/town_centres.inc
>     475 #include_drs includes/villagers.inc
>     476 #include_drs includes/scouts.inc
>     477 #include_drs includes/walls.inc
>     479 #include_drs includes/defend_wonder.inc
>     480 #include_drs includes/regicide.inc
>     481 #include_drs includes/capture_relic.inc
>     483-527 if NOMAD_START / else
>     529 if INFINITE_RESOURCES
>     530 else
>       531-602 create_object FORAGE_BUSH
>       604-614 create_object PLACEHOLDER_GENERIC for every player
>       616-682 create_object GOLD
>       684-694 create_object PLACEHOLDER_GENERIC for every player
>       696-762 create_object STONE
>       764-774 create_object PLACEHOLDER_GENERIC for every player
>       776-849 create_object HUNTABLE_SMALL_B
>       851-930 create_object FURBEARER_B
>       932-1011 create_object FURBEARER_B
>       1013-1078 create_object FURBEARER_B
>     1079 endif of INFINITE_RESOURCES
>     1081-1085 if DEATH_MATCH / else
>     1087 #include_drs includes/neritic.inc
>     1088 #include_drs includes/oysters.inc
>     1090 #const FRESHWATER_COUNT 0
>     1092 #include_drs includes/aquatic_freshwater.inc
>     1094 #const SALTWATER_COUNT 0
>     1096 #include_drs includes/aquatic_saltwater.inc
>     1098-1105 if DEATH_MATCH / else
>     1107-1152 create_object RELIC
>     1154 #include_drs includes/remote_resources.inc
>     1156 #define EXTRA_STUFF
>     1157 if EXTRA_STUFF
>       1158-1202 if EMPIRE_WARS_MODE / ESCALATION_MODE: LAZY_MALE, LAZY_FEMALE
>       1204 #define AESTHETICS
>       1205 if AESTHETICS
>         1206 #include_drs includes/birds.inc
>         1208-1218 create_object STUMP
>         1220-1237 create_object STUMP
>         1240-1257 create_object PLANT_BUSH
>         1259-1276 create_object PLANT_FLOWERS
>         1278-1295 create_object PLANT_SHRUB
>       1296 endif of AESTHETICS
>     1297 endif of EXTRA_STUFF
>   1298 endif of TERRAIN_DEBUGGING
>
> Names that exist: MIDDLE_TERRAIN = 5, AESTHETICS, EMPIRE_WARS_BUILDINGS_IGNORE, EMPIRE_WARS_WOOD_IGNORE, EMPIRE_WARS_GOLD_IGNORE, EMPIRE_WARS_FOOD_IGNORE, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, STRAGGLER_GROUPS = 32, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 0, HUNTABLE_SMALL_PLACEMENT_ID = 10205, HUNTABLE_SMALL_TIGHT_GROUPING, HUNTABLE_SMALL_GROUPS = 1, HUNTABLE_SMALL_COUNT = 6, HERDABLE_STARTING_COUNT_FOUR.
>
> Actor areas that are taken: 7000 (PLACEHOLDER_GENERIC), 1000 (FORAGE_BUSH), 11000 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1040 (HUNTABLE_SMALL_B), 1060 (FURBEARER_B), 1061 (FURBEARER_B), 1062 (FURBEARER_B), 1500 (RELIC), 8001 (STUMP), 8002 (STUMP), 8004 (PLANT_BUSH).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 1238:
```rms
        create_object FELLED_TREE
        {
          number_of_objects 8
          temp_min_distance_group_placement 1
          place_on_forest_zone
          terrain_to_place_on MIDDLE_TERRAIN

          actor_area 8003
          actor_area_radius 1

          avoid_actor_area 8000 /* Chicken Corpse */
          avoid_actor_area 8001 /* Stumps */
          avoid_actor_area 8003 /* Felled Tree */
        }
```

---

### 84

> **They ask:** We also want to play Regicide on it. Add what is missing.
>
> ```rms
> /* =================================================================================================== */
> <PLAYER_SETUP>
> grouped_by_team
> ai_info_map_type CUSTOM 0 1 0
> behavior_version 1
>
> #const TREE_STUMP 415
> effect_amount SET_ATTRIBUTE TREE_STUMP ATTR_DEAD_ID 413 /* snow pine tree */
>
> <LAND_GENERATION>
> base_terrain GRASS
> create_player_lands
> {
>     terrain_type GRASS
>     number_of_tiles 100
>   base_size 22
>   circle_radius 40 0
> }
>
> <TERRAIN_GENERATION>
> create_terrain FOREST
> {
>   base_terrain GRASS
>   land_percent 100
>   number_of_clumps 9320
>   set_avoid_player_start_areas
> }
>
> create_terrain LEAVES
> {
>   base_terrain GRASS
>   land_percent 100
>   number_of_clumps 9320
>   spacing_to_other_terrain_types 4
> }
>
> create_terrain FOREST
> {
>   base_terrain GRASS
>   land_percent 100
>   number_of_clumps 9320
> }
>
> <OBJECTS_GENERATION>
>
> create_object TOWN_CENTER
> {
>   set_place_for_every_player
>   max_distance_to_players 0
> }
>
> create_object VILLAGER
> {
>   set_place_for_every_player
>   find_closest
> }
>
> ```

**Vitruvius:** After the block `create_object VILLAGER`, put this in:

```rms
if REGICIDE
create_object KING
{
  set_place_for_every_player
  find_closest
}
endif
```

All of it stands in `if REGICIDE`, so every other game stays as it was. `set_place_for_every_player` gives the same to each player. I have read it, not played it.

---

### 85

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The players have too little gold or stone at home. Help them, all alike. I think of this: gold: 7 for every player, at least 12 tiles from the players; gold: 4 for every player, at least 18 tiles from the players; gold: 4 for every player, at least 25 tiles from the players; stone: 5 for every player, at least 14 tiles from the players; stone: 4 for every player, at least 20 tiles from the players.
>
> The script has 18,214 characters in 902 lines. What stands where:
> 2-11 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 12-159 <LAND_GENERATION>: 6 blocks, 0 `if`
> 160-265 <TERRAIN_GENERATION>: 11 blocks, 0 `if`
> 266-282 <ELEVATION_GENERATION>: 1 blocks, 1 `if`
> 283-902 <OBJECTS_GENERATION>: 22 blocks, 28 `if`
>   ... more ...
>   398-404 create_object SHORE_FISH
>   405-410 create_object RELIC
>   411-414 dice: AMERICANSTYLE, EUROPEANSTYLE
>   416-424 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE and 1 more
>   426-428 if SPLITNOMAD / STANDARD_RESOURCES
>   430-445 if DEATH_MATCH / else
>   447-449 if SPLITNOMAD / STANDARD_RESOURCES
>   451-474 if DEATH_MATCH / else
>   476-478 if SPLITNOMAD / STANDARD_RESOURCES
>   480-494 if DEATH_MATCH / else
>   496-498 if SPLITNOMAD / STANDARD_RESOURCES
>   500-514 if DEATH_MATCH / else
>   516-518 if SPLITNOMAD / STANDARD_RESOURCES
>   520-532 if DEATH_MATCH / else
>   534-536 if SPLITNOMAD / STANDARD_RESOURCES
>   538-543 create_object SCOUT for every player
>   545-554 create_object SHEEP for every player
>   556-565 create_object SHEEP for every player
>   567-576 create_object SHEEP for every player
>   578-587 create_object DEER for every player
>   589-598 create_object BOAR for every player
>   600-609 create_object BOAR for every player
>   612-622 create_object FORAGE for every player
>   623-634 if TINY_MAP: GOLD
>   636-647 if SMALL_MAP: GOLD
>   649-661 if MEDIUM_MAP: GOLD
>   663-675 if LARGE_MAP: GOLD
>   677-689 if HUGE_MAP: GOLD
>   691-703 if GIGANTIC_MAP: GOLD
>   705-717 if TINY_MAP: STONE
>   719-731 if SMALL_MAP: STONE
>   733-745 if MEDIUM_MAP: STONE
>   747-759 if LARGE_MAP: STONE
>   761-773 if HUGE_MAP: STONE
>   775-787 if GIGANTIC_MAP: STONE
>   789-801 if LARGE_MAP: FORAGE
>   803-815 if HUGE_MAP: FORAGE
>   817-829 if GIGANTIC_MAP: FORAGE
>   833-841 create_object SALMON
>   843-851 create_object SNAPPER
>   853-861 create_object SALMON
>   863-871 create_object SNAPPER
>   873-879 create_object SHORE_FISH
>   882 #define PINE__
>   885-893 create_object PINE_FOREST_TREE for every player
>   ... more ...
>
> Names that exist: PINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

After line 609:
```rms
/* NEAR GOLD */
create_object GOLD
{
  number_of_objects          7
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    12
  max_distance_to_players    16
  min_distance_group_placement  7
  max_distance_to_other_zones  7
}

/* MEDIUM GOLD */
create_object GOLD
{
  number_of_objects          4
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    18
  max_distance_to_players    26
  min_distance_group_placement  7
  max_distance_to_other_zones  7
}
/* FAR GOLD */
create_object GOLD
{
  number_of_objects          4
  number_of_groups           1
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players       25
  max_distance_to_players       35
  min_distance_group_placement  7
  max_distance_to_other_zones  7
}

/* NEAR STONE */
create_object STONE
{
  number_of_objects          5
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    14
  max_distance_to_players    18
  min_distance_group_placement  7
  max_distance_to_other_zones  7
}

/* FAR STONE */
create_object STONE
{
  number_of_objects          4
  number_of_groups           1
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players       20
  max_distance_to_players       26
  min_distance_group_placement  7
  max_distance_to_other_zones  7
}
```

---

### 86

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Look at `create_land`. Make this fit for every map size.
>
> The script has 80,286 characters in 2,843 lines. What stands where:
> 1-309 before the first section: 0 blocks, 3 `if`
> 310-332 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 333-972 <LAND_GENERATION>: 8 blocks, 5 `if`
>   334 base_terrain WATER_SHALLOW
>   336-341 dice: EAST_GENERATION, SOUTH_GENERATION, WEST_GENERATION, NORTH_GENERATION
>   343-387 if 1_PLAYER_GAME / 2_PLAYER_GAME / 3_PLAYER_GAME / 4_PLAYER_GAME / 5_PLAYER_GAME / ...
>   389 #const SPAWN_TILES 260
>   390 #const SPAWN_BASE 5
>   391 #const SPAWN_AVOIDANCE 2
>   393-400 create_land
>   402-433 create_land
>   435-466 create_land
>   468-483 create_land
>   485 if ONE_GENERATION
>     486-578 create_land
>   579 endif of ONE_GENERATION
>   581 if TWO_GENERATION
>     582-664 create_land
>   665 endif of TWO_GENERATION
>   667 if THREE_GENERATION
>     668-740 create_land
>   741 endif of THREE_GENERATION
>   743 if FOUR_GENERATION
>     744-806 create_land
>   807 endif of FOUR_GENERATION
>   809-863 if FIVE_GENERATION
>   865-909 if SIX_GENERATION
>   911-945 if SEVEN_GENERATION
>   947-971 if EIGHT_GENERATION
> 973-982 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 983-986 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 987-1821 <TERRAIN_GENERATION>: 79 blocks, 2 `if`
> 1822-2843 <OBJECTS_GENERATION>: 25 blocks, 3 `if`
>
> Names that exist: NORTH_GENERATION, WEST_GENERATION, SOUTH_GENERATION, EAST_GENERATION, BASE_TERRAIN = 12, AESTHETICS, EXTRA_STUFF, RELIC_SPACING = 32, RELIC_TYPE_SCATTER, SALTWATER_SPACING = 8, CAPTURE_RANDOM, CAPTURE_ACTOR_AREA_RADIUS = 16, CAPTURE_ZONE_DISTANCE = 8, CAPTURE_DISTANCE = 18, REGICIDE_SAFE, VILLAGER_DISTANCE = 0.
>
> Actor areas that are taken: 21 (VILLAGER), 40 (HUT_A), 60 (STRAGGLER_SPAWN), 1000 (FORAGE_BUSH), 11000 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1035 (HERDABLE_B), 1045 (HUNTABLE_B), 1050 (LUREABLE_B), 1060 (FURBEARER_B), 1100 (PREDATOR_A).
>
> Lines 468 to 483:
> ```rms
> create_land
>   {
>     terrain_type BASE_TERRAIN
>     land_percent 0
>       base_size 44
> if EAST_GENERATION
>       land_position 15 15
> elseif SOUTH_GENERATION
>       land_position 85 15
> elseif WEST_GENERATION
>       land_position 85 85
> elseif NORTH_GENERATION
>       land_position 15 85
> endif
>
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 468 to 483:
```rms
  create_land
  {
    terrain_type BASE_TERRAIN
    land_percent 0

    if MAPSIZE_MINI
      base_size 24
    elseif MAPSIZE_TINY
      base_size 30
    elseif MAPSIZE_SMALL
      base_size 38
    elseif MAPSIZE_MEDIUM
      base_size 44
    elseif MAPSIZE_NORMAL
      base_size 54
    elseif MAPSIZE_LARGE
      base_size 62
    elseif MAPSIZE_HUGE
      base_size 70
    elseif MAPSIZE_GIANT
      base_size 74
    elseif MAPSIZE_MASSIVE
      base_size 80
    elseif MAPSIZE_ENORMOUS
      base_size 86
    elseif MAPSIZE_COLOSSAL
      base_size 92
    elseif MAPSIZE_INCREDIBLE
      base_size 106
    elseif MAPSIZE_MONSTROUS
      base_size 118
    elseif MAPSIZE_LUDICROUS
      base_size 138
    endif

    if EAST_GENERATION
      land_position 15 15
    elseif SOUTH_GENERATION
      land_position 85 15
    elseif WEST_GENERATION
      land_position 85 85
    elseif NORTH_GENERATION
      land_position 15 85
    endif
  }
```

---

### 87

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: It is flat as a table. Add hills.
>
> The script has 81,239 characters in 2,165 lines. What stands where:
> 1-287 before the first section: 0 blocks, 2 `if`
> 288-304 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 305-522 <LAND_GENERATION>: 130 blocks, 2 `if`
> 523-526 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 527-1462 <TERRAIN_GENERATION>: 108 blocks, 0 `if`
> 1463-2165 <OBJECTS_GENERATION>: 16 blocks, 13 `if`
>
> Names that exist: CIRCLE_TERRAIN = 19, MIDDLE_EDGE = 5, BASE_TERRAIN = 100, AESTHETICS, LIMITED_LUMBER_CAMPS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_TYPE_UNRESTRICTED, STRAGGLER_GROUPS = 16, LUREABLE_SPACING = 12, LUREABLE_DISTANCE = 12, HUNTABLE_SMALL_CAA_A = 7000, HUNTABLE_CAA_A = 7000, HUNTABLE_SMALL_DISTANCE = 12, HUNTABLE_SMALL_GROUPS = 1, HUNTABLE_SMALL_COUNT = 8.
>
> Actor areas that are taken: 7000 (PLACEHOLDER_GENERIC), 7001 (PLACEHOLDER_GENERIC), 1000 (FORAGE_BUSH), 11000 (PLACEHOLDER_GENERIC), 1045 (HUNTABLE_B), 1500 (RELIC), 8000 (PAGODA_B), 8001 (RUGS), 8002 (BARRELS), 8004 (PLANT_WEEDS), 8003 (ROCK), 0 (STUMP).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 521:
```rms
<ELEVATION_GENERATION>
  create_elevation 1
  {
    enable_balanced_elevation
    base_terrain MIDDLE_EDGE

    #const MIDDLE_ELEVATION_TILES 64
    #const MIDDLE_ELEVATION_CLUMPS 16

    number_of_tiles (MIDDLE_ELEVATION_TILES * MAPSCALE_AREA)
    number_of_clumps (MIDDLE_ELEVATION_CLUMPS * MAPSCALE_AREA)
  }

  create_elevation 5
  {
    enable_balanced_elevation
    base_terrain BASE_TERRAIN

    #const OUTSIDE_ELEVATION_TILES 256
    #const OUTSIDE_ELEVATION_CLUMPS 16

    number_of_tiles (OUTSIDE_ELEVATION_TILES * MAPSCALE_AREA)
    number_of_clumps (OUTSIDE_ELEVATION_CLUMPS * MAPSCALE_AREA)
  }

  create_elevation 3
  {
    enable_balanced_elevation
    base_terrain CIRCLE_TERRAIN

    #const FOREST_ELEVATION_TILES 128
    #const FOREST_ELEVATION_CLUMPS 64

    number_of_tiles (FOREST_ELEVATION_TILES * MAPSCALE_AREA)
    number_of_clumps (FOREST_ELEVATION_CLUMPS * MAPSCALE_AREA)
  }
```

---

### 88

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make this fit for every map size.
>
> The script has 143,679 characters in 7,562 lines. What stands where:
> 3-29 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 30-2504 <LAND_GENERATION>: 110 blocks, 4 `if`
>   ... more ...
>   960 elseif 7_PLAYER_GAME
>     962-970 dice: BRSTART_A, BRSTART_B, BRSTART_C, BRSTART_D, BRSTART_E, BRSTART_F and 1 more
>     972-1011 create_land
>     1013-1052 create_land
>     1054-1093 create_land
>     1095-1134 create_land
>     1136-1175 create_land
>     1177-1216 create_land
>     1218-1257 create_land
>   1259 elseif 8_PLAYER_GAME
>     1261-1270 dice: BRSTART_A, BRSTART_B, BRSTART_C, BRSTART_D, BRSTART_E, BRSTART_F and 2 more
>     1272-1313 create_land
>     1315-1356 create_land
>     1358-1399 create_land
>     1401-1442 create_land
>     1444-1485 create_land
>     1487-1528 create_land
>     1530-1571 create_land
>     1573-1614 create_land
>   1616 else
>     1618-1642 create_player_lands
>   1644 endif of 2_PLAYER_GAME
>   1646-1654 create_land
>   1656-1672 create_land
>   1678 #const TEREN_A 12
>   1679 #const TEREN_B 25
>   1680 #const TEREN_C 12
>   1681 #const TEREN_D 25
>   1682 #const TEREN_E 5
>   1684 if MAPSIZE_TINY
>     1686-1694 create_land
>     1696-1704 create_land
>     1706-1714 create_land
>     1716-1724 create_land
>     1726-1734 create_land
>     1736-1744 create_land
>     1746-1754 create_land
>     1756-1764 create_land
>     1766-1774 create_land
>     1776-1784 create_land
>     1786-1794 create_land
>     1796-1804 create_land
>     1806-1814 create_land
>     1816-1824 create_land
>     1826-1834 create_land
>   ... more ...
> 2505-3169 <TERRAIN_GENERATION>: 72 blocks, 1 `if`
> 3170-3198 <ELEVATION_GENERATION>: 1 blocks, 2 `if`
> 3199-7562 <OBJECTS_GENERATION>: 373 blocks, 4 `if`
>
> Names that exist: ACTIVATE_MIL_MEDIUM, ACTIVATE_MIL_SMALL, ECOCAMPTERRAIN = 6, ACTIVATE_TRADE_MEDIUM, ACTIVATE_TRADE_SMALL, STRANGETORCH = 1377, TEMPOBJECT = 278, BRCAMPS_ECOGRASS2, BLANKOBJECT = 647, PEKNASOCHA = 1279, SOMEBARRELS = 1330, NICEPAV_C = 626, NICEPAV_B = 625, NICEPAV_A = 624, GOODSIES = 1321, BROKENCARTIE = 858.
>
> Actor areas that are taken: 523 (MAP_REVEALER), 530 (STABLE), 532 (MAP_REVEALER), 531 (FLAG_A), 533 (MAP_REVEALER), 540 (STABLE), 542 (MAP_REVEALER), 541 (FLAG_A), 543 (MAP_REVEALER), 550 (ARCHERY_RANGE), 552 (MAP_REVEALER), 551 (FLAG_A), 553 (MAP_REVEALER), 11 (FLAG_C), 900 (DOCK), 2741 (STRANGETRADE).
>
> Lines 1646 to 1654:
> ```rms
> create_land
> {
>   terrain_type                     ROAD
> number_of_tiles      12
> base_size                        1
> base_elevation 5
> land_position 50 50
> zone 4
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 1646 to 1654:
```rms
create_land
{
  terrain_type                     ROAD
number_of_tiles      12
base_size                        1
if MAPSIZE_TINY
base_elevation 5
elseif MAPSIZE_SMALL
base_elevation 5
elseif MAPSIZE_MEDIUM
base_elevation 5
else
base_elevation 7
endif
land_position 50 50
zone 4
}
```

---

### 89

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: We also want to play this on Tiny and on the largest maps. Let the numbers follow the size.
>
> The script has 16,319 characters in 859 lines. What stands where:
> 2-21 <PLAYER_SETUP>: 0 blocks, 0 `if`
>   3 random_placement #define GIGA_PACK7 #define CANYONS
>   4-17 dice: DRY_CANYONS, GREEN_CANYONS, SNOWY_CANYONS
>   19 #define ADDHS
>   20 #define ADDHM
> 22-273 <LAND_GENERATION>: 11 blocks, 4 `if`
> 274-275 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 276-331 <TERRAIN_GENERATION>: 1 blocks, 2 `if`
> 332-859 <OBJECTS_GENERATION>: 27 blocks, 14 `if`
>
> Names that exist: ADDHM, ADDHS, FOREST__, PINE__, PALM__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD.
>
> Lines 19 to 20:
> ```rms
> #define ADDHS
>   #define ADDHM
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 19 to 20:
```rms
if SMALL_MAP
  #define ADDHS
elseif MEDIUM_MAP
  #define ADDHS
  #define ADDHM
elseif LARGE_MAP
  #define ADDHS
  #define ADDHM
  #define ADDHL
elseif HUGE_MAP
  #define ADDHS
  #define ADDHM
  #define ADDHL
  #define ADDHG
elseif GIGANTIC_MAP
  #define ADDHS
  #define ADDHM
  #define ADDHL
  #define ADDHG
endif
```

---

### 90

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: I want steep rock that armies must walk around.
>
> The script has 27,213 characters in 1,097 lines. What stands where:
> 1-86 before the first section: 0 blocks, 2 `if`
> 87-105 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 106-514 <LAND_GENERATION>: 3 blocks, 9 `if`
> 515-534 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 535-790 <TERRAIN_GENERATION>: 54 blocks, 0 `if`
> 791-1097 <OBJECTS_GENERATION>: 6 blocks, 5 `if`
>
> Names that exist: AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_TYPE_PLAYER, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 0, HUNTABLE_GROUPS = 1, HERDABLE_STARTING_COUNT_FOUR, STONE_SECONDARY, STONE_SECONDARY_DISTANCE = 16, STONE_PRIMARY, STONE_PRIMARY_DISTANCE = 12, GOLD_TERTIARY, GOLD_TERTIARY_DISTANCE = 18, GOLD_SECONDARY, GOLD_SECONDARY_DISTANCE = 14.
>
> Actor areas that are taken: 1010 (GOLD), 1020 (STONE), 1100 (PREDATOR_A), 1200 (PLACEHOLDER_WATER_TILE), 1201 (PLACEHOLDER_WATER_TILE).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 533:
```rms
<CLIFF_GENERATION>
  #define CLIFF_ENABLE

  #include_drs includes/cliffs.inc
  cliff_type CLIFF_TYPE
```

---

### 91

> **They ask:** There should be mines outside the towns, for the later game. I think of this: gold: 3 groups of 7; stone: 2 groups of 4.
>
> > *[Map of 4,907 characters, whole in the lesson itself.]*

**Vitruvius:** After the block `create_object DORADO`, put this in:

```rms
create_object GOLD
{
number_of_objects 7
number_of_groups 3
group_placement_radius 2
set_tight_grouping
set_gaia_object_only
min_distance_group_placement 5
temp_min_distance_group_placement 7
set_scaling_to_map_size
terrain_to_place_on SNOW
}

create_object STONE
{
number_of_objects 4
number_of_groups 2
group_placement_radius 2
set_tight_grouping
set_gaia_object_only
min_distance_group_placement 5
temp_min_distance_group_placement 8
set_scaling_to_map_size
terrain_to_place_on SNOW
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart. I have read it, not played it.

---

### 92

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Infinite resources should do without the part with gold. Every other game keeps it.
>
> The script has 173,929 characters in 6,096 lines. What stands where:
> 1-1888 before the first section: 0 blocks, 75 `if`
> 1889-2207 <PLAYER_SETUP>: 0 blocks, 5 `if`
> 2208-2378 <LAND_GENERATION>: 11 blocks, 2 `if`
> 2379-2381 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 2382-2646 <TERRAIN_GENERATION>: 25 blocks, 1 `if`
> 2647-2657 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 2658-6096 <OBJECTS_GENERATION>: 132 blocks, 45 `if`
>   ... more ...
>       3812 avoid_actor_area 5020
>       3813 avoid_actor_area 5040
>       3815-3818 if NOMAD_START / else
>       3820-3824 if NOMAD_START / else
>       3825 }
>       3827-3831 if CENTRALISE_OBJECT / else: PH_GENERIC_ON, PH_GENERIC_OFF
>       3832 {
>       3833 second_object KING
>       3834 set_place_for_every_player
>       3835 find_closest
>       3837 max_distance_to_other_zones 2
>       3838 avoid_forest_zone 1
>       3839 avoid_cliff_zone 1
>       3841 actor_area 210
>       3842 actor_area_radius 1
>       3844 avoid_actor_area 2
>       3845 avoid_actor_area 3
>       3847 avoid_actor_area 5020
>       3849-3857 if NOMAD_START / else
>       3858 }
>     3859 endif of REGICIDE
>     3861-3906 if CAPTURE_THE_RELIC: PH_GENERIC_ON, MONASTERY, PH_GENERIC_OFF
>     3908-3917 create_object GOLD
>     3919-3928 create_object GOLD
>     3930-3939 create_object GOLD
>     3941-3950 create_object GOLD
>     3952 if DEATH_MATCH
>     3953 elseif INFINITE_RESOURCES
>     3954 else
>       3955-3984 create_object S_STRAGGLER for every player
>       3986-4012 create_object S_STRAGGLER for every player
>     4013 endif of DEATH_MATCH
>     4015 if INFINITE_RESOURCES
>     4016 else
>       4017-4033 create_object PH_GENERIC_OFF for every player
>       4036-4070 create_object GOLD for every player
>       4072-4130 if EW_FEUDAL / else: PH_GENERIC_OFF
>       4134-4150 create_object PH_GENERIC_OFF for every player
>       4153-4189 create_object STONE for every player
>       4191-4236 if EW_FEUDAL / else: PH_GENERIC_OFF
>     4237 endif of INFINITE_RESOURCES
>     4239 if DEATH_MATCH
>     4240 elseif INFINITE_RESOURCES
>     4241 else
>       4242 if EMPIRE_WARS
>   ... more ...
>
> Names that exist: AESTHETICS, PLACEMENT_B, PLACEMENT_A, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF.
>
> Actor areas that are taken: 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1310 (BARRACKS), 1320 (BLACKSMITH), 500 (PH_GENERIC_ON), 501 (ROCK_B), 502 (PH_GENERIC_ON), 101 (RELIC).
>
> Lines 3908 to 3950:
> ```rms
> create_object GOLD
>       {
>         number_of_objects 2048
>         temp_min_distance_group_placement 6
>
>         actor_area_to_place_in 5040 /* Middle Forest */
>
>         actor_area 110
>         actor_area_radius 8
>       }
>
>       create_object GOLD
>       {
>         number_of_objects 2048
>         temp_min_distance_group_placement 6
>
>         actor_area_to_place_in 5040 /* Middle Forest */
>
>         actor_area 110
>         actor_area_radius 8
>       }
>
>       create_object GOLD
>       {
>         number_of_objects 2048
>         temp_min_distance_group_placement 6
>
>         actor_area_to_place_in 5040 /* Middle Forest */
>
>         actor_area 110
>         actor_area_radius 8
>       }
>
>       create_object GOLD
>       {
>         number_of_objects 2048
>         temp_min_distance_group_placement 6
>
>         actor_area_to_place_in 5040 /* Middle Forest */
>
>         actor_area 110
>         actor_area_radius 8
>       }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** There is no word for "not", so the first half after `if INFINITE_RESOURCES` stays empty, and `else` serves every other game. They stay as they were. `temp_min_distance_group_placement` keeps the groups of one block apart.

Instead of lines 3908 to 3950:
```rms
    if INFINITE_RESOURCES /* Middle Gold */
    else
      create_object GOLD
      {
        number_of_objects 2048
        temp_min_distance_group_placement 6

        actor_area_to_place_in 5040 /* Middle Forest */

        actor_area 110
        actor_area_radius 8
      }

      create_object GOLD
      {
        number_of_objects 2048
        temp_min_distance_group_placement 6

        actor_area_to_place_in 5040 /* Middle Forest */

        actor_area 110
        actor_area_radius 8
      }

      create_object GOLD
      {
        number_of_objects 2048
        temp_min_distance_group_placement 6

        actor_area_to_place_in 5040 /* Middle Forest */

        actor_area 110
        actor_area_radius 8
      }

      create_object GOLD
      {
        number_of_objects 2048
        temp_min_distance_group_placement 6

        actor_area_to_place_in 5040 /* Middle Forest */

        actor_area 110
        actor_area_radius 8
      }
    endif
```

---

### 93

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make this fit for every map size.
>
> The script has 33,069 characters in 957 lines. What stands where:
> 1-75 before the first section: 0 blocks, 2 `if`
> 76-92 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 93-135 <LAND_GENERATION>: 16 blocks, 1 `if`
>   94 base_terrain CONNECTION_TERRAIN
>   96 #const SPAWN_TILES 256
>   97 #const SPAWN_BASE 6
>   99 #const AVOIDANCE_VALUE 14
>   100 #const BASE_ELEVATION 0
>   102-112 create_land
>   114 create_land
>   115 create_land
>   116 create_land
>   117 create_land
>   118 create_land
>   119 create_land
>   120 create_land
>   122-125 if 2_PLAYER_GAME
>   127 create_land
>   128 create_land
>   129 create_land
>   130 create_land
>   131 create_land
>   132 create_land
>   133 create_land
>   134 create_land
> 136-145 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 146-149 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 150-420 <TERRAIN_GENERATION>: 53 blocks, 0 `if`
> 421-437 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 438-957 <OBJECTS_GENERATION>: 12 blocks, 5 `if`
>
> Names that exist: AVOIDANCE_VALUE = 14, SPAWN_BASE = 6, SPAWN_TILES = 256, SPAWN_TERRAIN = 9, AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 0, LUREABLE_SPACING = 10, LUREABLE_GROUPS = 4, HERDABLE_STARTING_COUNT_FOUR, STONE_PRIMARY, STONE_PRIMARY_DISTANCE = 8, GOLD_PRIMARY, GOLD_PRIMARY_DISTANCE = 8.
>
> Actor areas that are taken: 7000 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1011 (GOLD), 11011 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1040 (HUNTABLE_SMALL_B), 1045 (HUNTABLE_B).
>
> Lines 102 to 112:
> ```rms
> create_land
>   {
>     terrain_type SPAWN_TERRAIN
>     number_of_tiles SPAWN_TILES
>     base_size SPAWN_BASE
>     clumping_factor 20
>     assign_to_player 1
>     zone 1
>     other_zone_avoidance_distance AVOIDANCE_VALUE
>       circle_radius 32 0
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 102 to 112:
```rms
  create_land
  {
    terrain_type SPAWN_TERRAIN
    number_of_tiles SPAWN_TILES
    base_size SPAWN_BASE
    clumping_factor 20
    assign_to_player 1
    zone 1
    other_zone_avoidance_distance AVOIDANCE_VALUE

    if MAPSIZE_MINI
      circle_radius 25 0
    elseif MAPSIZE_TINY
      circle_radius 26 0
    elseif MAPSIZE_SMALL
      circle_radius 30 0
    elseif MAPSIZE_MEDIUM
      circle_radius 32 0
    elseif MAPSIZE_NORMAL
      circle_radius 34 0
    elseif MAPSIZE_LARGE
      circle_radius 36 1
    elseif MAPSIZE_HUGE
      circle_radius 34 1
    elseif MAPSIZE_GIANT
      circle_radius 34 2
    elseif MAPSIZE_MASSIVE
      circle_radius 35 2
    elseif MAPSIZE_ENORMOUS
      circle_radius 35 2
    elseif MAPSIZE_COLOSSAL
      circle_radius 35 2
    elseif MAPSIZE_INCREDIBLE
      circle_radius 35 2
    elseif MAPSIZE_MONSTROUS
      circle_radius 35 2
    elseif MAPSIZE_LUDICROUS
      circle_radius 35 2
    endif
  }
```

---

### 94

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add loose trees. I think of this: straggler neutral, as many as find room, at least 22 tiles from the players; straggler neutral, as many as find room, at least 22 tiles from the players; straggler neutral, as many as find room, at least 22 tiles from the players; straggler neutral, as many as find room, at least 22 tiles from the players; straggler neutral, as many as find room, at least 18 tiles from the players.
>
> The script has 23,160 characters in 777 lines. What stands where:
> 1-68 before the first section: 0 blocks, 2 `if`
> 69-85 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 86-134 <LAND_GENERATION>: 2 blocks, 0 `if`
> 135-144 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 145-148 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 149-286 <TERRAIN_GENERATION>: 14 blocks, 0 `if`
> 287-777 <OBJECTS_GENERATION>: 9 blocks, 4 `if`
>   288 if TERRAIN_DEBUGGING
>   289 else
>     290 #define PRELIMINARIES
>     291-308 if PRELIMINARIES: PLACEHOLDER_GENERIC
>     310 #include_drs includes/town_centres.inc
>     311 #include_drs includes/villagers.inc
>     313 #const SCOUT_SECONDARY_UNIT 700
>     314 #const SCOUT_SECONDARY_COUNT 1
>     316 #include_drs includes/scouts.inc
>     317 #include_drs includes/walls.inc
>     319 #include_drs includes/defend_wonder.inc
>     320 #include_drs includes/regicide.inc
>     321 #include_drs includes/capture_relic.inc
>     323-375 if NOMAD_START / else
>     377 if INFINITE_RESOURCES
>     378 else
>       379-448 create_object FORAGE_BUSH
>       450-458 create_object PLACEHOLDER_GENERIC
>       460-527 create_object LUREABLE_B
>       529-596 create_object FURBEARER_B
>     597 endif of INFINITE_RESOURCES
>     599-605 if DEATH_MATCH / else
>     607 #include_drs includes/neritic.inc
>     608 #include_drs includes/oysters.inc
>     610 #include_drs includes/aquatic_freshwater.inc
>     611 #include_drs includes/aquatic_saltwater.inc
>     613 if DEATH_MATCH
>     614 else
>       616-632 create_object STRAGGLER_NEUTRAL
>       634-650 create_object STRAGGLER_NEUTRAL
>       652-668 create_object STRAGGLER_NEUTRAL
>       670-686 create_object FELLED_TREE
>       688-704 create_object FELLED_TREE
>       706 #include_drs includes/stragglers_coastal.inc
>       707 #include_drs includes/reeds.inc
>     708 endif of DEATH_MATCH
>     710 #define RELIC_TYPE_BALANCED
>     711 #const RELIC_FOREST_DISTANCE 1
>     713 #include_drs includes/relics.inc
>     714 #include_drs includes/remote_resources.inc
>     716 #define EXTRA_STUFF
>     717-776 if EXTRA_STUFF: STUMP, SEA_ROCKS_B
>   777 endif of TERRAIN_DEBUGGING
>
> Names that exist: BASE_TERRAIN = 5, STRAGGLER_NEUTRAL = 349, AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_FOREST_DISTANCE = 1, RELIC_TYPE_BALANCED, PREDATOR_GROUPS = 12, LUREABLE_GROUPS = 0, HUNTABLE_ADDITIONAL_COUNT = 4, HUNTABLE_ADDITIONAL_DISTANCE = 18, HUNTABLE_ADDITIONAL_GROUPS = 1, HUNTABLE_COUNT = 4, HUNTABLE_DISTANCE = 14, HUNTABLE_GROUPS = 1, HUNTABLE_SMALL_COUNT = 6.
>
> Actor areas that are taken: 7000 (PLACEHOLDER_GENERIC), 1000 (FORAGE_BUSH), 11000 (PLACEHOLDER_GENERIC), 1050 (LUREABLE_B), 1060 (FURBEARER_B), 8000 (SEA_ROCKS_B).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 614:
> *[Map of 3,443 characters, whole in the lesson itself.]*

---

### 95

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: It always looks the same. Let the game choose between several looks.
>
> The script has 16,502 characters in 768 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-22 <LAND_GENERATION>: 1 blocks, 0 `if`
>   9 base_terrain WATER
>   11-20 create_player_lands
> 23-70 <TERRAIN_GENERATION>: 5 blocks, 0 `if`
>   24-32 create_terrain PINE_FOREST
>   34-41 create_terrain DIRT3
>   43-50 create_terrain DIRT2
>   52-59 create_terrain GRASS3
>   61-69 create_terrain BEACH
> 71-81 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 82-93 <CLIFF_GENERATION>: 0 blocks, 1 `if`
> 94-722 <OBJECTS_GENERATION>: 21 blocks, 28 `if`
> 723-768 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP, STONELIKESHIT.
>
> Lines 11 to 20:
> ```rms
> create_player_lands
> {
>   terrain_type                     DIRT
>
>   land_percent                      100
>   base_size                           9
>   set_zone_by_team
>   other_zone_avoidance_distance       3
>
> }
> ```
>
> Lines 24 to 32:
> ```rms
> create_terrain PINE_FOREST
> {
>   base_terrain                   DIRT
>   spacing_to_other_terrain_types 4
>   land_percent                   12
>   number_of_clumps               20
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> ```
>
> Lines 34 to 41:
> ```rms
> create_terrain DIRT3
> {
>   base_terrain                   DIRT
>   number_of_clumps               24
>   spacing_to_other_terrain_types 1
>   land_percent                   16
>   set_scale_by_size
> }
> ```
>
> Lines 43 to 50:
> ```rms
> create_terrain DIRT2
> {
>   base_terrain                   DIRT3
>   number_of_clumps               16
>   spacing_to_other_terrain_types 1
>   land_percent                   10
>   set_scale_by_size
> }
> ```
>
> Lines 52 to 59:
> ```rms
> create_terrain GRASS3
> {
>   base_terrain                   DIRT2
>   number_of_clumps               12
>   spacing_to_other_terrain_types 1
>   land_percent                   2
>   set_scale_by_size
> }
> ```
>
> Lines 61 to 69:
> ```rms
> create_terrain BEACH
> {
>   base_terrain                   WATER
>   number_of_clumps               10
>   spacing_to_other_terrain_types 0
>   land_percent                   2
>   clumping_factor         40
>   set_scale_by_size
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The dice are thrown once, at the top. Every place below asks for the same name, so the ground and the woods always belong together. `set_avoid_player_start_areas` keeps it away from the towns.

After line 7:
```rms
start_random
percent_chance 75
  #define SUMMER_MAP
percent_chance 25
  #define WINTER_MAP
end_random
```

Instead of lines 11 to 20:
```rms
create_player_lands
{
if WINTER_MAP
  terrain_type                     SNOW
else
  terrain_type                     DIRT
endif

  land_percent                      100
  base_size                           9
  set_zone_by_team
if SUMMER_MAP
  other_zone_avoidance_distance       3
elseif WINTER_MAP
  other_zone_avoidance_distance       6
endif

}
```

Instead of lines 24 to 32:
```rms
if WINTER_MAP
create_terrain SNOW_FOREST
{
  base_terrain                   SNOW
  spacing_to_other_terrain_types 4
  land_percent                   12
  number_of_clumps               20
  set_avoid_player_start_areas
  set_scale_by_groups
}
else
create_terrain PINE_FOREST
{
  base_terrain                   DIRT
  spacing_to_other_terrain_types 4
  land_percent                   12
  number_of_clumps               20
  set_avoid_player_start_areas
  set_scale_by_groups
}
endif
```

Instead of lines 34 to 41:
```rms
if WINTER_MAP
create_terrain DIRT_SNOW
{
  base_terrain                   SNOW
  number_of_clumps               40
  spacing_to_other_terrain_types 1
  land_percent                   14
  set_scale_by_size
}
elseif SUMMER_MAP
create_terrain DIRT3
{
  base_terrain                   DIRT
  number_of_clumps               24
  spacing_to_other_terrain_types 1
  land_percent                   16
  set_scale_by_size
}
endif
```

Instead of lines 43 to 50:
```rms
if SUMMER_MAP
 create_terrain DIRT2
{
  base_terrain                   DIRT3
  number_of_clumps               16
  spacing_to_other_terrain_types 1
  land_percent                   10
  set_scale_by_size
}
elseif WINTER_MAP
 create_terrain DIRT
{
  base_terrain                   DIRT_SNOW
  number_of_clumps               12
  spacing_to_other_terrain_types 2
  land_percent                   2
  set_scale_by_size
}
endif
```

Instead of lines 52 to 59:
```rms
if SUMMER_MAP
 create_terrain GRASS3
{
  base_terrain                   DIRT2
  number_of_clumps               12
  spacing_to_other_terrain_types 1
  land_percent                   2
  set_scale_by_size
}
elseif WINTER_MAP
 create_terrain GRASS_SNOW
{
  base_terrain                   SNOW
  number_of_clumps               10
  spacing_to_other_terrain_types 1
  land_percent                   2
  set_scale_by_size
}
endif
```

Instead of lines 61 to 69:
```rms
if WINTER_MAP
 create_terrain ICE
{
  base_terrain                   WATER
  number_of_clumps               8
  spacing_to_other_terrain_types 0
  land_percent                   4
  clumping_factor         40
  set_scale_by_groups
}
elseif SUMMER_MAP
 create_terrain BEACH
{
  base_terrain                   WATER
  number_of_clumps               10
  spacing_to_other_terrain_types 0
  land_percent                   2
  clumping_factor         40
  set_scale_by_size
}
endif
```

---

### 96

> **They ask:** Dress the map up a little.
>
> > *[Map of 10,443 characters, whole in the lesson itself.]*

**Vitruvius:** After the block `create_object RUBBLE_3_X_3`, put this in:

```rms
create_object STATUE
{
  number_of_objects 2
  set_gaia_object_only
  set_scaling_to_map_size
  temp_min_distance_group_placement 10
  min_distance_to_players 10
  terrain_to_place_on ROAD2
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart. I have read it, not played it.

---

### 97

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: We also want to play this on Tiny and on the largest maps. Let the numbers follow the size.
>
> The script has 187,125 characters in 6,382 lines. What stands where:
> 1-1898 before the first section: 0 blocks, 76 `if`
> 1899-2217 <PLAYER_SETUP>: 0 blocks, 5 `if`
> 2218-2243 <LAND_GENERATION>: 2 blocks, 0 `if`
>   2219 base_terrain BASE_EDGE
>   2220 enable_waves 0
>   2222-2233 create_land
>   2235-2242 create_player_lands
> 2244-2274 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 2275-2517 <TERRAIN_GENERATION>: 23 blocks, 2 `if`
> 2518-2528 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 2529-6382 <OBJECTS_GENERATION>: 121 blocks, 50 `if`
>
> Names that exist: SPAWN_TERRAIN = 4, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF, DEAD_FISH_TRAP = 278.
>
> Actor areas that are taken: 1010 (PH_GENERIC_OFF), 1011 (MINING_CAMP), 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1300 (HOUSE), 1310 (BARRACKS), 1320 (BLACKSMITH), 101 (RELIC).
>
> Lines 2235 to 2242:
> ```rms
> create_player_lands
>   {
>     terrain_type SPAWN_TERRAIN
>     number_of_tiles 128
>     base_size 4
>     clumping_factor 15
>       circle_radius 35 0
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 2235 to 2242:
```rms
  create_player_lands
  {
    terrain_type SPAWN_TERRAIN
    number_of_tiles 128
    base_size 4
    clumping_factor 15

    if TINY_MAP
      circle_radius 34 0
    elseif SMALL_MAP
      circle_radius 34 0
    elseif MEDIUM_MAP
      circle_radius 35 0
    elseif LARGE_MAP
      circle_radius 37 0
    elseif HUGE_MAP
      circle_radius 38 0
    elseif GIGANTIC_MAP
      circle_radius 39 0
    elseif LUDIKRIS_MAP
      circle_radius 40 0
    endif
  }
```

---

### 98

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Look at `create_object PH_GENERIC_OFF`. We also want to play this on Tiny and on the largest maps. Let the numbers follow the size.
>
> The script has 190,728 characters in 6,739 lines. What stands where:
> 1-1997 before the first section: 0 blocks, 81 `if`
> 1998-2316 <PLAYER_SETUP>: 0 blocks, 5 `if`
> 2317-2354 <LAND_GENERATION>: 2 blocks, 0 `if`
> 2355-2385 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 2386-3308 <TERRAIN_GENERATION>: 114 blocks, 1 `if`
> 3309-3319 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 3320-6739 <OBJECTS_GENERATION>: 110 blocks, 56 `if`
>   3321 if TERRAIN_DEBUGGING
>   3322 else
>     3323 if PRELIMINARIES
>       3324-3332 create_object PH_GENERIC_OFF
>       3334-3365 if ENABLE_EDGE: PH_GENERIC_OFF
>       3367-3396 if SAFE_LUREABLE: PH_GENERIC_OFF
>       3398-3421 create_object PH_GENERIC_OFF
>       3423 if COLLAPSE
>         3424-3433 create_object PH_GENERIC_OFF for every player
>         3435-3444 create_object PH_GENERIC_OFF for every player
>         3446-3455 create_object PH_GENERIC_OFF for every player
>         3457-3466 create_object PH_GENERIC_OFF for every player
>         3468-3477 create_object PH_GENERIC_OFF for every player
>         3479-3488 create_object PH_GENERIC_OFF for every player
>         3490-3499 create_object PH_GENERIC_OFF for every player
>         3501-3510 create_object PH_GENERIC_OFF for every player
>         3512-3521 create_object PH_GENERIC_OFF for every player
>         3523-3532 create_object PH_GENERIC_OFF for every player
>         3534-3543 create_object PH_GENERIC_OFF for every player
>         3545-3554 create_object PH_GENERIC_OFF for every player
>         3556-3565 create_object PH_GENERIC_OFF for every player
>         3567-3576 create_object PH_GENERIC_OFF for every player
>         3578-3587 create_object PH_GENERIC_OFF for every player
>         3589-3598 create_object PH_GENERIC_OFF for every player
>         3600-3609 create_object PH_GENERIC_OFF for every player
>         3611-3620 create_object PH_GENERIC_OFF for every player
>         3622-3631 create_object PH_GENERIC_OFF for every player
>         3633-3642 create_object PH_GENERIC_OFF for every player
>         3644-3653 create_object PH_GENERIC_OFF for every player
>         3655-3664 create_object PH_GENERIC_OFF for every player
>         3666-3675 create_object PH_GENERIC_OFF for every player
>         3677-3686 create_object PH_GENERIC_OFF for every player
>         3688-3697 create_object PH_GENERIC_OFF for every player
>         3699-3708 create_object PH_GENERIC_OFF for every player
>         3710-3719 create_object PH_GENERIC_OFF for every player
>         3721-3730 create_object PH_GENERIC_OFF for every player
>         3732-3741 create_object PH_GENERIC_OFF for every player
>         3743-3752 create_object PH_GENERIC_OFF for every player
>         3754-3763 create_object PH_GENERIC_OFF for every player
>         3765-3774 create_object PH_GENERIC_OFF for every player
>         3776-3785 create_object PH_GENERIC_OFF for every player
>         3787-3796 create_object PH_GENERIC_OFF for every player
>         3798-3807 create_object PH_GENERIC_OFF for every player
>         3809-3818 create_object PH_GENERIC_OFF for every player
>         3820-3829 create_object PH_GENERIC_OFF for every player
>   ... more ...
>
> Names that exist: PH_GENERIC_OFF = 649, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF, SYMBIOSIS_D.
>
> Actor areas that are taken: 1130 (PH_GENERIC_ON), 1010 (PH_GENERIC_OFF), 1011 (MINING_CAMP), 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1310 (BARRACKS), 1320 (BLACKSMITH), 101 (RELIC).
>
> Lines 3324 to 3332:
> ```rms
> create_object PH_GENERIC_OFF /* Edge Avoidance */
>       {
>         min_distance_to_players 0
>         max_distance_to_players 0
>         place_on_specific_land_id 420
>
>         actor_area 5010
>           actor_area_radius 82
>       }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 3324 to 3332:
```rms
      create_object PH_GENERIC_OFF /* Edge Avoidance */
      {
        min_distance_to_players 0
        max_distance_to_players 0
        place_on_specific_land_id 420

        actor_area 5010

        if TINY_MAP
          actor_area_radius 58
        elseif SMALL_MAP
          actor_area_radius 70
        elseif MEDIUM_MAP
          actor_area_radius 82
        elseif LARGE_MAP
          actor_area_radius 98
        elseif HUGE_MAP
          actor_area_radius 108
        elseif GIGANTIC_MAP
          actor_area_radius 118
        elseif LUDIKRIS_MAP
          actor_area_radius 238
        endif
      }
```

---

### 99

> **They ask:** On Medium it is right, but it does not change with the size of the map. Mend that.
>
> > *[Map of 10,072 characters, whole in the lesson itself.]*

**Vitruvius:** Take this out:

```rms
create_land
{
  terrain_type DESERT
  land_percent 100
  top_border 25
  bottom_border 25
  right_border 25
  left_border 25
    other_zone_avoidance_distance 15

}
```

and put this in its place:

```rms
create_land
{
  terrain_type DESERT
  land_percent 100
  top_border 25
  bottom_border 25
  right_border 25
  left_border 25
if TINY_MAP
    other_zone_avoidance_distance 5
else
    other_zone_avoidance_distance 15
endif

}
```

The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes. I have read it, not played it.

---

### 100

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: On Medium it is right, but it does not change with the size of the map. Mend that.
>
> The script has 81,108 characters in 2,160 lines. What stands where:
> 1-287 before the first section: 0 blocks, 2 `if`
> 288-304 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 305-480 <LAND_GENERATION>: 130 blocks, 1 `if`
>   306 base_terrain BASE_TERRAIN
>   308 #const CIRCLE_TILES 36
>   309 #const CIRCLE_BASE 2
>   311 #const CIRCLE_CLUMPING 15
>   312 #const CIRCLE_AVOIDANCE 0
>   313 #const CIRCLE_ELEVATION 0
>   314 #const CIRCLE_IDENTIFICATION 500
>   316 if COLLAPSE
>     317 create_land
>     318 create_land
>     319 create_land
>     320 create_land
>     321 create_land
>     322 create_land
>     323 create_land
>     324 create_land
>     325 create_land
>     326 create_land
>     327 create_land
>     328 create_land
>     329 create_land
>     330 create_land
>     331 create_land
>     332 create_land
>     333 create_land
>     334 create_land
>     335 create_land
>     336 create_land
>     337 create_land
>     338 create_land
>     339 create_land
>     340 create_land
>     341 create_land
>     342 create_land
>     343 create_land
>     344 create_land
>     345 create_land
>     346 create_land
>     347 create_land
>     348 create_land
>     349 create_land
>     350 create_land
>     351 create_land
>     352 create_land
>     353 create_land
>   ... more ...
> 481-517 <ELEVATION_GENERATION>: 3 blocks, 0 `if`
> 518-521 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 522-1457 <TERRAIN_GENERATION>: 108 blocks, 0 `if`
> 1458-2160 <OBJECTS_GENERATION>: 16 blocks, 13 `if`
>
> Names that exist: CIRCLE_BASE = 2, CIRCLE_TILES = 36, AESTHETICS, LIMITED_LUMBER_CAMPS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_TYPE_UNRESTRICTED, STRAGGLER_GROUPS = 16, LUREABLE_SPACING = 12, LUREABLE_DISTANCE = 12, HUNTABLE_SMALL_CAA_A = 7000, HUNTABLE_CAA_A = 7000, HUNTABLE_SMALL_DISTANCE = 12, HUNTABLE_SMALL_GROUPS = 1, HUNTABLE_SMALL_COUNT = 8, HUNTABLE_DISTANCE = 12.
>
> Actor areas that are taken: 7000 (PLACEHOLDER_GENERIC), 7001 (PLACEHOLDER_GENERIC), 1000 (FORAGE_BUSH), 11000 (PLACEHOLDER_GENERIC), 1045 (HUNTABLE_B), 1500 (RELIC), 8000 (PAGODA_B), 8001 (RUGS), 8002 (BARRELS), 8004 (PLANT_WEEDS), 8003 (ROCK), 0 (STUMP).
>
> Lines 308 to 309:
> ```rms
> #const CIRCLE_TILES 36
>     #const CIRCLE_BASE 2
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 308 to 309:
```rms
  if MAPSIZE_MINI
    #const CIRCLE_TILES 18
    #const CIRCLE_BASE 1
  elseif MAPSIZE_TINY
    #const CIRCLE_TILES 36
    #const CIRCLE_BASE 2
  elseif MAPSIZE_SMALL
    #const CIRCLE_TILES 36
    #const CIRCLE_BASE 2
  elseif MAPSIZE_MEDIUM
    #const CIRCLE_TILES 36
    #const CIRCLE_BASE 2
  elseif MAPSIZE_NORMAL
    #const CIRCLE_TILES 70
    #const CIRCLE_BASE 3
  elseif MAPSIZE_LARGE
    #const CIRCLE_TILES 70
    #const CIRCLE_BASE 3
  elseif MAPSIZE_HUGE
    #const CIRCLE_TILES 70
    #const CIRCLE_BASE 3
  elseif MAPSIZE_GIANT
    #const CIRCLE_TILES 104
    #const CIRCLE_BASE 4
  elseif MAPSIZE_MASSIVE
    #const CIRCLE_TILES 104
    #const CIRCLE_BASE 4
  elseif MAPSIZE_ENORMOUS
    #const CIRCLE_TILES 104
    #const CIRCLE_BASE 4
  elseif MAPSIZE_COLOSSAL
    #const CIRCLE_TILES 104
    #const CIRCLE_BASE 4
  elseif MAPSIZE_INCREDIBLE
    #const CIRCLE_TILES 142
    #const CIRCLE_BASE 5
  elseif MAPSIZE_MONSTROUS
    #const CIRCLE_TILES 196
    #const CIRCLE_BASE 6
  elseif MAPSIZE_LUDICROUS
    #const CIRCLE_TILES 278
    #const CIRCLE_BASE 7
  endif
```

---

[Next page](grow_v1_06.md)
