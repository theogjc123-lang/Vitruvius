# For the next class: a finished map grows, piece by piece, page 32 of 34

### 654

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make the ground more varied. I think of this: restrictive terrain, 100 percent in 512 clumps; restrictive terrain, 100 percent in 512 clumps; restrictive terrain, 100 percent in 512 clumps; restrictive terrain, 100 percent in 512 clumps; restrictive terrain, 100 percent in 512 clumps.
>
> The script has 26,649 characters in 1,096 lines. What stands where:
> 1-86 before the first section: 0 blocks, 2 `if`
> 87-105 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 106-514 <LAND_GENERATION>: 3 blocks, 9 `if`
> 515-533 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 534-539 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 540-789 <TERRAIN_GENERATION>: 48 blocks, 0 `if`
>   541 #include_drs includes/colour.inc
>   542 color_correction COLOUR_MOOD
>   544 create_terrain RESTRICTIVE_TERRAIN
>   545 create_terrain RESTRICTIVE_TERRAIN
>   546 create_terrain RESTRICTIVE_TERRAIN
>   547 create_terrain RESTRICTIVE_TERRAIN
>   548 create_terrain RESTRICTIVE_TERRAIN
>   549 create_terrain RESTRICTIVE_TERRAIN
>   550 create_terrain RESTRICTIVE_TERRAIN
>   551 create_terrain RESTRICTIVE_TERRAIN
>   552 create_terrain RESTRICTIVE_TERRAIN
>   553 create_terrain RESTRICTIVE_TERRAIN
>   555-562 create_terrain GLACIER_TERRAIN
>   564-573 create_terrain WATER_SHALLOW
>   575-584 create_terrain WATER_SHALLOW
>   586-592 create_terrain SPAWN_TERRAIN
>   594-602 create_terrain SPAWN_FOREST
>   604-610 create_terrain SPAWN_FOREST_VARIATION
>   612-620 create_terrain RESTRICTIVE_TERRAIN
>   622-629 create_terrain RESTRICTIVE_TERRAIN_BLEND
>   631-638 create_terrain RESTRICTIVE_TERRAIN
>   640-646 create_terrain WATER_SHALLOW
>   648-655 create_terrain WATER_MEDIUM
>   657-664 create_terrain PLACEHOLDER_TERRAIN_A
>   666-673 create_terrain WATER_SHALLOW
>   675-681 create_terrain WATER_MEDIUM
>   683-690 create_terrain PLACEHOLDER_TERRAIN_A
>   692-699 create_terrain WATER_SHALLOW
>   701-707 create_terrain WATER_MEDIUM
>   709-717 create_terrain SPAWN_BLEND_A
>   719-727 create_terrain SPAWN_BLEND_B
>   729-736 create_terrain ISLAND_TERRAIN_BLEND
>   738-744 create_terrain ISLAND_TERRAIN_BLEND
>   746-753 create_terrain SPAWN_TERRAIN
>   755 create_terrain WATER_SHALLOW
>   756 create_terrain WATER_SHALLOW
>   757 create_terrain WATER_SHALLOW
>   758 create_terrain WATER_SHALLOW
>   759 create_terrain WATER_SHALLOW
>   760 create_terrain WATER_SHALLOW
>   761 create_terrain WATER_SHALLOW
>   762 create_terrain WATER_SHALLOW
>   763 create_terrain WATER_SHALLOW
>   764 create_terrain WATER_SHALLOW
>   765 create_terrain WATER_SHALLOW
>   ... more ...
> 790-1096 <OBJECTS_GENERATION>: 6 blocks, 5 `if`
>
> Names that exist: RESTRICTIVE_TERRAIN = 37, PLACEHOLDER_GROUND = 3, AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_TYPE_PLAYER, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 0, HUNTABLE_GROUPS = 1, HERDABLE_STARTING_COUNT_FOUR, STONE_SECONDARY, STONE_SECONDARY_DISTANCE = 16, STONE_PRIMARY, STONE_PRIMARY_DISTANCE = 12, GOLD_TERTIARY, GOLD_TERTIARY_DISTANCE = 18.
>
> Actor areas that are taken: 1010 (GOLD), 1020 (STONE), 1100 (PREDATOR_A), 1200 (PLACEHOLDER_WATER_TILE), 1201 (PLACEHOLDER_WATER_TILE).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

After line 549:
```rms
  create_terrain RESTRICTIVE_TERRAIN { base_terrain PLACEHOLDER_GROUND land_percent 100 number_of_clumps 512 }
  create_terrain RESTRICTIVE_TERRAIN { base_terrain PLACEHOLDER_GROUND land_percent 100 number_of_clumps 512 }
  create_terrain RESTRICTIVE_TERRAIN { base_terrain PLACEHOLDER_GROUND land_percent 100 number_of_clumps 512 }
  create_terrain RESTRICTIVE_TERRAIN { base_terrain PLACEHOLDER_GROUND land_percent 100 number_of_clumps 512 }
  create_terrain RESTRICTIVE_TERRAIN { base_terrain PLACEHOLDER_GROUND land_percent 100 number_of_clumps 512 }
  create_terrain RESTRICTIVE_TERRAIN { base_terrain PLACEHOLDER_GROUND land_percent 100 number_of_clumps 512 }
```

---

### 655

> **They ask:** Add mines near every town.
>
> > *[Map of 11,978 characters, whole in the lesson itself.]*

**Vitruvius:** After the block `create_object FORAGE`, put this in:

```rms
/* near gold */
create_object GOLD {
  number_of_objects 7
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 16
  set_circular_placement
  min_distance_group_placement 4
  max_distance_to_other_zones 6
  avoid_forest_zone 3
  actor_area 2001
  actor_area_radius 10
}

/* medium gold */
create_object GOLD {
  number_of_objects 4
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 13
  max_distance_to_players 17
  set_circular_placement
  min_distance_group_placement 4
  avoid_forest_zone 2
  avoid_actor_area 2001
  actor_area 2002
  actor_area_radius 10
}

/* far gold */
create_object GOLD {
  number_of_objects 4
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 25
  max_distance_to_players 28
  terrain_to_place_on CENTER_TERRAIN_TYPE
  min_distance_group_placement 4
  avoid_forest_zone 2
  avoid_actor_area 2001
  avoid_actor_area 2002
  actor_area 2003
  actor_area_radius 10
}

/* near stone */
create_object STONE {
  number_of_objects 5
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 13
  max_distance_to_players 17
  set_circular_placement
  min_distance_group_placement 4
  avoid_forest_zone 2
  avoid_actor_area 2001
  avoid_actor_area 2002
  avoid_actor_area 2003
  actor_area 2004
  actor_area_radius 10
}

/* far stone */
create_object STONE {
  number_of_objects 4
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 25
  max_distance_to_players 28
  terrain_to_place_on CENTER_TERRAIN_TYPE
  min_distance_group_placement 4
  avoid_forest_zone 2
  avoid_actor_area 2001
  avoid_actor_area 2002
  avoid_actor_area 2003
  avoid_actor_area 2004
  actor_area 2005
  actor_area_radius 10
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player. I have read it, not played it.

---

### 656

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Put some wolves or other beasts into the field. I think of this: wolf, as many as find room, at least 40 tiles from the players.
>
> The script has 35,284 characters in 707 lines. What stands where:
> 1-14 before the first section: 0 blocks, 1 `if`
> 15-21 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 22-46 <LAND_GENERATION>: 1 blocks, 2 `if`
> 47-371 <TERRAIN_GENERATION>: 217 blocks, 2 `if`
> 372-707 <OBJECTS_GENERATION>: 23 blocks, 2 `if`
>   374-377 create_object TOWN_CENTER for every player
>   379-385 create_object VILLAGER for every player
>   387-393 create_object SCOUT for every player
>   395-417 if REGICIDE: KING, VILLAGER, CASTLE
>   420-446 create_object RELIC
>   449-471 if DEATH_MATCH / DEFEND_WONDER / EMPIRE_WARS / else: OAKTREE
>   474-486 create_object FORAGE for every player
>   489-501 create_object GOLD for every player
>   504-517 create_object GOLD for every player
>   520-532 create_object STONE for every player
>   535-547 create_object STONE for every player
>   549-559 create_object SHEEP for every player
>   560-571 create_object SHEEP for every player
>   573-584 create_object DEER for every player
>   586-595 create_object BOAR for every player
>   597-616 create_object WOLF for every player
>   620-631 create_object FORAGE
>   634-645 create_object GOLD
>   648-659 create_object STONE
>   662-669 create_object SHEEP
>   670-679 create_object DEER
>   680-687 create_object BOAR
>   690-694 create_object SHORE_FISH
>   696-701 create_object FISH
>   704-707 create_object HAWK
>
> Names that exist: SPECIAL_CENTER, OAK_BUSH_FOREST = 20, UNDERBRUSH = 71, CLEARINGS_AND_PONDS, YES_CLEARINGS, NO_CLEARINGS.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 688:
```rms
create_object WOLF {
  number_of_groups 9320
  set_loose_grouping
  number_of_objects 1
  set_gaia_object_only
  min_distance_group_placement 4
  temp_min_distance_group_placement 32
  min_distance_to_players 40
  set_circular_placement
}
```

---

### 657

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make the ground more varied.
>
> The script has 201,019 characters in 7,179 lines. What stands where:
> 1-1913 before the first section: 0 blocks, 75 `if`
> 1914-2236 <PLAYER_SETUP>: 0 blocks, 5 `if`
> 2237-2416 <LAND_GENERATION>: 7 blocks, 2 `if`
> 2417-2449 <ELEVATION_GENERATION>: 4 blocks, 0 `if`
> 2450-3270 <TERRAIN_GENERATION>: 101 blocks, 2 `if`
>   ... more ...
>     2892-2897 create_terrain MEADOW_TERRAIN
>     2899-2904 create_terrain MEADOW_TERRAIN
>     2906-2911 create_terrain MEADOW_TERRAIN
>     2913-2918 create_terrain MEADOW_TERRAIN
>     2920-2925 create_terrain MEADOW_TERRAIN
>     2927-2932 create_terrain MEADOW_TERRAIN
>     2934-2939 create_terrain MEADOW_TERRAIN
>     2941-2946 create_terrain MEADOW_TERRAIN
>     2948-2953 create_terrain MEADOW_TERRAIN
>     2955-2960 create_terrain MEADOW_TERRAIN
>     2962-2967 create_terrain MEADOW_TERRAIN
>     2969-2974 create_terrain MEADOW_TERRAIN
>     2976-2981 create_terrain MEADOW_TERRAIN
>     2983-2988 create_terrain MEADOW_TERRAIN
>     2990-2995 create_terrain MEADOW_TERRAIN
>     2997-3002 create_terrain MEADOW_TERRAIN
>     3004-3009 create_terrain MEADOW_TERRAIN
>     3011-3016 create_terrain MEADOW_TERRAIN
>     3018-3023 create_terrain MEADOW_TERRAIN
>     3025-3030 create_terrain MEADOW_TERRAIN
>     3032-3037 create_terrain MEADOW_TERRAIN
>     3039-3044 create_terrain MEADOW_TERRAIN
>     3046-3051 create_terrain MEADOW_TERRAIN
>     3053-3058 create_terrain MEADOW_TERRAIN
>     3060-3065 create_terrain MEADOW_TERRAIN
>     3067-3072 create_terrain MEADOW_TERRAIN
>     3074-3079 create_terrain MEADOW_TERRAIN
>     3081-3086 create_terrain MEADOW_TERRAIN
>     3088-3093 create_terrain MEADOW_TERRAIN
>     3095-3100 create_terrain MEADOW_TERRAIN
>     3102-3107 create_terrain MEADOW_TERRAIN
>     3109-3114 create_terrain MEADOW_TERRAIN
>     3116-3121 create_terrain MEADOW_TERRAIN
>     3123-3128 create_terrain MEADOW_TERRAIN
>   3130 endif of COLLAPSE
>   3132-3140 create_terrain SLOPE_TERRAIN
>   3142-3148 create_terrain MEADOW_TERRAIN
>   3150-3157 create_terrain STRAGGLER_FOREST
>   3159-3167 create_terrain SPAWN_TERRAIN
>   3169-3177 create_terrain FARMLAND
>   3179-3186 create_terrain BASE_BLEND_A
>   3188-3195 create_terrain SNOW_LIGHT
>   3197-3204 create_terrain WATER_A
>   3206-3253 if KING_OT_HILL: PLACEHOLDER_TERRAIN, MIDDLE_BLEND, MIDDLE_TERRAIN
>   3255-3269 create_terrain MIDDLE_BLEND
> 3271-3281 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 3282-7179 <OBJECTS_GENERATION>: 129 blocks, 51 `if`
>
> Names that exist: MEADOW_PLACEHOLDER_P = 50, MEADOW_TERRAIN = 0, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF.
>
> Actor areas that are taken: 1011 (MINING_CAMP), 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1310 (BARRACKS), 1320 (BLACKSMITH), 500 (GRAVE), 501 (SHIPWRECK_B), 101 (RELIC).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

After line 3129:
```rms
    create_terrain MEADOW_TERRAIN
    {
      base_terrain MEADOW_PLACEHOLDER_P
      land_percent 100
      number_of_clumps 1024
    }

    create_terrain MEADOW_TERRAIN
    {
      base_terrain MEADOW_PLACEHOLDER_P
      land_percent 100
      number_of_clumps 1024
    }

    create_terrain MEADOW_TERRAIN
    {
      base_terrain MEADOW_PLACEHOLDER_P
      land_percent 100
      number_of_clumps 1024
    }

    create_terrain MEADOW_TERRAIN
    {
      base_terrain MEADOW_PLACEHOLDER_P
      land_percent 100
      number_of_clumps 1024
    }
```

---

### 658

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add loose trees. I think of this: straggler neutral, as many as find room, at least 18 tiles from the players; straggler neutral, as many as find room, at least 18 tiles from the players; straggler neutral, as many as find room, at least 12 tiles from the players; felled tree, as many as find room, at least 12 tiles from the players; felled tree, as many as find room, at least 12 tiles from the players.
>
> The script has 23,746 characters in 795 lines. What stands where:
> 1-68 before the first section: 0 blocks, 2 `if`
> 69-85 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 86-134 <LAND_GENERATION>: 2 blocks, 0 `if`
> 135-144 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 145-148 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 149-286 <TERRAIN_GENERATION>: 14 blocks, 0 `if`
> 287-795 <OBJECTS_GENERATION>: 10 blocks, 4 `if`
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
>       615-631 create_object STRAGGLER_NEUTRAL
>       633-649 create_object STRAGGLER_NEUTRAL
>       651-667 create_object STRAGGLER_NEUTRAL
>       669-685 create_object STRAGGLER_NEUTRAL
>       687-703 create_object STRAGGLER_NEUTRAL
>       705-721 create_object STRAGGLER_NEUTRAL
>       724 #include_drs includes/stragglers_coastal.inc
>       725 #include_drs includes/reeds.inc
>     726 endif of DEATH_MATCH
>     728 #define RELIC_TYPE_BALANCED
>     729 #const RELIC_FOREST_DISTANCE 1
>     731 #include_drs includes/relics.inc
>     732 #include_drs includes/remote_resources.inc
>     734 #define EXTRA_STUFF
>     735-794 if EXTRA_STUFF: STUMP, SEA_ROCKS_B
>   795 endif of TERRAIN_DEBUGGING
>
> Names that exist: BASE_TERRAIN = 5, STRAGGLER_NEUTRAL = 349, AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_FOREST_DISTANCE = 1, RELIC_TYPE_BALANCED, PREDATOR_GROUPS = 12, LUREABLE_GROUPS = 0, HUNTABLE_ADDITIONAL_COUNT = 4, HUNTABLE_ADDITIONAL_DISTANCE = 18, HUNTABLE_ADDITIONAL_GROUPS = 1, HUNTABLE_COUNT = 4, HUNTABLE_DISTANCE = 14, HUNTABLE_GROUPS = 1, HUNTABLE_SMALL_COUNT = 6.
>
> Actor areas that are taken: 7000 (PLACEHOLDER_GENERIC), 1000 (FORAGE_BUSH), 11000 (PLACEHOLDER_GENERIC), 1050 (LUREABLE_B), 1060 (FURBEARER_B), 8000 (SEA_ROCKS_B).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 722:
```rms
      create_object STRAGGLER_NEUTRAL
      {
        number_of_objects 1024
        set_scaling_to_map_size
        min_distance_to_players 18
        set_circular_placement
        temp_min_distance_group_placement 8
        terrain_to_place_on BASE_TERRAIN

        max_distance_to_other_zones 2

        avoid_actor_area 10102 /* Minimum Primary Forage Bush - Spacer */
        avoid_actor_area 10202 /* Minimum Primary Gold - Spacer */
        avoid_actor_area 10302 /* Minimum Primary Stone - Spacer */

        avoid_actor_area 7000 /* Clearing Avoidance */
      }

      create_object STRAGGLER_NEUTRAL
      {
        number_of_objects 1024
        set_scaling_to_map_size
        min_distance_to_players 18
        set_circular_placement
        temp_min_distance_group_placement 10
        terrain_to_place_on BASE_TERRAIN

        max_distance_to_other_zones 2

        avoid_actor_area 10102 /* Minimum Primary Forage Bush - Spacer */
        avoid_actor_area 10202 /* Minimum Primary Gold - Spacer */
        avoid_actor_area 10302 /* Minimum Primary Stone - Spacer */

        avoid_actor_area 7000 /* Clearing Avoidance */
      }

      create_object STRAGGLER_NEUTRAL
      {
        number_of_objects 1024
        set_scaling_to_map_size
        min_distance_to_players 12
        set_circular_placement
        temp_min_distance_group_placement 4
        terrain_to_place_on BASE_TERRAIN

        max_distance_to_other_zones 2

        avoid_actor_area 10102 /* Minimum Primary Forage Bush - Spacer */
        avoid_actor_area 10202 /* Minimum Primary Gold - Spacer */
        avoid_actor_area 10302 /* Minimum Primary Stone - Spacer */

        avoid_actor_area 7000 /* Clearing Avoidance */
      }

      create_object FELLED_TREE
      {
        number_of_objects 1024
        set_scaling_to_map_size
        min_distance_to_players 12
        set_circular_placement
        temp_min_distance_group_placement 6
        terrain_to_place_on BASE_TERRAIN

        max_distance_to_other_zones 2

        avoid_actor_area 10102 /* Minimum Primary Forage Bush - Spacer */
        avoid_actor_area 10202 /* Minimum Primary Gold - Spacer */
        avoid_actor_area 10302 /* Minimum Primary Stone - Spacer */

        avoid_actor_area 7000 /* Clearing Avoidance */
      }

      create_object FELLED_TREE
      {
        number_of_objects 1024
        set_scaling_to_map_size
        min_distance_to_players 12
        set_circular_placement
        temp_min_distance_group_placement 8
        terrain_to_place_on BASE_TERRAIN

        max_distance_to_other_zones 2

        avoid_actor_area 10102 /* Minimum Primary Forage Bush - Spacer */
        avoid_actor_area 10202 /* Minimum Primary Gold - Spacer */
        avoid_actor_area 10302 /* Minimum Primary Stone - Spacer */

        avoid_actor_area 7000 /* Clearing Avoidance */
      }
```

---

### 659

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add loose trees.
>
> The script has 30,808 characters in 1,418 lines. What stands where:
> 5-17 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 18-64 <LAND_GENERATION>: 1 blocks, 0 `if`
> 65-324 <TERRAIN_GENERATION>: 6 blocks, 5 `if`
> 325-1331 <OBJECTS_GENERATION>: 35 blocks, 11 `if`
>   327 if DESERT_MAP
>     328-334 create_object PALMTREE
>     336-344 create_object PALMTREE for every player
>     345-353 create_object PALMTREE for every player
>   355 elseif ALPINE_MAP
>     356-362 create_object PINETREE
>     364-372 create_object PINETREE for every player
>     373-381 create_object PINETREE for every player
>   383 elseif FROZEN_MAP
>   385 else
>     386-392 create_object OAKTREE
>     394-402 create_object OAKTREE for every player
>     403-411 create_object OAKTREE for every player
>   413 endif of DESERT_MAP
>   415 if DESERT_MAP
>     416-422 create_object DORADO
>     423-429 create_object SNAPPER
>   430 elseif FROZEN_MAP
>     431-437 create_object SALMON
>     438-444 create_object SNAPPER
>   445 elseif ALPINE_MAP
>     446-452 create_object SALMON
>     453-459 create_object SNAPPER
>   460 else
>     461-467 create_object DORADO
>     468-474 create_object TUNA
>     475-481 create_object SNAPPER
>   482 endif of DESERT_MAP
>   484-490 create_object SHORE_FISH
>   492-500 create_object MARLIN1
>   502-510 create_object MARLIN2
>   512-519 if GOLDENHILL / else
>   521-548 create_object RELIC
>   552-557 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE, WHAT_IS_THAT
>   559-604 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / WHAT_IS_THAT: HAWK, MACAW, STORMY_DOG
>   612 if MEGARANDOM_MODE
>     620-626 create_object TOWN_CENTER for every player
>     628-631 dice: SCOUTS, SPEARMAN_
>     633-655 if SCOUTS / SPEARMAN_: SCOUT, SPEARMAN
>     662-666 dice: VEZICKA, MALAVEZICKA, NOTHING
>     667-671 dice: JUSTONE, JUSTTWO, JUSTTHREE
>     673-716 if VEZICKA / NOTHING / MALAVEZICKA: WATCH_TOWER, OUTPOST
>     724-727 dice: MOREVILLS, NORMALVILLS
>     728 if MOREVILLS
>       729-750 create_object VILLAGER for every player
>   ... more ...
> 1332-1350 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 1351-1360 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 1361-1418 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP, STONELIKESHIT, RANOUTOFGOLDDAMMIT, GOLDALMOSTGONE, GOLDTOOLITTLE, GOLDNOTSOGOOD, GOLDGOOD, GOLDENOUGH, GOLDALOT.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

After line 383:
```rms
create_object SNOWPINETREE
{
  number_of_objects          20
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players    8
}

create_object SNOWPINETREE /* straggler trees */
{
    number_of_objects             2
    set_gaia_object_only
    set_place_for_every_player
    min_distance_to_players       4
    max_distance_to_players       5
    min_distance_group_placement  2
}
create_object SNOWPINETREE
{
    number_of_objects             3
    set_gaia_object_only
    set_place_for_every_player
    min_distance_to_players       6
   max_distance_to_players       8
    min_distance_group_placement  2
}
```

---

### 660

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Reward good scouting with animals out on the map.
>
> The script has 21,151 characters in 1,017 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-105 <LAND_GENERATION>: 3 blocks, 0 `if`
> 106-499 <TERRAIN_GENERATION>: 31 blocks, 2 `if`
> 500-1017 <OBJECTS_GENERATION>: 29 blocks, 13 `if`
>   500 #define TCMODE
>   501-507 create_object TOWN_CENTER for every player
>   507 #define INGENTING #define NORMALVILLS
>   508-513 create_object VILLAGER for every player
>   514-533 if MEMORIES / CAMEL_ANIMAL: LEGIONARY, CAMEL_
>   534 #define NIC
>   535-539 dice: JUSTONE, JUSTTWO, JUSTTHREE
>   540 #define HOVINKO
>   544-551 create_object TOWN_CENTER for every player
>   553-559 create_object SCOUT for every player
>   561-572 create_object SHEEP for every player
>   574-584 create_object SHEEP for every player
>   586-597 create_object FORAGE for every player
>   599-615 create_object GOLD for every player
>   617-627 create_object STONE for every player
>   629-637 create_object SHEEP
>   639-650 create_object FORAGE
>   652-663 create_object DEER
>   665-673 create_object BOAR
>   675 if TINY_MAP
>     676-686 create_object GOLD
>     688-698 create_object STONE
>   699 else
>     700-713 create_object GOLD for every player
>     715-728 create_object STONE for every player
>     730-741 create_object GOLD for every player
>     743-754 create_object STONE for every player
>   755 endif of TINY_MAP
>   757-762 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE, AVIAN_SQUAD_FOUR
>   764 #const STORMY_DOG 862
>   765-789 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / AVIAN_SQUAD_FOUR: HAWK, MACAW, STORMY_DOG
>   791-797 create_object DORADO
>   798-804 create_object TUNA
>   805-811 create_object SNAPPER
>   812-829 dice: 2 chances
>   831-837 create_object SHORE_FISH
>   838-843 create_object RELIC
>   844-847 dice: AMERICANSTYLE, EUROPEANSTYLE
>   849-857 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE and 1 more
>   859-861 if SPLITNOMAD / STANDARD_RESOURCES
>   863-878 if DEATH_MATCH / else
>   880-882 if SPLITNOMAD / STANDARD_RESOURCES
>   884-907 if DEATH_MATCH / else
>   909-911 if SPLITNOMAD / STANDARD_RESOURCES
>   913-927 if DEATH_MATCH / else
>   ... more ...
>
> Names that exist: APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP, STONELIKESHIT.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 674:
```rms
create_object SHEEP
{
  number_of_groups      28
  number_of_objects       1
  set_loose_grouping
  set_gaia_object_only
  terrain_to_place_on    GRASS3
temp_min_distance_group_placement      37
}
```

---

### 661

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: With infinite resources nobody needs the part with oysters. Take it away there, but only there.
>
> The script has 225,452 characters in 8,476 lines. What stands where:
> 1-1895 before the first section: 0 blocks, 75 `if`
> 1896-2214 <PLAYER_SETUP>: 0 blocks, 5 `if`
> 2215-2296 <LAND_GENERATION>: 2 blocks, 0 `if`
> 2297-2305 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 2306-4640 <TERRAIN_GENERATION>: 228 blocks, 12 `if`
> 4641-4651 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 4652-8476 <OBJECTS_GENERATION>: 128 blocks, 60 `if`
>   ... more ...
>         7545 }
>         7547-7595 if EW_DARK: VILLAGER, PH_COMPOSITE_OFF, HOUSE
>         7597 if EW_FEUDAL
>           7598-7604 create_object FARM for every player
>           7610-7660 if ENABLE_FORAGERS: PH_GENERIC_OFF, MILL, VILLAGER
>           7666-7715 if ENABLE_HUNTERS: PH_GENERIC_OFF, MILL, VILLAGER
>           7721-7770 if ENABLE_FISHERMEN: PH_GENERIC_OFF, MILL, VILLAGER
>           7776-7814 if ENABLE_DOCK: PH_GENERIC_ON
>           7820-7829 create_object PH_GENERIC_OFF for every player
>           7831-7848 create_object MINING_CAMP for every player
>           7850-7865 create_object VILLAGER for every player
>           7871-7896 create_object LUMBER_CAMP for every player
>           7898-7917 create_object VILLAGER for every player
>           7919-7929 create_object PH_GENERIC_OFF for every player
>           7935-7961 create_object LUMBER_CAMP for every player
>           7963-7983 create_object VILLAGER for every player
>           7985-7995 create_object PH_GENERIC_OFF for every player
>           8001-8028 create_object LUMBER_CAMP for every player
>           8030-8051 create_object VILLAGER for every player
>           8053-8063 create_object PH_GENERIC_OFF for every player
>           8065-8093 create_object HOUSE for every player
>           8095-8121 create_object BARRACKS for every player
>           8123-8151 create_object BLACKSMITH for every player
>         8152 endif of EW_FEUDAL
>       8153 endif of EMPIRE_WARS
>       8155 #define AESTHETICS
>       8156 if AESTHETICS
>         8157-8161 create_object BIRD_A
>         8163-8167 create_object BIRD_B
>         8169-8198 create_object PH_GENERIC_ON
>         8200-8229 create_object PH_GENERIC_ON
>         8231-8247 create_object PH_WATER_ON
>         8249-8266 create_object PH_WATER_ON
>       8267 endif of AESTHETICS
>     8268 endif of EXTRA_STUFF
>     8270 if BALANCED_RELICS
>       8271 if LUDIKRIS_MAP
>         8272-8292 create_object RELIC
>       8293 else
>         8294-8428 create_object RELIC
>         8430-8459 create_object RELIC for every player
>       8460 endif of LUDIKRIS_MAP
>     8461 endif of BALANCED_RELICS
>   8462 endif of TERRAIN_DEBUGGING
>   8463-8476 if ANTIQUITY_MODE: OYSTERS
>
> Names that exist: WATER_A = 1, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF, SYMBIOSIS_D.
>
> Actor areas that are taken: 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1310 (BARRACKS), 1320 (BLACKSMITH), 500 (PH_GENERIC_ON), 501 (PH_WATER_ON), 502 (PH_WATER_ON), 101 (RELIC).
>
> Lines 8463 to 8476:
> ```rms
> if ANTIQUITY_MODE
>   create_object OYSTERS
> {
>   number_of_objects             1
>   number_of_groups 10
>   set_gaia_object_only
>   set_scaling_to_player_number
>   temp_min_distance_group_placement  1
>   min_distance_group_placement 4
>   actor_area_to_place_in 500
>   find_closest_to_map_center
>   terrain_to_place_on WATER_A
> }
> endif
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** There is no word for "not", so the first half after `if INFINITE_RESOURCES` stays empty, and `else` serves every other game. They stay as they were. `temp_min_distance_group_placement` keeps the groups of one block apart.

Instead of lines 8463 to 8476:
```rms
if INFINITE_RESOURCES
else
if ANTIQUITY_MODE
  create_object OYSTERS
{
  number_of_objects             1
  number_of_groups 10
  set_gaia_object_only
  set_scaling_to_player_number
  temp_min_distance_group_placement  1
  min_distance_group_placement 4
  actor_area_to_place_in 500
  find_closest_to_map_center
  terrain_to_place_on WATER_A
}
endif
endif
```

---

### 662

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make this fit for every map size.
>
> The script has 15,904 characters in 702 lines. What stands where:
> 1-8 before the first section: 0 blocks, 0 `if`
> 9-15 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 16-30 <LAND_GENERATION>: 1 blocks, 0 `if`
>   18 base_terrain DLC_BEACH3
>   20-28 create_player_lands
> 31-60 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 61-217 <TERRAIN_GENERATION>: 22 blocks, 0 `if`
> 218-231 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 232-702 <OBJECTS_GENERATION>: 27 blocks, 3 `if`
>
> Names that exist: WET_SAND = 80, ONGRID_PLACEHOLDER = 278, UNDERBURSH_JUNGLE = 77, OAK_BUSH_FOREST = 20.
>
> Actor areas that are taken: 11 (DLC_ORANGEBUSH), 87 (GOLD), 88 (GOLD), 89 (STONE), 6 (SHEEP).
>
> Lines 20 to 28:
> ```rms
> create_player_lands {
>   terrain_type WET_SAND
>   land_percent 68
>   base_size 6 left_border 10 right_border 10 top_border 10 bottom_border 10 land_percent 70
>   border_fuzziness 20
>   clumping_factor 15
>   zone 1
>   base_elevation 1
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 20 to 28:
```rms
create_player_lands {
  terrain_type WET_SAND
  land_percent 68
  base_size 6
  if TINY_MAP left_border 12 right_border 12 top_border 12 bottom_border 12 land_percent 68
  elseif SMALL_MAP left_border 11 right_border 11 top_border 11 bottom_border 11 land_percent 68
  elseif MEDIUM_MAP left_border 10 right_border 10 top_border 10 bottom_border 10 land_percent 70
  elseif LARGE_MAP left_border 9 right_border 9 top_border 9 bottom_border 9 land_percent 72
  elseif HUGE_MAP left_border 8 right_border 8 top_border 8 bottom_border 8 land_percent 80
  elseif GIGANTIC_MAP left_border 7 right_border 7 top_border 7 bottom_border 7 land_percent 83
  elseif LUDIKRIS_MAP left_border 5 right_border 5 top_border 5 bottom_border 5 land_percent 68
  endif
  border_fuzziness 20
  clumping_factor 15
  zone 1
  base_elevation 1
}
```

---

### 663

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make the sky alive. I think of this: macaw: 4.
>
> The script has 27,140 characters in 1,600 lines. What stands where:
> 1-6 before the first section: 0 blocks, 0 `if`
> 7-34 <PLAYER_SETUP>: 0 blocks, 3 `if`
> 35-456 <LAND_GENERATION>: 25 blocks, 0 `if`
> 457-1230 <TERRAIN_GENERATION>: 75 blocks, 0 `if`
> 1231-1539 <OBJECTS_GENERATION>: 3 blocks, 9 `if`
>   1233-1244 if INFINITE_RESOURCES / else: DLC_BOXTURTLE
>   1246 #define GNR_NORMALTC
>   1247 #define GNR_STARTVILLS
>   1248 #define GNR_CLASSICSCOUT
>   1249 #define GNR_REGICIDE_SPECIALTOWER
>   1250 #define GNR_GIVERELICS
>   1251 #define GNR_RELICMODERN_MEDIUM
>   1253 #define GNR_RESSUPERCLOSE
>   1254 #define GNR_EMP_NOBARRACKS
>   1255 #define GNR_EMP_LIMITTO5FARMS
>   1256 #define GNR_EMP_CLUMPLUMBER
>   1259 #const HERDABLE_A 1142
>   1260 #const HERDABLE_B 1142
>   1261 #const HUNTABLE 65
>   1262 #const LURABLE_A 1139
>   1263 #const LURABLE_B 1139
>   1264 #const STRAGGLER 1146
>   1265 #const PREDATOR_A 1137
>   1266 #const PREDATOR_B 1137
>   1267 #const FISH_A 455
>   1269 #define GNR_GIVEHERD_A
>   1270 #define GNR_HERD6_A
>   1271 #define GNR_GIVEHERD_B
>   1272 #define GNR_HERD2_B
>   1274 #define GNR_GIVELURES
>   1275 #define GNR_CLASSICLURES_ONE
>   1276 #define GNR_LUREDIST_SCL
>   1278 #define GNR_STARTINGGOLD
>   1279 #define GNR_STARTINGSTONE
>   1280 #define GNR_STARTGOLD4M
>   1281 #define GNR_STARTSTONE4M
>   1282 #define GNR_STARTGS_0WBLOCK
>   1285 #const LAYER_D 60
>   1287 #include_drs GeneratingObjects.inc
>   1309-1327 if BATTLE_ROYALE / INFINITE_RESOURCES / DEATH_MATCH / else: DEER
>   1331-1363 if BATTLE_ROYALE / INFINITE_RESOURCES / else: GOLD, STONE
>   1365-1397 if BATTLE_ROYALE / INFINITE_RESOURCES / DEATH_MATCH / else: FORAGE, DLC_RHINO
>   1399-1421 if EMPIRE_WARS / else: DLC_RAINTREE
>   1424-1432 create_object DLC_MANGROVE_TREE
>   1434-1447 create_object TRANSPORT_SHIP for every player
>   1449-1479 if EMPIRE_WARS / else: PACIFICHUT
>   1481-1493 if EMPIRE_WARS: FISHING_SHIP
>   1495-1511 if BATTLE_ROYALE / DEATH_MATCH / INFINITE_RESOURCES / else: DLC_TIGER
>   1515-1526 if INFINITE_RESOURCES / else: FISH_A
>   1528-1536 create_object DLC_ROCKBEACH
> 1540-1600 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: LAYER_L = 60, PACIFICHUT = 1088, LAYER_D = 60, GNR_STARTGS_0WBLOCK, GNR_STARTSTONE4M, GNR_STARTGOLD4M, GNR_STARTINGSTONE, GNR_STARTINGGOLD, GNR_LUREDIST_SCL, GNR_CLASSICLURES_ONE, GNR_GIVELURES, GNR_HERD2_B, GNR_GIVEHERD_B, GNR_HERD6_A, GNR_GIVEHERD_A, FISH_A = 455.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_scaling_to_map_size` makes the number grow with the map.

After line 1422:
```rms
create_object MACAW
{
   number_of_objects         4
   set_scaling_to_map_size
}
```

---

### 664

> **They ask:** The water is empty. Put fish into it. I think of this: shore fish, as many as find room.
>
> > *[Map of 13,564 characters, whole in the lesson itself.]*

**Vitruvius:** After the line `endif of DEATH_MATCH`, put this in:

```rms
/* fish */
create_object SHORE_FISH {
  number_of_objects 9320
  set_gaia_object_only
  temp_min_distance_group_placement 14
  min_distance_group_placement 2
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart. I have read it, not played it.

---

### 665

> **They ask:** Look at `create_terrain BEACH`. Make this fit for every map size.
>
> > *[Map of 13,994 characters, whole in the lesson itself.]*

**Vitruvius:** Take this out:

```rms
create_terrain BEACH
{
  base_terrain SHALLOW
number_of_tiles 180

number_of_clumps 30
}
```

and put this in its place:

```rms
create_terrain BEACH
{
  base_terrain SHALLOW
if TINY_MAP
number_of_tiles 140
elseif MEDIUM_MAP
number_of_tiles 180
else
number_of_tiles 200
endif

number_of_clumps 30
}
```

The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes. I have read it, not played it.

---

### 666

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The water is empty. Put fish into it. I think of this: shore fish: 25.
>
> The script has 25,976 characters in 1,251 lines. What stands where:
> 1-8 before the first section: 0 blocks, 0 `if`
> 9-12 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 13-82 <LAND_GENERATION>: 3 blocks, 1 `if`
> 83-228 <TERRAIN_GENERATION>: 2 blocks, 4 `if`
> 229-1235 <OBJECTS_GENERATION>: 17 blocks, 14 `if`
>   ... more ...
>       450-471 create_object VILLAGER for every player
>       473-495 create_object VILLAGER for every player
>     496 elseif NORMALVILLS
>       497-518 create_object VILLAGER for every player
>     519 endif of MOREVILLS
>     527-529 dice: HOUSE_GG
>     530-535 dice: BARRACKS_GG, ARCHERY_GG, STABLE_GG, NONE_GG
>     537-558 if HOUSE_GG: HOUSE
>     560-600 if BARRACKS_GG / ARCHERY_GG / STABLE_GG / NONE_GG: BARRACKS, ARCHERY_RANGE, STABLE
>     608 if DEATH_MATCH
>     609 else
>       610-617 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE
>       619-640 create_object SHEEP for every player
>       642-668 create_object SHEEP for every player
>       676-717 if DEATH_MATCH / else: DEER
>       718 set_loose_grouping
>       719 set_gaia_object_only
>       720 set_place_for_every_player
>       721 min_distance_to_players 10
>       722 max_distance_to_players 22
>     723 endif of DEATH_MATCH
>     724 }
>     732-751 if DEATH_MATCH / else / JELENULTRA / else
>   752 endif of MEGARANDOM_MODE
>   753-775 create_object BOAR for every player
>   783-797 if DEATH_MATCH / else
>   801-832 create_object FORAGE for every player
>   840-856 if DEATH_MATCH / else
>   858 if EL_DORADO
>   859 else
>     863-886 create_object GOLD for every player
>     890-918 create_object GOLD for every player
>     920-943 create_object GOLD for every player
>   945 endif of EL_DORADO
>   953-969 if DEATH_MATCH / else
>   971-1027 if EL_DORADO / else: STONE
>   1041-1045 dice: CAPTAINFINDECENT, CAPTAINFINBAD, CAPTAINFINOUCH
>   1046-1059 create_object DORADO
>   1060-1073 create_object TUNA
>   1074-1087 create_object SNAPPER
>   1089-1120 dice: 2 chances
>   1124-1132 create_object WOLF for every player
>   1134-1144 create_object WOLF
>   1146-1206 if DESERT_MAP / FROZEN_MAP / else: PALMTREE, SNOWPINETREE, OAKTREE
>   1208-1232 if DESERT_MAP / FROZEN_MAP / else: PALMTREE, SNOWPINETREE, OAKTREE
> 1236-1251 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: CAPTAINFINOUCH, CAPTAINFINBAD, CAPTAINFINDECENT, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP, STONELIKESHIT, RANOUTOFGOLDDAMMIT, GOLDALMOSTGONE, GOLDTOOLITTLE, GOLDNOTSOGOOD.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_scaling_to_map_size` makes the number grow with the map.

After line 1121:
```rms
create_object SHORE_FISH
{
  number_of_objects 25
     set_scaling_to_map_size
     min_distance_group_placement 5
     set_gaia_object_only
}
```

---

### 667

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make the ground prettier with small things. I think of this: rock: 250 groups of 20; skeleton: 250.
>
> The script has 26,393 characters in 1,395 lines. What stands where:
> 1-56 before the first section: 0 blocks, 4 `if`
> 57-65 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 66-414 <LAND_GENERATION>: 12 blocks, 0 `if`
> 415-480 <ELEVATION_GENERATION>: 0 blocks, 6 `if`
> 481-513 <CLIFF_GENERATION>: 0 blocks, 1 `if`
> 514-691 <TERRAIN_GENERATION>: 18 blocks, 0 `if`
> 692-709 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 710-1395 <OBJECTS_GENERATION>: 67 blocks, 2 `if`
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
>   849-863 create_object WOLF
>   868-876 create_object MOUNTAIN_1
>   878-886 create_object MOUNTAIN_2
>   890-897 create_object OAK_FOREST_TREE
>   899-906 create_object PINE_FOREST_TREE
>   908-915 create_object DESERT_TREE_A
>   917-924 create_object DESERT_TREE_B
>   926-933 create_object SNOW_PINE_TREE
>   935-942 create_object SNOW_TREE_A
>   946-965 create_object RELIC
>   967-975 create_object FORAGE
>   976-984 create_object FORAGE
>   985-993 create_object ORANGE_BUSH
>   995-1001 create_object GOLD
>   1003-1009 create_object STONE
>   1011-1021 create_object SHEEP
>   1023-1033 create_object TURKEY
>   1034-1044 create_object COW
>   1045-1055 create_object GOAT
>   1057-1063 create_object SEA_ROCKS_1
>   1065-1071 create_object SEA_ROCKS_2
>   1073-1081 create_object SHIPWRECK
>   1083-1091 create_object SHIPWRECK2
>   1093-1099 create_object FLOWERS_2
>   1101-1107 create_object FLOWERS_4
>   1109-1115 create_object FLOWERS_3
>   1117-1123 create_object FLOWERS_1
>   1125-1131 create_object FLOWER_BED
>   1133-1139 create_object GRASS_PATCH
>   1143-1149 create_object MARLIN1
>   1151-1157 create_object MARLIN2
>   1159-1164 create_object DORADO
>   ... more ...
>
> Names that exist: GRASS_PATCH = 709, WILD_CAMEL = 835, ZEBRA = 65, GOAT = 594, ORANGE_BUSH = 59, DESERT_TREE_B = 351, DESERT_TREE_A = 351, IBEX = 65, COW = 594, SNOW_TREE_A = 413, SNOW_LEAVES = 34, JUNK_SHIP = 15, OUTLAW = 158, PERCH = 53, M_LUMBERJACK = 123, F_LUMBERJACK = 218.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 864:
```rms
create_object ROCK
{
  number_of_objects 20
  number_of_groups 250
  group_variance 4
  set_scaling_to_map_size
  set_gaia_object_only
  terrain_to_place_on DIRT
  temp_min_distance_group_placement 25
  set_tight_grouping
}

create_object SKELETON
{
  number_of_objects 250
  set_scaling_to_map_size
  terrain_to_place_on DIRT
  temp_min_distance_group_placement 5
}
```

---

### 668

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Look at `create_object RELIC`. Let this follow the number of players.
>
> The script has 172,593 characters in 5,972 lines. What stands where:
> 1-1890 before the first section: 0 blocks, 75 `if`
> 1891-2177 <PLAYER_SETUP>: 0 blocks, 5 `if`
> 2178-2224 <LAND_GENERATION>: 2 blocks, 0 `if`
> 2225-2273 <ELEVATION_GENERATION>: 6 blocks, 0 `if`
> 2274-2455 <TERRAIN_GENERATION>: 18 blocks, 1 `if`
> 2456-2466 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 2467-5972 <OBJECTS_GENERATION>: 114 blocks, 54 `if`
>   ... more ...
>         5108 min_distance_to_players 1
>         5109 actor_area_to_place_in 2000
>         5111 actor_area 1000
>         5112 actor_area_radius 0
>         5114 avoid_actor_area 1000
>         5115 avoid_actor_area 5102
>         5116 avoid_actor_area 5103
>         5118-5125 if CENTRALISE_OBJECT / else
>         5126 }
>         5128-5176 if EW_DARK: VILLAGER, PH_COMPOSITE_OFF, HOUSE
>         5178 if EMPIRE_WARS
>           5179-5185 create_object FARM for every player
>           5191-5241 if ENABLE_FORAGERS: PH_GENERIC_OFF, MILL, VILLAGER
>           5247-5296 if ENABLE_HUNTERS: PH_GENERIC_OFF, MILL, VILLAGER
>           5302-5351 if ENABLE_FISHERMEN: PH_GENERIC_OFF, MILL, VILLAGER
>           5357-5394 if ENABLE_DOCK: PH_GENERIC_ON
>           5400-5409 create_object PH_GENERIC_OFF for every player
>           5411-5428 create_object MINING_CAMP for every player
>           5430-5445 create_object VILLAGER for every player
>           5451-5476 create_object LUMBER_CAMP for every player
>           5478-5497 create_object VILLAGER for every player
>           5499-5509 create_object PH_GENERIC_OFF for every player
>           5515-5541 create_object LUMBER_CAMP for every player
>           5543-5563 create_object VILLAGER for every player
>           5565-5575 create_object PH_GENERIC_OFF for every player
>           5581-5608 create_object LUMBER_CAMP for every player
>           5610-5631 create_object VILLAGER for every player
>           5633-5643 create_object PH_GENERIC_OFF for every player
>           5645-5673 create_object HOUSE for every player
>           5675-5701 create_object BARRACKS for every player
>           5703-5731 create_object BLACKSMITH for every player
>         5732 endif of EMPIRE_WARS
>       5733 endif of EMPIRE_WARS
>       5735 #define AESTHETICS
>       5736-5748 if AESTHETICS: BIRD_A, BIRD_B
>     5749 endif of EXTRA_STUFF
>     5751 if BALANCED_RELICS
>       5752 if LUDIKRIS_MAP
>         5753-5773 create_object RELIC
>       5774 else
>         5775-5914 create_object RELIC
>         5916-5969 create_object RELIC for every player
>       5970 endif of LUDIKRIS_MAP
>     5971 endif of BALANCED_RELICS
>   5972 endif of TERRAIN_DEBUGGING
>
> Names that exist: AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF, SYMBIOSIS_D, SYMBIOSIS_C.
>
> Actor areas that are taken: 1130 (PH_GENERIC_ON), 1010 (PH_GENERIC_OFF), 1011 (MINING_CAMP), 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1310 (BARRACKS), 1320 (BLACKSMITH), 101 (RELIC).
>
> Lines 5916 to 5969:
> ```rms
> create_object RELIC
>         {
>           set_place_for_every_player
>           set_gaia_object_only
>             number_of_objects 1
>
>           find_closest
> if TINY_MAP
>               min_distance_group_placement 26
> elseif SMALL_MAP
>               min_distance_group_placement 28
> elseif MEDIUM_MAP
>               min_distance_group_placement 32
> elseif LARGE_MAP
>               min_distance_group_placement 36
> elseif HUGE_MAP
>               min_distance_group_placement 40
> elseif GIGANTIC_MAP
>               min_distance_group_placement 42
> elseif LUDIKRIS_MAP
>             min_distance_group_placement 80
> endif
>
>           max_distance_to_other_zones 4
>           avoid_forest_zone 2
>           avoid_cliff_zone 2
>
>           actor_area 101
>           actor_area_radius 16
>
>           avoid_actor_area 100 /* Relic */
>           avoid_actor_area 802 /* Minimum Primary Gold Divider */
>           avoid_actor_area 812 /* Minimum Secondary Gold Divider */
>           avoid_actor_area 822 /* Minimum Tertiary Gold Divider */
>           avoid_actor_area 902 /* Minimum Primary Stone Divider */
>           avoid_actor_area 912 /* Minimum Secondary Stone Divider */
>           avoid_actor_area 5020
> if TINY_MAP
>               avoid_actor_area 6026
> elseif SMALL_MAP
>               avoid_actor_area 6028
> elseif MEDIUM_MAP
>               avoid_actor_area 6032
> elseif LARGE_MAP
>               avoid_actor_area 6036
> elseif HUGE_MAP
>               avoid_actor_area 6040
> elseif GIGANTIC_MAP
>               avoid_actor_area 6042
> elseif LUDIKRIS_MAP
>             avoid_actor_area 6080
> endif
>
>         }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the numbers of players in order and takes the first that is true. For four players nothing changes. `set_place_for_every_player` gives the same to each player.

Instead of lines 5916 to 5969:
> *[Map of 7,215 characters, whole in the lesson itself.]*

---

### 669

> **They ask:** For Regicide something is still missing: the part with villager, castle.
>
> > *[Map of 14,452 characters, whole in the lesson itself.]*

**Vitruvius:** After the second block `create_object PLANT`, put this in:

```rms
if REGICIDE
  create_object VILLAGER {
    number_of_objects 7
    set_place_for_every_player
    min_distance_to_players 6
    max_distance_to_players 7
    set_circular_placement
  }
  create_object CASTLE {
    set_place_for_every_player
    min_distance_to_players 10
    max_distance_to_players 10
    set_circular_placement
    min_distance_group_placement 2
    avoid_actor_area 1
  }
endif
```

All of it stands in `if REGICIDE`, so every other game stays as it was. `set_place_for_every_player` gives the same to each player. I have read it, not played it.

---

### 670

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add woods.
>
> The script has 258,182 characters in 9,521 lines. What stands where:
> 1-1924 before the first section: 0 blocks, 75 `if`
> 1925-2237 <PLAYER_SETUP>: 0 blocks, 7 `if`
> 2238-2311 <LAND_GENERATION>: 3 blocks, 1 `if`
> 2312-2342 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 2343-2377 <CLIFF_GENERATION>: 0 blocks, 1 `if`
> 2378-5276 <TERRAIN_GENERATION>: 275 blocks, 21 `if`
>   ... more ...
>         3198-3204 create_terrain PLACEHOLDER_TERRAIN
>         3206-3212 create_terrain PLACEHOLDER_TERRAIN
>         3214-3220 create_terrain PLACEHOLDER_TERRAIN
>         3222-3228 create_terrain PLACEHOLDER_TERRAIN
>         3230-3236 create_terrain PLACEHOLDER_TERRAIN
>         3238-3244 create_terrain PLACEHOLDER_TERRAIN
>       3245 endif of INVALID_FOREST
>       3247 if VALID_FOREST
>         3248-3291 create_terrain SPAWN_FOREST
>         3293-3312 if ENABLE_EXTRA_CLUMP: EXTRA_CLUMP_TERRAIN
>         3314-3357 create_terrain SPAWN_FOREST
>         3359-3378 if ENABLE_EXTRA_CLUMP: EXTRA_CLUMP_TERRAIN
>         3380-3423 create_terrain SPAWN_FOREST
>         3425-3444 if ENABLE_EXTRA_CLUMP: EXTRA_CLUMP_TERRAIN
>         3446-3489 create_terrain SPAWN_FOREST
>         3491-3510 if ENABLE_EXTRA_CLUMP: EXTRA_CLUMP_TERRAIN
>         3512-3555 create_terrain SPAWN_FOREST
>         3557-3576 if ENABLE_EXTRA_CLUMP: EXTRA_CLUMP_TERRAIN
>         3578-3621 create_terrain SPAWN_FOREST
>         3623-3642 if ENABLE_EXTRA_CLUMP: EXTRA_CLUMP_TERRAIN
>         3644-3687 create_terrain SPAWN_FOREST
>         3689-3708 if ENABLE_EXTRA_CLUMP: EXTRA_CLUMP_TERRAIN
>         3711-3730 if ENABLE_EXTRA_CLUMP: EXTRA_CLUMP_TERRAIN
>       3731 else
>         3732-3770 create_terrain SPAWN_FOREST
>       3771 endif of VALID_FOREST
>       3773 if DEBUG_MODE
>       3774 else
>         3775-3780 create_terrain SPAWN_TERRAIN
>         3782-3787 create_terrain SPAWN_TERRAIN
>         3789-3794 create_terrain SPAWN_TERRAIN
>         3796-3801 create_terrain SPAWN_TERRAIN
>         3803-3808 create_terrain SPAWN_TERRAIN
>         3810-3815 create_terrain SPAWN_TERRAIN
>         3817-3822 create_terrain SPAWN_TERRAIN
>         3824-3829 create_terrain SPAWN_TERRAIN
>         3831-3839 if ORIGIN_CONSTANT / else: SPAWN_TERRAIN
>         3841-3846 create_terrain SPAWN_TERRAIN
>         3848-3853 create_terrain SPAWN_TERRAIN
>         3855-3860 create_terrain SPAWN_TERRAIN
>         3862-3867 create_terrain SPAWN_TERRAIN
>         3869-3874 create_terrain SPAWN_TERRAIN
>         3876-3881 create_terrain SPAWN_TERRAIN
>         3883-3888 create_terrain SPAWN_TERRAIN
>         3890-3895 create_terrain SPAWN_TERRAIN
>   ... more ...
> 5277-9521 <OBJECTS_GENERATION>: 135 blocks, 72 `if`
>
> Names that exist: AVOID_SPAWN_SPECIFIC, ENABLE_AVOIDANCE, DYNAMIC_SIZE, REPLACE_H = 62, SPAWN_FOREST = 88, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B.
>
> Actor areas that are taken: 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1300 (HOUSE), 1310 (BARRACKS), 1320 (BLACKSMITH), 500 (PH_GENERIC_ON), 501 (PH_GENERIC_ON), 502 (PH_LAND_ON), 503 (PH_LAND_ON), 504 (TREE_DEAD), 505 (PH_LAND_ON), 506 (PH_HYBRID_ON), 101 (RELIC).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`. `set_avoid_player_start_areas` keeps it away from the towns.

After line 3709:
```rms
        create_terrain SPAWN_FOREST
        {
          base_terrain REPLACE_H

          if TEAMS_CONNECTED
            number_of_tiles 393
            number_of_clumps 17
            set_scale_by_groups
          else
            if DYNAMIC_SIZE
              if MEDIUM_MAP
                number_of_tiles 523
                number_of_clumps 24
              elseif LARGE_MAP
                number_of_tiles 495
                number_of_clumps 23
              elseif HUGE_MAP
                number_of_tiles 468
                number_of_clumps 23
              elseif LUDIKRIS_MAP
                number_of_tiles 2310
                number_of_clumps 101
              else
                number_of_tiles 550
                number_of_clumps 24
              endif
            else
              number_of_tiles 550
              number_of_clumps 24
            endif
          endif

          if AVOID_SPAWN
            set_avoid_player_start_areas
          endif

          if AVOID_SPAWN_SPECIFIC
            set_avoid_player_start_areas 20
          endif

          if ENABLE_AVOIDANCE
            spacing_to_other_terrain_types 0
          endif
        }
```

---

### 671

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make the sky alive.
>
> The script has 21,828 characters in 801 lines. What stands where:
> 1-12 before the first section: 0 blocks, 0 `if`
> 13-21 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 22-108 <LAND_GENERATION>: 6 blocks, 0 `if`
> 109-128 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 129-220 <TERRAIN_GENERATION>: 40 blocks, 1 `if`
> 221-239 <CONNECTION_GENERATION>: 0 blocks, 1 `if`
> 240-801 <OBJECTS_GENERATION>: 35 blocks, 4 `if`
>   243-247 create_object REED_TREE
>   248-254 create_object DLC_ELEPHANT
>   257-260 create_object TOWN_CENTER for every player
>   262-271 create_object BLANKOBJECT for every player
>   272-281 create_object BLANKOBJECT for every player
>   282-291 create_object BLANKOBJECT for every player
>   292-301 create_object BLANKOBJECT for every player
>   302-311 create_object BLANKOBJECT for every player
>   312-321 create_object BLANKOBJECT for every player
>   323-331 create_object BLANKOBJECT for every player
>   333-339 create_object VILLAGER for every player
>   341-347 create_object SCOUT for every player
>   349-371 if REGICIDE: KING, VILLAGER, CASTLE
>   373-375 if EMPIRE_WARS
>   377-379 if INFINITE_RESOURCES / DEFEND_WONDER
>   382-395 create_object DLC_ORANGEBUSH for every player
>   398-417 create_object GOLD for every player
>   418-426 create_object BLANKOBJECT for every player
>   428-448 create_object GOLD for every player
>   450-472 create_object GOLD for every player
>   474-495 create_object STONE for every player
>   497-519 create_object STONE for every player
>   521 if DEATH_MATCH
>   522 else
>     525-535 create_object DLC_GOAT for every player
>     536-542 create_object DLC_GOAT for every player
>     545-556 create_object DLC_GOAT for every player
>     558-574 create_object DLC_OSTRICH for every player
>     576-592 create_object DLC_LION for every player
>   594 endif of DEATH_MATCH
>   599-625 create_object RELIC
>   628-632 create_object SHORE_FISH
>   633-638 create_object SALMON
>   641-670 create_object GOLD
>   673-706 create_object STONE
>   708 if DEATH_MATCH
>   709 else
>     711-734 if TINY_MAP / else: DLC_GOAT, DLC_OSTRICH
>     737-750 create_object DLC_LION
>     753-761 create_object PALMTREE for every player
>     762-770 create_object PALMTREE for every player
>   771 endif of DEATH_MATCH
>   774-784 create_object TREE_F
>   785-795 create_object TREE_I
>   798-801 create_object DLC_VULTURE
>
> Names that exist: FALCON = 1056, DEATH_MATCH, BLANKOBJECT = 647, ONGRID_PLACEHOLDER_2 = 1613, DRY_BUSH = 1365, REED_TREE = 1350, SAND = 79, PLACEHOLDER_1 = 16.
>
> Actor areas that are taken: 6009 (BLANKOBJECT), 6011 (BLANKOBJECT), 6013 (BLANKOBJECT), 6015 (BLANKOBJECT), 6017 (BLANKOBJECT), 6020 (BLANKOBJECT), 6023 (BLANKOBJECT), 14 (DLC_ORANGEBUSH), 12 (GOLD), 1212 (BLANKOBJECT), 61 (GOLD), 62 (GOLD), 63 (STONE), 65 (STONE), 6 (DLC_GOAT).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_scaling_to_map_size` makes the number grow with the map.

After line 801:
```rms
create_object HAWK {
  number_of_objects 2
  set_scaling_to_map_size
}
create_object FALCON {
  number_of_objects 2
  set_scaling_to_map_size
}
```

---

[Next page](grow_v1_33.md)
