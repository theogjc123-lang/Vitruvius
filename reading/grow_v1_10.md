# For the next class: a finished map grows, piece by piece, page 10 of 34

### 191

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make the ground more varied. I think of this: base terrain, 100 percent in 512 clumps; base terrain, 100 percent in 512 clumps; base terrain, 100 percent in 512 clumps; base terrain, 100 percent in 512 clumps; base terrain, 100 percent in 512 clumps.
>
> The script has 115,832 characters in 3,080 lines. What stands where:
> 1-266 before the first section: 0 blocks, 3 `if`
> 267-289 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 290-548 <LAND_GENERATION>: 135 blocks, 1 `if`
> 549-558 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 559-562 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 563-1898 <TERRAIN_GENERATION>: 148 blocks, 1 `if`
>   564 #include_drs includes/colour.inc
>   566 if COLLAPSE
>     568-575 create_terrain BASE_TERRAIN
>     577-584 create_terrain BASE_TERRAIN
>     586-593 create_terrain BASE_TERRAIN
>     595-602 create_terrain BASE_TERRAIN
>     604-611 create_terrain BASE_TERRAIN
>     613-620 create_terrain BASE_TERRAIN
>     622-629 create_terrain BASE_TERRAIN
>     631-638 create_terrain BASE_TERRAIN
>     640-647 create_terrain BASE_TERRAIN
>     649-656 create_terrain BASE_TERRAIN
>     658-665 create_terrain BASE_TERRAIN
>     667-674 create_terrain BASE_TERRAIN
>     676-683 create_terrain BASE_TERRAIN
>     685-692 create_terrain BASE_TERRAIN
>     694-701 create_terrain BASE_TERRAIN
>     703-710 create_terrain BASE_TERRAIN
>     712-719 create_terrain BASE_TERRAIN
>     721-728 create_terrain BASE_TERRAIN
>     730-737 create_terrain BASE_TERRAIN
>     739-746 create_terrain BASE_TERRAIN
>     748-755 create_terrain BASE_TERRAIN
>     757-764 create_terrain BASE_TERRAIN
>     766-773 create_terrain BASE_TERRAIN
>     775-782 create_terrain BASE_TERRAIN
>     784-791 create_terrain BASE_TERRAIN
>     793-800 create_terrain BASE_TERRAIN
>   801 endif of COLLAPSE
>   803-811 create_terrain PLACEHOLDER_TERRAIN_A
>   813-819 create_terrain MIDDLE_TERRAIN
>   821-828 create_terrain MIDDLE_TERRAIN
>   830-838 create_terrain PLACEHOLDER_TERRAIN_A
>   840-846 create_terrain MIDDLE_EDGE
>   848-855 create_terrain MIDDLE_TERRAIN
>   857-865 create_terrain PLACEHOLDER_TERRAIN_A
>   867-873 create_terrain MIDDLE_EDGE
>   875-882 create_terrain MIDDLE_TERRAIN
>   884-892 create_terrain PLACEHOLDER_TERRAIN_A
>   894-900 create_terrain MIDDLE_EDGE
>   902-909 create_terrain MIDDLE_TERRAIN
>   911-919 create_terrain PLACEHOLDER_TERRAIN_A
>   921-927 create_terrain MIDDLE_EDGE
>   929-936 create_terrain MIDDLE_TERRAIN
>   938-946 create_terrain PLACEHOLDER_TERRAIN_A
>   ... more ...
> 1899-3080 <OBJECTS_GENERATION>: 41 blocks, 3 `if`
>
> Names that exist: BASE_TERRAIN = 12, BEACH_TERRAIN = 108, BLOOD_POOL = 1611, AESTHETICS, EXTRA_STUFF, RELIC_CAA_B = 2500, RELIC_CAA_A = 2010, RELIC_EDGE_DISTANCE = 6, RELIC_ZONE_DISTANCE = 8, RELIC_TYPE_UNRESTRICTED, STRAGGLER_CAA_A = 2502, SALTWATER_COUNT = 0, PREDATOR_GROUPS = 0, GOLD_PRIMARY, GOLD_PRIMARY_DISTANCE = 8, GOLD_PRIMARY_SIZE = 3.
>
> Actor areas that are taken: 1035 (HERDABLE_B), 1036 (HERDABLE_A), 1040 (HUNTABLE_SMALL_B), 1045 (HUNTABLE_B), 1046 (HUNTABLE_B), 1050 (LUREABLE_B), 1060 (FURBEARER_B), 1300 (M_STRAGGLER), 8000 (PLACEHOLDER_GENERIC_TILE), 8001 (SHIPWRECK_TRANSPORT), 8002 (PLACEHOLDER_HYBRID_TILE), 8003 (BARRELS), 8004 (TARGET_A), 8005 (CENTRE_AESTHETIC_A), 8006 (COASTAL_AESTHETIC), 8007 (STRAGGLER_COASTAL).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

After line 566:
```rms
    create_terrain BASE_TERRAIN
    {
      base_terrain BASE_TERRAIN
      land_percent 100
      number_of_clumps 512
      set_scale_by_groups
      beach_terrain BEACH_TERRAIN
    }

    create_terrain BASE_TERRAIN
    {
      base_terrain BASE_TERRAIN
      land_percent 100
      number_of_clumps 512
      set_scale_by_groups
      beach_terrain BEACH_TERRAIN
    }

    create_terrain BASE_TERRAIN
    {
      base_terrain BASE_TERRAIN
      land_percent 100
      number_of_clumps 512
      set_scale_by_groups
      beach_terrain BEACH_TERRAIN
    }

    create_terrain BASE_TERRAIN
    {
      base_terrain BASE_TERRAIN
      land_percent 100
      number_of_clumps 512
      set_scale_by_groups
      beach_terrain BEACH_TERRAIN
    }

    create_terrain BASE_TERRAIN
    {
      base_terrain BASE_TERRAIN
      land_percent 100
      number_of_clumps 512
      set_scale_by_groups
      beach_terrain BEACH_TERRAIN
    }

    create_terrain BASE_TERRAIN
    {
      base_terrain BASE_TERRAIN
      land_percent 100
      number_of_clumps 512
      set_scale_by_groups
      beach_terrain BEACH_TERRAIN
    }
```

---

### 192

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Look at `if TINY_MAP / SMALL_MAP / MEDIUM_MAP / LARGE_MAP / HUGE_MAP / ...`. On Medium it is right, but it does not change with the size of the map. Mend that.
>
> The script has 567,238 characters in 23,526 lines. What stands where:
> 1-1908 before the first section: 0 blocks, 75 `if`
> 1909-2227 <PLAYER_SETUP>: 0 blocks, 5 `if`
> 2228-17612 <LAND_GENERATION>: 426 blocks, 11 `if`
>   2229 base_terrain BASE_TERRAIN
>   2230 enable_waves 0
>   2232-2239 create_land
>   2241 #define MEDIUM_MOUNTAIN_A
>   2242 #define MEDIUM_MOUNTAIN_B
>   2244-2251 dice: MOUNTAIN_SIZE_AA, MOUNTAIN_SIZE_AB, MOUNTAIN_SIZE_AC, MOUNTAIN_SIZE_AD, MOUNTAIN_SIZE_AE, MOUNTAIN_SIZE_AF
>   2253-2260 dice: MOUNTAIN_SIZE_BA, MOUNTAIN_SIZE_BB, MOUNTAIN_SIZE_BC, MOUNTAIN_SIZE_BD, MOUNTAIN_SIZE_BE, MOUNTAIN_SIZE_BF
>   2262-2269 dice: MOUNTAIN_SIZE_CA, MOUNTAIN_SIZE_CB, MOUNTAIN_SIZE_CC, MOUNTAIN_SIZE_CD, MOUNTAIN_SIZE_CE, MOUNTAIN_SIZE_CF
>   2271-2278 dice: MOUNTAIN_SIZE_DA, MOUNTAIN_SIZE_DB, MOUNTAIN_SIZE_DC, MOUNTAIN_SIZE_DD, MOUNTAIN_SIZE_DE, MOUNTAIN_SIZE_DF
>   2280-2287 dice: MOUNTAIN_SIZE_EA, MOUNTAIN_SIZE_EB, MOUNTAIN_SIZE_EC, MOUNTAIN_SIZE_ED, MOUNTAIN_SIZE_EE, MOUNTAIN_SIZE_EF
>   2289-2296 dice: MOUNTAIN_SIZE_FA, MOUNTAIN_SIZE_FB, MOUNTAIN_SIZE_FC, MOUNTAIN_SIZE_FD, MOUNTAIN_SIZE_FE, MOUNTAIN_SIZE_FF
>   2298-2305 dice: MOUNTAIN_SIZE_GA, MOUNTAIN_SIZE_GB, MOUNTAIN_SIZE_GC, MOUNTAIN_SIZE_GD, MOUNTAIN_SIZE_GE, MOUNTAIN_SIZE_GF
>   2307-2314 dice: MOUNTAIN_SIZE_HA, MOUNTAIN_SIZE_HB, MOUNTAIN_SIZE_HC, MOUNTAIN_SIZE_HD, MOUNTAIN_SIZE_HE, MOUNTAIN_SIZE_HF
>   2316-2323 dice: MOUNTAIN_SIZE_IA, MOUNTAIN_SIZE_IB, MOUNTAIN_SIZE_IC, MOUNTAIN_SIZE_ID, MOUNTAIN_SIZE_IE, MOUNTAIN_SIZE_IF
>   2325-2332 dice: MOUNTAIN_SIZE_JA, MOUNTAIN_SIZE_JB, MOUNTAIN_SIZE_JC, MOUNTAIN_SIZE_JD, MOUNTAIN_SIZE_JE, MOUNTAIN_SIZE_JF
>   2334 if THIN_MOUNTAIN
>     2335-2368 create_land
>     2370-2403 create_land
>     2405-2438 create_land
>     2440-2473 create_land
>     2475-2508 create_land
>     2510-2543 create_land
>     2545-2578 create_land
>     2580-2613 create_land
>     2615-2648 create_land
>     2650-2683 create_land
>     2685-2718 create_land
>     2720-2753 create_land
>     2755-2788 create_land
>     2790-2823 create_land
>   2824 endif of THIN_MOUNTAIN
>   2826 if MEDIUM_MOUNTAIN_A
>     2827-2860 create_land
>     2862-2895 create_land
>     2897-2930 create_land
>     2932-2965 create_land
>     2967-3000 create_land
>     3002-3035 create_land
>     3037-3070 create_land
>     3072-3105 create_land
>     3107-3140 create_land
>     3142-3175 create_land
>     3177-3210 create_land
>     3212-3245 create_land
>     3247-3280 create_land
>   ... more ...
> 17613-17614 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 17615-19701 <TERRAIN_GENERATION>: 193 blocks, 13 `if`
> 19702-23526 <OBJECTS_GENERATION>: 125 blocks, 55 `if`
>
> Names that exist: MEDIUM_MOUNTAIN_B, MEDIUM_MOUNTAIN_A, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF.
>
> Actor areas that are taken: 1011 (MINING_CAMP), 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1310 (BARRACKS), 1320 (BLACKSMITH), 500 (PH_WATER_ON), 501 (PH_WATER_ON), 101 (RELIC).
>
> Lines 2241 to 2242:
> ```rms
> #define MEDIUM_MOUNTAIN_A
>     #define MEDIUM_MOUNTAIN_B
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 2241 to 2242:
```rms
  if TINY_MAP
    #define THIN_MOUNTAIN
  elseif SMALL_MAP
    #define THIN_MOUNTAIN
  elseif MEDIUM_MAP
    #define MEDIUM_MOUNTAIN_A
    #define MEDIUM_MOUNTAIN_B
  elseif LARGE_MAP
    #define LARGE_MOUNTAIN_A
    #define LARGE_MOUNTAIN_B
    #define LARGE_MOUNTAIN_C
  elseif HUGE_MAP
    #define LARGE_MOUNTAIN_A
    #define LARGE_MOUNTAIN_B
    #define LARGE_MOUNTAIN_C
  elseif GIGANTIC_MAP
    #define LARGE_MOUNTAIN_A
    #define LARGE_MOUNTAIN_B
    #define LARGE_MOUNTAIN_C
  elseif LUDIKRIS_MAP
    #define ENORMOUS_MOUNTAIN_A
    #define ENORMOUS_MOUNTAIN_B
    #define ENORMOUS_MOUNTAIN_C
    #define ENORMOUS_MOUNTAIN_D
    #define ENORMOUS_MOUNTAIN_E
    #define ENORMOUS_MOUNTAIN_F
  endif
```

---

### 193

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: In Empire Wars, the part with stone should be different from the other games.
>
> The script has 55,772 characters in 2,698 lines. What stands where:
> 1-34 before the first section: 0 blocks, 1 `if`
> 35-39 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 40-305 <LAND_GENERATION>: 3 blocks, 5 `if`
> 306-2066 <TERRAIN_GENERATION>: 221 blocks, 2 `if`
> 2067-2698 <OBJECTS_GENERATION>: 2 blocks, 12 `if`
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
>   2134-2164 if INFINITE_RESOURCES / else: STONE
>   2168-2213 if INFINITE_RESOURCES / else: GOLD
>   2217-2263 if INFINITE_RESOURCES / else: GOLD
>   2267 if INFINITE_RESOURCES
>   2268 else
>     2270-2313 create_object STONE for every player
>     2315-2358 create_object STONE for every player
>   2360 endif of INFINITE_RESOURCES
>   2365-2374 if TINY_MAP: RELIC
>   2376-2427 if INFINITE_RESOURCES / else: STONE, OYSTERS, GOLD
>   2430-2466 if MEDIUM_MAP: GOLD, STONE
>   2469-2515 if LARGE_MAP: GOLD, STONE
>   2518-2574 if HUGE_MAP: GOLD, STONE
>   2577-2633 if GIGANTIC_MAP: GOLD, STONE
>   2636-2696 if LUDIKRIS_MAP: GOLD, STONE
>
> Names that exist: GNR_SPLITSTARTSTONES, GNR_FARS_CLASSIC, GNR_FARG_CLASSIC, GNR_FARSMODERN_GIVE, GNR_FARGMODERN_GIVE, GNR_MAP15STRAGGLE, GNR_MAPSTRAGGLE, GNR_STANDARDFISH, GNR_NORMALBIRDS, GNR_HOMESTRAGGLE, GNR_CLASSICLURES, GNR_GIVELURES, GNR_HUNTABLE_AVOID_BERRIES, GNR_HUNT3OR4CLASSIC, GNR_GIVEHUNT, GNR_HERDBDIST_CL.
>
> Actor areas that are taken: 63 (STONE), 61 (GOLD), 62 (GOLD), 64 (STONE).
>
> Lines 2134 to 2164:
> ```rms
> if INFINITE_RESOURCES
> else
>
> create_object STONE
> {
>   number_of_objects          4
>   group_placement_radius     3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    12 /* 13-15 */
>   max_distance_to_players    60
>   find_closest
>   avoid_actor_area 6158
>   min_distance_group_placement  5
>   max_distance_to_other_zones  6
>
>   avoid_forest_zone 2
>
>   actor_area 63
> if GNR_SPLITSTARTSTONES
>   actor_area_radius 16
> else
>   actor_area_radius 5
> endif
>
>   avoid_actor_area 14 /* kericek */
>   avoid_actor_area 12
>
> }
> endif
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** What stands after `if EMPIRE_WARS` counts in that mode, and what stands after `else` in all other games. They stay as they were. `set_place_for_every_player` gives the same to each player.

Instead of lines 2134 to 2164:
```rms
if INFINITE_RESOURCES
else

create_object STONE
{
  number_of_objects          4
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    12 /* 13-15 */
  max_distance_to_players    60
  find_closest
  avoid_actor_area 6158
  min_distance_group_placement  5
  max_distance_to_other_zones  6

  avoid_forest_zone 2

  actor_area 63
  if GNR_SPLITSTARTSTONES
  actor_area_radius 16
  else
  actor_area_radius 5
  endif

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

}

endif
```

---

### 194

> **They ask:** There is too little forest. Add more. I think of this: snow forest in 2 clumps.
>
> > *[Map of 7,583 characters, whole in the lesson itself.]*

**Vitruvius:** After the block `create_terrain DIRT_SNOW`, put this in:

```rms
create_terrain SNOW_FOREST
{
  base_terrain DIRT_SNOW
  number_of_tiles 25
  number_of_clumps 2
  set_scale_by_groups
}
```

Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`. I have read it, not played it.

---

### 195

> **They ask:** Look at `create_player_lands`. On Medium it is right, but it does not change with the size of the map. Mend that.
>
> > *[Map of 11,883 characters, whole in the lesson itself.]*

**Vitruvius:** Take this out:

```rms
create_player_lands {
  terrain_type GRASS
  land_percent 99
  base_size 9
    left_border 13
    right_border 13
    top_border 13
    bottom_border 13
    border_fuzziness 7

  clumping_factor 10
  zone 1
  other_zone_avoidance_distance 5
}
```

and put this in its place:

```rms
create_player_lands {
  terrain_type GRASS
  land_percent 99
  base_size 9
if GIGANTIC_MAP
    left_border 10
    right_border 10
    top_border 10
    bottom_border 10
    border_fuzziness 6
elseif HUGE_MAP
    left_border 10
    right_border 10
    top_border 10
    bottom_border 10
    border_fuzziness 6
elseif LARGE_MAP
    left_border 11
    right_border 11
    top_border 11
    bottom_border 11
    border_fuzziness 7
elseif MEDIUM_MAP
    left_border 13
    right_border 13
    top_border 13
    bottom_border 13
    border_fuzziness 7
else
    left_border 16
    right_border 16
    top_border 16
    bottom_border 16
    border_fuzziness 8
endif

  clumping_factor 10
  zone 1
  other_zone_avoidance_distance 5
}
```

The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes. I have read it, not played it.

---

### 196

> **They ask:** Put some wolves or other beasts into the field. I think of this: jaguar: 2 for every player, at least 30 tiles from the players; jaguar: 1, at least 40 tiles from the players.
>
> > *[Map of 7,988 characters, whole in the lesson itself.]*

**Vitruvius:** After the `endif` of `if GIGANTIC_MAP`, put this in:

```rms
create_object JAGUAR
{
  number_of_objects          2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_group_placement 12
  min_distance_to_players    30
  max_distance_to_players    40
}

create_object JAGUAR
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

> **They ask:** Good. The herds are missing. Add them for every player. I think of this: sheep: 4 for every player, at least 2 tiles from the players; sheep: 2 groups of 2 for every player, at least 12 tiles from the players.

**Vitruvius:** After the block `create_object FORAGE`, put this in:

```rms
create_object SHEEP
{
   number_of_objects 4
   number_of_groups 1
   set_loose_grouping
   set_gaia_object_only
   set_place_for_every_player
   min_distance_to_players 2
   max_distance_to_players 12
}

create_object SHEEP
{
   number_of_objects 2
   number_of_groups 2
   set_loose_grouping
   set_gaia_object_only
   set_place_for_every_player
   min_distance_to_players 12
   max_distance_to_players 30
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

> **They ask:** That works. The open ground is too bare. Scatter single trees. I think of this: palmtree: 2 for every player, at least 4 tiles from the players; palmtree: 3 for every player, at least 6 tiles from the players.

**Vitruvius:** After the block `create_object JAGUAR`, put this in:

```rms
create_object PALMTREE /* straggler trees */
{
    number_of_objects             2
    set_gaia_object_only
    set_place_for_every_player
    min_distance_to_players       4
    max_distance_to_players       5
    min_distance_group_placement  2
}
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

> **They ask:** Now this: When the mines at home are empty, nothing is left. Change that.

**Vitruvius:** After the `endif` of `if TINY_MAP`, put this in:

```rms
if SMALL_MAP
create_object GOLD
{
  number_of_groups           2
  number_of_objects          3
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players       40
  min_distance_group_placement  9
}
endif

if MEDIUM_MAP
create_object GOLD
{
  number_of_groups           3
  number_of_objects          3
  group_variance             1
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players       40
  min_distance_group_placement  9
}
endif

if LARGE_MAP
create_object GOLD
{
  number_of_groups           3
  number_of_objects          3
  group_variance             1
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players       40
  min_distance_group_placement  9
}
endif

if HUGE_MAP
create_object GOLD
{
  number_of_groups           4
  number_of_objects          4
  group_variance             1
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players       40
  min_distance_group_placement  9
}
endif

if GIGANTIC_MAP
create_object GOLD
{
  number_of_groups           5
  number_of_objects          4
  group_variance             1
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players       40
  min_distance_group_placement  9
}
endif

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
  min_distance_group_placement  9
}
endif
```

Objects are placed in the order of the script, so what stands above has already taken its ground.

> **They ask:** Now the whole file, with everything in it.

**Vitruvius:** Here it is, with the wild beasts, the herds of the players, loose trees and mines in the field in their places:

> *[Map of 10,977 characters, whole in the lesson itself.]*

I have read it, not played it. Make it a few times and look at it before you show it to friends.

---

### 197

> **They ask:** Where do I write what shall happen only in one game mode?

**Vitruvius:** Between `if` and `endif`, with the name of the mode:

```rms
if EMPIRE_WARS
/* what only Empire Wars needs */
endif
```

The names are `DEATH_MATCH`, `REGICIDE`, `EMPIRE_WARS`, `BATTLE_ROYALE`, `SUDDEN_DEATH`, `WONDER_RACE`, `DEFEND_WONDER`, `CAPTURE_THE_RELIC` and `KING_OT_HILL`. The last one is really written so: `KING_OF_THE_HILL` is a kind of map, and always true.

---

### 198

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: There is too little forest. Add more.
>
> The script has 20,993 characters in 1,026 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-83 <LAND_GENERATION>: 3 blocks, 0 `if`
> 84-122 <ELEVATION_GENERATION>: 0 blocks, 1 `if`
> 123-372 <TERRAIN_GENERATION>: 8 blocks, 5 `if`
>   124-130 if ASIAN_MAP / ALPINE_MAP / else: DIRT3, SNOW, GRASS2
>   132 {
>   133 base_terrain GRASS3
>   134 land_percent 100
>   135 }
>   136-169 if ASIAN_MAP / ALPINE_MAP / else: DIRT3, SNOW, LEAVES
>   171-207 if ASIAN_MAP / ALPINE_MAP / else: DIRT2, LEAVES, GRASS2
>   209 if ASIAN_MAP
>     210-221 create_terrain BAMBOO
>     223-234 create_terrain PALM_DESERT
>     236-247 create_terrain BAMBOO
>     249-265 create_terrain BAMBOO
>   266 elseif ALPINE_MAP
>   268 else
>     270-281 create_terrain FOREST
>     283-294 create_terrain FOREST
>     296-307 create_terrain FOREST
>     309-325 create_terrain FOREST
>   326 endif of ASIAN_MAP
>   328-364 if ASIAN_MAP / ALPINE_MAP / else: DIRT2, LEAVES, GRASS2
>   365 #define STANDARD_RESOURCES
>   366-368 if TINY_MAP / SMALL_MAP
>   369 #define TEAM_RANDOM
> 373-1026 <OBJECTS_GENERATION>: 34 blocks, 16 `if`
>
> Names that exist: FOREST__, BAMBOO__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`. `set_avoid_player_start_areas` keeps it away from the towns.

After line 267:
```rms
  create_terrain SNOW_FOREST
  {
    base_terrain SNOW
    land_percent 3
    number_of_clumps 30
     border_fuzziness        50
  clumping_factor          50
    spacing_to_other_terrain_types 3
    set_avoid_player_start_areas
  set_scale_by_groups
  set_scale_by_size
  }

create_terrain SNOW_FOREST
  {
    base_terrain GRASS_SNOW
    land_percent 3
    number_of_clumps 30
     border_fuzziness        1
  clumping_factor          10
    spacing_to_other_terrain_types 3
    set_avoid_player_start_areas
  set_scale_by_groups
  set_scale_by_size
  }

  create_terrain FOREST
  {
    base_terrain LEAVES
    land_percent 3
    number_of_clumps 30
     border_fuzziness        1
  clumping_factor          1
    spacing_to_other_terrain_types 3
    set_avoid_player_start_areas
  set_scale_by_groups
  set_scale_by_size
  }

  create_terrain FOREST
  {
    base_terrain LEAVES
    land_percent 3
    number_of_clumps 30
     border_fuzziness        1
  clumping_factor          10
if TINY_MAP
    spacing_to_other_terrain_types 1
else
    spacing_to_other_terrain_types 1
endif

      set_avoid_player_start_areas
  set_scale_by_groups
  set_scale_by_size
  }
```

---

### 199

> **They ask:** Give the map cliffs.
>
> > *[Map of 7,802 characters, whole in the lesson itself.]*

**Vitruvius:** After the block `create_elevation 7`, put this in:

```rms
<CLIFF_GENERATION>
min_number_of_cliffs 4
max_number_of_cliffs 10
min_length_of_cliff 3
max_length_of_cliff 7
```

It is a section of its own, and it stands where the game expects it. I have read it, not played it.

---

### 200

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add cliffs.
>
> The script has 202,482 characters in 7,110 lines. What stands where:
> 1-1921 before the first section: 0 blocks, 75 `if`
> 1922-2237 <PLAYER_SETUP>: 0 blocks, 7 `if`
> 2238-2279 <LAND_GENERATION>: 2 blocks, 0 `if`
> 2280-2311 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 2312-2928 <TERRAIN_GENERATION>: 78 blocks, 1 `if`
> 2929-7110 <OBJECTS_GENERATION>: 143 blocks, 61 `if`
>
> Names that exist: ENABLE_CLIFFS, THEME_AFRICAN, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF.
>
> Actor areas that are taken: 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1300 (HOUSE), 1310 (BARRACKS), 1320 (BLACKSMITH), 500 (BOULDER_A), 501 (BOULDER_A), 502 (PLANT_DEAD), 101 (RELIC).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 2310:
```rms
<CLIFF_GENERATION>
  if THEME_AFRICAN
    cliff_type CT_DESERT
  elseif THEME_EASTERN
    cliff_type CT_DESERT
  endif

  if ENABLE_CLIFFS

    if TINY_MAP
      min_number_of_cliffs 2867
      max_number_of_cliffs 2867
    elseif SMALL_MAP
      min_number_of_cliffs 4301
      max_number_of_cliffs 4301
    elseif MEDIUM_MAP
      min_number_of_cliffs 5734
      max_number_of_cliffs 5734
    elseif LARGE_MAP
      min_number_of_cliffs 8192
      max_number_of_cliffs 8192
    elseif HUGE_MAP
      min_number_of_cliffs 9830
      max_number_of_cliffs 9830
    elseif GIGANTIC_MAP
      min_number_of_cliffs 11878
      max_number_of_cliffs 11878
    elseif LUDIKRIS_MAP
      min_number_of_cliffs 47104
      max_number_of_cliffs 47104
    endif

    min_length_of_cliff 1
    max_length_of_cliff 4
    cliff_curliness 80
    min_distance_cliffs 0
  else
    min_number_of_cliffs 0
    max_number_of_cliffs 0
  endif
```

---

### 201

> **They ask:** On Medium it is right, but it does not change with the size of the map. Mend that.
>
> > *[Map of 14,092 characters, whole in the lesson itself.]*

**Vitruvius:** **1.** Take this out:

```rms
create_player_lands
{
  terrain_type DEEP_WATER
  land_percent 100
  base_size 8
  set_zone_by_team
    other_zone_avoidance_distance 10
}
```

and put this in its place:

```rms
create_player_lands
{
  terrain_type DEEP_WATER
  land_percent 100
  base_size 8
  set_zone_by_team
  if TINY_MAP
    other_zone_avoidance_distance 8
  elseif SMALL_MAP
    other_zone_avoidance_distance 12
  elseif MEDIUM_MAP
    other_zone_avoidance_distance 10
  else
    other_zone_avoidance_distance 12
  endif
}
```

**2.** Take this out:

```rms
create_land
{
  terrain_type ICE
  land_percent 100
    base_size 14
    top_border 47
    bottom_border 47
    left_border  47
    right_border 47
    border_fuzziness 1
  zone 1
  land_position 50 50
  land_id 1
}
```

and put this in its place:

```rms
create_land
{
  terrain_type ICE
  land_percent 100   /* higher than it has space for */
  if TINY_MAP
    base_size 12
    top_border 48
    bottom_border 48
    left_border  48
    right_border 48
    border_fuzziness 2
  elseif SMALL_MAP
    base_size 13
    top_border 48
    bottom_border 48
    left_border  48
    right_border 48
    border_fuzziness 2
  elseif MEDIUM_MAP
    base_size 14
    top_border 47
    bottom_border 47
    left_border  47
    right_border 47
    border_fuzziness 1
  else
    base_size 15
    top_border 46
    bottom_border 46
    left_border  46
    right_border 46
    border_fuzziness 1
  endif
  zone 1
  land_position 50 50
  land_id 1
}
```

The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes. I have read it, not played it.

---

### 202

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: When the mines at home are empty, nothing is left. Change that.
>
> The script has 30,487 characters in 1,532 lines. What stands where:
> 1-17 before the first section: 0 blocks, 2 `if`
> 18-79 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 80-1058 <LAND_GENERATION>: 38 blocks, 2 `if`
> 1059-1080 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 1081-1155 <TERRAIN_GENERATION>: 9 blocks, 0 `if`
> 1156-1198 <CONNECTION_GENERATION>: 0 blocks, 2 `if`
> 1199-1532 <OBJECTS_GENERATION>: 23 blocks, 5 `if`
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
>     1263-1269 create_object RELIC for every player
>     1272-1280 if REGICIDE: KING
>     1283 if DE_AVAILABLE
>       1284-1293 create_object FORAGE for every player
>       1294-1303 create_object GOLD for every player
>       1304-1313 create_object STONE for every player
>       1314-1324 create_object OAKTREE for every player
>     1325 elseif UP_EXTENSION
>       1326-1334 create_object FORAGE for every player
>       1335-1343 create_object GOLD for every player
>       1344-1352 create_object STONE for every player
>     1353 else
>       1354-1364 create_object FORAGE for every player
>       1365-1378 create_object GOLD for every player
>       1379-1390 create_object STONE for every player
>     1391 endif of DE_AVAILABLE
>     1394-1403 create_object SHEEP for every player
>     1406-1414 create_object BOAR for every player
>     1418-1424 create_object DORADO
>     1425-1431 create_object MARLIN1
>     1434-1439 create_object MAP_REVEALER for every player
>     1440 #const ROCK_KOTH 40
>     1441-1446 create_object MAP_REVEALER for every player
>     1447-1457 if NO_CENTER / else: OUTLAW
>     1460-1464 create_object MACAW
>     1468-1480 create_object SEA_ROCKS_1
>     1482-1494 create_object SEA_ROCKS_2
>     1496-1532 if DE_AVAILABLE / else: SEA_ROCKS_2, SEA_ROCKS_1, SHIPWRECK, SHIPWRECK2
>   1532 endif of DE_AVAILABLE
>
> Names that exist: ROCK_KOTH = 40, REED_TREE = 1350, FLAT_BOAT = 438, ICE_PATCH = 728, OUTLAW = 158, PERCH_FISH = 53, JUNK_SHIP = 15, SEA_TOWER = 785, DLC_WETBEACH = 107, NO_CENTER, 2v2v2v2, 4v4, 2v2v2, 3v3, 12%_H, 12%_G.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 1446:
```rms
create_object GOLD
{
  number_of_objects 9
  number_of_groups 1
  group_variance 3
  set_scaling_to_map_size
  terrain_to_place_on DIRT
  temp_min_distance_group_placement 6
  set_tight_grouping
  place_on_specific_land_id 9
  resource_delta 5000
}
```

---

### 203

> **They ask:** The players have too little gold or stone at home. Help them, all alike. I think of this: stone: 3 for every player, at least 8 tiles from the players.
>
> > *[Map of 8,723 characters, whole in the lesson itself.]*

**Vitruvius:** After the block `create_object SHORE_FISH`, put this in:

```rms
create_object STONE /* primary */
{
    number_of_objects          3
    group_placement_radius     3
    set_tight_grouping
    set_gaia_object_only
    set_place_for_every_player
    min_distance_to_players    8
    max_distance_to_players    11
    min_distance_group_placement  7
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player. I have read it, not played it.

---

### 204

> **They ask:** I added a piece and now the game places less than before. Why?

**Vitruvius:** Most often because the new piece came first. Objects are placed in the order of the script, and each keeps its ground. So put what every player must have, the Town Center, the mines and the food, before what is only beautiful. If the new piece has an `actor_area`, look also at its number: everything that avoids that number now keeps away from it.

---

### 205

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: I want relics on this map, out in the open. I think of this: relic: 20.
>
> The script has 16,866 characters in 829 lines. What stands where:
> 2-7 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 8-26 <LAND_GENERATION>: 1 blocks, 0 `if`
> 27-75 <TERRAIN_GENERATION>: 5 blocks, 0 `if`
> 76-829 <OBJECTS_GENERATION>: 25 blocks, 28 `if`
>   ... more ...
>   306-312 create_object SHORE_FISH
>   313-316 dice: AMERICANSTYLE, EUROPEANSTYLE
>   318-326 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE and 1 more
>   328-330 if SPLITNOMAD / STANDARD_RESOURCES
>   332-347 if DEATH_MATCH / else
>   349-351 if SPLITNOMAD / STANDARD_RESOURCES
>   353-376 if DEATH_MATCH / else
>   378-380 if SPLITNOMAD / STANDARD_RESOURCES
>   382-396 if DEATH_MATCH / else
>   398-400 if SPLITNOMAD / STANDARD_RESOURCES
>   402-416 if DEATH_MATCH / else
>   418-420 if SPLITNOMAD / STANDARD_RESOURCES
>   422-434 if DEATH_MATCH / else
>   436-438 if SPLITNOMAD / STANDARD_RESOURCES
>   440-445 create_object SCOUT for every player
>   447-456 create_object SHEEP for every player
>   458-467 create_object SHEEP for every player
>   469-478 create_object SHEEP for every player
>   480-489 create_object DEER for every player
>   491-500 create_object BOAR for every player
>   502-511 create_object BOAR for every player
>   514-525 create_object GOLD for every player
>   528-539 create_object GOLD for every player
>   541-553 create_object GOLD for every player
>   556-567 create_object STONE for every player
>   570-582 create_object STONE for every player
>   585-595 create_object FORAGE for every player
>   596-607 if TINY_MAP: GOLD
>   609-620 if SMALL_MAP: GOLD
>   622-634 if MEDIUM_MAP: GOLD
>   636-648 if LARGE_MAP: GOLD
>   650-662 if HUGE_MAP: GOLD
>   664-676 if GIGANTIC_MAP: GOLD
>   678-690 if TINY_MAP: STONE
>   692-704 if SMALL_MAP: STONE
>   706-718 if MEDIUM_MAP: STONE
>   720-732 if LARGE_MAP: STONE
>   734-746 if HUGE_MAP: STONE
>   748-760 if GIGANTIC_MAP: STONE
>   762-774 if LARGE_MAP: FORAGE
>   776-788 if HUGE_MAP: FORAGE
>   790-802 if GIGANTIC_MAP: FORAGE
>   808 #define FOREST__
>   811-820 create_object OAK_FOREST_TREE for every player
>   821-829 create_object OAK_FOREST_TREE for every player
>
> Names that exist: FOREST__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 805:
```rms
create_object RELIC
{
     number_of_objects 20
terrain_to_place_on ROAD
     temp_min_distance_group_placement 8
}
```

---

### 206

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The water is empty. Put fish into it.
>
> The script has 25,613 characters in 1,308 lines. What stands where:
> 38-44 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 45-121 <LAND_GENERATION>: 3 blocks, 0 `if`
> 122-160 <ELEVATION_GENERATION>: 0 blocks, 1 `if`
> 161-459 <TERRAIN_GENERATION>: 12 blocks, 4 `if`
> 460-1302 <OBJECTS_GENERATION>: 33 blocks, 13 `if`
>   ... more ...
>   877 set_gaia_object_only
>   878 set_place_for_every_player
>   879 min_distance_to_players 10
>   880 max_distance_to_players 22
>   881 }
>   882-892 if DEATH_MATCH / else
>   894-909 create_object BOAR for every player
>   910-922 if DEATH_MATCH / else
>   926-959 create_object FORAGE for every player
>   960-971 if DEATH_MATCH / else
>   973-984 if DEATH_MATCH / else
>   988-993 create_object RELIC
>   995-1003 create_object OAKTREE for every player
>   1005-1013 create_object OAKTREE for every player
>   1015-1027 create_object GOLD for every player
>   1029-1041 create_object STONE for every player
>   1042-1063 if ALPINE_MAP / ASIAN_MAP / else: MAP_REVEALER
>   1065-1074 create_object MARLIN1 for every player
>   1075 if ASIAN_MAP
>     1077-1086 create_object BAMBOO_TREE
>     1088-1097 create_object BAMBOO_TREE
>     1099-1108 create_object BAMBOO_TREE
>     1110-1119 create_object BAMBOO_TREE
>   1120 elseif ALPINE_MAP
>     1122-1131 create_object SNOWPINETREE
>     1133-1142 create_object SNOWPINETREE
>     1144-1153 create_object SNOWPINETREE
>     1155-1164 create_object SNOWPINETREE
>   1165 else
>     1167-1176 create_object OAKTREE
>     1178-1187 create_object OAKTREE
>     1189-1198 create_object OAKTREE
>     1200-1209 create_object OAKTREE
>   1210 endif of ASIAN_MAP
>   1212-1221 create_object OAKTREE for every player
>   1223 if ALPINE_MAP
>     1224-1235 create_object STONE
>     1237-1248 create_object GOLD
>   1249 elseif ASIAN_MAP
>     1250-1261 create_object STONE
>     1263-1274 create_object GOLD
>   1275 else
>     1276-1287 create_object STONE
>     1289-1300 create_object GOLD
>   1301 endif of ALPINE_MAP
> 1303-1308 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONELIKESHIT, RANOUTOFGOLDDAMMIT, GOLDALMOSTGONE, GOLDTOOLITTLE, GOLDNOTSOGOOD, GOLDGOOD, GOLDENOUGH, GOLDLIKESHIT, APPLESTERRIBLE, APPLESBAD.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_scaling_to_map_size` makes the number grow with the map.

After line 1222:
```rms
create_object SALMON
{
  number_of_objects 140
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 5
  min_distance_group_placement 5
  terrain_to_place_on WATER
  set_scale_by_groups
  set_scale_by_size
}

create_object SNAPPER
{
  number_of_objects 140
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 4
  min_distance_group_placement 5
  terrain_to_place_on WATER
  set_scale_by_groups
  set_scale_by_size
}

create_object SALMON
{
  number_of_objects 140
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 5
  min_distance_group_placement 5
  terrain_to_place_on MED_WATER
  set_scale_by_groups
  set_scale_by_size
}

create_object SNAPPER
{
  number_of_objects 140
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 5
  min_distance_group_placement 5
  terrain_to_place_on DEEP_WATER
  set_scale_by_groups
  set_scale_by_size
}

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

### 207

> **They ask:** Give the map cliffs.
>
> > *[Map of 14,212 characters, whole in the lesson itself.]*

**Vitruvius:** After the line `#include_drs GeneratingElevation.inc`, put this in:

```rms
<CLIFF_GENERATION>
min_number_of_cliffs 5
max_number_of_cliffs 10
min_length_of_cliff  2
max_length_of_cliff  4
cliff_type           CLIFF
```

It is a section of its own, and it stands where the game expects it. I have read it, not played it.

---

### 208

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make sure that the players can reach each other.
>
> The script has 23,744 characters in 1,202 lines. What stands where:
> 38-50 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 51-99 <LAND_GENERATION>: 1 blocks, 0 `if`
> 100-348 <TERRAIN_GENERATION>: 6 blocks, 5 `if`
> 349-1172 <OBJECTS_GENERATION>: 26 blocks, 13 `if`
> 1173-1192 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 1193-1202 <CLIFF_GENERATION>: 0 blocks, 0 `if`
>
> Names that exist: RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONELIKESHIT, RANOUTOFGOLDDAMMIT, GOLDALMOSTGONE, GOLDTOOLITTLE, GOLDNOTSOGOOD, GOLDGOOD, GOLDENOUGH, GOLDLIKESHIT, APPLESTERRIBLE, APPLESBAD.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 1202:
```rms
<CONNECTION_GENERATION>
create_connect_teams_lands
{
  replace_terrain GRASS         ROAD2
  replace_terrain GRASS2        ROAD2
  replace_terrain GRASS3        ROAD2
  replace_terrain GRASS_SNOW    ROAD2
  replace_terrain DIRT_SNOW     ROAD2
  replace_terrain SNOW          ROAD2
  replace_terrain WATER         GRASS
  replace_terrain MED_WATER     GRASS
  replace_terrain DEEP_WATER    GRASS
  replace_terrain BEACH         GRASS
  replace_terrain FOREST        ROAD2
  replace_terrain PALM_DESERT   ROAD2
  replace_terrain PINE_FOREST   ROAD2
  replace_terrain SNOW_FOREST   ROAD2
  replace_terrain DESERT        ROAD2
  replace_terrain DIRT          ROAD2
  replace_terrain DIRT2         ROAD2
  replace_terrain DIRT3         ROAD2
  terrain_cost    WATER         5
  terrain_cost    MED_WATER     7
  terrain_cost    DEEP_WATER    15
  terrain_cost    FOREST        7
  terrain_cost    PALM_DESERT   7
  terrain_cost    PINE_FOREST   7
  terrain_cost    SNOW_FOREST   7
  terrain_cost    DESERT        5
  terrain_cost    DIRT          5
  terrain_cost    DIRT2         5
  terrain_cost    DIRT3         5
  terrain_cost    DIRT_SNOW     5
  terrain_cost    GRASS         2
  terrain_cost    SNOW          2
  terrain_cost    GRASS2        2
  terrain_cost    GRASS3        2
  terrain_cost    GRASS_SNOW    2
  terrain_cost    BEACH         4
  terrain_cost    ROAD2         1
  terrain_size    WATER         6       1
  terrain_size    DEEP_WATER    6       1
  terrain_size    GRASS         1       0
  terrain_size    GRASS2        1       0
  terrain_size    GRASS3        1       0
  terrain_size    SNOW          1       0
  terrain_size    GRASS_SNOW    1       0
  terrain_size    FOREST        3       1
  terrain_size    PALM_DESERT   3       1
  terrain_size    PINE_FOREST   3       1
  terrain_size    SNOW_FOREST   3       1
  terrain_size    DESERT        0       0
  terrain_size    DIRT          0       0
  terrain_size    DIRT2         0       0
  terrain_size    DIRT3         0       0
  terrain_size    DIRT_SNOW     0       0
  terrain_size    ROAD2         0       0
}
```

---

### 209

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add patches of other ground. I think of this: ground, 100 percent in 1000 clumps.
>
> The script has 15,658 characters in 777 lines. What stands where:
> 2-28 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 29-38 <LAND_GENERATION>: 1 blocks, 0 `if`
> 39-53 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 54-120 <TERRAIN_GENERATION>: 8 blocks, 0 `if`
>   55-61 create_terrain PATCH1
>   62-68 create_terrain WOODS1
>   69-77 create_terrain WOODS1
>   78-86 create_terrain WOODS2
>   87-93 create_terrain PATCH1
>   94-100 create_terrain PATCH2
>   101-110 create_terrain BEACH
>   111-117 create_terrain WATER
>   117 #define STANDARD_RESOURCES #define TEAM_RANDOM
> 121-777 <OBJECTS_GENERATION>: 24 blocks, 28 `if`
>
> Names that exist: PATCH1 = 6, GROUND = 3, PINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

After line 68:
```rms
create_terrain GROUND
{
  base_terrain PATCH1
  land_percent 100
  number_of_clumps 1000
}
```

---

### 210

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add woods. I think of this: bamboo, 99 percent in 999 clumps.
>
> The script has 16,910 characters in 846 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-57 <LAND_GENERATION>: 2 blocks, 0 `if`
> 58-179 <TERRAIN_GENERATION>: 17 blocks, 1 `if`
>   59-64 create_terrain GRASS_SNOW
>   66-71 create_terrain LEAVES
>   73-78 create_terrain ICE
>   80-84 create_terrain BAMBOO
>   86-91 create_terrain LEAVES
>   93-98 create_terrain ICE
>   100-104 create_terrain BAMBOO
>   106-111 create_terrain LEAVES
>   113-118 create_terrain ICE
>   121-126 create_terrain LEAVES
>   128-132 create_terrain GRASS
>   134-138 create_terrain BAMBOO
>   140-145 create_terrain SNOW_FOREST
>   147-152 create_terrain LEAVES
>   154-159 create_terrain GRASS
>   161-165 create_terrain ICE
>   167-172 create_terrain GRASS2
>   172 #define STANDARD_RESOURCES
>   173-175 if TINY_MAP / SMALL_MAP
>   176 #define TEAM_RANDOM
> 180-846 <OBJECTS_GENERATION>: 20 blocks, 29 `if`
>
> Names that exist: SNOWPINE__, BAMBOO__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

After line 119:
```rms
create_terrain BAMBOO {
  base_terrain LEAVES
  land_percent 99
  number_of_clumps 999
}
```

---

### 211

> **They ask:** It always looks the same. Let the game choose between several looks.
>
> > *[Map of 13,153 characters, whole in the lesson itself.]*

**Vitruvius:** **1.** At the very top, put this in:

```rms
start_random
  percent_chance 20
    #define ASIAN_MAP
  percent_chance 20
    #define ALPINE_MAP
end_random
```

**2.** Take this out:

```rms
#const BASE_FOREST 19  /* pine */  #const STRAGGLER_A 350
  #const FOREST_PATCH 18  /* bamboo */  #const STRAGGLER_B 348
  #const LAND_BASE_TILE 0  /* grass */
  #const CENTER_TERRAIN_TYPE 12  /* grass 2 */
  #const PRIMARY_LAND_PATCH 9 /* grass 3 */
  #const SECONDARY_LAND_PATCH 3 /* dirt 3 */
  #const TERTIARY_LAND_PATCH 0
```

and put this in its place:

```rms
if ALPINE_MAP
  #const BASE_FOREST 19  /* pine */  #const STRAGGLER_A 350
  #const FOREST_PATCH 19  /* pine */  #const STRAGGLER_B 350
  #const LAND_BASE_TILE 0  /* grass */
  #const CENTER_TERRAIN_TYPE 12  /* grass 2 */
  #const PRIMARY_LAND_PATCH 9 /* grass 3 */
  #const SECONDARY_LAND_PATCH 3 /* dirt 3 */
  #const TERTIARY_LAND_PATCH 0 /* grass */
elseif ASIAN_MAP
  #const BASE_FOREST 19  /* pine */  #const STRAGGLER_A 350
  #const FOREST_PATCH 18  /* bamboo */  #const STRAGGLER_B 348
  #const LAND_BASE_TILE 0  /* grass */
  #const CENTER_TERRAIN_TYPE 12  /* grass 2 */
  #const PRIMARY_LAND_PATCH 9 /* grass 3 */
  #const SECONDARY_LAND_PATCH 3 /* dirt 3 */
  #const TERTIARY_LAND_PATCH 0 /* grass */
else
  #const BASE_FOREST 10  /* oak */  #const STRAGGLER_A 349
  #const FOREST_PATCH 10  /* oak */  #const STRAGGLER_B 349
  #const LAND_BASE_TILE 9  /* grass 3 */
  #const CENTER_TERRAIN_TYPE 0  /* grass */
  #const PRIMARY_LAND_PATCH 6 /* dirt */
  #const SECONDARY_LAND_PATCH 9 /* grass 3 */
  #const TERTIARY_LAND_PATCH 3 /* dirt 3 */
endif
```

The dice are thrown once, at the top. Every place below asks for the same name, so the ground and the woods always belong together. I have read it, not played it.

---

### 212

> **They ask:** The open ground is too bare. Scatter single trees.
>
> > *[Map of 4,749 characters, whole in the lesson itself.]*

**Vitruvius:** After the block `create_object STONE`, put this in:

```rms
create_object DLC_DEADTREE
{
  number_of_objects             2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players       5
  max_distance_to_players       6
  min_distance_group_placement  2
}

create_object DLC_DEADTREE
{
  number_of_objects             3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players       7
  max_distance_to_players       9
  min_distance_group_placement  2
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player. I have read it, not played it.

---

### 213

> **They ask:** Make this fit for every map size.
>
> > *[Map of 14,248 characters, whole in the lesson itself.]*

**Vitruvius:** Take this out:

```rms
create_object WALL
{
  number_of_objects             9999
  set_place_for_every_player
  min_distance_to_players       20
  max_distance_to_players       20
  actor_area 6730
  actor_area_radius 4
}
```

and put this in its place:

```rms
create_object WALL
{
  number_of_objects             9999
  set_place_for_every_player
  if LUDIKRIS_MAP
  min_distance_to_players       35
  max_distance_to_players       35
  else
  min_distance_to_players       20
  max_distance_to_players       20
  endif
  actor_area 6730
  actor_area_radius 4
}
```

The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes. `set_place_for_every_player` gives the same to each player. I have read it, not played it.

---

### 214

> **They ask:** Scatter some herds for the scouts to find. I think of this: turkey: 3 groups of 2, at least 18 tiles from the players.
>
> > *[Map of 13,568 characters, whole in the lesson itself.]*

**Vitruvius:** After the second block `create_object FORAGE`, put this in:

```rms
create_object SHEEP

{
start_random
percent_chance 40
   number_of_objects 1
number_of_groups 3
percent_chance 40
number_of_objects 1
number_of_groups 4
percent_chance 20
  number_of_objects 1
number_of_groups 1
end_random

   set_gaia_object_only
   min_distance_to_players 27
set_scaling_to_map_size
terrain_to_place_on SHALLOW
}

create_object TURKEY

{
   number_of_objects 2
number_of_groups 3
   set_gaia_object_only
   min_distance_to_players 18
set_scaling_to_map_size
terrain_to_place_on SHALLOW
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_scaling_to_map_size` makes the number grow with the map. I have read it, not played it.

---

### 215

> **They ask:** The ground looks painted with one brush. Mix it. I think of this: underbrush, 2 percent in 4 clumps; primary land patch, 1 percent in 8 clumps; secondary land patch, 1 percent in 24 clumps; tertiary land patch, 1 percent in 30 clumps.
>
> > *[Map of 13,412 characters, whole in the lesson itself.]*

**Vitruvius:** After the second block `create_terrain LEAVES`, put this in:

```rms
create_terrain UNDERBRUSH {
  base_terrain LAND_BASE_TILE
  land_percent 2
  number_of_clumps 4
  set_scale_by_groups
  terrain_mask 1
}

create_terrain PRIMARY_LAND_PATCH {
  base_terrain LAND_BASE_TILE
  number_of_clumps 8
  land_percent 1
  set_scale_by_groups
  terrain_mask 1
}

create_terrain SECONDARY_LAND_PATCH {
  base_terrain LAND_BASE_TILE
  number_of_clumps 24
  land_percent 1
  set_scale_by_groups
  terrain_mask 1
}

create_terrain TERTIARY_LAND_PATCH {
  base_terrain LAND_BASE_TILE
  number_of_clumps 30
  land_percent 1
  set_scale_by_groups
  terrain_mask 1
}
```

Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`. I have read it, not played it.

---

### 216

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add cliffs.
>
> The script has 51,947 characters in 1,632 lines. What stands where:
> 1-667 before the first section: 0 blocks, 11 `if`
> 668-686 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 687-773 <LAND_GENERATION>: 2 blocks, 0 `if`
> 774-868 <ELEVATION_GENERATION>: 1 blocks, 4 `if`
> 869-1150 <TERRAIN_GENERATION>: 45 blocks, 6 `if`
> 1151-1632 <OBJECTS_GENERATION>: 7 blocks, 8 `if`
>
> Names that exist: RND_GLOBAL_CLIFFS_MANY, RND_GLOBAL_CLIFFS_NORMAL, RND_GLOBAL_CLIFFS_FEW, RND_GLOBAL_CLIFFS_NONE, AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_TYPE_BALANCED, HUNTABLE_ADDITIONAL_DISTANCE = rnd(36,40), HUNTABLE_ADDITIONAL_GROUPS = 1, HUNTABLE_DISTANCE = rnd(20,28), HUNTABLE_SMALL_DISTANCE = 18, HUNTABLE_SMALL_GROUPS = 1, HUNTABLE_SMALL_COUNT = 8, HUNTABLE_GROUPS = 1, HUNTABLE_COUNT = 4.
>
> Actor areas that are taken: 8000 (WILD_ANIMAL), 8001 (AESTHETIC_FLAT), 8002 (AESTHETIC_GROUPED), 8003 (AESTHETIC_SCATTER), 8010 (SOLID_OBJECT), 8011 (SOLID_SURROUND).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 867:
```rms
<CLIFF_GENERATION>
  #define CLIFF_ENABLE

  if RND_GLOBAL_CLIFFS_NONE
    #const MIN_CLIFF_NUMBER 0
    #const MAX_CLIFF_NUMBER 0
  elseif RND_GLOBAL_CLIFFS_FEW
    #const MIN_CLIFF_NUMBER 1
    #const MAX_CLIFF_NUMBER 3
  elseif RND_GLOBAL_CLIFFS_NORMAL
    #const MIN_CLIFF_NUMBER 3
    #const MAX_CLIFF_NUMBER 5
  elseif RND_GLOBAL_CLIFFS_MANY
    #const MIN_CLIFF_NUMBER 5
    #const MAX_CLIFF_NUMBER 7
  endif

  #include_drs includes/cliffs.inc
  cliff_type CLIFF_TYPE
```

---

### 217

> **They ask:** It works, but it looks empty. Add ornaments.
>
> > *[Map of 6,350 characters, whole in the lesson itself.]*

**Vitruvius:** After the block `create_object GRAVE`, put this in:

```rms
create_object SKELETON
{
   number_of_groups  90
   number_of_objects 6
   set_loose_grouping
   set_gaia_object_only
   terrain_to_place_on      LEAVES
   set_scaling_to_map_size
}

create_object RUINS
{
   number_of_objects 8
   set_gaia_object_only
   terrain_to_place_on      LEAVES
   set_scaling_to_map_size
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_scaling_to_map_size` makes the number grow with the map. I have read it, not played it.

---

### 218

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Connect the players.
>
> The script has 44,215 characters in 1,234 lines. What stands where:
> 1-252 before the first section: 0 blocks, 1 `if`
> 253-269 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 270-297 <LAND_GENERATION>: 2 blocks, 1 `if`
> 298-316 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 317-320 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 321-948 <TERRAIN_GENERATION>: 34 blocks, 9 `if`
> 949-1234 <OBJECTS_GENERATION>: 2 blocks, 7 `if`
>
> Names that exist: CONNECTION_BLOCKER = 17, ROAD_TERRAIN = 25, EDGE_TERRAIN = 5, CLEARING_TERRAIN = 40, BASE_FOREST_VARIATION_B = 89, BASE_FOREST_VARIATION_A = 19, BASE_FOREST = 10, SPAWN_TERRAIN = 0, AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_CAA_A = 2000, RELIC_EDGE_DISTANCE = 2, RELIC_SPACING = 24, RELIC_DISTANCE = 24, RELIC_TYPE_PLAYER.
>
> Actor areas that are taken: 1010 (GOLD), 1020 (STONE), 1200 (NERITIC_A), 1300 (FALLEN_TREE), 8000 (FOREST_DECORATION).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 947:
```rms
<CONNECTION_GENERATION>
  accumulate_connections

  create_connect_all_players_land
  {
    replace_terrain BASE_FOREST EDGE_TERRAIN
    replace_terrain BASE_FOREST_VARIATION_A EDGE_TERRAIN
    replace_terrain BASE_FOREST_VARIATION_B EDGE_TERRAIN

    terrain_cost BASE_FOREST 6
    terrain_cost BASE_FOREST_VARIATION_A 8
    terrain_cost BASE_FOREST_VARIATION_B 6
    terrain_cost SPAWN_TERRAIN 1
    terrain_cost EDGE_TERRAIN 6
    terrain_cost CLEARING_TERRAIN 15
    terrain_cost CONNECTION_BLOCKER 0

    terrain_size BASE_FOREST 3 1
    terrain_size BASE_FOREST_VARIATION_A 3 1
    terrain_size BASE_FOREST_VARIATION_B 3 1
    terrain_size SPAWN_TERRAIN 3 1
    terrain_size EDGE_TERRAIN 3 1
  }

  create_connect_teams_lands
  {
    replace_terrain SPAWN_TERRAIN ROAD_TERRAIN
    replace_terrain EDGE_TERRAIN ROAD_TERRAIN

    terrain_cost BASE_FOREST 0
    terrain_cost BASE_FOREST_VARIATION_A 0
    terrain_cost BASE_FOREST_VARIATION_B 0
    terrain_cost SPAWN_TERRAIN 10
    terrain_cost EDGE_TERRAIN 10
    terrain_cost CLEARING_TERRAIN 15
    terrain_cost WATER_SHALLOW 15

    terrain_size SPAWN_TERRAIN 1 0
    terrain_size EDGE_TERRAIN 1 0
  }

  if KING_OT_HILL
    create_connect_to_nonplayer_land
    {
      replace_terrain BASE_FOREST EDGE_TERRAIN
      replace_terrain BASE_FOREST_VARIATION_A EDGE_TERRAIN
      replace_terrain BASE_FOREST_VARIATION_B EDGE_TERRAIN

      terrain_cost BASE_FOREST 4
      terrain_cost BASE_FOREST_VARIATION_A 8
      terrain_cost BASE_FOREST_VARIATION_B 4
      terrain_cost SPAWN_TERRAIN 1
      terrain_cost EDGE_TERRAIN 4
      terrain_cost CLEARING_TERRAIN 15
      terrain_cost CONNECTION_BLOCKER 0

      terrain_size BASE_FOREST 3 0
      terrain_size BASE_FOREST_VARIATION_A 3 0
      terrain_size BASE_FOREST_VARIATION_B 3 0
      terrain_size SPAWN_TERRAIN 3 0
      terrain_size EDGE_TERRAIN 3 0
    }
  endif
```

---

### 219

> **They ask:** The herds are missing. Add them for every player. I think of this: sheep: 2 groups of 2 for every player, at least 10 tiles from the players.
>
> > *[Map of 12,966 characters, whole in the lesson itself.]*

**Vitruvius:** After the block `create_object BOAR`, put this in:

```rms
create_object SHEEP
{
  number_of_objects 2
  number_of_groups 2
  group_placement_radius 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 20
  terrain_to_place_on GRASS2
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player. I have read it, not played it.

---

[Next page](grow_v1_11.md)
