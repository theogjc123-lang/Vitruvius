# For the next class: a finished map grows, piece by piece, page 22 of 34

### 451

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: In King of the Hill, the part with stone should be different from the other games.
>
> The script has 225,151 characters in 8,466 lines. What stands where:
> 1-1895 before the first section: 0 blocks, 75 `if`
> 1896-2214 <PLAYER_SETUP>: 0 blocks, 5 `if`
> 2215-2296 <LAND_GENERATION>: 2 blocks, 0 `if`
> 2297-2305 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 2306-4640 <TERRAIN_GENERATION>: 228 blocks, 12 `if`
> 4641-4651 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 4652-8466 <OBJECTS_GENERATION>: 128 blocks, 60 `if`
>   ... more ...
>       6972 avoid_actor_area 4100
>       6973 }
>       6975-6979 if SYMBIOSIS_C / else: UNGULATE_A, UNGULATE_B
>       6980 {
>       6981 set_place_for_every_player
>       6982 set_gaia_object_only
>       6983 actor_area_to_place_in 41
>       6985 actor_area 4100
>       6986 actor_area_radius 0
>       6988 avoid_actor_area 4100
>       6989 }
>       6991-7007 if MAJOR_UNGULATE: UNGULATE_A, UNGULATE_B
>     7008 endif of DEATH_MATCH
>     7010 if DEATH_MATCH
>     7011 else
>       7012-7043 create_object PREDATOR_A
>       7045-7072 create_object O_STRAGGLER
>     7073 endif of DEATH_MATCH
>     7075-7120 if LEGACY_RELICS: RELIC
>     7122 if INFINITE_RESOURCES
>     7123 else
>       7124-7152 create_object GOLD
>       7153-7165 create_object STONE
>       7167-7192 create_object STONE
>       7194-7219 create_object STONE
>     7220 endif of INFINITE_RESOURCES
>     7222-7232 create_object NERITIC_A
>     7234-7245 create_object NERITIC_A
>     7247-7262 create_object PH_WATER_ON
>     7264-7280 create_object PH_WATER_ON
>     7282-7295 create_object TREE_REEDS
>     7297-7312 create_object TREE_REEDS
>     7314 #define EXTRA_STUFF
>     7315 if EXTRA_STUFF
>       7316 if EMPIRE_WARS
>         7318-7321 dice: LM_A, LF_A
>         7323-7331 if CENTRALISE_OBJECT / else: LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF
>         7332 {
>         7333 set_place_for_every_player
>         7334 min_distance_to_players 1
>         7335 actor_area_to_place_in 2000
>         7337 actor_area 1000
>         7338 actor_area_radius 0
>         7340 avoid_actor_area 1000
>         7341 avoid_actor_area 5102
>   ... more ...
>
> Names that exist: ISLAND_TERRAIN = 76, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF, SYMBIOSIS_D.
>
> Actor areas that are taken: 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1310 (BARRACKS), 1320 (BLACKSMITH), 500 (PH_GENERIC_ON), 501 (PH_WATER_ON), 502 (PH_WATER_ON), 101 (RELIC).
>
> Lines 7153 to 7165:
> ```rms
> create_object STONE
>       {
>         number_of_objects 1024
>         temp_min_distance_group_placement 4
>         terrain_to_place_on ISLAND_TERRAIN
>           max_distance_to_other_zones 4
>
>         avoid_forest_zone 2
>         avoid_cliff_zone 2
>
>         actor_area 120
>         actor_area_radius 12
>       }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** What stands after `if KING_OT_HILL` counts in that mode, and what stands after `else` in all other games. They stay as they were. `temp_min_distance_group_placement` keeps the groups of one block apart.

Instead of lines 7153 to 7165:
```rms
      create_object STONE
      {
        number_of_objects 1024
        temp_min_distance_group_placement 4
        terrain_to_place_on ISLAND_TERRAIN

        if KING_OT_HILL
          if TINY_MAP
            max_distance_to_other_zones 1
          elseif SMALL_MAP
            max_distance_to_other_zones 2
          elseif MEDIUM_MAP
            max_distance_to_other_zones 3
          else
            max_distance_to_other_zones 4
          endif
        else
          max_distance_to_other_zones 4
        endif

        avoid_forest_zone 2
        avoid_cliff_zone 2

        actor_area 120
        actor_area_radius 12
      }
```

---

### 452

> **They ask:** Make sure that the players can reach each other.
>
> > *[Map of 6,392 characters, whole in the lesson itself.]*

**Vitruvius:** After the block `create_terrain GRASS`, put this in:

```rms
<CONNECTION_GENERATION>

if TINY_MAP
  create_connect_all_players_land {
    replace_terrain WATER SHALLOW
    replace_terrain MED_WATER SHALLOW
    terrain_cost WATER 10
    terrain_cost MED_WATER 100
    terrain_size SHALLOW 4 0
  }
elseif SMALL_MAP
  create_connect_all_players_land {
    replace_terrain WATER SHALLOW
    replace_terrain MED_WATER SHALLOW
    terrain_cost WATER 10
    terrain_cost MED_WATER 100
    terrain_size SHALLOW 2 0
  }
else
  create_connect_teams_lands {
    replace_terrain WATER SHALLOW
    replace_terrain MED_WATER SHALLOW
    terrain_cost WATER 10
    terrain_cost MED_WATER 100
    if MEDIUM_MAP
      terrain_size SHALLOW 2 0
    elseif LARGE_MAP
      terrain_size SHALLOW 1 0
    else
      terrain_size SHALLOW 1 0
    endif
  }
endif
```

It is a section of its own, and it stands where the game expects it. I have read it, not played it.

---

### 453

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Let it work with Regicide as well. Other games must stay as they are.
>
> The script has 28,180 characters in 996 lines. What stands where:
> 1-9 before the first section: 0 blocks, 0 `if`
> 10-217 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 218-327 <LAND_GENERATION>: 9 blocks, 0 `if`
> 328-337 <TERRAIN_GENERATION>: 1 blocks, 0 `if`
> 338-464 <CONNECTION_GENERATION>: 7 blocks, 0 `if`
> 465-996 <OBJECTS_GENERATION>: 50 blocks, 1 `if`
>   467-470 create_object TOWN_CENTER for every player
>   473-479 create_object VILLAGER for every player
>   481-487 create_object SCOUT for every player
>   490-499 create_object SHEEP for every player
>   501-506 create_object FARM for every player
>   508-516 create_object HOUSE for every player
>   519-538 create_object GOLD for every player
>   541-558 create_object STONE for every player
>   560-588 create_object DLC_PIG for every player
>   590-621 create_object DEER for every player
>   623-633 create_object BOAR for every player
>   636-648 create_object FORAGE
>   650-659 create_object DEER
>   661-670 create_object WOLF
>   674-679 create_object MAP_REVEALER for every player
>   681-693 if KING_OT_HILL / else: MONUMENT
>   695-701 create_object LONG_SWORDSMAN
>   704-713 create_object SPAWN_MONASTERY
>   714-720 create_object RELIC for every player
>   721-728 create_object SPAWN_MARKET_C
>   729-736 create_object SPAWN_TRADE_WORKSHOP
>   737-744 create_object SPAWN_FORTRESS_CASTLE
>   745-752 create_object SPAWN_UNIVERSITY
>   753-760 create_object SPAWN_SIEGE_WORKSHOP
>   761-768 create_object SPAWN_BLACKSMITH
>   769-776 create_object SPAWN_BARRACKS_C
>   777-784 create_object SPAWN_STABLE_C
>   787-794 create_object SPAWN_TRADE_WORKSHOP
>   795-802 create_object SPAWN_BLACKSMITH_F
>   803-810 create_object SPAWN_STABLE_F
>   811-818 create_object SPAWN_BARRACKS_F
>   819-826 create_object SPAWN_ARCHERY_RANGE
>   829-837 create_object SPAWN_MARKET
>   838-846 create_object SPAWN_BARRACKS
>   847-855 create_object SPAWN_STABLE
>   857-865 create_object FOLWARK
>   866-874 create_object SPAWN_MILL_F
>   875-883 create_object SPAWN_MILL
>   887-894 create_object SPAWN_HOUSE_C
>   895-902 create_object SPAWN_HOUSE_F
>   903-910 create_object SPAWN_GUARD_TOWER
>   912-918 create_object SPAWN_HOUSE_F
>   919-927 create_object SPAWN_WATCH_TOWER
>   929-937 create_object SPAWN_HOUSE_F
>   938-946 create_object SPAWN_HOUSE
>   ... more ...
>
> Names that exist: RUBBLE_OUTPOST = 1405, SPAWN_OUTPOST = 1700, RUBBLE_WATCH_TOWER = 1436, SPAWN_WATCH_TOWER = 1696, RUBBLE_GUARD_TOWER = 1437, SPAWN_GUARD_TOWER = 1695, RUBBLE_MILL = 1404, SPAWN_MILL = 1694, RUBBLE_MILL_F = 1411, SPAWN_MILL_F = 1693, RUBBLE_FOLWARK = 1528, SPAWN_FOLWARK = 1654, FOLWARK = 1734, RUBBLE_BARRACKS = 1402, SPAWN_BARRACKS = 1645, RUBBLE_ARCHERY_RANGE = 1415.
>
> Actor areas that are taken: 87 (GOLD), 89 (STONE), 2 (SPAWN_MONASTERY).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** All of it stands in `if REGICIDE`, so every other game stays as it was. `set_place_for_every_player` gives the same to each player.

After line 488:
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
    min_distance_to_players 8
    set_circular_placement
    find_closest
    min_distance_group_placement 4
    terrain_to_place_on ROAD
  }
endif
```

---

### 454

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add loose trees. I think of this: deadtree: 2 for every player, at least 4 tiles from the players; deadtree: 3 for every player, at least 6 tiles from the players.
>
> The script has 15,518 characters in 666 lines. What stands where:
> 1-8 before the first section: 0 blocks, 0 `if`
> 9-14 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 15-42 <LAND_GENERATION>: 2 blocks, 0 `if`
> 43-61 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 62-225 <TERRAIN_GENERATION>: 19 blocks, 0 `if`
> 226-666 <OBJECTS_GENERATION>: 28 blocks, 2 `if`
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
>   401-417 create_object GOLD
>   420-433 create_object GOLD for every player
>   436-449 create_object GOLD for every player
>   452-465 create_object STONE for every player
>   468-487 create_object STONE for every player
>   490-498 create_object DLC_PIG for every player
>   499-523 create_object DLC_GOAT for every player
>   525-553 create_object DLC_IBEX for every player
>   555-563 create_object BOAR for every player
>   566-580 if LUDIKRIS_MAP: GOLD
>   583-611 create_object STONE
>   613-631 create_object WOLF for every player
>   634-647 create_object WOLF
>   650-660 create_object DLC_DEADTREE
>   663-666 create_object DLC_VULTURE
>
> Names that exist: FLAME4 = 1336, FLAME3 = 1335, FLAME2 = 1334, FLAME1 = 1333, METEOR = 1323, SMOKE = 1308, ROCK_WET = 82, GRAVEL_DRY = 70, GRAVEL_WET = 81, GRASS_CLIFFS = 16.
>
> Actor areas that are taken: 666 (SMOKE).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

After line 398:
```rms
/* straggler trees */
create_object DLC_DEADTREE {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 5
  set_circular_placement
  min_distance_group_placement 1
}
create_object DLC_DEADTREE {
  number_of_objects 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
  set_circular_placement
  min_distance_group_placement 1
}
```

---

### 455

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: I want relics on this map, out in the open.
>
> The script has 30,560 characters in 1,536 lines. What stands where:
> 1-17 before the first section: 0 blocks, 2 `if`
> 18-79 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 80-1058 <LAND_GENERATION>: 38 blocks, 2 `if`
> 1059-1080 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 1081-1155 <TERRAIN_GENERATION>: 9 blocks, 0 `if`
> 1156-1198 <CONNECTION_GENERATION>: 0 blocks, 2 `if`
> 1199-1536 <OBJECTS_GENERATION>: 23 blocks, 5 `if`
>     1201 #const SEA_TOWER 785
>     1202 #const JUNK_SHIP 15
>     1203 #const PERCH_FISH 53
>     1204 #const OUTLAW 158
>     1205 #const ICE_PATCH 728
>     1206 #const FLAT_BOAT 438
>     1209 #const REED_TREE 1350
>     1210-1219 if DE_AVAILABLE: REED_TREE
>     1221-1234 if DE_AVAILABLE / else: DLC_COW, TOWN_CENTER
>     1236-1244 create_object SEA_TOWER for every player
>     1246-1252 create_object VILLAGER for every player
>     1255-1260 create_object ABGAL for every player
>     1264-1272 if REGICIDE: KING
>     1275 if DE_AVAILABLE
>       1276-1285 create_object FORAGE for every player
>       1286-1295 create_object GOLD for every player
>       1296-1305 create_object STONE for every player
>       1306-1316 create_object OAKTREE for every player
>     1317 elseif UP_EXTENSION
>       1318-1326 create_object FORAGE for every player
>       1327-1335 create_object GOLD for every player
>       1336-1344 create_object STONE for every player
>     1345 else
>       1346-1356 create_object FORAGE for every player
>       1357-1370 create_object GOLD for every player
>       1371-1382 create_object STONE for every player
>     1383 endif of DE_AVAILABLE
>     1386-1395 create_object SHEEP for every player
>     1398-1406 create_object BOAR for every player
>     1410-1416 create_object DORADO
>     1417-1423 create_object MARLIN1
>     1426-1431 create_object MAP_REVEALER for every player
>     1432 #const ROCK_KOTH 40
>     1433-1438 create_object MAP_REVEALER for every player
>     1439-1450 create_object GOLD
>     1451-1461 if NO_CENTER / else: OUTLAW
>     1464-1468 create_object MACAW
>     1472-1484 create_object SEA_ROCKS_1
>     1486-1498 create_object SEA_ROCKS_2
>     1500-1536 if DE_AVAILABLE / else: SEA_ROCKS_2, SEA_ROCKS_1, SHIPWRECK, SHIPWRECK2
>   1536 endif of DE_AVAILABLE
>
> Names that exist: ROCK_KOTH = 40, REED_TREE = 1350, FLAT_BOAT = 438, ICE_PATCH = 728, OUTLAW = 158, PERCH_FISH = 53, JUNK_SHIP = 15, SEA_TOWER = 785, DLC_WETBEACH = 107, NO_CENTER, 2v2v2v2, 4v4, 2v2v2, 3v3, 12%_H, 12%_G.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

After line 1261:
```rms
/* Personal relic to supply extra gold */
create_object RELIC
{
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 13
  max_distance_to_players 15
}
```

---

### 456

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: I want steep rock that armies must walk around.
>
> The script has 16,475 characters in 793 lines. What stands where:
> 1-6 before the first section: 0 blocks, 0 `if`
> 7-10 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 11-70 <LAND_GENERATION>: 2 blocks, 0 `if`
> 71-250 <TERRAIN_GENERATION>: 2 blocks, 5 `if`
> 251-775 <OBJECTS_GENERATION>: 28 blocks, 12 `if`
> 776-793 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: ALPINE_MAP, DESERT_MAP.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 793:
```rms
<CLIFF_GENERATION>

min_number_of_cliffs 3
max_number_of_cliffs 5
min_length_of_cliff  4
max_length_of_cliff  5
cliff_curliness      10
min_distance_cliffs  3
```

---

### 457

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make this fit for every map size.
>
> The script has 34,504 characters in 1,853 lines. What stands where:
> 2-7 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 8-146 <LAND_GENERATION>: 7 blocks, 0 `if`
>   9 #define SHELLGAME1_MAP
>   11 base_terrain WATER
>   13-26 create_player_lands
>   28-47 create_land
>   49-68 create_land
>   70-81 create_land
>   83-102 create_land
>   104-123 create_land
>   125-144 create_land
> 147-657 <TERRAIN_GENERATION>: 38 blocks, 0 `if`
> 658-1853 <OBJECTS_GENERATION>: 74 blocks, 16 `if`
>
> Names that exist: APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP, STONELIKESHIT.
>
> Lines 70 to 81:
> ```rms
> create_land
> {
>      terrain_type GRASS
>      number_of_tiles 360
>
>      border_fuzziness 10
>      right_border 70
>      top_border 85
>      bottom_border 0
>      left_border 0
>      other_zone_avoidance_distance 5
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 70 to 81:
```rms
create_land
{
     terrain_type GRASS
if LARGE_MAP
     number_of_tiles 520
elseif HUGE_MAP
     number_of_tiles 640
elseif GIGANTIC_MAP
     number_of_tiles 720
else
     number_of_tiles 360
endif

     border_fuzziness 10
     right_border 70
     top_border 85
     bottom_border 0
     left_border 0
     other_zone_avoidance_distance 5
}
```

---

### 458

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Death Match should do without the part with crocodile, o straggler. Every other game keeps it.
>
> The script has 259,309 characters in 9,562 lines. What stands where:
> 1-1924 before the first section: 0 blocks, 75 `if`
> 1925-2237 <PLAYER_SETUP>: 0 blocks, 7 `if`
> 2238-2311 <LAND_GENERATION>: 3 blocks, 1 `if`
> 2312-2342 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 2343-2377 <CLIFF_GENERATION>: 0 blocks, 1 `if`
> 2378-5320 <TERRAIN_GENERATION>: 276 blocks, 21 `if`
> 5321-9562 <OBJECTS_GENERATION>: 137 blocks, 71 `if`
>   ... more ...
>         7608 actor_area_to_place_in 4000
>         7610 actor_area 40
>         7611 actor_area_radius 0
>         7613 avoid_actor_area 20
>         7614 avoid_actor_area 21
>         7615 avoid_actor_area 40
>         7616 }
>         7618-7622 if SYMBIOSIS_C / else: UNGULATE_B, UNGULATE_A
>         7623 {
>         7624 set_place_for_every_player
>         7625 set_gaia_object_only
>         7626 actor_area_to_place_in 4000
>         7628 actor_area 40
>         7629 actor_area_radius 0
>         7631 avoid_actor_area 20
>         7632 avoid_actor_area 21
>         7633 avoid_actor_area 40
>         7634 }
>         7636-7640 if RANDOM_UNGULATE
>         7642-7660 if MAJOR_UNGULATE: UNGULATE_B, UNGULATE_A
>       7661 endif of DEATH_MATCH
>     7662 endif of NOMAD_START
>     7664-7678 create_object CROCODILE
>     7680-7706 create_object O_STRAGGLER
>     7708-7727 if LEGACY_RELICS: PH_COMPOSITE_ON
>     7729-7739 create_object NERITIC_A
>     7741-7752 create_object NERITIC_A
>     7754-7768 create_object PH_HYBRID_ON
>     7770-7786 create_object PH_HYBRID_ON
>     7788-7802 create_object TREE_REEDS
>     7804-7820 create_object TREE_REEDS
>     7822 #define EXTRA_STUFF
>     7823 if EXTRA_STUFF
>       7824 if EMPIRE_WARS_MODE
>         7826-7829 dice: LM_A, LF_A
>         7831-7839 if CENTRALISE_OBJECT / else: LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF
>         7840 {
>         7841 set_place_for_every_player
>         7842 min_distance_to_players 1
>         7843 actor_area_to_place_in 2000
>         7845 actor_area 1000
>         7846 actor_area_radius 0
>         7848 avoid_actor_area 1000
>         7849 avoid_actor_area 5102
>         7850 avoid_actor_area 5103
>   ... more ...
>
> Names that exist: CROCODILE = 1031, TERRAIN_SHALLOWS = 4, BASE_TERRAIN = 100, O_STRAGGLER = 1248, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A.
>
> Actor areas that are taken: 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1300 (HOUSE), 1310 (BARRACKS), 1320 (BLACKSMITH), 500 (PH_GENERIC_ON), 501 (PH_GENERIC_ON), 502 (PH_LAND_ON), 503 (PH_LAND_ON), 504 (TREE_DEAD), 505 (PH_LAND_ON), 506 (PH_HYBRID_ON), 101 (RELIC).
>
> Lines 7664 to 7706:
> ```rms
> create_object CROCODILE
>       {
>         number_of_objects 1024
>         temp_min_distance_group_placement 16
>         terrain_to_place_on TERRAIN_SHALLOWS
>
>         avoid_forest_zone 2
>         avoid_cliff_zone 2
>         min_distance_to_map_edge 2
>
>         actor_area 50
>         actor_area_radius 2
>
>         avoid_actor_area 5042 /* Middle Shallows */
>       }
>
>       create_object O_STRAGGLER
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

Instead of lines 7664 to 7706:
```rms
    if DEATH_MATCH
    else
      create_object CROCODILE
      {
        number_of_objects 1024
        temp_min_distance_group_placement 16
        terrain_to_place_on TERRAIN_SHALLOWS

        avoid_forest_zone 2
        avoid_cliff_zone 2
        min_distance_to_map_edge 2

        actor_area 50
        actor_area_radius 2

        avoid_actor_area 5042 /* Middle Shallows */
      }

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

### 459

> **They ask:** Give every player something to hunt.
>
> > *[Map of 4,924 characters, whole in the lesson itself.]*

**Vitruvius:** After the second block `create_object SHEEP`, put this in:

```rms
create_object DEER
{
number_of_objects 8
number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 16
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

> **They ask:** Now this: Make fishing worth the boats.

**Vitruvius:** After the `end_random`, put this in:

```rms
create_object DORADO
{
if CAPTAINFINDECENT
  number_of_objects 13
elseif CAPTAINFINBAD
  number_of_objects 12
endif

  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 4
     min_distance_group_placement 4
}
create_object TUNA
{
if CAPTAINFINDECENT
  number_of_objects 13
elseif CAPTAINFINBAD
  number_of_objects 12
endif

  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 4
     min_distance_group_placement 4
}
create_object SNAPPER
{
if CAPTAINFINDECENT
  number_of_objects 13
elseif CAPTAINFINBAD
  number_of_objects 12
endif

  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 4
     min_distance_group_placement 4
}

create_object SHORE_FISH
{
  number_of_objects 25
     set_scaling_to_map_size
     min_distance_group_placement 5
     set_gaia_object_only
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_scaling_to_map_size` makes the number grow with the map.

> **They ask:** Thank you. Next: Add woods. I think of this: palm desert, 18 percent in 100 clumps.

**Vitruvius:** After the third block `create_terrain DESERT`, put this in:

```rms
create_terrain PALM_DESERT
{
base_terrain DESERT
land_percent 18
number_of_clumps 100
spacing_to_other_terrain_types 2
set_avoid_player_start_areas
}
```

Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`. `set_avoid_player_start_areas` keeps it away from the towns.

> **They ask:** That works. Give the players something in the field to fight for.

**Vitruvius:** After the block `create_object STONE`, put this in:

```rms
create_object STONE
{
if TINY_MAP
  number_of_groups 2
  number_of_objects 4
elseif SMALL_MAP
  number_of_groups 3
  number_of_objects 4
elseif MEDIUM_MAP
  number_of_groups 4
  number_of_objects 5
elseif LARGE_MAP
  number_of_groups 5
  number_of_objects 5
elseif HUGE_MAP
  number_of_groups 7
  number_of_objects 5
else
  number_of_groups 8
  number_of_objects 5
endif

  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 30
  temp_min_distance_group_placement 32
max_distance_to_other_zones 7
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

> **They ask:** That is all. Give me the whole map now, please.

**Vitruvius:** Here it is, with game near every town, fish, the woods and mines in the field in their places:

> *[Map of 6,660 characters, whole in the lesson itself.]*

I have read it, not played it. Make it a few times and look at it before you show it to friends.

---

### 460

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: It works, but it looks empty. Add ornaments. I think of this: skeleton: 1.
>
> The script has 76,832 characters in 4,237 lines. What stands where:
> 4-9 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 10-697 <LAND_GENERATION>: 55 blocks, 0 `if`
> 698-1229 <TERRAIN_GENERATION>: 51 blocks, 0 `if`
> 1230-1263 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 1264-4237 <OBJECTS_GENERATION>: 250 blocks, 3 `if`
>   ... more ...
>   1503-1521 create_object MAP_REVEALER
>   1523-1531 create_object MAP_REVEALER
>   1533-1541 create_object STRANGETRADE
>   1543-1551 create_object SIEGE_WORKSHOP
>   1553-1563 create_object MAP_REVEALER
>   1565-1573 create_object SKELETON
>   1575-1584 create_object MRTORCH
>   1586-1594 create_object GOODSIES
>   1596-1604 create_object SOMEBARRELS
>   1606-1616 create_object DLC_SHOTELWARRIOR
>   1618-1626 create_object BAOBAB_TREE
>   1628-1636 create_object ACACIA_TREE
>   1640-1649 create_object MAP_REVEALER
>   1651-1659 create_object MAP_REVEALER
>   1661-1669 create_object MAP_REVEALER
>   1671-1680 create_object DLC_STELAE_C
>   1682-1691 create_object MAP_REVEALER
>   1693-1711 create_object MAP_REVEALER
>   1713-1721 create_object MAP_REVEALER
>   1723-1731 create_object STRANGETRADE
>   1733-1741 create_object SIEGE_WORKSHOP
>   1743-1753 create_object MAP_REVEALER
>   1756-1765 create_object MRTORCH
>   1767-1775 create_object GOODSIES
>   1777-1785 create_object SOMEBARRELS
>   1787-1797 create_object DLC_SHOTELWARRIOR
>   1799-1807 create_object BAOBAB_TREE
>   1809-1817 create_object ACACIA_TREE
>   1821-1831 create_object MAP_REVEALER
>   1833-1841 create_object MAP_REVEALER
>   1843-1851 create_object MAP_REVEALER
>   1853-1862 create_object DLC_STELAE_C
>   1864-1873 create_object MAP_REVEALER
>   1875-1893 create_object MAP_REVEALER
>   1895-1903 create_object MAP_REVEALER
>   1905-1913 create_object STRANGETRADE
>   1915-1923 create_object SIEGE_WORKSHOP
>   1925-1935 create_object MAP_REVEALER
>   1937-1945 create_object SKELETON
>   1947-1956 create_object MRTORCH
>   1958-1966 create_object GOODSIES
>   1968-1976 create_object SOMEBARRELS
>   1978-1988 create_object DLC_SHOTELWARRIOR
>   1990-1998 create_object BAOBAB_TREE
>   2000-2008 create_object ACACIA_TREE
>   ... more ...
>
> Names that exist: 18_MILITARYBUILD, 13_MILITARYBUILD, 8_MILITARYBUILD, AXUM_12VERYFAR, AXUM_12FAR, AXUM_12OUTSIDE, AXUM_12MEDIUM, AXUM_8OUTSIDE, STRANGEROOM, ECOCAMPTERRAIN = 46, CENTRALBUILDING = 1378, BLANKOBJECT = 647, PEKNASOCHA = 1279, SOMEBARRELS = 1330, NICEPAV_C = 626, NICEPAV_B = 625.
>
> Actor areas that are taken: 125 (MAP_REVEALER), 130 (MAP_REVEALER), 132 (MAP_REVEALER), 133 (MAP_REVEALER), 131 (DLC_STELAE_C), 134 (MAP_REVEALER), 137 (MAP_REVEALER), 135 (MAP_REVEALER), 3374 (BARRACKS), 3375 (ARCHERY_RANGE), 11 (FLAG_C), 2010 (BLANKOBJECT), 2009 (HEAVY_SCORPION), 2011 (STRANGETRADE), 1781 (CASTLE), 1782 (DLC_CAMELARCHER).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 1754:
```rms
create_object SKELETON
{
  number_of_objects 1
  number_of_groups 5
  set_gaia_object_only
  actor_area_to_place_in 33
  temp_min_distance_group_placement 2
  avoid_actor_area 3373
}
```

---

### 461

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Let this follow the number of players.
>
> The script has 31,186 characters in 1,082 lines. What stands where:
> 1-239 before the first section: 0 blocks, 0 `if`
> 240-245 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 246-333 <LAND_GENERATION>: 6 blocks, 3 `if`
> 334-359 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
>   336-350 create_elevation 3
>   353-357 create_elevation 2
> 360-510 <TERRAIN_GENERATION>: 47 blocks, 1 `if`
> 511-537 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 538-1082 <OBJECTS_GENERATION>: 33 blocks, 4 `if`
>
> Names that exist: LAND_B = 77, ONGRID_PLACEHOLDER_2 = 1613, ONGRID_PLACEHOLDER = 278, PLACEHOLDER_2 = 69, PLACEHOLDER_1 = 68, SHOREFISH_TYPE = 69, BIRD_TYPE = 1056, PREDATOR_TYPE = 126, DEER_TYPE = 65, BOAR_TYPE = 48, SHEEP_IS_COW, SHEEP_TYPE = 1245, BERRY_TYPE = 59, ALPINE_ANIMALS, ARID_ANIMALS, JUNGLE_ANIMALS.
>
> Actor areas that are taken: 1040 (TOWN_CENTER), 1014 (ONGRID_PLACEHOLDER_2), 1018 (ONGRID_PLACEHOLDER_2), 1022 (ONGRID_PLACEHOLDER_2), 1026 (ONGRID_PLACEHOLDER_2), 1030 (ONGRID_PLACEHOLDER_2), 1035 (ONGRID_PLACEHOLDER_2), 11 (BERRY_TYPE), 6 (SHEEP_TYPE).
>
> Lines 353 to 357:
> ```rms
> create_elevation 2 {
>   base_terrain LAND_B number_of_tiles 400 number_of_clumps 16
>   set_scale_by_groups
>   enable_balanced_elevation
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the numbers of players in order and takes the first that is true. For four players nothing changes.

Instead of lines 353 to 357:
```rms
create_elevation 2 {
  base_terrain LAND_B
  if 1_PLAYER_GAME  number_of_tiles 100 number_of_clumps 4
  elseif 2_PLAYER_GAME number_of_tiles 200 number_of_clumps 8
  elseif 3_PLAYER_GAME number_of_tiles 300 number_of_clumps 12
  elseif 4_PLAYER_GAME number_of_tiles 400 number_of_clumps 16
  elseif 5_PLAYER_GAME number_of_tiles 500 number_of_clumps 20
  elseif 6_PLAYER_GAME number_of_tiles 600 number_of_clumps 24
  elseif 7_PLAYER_GAME number_of_tiles 700 number_of_clumps 28
  elseif 8_PLAYER_GAME number_of_tiles 800 number_of_clumps 32
  endif
  set_scale_by_groups
  enable_balanced_elevation
}
```

---

### 462

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add the connections between the lands.
>
> The script has 31,059 characters in 1,066 lines. What stands where:
> 1-239 before the first section: 0 blocks, 0 `if`
> 240-245 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 246-333 <LAND_GENERATION>: 6 blocks, 3 `if`
> 334-368 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 369-521 <TERRAIN_GENERATION>: 47 blocks, 1 `if`
> 522-1066 <OBJECTS_GENERATION>: 33 blocks, 4 `if`
>
> Names that exist: PLACEHOLDER_2 = 69, HILL_A = 76, LAND_B = 77, LAND_A2 = 71, LAND_A1 = 5, FOREST_B = 20, FOREST_A = 56, ONGRID_PLACEHOLDER_2 = 1613, ONGRID_PLACEHOLDER = 278, PLACEHOLDER_1 = 68, SHOREFISH_TYPE = 69, BIRD_TYPE = 1056, PREDATOR_TYPE = 126, DEER_TYPE = 65, BOAR_TYPE = 48, SHEEP_IS_COW.
>
> Actor areas that are taken: 1040 (TOWN_CENTER), 1014 (ONGRID_PLACEHOLDER_2), 1018 (ONGRID_PLACEHOLDER_2), 1022 (ONGRID_PLACEHOLDER_2), 1026 (ONGRID_PLACEHOLDER_2), 1030 (ONGRID_PLACEHOLDER_2), 1035 (ONGRID_PLACEHOLDER_2), 11 (BERRY_TYPE), 6 (SHEEP_TYPE).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 519:
```rms
<CONNECTION_GENERATION>

/* terrains with cost 0 cannot be crossed */
create_connect_all_lands {
  replace_terrain LAND_A2 SHALLOW
  replace_terrain BEACH WATER
  replace_terrain FOREST_A WATER
  replace_terrain FOREST_B WATER

  terrain_cost LAND_A2 10
  terrain_cost BEACH 1
  terrain_cost WATER 1
  terrain_cost MED_WATER 1
  terrain_cost LAND_B 0
  terrain_cost HILL_A 0
  terrain_cost LAND_A1 0
  terrain_cost PLACEHOLDER_2 0
  terrain_cost FOREST_A 10
  terrain_cost FOREST_B 10

  terrain_size WATER 0 0
  terrain_size MED_WATER 0 0
  terrain_size BEACH 0 0
  terrain_size LAND_A2 3 1
}
```

---

### 463

> **They ask:** Add fish, please.
>
> > *[Map of 4,146 characters, whole in the lesson itself.]*

**Vitruvius:** After the block `create_object RELIC`, put this in:

```rms
create_object SHORE_FISH
{
number_of_objects 15
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 5
min_distance_group_placement 3
}

create_object SALMON
{
number_of_objects 15
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 7
min_distance_group_placement 3
terrain_to_place_on MED_WATER
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

> **They ask:** Good. Add hunting for each player.

**Vitruvius:** After the second block `create_object SHEEP`, put this in:

```rms
create_object DEER
{
number_of_objects 4
group_placement_radius 3
set_loose_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 16
max_distance_to_players 19
}

create_object BOAR
{
number_of_objects 1
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 14
max_distance_to_players 17
}

create_object BOAR
{
number_of_objects 1
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 14
max_distance_to_players 17
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

> **They ask:** Good. Give the players something in the field to fight for.

**Vitruvius:** After the block `create_object STONE`, put this in:

```rms
create_object GOLD
{
number_of_objects 3
number_of_groups 2
group_placement_radius 2
set_tight_grouping
set_gaia_object_only
min_distance_to_players 36
set_scaling_to_map_size
temp_min_distance_group_placement 22
min_distance_group_placement 7
}

create_object STONE
{
number_of_objects 3
number_of_groups 1
group_placement_radius 2
set_tight_grouping
set_gaia_object_only
min_distance_to_players 36
set_scaling_to_map_size
temp_min_distance_group_placement 26
min_distance_group_placement 7
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

> **They ask:** That works. Let it work with Regicide as well. Other games must stay as they are.

**Vitruvius:** After the second block `create_object PINETREE`, put this in:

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

> **They ask:** Now the whole file, with everything in it.

**Vitruvius:** Here it is, with fish, game near every town, mines in the field and Regicide in their places:

> *[Map of 5,828 characters, whole in the lesson itself.]*

I have read it, not played it. Make it a few times and look at it before you show it to friends.

---

### 464

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add woods.
>
> The script has 204,189 characters in 7,090 lines. What stands where:
> 1-1940 before the first section: 0 blocks, 75 `if`
> 1941-2253 <PLAYER_SETUP>: 0 blocks, 7 `if`
> 2254-2308 <LAND_GENERATION>: 3 blocks, 0 `if`
> 2309-2339 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 2340-2374 <CLIFF_GENERATION>: 0 blocks, 1 `if`
> 2375-2928 <TERRAIN_GENERATION>: 57 blocks, 1 `if`
>   ... more ...
>     2546-2554 create_terrain SPAWN_TERRAIN
>     2556-2564 create_terrain SPAWN_TERRAIN
>   2565 endif of COLLAPSE
>   2567-2574 create_terrain PLACEHOLDER_TERRAIN
>   2576-2583 create_terrain NEUTRAL_TRANSITION
>   2585-2592 create_terrain NEUTRAL_TRANSITION
>   2594-2601 create_terrain NEUTRAL_TRANSITION
>   2603-2610 create_terrain NEUTRAL_TRANSITION
>   2612-2618 create_terrain NEUTRAL_TERRAIN
>   2620-2627 create_terrain PLACEHOLDER_TERRAIN
>   2629-2636 create_terrain SPAWN_TRANSITION
>   2638-2645 create_terrain SPAWN_TRANSITION
>   2647-2654 create_terrain SPAWN_TRANSITION
>   2656-2663 create_terrain SPAWN_TRANSITION
>   2665-2671 create_terrain SPAWN_TERRAIN
>   2673-2680 create_terrain NEUTRAL_FOREST
>   2682-2689 create_terrain NEUTRAL_FOREST
>   2691-2697 create_terrain NEUTRAL_FOREST_VARIATION
>   2699-2706 create_terrain PLACEHOLDER_TERRAIN
>   2708-2715 create_terrain SPAWN_BLEND_A
>   2717-2723 create_terrain SPAWN_TERRAIN
>   2725-2733 create_terrain SPAWN_FOREST
>   2735 if COLLAPSE
>     2736-2743 create_terrain SPAWN_FOREST_BLEND
>     2745-2752 create_terrain SPAWN_FOREST_BLEND
>     2754-2761 create_terrain SPAWN_FOREST_BLEND
>     2763-2770 create_terrain SPAWN_FOREST_BLEND
>     2772-2779 create_terrain SPAWN_FOREST_BLEND
>     2781-2788 create_terrain SPAWN_FOREST_BLEND
>     2790-2797 create_terrain SPAWN_FOREST_BLEND
>     2799-2806 create_terrain SPAWN_FOREST_BLEND
>     2808-2815 create_terrain SPAWN_FOREST_BLEND
>     2817-2824 create_terrain SPAWN_FOREST_BLEND
>     2826-2833 create_terrain SPAWN_FOREST_BLEND
>     2835-2842 create_terrain SPAWN_FOREST_BLEND
>   2844 endif of COLLAPSE
>   2846-2855 create_terrain SPAWN_BLEND_C
>   2857-2864 create_terrain SPAWN_BLEND_D
>   2866-2873 create_terrain WATER_BLEND_A
>   2875-2882 create_terrain WATER_BLEND_B
>   2884-2891 create_terrain NEUTRAL_TERRAIN_BLEND_A
>   2893-2900 create_terrain NEUTRAL_TERRAIN_BLEND_B
>   2902-2909 create_terrain NEUTRAL_TERRAIN_BLEND_C
>   2911-2918 create_terrain NEUTRAL_FOREST_BLEND
>   2920-2927 create_terrain NEUTRAL_FOREST_BLEND
> 2929-2940 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 2941-7090 <OBJECTS_GENERATION>: 132 blocks, 64 `if`
>
> Names that exist: SPAWN_FOREST_BLEND = 3, SPAWN_FOREST = 88, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF.
>
> Actor areas that are taken: 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1300 (HOUSE), 1310 (BARRACKS), 1320 (BLACKSMITH), 500 (PH_LAND_ON), 501 (WELL), 502 (BARRELS), 503 (PH_WATER_ON), 101 (RELIC).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

After line 2843:
```rms
    create_terrain SPAWN_FOREST_BLEND
    {
      base_terrain SPAWN_FOREST
      land_percent 1
      number_of_clumps 64
      set_scale_by_groups
      terrain_mask 1
    }

    create_terrain SPAWN_FOREST_BLEND
    {
      base_terrain SPAWN_FOREST
      land_percent 1
      number_of_clumps 64
      set_scale_by_groups
      terrain_mask 1
    }

    create_terrain SPAWN_FOREST_BLEND
    {
      base_terrain SPAWN_FOREST
      land_percent 1
      number_of_clumps 64
      set_scale_by_groups
      terrain_mask 1
    }

    create_terrain SPAWN_FOREST_BLEND
    {
      base_terrain SPAWN_FOREST
      land_percent 1
      number_of_clumps 64
      set_scale_by_groups
      terrain_mask 1
    }
```

---

### 465

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make fishing worth the boats. I think of this: boxturtle, as many as find room.
>
> The script has 24,893 characters in 963 lines. What stands where:
> 1-5 before the first section: 0 blocks, 0 `if`
> 6-11 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 12-487 <LAND_GENERATION>: 19 blocks, 2 `if`
> 488-512 <ELEVATION_GENERATION>: 6 blocks, 0 `if`
> 513-615 <TERRAIN_GENERATION>: 45 blocks, 0 `if`
> 616-671 <CONNECTION_GENERATION>: 3 blocks, 1 `if`
> 672-963 <OBJECTS_GENERATION>: 25 blocks, 1 `if`
>   675-679 create_object DLC_DRAGONTREE
>   682-685 create_object TOWN_CENTER for every player
>   687-693 create_object VILLAGER for every player
>   695-701 create_object SCOUT for every player
>   703-711 if REGICIDE: KING
>   714-727 create_object DLC_ORANGEBUSH for every player
>   730-747 create_object GOLD for every player
>   750-767 create_object GOLD for every player
>   770-783 create_object STONE for every player
>   785-795 create_object BOAR for every player
>   797-807 create_object SHEEP for every player
>   808-820 create_object SHEEP for every player
>   822-836 create_object DLC_IBEX for every player
>   838-846 create_object DLC_DEADTREE for every player
>   850-861 create_object STONE
>   863-871 create_object STONE
>   873-883 create_object GOLD
>   885-891 create_object RELIC
>   893-903 create_object GOLD
>   905-910 create_object DLC_BEAR
>   912-918 create_object DEER
>   921-929 create_object OLIVE_TREE
>   930-938 create_object CYPRESS_TREE
>   939-947 create_object ITALIAN_PINETREE
>   949-952 create_object DLC_STORK
>   957-963 create_object FISH_PERCH
>
> Names that exist: ASSIGN_LAND_9, ASSIGN_LAND_1, ASSIGN_LAND_6, ASSIGN_LAND_4, ASSIGN_LAND_8, ASSIGN_LAND_2, ASSIGN_LAND_7, ASSIGN_LAND_3, ASSIGN_LAND_5, BALANCED_TEAMS, T1_DOWN, T1_UP, BEACH_BUILDABLE = 80, GRAVEL = 70.
>
> Actor areas that are taken: 14 (DLC_ORANGEBUSH), 15 (GOLD).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 956:
```rms
create_object DLC_BOXTURTLE {
  number_of_objects 9320
  set_gaia_object_only
  min_distance_group_placement  4
  temp_min_distance_group_placement 12
}
```

---

### 466

> **They ask:** Every player should have a herd.
>
> > *[Map of 6,972 characters, whole in the lesson itself.]*

**Vitruvius:** After the block `create_object FORAGE`, put this in:

```rms
create_object SHEEP {
  number_of_objects 1
  number_of_groups 4
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 2
  max_distance_to_players 4
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player. I have read it, not played it.

---

### 467

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make this fit for every map size.
>
> The script has 23,863 characters in 1,183 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-39 <LAND_GENERATION>: 2 blocks, 0 `if`
>   8 base_terrain GRASS3
>   10 #define ALPINE_MAP
>   11-22 create_land
>   24-38 create_player_lands
> 40-51 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 52-107 <TERRAIN_GENERATION>: 5 blocks, 0 `if`
> 108-1183 <OBJECTS_GENERATION>: 33 blocks, 46 `if`
>
> Names that exist: JUNGLE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 24 to 38:
> ```rms
> create_player_lands
> {
>   terrain_type DIRT
> base_size 8
> land_percent 100
> left_border 30
> right_border 30
> top_border 30
> bottom_border 30
> border_fuzziness 15
> clumping_factor 15
> other_zone_avoidance_distance 20
>
> zone 5
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 24 to 38:
```rms
create_player_lands
{
  terrain_type DIRT
base_size 8
land_percent 100
left_border 30
right_border 30
top_border 30
bottom_border 30
border_fuzziness 15
clumping_factor 15
if TINY_MAP
other_zone_avoidance_distance 14
else
other_zone_avoidance_distance 20
endif

zone 5
}
```

---

### 468

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add the connections between the lands.
>
> The script has 197,466 characters in 7,329 lines. What stands where:
> 1-1926 before the first section: 0 blocks, 75 `if`
> 1927-2245 <PLAYER_SETUP>: 0 blocks, 5 `if`
> 2246-2317 <LAND_GENERATION>: 1 blocks, 1 `if`
> 2318-2325 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 2326-4331 <TERRAIN_GENERATION>: 189 blocks, 12 `if`
> 4332-7329 <OBJECTS_GENERATION>: 105 blocks, 49 `if`
>
> Names that exist: BEACH = 2, RELIC_TERRAIN = 3, EDGE_TERRAIN = 100, EDGE_FOREST = 104, BASE_TERRAIN = 0, SPAWN_TERRAIN = 0, BEACH_TERRAIN = 2, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C.
>
> Actor areas that are taken: 1130 (PH_GENERIC_ON), 1010 (PH_GENERIC_OFF), 1011 (MINING_CAMP), 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1310 (BARRACKS), 1320 (BLACKSMITH), 101 (RELIC).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 4330:
```rms
<CONNECTION_GENERATION>
  create_connect_all_players_land
  {
    replace_terrain EDGE_FOREST RELIC_TERRAIN
    terrain_size EDGE_FOREST 1 0

    replace_terrain EDGE_TERRAIN RELIC_TERRAIN
    terrain_size EDGE_TERRAIN 1 0
  }

  create_connect_all_lands
  {
    terrain_size BASE_TERRAIN 1000 0
    terrain_size SPAWN_TERRAIN 1000 0

    replace_terrain BEACH BEACH_TERRAIN
    terrain_cost BEACH 1
    terrain_size BEACH 1000 0
  }
```

---

### 469

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add patches of other ground. I think of this: grass, 30 percent in 80 clumps; water, 20 percent in 100 clumps.
>
> The script has 17,936 characters in 898 lines. What stands where:
> 2-7 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 8-59 <LAND_GENERATION>: 4 blocks, 0 `if`
> 60-121 <TERRAIN_GENERATION>: 6 blocks, 0 `if`
>   63-71 create_terrain FOREST
>   73-80 create_terrain GRASS3
>   82-90 create_terrain PINE_FOREST
>   92-99 create_terrain GRASS2
>   101-108 create_terrain DIRT3
>   110-118 create_terrain JUNGLE
>   118 #define STANDARD_RESOURCES #define TEAM_RANDOM
> 122-898 <OBJECTS_GENERATION>: 24 blocks, 29 `if`
>
> Names that exist: PINE__, FOREST__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

After line 61:
```rms
create_terrain GRASS
{
base_terrain SHALLOW
number_of_clumps 80
land_percent 30
spacing_to_other_terrain_types 3
}

create_terrain WATER
{
base_terrain SHALLOW
number_of_clumps 100
spacing_to_other_terrain_types 1
land_percent 20
}
```

---

### 470

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Look at `create_object RELIC`. Let this follow the number of players.
>
> The script has 195,911 characters in 7,044 lines. What stands where:
> 1-1913 before the first section: 0 blocks, 75 `if`
> 1914-2236 <PLAYER_SETUP>: 0 blocks, 5 `if`
> 2237-2416 <LAND_GENERATION>: 7 blocks, 2 `if`
> 2417-2449 <ELEVATION_GENERATION>: 4 blocks, 0 `if`
> 2450-3297 <TERRAIN_GENERATION>: 105 blocks, 2 `if`
> 3298-3308 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 3309-7044 <OBJECTS_GENERATION>: 129 blocks, 51 `if`
>   ... more ...
>           6350-6387 if ENABLE_DOCK: PH_GENERIC_ON
>           6393-6402 create_object PH_GENERIC_OFF for every player
>           6404-6423 create_object MINING_CAMP for every player
>           6425-6437 create_object VILLAGER for every player
>           6443-6471 create_object LUMBER_CAMP for every player
>           6473-6493 create_object VILLAGER for every player
>           6495-6505 create_object PH_GENERIC_OFF for every player
>           6511-6540 create_object LUMBER_CAMP for every player
>           6542-6563 create_object VILLAGER for every player
>           6565-6575 create_object PH_GENERIC_OFF for every player
>           6581-6611 create_object LUMBER_CAMP for every player
>           6613-6635 create_object VILLAGER for every player
>           6637-6647 create_object PH_GENERIC_OFF for every player
>           6649-6677 create_object HOUSE for every player
>           6679-6705 create_object BARRACKS for every player
>           6707-6735 create_object BLACKSMITH for every player
>         6736 endif of EW_FEUDAL
>       6737 endif of EMPIRE_WARS
>       6739 #define AESTHETICS
>       6740 if AESTHETICS
>         6741-6745 create_object BIRD_A
>         6747-6751 create_object BIRD_B
>         6753-6766 create_object PH_LAND_ON
>         6768-6779 create_object GRAVE
>         6781-6792 create_object GRAVE
>         6794-6805 create_object GRAVE
>         6807-6810 dice: 2 chances
>         6811 {
>         6812 terrain_to_place_on CORNER_TERRAIN
>         6814 actor_area 501
>         6815 actor_area_radius 0
>         6817 avoid_actor_area 400
>         6818 avoid_actor_area 5020
>         6819 }
>       6820 endif of AESTHETICS
>     6821 endif of EXTRA_STUFF
>     6823 if BALANCED_RELICS
>       6824 if LUDIKRIS_MAP
>         6825-6845 create_object RELIC
>       6846 else
>         6847-6986 create_object RELIC
>         6988-7041 create_object RELIC for every player
>       7042 endif of LUDIKRIS_MAP
>     7043 endif of BALANCED_RELICS
>   7044 endif of TERRAIN_DEBUGGING
>
> Names that exist: AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF, RANDOM_FOREST_SELECTION, NO_SECOND_FOREST.
>
> Actor areas that are taken: 1011 (MINING_CAMP), 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1310 (BARRACKS), 1320 (BLACKSMITH), 500 (GRAVE), 501 (SHIPWRECK_B), 101 (RELIC).
>
> Lines 6988 to 7041:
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

Instead of lines 6988 to 7041:
> *[Map of 7,215 characters, whole in the lesson itself.]*

---

### 471

> **They ask:** There should be mines outside the towns, for the later game.
>
> > *[Map of 9,540 characters, whole in the lesson itself.]*

**Vitruvius:** After the line `#define HOVINKO`, put this in:

```rms
create_object GOLD /* extra */
{
  number_of_objects 4
  number_of_groups 6
  group_variance 1
  set_tight_grouping
  group_placement_radius 3
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_group_placement 5
  temp_min_distance_group_placement 10
  terrain_to_place_on DESERT
}
create_object STONE /* extra */
{
  number_of_objects 4
  number_of_groups 4
  group_variance 1
  set_tight_grouping
  group_placement_radius 3
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_group_placement 5
  temp_min_distance_group_placement 10
  terrain_to_place_on DESERT
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart. I have read it, not played it.

---

[Next page](grow_v1_23.md)
