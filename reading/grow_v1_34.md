# For the next class: a finished map grows, piece by piece, page 34 of 34

### 691

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Look at `create_player_lands`. Make this fit for every map size.
>
> The script has 43,554 characters in 1,339 lines. What stands where:
> 1-81 before the first section: 0 blocks, 2 `if`
> 82-101 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 102-182 <LAND_GENERATION>: 4 blocks, 1 `if`
>   103 base_terrain ELEVATION_TERRAIN
>   105-114 create_land
>   116-123 create_land
>   125-153 if MAPSIZE_MINI / MAPSIZE_TINY / MAPSIZE_SMALL / MAPSIZE_MEDIUM / MAPSIZE_NORMAL / ...
>   155-167 create_player_lands
>   169-181 create_player_lands
> 183-220 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 221-224 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 225-478 <TERRAIN_GENERATION>: 29 blocks, 0 `if`
> 479-1339 <OBJECTS_GENERATION>: 18 blocks, 5 `if`
>
> Names that exist: BORDER_CONSTRAINT = 22, SPAWN_TERRAIN = 76, AESTHETICS, EMPIRE_WARS_STONE_MINERS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_EDGE_DISTANCE = 2, RELIC_TYPE_UNRESTRICTED, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 0, LUREABLE_DISTANCE = 10, LUREABLE_GROUPS = 1, HUNTABLE_DISTANCE = 10, HUNTABLE_GROUPS = 1, HUNTABLE_COUNT = 3, HERDABLE_GROUPS = 0.
>
> Actor areas that are taken: 8000 (PAGODA_A), 1000 (FORAGE_BUSH), 11000 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1040 (HUNTABLE_SMALL_B), 1045 (HUNTABLE_B), 1060 (FURBEARER_B), 1061 (FURBEARER_B), 8001 (SKELETON), 8002 (GRAVE), 8003 (RUGS), 8004 (PLANT_SHRUB).
>
> Lines 155 to 167:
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
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 155 to 167:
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

---

### 692

> **They ask:** Add cliffs.
>
> > *[Map of 12,571 characters, whole in the lesson itself.]*

**Vitruvius:** After the block `create_elevation 7`, put this in:

```rms
<CLIFF_GENERATION>
min_number_of_cliffs 30
max_number_of_cliffs 60
min_length_of_cliff  5
max_length_of_cliff  20
```

It is a section of its own, and it stands where the game expects it. I have read it, not played it.

---

### 693

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: We also want to play this on Tiny and on the largest maps. Let the numbers follow the size.
>
> The script has 18,422 characters in 1,030 lines. What stands where:
> 38-47 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 48-52 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 53-123 <LAND_GENERATION>: 3 blocks, 1 `if`
>   54-58 if WHOLEFTTHEFRIDGEOPEN / else
>   60-85 create_land
>   87-105 create_land
>   107-121 create_player_lands
> 124-380 <TERRAIN_GENERATION>: 2 blocks, 28 `if`
> 381-1029 <OBJECTS_GENERATION>: 34 blocks, 5 `if`
> 1030-1030 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
>
> Names that exist: RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONELIKESHIT, RANOUTOFGOLDDAMMIT, GOLDALMOSTGONE, GOLDTOOLITTLE, GOLDNOTSOGOOD, GOLDGOOD, GOLDENOUGH, GOLDLIKESHIT, APPLESTERRIBLE, APPLESBAD.
>
> Lines 107 to 121:
> ```rms
> create_player_lands
> {
> if WHOLEFTTHEFRIDGEOPEN
> terrain_type DIRT_SNOW
> else
> terrain_type GRASS2
> endif
>
>      land_percent 23
>      base_size 10
>
>      border_fuzziness 20
>      clumping_factor 20
>      other_zone_avoidance_distance 15
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 107 to 121:
```rms
create_player_lands
{
if WHOLEFTTHEFRIDGEOPEN
terrain_type DIRT_SNOW
else
terrain_type GRASS2
endif

     land_percent 23
if TINY_MAP
     base_size 14
else
     base_size 10
endif

     border_fuzziness 20
     clumping_factor 20
     other_zone_avoidance_distance 15
}
```

---

### 694

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add loose trees.
>
> The script has 115,903 characters in 3,099 lines. What stands where:
> 1-266 before the first section: 0 blocks, 3 `if`
> 267-289 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 290-548 <LAND_GENERATION>: 135 blocks, 1 `if`
> 549-558 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 559-562 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 563-1951 <TERRAIN_GENERATION>: 154 blocks, 1 `if`
> 1952-3099 <OBJECTS_GENERATION>: 39 blocks, 3 `if`
>   ... more ...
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
>     2809-2838 if DEATH_MATCH / else: M_STRAGGLER
>     2840 #define RELIC_TYPE_UNRESTRICTED
>     2841 #const RELIC_ZONE_DISTANCE 8
>     2842 #const RELIC_EDGE_DISTANCE 6
>     2843 #const RELIC_CAA_A 2010
>     2844 #const RELIC_CAA_B 2500
>     2846 #include_drs includes/relics.inc
>     2847 #include_drs includes/remote_resources.inc
>     2849 #define EXTRA_STUFF
>     2850 if EXTRA_STUFF
>       2851-2859 if EMPIRE_WARS_MODE / ESCALATION_MODE
>       2861 #define AESTHETICS
>       2862 if AESTHETICS
>         2863 #include_drs includes/birds.inc
>         2865-2875 create_object PLACEHOLDER_GENERIC_TILE for every player
>         2877-2886 create_object SHIPWRECK_TRANSPORT for every player
>         2888-2902 create_object PLACEHOLDER_HYBRID_TILE for every player
>         2904-2920 create_object BARRELS for every player
>         2922 #const BLOOD_POOL 1611
>         2924-2938 create_object TARGET_A for every player
>         2940-2954 create_object TARGET_B for every player
>         2956-2970 create_object NINE_BANDS for every player
>         2972-2982 create_object CENTRE_AESTHETIC_A
>         2984-2994 create_object CENTRE_AESTHETIC_A
>         2996-3006 create_object CENTRE_AESTHETIC_A
>         3008-3018 create_object CENTRE_AESTHETIC_B
>         3020-3031 create_object COASTAL_AESTHETIC
>         3033-3044 create_object COASTAL_AESTHETIC
>         3046-3057 create_object COASTAL_AESTHETIC
>         3060-3077 create_object SEA_ROCKS_A
>         3079-3096 create_object SEA_ROCKS_B
>       3097 endif of AESTHETICS
>     3098 endif of EXTRA_STUFF
>   3099 endif of TERRAIN_DEBUGGING
>
> Names that exist: COASTAL_TERRAIN = 0, STRAGGLER_COASTAL = 2025, BLOOD_POOL = 1611, AESTHETICS, EXTRA_STUFF, RELIC_CAA_B = 2500, RELIC_CAA_A = 2010, RELIC_EDGE_DISTANCE = 6, RELIC_ZONE_DISTANCE = 8, RELIC_TYPE_UNRESTRICTED, STRAGGLER_CAA_A = 2502, SALTWATER_COUNT = 0, PREDATOR_GROUPS = 0, GOLD_PRIMARY, GOLD_PRIMARY_DISTANCE = 8, GOLD_PRIMARY_SIZE = 3.
>
> Actor areas that are taken: 11020 (PLACEHOLDER_GENERIC), 1035 (HERDABLE_B), 1036 (HERDABLE_A), 1040 (HUNTABLE_SMALL_B), 1045 (HUNTABLE_B), 1046 (HUNTABLE_B), 1050 (LUREABLE_B), 1060 (FURBEARER_B), 1300 (M_STRAGGLER), 8000 (PLACEHOLDER_GENERIC_TILE), 8001 (SHIPWRECK_TRANSPORT), 8002 (PLACEHOLDER_HYBRID_TILE), 8003 (BARRELS), 8004 (TARGET_A), 8005 (CENTRE_AESTHETIC_A), 8006 (COASTAL_AESTHETIC).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 3058:
```rms
        create_object STRAGGLER_COASTAL
        {
          number_of_objects 1024
          min_distance_to_players 14
          set_circular_placement
          temp_min_distance_group_placement 24
          terrain_to_place_on COASTAL_TERRAIN
          actor_area_to_place_in 2504

          actor_area 8007
          actor_area_radius 4

          avoid_actor_area 8006 /* Plants */
        }

        create_object STRAGGLER_COASTAL
        {
          number_of_objects 1024
          min_distance_to_players 14
          set_circular_placement
          temp_min_distance_group_placement 24
          terrain_to_place_on COASTAL_TERRAIN
          actor_area_to_place_in 2504

          actor_area 8007
          actor_area_radius 4

          avoid_actor_area 8000 /* Shipwreck Base */
          avoid_actor_area 8002 /* Sea Rocks */
          avoid_actor_area 8003 /* Barrels */
          avoid_actor_area 8004 /* The Perishing */
          avoid_actor_area 8006 /* Plants */
          avoid_actor_area 8007 /* Coastal Straggler */
        }
```

---

### 695

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: When the mines at home are empty, nothing is left. Change that.
>
> The script has 35,940 characters in 754 lines. What stands where:
> 40-502 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 503-512 <LAND_GENERATION>: 5 blocks, 0 `if`
> 513-531 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 532-566 <TERRAIN_GENERATION>: 12 blocks, 1 `if`
> 567-574 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 575-754 <OBJECTS_GENERATION>: 74 blocks, 10 `if`
>   577 create_object TOWN_CENTER for every player
>   578 create_object VILLAGER for every player
>   579 create_object SCOUT for every player
>   581-585 if REGICIDE: VILLAGER, KING, CASTLE
>   588 create_object SHORE_FISH
>   589 create_object SHORE_FISH
>   590 create_object SHORE_FISH
>   591 create_object SHORE_FISH
>   592 create_object DLC_BOXTURTLE
>   593 create_object SALMON
>   594 create_object DORADO
>   595 create_object MARLIN1
>   596 create_object GREAT_FISH_MARLIN
>   597 create_object SNAPPER
>   598 create_object FISH
>   602-603 create_object 有好果子吃 for every player
>   605-606 create_object GOLD for every player
>   608-609 create_object STONE for every player
>   611-612 create_object 有好果子吃 for every player
>   614-615 create_object GOLD for every player
>   617-618 create_object STONE for every player
>   620 create_object 有好果子吃
>   623 create_object 有好果子吃
>   625 create_object 有好果子吃
>   627 create_object GOLD
>   629 create_object GOLD
>   631 create_object GOLD
>   633 create_object STONE
>   635 create_object STONE
>   637 create_object STONE
>   640-652 if 解放生产力: RELIC
>   654 create_object RELIC
>   655 create_object RELIC
>   656 create_object RELIC
>   659 create_object 看看鸟
>   662 create_object 家禽甲 for every player
>   663 create_object 家禽甲 for every player
>   664 create_object 家禽甲 for every player
>   665 create_object 家禽甲
>   666 create_object 家禽甲
>   667 create_object 家禽乙
>   668 create_object 家禽乙
>   669 create_object 家禽乙
>   670 create_object 家禽丙
>   671 create_object 家禽丙
>   ... more ...
>
> Names that exist: 亲马, 牛子, 草泥马, 兔崽子, 唧唧, 吃牛牛, 林间森林装饰 = 110, 主题森林装饰 = 21, 层林尽染, 吃草泥马, 群居野马, 大楚兴, 吃兔, 吃鸡, 小块地情趣物品 = 710, 大块地情趣物品 = 859.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 621:
```rms
create_object GOLD { resource_delta rnd(-799,1200) number_of_objects 8 group_placement_radius 2 number_of_groups 1 set_scaling_to_player_number set_gaia_object_only set_tight_grouping min_distance_group_placement 6 temp_min_distance_group_placement 6 min_distance_to_players 18 avoid_forest_zone 1 }

create_object STONE { resource_delta rnd(-349,650) number_of_objects 6 number_of_groups 1 set_scaling_to_player_number set_gaia_object_only set_tight_grouping min_distance_group_placement 6 temp_min_distance_group_placement 6 min_distance_to_players 18 avoid_forest_zone 1 }
```

---

### 696

> **They ask:** Add patches of other ground. I think of this: leaves, 35 percent in 12 clumps. Give me the whole map.
>
> > *[Map of 6,444 characters, whole in the lesson itself.]*

**Vitruvius:** > *[Map of 6,666 characters, whole in the lesson itself.]*

Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`. `set_avoid_player_start_areas` keeps it away from the towns. The rest is as it was. I have read it, not played it.

---

### 697

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Look at `create_object CENTRALBUILDING`. Make this fit for every map size.
>
> The script has 76,876 characters in 4,238 lines. What stands where:
> 4-9 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 10-697 <LAND_GENERATION>: 55 blocks, 0 `if`
> 698-1229 <TERRAIN_GENERATION>: 51 blocks, 0 `if`
> 1230-1263 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 1264-4238 <OBJECTS_GENERATION>: 251 blocks, 3 `if`
>   ... more ...
>   1291-1301 if REGICIDE: KING
>   1303-1310 create_object MSYODIT for every player
>   1312-1318 create_object MRYEKUNO for every player
>   1320 #const STRANGETRADE 1647
>   1324 #const MRTORCH 1377
>   1325 #const NOVASOCHA 1279
>   1327 #const BROKENCARTIE 1094
>   1328 #const GOODSIES 1321
>   1329 #const NICEPAV_A 624
>   1330 #const NICEPAV_B 625
>   1331 #const NICEPAV_C 626
>   1333 #const SOMEBARRELS 1330
>   1334 #const PEKNASOCHA 1279
>   1338 #const BLANKOBJECT 647
>   1340-1350 create_object BLANKOBJECT
>   1352-1361 create_object BLANKOBJECT
>   1363-1373 create_object STONE_WALL
>   1375-1384 create_object BLANKOBJECT
>   1386 #const CENTRALBUILDING 1378
>   1388-1396 create_object BLANKOBJECT
>   1398-1406 create_object BLANKOBJECT
>   1408-1422 create_object BLANKOBJECT
>   1424-1432 create_object CENTRALBUILDING
>   1436 #const ECOCAMPTERRAIN 46
>   1437 #define STRANGEROOM
>   1443-1451 create_object MAP_REVEALER
>   1453-1461 create_object MAP_REVEALER
>   1463-1471 create_object MAP_REVEALER
>   1473-1482 create_object DLC_STELAE_C
>   1484-1493 create_object MAP_REVEALER
>   1495-1513 create_object MAP_REVEALER
>   1515-1523 create_object MAP_REVEALER
>   1525-1533 create_object STRANGETRADE
>   1535-1543 create_object SIEGE_WORKSHOP
>   1545-1555 create_object MAP_REVEALER
>   1557-1565 create_object SKELETON
>   1567-1576 create_object MRTORCH
>   1578-1586 create_object GOODSIES
>   1588-1596 create_object SOMEBARRELS
>   1598-1608 create_object DLC_SHOTELWARRIOR
>   1610-1618 create_object BAOBAB_TREE
>   1620-1628 create_object ACACIA_TREE
>   1632-1641 create_object MAP_REVEALER
>   1643-1651 create_object MAP_REVEALER
>   1653-1661 create_object MAP_REVEALER
>   ... more ...
>
> Names that exist: CENTRALBUILDING = 1378, SUPERMUD = 76, 18_MILITARYBUILD, 13_MILITARYBUILD, 8_MILITARYBUILD, AXUM_12VERYFAR, AXUM_12FAR, AXUM_12OUTSIDE, AXUM_12MEDIUM, AXUM_8OUTSIDE, STRANGEROOM, ECOCAMPTERRAIN = 46, BLANKOBJECT = 647, PEKNASOCHA = 1279, SOMEBARRELS = 1330, NICEPAV_C = 626.
>
> Actor areas that are taken: 125 (MAP_REVEALER), 130 (MAP_REVEALER), 132 (MAP_REVEALER), 133 (MAP_REVEALER), 131 (DLC_STELAE_C), 134 (MAP_REVEALER), 137 (MAP_REVEALER), 135 (MAP_REVEALER), 3374 (BARRACKS), 3375 (ARCHERY_RANGE), 11 (FLAG_C), 2010 (BLANKOBJECT), 2009 (HEAVY_SCORPION), 2011 (STRANGETRADE), 1781 (CASTLE), 1782 (DLC_CAMELARCHER).
>
> Lines 1424 to 1432:
> ```rms
> create_object CENTRALBUILDING
> {
>   number_of_objects 1
>   number_of_groups 1
>   set_gaia_object_only
>   terrain_to_place_on SUPERMUD
>   actor_area 10
>   actor_area_radius 18
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 1424 to 1432:
```rms
create_object CENTRALBUILDING
{
  number_of_objects 1
  number_of_groups 1
  set_gaia_object_only
  terrain_to_place_on SUPERMUD
  actor_area 10
if MAPSIZE_TINY
  actor_area_radius 16
elseif MAPSIZE_SMALL
  actor_area_radius 16
elseif MAPSIZE_MEDIUM
  actor_area_radius 18
else
  actor_area_radius 20
endif
}
```

---

[Back to the list](README.md)
