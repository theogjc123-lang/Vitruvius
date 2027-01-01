# For the next class: a finished map grows, piece by piece, page 20 of 34

### 405

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Look at `if TINY_MAP / else: 4, 7`. We also want to play this on Tiny and on the largest maps. Let the numbers follow the size.
>
> The script has 18,538 characters in 900 lines. What stands where:
> 2-8 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 9-23 <LAND_GENERATION>: 1 blocks, 0 `if`
> 24-114 <TERRAIN_GENERATION>: 7 blocks, 0 `if`
> 115-125 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>   116-123 create_elevation 7
> 126-145 <CLIFF_GENERATION>: 0 blocks, 1 `if`
> 146-900 <OBJECTS_GENERATION>: 26 blocks, 28 `if`
>
> Names that exist: FOREST__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 116 to 123:
> ```rms
> create_elevation        7
>   {
>     base_terrain        GRASS
>     number_of_clumps      15
>     number_of_tiles        3000
>     set_scale_by_groups
>     set_scale_by_size
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 116 to 123:
```rms
if TINY_MAP
  create_elevation        4
  {
    base_terrain        GRASS
    number_of_clumps      10
    number_of_tiles        2000
    set_scale_by_groups
    set_scale_by_size
  }
else
  create_elevation        7
  {
    base_terrain        GRASS
    number_of_clumps      15
    number_of_tiles        3000
    set_scale_by_groups
    set_scale_by_size
  }
endif
```

---

### 406

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add some birds, only for beauty. I think of this: hawk: 1.
>
> The script has 15,735 characters in 665 lines. What stands where:
> 1-10 before the first section: 0 blocks, 0 `if`
> 11-17 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 18-70 <LAND_GENERATION>: 1 blocks, 1 `if`
> 71-176 <TERRAIN_GENERATION>: 21 blocks, 0 `if`
> 177-665 <OBJECTS_GENERATION>: 34 blocks, 2 `if`
>   180-183 create_object TOWN_CENTER for every player
>   184-190 create_object VILLAGER for every player
>   192-200 create_object BLANKOBJECT for every player
>   202-210 create_object BLANKOBJECT for every player
>   212-221 create_object ONGRID_PLACEHOLDER for every player
>   223-232 create_object TERRAIN_BLOCKER for every player
>   234-241 create_object WALL for every player
>   243-251 create_object STUMP_TEMP for every player
>   252-260 create_object STUMP_TEMP for every player
>   262-268 create_object SCOUT for every player
>   270-292 if REGICIDE: KING, VILLAGER, CASTLE
>   294-315 if LUDIKRIS_MAP / else: RELIC
>   318-330 create_object FORAGE for every player
>   333-346 create_object GOLD for every player
>   349-363 create_object GOLD for every player
>   366-381 create_object GOLD for every player
>   384-400 create_object STONE for every player
>   403-420 create_object STONE for every player
>   423-431 create_object SHEEP for every player
>   434-445 create_object SHEEP for every player
>   447-457 create_object BOAR for every player
>   459-475 create_object DEER for every player
>   478-486 create_object OAKTREE for every player
>   487-495 create_object OAKTREE for every player
>   497-505 create_object OAKTREE for every player
>   507-515 create_object OAKTREE for every player
>   520-530 create_object FORAGE
>   533-570 create_object GOLD
>   573-610 create_object STONE
>   612-621 create_object WOLF
>   623-637 create_object WOLF
>   639-645 create_object OAKTREE
>   647-652 create_object OAKTREE
>   654-657 create_object DLC_STORK
>   658-661 create_object DLC_VULTURE
>   662-665 create_object FALCON
>
> Names that exist: TOO_MANY_PLAYERS, FALCON = 1056, STUMP_TEMP = 415, BLANKOBJECT = 647, TERRAIN_BLOCKER = 1613, ONGRID_PLACEHOLDER = 278, UNDERBRUSH = 71.
>
> Actor areas that are taken: 1 (BLANKOBJECT), 2 (BLANKOBJECT), 3 (TERRAIN_BLOCKER), 11 (FORAGE), 2001 (GOLD), 2002 (GOLD), 2003 (GOLD), 2004 (STONE), 2005 (STONE).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_scaling_to_map_size` makes the number grow with the map.

After line 653:
```rms
create_object HAWK {
   number_of_objects 1
   set_scaling_to_map_size
}
```

---

### 407

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The ground looks painted with one brush. Mix it.
>
> The script has 17,769 characters in 886 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-48 <LAND_GENERATION>: 0 blocks, 2 `if`
> 49-105 <TERRAIN_GENERATION>: 0 blocks, 4 `if`
>   50-61 if SPRING: FOREST
>   63-74 if AUTUMN: FOREST
>   76-87 if SUMMER: FOREST
>   89-100 if WINTER: SNOW_FOREST
>   102 #define STANDARD_RESOURCES #define TEAM_RANDOM
> 106-886 <OBJECTS_GENERATION>: 24 blocks, 30 `if`
>
> Names that exist: AUTUMN, SUMMER, SPRING, WINTER, FOREST__, SNOWPINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

After line 101:
```rms
if AUTUMN
create_terrain LEAVES
{
  base_terrain GRASS2
  land_percent 10
  number_of_clumps 90
  set_scale_by_groups
}
endif

if SPRING
create_terrain WATER
{
  base_terrain ICE
  land_percent 25
  spacing_to_other_terrain_types 3
}
elseif SUMMER
create_terrain SHALLOW
{
  base_terrain WATER
  land_percent 100
  number_of_clumps 10
}
else
create_terrain MED_WATER
{
  base_terrain WATER
  land_percent 25
  spacing_to_other_terrain_types 3
}
endif

if SUMMER
create_terrain WATER
{
base_terrain SHALLOW
land_percent 2
number_of_clumps 30
set_scale_by_groups
}
endif

if WINTER
create_terrain WATER
{
base_terrain ICE
land_percent 1
number_of_clumps 30
set_scale_by_groups
}
endif
```

---

### 408

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Look at `if MAPSIZE_MASSIVE / MAPSIZE_ENORMOUS / MAPSIZE_COLOSSAL / MAPSIZE_INCREDIBLE / MAPSIZE_MONSTROUS / ...`. Make this fit for every map size.
>
> The script has 81,722 characters in 2,187 lines. What stands where:
> 1-273 before the first section: 0 blocks, 1 `if`
>   12 #const MAPSCALE_MODIFIER 1
>   14 #include_drs includes/scaling.inc
>   21 #define COLLAPSE
>   25-31 dice: AFROTROPICAL_TROPICAL, NEOTROPICAL_TROPICAL, INDOMALAYAN_TROPICAL, PALAEARCTIC_ASIA_TEMPERATE, PALAEARCTIC_EUROPE_TEMPERATE
>   41 #define NOMAD_TREATY
>   46 #define OVERWRITES
>   47-48 if OVERWRITES
>   50 #define MAP_CONSTANTS
>   51 if MAP_CONSTANTS
>     52 if AFROTROPICAL_TROPICAL
>       53 #const STRAGGLER_SPAWN 1051
>       54 #const STRAGGLER_NEUTRAL 1052
>       56 #const BEACH_TERRAIN 2
>       58 #const SPAWN_TERRAIN 42
>       59 #const SPAWN_BLEND 76
>       60 #const SPAWN_FADE 6
>       62 #const BASE_FOREST 49
>       63 #const BASE_EDGE 6
>       64 #const BASE_TERRAIN 41
>       65 #const BASE_BLEND_A 7
>       66 #const BASE_BLEND_B 29
>       67 #const BASE_BLEND_C 31
>       68 #const BASE_BLEND_D 6
>       70 #const MIDDLE_FOREST 48
>       71 #const MIDDLE_EDGE 6
>       72 #const MIDDLE_TERRAIN 76
>       73 #const MIDDLE_BLEND_A 102
>       74 #const MIDDLE_BLEND_B 41
>       75 #const MIDDLE_BLEND_C 6
>       76 #const MIDDLE_BLEND_D 6
>       77 #const MIDDLE_BLEND_E 3
>       78 #const MIDDLE_BLEND_F 6
>       79 #const MIDDLE_BLEND_G 3
>       81 #const CIRCLE_TERRAIN 48
>       82 #const CIRCLE_TERRAIN_VARIATION 48
>       83 #const CIRCLE_TERRAIN_EDGE 89
>       85 #const MARKET_TERRAIN 24
>       87 #const GOLD_SECONDARY_TERRAIN 76
>       88 #const GOLD_TERTIARY_TERRAIN 41
>       89 #const GOLD_ADDITIONAL_TERRAIN 41
>       90 #const STONE_SECONDARY_TERRAIN 76
>       91 #const STONE_ADDITIONAL_TERRAIN 41
>       92 #const PREDATOR_TERRAIN 41
>       93 #const STRAGGLER_TERRAIN 41
>       94 #const RELIC_TERRAIN 41
>   ... more ...
> 274-290 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 291-507 <LAND_GENERATION>: 130 blocks, 2 `if`
> 508-544 <ELEVATION_GENERATION>: 3 blocks, 0 `if`
> 545-548 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 549-1484 <TERRAIN_GENERATION>: 108 blocks, 0 `if`
> 1485-2187 <OBJECTS_GENERATION>: 16 blocks, 13 `if`
>
> Names that exist: MAPSCALE_MODIFIER = 1, AESTHETICS, LIMITED_LUMBER_CAMPS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_TYPE_UNRESTRICTED, STRAGGLER_GROUPS = 16, LUREABLE_SPACING = 12, LUREABLE_DISTANCE = 12, HUNTABLE_SMALL_CAA_A = 7000, HUNTABLE_CAA_A = 7000, HUNTABLE_SMALL_DISTANCE = 12, HUNTABLE_SMALL_GROUPS = 1, HUNTABLE_SMALL_COUNT = 8, HUNTABLE_DISTANCE = 12, HUNTABLE_GROUPS = 1.
>
> Actor areas that are taken: 7000 (PLACEHOLDER_GENERIC), 7001 (PLACEHOLDER_GENERIC), 1000 (FORAGE_BUSH), 11000 (PLACEHOLDER_GENERIC), 1045 (HUNTABLE_B), 1500 (RELIC), 8000 (PAGODA_B), 8001 (RUGS), 8002 (BARRELS), 8004 (PLANT_WEEDS), 8003 (ROCK), 0 (STUMP).
>
> Lines 12 to 12:
> ```rms
> #const MAPSCALE_MODIFIER 1
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 12 to 12:
```rms
if MAPSIZE_MASSIVE
  #const MAPSCALE_MODIFIER 0.9592 /* 265 */
elseif MAPSIZE_ENORMOUS
  #const MAPSCALE_MODIFIER 0.908 /* 272 */
elseif MAPSIZE_COLOSSAL
  #const MAPSCALE_MODIFIER 0.8793 /* 281 */
elseif MAPSIZE_INCREDIBLE
  #const MAPSCALE_MODIFIER 0.8139 /* 293 */
elseif MAPSIZE_MONSTROUS
  #const MAPSCALE_MODIFIER 0.7555 /* 302 */
elseif MAPSIZE_LUDICROUS
  #const MAPSCALE_MODIFIER 0.6667 /* 320 */
else
  #const MAPSCALE_MODIFIER 1
endif
```

---

### 409

> **They ask:** The herds are missing. Add them for every player.
>
> > *[Map of 8,547 characters, whole in the lesson itself.]*

**Vitruvius:** After the block `create_object RELIC`, put this in:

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

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

> **They ask:** Good. Add hunting for each player.

**Vitruvius:** After the `endif` of `if GIGANTIC_MAP`, put this in:

```rms
create_object DEER
{
  set_place_for_every_player
  number_of_objects          5
  number_of_groups           1
  set_loose_grouping
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_group_placement  10
  max_distance_to_other_zones   7
  min_distance_to_players       40
  max_distance_to_players       50
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

> **They ask:** Thank you. Next: Add woods. I think of this: palm desert, 7 percent in 9 clumps; palm desert, 1 percent in 8 clumps.

**Vitruvius:** Right below the line `<TERRAIN_GENERATION>`, put this in:

```rms
/* PRIMARY FOREST */
create_terrain PALM_DESERT
{
  base_terrain                   DESERT
  spacing_to_other_terrain_types 8
  land_percent                   7
  number_of_clumps               9
  set_avoid_player_start_areas
  set_scale_by_groups
}

/* PRIMARY FOREST */
create_terrain PALM_DESERT
{
  base_terrain                   DIRT
  spacing_to_other_terrain_types 1
  land_percent                   1
  number_of_clumps               8
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`. `set_avoid_player_start_areas` keeps it away from the towns.

> **They ask:** Now this: Every builder needs a little wood at hand. Add single trees.

**Vitruvius:** After the second block `create_object DEER`, put this in:

```rms
create_object PALMTREE
{
    number_of_objects             3
    set_gaia_object_only
    set_place_for_every_player
    min_distance_to_players       6
   max_distance_to_players       8
    min_distance_group_placement  2
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

> **They ask:** That is all. Give me the whole map now, please.

**Vitruvius:** Here it is, with the herds of the players, game near every town, the woods and loose trees in their places:

> *[Map of 10,211 characters, whole in the lesson itself.]*

I have read it, not played it. Make it a few times and look at it before you show it to friends.

---

### 410

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: There is too little forest. Add more. I think of this: outside forest.
>
> The script has 112,218 characters in 1,293 lines. What stands where:
> 1-74 before the first section: 0 blocks, 2 `if`
> 75-91 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 92-468 <LAND_GENERATION>: 262 blocks, 1 `if`
> 469-472 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 473-863 <TERRAIN_GENERATION>: 72 blocks, 13 `if`
>   474 #include_drs includes/colour.inc
>   475 color_correction COLOUR_MOOD
>   477-497 if MAPSIZE_ABOVE_MONSTROUS: PLACEHOLDER_TERRAIN_A, OUTSIDE_FOREST, SPAWN_TERRAIN
>   499-507 if MAPSIZE_ABOVE_INCREDIBLE: PLACEHOLDER_TERRAIN_A, OUTSIDE_FOREST, SPAWN_TERRAIN
>   509-521 if MAPSIZE_ABOVE_COLOSSAL: PLACEHOLDER_TERRAIN_A, OUTSIDE_FOREST, SPAWN_TERRAIN
>   523-527 if MAPSIZE_ABOVE_ENORMOUS: PLACEHOLDER_TERRAIN_A, OUTSIDE_FOREST, SPAWN_TERRAIN
>   529-537 if MAPSIZE_ABOVE_MASSIVE: PLACEHOLDER_TERRAIN_A, OUTSIDE_FOREST, SPAWN_TERRAIN
>   539-543 if MAPSIZE_ABOVE_GIANT: PLACEHOLDER_TERRAIN_A, OUTSIDE_FOREST, SPAWN_TERRAIN
>   545-549 if MAPSIZE_ABOVE_HUGE: PLACEHOLDER_TERRAIN_A, OUTSIDE_FOREST, SPAWN_TERRAIN
>   551-555 if MAPSIZE_ABOVE_LARGE: PLACEHOLDER_TERRAIN_A, OUTSIDE_FOREST, SPAWN_TERRAIN
>   557-561 if MAPSIZE_ABOVE_NORMAL: PLACEHOLDER_TERRAIN_A, OUTSIDE_FOREST, SPAWN_TERRAIN
>   563-571 if MAPSIZE_ABOVE_MEDIUM: PLACEHOLDER_TERRAIN_A, OUTSIDE_FOREST, SPAWN_TERRAIN
>   573-581 if MAPSIZE_ABOVE_SMALL: PLACEHOLDER_TERRAIN_A, OUTSIDE_FOREST, SPAWN_TERRAIN
>   583-587 if MAPSIZE_ABOVE_TINY: PLACEHOLDER_TERRAIN_A, OUTSIDE_FOREST, SPAWN_TERRAIN
>   589-601 if MAPSIZE_ABOVE_MINI: PLACEHOLDER_TERRAIN_A, OUTSIDE_FOREST, SPAWN_TERRAIN
>   603 create_terrain PLACEHOLDER_TERRAIN_A
>   604 create_terrain OUTSIDE_FOREST
>   605 create_terrain SPAWN_TERRAIN
>   607 create_terrain PLACEHOLDER_TERRAIN_A
>   608 create_terrain OUTSIDE_FOREST
>   609 create_terrain SPAWN_TERRAIN
>   611 create_terrain PLACEHOLDER_TERRAIN_A
>   612 create_terrain SPAWN_TERRAIN
>   614 create_terrain SPAWN_TERRAIN
>   615 create_terrain SPAWN_TERRAIN
>   616 create_terrain SPAWN_TERRAIN
>   617 create_terrain SPAWN_TERRAIN
>   618 create_terrain SPAWN_TERRAIN
>   619 create_terrain SPAWN_TERRAIN
>   620 create_terrain SPAWN_TERRAIN
>   621 create_terrain SPAWN_TERRAIN
>   622 create_terrain SPAWN_TERRAIN
>   623 create_terrain SPAWN_TERRAIN
>   624 create_terrain SPAWN_TERRAIN
>   625 create_terrain SPAWN_TERRAIN
>   626 create_terrain SPAWN_TERRAIN
>   627 create_terrain SPAWN_TERRAIN
>   628 create_terrain SPAWN_TERRAIN
>   629 create_terrain SPAWN_TERRAIN
>   630 create_terrain SPAWN_TERRAIN
>   631 create_terrain SPAWN_TERRAIN
>   632 create_terrain SPAWN_TERRAIN
>   633 create_terrain SPAWN_TERRAIN
>   634 create_terrain SPAWN_TERRAIN
>   635 create_terrain SPAWN_TERRAIN
>   ... more ...
> 864-1000 <CONNECTION_GENERATION>: 8 blocks, 0 `if`
> 1001-1293 <OBJECTS_GENERATION>: 8 blocks, 5 `if`
>
> Names that exist: OUTSIDE_FOREST = 19, SPAWN_TERRAIN = 76, AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_TYPE_BALANCED, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 0, PREDATOR_GROUPS = 0, LUREABLE_ADDITIONAL_FOREST_DISTANCE = 2, LUREABLE_ADDITIONAL_DISTANCE = 38, LUREABLE_ADDITIONAL_GROUPS = 2, LUREABLE_ADDITIONAL_COUNT = 1, HUNTABLE_DISTANCE = 24, HUNTABLE_SMALL_DISTANCE = 18, HUNTABLE_SMALL_GROUPS = 1.
>
> Actor areas that are taken: 1200 (PLACEHOLDER_GENERIC_TILE), 1210 (OYSTERS), 8000 (STUMP), 8001 (PLACEHOLDER_HYBRID_TILE).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`. `set_avoid_player_start_areas` keeps it away from the towns.

After line 611:
```rms
  create_terrain OUTSIDE_FOREST { base_terrain SPAWN_TERRAIN number_of_tiles (178 * MAPSCALE_SIDE) number_of_clumps (12 * MAPSCALE_SIDE) set_avoid_player_start_areas 20 }
```

---

### 411

> **They ask:** The open ground is too bare. Scatter single trees.
>
> > *[Map of 5,313 characters, whole in the lesson itself.]*

**Vitruvius:** Right below the line `<OBJECTS_GENERATION>`, put this in:

```rms
create_object SNOWPINETREE
{
number_of_objects 2
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 4
max_distance_to_players 5
min_distance_group_placement 2
}

create_object SNOWPINETREE
{
number_of_objects 3
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 6
max_distance_to_players 8
min_distance_group_placement 2
}

create_object SNOWPINETREE
{
number_of_objects 30
set_gaia_object_only
set_scaling_to_map_size
min_distance_to_players 8
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player. I have read it, not played it.

---

### 412

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Reward good scouting with animals out on the map.
>
> The script has 34,404 characters in 1,850 lines. What stands where:
> 2-7 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 8-154 <LAND_GENERATION>: 7 blocks, 0 `if`
> 155-665 <TERRAIN_GENERATION>: 38 blocks, 0 `if`
> 666-1850 <OBJECTS_GENERATION>: 73 blocks, 16 `if`
>   ... more ...
>   1031-1040 create_object GOLD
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
>   1287-1298 create_object DEER
>   1300-1311 create_object GOLD
>   1313-1324 create_object STONE
>   1326-1337 create_object FORAGE
>   1338-1343 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE, AVIAN_SQUAD_FOUR
>   1345 #const STORMY_DOG 862
>   1346-1370 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / AVIAN_SQUAD_FOUR: HAWK, MACAW, STORMY_DOG
>   1372-1378 create_object DORADO
>   1379-1385 create_object TUNA
>   1386-1392 create_object SNAPPER
>   1393-1410 dice: 2 chances
>   1412-1418 create_object SHORE_FISH
>   1419-1425 dice: CAPTAINFINGRAND, CAPTAINFINGOOD, CAPTAINFINDECENT, CAPTAINFINBAD, CAPTAINFINOUCH
>   1427-1445 create_object DORADO
>   1446-1464 create_object TUNA
>   1465-1483 create_object SNAPPER
>   1484-1525 dice: 2 chances
>   1527-1533 create_object SHORE_FISH
>   1534-1539 create_object RELIC
>   1540-1543 dice: AMERICANSTYLE, EUROPEANSTYLE
>   1545-1553 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE and 1 more
>   1555-1557 if SPLITNOMAD / STANDARD_RESOURCES
>   1559-1574 if DEATH_MATCH / else
>   ... more ...
>
> Names that exist: APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP, STONELIKESHIT.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_scaling_to_map_size` makes the number grow with the map.

After line 1285:
```rms
create_object TURKEY
{
   number_of_groups 7
   number_of_objects 4
   group_variance 2
   set_gaia_object_only
   set_scaling_to_map_size
   min_distance_group_placement 8
   min_distance_to_players 25
   terrain_to_place_on GRASS2
}
```

---

### 413

> **They ask:** There should be mines outside the towns, for the later game.
>
> > *[Map of 5,085 characters, whole in the lesson itself.]*

**Vitruvius:** After the block `create_object STONE`, put this in:

```rms
create_object GOLD
{
number_of_objects 12
number_of_groups 1
set_tight_grouping
set_gaia_object_only
terrain_to_place_on DESERT
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. I have read it, not played it.

---

### 414

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: I am tired of always the same ground. Let it change from game to game.
>
> The script has 23,114 characters in 978 lines. What stands where:
> 1-90 before the first section: 0 blocks, 3 `if`
>   2 #const GRASS_OTHER 16
>   3 #const UNDERBRUSH 71
>   4 #const FALCON 1056
>   6 #const BASE_FOREST 19 #const STRAGGLER_A 350
>   7 #const FOREST_PATCH 18 #const STRAGGLER_B 348
>   8 #const LAND_BASE_TILE 0
>   9 #const PRIMARY_LAND_PATCH 9
>   10 #const SECONDARY_LAND_PATCH 3
>   11 #const TERTIARY_LAND_PATCH 0
>   13-57 if 2_PLAYER_GAME / 4_PLAYER_GAME / 5_PLAYER_GAME / 6_PLAYER_GAME / 7_PLAYER_GAME / ...
>   60-78 if 1v1 / else
>   81-88 if 2_TEAM_GAME
> 91-102 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 103-474 <LAND_GENERATION>: 21 blocks, 1 `if`
> 475-545 <TERRAIN_GENERATION>: 11 blocks, 0 `if`
> 546-557 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 558-978 <OBJECTS_GENERATION>: 29 blocks, 2 `if`
>
> Names that exist: TERTIARY_LAND_PATCH = 0, SECONDARY_LAND_PATCH = 3, PRIMARY_LAND_PATCH = 9, LAND_BASE_TILE = 0, STRAGGLER_B = 348, FOREST_PATCH = 18, STRAGGLER_A = 350, BASE_FOREST = 19, USE_RANDOM_PLACEMENT, Team2_first, Team1_first, Left-Right, Up-Down, UpLeft-LowRight, LowLeft-UpRight, 4v3or4v4.
>
> Actor areas that are taken: 11 (FORAGE), 2001 (GOLD), 2002 (GOLD), 2003 (GOLD), 2004 (STONE), 2005 (STONE).
>
> Lines 6 to 11:
> ```rms
> #const BASE_FOREST 19  /* pine */  #const STRAGGLER_A 350
>   #const FOREST_PATCH 18  /* bamboo */  #const STRAGGLER_B 348
>   #const LAND_BASE_TILE 0  /* grass */
>   #const PRIMARY_LAND_PATCH 9 /* grass 3 */
>   #const SECONDARY_LAND_PATCH 3 /* dirt 3 */
>   #const TERTIARY_LAND_PATCH 0
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The dice are thrown once, at the top. Every place below asks for the same name, so the ground and the woods always belong together.

After line 0:
```rms
start_random
  percent_chance 20
  #define ASIAN_MAP
  percent_chance 20
  #define ALPINE_MAP
end_random
```

Instead of lines 6 to 11:
```rms
if ALPINE_MAP
  #const BASE_FOREST 19  /* pine */  #const STRAGGLER_A 350
  #const FOREST_PATCH 19  /* pine */  #const STRAGGLER_B 350
  #const LAND_BASE_TILE 0  /* grass */
  #const PRIMARY_LAND_PATCH 9 /* grass 3 */
  #const SECONDARY_LAND_PATCH 3 /* dirt 3 */
  #const TERTIARY_LAND_PATCH 0 /* grass */
elseif ASIAN_MAP
  #const BASE_FOREST 19  /* pine */  #const STRAGGLER_A 350
  #const FOREST_PATCH 18  /* bamboo */  #const STRAGGLER_B 348
  #const LAND_BASE_TILE 0  /* grass */
  #const PRIMARY_LAND_PATCH 9 /* grass 3 */
  #const SECONDARY_LAND_PATCH 3 /* dirt 3 */
  #const TERTIARY_LAND_PATCH 0 /* grass */
else
  #const BASE_FOREST 10  /* oak */  #const STRAGGLER_A 349
  #const FOREST_PATCH 10  /* oak */  #const STRAGGLER_B 349
  #const LAND_BASE_TILE 9  /* grass 3 */
  #const PRIMARY_LAND_PATCH 6 /* dirt */
  #const SECONDARY_LAND_PATCH 9 /* grass 3 */
  #const TERTIARY_LAND_PATCH 3 /* dirt 3 */
endif
```

---

### 415

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: It is made for one number of players only. Make it fit for the others.
>
> The script has 27,109 characters in 1,593 lines. What stands where:
> 1-6 before the first section: 0 blocks, 0 `if`
> 7-22 <PLAYER_SETUP>: 0 blocks, 2 `if`
>   10-12 if LUDIKRIS_MAP
>   14-18 if PACIFIC_SET_ISLANDS / else
>   20 ai_info_map_type MIGRATION 0 0 0
>   21 #include_drs thebr_setup.inc
> 23-444 <LAND_GENERATION>: 25 blocks, 0 `if`
> 445-1218 <TERRAIN_GENERATION>: 75 blocks, 0 `if`
> 1219-1532 <OBJECTS_GENERATION>: 4 blocks, 9 `if`
> 1533-1593 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: LAYER_L = 60, PACIFICHUT = 1088, LAYER_D = 60, GNR_STARTGS_0WBLOCK, GNR_STARTSTONE4M, GNR_STARTGOLD4M, GNR_STARTINGSTONE, GNR_STARTINGGOLD, GNR_LUREDIST_SCL, GNR_CLASSICLURES_ONE, GNR_GIVELURES, GNR_HERD2_B, GNR_GIVEHERD_B, GNR_HERD6_A, GNR_GIVEHERD_A, FISH_A = 455.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the numbers of players in order and takes the first that is true. For four players nothing changes.

After line 8:
```rms
if  2_PLAYER_GAME

  if TINY_MAP

  #define PACIFIC_SET_ISLANDS
  behavior_version 1

  else
  endif

else
endif
```

---

### 416

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make this fit for every map size.
>
> The script has 196,849 characters in 6,930 lines. What stands where:
> 1-1920 before the first section: 0 blocks, 75 `if`
> 1921-2241 <PLAYER_SETUP>: 0 blocks, 7 `if`
> 2242-2295 <LAND_GENERATION>: 3 blocks, 0 `if`
> 2296-2326 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 2327-2340 <CLIFF_GENERATION>: 0 blocks, 1 `if`
>   2328-2339 if ENABLE_CLIFFS / else
> 2341-3063 <TERRAIN_GENERATION>: 79 blocks, 1 `if`
> 3064-6930 <OBJECTS_GENERATION>: 126 blocks, 69 `if`
>
> Names that exist: AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF, SYMBIOSIS_D, SYMBIOSIS_C.
>
> Actor areas that are taken: 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1300 (HOUSE), 1310 (BARRACKS), 1320 (BLACKSMITH), 502 (TREE_PALM), 503 (BOULDER_A), 504 (PH_WATER_ON), 505 (PH_COMPOSITE_ON), 101 (RELIC).
>
> Lines 2328 to 2339:
> ```rms
> if ENABLE_CLIFFS
>       min_number_of_cliffs 8
>       max_number_of_cliffs 14
>
>     min_length_of_cliff 4
>     max_length_of_cliff 6
>     cliff_curliness 10
>     min_distance_cliffs 2
> else
>     min_number_of_cliffs 0
>     max_number_of_cliffs 0
> endif
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 2328 to 2339:
```rms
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

### 417

> **They ask:** Put some wolves or other beasts into the field. Give me the whole map.
>
> > *[Map of 6,938 characters, whole in the lesson itself.]*

**Vitruvius:** > *[Map of 7,160 characters, whole in the lesson itself.]*

Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart. The rest is as it was. I have read it, not played it.

---

### 418

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: A lone scout should be in danger. Add predators.
>
> The script has 15,126 characters in 650 lines. What stands where:
> 1-8 before the first section: 0 blocks, 0 `if`
> 9-14 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 15-42 <LAND_GENERATION>: 2 blocks, 0 `if`
> 43-61 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 62-225 <TERRAIN_GENERATION>: 19 blocks, 0 `if`
> 226-650 <OBJECTS_GENERATION>: 28 blocks, 2 `if`
>   229 #const SMOKE 1308
>   230 #const METEOR 1323
>   231 #const FLAME1 1333
>   232 #const FLAME2 1334
>   233 #const FLAME3 1335
>   234 #const FLAME4 1336
>   236-240 create_object METEOR
>   242-246 create_object SEA_ROCKS_1
>   247-251 create_object SEA_ROCKS_1
>   252-256 create_object SEA_ROCKS_2
>   258-274 create_object SMOKE
>   276-281 create_object FLAME4
>   282-287 create_object FLAME3
>   288-293 create_object FLAME2
>   294-299 create_object FLAME1
>   303-306 create_object TOWN_CENTER for every player
>   317-323 create_object VILLAGER for every player
>   325-331 create_object SCOUT for every player
>   333-356 if REGICIDE: KING, VILLAGER, CASTLE
>   358-383 create_object RELIC
>   386-397 create_object FORAGE for every player
>   400-408 create_object DLC_DEADTREE for every player
>   409-417 create_object DLC_DEADTREE for every player
>   420-436 create_object GOLD
>   439-452 create_object GOLD for every player
>   455-468 create_object GOLD for every player
>   471-484 create_object STONE for every player
>   487-506 create_object STONE for every player
>   509-517 create_object DLC_PIG for every player
>   518-542 create_object DLC_GOAT for every player
>   544-572 create_object DLC_IBEX for every player
>   574-582 create_object BOAR for every player
>   585-599 if LUDIKRIS_MAP: GOLD
>   602-630 create_object STONE
>   634-644 create_object DLC_DEADTREE
>   647-650 create_object DLC_VULTURE
>
> Names that exist: FLAME4 = 1336, FLAME3 = 1335, FLAME2 = 1334, FLAME1 = 1333, METEOR = 1323, SMOKE = 1308, ROCK_WET = 82, GRAVEL_DRY = 70, GRAVEL_WET = 81, GRASS_CLIFFS = 16.
>
> Actor areas that are taken: 666 (SMOKE).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 631:
```rms
create_object WOLF {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  start_random
    percent_chance 33
      min_distance_to_players 30
      max_distance_to_players 33
    percent_chance 33
      min_distance_to_players 34
      max_distance_to_players 37
    percent_chance 34
      min_distance_to_players 37
      max_distance_to_players 40
  end_random
  set_circular_placement
  temp_min_distance_group_placement 15
  avoid_forest_zone 2
}

/* scattered wolves */
create_object WOLF {
  number_of_groups 9999
  set_loose_grouping
  start_random
    percent_chance 75  number_of_objects 1
    percent_chance 25  number_of_objects 2
  end_random
  set_gaia_object_only
  min_distance_group_placement 1
  temp_min_distance_group_placement 60
  avoid_forest_zone 2
  min_distance_to_players 40
  set_circular_placement
}
```

---

### 419

> **They ask:** A lone scout should be in danger. Add predators.
>
> > *[Map of 8,579 characters, whole in the lesson itself.]*

**Vitruvius:** After the `endif` of `if GIGANTIC_MAP`, put this in:

```rms
/* WOLF */
if PREDATORS
  create_object WOLF
  {
    number_of_objects          2
    set_gaia_object_only
    set_place_for_every_player
    min_distance_group_placement 12
    min_distance_to_players    30
    max_distance_to_players    40
  }
endif
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

> **They ask:** Thank you. Next: The open ground is too bare. Scatter single trees.

**Vitruvius:** After the `endif` of `if PREDATORS`, put this in:

```rms
if DESERTFOREST
  create_object PALMTREE
  {
    terrain_to_place_on        DIRT
    number_of_objects          20
    set_gaia_object_only
    set_scaling_to_map_size
    min_distance_to_players    10
  }
endif
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_scaling_to_map_size` makes the number grow with the map.

> **They ask:** That works. Add hunting for each player. I think of this: deer: 4 for every player, at least 14 tiles from the players; boar: 1 for every player, at least 16 tiles from the players; boar: 1 for every player, at least 16 tiles from the players.

**Vitruvius:** After the `endif` of `if REGICIDE`, put this in:

```rms
create_object DEER
{
  number_of_objects 4
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 30
}

create_object BOAR
{
  number_of_objects 1
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 16
  max_distance_to_players 22
}

create_object BOAR
{
  number_of_objects 1
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 16
  max_distance_to_players 22
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

> **They ask:** Thank you. Next: The herds are missing. Add them for every player. I think of this: sheep: 4 for every player, at least 9 tiles from the players; sheep: 2 for every player, at least 12 tiles from the players; sheep: 2 for every player, at least 12 tiles from the players.

**Vitruvius:** After the `endif` of `if REGICIDE`, put this in:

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

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

> **They ask:** That is all. Give me the whole map now, please.

**Vitruvius:** Here it is, with the wild beasts, loose trees, game near every town and the herds of the players in their places:

> *[Map of 10,252 characters, whole in the lesson itself.]*

I have read it, not played it. Make it a few times and look at it before you show it to friends.

---

### 420

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Look at `create_elevation 5`. On Medium it is right, but it does not change with the size of the map. Mend that.
>
> The script has 26,136 characters in 956 lines. What stands where:
> 1-25 before the first section: 0 blocks, 0 `if`
> 26-56 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 57-90 <LAND_GENERATION>: 5 blocks, 0 `if`
> 91-100 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>   93-98 create_elevation 5
> 101-195 <TERRAIN_GENERATION>: 10 blocks, 0 `if`
> 196-956 <OBJECTS_GENERATION>: 41 blocks, 12 `if`
>
> Names that exist: EQUALITY_C, EQUALITY_B, EQUALITY_A, EW_DEFAULT, EW_POST, EW_IMPERIAL, EW_CASTLE, EW_FEUDAL, EW_REVEALER = 851, EW_DARK, LUMBERJACK_MALE = 123, LUMBERJACK_FEMALE = 218, LAZY_VILLAGER = 1285, PH_PLAYER_OFF = 647, PH_NEUTRAL_OFF = 346, S_STRAGGLER = 1250.
>
> Actor areas that are taken: 1026 (ONGRID_PLACEHOLDER_2), 1030 (ONGRID_PLACEHOLDER_2), 1035 (ONGRID_PLACEHOLDER_2), 5100 (PH_NEUTRAL_OFF), 5101 (PH_NEUTRAL_OFF), 5103 (PH_NEUTRAL_OFF), 5104 (PH_NEUTRAL_OFF), 20 (HERDABLE_A), 1113 (HERDABLE_A), 21 (HERDABLE_B), 30 (LUREABLE_A), 2 (PH_PLAYER_OFF), 11 (S_STRAGGLER), 1300 (HOUSE), 6 (SHEEP), 10012 (GOLD).
>
> Lines 93 to 98:
> ```rms
> create_elevation 5 {
>   base_terrain GRASS2 number_of_tiles 7000
>   number_of_clumps 15
>   set_scale_by_groups
>   enable_balanced_elevation
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 93 to 98:
```rms
create_elevation 5 {
  base_terrain GRASS2
  if TINY_MAP number_of_tiles 3500
  elseif SMALL_MAP number_of_tiles 5200
  elseif MEDIUM_MAP number_of_tiles 7000
  elseif LARGE_MAP number_of_tiles 10000
  elseif HUGE_MAP number_of_tiles 12000
  elseif GIGANTIC_MAP number_of_tiles 14500
  elseif LUDIKRIS_MAP number_of_tiles 57500
  endif
  number_of_clumps 15
  set_scale_by_groups
  enable_balanced_elevation
}
```

---

### 421

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: I want more trees to cut, and walls of forest.
>
> The script has 21,813 characters in 808 lines. What stands where:
> 1-12 before the first section: 0 blocks, 0 `if`
> 13-21 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 22-108 <LAND_GENERATION>: 6 blocks, 0 `if`
> 109-128 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 129-219 <TERRAIN_GENERATION>: 39 blocks, 1 `if`
>   131 color_correction CC_DESERT
>   133 create_terrain DLC_DRYGRASS
>   134 create_terrain GRASS3
>   135 create_terrain DLC_RAINFOREST
>   136-138 if LUDIKRIS_MAP / else: DLC_WATER5
>   141 create_terrain PLACEHOLDER_1
>   142 create_terrain DESERT
>   143 create_terrain DESERT
>   146 create_terrain PLACEHOLDER_1
>   147 create_terrain PALM_DESERT
>   148 create_terrain DESERT
>   149 create_terrain DESERT
>   152 create_terrain PLACEHOLDER_1
>   153 create_terrain PALM_DESERT
>   154 create_terrain DESERT
>   155 create_terrain DESERT
>   158 create_terrain PLACEHOLDER_1
>   159 create_terrain PALM_DESERT
>   160 create_terrain DESERT
>   161 create_terrain DESERT
>   164 create_terrain PLACEHOLDER_1
>   165 create_terrain PALM_DESERT
>   166 create_terrain DESERT
>   167 create_terrain DESERT
>   170 create_terrain PLACEHOLDER_1
>   171 create_terrain PALM_DESERT
>   172 create_terrain DESERT
>   173 create_terrain DESERT
>   176 create_terrain PLACEHOLDER_1
>   177 create_terrain PALM_DESERT
>   178 create_terrain DESERT
>   179 create_terrain DESERT
>   182 create_terrain PLACEHOLDER_1
>   183 create_terrain PALM_DESERT
>   184 create_terrain DESERT
>   185 create_terrain DESERT
>   187 create_terrain DIRT
>   188 create_terrain DIRT
>   191-199 create_terrain SAND
>   200-208 create_terrain DLC_DESERTGRAVEL
>   209-217 create_terrain DLC_QUICKSAND
> 220-238 <CONNECTION_GENERATION>: 0 blocks, 1 `if`
> 239-808 <OBJECTS_GENERATION>: 37 blocks, 4 `if`
>
> Names that exist: PLACEHOLDER_1 = 16, DEATH_MATCH, BLANKOBJECT = 647, ONGRID_PLACEHOLDER_2 = 1613, FALCON = 1056, DRY_BUSH = 1365, REED_TREE = 1350, SAND = 79.
>
> Actor areas that are taken: 6009 (BLANKOBJECT), 6011 (BLANKOBJECT), 6013 (BLANKOBJECT), 6015 (BLANKOBJECT), 6017 (BLANKOBJECT), 6020 (BLANKOBJECT), 6023 (BLANKOBJECT), 14 (DLC_ORANGEBUSH), 12 (GOLD), 1212 (BLANKOBJECT), 61 (GOLD), 62 (GOLD), 63 (STONE), 65 (STONE), 6 (DLC_GOAT).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`. `set_avoid_player_start_areas` keeps it away from the towns.

After line 141:
```rms
create_terrain PALM_DESERT { base_terrain PLACEHOLDER_1 number_of_clumps 3 number_of_tiles 150 spacing_to_other_terrain_types 1 set_avoid_player_start_areas }
```

---

### 422

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add woods. I think of this: forest, 100 percent; forest, 100 percent; forest, 100 percent; forest, 100 percent.
>
> The script has 15,428 characters in 665 lines. What stands where:
> 1-10 before the first section: 0 blocks, 0 `if`
> 11-17 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 18-70 <LAND_GENERATION>: 1 blocks, 1 `if`
> 71-172 <TERRAIN_GENERATION>: 17 blocks, 0 `if`
>   74 create_terrain FOREST
>   75 create_terrain FOREST
>   76 create_terrain FOREST
>   77 create_terrain FOREST
>   78 create_terrain FOREST
>   79 create_terrain FOREST
>   81 create_terrain GRASS
>   84-91 create_terrain FOREST
>   94-101 create_terrain UNDERBRUSH
>   102-109 create_terrain UNDERBRUSH
>   111-118 create_terrain LEAVES
>   119-127 create_terrain LEAVES
>   129-136 create_terrain GRASS3
>   137-144 create_terrain GRASS3
>   146-153 create_terrain DIRT
>   155-162 create_terrain DIRT2
>   164-170 create_terrain DIRT3
> 173-665 <OBJECTS_GENERATION>: 35 blocks, 2 `if`
>
> Names that exist: TOO_MANY_PLAYERS, FALCON = 1056, STUMP_TEMP = 415, BLANKOBJECT = 647, TERRAIN_BLOCKER = 1613, ONGRID_PLACEHOLDER = 278, UNDERBRUSH = 71.
>
> Actor areas that are taken: 1 (BLANKOBJECT), 2 (BLANKOBJECT), 3 (TERRAIN_BLOCKER), 11 (FORAGE), 2001 (GOLD), 2002 (GOLD), 2003 (GOLD), 2004 (STONE), 2005 (STONE).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`. `set_avoid_player_start_areas` keeps it away from the towns.

After line 79:
```rms
create_terrain FOREST { base_terrain LEAVES land_percent 100 set_avoid_player_start_areas 23 }
create_terrain FOREST { base_terrain LEAVES land_percent 100 set_avoid_player_start_areas 23 }
create_terrain FOREST { base_terrain LEAVES land_percent 100 set_avoid_player_start_areas 23 }
create_terrain FOREST { base_terrain LEAVES land_percent 100 set_avoid_player_start_areas 23 }
```

---

### 423

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: I want more trees to cut, and walls of forest. I think of this: pine forest, 16 percent in 11 clumps.
>
> The script has 15,720 characters in 748 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-41 <LAND_GENERATION>: 2 blocks, 1 `if`
> 42-62 <TERRAIN_GENERATION>: 1 blocks, 1 `if`
>   44-55 create_terrain MED_WATER
>   55 #define STANDARD_RESOURCES
>   56-58 if TINY_MAP / SMALL_MAP
>   59 #define TEAM_RANDOM
> 63-748 <OBJECTS_GENERATION>: 26 blocks, 28 `if`
>
> Names that exist: PINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`. `set_avoid_player_start_areas` keeps it away from the towns.

After line 42:
```rms
create_terrain PINE_FOREST
{
  land_percent                   16
  number_of_clumps               11
  clumping_factor                25
  spacing_to_other_terrain_types 5
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 424

> **They ask:** Make sure that the players can reach each other.
>
> > *[Map of 13,305 characters, whole in the lesson itself.]*

**Vitruvius:** After the 5th block `create_terrain DLC_WATER5`, put this in:

```rms
<CONNECTION_GENERATION>

/* custom beaches */
create_connect_all_lands {
  replace_terrain BEACH DLC_GRAVELBEACH
  terrain_size BEACH 999 0
}

/* just in case the forests clump too much */
create_connect_all_players_land {
  replace_terrain DLC_REEDSFOREST DLC_MANGROVESHALLOW
  terrain_cost DLC_REEDSBEACH 9999
  terrain_cost DLC_REEDSFOREST 9999
  terrain_size DLC_REEDSBEACH 3 0
  terrain_size DLC_REEDSFOREST 3 0
}
```

It is a section of its own, and it stands where the game expects it. I have read it, not played it.

---

### 425

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The players have too little gold or stone at home. Help them, all alike.
>
> The script has 20,908 characters in 1,005 lines. What stands where:
> 1-5 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 6-19 <LAND_GENERATION>: 1 blocks, 0 `if`
> 20-1005 <OBJECTS_GENERATION>: 89 blocks, 1 `if`
>   ... more ...
>   182-192 create_object REED_TREE for every player
>   193-203 create_object FORAGE for every player
>   204-214 create_object GOLD for every player
>   215-225 create_object STONE for every player
>   226-236 create_object REED_TREE for every player
>   237-247 create_object FORAGE for every player
>   248-258 create_object GOLD for every player
>   259-269 create_object STONE for every player
>   270-280 create_object REED_TREE for every player
>   281-291 create_object FORAGE for every player
>   292-302 create_object GOLD for every player
>   303-313 create_object STONE for every player
>   314-324 create_object REED_TREE for every player
>   325-335 create_object FORAGE for every player
>   336-346 create_object GOLD for every player
>   347-357 create_object STONE for every player
>   358-368 create_object REED_TREE for every player
>   369-379 create_object FORAGE for every player
>   380-390 create_object GOLD for every player
>   391-401 create_object STONE for every player
>   402-412 create_object REED_TREE for every player
>   413-423 create_object FORAGE for every player
>   424-434 create_object REED_TREE for every player
>   435-445 create_object FORAGE for every player
>   446-456 create_object GOLD for every player
>   457-467 create_object STONE for every player
>   468-478 create_object REED_TREE for every player
>   479-489 create_object FORAGE for every player
>   490-500 create_object GOLD for every player
>   501-511 create_object STONE for every player
>   512-522 create_object REED_TREE for every player
>   523-533 create_object FORAGE for every player
>   534-544 create_object GOLD for every player
>   545-555 create_object STONE for every player
>   556-566 create_object REED_TREE for every player
>   567-577 create_object FORAGE for every player
>   578-588 create_object GOLD for every player
>   589-599 create_object STONE for every player
>   600-610 create_object REED_TREE for every player
>   611-621 create_object FORAGE for every player
>   622-632 create_object GOLD for every player
>   633-643 create_object STONE for every player
>   644-654 create_object REED_TREE for every player
>   655-665 create_object FORAGE for every player
>   666-676 create_object GOLD for every player
>   ... more ...
>
> Names that exist: REED_TREE = 1350.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

After line 423:
```rms
create_object GOLD
{
  number_of_objects 9320
  set_place_for_every_player
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 39
  max_distance_to_players 40
  set_circular_placement
  resource_delta -700
}
create_object STONE
{
  number_of_objects 9320
  set_place_for_every_player
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 40
  max_distance_to_players 41
  set_circular_placement
  resource_delta -250
}
```

---

### 426

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add relics, please.
>
> The script has 30,963 characters in 1,248 lines. What stands where:
> 1-5 before the first section: 0 blocks, 0 `if`
> 6-11 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 12-29 <LAND_GENERATION>: 1 blocks, 0 `if`
> 30-62 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 63-104 <CLIFF_GENERATION>: 0 blocks, 1 `if`
> 105-229 <TERRAIN_GENERATION>: 66 blocks, 0 `if`
> 230-1248 <OBJECTS_GENERATION>: 43 blocks, 15 `if`
>   ... more ...
>     440-448 create_object FARM for every player
>     449-457 create_object FARM for every player
>     458-466 create_object FARM for every player
>     467-475 create_object FARM for every player
>     478-485 create_object MILL for every player
>     486-495 create_object VILLAGER for every player
>     498-515 create_object GOLD for every player
>     518-526 create_object MINING_CAMP for every player
>     527-536 create_object VILLAGER for every player
>     539-549 create_object LUMBER_CAMP for every player
>     550-560 create_object VILLAGER for every player
>     562-573 create_object LUMBER_CAMP for every player
>     574-584 create_object VILLAGER for every player
>     586-598 create_object LUMBER_CAMP for every player
>     599-609 create_object VILLAGER for every player
>     612-625 create_object BLACKSMITH for every player
>     627-636 create_object HOUSE for every player
>     637-647 create_object HOUSE for every player
>     648-657 create_object HOUSE for every player
>     658-667 create_object HOUSE for every player
>     668-677 create_object HOUSE for every player
>     678-687 create_object HOUSE for every player
>     689-702 create_object BARRACKS for every player
>   704 endif of EMPIRE_WARS
>   708-727 if DEATH_MATCH / EMPIRE_WARS / else: FORAGE
>   730-752 if INFINITE_RESOURCES / EMPIRE_WARS / else: GOLD
>   755 if INFINITE_RESOURCES
>   756 else
>     758-766 create_object BLANKOBJECT for every player
>     767-797 create_object GOLD for every player
>     799-831 create_object GOLD for every player
>     833-864 create_object STONE for every player
>     866-898 create_object STONE for every player
>   900 endif of INFINITE_RESOURCES
>   903-953 if DEATH_MATCH / EMPIRE_WARS / else: SHEEP
>   956-1010 if DEATH_MATCH / else: BLANKOBJECT, DEER
>   1013-1029 if EMPIRE_WARS / DEATH_MATCH / else: BOAR
>   1031-1050 if DEATH_MATCH / else: WOLF
>   1053-1073 if DEATH_MATCH / else: FORAGE
>   1075-1121 if INFINITE_RESOURCES / else: GOLD
>   1123-1168 if INFINITE_RESOURCES / else: STONE
>   1173-1198 if EMPIRE_WARS / DEATH_MATCH / else: SNOW_PINE_TREE
>   1201-1214 if DEATH_MATCH / else: DLC_SNOWLEOPARD
>   1217-1241 if DEATH_MATCH / else: SNOW_PINE_TREE
>   1244-1248 create_object HAWK
>
> Names that exist: DEATH_MATCH, BLANKOBJECT = 647, SNOW_HEAVY = 74, SNOW_LIGHT = 73, UNDERBRUSH_SNOW = 72.
>
> Actor areas that are taken: 8 (LUMBER_CAMP), 71 (VILLAGER), 9 (LUMBER_CAMP), 72 (VILLAGER), 99 (LUMBER_CAMP), 73 (VILLAGER), 80 (BLACKSMITH), 51 (BARRACKS), 1212 (BLANKOBJECT), 61 (GOLD), 62 (GOLD), 63 (STONE), 65 (STONE), 1409 (BLANKOBJECT), 66 (GOLD), 67 (STONE).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 705:
```rms
/* Relics per map - could be placed later as well */
/* On island style maps, place relics per player instead, to ensure fair distribution */
create_object RELIC
{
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
  min_distance_to_players 25
  set_circular_placement
  avoid_forest_zone 2
  avoid_cliff_zone 3
  min_distance_group_placement 1
}
```

---

### 427

> **They ask:** Make fishing worth the boats. I think of this: shore fish: 25; dorado: 2; tuna: 2; snapper: 2.
>
> > *[Map of 10,549 characters, whole in the lesson itself.]*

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

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_scaling_to_map_size` makes the number grow with the map. I have read it, not played it.

---

### 428

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: It is flat as a table. Add hills.
>
> The script has 18,643 characters in 682 lines. What stands where:
> 1-13 before the first section: 0 blocks, 0 `if`
> 14-20 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 21-77 <LAND_GENERATION>: 6 blocks, 0 `if`
> 78-261 <TERRAIN_GENERATION>: 54 blocks, 0 `if`
> 262-682 <OBJECTS_GENERATION>: 24 blocks, 3 `if`
>
> Names that exist: WET_GRAVEL = 81, PLACEHOLDER_2 = 69, PLACEHOLDER_1 = 68, FALCON = 1056, MUD = 76, UNDERBRUSH_LEAVES = 71, GRAVEL = 70.
>
> Actor areas that are taken: 11 (DLC_ORANGEBUSH), 12 (GOLD), 6 (DLC_GOAT).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 75:
```rms
<ELEVATION_GENERATION>

create_elevation 5 {
  base_terrain WET_GRAVEL
  number_of_tiles 9320
  set_scale_by_size
  number_of_clumps 9320
  enable_balanced_elevation
}
```

---

### 429

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: I want more trees to cut, and walls of forest.
>
> The script has 24,914 characters in 968 lines. What stands where:
> 1-5 before the first section: 0 blocks, 0 `if`
> 6-11 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 12-487 <LAND_GENERATION>: 19 blocks, 2 `if`
> 488-512 <ELEVATION_GENERATION>: 6 blocks, 0 `if`
> 513-614 <TERRAIN_GENERATION>: 44 blocks, 0 `if`
>   515 color_correction CC_DESERT
>   517 create_terrain GRAVEL
>   519 create_terrain DLC_BEACH2
>   521 create_terrain DLC_DESERTGRAVEL
>   522 create_terrain DLC_DESERTGRAVEL
>   524 create_terrain LEAVES
>   525 create_terrain MEDITERRANEAN_FOREST
>   526 create_terrain LEAVES
>   527 create_terrain MEDITERRANEAN_FOREST
>   528 create_terrain LEAVES
>   529 create_terrain MEDITERRANEAN_FOREST
>   530 create_terrain LEAVES
>   531 create_terrain MEDITERRANEAN_FOREST
>   532 create_terrain LEAVES
>   533 create_terrain MEDITERRANEAN_FOREST
>   534 create_terrain LEAVES
>   535 create_terrain MEDITERRANEAN_FOREST
>   536 create_terrain LEAVES
>   537 create_terrain MEDITERRANEAN_FOREST
>   538 create_terrain LEAVES
>   539 create_terrain MEDITERRANEAN_FOREST
>   540 create_terrain LEAVES
>   541 create_terrain MEDITERRANEAN_FOREST
>   542 create_terrain LEAVES
>   543 create_terrain LEAVES
>   544 create_terrain MEDITERRANEAN_FOREST
>   545 create_terrain LEAVES
>   546 create_terrain MEDITERRANEAN_FOREST
>   547 create_terrain LEAVES
>   548 create_terrain MEDITERRANEAN_FOREST
>   549 create_terrain LEAVES
>   550 create_terrain MEDITERRANEAN_FOREST
>   551 create_terrain LEAVES
>   552 create_terrain MEDITERRANEAN_FOREST
>   555 create_terrain DIRT
>   556 create_terrain DLC_DRYGRASS
>   558 create_terrain DLC_ACACIAFOREST
>   561-567 create_terrain WATER
>   568-573 create_terrain WATER
>   574-580 create_terrain MED_WATER
>   581-586 create_terrain MED_WATER
>   587-593 create_terrain DEEP_WATER
>   594-599 create_terrain DEEP_WATER
>   600-606 create_terrain DLC_WATER4
>   607-612 create_terrain DLC_WATER4
> 615-670 <CONNECTION_GENERATION>: 3 blocks, 1 `if`
> 671-968 <OBJECTS_GENERATION>: 26 blocks, 1 `if`
>
> Names that exist: ASSIGN_LAND_9, ASSIGN_LAND_1, ASSIGN_LAND_6, ASSIGN_LAND_4, ASSIGN_LAND_8, ASSIGN_LAND_2, ASSIGN_LAND_7, ASSIGN_LAND_3, ASSIGN_LAND_5, BALANCED_TEAMS, T1_DOWN, T1_UP, BEACH_BUILDABLE = 80, GRAVEL = 70.
>
> Actor areas that are taken: 14 (DLC_ORANGEBUSH), 15 (GOLD).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

After line 542:
```rms
create_terrain MEDITERRANEAN_FOREST { base_terrain LEAVES land_percent 100 number_of_clumps 9320 spacing_to_other_terrain_types 0 }
```

---

[Next page](grow_v1_21.md)
