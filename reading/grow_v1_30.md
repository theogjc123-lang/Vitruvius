# For the next class: a finished map grows, piece by piece, page 30 of 34

### 608

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Infinite resources should do without the part with shrub, ungulate b. Every other game keeps it.
>
> The script has 194,992 characters in 6,750 lines. What stands where:
> 1-1922 before the first section: 0 blocks, 75 `if`
> 1923-2238 <PLAYER_SETUP>: 0 blocks, 7 `if`
> 2239-2280 <LAND_GENERATION>: 2 blocks, 0 `if`
> 2281-2311 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 2312-2346 <CLIFF_GENERATION>: 0 blocks, 1 `if`
> 2347-2787 <TERRAIN_GENERATION>: 47 blocks, 1 `if`
> 2788-6750 <OBJECTS_GENERATION>: 128 blocks, 63 `if`
>   ... more ...
>           4742-4758 create_object PH_GENERIC_OFF for every player
>         4759 endif of TOWN_HERDABLE
>         4761-4780 if TOWN_HERDABLE: PH_GENERIC_ON, PH_GENERIC_OFF
>         4782-4808 create_object HERDABLE_A for every player
>         4810-4837 create_object HERDABLE_A for every player
>         4839-4863 if FAT_HERDABLE / else: HERDABLE_A
>         4865 if EMPIRE_WARS_MODE
>         4866 else
>           4867-4901 create_object HERDABLE_A for every player
>           4903-4911 create_object HERDABLE_A for every player
>           4913-4917 if ESCALATION_MODE
>           4919-4972 if LIMIT_GENERATION / else: HERDABLE_A
>         4973 endif of EMPIRE_WARS_MODE
>         4975-5015 create_object LUREABLE_A for every player
>       5016 endif of DEATH_MATCH
>     5017 endif of NOMAD_START
>     5019 if DEATH_MATCH
>     5020 else
>       5021-5057 create_object PREDATOR_A
>       5059-5085 create_object O_STRAGGLER
>     5086 endif of DEATH_MATCH
>     5088-5135 if LEGACY_RELICS: RELIC
>     5137-5156 create_object SHRUB
>     5158-5175 create_object UNGULATE_B
>     5177-5187 create_object NERITIC_A
>     5189-5200 create_object NERITIC_A
>     5202-5216 create_object PH_WATER_ON
>     5218-5234 create_object PH_WATER_ON
>     5236-5250 create_object TREE_REEDS
>     5252-5268 create_object TREE_REEDS
>     5270 #define EXTRA_STUFF
>     5271 if EXTRA_STUFF
>       5272 if EMPIRE_WARS_MODE
>         5274-5277 dice: LM_A, LF_A
>         5279-5287 if CENTRALISE_OBJECT / else: LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF
>         5288 {
>         5289 set_place_for_every_player
>         5290 min_distance_to_players 1
>         5291 actor_area_to_place_in 2000
>         5293 actor_area 1000
>         5294 actor_area_radius 0
>         5296 avoid_actor_area 1000
>         5297 avoid_actor_area 5102
>         5298 avoid_actor_area 5103
>         5300-5307 if CENTRALISE_OBJECT / else
>   ... more ...
>
> Names that exist: UNGULATE_B = 1239, SHRUB = 59, SECOND_TRANSITION = 11, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A.
>
> Actor areas that are taken: 1010 (PH_GENERIC_OFF), 1011 (MINING_CAMP), 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1300 (HOUSE), 1310 (BARRACKS), 1320 (BLACKSMITH), 101 (RELIC).
>
> Lines 5137 to 5175:
> ```rms
> create_object SHRUB
>       {
>         number_of_objects 4
>         number_of_groups 1024
>         set_tight_grouping
>         group_placement_radius 1
>         temp_min_distance_group_placement 12
>         terrain_to_place_on SECOND_TRANSITION
>
>         min_distance_group_placement 2
>         max_distance_to_other_zones 4
>         avoid_forest_zone 2
>         avoid_cliff_zone 2
>         min_distance_to_map_edge 4
>
>         actor_area 130
>         actor_area_radius 10
>
>         avoid_actor_area 100 /* Relic */
>       }
>
>       create_object UNGULATE_B
>       {
>         number_of_objects 3
>         number_of_groups 1024
>         set_loose_grouping
>         group_placement_radius 3
>         temp_min_distance_group_placement 16
>         terrain_to_place_on SECOND_TRANSITION
>
>         min_distance_group_placement 2
>         max_distance_to_other_zones 4
>         avoid_forest_zone 2
>         avoid_cliff_zone 2
>         min_distance_to_map_edge 4
>
>         actor_area 140
>         actor_area_radius 4
>       }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** There is no word for "not", so the first half after `if INFINITE_RESOURCES` stays empty, and `else` serves every other game. They stay as they were. `temp_min_distance_group_placement` keeps the groups of one block apart.

Instead of lines 5137 to 5175:
```rms
    if INFINITE_RESOURCES
    else
      create_object SHRUB
      {
        number_of_objects 4
        number_of_groups 1024
        set_tight_grouping
        group_placement_radius 1
        temp_min_distance_group_placement 12
        terrain_to_place_on SECOND_TRANSITION

        min_distance_group_placement 2
        max_distance_to_other_zones 4
        avoid_forest_zone 2
        avoid_cliff_zone 2
        min_distance_to_map_edge 4

        actor_area 130
        actor_area_radius 10

        avoid_actor_area 100 /* Relic */
      }

      create_object UNGULATE_B
      {
        number_of_objects 3
        number_of_groups 1024
        set_loose_grouping
        group_placement_radius 3
        temp_min_distance_group_placement 16
        terrain_to_place_on SECOND_TRANSITION

        min_distance_group_placement 2
        max_distance_to_other_zones 4
        avoid_forest_zone 2
        avoid_cliff_zone 2
        min_distance_to_map_edge 4

        actor_area 140
        actor_area_radius 4
      }
    endif
```

---

### 609

> **They ask:** There are no relics yet. Give monks something to do.
>
> > *[Map of 13,640 characters, whole in the lesson itself.]*

**Vitruvius:** After the `endif` of `if DEATH_MATCH`, put this in:

```rms
create_object RELIC
{
   min_distance_to_players     35
  if TINY_MAP
   number_of_objects            5
   temp_min_distance_group_placement 35
  elseif SMALL_MAP
   number_of_objects            5
   temp_min_distance_group_placement 38
  elseif MEDIUM_MAP
   number_of_objects            5
   temp_min_distance_group_placement 38
  elseif LARGE_MAP
   number_of_objects            7
   temp_min_distance_group_placement 48
  elseif HUGE_MAP
   number_of_objects            8
   temp_min_distance_group_placement 52
  else
   number_of_objects            999
   temp_min_distance_group_placement 52 /* originally 64; only applied to largest map sizes for now to maintain 5 consistent relics on 1v1 */
  endif
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart. I have read it, not played it.

---

### 610

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: It always looks the same. Let the game choose between several looks.
>
> The script has 17,582 characters in 888 lines. What stands where:
> 2-9 <PLAYER_SETUP>: 0 blocks, 0 `if`
>   3 random_placement #define GIGA_PACK10 #define GANKSNEAKIN
>   5-8 dice: ITSRAINING, OHWAITITISNT
> 10-71 <LAND_GENERATION>: 4 blocks, 0 `if`
>   12 base_terrain GRASS
>   14-20 create_player_lands
>   22-37 create_land
>   39-54 create_land
>   56-70 create_land
> 72-103 <TERRAIN_GENERATION>: 3 blocks, 0 `if`
> 104-888 <OBJECTS_GENERATION>: 24 blocks, 29 `if`
>
> Names that exist: ITSRAINING, PINE__, FOREST__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH.
>
> Lines 22 to 37:
> ```rms
> create_land
> {
> if ITSRAINING
>  terrain_type WATER
> else
>  terrain_type FOREST
> endif
>
> land_percent 100
> left_border 30
> right_border 64
> top_border 10
> bottom_border 10
>
> border_fuzziness 15
> }
> ```
>
> Lines 39 to 54:
> ```rms
> create_land
> {
> if ITSRAINING
>  terrain_type WATER
> else
>  terrain_type FOREST
> endif
>
> land_percent 100
> left_border 64
> right_border 30
> top_border 10
> bottom_border 10
>
> border_fuzziness 15
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The dice are thrown once, at the top. Every place below asks for the same name, so the ground and the woods always belong together.

After line 3:
```rms
start_random
percent_chance 50 #define LEANLEFT
percent_chance 50 #define LEANRIGHT
end_random
```

Instead of lines 22 to 37:
```rms
create_land
{
if ITSRAINING
 terrain_type WATER
else
 terrain_type FOREST
endif

land_percent 100
if LEANLEFT
left_border 30
right_border 64
top_border 10
bottom_border 10
elseif LEANRIGHT
left_border 10
right_border 10
top_border 30
bottom_border 64
endif

border_fuzziness 15
}
```

Instead of lines 39 to 54:
```rms
create_land
{
if ITSRAINING
 terrain_type WATER
else
 terrain_type FOREST
endif

land_percent 100
if LEANLEFT
left_border 64
right_border 30
top_border 10
bottom_border 10
elseif LEANRIGHT
left_border 10
right_border 10
top_border 64
bottom_border 30
endif

border_fuzziness 15
}
```

---

### 611

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Look at `create_player_lands`. We also want to play this on Tiny and on the largest maps. Let the numbers follow the size.
>
> The script has 198,801 characters in 6,977 lines. What stands where:
> 1-1930 before the first section: 0 blocks, 75 `if`
> 1931-2246 <PLAYER_SETUP>: 0 blocks, 7 `if`
> 2247-2263 <LAND_GENERATION>: 1 blocks, 0 `if`
>   2248 base_terrain WATER_A
>   2249 enable_waves 0
>   2251-2262 create_player_lands
> 2264-2323 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 2324-2372 <CLIFF_GENERATION>: 0 blocks, 1 `if`
> 2373-3012 <TERRAIN_GENERATION>: 62 blocks, 2 `if`
> 3013-6977 <OBJECTS_GENERATION>: 147 blocks, 60 `if`
>
> Names that exist: BASE_TERRAIN = 6, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF, LIMIT_GENERATION.
>
> Actor areas that are taken: 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1300 (HOUSE), 1310 (BARRACKS), 1320 (BLACKSMITH), 500 (BOULDER_A), 501 (TREE_ACACIA), 502 (PH_GENERIC_ON), 503 (PH_GENERIC_ON), 504 (ROCK_B), 505 (PH_GENERIC_ON), 101 (RELIC).
>
> Lines 2251 to 2262:
> ```rms
> create_player_lands
>   {
>     terrain_type BASE_TERRAIN
>     land_percent 100
>     base_size 4
>     clumping_factor 15
>     top_border 20
>     left_border 20
>     right_border 20
>     bottom_border 20
>       circle_radius 32 2
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 2251 to 2262:
```rms
  create_player_lands
  {
    terrain_type BASE_TERRAIN
    land_percent 100
    base_size 4
    clumping_factor 15
    top_border 20
    left_border 20
    right_border 20
    bottom_border 20

    if TINY_MAP
      circle_radius 32 1
    elseif SMALL_MAP
      circle_radius 32 1
    elseif MEDIUM_MAP
      circle_radius 32 2
    elseif LARGE_MAP
      circle_radius 32 3
    elseif HUGE_MAP
      circle_radius 32 4
    elseif GIGANTIC_MAP
      circle_radius 32 5
    elseif LUDIKRIS_MAP
      circle_radius 32 6
    endif
  }
```

---

### 612

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: There is too little forest. Add more.
>
> The script has 13,464 characters in 655 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-57 <LAND_GENERATION>: 2 blocks, 0 `if`
> 58-66 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 67-123 <TERRAIN_GENERATION>: 7 blocks, 1 `if`
>   68-73 create_terrain DEEP_WATER
>   75-80 create_terrain GRASS
>   82-86 create_terrain SHALLOW
>   88-93 create_terrain WATER
>   96-101 create_terrain GRASS3
>   103-109 create_terrain BAMBOO
>   111-116 create_terrain GRASS2
>   116 #define STANDARD_RESOURCES
>   117-119 if TINY_MAP / SMALL_MAP
>   120 #define TEAM_RANDOM
> 124-655 <OBJECTS_GENERATION>: 23 blocks, 17 `if`
>
> Names that exist: PALM__, BAMBOO__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`. `set_avoid_player_start_areas` keeps it away from the towns.

After line 94:
```rms
create_terrain BAMBOO {
  base_terrain GRASS
  land_percent 8
  number_of_clumps 20
  set_scale_by_groups
  clumping_factor 100
  height_limits 0 0
  set_avoid_player_start_areas
}
```

---

### 613

> **They ask:** Add mines near every town. I think of this: stone: 4 for every player, at least 14 tiles from the players; gold: 5 for every player, at least 12 tiles from the players; stone: 3 for every player, at least 20 tiles from the players; gold: 3 for every player, at least 18 tiles from the players.
>
> > *[Map of 13,130 characters, whole in the lesson itself.]*

**Vitruvius:** After the second block `create_object BOAR`, put this in:

```rms
create_object STONE
{
  number_of_objects        4
  group_placement_radius      2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      14
  max_distance_to_players      18
  min_distance_group_placement  7
}

create_object GOLD
{
  number_of_objects        5
  group_placement_radius      3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      12
  max_distance_to_players      16
  min_distance_group_placement  7
}

create_object STONE
{
  number_of_objects        3
  group_placement_radius      2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      20
  max_distance_to_players      26
  min_distance_group_placement  14
}

create_object GOLD
{
  number_of_objects        3
  group_placement_radius      3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      18
  max_distance_to_players      26
  min_distance_group_placement  7
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player. I have read it, not played it.

---

### 614

> **They ask:** Add hunting for each player.
>
> > *[Map of 12,900 characters, whole in the lesson itself.]*

**Vitruvius:** After the third block `create_object SHEEP`, put this in:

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

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player. I have read it, not played it.

---

### 615

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: It is flat as a table. Add hills.
>
> The script has 172,405 characters in 5,965 lines. What stands where:
> 1-1901 before the first section: 0 blocks, 75 `if`
> 1902-2188 <PLAYER_SETUP>: 0 blocks, 5 `if`
> 2189-2258 <LAND_GENERATION>: 2 blocks, 0 `if`
> 2259-2702 <TERRAIN_GENERATION>: 43 blocks, 2 `if`
> 2703-2713 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 2714-5965 <OBJECTS_GENERATION>: 119 blocks, 42 `if`
>
> Names that exist: PLACEHOLDER_TERRAIN = 64, BASE_TERRAIN = 100, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF.
>
> Actor areas that are taken: 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1300 (HOUSE), 1310 (BARRACKS), 1320 (BLACKSMITH), 500 (PH_GENERIC_ON), 501 (PH_LAND_ON), 101 (RELIC).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 2257:
```rms
<ELEVATION_GENERATION>

  create_elevation 5
  {
    enable_balanced_elevation
    base_terrain BASE_TERRAIN

    if TINY_MAP
      number_of_tiles 1434
      number_of_clumps 67
    elseif SMALL_MAP
      number_of_tiles 2150
      number_of_clumps 101
    elseif MEDIUM_MAP
      number_of_tiles 2867
      number_of_clumps 134
    elseif LARGE_MAP
      number_of_tiles 4096
      number_of_clumps 192
    elseif HUGE_MAP
      number_of_tiles 4915
      number_of_clumps 230
    elseif GIGANTIC_MAP
      number_of_tiles 5939
      number_of_clumps 278
    elseif LUDIKRIS_MAP
      number_of_tiles 23552
      number_of_clumps 1104
    endif
  }

  create_elevation 0
  {
    enable_balanced_elevation
    base_terrain PLACEHOLDER_TERRAIN

    if 2_PLAYER_GAME
      number_of_tiles 0
      number_of_clumps 0
    elseif 3_PLAYER_GAME
      number_of_tiles 0
      number_of_clumps 0
    elseif 4_PLAYER_GAME
      number_of_tiles 0
      number_of_clumps 0
    elseif 5_PLAYER_GAME
      number_of_tiles 0
      number_of_clumps 0
    elseif 6_PLAYER_GAME
      number_of_tiles 0
      number_of_clumps 0
    elseif 7_PLAYER_GAME
      number_of_tiles 0
      number_of_clumps 0
    elseif 8_PLAYER_GAME
      number_of_tiles 0
      number_of_clumps 0
    endif
  }
```

---

### 616

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make this fit for every map size.
>
> The script has 258,428 characters in 9,525 lines. What stands where:
> 1-1924 before the first section: 0 blocks, 75 `if`
> 1925-2237 <PLAYER_SETUP>: 0 blocks, 7 `if`
> 2238-2292 <LAND_GENERATION>: 3 blocks, 1 `if`
>   2239 base_terrain SHORE_TERRRAIN
>   2240 enable_waves 0
>   2242-2256 create_land
>   2258-2267 create_player_lands
>   2269-2280 if 2_PLAYER_GAME
>   2282-2291 create_player_lands
> 2293-2323 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 2324-2337 <CLIFF_GENERATION>: 0 blocks, 1 `if`
>   2325-2336 if ENABLE_CLIFFS / else
> 2338-5280 <TERRAIN_GENERATION>: 276 blocks, 21 `if`
> 5281-9525 <OBJECTS_GENERATION>: 135 blocks, 72 `if`
>
> Names that exist: WATER_A = 1, MIDDLE_TERRAIN = 2, SHORE_TERRRAIN = 14, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A.
>
> Actor areas that are taken: 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1300 (HOUSE), 1310 (BARRACKS), 1320 (BLACKSMITH), 500 (PH_GENERIC_ON), 501 (PH_GENERIC_ON), 502 (PH_LAND_ON), 503 (PH_LAND_ON), 504 (TREE_DEAD), 505 (PH_LAND_ON), 506 (PH_HYBRID_ON), 101 (RELIC).
>
> Lines 2242 to 2256:
> ```rms
> create_land
>   {
> if 2_PLAYER_GAME
>         terrain_type WATER_A
> else
>       terrain_type WATER_A
> endif
>
>     number_of_tiles 1024
>     base_size 12
>     land_position 50 50
>     other_zone_avoidance_distance 7
>     zone 1
>     land_id 420
>   }
> ```
>
> Lines 2282 to 2291:
> ```rms
> create_player_lands
>   {
>     terrain_type SHORE_TERRRAIN
>     land_percent 100
>     base_size 8
>     clumping_factor 15
>     other_zone_avoidance_distance 7
>     zone 2
>       circle_radius 35 2
>   }
> ```
>
> Lines 2325 to 2336:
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

Instead of lines 2242 to 2256:
```rms
  create_land
  {
    if 2_PLAYER_GAME
      if TINY_MAP
        terrain_type MIDDLE_TERRAIN
      else
        terrain_type WATER_A
      endif
    else
      terrain_type WATER_A
    endif

    number_of_tiles 1024
    base_size 12
    land_position 50 50
    other_zone_avoidance_distance 7
    zone 1
    land_id 420
  }
```

Instead of lines 2282 to 2291:
```rms
  create_player_lands
  {
    terrain_type SHORE_TERRRAIN
    land_percent 100
    base_size 8
    clumping_factor 15
    other_zone_avoidance_distance 7
    zone 2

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

Instead of lines 2325 to 2336:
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

### 617

> **They ask:** In which order do the sections of a map script stand?

**Vitruvius:** The game generates in this order:

1. `<PLAYER_SETUP>`
2. `<LAND_GENERATION>`
3. `<ELEVATION_GENERATION>`
4. `<CLIFF_GENERATION>`
5. `<TERRAIN_GENERATION>`
6. `<CONNECTION_GENERATION>`
7. `<OBJECTS_GENERATION>`

When your map grows, put a new piece into its section. Do not hang it on the end of the file because there is room.

---

### 618

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make the ground prettier with small things. I think of this: skeleton: 25, at least 12 tiles from the players; cactus: 25, at least 10 tiles from the players.
>
> The script has 17,946 characters in 798 lines. What stands where:
> 2-7 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 8-115 <LAND_GENERATION>: 2 blocks, 7 `if`
> 116-134 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 135-246 <TERRAIN_GENERATION>: 14 blocks, 0 `if`
> 247-258 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 259-798 <OBJECTS_GENERATION>: 36 blocks, 2 `if`
>   261 #const REED_TREE 1350
>   262-268 create_object REED_TREE
>   271-275 create_object TOWN_CENTER for every player
>   277-283 create_object VILLAGER for every player
>   285-292 create_object SCOUT for every player
>   294-302 if REGICIDE: KING
>   304-306 if EMPIRE_WARS
>   309-323 create_object DLC_ORANGEBUSH for every player
>   326-338 create_object GOLD for every player
>   341-353 create_object GOLD for every player
>   356-368 create_object GOLD for every player
>   371-383 create_object STONE for every player
>   386-398 create_object STONE for every player
>   402-411 create_object SHEEP for every player
>   412-424 create_object DLC_GOAT for every player
>   426-437 create_object GAZELLE for every player
>   439-451 create_object BOAR for every player
>   453-461 create_object WOLF for every player
>   463-471 create_object PALMTREE for every player
>   473-498 create_object RELIC
>   500-503 create_object DLC_VULTURE
>   505-519 create_object WOLF
>   521-525 create_object FISH
>   526-531 create_object SHORE_FISH
>   534-566 create_object GOLD
>   569-605 create_object STONE
>   607-619 create_object GOLD
>   621-633 create_object STONE
>   636-645 create_object DLC_ACACIATREE
>   646-655 create_object DLC_DEADTREE
>   659-676 create_object DLC_ORANGEBUSH
>   678-693 create_object DLC_GOAT
>   695-712 create_object GAZELLE
>   714-729 create_object BOAR
>   731-746 create_object WOLF
>   750-761 create_object PYRAMID
>   763-772 create_object MOUNTAIN_3
>   774-783 create_object MOUNTAIN_4
>   785-797 create_object DLC_BOULDER_A
>
> Names that exist: REED_TREE = 1350, OASIS_8, OASIS_7, OASIS_6, OASIS_5, OASIS_4, OASIS_3.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 798:
```rms
create_object SKELETON {
  number_of_objects 25
  terrain_to_place_on DESERT
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 12
  set_circular_placement
  temp_min_distance_group_placement  6
}

create_object CACTUS {
  number_of_objects 25
  terrain_to_place_on DESERT
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 10
  set_circular_placement
  temp_min_distance_group_placement 4
}
```

---

### 619

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make this fit for every map size.
>
> The script has 18,358 characters in 1,027 lines. What stands where:
> 38-47 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 48-52 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 53-120 <LAND_GENERATION>: 3 blocks, 1 `if`
>   54-58 if WHOLEFTTHEFRIDGEOPEN / else
>   60-78 create_land
>   80-98 create_land
>   100-118 create_player_lands
> 121-377 <TERRAIN_GENERATION>: 2 blocks, 28 `if`
> 378-1026 <OBJECTS_GENERATION>: 34 blocks, 5 `if`
> 1027-1027 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
>
> Names that exist: RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONELIKESHIT, RANOUTOFGOLDDAMMIT, GOLDALMOSTGONE, GOLDTOOLITTLE, GOLDNOTSOGOOD, GOLDGOOD, GOLDENOUGH, GOLDLIKESHIT, APPLESTERRIBLE, APPLESBAD.
>
> Lines 60 to 78:
> ```rms
> create_land
> {
> if WHOLEFTTHEFRIDGEOPEN
> terrain_type SNOW
> else
> terrain_type GRASS
> endif
>
>      land_percent 100
>      border_fuzziness 10
>      clumping_factor 15
>      left_border 28
>      right_border 28
>      top_border 28
>      bottom_border 28
>
> base_elevation 7
> zone 16
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 60 to 78:
```rms
create_land
{
if WHOLEFTTHEFRIDGEOPEN
terrain_type SNOW
else
terrain_type GRASS
endif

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

---

### 620

> **They ask:** Make the ground prettier with small things. I think of this: shipwreck, as many as find room.
>
> > *[Map of 14,504 characters, whole in the lesson itself.]*

**Vitruvius:** After the block `create_object STONE`, put this in:

```rms
/* place shipwrecks on the tiny bits of beach that are still left over */
create_object SHIPWRECK
{
  number_of_objects 9320
  temp_min_distance_group_placement 30
  min_distance_group_placement  1
  terrain_to_place_on BEACH
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart. I have read it, not played it.

---

### 621

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: On Medium it is right, but it does not change with the size of the map. Mend that.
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
>     254-264 if GENERATE_LAND_3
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
> Names that exist: GENERATE_LAND_3, COASTAL_TERRAIN = 0, AESTHETICS, EXTRA_STUFF, RELIC_DISTANCE = 0, RELIC_TYPE_UNRESTRICTED, STRAGGLER_DISTANCE = 0, STRAGGLER_GROUPS = 16, FRESHWATER_SPACING = 14, FRESHWATER_COUNT = 1024, FRESHWATER_HYBRID_PLACEMENT, HUNTABLE_NEUTRAL_SMALL_COUNT = 1024, HERDABLE_NEUTRAL_GROUPS = 1024, HERDABLE_NEUTRAL_COUNT = 1, HERDABLE_NEUTRAL_SMALL_GROUPS = 0, HERDABLE_NEUTRAL_SMALL_COUNT = 0.
>
> Actor areas that are taken: 0 (GRASS_SINGLE_GREEN), 8002 (PLACEHOLDER_HYBRID_TILE), 8003 (PLACEHOLDER_GENERIC), 8004 (PLACEHOLDER_HYBRID_TILE), 8005 (PLACEHOLDER_GENERIC), 1000 (FORAGE_BUSH), 11000 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1030 (HERDABLE_SMALL_B), 1035 (HERDABLE_B), 1040 (HUNTABLE_SMALL_B), 1045 (HUNTABLE_B), 1050 (LUREABLE_B).
>
> Lines 254 to 264:
> ```rms
> if GENERATE_LAND_3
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

Instead of lines 254 to 264:
```rms
    if GENERATE_LAND_3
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

### 622

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Give this map other looks beside this one, chosen by dice.
>
> The script has 26,487 characters in 1,102 lines. What stands where:
> 1-247 before the first section: 0 blocks, 3 `if`
> 248-264 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 265-356 <LAND_GENERATION>: 6 blocks, 0 `if`
>   266 base_terrain BASE_TERRAIN
>   268-275 create_land
>   277-314 create_player_lands
>   317-325 create_land
>   327-335 create_land
>   337-345 create_land
>   347-355 create_land
> 357-366 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 367-374 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 375-729 <TERRAIN_GENERATION>: 29 blocks, 2 `if`
> 730-1102 <OBJECTS_GENERATION>: 3 blocks, 8 `if`
>
> Names that exist: AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_TYPE_BALANCED, AQUATIC_COUNT_FOUR, AQUATIC_COUNT_THREE, AQUATIC_COUNT_TWO, AQUATIC_COUNT_ONE, LUREABLE_ADDITIONAL_GROUPS = 4, LUREABLE_ADDITIONAL_COUNT = 1, LUREABLE_GROUPS = 4, HUNTABLE_ADDITIONAL_GROUPS = 1, HUNTABLE_ADDITIONAL_COUNT = 8, HUNTABLE_GROUPS = 1, HUNTABLE_COUNT = 8, HUNTABLE_SMALL_GROUPS = 1.
>
> Actor areas that are taken: 1230 (PLACEHOLDER_WATER_TILE), 8001 (AESTHETIC_A), 8002 (AESTHETIC_B), 8003 (AESTHETIC_B).
>
> Lines 317 to 325:
> ```rms
> create_land
>   {
>     terrain_type WATER_SHALLOW
>     land_percent 2
>     base_size (MAPSCALE_SIDE * 4)
>       land_position 1 1
>
>     land_id 500
>   }
> ```
>
> Lines 327 to 335:
> ```rms
> create_land
>   {
>     terrain_type WATER_SHALLOW
>     land_percent 2
>     base_size (MAPSCALE_SIDE * 4)
>       land_position 99 1
>
>     land_id 500
>   }
> ```
>
> Lines 337 to 345:
> ```rms
> create_land
>   {
>     terrain_type WATER_SHALLOW
>     land_percent 2
>     base_size (MAPSCALE_SIDE * 4)
>       land_position 99 99
>
>     land_id 500
>   }
> ```
>
> Lines 347 to 355:
> ```rms
> create_land
>   {
>     terrain_type WATER_SHALLOW
>     land_percent 2
>     base_size (MAPSCALE_SIDE * 4)
>       land_position 1 99
>
>     land_id 500
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The dice are thrown once, at the top. Every place below asks for the same name, so the ground and the woods always belong together.

After line 315:
```rms
  start_random
    percent_chance 25 #define WATER_GENERATION_A
    percent_chance 25 #define WATER_GENERATION_B
    percent_chance 25 #define WATER_GENERATION_C
    percent_chance 25 #define WATER_GENERATION_D
  end_random
```

Instead of lines 317 to 325:
```rms
  create_land
  {
    terrain_type WATER_SHALLOW
    land_percent 2
    base_size (MAPSCALE_SIDE * 4)

    if WATER_GENERATION_A
      land_position 1 1
    elseif WATER_GENERATION_B
      land_position 25 1
    elseif WATER_GENERATION_C
      land_position 50 1
    elseif WATER_GENERATION_D
      land_position 75 1
    endif

    land_id 500
  }
```

Instead of lines 327 to 335:
```rms
  create_land
  {
    terrain_type WATER_SHALLOW
    land_percent 2
    base_size (MAPSCALE_SIDE * 4)

    if WATER_GENERATION_A
      land_position 99 1
    elseif WATER_GENERATION_B
      land_position 99 25
    elseif WATER_GENERATION_C
      land_position 99 50
    elseif WATER_GENERATION_D
      land_position 99 75
    endif

    land_id 500
  }
```

Instead of lines 337 to 345:
```rms
  create_land
  {
    terrain_type WATER_SHALLOW
    land_percent 2
    base_size (MAPSCALE_SIDE * 4)

    if WATER_GENERATION_A
      land_position 99 99
    elseif WATER_GENERATION_B
      land_position 75 99
    elseif WATER_GENERATION_C
      land_position 50 99
    elseif WATER_GENERATION_D
      land_position 25 99
    endif

    land_id 500
  }
```

Instead of lines 347 to 355:
```rms
  create_land
  {
    terrain_type WATER_SHALLOW
    land_percent 2
    base_size (MAPSCALE_SIDE * 4)

    if WATER_GENERATION_A
      land_position 1 99
    elseif WATER_GENERATION_B
      land_position 1 75
    elseif WATER_GENERATION_C
      land_position 1 50
    elseif WATER_GENERATION_D
      land_position 1 25
    endif

    land_id 500
  }
```

---

### 623

> **They ask:** Every builder needs a little wood at hand. Add single trees. I think of this: palmtree: 2 for every player, at least 4 tiles from the players; palmtree: 3 for every player, at least 6 tiles from the players; jungletree: 12, at least 8 tiles from the players; palmtree: 18, at least 8 tiles from the players.
>
> > *[Map of 13,856 characters, whole in the lesson itself.]*

**Vitruvius:** After the second block `create_object DEER`, put this in:

```rms
create_object PALMTREE
{
  number_of_objects        2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      4
  max_distance_to_players      5
  min_distance_group_placement  2
}
create_object PALMTREE
{
  number_of_objects        3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      6
  max_distance_to_players      8
  min_distance_group_placement  2
}

create_object JUNGLETREE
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
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player. I have read it, not played it.

---

### 624

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The water is empty. Put fish into it. I think of this: salmon, as many as find room.
>
> The script has 31,509 characters in 1,085 lines. What stands where:
> 1-239 before the first section: 0 blocks, 0 `if`
> 240-245 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 246-333 <LAND_GENERATION>: 6 blocks, 3 `if`
> 334-368 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 369-519 <TERRAIN_GENERATION>: 47 blocks, 1 `if`
> 520-546 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 547-1085 <OBJECTS_GENERATION>: 32 blocks, 4 `if`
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
>   879-903 create_object RELIC
>   905-909 create_object SHOREFISH_TYPE
>   913-923 create_object BERRY_TYPE
>   926-954 create_object GOLD
>   957-989 create_object STONE
>   991 if DEATH_MATCH
>   992 elseif DEFEND_WONDER
>   993 else
>     995-1022 if TINY_MAP / else: SHEEP_TYPE, DEER_TYPE, BOAR_TYPE
>     1025-1037 create_object PREDATOR_TYPE
>     1040-1048 create_object STRAGGLER_B for every player
>     1049-1057 create_object STRAGGLER_A for every player
>     1059-1068 create_object STRAGGLER_A
>     1069-1078 create_object STRAGGLER_B
>   1079 endif of DEATH_MATCH
>   1082-1085 create_object BIRD_TYPE
>
> Names that exist: ONGRID_PLACEHOLDER_2 = 1613, ONGRID_PLACEHOLDER = 278, PLACEHOLDER_2 = 69, PLACEHOLDER_1 = 68, SHOREFISH_TYPE = 69, BIRD_TYPE = 1056, PREDATOR_TYPE = 126, DEER_TYPE = 65, BOAR_TYPE = 48, SHEEP_IS_COW, SHEEP_TYPE = 1245, BERRY_TYPE = 59, ALPINE_ANIMALS, ARID_ANIMALS, JUNGLE_ANIMALS, HILL_A = 76.
>
> Actor areas that are taken: 1040 (TOWN_CENTER), 1014 (ONGRID_PLACEHOLDER_2), 1018 (ONGRID_PLACEHOLDER_2), 1022 (ONGRID_PLACEHOLDER_2), 1026 (ONGRID_PLACEHOLDER_2), 1030 (ONGRID_PLACEHOLDER_2), 1035 (ONGRID_PLACEHOLDER_2), 11 (BERRY_TYPE), 6 (SHEEP_TYPE).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 910:
```rms
create_object SALMON {
  number_of_objects 9320
  set_gaia_object_only
  max_distance_to_other_zones 4
  temp_min_distance_group_placement 12
}
```

---

### 625

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add woods. I think of this: base forest blend, 100 percent in 512 clumps; base forest blend, 100 percent in 512 clumps; base forest blend, 100 percent in 512 clumps; base forest blend, 100 percent in 512 clumps; base forest blend, 100 percent in 512 clumps.
>
> The script has 51,581 characters in 1,645 lines. What stands where:
> 1-667 before the first section: 0 blocks, 11 `if`
> 668-686 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 687-773 <LAND_GENERATION>: 2 blocks, 0 `if`
> 774-867 <ELEVATION_GENERATION>: 1 blocks, 4 `if`
> 868-887 <CLIFF_GENERATION>: 0 blocks, 1 `if`
> 888-1163 <TERRAIN_GENERATION>: 39 blocks, 6 `if`
>   ... more ...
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
>   1115-1123 create_terrain BASE_TERRAIN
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
>   1139 create_terrain BASE_FOREST_BLEND
>   1140 create_terrain BASE_FOREST_BLEND
>   1141 create_terrain BASE_FOREST_BLEND
>   1142 create_terrain BASE_FOREST_BLEND
>   1143 create_terrain BASE_FOREST_BLEND
>   1144 create_terrain BASE_FOREST_BLEND
>   1145 create_terrain BASE_FOREST_BLEND
>   1146 create_terrain BASE_FOREST_BLEND
>   1147 create_terrain BASE_FOREST_BLEND
>   1148 create_terrain BASE_FOREST_BLEND
>   1149 create_terrain BASE_FOREST_BLEND
>   1150 create_terrain BASE_FOREST_BLEND
>   1152-1162 if NEARCTIC_TEMPERATE: SNOW_LIGHT
> 1164-1645 <OBJECTS_GENERATION>: 7 blocks, 8 `if`
>
> Names that exist: BASE_FOREST_BLEND = 0, BASE_FOREST_EDGE = 89, BASE_FOREST = 88, AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_TYPE_BALANCED, HUNTABLE_ADDITIONAL_DISTANCE = rnd(36,40), HUNTABLE_ADDITIONAL_GROUPS = 1, HUNTABLE_DISTANCE = rnd(20,28), HUNTABLE_SMALL_DISTANCE = 18, HUNTABLE_SMALL_GROUPS = 1, HUNTABLE_SMALL_COUNT = 8, HUNTABLE_GROUPS = 1, HUNTABLE_COUNT = 4, GAME_CHICKEN.
>
> Actor areas that are taken: 8000 (WILD_ANIMAL), 8001 (AESTHETIC_FLAT), 8002 (AESTHETIC_GROUPED), 8003 (AESTHETIC_SCATTER), 8010 (SOLID_OBJECT), 8011 (SOLID_SURROUND).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

After line 1130:
```rms
  create_terrain BASE_FOREST_BLEND { base_terrain BASE_FOREST land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
  create_terrain BASE_FOREST_BLEND { base_terrain BASE_FOREST land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
  create_terrain BASE_FOREST_BLEND { base_terrain BASE_FOREST_EDGE land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
  create_terrain BASE_FOREST_BLEND { base_terrain BASE_FOREST_EDGE land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
  create_terrain BASE_FOREST_BLEND { base_terrain BASE_FOREST_EDGE land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
  create_terrain BASE_FOREST_BLEND { base_terrain BASE_FOREST_EDGE land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
```

---

### 626

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Dress the map up a little. I think of this: skeleton: 1.
>
> The script has 76,831 characters in 4,237 lines. What stands where:
> 4-9 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 10-697 <LAND_GENERATION>: 55 blocks, 0 `if`
> 698-1229 <TERRAIN_GENERATION>: 51 blocks, 0 `if`
> 1230-1263 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 1264-4237 <OBJECTS_GENERATION>: 250 blocks, 3 `if`
>   ... more ...
>   3428-3440 create_object MAP_REVEALER
>   3442-3450 create_object MAP_REVEALER
>   3452-3459 create_object STRANGETRADE
>   3461-3469 create_object SIEGE_WORKSHOP
>   3471-3481 create_object MAP_REVEALER
>   3483-3491 create_object SKELETON
>   3493-3502 create_object MRTORCH
>   3504-3512 create_object GOODSIES
>   3514-3522 create_object SOMEBARRELS
>   3524-3534 create_object DLC_SHOTELWARRIOR
>   3536-3544 create_object BAOBAB_TREE
>   3546-3554 create_object ACACIA_TREE
>   3558-3577 create_object MAP_REVEALER
>   3579-3587 create_object MAP_REVEALER
>   3589-3597 create_object MAP_REVEALER
>   3599-3608 create_object DLC_STELAE_C
>   3610-3619 create_object MAP_REVEALER
>   3621-3633 create_object MAP_REVEALER
>   3635-3643 create_object MAP_REVEALER
>   3645-3652 create_object STRANGETRADE
>   3654-3662 create_object SIEGE_WORKSHOP
>   3664-3674 create_object MAP_REVEALER
>   3677-3686 create_object MRTORCH
>   3688-3696 create_object GOODSIES
>   3698-3706 create_object SOMEBARRELS
>   3708-3718 create_object DLC_SHOTELWARRIOR
>   3720-3728 create_object BAOBAB_TREE
>   3730-3738 create_object ACACIA_TREE
>   3740-3780 if MAPSIZE_MINI / MAPSIZE_TINY / MAPSIZE_SMALL / MAPSIZE_MEDIUM / MAPSIZE_NORMAL / ...
>   3782 if AXUM_8OUTSIDE
>     3784-3792 create_object BARRACKS
>     3794-3803 create_object ARCHERY_RANGE
>     3805-3813 create_object STABLE
>   3815 elseif AXUM_12MEDIUM
>     3817-3825 create_object BARRACKS
>     3827-3836 create_object ARCHERY_RANGE
>     3838-3846 create_object STABLE
>   3848 elseif AXUM_12OUTSIDE
>     3850-3858 create_object BARRACKS
>     3860-3869 create_object ARCHERY_RANGE
>     3871-3879 create_object STABLE
>   3881 elseif AXUM_12FAR
>     3883-3891 create_object BARRACKS
>     3893-3902 create_object ARCHERY_RANGE
>     3904-3912 create_object STABLE
>   ... more ...
>
> Names that exist: 18_MILITARYBUILD, 13_MILITARYBUILD, 8_MILITARYBUILD, AXUM_12VERYFAR, AXUM_12FAR, AXUM_12OUTSIDE, AXUM_12MEDIUM, AXUM_8OUTSIDE, STRANGEROOM, ECOCAMPTERRAIN = 46, CENTRALBUILDING = 1378, BLANKOBJECT = 647, PEKNASOCHA = 1279, SOMEBARRELS = 1330, NICEPAV_C = 626, NICEPAV_B = 625.
>
> Actor areas that are taken: 125 (MAP_REVEALER), 130 (MAP_REVEALER), 132 (MAP_REVEALER), 133 (MAP_REVEALER), 131 (DLC_STELAE_C), 134 (MAP_REVEALER), 137 (MAP_REVEALER), 135 (MAP_REVEALER), 3374 (BARRACKS), 3375 (ARCHERY_RANGE), 11 (FLAG_C), 2010 (BLANKOBJECT), 2009 (HEAVY_SCORPION), 2011 (STRANGETRADE), 1781 (CASTLE), 1782 (DLC_CAMELARCHER).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 3675:
```rms
create_object SKELETON
{
  number_of_objects 1
  number_of_groups 5
  set_gaia_object_only
  actor_area_to_place_in 133
  temp_min_distance_group_placement 2
  avoid_actor_area 3373
}
```

---

### 627

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add some birds, only for beauty.
>
> The script has 19,239 characters in 914 lines. What stands where:
> 1-6 before the first section: 0 blocks, 0 `if`
> 7-10 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 11-68 <LAND_GENERATION>: 2 blocks, 1 `if`
> 69-198 <TERRAIN_GENERATION>: 0 blocks, 4 `if`
> 199-876 <OBJECTS_GENERATION>: 25 blocks, 22 `if`
>   ... more ...
>   439 {
>   440 number_of_objects 1
>   441 set_gaia_object_only
>   442 set_place_for_every_player
>   443 min_distance_to_players 16
>   444 max_distance_to_players 22
>   445 }
>   447-467 if TROPICAL_MAP / else: JAGUAR, WOLF
>   471-483 if LARGE_MAP: FORAGE
>   485-497 if HUGE_MAP: FORAGE
>   499-511 if GIGANTIC_MAP: FORAGE
>   515-526 if TINY_MAP: GOLD
>   528-539 if SMALL_MAP: GOLD
>   541-553 if MEDIUM_MAP: GOLD
>   555-567 if LARGE_MAP: GOLD
>   569-581 if HUGE_MAP: GOLD
>   583-595 if GIGANTIC_MAP: GOLD
>   599-611 if TINY_MAP: STONE
>   613-625 if SMALL_MAP: STONE
>   627-639 if MEDIUM_MAP: STONE
>   641-653 if LARGE_MAP: STONE
>   655-667 if HUGE_MAP: STONE
>   669-681 if GIGANTIC_MAP: STONE
>   683 if DESERT_MAP
>     684-692 create_object PALMTREE for every player
>     693-701 create_object PALMTREE for every player
>   702 elseif ALPINE_MAP
>     703-711 create_object PINETREE for every player
>     712-720 create_object PINETREE for every player
>   721 elseif ASIAN_MAP
>     722-730 create_object BAMBOO_TREE for every player
>     731-739 create_object PINETREE for every player
>   740 elseif TROPICAL_MAP
>     741-749 create_object PALMTREE for every player
>     750-758 create_object OAKTREE for every player
>   759 elseif FROZEN_MAP
>     760-768 create_object SNOWPINETREE for every player
>     769-777 create_object SNOWPINETREE for every player
>   778 else
>     779-787 create_object OAKTREE for every player
>     788-796 create_object OAKTREE for every player
>   797 endif of DESERT_MAP
>   800-834 if TROPICAL_MAP / else: JAGUAR, WOLF
>   838-848 create_object FORAGE
>   850-874 if ASIAN_MAP / ALPINE_MAP / else: BAMBOO_TREE, PINETREE, OAKTREE
> 877-914 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: ALPINE_MAP, ASIAN_MAP.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_scaling_to_map_size` makes the number grow with the map.

After line 798:
```rms
if TROPICAL_MAP
create_object MACAW
{
   number_of_objects         6
   set_scaling_to_map_size
}
else
create_object HAWK
{
   number_of_objects         6
   set_scaling_to_map_size
}
endif
```

---

### 628

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The ground looks painted with one brush. Mix it.
>
> The script has 15,149 characters in 751 lines. What stands where:
> 2-48 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 49-60 <LAND_GENERATION>: 1 blocks, 0 `if`
> 61-76 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 77-112 <TERRAIN_GENERATION>: 4 blocks, 0 `if`
>   78-86 create_terrain WOOD
>   87-95 create_terrain WOOD
>   96-102 create_terrain PATCH
>   103-109 create_terrain GROUND1
>   109 #define STANDARD_RESOURCES #define TEAM_RANDOM
> 113-751 <OBJECTS_GENERATION>: 22 blocks, 28 `if`
>
> Names that exist: PATCH = 33, GROUND1 = 32, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

After line 77:
```rms
create_terrain PATCH
{
  base_terrain GROUND1
  land_percent 100
if TINY_MAP
    spacing_to_other_terrain_types 20
elseif SMALL_MAP
    spacing_to_other_terrain_types 21
elseif MEDIUM_MAP
    spacing_to_other_terrain_types 22
elseif LARGE_MAP
    spacing_to_other_terrain_types 23
elseif HUGE_MAP
    spacing_to_other_terrain_types 24
elseif GIGANTIC_MAP
    spacing_to_other_terrain_types 25
endif

}
```

---

### 629

> **They ask:** On Medium it is right, but it does not change with the size of the map. Mend that. Give me the whole map.
>
> > *[Map of 6,610 characters, whole in the lesson itself.]*

**Vitruvius:** > *[Map of 7,168 characters, whole in the lesson itself.]*

The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes. The rest is as it was. I have read it, not played it.

---

### 630

> **They ask:** Add woods.
>
> > *[Map of 12,191 characters, whole in the lesson itself.]*

**Vitruvius:** After the block `create_terrain GRASS_SNOW`, put this in:

```rms
create_terrain SNOW_FOREST
{
  base_terrain GRASS_SNOW
  land_percent 10
  number_of_clumps 24
  set_scale_by_groups
  set_avoid_player_start_areas
  spacing_to_other_terrain_types 3
}
```

Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`. `set_avoid_player_start_areas` keeps it away from the towns. I have read it, not played it.

---

### 631

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: On Medium it is right, but it does not change with the size of the map. Mend that.
>
> The script has 96,234 characters in 3,639 lines. What stands where:
> 1-185 before the first section: 0 blocks, 6 `if`
> 186-191 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 192-1121 <LAND_GENERATION>: 243 blocks, 2 `if`
>   ... more ...
>   399 create_land
>   400 create_land
>   401 create_land
>   402 create_land
>   404 create_land
>   405 create_land
>   406 create_land
>   407 create_land
>   409 create_land
>   410 create_land
>   411 create_land
>   412 create_land
>   414 create_land
>   415 create_land
>   416 create_land
>   417 create_land
>   419 create_land
>   420 create_land
>   421 create_land
>   422 create_land
>   424 create_land
>   425 create_land
>   426 create_land
>   427 create_land
>   429-435 create_land
>   436-442 create_land
>   443-449 create_land
>   450-456 create_land
>   458-470 create_player_lands
>   472-549 create_land
>   550-627 create_land
>   628-705 create_land
>   706-783 create_land
>   784-861 create_land
>   862-897 create_land
>   898-928 create_land
>   929-942 create_land
>   943-968 create_land
>   969-994 create_land
>   995-1016 create_land
>   1017-1038 create_land
>   1039-1060 create_land
>   1062-1083 create_land
>   1085-1091 if BATTLE_ROYALE / else
>   1093-1120 if MIDDLE_LAKE
> 1122-1173 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 1174-3272 <TERRAIN_GENERATION>: 105 blocks, 9 `if`
> 3273-3639 <OBJECTS_GENERATION>: 22 blocks, 2 `if`
>
> Names that exist: MAINLAND = 76, GIGANTIC_MAP, ICE_CROSSING_MIX2 = 59, ICE_CROSSING_MIX1 = 95, MIDDLE_LAKE, SWAMP_SHALLOW = 111, ICE_CROSSING = 26, ICE_BEACH = 37, OUTER_TERRAIN = 23, LARGE_HUNT = 48, SMALL_HUNT = 1239, BIG_FISH2 = 455, BIG_FISH = 455, BIRD = 1028, HERDABLE = 1060, TERRAIN_BLOCKER = 1613.
>
> Actor areas that are taken: 50000 (TERRAIN_BLOCKER), 50001 (TERRAIN_BLOCKER), 50002 (TERRAIN_BLOCKER), 50003 (TERRAIN_BLOCKER), 50004 (TERRAIN_BLOCKER), 10005 (GOLD), 10006 (STONE), 100051 (GOLD), 100061 (STONE), 10007 (FORAGE).
>
> Lines 929 to 942:
> ```rms
> create_land
> {
> terrain_type MAINLAND
> number_of_tiles rnd(1500,5000)
> other_zone_avoidance_distance rnd(3,8)
> base_size 1
> top_border 2
> left_border 2
> right_border 2
> bottom_border 2
> zone 23
> border_fuzziness rnd(12,30)
> clumping_factor rnd(2,18)
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 929 to 942:
```rms
create_land
{
terrain_type MAINLAND
if GIGANTIC_MAP
number_of_tiles rnd(2000,8000)
other_zone_avoidance_distance rnd(4,11)
elseif HUGE_MAP
number_of_tiles rnd(1800,7000)
other_zone_avoidance_distance rnd(4,10)
elseif LARGE_MAP
number_of_tiles rnd(1700,6000)
other_zone_avoidance_distance rnd(4,9)
elseif MEDIUM_MAP
number_of_tiles rnd(1500,5000)
other_zone_avoidance_distance rnd(3,8)
elseif SMALL_MAP
number_of_tiles rnd(1000,3500)
other_zone_avoidance_distance rnd(3,7)
elseif TINY_MAP
number_of_tiles rnd(800,2000)
other_zone_avoidance_distance rnd(3,6)
endif
base_size 1
top_border 2
left_border 2
right_border 2
bottom_border 2
zone 23
border_fuzziness rnd(12,30)
clumping_factor rnd(2,18)
}
```

---

[Next page](grow_v1_31.md)
