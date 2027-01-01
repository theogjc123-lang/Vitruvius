# For the next class: a finished map grows, piece by piece, page 16 of 34

### 324

> **They ask:** Add woods. I think of this: jungle, 12 percent in 24 clumps.
>
> > *[Map of 14,481 characters, whole in the lesson itself.]*

**Vitruvius:** After the block `create_terrain BEACH`, put this in:

```rms
create_terrain JUNGLE
{
  base_terrain GRASS
  land_percent 12
  number_of_clumps 24
  set_scale_by_groups
  set_avoid_player_start_areas
  spacing_to_other_terrain_types 3
}
```

Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`. `set_avoid_player_start_areas` keeps it away from the towns. I have read it, not played it.

---

### 325

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The ground looks painted with one brush. Mix it. I think of this: market blend a in 16 clumps; market blend b in 64 clumps; market blend a in 16 clumps; market blend b in 64 clumps; market blend a in 16 clumps.
>
> The script has 194,795 characters in 6,946 lines. What stands where:
> 1-1987 before the first section: 0 blocks, 81 `if`
> 1988-2276 <PLAYER_SETUP>: 0 blocks, 5 `if`
> 2277-2486 <LAND_GENERATION>: 6 blocks, 0 `if`
> 2487-2546 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 2547-3072 <TERRAIN_GENERATION>: 56 blocks, 2 `if`
>   ... more ...
>     2670-2675 create_terrain MIDDLE_FOREST
>     2677-2682 create_terrain MIDDLE_FOREST
>     2684-2689 create_terrain MIDDLE_FOREST
>     2691-2696 create_terrain MIDDLE_FOREST
>     2698-2703 create_terrain MIDDLE_FOREST
>     2705-2710 create_terrain MIDDLE_FOREST
>   2711 endif of COLLAPSE
>   2713 if KING_OT_HILL
>     2714-2735 create_terrain KOTH_TERRAIN
>     2737-2750 create_terrain ROCK_TERRAIN
>     2752-2765 create_terrain MIDDLE_FOREST
>     2767-2773 create_terrain KOTH_TERRAIN
>   2774 endif of KING_OT_HILL
>   2776-2789 create_terrain MIDDLE_FOREST_VARIATION_A
>   2791-2804 create_terrain MIDDLE_FOREST_VARIATION_B
>   2806 if COLLAPSE
>     2807-2813 create_terrain MARKET_BLEND_A
>     2815-2821 create_terrain MARKET_BLEND_B
>     2823-2829 create_terrain MARKET_BLEND_A
>     2831-2837 create_terrain MARKET_BLEND_B
>     2839-2845 create_terrain MARKET_BLEND_A
>     2847-2853 create_terrain MARKET_BLEND_B
>     2856-2862 create_terrain MARKET_BLEND_A
>     2864-2870 create_terrain MARKET_BLEND_B
>     2872-2878 create_terrain MARKET_BLEND_A
>     2880-2886 create_terrain MARKET_BLEND_B
>     2888-2894 create_terrain MARKET_BLEND_A
>     2896-2902 create_terrain MARKET_BLEND_B
>     2904-2910 create_terrain MARKET_BLEND_A
>     2912-2918 create_terrain MARKET_BLEND_B
>     2920-2926 create_terrain MARKET_BLEND_A
>     2928-2934 create_terrain MARKET_BLEND_B
>     2936-2942 create_terrain MARKET_BLEND_A
>     2944-2950 create_terrain MARKET_BLEND_B
>     2952-2958 create_terrain MARKET_BLEND_A
>     2960-2966 create_terrain MARKET_BLEND_B
>     2968-2974 create_terrain MARKET_BLEND_A
>     2976-2982 create_terrain MARKET_BLEND_B
>     2984-2990 create_terrain MARKET_BLEND_A
>     2992-2998 create_terrain MARKET_BLEND_B
>     3000-3006 create_terrain MARKET_BLEND_A
>     3008-3014 create_terrain MARKET_BLEND_B
>   3015 endif of COLLAPSE
>   3017-3024 create_terrain BASE_BLEND_A
>   3026-3033 create_terrain BASE_BLEND_B
>   ... more ...
> 3073-3083 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 3084-6946 <OBJECTS_GENERATION>: 122 blocks, 55 `if`
>
> Names that exist: MARKET_BLEND_B = 9, MARKET_BLEND_A = 76, MARKET_TERRAIN = 25, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A.
>
> Actor areas that are taken: 1010 (PH_GENERIC_OFF), 1011 (MINING_CAMP), 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1300 (HOUSE), 1310 (BARRACKS), 1320 (BLACKSMITH), 101 (RELIC).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

After line 2854:
```rms
    create_terrain MARKET_BLEND_A
    {
      base_terrain MARKET_TERRAIN
      number_of_tiles 64
      number_of_clumps 16
      terrain_mask 1
    }

    create_terrain MARKET_BLEND_B
    {
      base_terrain MARKET_TERRAIN
      number_of_tiles 256
      number_of_clumps 64
      terrain_mask 1
    }

    create_terrain MARKET_BLEND_A
    {
      base_terrain MARKET_TERRAIN
      number_of_tiles 64
      number_of_clumps 16
      terrain_mask 1
    }

    create_terrain MARKET_BLEND_B
    {
      base_terrain MARKET_TERRAIN
      number_of_tiles 256
      number_of_clumps 64
      terrain_mask 1
    }

    create_terrain MARKET_BLEND_A
    {
      base_terrain MARKET_TERRAIN
      number_of_tiles 64
      number_of_clumps 16
      terrain_mask 1
    }

    create_terrain MARKET_BLEND_B
    {
      base_terrain MARKET_TERRAIN
      number_of_tiles 256
      number_of_clumps 64
      terrain_mask 1
    }
```

---

### 326

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: I want steep rock that armies must walk around.
>
> The script has 26,103 characters in 1,383 lines. What stands where:
> 1-56 before the first section: 0 blocks, 4 `if`
> 57-65 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 66-414 <LAND_GENERATION>: 12 blocks, 0 `if`
> 415-482 <ELEVATION_GENERATION>: 0 blocks, 6 `if`
> 483-660 <TERRAIN_GENERATION>: 18 blocks, 0 `if`
> 661-678 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 679-1383 <OBJECTS_GENERATION>: 69 blocks, 2 `if`
>
> Names that exist: GRASS_PATCH = 709, WILD_CAMEL = 835, ZEBRA = 65, GOAT = 594, ORANGE_BUSH = 59, DESERT_TREE_B = 351, DESERT_TREE_A = 351, IBEX = 65, COW = 594, SNOW_TREE_A = 413, SNOW_LEAVES = 34, JUNK_SHIP = 15, OUTLAW = 158, PERCH = 53, M_LUMBERJACK = 123, F_LUMBERJACK = 218.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 480:
```rms
<CLIFF_GENERATION>

if TINY_MAP
  min_number_of_cliffs 5
  max_number_of_cliffs 11
  min_length_of_cliff 4
  max_length_of_cliff 6
  cliff_curliness 25
  min_distance_cliffs 1
elseif SMALL_MAP
  min_number_of_cliffs 8
  max_number_of_cliffs 17
  min_length_of_cliff 4
  max_length_of_cliff 7
  cliff_curliness 25
  min_distance_cliffs 1
elseif MEDIUM_MAP
  min_number_of_cliffs 11
  max_number_of_cliffs 22
  min_length_of_cliff 5
  max_length_of_cliff 8
  cliff_curliness 25
  min_distance_cliffs 1
else
  min_number_of_cliffs 12
  max_number_of_cliffs 25
  min_length_of_cliff 6
  max_length_of_cliff 18
  cliff_curliness 25
  min_distance_cliffs 1
endif
```

---

### 327

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make fishing worth the boats. I think of this: tuna, as many as find room; dorado, as many as find room.
>
> The script has 13,372 characters in 602 lines. What stands where:
> 1-13 before the first section: 0 blocks, 0 `if`
> 14-20 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 21-48 <LAND_GENERATION>: 2 blocks, 0 `if`
> 49-187 <TERRAIN_GENERATION>: 18 blocks, 0 `if`
> 188-205 <CONNECTION_GENERATION>: 2 blocks, 0 `if`
> 206-602 <OBJECTS_GENERATION>: 28 blocks, 2 `if`
>   208-213 create_object TOWN_CENTER for every player
>   215-221 create_object VILLAGER for every player
>   223-229 create_object SCOUT for every player
>   231-253 if REGICIDE: KING, VILLAGER, CASTLE
>   255-257 if EMPIRE_WARS
>   259-284 create_object RELIC
>   287-299 create_object GOLD
>   302-311 create_object DOLPHIN
>   312-323 create_object DLC_CROCODILE
>   326-342 create_object GOLD for every player
>   345-360 create_object ONGRID_PLACEHOLDER for every player
>   361-366 create_object DLC_AFRICANBUSH_2 for every player
>   369-377 create_object JAVELINA for every player
>   380-400 create_object GOLD for every player
>   403-413 create_object STONE
>   415 if DEATH_MATCH
>   416 elseif DEFEND_WONDER
>   417 else
>     420-430 create_object DLC_GOOSE for every player
>     431-437 create_object DLC_GOOSE for every player
>     440-451 create_object DLC_GOOSE for every player
>     454-464 create_object DLC_GOOSE
>     467-481 create_object ONGRID_PLACEHOLDER
>     482-488 create_object DLC_AFRICANBUSH_2
>     491-501 create_object DLC_CROCODILE
>     504-513 create_object REED_TREE for every player
>     514-523 create_object REED_TREE for every player
>     540-551 create_object REED_TREE
>   553 endif of DEATH_MATCH
>   556-561 create_object SHORE_FISH
>   562-569 create_object DOLPHIN
>   572-575 create_object DLC_STORK
>   578-584 create_object SEA_ROCKS_1
>   585-591 create_object SEA_ROCKS_2
>
> Names that exist: ONGRID_PLACEHOLDER = 278, REED_TREE = 1350, DOLPHIN = 61, DLC_REEDSFOREST = 92, WET_SAND = 80.
>
> Actor areas that are taken: 1028 (TOWN_CENTER), 23 (GOLD), 10 (ONGRID_PLACEHOLDER), 6 (DLC_GOOSE), 11 (ONGRID_PLACEHOLDER).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 569:
```rms
create_object TUNA {
  number_of_objects 9320
  set_gaia_object_only
  max_distance_to_other_zones 5
  min_distance_group_placement 4
  temp_min_distance_group_placement 14
}
create_object DORADO {
  number_of_objects 9320
  set_gaia_object_only
  max_distance_to_other_zones 2
  min_distance_group_placement 4
  temp_min_distance_group_placement 10
}
```

---

### 328

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Put game into the open country. I think of this: deer, as many as find room, at least 45 tiles from the players.
>
> The script has 15,220 characters in 650 lines. What stands where:
> 1-6 before the first section: 0 blocks, 0 `if`
> 7-13 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 14-42 <LAND_GENERATION>: 2 blocks, 0 `if`
> 43-120 <TERRAIN_GENERATION>: 17 blocks, 0 `if`
> 121-218 <CONNECTION_GENERATION>: 5 blocks, 0 `if`
> 219-650 <OBJECTS_GENERATION>: 28 blocks, 1 `if`
>   221 #const REED_TREE 1350
>   222 #const BLANKOBJECT 647
>   224-230 create_object REED_TREE
>   232-239 create_object BLANKOBJECT
>   240-247 create_object BLANKOBJECT
>   249-252 create_object TOWN_CENTER for every player
>   254-260 create_object VILLAGER for every player
>   262-268 create_object SCOUT for every player
>   270-292 if REGICIDE: KING, VILLAGER, CASTLE
>   295-307 create_object FORAGE for every player
>   310-324 create_object GOLD for every player
>   327-339 create_object STONE for every player
>   342-362 create_object GOLD for every player
>   365-379 create_object STONE for every player
>   382-390 create_object TURKEY for every player
>   392-403 create_object JAVELINA for every player
>   406-419 create_object TURKEY for every player
>   422-430 create_object PALMTREE for every player
>   431-439 create_object PALMTREE for every player
>   444-469 create_object RELIC
>   472-503 create_object GOLD
>   506-541 create_object STONE
>   544-558 create_object FORAGE
>   562-575 create_object DLC_TIGER
>   577-583 create_object SHORE_FISH
>   585-599 create_object DORADO for every player
>   601-610 create_object DORADO
>   612-622 create_object PALMTREE
>   623-633 create_object DLC_RAINTREE
>   634-644 create_object DLC_MANGROVE_TREE
>   647-650 create_object MACAW
>
> Names that exist: BLANKOBJECT = 647, REED_TREE = 1350, DIRT_MUD = 76, UNDERBRUSH = 71.
>
> Actor areas that are taken: 999 (BLANKOBJECT), 998 (BLANKOBJECT).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 559:
```rms
create_object DEER {
  number_of_groups 9320
  number_of_objects 3
  set_gaia_object_only
  temp_min_distance_group_placement 35
  min_distance_to_players 45
  set_circular_placement
  avoid_forest_zone 2
  terrain_to_place_on GRASS
}
```

---

### 329

> **They ask:** Add loose trees. I think of this: pinetree: 2 for every player, at least 4 tiles from the players; pinetree: 3 for every player, at least 6 tiles from the players.
>
> > *[Map of 6,063 characters, whole in the lesson itself.]*

**Vitruvius:** After the block `create_object STONE`, put this in:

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

> **They ask:** Now this: Let it work with Regicide as well. Other games must stay as they are.

**Vitruvius:** After the block `create_object SCOUT`, put this in:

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

> **They ask:** Thank you. Next: Add patches of other ground. I think of this: grass3, 2 percent in 27 clumps.

**Vitruvius:** After the block `create_terrain PINE_FOREST`, put this in:

```rms
create_terrain GRASS3
{
  base_terrain DIRT
  number_of_clumps               27
  spacing_to_other_terrain_types 0
  land_percent                   2
  set_scale_by_groups
}
```

Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

> **They ask:** Good. Every player should have a herd. I think of this: sheep: 4 for every player, at least 9 tiles from the players; sheep: 2 for every player, at least 12 tiles from the players; sheep: 2 for every player, at least 12 tiles from the players.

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
   max_distance_to_players 12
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

> **They ask:** Now the whole file, with everything in it.

**Vitruvius:** Here it is, with loose trees, Regicide, patches of other ground and the herds of the players in their places:

> *[Map of 7,641 characters, whole in the lesson itself.]*

I have read it, not played it. Make it a few times and look at it before you show it to friends.

---

### 330

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make fishing worth the boats. I think of this: salmon: 140; snapper: 140; salmon: 140; snapper: 140; shore fish: 25.
>
> The script has 18,885 characters in 925 lines. What stands where:
> 2-11 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 12-159 <LAND_GENERATION>: 6 blocks, 0 `if`
> 160-265 <TERRAIN_GENERATION>: 11 blocks, 0 `if`
> 266-282 <ELEVATION_GENERATION>: 1 blocks, 1 `if`
> 283-925 <OBJECTS_GENERATION>: 22 blocks, 28 `if`
>   ... more ...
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
>   611-622 create_object GOLD for every player
>   625-636 create_object GOLD for every player
>   638-650 create_object GOLD for every player
>   653-664 create_object STONE for every player
>   667-679 create_object STONE for every player
>   682-692 create_object FORAGE for every player
>   693-704 if TINY_MAP: GOLD
>   706-717 if SMALL_MAP: GOLD
>   719-731 if MEDIUM_MAP: GOLD
>   733-745 if LARGE_MAP: GOLD
>   747-759 if HUGE_MAP: GOLD
>   761-773 if GIGANTIC_MAP: GOLD
>   775-787 if TINY_MAP: STONE
>   789-801 if SMALL_MAP: STONE
>   803-815 if MEDIUM_MAP: STONE
>   817-829 if LARGE_MAP: STONE
>   831-843 if HUGE_MAP: STONE
>   845-857 if GIGANTIC_MAP: STONE
>   859-871 if LARGE_MAP: FORAGE
>   873-885 if HUGE_MAP: FORAGE
>   887-899 if GIGANTIC_MAP: FORAGE
>   905 #define PINE__
>   908-916 create_object PINE_FOREST_TREE for every player
>   917-925 create_object PINE_FOREST_TREE for every player
>
> Names that exist: PINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_scaling_to_map_size` makes the number grow with the map.

After line 902:
```rms
create_object SALMON
{
  number_of_objects 140
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 5
     min_distance_group_placement 7
terrain_to_place_on WATER
}

create_object SNAPPER
{
  number_of_objects 140
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 4
     min_distance_group_placement 7
terrain_to_place_on WATER
}

create_object SALMON
{
  number_of_objects 140
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 5
     min_distance_group_placement 9
terrain_to_place_on MED_WATER
}

create_object SNAPPER
{
  number_of_objects 140
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 5
     min_distance_group_placement 9
terrain_to_place_on DEEP_WATER
}

create_object SHORE_FISH
{
  number_of_objects                   25
  set_scaling_to_map_size
  set_gaia_object_only
 min_distance_group_placement  3
}
```

---

### 331

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Dress the map up a little.
>
> The script has 42,164 characters in 1,072 lines. What stands where:
> 1-71 before the first section: 0 blocks, 2 `if`
> 72-88 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 89-262 <LAND_GENERATION>: 70 blocks, 1 `if`
> 263-302 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 303-306 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 307-561 <TERRAIN_GENERATION>: 36 blocks, 0 `if`
> 562-1072 <OBJECTS_GENERATION>: 15 blocks, 7 `if`
>   ... more ...
>       763-771 create_object PLACEHOLDER_GENERIC
>       773-845 create_object STONE
>       847-855 create_object PLACEHOLDER_GENERIC
>     856 endif of INFINITE_RESOURCES
>     858-862 if DEATH_MATCH / else
>     864 #include_drs includes/neritic.inc
>     865 #include_drs includes/oysters.inc
>     867 #const FRESHWATER_COUNT 0
>     869 #include_drs includes/aquatic_freshwater.inc
>     871 #const SALTWATER_COUNT 0
>     873 #include_drs includes/aquatic_saltwater.inc
>     875-883 if DEATH_MATCH / else
>     885 #define RELIC_TYPE_BALANCED
>     887 #include_drs includes/relics.inc
>     888 #include_drs includes/remote_resources.inc
>     890 #define EXTRA_STUFF
>     891 if EXTRA_STUFF
>       892-902 if EMPIRE_WARS_MODE / ESCALATION_MODE
>       904 #define AESTHETICS
>       905 if AESTHETICS
>         906 #include_drs includes/birds.inc
>         908-913 create_object ROCK_A
>         915-920 create_object ROCK_A
>         922-934 create_object PLANT_DEAD
>         936-949 create_object PLANT
>         951-963 create_object SKELETON
>         965-976 create_object SKELETON
>         978-980 dice: FLAG_CHANCE
>         982-986 if FLAG_CHANCE
>         988-996 if FLAG_SET / else: FLAG_FE, FLAG_N, FLAG_O, FLAG_P
>         997 {
>         998 place_on_specific_land_id 420
>         999 find_closest
>         1001 actor_area 8002
>         1002 actor_area_radius 1
>         1004 avoid_actor_area 8001
>         1005 }
>         1007-1024 create_object BOULDER_B
>         1026-1035 create_object BOULDER_A
>         1037-1046 create_object BOULDER_A
>         1048-1057 create_object BOULDER_A
>         1059-1068 create_object BOULDER_A
>       1070 endif of AESTHETICS
>     1071 endif of EXTRA_STUFF
>   1072 endif of TERRAIN_DEBUGGING
>
> Names that exist: FLAG_SET, FLAG_CHANCE, AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_TYPE_BALANCED, STRAGGLER_CAA_B = 7001, STRAGGLER_CAA_A = 7000, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 0, LUREABLE_COUNT = 1, HUNTABLE_SMALL_GROUPS = 1, HUNTABLE_SMALL_COUNT = 8, HUNTABLE_GROUPS = 1, HUNTABLE_COUNT = 4, HERDABLE_STARTING_COUNT_FOUR.
>
> Actor areas that are taken: 7000 (PLACEHOLDER_GENERIC), 7001 (PLACEHOLDER_GENERIC), 7002 (PLACEHOLDER_GENERIC), 7003 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 8000 (PLANT_DEAD), 5001 (SKELETON), 8001 (SKELETON), 8002 (FLAG_P), 8003 (BOULDER_B), 8004 (BOULDER_A), 8005 (BOULDER_A).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 1069:
```rms
        create_object CACTUS
        {
          set_facet 2
          number_of_objects 1024
          temp_min_distance_group_placement 10
          actor_area_to_place_in 8005

          max_distance_to_other_zones 2
          avoid_forest_zone 1
          avoid_cliff_zone 1
          min_distance_to_map_edge 1

          actor_area 8006
          actor_area_radius 0

          avoid_actor_area 8006 /* Cactus */
        }

        create_object CACTUS
        {
          set_facet 3
          number_of_objects 1024
          temp_min_distance_group_placement 10
          actor_area_to_place_in 8005

          max_distance_to_other_zones 2
          avoid_forest_zone 1
          avoid_cliff_zone 1
          min_distance_to_map_edge 1

          actor_area 8006
          actor_area_radius 0

          avoid_actor_area 8006 /* Cactus */
        }

        create_object CACTUS
        {
          set_facet 5
          number_of_objects 1024
          temp_min_distance_group_placement 10
          actor_area_to_place_in 8005

          max_distance_to_other_zones 2
          avoid_forest_zone 1
          avoid_cliff_zone 1
          min_distance_to_map_edge 1

          actor_area 8006
          actor_area_radius 0

          avoid_actor_area 8006 /* Cactus */
        }

        create_object CACTUS
        {
          set_facet 7
          number_of_objects 1024
          temp_min_distance_group_placement 10
          actor_area_to_place_in 8005

          max_distance_to_other_zones 2
          avoid_forest_zone 1
          avoid_cliff_zone 1
          min_distance_to_map_edge 1

          actor_area 8006
          actor_area_radius 0

          avoid_actor_area 8003 /* Boulder, Centre */
          avoid_actor_area 8004 /* Boulder, Outside */
          avoid_actor_area 8006 /* Cactus */
        }

        create_object CACTUS
        {
          set_facet 8
          number_of_objects 1024
          temp_min_distance_group_placement 10
          actor_area_to_place_in 8005

          max_distance_to_other_zones 2
          avoid_forest_zone 1
          avoid_cliff_zone 1
          min_distance_to_map_edge 1

          actor_area 8006
          actor_area_radius 0

          avoid_actor_area 8003 /* Boulder, Centre */
          avoid_actor_area 8004 /* Boulder, Outside */
          avoid_actor_area 8006 /* Cactus */
        }

        create_object CACTUS
        {
          set_facet 11
          number_of_objects 1024
          temp_min_distance_group_placement 10
          actor_area_to_place_in 8005

          max_distance_to_other_zones 2
          avoid_forest_zone 1
          avoid_cliff_zone 1
          min_distance_to_map_edge 1

          actor_area 8006
          actor_area_radius 0

          avoid_actor_area 8003 /* Boulder, Centre */
          avoid_actor_area 8004 /* Boulder, Outside */
          avoid_actor_area 8006 /* Cactus */
        }
```

---

### 332

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Give the players something in the field to fight for.
>
> The script has 27,099 characters in 978 lines. What stands where:
> 1-242 before the first section: 0 blocks, 0 `if`
> 243-248 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 249-337 <LAND_GENERATION>: 6 blocks, 3 `if`
> 338-356 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 357-449 <TERRAIN_GENERATION>: 12 blocks, 1 `if`
> 450-514 <CONNECTION_GENERATION>: 2 blocks, 0 `if`
> 515-978 <OBJECTS_GENERATION>: 35 blocks, 4 `if`
>   ... more ...
>   532-537 create_object TOWN_CENTER for every player
>   540-546 create_object ONGRID_PLACEHOLDER_2 for every player
>   547-553 create_object ONGRID_PLACEHOLDER_2 for every player
>   554-560 create_object ONGRID_PLACEHOLDER_2 for every player
>   561-567 create_object ONGRID_PLACEHOLDER_2 for every player
>   568-574 create_object ONGRID_PLACEHOLDER_2 for every player
>   575-581 create_object ONGRID_PLACEHOLDER_2 for every player
>   583-589 create_object VILLAGER for every player
>   591-597 create_object SCOUT for every player
>   599-621 if REGICIDE: KING, VILLAGER, CASTLE
>   623-625 if EMPIRE_WARS
>   628-641 create_object BERRY_TYPE for every player
>   644-656 create_object GOLD for every player
>   659-670 create_object GOLD for every player
>   673-684 create_object GOLD for every player
>   687-698 create_object STONE for every player
>   701-712 create_object STONE for every player
>   714 if DEATH_MATCH
>   715 elseif DEFEND_WONDER
>   716 else
>     718-726 create_object STRAGGLER_B for every player
>     727-735 create_object STRAGGLER_A for every player
>     736-744 create_object STRAGGLER_C for every player
>     747-758 create_object SHEEP_TYPE for every player
>     759-766 create_object SHEEP_TYPE for every player
>     768-776 create_object BOAR_TYPE for every player
>     779-790 create_object SHEEP_TYPE for every player
>     791-801 if SHEEP_IS_COW: SHEEP_TYPE
>     803-818 create_object DEER_TYPE for every player
>     820-835 create_object PREDATOR_TYPE for every player
>   836 endif of DEATH_MATCH
>   841-865 create_object RELIC
>   867-871 create_object SHOREFISH_TYPE
>   873-878 create_object SALMON
>   881-891 create_object BERRY_TYPE
>   894 if DEATH_MATCH
>   895 elseif DEFEND_WONDER
>   896 else
>     898-925 if TINY_MAP / else: SHEEP_TYPE, DEER_TYPE, BOAR_TYPE
>     928-940 create_object PREDATOR_TYPE
>     942-951 create_object STRAGGLER_A
>     952-961 create_object STRAGGLER_B
>     962-971 create_object STRAGGLER_C
>   972 endif of DEATH_MATCH
>   975-978 create_object BIRD_TYPE
>
> Names that exist: ONGRID_PLACEHOLDER_2 = 1613, REED_TREE = 1350, ICE_SHALLOWS = 26, SHOREFISH_TYPE = 69, BIRD_TYPE = 1056, PREDATOR_TYPE = 126, DEER_TYPE = 65, BOAR_TYPE = 48, SHEEP_IS_COW, SHEEP_TYPE = 1245, BERRY_TYPE = 59, SNOW_ANIMALS, ARID_ANIMALS, JUNGLE_ANIMALS, LAND_E = 72, LAND_D = 72.
>
> Actor areas that are taken: 1040 (TOWN_CENTER), 1014 (ONGRID_PLACEHOLDER_2), 1018 (ONGRID_PLACEHOLDER_2), 1022 (ONGRID_PLACEHOLDER_2), 1026 (ONGRID_PLACEHOLDER_2), 1030 (ONGRID_PLACEHOLDER_2), 1035 (ONGRID_PLACEHOLDER_2), 11 (BERRY_TYPE), 6 (SHEEP_TYPE).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 892:
```rms
/* extra gold */
create_object GOLD {
  if TINY_MAP
    number_of_groups 4
    number_of_objects 3
    temp_min_distance_group_placement 36
  elseif SMALL_MAP
    number_of_groups 5
    number_of_objects 3
    temp_min_distance_group_placement 42
  elseif MEDIUM_MAP
    number_of_groups 9320
    number_of_objects 4
    temp_min_distance_group_placement 46
  elseif LARGE_MAP
    number_of_groups 9320
    number_of_objects 4
    temp_min_distance_group_placement 46
  else
    number_of_groups 9320
    number_of_objects 4
    temp_min_distance_group_placement 54
  endif
    group_placement_radius 2
    set_tight_grouping
    set_gaia_object_only
  min_distance_group_placement 4
  avoid_actor_area 1040
  avoid_forest_zone 3
}

/* extra stone */
create_object STONE {
  if TINY_MAP
    number_of_objects 2
    number_of_groups 3
    temp_min_distance_group_placement 42
  elseif SMALL_MAP
    number_of_objects 2
    number_of_groups 4
    temp_min_distance_group_placement 46
  elseif MEDIUM_MAP
    number_of_groups 9320
    number_of_objects 3
    temp_min_distance_group_placement 46
  elseif LARGE_MAP
    number_of_groups 9320
    number_of_objects 4
    temp_min_distance_group_placement 46
  elseif HUGE_MAP
    number_of_groups 9320
    number_of_objects 4
    temp_min_distance_group_placement 50
  else
    number_of_groups 9320
    number_of_objects 4
    temp_min_distance_group_placement 54
  endif
    group_placement_radius 2
    set_tight_grouping
    set_gaia_object_only
  min_distance_group_placement 4
  avoid_actor_area 1040
  avoid_forest_zone 3
}
```

---

### 333

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Look at `create_object PH_GENERIC_OFF`. On Medium it is right, but it does not change with the size of the map. Mend that.
>
> The script has 194,565 characters in 6,734 lines. What stands where:
> 1-1922 before the first section: 0 blocks, 75 `if`
> 1923-2238 <PLAYER_SETUP>: 0 blocks, 7 `if`
> 2239-2280 <LAND_GENERATION>: 2 blocks, 0 `if`
> 2281-2311 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 2312-2346 <CLIFF_GENERATION>: 0 blocks, 1 `if`
> 2347-2787 <TERRAIN_GENERATION>: 47 blocks, 1 `if`
> 2788-6734 <OBJECTS_GENERATION>: 126 blocks, 64 `if`
>   2789 if TERRAIN_DEBUGGING
>   2790 else
>     2791 if PRELIMINARIES
>       2792-2800 create_object PH_GENERIC_OFF
>       2802 if EMPIRE_WARS_MODE
>         2803-2813 create_object PH_GENERIC_OFF
>         2815-2825 create_object PH_GENERIC_OFF
>         2827-2837 create_object PH_GENERIC_OFF
>         2839-2849 create_object PH_GENERIC_OFF
>         2851-2858 create_object VILLAGER_BLOCKER
>         2860-2867 create_object VILLAGER_BLOCKER
>         2869-2876 create_object VILLAGER_BLOCKER
>         2878-2885 create_object VILLAGER_BLOCKER
>       2886 endif of EMPIRE_WARS_MODE
>       2888-2896 create_object PH_GENERIC_OFF
>       2898 if COLLAPSE
>         2899-2908 create_object PH_GENERIC_OFF for every player
>         2910-2919 create_object PH_GENERIC_OFF for every player
>         2921-2930 create_object PH_GENERIC_OFF for every player
>         2932-2941 create_object PH_GENERIC_OFF for every player
>         2943-2952 create_object PH_GENERIC_OFF for every player
>         2954-2963 create_object PH_GENERIC_OFF for every player
>         2965-2974 create_object PH_GENERIC_OFF for every player
>         2976-2985 create_object PH_GENERIC_OFF for every player
>         2987-2996 create_object PH_GENERIC_OFF for every player
>         2998-3007 create_object PH_GENERIC_OFF for every player
>         3009-3018 create_object PH_GENERIC_OFF for every player
>         3020-3029 create_object PH_GENERIC_OFF for every player
>         3031-3040 create_object PH_GENERIC_OFF for every player
>         3042-3051 create_object PH_GENERIC_OFF for every player
>         3053-3062 create_object PH_GENERIC_OFF for every player
>         3064-3073 create_object PH_GENERIC_OFF for every player
>         3075-3084 create_object PH_GENERIC_OFF for every player
>         3086-3095 create_object PH_GENERIC_OFF for every player
>         3097-3106 create_object PH_GENERIC_OFF for every player
>         3108-3117 create_object PH_GENERIC_OFF for every player
>         3119-3128 create_object PH_GENERIC_OFF for every player
>         3130-3139 create_object PH_GENERIC_OFF for every player
>         3141-3150 create_object PH_GENERIC_OFF for every player
>         3152-3161 create_object PH_GENERIC_OFF for every player
>         3163-3172 create_object PH_GENERIC_OFF for every player
>         3174-3183 create_object PH_GENERIC_OFF for every player
>         3185-3194 create_object PH_GENERIC_OFF for every player
>         3196-3205 create_object PH_GENERIC_OFF for every player
>         3207-3216 create_object PH_GENERIC_OFF for every player
>   ... more ...
>
> Names that exist: PH_GENERIC_OFF = 649, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF, LIMIT_GENERATION.
>
> Actor areas that are taken: 1010 (PH_GENERIC_OFF), 1011 (MINING_CAMP), 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1300 (HOUSE), 1310 (BARRACKS), 1320 (BLACKSMITH), 101 (RELIC).
>
> Lines 2792 to 2800:
> ```rms
> create_object PH_GENERIC_OFF /* Avoid Front Generation */
>       {
>         min_distance_to_players 0
>         max_distance_to_players 0
>         place_on_specific_land_id 420
>
>         actor_area 5030
>           actor_area_radius 45
>       }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 2792 to 2800:
```rms
      create_object PH_GENERIC_OFF /* Avoid Front Generation */
      {
        min_distance_to_players 0
        max_distance_to_players 0
        place_on_specific_land_id 420

        actor_area 5030

        if TINY_MAP
          actor_area_radius 31
        elseif SMALL_MAP
          actor_area_radius 37
        elseif MEDIUM_MAP
          actor_area_radius 45
        elseif LARGE_MAP
          actor_area_radius 55
        elseif HUGE_MAP
          actor_area_radius 62
        elseif GIGANTIC_MAP
          actor_area_radius 67
        elseif LUDIKRIS_MAP
          if CLOSE_PROXIMITY
            actor_area_radius 154
          else
            actor_area_radius 0
          endif
        endif
      }
```

---

### 334

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: On Medium it is right, but it does not change with the size of the map. Mend that.
>
> The script has 29,136 characters in 954 lines. What stands where:
> 1-83 before the first section: 0 blocks, 2 `if`
> 84-102 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 103-176 <LAND_GENERATION>: 3 blocks, 0 `if`
>   104 base_terrain BASE_TERRAIN
>   106-117 create_land
>   119-160 create_player_lands
>   162-175 create_player_lands
> 177-213 <ELEVATION_GENERATION>: 4 blocks, 0 `if`
> 214-217 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 218-583 <TERRAIN_GENERATION>: 104 blocks, 0 `if`
> 584-954 <OBJECTS_GENERATION>: 11 blocks, 6 `if`
>
> Names that exist: BEACH_TERRAIN = 51, AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_ACTOR_AREA_RADIUS = 2, RELIC_EDGE_DISTANCE = 4, RELIC_CLIFF_DISTANCE = 2, RELIC_FOREST_DISTANCE = 2, RELIC_ZONE_DISTANCE = 4, RELIC_TYPE_UNRESTRICTED, SALTWATER_COUNT = 0, PREDATOR_COUNT = 0, HUNTABLE_SMALL_GROUPS = 1, HUNTABLE_SMALL_COUNT = 5, HUNTABLE_GROUPS = 1, HUNTABLE_COUNT = 2.
>
> Actor areas that are taken: 7000 (PLACEHOLDER_GENERIC), 7001 (PLACEHOLDER_GENERIC), 7002 (PLACEHOLDER_GENERIC), 1000 (FORAGE_BUSH), 1230 (PLACEHOLDER_WATER_TILE), 1500 (RELIC), 8000 (SEA_ROCKS_A), 8001 (PLANT_BUSH).
>
> Lines 162 to 175:
> ```rms
> create_player_lands
>   {
>     terrain_type BEACH_TERRAIN
>       number_of_tiles 512
>       base_size 9
>
>     clumping_factor 15
>     top_border 4
>     left_border 4
>     right_border 4
>     bottom_border 4
>     base_elevation 0
>     land_id 500
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 162 to 175:
```rms
  create_player_lands
  {
    terrain_type BEACH_TERRAIN

    if MAPSIZE_LARGE
      number_of_tiles 448
      base_size 8
    elseif MAPSIZE_HUGE
      number_of_tiles 384
      base_size 7
    else
      number_of_tiles 512
      base_size 9
    endif

    clumping_factor 15
    top_border 4
    left_border 4
    right_border 4
    bottom_border 4
    base_elevation 0
    land_id 500
  }
```

---

### 335

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: I want more trees to cut, and walls of forest. I think of this: forest a, 1 percent in 3 clumps.
>
> The script has 46,546 characters in 1,738 lines. What stands where:
> 1-639 before the first section: 0 blocks, 37 `if`
> 640-677 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 678-771 <LAND_GENERATION>: 1 blocks, 5 `if`
> 772-813 <ELEVATION_GENERATION>: 1 blocks, 1 `if`
> 814-995 <TERRAIN_GENERATION>: 17 blocks, 1 `if`
>   816-820 if SNOWY_BIOME / SAVANNAH_BIOME / JUNGLE_BIOME / AUTUMN_BIOME
>   823-831 create_terrain MED_WATER
>   832-840 create_terrain DEEP_WATER
>   842-849 create_terrain LAND_A
>   851-858 create_terrain PLACEHOLDER_TERRAIN
>   860-866 create_terrain LAND_A
>   867-873 create_terrain LAND_A
>   876-884 create_terrain FOREST_A
>   887-900 create_terrain LAND_A
>   903-918 create_terrain FOREST_A
>   921-928 create_terrain LAND_A
>   931-939 create_terrain FOREST_A
>   942-949 create_terrain LAND_B
>   951-958 create_terrain LEAF_TYPE
>   962-969 create_terrain LAND_C
>   970-977 create_terrain LAND_D
>   980-986 create_terrain FOREST_B
>   987-993 create_terrain FOREST_C
> 996-1099 <CONNECTION_GENERATION>: 4 blocks, 1 `if`
> 1100-1738 <OBJECTS_GENERATION>: 34 blocks, 4 `if`
>
> Names that exist: FOREST_A = 13, LAND_B = 3, MASKING_UNIT = 127, OUTLAW = 158, REED_TREE = 1350, BEACH_ICY = 37, ROAD_KOTH = 40, SPECIAL_CENTER, ISLAND_27, ISLAND_26, ISLAND_25, SHORE_FISH_TYPE = 69, SECONDARY_FISH_TYPE = 455, FISH_TYPE = 458, BIRD_TYPE = 816, PREDATOR_TYPE = 126.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`. `set_avoid_player_start_areas` keeps it away from the towns.

After line 959:
```rms
/* more forest clumps */
create_terrain FOREST_A
{
  base_terrain                   LAND_B
  spacing_to_other_terrain_types 3
  land_percent                   1
  number_of_clumps               3
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 336

> **They ask:** Every builder needs a little wood at hand. Add single trees. I think of this: jungletree: 100, at least 6 tiles from the players.
>
> > *[Map of 14,472 characters, whole in the lesson itself.]*

**Vitruvius:** After the block `create_object PLANTS`, put this in:

```rms
create_object JUNGLETREE
{
  number_of_objects          100
  set_gaia_object_only
  min_distance_to_players       6
  min_distance_group_placement  2
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. I have read it, not played it.

---

### 337

> **They ask:** The early food is thin. Add game near every town. I think of this: boar: 2 for every player, at least 14 tiles from the players; boar: 1 for every player, at least 16 tiles from the players.
>
> > *[Map of 8,312 characters, whole in the lesson itself.]*

**Vitruvius:** After the second block `create_object STONE`, put this in:

```rms
create_object BOAR
{
  number_of_objects              2
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players        14
  max_distance_to_players        18
}

create_object BOAR
{
  number_of_objects              1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players        16
  max_distance_to_players        22
  min_distance_group_placement    10
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player. I have read it, not played it.

---

### 338

> **They ask:** The herds are missing. Add them for every player. I think of this: sheep: 4 for every player, at least 2 tiles from the players; sheep: 2 for every player, at least 4 tiles from the players. Give me the whole map.
>
> > *[Map of 6,258 characters, whole in the lesson itself.]*

**Vitruvius:** > *[Map of 6,660 characters, whole in the lesson itself.]*

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player. The rest is as it was. I have read it, not played it.

---

### 339

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Put game into the open country.
>
> The script has 37,939 characters in 1,946 lines. What stands where:
> 1-99 before the first section: 0 blocks, 6 `if`
> 100-113 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 114-1347 <LAND_GENERATION>: 60 blocks, 1 `if`
> 1348-1471 <TERRAIN_GENERATION>: 14 blocks, 0 `if`
> 1472-1925 <OBJECTS_GENERATION>: 20 blocks, 4 `if`
>   1474-1490 if EMPIRE_WARS / else: VILLAGER
>   1492-1515 if EMPIRE_WARS / else: TRANSPORT_SHIP
>   1533-1548 create_object RELIC
>   1550-1565 create_object RELIC
>   1567-1572 create_object RELIC
>   1574-1590 if REGICIDE: KING, VILLAGER
>   1592 #const GOATEE 1060
>   1594-1602 create_object GOATEE for every player
>   1620 #const ZEBRA 1019
>   1621 #const OSTRICH 1026
>   1623-1634 create_object OSTRICH
>   1636-1648 create_object GOATEE
>   1650 #const ELEPHANT 1301
>   1655-1687 create_object GOLD
>   1689-1721 create_object GOLD
>   1723-1755 create_object STONE
>   1757-1789 create_object STONE
>   1791 #const STORK 1028
>   1793-1797 create_object STORK
>   1799 #const ORANGEBUSH 1059
>   1801-1812 create_object ORANGEBUSH
>   1814 #const ACCACIASTUMP 1063
>   1816-1824 create_object ACCACIASTUMP for every player
>   1825-1833 create_object ACCACIASTUMP for every player
>   1835-1844 create_object ACCACIASTUMP
>   1846 #const AFROBOULDER_A 1048
>   1847 #const AFROBOULDER_B 1049
>   1848 #const AFROBOULDER_C 1050
>   1849 #const AFROBUSH 1053
>   1867-1874 create_object DORADO
>   1876-1882 create_object SHORE_FISH
>   1883-1892 if ANTIQUITY_MODE: OYSTERS
>   1894-1902 create_object AFROBOULDER_A
>   1904-1912 create_object AFROBOULDER_B
>   1914-1922 create_object AFROBOULDER_C
> 1926-1935 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 1936-1946 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: ELEPHANT = 1301, SAVANNAH = 41, GNRELEV_LAY_D, GNRELEV_INTENSITY_H, GNRELEV_HEIGHT02, LAYER_D = 41, AFROBUSH = 1053, AFROBOULDER_C = 1050, AFROBOULDER_B = 1049, AFROBOULDER_A = 1048, ACCACIASTUMP = 1063, ORANGEBUSH = 1059, STORK = 1028, OSTRICH = 1026, ZEBRA = 1019, GOATEE = 1060.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 1651:
```rms
create_object ELEPHANT
{
  number_of_groups 9999
  number_of_objects 1
  group_placement_radius 3
  set_loose_grouping
  set_gaia_object_only
  terrain_to_place_on SAVANNAH
  temp_min_distance_group_placement 22
  avoid_forest_zone 2
  min_distance_group_placement 2
}
```

---

### 340

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: There should be mines outside the towns, for the later game.
>
> The script has 25,704 characters in 949 lines. What stands where:
> 1-32 before the first section: 0 blocks, 0 `if`
> 33-51 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 52-77 <LAND_GENERATION>: 2 blocks, 0 `if`
> 78-104 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 105-181 <TERRAIN_GENERATION>: 51 blocks, 0 `if`
> 182-949 <OBJECTS_GENERATION>: 68 blocks, 3 `if`
>   ... more ...
>     579 }
>   582 endif of EMPIRE_WARS
>   585 if EMPIRE_WARS
>   586 else
>     587-592 create_object DRY_BUSH for every player
>     593-599 create_object VILLAGER for every player
>     600-607 create_object MULE_CART for every player
>     608-610 if REGICIDE / else: KING, CAMEL_SCOUT
>     611 {
>     612 set_place_for_every_player
>     613 min_distance_to_players 3
>     614 min_distance_group_placement 1
>     615 actor_area_to_place_in 2
>     616 avoid_actor_area 1
>     617 actor_area 3
>     618 actor_area_radius 2
>     619 }
>     620-630 create_object DLC_GOAT for every player
>     631-642 create_object DLC_GOAT for every player
>     645-659 create_object REED_TREE for every player
>     661-670 create_object CRATER for every player
>     673-687 create_object DLC_ORANGEBUSH for every player
>     690-707 create_object GOLD for every player
>   708 endif of EMPIRE_WARS
>   711-731 create_object STONE for every player
>   733-761 if EMPIRE_WARS / else: DLC_GOAT, DLC_IBEX
>   764-777 create_object REED_TREE
>   779-787 create_object CRATER
>   790-804 create_object RELIC
>   805-815 create_object TENT_A
>   816-824 create_object TENT_B
>   825-833 create_object TENT_C
>   834-842 create_object TENT_D
>   843-851 create_object TENT_E
>   853-861 create_object LIGHT_CAVALRY
>   862-870 create_object LIGHT_CAVALRY
>   871-879 create_object CAVALRY_ARCHER
>   880-888 create_object EASTERN_SWORDSMAN
>   889-897 create_object ARCHER
>   898-906 create_object EASTERN_SWORDSMAN
>   907-914 create_object ARCHER
>   915-923 create_object EASTERN_SWORDSMAN
>   924-932 create_object ARCHER
>   935-944 create_object DLC_WILD_CAMEL
>   946-949 create_object DLC_VULTURE
>
> Names that exist: MULE_CART = 1808, DRY_BUSH = 1365, REED_TREE = 1350, LUMBER = 1320, OX_WAGON = 1273, TENT_E = 1101, TENT_D = 1100, TENT_C = 1099, TENT_B = 1098, TENT_A = 1097, CAMEL_SCOUT = 897, EASTERN_SWORDSMAN = 894, SEAGULLS = 303, BLOCKER = 1776, ONGRID_PLACEHOLDER_2 = 1613, ON_GRID = 1291.
>
> Actor areas that are taken: 73 (VILLAGER), 61 (GOLD), 12 (GOLD), 10 (MINING_CAMP), 171 (VILLAGER), 80 (BLACKSMITH), 51 (BARRACKS), 1 (VILLAGER), 2 (MULE_CART), 3 (CAMEL_SCOUT), 4 (DLC_GOAT), 5 (DLC_GOAT), 62 (STONE), 606 (CRATER), 6666 (RELIC), 6667 (TENT_A).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 933:
```rms
/* scattered gold and stone  */
create_object GOLD {
  if TINY_MAP
    number_of_objects 3
    number_of_groups 4
    temp_min_distance_group_placement 30
  elseif SMALL_MAP
    number_of_objects 3
    number_of_groups 4
    temp_min_distance_group_placement 30
  elseif MEDIUM_MAP
    number_of_objects 3
    number_of_groups 6
    temp_min_distance_group_placement 30
  elseif LARGE_MAP
    number_of_objects 3
    number_of_groups 6
    temp_min_distance_group_placement 30
  elseif HUGE_MAP
    number_of_objects 4
    number_of_groups 8
    temp_min_distance_group_placement 30
  elseif GIGANTIC_MAP
    number_of_objects 4
    number_of_groups 10
    temp_min_distance_group_placement 30
  elseif LUDIKRIS_MAP
     number_of_objects 4
     number_of_groups 30
     temp_min_distance_group_placement 44
  endif
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 40
  set_circular_placement
  avoid_actor_area 6666
  avoid_actor_area 6667
  avoid_actor_area 606
  actor_area 66
  actor_area_radius 5
  min_distance_group_placement 6
  terrain_to_place_on DIRT
}

create_object STONE {
  if TINY_MAP
    number_of_objects 2
    number_of_groups 4
    temp_min_distance_group_placement 30
  elseif SMALL_MAP
    number_of_objects 2
    number_of_groups 4
    temp_min_distance_group_placement 30
  elseif MEDIUM_MAP
    number_of_objects 3
    number_of_groups 6
    temp_min_distance_group_placement 30
  elseif LARGE_MAP
    number_of_objects 4
    number_of_groups 6
    temp_min_distance_group_placement 30
  elseif HUGE_MAP
    number_of_objects 4
    number_of_groups 8
    temp_min_distance_group_placement 30
  elseif GIGANTIC_MAP
    number_of_objects 4
    number_of_groups 9320
    temp_min_distance_group_placement 30
  elseif LUDIKRIS_MAP
    number_of_objects 4
    number_of_groups 9320
    temp_min_distance_group_placement 44
  endif
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 40
  set_circular_placement
  avoid_actor_area 6666
  avoid_actor_area 6667
  avoid_actor_area 606
  actor_area 67
  actor_area_radius 5
  min_distance_group_placement 6
  terrain_to_place_on DIRT
}
```

---

### 341

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Look at `create_player_lands`. We also want to play this on Tiny and on the largest maps. Let the numbers follow the size.
>
> The script has 16,978 characters in 825 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-21 <LAND_GENERATION>: 1 blocks, 0 `if`
>   8 base_terrain WATER
>   9-20 create_player_lands
> 22-39 <TERRAIN_GENERATION>: 2 blocks, 0 `if`
> 40-43 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 44-804 <OBJECTS_GENERATION>: 26 blocks, 28 `if`
> 805-825 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: FOREST__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 9 to 20:
> ```rms
> create_player_lands
> {
>       terrain_type GRASS2
>       land_percent 100
>   base_size 12
>   border_fuzziness 15
>   clumping_factor 15
>   set_zone_by_team
>   other_zone_avoidance_distance 20
>
>       base_elevation 7
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 9 to 20:
```rms
create_player_lands
{
      terrain_type GRASS2
      land_percent 100
  base_size 12
  border_fuzziness 15
  clumping_factor 15
  set_zone_by_team
if TINY_MAP
  other_zone_avoidance_distance 17
elseif SMALL_MAP
  other_zone_avoidance_distance 17
elseif MEDIUM_MAP
  other_zone_avoidance_distance 20
elseif LARGE_MAP
  other_zone_avoidance_distance 22
elseif HUGE_MAP
  other_zone_avoidance_distance 25
else
  other_zone_avoidance_distance 22
endif

      base_elevation 7
}
```

---

### 342

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Connect the players.
>
> The script has 19,627 characters in 855 lines. What stands where:
> 1-48 before the first section: 0 blocks, 3 `if`
> 49-65 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 66-107 <LAND_GENERATION>: 0 blocks, 1 `if`
> 108-134 <ELEVATION_GENERATION>: 0 blocks, 1 `if`
> 135-152 <CLIFF_GENERATION>: 0 blocks, 1 `if`
> 153-301 <TERRAIN_GENERATION>: 15 blocks, 1 `if`
> 302-855 <OBJECTS_GENERATION>: 28 blocks, 8 `if`
>
> Names that exist: DIRT_FOUNDATION = 27, ATTR_LINE_OF_SIGHT = 1, SET_ATTRIBUTE = 0, MASKING_UNIT = 127, DLC_DESERTGRAVEL = 102, GRASS_CLIFFS = 16, BIRD_TYPE = 96, BERRY_TYPE = 59, SHEEP_TYPE = 594, CONQUERORS_CD, USERPATCH_1.4, USERPATCH_1.5, HD_EDITION_BASE, HD_EDITION_DLC, WOLOLOKINGDOMS, DLC_NO_WK.
>
> Actor areas that are taken: 1 (VILLAGER).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 299:
```rms
<CONNECTION_GENERATION>

create_connect_all_players_land {
  replace_terrain PALM_DESERT DESERT
  terrain_cost DIRT 1
  terrain_cost DESERT 1
  terrain_cost DIRT_FOUNDATION 1
  terrain_cost PALM_DESERT 5
  terrain_size PALM_DESERT 3 0
}
```

---

### 343

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Every builder needs a little wood at hand. Add single trees. I think of this: palmtree: 10 for every player; palmtree: 10 for every player.
>
> The script has 16,286 characters in 676 lines. What stands where:
> 4-71 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 72-244 <LAND_GENERATION>: 1 blocks, 8 `if`
> 245-247 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 248-375 <TERRAIN_GENERATION>: 18 blocks, 0 `if`
> 376-385 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 386-676 <OBJECTS_GENERATION>: 27 blocks, 1 `if`
>   390-395 create_object ONGRID_PLACEHOLDER
>   396-401 create_object ONGRID_PLACEHOLDER
>   402-407 create_object ONGRID_PLACEHOLDER
>   409-414 create_object ONGRID_PLACEHOLDER
>   415-420 create_object ONGRID_PLACEHOLDER
>   422-430 create_object DOCK
>   432-444 create_object SEA_TOWER
>   446-454 create_object SEA_WALL
>   456-463 create_object CITY_WALL
>   465-472 create_object SEA_WALL
>   474-480 create_object FORTRESS_CASTLE
>   481-487 create_object HOUSE_I
>   488-494 create_object DLC_FENCE
>   498-501 create_object TOWN_CENTER for every player
>   503-509 create_object VILLAGER for every player
>   511-517 create_object SCOUT for every player
>   519-541 if REGICIDE: KING, VILLAGER, CASTLE
>   543-552 create_object OAKTREE for every player
>   554-566 create_object RELIC for every player
>   568-579 create_object DLC_ORANGEBUSH for every player
>   581-595 create_object GOLD for every player
>   597-611 create_object STONE for every player
>   613-622 create_object DLC_PIG for every player
>   624-637 create_object DLC_GOOSE for every player
>   639-649 create_object JAVELINA for every player
>   652-661 create_object MARLIN1
>   663-670 create_object DORADO
>   673-676 create_object MACAW
>
> Names that exist: ISLAND4, ISLAND3, ISLAND2, ISLAND1, 4ISLANDS, 2OR4ISLANDS, OFFSET90, OFFSET80, OFFSET70, OFFSET60, OFFSET50, OFFSET40, OFFSET30, OFFSET20, OFFSET10, OFFSET00.
>
> Actor areas that are taken: 4 (ONGRID_PLACEHOLDER), 5 (ONGRID_PLACEHOLDER), 6 (ONGRID_PLACEHOLDER), 12 (ONGRID_PLACEHOLDER), 11 (ONGRID_PLACEHOLDER), 3 (SEA_TOWER).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 650:
```rms
create_object PALMTREE {
  number_of_objects 10
  set_gaia_object_only
  set_place_for_every_player
  min_distance_group_placement 1
  temp_min_distance_group_placement 2
  terrain_to_place_on DIRT2
}
create_object PALMTREE {
  number_of_objects 10
  set_gaia_object_only
  set_place_for_every_player
  min_distance_group_placement 1
  temp_min_distance_group_placement 2
  terrain_to_place_on DESERT
}
```

---

### 344

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add woods. I think of this: forest in 10 clumps; pine forest, 8 percent in 100 clumps.
>
> The script has 18,182 characters in 904 lines. What stands where:
> 2-10 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 11-41 <LAND_GENERATION>: 2 blocks, 0 `if`
> 42-81 <TERRAIN_GENERATION>: 4 blocks, 0 `if`
>   44-52 create_terrain PINE_FOREST
>   54-61 create_terrain GRASS3
>   63-70 create_terrain DIRT3
>   72-79 create_terrain GRASS
> 82-103 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 104-904 <OBJECTS_GENERATION>: 26 blocks, 29 `if`
>
> Names that exist: PALM__, FOREST__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`. `set_avoid_player_start_areas` keeps it away from the towns.

After line 80:
```rms
create_terrain FOREST
{
  base_terrain LEAVES
  number_of_clumps 10
  spacing_to_other_terrain_types 2
number_of_tiles 20
  set_avoid_player_start_areas
  set_scale_by_size
}

create_terrain PINE_FOREST
{
  base_terrain FOREST
land_percent 8
  number_of_clumps 100
}
```

---

[Next page](grow_v1_17.md)
