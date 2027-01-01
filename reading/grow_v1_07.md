# For the next class: a finished map grows, piece by piece, page 7 of 34

### 122

> **They ask:** Every player should have a herd. I think of this: sheep: 4 for every player, at least 10 tiles from the players.
>
> > *[Map of 9,695 characters, whole in the lesson itself.]*

**Vitruvius:** After the second block `create_object STONE`, put this in:

```rms
create_object SHEEP
{
  number_of_objects        4
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      10
  max_distance_to_players      12
  max_distance_to_other_zones  7
}

create_object SHEEP
{
  number_of_groups        2
  number_of_objects        2
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
      if TINY_MAP
      min_distance_to_players      14
  max_distance_to_players      25
      else
  min_distance_to_players      14
  max_distance_to_players      25
      endif
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

> **They ask:** Good. Every builder needs a little wood at hand. Add single trees. I think of this: oaktree: 2 for every player, at least 4 tiles from the players; pinetree: 3 for every player, at least 6 tiles from the players.

**Vitruvius:** After the block `create_object DEER`, put this in:

```rms
create_object OAKTREE
{
  number_of_objects        2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      4
  max_distance_to_players      5
  min_distance_group_placement  2
}
create_object PINETREE
{
  number_of_objects        3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      6
  max_distance_to_players      8
  min_distance_group_placement  2
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

> **They ask:** Now this: Add hunting for each player. I think of this: boar: 1 for every player, at least 16 tiles from the players; boar: 1 for every player, at least 16 tiles from the players.

**Vitruvius:** After the block `create_object FORAGE`, put this in:

```rms
create_object BOAR
{
  number_of_objects        1
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      16
  max_distance_to_players      22
}

create_object BOAR
{
  number_of_objects        1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      16
  max_distance_to_players      22
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

> **They ask:** Good. Make fishing worth the boats. I think of this: snapper: 170; shore fish: 25.

**Vitruvius:** After the block `create_object HAWK`, put this in:

```rms
create_object SNAPPER
{
  number_of_objects                   170
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones         4
  min_distance_group_placement  10
}

create_object SHORE_FISH
{
  number_of_objects                   25
  set_scaling_to_map_size
  set_gaia_object_only
 min_distance_group_placement  3
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_scaling_to_map_size` makes the number grow with the map.

> **They ask:** Now the whole file, with everything in it.

**Vitruvius:** Here it is, with the herds of the players, loose trees, game near every town and fish in their places:

> *[Map of 11,384 characters, whole in the lesson itself.]*

I have read it, not played it. Make it a few times and look at it before you show it to friends.

---

### 123

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The open ground is too bare. Scatter single trees.
>
> The script has 21,139 characters in 1,016 lines. What stands where:
> 1-5 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 6-19 <LAND_GENERATION>: 1 blocks, 0 `if`
> 20-1016 <OBJECTS_GENERATION>: 90 blocks, 1 `if`
>   22-26 create_object TOWN_CENTER for every player
>   28-36 create_object VILLAGER for every player
>   38-46 if REGICIDE: KING
>   48 #const REED_TREE 1350
>   50-60 create_object FORAGE for every player
>   61-71 create_object GOLD for every player
>   72-82 create_object STONE for every player
>   83-93 create_object REED_TREE for every player
>   94-104 create_object FORAGE for every player
>   105-115 create_object GOLD for every player
>   116-126 create_object STONE for every player
>   127-137 create_object REED_TREE for every player
>   138-148 create_object FORAGE for every player
>   149-159 create_object GOLD for every player
>   160-170 create_object STONE for every player
>   171-181 create_object REED_TREE for every player
>   182-192 create_object FORAGE for every player
>   193-203 create_object GOLD for every player
>   204-214 create_object STONE for every player
>   215-225 create_object REED_TREE for every player
>   226-236 create_object FORAGE for every player
>   237-247 create_object GOLD for every player
>   248-258 create_object STONE for every player
>   259-269 create_object REED_TREE for every player
>   270-280 create_object FORAGE for every player
>   281-291 create_object GOLD for every player
>   292-302 create_object STONE for every player
>   303-313 create_object REED_TREE for every player
>   314-324 create_object FORAGE for every player
>   325-335 create_object GOLD for every player
>   336-346 create_object STONE for every player
>   347-357 create_object REED_TREE for every player
>   358-368 create_object FORAGE for every player
>   369-379 create_object GOLD for every player
>   380-390 create_object STONE for every player
>   391-401 create_object REED_TREE for every player
>   402-412 create_object FORAGE for every player
>   413-423 create_object GOLD for every player
>   424-434 create_object STONE for every player
>   435-445 create_object REED_TREE for every player
>   446-456 create_object FORAGE for every player
>   457-467 create_object GOLD for every player
>   468-478 create_object STONE for every player
>   479-489 create_object REED_TREE for every player
>   490-500 create_object FORAGE for every player
>   ... more ...
>
> Names that exist: REED_TREE = 1350.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

After line 49:
```rms
create_object REED_TREE
{
  number_of_objects 9320
  set_place_for_every_player
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 5
  max_distance_to_players 6
  set_circular_placement
  resource_delta 50
}
```

---

### 124

> **They ask:** Make the ground prettier with small things. I think of this: rock: 20, at least 10 tiles from the players.
>
> > *[Map of 11,645 characters, whole in the lesson itself.]*

**Vitruvius:** After the `endif` of `if GIGANTIC_MAP`, put this in:

```rms
create_object ROCK
{
    number_of_objects 20
    set_gaia_object_only
    set_scaling_to_map_size
    temp_min_distance_group_placement 10
    min_distance_to_players 10
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart. I have read it, not played it.

---

### 125

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Look at `create_land`. On Medium it is right, but it does not change with the size of the map. Mend that.
>
> The script has 57,554 characters in 2,706 lines. What stands where:
> 1-8 before the first section: 0 blocks, 0 `if`
> 9-12 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 13-2201 <LAND_GENERATION>: 130 blocks, 10 `if`
>   ... more ...
>     1557-1572 create_land
>     1574-1589 create_land
>     1591-1606 create_land
>     1608-1623 create_land
>     1625-1640 create_land
>   1642 elseif POS_4V2
>     1644-1659 create_land
>     1661-1676 create_land
>     1678-1693 create_land
>     1695-1710 create_land
>     1712-1727 create_land
>     1729-1744 create_land
>     1746-1761 create_land
>     1763-1778 create_land
>   1780 elseif POS_2V4
>     1782-1797 create_land
>     1799-1814 create_land
>     1816-1831 create_land
>     1833-1848 create_land
>     1850-1865 create_land
>     1867-1882 create_land
>     1884-1899 create_land
>     1901-1916 create_land
>   1918 elseif POS_7FFA
>     1920-1931 create_land
>     1933-1944 create_land
>     1946-1957 create_land
>     1959-1976 if LNR_ATEAMLEFT / else
>     1978-1989 create_land
>     1991-2002 create_land
>     2004-2015 create_land
>     2017-2033 if LNR_ATEAMLEFT / else
>   2035 elseif POS_8FFA
>     2037-2048 create_land
>     2050-2061 create_land
>     2063-2074 create_land
>     2076-2087 create_land
>     2089-2100 create_land
>     2102-2113 create_land
>     2115-2126 create_land
>     2128-2139 create_land
>   2141 endif of POS_4V4
>   2145-2166 create_land
>   2168-2175 create_land
>   2177-2200 create_land
> 2202-2603 <TERRAIN_GENERATION>: 43 blocks, 0 `if`
> 2604-2699 <OBJECTS_GENERATION>: 1 blocks, 1 `if`
> 2700-2706 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
>
> Names that exist: GNRELEV_LAY_A, GNRELEV_INTENSITY_I, GNRELEV_HEIGHT02, GNR_STANDARDFISH, GNR_NORMALBIRDS, GNR_HOMESTRAGGLE, GNR_CLASSICPRED, GNR_CLASSICLURES, GNR_GIVELURES, GNR_HUNT4MODERN, GNR_GIVEHUNT, GNR_HERD22CLASSIC_B, GNR_HERD4CLASSIC_A, GNR_GIVEHERD_B, GNR_GIVEHERD_A, GNR_RESCLOSE.
>
> Actor areas that are taken: 66 (GOLD).
>
> Lines 2168 to 2175:
> ```rms
> create_land
> {
>   terrain_type                     BEACH
>   land_percent                     100
>   border_fuzziness                 5
>   clumping_factor                  100
>   bottom_border   95
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 2168 to 2175:
```rms
create_land
{
  terrain_type                     BEACH
  land_percent                     100
  border_fuzziness                 5
  clumping_factor                  100
if TINY_MAP
  bottom_border   94
elseif SMALL_MAP
  bottom_border   94
elseif MEDIUM_MAP
  bottom_border   95
elseif LARGE_MAP
  bottom_border   96
elseif HUGE_MAP
  bottom_border   97
elseif GIGANTIC_MAP
  bottom_border   98
elseif LUDIKRIS_MAP
  bottom_border   99
endif
}
```

---

### 126

> **They ask:** Make the ground more varied.
>
> > *[Map of 13,072 characters, whole in the lesson itself.]*

**Vitruvius:** Right below the line `<TERRAIN_GENERATION>`, put this in:

```rms
create_terrain ICE
{
base_terrain SNOW
     land_percent 100
number_of_clumps 1
     spacing_to_other_terrain_types 1
     set_avoid_player_start_areas
     set_scale_by_groups
height_limits 7 7
}
create_terrain ICE
{
base_terrain SNOW
     land_percent 100
number_of_clumps 1
     spacing_to_other_terrain_types 1
     set_avoid_player_start_areas
     set_scale_by_groups
height_limits 7 7
}
create_terrain ICE
{
base_terrain SNOW
     land_percent 100
number_of_clumps 1
     spacing_to_other_terrain_types 1
     set_avoid_player_start_areas
     set_scale_by_groups
height_limits 7 7
}
create_terrain SNOW
{
base_terrain DIRT_SNOW
     land_percent 100
     number_of_clumps 10
}
create_terrain SNOW
{
base_terrain DIRT_SNOW
     land_percent 100
     number_of_clumps 10
}
create_terrain SNOW
{
base_terrain DIRT_SNOW
     land_percent 100
     number_of_clumps 10
}
```

Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`. `set_avoid_player_start_areas` keeps it away from the towns. I have read it, not played it.

---

### 127

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: On Medium it is right, but it does not change with the size of the map. Mend that.
>
> The script has 37,782 characters in 2,110 lines. What stands where:
> 1-10 before the first section: 0 blocks, 0 `if`
> 11-19 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 20-1584 <LAND_GENERATION>: 191 blocks, 0 `if`
> 1585-1839 <TERRAIN_GENERATION>: 14 blocks, 5 `if`
> 1840-2103 <OBJECTS_GENERATION>: 6 blocks, 4 `if`
>   ... more ...
>     1857 #define GNR_GIVEHERD_A
>     1858 #define GNR_GIVEHERD_B
>     1860 #define GNR_HERD4CLASSIC_A
>     1861 #define GNR_HERD22CLASSIC_B
>     1863 #define GNR_GIVEHUNT
>     1864 #define GNR_HUNT4MODERN
>     1866 #define GNR_GIVELURES
>     1867 #define GNR_CLASSICLURES
>     1869 #define GNR_FARGORIG_GIVE
>     1870 #define GNR_FARSORIG_GIVE
>     1872 #define GNR_FARGORIG_TYPE7
>     1873 #define GNR_FARSORIG_TYPE7
>     1875 #define GNR_HOMESTRAGGLE
>     1876 #define GNR_NORMALBIRDS
>     1878 #include_drs GeneratingObjects.inc
>     1880-1931 if 2_PLAYER_GAME / else: RELIC
>   1933 else
>     1935 #define NOEWMODE_STAYNOMADIC
>   1937 endif of EMPIRE_WARS
>   1939-1944 create_object MELKARYBA
>   1946-1964 if NOEWMODE_STAYNOMADIC: VILLAGER
>   1966-1993 if NOEWMODE_STAYNOMADIC: RELIC
>   1995-2014 if NOEWMODE_STAYNOMADIC: KING, VILLAGER
>   2016 if NOEWMODE_STAYNOMADIC
>     2018-2023 dice: 2 chances
>     2024 {
>     2025 number_of_objects 2
>     2026 number_of_groups 999
>     2027 set_loose_grouping
>     2028 set_gaia_object_only
>     2029 temp_min_distance_group_placement 23
>     2030 avoid_forest_zone 3
>     2031 min_distance_group_placement 3
>     2032 }
>     2034-2043 create_object HUNTABLE
>     2045-2050 dice: 2 chances
>     2051 {
>     2052 number_of_objects 1
>     2053 number_of_groups 999
>     2054 set_loose_grouping
>     2055 set_gaia_object_only
>     2056 temp_min_distance_group_placement 24
>     2057 avoid_forest_zone 3
>     2058 min_distance_group_placement 3
>     2059 }
>   ... more ...
> 2104-2110 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
>
> Names that exist: NOEWMODE_STAYNOMADIC, GNRELEV_LAY_A, GNRELEV_INTENSITY_I, GNRELEV_HEIGHT02, GNR_NORMALBIRDS, GNR_HOMESTRAGGLE, GNR_FARSORIG_TYPE7, GNR_FARGORIG_TYPE7, GNR_FARSORIG_GIVE, GNR_FARGORIG_GIVE, GNR_CLASSICLURES, GNR_GIVELURES, GNR_HUNT4MODERN, GNR_GIVEHUNT, GNR_HERD22CLASSIC_B, GNR_HERD4CLASSIC_A.
>
> Actor areas that are taken: 66 (GOLD).
>
> Lines 1995 to 2014:
> ```rms
> if NOEWMODE_STAYNOMADIC
> if REGICIDE
>
> create_object KING
> {
>   set_place_for_every_player
>   min_distance_to_players       2
>   max_distance_to_players       12
> }
> create_object VILLAGER
> {
>   set_place_for_every_player
>   number_of_objects 7
>   temp_min_distance_group_placement  40
>   avoid_forest_zone 2
>   min_distance_group_placement 2
>  }
> endif
>
> endif
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes. `temp_min_distance_group_placement` keeps the groups of one block apart.

Instead of lines 1995 to 2014:
```rms
if NOEWMODE_STAYNOMADIC

/* SPECIAL STUFF FOR REGICIDE */

  if REGICIDE

create_object KING
{
  set_place_for_every_player
  min_distance_to_players       2
  max_distance_to_players       12
}
create_object VILLAGER
{
  set_place_for_every_player
  number_of_objects 7
  if LUDIKRIS_MAP
  temp_min_distance_group_placement  45
  elseif TINY_MAP
  temp_min_distance_group_placement  28
  elseif SMALL_MAP
  temp_min_distance_group_placement  34
  else
  temp_min_distance_group_placement  40
  endif
  avoid_forest_zone 2
  min_distance_group_placement 2
 }
  endif

endif
```

---

### 128

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Look at `create_land`. On Medium it is right, but it does not change with the size of the map. Mend that.
>
> The script has 97,225 characters in 3,672 lines. What stands where:
> 1-177 before the first section: 0 blocks, 6 `if`
> 178-183 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 184-1080 <LAND_GENERATION>: 243 blocks, 2 `if`
>   ... more ...
>   391 create_land
>   392 create_land
>   393 create_land
>   394 create_land
>   396 create_land
>   397 create_land
>   398 create_land
>   399 create_land
>   401 create_land
>   402 create_land
>   403 create_land
>   404 create_land
>   406 create_land
>   407 create_land
>   408 create_land
>   409 create_land
>   411 create_land
>   412 create_land
>   413 create_land
>   414 create_land
>   416 create_land
>   417 create_land
>   418 create_land
>   419 create_land
>   421-427 create_land
>   428-434 create_land
>   435-441 create_land
>   442-448 create_land
>   450-462 create_player_lands
>   464-541 create_land
>   542-619 create_land
>   620-697 create_land
>   698-725 create_land
>   726-803 create_land
>   804-839 create_land
>   840-870 create_land
>   871-901 create_land
>   902-927 create_land
>   928-953 create_land
>   954-975 create_land
>   976-997 create_land
>   998-1019 create_land
>   1021-1042 create_land
>   1044-1050 if BATTLE_ROYALE / else
>   1052-1079 if MIDDLE_LAKE
> 1081-1132 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 1133-3231 <TERRAIN_GENERATION>: 105 blocks, 9 `if`
> 3232-3672 <OBJECTS_GENERATION>: 24 blocks, 1 `if`
>
> Names that exist: MAINLAND = 76, GIGANTIC_MAP, ICE_CROSSING_MIX2 = 59, ICE_CROSSING_MIX1 = 95, MIDDLE_LAKE, SWAMP_SHALLOW = 111, ICE_CROSSING = 26, ICE_BEACH = 37, OUTER_TERRAIN = 23, LARGE_HUNT = 48, SMALL_HUNT = 1239, BIG_FISH2 = 455, BIG_FISH = 455, BIRD = 1028, HERDABLE = 1060, TERRAIN_BLOCKER = 1613.
>
> Actor areas that are taken: 50000 (TERRAIN_BLOCKER), 50001 (TERRAIN_BLOCKER), 50002 (TERRAIN_BLOCKER), 50003 (TERRAIN_BLOCKER), 50004 (TERRAIN_BLOCKER), 10005 (GOLD), 10006 (STONE), 100051 (GOLD), 100061 (STONE), 10007 (FORAGE).
>
> Lines 698 to 725:
> ```rms
> create_land
> {
> terrain_type MAINLAND
> number_of_tiles rnd(2200,5000)
> start_random
> percent_chance 30
> other_zone_avoidance_distance rnd(6,10)
> percent_chance 40
> other_zone_avoidance_distance rnd(3,6)
> percent_chance 30
> other_zone_avoidance_distance 3
> end_random
>
> base_size 1
> top_border 2
> left_border 2
> right_border 2
> bottom_border 2
> start_random
> percent_chance 70
> zone 21
> percent_chance 30
> zone 1
> end_random
>
> border_fuzziness rnd(12,30)
> clumping_factor rnd(2,18)
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 698 to 725:
```rms
create_land
{
terrain_type MAINLAND
if GIGANTIC_MAP
number_of_tiles rnd(3000,8000)
start_random
percent_chance 30
other_zone_avoidance_distance rnd(6,12)
percent_chance 40
other_zone_avoidance_distance rnd(3,6)
percent_chance 30
other_zone_avoidance_distance 3
end_random
elseif HUGE_MAP
number_of_tiles rnd(2800,7000)
start_random
percent_chance 30
other_zone_avoidance_distance rnd(6,12)
percent_chance 40
other_zone_avoidance_distance rnd(3,6)
percent_chance 30
other_zone_avoidance_distance 3
end_random
elseif LARGE_MAP
number_of_tiles rnd(2500,6000)
start_random
percent_chance 30
other_zone_avoidance_distance rnd(6,11)
percent_chance 40
other_zone_avoidance_distance rnd(3,6)
percent_chance 30
other_zone_avoidance_distance 3
end_random
elseif MEDIUM_MAP
number_of_tiles rnd(2200,5000)
start_random
percent_chance 30
other_zone_avoidance_distance rnd(6,10)
percent_chance 40
other_zone_avoidance_distance rnd(3,6)
percent_chance 30
other_zone_avoidance_distance 3
end_random
elseif SMALL_MAP
number_of_tiles rnd(1800,3500)
start_random
percent_chance 30
other_zone_avoidance_distance rnd(5,9)
percent_chance 40
other_zone_avoidance_distance rnd(3,5)
percent_chance 30
other_zone_avoidance_distance 3
end_random
elseif TINY_MAP
number_of_tiles rnd(1200,2000)
start_random
percent_chance 30
other_zone_avoidance_distance rnd(4,8)
percent_chance 40
other_zone_avoidance_distance rnd(3,4)
percent_chance 30
other_zone_avoidance_distance 3
end_random
endif
base_size 1
top_border 2
left_border 2
right_border 2
bottom_border 2
start_random
percent_chance 70
zone 21
percent_chance 30
zone 1
end_random
border_fuzziness rnd(12,30)
clumping_factor rnd(2,18)
}
```

---

### 129

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add patches of other ground. I think of this: base terrain in 16 clumps.
>
> The script has 52,239 characters in 1,642 lines. What stands where:
> 1-667 before the first section: 0 blocks, 11 `if`
> 668-686 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 687-773 <LAND_GENERATION>: 2 blocks, 0 `if`
> 774-867 <ELEVATION_GENERATION>: 1 blocks, 4 `if`
> 868-887 <CLIFF_GENERATION>: 0 blocks, 1 `if`
> 888-1160 <TERRAIN_GENERATION>: 44 blocks, 6 `if`
>   ... more ...
>   963-971 if RND_SPAWN_FOREST_FEW / RND_SPAWN_FOREST_NORMAL / RND_SPAWN_FOREST_MANY / RND_SPAWN_FOREST_EXCESSIVE
>   973-983 if RND_SPAWN_FOREST_SIZE_SMALL / RND_SPAWN_FOREST_SIZE_MEDIUM / RND_SPAWN_FOREST_SIZE_LARGE / RND_SPAWN_FOREST_SIZE_HUGE / RND_SPAWN_FOREST_SIZE_IMMENSE
>   985 #const PLAYER_FOREST_TILES (PLAYER_FOREST_BASE_COUNT * PLAYE
>   987-997 if RND_SPAWN_FOREST_NEAR / RND_SPAWN_FOREST_MEDIUM / RND_SPAWN_FOREST_FAR / RND_SPAWN_FOREST_DISTANT / RND_SPAWN_FOREST_REMOTE
>   999 #const PLAYER_FOREST_AVOIDANCE_EXTERNAL 0
>   1000 #const PLAYER_FOREST_MIN_HEIGHT 0
>   1001 #const PLAYER_FOREST_MAX_HEIGHT 7
>   1002 #const PLAYER_FOREST_SPAWN_AVOIDANCE 0
>   1003 #const PLAYER_FOREST_TEAM_DEDUCTION 0.72
>   1005-1011 if RND_SPAWN_PONDS_ONE / RND_SPAWN_PONDS_TWO
>   1013 #include_drs includes/forest.inc
>   1015-1022 create_terrain BASE_FOREST
>   1024-1030 create_terrain BASE_FOREST_VARIATION_A
>   1032-1038 create_terrain BASE_FOREST_VARIATION_B
>   1040-1046 create_terrain BASE_FOREST
>   1048-1057 create_terrain BASE_BLEND_A
>   1059-1067 create_terrain BASE_BLEND_A
>   1069-1077 create_terrain BASE_BLEND_B
>   1079-1086 create_terrain BASE_BLEND_A
>   1088-1095 create_terrain BASE_BLEND_C
>   1097-1104 create_terrain BASE_BLEND_D
>   1106-1113 create_terrain BASE_FOREST_BLEND
>   1116 create_terrain BASE_FOREST_BLEND
>   1117 create_terrain BASE_FOREST_BLEND
>   1118 create_terrain BASE_FOREST_BLEND
>   1119 create_terrain BASE_FOREST_BLEND
>   1120 create_terrain BASE_FOREST_BLEND
>   1121 create_terrain BASE_FOREST_BLEND
>   1122 create_terrain BASE_FOREST_BLEND
>   1123 create_terrain BASE_FOREST_BLEND
>   1124 create_terrain BASE_FOREST_BLEND
>   1125 create_terrain BASE_FOREST_BLEND
>   1126 create_terrain BASE_FOREST_BLEND
>   1127 create_terrain BASE_FOREST_BLEND
>   1128 create_terrain BASE_FOREST_BLEND
>   1129 create_terrain BASE_FOREST_BLEND
>   1130 create_terrain BASE_FOREST_BLEND
>   1131 create_terrain BASE_FOREST_BLEND
>   1132 create_terrain BASE_FOREST_BLEND
>   1133 create_terrain BASE_FOREST_BLEND
>   1134 create_terrain BASE_FOREST_BLEND
>   1135 create_terrain BASE_FOREST_BLEND
>   1136 create_terrain BASE_FOREST_BLEND
>   1137 create_terrain BASE_FOREST_BLEND
>   1138 create_terrain BASE_FOREST_BLEND
>   ... more ...
> 1161-1642 <OBJECTS_GENERATION>: 7 blocks, 8 `if`
>
> Names that exist: STRAGGLER_FOREST = 19, BASE_TERRAIN = 0, AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_TYPE_BALANCED, HUNTABLE_ADDITIONAL_DISTANCE = rnd(36,40), HUNTABLE_ADDITIONAL_GROUPS = 1, HUNTABLE_DISTANCE = rnd(20,28), HUNTABLE_SMALL_DISTANCE = 18, HUNTABLE_SMALL_GROUPS = 1, HUNTABLE_SMALL_COUNT = 8, HUNTABLE_GROUPS = 1, HUNTABLE_COUNT = 4, GAME_CHICKEN, GAME_HUNTABLE.
>
> Actor areas that are taken: 8000 (WILD_ANIMAL), 8001 (AESTHETIC_FLAT), 8002 (AESTHETIC_GROUPED), 8003 (AESTHETIC_SCATTER), 8010 (SOLID_OBJECT), 8011 (SOLID_SURROUND).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

After line 1114:
```rms
  create_terrain BASE_TERRAIN
  {
    base_terrain STRAGGLER_FOREST
    number_of_tiles 32
    number_of_clumps 16
    set_scale_by_size
    set_scale_by_groups
    terrain_mask 1
  }
```

---

### 130

> **They ask:** Add loose trees. I think of this: palmtree: 12, at least 8 tiles from the players; palmtree: 18, at least 8 tiles from the players; pinetree, as many as find room.
>
> > *[Map of 11,690 characters, whole in the lesson itself.]*

**Vitruvius:** After the `end_random`, put this in:

```rms
create_object PALMTREE
{
  number_of_objects        12
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players      8
  min_distance_group_placement  2
  terrain_to_place_on        GRASS2
}

create_object PALMTREE
{
  number_of_objects        18
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players      8
}

create_object PINETREE
{
  number_of_objects 2
 number_of_groups 99999999
group_placement_radius 1
  set_loose_grouping
  set_gaia_object_only
  min_distance_group_placement 1
  terrain_to_place_on LEAVES
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_scaling_to_map_size` makes the number grow with the map. I have read it, not played it.

---

### 131

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Every player should have a herd. I think of this: turkey: 4 for every player, at least 7 tiles from the players.
>
> The script has 15,611 characters in 689 lines. What stands where:
> 1-13 before the first section: 0 blocks, 0 `if`
> 14-19 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 20-50 <LAND_GENERATION>: 2 blocks, 0 `if`
> 51-211 <TERRAIN_GENERATION>: 23 blocks, 0 `if`
> 212-269 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 270-689 <OBJECTS_GENERATION>: 28 blocks, 1 `if`
>   274-277 create_object TOWN_CENTER for every player
>   279-285 create_object VILLAGER for every player
>   287-293 create_object SCOUT for every player
>   295-317 if REGICIDE: KING, VILLAGER, CASTLE
>   320-326 create_object PLANT for every player
>   328-334 create_object DORADO
>   335-341 create_object SNAPPER
>   342-348 create_object SALMON
>   349-355 create_object DORADO
>   356-362 create_object MARLIN1
>   363-369 create_object DORADO
>   371-379 create_object RELIC for every player
>   382-393 create_object DLC_ORANGEBUSH for every player
>   396-404 create_object DLC_RAINTREE for every player
>   405-413 create_object DLC_RAINTREE for every player
>   416-428 create_object GOLD for every player
>   431-449 create_object GOLD for every player
>   452-470 create_object GOLD for every player
>   473-485 create_object STONE for every player
>   488-506 create_object STONE for every player
>   508-532 create_object DLC_GOOSE for every player
>   534-562 create_object DEER for every player
>   564-572 create_object DLC_RHINO for every player
>   575-604 create_object GOLD
>   607-634 create_object STONE
>   636-654 create_object DLC_TIGER for every player
>   657-670 create_object DLC_TIGER
>   673-683 create_object DLC_RAINTREE
>   686-689 create_object MACAW
>
> Names that exist: UNDERBRUSH_LEAVES = 71, UNDERBRUSH_JUNGLE = 77, GRASS_JUNGLE = 83, GRAVEL_DESERT = 102, GRAVEL_DRY = 70, GRAVEL_WET = 81, BEACH_WET = 80, BEACH_DRY = 79, GRASS_CLIFFS = 16.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

After line 507:
```rms
/* sheep - one less because of the the fish */
create_object TURKEY {
  number_of_objects 4
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 8
  set_circular_placement
  avoid_forest_zone 2
}
```

---

### 132

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make this fit for every map size.
>
> The script has 47,198 characters in 1,723 lines. What stands where:
> 1-86 before the first section: 0 blocks, 2 `if`
> 87-104 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 105-181 <LAND_GENERATION>: 6 blocks, 0 `if`
>   106 base_terrain BASE_FOREST_TRANSITION_A
>   107 enable_waves 0
>   109-119 create_land
>   121-128 create_player_lands
>   130-141 create_land
>   143-154 create_land
>   156-167 create_land
>   169-180 create_land
> 182-201 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 202-205 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 206-838 <TERRAIN_GENERATION>: 69 blocks, 2 `if`
> 839-855 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 856-1723 <OBJECTS_GENERATION>: 26 blocks, 4 `if`
>
> Names that exist: INNER_TERRAIN = 60, AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_DISTANCE = 0, RELIC_TYPE_UNRESTRICTED, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 0, PREDATOR_GROUPS = 0, RESOURCE_RESTRICTION = 2, RESOURCE_SPACING_FAR = 18, RESOURCE_SPACING_DEFAULT = 10, PRELIMINARIES, CONFINED_INCREASE = 1, WATER_DEFAULT, INNER_FOREST_BLEND = 76.
>
> Actor areas that are taken: 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1035 (HERDABLE_B), 1045 (HUNTABLE_B), 1060 (FURBEARER_B), 8000 (ROCK_A), 8001 (GRASS_SINGLE_GREEN), 8002 (GRASS_SINGLE_GREEN), 8003 (GRASS_SINGLE_GREEN), 8004 (GRASS_SINGLE_GREEN), 8005 (GRASS_SINGLE_GREEN), 8006 (GRASS_SINGLE_GREEN), 8007 (SEA_ROCKS_A), 8008 (TREE_REEDS).
>
> Lines 121 to 128:
> ```rms
> create_player_lands
>   {
>     terrain_type INNER_TERRAIN
>     number_of_tiles 0
>     base_size 0
>     clumping_factor 15
>       circle_radius 13
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 121 to 128:
```rms
  create_player_lands
  {
    terrain_type INNER_TERRAIN
    number_of_tiles 0
    base_size 0
    clumping_factor 15

    if MAPSIZE_MINI
      circle_radius 10
    elseif MAPSIZE_TINY
      circle_radius 10
    elseif MAPSIZE_SMALL
      circle_radius 12
    elseif MAPSIZE_MEDIUM
      circle_radius 13
    elseif MAPSIZE_NORMAL
      circle_radius 15
    elseif MAPSIZE_LARGE
      circle_radius 16
    elseif MAPSIZE_HUGE
      circle_radius 17
    elseif MAPSIZE_GIANT
      circle_radius 17
    elseif MAPSIZE_MASSIVE
      circle_radius 18
    elseif MAPSIZE_ENORMOUS
      circle_radius 18
    elseif MAPSIZE_COLOSSAL
      circle_radius 18
    elseif MAPSIZE_INCREDIBLE
      circle_radius 19
    elseif MAPSIZE_MONSTROUS
      circle_radius 19
    elseif MAPSIZE_LUDICROUS
      circle_radius 20
    endif
  }
```

---

### 133

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add fish, please. I think of this: shore fish: 25.
>
> The script has 15,976 characters in 846 lines. What stands where:
> 38-44 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 45-79 <LAND_GENERATION>: 2 blocks, 0 `if`
> 80-111 <TERRAIN_GENERATION>: 3 blocks, 0 `if`
> 112-846 <OBJECTS_GENERATION>: 18 blocks, 12 `if`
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
>   576-591 create_object BOAR for every player
>   592-604 if DEATH_MATCH / else
>   608-641 create_object FORAGE for every player
>   642-653 if DEATH_MATCH / else
>   657-681 create_object GOLD for every player
>   685-709 create_object GOLD for every player
>   711-735 create_object GOLD for every player
>   736-747 if DEATH_MATCH / else
>   751-775 create_object STONE for every player
>   779-802 create_object STONE for every player
>   806-814 create_object PALMTREE for every player
>   815-823 create_object PALMTREE for every player
>   826-834 create_object WOLF for every player
>   836-846 create_object WOLF
>
> Names that exist: RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONELIKESHIT, RANOUTOFGOLDDAMMIT, GOLDALMOSTGONE, GOLDTOOLITTLE, GOLDNOTSOGOOD, GOLDGOOD, GOLDENOUGH, GOLDLIKESHIT, APPLESTERRIBLE, APPLESBAD.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_scaling_to_map_size` makes the number grow with the map.

After line 824:
```rms
create_object SHORE_FISH
{
  number_of_objects                   25
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement  4
  terrain_to_place_on WATER
}
```

---

### 134

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make sure that the players can reach each other.
>
> The script has 36,378 characters in 750 lines. What stands where:
> 40-502 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 503-512 <LAND_GENERATION>: 5 blocks, 0 `if`
> 513-531 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 532-567 <TERRAIN_GENERATION>: 12 blocks, 1 `if`
> 568-750 <OBJECTS_GENERATION>: 76 blocks, 10 `if`
>
> Names that exist: 亲马, 牛子, 草泥马, 兔崽子, 唧唧, 吃牛牛, 林间森林装饰 = 110, 主题森林装饰 = 21, 层林尽染, 吃草泥马, 群居野马, 大楚兴, 吃兔, 吃鸡, 小块地情趣物品 = 710, 大块地情趣物品 = 859.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 566:
```rms
<CONNECTION_GENERATION>
create_connect_all_players_land
{
replace_terrain   主题森林   连接
terrain_cost   主题森林   5
terrain_size      连接  0 1
}
```

---

### 135

> **They ask:** We also want to play Regicide on it. Add what is missing.
>
> > *[Map of 6,530 characters, whole in the lesson itself.]*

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

> **They ask:** Thank you. Next: Add woods.

**Vitruvius:** After the `endif` of `if DESERT_MAP`, put this in:

```rms
if DESERT_MAP

create_terrain FOREST
{
base_terrain DIRT
spacing_to_other_terrain_types 3
land_percent 1
number_of_clumps 3
set_avoid_player_start_areas
set_scale_by_groups
}

else

create_terrain PALM_DESERT
{
base_terrain DIRT
spacing_to_other_terrain_types 3
land_percent 1
number_of_clumps 3
set_avoid_player_start_areas
set_scale_by_groups
}

endif
```

Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`. `set_avoid_player_start_areas` keeps it away from the towns.

> **They ask:** That works. The early food is thin. Add game near every town. I think of this: deer: 4 for every player, at least 18 tiles from the players; boar: 1 for every player, at least 16 tiles from the players; boar: 1 for every player, at least 16 tiles from the players.

**Vitruvius:** After the second block `create_object SHEEP`, put this in:

```rms
create_object DEER
{
number_of_objects 4
group_placement_radius 3
set_loose_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 18
max_distance_to_players 23
}

create_object BOAR
{
number_of_objects 1
set_loose_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 16
max_distance_to_players 21
min_distance_group_placement 3
}

create_object BOAR
{
number_of_objects 1
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 16
max_distance_to_players 22
min_distance_group_placement 3
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

> **They ask:** That works. Give the map cliffs.

**Vitruvius:** After the block `create_elevation 7`, put this in:

```rms
<CLIFF_GENERATION>
min_number_of_cliffs 4
max_number_of_cliffs 10
min_length_of_cliff 3
max_length_of_cliff 7
```

It is a section of its own, and it stands where the game expects it.

> **They ask:** That is all. Give me the whole map now, please.

**Vitruvius:** Here it is, with Regicide, the woods, game near every town and the cliffs in their places:

> *[Map of 7,912 characters, whole in the lesson itself.]*

I have read it, not played it. Make it a few times and look at it before you show it to friends.

---

### 136

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Give this map other looks beside this one, chosen by dice.
>
> The script has 15,538 characters in 769 lines. What stands where:
> 2-14 <PLAYER_SETUP>: 0 blocks, 0 `if`
>   3 random_placement #define GIGA_PACK12 #define CANYON
>   7 #const ROCKS 40
>   9 #const GROUND 6
>   10 #const WOODS1 10
>   11 #const WOODS2 19
>   12 #const PATCH1 14
>   13 #const PATCH2 9
> 15-24 <LAND_GENERATION>: 1 blocks, 0 `if`
> 25-39 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 40-112 <TERRAIN_GENERATION>: 9 blocks, 0 `if`
> 113-769 <OBJECTS_GENERATION>: 24 blocks, 28 `if`
>
> Names that exist: PATCH2 = 9, PATCH1 = 14, WOODS2 = 19, WOODS1 = 10, GROUND = 6, PINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE.
>
> Lines 9 to 13:
> ```rms
> #const GROUND 6
>   #const WOODS1 10
>   #const WOODS2 19
>   #const PATCH1 14
>   #const PATCH2 9
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The dice are thrown once, at the top. Every place below asks for the same name, so the ground and the woods always belong together.

After line 7:
```rms
start_random
percent_chance 50
    #define HOT
percent_chance 50
    #define DRY
end_random
```

Instead of lines 9 to 13:
```rms
if HOT
  #const GROUND 6
  #const WOODS1 10
  #const WOODS2 19
  #const PATCH1 14
  #const PATCH2 9
elseif DRY
  #const GROUND 3
  #const WOODS1 19
  #const WOODS2 18
  #const PATCH1 6
  #const PATCH2 11
endif
```

---

### 137

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Connect the players.
>
> The script has 37,386 characters in 718 lines. What stands where:
> 1-59 before the first section: 0 blocks, 2 `if`
> 60-88 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 89-190 <LAND_GENERATION>: 10 blocks, 0 `if`
> 191-210 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 211-326 <TERRAIN_GENERATION>: 11 blocks, 1 `if`
> 327-718 <OBJECTS_GENERATION>: 30 blocks, 1 `if`
>
> Names that exist: TEMP_TERRAIN = 128, CASTLE_RUINS = 1837, MARKET_STALL = 2284, GOODS = 1321, T_WORKSHOP = 1647, TEMPOBJECT = 278, LENGTH = 80, PH_EXTENDEDSEASONS, PH_AUTUMN_B, PH_ASIAN_B, PH_ASIAN, PH_TROPHICALEAST, PH_TROPHICALSOUTH_B, PH_TROPHICALSOUTH, PH_FROZEN, PH_AUTUMN.
>
> Actor areas that are taken: 99 (WALL), 9999 (CASTLE_RUINS), 700 (T_WORKSHOP), 5000 (SIEGE_WORKSHOP), 5002 (MARKET_STALL), 660 (HOUSE_F), 666 (RUBBLE_1_X_1), 777 (RUBBLE_2_X_2), 888 (CRATER), 6000 (TEMPOBJECT).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 324:
> *[Map of 3,852 characters, whole in the lesson itself.]*

---

### 138

> **They ask:** The ground looks painted with one brush. Mix it. I think of this: grass2, 9 percent in 8 clumps.
>
> > *[Map of 13,119 characters, whole in the lesson itself.]*

**Vitruvius:** After the block `create_terrain PINE_FOREST`, put this in:

```rms
create_terrain GRASS2
{
  base_terrain GRASS
  number_of_clumps 8
  spacing_to_other_terrain_types 1
  land_percent 9
  set_scale_by_size
}
```

Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`. I have read it, not played it.

---

### 139

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: A lone scout should be in danger. Add predators. I think of this: wolf: 2 groups of 2.
>
> The script has 30,112 characters in 1,326 lines. What stands where:
> 1-41 before the first section: 0 blocks, 1 `if`
> 42-50 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 51-407 <LAND_GENERATION>: 10 blocks, 1 `if`
> 408-412 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 413-676 <TERRAIN_GENERATION>: 43 blocks, 0 `if`
> 677-791 <CONNECTION_GENERATION>: 9 blocks, 0 `if`
> 792-1326 <OBJECTS_GENERATION>: 40 blocks, 5 `if`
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
>   1172-1186 create_object SHEEP
>   1188-1200 create_object BLANKOBJECT
>   1202-1209 create_object DLC_IBEX
>   1212-1217 create_object RELIC
>   1218-1223 create_object RELIC
>   1224-1229 create_object RELIC
>   1232-1237 create_object SHORE_FISH
>   1239-1244 create_object SALMON
>   1245-1250 create_object SALMON
>   1252-1257 create_object FISH
>   1260-1269 create_object SNOW_PINE_TREE for every player
>   1270-1280 create_object SNOW_PINE_TREE
>   1282-1291 create_object PINETREE for every player
>   1292-1302 create_object PINETREE
>   1304-1313 create_object PALMTREE for every player
>   1315-1317 create_object HAWK
>   1318-1320 create_object DLC_VULTURE
>   1321-1323 create_object DLC_STORK
>   1324-1326 create_object FALCON
>
> Names that exist: ASSIGN_LAND_8, ASSIGN_LAND_7, ASSIGN_LAND_4, ASSIGN_LAND_6, ASSIGN_LAND_2, ASSIGN_LAND_5, ASSIGN_LAND_3, BOTTOM, MIDDLE, TOP, ASSIGN_LAND_1, T1_RIGHT, T1_LEFT, REEDTREE = 1350, FALCON = 1056, BLANKOBJECT = 647.
>
> Actor areas that are taken: 1337 (SEA_ROCKS_1), 1030 (TOWN_CENTER), 6 (DLC_LLAMA), 7 (SHEEP), 8 (DLC_COW).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 1210:
```rms
create_object WOLF {
  number_of_groups 2
  number_of_objects 2
  set_loose_grouping
  set_gaia_object_only
  max_distance_to_players 35
  set_circular_placement
  avoid_actor_area 1030
  min_distance_group_placement 1
  avoid_forest_zone 1
  temp_min_distance_group_placement 19
  terrain_to_place_on DIRT3
  place_on_specific_land_id 3478
}
```

---

### 140

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: With infinite resources nobody needs the part with stone. Take it away there, but only there.
>
> The script has 173,947 characters in 6,096 lines. What stands where:
> 1-1888 before the first section: 0 blocks, 75 `if`
> 1889-2207 <PLAYER_SETUP>: 0 blocks, 5 `if`
> 2208-2378 <LAND_GENERATION>: 11 blocks, 2 `if`
> 2379-2381 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 2382-2646 <TERRAIN_GENERATION>: 25 blocks, 1 `if`
> 2647-2657 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 2658-6096 <OBJECTS_GENERATION>: 130 blocks, 45 `if`
>   ... more ...
>         4300-4316 create_object PH_GENERIC_OFF for every player
>       4317 endif of EMPIRE_WARS
>       4319-4338 if EMPIRE_WARS: PH_GENERIC_ON, PH_GENERIC_OFF
>       4340-4359 create_object HERDABLE_A for every player
>       4361-4377 create_object HERDABLE_A for every player
>       4379-4400 if FAT_HERDABLE / else: HERDABLE_A
>       4402 if EW_FEUDAL
>       4403 else
>         4404-4437 create_object HERDABLE_A for every player
>         4439-4480 if EW_DARK / else: HERDABLE_A
>       4481 endif of EW_FEUDAL
>       4483-4504 create_object LUREABLE_A for every player
>       4506-4527 create_object LUREABLE_A for every player
>     4528 endif of DEATH_MATCH
>     4530 if DEATH_MATCH
>     4531 else
>       4532-4569 create_object PREDATOR_A
>       4571-4599 create_object O_STRAGGLER
>     4600 endif of DEATH_MATCH
>     4602-4647 if LEGACY_RELICS: RELIC
>     4649-4663 create_object RELIC for every player
>     4665-4679 create_object RELIC for every player
>     4681-4702 create_object STONE for every player
>     4704-4726 create_object STONE for every player
>     4728-4736 create_object PH_WATER_ON
>     4738 #define EXTRA_STUFF
>     4739 if EXTRA_STUFF
>       4740 if EMPIRE_WARS
>         4742-4745 dice: LM_A, LF_A
>         4747-4755 if CENTRALISE_OBJECT / else: LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF
>         4756 {
>         4757 set_place_for_every_player
>         4758 min_distance_to_players 1
>         4759 actor_area_to_place_in 2000
>         4761 actor_area 1000
>         4762 actor_area_radius 0
>         4764 avoid_actor_area 1000
>         4765 avoid_actor_area 5102
>         4766 avoid_actor_area 5103
>         4768-4775 if CENTRALISE_OBJECT / else
>         4776 }
>         4778-4781 dice: LM_B, LF_B
>         4783-4791 if CENTRALISE_OBJECT / else: LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF
>         4792 {
>         4793 set_place_for_every_player
>   ... more ...
>
> Names that exist: AESTHETICS, PLACEMENT_B, PLACEMENT_A, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF.
>
> Actor areas that are taken: 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1310 (BARRACKS), 1320 (BLACKSMITH), 500 (PH_GENERIC_ON), 501 (ROCK_B), 502 (PH_GENERIC_ON), 101 (RELIC).
>
> Lines 4681 to 4726:
> ```rms
> create_object STONE
>       {
>         set_place_for_every_player
>         set_gaia_object_only
>         number_of_objects 3
>         set_tight_grouping
>         group_placement_radius 1
>         min_distance_to_players 24
>         temp_min_distance_group_placement 12
>         find_closest
>         place_on_specific_land_id 500
>
>         max_distance_to_other_zones 4
>         avoid_forest_zone 3
>         avoid_cliff_zone 3
>
>         actor_area 120
>         actor_area_radius 10
>
>         avoid_actor_area 120 /* Extra Stone A */
>         avoid_actor_area 5020 /* Map Edge */
>       }
>
>       create_object STONE
>       {
>         set_place_for_every_player
>         set_gaia_object_only
>         number_of_objects 3
>         set_tight_grouping
>         group_placement_radius 1
>         min_distance_to_players 24
>         temp_min_distance_group_placement 12
>         find_closest
>         place_on_specific_land_id 510
>
>         max_distance_to_other_zones 4
>         avoid_forest_zone 3
>         avoid_cliff_zone 3
>
>         actor_area 121
>         actor_area_radius 10
>
>         avoid_actor_area 120 /* Extra Stone A */
>         avoid_actor_area 121 /* Extra Stone B */
>         avoid_actor_area 5020 /* Map Edge */
>       }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** There is no word for "not", so the first half after `if INFINITE_RESOURCES` stays empty, and `else` serves every other game. They stay as they were. `temp_min_distance_group_placement` keeps the groups of one block apart.

Instead of lines 4681 to 4726:
```rms
    if INFINITE_RESOURCES
    else
      create_object STONE
      {
        set_place_for_every_player
        set_gaia_object_only
        number_of_objects 3
        set_tight_grouping
        group_placement_radius 1
        min_distance_to_players 24
        temp_min_distance_group_placement 12
        find_closest
        place_on_specific_land_id 500

        max_distance_to_other_zones 4
        avoid_forest_zone 3
        avoid_cliff_zone 3

        actor_area 120
        actor_area_radius 10

        avoid_actor_area 120 /* Extra Stone A */
        avoid_actor_area 5020 /* Map Edge */
      }

      create_object STONE
      {
        set_place_for_every_player
        set_gaia_object_only
        number_of_objects 3
        set_tight_grouping
        group_placement_radius 1
        min_distance_to_players 24
        temp_min_distance_group_placement 12
        find_closest
        place_on_specific_land_id 510

        max_distance_to_other_zones 4
        avoid_forest_zone 3
        avoid_cliff_zone 3

        actor_area 121
        actor_area_radius 10

        avoid_actor_area 120 /* Extra Stone A */
        avoid_actor_area 121 /* Extra Stone B */
        avoid_actor_area 5020 /* Map Edge */
      }
    endif
```

---

### 141

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: A lone scout should be in danger. Add predators.
>
> The script has 17,179 characters in 930 lines. What stands where:
> 38-42 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 43-240 <LAND_GENERATION>: 13 blocks, 0 `if`
> 241-296 <TERRAIN_GENERATION>: 6 blocks, 0 `if`
> 297-930 <OBJECTS_GENERATION>: 30 blocks, 8 `if`
>   298-304 create_object TOWN_CENTER for every player
>   306-311 create_object VILLAGER for every player
>   313-319 create_object SCOUT for every player
>   320-342 if REGICIDE: VILLAGER, KING, CASTLE
>   344-348 dice: RELICCOOL, RELICFEW, RELICBAD
>   350-380 create_object RELIC
>   381-386 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE, WHAT_IS_THAT
>   388-437 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / WHAT_IS_THAT: HAWK, MACAW, STORMY_DOG
>   439-446 create_object BOAR for every player
>   447-459 if DEATH_MATCH / else
>   463-496 create_object FORAGE for every player
>   497-508 if DEATH_MATCH / else
>   512-536 create_object GOLD for every player
>   540-564 create_object GOLD for every player
>   566-590 create_object GOLD for every player
>   591-602 if DEATH_MATCH / else
>   606-630 create_object STONE for every player
>   634-657 create_object STONE for every player
>   663-674 create_object GOLD for every player
>   678-689 create_object GOLD for every player
>   693-704 create_object GOLD for every player
>   708-719 create_object STONE for every player
>   723-734 create_object STONE for every player
>   736-746 create_object GOLD
>   748-758 create_object GOLD
>   760-770 create_object GOLD
>   774-781 create_object SNAPPER
>   783-789 create_object SHORE_FISH
>   791-800 create_object SHEEP for every player
>   802-811 create_object SHEEP for every player
>   813-822 create_object SHEEP for every player
>   824-833 create_object DEER for every player
>   835-844 create_object BOAR for every player
>   846-855 create_object BOAR for every player
>   858-868 create_object FORAGE for every player
>   871-879 create_object OAKTREE for every player
>   881-889 create_object OAKTREE for every player
>   890-902 if LARGE_MAP: FORAGE
>   904-916 if HUGE_MAP: FORAGE
>   918-930 if GIGANTIC_MAP: FORAGE
>
> Names that exist: RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONELIKESHIT, RANOUTOFGOLDDAMMIT, GOLDALMOSTGONE, GOLDTOOLITTLE, GOLDNOTSOGOOD, GOLDGOOD, GOLDENOUGH, GOLDLIKESHIT, APPLESTERRIBLE, APPLESBAD.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

After line 869:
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

---

### 142

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make sure that the players can reach each other.
>
> The script has 35,081 characters in 760 lines. What stands where:
> 1-76 before the first section: 0 blocks, 2 `if`
> 77-93 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 94-228 <LAND_GENERATION>: 57 blocks, 2 `if`
> 229-238 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 239-242 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 243-445 <TERRAIN_GENERATION>: 20 blocks, 0 `if`
> 446-760 <OBJECTS_GENERATION>: 12 blocks, 6 `if`
>
> Names that exist: BASE_TERRAIN = 0, AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_TYPE_UNRESTRICTED, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 0, HUNTABLE_SMALL_PLACEMENT_ID = 10205, HUNTABLE_SMALL_TIGHT_GROUPING, HUNTABLE_SMALL_GROUPS = 1, HUNTABLE_SMALL_COUNT = 8, HERDABLE_STARTING_COUNT_FOUR, STONE_SECONDARY, STONE_SECONDARY_CAA_B = 7001, STONE_SECONDARY_CAA_A = 7000, STONE_SECONDARY_DISTANCE = 18.
>
> Actor areas that are taken: 7000 (ROCK_A), 7001 (PLACEHOLDER_GENERIC), 1500 (RELIC).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 444:
```rms
<CONNECTION_GENERATION>
  create_connect_all_players_land
  {
    replace_terrain WATER_SHALLOW SHALLOWS
    replace_terrain WATER_MEDIUM SHALLOWS
    replace_terrain WATER_DEEP SHALLOWS

    terrain_cost BASE_TERRAIN 1
    terrain_cost WATER_SHALLOW 2
    terrain_cost WATER_MEDIUM 3
    terrain_cost WATER_DEEP 4

    terrain_size WATER_SHALLOW 1 0
    terrain_size WATER_MEDIUM 1 0
    terrain_size WATER_DEEP 1 0
  }
```

---

### 143

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: It is flat as a table. Add hills.
>
> The script has 190,467 characters in 6,724 lines. What stands where:
> 1-1997 before the first section: 0 blocks, 81 `if`
> 1998-2316 <PLAYER_SETUP>: 0 blocks, 5 `if`
> 2317-2355 <LAND_GENERATION>: 2 blocks, 0 `if`
> 2356-3278 <TERRAIN_GENERATION>: 114 blocks, 1 `if`
> 3279-3289 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 3290-6724 <OBJECTS_GENERATION>: 110 blocks, 56 `if`
>
> Names that exist: BASE_TERRAIN = 100, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF, SYMBIOSIS_D.
>
> Actor areas that are taken: 1130 (PH_GENERIC_ON), 1010 (PH_GENERIC_OFF), 1011 (MINING_CAMP), 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1310 (BARRACKS), 1320 (BLACKSMITH), 101 (RELIC).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 2354:
```rms
<ELEVATION_GENERATION>

  create_elevation 5
  {
    enable_balanced_elevation
    base_terrain BASE_TERRAIN

    if TINY_MAP
      number_of_tiles 717
      number_of_clumps 45
    elseif SMALL_MAP
      number_of_tiles 1075
      number_of_clumps 67
    elseif MEDIUM_MAP
      number_of_tiles 1434
      number_of_clumps 90
    elseif LARGE_MAP
      number_of_tiles 2048
      number_of_clumps 128
    elseif HUGE_MAP
      number_of_tiles 2458
      number_of_clumps 154
    elseif GIGANTIC_MAP
      number_of_tiles 2970
      number_of_clumps 186
    elseif LUDIKRIS_MAP
      number_of_tiles 11776
      number_of_clumps 736
    endif
  }
```

---

[Next page](grow_v1_08.md)
