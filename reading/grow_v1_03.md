# For the next class: a finished map grows, piece by piece, page 3 of 34

### 37

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: On Medium it is right, but it does not change with the size of the map. Mend that.
>
> The script has 186,998 characters in 6,524 lines. What stands where:
> 1-1893 before the first section: 0 blocks, 75 `if`
> 1894-2190 <PLAYER_SETUP>: 0 blocks, 5 `if`
> 2191-2259 <LAND_GENERATION>: 3 blocks, 0 `if`
>   2192 base_terrain BASE_TERRAIN
>   2193 enable_waves 0
>   2195-2207 create_land
>   2209-2232 create_player_lands
>   2234-2258 create_player_lands
> 2260-2290 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 2291-2665 <TERRAIN_GENERATION>: 32 blocks, 1 `if`
> 2666-2686 <CONNECTION_GENERATION>: 2 blocks, 0 `if`
> 2687-6524 <OBJECTS_GENERATION>: 133 blocks, 56 `if`
>
> Names that exist: TERRAIN_SHALLOWS = 4, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF, SYMBIOSIS_D.
>
> Actor areas that are taken: 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1300 (HOUSE), 1310 (BARRACKS), 1320 (BLACKSMITH), 500 (PH_WATER_ON), 501 (PH_GENERIC_ON), 101 (RELIC).
>
> Lines 2195 to 2207:
> ```rms
> create_land
>   {
>     terrain_type TERRAIN_SHALLOWS
>     land_percent 100
>     base_size 4
>       top_border 21
>       left_border 21
>       right_border 21
>       bottom_border 21
>
>     land_position 50 50
>     land_id 420
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 2195 to 2207:
```rms
  create_land
  {
    terrain_type TERRAIN_SHALLOWS
    land_percent 100
    base_size 4

    if TINY_MAP
      top_border 23
      left_border 23
      right_border 23
      bottom_border 23
    elseif SMALL_MAP
      top_border 23
      left_border 23
      right_border 23
      bottom_border 23
    elseif MEDIUM_MAP
      top_border 21
      left_border 21
      right_border 21
      bottom_border 21
    elseif LARGE_MAP
      top_border 20
      left_border 20
      right_border 20
      bottom_border 20
    elseif HUGE_MAP
      top_border 18
      left_border 18
      right_border 18
      bottom_border 18
    elseif GIGANTIC_MAP
      top_border 17
      left_border 17
      right_border 17
      bottom_border 17
    elseif LUDIKRIS_MAP
      top_border 17
      left_border 17
      right_border 17
      bottom_border 17
    endif

    land_position 50 50
    land_id 420
  }
```

---

### 38

> **They ask:** Give this map other looks beside this one, chosen by dice. Give me the whole map.
>
> > *[Map of 4,813 characters, whole in the lesson itself.]*

**Vitruvius:** > *[Map of 5,216 characters, whole in the lesson itself.]*

The dice are thrown once, at the top. Every place below asks for the same name, so the ground and the woods always belong together. The rest is as it was. I have read it, not played it.

---

### 39

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make fishing worth the boats. I think of this: dorado: 4; snapper: 3; shore fish: 5.
>
> The script has 26,456 characters in 1,351 lines. What stands where:
> 2-16 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 17-161 <LAND_GENERATION>: 2 blocks, 0 `if`
> 162-196 <TERRAIN_GENERATION>: 4 blocks, 0 `if`
> 197-341 <LAND_GENERATION>: 2 blocks, 0 `if`
> 342-391 <TERRAIN_GENERATION>: 5 blocks, 0 `if`
> 392-429 <LAND_GENERATION>: 3 blocks, 0 `if`
> 430-478 <TERRAIN_GENERATION>: 6 blocks, 0 `if`
> 479-623 <LAND_GENERATION>: 2 blocks, 0 `if`
> 624-679 <TERRAIN_GENERATION>: 5 blocks, 1 `if`
> 680-1351 <OBJECTS_GENERATION>: 20 blocks, 30 `if`
>   ... more ...
>   844-846 if SPLITNOMAD / STANDARD_RESOURCES
>   848 set_loose_grouping
>   849 set_gaia_object_only
>   850 set_place_for_every_player
>   851 min_distance_to_players 10
>   852 max_distance_to_players 22
>   853 }
>   854-877 if DEATH_MATCH / else
>   879-881 if SPLITNOMAD / STANDARD_RESOURCES
>   883-897 if DEATH_MATCH / else
>   899-901 if SPLITNOMAD / STANDARD_RESOURCES
>   903-917 if DEATH_MATCH / else
>   919-921 if SPLITNOMAD / STANDARD_RESOURCES
>   923-935 if DEATH_MATCH / else
>   937-939 if SPLITNOMAD / STANDARD_RESOURCES
>   941-946 create_object SCOUT for every player
>   948-957 create_object SHEEP for every player
>   959-968 create_object SHEEP for every player
>   970-979 create_object SHEEP for every player
>   981-990 create_object DEER for every player
>   991-1000 create_object BOAR for every player
>   1002-1011 create_object BOAR for every player
>   1013-1024 create_object GOLD for every player
>   1026-1037 create_object GOLD for every player
>   1040-1052 create_object GOLD for every player
>   1054-1065 create_object STONE for every player
>   1067-1079 create_object STONE for every player
>   1082-1092 create_object FORAGE for every player
>   1093-1104 if TINY_MAP: GOLD
>   1106-1117 if SMALL_MAP: GOLD
>   1119-1131 if MEDIUM_MAP: GOLD
>   1133-1145 if LARGE_MAP: GOLD
>   1147-1159 if HUGE_MAP: GOLD
>   1161-1173 if GIGANTIC_MAP: GOLD
>   1175-1187 if TINY_MAP: STONE
>   1189-1201 if SMALL_MAP: STONE
>   1203-1215 if MEDIUM_MAP: STONE
>   1217-1229 if LARGE_MAP: STONE
>   1231-1243 if HUGE_MAP: STONE
>   1245-1257 if GIGANTIC_MAP: STONE
>   1259-1271 if LARGE_MAP: FORAGE
>   1273-1285 if HUGE_MAP: FORAGE
>   1287-1299 if GIGANTIC_MAP: FORAGE
>   1303-1307 if DESERT_MAP / FROZEN_MAP
>   1309-1351 if PALM__ / SNOWPINE__: PALM_FOREST_TREE, SNOW_PINE_TREE
>
> Names that exist: SNOWPINE__, PALM__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_scaling_to_map_size` makes the number grow with the map.

After line 1302:
```rms
create_object DORADO
{
  number_of_objects                   4
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones         4
}

create_object SNAPPER
{
  number_of_objects                   3
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones         4
}

create_object SHORE_FISH
{
  number_of_objects                   5
  set_scaling_to_map_size
  min_distance_group_placement         5
  set_gaia_object_only
}
```

---

### 40

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Dress the map up a little.
>
> The script has 26,074 characters in 948 lines. What stands where:
> 1-25 before the first section: 0 blocks, 0 `if`
> 26-56 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 57-90 <LAND_GENERATION>: 5 blocks, 0 `if`
> 91-108 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 109-203 <TERRAIN_GENERATION>: 10 blocks, 0 `if`
> 204-948 <OBJECTS_GENERATION>: 39 blocks, 12 `if`
>   ... more ...
>     617 {
>     618 set_place_for_every_player
>     619 actor_area_to_place_in 11
>     620 place_on_forest_zone
>     621 actor_area 2
>     622 actor_area_radius 0
>     623 avoid_actor_area 2
>     624 }
>     625-627 if EQUALITY_C / else: LUMBERJACK_MALE, LUMBERJACK_FEMALE
>     628 {
>     629 set_place_for_every_player
>     630 actor_area_to_place_in 11
>     631 place_on_forest_zone
>     632 actor_area 2
>     633 actor_area_radius 0
>     634 avoid_actor_area 2
>     635 min_distance_group_placement 3
>     636 }
>     638-653 create_object HOUSE for every player
>   654 endif of EW_DARK
>   656 if EW_DARK
>   657 else
>     660-670 create_object SHEEP for every player
>     671-675 create_object SHEEP for every player
>     677-687 create_object BOAR for every player
>     690-712 create_object SHEEP for every player
>     713-735 create_object SHEEP for every player
>   737 endif of EW_DARK
>   740-753 create_object FORAGE for every player
>   756-771 create_object GOLD for every player
>   772-786 create_object GOLD for every player
>   789-802 create_object STONE for every player
>   804-831 create_object DEER for every player
>   833-848 create_object WOLF for every player
>   851-858 create_object DLC_DEADTREE for every player
>   860-871 create_object DLC_DEADTREE for every player
>   873-878 create_object DLC_DEADTREE
>   880-887 create_object GRAVE
>   890-896 create_object RUINED_TEMPLE
>   898-903 create_object DLC_DEADTREE
>   905-912 create_object RELIC
>   914-923 create_object GOLD
>   925-934 create_object STONE
>   936-942 create_object DLC_ANIMALSKELETON
>   945-948 create_object DLC_VULTURE
>
> Names that exist: EQUALITY_C, EQUALITY_B, EQUALITY_A, EW_DEFAULT, EW_POST, EW_IMPERIAL, EW_CASTLE, EW_FEUDAL, EW_REVEALER = 851, EW_DARK, LUMBERJACK_MALE = 123, LUMBERJACK_FEMALE = 218, LAZY_VILLAGER = 1285, PH_PLAYER_OFF = 647, PH_NEUTRAL_OFF = 346, S_STRAGGLER = 1250.
>
> Actor areas that are taken: 1026 (ONGRID_PLACEHOLDER_2), 1030 (ONGRID_PLACEHOLDER_2), 1035 (ONGRID_PLACEHOLDER_2), 5100 (PH_NEUTRAL_OFF), 5101 (PH_NEUTRAL_OFF), 5103 (PH_NEUTRAL_OFF), 5104 (PH_NEUTRAL_OFF), 20 (HERDABLE_A), 1113 (HERDABLE_A), 21 (HERDABLE_B), 30 (LUREABLE_A), 2 (PH_PLAYER_OFF), 11 (S_STRAGGLER), 1300 (HOUSE), 6 (SHEEP), 10012 (GOLD).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 888:
```rms
create_object SKELETON {
  number_of_groups 90
  number_of_objects 6
  set_loose_grouping
  set_gaia_object_only
  terrain_to_place_on LEAVES
  set_scaling_to_map_size
}

create_object RUINS {
  number_of_objects 4
  set_gaia_object_only
  terrain_to_place_on LEAVES
  set_scaling_to_map_size
  temp_min_distance_group_placement 14
}
```

---

### 41

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make this fit for every map size.
>
> The script has 192,234 characters in 6,608 lines. What stands where:
> 1-1886 before the first section: 0 blocks, 75 `if`
> 1887-2207 <PLAYER_SETUP>: 0 blocks, 5 `if`
> 2208-2265 <LAND_GENERATION>: 4 blocks, 0 `if`
>   2209 base_terrain OUTSIDE_RING
>   2210 enable_waves 0
>   2212-2222 create_land
>   2224-2231 create_land
>   2233-2254 create_player_lands
>   2256-2264 create_player_lands
> 2266-2296 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 2297-2600 <TERRAIN_GENERATION>: 32 blocks, 1 `if`
> 2601-2611 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 2612-6608 <OBJECTS_GENERATION>: 129 blocks, 59 `if`
>
> Names that exist: SPAWN_FOREST = 13, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF, SYMBIOSIS_D.
>
> Actor areas that are taken: 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1310 (BARRACKS), 1320 (BLACKSMITH), 500 (NUBIAN_PYRAMID), 501 (RUG), 502 (CACTUS), 503 (ANIMAL_SKELETON), 101 (RELIC).
>
> Lines 2256 to 2264:
> ```rms
> create_player_lands
>   {
>     terrain_type SPAWN_FOREST
>       number_of_tiles 380
>       base_size 7
>
>     clumping_factor 15
>     land_id 500
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 2256 to 2264:
```rms
  create_player_lands
  {
    terrain_type SPAWN_FOREST

    if TINY_MAP
      number_of_tiles 420
      base_size 8
    elseif SMALL_MAP
      number_of_tiles 420
      base_size 8
    elseif MEDIUM_MAP
      number_of_tiles 380
      base_size 7
    elseif LARGE_MAP
      number_of_tiles 320
      base_size 6
    elseif HUGE_MAP
      number_of_tiles 200
      base_size 5
    elseif GIGANTIC_MAP
      number_of_tiles 200
      base_size 5
    elseif LUDIKRIS_MAP
      number_of_tiles 420
      base_size 8
    endif

    clumping_factor 15
    land_id 500
  }
```

---

### 42

> **They ask:** I want hunting out in the field, for whoever gets there first.
>
> > *[Map of 13,906 characters, whole in the lesson itself.]*

**Vitruvius:** After the second block `create_object GOLD`, put this in:

```rms
  create_object DEER
  {
if TINY_MAP
      number_of_groups          1
elseif SMALL_MAP
      number_of_groups          2
elseif MEDIUM_MAP
      number_of_groups          3
elseif LARGE_MAP
      number_of_groups          3
elseif HUGE_MAP
      number_of_groups          4
elseif GIGANTIC_MAP
      number_of_groups          5
endif

    number_of_objects            4
    group_placement_radius          2
    set_tight_grouping
    set_gaia_object_only
    min_distance_to_players          42
    temp_min_distance_group_placement    30
    terrain_to_place_on            SNOW
    min_distance_group_placement      4
  }
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart. I have read it, not played it.

---

### 43

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: On Medium it is right, but it does not change with the size of the map. Mend that.
>
> The script has 13,977 characters in 631 lines. What stands where:
> 2-8 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 9-34 <LAND_GENERATION>: 2 blocks, 0 `if`
> 35-60 <TERRAIN_GENERATION>: 3 blocks, 0 `if`
>   36-42 create_terrain GRASS_SNOW
>   44-49 create_terrain ICE
>   51-59 create_terrain SNOW_FOREST
> 61-77 <ELEVATION_GENERATION>: 1 blocks, 1 `if`
>   62-69 create_elevation 7
>   70 #define STANDARD_RESOURCES
>   71-73 if TINY_MAP / SMALL_MAP
>   74 #define TEAM_RANDOM
> 78-631 <OBJECTS_GENERATION>: 26 blocks, 16 `if`
>
> Names that exist: SNOWPINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 36 to 42:
> ```rms
> create_terrain GRASS_SNOW
>   {
>     base_terrain              ICE
>     land_percent              100
>     spacing_to_other_terrain_types      12
>
>   }
> ```
>
> Lines 62 to 69:
> ```rms
> create_elevation            7
>     {
>       base_terrain            SNOW
>       number_of_clumps          15
>       number_of_tiles            3000
>       set_scale_by_groups
>       set_scale_by_size
>     }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 36 to 42:
```rms
  create_terrain GRASS_SNOW
  {
    base_terrain              ICE
    land_percent              100
if TINY_MAP
    spacing_to_other_terrain_types      10
elseif SMALL_MAP
    spacing_to_other_terrain_types      11
elseif MEDIUM_MAP
    spacing_to_other_terrain_types      12
elseif LARGE_MAP
    spacing_to_other_terrain_types      13
elseif HUGE_MAP
    spacing_to_other_terrain_types      14
elseif GIGANTIC_MAP
    spacing_to_other_terrain_types      15
endif

  }
```

Instead of lines 62 to 69:
```rms
if TINY_MAP
    create_elevation            4
    {
      base_terrain            SNOW
      number_of_clumps          10
      number_of_tiles            2000
      set_scale_by_groups
      set_scale_by_size
    }
else
    create_elevation            7
    {
      base_terrain            SNOW
      number_of_clumps          15
      number_of_tiles            3000
      set_scale_by_groups
      set_scale_by_size
    }
endif
```

---

### 44

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: There is too little forest. Add more.
>
> The script has 45,172 characters in 1,366 lines. What stands where:
> 1-234 before the first section: 0 blocks, 1 `if`
> 235-273 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 274-492 <LAND_GENERATION>: 1 blocks, 9 `if`
> 493-502 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 503-506 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 507-633 <TERRAIN_GENERATION>: 41 blocks, 0 `if`
>   508 #include_drs includes/colour.inc
>   509 color_correction CC_SWAMP
>   511-517 create_terrain OUTSIDE_FOREST
>   519 create_terrain SPAWN_TERRAIN
>   520 create_terrain SPAWN_TERRAIN
>   521 create_terrain SPAWN_TERRAIN
>   522 create_terrain SPAWN_TERRAIN
>   524-531 create_terrain OUTSIDE_TERRAIN_BLEND
>   533-547 create_terrain SPAWN_FOREST_EDGE
>   549 create_terrain SPAWN_FOREST
>   550 create_terrain SPAWN_FOREST
>   551 create_terrain SPAWN_FOREST
>   552 create_terrain SPAWN_FOREST
>   554-561 create_terrain SPAWN_FOREST_VARIATION
>   563-571 create_terrain RESTRICTIVE_TERRAIN
>   573-580 create_terrain SPAWN_BLEND_A
>   582-589 create_terrain SPAWN_BLEND_B
>   591-598 create_terrain SPAWN_BLEND_C
>   600-607 create_terrain SPAWN_BLEND_D
>   609 create_terrain SPAWN_TERRAIN
>   610 create_terrain SPAWN_TERRAIN
>   611 create_terrain SPAWN_TERRAIN
>   612 create_terrain SPAWN_TERRAIN
>   613 create_terrain SPAWN_TERRAIN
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
> 634-650 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 651-1366 <OBJECTS_GENERATION>: 29 blocks, 3 `if`
>
> Names that exist: SPAWN_FOREST_EDGE = 19, SPAWN_FOREST = 10, AESTHETICS, EXTRA_STUFF, RELIC_DISTANCE = 0, RELIC_TYPE_UNRESTRICTED, REGICIDE_SAFE, PRELIMINARIES, GENERATE_LAND_8, GENERATE_LAND_7, GENERATE_LAND_6, GENERATE_LAND_5, GENERATE_LAND_4, GENERATE_LAND_3, GENERATE_LAND_2, GENERATE_LAND_1.
>
> Actor areas that are taken: 1000 (FORAGE_BUSH), 11000 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1035 (HERDABLE_B), 1040 (HUNTABLE_SMALL_B), 1045 (HUNTABLE_B), 1050 (LUREABLE_B).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

After line 561:
```rms
  create_terrain SPAWN_FOREST
  {
    base_terrain SPAWN_FOREST_EDGE
    number_of_tiles 256
    number_of_clumps 256
    set_scale_by_size
    set_scale_by_groups
  }
```

---

### 45

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: I want more trees to cut, and walls of forest. I think of this: palm desert, 13 percent in 9 clumps.
>
> The script has 16,120 characters in 750 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-87 <LAND_GENERATION>: 6 blocks, 0 `if`
> 88-113 <TERRAIN_GENERATION>: 2 blocks, 1 `if`
>   90-97 create_terrain DIRT3
>   99-106 create_terrain DESERT
>   106 #define STANDARD_RESOURCES
>   107-109 if TINY_MAP / SMALL_MAP
>   110 #define TEAM_RANDOM
> 114-750 <OBJECTS_GENERATION>: 22 blocks, 28 `if`
>
> Names that exist: PALM__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`. `set_avoid_player_start_areas` keeps it away from the towns.

After line 88:
```rms
create_terrain PALM_DESERT
{
  base_terrain                   DIRT
  spacing_to_other_terrain_types 5
  land_percent                   13
  number_of_clumps               9
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 46

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Look at `if GENERATE_LAND_2`. On Medium it is right, but it does not change with the size of the map. Mend that.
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
>     213-223 if GENERATE_LAND_2
>     225-264 if GENERATE_LAND_3
>     266-305 if GENERATE_LAND_4
>     307-346 if GENERATE_LAND_5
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
> Names that exist: GENERATE_LAND_2, COASTAL_TERRAIN = 0, AESTHETICS, EXTRA_STUFF, RELIC_DISTANCE = 0, RELIC_TYPE_UNRESTRICTED, STRAGGLER_DISTANCE = 0, STRAGGLER_GROUPS = 16, FRESHWATER_SPACING = 14, FRESHWATER_COUNT = 1024, FRESHWATER_HYBRID_PLACEMENT, HUNTABLE_NEUTRAL_SMALL_COUNT = 1024, HERDABLE_NEUTRAL_GROUPS = 1024, HERDABLE_NEUTRAL_COUNT = 1, HERDABLE_NEUTRAL_SMALL_GROUPS = 0, HERDABLE_NEUTRAL_SMALL_COUNT = 0.
>
> Actor areas that are taken: 0 (GRASS_SINGLE_GREEN), 8002 (PLACEHOLDER_HYBRID_TILE), 8003 (PLACEHOLDER_GENERIC), 8004 (PLACEHOLDER_HYBRID_TILE), 8005 (PLACEHOLDER_GENERIC), 1000 (FORAGE_BUSH), 11000 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1030 (HERDABLE_SMALL_B), 1035 (HERDABLE_B), 1040 (HUNTABLE_SMALL_B), 1045 (HUNTABLE_B), 1050 (LUREABLE_B).
>
> Lines 213 to 223:
> ```rms
> if GENERATE_LAND_2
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

Instead of lines 213 to 223:
```rms
    if GENERATE_LAND_2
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

### 47

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make this fit for every map size.
>
> The script has 178,727 characters in 6,169 lines. What stands where:
> 1-1899 before the first section: 0 blocks, 75 `if`
> 1900-2218 <PLAYER_SETUP>: 0 blocks, 5 `if`
> 2219-2302 <LAND_GENERATION>: 2 blocks, 1 `if`
>   2220 base_terrain BASE_TERRAIN
>   2221 enable_waves 0
>   2223-2234 create_land
>   2236-2243 create_player_lands
>   2245-2301 if ENABLE_PROTOTYPE
> 2303-2362 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 2363-2619 <TERRAIN_GENERATION>: 21 blocks, 2 `if`
> 2620-2630 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 2631-6169 <OBJECTS_GENERATION>: 116 blocks, 56 `if`
>
> Names that exist: CANAL_TERRAIN = 40, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF, SYMBIOSIS_D.
>
> Actor areas that are taken: 1010 (PH_GENERIC_OFF), 1011 (MINING_CAMP), 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1300 (HOUSE), 1310 (BARRACKS), 1320 (BLACKSMITH), 101 (RELIC).
>
> Lines 2236 to 2243:
> ```rms
> create_player_lands
>   {
>     terrain_type CANAL_TERRAIN
>     number_of_tiles 32
>     base_size 6
>     clumping_factor 15
>       circle_radius 21 0
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 2236 to 2243:
```rms
  create_player_lands
  {
    terrain_type CANAL_TERRAIN
    number_of_tiles 32
    base_size 6
    clumping_factor 15

    if TINY_MAP
      circle_radius 17 0
    elseif SMALL_MAP
      circle_radius 21 0
    elseif MEDIUM_MAP
      circle_radius 21 0
    elseif LARGE_MAP
      circle_radius 22 0
    elseif HUGE_MAP
      circle_radius 23 0
    elseif GIGANTIC_MAP
      circle_radius 24 0
    elseif LUDIKRIS_MAP
      circle_radius 26 0
    endif
  }
```

---

### 48

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Look at `create_terrain WATER_TERRAIN`. On Medium it is right, but it does not change with the size of the map. Mend that.
>
> The script has 173,367 characters in 6,009 lines. What stands where:
> 1-1901 before the first section: 0 blocks, 75 `if`
> 1902-2188 <PLAYER_SETUP>: 0 blocks, 5 `if`
> 2189-2257 <LAND_GENERATION>: 2 blocks, 0 `if`
> 2258-2317 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 2318-2746 <TERRAIN_GENERATION>: 43 blocks, 2 `if`
>   2319-2335 if THEME_AMERICAN / THEME_COLD / THEME_AFRICAN / THEME_EASTERN / THEME_TROPICAL / ...
>   2337-2344 create_terrain BASE_TERRAIN
>   2346-2353 create_terrain PLACEHOLDER_TERRAIN
>   2355-2362 create_terrain FISH_TERRAIN
>   2364-2370 create_terrain BASE_TERRAIN
>   2372-2380 create_terrain WATER_TERRAIN
>   2382 if COLLAPSE
>     2383-2389 create_terrain WATER_TERRAIN_BLEND
>     2391-2397 create_terrain WATER_TERRAIN_BLEND
>     2399-2405 create_terrain WATER_TERRAIN_BLEND
>     2407-2413 create_terrain WATER_TERRAIN_BLEND
>     2415-2421 create_terrain WATER_TERRAIN_BLEND
>     2423-2429 create_terrain WATER_TERRAIN_BLEND
>     2431-2437 create_terrain WATER_TERRAIN_BLEND
>     2439-2445 create_terrain WATER_TERRAIN_BLEND
>     2447-2453 create_terrain WATER_TERRAIN_BLEND
>     2455-2461 create_terrain WATER_TERRAIN_BLEND
>     2463-2469 create_terrain WATER_TERRAIN_BLEND
>     2471-2477 create_terrain WATER_TERRAIN_BLEND
>     2479-2485 create_terrain WATER_TERRAIN_BLEND
>     2487-2493 create_terrain WATER_TERRAIN_BLEND
>     2495-2501 create_terrain WATER_TERRAIN_BLEND
>     2503-2509 create_terrain WATER_TERRAIN_BLEND
>   2510 endif of COLLAPSE
>   2512 if KING_OT_HILL
>     2513-2534 create_terrain KOTH_TERRAIN
>     2536-2549 create_terrain ROCK_TERRAIN
>     2551-2563 create_terrain MIDDLE_FOREST
>     2565-2572 if LUDIKRIS_MAP: MIDDLE_FOREST
>     2574-2580 create_terrain KOTH_TERRAIN
>   2581 endif of KING_OT_HILL
>   2583-2591 create_terrain BASE_FOREST
>   2593-2600 create_terrain BASE_FOREST_BLEND_A
>   2602-2609 create_terrain BASE_FOREST_BLEND_B
>   2611-2619 create_terrain POND_TERRAIN
>   2621-2627 create_terrain BASE_FOREST_VARIATION_A
>   2629-2635 create_terrain BASE_FOREST_VARIATION_B
>   2637-2644 create_terrain BASE_FOREST_BLEND_A
>   2646-2653 create_terrain BASE_FOREST_BLEND_B
>   2655-2662 create_terrain BASE_BLEND_A
>   2664-2671 create_terrain BASE_BLEND_B
>   2673-2682 create_terrain BASE_BLEND_C
>   2684-2691 create_terrain BASE_BLEND_D
>   2693-2700 create_terrain FISH_TERRAIN_BLEND_A
>   2702-2709 create_terrain FISH_TERRAIN_BLEND_B
>   ... more ...
> 2747-2757 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 2758-6009 <OBJECTS_GENERATION>: 119 blocks, 42 `if`
>
> Names that exist: WATER_TERRAIN = 15, FISH_TERRAIN = 76, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF.
>
> Actor areas that are taken: 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1300 (HOUSE), 1310 (BARRACKS), 1320 (BLACKSMITH), 500 (PH_GENERIC_ON), 501 (PH_LAND_ON), 101 (RELIC).
>
> Lines 2372 to 2380:
> ```rms
> create_terrain WATER_TERRAIN
>   {
>     base_terrain FISH_TERRAIN
>       number_of_tiles 64
>       number_of_clumps 64
>
>     set_scale_by_groups
>     spacing_to_other_terrain_types 1
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 2372 to 2380:
```rms
  create_terrain WATER_TERRAIN
  {
    base_terrain FISH_TERRAIN

    if LARGE_MAP
      number_of_tiles 94
      number_of_clumps 94
    elseif HUGE_MAP
      number_of_tiles 94
      number_of_clumps 94
    elseif GIGANTIC_MAP
      number_of_tiles 82
      number_of_clumps 82
    elseif LUDIKRIS_MAP
      number_of_tiles 42
      number_of_clumps 42
    else
      number_of_tiles 64
      number_of_clumps 64
    endif

    set_scale_by_groups
    spacing_to_other_terrain_types 1
  }
```

---

### 49

> **They ask:** Add fish, please. I think of this: salmon: 30; shore fish: 20.
>
> > *[Map of 14,728 characters, whole in the lesson itself.]*

**Vitruvius:** After the `endif` of `if GIGANTIC_MAP`, put this in:

```rms
create_object SALMON
{
  number_of_objects 30
  set_gaia_object_only
  set_scaling_to_map_size
  temp_min_distance_group_placement 5
  max_distance_to_other_zones 2
}
create_object SHORE_FISH
{
  number_of_objects 20
  set_gaia_object_only
  set_scaling_to_map_size
  temp_min_distance_group_placement 5
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart. I have read it, not played it.

---

### 50

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The open ground is too bare. Scatter single trees. I think of this: oaktree: 20, at least 8 tiles from the players; oaktree: 2 for every player, at least 4 tiles from the players; oaktree: 3 for every player, at least 6 tiles from the players.
>
> The script has 30,823 characters in 1,418 lines. What stands where:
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
>     384-390 create_object SNOWPINETREE
>     392-400 create_object SNOWPINETREE for every player
>     401-409 create_object SNOWPINETREE for every player
>   411 else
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

After line 411:
```rms
create_object OAKTREE
{
  number_of_objects          20
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players    8
}

create_object OAKTREE /* straggler trees */
{
    number_of_objects             2
    set_gaia_object_only
    set_place_for_every_player
    min_distance_to_players       4
    max_distance_to_players       5
    min_distance_group_placement  2
}
create_object OAKTREE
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

### 51

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Look at `create_player_lands`. On Medium it is right, but it does not change with the size of the map. Mend that.
>
> The script has 194,732 characters in 6,738 lines. What stands where:
> 1-1922 before the first section: 0 blocks, 75 `if`
> 1923-2238 <PLAYER_SETUP>: 0 blocks, 7 `if`
> 2239-2265 <LAND_GENERATION>: 2 blocks, 0 `if`
>   2240 base_terrain FIRST_TRANSITION
>   2241 enable_waves 0
>   2243-2254 create_land
>   2256-2264 create_player_lands
> 2266-2296 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 2297-2331 <CLIFF_GENERATION>: 0 blocks, 1 `if`
> 2332-2772 <TERRAIN_GENERATION>: 47 blocks, 1 `if`
> 2773-6738 <OBJECTS_GENERATION>: 126 blocks, 64 `if`
>
> Names that exist: SPAWN_TERRAIN = 0, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF, LIMIT_GENERATION.
>
> Actor areas that are taken: 1010 (PH_GENERIC_OFF), 1011 (MINING_CAMP), 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1300 (HOUSE), 1310 (BARRACKS), 1320 (BLACKSMITH), 101 (RELIC).
>
> Lines 2256 to 2264:
> ```rms
> create_player_lands
>   {
>     terrain_type SPAWN_TERRAIN
>     number_of_tiles 0
>     base_size 0
>     clumping_factor 15
>     other_zone_avoidance_distance 2
>       circle_radius 27 0
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 2256 to 2264:
```rms
  create_player_lands
  {
    terrain_type SPAWN_TERRAIN
    number_of_tiles 0
    base_size 0
    clumping_factor 15
    other_zone_avoidance_distance 2

    if TINY_MAP
      circle_radius 26 0
    elseif SMALL_MAP
      circle_radius 26 0
    elseif MEDIUM_MAP
      circle_radius 27 0
    elseif LARGE_MAP
      circle_radius 28 0
    elseif HUGE_MAP
      circle_radius 29 0
    elseif GIGANTIC_MAP
      circle_radius 29 0
    elseif LUDIKRIS_MAP
      circle_radius 32 0
    endif
  }
```

---

### 52

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Give every player something to hunt.
>
> The script has 15,887 characters in 838 lines. What stands where:
> 38-44 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 45-79 <LAND_GENERATION>: 2 blocks, 0 `if`
> 80-111 <TERRAIN_GENERATION>: 3 blocks, 0 `if`
> 112-838 <OBJECTS_GENERATION>: 18 blocks, 12 `if`
>   ... more ...
>   276-280 dice: VEZICKA, MALAVEZICKA, NOTHING
>   282-286 dice: JUSTONE, JUSTTWO, JUSTTHREE
>   288-321 if VEZICKA / NOTHING / MALAVEZICKA: WATCH_TOWER, OUTPOST
>   323-326 dice: MOREVILLS, NORMALVILLS
>   328 if MOREVILLS
>     329-352 create_object VILLAGER for every player
>     354-378 create_object VILLAGER for every player
>   379 elseif NORMALVILLS
>     380-403 create_object VILLAGER for every player
>   404 endif of MOREVILLS
>   406-408 dice: HOUSE_GG
>   410-415 dice: BARRACKS_GG, ARCHERY_GG, STABLE_GG, NONE_GG
>   417-433 if HOUSE_GG: HOUSE
>   435-457 if BARRACKS_GG / ARCHERY_GG / STABLE_GG / NONE_GG: BARRACKS, ARCHERY_RANGE, STABLE
>   459 if DEATH_MATCH
>   460 else
>     461-468 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE
>     470-492 create_object SHEEP for every player
>     494-516 create_object SHEEP for every player
>     517-529 if DEATH_MATCH / else
>     531 create_object DEER
>     532 {
>     533-554 if JELENROCKS / JELENULTRA / JELENNOTSOBIG / JELENCOOL / JELENNORMAL / ...
>   556 endif of DEATH_MATCH
>   558 set_loose_grouping
>   559 set_gaia_object_only
>   560 set_place_for_every_player
>   561 min_distance_to_players 10
>   562 max_distance_to_players 22
>   563 }
>   564-574 if DEATH_MATCH / else
>   576-588 if DEATH_MATCH / else
>   592-625 create_object FORAGE for every player
>   626-637 if DEATH_MATCH / else
>   641-665 create_object GOLD for every player
>   669-693 create_object GOLD for every player
>   695-719 create_object GOLD for every player
>   720-731 if DEATH_MATCH / else
>   735-759 create_object STONE for every player
>   763-786 create_object STONE for every player
>   790-798 create_object PALMTREE for every player
>   799-807 create_object PALMTREE for every player
>   809-816 create_object SHORE_FISH
>   818-826 create_object WOLF for every player
>   828-838 create_object WOLF
>
> Names that exist: PIGBAD, PIGNORMAL, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONELIKESHIT, RANOUTOFGOLDDAMMIT, GOLDALMOSTGONE, GOLDTOOLITTLE, GOLDNOTSOGOOD, GOLDGOOD, GOLDENOUGH, GOLDLIKESHIT.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

After line 575:
```rms
create_object BOAR
{
if PIGNORMAL
   number_of_objects 2
number_of_groups 1
elseif PIGBAD
   number_of_objects 1
number_of_groups 1
endif

set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 22
}
```

---

### 53

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Look at `create_land`. On Medium it is right, but it does not change with the size of the map. Mend that.
>
> The script has 76,347 characters in 4,216 lines. What stands where:
> 4-9 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 10-667 <LAND_GENERATION>: 55 blocks, 0 `if`
>   11 base_terrain DLC_SAVANNAH
>   13-39 create_player_lands
>   41 #const SUPERMUD 76
>   45-56 create_land
>   58-66 create_land
>   70 if MAPSIZE_TINY
>     74-82 create_land
>     84-92 create_land
>     94-102 create_land
>     104-112 create_land
>     114-122 create_land
>     124-132 create_land
>     134-142 create_land
>     144-152 create_land
>   154 elseif MAPSIZE_SMALL
>     158-166 create_land
>     168-176 create_land
>     178-186 create_land
>     188-196 create_land
>     198-206 create_land
>     208-216 create_land
>     218-226 create_land
>     228-236 create_land
>   238 elseif MAPSIZE_MEDIUM
>     242-250 create_land
>     252-260 create_land
>     262-270 create_land
>     272-280 create_land
>     282-290 create_land
>     292-300 create_land
>     302-310 create_land
>     312-320 create_land
>     322-330 create_land
>     332-340 create_land
>     342-350 create_land
>     352-360 create_land
>   362 elseif MAPSIZE_NORMAL
>     363 #define AXUMLARGERMAP
>   364 elseif MAPSIZE_LARGE
>     365 #define AXUMLARGERMAP
>   366 elseif MAPSIZE_HUGE
>     367 #define AXUMLARGERMAP
>   368 elseif MAPSIZE_GIANT
>     369 #define AXUMLARGERMAP
>   370 elseif MAPSIZE_MASSIVE
>   ... more ...
> 668-1199 <TERRAIN_GENERATION>: 51 blocks, 0 `if`
> 1200-1233 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 1234-4216 <OBJECTS_GENERATION>: 251 blocks, 3 `if`
>
> Names that exist: 18_MILITARYBUILD, 13_MILITARYBUILD, 8_MILITARYBUILD, AXUM_12VERYFAR, AXUM_12FAR, AXUM_12OUTSIDE, AXUM_12MEDIUM, AXUM_8OUTSIDE, STRANGEROOM, ECOCAMPTERRAIN = 46, CENTRALBUILDING = 1378, BLANKOBJECT = 647, PEKNASOCHA = 1279, SOMEBARRELS = 1330, NICEPAV_C = 626, NICEPAV_B = 625.
>
> Actor areas that are taken: 125 (MAP_REVEALER), 130 (MAP_REVEALER), 132 (MAP_REVEALER), 133 (MAP_REVEALER), 131 (DLC_STELAE_C), 134 (MAP_REVEALER), 137 (MAP_REVEALER), 135 (MAP_REVEALER), 3374 (BARRACKS), 3375 (ARCHERY_RANGE), 11 (FLAG_C), 2010 (BLANKOBJECT), 2009 (HEAVY_SCORPION), 2011 (STRANGETRADE), 1781 (CASTLE), 1782 (DLC_CAMELARCHER).
>
> Lines 45 to 56:
> ```rms
> create_land
> {
>   terrain_type                     DIRT
>   number_of_tiles              500
>   base_size                        34
>
>   border_fuzziness                 20
>   base_elevation 4
>
>   land_position 50 50
>   zone 4
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 45 to 56:
```rms
create_land
{
  terrain_type                     DIRT
  number_of_tiles              500

if MAPSIZE_MINI
  base_size                        28
elseif MAPSIZE_TINY
  base_size                        28
elseif MAPSIZE_SMALL
  base_size                        28
elseif MAPSIZE_MEDIUM
  base_size                        34
elseif MAPSIZE_NORMAL
  base_size                        34
elseif MAPSIZE_LARGE
  base_size                        34
elseif MAPSIZE_HUGE
  base_size                        34
elseif MAPSIZE_GIANT
  base_size                        44
elseif MAPSIZE_MASSIVE
  base_size                        44
else
  base_size                        54
endif

  border_fuzziness                 20

if MAPSIZE_TINY
  base_elevation 4
elseif MAPSIZE_SMALL
  base_elevation 4
elseif MAPSIZE_MEDIUM
  base_elevation 4
else
  base_elevation 4
endif

  land_position 50 50
  zone 4
}
```

---

### 54

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Each player needs more to mine at home.
>
> The script has 35,916 characters in 752 lines. What stands where:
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
>   605-606 create_object GOLD for every player
>   608-609 create_object STONE for every player
>   611-612 create_object 有好果子吃 for every player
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

After line 613:
```rms
create_object GOLD
{ resource_delta rnd(-799,1200) set_circular_placement number_of_objects 8 group_placement_radius 2 number_of_groups 1 set_place_for_every_player set_gaia_object_only min_distance_to_players 24 max_distance_to_players 28 set_tight_grouping min_distance_group_placement 6 avoid_forest_zone 1 }

create_object STONE
{ resource_delta rnd(-349,650) set_circular_placement number_of_objects 6 number_of_groups 1 set_place_for_every_player set_gaia_object_only min_distance_to_players 24 max_distance_to_players 28 set_tight_grouping min_distance_group_placement 6 avoid_forest_zone 1 }
```

---

### 55

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make the ground more varied. I think of this: leaves, 99 percent in 999 clumps; ice, 99 percent in 999 clumps.
>
> The script has 16,753 characters in 838 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-57 <LAND_GENERATION>: 2 blocks, 0 `if`
> 58-171 <TERRAIN_GENERATION>: 16 blocks, 1 `if`
>   59-64 create_terrain GRASS_SNOW
>   66-71 create_terrain LEAVES
>   73-78 create_terrain ICE
>   80-84 create_terrain BAMBOO
>   86-91 create_terrain LEAVES
>   93-98 create_terrain ICE
>   100-104 create_terrain BAMBOO
>   107-111 create_terrain BAMBOO
>   113-118 create_terrain LEAVES
>   120-124 create_terrain GRASS
>   126-130 create_terrain BAMBOO
>   132-137 create_terrain SNOW_FOREST
>   139-144 create_terrain LEAVES
>   146-151 create_terrain GRASS
>   153-157 create_terrain ICE
>   159-164 create_terrain GRASS2
>   164 #define STANDARD_RESOURCES
>   165-167 if TINY_MAP / SMALL_MAP
>   168 #define TEAM_RANDOM
> 172-838 <OBJECTS_GENERATION>: 20 blocks, 29 `if`
>
> Names that exist: SNOWPINE__, BAMBOO__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

After line 105:
```rms
create_terrain LEAVES {
  base_terrain BAMBOO
  land_percent 99
  number_of_clumps 999
  spacing_to_other_terrain_types 2
}

create_terrain ICE {
  base_terrain BAMBOO
  land_percent 99
  number_of_clumps 999
  spacing_to_other_terrain_types 1
}
```

---

### 56

> **They ask:** Every player should have a herd. I think of this: turkey: 2 groups of 4 for every player, at least 10 tiles from the players; turkey: 2 groups of 2 for every player, at least 14 tiles from the players.
>
> > *[Map of 14,199 characters, whole in the lesson itself.]*

**Vitruvius:** After the second block `create_object STONE`, put this in:

```rms
create_object TURKEY
{
   number_of_groups 2
   number_of_objects 4
   set_loose_grouping
   set_gaia_object_only
   set_place_for_every_player
   min_distance_to_players    10
   max_distance_to_players    12
}

create_object TURKEY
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

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player. I have read it, not played it.

---

### 57

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: It is flat as a table. Add hills.
>
> The script has 58,520 characters in 1,715 lines. What stands where:
> 1-101 before the first section: 0 blocks, 2 `if`
> 102-131 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 132-459 <LAND_GENERATION>: 3 blocks, 11 `if`
> 460-463 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 464-891 <TERRAIN_GENERATION>: 118 blocks, 0 `if`
> 892-908 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 909-1715 <OBJECTS_GENERATION>: 20 blocks, 4 `if`
>
> Names that exist: SOUTHERN_TERRAIN = 9, NORTHERN_TERRAIN = 100, SPAWN_TERRAIN = 0, AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_TYPE_UNRESTRICTED, RELIC_SPACING = 12, RELIC_DISTANCE = 0, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 0, HUNTABLE_SMALL_PLACEMENT_ID = 10205, HUNTABLE_SMALL_TIGHT_GROUPING, HUNTABLE_SMALL_GROUPS = 1, HUNTABLE_SMALL_COUNT = 6, HUNTABLE_GROUPS = 1.
>
> Actor areas that are taken: 7000 (PLACEHOLDER_GENERIC), 8000 (ROCK_A), 1000 (FORAGE_BUSH), 11000 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1035 (HERDABLE_B), 1045 (HUNTABLE_B), 1046 (HUNTABLE_B), 1050 (LUREABLE_B), 1060 (FURBEARER_B).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 458:
```rms
<ELEVATION_GENERATION>
  create_elevation 4
  {
    enable_balanced_elevation
    base_terrain SPAWN_TERRAIN

    number_of_tiles 512
    number_of_clumps 24

    spacing 2
  }

  create_elevation 5
  {
    enable_balanced_elevation
    base_terrain NORTHERN_TERRAIN

    number_of_tiles 512
    number_of_clumps 24
  }

  create_elevation 4
  {
    enable_balanced_elevation
    base_terrain SOUTHERN_TERRAIN

    number_of_tiles 256
    number_of_clumps 32
  }
```

---

### 58

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: A lone scout should be in danger. Add predators. I think of this: wolf: 2 for every player, at least 30 tiles from the players.
>
> The script has 19,553 characters in 852 lines. What stands where:
> 1-48 before the first section: 0 blocks, 3 `if`
> 49-65 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 66-107 <LAND_GENERATION>: 0 blocks, 1 `if`
> 108-134 <ELEVATION_GENERATION>: 0 blocks, 1 `if`
> 135-152 <CLIFF_GENERATION>: 0 blocks, 1 `if`
> 153-299 <TERRAIN_GENERATION>: 15 blocks, 1 `if`
> 300-311 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 312-852 <OBJECTS_GENERATION>: 27 blocks, 8 `if`
>   ... more ...
>   661-670 create_object BOAR for every player
>   673-676 if DE_AVAILABLE / CLASSIC_STYLE / else: DLC_DEADTREE, TREE_G, PALMTREE
>   677 {
>   678 number_of_objects 1
>   679 set_gaia_object_only
>   680 set_place_for_every_player
>   681 min_distance_to_players 4
>   682 max_distance_to_players 6
>   683 set_circular_placement
>   684 min_distance_group_placement 2
>   685 }
>   687-690 if DE_AVAILABLE / CLASSIC_STYLE / else: DLC_DEADTREE, TREE_F, PALMTREE
>   691 {
>   692 number_of_objects 2
>   693 set_gaia_object_only
>   694 set_place_for_every_player
>   695 min_distance_to_players 6
>   696 max_distance_to_players 9
>   697 set_circular_placement
>   698 min_distance_group_placement 2
>   699 }
>   701-704 if DE_AVAILABLE / CLASSIC_STYLE / else: DLC_DEADTREE, TREE_I, PALMTREE
>   705 {
>   706 number_of_objects 2
>   707 set_gaia_object_only
>   708 set_place_for_every_player
>   709 min_distance_to_players 6
>   710 max_distance_to_players 9
>   711 set_circular_placement
>   712 min_distance_group_placement 2
>   713 }
>   715-718 if DE_AVAILABLE / CLASSIC_STYLE / else: DLC_DEADTREE, OAKTREE, PALMTREE
>   719 {
>   720 number_of_objects 1
>   721 set_gaia_object_only
>   722 set_place_for_every_player
>   723 min_distance_to_players 6
>   724 max_distance_to_players 9
>   725 set_circular_placement
>   726 min_distance_group_placement 2
>   727 }
>   733-776 create_object GOLD
>   778-811 create_object STONE
>   813-844 create_object BERRY_TYPE
>   848-852 create_object BIRD_TYPE
>
> Names that exist: ATTR_LINE_OF_SIGHT = 1, SET_ATTRIBUTE = 0, MASKING_UNIT = 127, DLC_DESERTGRAVEL = 102, DIRT_FOUNDATION = 27, GRASS_CLIFFS = 16, BIRD_TYPE = 96, BERRY_TYPE = 59, SHEEP_TYPE = 594, CONQUERORS_CD, USERPATCH_1.4, USERPATCH_1.5, HD_EDITION_BASE, HD_EDITION_DLC, WOLOLOKINGDOMS, DLC_NO_WK.
>
> Actor areas that are taken: 1 (VILLAGER).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 728:
```rms
/* Predators */
create_object WOLF {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  temp_min_distance_group_placement 12
  min_distance_group_placement 4
  min_distance_to_players 30
  max_distance_to_players 40
  set_circular_placement
  avoid_forest_zone 4
  avoid_cliff_zone 6
}
```

---

### 59

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add hills, so that high ground counts.
>
> The script has 44,296 characters in 1,146 lines. What stands where:
> 1-71 before the first section: 0 blocks, 2 `if`
> 72-88 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 89-263 <LAND_GENERATION>: 70 blocks, 1 `if`
> 264-267 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 268-522 <TERRAIN_GENERATION>: 36 blocks, 0 `if`
> 523-1146 <OBJECTS_GENERATION>: 21 blocks, 7 `if`
>
> Names that exist: MOUNTAIN_TERRAIN = 76, FLAG_SET, FLAG_CHANCE, AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_TYPE_BALANCED, STRAGGLER_CAA_B = 7001, STRAGGLER_CAA_A = 7000, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 0, LUREABLE_COUNT = 1, HUNTABLE_SMALL_GROUPS = 1, HUNTABLE_SMALL_COUNT = 8, HUNTABLE_GROUPS = 1, HUNTABLE_COUNT = 4.
>
> Actor areas that are taken: 7000 (PLACEHOLDER_GENERIC), 7001 (PLACEHOLDER_GENERIC), 7002 (PLACEHOLDER_GENERIC), 7003 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 8000 (PLANT_DEAD), 5001 (SKELETON), 8001 (SKELETON), 8002 (FLAG_P), 8003 (BOULDER_B), 8004 (BOULDER_A), 8005 (BOULDER_A), 8006 (CACTUS).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 262:
```rms
<ELEVATION_GENERATION>
  create_elevation 7
  {
    enable_balanced_elevation
    base_terrain MOUNTAIN_TERRAIN

    number_of_tiles 99999999
    number_of_clumps 1024

    if MAPSIZE_MINI
      spacing 3
    elseif MAPSIZE_TINY
      spacing 3
    elseif MAPSIZE_SMALL
      spacing 4
    elseif MAPSIZE_MEDIUM
      spacing 4
    elseif MAPSIZE_NORMAL
      spacing 5
    elseif MAPSIZE_LARGE
      spacing 6
    elseif MAPSIZE_HUGE
      spacing 6
    elseif MAPSIZE_GIANT
      spacing 7
    elseif MAPSIZE_MASSIVE
      spacing 8
    elseif MAPSIZE_ENORMOUS
      spacing 8
    elseif MAPSIZE_COLOSSAL
      spacing 9
    elseif MAPSIZE_INCREDIBLE
      spacing 9
    elseif MAPSIZE_MONSTROUS
      spacing 10
    elseif MAPSIZE_LUDICROUS
      spacing 11
    endif
  }
```

---

[Next page](grow_v1_04.md)
