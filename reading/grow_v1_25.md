# For the next class: a finished map grows, piece by piece, page 25 of 34

### 514

> **They ask:** The herds are missing. Add them for every player. I think of this: sheep: 4 for every player, at least 10 tiles from the players; sheep: 2 groups of 2 for every player, at least 14 tiles from the players.
>
> > *[Map of 5,387 characters, whole in the lesson itself.]*

**Vitruvius:** After the block `create_object STONE`, put this in:

```rms
create_object SHEEP
{
   number_of_objects 4
   set_loose_grouping
   set_gaia_object_only
   set_place_for_every_player
   min_distance_to_players    10
   max_distance_to_players    12
}

create_object SHEEP
{
   number_of_objects 2
   number_of_groups  2
   set_loose_grouping
   set_gaia_object_only
   set_place_for_every_player
   min_distance_to_players    14
   max_distance_to_players    30
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

> **They ask:** Now this: Make fishing worth the boats.

**Vitruvius:** After the block `create_object STONE`, put this in:

```rms
create_object SHORE_FISH
{
   number_of_objects  16
   set_gaia_object_only
   terrain_to_place_on      WATER
   set_scaling_to_map_size
   min_distance_group_placement    2
}

create_object SALMON
{
   number_of_objects  8
   set_gaia_object_only
   terrain_to_place_on      WATER
   set_scaling_to_map_size
   min_distance_group_placement    2
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_scaling_to_map_size` makes the number grow with the map.

> **They ask:** Now this: It is too safe out there. Add wild beasts.

**Vitruvius:** After the line `}`, put this in:

```rms
if TROPICAL_MAP
create_object JAGUAR
{
  number_of_objects          2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    30
  max_distance_to_players    40
}
else
create_object WOLF
{
  number_of_objects          2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    30
  max_distance_to_players    40
}
endif
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

> **They ask:** Good. There is too little forest. Add more.

**Vitruvius:** After the block `create_terrain LEAVES`, put this in:

```rms
create_terrain FOREST
{
  base_terrain        GRASS2
  land_percent        18
  number_of_clumps      23
  set_scale_by_groups
  set_avoid_player_start_areas
}
```

Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`. `set_avoid_player_start_areas` keeps it away from the towns.

> **They ask:** That is all. Give me the whole map now, please.

**Vitruvius:** Here it is, with the herds of the players, fish, the wild beasts and the woods in their places:

> *[Map of 6,666 characters, whole in the lesson itself.]*

I have read it, not played it. Make it a few times and look at it before you show it to friends.

---

### 515

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make the ground more varied. I think of this: slope terrain in 80 clumps.
>
> The script has 209,540 characters in 7,350 lines. What stands where:
> 1-1919 before the first section: 0 blocks, 75 `if`
> 1920-2232 <PLAYER_SETUP>: 0 blocks, 7 `if`
> 2233-2674 <LAND_GENERATION>: 39 blocks, 3 `if`
> 2675-2725 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 2726-2760 <CLIFF_GENERATION>: 0 blocks, 1 `if`
> 2761-3292 <TERRAIN_GENERATION>: 55 blocks, 1 `if`
>   2762-2778 if THEME_AMERICAN / THEME_COLD / THEME_AFRICAN / THEME_EASTERN / THEME_TROPICAL / ...
>   2780-2788 create_terrain BASE_TERRAIN
>   2790-2798 create_terrain PLACEHOLDER_TERRAIN
>   2800-2806 create_terrain SLOPE_TERRAIN
>   2808-2814 create_terrain SLOPE_TERRAIN
>   2816-2824 create_terrain BASE_FOREST
>   2826-2832 create_terrain BASE_TERRAIN
>   2834-2842 create_terrain BASE_TERRAIN
>   2844-2852 create_terrain BASE_TERRAIN
>   2854-2862 create_terrain BASE_TERRAIN
>   2864-2872 create_terrain SPAWN_TERRAIN
>   2874-2882 create_terrain SLOPE_TERRAIN
>   2885-2893 create_terrain BASE_FOREST
>   2895-2927 create_terrain SLOPE_FOREST
>   2929 if COLLAPSE
>     2930-2938 create_terrain SLOPE_TERRAIN
>     2940-2948 create_terrain SLOPE_TERRAIN
>     2950-2958 create_terrain SLOPE_TERRAIN
>     2960-2968 create_terrain SLOPE_TERRAIN
>     2970-2978 create_terrain SLOPE_TERRAIN
>     2980-2988 create_terrain SLOPE_TERRAIN
>     2990-2998 create_terrain SLOPE_TERRAIN
>     3000-3008 create_terrain SLOPE_TERRAIN
>     3010-3018 create_terrain SLOPE_TERRAIN
>     3020-3028 create_terrain SLOPE_TERRAIN
>     3030-3038 create_terrain SLOPE_TERRAIN
>     3040-3048 create_terrain SLOPE_TERRAIN
>     3050-3058 create_terrain SLOPE_TERRAIN
>     3060-3068 create_terrain SLOPE_TERRAIN
>     3070-3078 create_terrain SLOPE_TERRAIN
>     3080-3088 create_terrain SLOPE_TERRAIN
>   3089 endif of COLLAPSE
>   3091-3099 create_terrain SPAWN_TERRAIN
>   3101-3109 create_terrain BASE_BLEND_A
>   3111-3118 create_terrain BASE_BLEND_B
>   3120-3127 create_terrain BASE_BLEND_C
>   3129-3135 create_terrain PLACEHOLDER_TERRAIN
>   3137-3143 create_terrain BASE_TERRAIN
>   3145-3151 create_terrain RESOURCE_TERRAIN
>   3153-3159 create_terrain PLACEHOLDER_TERRAIN
>   3161-3168 create_terrain BASE_TERRAIN
>   3170 if COLLAPSE
>     3171-3176 create_terrain RESOURCE_TERRAIN
>     3178-3183 create_terrain RESOURCE_TERRAIN
>     3185-3190 create_terrain RESOURCE_TERRAIN
>   ... more ...
> 3293-7350 <OBJECTS_GENERATION>: 126 blocks, 71 `if`
>
> Names that exist: SLOPE_TERRAIN = 6, SPAWN_TERRAIN = 3, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF.
>
> Actor areas that are taken: 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1300 (HOUSE), 1310 (BARRACKS), 1320 (BLACKSMITH), 500 (PH_GENERIC_ON), 501 (BOULDER_A), 502 (WILDLIFE), 101 (RELIC).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

After line 2883:
```rms
  create_terrain SLOPE_TERRAIN
  {
    base_terrain SPAWN_TERRAIN
    number_of_tiles 256
    number_of_clumps 80
    set_scale_by_groups
    height_limits 14 14
    terrain_mask 1
  }
```

---

### 516

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: For Regicide something is still missing: the part with king.
>
> The script has 61,698 characters in 2,145 lines. What stands where:
> 1-699 before the first section: 0 blocks, 0 `if`
> 700-716 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 717-918 <LAND_GENERATION>: 10 blocks, 2 `if`
> 919-937 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 938-1268 <TERRAIN_GENERATION>: 41 blocks, 1 `if`
> 1269-1342 <CONNECTION_GENERATION>: 4 blocks, 0 `if`
> 1343-2145 <OBJECTS_GENERATION>: 70 blocks, 7 `if`
>   1345-1349 create_object SWAMP_FILLER_TREE
>   1351-1361 create_object REED_TREE
>   1363-1373 create_object REED_TREE
>   1374-1380 create_object REED_TREE
>   1382 if NOMAD_VERSION
>     1383-1392 create_object VILLAGER for every player
>     1393-1403 create_object HORSE for every player
>     1404-1409 create_object TRANSPORT_SHIP for every player
>   1410 else
>     1411-1414 create_object TOWN_CENTER for every player
>     1415-1421 create_object VILLAGER for every player
>     1422-1428 create_object HORSE for every player
>     1429-1451 if REGICIDE: KING, VILLAGER, CASTLE
>     1452-1458 create_object TRANSPORT_SHIP for every player
>   1459 endif of NOMAD_VERSION
>   1461-1482 create_object RELIC
>   1487-1501 create_object COMMON_FORAGE for every player
>   1502-1516 create_object GOLD for every player
>   1517-1531 create_object STONE for every player
>   1533-1543 create_object DLC_PIG for every player
>   1544-1553 create_object PLAYER_BOAR for every player
>   1554-1564 create_object PLAYER_SHEEP for every player
>   1565-1575 create_object PLAYER_DEER for every player
>   1577-1584 create_object COMMON_STRAGGELR_A
>   1585-1592 create_object COMMON_STRAGGELR_B
>   1593-1600 create_object COMMON_STRAGGELR_C
>   1605-1616 create_object GOLD
>   1617-1628 create_object STONE
>   1629-1640 create_object COMMON_FORAGE
>   1642-1651 create_object NEUTRAL_BOAR
>   1652-1664 create_object NEUTRAL_SHEEP
>   1665-1676 create_object NEUTRAL_DEER
>   1677-1691 if NOMAD_VERSION / else: NEUTRAL_PREDATOR
>   1693-1698 create_object COMMON_STRAGGELR_A
>   1699-1704 create_object COMMON_STRAGGELR_B
>   1705-1710 create_object COMMON_STRAGGELR_C
>   1715-1726 create_object STONE
>   1727-1738 create_object GOLD
>   1740-1750 create_object HILL_SHEEP
>   1751-1761 create_object HILL_DEER
>   1762-1776 if NOMAD_VERSION / else: HILL_PREDATOR
>   1778-1783 create_object HILL_TREE
>   1784-1790 create_object HILL_TOP_TREE
>   1795-1806 create_object LOWLAND_FORAGE
>   1807-1818 create_object GOLD
>   ... more ...
>
> Names that exist: PLAYER_LAND_TERRAIN = 12, TOO_MANY_PLAYERS, ONGRID_PLACEHOLDER_1 = 278, REED_TREE = 1350, REED_SHALLOWS = 90, BEACH_WHITE = 53, SWAMP_FOREST = 55, SWAMP_TERRAIN = 54, RIVER_TERRAIN = 58, LAKE_TERRAIN = 1, BIRD_TYPE_E = 1305, BIRD_TYPE_D = 1056, BIRD_TYPE_C = 1028, BIRD_TYPE_B = 96, BIRD_TYPE_A = 96, GREAT_FISH_TYPE = 450.
>
> Actor areas that are taken: 1 (VILLAGER), 2 (HORSE).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** All of it stands in `if REGICIDE`, so every other game stays as it was. `set_place_for_every_player` gives the same to each player.

After line 1403:
```rms
  if REGICIDE
  create_object KING {
    set_place_for_every_player
    terrain_to_place_on PLAYER_LAND_TERRAIN
    min_distance_group_placement 1
    avoid_forest_zone 4
    max_distance_to_other_zones 4
    actor_area 3
    actor_area_radius 10
    avoid_actor_area 1
    avoid_actor_area 2
    avoid_actor_area 3
  }
  endif
```

---

### 517

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Look at `if 1_PLAYER_GAME / 2_PLAYER_GAME / 3_PLAYER_GAME / 4_PLAYER_GAME / 5_PLAYER_GAME / ...`. Let this follow the number of players.
>
> The script has 44,926 characters in 1,256 lines. What stands where:
> 1-252 before the first section: 0 blocks, 1 `if`
> 253-269 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 270-297 <LAND_GENERATION>: 2 blocks, 1 `if`
> 298-316 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 317-320 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 321-906 <TERRAIN_GENERATION>: 34 blocks, 8 `if`
>   322 #include_drs includes/colour.inc
>   323 color_correction COLOUR_MOOD
>   336 if POND_GENERATION
>     337 #define ONE_GENERATION
>     338 #define TWO_GENERATION
>     339 #define THREE_GENERATION
>     340 #define FOUR_GENERATION
>     342 #const POND_INNER_DISTANCE 26
>     344 #const POND_TILES 32
>     345 #const POND_CLUMPS 1
>     346 #const POND_SPACING 1
>     347 #const POND_AVOIDANCE 14
>     349-395 if ONE_GENERATION: PLACEHOLDER_TERRAIN_A, PLACEHOLDER_TERRAIN_B, WATER_SHALLOW, EDGE_TERRAIN
>     397-443 if TWO_GENERATION: PLACEHOLDER_TERRAIN_A, PLACEHOLDER_TERRAIN_B, WATER_SHALLOW, EDGE_TERRAIN
>     445-491 if THREE_GENERATION: PLACEHOLDER_TERRAIN_A, PLACEHOLDER_TERRAIN_B, WATER_SHALLOW, EDGE_TERRAIN
>     493-539 if FOUR_GENERATION: PLACEHOLDER_TERRAIN_A, PLACEHOLDER_TERRAIN_B, WATER_SHALLOW, EDGE_TERRAIN
>     541-587 if FIVE_GENERATION: PLACEHOLDER_TERRAIN_A, PLACEHOLDER_TERRAIN_B, WATER_SHALLOW, EDGE_TERRAIN
>     589-635 if SIX_GENERATION: PLACEHOLDER_TERRAIN_A, PLACEHOLDER_TERRAIN_B, WATER_SHALLOW, EDGE_TERRAIN
>     637-683 if SEVEN_GENERATION: PLACEHOLDER_TERRAIN_A, PLACEHOLDER_TERRAIN_B, WATER_SHALLOW, EDGE_TERRAIN
>     685-731 if EIGHT_GENERATION: PLACEHOLDER_TERRAIN_A, PLACEHOLDER_TERRAIN_B, WATER_SHALLOW, EDGE_TERRAIN
>   732 endif of POND_GENERATION
>   734 create_terrain EDGE_TERRAIN
>   735 create_terrain EDGE_TERRAIN
>   736 create_terrain EDGE_TERRAIN
>   737 create_terrain EDGE_TERRAIN
>   738 create_terrain EDGE_TERRAIN
>   739 create_terrain EDGE_TERRAIN
>   740 create_terrain EDGE_TERRAIN
>   741 create_terrain EDGE_TERRAIN
>   742 create_terrain EDGE_TERRAIN
>   743 create_terrain EDGE_TERRAIN
>   744 create_terrain EDGE_TERRAIN
>   745 create_terrain EDGE_TERRAIN
>   746 create_terrain EDGE_TERRAIN
>   747 create_terrain EDGE_TERRAIN
>   748 create_terrain EDGE_TERRAIN
>   749 create_terrain EDGE_TERRAIN
>   751-758 create_terrain PLACEHOLDER_TERRAIN_A
>   760-767 create_terrain SPAWN_TERRAIN
>   769-775 create_terrain SPAWN_TERRAIN
>   777-784 create_terrain PLACEHOLDER_TERRAIN_A
>   786-794 create_terrain EDGE_TERRAIN
>   796-802 create_terrain SPAWN_TERRAIN
>   804-811 create_terrain PLACEHOLDER_TERRAIN_A
>   813-821 create_terrain EDGE_TERRAIN
>   ... more ...
> 907-970 <CONNECTION_GENERATION>: 2 blocks, 1 `if`
> 971-1256 <OBJECTS_GENERATION>: 2 blocks, 7 `if`
>
> Names that exist: FOUR_GENERATION, THREE_GENERATION, TWO_GENERATION, ONE_GENERATION, AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_CAA_A = 2000, RELIC_EDGE_DISTANCE = 2, RELIC_SPACING = 24, RELIC_DISTANCE = 24, RELIC_TYPE_PLAYER, PREDATOR_SPACING = 22, PREDATOR_DISTANCE = 40, LUREABLE_ADDITIONAL_FOREST_DISTANCE = 1, LUREABLE_ADDITIONAL_ZONE_AVOIDANCE = 0.
>
> Actor areas that are taken: 1010 (GOLD), 1020 (STONE), 1200 (NERITIC_A), 1300 (FALLEN_TREE), 8000 (FOREST_DECORATION).
>
> Lines 337 to 340:
> ```rms
> #define ONE_GENERATION
>       #define TWO_GENERATION
>       #define THREE_GENERATION
>       #define FOUR_GENERATION
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the numbers of players in order and takes the first that is true. For four players nothing changes.

Instead of lines 337 to 340:
```rms
    if 1_PLAYER_GAME
      #define ONE_GENERATION
    elseif 2_PLAYER_GAME
      #define ONE_GENERATION
      #define TWO_GENERATION
    elseif 3_PLAYER_GAME
      #define ONE_GENERATION
      #define TWO_GENERATION
      #define THREE_GENERATION
    elseif 4_PLAYER_GAME
      #define ONE_GENERATION
      #define TWO_GENERATION
      #define THREE_GENERATION
      #define FOUR_GENERATION
    elseif 5_PLAYER_GAME
      #define ONE_GENERATION
      #define TWO_GENERATION
      #define THREE_GENERATION
      #define FOUR_GENERATION
      #define FIVE_GENERATION
    elseif 6_PLAYER_GAME
      #define ONE_GENERATION
      #define TWO_GENERATION
      #define THREE_GENERATION
      #define FOUR_GENERATION
      #define FIVE_GENERATION
      #define SIX_GENERATION
    elseif 7_PLAYER_GAME
      #define ONE_GENERATION
      #define TWO_GENERATION
      #define THREE_GENERATION
      #define FOUR_GENERATION
      #define FIVE_GENERATION
      #define SIX_GENERATION
      #define SEVEN_GENERATION
    elseif 8_PLAYER_GAME
      #define ONE_GENERATION
      #define TWO_GENERATION
      #define THREE_GENERATION
      #define FOUR_GENERATION
      #define FIVE_GENERATION
      #define SIX_GENERATION
      #define SEVEN_GENERATION
      #define EIGHT_GENERATION
    endif
```

---

### 518

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: In infinite resources, leave out the part with gold, shrub.
>
> The script has 228,770 characters in 8,364 lines. What stands where:
> 1-1922 before the first section: 0 blocks, 75 `if`
> 1923-2235 <PLAYER_SETUP>: 0 blocks, 7 `if`
> 2236-2338 <LAND_GENERATION>: 4 blocks, 0 `if`
> 2339-2369 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 2370-2404 <CLIFF_GENERATION>: 0 blocks, 1 `if`
> 2405-4637 <TERRAIN_GENERATION>: 194 blocks, 20 `if`
> 4638-8364 <OBJECTS_GENERATION>: 121 blocks, 63 `if`
>   ... more ...
>           6535-6551 create_object PH_GENERIC_OFF for every player
>         6552 endif of TOWN_HERDABLE
>         6554-6573 if TOWN_HERDABLE: PH_GENERIC_ON, PH_GENERIC_OFF
>         6575-6600 create_object HERDABLE_A for every player
>         6602-6629 create_object HERDABLE_A for every player
>         6631-6655 if FAT_HERDABLE / else: HERDABLE_A
>         6657 if EMPIRE_WARS_MODE
>         6658 else
>           6659-6693 create_object HERDABLE_A for every player
>           6695-6703 create_object HERDABLE_A for every player
>           6705-6709 if ESCALATION_MODE
>           6711-6764 if LIMIT_GENERATION / else: HERDABLE_A
>         6765 endif of EMPIRE_WARS_MODE
>         6767-6807 create_object LUREABLE_A for every player
>       6808 endif of DEATH_MATCH
>     6809 endif of NOMAD_START
>     6811 if DEATH_MATCH
>     6812 else
>       6813-6849 create_object PREDATOR_A
>       6851-6877 create_object O_STRAGGLER
>     6878 endif of DEATH_MATCH
>     6880-6924 if LEGACY_RELICS: RELIC
>     6926-6959 create_object GOLD
>     6961-6981 create_object SHRUB
>     6983-6992 create_object PH_GENERIC_ON
>     6994-7005 create_object PH_GENERIC_ON
>     7007-7021 create_object PH_WATER_ON
>     7023-7039 create_object PH_WATER_ON
>     7041-7055 create_object TREE_REEDS
>     7057-7073 create_object TREE_REEDS
>     7075 #define EXTRA_STUFF
>     7076 if EXTRA_STUFF
>       7077 if EMPIRE_WARS_MODE
>         7079-7082 dice: LM_A, LF_A
>         7084-7092 if CENTRALISE_OBJECT / else: LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF
>         7093 {
>         7094 set_place_for_every_player
>         7095 min_distance_to_players 1
>         7096 actor_area_to_place_in 2000
>         7098 actor_area 1000
>         7099 actor_area_radius 0
>         7101 avoid_actor_area 1000
>         7102 avoid_actor_area 5102
>         7103 avoid_actor_area 5103
>         7105-7112 if CENTRALISE_OBJECT / else
>   ... more ...
>
> Names that exist: SHRUB = 59, TRANSITION_TERRAIN = 0, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF.
>
> Actor areas that are taken: 1010 (PH_GENERIC_OFF), 1011 (MINING_CAMP), 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1300 (HOUSE), 1310 (BARRACKS), 1320 (BLACKSMITH), 101 (RELIC).
>
> Lines 6926 to 6981:
> ```rms
> create_object GOLD
>       {
>         place_on_specific_land_id 420
>         number_of_objects 5
>         number_of_groups 1024
>         set_tight_grouping
>         group_placement_radius 1
>         temp_min_distance_group_placement 3
>
>         min_distance_group_placement 2
>         max_distance_to_other_zones 4
>         avoid_forest_zone 2
>         avoid_cliff_zone 2
>         min_distance_to_map_edge 4
>
>         actor_area 110
>         actor_area_radius 12
>
>         avoid_actor_area 70 /* Primary Shrubbery */
>         avoid_actor_area 80 /* Primary Gold */
>         avoid_actor_area 81 /* Secondary Gold */
>         avoid_actor_area 82 /* Tertiary Gold */
>         avoid_actor_area 90 /* Primary Stone */
>         avoid_actor_area 91 /* Secondary Stone */
>         avoid_actor_area 100 /* Relic */
>         avoid_actor_area 110 /* Neutral Gold */
>         avoid_actor_area 120 /* Neutral Stone */
>         avoid_actor_area 700 /* Default Shrub Spacer */
>         avoid_actor_area 800 /* Default Primary Gold Divider */
>         avoid_actor_area 810 /* Default Secondary Gold Divider */
>         avoid_actor_area 830 /* Default Tertiary Gold Divider */
>         avoid_actor_area 900 /* Default Primary Stone Divider */
>         avoid_actor_area 910 /* Default Secondary Stone Divider */
>       }
>
>       create_object SHRUB
>       {
>         number_of_objects 2
>         number_of_groups 1024
>         set_loose_grouping
>         group_placement_radius 3
>         temp_min_distance_group_placement 8
>         terrain_to_place_on TRANSITION_TERRAIN
>
>         min_distance_group_placement 2
>         max_distance_to_other_zones 2
>         avoid_forest_zone 2
>         avoid_cliff_zone 2
>         min_distance_to_map_edge 4
>
>         actor_area 130
>         actor_area_radius 4
>
>         avoid_actor_area 100 /* Relic */
>         avoid_actor_area 110 /* Neutral Gold */
>       }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** There is no word for "not", so the first half after `if INFINITE_RESOURCES` stays empty, and `else` serves every other game. They stay as they were. `temp_min_distance_group_placement` keeps the groups of one block apart.

Instead of lines 6926 to 6981:
```rms
    if INFINITE_RESOURCES
    else
      create_object GOLD
      {
        place_on_specific_land_id 420
        number_of_objects 5
        number_of_groups 1024
        set_tight_grouping
        group_placement_radius 1
        temp_min_distance_group_placement 3

        min_distance_group_placement 2
        max_distance_to_other_zones 4
        avoid_forest_zone 2
        avoid_cliff_zone 2
        min_distance_to_map_edge 4

        actor_area 110
        actor_area_radius 12

        avoid_actor_area 70 /* Primary Shrubbery */
        avoid_actor_area 80 /* Primary Gold */
        avoid_actor_area 81 /* Secondary Gold */
        avoid_actor_area 82 /* Tertiary Gold */
        avoid_actor_area 90 /* Primary Stone */
        avoid_actor_area 91 /* Secondary Stone */
        avoid_actor_area 100 /* Relic */
        avoid_actor_area 110 /* Neutral Gold */
        avoid_actor_area 120 /* Neutral Stone */
        avoid_actor_area 700 /* Default Shrub Spacer */
        avoid_actor_area 800 /* Default Primary Gold Divider */
        avoid_actor_area 810 /* Default Secondary Gold Divider */
        avoid_actor_area 830 /* Default Tertiary Gold Divider */
        avoid_actor_area 900 /* Default Primary Stone Divider */
        avoid_actor_area 910 /* Default Secondary Stone Divider */
      }

      create_object SHRUB
      {
        number_of_objects 2
        number_of_groups 1024
        set_loose_grouping
        group_placement_radius 3
        temp_min_distance_group_placement 8
        terrain_to_place_on TRANSITION_TERRAIN

        min_distance_group_placement 2
        max_distance_to_other_zones 2
        avoid_forest_zone 2
        avoid_cliff_zone 2
        min_distance_to_map_edge 4

        actor_area 130
        actor_area_radius 4

        avoid_actor_area 100 /* Relic */
        avoid_actor_area 110 /* Neutral Gold */
      }
    endif
```

---

### 519

> **They ask:** There is too little forest. Add more.
>
> > *[Map of 14,292 characters, whole in the lesson itself.]*

**Vitruvius:** After the block `create_terrain ICE`, put this in:

```rms
  create_terrain SNOW_FOREST
  {
    base_terrain              SNOW
    land_percent              18
    number_of_clumps            21
    set_scale_by_groups
    set_avoid_player_start_areas
    spacing_to_other_terrain_types      6
  }
```

Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`. `set_avoid_player_start_areas` keeps it away from the towns. I have read it, not played it.

---

### 520

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make sure that the players can reach each other.
>
> The script has 40,107 characters in 1,379 lines. What stands where:
> 1-344 before the first section: 0 blocks, 3 `if`
> 345-365 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 366-416 <LAND_GENERATION>: 2 blocks, 0 `if`
> 417-426 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 427-432 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 433-838 <TERRAIN_GENERATION>: 45 blocks, 2 `if`
> 839-1379 <OBJECTS_GENERATION>: 8 blocks, 5 `if`
>
> Names that exist: COASTAL_TERRAIN = 102, BASE_TERRAIN = 12, SPAWN_TERRAIN = 0, BEACH_TERRAIN = 108, AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_TYPE_BALANCED, LUREABLE_DISTANCE = 12, HUNTABLE_SMALL_DISTANCE = 12, HUNTABLE_SMALL_GROUPS = 1, HUNTABLE_SMALL_COUNT = 6, HERDABLE_DISTANCE = 14, HERDABLE_STARTING_COUNT_FOUR, STONE_PRIMARY, STONE_PRIMARY_DISTANCE = 10.
>
> Actor areas that are taken: 7000 (PLACEHOLDER_GENERIC), 7001 (PLACEHOLDER_GENERIC), 1000 (FORAGE_BUSH), 11000 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1040 (HUNTABLE_SMALL_B), 1045 (HUNTABLE_B).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 837:
```rms
<CONNECTION_GENERATION>
  accumulate_connections

  create_connect_to_nonplayer_land
  {
    replace_terrain WATER_SHALLOW COASTAL_TERRAIN
    replace_terrain BEACH_TERRAIN COASTAL_TERRAIN
    replace_terrain BEACH COASTAL_TERRAIN

    terrain_cost SPAWN_TERRAIN 1
    terrain_cost BASE_TERRAIN 1
    terrain_cost WATER_SHALLOW 2
    terrain_cost WATER_SHALLOW 3
    terrain_cost WATER_DEEP 4

    terrain_size BEACH_TERRAIN 5 0
    terrain_size WATER_SHALLOW 5 0
    terrain_size WATER_SHALLOW 5 0
    terrain_size WATER_DEEP 5 0
  }
```

---

### 521

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: In Death Match, leave out the part with m straggler.
>
> The script has 116,909 characters in 3,130 lines. What stands where:
> 1-266 before the first section: 0 blocks, 3 `if`
> 267-289 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 290-548 <LAND_GENERATION>: 135 blocks, 1 `if`
> 549-558 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 559-562 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 563-1951 <TERRAIN_GENERATION>: 154 blocks, 1 `if`
> 1952-3130 <OBJECTS_GENERATION>: 42 blocks, 2 `if`
>   ... more ...
>       2074-2144 create_object FORAGE_BUSH
>       2146-2154 create_object PLACEHOLDER_GENERIC
>       2156-2225 create_object GOLD
>       2227-2235 create_object PLACEHOLDER_GENERIC
>       2237-2306 create_object STONE
>       2308-2316 create_object PLACEHOLDER_GENERIC
>       2318-2386 create_object HERDABLE_B
>       2388-2456 create_object HERDABLE_A
>       2458-2530 create_object HUNTABLE_SMALL_B
>       2532-2604 create_object HUNTABLE_B
>       2606-2619 create_object HUNTABLE_B
>       2621-2634 create_object HUNTABLE_B
>       2636-2649 create_object HUNTABLE_B
>       2651-2719 create_object LUREABLE_B
>       2721-2789 create_object FURBEARER_B
>     2790 endif of INFINITE_RESOURCES
>     2792-2798 if DEATH_MATCH / else
>     2800 #include_drs includes/neritic.inc
>     2801 #include_drs includes/oysters.inc
>     2803 #include_drs includes/aquatic_freshwater.inc
>     2805 #const SALTWATER_COUNT 0
>     2807 #include_drs includes/aquatic_saltwater.inc
>     2809 #const STRAGGLER_CAA_A 2502
>     2811 #include_drs includes/stragglers_neutral.inc
>     2813-2832 create_object M_STRAGGLER
>     2834 #include_drs includes/stragglers_coastal.inc
>     2835 #include_drs includes/reeds.inc
>     2837 #define RELIC_TYPE_UNRESTRICTED
>     2838 #const RELIC_ZONE_DISTANCE 8
>     2839 #const RELIC_EDGE_DISTANCE 6
>     2840 #const RELIC_CAA_A 2010
>     2841 #const RELIC_CAA_B 2500
>     2843 #include_drs includes/relics.inc
>     2844 #include_drs includes/remote_resources.inc
>     2846 #define EXTRA_STUFF
>     2847 if EXTRA_STUFF
>       2848-2856 if EMPIRE_WARS_MODE / ESCALATION_MODE
>       2858 #define AESTHETICS
>       2859 if AESTHETICS
>         2860 #include_drs includes/birds.inc
>         2862-2872 create_object PLACEHOLDER_GENERIC_TILE for every player
>         2874-2883 create_object SHIPWRECK_TRANSPORT for every player
>         2885-2899 create_object PLACEHOLDER_HYBRID_TILE for every player
>         2901-2917 create_object BARRELS for every player
>         2919 #const BLOOD_POOL 1611
>   ... more ...
>
> Names that exist: STRAGGLER_CAA_A = 2502, MIDDLE_TERRAIN = 76, M_STRAGGLER = 1053, BLOOD_POOL = 1611, AESTHETICS, EXTRA_STUFF, RELIC_CAA_B = 2500, RELIC_CAA_A = 2010, RELIC_EDGE_DISTANCE = 6, RELIC_ZONE_DISTANCE = 8, RELIC_TYPE_UNRESTRICTED, SALTWATER_COUNT = 0, PREDATOR_GROUPS = 0, GOLD_PRIMARY, GOLD_PRIMARY_DISTANCE = 8, GOLD_PRIMARY_SIZE = 3.
>
> Actor areas that are taken: 1035 (HERDABLE_B), 1036 (HERDABLE_A), 1040 (HUNTABLE_SMALL_B), 1045 (HUNTABLE_B), 1046 (HUNTABLE_B), 1050 (LUREABLE_B), 1060 (FURBEARER_B), 1300 (M_STRAGGLER), 8000 (PLACEHOLDER_GENERIC_TILE), 8001 (SHIPWRECK_TRANSPORT), 8002 (PLACEHOLDER_HYBRID_TILE), 8003 (BARRELS), 8004 (TARGET_A), 8005 (CENTRE_AESTHETIC_A), 8006 (COASTAL_AESTHETIC), 8007 (STRAGGLER_COASTAL).
>
> Lines 2809 to 2835:
> ```rms
> #const STRAGGLER_CAA_A 2502 /* Central Island */
>
>       #include_drs includes/stragglers_neutral.inc
>
>       create_object M_STRAGGLER
>       {
>         number_of_objects 6
>         min_distance_to_players 10
>         set_scaling_to_map_size
>         temp_min_distance_group_placement 4
>         terrain_to_place_on MIDDLE_TERRAIN
>
>         max_distance_to_other_zones 4
>         avoid_forest_zone 2
>         avoid_cliff_zone 2
>         min_distance_to_map_edge 2
>
>         actor_area 1300
>         actor_area_radius 1
>
>         avoid_actor_area 10102 /* Minimum Primary Forage Bush Distance */
>         avoid_actor_area 10202 /* Minimum Primary Gold Distance */
>         avoid_actor_area 10302 /* Minimum Primary Stone Distance */
>       }
>
>       #include_drs includes/stragglers_coastal.inc
>       #include_drs includes/reeds.inc
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** There is no word for "not", so the first half after `if DEATH_MATCH` stays empty, and `else` serves every other game. They stay as they were. `temp_min_distance_group_placement` keeps the groups of one block apart.

Instead of lines 2809 to 2835:
```rms
    if DEATH_MATCH
    else
      #const STRAGGLER_CAA_A 2502 /* Central Island */

      #include_drs includes/stragglers_neutral.inc

      create_object M_STRAGGLER
      {
        number_of_objects 6
        min_distance_to_players 10
        set_scaling_to_map_size
        temp_min_distance_group_placement 4
        terrain_to_place_on MIDDLE_TERRAIN

        max_distance_to_other_zones 4
        avoid_forest_zone 2
        avoid_cliff_zone 2
        min_distance_to_map_edge 2

        actor_area 1300
        actor_area_radius 1

        avoid_actor_area 10102 /* Minimum Primary Forage Bush Distance */
        avoid_actor_area 10202 /* Minimum Primary Gold Distance */
        avoid_actor_area 10302 /* Minimum Primary Stone Distance */
      }

      #include_drs includes/stragglers_coastal.inc
      #include_drs includes/reeds.inc
    endif
```

---

### 522

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The ground looks painted with one brush. Mix it. I think of this: med water, 35 percent in 10 clumps.
>
> The script has 17,037 characters in 840 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-64 <LAND_GENERATION>: 1 blocks, 1 `if`
> 65-99 <TERRAIN_GENERATION>: 2 blocks, 1 `if`
>   66-72 create_terrain SNOW
>   73-82 create_terrain PINE_FOREST
>   83-98 if BIG_BLUE_SNOW: SNOW_FOREST
> 100-103 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 104-840 <OBJECTS_GENERATION>: 20 blocks, 29 `if`
>
> Names that exist: PINE__, SNOWPINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

After line 82:
```rms
create_terrain MED_WATER
{
base_terrain WATER
number_of_clumps 10
spacing_to_other_terrain_types 4
land_percent 35
}
```

---

### 523

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Every builder needs a little wood at hand. Add single trees.
>
> The script has 30,538 characters in 1,534 lines. What stands where:
> 1-17 before the first section: 0 blocks, 2 `if`
> 18-79 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 80-1058 <LAND_GENERATION>: 38 blocks, 2 `if`
> 1059-1080 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 1081-1155 <TERRAIN_GENERATION>: 9 blocks, 0 `if`
> 1156-1198 <CONNECTION_GENERATION>: 0 blocks, 2 `if`
> 1199-1534 <OBJECTS_GENERATION>: 24 blocks, 4 `if`
>     1201 #const SEA_TOWER 785
>     1202 #const JUNK_SHIP 15
>     1203 #const PERCH_FISH 53
>     1204 #const OUTLAW 158
>     1205 #const ICE_PATCH 728
>     1206 #const FLAT_BOAT 438
>     1209 #const REED_TREE 1350
>     1211-1224 if DE_AVAILABLE / else: DLC_COW, TOWN_CENTER
>     1226-1234 create_object SEA_TOWER for every player
>     1236-1242 create_object VILLAGER for every player
>     1245-1250 create_object ABGAL for every player
>     1253-1259 create_object RELIC for every player
>     1262-1270 if REGICIDE: KING
>     1273 if DE_AVAILABLE
>       1274-1283 create_object FORAGE for every player
>       1284-1293 create_object GOLD for every player
>       1294-1303 create_object STONE for every player
>       1304-1314 create_object OAKTREE for every player
>     1315 elseif UP_EXTENSION
>       1316-1324 create_object FORAGE for every player
>       1325-1333 create_object GOLD for every player
>       1334-1342 create_object STONE for every player
>     1343 else
>       1344-1354 create_object FORAGE for every player
>       1355-1368 create_object GOLD for every player
>       1369-1380 create_object STONE for every player
>     1381 endif of DE_AVAILABLE
>     1384-1393 create_object SHEEP for every player
>     1396-1404 create_object BOAR for every player
>     1408-1414 create_object DORADO
>     1415-1421 create_object MARLIN1
>     1424-1429 create_object MAP_REVEALER for every player
>     1430 #const ROCK_KOTH 40
>     1431-1436 create_object MAP_REVEALER for every player
>     1437-1448 create_object GOLD
>     1449-1459 if NO_CENTER / else: OUTLAW
>     1462-1466 create_object MACAW
>     1470-1482 create_object SEA_ROCKS_1
>     1484-1496 create_object SEA_ROCKS_2
>     1498-1534 if DE_AVAILABLE / else: SEA_ROCKS_2, SEA_ROCKS_1, SHIPWRECK, SHIPWRECK2
>   1534 endif of DE_AVAILABLE
>
> Names that exist: REED_TREE = 1350, DLC_WETBEACH = 107, ROCK_KOTH = 40, FLAT_BOAT = 438, ICE_PATCH = 728, OUTLAW = 158, PERCH_FISH = 53, JUNK_SHIP = 15, SEA_TOWER = 785, NO_CENTER, 2v2v2v2, 4v4, 2v2v2, 3v3, 12%_H, 12%_G.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_scaling_to_map_size` makes the number grow with the map.

After line 1209:
```rms
if DE_AVAILABLE
  create_object REED_TREE
  {
    number_of_objects 9999
    set_scaling_to_map_size
    terrain_to_place_on DLC_WETBEACH
    place_on_forest_zone
    set_gaia_object_only
  }
endif
```

---

### 524

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: We also want to play this on Tiny and on the largest maps. Let the numbers follow the size.
>
> The script has 209,414 characters in 7,344 lines. What stands where:
> 1-1919 before the first section: 0 blocks, 75 `if`
> 1920-2232 <PLAYER_SETUP>: 0 blocks, 7 `if`
> 2233-2659 <LAND_GENERATION>: 39 blocks, 3 `if`
>   2234 base_terrain BASE_TERRAIN
>   2235 enable_waves 0
>   2237-2245 create_land
>   2247-2256 create_player_lands
>   2258-2264 if 2_PLAYER_GAME / 3_PLAYER_GAME / 4_PLAYER_GAME / 5_PLAYER_GAME / else
>   2266-2271 if 6_PLAYER_GAME / 7_PLAYER_GAME / 8_PLAYER_GAME / else
>   2273-2282 if PLAYER_HILLS
>   2284 if MIDDLE_HILLS
>     2285 if 6_PLAYER_GAME
>       2286-2294 create_land
>       2296-2304 create_land
>       2306-2314 create_land
>       2316-2324 create_land
>       2326-2334 create_land
>       2336-2344 create_land
>     2345 elseif 7_PLAYER_GAME
>       2346-2354 create_land
>       2356-2364 create_land
>       2366-2374 create_land
>       2376-2384 create_land
>       2386-2394 create_land
>       2396-2404 create_land
>       2406-2414 create_land
>     2415 elseif 8_PLAYER_GAME
>       2416 if LUDIKRIS_MAP
>         2417-2425 create_land
>         2427-2435 create_land
>         2437-2445 create_land
>         2447-2455 create_land
>         2457-2465 create_land
>         2467-2475 create_land
>         2477-2485 create_land
>         2487-2495 create_land
>         2497-2505 create_land
>         2507-2515 create_land
>         2517-2525 create_land
>         2527-2535 create_land
>         2537-2545 create_land
>         2547-2555 create_land
>         2557-2565 create_land
>         2567-2575 create_land
>       2576 else
>         2577-2585 create_land
>         2587-2595 create_land
>         2597-2605 create_land
>   ... more ...
> 2660-2710 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 2711-2745 <CLIFF_GENERATION>: 0 blocks, 1 `if`
> 2746-3286 <TERRAIN_GENERATION>: 56 blocks, 1 `if`
> 3287-7344 <OBJECTS_GENERATION>: 126 blocks, 71 `if`
>
> Names that exist: SPAWN_TERRAIN = 3, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF, MAJOR_UNGULATE.
>
> Actor areas that are taken: 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1300 (HOUSE), 1310 (BARRACKS), 1320 (BLACKSMITH), 500 (PH_GENERIC_ON), 501 (BOULDER_A), 502 (WILDLIFE), 101 (RELIC).
>
> Lines 2247 to 2256:
> ```rms
> create_player_lands
>   {
>     terrain_type SPAWN_TERRAIN
>     number_of_tiles 1024
>     base_size 12
>     clumping_factor 15
>     other_zone_avoidance_distance 8
>     base_elevation 14
>       circle_radius 35 2
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 2247 to 2256:
```rms
  create_player_lands
  {
    terrain_type SPAWN_TERRAIN
    number_of_tiles 1024
    base_size 12
    clumping_factor 15
    other_zone_avoidance_distance 8
    base_elevation 14

    if TINY_MAP
      circle_radius 34 1
    elseif SMALL_MAP
      circle_radius 34 1
    elseif MEDIUM_MAP
      circle_radius 35 2
    elseif LARGE_MAP
      circle_radius 37 3
    elseif HUGE_MAP
      circle_radius 38 4
    elseif GIGANTIC_MAP
      circle_radius 39 5
    elseif LUDIKRIS_MAP
      circle_radius 40 6
    endif
  }
```

---

### 525

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: In Empire Wars, the part with gold should be different from the other games.
>
> The script has 55,759 characters in 2,693 lines. What stands where:
> 1-34 before the first section: 0 blocks, 1 `if`
> 35-39 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 40-305 <LAND_GENERATION>: 3 blocks, 5 `if`
> 306-2066 <TERRAIN_GENERATION>: 221 blocks, 2 `if`
> 2067-2693 <OBJECTS_GENERATION>: 2 blocks, 12 `if`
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
>   2180-2208 if INFINITE_RESOURCES / else: GOLD
>   2212-2258 if INFINITE_RESOURCES / else: GOLD
>   2262 if INFINITE_RESOURCES
>   2263 else
>     2265-2308 create_object STONE for every player
>     2310-2353 create_object STONE for every player
>   2355 endif of INFINITE_RESOURCES
>   2360-2369 if TINY_MAP: RELIC
>   2371-2422 if INFINITE_RESOURCES / else: STONE, OYSTERS, GOLD
>   2425-2461 if MEDIUM_MAP: GOLD, STONE
>   2464-2510 if LARGE_MAP: GOLD, STONE
>   2513-2569 if HUGE_MAP: GOLD, STONE
>   2572-2628 if GIGANTIC_MAP: GOLD, STONE
>   2631-2691 if LUDIKRIS_MAP: GOLD, STONE
>
> Names that exist: GNR_SPLITSTARTGOLDS, GNR_FARS_CLASSIC, GNR_FARG_CLASSIC, GNR_FARSMODERN_GIVE, GNR_FARGMODERN_GIVE, GNR_MAP15STRAGGLE, GNR_MAPSTRAGGLE, GNR_STANDARDFISH, GNR_NORMALBIRDS, GNR_HOMESTRAGGLE, GNR_CLASSICLURES, GNR_GIVELURES, GNR_HUNTABLE_AVOID_BERRIES, GNR_HUNT3OR4CLASSIC, GNR_GIVEHUNT, GNR_HERDBDIST_CL.
>
> Actor areas that are taken: 63 (STONE), 61 (GOLD), 62 (GOLD), 64 (STONE).
>
> Lines 2180 to 2208:
> ```rms
> if INFINITE_RESOURCES
> else
>
> create_object GOLD
> {
>   number_of_objects          4
>   group_placement_radius     3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    13
>   max_distance_to_players    60
>   find_closest
>   avoid_actor_area 6159
>   max_distance_to_other_zones  5
>   avoid_forest_zone 2
>
>   actor_area 61
>   actor_area_radius 10
>
>   avoid_actor_area 14 /* kericek */
>   avoid_actor_area 12
> if GNR_SPLITSTARTGOLDS
>   avoid_actor_area 2670
> endif
>
>   min_distance_group_placement 3
> }
> endif
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** What stands after `if EMPIRE_WARS` counts in that mode, and what stands after `else` in all other games. They stay as they were. `set_place_for_every_player` gives the same to each player.

Instead of lines 2180 to 2208:
```rms
if INFINITE_RESOURCES
else

create_object GOLD
{
  number_of_objects          4
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    13
  max_distance_to_players    60
  find_closest
  avoid_actor_area 6159
  max_distance_to_other_zones  5
  avoid_forest_zone 2

  actor_area 61
  actor_area_radius 10

    if EMPIRE_WARS

  avoid_actor_area 171
  avoid_actor_area 40
  avoid_actor_area 94
  avoid_actor_area 8
  avoid_actor_area 9
  avoid_actor_area 99
  avoid_actor_area 80 /* blacksmith */
  avoid_actor_area 51 /* barracks */

    else

  avoid_actor_area 14 /* kericek */
  avoid_actor_area 12 /* Primary gold, only use if no ew */

    endif

    if GNR_SPLITSTARTGOLDS
  avoid_actor_area 2670
    endif

  min_distance_group_placement 3
}

endif
```

---

### 526

> **They ask:** The water is empty. Put fish into it. I think of this: dorado: 190; shore fish: 25.
>
> > *[Map of 12,360 characters, whole in the lesson itself.]*

**Vitruvius:** After the block `create_object SCOUT`, put this in:

```rms
create_object DORADO
{
  number_of_objects 190
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 5
     temp_min_distance_group_placement 10
}

create_object SHORE_FISH
{
  number_of_objects 25
     set_scaling_to_map_size
     min_distance_group_placement 5
     set_gaia_object_only
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart. I have read it, not played it.

---

### 527

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: I want steep rock that armies must walk around.
>
> The script has 258,568 characters in 9,531 lines. What stands where:
> 1-1924 before the first section: 0 blocks, 75 `if`
> 1925-2237 <PLAYER_SETUP>: 0 blocks, 7 `if`
> 2238-2311 <LAND_GENERATION>: 3 blocks, 1 `if`
> 2312-2343 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 2344-5286 <TERRAIN_GENERATION>: 276 blocks, 21 `if`
> 5287-9531 <OBJECTS_GENERATION>: 135 blocks, 72 `if`
>
> Names that exist: AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF, MAJOR_UNGULATE, SYMBIOSIS_D.
>
> Actor areas that are taken: 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1300 (HOUSE), 1310 (BARRACKS), 1320 (BLACKSMITH), 500 (PH_GENERIC_ON), 501 (PH_GENERIC_ON), 502 (PH_LAND_ON), 503 (PH_LAND_ON), 504 (TREE_DEAD), 505 (PH_LAND_ON), 506 (PH_HYBRID_ON), 101 (RELIC).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 2342:
```rms
<CLIFF_GENERATION>
  if ENABLE_CLIFFS

    if TINY_MAP
      min_number_of_cliffs 4
      max_number_of_cliffs 7
    elseif SMALL_MAP
      min_number_of_cliffs 6
      max_number_of_cliffs 11
    elseif MEDIUM_MAP
      min_number_of_cliffs 8
      max_number_of_cliffs 14
    elseif LARGE_MAP
      min_number_of_cliffs 12
      max_number_of_cliffs 20
    elseif HUGE_MAP
      min_number_of_cliffs 14
      max_number_of_cliffs 24
    elseif GIGANTIC_MAP
      min_number_of_cliffs 17
      max_number_of_cliffs 29
    elseif LUDIKRIS_MAP
      min_number_of_cliffs 69
      max_number_of_cliffs 115
    endif

    min_length_of_cliff 4
    max_length_of_cliff 6
    cliff_curliness 10
    min_distance_cliffs 2
  else
    min_number_of_cliffs 0
    max_number_of_cliffs 0
  endif
```

---

### 528

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make the ground prettier with small things. I think of this: ruins: 3; roman ruins: 8; rock: 20, at least 15 tiles from the players.
>
> The script has 15,934 characters in 795 lines. What stands where:
> 2-8 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 9-27 <LAND_GENERATION>: 2 blocks, 0 `if`
> 28-50 <ELEVATION_GENERATION>: 3 blocks, 0 `if`
> 51-110 <TERRAIN_GENERATION>: 7 blocks, 1 `if`
> 111-795 <OBJECTS_GENERATION>: 26 blocks, 28 `if`
>   111 #define TCMODE
>   112-118 create_object TOWN_CENTER for every player
>   118 #define INGENTING #define NORMALVILLS
>   119-124 create_object VILLAGER for every player
>   125-144 if MEMORIES / CAMEL_ANIMAL: LEGIONARY, CAMEL_
>   145 #define NIC
>   146-150 dice: JUSTONE, JUSTTWO, JUSTTHREE
>   151 #define HOVINKO
>   156 #const ROR_RUBBLE 147
>   157-164 create_object ROR_RUBBLE
>   166 #const ROR_RUBBLE2 144
>   167-174 create_object ROR_RUBBLE2
>   176 #const ROR_RUBBLE3 143
>   177-184 create_object ROR_RUBBLE3
>   185-190 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE, AVIAN_SQUAD_FOUR
>   192 #const STORMY_DOG 862
>   193-217 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / AVIAN_SQUAD_FOUR: HAWK, MACAW, STORMY_DOG
>   219-225 create_object DORADO
>   226-232 create_object TUNA
>   233-239 create_object SNAPPER
>   240-257 dice: 2 chances
>   259-265 create_object SHORE_FISH
>   266-271 create_object RELIC
>   272-275 dice: AMERICANSTYLE, EUROPEANSTYLE
>   277-285 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE and 1 more
>   287-289 if SPLITNOMAD / STANDARD_RESOURCES
>   291-306 if DEATH_MATCH / else
>   308-310 if SPLITNOMAD / STANDARD_RESOURCES
>   312-335 if DEATH_MATCH / else
>   337-339 if SPLITNOMAD / STANDARD_RESOURCES
>   341-355 if DEATH_MATCH / else
>   357-359 if SPLITNOMAD / STANDARD_RESOURCES
>   361-375 if DEATH_MATCH / else
>   377-379 if SPLITNOMAD / STANDARD_RESOURCES
>   381-393 if DEATH_MATCH / else
>   395-397 if SPLITNOMAD / STANDARD_RESOURCES
>   399-404 create_object SCOUT for every player
>   406-415 create_object SHEEP for every player
>   417-426 create_object SHEEP for every player
>   428-437 create_object SHEEP for every player
>   439-448 create_object DEER for every player
>   450-459 create_object BOAR for every player
>   461-470 create_object BOAR for every player
>   473-484 create_object GOLD for every player
>   487-498 create_object GOLD for every player
>   ... more ...
>
> Names that exist: FUNGUS = 39, PALM__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 154:
```rms
create_object RUINS
{
  number_of_objects 3
  set_gaia_object_only
  set_scaling_to_map_size
  terrain_to_place_on FUNGUS
  temp_min_distance_group_placement 10
}
create_object ROMAN_RUINS
{
  number_of_objects 8
  set_gaia_object_only
  set_scaling_to_map_size
  terrain_to_place_on FUNGUS
  temp_min_distance_group_placement 10
}
create_object ROCK
{
  number_of_objects 20
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 15
  temp_min_distance_group_placement 7
}
```

---

### 529

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Each player needs more to mine at home. I think of this: stone: 6 for every player, at least 8 tiles from the players; gold: 6 for every player, at least 8 tiles from the players.
>
> The script has 15,862 characters in 637 lines. What stands where:
> 1-12 before the first section: 0 blocks, 0 `if`
> 13-48 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 49-94 <LAND_GENERATION>: 4 blocks, 0 `if`
> 95-227 <TERRAIN_GENERATION>: 32 blocks, 0 `if`
> 228-637 <OBJECTS_GENERATION>: 31 blocks, 2 `if`
>   231-239 create_object BLANKOBJECT for every player
>   240-249 create_object BIRCH_TREE for every player
>   251-259 create_object BLANKOBJECT for every player
>   260-269 create_object BIRCH_TREE for every player
>   271-279 create_object BLANKOBJECT
>   280-289 create_object BIRCH_TREE
>   291-299 create_object BLANKOBJECT
>   300-309 create_object BIRCH_TREE
>   311-316 create_object RELIC
>   318-325 create_object BIRCH_TREE
>   329-332 create_object PAGAN_SHRINE for every player
>   334-341 create_object TOWN_CENTER for every player
>   343-356 create_object DLC_ORANGEBUSH for every player
>   359-364 create_object VILLAGER for every player
>   365-367 if REGICIDE / else: KING, DLC_AOE1PRIEST
>   368 {
>   369 set_place_for_every_player
>   370 min_distance_to_players 3
>   371 find_closest
>   372 avoid_actor_area 777
>   373 actor_area 778
>   374 }
>   376-383 create_object SHEEP for every player
>   385-393 create_object BLANKOBJECT for every player
>   395-406 create_object BOAR for every player
>   408-421 create_object SHEEP for every player
>   423-436 create_object DEER for every player
>   438-448 create_object RELIC for every player
>   451-463 create_object DLC_ORANGEBUSH
>   465-478 create_object STONE
>   480-494 create_object GOLD
>   496-511 create_object FORAGE
>   513-526 create_object DEER
>   528-537 create_object WOLF for every player
>   543-556 create_object FORAGE
>   558-571 create_object GOLD
>   573-586 create_object STONE
>   588-618 if TINY_MAP / else: SHEEP, DEER, BOAR
>   621-631 create_object DLC_BEAR
>   634-637 create_object FALCON
>
> Names that exist: PAGAN_SHRINE = 1712, PRIEST_WITH_RELIC = 1400, FALCON = 1056, BLANKOBJECT = 647, DIRT_MUD = 76, UNDERBRUSH = 71, OAK_BUSH_FOREST = 20.
>
> Actor areas that are taken: 6013 (BLANKOBJECT), 6003 (BLANKOBJECT), 6011 (BLANKOBJECT), 6002 (BLANKOBJECT), 901 (TOWN_CENTER), 902 (DLC_ORANGEBUSH), 777 (VILLAGER), 778 (DLC_AOE1PRIEST), 6010 (BLANKOBJECT), 801 (DLC_ORANGEBUSH), 802 (STONE), 803 (GOLD), 804 (FORAGE).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

After line 357:
```rms
create_object STONE {
  number_of_objects 6
  group_placement_radius 2
  set_tight_grouping
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 8
  find_closest
  min_distance_group_placement 2
  avoid_forest_zone 3
  actor_area 903
  actor_area_radius 7
  avoid_actor_area 901
  avoid_actor_area 902
}

create_object GOLD {
  number_of_objects 6
  group_placement_radius 2
  set_tight_grouping
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 8
  find_closest
  min_distance_group_placement 2
  avoid_forest_zone 3
  actor_area 904
  actor_area_radius 7
  avoid_actor_area 901
  avoid_actor_area 902
  avoid_actor_area 903
}
```

---

### 530

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add woods. I think of this: forest, 100 percent in 9320 clumps.
>
> The script has 35,401 characters in 716 lines. What stands where:
> 1-14 before the first section: 0 blocks, 1 `if`
> 15-21 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 22-46 <LAND_GENERATION>: 1 blocks, 2 `if`
> 47-370 <TERRAIN_GENERATION>: 216 blocks, 2 `if`
>   ... more ...
>   164 create_terrain FOREST
>   165 create_terrain UNDERBRUSH
>   166 create_terrain FOREST
>   167 create_terrain UNDERBRUSH
>   168 create_terrain FOREST
>   169 create_terrain UNDERBRUSH
>   170 create_terrain FOREST
>   171 create_terrain UNDERBRUSH
>   172 create_terrain FOREST
>   173 create_terrain UNDERBRUSH
>   174 create_terrain FOREST
>   175 create_terrain UNDERBRUSH
>   176 create_terrain FOREST
>   177 create_terrain UNDERBRUSH
>   178 create_terrain FOREST
>   179 create_terrain UNDERBRUSH
>   180 create_terrain FOREST
>   181 create_terrain UNDERBRUSH
>   182 create_terrain FOREST
>   183 create_terrain UNDERBRUSH
>   184 create_terrain FOREST
>   185 create_terrain UNDERBRUSH
>   186 create_terrain UNDERBRUSH
>   187 create_terrain FOREST
>   188 create_terrain UNDERBRUSH
>   189 create_terrain FOREST
>   190 create_terrain UNDERBRUSH
>   191 create_terrain FOREST
>   192 create_terrain UNDERBRUSH
>   193 create_terrain FOREST
>   194 create_terrain UNDERBRUSH
>   195 create_terrain FOREST
>   196 create_terrain UNDERBRUSH
>   197 create_terrain FOREST
>   198 create_terrain UNDERBRUSH
>   199 create_terrain FOREST
>   200 create_terrain UNDERBRUSH
>   201 create_terrain FOREST
>   202 create_terrain UNDERBRUSH
>   203 create_terrain FOREST
>   204 create_terrain UNDERBRUSH
>   205 create_terrain FOREST
>   206 create_terrain UNDERBRUSH
>   207 create_terrain FOREST
>   208 create_terrain UNDERBRUSH
>   ... more ...
> 371-716 <OBJECTS_GENERATION>: 24 blocks, 2 `if`
>
> Names that exist: UNDERBRUSH = 71, SPECIAL_CENTER, OAK_BUSH_FOREST = 20, CLEARINGS_AND_PONDS, YES_CLEARINGS, NO_CLEARINGS.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

After line 185:
```rms
create_terrain FOREST { base_terrain UNDERBRUSH land_percent 100 number_of_clumps 9320 spacing_to_other_terrain_types 0 }
```

---

[Next page](grow_v1_26.md)
