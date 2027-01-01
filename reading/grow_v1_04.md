# For the next class: a finished map grows, piece by piece, page 4 of 34

### 60

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: I want hunting out in the field, for whoever gets there first.
>
> The script has 34,383 characters in 1,849 lines. What stands where:
> 2-7 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 8-154 <LAND_GENERATION>: 7 blocks, 0 `if`
> 155-665 <TERRAIN_GENERATION>: 38 blocks, 0 `if`
> 666-1849 <OBJECTS_GENERATION>: 73 blocks, 16 `if`
>   ... more ...
>   1042-1052 create_object GOLD
>   1054-1063 create_object GOLD
>   1065-1074 create_object GOLD
>   1076-1085 create_object GOLD
>   1087-1097 create_object GOLD
>   1099-1109 create_object STONE
>   1111-1121 create_object STONE
>   1123-1133 create_object STONE
>   1135-1145 create_object STONE
>   1147-1157 create_object STONE
>   1159-1169 create_object STONE
>   1171-1181 create_object STONE
>   1183-1193 create_object STONE
>   1195-1205 create_object STONE
>   1207-1217 create_object STONE
>   1219-1229 create_object STONE
>   1231-1241 create_object STONE
>   1243-1253 create_object STONE
>   1255-1262 create_object JAVELINA
>   1264-1274 create_object RELIC
>   1276-1284 create_object BOAR
>   1286-1296 create_object TURKEY
>   1299-1310 create_object GOLD
>   1312-1323 create_object STONE
>   1325-1336 create_object FORAGE
>   1337-1342 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE, AVIAN_SQUAD_FOUR
>   1344 #const STORMY_DOG 862
>   1345-1369 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / AVIAN_SQUAD_FOUR: HAWK, MACAW, STORMY_DOG
>   1371-1377 create_object DORADO
>   1378-1384 create_object TUNA
>   1385-1391 create_object SNAPPER
>   1392-1409 dice: 2 chances
>   1411-1417 create_object SHORE_FISH
>   1418-1424 dice: CAPTAINFINGRAND, CAPTAINFINGOOD, CAPTAINFINDECENT, CAPTAINFINBAD, CAPTAINFINOUCH
>   1426-1444 create_object DORADO
>   1445-1463 create_object TUNA
>   1464-1482 create_object SNAPPER
>   1483-1524 dice: 2 chances
>   1526-1532 create_object SHORE_FISH
>   1533-1538 create_object RELIC
>   1539-1542 dice: AMERICANSTYLE, EUROPEANSTYLE
>   1544-1552 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE and 1 more
>   1554-1556 if SPLITNOMAD / STANDARD_RESOURCES
>   1558-1573 if DEATH_MATCH / else
>   1575-1577 if SPLITNOMAD / STANDARD_RESOURCES
>   ... more ...
>
> Names that exist: APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP, STONELIKESHIT.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_scaling_to_map_size` makes the number grow with the map.

After line 1297:
```rms
create_object DEER
{
   number_of_objects 4
   number_of_groups 4
   group_variance 1
   set_loose_grouping
   set_gaia_object_only
   set_scaling_to_map_size
   min_distance_group_placement 10
   min_distance_to_players 25
   terrain_to_place_on GRASS2
}
```

---

### 61

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Look at `create_land`. On Medium it is right, but it does not change with the size of the map. Mend that.
>
> The script has 16,614 characters in 812 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-34 <LAND_GENERATION>: 2 blocks, 0 `if`
>   8 base_terrain BEACH
>   10-19 create_player_lands
>   21-32 create_land
> 35-47 <TERRAIN_GENERATION>: 1 blocks, 0 `if`
> 48-59 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 60-812 <OBJECTS_GENERATION>: 26 blocks, 28 `if`
>
> Names that exist: PALM__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 21 to 32:
> ```rms
> create_land
> {
>   terrain_type WATER
>   land_percent 100
>   border_fuzziness 15
>   clumping_factor 11
>   left_border 42
>   top_border 42
>   right_border 42
>   bottom_border 42
>
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 21 to 32:
```rms
create_land
{
  terrain_type WATER
  land_percent 100
  border_fuzziness 15
  clumping_factor 11
if TINY_MAP
  left_border 48
  top_border 48
  right_border 48
  bottom_border 48
else
  left_border 42
  top_border 42
  right_border 42
  bottom_border 42
endif

}
```

---

### 62

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add the connections between the lands.
>
> The script has 16,553 characters in 684 lines. What stands where:
> 4-71 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 72-244 <LAND_GENERATION>: 1 blocks, 8 `if`
> 245-247 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 248-377 <TERRAIN_GENERATION>: 18 blocks, 0 `if`
> 378-684 <OBJECTS_GENERATION>: 29 blocks, 1 `if`
>
> Names that exist: ISLAND4, ISLAND3, ISLAND2, ISLAND1, 4ISLANDS, 2OR4ISLANDS, OFFSET90, OFFSET80, OFFSET70, OFFSET60, OFFSET50, OFFSET40, OFFSET30, OFFSET20, OFFSET10, OFFSET00.
>
> Actor areas that are taken: 4 (ONGRID_PLACEHOLDER), 5 (ONGRID_PLACEHOLDER), 6 (ONGRID_PLACEHOLDER), 12 (ONGRID_PLACEHOLDER), 11 (ONGRID_PLACEHOLDER), 3 (SEA_TOWER).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 375:
```rms
<CONNECTION_GENERATION>

accumulate_connections

create_connect_all_lands {
replace_terrain BEACH DLC_BEACH4
terrain_size BEACH 999 0
}
```

---

### 63

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: There should be mines outside the towns, for the later game.
>
> The script has 40,698 characters in 1,381 lines. What stands where:
> 1-666 before the first section: 0 blocks, 44 `if`
> 667-702 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 703-836 <LAND_GENERATION>: 14 blocks, 0 `if`
> 837-841 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 842-996 <TERRAIN_GENERATION>: 16 blocks, 1 `if`
> 997-1068 <CONNECTION_GENERATION>: 2 blocks, 0 `if`
> 1069-1381 <OBJECTS_GENERATION>: 22 blocks, 2 `if`
>   1073-1082 if REGICIDE: KING
>   1084-1091 create_object VILLAGER for every player
>   1093-1119 if SINGLE_PLAYER_VERSION / else: TRANSPORT_SHIP, FISHING_SHIP
>   1122-1146 create_object RELIC
>   1150-1164 create_object BERRY_TYPE
>   1167-1181 create_object GOLD
>   1184-1199 create_object GOLD
>   1202-1218 create_object GOLD
>   1221-1235 create_object STONE
>   1238-1253 create_object STONE
>   1256-1267 create_object SHEEP_TYPE
>   1269-1280 create_object SHEEP_TYPE
>   1283-1294 create_object DEER_TYPE
>   1296-1305 create_object BOAR_TYPE
>   1309-1320 create_object BERRY_TYPE
>   1325-1329 create_object PRIMARY_STRAGGLER_TREE_TYPE
>   1330-1334 create_object SECONDARY_STRAGGLER_TREE_TYPE
>   1335-1339 create_object TERTIARY_STRAGGLER_TREE_TYPE
>   1341-1345 create_object PRIMARY_STRAGGLER_TREE_TYPE
>   1348-1353 create_object SHORE_FISH_TYPE
>   1354-1361 create_object DEEP_FISH_TYPE
>   1362-1368 create_object FISH_TYPE
>   1369-1375 create_object SECONDARY_FISH_TYPE
>   1378-1381 create_object BIRD_TYPE
>
> Names that exist: BEACH_ICY = 37, DEEP_FISH_TYPE = 451, SHORE_FISH_TYPE = 69, SECONDARY_FISH_TYPE = 455, FISH_TYPE = 458, BIRD_TYPE = 816, DEER_TYPE = 65, BOAR_TYPE = 48, SHEEP_IS_COW, SHEEP_TYPE = 594, BERRY_TYPE = 59, SAVANNAH_ANIMALS, TROPICAL_ANIMALS, ASIAN_JUNGLE, TEMPERATE_JUNGLE, JUNGLE_ANIMALS.
>
> Actor areas that are taken: 101 (BERRY_TYPE), 102 (GOLD), 103 (GOLD), 104 (GOLD), 105 (STONE), 106 (STONE).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 1320:
```rms
/* extra gold */
create_object GOLD {
    number_of_groups           9320
  if TINY_MAP      number_of_objects          4
  elseif SMALL_MAP  number_of_objects          4
  elseif MEDIUM_MAP  number_of_objects          5
  elseif LARGE_MAP  number_of_objects          5
  else        number_of_objects          5
  endif
    group_placement_radius 2
    set_tight_grouping
    set_gaia_object_only
    min_distance_to_players 30
  set_circular_placement
  min_distance_group_placement 4
    temp_min_distance_group_placement 35
  avoid_forest_zone 2
  avoid_actor_area 102
  avoid_actor_area 103
  avoid_actor_area 104
  min_distance_to_map_edge 4
}
/* extra stone */
create_object STONE {
    number_of_groups           9320
  if TINY_MAP      number_of_objects          3
  elseif SMALL_MAP  number_of_objects          3
  elseif MEDIUM_MAP  number_of_objects          3
  elseif LARGE_MAP  number_of_objects          4
  else        number_of_objects          4
  endif
    group_placement_radius 2
    set_tight_grouping
    set_gaia_object_only
    min_distance_to_players 30
  set_circular_placement
  min_distance_group_placement 4
    temp_min_distance_group_placement 40
  avoid_forest_zone 2
  avoid_actor_area 105
  avoid_actor_area 106
  min_distance_to_map_edge 4
}
```

---

### 64

> **They ask:** Make this fit for every map size.
>
> > *[Map of 14,337 characters, whole in the lesson itself.]*

**Vitruvius:** Take this out:

```rms
create_land
{
terrain_type GRASS
     land_percent 100
     border_fuzziness 10
     clumping_factor 15
     left_border 28
     right_border 28
     top_border 28
     bottom_border 28

base_elevation 7
zone 16
}
```

and put this in its place:

```rms
create_land
{
terrain_type GRASS
     land_percent 100
     border_fuzziness 10
     clumping_factor 15
if TINY_MAP
     left_border 30
     right_border 30
     top_border 30
     bottom_border 30
else
     left_border 28
     right_border 28
     top_border 28
     bottom_border 28
endif

base_elevation 7
zone 16
}
```

The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes. I have read it, not played it.

---

### 65

> **They ask:** I want relics on this map, out in the open. Give me the whole map.
>
> > *[Map of 7,521 characters, whole in the lesson itself.]*

**Vitruvius:** > *[Map of 7,703 characters, whole in the lesson itself.]*

Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart. The rest is as it was. I have read it, not played it.

---

### 66

> **They ask:** Every builder needs a little wood at hand. Add single trees. I think of this: oaktree: 70 groups of 7, at least 12 tiles from the players; oaktree: 450 groups of 2, at least 9 tiles from the players.
>
> > *[Map of 7,877 characters, whole in the lesson itself.]*

**Vitruvius:** After the block `create_object HAWK`, put this in:

```rms
create_object OAKTREE
{
  number_of_groups      70
  number_of_objects      7
  set_loose_grouping
  min_distance_group_placement    2
  set_gaia_object_only
  min_distance_to_players    12
  terrain_to_place_on      LEAVES
  set_scaling_to_map_size
}

create_object OAKTREE
{
  number_of_groups      450
  number_of_objects      2
  set_loose_grouping
  min_distance_group_placement    1
  set_gaia_object_only
  min_distance_to_players    9
  terrain_to_place_on      LEAVES
  set_scaling_to_map_size
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_scaling_to_map_size` makes the number grow with the map.

> **They ask:** Now this: Add hunting for each player.

**Vitruvius:** After the block `create_object OAKTREE`, put this in:

```rms
create_object DEER
{
  number_of_groups      2
  number_of_objects      7
  min_distance_group_placement    10
  set_place_for_every_player
  min_distance_to_players    15
  max_distance_to_players    18
  set_gaia_object_only
  min_distance_group_placement    3
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

> **They ask:** Good. When the mines at home are empty, nothing is left. Change that.

**Vitruvius:** After the `endif` of `if GIGANTIC_MAP`, put this in:

```rms
if TINY_MAP
create_object STONE
{
  number_of_groups           1
  number_of_objects          4
  group_variance             1
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players       40
  min_distance_group_placement  4
}
endif

if SMALL_MAP
create_object STONE
{
  number_of_groups           1
  number_of_objects          4
  group_variance             1
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players       40
  min_distance_group_placement  4
}
endif

if MEDIUM_MAP
create_object STONE
{
  number_of_groups           2
  number_of_objects          4
  group_variance             1
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players       40
  min_distance_group_placement  4
}
endif

if LARGE_MAP
create_object STONE
{
  number_of_groups           3
  number_of_objects          4
  group_variance             1
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players       40
  min_distance_group_placement  4
}
endif

if HUGE_MAP
create_object STONE
{
  number_of_groups           4
  number_of_objects          4
  group_variance             1
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players       40
  min_distance_group_placement  4
}
endif

if GIGANTIC_MAP
create_object STONE
{
  number_of_groups           5
  number_of_objects          4
  group_variance             1
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players       40
  min_distance_group_placement  4
}
endif
```

Objects are placed in the order of the script, so what stands above has already taken its ground.

> **They ask:** Thank you. Next: Every player should have a herd. I think of this: sheep: 4 for every player, at least 7 tiles from the players; sheep: 2 groups of 2 for every player, at least 17 tiles from the players.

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

> **They ask:** That is all. Give me the whole map now, please.

**Vitruvius:** Here it is, with loose trees, game near every town, mines in the field and the herds of the players in their places:

> *[Map of 10,791 characters, whole in the lesson itself.]*

I have read it, not played it. Make it a few times and look at it before you show it to friends.

---

### 67

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make the ground prettier with small things. I think of this: orangebush: 4 groups of 5 for every player, at least 9 tiles from the players.
>
> The script has 30,043 characters in 1,324 lines. What stands where:
> 1-41 before the first section: 0 blocks, 1 `if`
> 42-50 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 51-407 <LAND_GENERATION>: 10 blocks, 1 `if`
> 408-412 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 413-676 <TERRAIN_GENERATION>: 43 blocks, 0 `if`
> 677-791 <CONNECTION_GENERATION>: 9 blocks, 0 `if`
> 792-1324 <OBJECTS_GENERATION>: 40 blocks, 5 `if`
>   794-797 create_object SEA_ROCKS_1
>   798-801 create_object SEA_ROCKS_2
>   802-808 create_object SEA_ROCKS_1
>   809-813 create_object SEA_ROCKS_2
>   815-821 create_object PINETREE
>   822-829 create_object REEDTREE
>   833-842 create_object TOWN_CENTER for every player
>   844-854 create_object VILLAGER for every player
>   855-867 if REGICIDE: KING
>   868-879 create_object SCOUT for every player
>   881-883 if EMPIRE_WARS
>   886-899 create_object DLC_ORANGEBUSH
>   901-914 create_object DEER
>   916-931 create_object DEER for every player
>   934-947 create_object FORAGE for every player
>   952-965 create_object GOLD
>   967-982 create_object GOLD for every player
>   986-1004 create_object GOLD for every player
>   1007-1021 create_object STONE for every player
>   1023-1038 create_object STONE for every player
>   1042-1066 if MIDDLE / BOTTOM / else: DLC_LLAMA
>   1068-1092 if TOP / BOTTOM / else: SHEEP
>   1094-1118 if TOP / MIDDLE / else: DLC_COW
>   1120-1135 create_object BOAR for every player
>   1139-1154 create_object GOLD
>   1156-1170 create_object SHEEP
>   1172-1184 create_object BLANKOBJECT
>   1186-1193 create_object DLC_IBEX
>   1195-1208 create_object WOLF
>   1210-1215 create_object RELIC
>   1216-1221 create_object RELIC
>   1222-1227 create_object RELIC
>   1230-1235 create_object SHORE_FISH
>   1237-1242 create_object SALMON
>   1243-1248 create_object SALMON
>   1250-1255 create_object FISH
>   1258-1267 create_object SNOW_PINE_TREE for every player
>   1268-1278 create_object SNOW_PINE_TREE
>   1280-1289 create_object PINETREE for every player
>   1290-1300 create_object PINETREE
>   1302-1311 create_object PALMTREE for every player
>   1313-1315 create_object HAWK
>   1316-1318 create_object DLC_VULTURE
>   1319-1321 create_object DLC_STORK
>   1322-1324 create_object FALCON
>
> Names that exist: ASSIGN_LAND_8, ASSIGN_LAND_7, ASSIGN_LAND_4, ASSIGN_LAND_6, ASSIGN_LAND_2, ASSIGN_LAND_5, ASSIGN_LAND_3, BOTTOM, MIDDLE, TOP, ASSIGN_LAND_1, T1_RIGHT, T1_LEFT, REEDTREE = 1350, FALCON = 1056, BLANKOBJECT = 647.
>
> Actor areas that are taken: 1337 (SEA_ROCKS_1), 1030 (TOWN_CENTER), 6 (DLC_LLAMA), 7 (SHEEP), 8 (DLC_COW).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 915:
```rms
create_object DLC_ORANGEBUSH {
  number_of_objects 5
  number_of_groups 4
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 12
  set_circular_placement
  min_distance_group_placement 4
  avoid_forest_zone 2
  max_distance_to_other_zones 3
  temp_min_distance_group_placement 7
  terrain_to_place_on GRASS2
}
```

---

### 68

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Let this follow the number of players.
>
> The script has 72,468 characters in 2,352 lines. What stands where:
> 1-82 before the first section: 0 blocks, 2 `if`
> 83-107 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 108-467 <LAND_GENERATION>: 2 blocks, 8 `if`
>   109 base_terrain WATER_SHALLOW
>   110 enable_waves 1
>   112-119 create_land
>   121 #const MAINLAND_LOCK_CHANCE 0
>   123 #include_drs includes/mainland.inc
>   125 if NOMAD_START
>     126 #define GENERATE_LAND_1
>     127 #define GENERATE_LAND_2
>     128 #define GENERATE_LAND_3
>     129 #define GENERATE_LAND_4
>     131-170 if GENERATE_LAND_1
>     172-211 if GENERATE_LAND_2
>     213-252 if GENERATE_LAND_3
>     254-293 if GENERATE_LAND_4
>     295-334 if GENERATE_LAND_5
>     336-375 if GENERATE_LAND_6
>     377-416 if GENERATE_LAND_7
>     418-457 if GENERATE_LAND_8
>   458 else
>     459-465 create_player_lands
>   466 endif of NOMAD_START
> 468-477 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 478-481 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 482-1064 <TERRAIN_GENERATION>: 85 blocks, 1 `if`
> 1065-2352 <OBJECTS_GENERATION>: 53 blocks, 4 `if`
>
> Names that exist: GENERATE_LAND_4, GENERATE_LAND_3, GENERATE_LAND_2, GENERATE_LAND_1, AESTHETICS, EXTRA_STUFF, RELIC_DISTANCE = 0, RELIC_TYPE_UNRESTRICTED, STRAGGLER_DISTANCE = 0, STRAGGLER_GROUPS = 16, FRESHWATER_SPACING = 14, FRESHWATER_COUNT = 1024, FRESHWATER_HYBRID_PLACEMENT, HUNTABLE_NEUTRAL_SMALL_COUNT = 1024, HERDABLE_NEUTRAL_GROUPS = 1024, HERDABLE_NEUTRAL_COUNT = 1.
>
> Actor areas that are taken: 0 (GRASS_SINGLE_GREEN), 8002 (PLACEHOLDER_HYBRID_TILE), 8003 (PLACEHOLDER_GENERIC), 8004 (PLACEHOLDER_HYBRID_TILE), 8005 (PLACEHOLDER_GENERIC), 1000 (FORAGE_BUSH), 11000 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1030 (HERDABLE_SMALL_B), 1035 (HERDABLE_B), 1040 (HUNTABLE_SMALL_B), 1045 (HUNTABLE_B), 1050 (LUREABLE_B).
>
> Lines 126 to 129:
> ```rms
> #define GENERATE_LAND_1
>       #define GENERATE_LAND_2
>       #define GENERATE_LAND_3
>       #define GENERATE_LAND_4
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the numbers of players in order and takes the first that is true. For four players nothing changes.

Instead of lines 126 to 129:
```rms
    if 1_PLAYER_GAME
      #define GENERATE_LAND_1
    elseif 2_PLAYER_GAME
      #define GENERATE_LAND_1
      #define GENERATE_LAND_2
    elseif 3_PLAYER_GAME
      #define GENERATE_LAND_1
      #define GENERATE_LAND_2
      #define GENERATE_LAND_3
    elseif 4_PLAYER_GAME
      #define GENERATE_LAND_1
      #define GENERATE_LAND_2
      #define GENERATE_LAND_3
      #define GENERATE_LAND_4
    elseif 5_PLAYER_GAME
      #define GENERATE_LAND_1
      #define GENERATE_LAND_2
      #define GENERATE_LAND_3
      #define GENERATE_LAND_4
      #define GENERATE_LAND_5
    elseif 6_PLAYER_GAME
      #define GENERATE_LAND_1
      #define GENERATE_LAND_2
      #define GENERATE_LAND_3
      #define GENERATE_LAND_4
      #define GENERATE_LAND_5
      #define GENERATE_LAND_6
    elseif 7_PLAYER_GAME
      #define GENERATE_LAND_1
      #define GENERATE_LAND_2
      #define GENERATE_LAND_3
      #define GENERATE_LAND_4
      #define GENERATE_LAND_5
      #define GENERATE_LAND_6
      #define GENERATE_LAND_7
    elseif 8_PLAYER_GAME
      #define GENERATE_LAND_1
      #define GENERATE_LAND_2
      #define GENERATE_LAND_3
      #define GENERATE_LAND_4
      #define GENERATE_LAND_5
      #define GENERATE_LAND_6
      #define GENERATE_LAND_7
      #define GENERATE_LAND_8
    endif
```

---

### 69

> **They ask:** Reward good scouting with animals out on the map. I think of this: sheep: 5 groups of 2.
>
> > *[Map of 5,577 characters, whole in the lesson itself.]*

**Vitruvius:** After the block `create_object MARLIN1`, put this in:

```rms
create_object SHEEP
{
terrain_to_place_on BEACH
number_of_objects 2
number_of_groups 5
set_loose_grouping
set_gaia_object_only
set_scaling_to_map_size
temp_min_distance_group_placement 25
min_distance_group_placement 5
place_on_specific_land_id 21
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart. I have read it, not played it.

---

### 70

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add patches of other ground.
>
> The script has 173,093 characters in 6,052 lines. What stands where:
> 1-1888 before the first section: 0 blocks, 75 `if`
> 1889-2207 <PLAYER_SETUP>: 0 blocks, 5 `if`
> 2208-2378 <LAND_GENERATION>: 11 blocks, 2 `if`
> 2379-2381 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 2382-2599 <TERRAIN_GENERATION>: 19 blocks, 1 `if`
>   2383-2399 if THEME_AMERICAN / THEME_COLD / THEME_AFRICAN / THEME_EASTERN / THEME_TROPICAL / ...
>   2402-2408 create_terrain FISH_CENTER
>   2410-2416 create_terrain FISH_CENTER
>   2418-2441 create_terrain FISH_WATER
>   2443-2450 create_terrain FISH_TERRAIN
>   2452-2459 create_terrain FISH_TERRAIN
>   2461-2468 create_terrain FISH_TERRAIN
>   2470-2477 create_terrain FISH_TERRAIN
>   2479-2486 create_terrain FISH_TERRAIN
>   2488-2495 create_terrain FISH_TERRAIN
>   2497-2504 create_terrain FISH_TERRAIN
>   2506-2513 create_terrain FISH_TERRAIN
>   2515-2523 create_terrain BASE_FOREST
>   2525-2532 create_terrain BASE_BLEND_A
>   2534-2541 create_terrain BASE_BLEND_B
>   2543-2550 create_terrain BASE_BLEND_C
>   2552-2573 create_terrain TERRAIN_SHALLOWS
>   2575-2581 create_terrain WATER_A
>   2583-2590 create_terrain WATER_C
>   2592-2598 create_terrain MIDDLE_BLEND
> 2600-2610 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 2611-6052 <OBJECTS_GENERATION>: 128 blocks, 46 `if`
>
> Names that exist: FISH_CENTER = 70, FISH_TERRAIN = 76, AESTHETICS, PLACEMENT_B, PLACEMENT_A, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A.
>
> Actor areas that are taken: 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1310 (BARRACKS), 1320 (BLACKSMITH), 500 (PH_GENERIC_ON), 501 (ROCK_B), 502 (PH_GENERIC_ON), 101 (RELIC).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

After line 2400:
```rms
  create_terrain FISH_CENTER
  {
    base_terrain FISH_TERRAIN
    land_percent 100
    number_of_clumps 512
    spacing_to_other_terrain_types 5
  }

  create_terrain FISH_CENTER
  {
    base_terrain FISH_TERRAIN
    land_percent 100
    number_of_clumps 512
    spacing_to_other_terrain_types 5
  }

  create_terrain FISH_CENTER
  {
    base_terrain FISH_TERRAIN
    land_percent 100
    number_of_clumps 512
    spacing_to_other_terrain_types 5
  }

  create_terrain FISH_CENTER
  {
    base_terrain FISH_TERRAIN
    land_percent 100
    number_of_clumps 512
    spacing_to_other_terrain_types 5
  }

  create_terrain FISH_CENTER
  {
    base_terrain FISH_TERRAIN
    land_percent 100
    number_of_clumps 512
    spacing_to_other_terrain_types 5
  }

  create_terrain FISH_CENTER
  {
    base_terrain FISH_TERRAIN
    land_percent 100
    number_of_clumps 512
    spacing_to_other_terrain_types 5
  }
```

---

### 71

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The players have too little gold or stone at home. Help them, all alike.
>
> The script has 35,981 characters in 752 lines. What stands where:
> 40-502 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 503-512 <LAND_GENERATION>: 5 blocks, 0 `if`
> 513-531 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 532-566 <TERRAIN_GENERATION>: 12 blocks, 1 `if`
> 567-574 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 575-752 <OBJECTS_GENERATION>: 74 blocks, 10 `if`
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
>   606-607 create_object 有好果子吃 for every player
>   609-610 create_object GOLD for every player
>   612-613 create_object STONE for every player
>   615 create_object 有好果子吃
>   617 create_object GOLD
>   619 create_object STONE
>   621 create_object 有好果子吃
>   623 create_object 有好果子吃
>   625 create_object GOLD
>   627 create_object GOLD
>   629 create_object GOLD
>   631 create_object STONE
>   633 create_object STONE
>   635 create_object STONE
>   638-650 if 解放生产力: RELIC
>   652 create_object RELIC
>   653 create_object RELIC
>   654 create_object RELIC
>   657 create_object 看看鸟
>   660 create_object 家禽甲 for every player
>   661 create_object 家禽甲 for every player
>   662 create_object 家禽甲 for every player
>   663 create_object 家禽甲
>   664 create_object 家禽甲
>   665 create_object 家禽乙
>   666 create_object 家禽乙
>   667 create_object 家禽乙
>   668 create_object 家禽丙
>   669 create_object 家禽丙
>   ... more ...
>
> Names that exist: 亲马, 牛子, 草泥马, 兔崽子, 唧唧, 吃牛牛, 林间森林装饰 = 110, 主题森林装饰 = 21, 层林尽染, 吃草泥马, 群居野马, 大楚兴, 吃兔, 吃鸡, 小块地情趣物品 = 710, 大块地情趣物品 = 859.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

After line 604:
```rms
create_object GOLD
{ resource_delta rnd(-799,1200) set_circular_placement number_of_objects 8 number_of_groups 1 set_place_for_every_player set_gaia_object_only min_distance_to_players 14 max_distance_to_players 16 set_tight_grouping min_distance_group_placement 6 }

create_object STONE
{ resource_delta rnd(-349,650) set_circular_placement number_of_objects 6 number_of_groups 1 set_place_for_every_player set_gaia_object_only min_distance_to_players 15 max_distance_to_players 18 set_tight_grouping min_distance_group_placement 6 }
```

---

### 72

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Every player should have a herd. I think of this: sheep: 4 for every player, at least 9 tiles from the players; sheep: 2 for every player, at least 12 tiles from the players; sheep: 2 for every player, at least 12 tiles from the players.
>
> The script has 19,986 characters in 987 lines. What stands where:
> 4-13 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 14-79 <LAND_GENERATION>: 2 blocks, 0 `if`
> 80-293 <TERRAIN_GENERATION>: 7 blocks, 5 `if`
> 294-924 <OBJECTS_GENERATION>: 19 blocks, 17 `if`
>   295-301 create_object TOWN_CENTER for every player
>   303-308 create_object VILLAGER for every player
>   310-316 create_object SCOUT for every player
>   317-321 dice: RELICCOOL, RELICFEW, RELICBAD
>   323-353 create_object RELIC
>   354-358 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE
>   360-403 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE: HAWK, MACAW
>   405-409 dice: CAPTAINFINDECENT, CAPTAINFINBAD, CAPTAINFINOUCH
>   411-425 create_object DORADO
>   426-440 create_object TUNA
>   441-455 create_object SNAPPER
>   456-489 dice: 2 chances
>   491-497 create_object SHORE_FISH
>   502-511 create_object DEER for every player
>   513-522 create_object BOAR for every player
>   524-533 create_object BOAR for every player
>   536-547 create_object GOLD for every player
>   550-561 create_object GOLD for every player
>   564-576 create_object GOLD for every player
>   579-590 create_object STONE for every player
>   593-605 create_object STONE for every player
>   608-619 create_object FORAGE for every player
>   620-631 if TINY_MAP: GOLD
>   633-644 if SMALL_MAP: GOLD
>   646-658 if MEDIUM_MAP: GOLD
>   660-672 if LARGE_MAP: GOLD
>   674-686 if HUGE_MAP: GOLD
>   688-700 if GIGANTIC_MAP: GOLD
>   702-714 if TINY_MAP: STONE
>   716-728 if SMALL_MAP: STONE
>   730-742 if MEDIUM_MAP: STONE
>   744-756 if LARGE_MAP: STONE
>   758-770 if HUGE_MAP: STONE
>   772-784 if GIGANTIC_MAP: STONE
>   786-799 if LARGE_MAP: FORAGE
>   801-814 if HUGE_MAP: FORAGE
>   816-829 if GIGANTIC_MAP: FORAGE
>   831-873 dice: 2 chances
>   875-899 if ASIAN_MAP / ALPINE_MAP / else: BAMBOO_TREE, PINETREE, OAKTREE
>   901-909 create_object WOLF for every player
>   911-921 create_object WOLF
> 925-942 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 943-952 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 953-987 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: CAPTAINFINOUCH, CAPTAINFINBAD, CAPTAINFINDECENT, AVIAN_SQUAD_THREE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_ONE, RELICBAD, RELICFEW, RELICCOOL, ALPINE_MAP, ASIAN_MAP, SY_CONTINENTAL.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

After line 500:
```rms
create_object SHEEP
{
   number_of_objects 4
   number_of_groups 1
   set_loose_grouping
   set_gaia_object_only
   set_place_for_every_player
   min_distance_to_players 9
   max_distance_to_players 11
}

create_object SHEEP
{
   number_of_objects 2
   number_of_groups 1
   set_loose_grouping
   set_gaia_object_only
   set_place_for_every_player
   min_distance_to_players 12
   max_distance_to_players 30
}

create_object SHEEP
{
   number_of_objects 2
   number_of_groups 1
   set_loose_grouping
   set_gaia_object_only
   set_place_for_every_player
   min_distance_to_players 12
   max_distance_to_players 30
}
```

---

### 73

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Give the land some height.
>
> The script has 28,224 characters in 1,026 lines. What stands where:
> 1-242 before the first section: 0 blocks, 0 `if`
> 243-248 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 249-339 <LAND_GENERATION>: 6 blocks, 3 `if`
> 340-432 <TERRAIN_GENERATION>: 12 blocks, 1 `if`
> 433-497 <CONNECTION_GENERATION>: 2 blocks, 0 `if`
> 498-1026 <OBJECTS_GENERATION>: 37 blocks, 4 `if`
>
> Names that exist: LAND_B = 32, LAND_A = 74, ONGRID_PLACEHOLDER_2 = 1613, REED_TREE = 1350, ICE_SHALLOWS = 26, SHOREFISH_TYPE = 69, BIRD_TYPE = 1056, PREDATOR_TYPE = 126, DEER_TYPE = 65, BOAR_TYPE = 48, SHEEP_IS_COW, SHEEP_TYPE = 1245, BERRY_TYPE = 59, SNOW_ANIMALS, ARID_ANIMALS, JUNGLE_ANIMALS.
>
> Actor areas that are taken: 1040 (TOWN_CENTER), 1014 (ONGRID_PLACEHOLDER_2), 1018 (ONGRID_PLACEHOLDER_2), 1022 (ONGRID_PLACEHOLDER_2), 1026 (ONGRID_PLACEHOLDER_2), 1030 (ONGRID_PLACEHOLDER_2), 1035 (ONGRID_PLACEHOLDER_2), 11 (BERRY_TYPE), 6 (SHEEP_TYPE).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 337:
```rms
<ELEVATION_GENERATION>

create_elevation 3 {
  base_terrain LAND_A
  base_layer LAND_B
  if TINY_MAP number_of_tiles 2000
  elseif SMALL_MAP number_of_tiles 3000
  elseif MEDIUM_MAP number_of_tiles 4000
  elseif LARGE_MAP number_of_tiles 5712
  elseif HUGE_MAP number_of_tiles 6854
  elseif GIGANTIC_MAP number_of_tiles 8282
  elseif LUDIKRIS_MAP number_of_tiles 32844
  endif
  number_of_clumps 12
  set_scale_by_groups
  enable_balanced_elevation
}
```

---

### 74

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add relics, please.
>
> The script has 31,021 characters in 1,066 lines. What stands where:
> 1-239 before the first section: 0 blocks, 0 `if`
> 240-245 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 246-333 <LAND_GENERATION>: 6 blocks, 3 `if`
> 334-368 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 369-519 <TERRAIN_GENERATION>: 47 blocks, 1 `if`
> 520-546 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 547-1066 <OBJECTS_GENERATION>: 32 blocks, 4 `if`
>   549-554 create_object TOWN_CENTER for every player
>   557-563 create_object ONGRID_PLACEHOLDER_2 for every player
>   564-570 create_object ONGRID_PLACEHOLDER_2 for every player
>   571-577 create_object ONGRID_PLACEHOLDER_2 for every player
>   578-584 create_object ONGRID_PLACEHOLDER_2 for every player
>   585-591 create_object ONGRID_PLACEHOLDER_2 for every player
>   592-598 create_object ONGRID_PLACEHOLDER_2 for every player
>   600-606 create_object VILLAGER for every player
>   608-614 create_object SCOUT for every player
>   616-638 if REGICIDE: KING, VILLAGER, CASTLE
>   640-642 if EMPIRE_WARS
>   645-658 create_object BERRY_TYPE for every player
>   661-673 create_object GOLD for every player
>   676-693 create_object GOLD for every player
>   696-713 create_object GOLD for every player
>   716-727 create_object STONE for every player
>   730-747 create_object STONE for every player
>   749 if DEATH_MATCH
>   750 elseif DEFEND_WONDER
>   751 else
>     754-765 create_object SHEEP_TYPE for every player
>     766-773 create_object SHEEP_TYPE for every player
>     775-783 create_object BOAR_TYPE for every player
>     786-806 create_object SHEEP_TYPE for every player
>     807-826 if SHEEP_IS_COW: SHEEP_TYPE
>     828-855 create_object DEER_TYPE for every player
>     857-872 create_object PREDATOR_TYPE for every player
>   874 endif of DEATH_MATCH
>   880-884 create_object SHOREFISH_TYPE
>   886-891 create_object SALMON
>   894-904 create_object BERRY_TYPE
>   907-935 create_object GOLD
>   938-970 create_object STONE
>   972 if DEATH_MATCH
>   973 elseif DEFEND_WONDER
>   974 else
>     976-1003 if TINY_MAP / else: SHEEP_TYPE, DEER_TYPE, BOAR_TYPE
>     1006-1018 create_object PREDATOR_TYPE
>     1021-1029 create_object STRAGGLER_B for every player
>     1030-1038 create_object STRAGGLER_A for every player
>     1040-1049 create_object STRAGGLER_A
>     1050-1059 create_object STRAGGLER_B
>   1060 endif of DEATH_MATCH
>   1063-1066 create_object BIRD_TYPE
>
> Names that exist: ONGRID_PLACEHOLDER_2 = 1613, ONGRID_PLACEHOLDER = 278, PLACEHOLDER_2 = 69, PLACEHOLDER_1 = 68, SHOREFISH_TYPE = 69, BIRD_TYPE = 1056, PREDATOR_TYPE = 126, DEER_TYPE = 65, BOAR_TYPE = 48, SHEEP_IS_COW, SHEEP_TYPE = 1245, BERRY_TYPE = 59, ALPINE_ANIMALS, ARID_ANIMALS, JUNGLE_ANIMALS, HILL_A = 76.
>
> Actor areas that are taken: 1040 (TOWN_CENTER), 1014 (ONGRID_PLACEHOLDER_2), 1018 (ONGRID_PLACEHOLDER_2), 1022 (ONGRID_PLACEHOLDER_2), 1026 (ONGRID_PLACEHOLDER_2), 1030 (ONGRID_PLACEHOLDER_2), 1035 (ONGRID_PLACEHOLDER_2), 11 (BERRY_TYPE), 6 (SHEEP_TYPE).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 878:
```rms
create_object RELIC {
  max_distance_to_other_zones 2
  avoid_forest_zone 2
  avoid_actor_area 1026
  min_distance_group_placement 1
  if TINY_MAP
    number_of_objects 5
    temp_min_distance_group_placement 35
  elseif SMALL_MAP
    number_of_objects 5
    temp_min_distance_group_placement 38
  elseif MEDIUM_MAP
    number_of_objects 5
    temp_min_distance_group_placement 38
  elseif LARGE_MAP
    number_of_objects 7
    temp_min_distance_group_placement 48
  elseif HUGE_MAP
    number_of_objects 8
    temp_min_distance_group_placement 52
  else
    number_of_objects 999
    temp_min_distance_group_placement 52
  endif
}
```

---

### 75

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Look at `create_terrain SPAWN_TERRAIN`. It is made for one number of players only. Make it fit for the others.
>
> The script has 29,447 characters in 979 lines. What stands where:
> 1-79 before the first section: 0 blocks, 2 `if`
> 80-96 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 97-118 <LAND_GENERATION>: 2 blocks, 0 `if`
> 119-131 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 132-135 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 136-344 <TERRAIN_GENERATION>: 20 blocks, 0 `if`
>   137 #include_drs includes/colour.inc
>   138 color_correction COLOUR_MOOD
>   140-147 create_terrain BASE_TERRAIN
>   149-158 create_terrain SPAWN_FOREST
>   160-169 create_terrain SPAWN_FOREST
>   171-179 create_terrain SPAWN_FOREST_VARIATION_A
>   181-188 create_terrain SPAWN_FOREST_VARIATION_B
>   190-197 create_terrain SPAWN_FOREST
>   199-206 create_terrain SPAWN_TERRAIN
>   208-216 create_terrain SHALLOW
>   218-226 create_terrain WATER_MEDIUM
>   228-237 create_terrain WATER_DEEP
>   239-247 create_terrain SHALLOWS_MANGROVE
>   249-257 create_terrain WATER_AZURE
>   259-267 create_terrain SPAWN_BLEND_A
>   269-277 create_terrain SPAWN_BLEND_A
>   279-288 create_terrain SPAWN_BLEND_B
>   290-299 create_terrain SPAWN_BLEND_C
>   301-309 create_terrain SPAWN_BLEND_D
>   311-319 create_terrain SPAWN_BLEND_E
>   321-331 create_terrain SPAWN_BLEND_F
>   333-343 create_terrain SPAWN_BLEND_F
> 345-979 <OBJECTS_GENERATION>: 15 blocks, 4 `if`
>
> Names that exist: SPAWN_TERRAIN = 60, BEACH_TERRAIN = 52, AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_TYPE_BALANCED, STRAGGLER_GROUPS = 16, PREDATOR_GROUPS = 8, REEDS_SPACING = 12, LUREABLE_ADDITIONAL_COUNT = 2, LUREABLE_COUNT = 3, HUNTABLE_DISTANCE = 16, HUNTABLE_GROUPS = 2, HUNTABLE_COUNT = 4, HERDABLE_GROUPS = 3, HERDABLE_COUNT = 3.
>
> Actor areas that are taken: 7000 (PLACEHOLDER_GENERIC), 1000 (FORAGE_BUSH), 11000 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1040 (HUNTABLE_SMALL_B), 1045 (HUNTABLE_B), 1300 (FELLED_TREE), 0 (STUMP), 8000 (OLD_STONE_HEAD).
>
> Lines 199 to 206:
> ```rms
> create_terrain SPAWN_TERRAIN
>   {
>     base_terrain WATER_SHALLOW
>       number_of_tiles (314 * PLAYER_COUNT)
>
>     number_of_clumps (5 * PLAYER_COUNT)
>     beach_terrain BEACH_TERRAIN
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the numbers of players in order and takes the first that is true. For four players nothing changes.

Instead of lines 199 to 206:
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
```

---

### 76

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: I want more trees to cut, and walls of forest.
>
> The script has 16,249 characters in 788 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-19 <LAND_GENERATION>: 1 blocks, 0 `if`
> 20-30 <TERRAIN_GENERATION>: 1 blocks, 0 `if`
>   21-27 create_terrain BEACH
>   27 #define STANDARD_RESOURCES #define TEAM_RANDOM
> 31-788 <OBJECTS_GENERATION>: 26 blocks, 28 `if`
>
> Names that exist: FOREST__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`. `set_avoid_player_start_areas` keeps it away from the towns.

After line 20:
```rms
create_terrain FOREST
{
     base_terrain GRASS2
     spacing_to_other_terrain_types 4
     land_percent 16
     number_of_clumps 10
     clumping_factor 20
     set_avoid_player_start_areas
     set_scale_by_groups
}
```

---

### 77

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Give the players something in the field to fight for. I think of this: gold: 2 groups of 3; stone: 2.
>
> The script has 16,547 characters in 744 lines. What stands where:
> 1-10 before the first section: 0 blocks, 0 `if`
> 11-15 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 16-269 <LAND_GENERATION>: 3 blocks, 4 `if`
> 270-384 <TERRAIN_GENERATION>: 2 blocks, 3 `if`
> 385-744 <OBJECTS_GENERATION>: 24 blocks, 3 `if`
>   389-395 create_object TOWN_CENTER for every player
>   397-402 create_object VILLAGER for every player
>   404-410 create_object SCOUT for every player
>   412-417 create_object RELIC
>   421-444 if REGICIDE: VILLAGER, KING, CASTLE
>   448-459 create_object FORAGE for every player
>   463-475 create_object GOLD for every player
>   479-491 create_object STONE for every player
>   495-503 create_object SHEEP for every player
>   505-514 create_object SHEEP for every player
>   516-526 create_object DEER for every player
>   528-536 create_object BOAR for every player
>   538-545 create_object BOAR for every player
>   547 if DESERT_MAP
>     548-556 create_object PALMTREE for every player
>     557-565 create_object PALMTREE for every player
>   566 elseif ALPINE_MAP
>     567-575 create_object PINETREE for every player
>     576-584 create_object PINETREE for every player
>   585 elseif ASIAN_MAP
>     586-594 create_object BAMBOO_TREE for every player
>     595-603 create_object PINETREE for every player
>   604 else
>     605-613 create_object OAKTREE for every player
>     614-622 create_object OAKTREE for every player
>   623 endif of DESERT_MAP
>   625-629 create_object HAWK
>   631-683 if DESERT_MAP / ALPINE_MAP / else: DORADO, SNAPPER, SALMON, TUNA
>   685-691 create_object SHORE_FISH
>   693-701 create_object MARLIN1
>   703-712 create_object MARLIN2
>   720-744 if DESERT_MAP / ALPINE_MAP / else: PALMTREE, PINETREE, OAKTREE
>
> Names that exist: ALPINE_MAP, DESERT_MAP.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground.

After line 716:
> *[Map of 3,851 characters, whole in the lesson itself.]*

---

### 78

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The ground looks painted with one brush. Mix it.
>
> The script has 16,151 characters in 787 lines. What stands where:
> 2-10 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 11-21 <LAND_GENERATION>: 1 blocks, 0 `if`
> 22-60 <TERRAIN_GENERATION>: 4 blocks, 0 `if`
>   24-31 create_terrain GRASS_SNOW
>   33-41 create_terrain SNOW_FOREST
>   43-51 create_terrain PINE_FOREST
>   53-58 create_terrain FOREST
> 61-71 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 72-90 <CLIFF_GENERATION>: 0 blocks, 2 `if`
> 91-787 <OBJECTS_GENERATION>: 22 blocks, 29 `if`
>
> Names that exist: SNOWPINE__, PINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

After line 59:
```rms
   create_terrain GRASS
{
  base_terrain                   GRASS_SNOW
  number_of_clumps               5
  spacing_to_other_terrain_types 1
  land_percent                   1
  set_scale_by_groups
}
```

---

### 79

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Connect the players.
>
> The script has 43,837 characters in 1,646 lines. What stands where:
> 1-639 before the first section: 0 blocks, 37 `if`
> 640-677 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 678-771 <LAND_GENERATION>: 1 blocks, 5 `if`
> 772-813 <ELEVATION_GENERATION>: 1 blocks, 1 `if`
> 814-1007 <TERRAIN_GENERATION>: 18 blocks, 1 `if`
> 1008-1646 <OBJECTS_GENERATION>: 34 blocks, 4 `if`
>
> Names that exist: BEACH_TYPE = 2, FOREST_C = 10, FOREST_B = 10, FOREST_A = 13, ROAD_TYPE = 25, LEAF_TYPE = 14, LAND_D = 9, LAND_C = 6, LAND_B = 3, LAND_A = 14, PLACEHOLDER_TERRAIN = 8, MASKING_UNIT = 127, OUTLAW = 158, REED_TREE = 1350, ROAD_KOTH = 40, SPECIAL_CENTER.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 1005:
```rms
<CONNECTION_GENERATION>

#const BEACH_ICY 37

/* create custom beaches and remove the placeholder terrain */
create_connect_all_lands {
replace_terrain BEACH BEACH_TYPE
replace_terrain BEACH_ICY BEACH_TYPE
replace_terrain PLACEHOLDER_TERRAIN LAND_A
terrain_size BEACH 999 0
terrain_size BEACH_ICY 999 0
}

/* increase land around players */
create_connect_all_players_land
{
  replace_terrain FOREST_A LEAF_TYPE
  replace_terrain FOREST_B LEAF_TYPE
  replace_terrain FOREST_C LEAF_TYPE

  terrain_size PLACEHOLDER_TERRAIN 12 0
  terrain_size FOREST_A -1 0
  terrain_size FOREST_B -1 0
  terrain_size FOREST_C -1 0
}

/* make shallows at the directest paths between lands - these might be blocked by forest positions */
create_connect_all_lands
{
  replace_terrain WATER    SHALLOW
  replace_terrain MED_WATER  SHALLOW
  replace_terrain DEEP_WATER  SHALLOW
  terrain_cost    WATER    15
  terrain_cost    MED_WATER  15
  terrain_cost    DEEP_WATER  15
  terrain_cost    BEACH    15
  terrain_cost  BEACH_ICY  15
  terrain_cost    BEACH_TYPE  15
  terrain_size    WATER         2 0
  terrain_size    MED_WATER     2  0
  terrain_size    DEEP_WATER    2  0
}

/* connect all players by replacing forests */
create_connect_all_players_land
{
  replace_terrain FOREST_A  LEAF_TYPE
  replace_terrain FOREST_B  LEAF_TYPE
  replace_terrain FOREST_C  LEAF_TYPE
  replace_terrain WATER      SHALLOW
  replace_terrain MED_WATER    SHALLOW
  replace_terrain DEEP_WATER    SHALLOW
  terrain_cost    WATER      15
  terrain_cost    MED_WATER    15
  terrain_cost    DEEP_WATER    15
  terrain_cost    BEACH      15
  terrain_cost  BEACH_ICY    15
  terrain_cost    BEACH_TYPE    15
  terrain_cost    FOREST_A  8
  terrain_cost    FOREST_B  8
  terrain_cost    FOREST_C  8
  terrain_size    WATER      2  0
  terrain_size    MED_WATER    2  0
  terrain_size    DEEP_WATER    2  0
  terrain_size    FOREST_A  3  0
  terrain_size    FOREST_B  3  0
  terrain_size    FOREST_C  3  0
}

/* create roads between team members */
if FIXED_POSITIONS
create_connect_teams_lands
{
  default_terrain_replacement ROAD_TYPE

  replace_terrain SHALLOW    SHALLOW
  replace_terrain WATER    SHALLOW
  replace_terrain MED_WATER  SHALLOW
  replace_terrain DEEP_WATER  SHALLOW
  replace_terrain BEACH    BEACH
  replace_terrain BEACH_ICY  BEACH_ICY
  replace_terrain BEACH_TYPE  BEACH_TYPE
  terrain_cost    WATER          15
  terrain_cost    MED_WATER        15
  terrain_cost    DEEP_WATER        15
  terrain_cost    BEACH          15
  terrain_cost  BEACH_ICY        15
  terrain_cost    BEACH_TYPE        15
  terrain_cost    FOREST_A  10
  terrain_cost    FOREST_B  10
  terrain_cost    FOREST_C  10
  terrain_cost  LAND_A    6
  terrain_cost  LAND_B    6
  terrain_cost  LAND_C    6
  terrain_cost  LAND_D    6
  terrain_cost  LEAF_TYPE  6
  terrain_size  ROAD_TYPE 0  0
  terrain_size    WATER      2  0
  terrain_size    MED_WATER    2  0
  terrain_size    DEEP_WATER    2  0
}
endif
```

---

### 80

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add patches of other ground.
>
> The script has 35,425 characters in 716 lines. What stands where:
> 1-14 before the first section: 0 blocks, 1 `if`
> 15-21 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 22-46 <LAND_GENERATION>: 1 blocks, 2 `if`
> 47-370 <TERRAIN_GENERATION>: 216 blocks, 2 `if`
>   ... more ...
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
>   186 create_terrain FOREST
>   187 create_terrain UNDERBRUSH
>   188 create_terrain FOREST
>   189 create_terrain UNDERBRUSH
>   190 create_terrain FOREST
>   191 create_terrain UNDERBRUSH
>   192 create_terrain FOREST
>   193 create_terrain UNDERBRUSH
>   194 create_terrain FOREST
>   195 create_terrain UNDERBRUSH
>   196 create_terrain FOREST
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
>   209 create_terrain FOREST
>   210 create_terrain UNDERBRUSH
>   211 create_terrain FOREST
>   212 create_terrain UNDERBRUSH
>   213 create_terrain FOREST
>   214 create_terrain UNDERBRUSH
>   215 create_terrain FOREST
>   216 create_terrain UNDERBRUSH
>   217 create_terrain FOREST
>   218 create_terrain UNDERBRUSH
>   219 create_terrain FOREST
>   ... more ...
> 371-716 <OBJECTS_GENERATION>: 24 blocks, 2 `if`
>
> Names that exist: UNDERBRUSH = 71, SPECIAL_CENTER, OAK_BUSH_FOREST = 20, CLEARINGS_AND_PONDS, YES_CLEARINGS, NO_CLEARINGS.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

After line 196:
```rms
create_terrain UNDERBRUSH { base_terrain LEAVES land_percent 1 spacing_to_other_terrain_types 4 }
```

---

### 81

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Give Empire Wars its own version of the part with transport ship.
>
> The script has 37,975 characters in 1,942 lines. What stands where:
> 1-99 before the first section: 0 blocks, 6 `if`
> 100-113 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 114-1347 <LAND_GENERATION>: 60 blocks, 1 `if`
> 1348-1471 <TERRAIN_GENERATION>: 14 blocks, 0 `if`
> 1472-1921 <OBJECTS_GENERATION>: 22 blocks, 3 `if`
>   1474-1490 if EMPIRE_WARS / else: VILLAGER
>   1492-1499 create_object TRANSPORT_SHIP for every player
>   1517-1532 create_object RELIC
>   1534-1549 create_object RELIC
>   1551-1556 create_object RELIC
>   1558-1574 if REGICIDE: KING, VILLAGER
>   1576 #const GOATEE 1060
>   1578-1586 create_object GOATEE for every player
>   1604 #const ZEBRA 1019
>   1605 #const OSTRICH 1026
>   1607-1618 create_object OSTRICH
>   1620-1632 create_object GOATEE
>   1634 #const ELEPHANT 1301
>   1636-1647 create_object ELEPHANT
>   1651-1683 create_object GOLD
>   1685-1717 create_object GOLD
>   1719-1751 create_object STONE
>   1753-1785 create_object STONE
>   1787 #const STORK 1028
>   1789-1793 create_object STORK
>   1795 #const ORANGEBUSH 1059
>   1797-1808 create_object ORANGEBUSH
>   1810 #const ACCACIASTUMP 1063
>   1812-1820 create_object ACCACIASTUMP for every player
>   1821-1829 create_object ACCACIASTUMP for every player
>   1831-1840 create_object ACCACIASTUMP
>   1842 #const AFROBOULDER_A 1048
>   1843 #const AFROBOULDER_B 1049
>   1844 #const AFROBOULDER_C 1050
>   1845 #const AFROBUSH 1053
>   1863-1870 create_object DORADO
>   1872-1878 create_object SHORE_FISH
>   1879-1888 if ANTIQUITY_MODE: OYSTERS
>   1890-1898 create_object AFROBOULDER_A
>   1900-1908 create_object AFROBOULDER_B
>   1910-1918 create_object AFROBOULDER_C
> 1922-1931 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 1932-1942 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: GNRELEV_LAY_D, GNRELEV_INTENSITY_H, GNRELEV_HEIGHT02, LAYER_D = 41, AFROBUSH = 1053, AFROBOULDER_C = 1050, AFROBOULDER_B = 1049, AFROBOULDER_A = 1048, ACCACIASTUMP = 1063, ORANGEBUSH = 1059, STORK = 1028, ELEPHANT = 1301, OSTRICH = 1026, ZEBRA = 1019, GOATEE = 1060, WMASK_NOSEASONS.
>
> Lines 1492 to 1499:
> ```rms
> create_object TRANSPORT_SHIP
> {
>   set_place_for_every_player
>   number_of_objects    1
>   min_distance_to_players    5
>   max_distance_to_players    60
>   find_closest
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** What stands after `if EMPIRE_WARS` counts in that mode, and what stands after `else` in all other games. They stay as they were. `temp_min_distance_group_placement` keeps the groups of one block apart.

Instead of lines 1492 to 1499:
```rms
if EMPIRE_WARS

create_object TRANSPORT_SHIP
{
  set_place_for_every_player
  number_of_objects    3
  min_distance_to_players    5
  max_distance_to_players    60
  find_closest
  temp_min_distance_group_placement 3
}

else

create_object TRANSPORT_SHIP
{
  set_place_for_every_player
  number_of_objects    1
  min_distance_to_players    5
  max_distance_to_players    60
  find_closest
}

endif
```

---

[Next page](grow_v1_05.md)
