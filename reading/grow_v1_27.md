# For the next class: a finished map grows, piece by piece, page 27 of 34

### 551

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make this fit for every map size.
>
> The script has 50,828 characters in 1,477 lines. What stands where:
> 1-81 before the first section: 0 blocks, 2 `if`
> 82-98 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 99-133 <LAND_GENERATION>: 2 blocks, 0 `if`
>   100 base_terrain RESTRICTIVE_TERRAIN
>   102-117 create_land
>   119-132 create_player_lands
> 134-143 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 144-147 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 148-414 <TERRAIN_GENERATION>: 57 blocks, 0 `if`
> 415-416 <CONNECTION_GENERATION>: 0 blocks, 0 `if`
> 417-1477 <OBJECTS_GENERATION>: 24 blocks, 6 `if`
>   418 if TERRAIN_DEBUGGING
>   419 else
>     420 #define PRELIMINARIES
>     421 if PRELIMINARIES
>       422 #const RESOURCE_SPACING_DEFAULT 10
>       423 #const RESOURCE_SPACING_FAR 18
>       424 #const RESOURCE_RESTRICTION 2
>       426 #include_drs includes/object_setup.inc
>       427 #include_drs includes/market_objects.inc
>       429 #const STONEHENGE 1979
>       430-438 create_object STONEHENGE
>       440-448 create_object PLACEHOLDER_GENERIC
>       450-458 create_object PLACEHOLDER_GENERIC
>       460-468 create_object PLACEHOLDER_GENERIC
>       470-478 create_object PLACEHOLDER_GENERIC
>       480-488 create_object PLACEHOLDER_GENERIC
>       490-498 create_object PLACEHOLDER_GENERIC
>     499 endif of PRELIMINARIES
>     501 #include_drs includes/town_centres.inc
>     502 #include_drs includes/villagers.inc
>     503 #include_drs includes/scouts.inc
>     504 #include_drs includes/walls.inc
>     506 #include_drs includes/defend_wonder.inc
>     507 #include_drs includes/regicide.inc
>     508 #include_drs includes/capture_relic.inc
>     510 if NOMAD_START
>     511 else
>       512 #include_drs includes/stragglers.inc
>       515 #const GOLD_PRIMARY_SIZE 4
>       516 #const GOLD_PRIMARY_RADIUS 1
>       517 #const GOLD_PRIMARY_DISTANCE 12
>       519 #const GOLD_PRIMARY_ZONE_DISTANCE 4
>       520 #const GOLD_PRIMARY_FOREST_DISTANCE 2
>       521 #const GOLD_PRIMARY_CLIFF_DISTANCE 2
>       522 #const GOLD_PRIMARY_EDGE_DISTANCE 4
>       524-591 create_object GOLD for every player
>       593-638 if EMPIRE_WARS_MODE / else: PLACEHOLDER_GENERIC
>       641 #const FORAGE_BUSH_PRIMARY_SIZE 4
>       642 #const FORAGE_BUSH_PRIMARY_RADIUS 1
>       643 #const FORAGE_BUSH_PRIMARY_DISTANCE 6
>       645 #const FORAGE_BUSH_PRIMARY_ZONE_DISTANCE 4
>       646 #const FORAGE_BUSH_PRIMARY_FOREST_DISTANCE 2
>       647 #const FORAGE_BUSH_PRIMARY_CLIFF_DISTANCE 2
>       648 #const FORAGE_BUSH_PRIMARY_EDGE_DISTANCE 4
>       650-718 create_object FORAGE_BUSH for every player
>   ... more ...
>
> Names that exist: SPAWN_TERRAIN = 9, MIDDLE_TERRAIN = 0, AESTHETICS, BUILDING_DISTANCE = 6, LUMBER_CAMP_CAA_A = 7001, EMPIRE_WARS_WOOD_IGNORE, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 0, LUREABLE_DISTANCE = 12, HERDABLE_DISTANCE = 14, HERDABLE_STARTING_COUNT_FOUR, FORAGE_BUSH_PRIMARY_EDGE_DISTANCE = 4, FORAGE_BUSH_PRIMARY_CLIFF_DISTANCE = 2, FORAGE_BUSH_PRIMARY_FOREST_DISTANCE = 2.
>
> Actor areas that are taken: 10201 (PLACEHOLDER_GENERIC), 100 (FORAGE_BUSH), 10102 (PLACEHOLDER_GENERIC), 10100 (PLACEHOLDER_GENERIC), 10101 (PLACEHOLDER_GENERIC), 1000 (FORAGE_BUSH), 11000 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1011 (GOLD), 11011 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1040 (HUNTABLE_SMALL_B), 1050 (LUREABLE_B), 1500 (RELIC).
>
> Lines 102 to 117:
> ```rms
> create_land
>   {
>     terrain_type MIDDLE_TERRAIN
>     land_percent 100
>     base_size 10
>       left_border 20
>       right_border 20
>       top_border 20
>       bottom_border 20
>
>     land_position 50 50
>     other_zone_avoidance_distance 1
>     zone 100
>     base_elevation 4
>     land_id 420
>   }
> ```
>
> Lines 119 to 132:
> ```rms
> create_player_lands
>   {
>     terrain_type SPAWN_TERRAIN
>     number_of_tiles 512
>     base_size 9
>     clumping_factor 15
>     top_border 8
>     left_border 8
>     right_border 8
>     bottom_border 8
>     base_elevation 2
>     other_zone_avoidance_distance 1
>       circle_radius 29 0
>   }
> ```
>
> Lines 1435 to 1451:
> ```rms
> create_object RELIC
>     {
>       place_on_specific_land_id 420
>       set_gaia_object_only
>         number_of_objects 7
>
>       max_distance_to_players 16
>       set_circular_placement
>       temp_min_distance_group_placement 6
>
>       actor_area 1500
>       actor_area_radius 1
>
>       avoid_actor_area 10102 /* Minimum Primary Forage Bush Distance */
>       avoid_actor_area 10202 /* Minimum Primary Gold Distance */
>       avoid_actor_area 10302 /* Minimum Primary Stone Distance */
>     }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes. `temp_min_distance_group_placement` keeps the groups of one block apart.

Instead of lines 102 to 117:
```rms
  create_land
  {
    terrain_type MIDDLE_TERRAIN
    land_percent 100
    base_size 10

    if LUDIKRIS_MAP
      left_border 17
      right_border 17
      top_border 17
      bottom_border 17
    else
      left_border 20
      right_border 20
      top_border 20
      bottom_border 20
    endif

    land_position 50 50
    other_zone_avoidance_distance 1
    zone 100
    base_elevation 4
    land_id 420
  }
```

Instead of lines 119 to 132:
```rms
  create_player_lands
  {
    terrain_type SPAWN_TERRAIN
    number_of_tiles 512
    base_size 9
    clumping_factor 15
    top_border 8
    left_border 8
    right_border 8
    bottom_border 8
    base_elevation 2
    other_zone_avoidance_distance 1

    if MAPSIZE_MINI
      circle_radius 27 0
    elseif MAPSIZE_TINY
      circle_radius 28 0
    elseif MAPSIZE_SMALL
      circle_radius 28 0
    elseif MAPSIZE_MEDIUM
      circle_radius 29 0
    elseif MAPSIZE_NORMAL
      circle_radius 30 0
    elseif MAPSIZE_LARGE
      circle_radius 31 0
    elseif MAPSIZE_HUGE
      circle_radius 32 0
    elseif MAPSIZE_GIANT
      circle_radius 32 0
    elseif MAPSIZE_MASSIVE
      circle_radius 32 0
    elseif MAPSIZE_ENORMOUS
      circle_radius 32 0
    elseif MAPSIZE_COLOSSAL
      circle_radius 32 0
    elseif MAPSIZE_INCREDIBLE
      circle_radius 32 0
    elseif MAPSIZE_MONSTROUS
      circle_radius 32 0
    elseif MAPSIZE_LUDICROUS
      circle_radius 35 0
    endif
  }
```

Instead of lines 1435 to 1451:
```rms
    create_object RELIC
    {
      place_on_specific_land_id 420
      set_gaia_object_only

      if MAPSIZE_MINI
        number_of_objects 3
      elseif MAPSIZE_TINY
        number_of_objects 5
      elseif MAPSIZE_SMALL
        number_of_objects 6
      elseif MAPSIZE_MEDIUM
        number_of_objects 7
      elseif MAPSIZE_NORMAL
        number_of_objects 8
      elseif MAPSIZE_LARGE
        number_of_objects 9
      elseif MAPSIZE_HUGE
        number_of_objects 10
      elseif MAPSIZE_GIANT
        number_of_objects 10
      elseif MAPSIZE_MASSIVE
        number_of_objects 11
      elseif MAPSIZE_ENORMOUS
        number_of_objects 12
      elseif MAPSIZE_COLOSSAL
        number_of_objects 13
      elseif MAPSIZE_INCREDIBLE
        number_of_objects 14
      elseif MAPSIZE_MONSTROUS
        number_of_objects 16
      elseif MAPSIZE_LUDICROUS
        number_of_objects 19
      endif

      max_distance_to_players 16
      set_circular_placement
      temp_min_distance_group_placement 6

      actor_area 1500
      actor_area_radius 1

      avoid_actor_area 10102 /* Minimum Primary Forage Bush Distance */
      avoid_actor_area 10202 /* Minimum Primary Gold Distance */
      avoid_actor_area 10302 /* Minimum Primary Stone Distance */
    }
```

---

### 552

> **They ask:** Connect the players.
>
> > *[Map of 13,071 characters, whole in the lesson itself.]*

**Vitruvius:** After the block `create_elevation 7`, put this in:

```rms
<CONNECTION_GENERATION>
create_connect_all_players_land
{
  replace_terrain GRASS         GRASS
  replace_terrain GRASS2        GRASS2
  replace_terrain GRASS3        GRASS3
  replace_terrain FOREST        GRASS3
  replace_terrain JUNGLE        GRASS3

  terrain_cost    FOREST        2
  terrain_cost    JUNGLE        2
  terrain_cost    GRASS         1
  terrain_cost    GRASS2        1
  terrain_cost    GRASS3        1
  terrain_size    FOREST        2       1
  terrain_size    JUNGLE        2       1
  terrain_size    GRASS         1       0
  terrain_size    GRASS2        1       0
  terrain_size    GRASS3        1       0
}

create_connect_teams_lands
{
  replace_terrain GRASS         GRASS
  replace_terrain GRASS2        GRASS2
  replace_terrain GRASS3        GRASS3
  replace_terrain WATER         SHALLOW
  replace_terrain MED_WATER     SHALLOW
  replace_terrain DEEP_WATER    SHALLOW
  replace_terrain FOREST        GRASS
  replace_terrain JUNGLE        GRASS3
  terrain_cost    WATER         7
  terrain_cost    MED_WATER     7
  terrain_cost    DEEP_WATER    7
  terrain_cost    FOREST        4
  terrain_cost    JUNGLE        4
  terrain_cost    GRASS         2
  terrain_cost    BEACH         4
  terrain_size    WATER         2       1
  terrain_size    MED_WATER     2       1
  terrain_size    DEEP_WATER    2       1
  terrain_size    GRASS         1       0
  terrain_size    GRASS2        1       0
  terrain_size    GRASS3        1       0
  terrain_size    FOREST        2       1
  terrain_size    JUNGLE        2       1
}
```

It is a section of its own, and it stands where the game expects it. I have read it, not played it.

---

### 553

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Look at `if SAFE_LUREABLE: PH_GENERIC_OFF`. We also want to play this on Tiny and on the largest maps. Let the numbers follow the size.
>
> The script has 177,732 characters in 6,115 lines. What stands where:
> 1-1890 before the first section: 0 blocks, 75 `if`
> 1891-2177 <PLAYER_SETUP>: 0 blocks, 5 `if`
> 2178-2224 <LAND_GENERATION>: 2 blocks, 0 `if`
> 2225-2273 <ELEVATION_GENERATION>: 6 blocks, 0 `if`
> 2274-2455 <TERRAIN_GENERATION>: 18 blocks, 1 `if`
> 2456-2466 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 2467-6115 <OBJECTS_GENERATION>: 114 blocks, 54 `if`
>   2468 if TERRAIN_DEBUGGING
>   2469 else
>     2470 if PRELIMINARIES
>       2471-2494 create_object PH_GENERIC_OFF
>       2496-2527 if ENABLE_EDGE: PH_GENERIC_OFF
>       2529-2539 if SAFE_LUREABLE: PH_GENERIC_OFF
>       2541-2564 create_object PH_GENERIC_OFF
>       2566 if COLLAPSE
>         2567-2576 create_object PH_GENERIC_OFF for every player
>         2578-2587 create_object PH_GENERIC_OFF for every player
>         2589-2598 create_object PH_GENERIC_OFF for every player
>         2600-2609 create_object PH_GENERIC_OFF for every player
>         2611-2620 create_object PH_GENERIC_OFF for every player
>         2622-2631 create_object PH_GENERIC_OFF for every player
>         2633-2642 create_object PH_GENERIC_OFF for every player
>         2644-2653 create_object PH_GENERIC_OFF for every player
>         2655-2664 create_object PH_GENERIC_OFF for every player
>         2666-2675 create_object PH_GENERIC_OFF for every player
>         2677-2686 create_object PH_GENERIC_OFF for every player
>         2688-2697 create_object PH_GENERIC_OFF for every player
>         2699-2708 create_object PH_GENERIC_OFF for every player
>         2710-2719 create_object PH_GENERIC_OFF for every player
>         2721-2730 create_object PH_GENERIC_OFF for every player
>         2732-2741 create_object PH_GENERIC_OFF for every player
>         2743-2752 create_object PH_GENERIC_OFF for every player
>         2754-2763 create_object PH_GENERIC_OFF for every player
>         2765-2774 create_object PH_GENERIC_OFF for every player
>         2776-2785 create_object PH_GENERIC_OFF for every player
>         2787-2796 create_object PH_GENERIC_OFF for every player
>         2798-2807 create_object PH_GENERIC_OFF for every player
>         2809-2818 create_object PH_GENERIC_OFF for every player
>         2820-2829 create_object PH_GENERIC_OFF for every player
>         2831-2840 create_object PH_GENERIC_OFF for every player
>         2842-2851 create_object PH_GENERIC_OFF for every player
>         2853-2862 create_object PH_GENERIC_OFF for every player
>         2864-2873 create_object PH_GENERIC_OFF for every player
>         2875-2884 create_object PH_GENERIC_OFF for every player
>         2886-2895 create_object PH_GENERIC_OFF for every player
>         2897-2906 create_object PH_GENERIC_OFF for every player
>         2908-2917 create_object PH_GENERIC_OFF for every player
>         2919-2928 create_object PH_GENERIC_OFF for every player
>         2930-2939 create_object PH_GENERIC_OFF for every player
>         2941-2950 create_object PH_GENERIC_OFF for every player
>         2952-2961 create_object PH_GENERIC_OFF for every player
>         2963-2972 create_object PH_GENERIC_OFF for every player
>   ... more ...
>
> Names that exist: PH_GENERIC_OFF = 649, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF, SYMBIOSIS_D.
>
> Actor areas that are taken: 1130 (PH_GENERIC_ON), 1010 (PH_GENERIC_OFF), 1011 (MINING_CAMP), 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1310 (BARRACKS), 1320 (BLACKSMITH), 101 (RELIC).
>
> Lines 2529 to 2539:
> ```rms
> if SAFE_LUREABLE
>         create_object PH_GENERIC_OFF /* Lureable Blocker */
>         {
>           min_distance_to_players 0
>           max_distance_to_players 0
>           place_on_specific_land_id 420
>
>           actor_area 5030
>             actor_area_radius 59
>         }
> endif
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 2529 to 2539:
```rms
      if SAFE_LUREABLE
        create_object PH_GENERIC_OFF /* Lureable Blocker */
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
            actor_area_radius 88
          elseif LUDIKRIS_MAP
            if CLOSE_PROXIMITY
              actor_area_radius 163
            else
              actor_area_radius 0
            endif
          endif
        }
      endif
```

---

### 554

> **They ask:** A lone scout should be in danger. Add predators. Give me the whole map.
>
> > *[Map of 7,044 characters, whole in the lesson itself.]*

**Vitruvius:** > *[Map of 7,234 characters, whole in the lesson itself.]*

Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart. The rest is as it was. I have read it, not played it.

---

### 555

> **They ask:** The players have too little gold or stone at home. Help them, all alike.
>
> > *[Map of 12,095 characters, whole in the lesson itself.]*

**Vitruvius:** After the second block `create_object TUNA`, put this in:

```rms
create_object GOLD {
  number_of_objects 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 15
  min_distance_group_placement 5
  max_distance_to_other_zones 5
  terrain_to_place_on GRASS2
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player. I have read it, not played it.

---

### 556

> **They ask:** Let it work with Regicide as well. Other games must stay as they are.
>
> > *[Map of 3,767 characters, whole in the lesson itself.]*

**Vitruvius:** After the block `create_object SCOUT`, put this in:

```rms
if REGICIDE

create_object VILLAGER
{
number_of_objects 7
set_place_for_every_player
min_distance_to_players 6
max_distance_to_players 7
}

create_object KING
{
set_place_for_every_player
min_distance_to_players 6
max_distance_to_players 7
}

create_object CASTLE
{
set_place_for_every_player
min_distance_to_players 10
max_distance_to_players 11
}

endif
```

All of it stands in `if REGICIDE`, so every other game stays as it was. `set_place_for_every_player` gives the same to each player.

> **They ask:** Now this: The open ground is too bare. Scatter single trees.

**Vitruvius:** After the block `create_object FORAGE`, put this in:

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

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

> **They ask:** That works. Add patches of other ground. I think of this: shallow, 100 percent in 100 clumps; shallow, 100 percent in 100 clumps.

**Vitruvius:** Right below the line `<TERRAIN_GENERATION>`, put this in:

```rms
create_terrain SHALLOW
{
base_terrain DESERT
land_percent 100
number_of_clumps 100
height_limits 0 0
spacing_to_other_terrain_types 1
}

create_terrain SHALLOW
{
base_terrain DESERT
land_percent 100
number_of_clumps 100
height_limits 0 0
spacing_to_other_terrain_types 1
}
```

Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

> **They ask:** Good. It is too safe out there. Add wild beasts. I think of this: wolf: 1.

**Vitruvius:** After the block `create_object FORAGE`, put this in:

```rms
create_object WOLF
{
terrain_to_place_on DIRT3
number_of_groups 2
number_of_objects 1
set_loose_grouping
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 20
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

> **They ask:** Now the whole file, with everything in it.

**Vitruvius:** Here it is, with Regicide, loose trees, patches of other ground and the wild beasts in their places:

> *[Map of 4,942 characters, whole in the lesson itself.]*

I have read it, not played it. Make it a few times and look at it before you show it to friends.

---

### 557

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Let it work with Regicide as well. Other games must stay as they are.
>
> The script has 40,867 characters in 816 lines. What stands where:
> 1-59 before the first section: 0 blocks, 2 `if`
> 60-88 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 89-190 <LAND_GENERATION>: 10 blocks, 0 `if`
> 191-210 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 211-324 <TERRAIN_GENERATION>: 11 blocks, 1 `if`
> 325-433 <CONNECTION_GENERATION>: 8 blocks, 0 `if`
> 434-816 <OBJECTS_GENERATION>: 30 blocks, 0 `if`
>   436-444 create_object WALL
>   446-451 create_object VILLAGER for every player
>   453-459 create_object BIRDS_A
>   460-466 create_object BIRDS_B
>   468-480 create_object CASTLE_RUINS
>   481-491 create_object RUBBLE_1_X_1
>   493-503 create_object T_WORKSHOP
>   505-520 create_object SIEGE_WORKSHOP
>   521-533 create_object BARRACKS_F
>   534-546 create_object BLACKSMITH
>   547-559 create_object STABLE
>   560-572 create_object ARCHERY_RANGE
>   574-585 create_object MARKET_STALL
>   587-597 create_object GOODS
>   599-613 create_object HOUSE_F
>   615-627 create_object RUBBLE_1_X_1
>   628-639 create_object RUBBLE_2_X_2
>   640-652 create_object CRATER
>   654-663 create_object RELIC
>   665-676 create_object HERDABLE_A
>   677-688 create_object HERDABLE_B
>   690-701 create_object HUNTABLE
>   703-714 create_object LURABLE_A
>   715-726 create_object LURABLE_B
>   728-734 create_object PREDATOR_A
>   735-741 create_object PREDATOR_B
>   743 if INFINITE_RESOURCES
>   744 else
>     745-761 create_object TEMPOBJECT
>     762-779 create_object STONE
>     780-797 create_object GOLD
>     798-815 create_object KERICEK
>   816 endif of INFINITE_RESOURCES
>
> Names that exist: CASTLE_RUINS = 1837, MARKET_STALL = 2284, GOODS = 1321, T_WORKSHOP = 1647, TEMP_TERRAIN = 128, TEMPOBJECT = 278, LENGTH = 80, PH_EXTENDEDSEASONS, PH_AUTUMN_B, PH_ASIAN_B, PH_ASIAN, PH_TROPHICALEAST, PH_TROPHICALSOUTH_B, PH_TROPHICALSOUTH, PH_FROZEN, PH_AUTUMN.
>
> Actor areas that are taken: 99 (WALL), 9999 (CASTLE_RUINS), 700 (T_WORKSHOP), 5000 (SIEGE_WORKSHOP), 5002 (MARKET_STALL), 660 (HOUSE_F), 666 (RUBBLE_1_X_1), 777 (RUBBLE_2_X_2), 888 (CRATER), 6000 (TEMPOBJECT).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** All of it stands in `if REGICIDE`, so every other game stays as it was. `set_place_for_every_player` gives the same to each player.

After line 444:
```rms
/* Regicide game mode - spawns KING when Regicide is active */
if REGICIDE
create_object KING
{
  set_place_for_every_player          /* Places KING for each player land */
  min_distance_to_players       4    /* Minimum distance of KING generation from player origin */
  find_closest                         /* Placed at closest valid location to land origin */
}
endif
```

---

### 558

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make the map fit for Regicide too.
>
> The script has 162,544 characters in 8,610 lines. What stands where:
> 4-31 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 32-2562 <LAND_GENERATION>: 109 blocks, 4 `if`
> 2563-3291 <TERRAIN_GENERATION>: 78 blocks, 2 `if`
> 3292-3319 <ELEVATION_GENERATION>: 1 blocks, 2 `if`
> 3320-8610 <OBJECTS_GENERATION>: 460 blocks, 3 `if`
>   3344-3352 create_object ATTILA_THE_HUN for every player
>   3354 #const ALARIC_THE_GOTH 223
>   3356-3363 create_object ALARIC_THE_GOTH for every player
>   3366 #const STRANGETRADE 1647
>   3368 #const STRANGETORCH 1377
>   3370 #const NOVASOCHA 1279
>   3372 #const BROKENCARTIE 858
>   3373 #const GOODSIES 1321
>   3374 #const NICEPAV_A 624
>   3375 #const NICEPAV_B 625
>   3376 #const NICEPAV_C 626
>   3378 #const SOMEBARRELS 1330
>   3379 #const PEKNASOCHA 1279
>   3383 #const BLANKOBJECT 647
>   3385-3393 create_object BLANKOBJECT
>   3395-3403 create_object BLANKOBJECT
>   3405-3414 create_object CASTLE
>   3423-3432 if MAPSIZE_TINY / MAPSIZE_SMALL / MAPSIZE_MEDIUM / else
>   3434-3442 create_object STRANGETRADE
>   3444-3452 create_object MAP_REVEALER
>   3454-3462 create_object STRANGETORCH
>   3464-3473 create_object MAP_REVEALER
>   3475-3486 create_object ROMAN_RUINS
>   3488-3497 create_object SKELETON
>   3499-3507 create_object GOODSIES
>   3509-3516 create_object BROKENCARTIE
>   3518-3528 create_object CYPRESS_TREE
>   3530-3540 create_object OLIVE_TREE
>   3542-3550 create_object GUARD_TOWER
>   3552-3561 create_object STRANGETRADE
>   3563-3571 create_object MAP_REVEALER
>   3573-3581 create_object STRANGETORCH
>   3583-3592 create_object MAP_REVEALER
>   3594-3605 create_object ROMAN_RUINS
>   3607-3616 create_object SKELETON
>   3618-3626 create_object GOODSIES
>   3628-3635 create_object BROKENCARTIE
>   3637-3647 create_object CYPRESS_TREE
>   3649-3659 create_object OLIVE_TREE
>   3661-3669 create_object GUARD_TOWER
>   3671-3681 create_object STRANGETRADE
>   3683-3691 create_object MAP_REVEALER
>   3693-3701 create_object STRANGETORCH
>   3703-3712 create_object MAP_REVEALER
>   3714-3725 create_object ROMAN_RUINS
>   ... more ...
>
> Names that exist: FOR_CASTLEPUSH20, FOR_CASTLEPUSH18, FOR_CASTLEPUSH16, ACTIVATE_MIL_MEDIUM, ACTIVATE_MIL_SMALL, ACTIVATE_TRADE_MEDIUM, ACTIVATE_TRADE_SMALL, BLANKOBJECT = 647, PEKNASOCHA = 1279, SOMEBARRELS = 1330, NICEPAV_C = 626, NICEPAV_B = 625, NICEPAV_A = 624, GOODSIES = 1321, BROKENCARTIE = 858, NOVASOCHA = 1279.
>
> Actor areas that are taken: 920 (CASTLE), 921 (FLAG_C), 923 (FLAG_E), 922 (FLAG_D), 930 (CASTLE), 931 (FLAG_C), 933 (FLAG_E), 932 (FLAG_D), 940 (CASTLE), 941 (FLAG_C), 943 (FLAG_E), 942 (FLAG_D), 950 (CASTLE), 951 (FLAG_C), 953 (FLAG_E), 952 (FLAG_D).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** All of it stands in `if REGICIDE`, so every other game stays as it was. `set_place_for_every_player` gives the same to each player.

After line 3364:
```rms
if REGICIDE

create_object KING
{
   number_of_objects 1
   set_place_for_every_player
   find_closest
   max_distance_to_players 20
   min_distance_to_map_edge  7
}

endif
```

---

### 559

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The ground looks painted with one brush. Mix it. I think of this: snow light.
>
> The script has 44,877 characters in 1,177 lines. What stands where:
> 1-71 before the first section: 0 blocks, 2 `if`
> 72-88 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 89-262 <LAND_GENERATION>: 70 blocks, 1 `if`
> 263-302 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 303-306 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 307-553 <TERRAIN_GENERATION>: 35 blocks, 0 `if`
>   308 #include_drs includes/colour.inc
>   309 color_correction COLOUR_MOOD
>   311 create_terrain MOUNTAIN_TERRAIN
>   312 create_terrain MOUNTAIN_TERRAIN
>   313 create_terrain MOUNTAIN_TERRAIN
>   314 create_terrain MOUNTAIN_TERRAIN
>   316-324 create_terrain SNOW_STRONG
>   326-333 create_terrain SNOW
>   336-344 create_terrain BASE_FOREST
>   346 #const PLAYER_FOREST_TILES 120
>   347 #const PLAYER_FOREST_CLUMPS 4
>   348 #const PLAYER_FOREST_AVOIDANCE 6
>   349 #const PLAYER_FOREST_AVOIDANCE_EXTERNAL 0
>   350 #const PLAYER_FOREST_MIN_HEIGHT 0
>   351 #const PLAYER_FOREST_MAX_HEIGHT 7
>   352 #const PLAYER_FOREST_SPAWN_AVOIDANCE 0
>   353 #const PLAYER_FOREST_TEAM_DEDUCTION 0.72
>   354 #const PLAYER_FOREST_POND_TILES 8
>   355 #const PLAYER_FOREST_POND_CLUMPS 1
>   357 #include_drs includes/forest.inc
>   359-366 create_terrain BASE_TERRAIN
>   368-375 create_terrain BASE_BLEND_B
>   377-384 create_terrain BASE_BLEND_C
>   386-393 create_terrain MOUNTAIN_TERRAIN
>   395-402 create_terrain BASE_BLEND_A
>   404-411 create_terrain BASE_BLEND_B
>   413-420 create_terrain BASE_BLEND_C
>   422-429 create_terrain BASE_TERRAIN
>   431-439 create_terrain MOUNTAIN_FOREST
>   441 create_terrain MOUNTAIN_TERRAIN
>   442 create_terrain MOUNTAIN_TERRAIN
>   443 create_terrain MOUNTAIN_TERRAIN
>   444 create_terrain MOUNTAIN_TERRAIN
>   445 create_terrain MOUNTAIN_TERRAIN
>   446 create_terrain MOUNTAIN_TERRAIN
>   447 create_terrain MOUNTAIN_TERRAIN
>   448 create_terrain MOUNTAIN_TERRAIN
>   450-457 create_terrain WATER_SHALLOW
>   459-468 create_terrain MOUNTAIN_TERRAIN_BLEND_C
>   470-479 create_terrain MOUNTAIN_TERRAIN_BLEND_A
>   481-489 create_terrain MOUNTAIN_TERRAIN_BLEND_A
>   491-499 create_terrain MOUNTAIN_TERRAIN_BLEND_B
>   501-508 create_terrain BASE_BLEND_A
>   510-518 create_terrain BASE_BLEND_B
>   520-527 create_terrain BASE_BLEND_C
>   ... more ...
> 554-1177 <OBJECTS_GENERATION>: 21 blocks, 7 `if`
>
> Names that exist: MOUNTAIN_TERRAIN = 76, FLAG_SET, FLAG_CHANCE, AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_TYPE_BALANCED, STRAGGLER_CAA_B = 7001, STRAGGLER_CAA_A = 7000, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 0, LUREABLE_COUNT = 1, HUNTABLE_SMALL_GROUPS = 1, HUNTABLE_SMALL_COUNT = 8, HUNTABLE_GROUPS = 1, HUNTABLE_COUNT = 4.
>
> Actor areas that are taken: 7000 (PLACEHOLDER_GENERIC), 7001 (PLACEHOLDER_GENERIC), 7002 (PLACEHOLDER_GENERIC), 7003 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 8000 (PLANT_DEAD), 5001 (SKELETON), 8001 (SKELETON), 8002 (FLAG_P), 8003 (BOULDER_B), 8004 (BOULDER_A), 8005 (BOULDER_A), 8006 (CACTUS).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

After line 334:
```rms
  create_terrain SNOW_LIGHT
  {
    base_terrain MOUNTAIN_TERRAIN
    number_of_tiles (80 * MAPSCALE_SIDE)
    number_of_clumps (40 * MAPSCALE_SIDE)
    height_limits 5 6
    terrain_mask 1
  }
```

---

### 560

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: I want more trees to cut, and walls of forest.
>
> The script has 30,006 characters in 1,320 lines. What stands where:
> 1-41 before the first section: 0 blocks, 1 `if`
> 42-50 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 51-407 <LAND_GENERATION>: 10 blocks, 1 `if`
> 408-412 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 413-656 <TERRAIN_GENERATION>: 41 blocks, 0 `if`
>   416-421 create_terrain DLC_ROCK
>   422-427 create_terrain DLC_ROCK
>   428-433 create_terrain DLC_ROCK
>   434-439 create_terrain DLC_ROCK
>   440-445 create_terrain DLC_ROCK
>   446-451 create_terrain DLC_ROCK
>   452-457 create_terrain DLC_ROCK
>   459-464 create_terrain WET_ROCK
>   467-472 create_terrain ICE
>   473-480 create_terrain SNOW_STRONG
>   482-491 create_terrain DLC_NEWSHALLOW
>   496 create_terrain GRAVEL
>   497 create_terrain GRAVEL
>   498 create_terrain GRAVEL
>   499 create_terrain GRAVEL
>   500 create_terrain GRAVEL
>   502-507 create_terrain WET_GRAVEL
>   509-515 create_terrain SNOW_STRONG
>   516-522 create_terrain SNOW_STRONG
>   523-529 create_terrain SNOW_LIGHT
>   530-536 create_terrain SNOW_LIGHT
>   540-547 create_terrain PINE_FOREST
>   548-555 create_terrain PINE_FOREST
>   556-561 create_terrain OAK_BUSH_FOREST
>   563 create_terrain DIRT3
>   564 create_terrain DIRT3
>   565 create_terrain DIRT3
>   566 create_terrain DIRT3
>   567 create_terrain DIRT3
>   569-575 create_terrain GRASS
>   576-582 create_terrain GRASS3
>   585-593 create_terrain MEDITERRANEAN_FOREST
>   594-600 create_terrain DLC_JUNGLEGRASS
>   603-609 create_terrain WATER
>   610-615 create_terrain WATER
>   616-622 create_terrain MED_WATER
>   623-628 create_terrain MED_WATER
>   629-635 create_terrain DEEP_WATER
>   636-641 create_terrain DEEP_WATER
>   642-648 create_terrain DLC_WATER4
>   649-654 create_terrain DLC_WATER4
> 657-771 <CONNECTION_GENERATION>: 9 blocks, 0 `if`
> 772-1320 <OBJECTS_GENERATION>: 41 blocks, 5 `if`
>
> Names that exist: WET_GRAVEL = 81, GRAVEL = 70, ASSIGN_LAND_8, ASSIGN_LAND_7, ASSIGN_LAND_4, ASSIGN_LAND_6, ASSIGN_LAND_2, ASSIGN_LAND_5, ASSIGN_LAND_3, BOTTOM, MIDDLE, TOP, ASSIGN_LAND_1, T1_RIGHT, T1_LEFT, REEDTREE = 1350.
>
> Actor areas that are taken: 1337 (SEA_ROCKS_1), 1030 (TOWN_CENTER), 6 (DLC_LLAMA), 7 (SHEEP), 8 (DLC_COW).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`. `set_avoid_player_start_areas` keeps it away from the towns.

After line 494:
```rms
create_terrain SNOW_FOREST {
  base_terrain GRAVEL
  land_percent 1
  number_of_clumps 3
  set_scale_by_groups
  set_avoid_player_start_areas 18
  spacing_to_other_terrain_types 2
  set_flat_terrain_only
  terrain_mask 2
}
create_terrain SNOW_FOREST {
  base_terrain WET_GRAVEL
  land_percent 1
  number_of_clumps 3
  set_scale_by_groups
  set_avoid_player_start_areas 18
  spacing_to_other_terrain_types 2
  set_flat_terrain_only
  terrain_mask 2
}
```

---

### 561

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make this fit for every map size.
>
> The script has 22,185 characters in 694 lines. What stands where:
> 1-12 before the first section: 0 blocks, 0 `if`
> 13-18 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 19-30 <LAND_GENERATION>: 1 blocks, 0 `if`
> 31-45 <ELEVATION_GENERATION>: 0 blocks, 1 `if`
> 46-195 <TERRAIN_GENERATION>: 73 blocks, 0 `if`
> 196-211 <CONNECTION_GENERATION>: 2 blocks, 0 `if`
> 212-694 <OBJECTS_GENERATION>: 31 blocks, 1 `if`
>   214-221 create_object BLANKOBJECT
>   222-229 create_object BLANKOBJECT
>   230-238 create_object BLANKOBJECT
>   239-247 create_object BLANKOBJECT
>   249-255 create_object DLC_FERN_PATCH
>   257-261 create_object GRASS_GREEN
>   266-269 create_object TOWN_CENTER for every player
>   271-277 create_object VILLAGER for every player
>   279-285 create_object SCOUT for every player
>   287-309 if REGICIDE: KING, VILLAGER, CASTLE
>   312-325 create_object FORAGE for every player
>   328-342 create_object GOLD for every player
>   345-359 create_object GOLD for every player
>   362-384 create_object GOLD for every player
>   387-403 create_object STONE for every player
>   406-430 create_object STONE for every player
>   433-441 create_object DLC_WATERBUFFALO for every player
>   444-464 create_object DLC_WATERBUFFALO for every player
>   465-484 create_object DLC_WATERBUFFALO for every player
>   486-496 create_object BOAR for every player
>   498-524 create_object DEER for every player
>   526-536 create_object DLC_TIGER for every player
>   539-547 create_object PALMTREE for every player
>   548-556 create_object PALMTREE for every player
>   561-585 create_object RELIC
>   588-600 create_object ONGRID_PLACEHOLDER
>   603-638 create_object ONGRID_PLACEHOLDER
>   641-654 create_object DLC_TIGER
>   656-666 create_object ONGRID_PLACEHOLDER
>   667-677 create_object ONGRID_PLACEHOLDER
>   678-688 create_object ONGRID_PLACEHOLDER
>   691-694 create_object MACAW
>
> Names that exist: ONGRID_PLACEHOLDER = 278, GRASS_GREEN = 1358, BLANKOBJECT = 647, UNDERBRUSH_DLC_RAINFOREST = 77, UNDERBRUSH_LEAVES = 71, PLACEHOLDER_1 = 69, PLACEHOLDER_2 = 68, RICE_FARM_66% = 67.
>
> Actor areas that are taken: 11 (FORAGE), 2001 (GOLD), 2002 (GOLD), 2003 (GOLD), 2004 (STONE), 2005 (STONE).
>
> Lines 588 to 600:
> ```rms
> create_object ONGRID_PLACEHOLDER {
>   second_object GOLD
>     number_of_groups 9320
>     number_of_objects 4
>     temp_min_distance_group_placement 56
>     group_placement_radius 2
>     set_tight_grouping
>     set_gaia_object_only
>   min_distance_group_placement 4
>   min_distance_to_players 40
>   set_circular_placement
>   avoid_forest_zone 2
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes. `temp_min_distance_group_placement` keeps the groups of one block apart.

Instead of lines 588 to 600:
```rms
create_object ONGRID_PLACEHOLDER {
  second_object GOLD
  if TINY_MAP
    number_of_groups 400
    number_of_objects 3
    temp_min_distance_group_placement 46
  elseif SMALL_MAP
    number_of_groups 5
    number_of_objects 3
    temp_min_distance_group_placement 52
  elseif MEDIUM_MAP
    number_of_groups 9320
    number_of_objects 4
    temp_min_distance_group_placement 56
  elseif LARGE_MAP
    number_of_groups 9320
    number_of_objects 4
    temp_min_distance_group_placement 56
  else
    number_of_groups 9320
    number_of_objects 4
    temp_min_distance_group_placement 64
  endif
    group_placement_radius 2
    set_tight_grouping
    set_gaia_object_only
  min_distance_group_placement 4
  min_distance_to_players 40
  set_circular_placement
  avoid_forest_zone 2
}
```

---

### 562

> **They ask:** Every player should have a herd.
>
> > *[Map of 9,302 characters, whole in the lesson itself.]*

**Vitruvius:** After the block `create_object FORAGE`, put this in:

```rms
create_object SHEEP
{
   number_of_objects 4
   number_of_groups 1
   set_loose_grouping
   set_gaia_object_only
   set_place_for_every_player
   min_distance_to_players 2
   max_distance_to_players 12
}

create_object SHEEP
{
   number_of_objects 2
   number_of_groups 2
   set_loose_grouping
   set_gaia_object_only
   set_place_for_every_player
   min_distance_to_players 12
   max_distance_to_players 25
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

> **They ask:** That works. Add hunting for each player.

**Vitruvius:** After the second block `create_object SHEEP`, put this in:

```rms
create_object DEER
{
number_of_objects 4
number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 22
}

create_object BOAR
{
   number_of_objects 1
number_of_groups 2
set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 22
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

> **They ask:** Thank you. Next: A lone scout should be in danger. Add predators.

**Vitruvius:** After the `endif` of `if GIGANTIC_MAP`, put this in:

```rms
create_object WOLF
{
  number_of_objects          2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_group_placement 12
  min_distance_to_players    30
  max_distance_to_players    40
}

create_object WOLF
{
  number_of_groups          2
  set_loose_grouping
  number_of_objects 1
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 12
  min_distance_to_players    40
  max_distance_to_players    120
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

> **They ask:** Good. The water is empty. Put fish into it.

**Vitruvius:** After the second block `create_object PINETREE`, put this in:

```rms
create_object SHORE_FISH
{
  number_of_objects 25
     set_scaling_to_map_size
     min_distance_group_placement 5
     set_gaia_object_only
}

create_object DORADO
{
  number_of_objects 2
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 5
     min_distance_group_placement 4
}
create_object TUNA
{
  number_of_objects 2
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 4
     min_distance_group_placement 4
}
create_object SNAPPER
{
  number_of_objects 2
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 5
     min_distance_group_placement 4
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_scaling_to_map_size` makes the number grow with the map.

> **They ask:** That is all. Give me the whole map now, please.

**Vitruvius:** Here it is, with the herds of the players, game near every town, the wild beasts and fish in their places:

> *[Map of 11,184 characters, whole in the lesson itself.]*

I have read it, not played it. Make it a few times and look at it before you show it to friends.

---

### 563

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Dress the map up a little. I think of this: orangebush, as many as find room, at least 40 tiles from the players.
>
> The script has 16,172 characters in 697 lines. What stands where:
> 1-8 before the first section: 0 blocks, 0 `if`
> 9-15 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 16-38 <LAND_GENERATION>: 1 blocks, 0 `if`
> 39-68 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 69-225 <TERRAIN_GENERATION>: 22 blocks, 0 `if`
> 226-239 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 240-697 <OBJECTS_GENERATION>: 26 blocks, 3 `if`
>   242-245 create_object TOWN_CENTER for every player
>   247-253 create_object VILLAGER for every player
>   255-261 create_object SCOUT for every player
>   263-285 if REGICIDE: KING, VILLAGER, CASTLE
>   287-289 if EMPIRE_WARS
>   292-305 create_object DLC_ORANGEBUSH for every player
>   308-322 create_object GOLD for every player
>   325-340 create_object GOLD for every player
>   343-357 create_object GOLD for every player
>   360-376 create_object STONE for every player
>   379-394 create_object STONE for every player
>   396-421 create_object RELIC
>   423 if DEATH_MATCH
>   424 elseif DEFEND_WONDER
>   425 else
>     427-437 create_object SHEEP for every player
>     438-444 create_object SHEEP for every player
>     445-470 create_object SHEEP for every player
>     472-502 create_object DEER for every player
>     504-512 create_object BOAR for every player
>   514 endif of DEATH_MATCH
>   516 if DEATH_MATCH
>   517 elseif DEFEND_WONDER
>   518 else
>     521-550 create_object GOLD
>     552-579 create_object STONE
>     581-608 if TINY_MAP / else: SHEEP_TYPE, DEER_TYPE, BOAR_TYPE
>     611-621 create_object DLC_CROCODILE
>     624-632 create_object PALMTREE for every player
>     633-641 create_object PALMTREE for every player
>     644-653 create_object PALMTREE
>     654-663 create_object PALMTREE
>   665 endif of DEATH_MATCH
>   668-675 create_object ONGRID_PLACEHOLDER
>   676-683 create_object MARLIN2
>   684-691 create_object DORADO
>   694-697 create_object HAWK
>
> Names that exist: ONGRID_PLACEHOLDER = 278, WET_SAND = 80, UNDERBURSH_JUNGLE = 77, OAK_BUSH_FOREST = 20.
>
> Actor areas that are taken: 11 (DLC_ORANGEBUSH), 87 (GOLD), 88 (GOLD), 89 (STONE), 6 (SHEEP).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 519:
```rms
/* extra bushes */
create_object DLC_ORANGEBUSH {
    number_of_groups 9320
    group_placement_radius 2
    set_tight_grouping
    set_gaia_object_only
  min_distance_group_placement 4
  number_of_objects 4
  min_distance_to_players 40
  set_circular_placement
  temp_min_distance_group_placement 112
  avoid_forest_zone 3
}
```

---

### 564

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Connect the players.
>
> The script has 187,220 characters in 6,537 lines. What stands where:
> 1-1893 before the first section: 0 blocks, 75 `if`
> 1894-2190 <PLAYER_SETUP>: 0 blocks, 5 `if`
> 2191-2292 <LAND_GENERATION>: 3 blocks, 0 `if`
> 2293-2323 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 2324-2699 <TERRAIN_GENERATION>: 32 blocks, 1 `if`
> 2700-6537 <OBJECTS_GENERATION>: 133 blocks, 56 `if`
>
> Names that exist: BEACH = 2, WATER_FOREST = 55, BEACH_TERRAIN = 52, TERRAIN_SHALLOWS = 4, WATER_B = 23, WATER_A = 1, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B.
>
> Actor areas that are taken: 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1300 (HOUSE), 1310 (BARRACKS), 1320 (BLACKSMITH), 500 (PH_WATER_ON), 501 (PH_GENERIC_ON), 101 (RELIC).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 2698:
```rms
<CONNECTION_GENERATION>
  create_connect_all_players_land
  {
    replace_terrain BEACH BEACH_TERRAIN
    terrain_cost BEACH 1
    terrain_size BEACH 1000 0
  }

  create_connect_to_nonplayer_land
  {
    replace_terrain WATER_A TERRAIN_SHALLOWS
    replace_terrain WATER_FOREST TERRAIN_SHALLOWS

    terrain_cost WATER_A 1
    terrain_cost WATER_FOREST 1
    terrain_cost WATER_B 15
    terrain_cost TERRAIN_SHALLOWS 15

    terrain_size WATER_A 1 0
  }
```

---

### 565

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: With Death Match nobody needs the part with straggler forest, straggler forest variation. Take it away there, but only there.
>
> The script has 240,760 characters in 8,980 lines. What stands where:
> 1-1912 before the first section: 0 blocks, 75 `if`
> 1913-2250 <PLAYER_SETUP>: 0 blocks, 7 `if`
> 2251-2689 <LAND_GENERATION>: 39 blocks, 3 `if`
> 2690-2749 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 2750-5177 <TERRAIN_GENERATION>: 217 blocks, 20 `if`
>   2751-2767 if THEME_AMERICAN / THEME_COLD / THEME_AFRICAN / THEME_EASTERN / THEME_TROPICAL / ...
>   2769-2775 create_terrain ROCK_TERRAIN
>   2777-2784 create_terrain ROCK_TERRAIN
>   2786-2792 create_terrain SPAWN_TERRAIN
>   2794-2800 create_terrain WALL_TERRAIN_BLEND
>   2802-2811 create_terrain BASE_FOREST
>   2813-2819 create_terrain BASE_FOREST_VARIATION_A
>   2821-2827 create_terrain FALLEN_FOREST
>   2829-2835 create_terrain BASE_FOREST_VARIATION_B
>   2837-2846 create_terrain STRAGGLER_FOREST
>   2848-2854 create_terrain STRAGGLER_FOREST_VARIATION
>   2856 #define INDEPENDENT_FOREST
>   2861 if SECURE_FOREST
>     2862-2906 if 1_PLAYER_GAME / 2_PLAYER_GAME / 3_PLAYER_GAME / 4_PLAYER_GAME / 5_PLAYER_GAME / ...
>     2908-2941 if INDEPENDENT_FOREST / else
>     2943-2958 if ONE_GENERATION: REPLACE_A
>     2960-2975 if TWO_GENERATION: REPLACE_B
>     2977-2992 if THREE_GENERATION: REPLACE_C
>     2994-3009 if FOUR_GENERATION: REPLACE_D
>     3011-3026 if FIVE_GENERATION: REPLACE_E
>     3028-3043 if SIX_GENERATION: REPLACE_F
>     3045-3060 if SEVEN_GENERATION: REPLACE_G
>     3062-3077 if EIGHT_GENERATION: REPLACE_H
>     3079-3085 create_terrain ORIGIN_PLACEHOLDER
>     3087-3093 create_terrain ORIGIN_PLACEHOLDER
>     3095-3101 create_terrain ORIGIN_PLACEHOLDER
>     3103-3109 create_terrain ORIGIN_PLACEHOLDER
>     3111-3117 create_terrain ORIGIN_PLACEHOLDER
>     3119-3125 create_terrain ORIGIN_PLACEHOLDER
>     3127-3133 create_terrain ORIGIN_PLACEHOLDER
>     3135-3141 create_terrain ORIGIN_PLACEHOLDER
>     3143-3149 create_terrain ORIGIN_PLACEHOLDER
>     3151-3157 create_terrain ORIGIN_PLACEHOLDER
>     3159-3165 create_terrain ORIGIN_PLACEHOLDER
>     3167-3173 create_terrain ORIGIN_PLACEHOLDER
>     3175-3181 create_terrain ORIGIN_PLACEHOLDER
>     3183-3189 create_terrain ORIGIN_PLACEHOLDER
>     3191-3197 create_terrain ORIGIN_PLACEHOLDER
>     3199-3205 create_terrain ORIGIN_PLACEHOLDER
>     3207-3213 create_terrain ORIGIN_PLACEHOLDER
>     3215-3221 create_terrain ORIGIN_PLACEHOLDER
>     3223-3229 create_terrain ORIGIN_PLACEHOLDER
>     3231-3237 create_terrain ORIGIN_PLACEHOLDER
>     3239-3245 create_terrain ORIGIN_PLACEHOLDER
>     3247-3253 create_terrain ORIGIN_PLACEHOLDER
>   ... more ...
> 5178-5188 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 5189-8980 <OBJECTS_GENERATION>: 145 blocks, 46 `if`
>
> Names that exist: STRAGGLER_FOREST_VARIATION = 10, STRAGGLER_FOREST = 104, BASE_TERRAIN = 5, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A.
>
> Actor areas that are taken: 1011 (MINING_CAMP), 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1310 (BARRACKS), 1320 (BLACKSMITH), 510 (FLAME_A), 514 (PLANT_DEAD), 101 (RELIC).
>
> Lines 2837 to 2854:
> ```rms
> create_terrain STRAGGLER_FOREST
>     {
>       base_terrain BASE_TERRAIN
>       number_of_tiles 64
>       number_of_clumps 3
>       clumping_factor rnd(20,40)
>       set_scale_by_groups
>       set_avoid_player_start_areas
>       spacing_to_other_terrain_types 6
>     }
>
>     create_terrain STRAGGLER_FOREST_VARIATION
>     {
>       base_terrain STRAGGLER_FOREST
>       number_of_tiles 32
>       number_of_clumps 32
>       set_scale_by_groups
>     }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** There is no word for "not", so the first half after `if DEATH_MATCH` stays empty, and `else` serves every other game. They stay as they were. `set_avoid_player_start_areas` keeps it away from the towns.

Instead of lines 2837 to 2854:
```rms
  if DEATH_MATCH
  else
    create_terrain STRAGGLER_FOREST
    {
      base_terrain BASE_TERRAIN
      number_of_tiles 64
      number_of_clumps 3
      clumping_factor rnd(20,40)
      set_scale_by_groups
      set_avoid_player_start_areas
      spacing_to_other_terrain_types 6
    }

    create_terrain STRAGGLER_FOREST_VARIATION
    {
      base_terrain STRAGGLER_FOREST
      number_of_tiles 32
      number_of_clumps 32
      set_scale_by_groups
    }
  endif
```

---

### 566

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Let this follow the number of players.
>
> The script has 185,475 characters in 6,592 lines. What stands where:
> 1-1997 before the first section: 0 blocks, 81 `if`
> 1998-2316 <PLAYER_SETUP>: 0 blocks, 5 `if`
> 2317-2354 <LAND_GENERATION>: 2 blocks, 0 `if`
> 2355-2385 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 2386-3308 <TERRAIN_GENERATION>: 114 blocks, 1 `if`
> 3309-3319 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 3320-6592 <OBJECTS_GENERATION>: 110 blocks, 56 `if`
>   ... more ...
>         5734 min_distance_to_players 1
>         5735 actor_area_to_place_in 2000
>         5737 actor_area 1000
>         5738 actor_area_radius 0
>         5740 avoid_actor_area 1000
>         5741 avoid_actor_area 5102
>         5742 avoid_actor_area 5103
>         5744-5751 if CENTRALISE_OBJECT / else
>         5752 }
>         5754-5802 if EW_DARK: VILLAGER, PH_COMPOSITE_OFF, HOUSE
>         5804 if EW_FEUDAL
>           5805-5811 create_object FARM for every player
>           5817-5867 if ENABLE_FORAGERS: PH_GENERIC_OFF, MILL, VILLAGER
>           5873-5922 if ENABLE_HUNTERS: PH_GENERIC_OFF, MILL, VILLAGER
>           5928-5977 if ENABLE_FISHERMEN: PH_GENERIC_OFF, MILL, VILLAGER
>           5983-6020 if ENABLE_DOCK: PH_GENERIC_ON
>           6026-6035 create_object PH_GENERIC_OFF for every player
>           6037-6054 create_object MINING_CAMP for every player
>           6056-6071 create_object VILLAGER for every player
>           6077-6103 create_object LUMBER_CAMP for every player
>           6105-6124 create_object VILLAGER for every player
>           6126-6136 create_object PH_GENERIC_OFF for every player
>           6142-6169 create_object LUMBER_CAMP for every player
>           6171-6191 create_object VILLAGER for every player
>           6193-6203 create_object PH_GENERIC_OFF for every player
>           6209-6237 create_object LUMBER_CAMP for every player
>           6239-6260 create_object VILLAGER for every player
>           6262-6272 create_object PH_GENERIC_OFF for every player
>           6274-6302 create_object HOUSE for every player
>           6304-6330 create_object BARRACKS for every player
>           6332-6360 create_object BLACKSMITH for every player
>         6361 endif of EW_FEUDAL
>       6362 endif of EMPIRE_WARS
>       6364 #define AESTHETICS
>       6365-6377 if AESTHETICS: BIRD_A, BIRD_B
>     6378 endif of EXTRA_STUFF
>     6380 if BALANCED_RELICS
>       6381 if LUDIKRIS_MAP
>         6382-6402 create_object RELIC
>       6403 else
>         6404-6538 create_object RELIC
>         6540-6589 create_object RELIC for every player
>       6590 endif of LUDIKRIS_MAP
>     6591 endif of BALANCED_RELICS
>   6592 endif of TERRAIN_DEBUGGING
>
> Names that exist: AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF, SYMBIOSIS_D, SYMBIOSIS_C.
>
> Actor areas that are taken: 1130 (PH_GENERIC_ON), 1010 (PH_GENERIC_OFF), 1011 (MINING_CAMP), 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1310 (BARRACKS), 1320 (BLACKSMITH), 101 (RELIC).
>
> Lines 6540 to 6589:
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
> endif
>
>         }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the numbers of players in order and takes the first that is true. For four players nothing changes. `set_place_for_every_player` gives the same to each player.

Instead of lines 6540 to 6589:
> *[Map of 7,077 characters, whole in the lesson itself.]*

---

### 567

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add hills, so that high ground counts.
>
> The script has 15,303 characters in 755 lines. What stands where:
> 2-48 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 49-61 <LAND_GENERATION>: 1 blocks, 0 `if`
> 62-116 <TERRAIN_GENERATION>: 5 blocks, 0 `if`
> 117-755 <OBJECTS_GENERATION>: 22 blocks, 28 `if`
>
> Names that exist: GROUND2 = 34, GROUND1 = 32, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 60:
```rms
<ELEVATION_GENERATION>
create_elevation 2
{
  base_terrain GROUND1
  number_of_tiles 625
  number_of_clumps 24
  set_scale_by_groups
}
create_elevation 3
{
  base_terrain GROUND2
  number_of_tiles 2500
  number_of_clumps 32
  set_scale_by_groups
}
```

---

### 568

> **They ask:** Add relics, please.
>
> > *[Map of 13,776 characters, whole in the lesson itself.]*

**Vitruvius:** After the `endif` of `if KINGGAME`, put this in:

```rms
/* One relic per player - all in the center - evenly spaced */
create_object RELIC
{
  number_of_objects 1
  set_scaling_to_player_number
  place_on_specific_land_id 1
  min_distance_to_players 6
  if 2_PLAYER_GAME
    temp_min_distance_group_placement 10
    max_distance_to_players 6
  elseif 3_PLAYER_GAME
    temp_min_distance_group_placement 9
    max_distance_to_players 6
  elseif 4_PLAYER_GAME
    temp_min_distance_group_placement 6
    max_distance_to_players 6
  elseif 5_PLAYER_GAME
    temp_min_distance_group_placement 5
    max_distance_to_players 6
  elseif 6_PLAYER_GAME
    temp_min_distance_group_placement 5
    max_distance_to_players 6
  elseif 7_PLAYER_GAME
    temp_min_distance_group_placement 4
    max_distance_to_players 6
  elseif 8_PLAYER_GAME
    temp_min_distance_group_placement 4
    max_distance_to_players 8
  else  /* when not in UP/DE */
    temp_min_distance_group_placement 4
    max_distance_to_players 8
  endif
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart. I have read it, not played it.

---

[Next page](grow_v1_28.md)
