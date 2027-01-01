# For the next class: a finished map grows, piece by piece, page 19 of 34

### 385

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Infinite resources should do without the part with gold, stone, ungulate b. Every other game keeps it.
>
> The script has 197,830 characters in 7,344 lines. What stands where:
> 1-1926 before the first section: 0 blocks, 75 `if`
> 1927-2245 <PLAYER_SETUP>: 0 blocks, 5 `if`
> 2246-2317 <LAND_GENERATION>: 1 blocks, 1 `if`
> 2318-2325 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 2326-4330 <TERRAIN_GENERATION>: 189 blocks, 12 `if`
> 4331-4350 <CONNECTION_GENERATION>: 2 blocks, 0 `if`
> 4351-7344 <OBJECTS_GENERATION>: 107 blocks, 49 `if`
>   ... more ...
>     5952 if DEATH_MATCH
>     5953 elseif INFINITE_RESOURCES
>     5954 else
>       5955 if EMPIRE_WARS
>         5956-5971 create_object PH_GENERIC_OFF for every player
>         5973-5990 create_object PH_GENERIC_OFF for every player
>         5992-6008 create_object PH_GENERIC_OFF for every player
>         6010-6026 create_object PH_GENERIC_OFF for every player
>       6027 endif of EMPIRE_WARS
>       6029-6048 if EMPIRE_WARS: PH_GENERIC_ON, PH_GENERIC_OFF
>       6050-6069 create_object HERDABLE_A for every player
>       6071-6087 create_object HERDABLE_A for every player
>       6089-6110 if FAT_HERDABLE / else: HERDABLE_A
>       6112 if EW_FEUDAL
>       6113 else
>         6114-6147 create_object HERDABLE_A for every player
>         6149-6190 if EW_DARK / else: HERDABLE_A
>       6191 endif of EW_FEUDAL
>       6193-6233 create_object LUREABLE_A for every player
>     6234 endif of DEATH_MATCH
>     6236-6271 if DEATH_MATCH / else: PREDATOR_A
>     6273-6318 if LEGACY_RELICS: RELIC
>     6320-6336 create_object GOLD
>     6338-6356 create_object STONE
>     6357-6374 if DEATH_MATCH / else: UNGULATE_B
>     6376-6392 create_object O_STRAGGLER
>     6394 #define EXTRA_STUFF
>     6395 if EXTRA_STUFF
>       6396 if EMPIRE_WARS
>         6398-6401 dice: LM_A, LF_A
>         6403-6411 if CENTRALISE_OBJECT / else: LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF
>         6412 {
>         6413 set_place_for_every_player
>         6414 min_distance_to_players 1
>         6415 actor_area_to_place_in 2000
>         6417 actor_area 1000
>         6418 actor_area_radius 0
>         6420 avoid_actor_area 1000
>         6421 avoid_actor_area 5102
>         6422 avoid_actor_area 5103
>         6424-6431 if CENTRALISE_OBJECT / else
>         6432 }
>         6434-6437 dice: LM_B, LF_B
>         6439-6447 if CENTRALISE_OBJECT / else: LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF
>         6448 {
>   ... more ...
>
> Names that exist: UNGULATE_B = 1239, EDGE_TERRAIN = 100, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF.
>
> Actor areas that are taken: 1130 (PH_GENERIC_ON), 1010 (PH_GENERIC_OFF), 1011 (MINING_CAMP), 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1310 (BARRACKS), 1320 (BLACKSMITH), 101 (RELIC).
>
> Lines 6320 to 6374:
> ```rms
> create_object GOLD
>       {
>         number_of_objects 3
>         number_of_groups 1024
>         set_tight_grouping
>         group_placement_radius 1
>         temp_min_distance_group_placement 24
>         terrain_to_place_on EDGE_TERRAIN
>
>         min_distance_group_placement 2
>         max_distance_to_other_zones 3
>         avoid_forest_zone 1
>         avoid_cliff_zone 1
>
>         actor_area 110
>         actor_area_radius 12
>       }
>
>       create_object STONE
>       {
>         number_of_objects 2
>         number_of_groups 1024
>         set_tight_grouping
>         group_placement_radius 1
>         temp_min_distance_group_placement 28
>         terrain_to_place_on EDGE_TERRAIN
>
>         min_distance_group_placement 2
>         max_distance_to_other_zones 3
>         avoid_forest_zone 1
>         avoid_cliff_zone 1
>
>         actor_area 120
>         actor_area_radius 12
>
>         avoid_actor_area 110 /* Neutral Gold */
>       }
> if DEATH_MATCH
> else
>         create_object UNGULATE_B
>         {
>           number_of_objects 4
>           number_of_groups 1024
>           set_loose_grouping
>           temp_min_distance_group_placement 24
>           terrain_to_place_on EDGE_TERRAIN
>
>           max_distance_to_other_zones 2
>           avoid_forest_zone 1
>           avoid_cliff_zone 1
>
>           actor_area 140
>           actor_area_radius 12
>         }
> endif
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** There is no word for "not", so the first half after `if INFINITE_RESOURCES` stays empty, and `else` serves every other game. They stay as they were. `temp_min_distance_group_placement` keeps the groups of one block apart.

Instead of lines 6320 to 6374:
```rms
    if INFINITE_RESOURCES
    else
      create_object GOLD
      {
        number_of_objects 3
        number_of_groups 1024
        set_tight_grouping
        group_placement_radius 1
        temp_min_distance_group_placement 24
        terrain_to_place_on EDGE_TERRAIN

        min_distance_group_placement 2
        max_distance_to_other_zones 3
        avoid_forest_zone 1
        avoid_cliff_zone 1

        actor_area 110
        actor_area_radius 12
      }

      create_object STONE
      {
        number_of_objects 2
        number_of_groups 1024
        set_tight_grouping
        group_placement_radius 1
        temp_min_distance_group_placement 28
        terrain_to_place_on EDGE_TERRAIN

        min_distance_group_placement 2
        max_distance_to_other_zones 3
        avoid_forest_zone 1
        avoid_cliff_zone 1

        actor_area 120
        actor_area_radius 12

        avoid_actor_area 110 /* Neutral Gold */
      }

      if DEATH_MATCH
      else
        create_object UNGULATE_B
        {
          number_of_objects 4
          number_of_groups 1024
          set_loose_grouping
          temp_min_distance_group_placement 24
          terrain_to_place_on EDGE_TERRAIN

          max_distance_to_other_zones 2
          avoid_forest_zone 1
          avoid_cliff_zone 1

          actor_area 140
          actor_area_radius 12
        }
      endif
    endif
```

---

### 386

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: A lone scout should be in danger. Add predators.
>
> The script has 16,780 characters in 835 lines. What stands where:
> 2-5 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 6-43 <LAND_GENERATION>: 2 blocks, 1 `if`
> 44-175 <TERRAIN_GENERATION>: 0 blocks, 6 `if`
> 176-814 <OBJECTS_GENERATION>: 24 blocks, 23 `if`
>   ... more ...
>   403 number_of_objects 1
>   404 set_gaia_object_only
>   405 set_place_for_every_player
>   406 min_distance_to_players 16
>   407 max_distance_to_players 22
>   408 }
>   410-428 if TROPICAL_MAP / else: JAGUAR, WOLF
>   432-444 if LARGE_MAP: FORAGE
>   446-458 if HUGE_MAP: FORAGE
>   460-472 if GIGANTIC_MAP: FORAGE
>   476-487 if TINY_MAP: GOLD
>   489-500 if SMALL_MAP: GOLD
>   502-514 if MEDIUM_MAP: GOLD
>   516-528 if LARGE_MAP: GOLD
>   530-542 if HUGE_MAP: GOLD
>   544-556 if GIGANTIC_MAP: GOLD
>   560-572 if TINY_MAP: STONE
>   574-586 if SMALL_MAP: STONE
>   588-600 if MEDIUM_MAP: STONE
>   602-614 if LARGE_MAP: STONE
>   616-628 if HUGE_MAP: STONE
>   630-642 if GIGANTIC_MAP: STONE
>   644 if DESERT_MAP
>     645-653 create_object PALMTREE for every player
>     654-662 create_object PALMTREE for every player
>   663 elseif ALPINE_MAP
>     664-672 create_object PINETREE for every player
>     673-681 create_object PINETREE for every player
>   682 elseif ASIAN_MAP
>     683-691 create_object BAMBOO_TREE for every player
>     692-700 create_object PINETREE for every player
>   701 elseif TROPICAL_MAP
>     702-710 create_object PALMTREE for every player
>     711-719 create_object OAKTREE for every player
>   720 elseif FROZEN_MAP
>     721-729 create_object SNOWPINETREE for every player
>     730-738 create_object SNOWPINETREE for every player
>   739 else
>     740-748 create_object OAKTREE for every player
>     749-757 create_object OAKTREE for every player
>   758 endif of DESERT_MAP
>   760-772 if TROPICAL_MAP / else: MACAW, HAWK
>   775-783 create_object DEER for every player
>   785-801 if DESERT_MAP / else: PALMTREE, OAKTREE
>   803-811 if DESERT_MAP: SHORE_FISH
> 815-830 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 831-835 <CLIFF_GENERATION>: 0 blocks, 0 `if`
>
> Names that exist: DESERT_MAP.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_scaling_to_map_size` makes the number grow with the map.

After line 773:
```rms
if TROPICAL_MAP
create_object JAGUAR
{
  number_of_groups          3
  set_loose_grouping
  start_random
  percent_chance 75
  number_of_objects 1
  percent_chance 25
  number_of_objects 2
  end_random
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 12
  min_distance_to_players    40
  max_distance_to_players    120
}
else
create_object WOLF
{
  number_of_groups          3
  set_loose_grouping
  start_random
  percent_chance 75
  number_of_objects 1
  percent_chance 25
  number_of_objects 2
  end_random
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 12
  min_distance_to_players    40
  max_distance_to_players    120
}
endif
```

---

### 387

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: I want hunting out in the field, for whoever gets there first.
>
> The script has 26,086 characters in 1,381 lines. What stands where:
> 1-56 before the first section: 0 blocks, 4 `if`
> 57-65 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 66-414 <LAND_GENERATION>: 12 blocks, 0 `if`
> 415-480 <ELEVATION_GENERATION>: 0 blocks, 6 `if`
> 481-513 <CLIFF_GENERATION>: 0 blocks, 1 `if`
> 514-691 <TERRAIN_GENERATION>: 18 blocks, 0 `if`
> 692-709 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 710-1381 <OBJECTS_GENERATION>: 66 blocks, 2 `if`
>   ... more ...
>   1030-1040 create_object SHEEP
>   1042-1052 create_object TURKEY
>   1053-1063 create_object COW
>   1064-1074 create_object GOAT
>   1076-1082 create_object SEA_ROCKS_1
>   1084-1090 create_object SEA_ROCKS_2
>   1092-1100 create_object SHIPWRECK
>   1102-1110 create_object SHIPWRECK2
>   1112-1118 create_object FLOWERS_2
>   1120-1126 create_object FLOWERS_4
>   1128-1134 create_object FLOWERS_3
>   1136-1142 create_object FLOWERS_1
>   1144-1150 create_object FLOWER_BED
>   1152-1158 create_object GRASS_PATCH
>   1162-1168 create_object MARLIN1
>   1170-1176 create_object MARLIN2
>   1178-1183 create_object DORADO
>   1185-1190 create_object SALMON
>   1192-1197 create_object SNAPPER
>   1199-1204 create_object TUNA
>   1206-1212 create_object SHORE_FISH
>   1214-1220 create_object FISH
>   1224-1228 create_object MACAW
>   1230-1234 create_object HAWK
>   1236-1244 create_object BOAR
>   1246-1253 create_object JAVELINA
>   1254-1261 create_object BOAR
>   1262-1264 if DLC / else: DLC_ELEPHANT, JAVELINA
>   1265 {
>   1266 number_of_objects 5
>   1267 set_scaling_to_map_size
>   1268 set_gaia_object_only
>   1269 terrain_to_place_on DIRT3
>   1270 temp_min_distance_group_placement 6
>   1271 }
>   1274-1282 create_object HORSE
>   1284-1294 create_object WILD_HORSE
>   1295-1305 create_object WILD_CAMEL
>   1307-1318 create_object OUTLAW
>   1320-1326 create_object BROKEN_CART
>   1328-1337 create_object ROCK
>   1339-1348 create_object PLANT
>   1350-1359 create_object PLANT
>   1361-1370 create_object PLANT
>   1372-1381 create_object PLANT
>
> Names that exist: ZEBRA = 65, IBEX = 65, GRASS_PATCH = 709, WILD_CAMEL = 835, GOAT = 594, ORANGE_BUSH = 59, DESERT_TREE_B = 351, DESERT_TREE_A = 351, COW = 594, SNOW_TREE_A = 413, SNOW_LEAVES = 34, JUNK_SHIP = 15, OUTLAW = 158, PERCH = 53, M_LUMBERJACK = 123, F_LUMBERJACK = 218.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 1272:
```rms
create_object DEER
{
  number_of_objects 7
  number_of_groups 12
  group_variance 4
  set_scaling_to_map_size
  set_gaia_object_only
  terrain_to_place_on GRASS
  temp_min_distance_group_placement 14
  set_loose_grouping
}
create_object IBEX
{
  number_of_objects 7
  number_of_groups 12
  group_variance 4
  set_scaling_to_map_size
  set_gaia_object_only
  terrain_to_place_on DIRT_SNOW
  temp_min_distance_group_placement 14
  set_loose_grouping
}
create_object ZEBRA
{
  number_of_objects 7
  number_of_groups 12
  group_variance 4
  set_scaling_to_map_size
  set_gaia_object_only
  terrain_to_place_on DIRT2
  temp_min_distance_group_placement 14
  set_loose_grouping
}
```

---

### 388

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: A lone scout should be in danger. Add predators.
>
> The script has 94,127 characters in 4,247 lines. What stands where:
> 5-857 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 858-1895 <LAND_GENERATION>: 10 blocks, 7 `if`
> 1896-2571 <TERRAIN_GENERATION>: 4 blocks, 26 `if`
> 2572-4247 <OBJECTS_GENERATION>: 14 blocks, 45 `if`
>   ... more ...
>     2703 }
>     2705-2709 if TROPICAL_TILE / else: TURKEY, SHEEP
>     2710 {
>     2711-2721 if STANDARD_SHEEP_GROUPS / HIGH_SHEEP_GROUPS / EXTRA_HIGH_SHEEP_GROUPS / LOW_SHEEP_GROUPS / EXTRA_LOW_SHEEP_GROUPS
>     2723-2733 if STANDARD_SHEEP / HIGH_SHEEP / EXTRA_HIGH_SHEEP / LOW_SHEEP / EXTRA_LOW_SHEEP
>     2735 group_placement_radius 3
>     2736 set_loose_grouping
>     2737 set_gaia_object_only
>     2738 set_place_for_every_player
>     2739 min_distance_to_players 16
>     2740 max_distance_to_players 20
>     2741 min_distance_group_placement 5
>     2742 }
>   2743 endif of NO_SHEEP_GROUPS
>   2747-2777 if NO_FORAGE_GROUPS / else: FORAGE
>   2781-2812 if NO_PLAYER_GOLD / else: GOLD
>   2816-2846 if NO_PLAYER_GOLD / else: GOLD
>   2850-2880 if NO_PLAYER_STONE / else: STONE
>   2884-2914 if NO_PLAYER_GOLD / else: GOLD
>   2918-2948 if NO_PLAYER_STONE / else: STONE
>   2952-2996 if NO_DEER_GROUPS / else: DEER
>   2998-3031 if NO_BOAR_GROUPS / else: JAVELINA, BOAR
>   3038 if NO_FORAGE_GROUPS
>   3039 else
>     3041-3072 if LARGE_MAP: FORAGE
>     3074-3104 if HUGE_MAP: FORAGE
>     3106-3136 if GIGANTIC_MAP: FORAGE
>   3138 endif of NO_FORAGE_GROUPS
>   3140-3171 if LARGE_MAP: DEER
>   3173 if HUGE_MAP
>     3174-3203 create_object DEER
>     3205-3234 create_object BOAR
>   3235 endif of HUGE_MAP
>   3237 if GIGANTIC_MAP
>     3238-3267 create_object DEER
>     3268-3297 create_object BOAR
>   3298 endif of GIGANTIC_MAP
>   3302-3335 if TINY_MAP: GOLD
>   3337-3370 if SMALL_MAP: GOLD
>   3372-3410 if MEDIUM_MAP: GOLD
>   3412-3449 if LARGE_MAP: GOLD
>   3451-3489 if HUGE_MAP: GOLD
>   3491-3529 if GIGANTIC_MAP: GOLD
>   3533-3571 if TINY_MAP: STONE
>   3573-3611 if SMALL_MAP: STONE
>   ... more ...
>
> Names that exist: NO_WOLVES, EXTRA_LOW_WOLVES, LOW_WOLVES, EXTRA_HIGH_WOLVES, HIGH_WOLVES, STANDARD_WOLVES, TROPICAL_TILE, TWO_SCOUT, NO_SCOUT, ONE_SCOUT, THREE_TC, TWO_TC, NO_TC, ONE_TC, NO_RELIC, EXTRA_LOW_RELIC.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

After line 3034:
```rms
if NO_WOLVES
else
if TROPICAL_TILE
   create_object JAGUAR
else
   create_object WOLF
endif
{
  if STANDARD_WOLVES
     number_of_objects          2
  elseif HIGH_WOLVES
     number_of_objects          3
  elseif EXTRA_HIGH_WOLVES
     number_of_objects          4
  elseif LOW_WOLVES
     number_of_objects          1
  elseif EXTRA_LOW_WOLVES
     number_of_objects          1
  endif
  set_gaia_object_only
  set_place_for_every_player
  min_distance_group_placement 12
  min_distance_to_players    24
  max_distance_to_players    40
}
endif
```

---

### 389

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make the ground more varied. I think of this: grass2, 2 percent in 24 clumps; dirt2, 2 percent in 24 clumps.
>
> The script has 15,930 characters in 802 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-76 <LAND_GENERATION>: 2 blocks, 0 `if`
> 77-147 <TERRAIN_GENERATION>: 4 blocks, 1 `if`
>   81-89 create_terrain DIRT
>   93-100 create_terrain FOREST
>   101-113 if LARGE_MAP / HUGE_MAP / GIGANTIC_MAP / else: FOREST
>   115-124 create_terrain PINE_FOREST
>   126-143 create_terrain PINE_FOREST
> 148-164 <ELEVATION_GENERATION>: 1 blocks, 1 `if`
> 165-802 <OBJECTS_GENERATION>: 22 blocks, 28 `if`
>
> Names that exist: FOREST__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

After line 146:
```rms
create_terrain GRASS2
{
  base_terrain GRASS
  number_of_clumps 24
  spacing_to_other_terrain_types 1
  land_percent 2
  set_scale_by_size
}

create_terrain DIRT2
{
  base_terrain DIRT3
  number_of_clumps 24
  spacing_to_other_terrain_types 1
  land_percent 2
  set_scale_by_size
}
```

---

### 390

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Give the players something in the field to fight for.
>
> The script has 26,732 characters in 533 lines. What stands where:
> 1-97 before the first section: 0 blocks, 3 `if`
> 98-128 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 129-185 <LAND_GENERATION>: 1 blocks, 0 `if`
> 186-196 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 197-206 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 207-300 <TERRAIN_GENERATION>: 7 blocks, 1 `if`
> 301-324 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 325-533 <OBJECTS_GENERATION>: 21 blocks, 1 `if`
>   327-331 create_object TOWN_CENTER for every player
>   333-338 create_object VILLAGER for every player
>   340-345 create_object SCOUT for every player
>   347-358 create_object STONE for every player
>   360-372 create_object GOLD for every player
>   374-382 create_object ROCK_1
>   384-394 create_object RELIC for every player
>   396-406 create_object STRAGGLER for every player
>   408-412 create_object_group HERDABLES
>   413-423 create_object HERDABLES for every player
>   425-436 create_object KERICEK for every player
>   438-443 create_object MELKARYBA
>   444-449 create_object FISH_A
>   450-455 create_object FISH_B
>   457-467 create_object HUNTABLE
>   469-478 create_object LURABLE_A for every player
>   479-488 create_object LURABLE_B for every player
>   490-497 create_object PREDATOR_A
>   498-505 create_object PREDATOR_B
>   507-511 create_object BIRDS_A
>   512-516 create_object BIRDS_B
>   519-533 if REGICIDE: KING, CASTLE
>
> Names that exist: HERDABLES, ROCK_1 = 623, LENGTH = 80, PH_EXTENDEDSEASONS, PH_ASIAN_B, PH_ASIAN, PH_AFRICAN_E, PH_AFRICAN_B, PH_TROPHICALEAST, PH_TROPHICALSOUTH, PH_FROZEN, PH_AUTUMN_B, PH_AUTUMN, PH_AFRICAN, PH_DESERT, PH_MEDISOUTH.
>
> Actor areas that are taken: 69 (ROCK_1).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_scaling_to_map_size` makes the number grow with the map.

After line 382:
```rms
/* Far Gold */
create_object GOLD
{
  number_of_objects         rnd(3,5)  /* How many GOLD tiles per group */
  number_of_groups           3    /* How many groups of GOLD per player */
  set_scaling_to_map_size
  actor_area_to_place_in         69    /* Must be placed within actor area 69 */
  set_tight_grouping              /* Grouping type set to tight for this GOLD */
  set_gaia_object_only            /* Required for gaia objects placed per-player */
  avoid_forest_zone           1    /* Avoid FOREST tile to prevent trapped Resource */
  enable_tile_shuffling            /* Increases randomness of object positions */
}
/* Far Stone */
create_object STONE
{
  number_of_objects         rnd(3,5)  /* How many STONE tiles per group */
  number_of_groups           3    /* How many groups of STONE per player */
  set_scaling_to_map_size
  actor_area_to_place_in         69    /* Must be placed within actor area 69 */
  set_tight_grouping              /* Grouping type set to tight for this STONE */
  set_gaia_object_only            /* Required for gaia objects placed per-player */
  avoid_forest_zone           1    /* Avoid FOREST tile to prevent trapped Resource */
  enable_tile_shuffling            /* Increases randomness of object positions */
}
```

---

### 391

> **They ask:** Make the map fit for Regicide too.
>
> > *[Map of 4,586 characters, whole in the lesson itself.]*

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

All of it stands in `if REGICIDE`, so every other game stays as it was. `set_place_for_every_player` gives the same to each player. I have read it, not played it.

---

### 392

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add patches of other ground.
>
> The script has 17,959 characters in 896 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-64 <LAND_GENERATION>: 3 blocks, 0 `if`
> 65-73 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 74-208 <TERRAIN_GENERATION>: 17 blocks, 1 `if`
>   75-79 create_terrain BAMBOO
>   81-86 create_terrain LEAVES
>   88-93 create_terrain BAMBOO
>   95-99 create_terrain GRASS
>   101-106 create_terrain GRASS2
>   108-113 create_terrain GRASS3
>   115-120 create_terrain BAMBOO
>   123-127 create_terrain BAMBOO
>   129-133 create_terrain GRASS
>   135-151 create_terrain ICE
>   153-158 create_terrain LEAVES
>   160-167 create_terrain PALM_DESERT
>   169-174 create_terrain SNOW
>   176-181 create_terrain GRASS
>   183-188 create_terrain BAMBOO
>   190-194 create_terrain GRASS3
>   196-201 create_terrain GRASS2
>   201 #define STANDARD_RESOURCES
>   202-204 if TINY_MAP / SMALL_MAP
>   205 #define TEAM_RANDOM
> 209-887 <OBJECTS_GENERATION>: 21 blocks, 29 `if`
> 888-896 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: PALM__, BAMBOO__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

After line 121:
```rms
create_terrain LEAVES {
  base_terrain BAMBOO
  land_percent 99
  number_of_clumps 999
  spacing_to_other_terrain_types 4
}

create_terrain GRASS2 {
  base_terrain BAMBOO
  land_percent 99
  number_of_clumps 999
  spacing_to_other_terrain_types 4
}
```

---

### 393

> **They ask:** For Regicide something is still missing: the part with villager, king, castle.
>
> > *[Map of 9,464 characters, whole in the lesson itself.]*

**Vitruvius:** After the block `create_object RELIC`, put this in:

```rms
if REGICIDE
create_object VILLAGER
{
  number_of_objects             7
  set_place_for_every_player
  min_distance_to_players       6
  max_distance_to_players       6
}

create_object KING
{
  set_place_for_every_player
  min_distance_to_players       6
  max_distance_to_players       6
}

create_object CASTLE
{
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    10
}

endif
```

All of it stands in `if REGICIDE`, so every other game stays as it was. `set_place_for_every_player` gives the same to each player.

> **They ask:** Good. Put some wolves or other beasts into the field. I think of this: wolf: 4 for every player, at least 30 tiles from the players.

**Vitruvius:** After the block `create_object SALMON`, put this in:

```rms
create_object WOLF
{
  number_of_objects          4
  set_gaia_object_only
  set_place_for_every_player
  min_distance_group_placement 10
  min_distance_to_players    30
  max_distance_to_players    40
}

create_object WOLF
{
  number_of_groups          3
  set_loose_grouping
  start_random
  percent_chance 75
  number_of_objects 1
  percent_chance 25
  number_of_objects 2
  end_random
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 10
  min_distance_to_players    40
  max_distance_to_players    120
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

> **They ask:** Now this: Every player should have a herd. I think of this: sheep: 4 for every player, at least 7 tiles from the players; sheep: 2 groups of 2 for every player, at least 17 tiles from the players.

**Vitruvius:** After the block `create_object DEER`, put this in:

```rms
create_object SHEEP
{
  number_of_groups      1
  number_of_objects      4
  min_distance_to_players    7
  max_distance_to_players    9
  set_gaia_object_only
  set_place_for_every_player
  min_distance_group_placement    4
}

create_object SHEEP
{
  number_of_groups      2
  number_of_objects      2
  min_distance_to_players    17
  max_distance_to_players    22
  set_gaia_object_only
  set_place_for_every_player
  min_distance_group_placement    4
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

> **They ask:** Thank you. Next: Add some birds, only for beauty. I think of this: hawk: 7.

**Vitruvius:** After the `endif` of `if GIGANTIC_MAP`, put this in:

```rms
create_object HAWK
{
   number_of_objects         7
   set_scaling_to_map_size
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_scaling_to_map_size` makes the number grow with the map.

> **They ask:** Now the whole file, with everything in it.

**Vitruvius:** Here it is, with Regicide, the wild beasts, the herds of the players and birds in their places:

> *[Map of 10,958 characters, whole in the lesson itself.]*

I have read it, not played it. Make it a few times and look at it before you show it to friends.

---

### 394

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Death Match should do without the part with o straggler. Every other game keeps it.
>
> The script has 220,811 characters in 7,977 lines. What stands where:
> 1-1927 before the first section: 0 blocks, 75 `if`
> 1928-2240 <PLAYER_SETUP>: 0 blocks, 7 `if`
> 2241-2891 <LAND_GENERATION>: 14 blocks, 0 `if`
> 2892-2957 <ELEVATION_GENERATION>: 3 blocks, 0 `if`
> 2958-2992 <CLIFF_GENERATION>: 0 blocks, 1 `if`
> 2993-3867 <TERRAIN_GENERATION>: 90 blocks, 1 `if`
> 3868-7977 <OBJECTS_GENERATION>: 136 blocks, 61 `if`
>   ... more ...
>       5627 elseif INFINITE_RESOURCES
>       5628 else
>         5629 if TOWN_HERDABLE
>           5630-5645 create_object PH_GENERIC_OFF for every player
>           5647-5664 create_object PH_GENERIC_OFF for every player
>           5666-5682 create_object PH_GENERIC_OFF for every player
>           5684-5700 create_object PH_GENERIC_OFF for every player
>         5701 endif of TOWN_HERDABLE
>         5703-5722 if TOWN_HERDABLE: PH_GENERIC_ON, PH_GENERIC_OFF
>         5724-5749 create_object HERDABLE_A for every player
>         5751-5778 create_object HERDABLE_A for every player
>         5780-5804 if FAT_HERDABLE / else: HERDABLE_A
>         5806 if EMPIRE_WARS_MODE
>         5807 else
>           5808-5842 create_object HERDABLE_A for every player
>           5844-5852 create_object HERDABLE_A for every player
>           5854-5858 if ESCALATION_MODE
>           5860-5913 if LIMIT_GENERATION / else: HERDABLE_A
>         5914 endif of EMPIRE_WARS_MODE
>         5916-5956 create_object LUREABLE_A for every player
>       5957 endif of DEATH_MATCH
>     5958 endif of NOMAD_START
>     5960-5986 create_object O_STRAGGLER
>     5988-6033 if LEGACY_RELICS: RELIC
>     6035 if INFINITE_RESOURCES
>     6036 else
>       6037-6084 create_object GOLD
>       6086-6131 create_object STONE
>       6133-6179 create_object UNGULATE_B
>     6180 endif of INFINITE_RESOURCES
>     6182-6191 create_object PH_GENERIC_ON
>     6193-6209 create_object PH_WATER_ON
>     6211-6229 create_object PH_WATER_ON
>     6231-6245 create_object TREE_REEDS
>     6247-6263 create_object TREE_REEDS
>     6265 #define EXTRA_STUFF
>     6266 if EXTRA_STUFF
>       6267 if EMPIRE_WARS_MODE
>         6269-6272 dice: LM_A, LF_A
>         6274-6282 if CENTRALISE_OBJECT / else: LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF
>         6283 {
>         6284 set_place_for_every_player
>         6285 min_distance_to_players 1
>         6286 actor_area_to_place_in 2000
>         6288 actor_area 1000
>   ... more ...
>
> Names that exist: BASE_TERRAIN = 0, O_STRAGGLER = 1248, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF.
>
> Actor areas that are taken: 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1300 (HOUSE), 1310 (BARRACKS), 1320 (BLACKSMITH), 501 (PH_LAND_ON), 503 (PH_WATER_ON), 504 (PH_WATER_ON), 505 (MOUNTAIN_GRASS_A), 101 (RELIC).
>
> Lines 5960 to 5986:
> ```rms
> create_object O_STRAGGLER
>       {
>         number_of_objects 24
>         min_distance_to_players 16
>         set_scaling_to_map_size
>         temp_min_distance_group_placement 2
>         terrain_to_place_on BASE_TERRAIN
>
>         min_distance_group_placement 1
>         max_distance_to_other_zones 4
>         avoid_forest_zone 2
>         avoid_cliff_zone 2
>         min_distance_to_map_edge 2
>
>         actor_area 60
>         actor_area_radius 2
>
>         avoid_actor_area 30 /* Lureable */
>         avoid_actor_area 40 /* Near Ungulate */
>         avoid_actor_area 41 /* Far Ungulate */
>         avoid_actor_area 702 /* Minimum Shrubbery Gold Divider */
>         avoid_actor_area 802 /* Minimum Primary Gold Divider */
>         avoid_actor_area 812 /* Minimum Secondary Gold Divider */
>         avoid_actor_area 822 /* Minimum Tertiary Gold Divider */
>         avoid_actor_area 902 /* Minimum Primary Stone Divider */
>         avoid_actor_area 912 /* Minimum Secondary Stone Divider */
>       }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** There is no word for "not", so the first half after `if DEATH_MATCH` stays empty, and `else` serves every other game. They stay as they were. `temp_min_distance_group_placement` keeps the groups of one block apart.

Instead of lines 5960 to 5986:
```rms
    if DEATH_MATCH
    else
      create_object O_STRAGGLER
      {
        number_of_objects 24
        min_distance_to_players 16
        set_scaling_to_map_size
        temp_min_distance_group_placement 2
        terrain_to_place_on BASE_TERRAIN

        min_distance_group_placement 1
        max_distance_to_other_zones 4
        avoid_forest_zone 2
        avoid_cliff_zone 2
        min_distance_to_map_edge 2

        actor_area 60
        actor_area_radius 2

        avoid_actor_area 30 /* Lureable */
        avoid_actor_area 40 /* Near Ungulate */
        avoid_actor_area 41 /* Far Ungulate */
        avoid_actor_area 702 /* Minimum Shrubbery Gold Divider */
        avoid_actor_area 802 /* Minimum Primary Gold Divider */
        avoid_actor_area 812 /* Minimum Secondary Gold Divider */
        avoid_actor_area 822 /* Minimum Tertiary Gold Divider */
        avoid_actor_area 902 /* Minimum Primary Stone Divider */
        avoid_actor_area 912 /* Minimum Secondary Stone Divider */
      }
    endif
```

---

### 395

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add woods.
>
> The script has 31,494 characters in 1,090 lines. What stands where:
> 1-239 before the first section: 0 blocks, 0 `if`
> 240-245 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 246-333 <LAND_GENERATION>: 6 blocks, 3 `if`
> 334-368 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 369-518 <TERRAIN_GENERATION>: 46 blocks, 1 `if`
>   371-377 if AUTMUMN_BIOME / JUNGLE_BIOME / ARID_BIOME / ALPINE_BIOME / GRAVEL_BIOME / ...
>   379-385 create_terrain LAND_A2
>   387-392 create_terrain HILL_A
>   394-399 create_terrain HILL_A
>   401-408 create_terrain FOREST_A
>   411-415 create_terrain PLACEHOLDER_1
>   416-422 create_terrain FOREST_A
>   423-427 create_terrain PLACEHOLDER_2
>   428-432 create_terrain PLACEHOLDER_2
>   434 create_terrain PLACEHOLDER_1
>   435 create_terrain FOREST_A
>   436 create_terrain PLACEHOLDER_2
>   437 create_terrain PLACEHOLDER_2
>   439 create_terrain PLACEHOLDER_1
>   440 create_terrain FOREST_A
>   441 create_terrain PLACEHOLDER_2
>   442 create_terrain PLACEHOLDER_2
>   444 create_terrain PLACEHOLDER_1
>   445 create_terrain FOREST_A
>   446 create_terrain PLACEHOLDER_2
>   447 create_terrain PLACEHOLDER_2
>   449 create_terrain PLACEHOLDER_1
>   450 create_terrain PLACEHOLDER_2
>   451 create_terrain PLACEHOLDER_2
>   453 create_terrain PLACEHOLDER_1
>   454 create_terrain FOREST_A
>   455 create_terrain PLACEHOLDER_2
>   456 create_terrain PLACEHOLDER_2
>   458 create_terrain PLACEHOLDER_1
>   459 create_terrain FOREST_A
>   460 create_terrain PLACEHOLDER_2
>   461 create_terrain PLACEHOLDER_2
>   463 create_terrain PLACEHOLDER_1
>   464 create_terrain FOREST_A
>   465 create_terrain PLACEHOLDER_2
>   466 create_terrain PLACEHOLDER_2
>   469 create_terrain LAND_A1
>   470 create_terrain LAND_A1
>   471 create_terrain LAND_A1
>   472 create_terrain LAND_A1
>   473 create_terrain LAND_A1
>   475-480 create_terrain LAND_A2
>   482-488 create_terrain LAND_B
>   489-495 create_terrain LAND_B
>   497-503 create_terrain MED_WATER
>   ... more ...
> 519-545 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 546-1090 <OBJECTS_GENERATION>: 33 blocks, 4 `if`
>
> Names that exist: PLACEHOLDER_1 = 68, FOREST_A = 56, ONGRID_PLACEHOLDER_2 = 1613, ONGRID_PLACEHOLDER = 278, PLACEHOLDER_2 = 69, SHOREFISH_TYPE = 69, BIRD_TYPE = 1056, PREDATOR_TYPE = 126, DEER_TYPE = 65, BOAR_TYPE = 48, SHEEP_IS_COW, SHEEP_TYPE = 1245, BERRY_TYPE = 59, ALPINE_ANIMALS, ARID_ANIMALS, JUNGLE_ANIMALS.
>
> Actor areas that are taken: 1040 (TOWN_CENTER), 1014 (ONGRID_PLACEHOLDER_2), 1018 (ONGRID_PLACEHOLDER_2), 1022 (ONGRID_PLACEHOLDER_2), 1026 (ONGRID_PLACEHOLDER_2), 1030 (ONGRID_PLACEHOLDER_2), 1035 (ONGRID_PLACEHOLDER_2), 11 (BERRY_TYPE), 6 (SHEEP_TYPE).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`. `set_avoid_player_start_areas` keeps it away from the towns.

After line 449:
```rms
create_terrain FOREST_A { base_terrain PLACEHOLDER_1 number_of_clumps 3 number_of_tiles 150 spacing_to_other_terrain_types 2 set_avoid_player_start_areas 15 }
```

---

### 396

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Scatter some herds for the scouts to find. I think of this: sheep: 8 groups of 2.
>
> The script has 4,472 characters in 231 lines. What stands where:
> 1-20 before the first section: 0 blocks, 0 `if`
> 21-25 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 26-51 <LAND_GENERATION>: 2 blocks, 0 `if`
> 52-70 <TERRAIN_GENERATION>: 2 blocks, 0 `if`
> 71-221 <OBJECTS_GENERATION>: 15 blocks, 1 `if`
>   75-80 create_object TOWN_CENTER for every player
>   82-87 create_object VILLAGER for every player
>   89-94 create_object TRANSPORT_SHIP for every player
>   96-102 create_object SCOUT for every player
>   104-111 create_object SHEEP for every player
>   113-120 create_object OAKTREE for every player
>   122-130 if REGICIDE: KING
>   134-142 create_object GOLD
>   144-152 create_object STONE
>   154-162 create_object FORAGE
>   165-170 create_object SHORE_FISH
>   174-179 create_object SNAPPER
>   181-191 create_object GOLD
>   193-203 create_object STONE
>   207-213 create_object RELIC
>   215-219 create_object HAWK
> 222-231 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: STRIP = 14, LAND = 6, ISLAND = 14.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 163:
```rms
create_object SHEEP /* Should generate four groups around each player */
{
  number_of_objects 2
  number_of_groups 8
  set_loose_grouping
  set_scaling_to_player_number
  temp_min_distance_group_placement 17
  terrain_to_place_on STRIP
}
```

---

### 397

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: It works, but it looks empty. Add ornaments. I think of this: stump: 32.
>
> The script has 42,491 characters in 1,471 lines. What stands where:
> 1-236 before the first section: 0 blocks, 1 `if`
> 237-259 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 260-316 <LAND_GENERATION>: 2 blocks, 0 `if`
> 317-341 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 342-345 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 346-735 <TERRAIN_GENERATION>: 41 blocks, 1 `if`
> 736-759 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 760-1471 <OBJECTS_GENERATION>: 17 blocks, 5 `if`
>   ... more ...
>     794-834 if NOMAD_START / else
>     836 if INFINITE_RESOURCES
>     837 else
>       838-907 create_object FORAGE_BUSH
>       909-917 create_object PLACEHOLDER_GENERIC
>       919-989 create_object GOLD
>       991-999 create_object PLACEHOLDER_GENERIC
>       1001-1071 create_object GOLD
>       1073-1081 create_object PLACEHOLDER_GENERIC
>       1083-1153 create_object STONE
>       1155-1163 create_object PLACEHOLDER_GENERIC
>       1165-1236 create_object HUNTABLE_SMALL_B
>       1238-1309 create_object HUNTABLE_B
>     1310 endif of INFINITE_RESOURCES
>     1312-1316 if DEATH_MATCH / else
>     1318 #include_drs includes/neritic.inc
>     1319 #include_drs includes/oysters.inc
>     1321 #include_drs includes/aquatic_freshwater.inc
>     1322 #include_drs includes/aquatic_saltwater.inc
>     1324-1335 if DEATH_MATCH / else
>     1337 #define RELIC_TYPE_UNRESTRICTED
>     1339 #include_drs includes/relics.inc
>     1341 #define EXTRA_STUFF
>     1342 if EXTRA_STUFF
>       1343-1353 if EMPIRE_WARS_MODE / ESCALATION_MODE
>       1355 #define AESTHETICS
>       1356 if AESTHETICS
>         1357 #include_drs includes/birds.inc
>         1360 if AFROTROPICAL_TROPICAL
>           1361-1374 create_object BOULDER_A
>           1376-1389 create_object BOULDER_B
>         1390 elseif NEOTROPICAL_TROPICAL
>         1391 elseif NEARCTIC_TEMPERATE
>           1392-1406 create_object ROCK_A
>         1407 elseif INDOMALAYAN_TROPICAL
>           1408-1421 create_object PLANT_BUSH
>           1423-1436 create_object PLANT_FLOWERS
>           1438-1451 create_object PLANT_LAVENDER
>         1452 elseif PALAEARCTIC_ASIA_TEMPERATE
>           1453-1466 create_object PLANT_LAVENDER
>         1467 elseif PALAEARCTIC_MIDDLE_EAST_DESERT
>         1468 endif of AFROTROPICAL_TROPICAL
>       1469 endif of AESTHETICS
>     1470 endif of EXTRA_STUFF
>   1471 endif of TERRAIN_DEBUGGING
>
> Names that exist: EDGE_TERRAIN = 11, AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_TYPE_UNRESTRICTED, STRAGGLER_SPACING = 12, STRAGGLER_DISTANCE = 28, STRAGGLER_RADIUS = 7, STRAGGLER_GROUPS = 1024, STRAGGLER_COUNT = 3, LUREABLE_DISTANCE = 12, HUNTABLE_DISTANCE = 12, HUNTABLE_GROUPS = 1, HUNTABLE_COUNT = 2, HERDABLE_DISTANCE = 12, HERDABLE_STARTING_COUNT_FOUR.
>
> Actor areas that are taken: 1000 (FORAGE_BUSH), 11000 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1011 (GOLD), 11011 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1040 (HUNTABLE_SMALL_B), 1045 (HUNTABLE_B), 8000 (BOULDER_A), 8001 (ROCK_A).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 1358:
```rms
        create_object STUMP
        {
          number_of_objects 32
          set_scaling_to_map_size
          temp_min_distance_group_placement 1
          terrain_to_place_on EDGE_TERRAIN
        }
```

---

### 398

> **They ask:** Make the ground prettier with small things. I think of this: orangebush: 5 for every player, at least 9 tiles from the players.
>
> > *[Map of 14,482 characters, whole in the lesson itself.]*

**Vitruvius:** After the block `create_object RELIC`, put this in:

```rms
/* forage - one less than usual because of the fish */
create_object DLC_ORANGEBUSH {
  number_of_objects 5
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 13
  set_circular_placement
  min_distance_group_placement 4
  avoid_forest_zone 2
  avoid_actor_area 1
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player. I have read it, not played it.

---

### 399

> **They ask:** Each player needs more to mine at home. I think of this: gold: 7 for every player, at least 11 tiles from the players; gold: 4 for every player, at least 15 tiles from the players; gold: 4 for every player, at least 28 tiles from the players; stone: 5 for every player, at least 11 tiles from the players; stone: 4 for every player, at least 28 tiles from the players.
>
> > *[Map of 13,860 characters, whole in the lesson itself.]*

**Vitruvius:** After the block `create_object FORAGE`, put this in:

```rms
/* near gold */
create_object GOLD {
  number_of_objects 7
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 11
  max_distance_to_players 13
  set_circular_placement
  min_distance_group_placement 4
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
  min_distance_to_players 15
  max_distance_to_players 18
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
  min_distance_to_players 28
  max_distance_to_players 29
  set_circular_placement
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
  min_distance_to_players 11
  max_distance_to_players 13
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
  min_distance_to_players 28
  max_distance_to_players 29
  set_circular_placement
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

### 400

> **They ask:** The herds are missing. Add them for every player.
>
> > *[Map of 10,183 characters, whole in the lesson itself.]*

**Vitruvius:** After the block `create_object STONE`, put this in:

```rms
create_object SHEEP /* primary */
{
     number_of_objects 4
     set_loose_grouping
     set_gaia_object_only
     set_place_for_every_player
     min_distance_to_players    9
     max_distance_to_players    11
}
create_object SHEEP /* secondary */
{
     number_of_objects 2
  number_of_groups 2
     set_loose_grouping
     set_gaia_object_only
     set_place_for_every_player
     min_distance_to_players    14
     max_distance_to_players    30
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player. I have read it, not played it.

---

### 401

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add fish, please.
>
> The script has 15,592 characters in 753 lines. What stands where:
> 2-8 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 9-49 <LAND_GENERATION>: 1 blocks, 1 `if`
> 50-73 <TERRAIN_GENERATION>: 2 blocks, 0 `if`
> 74-81 <ELEVATION_GENERATION>: 0 blocks, 1 `if`
> 82-732 <OBJECTS_GENERATION>: 23 blocks, 28 `if`
>   ... more ...
>   210-213 dice: AMERICANSTYLE, EUROPEANSTYLE
>   215-223 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE and 1 more
>   225-227 if SPLITNOMAD / STANDARD_RESOURCES
>   229-244 if DEATH_MATCH / else
>   246-248 if SPLITNOMAD / STANDARD_RESOURCES
>   250-273 if DEATH_MATCH / else
>   275-277 if SPLITNOMAD / STANDARD_RESOURCES
>   279-293 if DEATH_MATCH / else
>   295-297 if SPLITNOMAD / STANDARD_RESOURCES
>   299-313 if DEATH_MATCH / else
>   315-317 if SPLITNOMAD / STANDARD_RESOURCES
>   319-331 if DEATH_MATCH / else
>   333-335 if SPLITNOMAD / STANDARD_RESOURCES
>   337-342 create_object SCOUT for every player
>   344-353 create_object SHEEP for every player
>   355-364 create_object SHEEP for every player
>   366-375 create_object SHEEP for every player
>   376-385 create_object DEER for every player
>   387-396 create_object BOAR for every player
>   398-407 create_object BOAR for every player
>   409-420 create_object GOLD for every player
>   423-434 create_object GOLD for every player
>   436-448 create_object GOLD for every player
>   450-461 create_object STONE for every player
>   464-476 create_object STONE for every player
>   478-488 create_object FORAGE for every player
>   489-500 if TINY_MAP: GOLD
>   502-513 if SMALL_MAP: GOLD
>   515-527 if MEDIUM_MAP: GOLD
>   529-541 if LARGE_MAP: GOLD
>   543-555 if HUGE_MAP: GOLD
>   557-569 if GIGANTIC_MAP: GOLD
>   571-583 if TINY_MAP: STONE
>   585-597 if SMALL_MAP: STONE
>   599-611 if MEDIUM_MAP: STONE
>   613-625 if LARGE_MAP: STONE
>   627-639 if HUGE_MAP: STONE
>   641-653 if GIGANTIC_MAP: STONE
>   655-667 if LARGE_MAP: FORAGE
>   669-681 if HUGE_MAP: FORAGE
>   683-695 if GIGANTIC_MAP: FORAGE
>   701 #define PINE__
>   703-709 create_object PINETREE
>   712-720 create_object PINE_FOREST_TREE for every player
>   721-729 create_object PINE_FOREST_TREE for every player
> 733-753 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: PINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 698:
```rms
create_object TUNA
{
  number_of_objects 190
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 5
     temp_min_distance_group_placement 11
}

create_object SHORE_FISH
{
  number_of_objects 25
     set_scaling_to_map_size
     min_distance_group_placement 5
     set_gaia_object_only
}
```

---

### 402

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: I want relics on this map, out in the open.
>
> The script has 80,185 characters in 2,140 lines. What stands where:
> 1-287 before the first section: 0 blocks, 2 `if`
> 288-304 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 305-521 <LAND_GENERATION>: 130 blocks, 2 `if`
> 522-558 <ELEVATION_GENERATION>: 3 blocks, 0 `if`
> 559-562 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 563-1498 <TERRAIN_GENERATION>: 108 blocks, 0 `if`
> 1499-2140 <OBJECTS_GENERATION>: 15 blocks, 13 `if`
>   ... more ...
>       1591 #define GOLD_ADDITIONAL
>       1593 #const STONE_PRIMARY_DISTANCE 10
>       1594 #define STONE_PRIMARY
>       1596 #const STONE_SECONDARY_DISTANCE 20
>       1597 #define STONE_SECONDARY
>       1599 #const STONE_ADDITIONAL_FOREST_DISTANCE 4
>       1600 #define STONE_ADDITIONAL
>       1602 #include_drs includes/starting_resources.inc
>       1604-1656 if DEATH_MATCH / INFINITE_RESOURCES / else
>     1657 endif of NOMAD_START
>     1659 if INFINITE_RESOURCES
>     1660 else
>       1661-1731 create_object FORAGE_BUSH
>       1733-1741 create_object PLACEHOLDER_GENERIC
>       1743-1815 create_object HUNTABLE_B
>     1816 endif of INFINITE_RESOURCES
>     1818-1822 if DEATH_MATCH / else
>     1824 #include_drs includes/neritic.inc
>     1825 #include_drs includes/oysters.inc
>     1827 #include_drs includes/aquatic_freshwater.inc
>     1828 #include_drs includes/aquatic_saltwater.inc
>     1830-1837 if DEATH_MATCH / else
>     1840 #define RELIC_TYPE_UNRESTRICTED
>     1842 #include_drs includes/relics.inc
>     1843 #include_drs includes/remote_resources.inc
>     1845 #define EXTRA_STUFF
>     1846 if EXTRA_STUFF
>       1847-1859 if EMPIRE_WARS_MODE / ESCALATION_MODE
>       1861 #define AESTHETICS
>       1862 if AESTHETICS
>         1863 #include_drs includes/birds.inc
>         1865-1884 if AFROTROPICAL_TROPICAL / NEOTROPICAL_TROPICAL / PALAEARCTIC_EUROPE_TEMPERATE / else: YURT_STEPPE_A, YURT_STEPPE_B, YURT_STEPPE_C, YURT_WOOD_A and 5 more
>         1885 {
>         1886-1888 if PALAEARCTIC_EUROPE_TEMPERATE
>         1890 place_on_specific_land_id 420
>         1891 set_gaia_object_only
>         1892 set_gaia_unconvertible
>         1893 make_indestructible
>         1894 find_closest
>         1896 min_distance_group_placement 1
>         1897 avoid_forest_zone 3
>         1899 actor_area 8000
>         1900 actor_area_radius 2
>         1901 }
>         1903-1911 if AFROTROPICAL_TROPICAL / NEOTROPICAL_TROPICAL / PALAEARCTIC_EUROPE_TEMPERATE / else: LEATHERWORK_EQUIPMENT, BARRELS, IMPALED_CORPSE, RUGS
>   ... more ...
>
> Names that exist: MIDDLE_TERRAIN = 76, AESTHETICS, LIMITED_LUMBER_CAMPS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_TYPE_UNRESTRICTED, STRAGGLER_GROUPS = 16, LUREABLE_SPACING = 12, LUREABLE_DISTANCE = 12, HUNTABLE_SMALL_CAA_A = 7000, HUNTABLE_CAA_A = 7000, HUNTABLE_SMALL_DISTANCE = 12, HUNTABLE_SMALL_GROUPS = 1, HUNTABLE_SMALL_COUNT = 8, HUNTABLE_DISTANCE = 12, HUNTABLE_GROUPS = 1.
>
> Actor areas that are taken: 7000 (PLACEHOLDER_GENERIC), 7001 (PLACEHOLDER_GENERIC), 1000 (FORAGE_BUSH), 11000 (PLACEHOLDER_GENERIC), 1045 (HUNTABLE_B), 8000 (PAGODA_B), 8001 (RUGS), 8002 (BARRELS), 8004 (PLANT_WEEDS), 8003 (ROCK), 0 (STUMP).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 1838:
```rms
    create_object RELIC
    {
      if MAPSIZE_MINI
        number_of_objects 2
      elseif MAPSIZE_TINY
        number_of_objects 3
      elseif MAPSIZE_SMALL
        number_of_objects 4
      elseif MAPSIZE_MEDIUM
        number_of_objects 4
      elseif MAPSIZE_NORMAL
        number_of_objects 5
      elseif MAPSIZE_LARGE
        number_of_objects 6
      elseif MAPSIZE_HUGE
        number_of_objects 6
      elseif MAPSIZE_GIANT
        number_of_objects 6
      elseif MAPSIZE_MASSIVE
        number_of_objects 7
      elseif MAPSIZE_ENORMOUS
        number_of_objects 8
      elseif MAPSIZE_COLOSSAL
        number_of_objects 8
      elseif MAPSIZE_INCREDIBLE
        number_of_objects 9
      elseif MAPSIZE_MONSTROUS
        number_of_objects 10
      elseif MAPSIZE_LUDICROUS
        number_of_objects 12
      endif

      min_distance_to_players 32
      temp_min_distance_group_placement 16
      terrain_to_place_on MIDDLE_TERRAIN

      min_distance_group_placement 1
      max_distance_to_other_zones 2
      avoid_forest_zone 2
      avoid_cliff_zone 2
      min_distance_to_map_edge 4

      actor_area 1500
      actor_area_radius 1

      avoid_actor_area 10102 /* Minimum Primary Forage Bush Distance */
      avoid_actor_area 10112 /* Minimum Secondary Forage Bush Distance */
      avoid_actor_area 10122 /* Minimum Tertiary Forage Bush Distance */
      avoid_actor_area 10202 /* Minimum Primary Gold Distance */
      avoid_actor_area 10212 /* Minimum Secondary Gold Distance */
      avoid_actor_area 10222 /* Minimum Tertiary Gold Distance */
      avoid_actor_area 10302 /* Minimum Primary Stone Distance */
      avoid_actor_area 10312 /* Minimum Secondary Stone Distance */
      avoid_actor_area 10322 /* Minimum Tertiary Stone Distance */

      avoid_actor_area RELIC_CAA_A
      avoid_actor_area RELIC_CAA_B
      avoid_actor_area RELIC_CAA_C
      avoid_actor_area RELIC_CAA_D
      avoid_actor_area RELIC_CAA_E
    }
```

---

### 403

> **They ask:** On Medium it is right, but it does not change with the size of the map. Mend that.
>
> > *[Map of 14,788 characters, whole in the lesson itself.]*

**Vitruvius:** Take this out:

```rms
create_player_lands
{
  terrain_type SNOW
  land_percent 100
  set_zone_by_team
  base_size 9
    other_zone_avoidance_distance 24

}
```

and put this in its place:

```rms
create_player_lands
{
  terrain_type SNOW
  land_percent 100
  set_zone_by_team
  base_size 9
if TINY_MAP
    other_zone_avoidance_distance 20
elseif SMALL_MAP
    other_zone_avoidance_distance 22
elseif MEDIUM_MAP
    other_zone_avoidance_distance 24
elseif LARGE_MAP
    other_zone_avoidance_distance 26
elseif HUGE_MAP
    other_zone_avoidance_distance 28
elseif GIGANTIC_MAP
    other_zone_avoidance_distance 30
endif

}
```

The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes. I have read it, not played it.

---

### 404

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add woods. I think of this: snow forest in 3 clumps.
>
> The script has 31,630 characters in 1,276 lines. What stands where:
> 1-5 before the first section: 0 blocks, 0 `if`
> 6-11 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 12-29 <LAND_GENERATION>: 1 blocks, 0 `if`
> 30-62 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 63-104 <CLIFF_GENERATION>: 0 blocks, 1 `if`
> 105-228 <TERRAIN_GENERATION>: 65 blocks, 0 `if`
>   ... more ...
>   139 create_terrain SNOW_HEAVY
>   140 create_terrain SNOW_FOREST
>   141 create_terrain SNOW_LIGHT
>   142 create_terrain SNOW_LIGHT
>   143 create_terrain SNOW_LIGHT
>   144 create_terrain SNOW_LIGHT
>   145 create_terrain SNOW_LIGHT
>   147 create_terrain SNOW_HEAVY
>   148 create_terrain SNOW_FOREST
>   149 create_terrain SNOW_LIGHT
>   150 create_terrain SNOW_LIGHT
>   151 create_terrain SNOW_LIGHT
>   152 create_terrain SNOW_LIGHT
>   153 create_terrain SNOW_LIGHT
>   155 create_terrain SNOW_HEAVY
>   156 create_terrain SNOW_FOREST
>   157 create_terrain SNOW_LIGHT
>   158 create_terrain SNOW_LIGHT
>   159 create_terrain SNOW_LIGHT
>   160 create_terrain SNOW_LIGHT
>   161 create_terrain SNOW_LIGHT
>   163 create_terrain SNOW_HEAVY
>   164 create_terrain SNOW_LIGHT
>   165 create_terrain SNOW_LIGHT
>   166 create_terrain SNOW_LIGHT
>   167 create_terrain SNOW_LIGHT
>   168 create_terrain SNOW_LIGHT
>   170 create_terrain SNOW_HEAVY
>   171 create_terrain SNOW_FOREST
>   172 create_terrain SNOW_LIGHT
>   173 create_terrain SNOW_LIGHT
>   174 create_terrain SNOW_LIGHT
>   175 create_terrain SNOW_LIGHT
>   176 create_terrain SNOW_LIGHT
>   178 create_terrain SNOW_HEAVY
>   179 create_terrain SNOW_FOREST
>   180 create_terrain SNOW_LIGHT
>   181 create_terrain SNOW_LIGHT
>   182 create_terrain SNOW_LIGHT
>   183 create_terrain SNOW_LIGHT
>   184 create_terrain SNOW_LIGHT
>   186 create_terrain SNOW_HEAVY
>   187 create_terrain SNOW_FOREST
>   188 create_terrain SNOW_LIGHT
>   189 create_terrain SNOW_LIGHT
>   ... more ...
> 229-1276 <OBJECTS_GENERATION>: 44 blocks, 15 `if`
>
> Names that exist: SNOW_HEAVY = 74, DEATH_MATCH, BLANKOBJECT = 647, SNOW_LIGHT = 73, UNDERBRUSH_SNOW = 72.
>
> Actor areas that are taken: 8 (LUMBER_CAMP), 71 (VILLAGER), 9 (LUMBER_CAMP), 72 (VILLAGER), 99 (LUMBER_CAMP), 73 (VILLAGER), 80 (BLACKSMITH), 51 (BARRACKS), 1212 (BLANKOBJECT), 61 (GOLD), 62 (GOLD), 63 (STONE), 65 (STONE), 1409 (BLANKOBJECT), 66 (GOLD), 67 (STONE).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`. `set_avoid_player_start_areas` keeps it away from the towns.

After line 163:
```rms
create_terrain SNOW_FOREST { base_terrain SNOW_HEAVY number_of_tiles 200 number_of_clumps 3 set_avoid_player_start_areas 16 }
```

---

[Next page](grow_v1_20.md)
