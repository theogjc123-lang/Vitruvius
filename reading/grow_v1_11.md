# For the next class: a finished map grows, piece by piece, page 11 of 34

### 220

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add hills, so that high ground counts.
>
> The script has 42,091 characters in 1,454 lines. What stands where:
> 1-236 before the first section: 0 blocks, 1 `if`
> 237-259 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 260-317 <LAND_GENERATION>: 2 blocks, 0 `if`
> 318-321 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 322-711 <TERRAIN_GENERATION>: 41 blocks, 1 `if`
> 712-735 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 736-1454 <OBJECTS_GENERATION>: 18 blocks, 5 `if`
>
> Names that exist: EDGE_TERRAIN = 11, BASE_TERRAIN = 14, AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_TYPE_UNRESTRICTED, STRAGGLER_SPACING = 12, STRAGGLER_DISTANCE = 28, STRAGGLER_RADIUS = 7, STRAGGLER_GROUPS = 1024, STRAGGLER_COUNT = 3, LUREABLE_DISTANCE = 12, HUNTABLE_DISTANCE = 12, HUNTABLE_GROUPS = 1, HUNTABLE_COUNT = 2, HERDABLE_DISTANCE = 12.
>
> Actor areas that are taken: 1000 (FORAGE_BUSH), 11000 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1011 (GOLD), 11011 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1040 (HUNTABLE_SMALL_B), 1045 (HUNTABLE_B), 8000 (BOULDER_A), 8001 (ROCK_A).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 316:
```rms
<ELEVATION_GENERATION>
  create_elevation 2
  {
    enable_balanced_elevation
    base_terrain EDGE_TERRAIN

    #const EDGE_ELEVATION_TILES 128
    #const EDGE_ELEVATION_CLUMPS 8

    number_of_tiles (EDGE_ELEVATION_TILES * MAPSCALE_AREA)
    number_of_clumps (EDGE_ELEVATION_CLUMPS * MAPSCALE_AREA)
  }

  create_elevation 5
  {
    enable_balanced_elevation
    base_terrain BASE_TERRAIN

    #const OUTSIDE_ELEVATION_TILES 1024
    #const OUTSIDE_ELEVATION_CLUMPS 64

    number_of_tiles (OUTSIDE_ELEVATION_TILES * MAPSCALE_AREA)
    number_of_clumps (OUTSIDE_ELEVATION_CLUMPS * MAPSCALE_AREA)
  }
```

---

### 221

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Give King of the Hill its own version of the part with gold.
>
> The script has 182,992 characters in 6,369 lines. What stands where:
> 1-1983 before the first section: 0 blocks, 81 `if`
> 1984-2302 <PLAYER_SETUP>: 0 blocks, 5 `if`
> 2303-2377 <LAND_GENERATION>: 3 blocks, 0 `if`
> 2378-2408 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 2409-2722 <TERRAIN_GENERATION>: 25 blocks, 1 `if`
> 2723-2733 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 2734-6369 <OBJECTS_GENERATION>: 114 blocks, 51 `if`
>   ... more ...
>         4598-4615 create_object PH_GENERIC_OFF for every player
>         4617-4633 create_object PH_GENERIC_OFF for every player
>         4635-4651 create_object PH_GENERIC_OFF for every player
>       4652 endif of EMPIRE_WARS
>       4654-4673 if EMPIRE_WARS: PH_GENERIC_ON, PH_GENERIC_OFF
>       4675-4693 create_object HERDABLE_A for every player
>       4695-4710 create_object HERDABLE_A for every player
>       4712-4727 create_object HERDABLE_A for every player
>       4729-4750 if FAT_HERDABLE / else: HERDABLE_A
>       4752-4811 if EW_FEUDAL / else: HERDABLE_A
>       4813-4851 create_object PH_GENERIC_OFF for every player
>       4853-4871 create_object LUREABLE_A for every player
>     4872 endif of DEATH_MATCH
>     4874 if DEATH_MATCH
>     4875 else
>       4876-4913 create_object PREDATOR_A
>       4915-4943 create_object TREE_PINE
>       4945-4973 create_object TREE_SNOWY
>     4974 endif of DEATH_MATCH
>     4976-5021 if LEGACY_RELICS: RELIC
>     5023 if INFINITE_RESOURCES
>     5024 else
>       5025-5047 create_object GOLD
>       5049-5086 if LUDIKRIS_MAP: STONE
>       5088-5109 if DEATH_MATCH / else: UNGULATE_B
>     5110 endif of INFINITE_RESOURCES
>     5112 #define EXTRA_STUFF
>     5113 if EXTRA_STUFF
>       5114 if EMPIRE_WARS
>         5116-5119 dice: LM_A, LF_A
>         5121-5129 if CENTRALISE_OBJECT / else: LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF
>         5130 {
>         5131 set_place_for_every_player
>         5132 min_distance_to_players 1
>         5133 actor_area_to_place_in 2000
>         5135 actor_area 1000
>         5136 actor_area_radius 0
>         5138 avoid_actor_area 1000
>         5139 avoid_actor_area 5102
>         5140 avoid_actor_area 5103
>         5142-5149 if CENTRALISE_OBJECT / else
>         5150 }
>         5152-5155 dice: LM_B, LF_B
>         5157-5165 if CENTRALISE_OBJECT / else: LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF
>         5166 {
>   ... more ...
>
> Names that exist: ROCK_TERRAIN = 40, LAVA_TERRAIN = 76, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF.
>
> Actor areas that are taken: 1130 (PH_GENERIC_ON), 1010 (PH_GENERIC_OFF), 1011 (MINING_CAMP), 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1310 (BARRACKS), 1320 (BLACKSMITH), 101 (RELIC).
>
> Lines 5025 to 5047:
> ```rms
> create_object GOLD
>       {
>         number_of_objects 3
>         number_of_groups 1024
>         set_tight_grouping
>         group_placement_radius 1
> if TINY_MAP
>           temp_min_distance_group_placement 2
> elseif SMALL_MAP
>           temp_min_distance_group_placement 2
> else
>           temp_min_distance_group_placement 3
> endif
>
>           layer_to_place_on ROCK_TERRAIN
>
>         max_distance_to_other_zones 4
>         avoid_forest_zone 2
>         avoid_cliff_zone 2
>
>         actor_area 110
>         actor_area_radius 12
>       }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** What stands after `if KING_OT_HILL` counts in that mode, and what stands after `else` in all other games. They stay as they were. `temp_min_distance_group_placement` keeps the groups of one block apart.

Instead of lines 5025 to 5047:
```rms
      create_object GOLD
      {
        number_of_objects 3
        number_of_groups 1024
        set_tight_grouping
        group_placement_radius 1

        if TINY_MAP
          temp_min_distance_group_placement 2
        elseif SMALL_MAP
          temp_min_distance_group_placement 2
        else
          temp_min_distance_group_placement 3
        endif

        if KING_OT_HILL
          if TINY_MAP
            terrain_to_place_on LAVA_TERRAIN
          else
            layer_to_place_on ROCK_TERRAIN
          endif
        else
          layer_to_place_on ROCK_TERRAIN
        endif

        max_distance_to_other_zones 4
        avoid_forest_zone 2
        avoid_cliff_zone 2

        actor_area 110
        actor_area_radius 12
      }
```

---

### 222

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Look at `create_land`. On Medium it is right, but it does not change with the size of the map. Mend that.
>
> The script has 52,315 characters in 1,535 lines. What stands where:
> 1-81 before the first section: 0 blocks, 2 `if`
> 82-98 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 99-162 <LAND_GENERATION>: 2 blocks, 0 `if`
>   100 base_terrain RESTRICTIVE_TERRAIN
>   102-117 create_land
>   119-161 create_player_lands
> 163-172 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 173-176 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 177-443 <TERRAIN_GENERATION>: 57 blocks, 0 `if`
> 444-445 <CONNECTION_GENERATION>: 0 blocks, 0 `if`
> 446-1535 <OBJECTS_GENERATION>: 24 blocks, 6 `if`
>
> Names that exist: MIDDLE_TERRAIN = 0, AESTHETICS, BUILDING_DISTANCE = 6, LUMBER_CAMP_CAA_A = 7001, EMPIRE_WARS_WOOD_IGNORE, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 0, LUREABLE_DISTANCE = 12, HERDABLE_DISTANCE = 14, HERDABLE_STARTING_COUNT_FOUR, FORAGE_BUSH_PRIMARY_EDGE_DISTANCE = 4, FORAGE_BUSH_PRIMARY_CLIFF_DISTANCE = 2, FORAGE_BUSH_PRIMARY_FOREST_DISTANCE = 2, FORAGE_BUSH_PRIMARY_ZONE_DISTANCE = 4.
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
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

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

---

### 223

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Give Empire Wars its own version of the part with villager.
>
> The script has 38,033 characters in 1,948 lines. What stands where:
> 1-99 before the first section: 0 blocks, 6 `if`
> 100-113 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 114-1347 <LAND_GENERATION>: 60 blocks, 1 `if`
> 1348-1471 <TERRAIN_GENERATION>: 14 blocks, 0 `if`
> 1472-1927 <OBJECTS_GENERATION>: 22 blocks, 3 `if`
>   1474-1480 create_object VILLAGER for every player
>   1482-1505 if EMPIRE_WARS / else: TRANSPORT_SHIP
>   1523-1538 create_object RELIC
>   1540-1555 create_object RELIC
>   1557-1562 create_object RELIC
>   1564-1580 if REGICIDE: KING, VILLAGER
>   1582 #const GOATEE 1060
>   1584-1592 create_object GOATEE for every player
>   1610 #const ZEBRA 1019
>   1611 #const OSTRICH 1026
>   1613-1624 create_object OSTRICH
>   1626-1638 create_object GOATEE
>   1640 #const ELEPHANT 1301
>   1642-1653 create_object ELEPHANT
>   1657-1689 create_object GOLD
>   1691-1723 create_object GOLD
>   1725-1757 create_object STONE
>   1759-1791 create_object STONE
>   1793 #const STORK 1028
>   1795-1799 create_object STORK
>   1801 #const ORANGEBUSH 1059
>   1803-1814 create_object ORANGEBUSH
>   1816 #const ACCACIASTUMP 1063
>   1818-1826 create_object ACCACIASTUMP for every player
>   1827-1835 create_object ACCACIASTUMP for every player
>   1837-1846 create_object ACCACIASTUMP
>   1848 #const AFROBOULDER_A 1048
>   1849 #const AFROBOULDER_B 1049
>   1850 #const AFROBOULDER_C 1050
>   1851 #const AFROBUSH 1053
>   1869-1876 create_object DORADO
>   1878-1884 create_object SHORE_FISH
>   1885-1894 if ANTIQUITY_MODE: OYSTERS
>   1896-1904 create_object AFROBOULDER_A
>   1906-1914 create_object AFROBOULDER_B
>   1916-1924 create_object AFROBOULDER_C
> 1928-1937 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 1938-1948 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: GNRELEV_LAY_D, GNRELEV_INTENSITY_H, GNRELEV_HEIGHT02, LAYER_D = 41, AFROBUSH = 1053, AFROBOULDER_C = 1050, AFROBOULDER_B = 1049, AFROBOULDER_A = 1048, ACCACIASTUMP = 1063, ORANGEBUSH = 1059, STORK = 1028, ELEPHANT = 1301, OSTRICH = 1026, ZEBRA = 1019, GOATEE = 1060, WMASK_NOSEASONS.
>
> Lines 1474 to 1480:
> ```rms
> create_object VILLAGER
> {
>   set_place_for_every_player
>   min_distance_to_players       1
>   max_distance_to_players       3
>   min_distance_group_placement 1
>  }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** What stands after `if EMPIRE_WARS` counts in that mode, and what stands after `else` in all other games. They stay as they were. `set_place_for_every_player` gives the same to each player.

Instead of lines 1474 to 1480:
```rms
if EMPIRE_WARS
create_object VILLAGER
{
  number_of_objects  14
  set_place_for_every_player
  min_distance_to_players       0
  max_distance_to_players       4
 }
else
create_object VILLAGER
{
  set_place_for_every_player
  min_distance_to_players       1
  max_distance_to_players       3
  min_distance_group_placement 1
 }
endif
```

---

### 224

> **They ask:** Add hunting for each player. I think of this: deer: 4 for every player, at least 14 tiles from the players; boar: 1 for every player, at least 16 tiles from the players; boar: 1 for every player, at least 16 tiles from the players.
>
> > *[Map of 5,958 characters, whole in the lesson itself.]*

**Vitruvius:** After the block `create_object RELIC`, put this in:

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

> **They ask:** That works. The herds are missing. Add them for every player. I think of this: sheep: 4 for every player, at least 2 tiles from the players; sheep: 2 for every player, at least 12 tiles from the players; sheep: 2 for every player, at least 12 tiles from the players.

**Vitruvius:** After the block `create_object RELIC`, put this in:

```rms
create_object SHEEP
{
   number_of_objects 4
   number_of_groups 1
   set_loose_grouping
   set_gaia_object_only
   set_place_for_every_player
   min_distance_to_players 2
   max_distance_to_players 6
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

> **They ask:** Now this: Every builder needs a little wood at hand. Add single trees. I think of this: pinetree: 2 for every player, at least 4 tiles from the players; pinetree: 3 for every player, at least 6 tiles from the players.

**Vitruvius:** After the `endif` of `if GIGANTIC_MAP`, put this in:

```rms
create_object PINETREE /* straggler trees */
{
    number_of_objects             2
    set_gaia_object_only
    set_place_for_every_player
    min_distance_to_players       4
    max_distance_to_players       5
    min_distance_group_placement  2
}
create_object PINETREE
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

> **They ask:** That works. Put some wolves or other beasts into the field.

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

> **They ask:** Now the whole file, with everything in it.

**Vitruvius:** Here it is, with game near every town, the herds of the players, loose trees and the wild beasts in their places:

> *[Map of 8,106 characters, whole in the lesson itself.]*

I have read it, not played it. Make it a few times and look at it before you show it to friends.

---

### 225

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Reward good scouting with animals out on the map. I think of this: sheep, as many as find room, at least 40 tiles from the players.
>
> The script has 35,305 characters in 708 lines. What stands where:
> 1-14 before the first section: 0 blocks, 1 `if`
> 15-21 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 22-46 <LAND_GENERATION>: 1 blocks, 2 `if`
> 47-371 <TERRAIN_GENERATION>: 217 blocks, 2 `if`
> 372-708 <OBJECTS_GENERATION>: 23 blocks, 2 `if`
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
>   661-670 create_object DEER
>   671-678 create_object BOAR
>   680-689 create_object WOLF
>   691-695 create_object SHORE_FISH
>   697-702 create_object FISH
>   705-708 create_object HAWK
>
> Names that exist: SPECIAL_CENTER, OAK_BUSH_FOREST = 20, UNDERBRUSH = 71, CLEARINGS_AND_PONDS, YES_CLEARINGS, NO_CLEARINGS.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 660:
```rms
/* extra animals  */
create_object SHEEP {
  number_of_groups 9320
  set_gaia_object_only
  min_distance_group_placement 4
  temp_min_distance_group_placement 32
  min_distance_to_players 40
  set_circular_placement
}
```

---

### 226

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: We also want to play this on Tiny and on the largest maps. Let the numbers follow the size.
>
> The script has 44,760 characters in 1,460 lines. What stands where:
> 1-81 before the first section: 0 blocks, 2 `if`
> 82-100 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 101-136 <LAND_GENERATION>: 3 blocks, 0 `if`
>   102 base_terrain BASE_TERRAIN
>   104-113 create_land
>   115-124 create_player_lands
>   126-135 create_player_lands
> 137-138 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 139-142 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 143-491 <TERRAIN_GENERATION>: 73 blocks, 0 `if`
> 492-493 <CONNECTION_GENERATION>: 0 blocks, 0 `if`
> 494-1460 <OBJECTS_GENERATION>: 42 blocks, 3 `if`
>
> Names that exist: GLACIS_TERRAIN = 40, AESTHETICS, EXTRA_STUFF, RELIC_TYPE_UNRESTRICTED, RELIC_CAA_A = 7002, RELIC_SPACING = 24, RELIC_DISTANCE = 0, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 0, LUREABLE_ZONE_AVOIDANCE = 2, HERDABLE_ZONE_AVOIDANCE = 0, HERDABLE_STARTING_COUNT_FOUR, STONE_SECONDARY, STONE_SECONDARY_DISTANCE = 20, STONE_SECONDARY_ZONE_AVOIDANCE = 1, STONE_PRIMARY.
>
> Actor areas that are taken: 7004 (PLACEHOLDER_GENERIC_TILE), 7005 (PLACEHOLDER_GENERIC_TILE), 1000 (FORAGE_BUSH), 11000 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1040 (HUNTABLE_SMALL_B), 1060 (FURBEARER_B), 1200 (PLACEHOLDER_AMPHIBIOUS_TILE), 5010 (MILL), 5011 (VILLAGER), 8000 (FELLED_TREE), 8001 (STUMP), 8002 (SKELETON).
>
> Lines 126 to 135:
> ```rms
> create_player_lands
>   {
>     terrain_type GLACIS_TERRAIN
>     land_percent 100
>     base_size 8
>     clumping_factor 15
>     other_zone_avoidance_distance 7
>     base_elevation 2
>       circle_radius 35 2
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 126 to 135:
```rms
  create_player_lands
  {
    terrain_type GLACIS_TERRAIN
    land_percent 100
    base_size 8
    clumping_factor 15
    other_zone_avoidance_distance 7
    base_elevation 2

    if MAPSIZE_MINI
      circle_radius 33 0
    elseif MAPSIZE_TINY
      circle_radius 34 1
    elseif MAPSIZE_SMALL
      circle_radius 34 1
    elseif MAPSIZE_MEDIUM
      circle_radius 35 2
    elseif MAPSIZE_NORMAL
      circle_radius 36 3
    elseif MAPSIZE_LARGE
      circle_radius 37 4
    elseif MAPSIZE_HUGE
      circle_radius 38 5
    elseif MAPSIZE_GIANT
      circle_radius 39 6
    elseif MAPSIZE_MASSIVE
      circle_radius 39 6
    elseif MAPSIZE_ENORMOUS
      circle_radius 39 6
    elseif MAPSIZE_COLOSSAL
      circle_radius 39 6
    elseif MAPSIZE_INCREDIBLE
      circle_radius 39 6
    elseif MAPSIZE_MONSTROUS
      circle_radius 39 6
    elseif MAPSIZE_LUDICROUS
      circle_radius 39 6
    endif
  }
```

---

### 227

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: I am tired of always the same ground. Let it change from game to game.
>
> The script has 15,498 characters in 774 lines. What stands where:
> 2-11 <PLAYER_SETUP>: 0 blocks, 0 `if`
>   3 random_placement #define GIGA_PACK14 #define SWALLET
>   5 #const GROUND 12
>   6 #const WOODS 17
>   7 #const PATCH1 9
>   8 #const PATCH2 6
>   10 #const ROCKS 40
> 12-34 <LAND_GENERATION>: 2 blocks, 0 `if`
> 35-64 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 65-113 <TERRAIN_GENERATION>: 6 blocks, 1 `if`
> 114-774 <OBJECTS_GENERATION>: 24 blocks, 28 `if`
>
> Names that exist: PATCH2 = 6, PATCH1 = 9, WOODS = 17, GROUND = 12, PALM__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD.
>
> Lines 5 to 8:
> ```rms
> #const GROUND 12
>   #const WOODS 17
>   #const PATCH1 9
>   #const PATCH2 6
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The dice are thrown once, at the top. Every place below asks for the same name, so the ground and the woods always belong together.

After line 3:
```rms
start_random
percent_chance 50
    #define TROPIC
percent_chance 50
    #define HOT
end_random
```

Instead of lines 5 to 8:
```rms
if TROPIC
  #const GROUND 12
  #const WOODS 17
  #const PATCH1 9
  #const PATCH2 6
elseif HOT
  #const GROUND 6
  #const WOODS 13
  #const PATCH1 14
  #const PATCH2 9
endif
```

---

### 228

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The map knows Regicide already. Now add the part with king, villager, castle for it.
>
> The script has 61,433 characters in 2,134 lines. What stands where:
> 1-697 before the first section: 0 blocks, 0 `if`
> 698-714 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 715-916 <LAND_GENERATION>: 10 blocks, 2 `if`
> 917-935 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 936-1266 <TERRAIN_GENERATION>: 41 blocks, 1 `if`
> 1267-1340 <CONNECTION_GENERATION>: 4 blocks, 0 `if`
> 1341-2134 <OBJECTS_GENERATION>: 70 blocks, 7 `if`
>   1343-1347 create_object SWAMP_FILLER_TREE
>   1349-1359 create_object REED_TREE
>   1361-1371 create_object REED_TREE
>   1372-1378 create_object REED_TREE
>   1380 if NOMAD_VERSION
>     1381-1390 create_object VILLAGER for every player
>     1391-1401 create_object HORSE for every player
>     1402-1415 if REGICIDE: KING
>     1416-1421 create_object TRANSPORT_SHIP for every player
>   1422 else
>     1423-1426 create_object TOWN_CENTER for every player
>     1427-1433 create_object VILLAGER for every player
>     1434-1440 create_object HORSE for every player
>     1441-1447 create_object TRANSPORT_SHIP for every player
>   1448 endif of NOMAD_VERSION
>   1450-1471 create_object RELIC
>   1476-1490 create_object COMMON_FORAGE for every player
>   1491-1505 create_object GOLD for every player
>   1506-1520 create_object STONE for every player
>   1522-1532 create_object DLC_PIG for every player
>   1533-1542 create_object PLAYER_BOAR for every player
>   1543-1553 create_object PLAYER_SHEEP for every player
>   1554-1564 create_object PLAYER_DEER for every player
>   1566-1573 create_object COMMON_STRAGGELR_A
>   1574-1581 create_object COMMON_STRAGGELR_B
>   1582-1589 create_object COMMON_STRAGGELR_C
>   1594-1605 create_object GOLD
>   1606-1617 create_object STONE
>   1618-1629 create_object COMMON_FORAGE
>   1631-1640 create_object NEUTRAL_BOAR
>   1641-1653 create_object NEUTRAL_SHEEP
>   1654-1665 create_object NEUTRAL_DEER
>   1666-1680 if NOMAD_VERSION / else: NEUTRAL_PREDATOR
>   1682-1687 create_object COMMON_STRAGGELR_A
>   1688-1693 create_object COMMON_STRAGGELR_B
>   1694-1699 create_object COMMON_STRAGGELR_C
>   1704-1715 create_object STONE
>   1716-1727 create_object GOLD
>   1729-1739 create_object HILL_SHEEP
>   1740-1750 create_object HILL_DEER
>   1751-1765 if NOMAD_VERSION / else: HILL_PREDATOR
>   1767-1772 create_object HILL_TREE
>   1773-1779 create_object HILL_TOP_TREE
>   1784-1795 create_object LOWLAND_FORAGE
>   1796-1807 create_object GOLD
>   ... more ...
>
> Names that exist: TOO_MANY_PLAYERS, ONGRID_PLACEHOLDER_1 = 278, REED_TREE = 1350, REED_SHALLOWS = 90, BEACH_WHITE = 53, SWAMP_FOREST = 55, SWAMP_TERRAIN = 54, RIVER_TERRAIN = 58, LAKE_TERRAIN = 1, BIRD_TYPE_E = 1305, BIRD_TYPE_D = 1056, BIRD_TYPE_C = 1028, BIRD_TYPE_B = 96, BIRD_TYPE_A = 96, GREAT_FISH_TYPE = 450, STANDARD_FISH_TYPE = 456.
>
> Actor areas that are taken: 1 (VILLAGER), 2 (HORSE), 3 (KING).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** All of it stands in `if REGICIDE`, so every other game stays as it was. `set_place_for_every_player` gives the same to each player.

After line 1440:
```rms
  if REGICIDE
    create_object KING {
      set_place_for_every_player
      min_distance_to_players 6
      set_circular_placement
      find_closest
      min_distance_group_placement 1
    }
    create_object VILLAGER {
      number_of_objects 7
      set_place_for_every_player
      min_distance_to_players 6
      max_distance_to_players 8
      set_circular_placement
    }
    create_object CASTLE {
      set_place_for_every_player
      min_distance_to_players 9
      max_distance_to_players 11
      set_circular_placement
      min_distance_group_placement 2
    }
  endif
```

---

### 229

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Scatter some herds for the scouts to find.
>
> The script has 30,080 characters in 1,325 lines. What stands where:
> 1-41 before the first section: 0 blocks, 1 `if`
> 42-50 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 51-407 <LAND_GENERATION>: 10 blocks, 1 `if`
> 408-412 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 413-676 <TERRAIN_GENERATION>: 43 blocks, 0 `if`
> 677-791 <CONNECTION_GENERATION>: 9 blocks, 0 `if`
> 792-1325 <OBJECTS_GENERATION>: 40 blocks, 5 `if`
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
>   916-931 create_object DLC_ORANGEBUSH for every player
>   932-947 create_object DEER for every player
>   950-963 create_object FORAGE for every player
>   968-981 create_object GOLD
>   983-998 create_object GOLD for every player
>   1002-1020 create_object GOLD for every player
>   1023-1037 create_object STONE for every player
>   1039-1054 create_object STONE for every player
>   1058-1082 if MIDDLE / BOTTOM / else: DLC_LLAMA
>   1084-1108 if TOP / BOTTOM / else: SHEEP
>   1110-1134 if TOP / MIDDLE / else: DLC_COW
>   1136-1151 create_object BOAR for every player
>   1155-1170 create_object GOLD
>   1173-1185 create_object BLANKOBJECT
>   1187-1194 create_object DLC_IBEX
>   1196-1209 create_object WOLF
>   1211-1216 create_object RELIC
>   1217-1222 create_object RELIC
>   1223-1228 create_object RELIC
>   1231-1236 create_object SHORE_FISH
>   1238-1243 create_object SALMON
>   1244-1249 create_object SALMON
>   1251-1256 create_object FISH
>   1259-1268 create_object SNOW_PINE_TREE for every player
>   1269-1279 create_object SNOW_PINE_TREE
>   1281-1290 create_object PINETREE for every player
>   1291-1301 create_object PINETREE
>   1303-1312 create_object PALMTREE for every player
>   1314-1316 create_object HAWK
>   1317-1319 create_object DLC_VULTURE
>   1320-1322 create_object DLC_STORK
>   1323-1325 create_object FALCON
>
> Names that exist: ASSIGN_LAND_8, ASSIGN_LAND_7, ASSIGN_LAND_4, ASSIGN_LAND_6, ASSIGN_LAND_2, ASSIGN_LAND_5, ASSIGN_LAND_3, BOTTOM, MIDDLE, TOP, ASSIGN_LAND_1, T1_RIGHT, T1_LEFT, REEDTREE = 1350, FALCON = 1056, BLANKOBJECT = 647.
>
> Actor areas that are taken: 1337 (SEA_ROCKS_1), 1030 (TOWN_CENTER), 6 (DLC_LLAMA), 7 (SHEEP), 8 (DLC_COW).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 1171:
```rms
create_object SHEEP {
  number_of_groups 1
  number_of_objects 2
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  max_distance_to_players 40
  set_circular_placement
  avoid_actor_area 1030
  min_distance_group_placement 1
  max_distance_to_other_zones 1
  avoid_forest_zone 1
  temp_min_distance_group_placement 16
  place_on_specific_land_id 3478
}
```

---

### 230

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add woods. I think of this: pine forest, 4 percent in 5 clumps.
>
> The script has 22,574 characters in 1,121 lines. What stands where:
> 1-6 before the first section: 0 blocks, 0 `if`
> 7-10 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 11-69 <LAND_GENERATION>: 1 blocks, 0 `if`
> 70-170 <TERRAIN_GENERATION>: 10 blocks, 0 `if`
>   74-80 create_terrain MED_WATER
>   82-88 create_terrain MED_WATER
>   90-96 create_terrain DEEP_WATER
>   98-104 create_terrain DEEP_WATER
>   106-112 create_terrain MED_WATER
>   114-120 create_terrain WATER
>   124-132 create_terrain FOREST
>   136-143 create_terrain GRASS3
>   150-157 create_terrain DIRT3
>   161-168 create_terrain DIRT
> 171-1102 <OBJECTS_GENERATION>: 41 blocks, 24 `if`
> 1103-1113 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 1114-1121 <CLIFF_GENERATION>: 0 blocks, 0 `if`
>
> Names that exist: LOW_FOOD, MED_FOOD, MED_STONE, MED_GOLD, LOW_STONE, LOW_GOLD, HIGH_STONE, HIGH_GOLD, HIGH_FOOD.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`. `set_avoid_player_start_areas` keeps it away from the towns.

After line 146:
```rms
create_terrain PINE_FOREST
{
  base_terrain                   GRASS3
  spacing_to_other_terrain_types 3
  land_percent                   4
  number_of_clumps               5
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 231

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make this fit for every map size.
>
> The script has 16,647 characters in 828 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-34 <LAND_GENERATION>: 2 blocks, 0 `if`
>   8 base_terrain ICE
>   10-19 create_land
>   21-33 create_player_lands
> 35-161 <TERRAIN_GENERATION>: 18 blocks, 1 `if`
> 162-828 <OBJECTS_GENERATION>: 20 blocks, 29 `if`
>
> Names that exist: SNOWPINE__, BAMBOO__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT.
>
> Lines 21 to 33:
> ```rms
> create_player_lands {
>   terrain_type GRASS
>   land_percent 30
>     border_fuzziness 4
>     base_size 15
>     left_border 9
>     right_border 9
>     bottom_border 9
>     top_border 9
>
>   other_zone_avoidance_distance 15
>   clumping_factor 100
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 21 to 33:
```rms
create_player_lands {
  terrain_type GRASS
  land_percent 30
if TINY_MAP
    border_fuzziness 8
    base_size 10
else
    border_fuzziness 4
    base_size 15
endif

if TINY_MAP
    left_border 14
    right_border 14
    bottom_border 14
    top_border 14
elseif SMALL_MAP
    left_border 11
    right_border 11
    bottom_border 11
    top_border 11
elseif MEDIUM_MAP
    left_border 9
    right_border 9
    bottom_border 9
    top_border 9
else
    left_border 8
    right_border 8
    bottom_border 8
    top_border 8
endif

  other_zone_avoidance_distance 15
  clumping_factor 100
}
```

---

### 232

> **They ask:** The map knows Regicide already. Now add the part with king for it.
>
> > *[Map of 14,665 characters, whole in the lesson itself.]*

**Vitruvius:** After the block `create_object SCOUT`, put this in:

```rms
if REGICIDE
  create_object KING {
    set_place_for_every_player
    min_distance_to_players 6
    set_circular_placement
    find_closest
    min_distance_group_placement 1
  }
endif
```

All of it stands in `if REGICIDE`, so every other game stays as it was. `set_place_for_every_player` gives the same to each player. I have read it, not played it.

---

### 233

> **They ask:** Add some birds, only for beauty. I think of this: hawk: 7.
>
> > *[Map of 10,877 characters, whole in the lesson itself.]*

**Vitruvius:** After the `endif` of `if GIGANTIC_MAP`, put this in:

```rms
create_object HAWK
{
   number_of_objects         7
   set_scaling_to_map_size
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_scaling_to_map_size` makes the number grow with the map. I have read it, not played it.

---

### 234

> **They ask:** The open ground is too bare. Scatter single trees. I think of this: reed tree: 2 for every player, at least 4 tiles from the players; reed tree: 3 for every player, at least 6 tiles from the players; reed tree, as many as find room.
>
> > *[Map of 12,555 characters, whole in the lesson itself.]*

**Vitruvius:** After the second block `create_object DLC_CROCODILE`, put this in:

```rms
/* starting stragglers - given extra wood to reach 100 */
create_object REED_TREE {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 5
  set_circular_placement
  min_distance_group_placement 1
  resource_delta 50
}
create_object REED_TREE {
  number_of_objects 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
  set_circular_placement
  min_distance_group_placement 1
  resource_delta 50
}

/* scattered stragglers */
/*
create_object REED_TREE {
  resource_delta 50
  number_of_objects 25
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 15
  set_circular_placement
  min_distance_group_placement 1
  temp_min_distance_group_placement 12
  avoid_forest_zone 1
  terrain_to_place_on DLC_MANGROVESHALLOW
}
*/
create_object REED_TREE {
  resource_delta 50
  number_of_groups 9320
  number_of_objects 4
  group_variance 2
  set_tight_grouping
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_group_placement 1
  temp_min_distance_group_placement 12
  layer_to_place_on DLC_MANGROVESHALLOW
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart. I have read it, not played it.

---

### 235

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make the ground prettier with small things.
>
> The script has 19,393 characters in 842 lines. What stands where:
> 1-48 before the first section: 0 blocks, 3 `if`
> 49-65 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 66-107 <LAND_GENERATION>: 0 blocks, 1 `if`
> 108-134 <ELEVATION_GENERATION>: 0 blocks, 1 `if`
> 135-152 <CLIFF_GENERATION>: 0 blocks, 1 `if`
> 153-299 <TERRAIN_GENERATION>: 15 blocks, 1 `if`
> 300-311 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 312-842 <OBJECTS_GENERATION>: 25 blocks, 8 `if`
>   313-323 if DLC / else: DLC_BOULDER_A, ROCK
>   325-346 if DLC: DLC_BOULDER_B, DLC_BOULDER_C
>   349-358 if DE_AVAILABLE / else: MASKING_UNIT
>   359-365 create_object MASKING_UNIT
>   366-372 create_object MASKING_UNIT
>   374-384 create_object MOUNTAIN_3
>   386-396 create_object MOUNTAIN_4
>   402-405 create_object TOWN_CENTER for every player
>   407-414 create_object VILLAGER for every player
>   416-422 create_object VILLAGER for every player
>   424-430 create_object SCOUT for every player
>   432-454 if REGICIDE: KING, VILLAGER, CASTLE
>   457-486 create_object RELIC
>   491-503 create_object BERRY_TYPE for every player
>   506-519 create_object GOLD for every player
>   522-535 create_object GOLD for every player
>   538-551 create_object GOLD for every player
>   554-567 create_object STONE for every player
>   570-583 create_object STONE for every player
>   586-596 create_object SHEEP_TYPE for every player
>   598-610 create_object SHEEP_TYPE for every player
>   613-623 create_object SHEEP_TYPE
>   626-636 create_object BOAR for every player
>   638-647 create_object BOAR for every player
>   650-653 if DE_AVAILABLE / CLASSIC_STYLE / else: DLC_DEADTREE, TREE_G, PALMTREE
>   654 {
>   655 number_of_objects 1
>   656 set_gaia_object_only
>   657 set_place_for_every_player
>   658 min_distance_to_players 4
>   659 max_distance_to_players 6
>   660 set_circular_placement
>   661 min_distance_group_placement 2
>   662 }
>   664-667 if DE_AVAILABLE / CLASSIC_STYLE / else: DLC_DEADTREE, TREE_F, PALMTREE
>   668 {
>   669 number_of_objects 2
>   670 set_gaia_object_only
>   671 set_place_for_every_player
>   672 min_distance_to_players 6
>   673 max_distance_to_players 9
>   674 set_circular_placement
>   675 min_distance_group_placement 2
>   676 }
>   678-681 if DE_AVAILABLE / CLASSIC_STYLE / else: DLC_DEADTREE, TREE_I, PALMTREE
>   ... more ...
>
> Names that exist: ATTR_LINE_OF_SIGHT = 1, SET_ATTRIBUTE = 0, MASKING_UNIT = 127, DLC_DESERTGRAVEL = 102, DIRT_FOUNDATION = 27, GRASS_CLIFFS = 16, BIRD_TYPE = 96, BERRY_TYPE = 59, SHEEP_TYPE = 594, CONQUERORS_CD, USERPATCH_1.4, USERPATCH_1.5, HD_EDITION_BASE, HD_EDITION_DLC, WOLOLOKINGDOMS, DLC_NO_WK.
>
> Actor areas that are taken: 1 (VILLAGER).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 397:
```rms
create_object CRATER {
  number_of_objects 10
  set_scaling_to_map_size
  temp_min_distance_group_placement 30
  avoid_forest_zone 2
  avoid_cliff_zone 3
}

create_object SKELETON {
  number_of_objects 50
  set_scaling_to_map_size
  temp_min_distance_group_placement 12
  avoid_forest_zone 2
  avoid_cliff_zone 3
}

create_object CACTUS {
  number_of_objects 50
  set_scaling_to_map_size
  temp_min_distance_group_placement 9
  avoid_forest_zone 2
  avoid_cliff_zone 3
}
```

---

### 236

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Look at `create_object RELIC`. Let this follow the number of players.
>
> The script has 177,557 characters in 6,216 lines. What stands where:
> 1-1983 before the first section: 0 blocks, 81 `if`
> 1984-2302 <PLAYER_SETUP>: 0 blocks, 5 `if`
> 2303-2377 <LAND_GENERATION>: 3 blocks, 0 `if`
> 2378-2408 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 2409-2722 <TERRAIN_GENERATION>: 25 blocks, 1 `if`
> 2723-2733 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 2734-6216 <OBJECTS_GENERATION>: 114 blocks, 51 `if`
>   ... more ...
>         5321 min_distance_to_players 1
>         5322 actor_area_to_place_in 2000
>         5324 actor_area 1000
>         5325 actor_area_radius 0
>         5327 avoid_actor_area 1000
>         5328 avoid_actor_area 5102
>         5329 avoid_actor_area 5103
>         5331-5338 if CENTRALISE_OBJECT / else
>         5339 }
>         5341-5389 if EW_DARK: VILLAGER, PH_COMPOSITE_OFF, HOUSE
>         5391 if EW_FEUDAL
>           5392-5398 create_object FARM for every player
>           5404-5454 if ENABLE_FORAGERS: PH_GENERIC_OFF, MILL, VILLAGER
>           5460-5509 if ENABLE_HUNTERS: PH_GENERIC_OFF, MILL, VILLAGER
>           5515-5564 if ENABLE_FISHERMEN: PH_GENERIC_OFF, MILL, VILLAGER
>           5570-5607 if ENABLE_DOCK: PH_GENERIC_ON
>           5613-5622 create_object PH_GENERIC_OFF for every player
>           5624-5641 create_object MINING_CAMP for every player
>           5643-5658 create_object VILLAGER for every player
>           5664-5690 create_object LUMBER_CAMP for every player
>           5692-5711 create_object VILLAGER for every player
>           5713-5723 create_object PH_GENERIC_OFF for every player
>           5729-5756 create_object LUMBER_CAMP for every player
>           5758-5778 create_object VILLAGER for every player
>           5780-5790 create_object PH_GENERIC_OFF for every player
>           5796-5824 create_object LUMBER_CAMP for every player
>           5826-5847 create_object VILLAGER for every player
>           5849-5859 create_object PH_GENERIC_OFF for every player
>           5861-5889 create_object HOUSE for every player
>           5891-5917 create_object BARRACKS for every player
>           5919-5947 create_object BLACKSMITH for every player
>         5948 endif of EW_FEUDAL
>       5949 endif of EMPIRE_WARS
>       5951 #define AESTHETICS
>       5952-5989 if AESTHETICS: BIRD_A, BIRD_B, SKELETON
>     5990 endif of EXTRA_STUFF
>     5992 if BALANCED_RELICS
>       5993 if LUDIKRIS_MAP
>         5994-6015 create_object RELIC
>       6016 else
>         6017-6156 create_object RELIC
>         6158-6213 create_object RELIC for every player
>       6214 endif of LUDIKRIS_MAP
>     6215 endif of BALANCED_RELICS
>   6216 endif of TERRAIN_DEBUGGING
>
> Names that exist: BASE_TERRAIN = 12, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF, CORNER_PIECE = 1093.
>
> Actor areas that are taken: 1130 (PH_GENERIC_ON), 1010 (PH_GENERIC_OFF), 1011 (MINING_CAMP), 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1310 (BARRACKS), 1320 (BLACKSMITH), 101 (RELIC).
>
> Lines 6158 to 6213:
> ```rms
> create_object RELIC
>         {
>           set_place_for_every_player
>           set_gaia_object_only
>             number_of_objects 1
>
>           find_closest
>           terrain_to_place_on BASE_TERRAIN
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
>           avoid_actor_area 5020 /* Map Edge */
>           avoid_actor_area 5040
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

Instead of lines 6158 to 6213:
> *[Map of 7,312 characters, whole in the lesson itself.]*

---

### 237

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: We also want to play this on Tiny and on the largest maps. Let the numbers follow the size.
>
> The script has 78,323 characters in 3,040 lines. What stands where:
> 1-141 before the first section: 0 blocks, 3 `if`
> 142-147 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 148-1049 <LAND_GENERATION>: 211 blocks, 1 `if`
> 1050-1101 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 1102-2617 <TERRAIN_GENERATION>: 80 blocks, 3 `if`
>   ... more ...
>   1245-1263 create_terrain DLC_MANGROVESHALLOW
>   1267-1292 create_terrain DLC_MANGROVESHALLOW
>   1293-1318 create_terrain DLC_MANGROVESHALLOW
>   1320-1325 create_terrain WATER
>   1326-1334 create_terrain MED_WATER
>   1335-1342 create_terrain MED_WATER
>   1343-1351 create_terrain MED_WATER
>   1352-1359 create_terrain WATER
>   1360-1366 create_terrain MED_WATER
>   1367-1374 create_terrain MED_WATER
>   1375-1382 create_terrain WATER
>   1383-1390 create_terrain MED_WATER
>   1393-1413 create_terrain WATER
>   1416-1422 create_terrain LEAVES
>   1423-1429 create_terrain LEAVES
>   1430-1448 create_terrain BEACH
>   1449-1467 create_terrain DESERT
>   1468-1491 create_terrain SHALLOW
>   1492-1497 create_terrain MAINLAND
>   1498-1503 create_terrain MAINLAND
>   1506-1512 create_terrain LEAVES
>   1513-1519 create_terrain LEAVES
>   1520-1526 create_terrain DESERT
>   1527-1545 create_terrain DESERT
>   1546-1551 create_terrain MAINLAND
>   1552-1557 create_terrain MAINLAND
>   1560-1569 create_terrain DESERT
>   1570-1591 create_terrain DESERT
>   1592-1598 create_terrain LEAVES
>   1599-1605 create_terrain LEAVES
>   1606-1611 create_terrain DESERT
>   1612-1617 create_terrain DESERT
>   1618-1623 create_terrain MAINLAND
>   1626-1632 if DRYLAND / else: GRASS, DLC_JUNGLEGRASS
>   1633 base_terrain MAINLAND
>   1634 land_percent rnd(5,7)
>   1635-1647 if GIGANTIC_MAP / HUGE_MAP / LARGE_MAP / MEDIUM_MAP / SMALL_MAP / ...
>   1648 height_limits 0 3
>   1649 clumping_factor rnd(12,25)
>   1650 spacing_to_other_terrain_types rnd(0,2)
>   1651 }
>   1653-1675 create_terrain GRASS2
>   1677-1699 create_terrain DLC_JUNGLELEAVES
>   1702-1723 create_terrain DLC_SAVANNAH
>   1724-1730 create_terrain DIRT3
>   ... more ...
> 2618-3040 <OBJECTS_GENERATION>: 27 blocks, 0 `if`
>
> Names that exist: MAINLAND = 76, GIGANTIC_MAP, LARGE_HUNT = 48, SMALL_HUNT = 1239, BIG_FISH2 = 455, BIG_FISH = 455, BIRD = 1028, HERDABLE = 1060, TERRAIN_BLOCKER = 1613, SAVANNAHLAND, DRYLAND.
>
> Actor areas that are taken: 50000 (TERRAIN_BLOCKER), 50001 (TERRAIN_BLOCKER), 50002 (TERRAIN_BLOCKER), 50003 (TERRAIN_BLOCKER), 50004 (TERRAIN_BLOCKER), 10005 (GOLD), 10006 (STONE), 100051 (GOLD), 100061 (STONE), 10007 (FORAGE).
>
> Lines 1520 to 1526:
> ```rms
> create_terrain DESERT
> {
> base_terrain MAINLAND
> land_percent 1
> number_of_clumps rnd(30,60)
> height_limits 0 0
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 1520 to 1526:
```rms
create_terrain DESERT
{
base_terrain MAINLAND
land_percent 1
if GIGANTIC_MAP
number_of_clumps rnd(50,100)
elseif HUGE_MAP
number_of_clumps rnd(50,100)
elseif LARGE_MAP
number_of_clumps rnd(40,80)
elseif MEDIUM_MAP
number_of_clumps rnd(30,60)
elseif SMALL_MAP
number_of_clumps rnd(20,40)
elseif TINY_MAP
number_of_clumps rnd(15,30)
endif
height_limits 0 0
}
```

---

### 238

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Dress the map up a little. I think of this: crater: 32 groups of 2.
>
> The script has 40,473 characters in 812 lines. What stands where:
> 1-59 before the first section: 0 blocks, 2 `if`
> 60-88 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 89-190 <LAND_GENERATION>: 10 blocks, 0 `if`
> 191-210 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 211-324 <TERRAIN_GENERATION>: 11 blocks, 1 `if`
> 325-433 <CONNECTION_GENERATION>: 8 blocks, 0 `if`
> 434-812 <OBJECTS_GENERATION>: 29 blocks, 1 `if`
>   436-444 create_object WALL
>   446-453 if REGICIDE: KING
>   455-460 create_object VILLAGER for every player
>   462-468 create_object BIRDS_A
>   469-475 create_object BIRDS_B
>   477-489 create_object CASTLE_RUINS
>   490-500 create_object RUBBLE_1_X_1
>   502-512 create_object T_WORKSHOP
>   514-529 create_object SIEGE_WORKSHOP
>   530-542 create_object BARRACKS_F
>   543-555 create_object BLACKSMITH
>   556-568 create_object STABLE
>   569-581 create_object ARCHERY_RANGE
>   583-594 create_object MARKET_STALL
>   596-606 create_object GOODS
>   608-622 create_object HOUSE_F
>   624-636 create_object RUBBLE_1_X_1
>   637-648 create_object RUBBLE_2_X_2
>   650-659 create_object RELIC
>   661-672 create_object HERDABLE_A
>   673-684 create_object HERDABLE_B
>   686-697 create_object HUNTABLE
>   699-710 create_object LURABLE_A
>   711-722 create_object LURABLE_B
>   724-730 create_object PREDATOR_A
>   731-737 create_object PREDATOR_B
>   739 if INFINITE_RESOURCES
>   740 else
>     741-757 create_object TEMPOBJECT
>     758-775 create_object STONE
>     776-793 create_object GOLD
>     794-811 create_object KERICEK
>   812 endif of INFINITE_RESOURCES
>
> Names that exist: LENGTH = 80, CASTLE_RUINS = 1837, MARKET_STALL = 2284, GOODS = 1321, T_WORKSHOP = 1647, TEMP_TERRAIN = 128, TEMPOBJECT = 278, PH_EXTENDEDSEASONS, PH_AUTUMN_B, PH_ASIAN_B, PH_ASIAN, PH_TROPHICALEAST, PH_TROPHICALSOUTH_B, PH_TROPHICALSOUTH, PH_FROZEN, PH_AUTUMN.
>
> Actor areas that are taken: 99 (WALL), 9999 (CASTLE_RUINS), 700 (T_WORKSHOP), 5000 (SIEGE_WORKSHOP), 5002 (MARKET_STALL), 660 (HOUSE_F), 666 (RUBBLE_1_X_1), 777 (RUBBLE_2_X_2), 6000 (TEMPOBJECT).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 648:
```rms
create_object CRATER
{
  number_of_objects           2      /* 1-4 CRATER per group */
  number_of_groups           32      /* 32 groups total */
  group_variance             2      /* CRATER randomly varied by up to the amount specified */
  set_scaling_to_map_size                  /* Scales with map size */
  temp_min_distance_group_placement   4        /* Avoids other CRATER within 4 tiles */
  set_gaia_object_only                  /* Belongs to Gaia */
  set_gaia_unconvertible                  /* Cannot be converted */
    make_indestructible                /* Makes object indestructible */
  min_distance_to_map_edge     (LENGTH / 4)  /* Limiting distance to map edge - Scaled for mapsize */
  actor_area               888      /* Actor area ID 888 */
}
```

---

### 239

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Look at `if GENERATE_LAND_5`. We also want to play this on Tiny and on the largest maps. Let the numbers follow the size.
>
> The script has 72,597 characters in 2,364 lines. What stands where:
> 1-82 before the first section: 0 blocks, 2 `if`
> 83-107 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 108-479 <LAND_GENERATION>: 2 blocks, 9 `if`
>   109 base_terrain WATER_SHALLOW
>   110 enable_waves 1
>   112-119 create_land
>   121 #const MAINLAND_LOCK_CHANCE 0
>   123 #include_drs includes/mainland.inc
>   125 if NOMAD_START
>     126-170 if 1_PLAYER_GAME / 2_PLAYER_GAME / 3_PLAYER_GAME / 4_PLAYER_GAME / 5_PLAYER_GAME / ...
>     172-211 if GENERATE_LAND_1
>     213-252 if GENERATE_LAND_2
>     254-293 if GENERATE_LAND_3
>     295-334 if GENERATE_LAND_4
>     336-346 if GENERATE_LAND_5
>     348-387 if GENERATE_LAND_6
>     389-428 if GENERATE_LAND_7
>     430-469 if GENERATE_LAND_8
>   470 else
>     471-477 create_player_lands
>   478 endif of NOMAD_START
> 480-489 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 490-493 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 494-1076 <TERRAIN_GENERATION>: 85 blocks, 1 `if`
> 1077-2364 <OBJECTS_GENERATION>: 53 blocks, 4 `if`
>
> Names that exist: GENERATE_LAND_5, COASTAL_TERRAIN = 0, AESTHETICS, EXTRA_STUFF, RELIC_DISTANCE = 0, RELIC_TYPE_UNRESTRICTED, STRAGGLER_DISTANCE = 0, STRAGGLER_GROUPS = 16, FRESHWATER_SPACING = 14, FRESHWATER_COUNT = 1024, FRESHWATER_HYBRID_PLACEMENT, HUNTABLE_NEUTRAL_SMALL_COUNT = 1024, HERDABLE_NEUTRAL_GROUPS = 1024, HERDABLE_NEUTRAL_COUNT = 1, HERDABLE_NEUTRAL_SMALL_GROUPS = 0, HERDABLE_NEUTRAL_SMALL_COUNT = 0.
>
> Actor areas that are taken: 0 (GRASS_SINGLE_GREEN), 8002 (PLACEHOLDER_HYBRID_TILE), 8003 (PLACEHOLDER_GENERIC), 8004 (PLACEHOLDER_HYBRID_TILE), 8005 (PLACEHOLDER_GENERIC), 1000 (FORAGE_BUSH), 11000 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1030 (HERDABLE_SMALL_B), 1035 (HERDABLE_B), 1040 (HUNTABLE_SMALL_B), 1045 (HUNTABLE_B), 1050 (LUREABLE_B).
>
> Lines 336 to 346:
> ```rms
> if GENERATE_LAND_5
>       create_land
>       {
>         terrain_type COASTAL_TERRAIN
>         number_of_tiles 0
>         base_size 0
>           land_position rnd(22,78) rnd(22,78)
>
>         assign_to AT_TEAM -10 0 0
>       }
> endif
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 336 to 346:
```rms
    if GENERATE_LAND_5
      create_land
      {
        terrain_type COASTAL_TERRAIN
        number_of_tiles 0
        base_size 0

        if MAPSIZE_MINI
          land_position rnd(25,75) rnd(25,75)
        elseif MAPSIZE_TINY
          land_position rnd(25,75) rnd(25,75)
        elseif MAPSIZE_SMALL
          land_position rnd(24,76) rnd(24,76)
        elseif MAPSIZE_MEDIUM
          land_position rnd(22,78) rnd(22,78)
        elseif MAPSIZE_NORMAL
          land_position rnd(20,80) rnd(20,80)
        elseif MAPSIZE_LARGE
          land_position rnd(19,81) rnd(19,81)
        elseif MAPSIZE_HUGE
          land_position rnd(18,82) rnd(18,82)
        elseif MAPSIZE_GIANT
          land_position rnd(18,82) rnd(18,82)
        elseif MAPSIZE_MASSIVE
          land_position rnd(17,83) rnd(17,83)
        elseif MAPSIZE_ENORMOUS
          land_position rnd(17,83) rnd(17,83)
        elseif MAPSIZE_COLOSSAL
          land_position rnd(16,84) rnd(16,84)
        elseif MAPSIZE_INCREDIBLE
          land_position rnd(16,84) rnd(16,84)
        elseif MAPSIZE_MONSTROUS
          land_position rnd(15,85) rnd(15,85)
        elseif MAPSIZE_LUDICROUS
          land_position rnd(15,85) rnd(15,85)
        endif

        assign_to AT_TEAM -10 0 0
      }
    endif
```

---

[Next page](grow_v1_12.md)
