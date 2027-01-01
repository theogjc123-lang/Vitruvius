# For the next class: a finished map grows, piece by piece, page 23 of 34

### 472

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Look at `create_elevation 0`. Let this follow the number of players.
>
> The script has 178,560 characters in 6,163 lines. What stands where:
> 1-1899 before the first section: 0 blocks, 75 `if`
> 1900-2218 <PLAYER_SETUP>: 0 blocks, 5 `if`
> 2219-2317 <LAND_GENERATION>: 2 blocks, 1 `if`
> 2318-2356 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
>   2320-2347 create_elevation 5
>   2349-2355 create_elevation 0
> 2357-2613 <TERRAIN_GENERATION>: 21 blocks, 2 `if`
> 2614-2624 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 2625-6163 <OBJECTS_GENERATION>: 116 blocks, 56 `if`
>
> Names that exist: PLACEHOLDER_TERRAIN = 64, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF, SYMBIOSIS_D.
>
> Actor areas that are taken: 1010 (PH_GENERIC_OFF), 1011 (MINING_CAMP), 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1300 (HOUSE), 1310 (BARRACKS), 1320 (BLACKSMITH), 101 (RELIC).
>
> Lines 2349 to 2355:
> ```rms
> create_elevation 0
>   {
>     enable_balanced_elevation
>     base_terrain PLACEHOLDER_TERRAIN
>       number_of_tiles 0
>       number_of_clumps 0
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the numbers of players in order and takes the first that is true. For four players nothing changes.

Instead of lines 2349 to 2355:
```rms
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

### 473

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: With Death Match nobody needs the part with ungulate b. Take it away there, but only there.
>
> The script has 183,171 characters in 6,375 lines. What stands where:
> 1-1983 before the first section: 0 blocks, 81 `if`
> 1984-2302 <PLAYER_SETUP>: 0 blocks, 5 `if`
> 2303-2377 <LAND_GENERATION>: 3 blocks, 0 `if`
> 2378-2408 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 2409-2722 <TERRAIN_GENERATION>: 25 blocks, 1 `if`
> 2723-2733 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 2734-6375 <OBJECTS_GENERATION>: 115 blocks, 50 `if`
>   ... more ...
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
>       5025-5056 create_object GOLD
>       5058-5095 if LUDIKRIS_MAP: STONE
>       5097-5115 create_object UNGULATE_B
>     5116 endif of INFINITE_RESOURCES
>     5118 #define EXTRA_STUFF
>     5119 if EXTRA_STUFF
>       5120 if EMPIRE_WARS
>         5122-5125 dice: LM_A, LF_A
>         5127-5135 if CENTRALISE_OBJECT / else: LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF
>         5136 {
>         5137 set_place_for_every_player
>         5138 min_distance_to_players 1
>         5139 actor_area_to_place_in 2000
>         5141 actor_area 1000
>         5142 actor_area_radius 0
>         5144 avoid_actor_area 1000
>         5145 avoid_actor_area 5102
>         5146 avoid_actor_area 5103
>         5148-5155 if CENTRALISE_OBJECT / else
>         5156 }
>         5158-5161 dice: LM_B, LF_B
>         5163-5171 if CENTRALISE_OBJECT / else: LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF
>         5172 {
>         5173 set_place_for_every_player
>         5174 min_distance_to_players 1
>   ... more ...
>
> Names that exist: SNOW = 32, UNGULATE_B = 1239, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF.
>
> Actor areas that are taken: 1130 (PH_GENERIC_ON), 1010 (PH_GENERIC_OFF), 1011 (MINING_CAMP), 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1310 (BARRACKS), 1320 (BLACKSMITH), 101 (RELIC).
>
> Lines 5097 to 5115:
> ```rms
> create_object UNGULATE_B
>         {
>           number_of_objects 4
>           number_of_groups 1024
>           set_loose_grouping
>           group_placement_radius 3
>           terrain_to_place_on SNOW
>           temp_min_distance_group_placement 12
>
>           min_distance_group_placement 2
>           max_distance_to_other_zones 4
>           avoid_forest_zone 2
>           avoid_cliff_zone 2
>
>           actor_area 140
>           actor_area_radius 4
>
>           avoid_actor_area 110 /* Middle Gold */
>         }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** There is no word for "not", so the first half after `if DEATH_MATCH` stays empty, and `else` serves every other game. They stay as they were. `temp_min_distance_group_placement` keeps the groups of one block apart.

Instead of lines 5097 to 5115:
```rms
      if DEATH_MATCH
      else
        create_object UNGULATE_B
        {
          number_of_objects 4
          number_of_groups 1024
          set_loose_grouping
          group_placement_radius 3
          terrain_to_place_on SNOW
          temp_min_distance_group_placement 12

          min_distance_group_placement 2
          max_distance_to_other_zones 4
          avoid_forest_zone 2
          avoid_cliff_zone 2

          actor_area 140
          actor_area_radius 4

          avoid_actor_area 110 /* Middle Gold */
        }
      endif
```

---

### 474

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make the ground more varied. I think of this: outside terrain, 100 percent in 512 clumps; outside terrain, 100 percent in 512 clumps; transition terrain, 100 percent in 512 clumps; transition terrain, 100 percent in 512 clumps; base terrain, 100 percent in 512 clumps.
>
> The script has 51,298 characters in 1,603 lines. What stands where:
> 1-192 before the first section: 0 blocks, 1 `if`
> 193-213 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 214-266 <LAND_GENERATION>: 2 blocks, 0 `if`
> 267-277 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 278-281 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 282-597 <TERRAIN_GENERATION>: 70 blocks, 1 `if`
>   ... more ...
>   434 create_terrain TRANSITION_TERRAIN
>   435 create_terrain TRANSITION_TERRAIN
>   436 create_terrain BASE_TERRAIN
>   437 create_terrain BASE_TERRAIN
>   438 create_terrain OUTSIDE_TERRAIN
>   439 create_terrain OUTSIDE_TERRAIN
>   440 create_terrain TRANSITION_TERRAIN
>   441 create_terrain TRANSITION_TERRAIN
>   442 create_terrain BASE_TERRAIN
>   443 create_terrain BASE_TERRAIN
>   444 create_terrain OUTSIDE_TERRAIN
>   445 create_terrain OUTSIDE_TERRAIN
>   446 create_terrain TRANSITION_TERRAIN
>   447 create_terrain TRANSITION_TERRAIN
>   448 create_terrain BASE_TERRAIN
>   449 create_terrain BASE_TERRAIN
>   450 create_terrain OUTSIDE_TERRAIN
>   451 create_terrain OUTSIDE_TERRAIN
>   452 create_terrain TRANSITION_TERRAIN
>   453 create_terrain TRANSITION_TERRAIN
>   454 create_terrain BASE_TERRAIN
>   455 create_terrain BASE_TERRAIN
>   456 create_terrain OUTSIDE_TERRAIN
>   457 create_terrain OUTSIDE_TERRAIN
>   458 create_terrain TRANSITION_TERRAIN
>   459 create_terrain TRANSITION_TERRAIN
>   460 create_terrain BASE_TERRAIN
>   461 create_terrain BASE_TERRAIN
>   462 create_terrain OUTSIDE_TERRAIN
>   463 create_terrain OUTSIDE_TERRAIN
>   464 create_terrain TRANSITION_TERRAIN
>   465 create_terrain TRANSITION_TERRAIN
>   466 create_terrain BASE_TERRAIN
>   467 create_terrain BASE_TERRAIN
>   469-475 create_terrain MIDDLE_TERRAIN
>   477-483 create_terrain SPAWN_PLACEHOLDER
>   485-491 create_terrain BEACH_TERRAIN
>   493-498 create_terrain MIDDLE_TERRAIN
>   500-508 create_terrain OUTSIDE_TERRAIN
>   510-518 create_terrain BASE_TERRAIN
>   520-528 create_terrain BASE_TERRAIN
>   530-538 create_terrain OUTSIDE_TERRAIN
>   540-548 create_terrain TRANSITION_TERRAIN
>   550-558 create_terrain TRANSITION_TERRAIN
>   560-567 create_terrain MIDDLE_TERRAIN_BLEND_A
>   ... more ...
> 598-614 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 615-1603 <OBJECTS_GENERATION>: 32 blocks, 5 `if`
>
> Names that exist: BASE_TERRAIN = 76, BASE_FOREST_VARIATION = 89, BASE_FOREST = 89, TRANSITION_TERRAIN = 100, TRANSITION_FOREST_VARIATION = 20, TRANSITION_FOREST = 20, OUTSIDE_TERRAIN = 0, OUTSIDE_FOREST_VARIATION = 19, OUTSIDE_FOREST = 10, AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_EDGE_DISTANCE = 1, RELIC_TYPE_UNRESTRICTED, HUNTABLE_SMALL_CAA_A = 7001, HUNTABLE_SMALL_DISTANCE = 12.
>
> Actor areas that are taken: 7001 (PLACEHOLDER_GENERIC), 7002 (PLACEHOLDER_GENERIC), 7003 (PLACEHOLDER_GENERIC), 700 (LUREABLE_A), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1040 (HUNTABLE_SMALL_B), 1045 (HUNTABLE_B), 1050 (LUREABLE_A), 1060 (FURBEARER_B), 1200 (PLACEHOLDER_GENERIC_TILE), 8000 (AESTHETIC_OBJECT_A), 8001 (GRASS_SINGLE_GREEN), 8002 (PLACEHOLDER_HYBRID_TILE).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

After line 455:
```rms
  create_terrain OUTSIDE_TERRAIN { base_terrain OUTSIDE_FOREST land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
  create_terrain OUTSIDE_TERRAIN { base_terrain OUTSIDE_FOREST_VARIATION land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
  create_terrain TRANSITION_TERRAIN { base_terrain TRANSITION_FOREST land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
  create_terrain TRANSITION_TERRAIN { base_terrain TRANSITION_FOREST_VARIATION land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
  create_terrain BASE_TERRAIN { base_terrain BASE_FOREST land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
  create_terrain BASE_TERRAIN { base_terrain BASE_FOREST_VARIATION land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
```

---

### 475

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Look at `create_player_lands`. On Medium it is right, but it does not change with the size of the map. Mend that.
>
> The script has 201,214 characters in 7,185 lines. What stands where:
> 1-1913 before the first section: 0 blocks, 75 `if`
> 1914-2236 <PLAYER_SETUP>: 0 blocks, 5 `if`
> 2237-2395 <LAND_GENERATION>: 7 blocks, 2 `if`
>   2238 base_terrain BASE_TERRAIN
>   2239 enable_waves 0
>   2241-2252 create_land
>   2254-2266 create_player_lands
>   2268-2309 create_player_lands
>   2311-2316 if TINY_MAP / SMALL_MAP / LUDIKRIS_MAP / else
>   2318-2342 if NO_SECOND_FOREST / else
>   2344-2355 create_land
>   2357-2368 create_land
>   2370-2381 create_land
>   2383-2394 create_land
> 2396-2428 <ELEVATION_GENERATION>: 4 blocks, 0 `if`
> 2429-3276 <TERRAIN_GENERATION>: 105 blocks, 2 `if`
> 3277-3287 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 3288-7185 <OBJECTS_GENERATION>: 129 blocks, 51 `if`
>
> Names that exist: MEADOW_TERRAIN = 0, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF, RANDOM_FOREST_SELECTION.
>
> Actor areas that are taken: 1011 (MINING_CAMP), 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1310 (BARRACKS), 1320 (BLACKSMITH), 500 (GRAVE), 501 (SHIPWRECK_B), 101 (RELIC).
>
> Lines 2254 to 2266:
> ```rms
> create_player_lands
>   {
>     terrain_type MEADOW_TERRAIN
>       number_of_tiles 300
>       base_size 6
>
>     clumping_factor 15
>       other_zone_avoidance_distance 16
>
>     base_elevation 4
>     land_id 500
>     zone 1
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 2254 to 2266:
```rms
  create_player_lands
  {
    terrain_type MEADOW_TERRAIN

    if LARGE_MAP
      number_of_tiles 292
    elseif HUGE_MAP
      number_of_tiles 284
    elseif LUDIKRIS_MAP
      number_of_tiles 1024
    else
      number_of_tiles 300
    endif

    if LUDIKRIS_MAP
      base_size 12
    else
      base_size 6
    endif

    clumping_factor 15

    if LARGE_MAP
      other_zone_avoidance_distance 15
    elseif HUGE_MAP
      other_zone_avoidance_distance 14
    else
      other_zone_avoidance_distance 16
    endif

    base_elevation 4
    land_id 500
    zone 1
  }
```

---

### 476

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The ground looks painted with one brush. Mix it. I think of this: water in 8 clumps.
>
> The script has 18,828 characters in 904 lines. What stands where:
> 2-8 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 9-81 <LAND_GENERATION>: 4 blocks, 0 `if`
> 82-130 <TERRAIN_GENERATION>: 4 blocks, 0 `if`
>   86-94 create_terrain SNOW_FOREST
>   98-105 create_terrain DIRT_SNOW
>   109-116 create_terrain GRASS_SNOW
>   120-128 create_terrain SNOW_FOREST
> 131-147 <ELEVATION_GENERATION>: 1 blocks, 1 `if`
> 148-904 <OBJECTS_GENERATION>: 26 blocks, 28 `if`
>
> Names that exist: SNOWPINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

After line 129:
```rms
create_terrain WATER
{
  base_terrain                   ICE
  number_of_clumps               8
  spacing_to_other_terrain_types 2
  land_percent                   0
  set_scale_by_size
}
```

---

### 477

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Death Match should do without the part with o straggler. Every other game keeps it.
>
> The script has 195,671 characters in 6,990 lines. What stands where:
> 1-1987 before the first section: 0 blocks, 81 `if`
> 1988-2276 <PLAYER_SETUP>: 0 blocks, 5 `if`
> 2277-2486 <LAND_GENERATION>: 6 blocks, 0 `if`
> 2487-2546 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 2547-3119 <TERRAIN_GENERATION>: 62 blocks, 2 `if`
> 3120-3130 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 3131-6990 <OBJECTS_GENERATION>: 123 blocks, 54 `if`
>   ... more ...
>       5408 avoid_actor_area 6016
>       5409 }
>       5411-5415 if SYMBIOSIS_B / else: UNGULATE_B, UNGULATE_A
>       5416 {
>       5417 set_place_for_every_player
>       5418 set_gaia_object_only
>       5419 actor_area_to_place_in 40
>       5421 actor_area 4000
>       5422 actor_area_radius 0
>       5424 avoid_actor_area 4000
>       5425 }
>       5427-5431 if SYMBIOSIS_C / else: UNGULATE_B, UNGULATE_A
>       5432 {
>       5433 set_place_for_every_player
>       5434 set_gaia_object_only
>       5435 actor_area_to_place_in 40
>       5437 actor_area 4000
>       5438 actor_area_radius 0
>       5440 avoid_actor_area 4000
>       5441 }
>       5443-5459 if MAJOR_UNGULATE: UNGULATE_B, UNGULATE_A
>     5460 endif of DEATH_MATCH
>     5462-5489 create_object O_STRAGGLER
>     5491-5537 if LEGACY_RELICS: RELIC
>     5539 if INFINITE_RESOURCES
>     5540 else
>       5541 if LUDIKRIS_MAP
>         5542-5576 create_object GOLD
>         5578-5612 create_object STONE
>         5614-5649 create_object SHRUB
>         5651-5684 create_object UNGULATE_B
>       5685 endif of LUDIKRIS_MAP
>     5686 endif of INFINITE_RESOURCES
>     5688-5698 create_object NERITIC_A
>     5700-5711 create_object NERITIC_A
>     5713-5728 create_object PH_WATER_OFF
>     5730-5747 create_object PH_WATER_OFF
>     5749-5762 create_object TREE_REEDS
>     5764-5779 create_object TREE_REEDS
>     5781 #define EXTRA_STUFF
>     5782 if EXTRA_STUFF
>       5783 if EMPIRE_WARS
>         5785-5788 dice: LM_A, LF_A
>         5790-5798 if CENTRALISE_OBJECT / else: LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF
>         5799 {
>   ... more ...
>
> Names that exist: O_STRAGGLER = 1248, BASE_TERRAIN = 0, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF.
>
> Actor areas that are taken: 1010 (PH_GENERIC_OFF), 1011 (MINING_CAMP), 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1300 (HOUSE), 1310 (BARRACKS), 1320 (BLACKSMITH), 101 (RELIC).
>
> Lines 5462 to 5489:
> ```rms
> create_object O_STRAGGLER
>       {
>         number_of_objects 12
>         min_distance_to_players 16
>         set_scaling_to_map_size
>         temp_min_distance_group_placement 2
>         terrain_to_place_on BASE_TERRAIN
>
>         min_distance_group_placement 1
>         max_distance_to_other_zones 4
>         avoid_forest_zone 2
>         avoid_cliff_zone 2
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
>
>         avoid_actor_area 5020 /* Map Edge */
>       }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** There is no word for "not", so the first half after `if DEATH_MATCH` stays empty, and `else` serves every other game. They stay as they were. `temp_min_distance_group_placement` keeps the groups of one block apart.

Instead of lines 5462 to 5489:
```rms
    if DEATH_MATCH
    else
      create_object O_STRAGGLER
      {
        number_of_objects 12
        min_distance_to_players 16
        set_scaling_to_map_size
        temp_min_distance_group_placement 2
        terrain_to_place_on BASE_TERRAIN

        min_distance_group_placement 1
        max_distance_to_other_zones 4
        avoid_forest_zone 2
        avoid_cliff_zone 2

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

        avoid_actor_area 5020 /* Map Edge */
      }
    endif
```

---

### 478

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The herds are missing. Add them for every player.
>
> The script has 29,432 characters in 1,289 lines. What stands where:
> 1-41 before the first section: 0 blocks, 1 `if`
> 42-50 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 51-407 <LAND_GENERATION>: 10 blocks, 1 `if`
> 408-412 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 413-676 <TERRAIN_GENERATION>: 43 blocks, 0 `if`
> 677-791 <CONNECTION_GENERATION>: 9 blocks, 0 `if`
> 792-1289 <OBJECTS_GENERATION>: 41 blocks, 3 `if`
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
>   1085-1100 create_object BOAR for every player
>   1104-1119 create_object GOLD
>   1121-1135 create_object SHEEP
>   1137-1149 create_object BLANKOBJECT
>   1151-1158 create_object DLC_IBEX
>   1160-1173 create_object WOLF
>   1175-1180 create_object RELIC
>   1181-1186 create_object RELIC
>   1187-1192 create_object RELIC
>   1195-1200 create_object SHORE_FISH
>   1202-1207 create_object SALMON
>   1208-1213 create_object SALMON
>   1215-1220 create_object FISH
>   1223-1232 create_object SNOW_PINE_TREE for every player
>   1233-1243 create_object SNOW_PINE_TREE
>   1245-1254 create_object PINETREE for every player
>   1255-1265 create_object PINETREE
>   1267-1276 create_object PALMTREE for every player
>   1278-1280 create_object HAWK
>   1281-1283 create_object DLC_VULTURE
>   1284-1286 create_object DLC_STORK
>   1287-1289 create_object FALCON
>
> Names that exist: BOTTOM, MIDDLE, TOP, ASSIGN_LAND_8, ASSIGN_LAND_7, ASSIGN_LAND_4, ASSIGN_LAND_6, ASSIGN_LAND_2, ASSIGN_LAND_5, ASSIGN_LAND_3, ASSIGN_LAND_1, T1_RIGHT, T1_LEFT, REEDTREE = 1350, FALCON = 1056, BLANKOBJECT = 647.
>
> Actor areas that are taken: 1337 (SEA_ROCKS_1), 1030 (TOWN_CENTER), 6 (DLC_LLAMA).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

After line 1083:
```rms
if TOP
elseif BOTTOM
else
create_object SHEEP {
  number_of_objects 3
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
  set_circular_placement
  actor_area 7
  actor_area_radius 2
  terrain_to_place_on DIRT3
}
create_object SHEEP {
  number_of_objects 1
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 9
  set_circular_placement
  actor_area_to_place_in 7
  terrain_to_place_on DIRT3
}
endif

if TOP
elseif MIDDLE
else
create_object DLC_COW {
  number_of_objects 4
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
  set_circular_placement
  actor_area 8
  actor_area_radius 2
  terrain_to_place_on GRASS2
}
create_object DLC_COW {
  number_of_objects 1
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 9
  set_circular_placement
  actor_area_to_place_in 8
  terrain_to_place_on GRASS2
}
endif
```

---

### 479

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The ground looks painted with one brush. Mix it.
>
> The script has 15,161 characters in 748 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-25 <LAND_GENERATION>: 2 blocks, 0 `if`
> 26-48 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 49-87 <TERRAIN_GENERATION>: 4 blocks, 1 `if`
>   50-58 create_terrain PALM_DESERT
>   59-65 create_terrain DIRT
>   66-73 create_terrain MED_WATER
>   74-80 create_terrain DEEP_WATER
>   80 #define STANDARD_RESOURCES
>   81-83 if TINY_MAP / SMALL_MAP
>   84 #define TEAM_RANDOM
> 88-748 <OBJECTS_GENERATION>: 24 blocks, 28 `if`
>
> Names that exist: PALM__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`. `set_avoid_player_start_areas` keeps it away from the towns.

After line 49:
```rms
create_terrain WATER
{
  base_terrain GRASS
  land_percent 100
  number_of_clumps 100
  set_scale_by_groups
  height_limits 0 6
  set_avoid_player_start_areas
}
```

---

### 480

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: I want relics on this map, out in the open.
>
> The script has 35,850 characters in 739 lines. What stands where:
> 40-502 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 503-512 <LAND_GENERATION>: 5 blocks, 0 `if`
> 513-531 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 532-566 <TERRAIN_GENERATION>: 12 blocks, 1 `if`
> 567-574 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 575-739 <OBJECTS_GENERATION>: 73 blocks, 9 `if`
>   ... more ...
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
>   622 create_object GOLD
>   624 create_object STONE
>   626 create_object 有好果子吃
>   628 create_object 有好果子吃
>   630 create_object GOLD
>   632 create_object GOLD
>   634 create_object GOLD
>   636 create_object STONE
>   638 create_object STONE
>   640 create_object STONE
>   644 create_object 看看鸟
>   647 create_object 家禽甲 for every player
>   648 create_object 家禽甲 for every player
>   649 create_object 家禽甲 for every player
>   650 create_object 家禽甲
>   651 create_object 家禽甲
>   652 create_object 家禽乙
>   653 create_object 家禽乙
>   654 create_object 家禽乙
>   655 create_object 家禽丙
>   656 create_object 家禽丙
>   657 create_object 牲畜甲 for every player
>   658 create_object 牲畜甲 for every player
>   659 create_object 牲畜甲
>   660 create_object 牲畜甲
>   661 create_object 牲畜乙 for every player
>   662 create_object 牲畜乙 for every player
>   663 create_object 牲畜乙
>   664 create_object 牲畜乙
>   665 create_object 牲畜丙
>   666 create_object 牲畜丙
>   667 create_object 牲畜丙
>   670 create_object 野兽甲
>   ... more ...
>
> Names that exist: 亲马, 牛子, 草泥马, 兔崽子, 唧唧, 吃牛牛, 林间森林装饰 = 110, 主题森林装饰 = 21, 层林尽染, 吃草泥马, 群居野马, 大楚兴, 吃兔, 吃鸡, 小块地情趣物品 = 710, 大块地情趣物品 = 859.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_scaling_to_map_size` makes the number grow with the map.

After line 641:
```rms
/* 盗图狗IOOOOG最新盗图成果 */
if 解放生产力
create_object RELIC
{
start_random
percent_chance 40    number_of_objects            2
percent_chance 30    number_of_objects            3
percent_chance 20    number_of_objects            4
percent_chance 10    number_of_objects            5
end_random
set_gaia_object_only
set_scaling_to_map_size
}
endif

create_object RELIC { number_of_objects 2 set_gaia_object_only set_scaling_to_player_number }
create_object RELIC { number_of_objects 1 set_gaia_object_only set_scaling_to_player_number terrain_to_place_on 小块空地 }
create_object RELIC { number_of_objects 1 set_gaia_object_only set_scaling_to_map_size terrain_to_place_on 小块空地 }
```

---

### 481

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: It is flat as a table. Add hills.
>
> The script has 43,518 characters in 1,331 lines. What stands where:
> 1-81 before the first section: 0 blocks, 2 `if`
> 82-101 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 102-212 <LAND_GENERATION>: 4 blocks, 1 `if`
> 213-216 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 217-470 <TERRAIN_GENERATION>: 29 blocks, 0 `if`
> 471-1331 <OBJECTS_GENERATION>: 18 blocks, 5 `if`
>
> Names that exist: ELEVATION_TERRAIN = 100, AESTHETICS, EMPIRE_WARS_STONE_MINERS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_EDGE_DISTANCE = 2, RELIC_TYPE_UNRESTRICTED, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 0, LUREABLE_DISTANCE = 10, LUREABLE_GROUPS = 1, HUNTABLE_DISTANCE = 10, HUNTABLE_GROUPS = 1, HUNTABLE_COUNT = 3, HERDABLE_GROUPS = 0, HERDABLE_STARTING_COUNT_SIX.
>
> Actor areas that are taken: 8000 (PAGODA_A), 1000 (FORAGE_BUSH), 11000 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1040 (HUNTABLE_SMALL_B), 1045 (HUNTABLE_B), 1060 (FURBEARER_B), 1061 (FURBEARER_B), 8001 (SKELETON), 8002 (GRAVE), 8003 (RUGS), 8004 (PLANT_SHRUB).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 211:
```rms
<ELEVATION_GENERATION>
  create_elevation 7
  {
    base_terrain ELEVATION_TERRAIN
    number_of_clumps 64
    number_of_tiles 1000000

    if MAPSIZE_MINI
      spacing 2
    elseif MAPSIZE_TINY
      spacing 3
    elseif MAPSIZE_SMALL
      spacing 4
    elseif MAPSIZE_MEDIUM
      spacing 4
    elseif MAPSIZE_NORMAL
      spacing 5
    elseif MAPSIZE_LARGE
      spacing 5
    elseif MAPSIZE_HUGE
      spacing 5
    elseif MAPSIZE_GIANT
      spacing 5
    elseif MAPSIZE_MASSIVE
      spacing 6
    elseif MAPSIZE_ENORMOUS
      spacing 6
    elseif MAPSIZE_COLOSSAL
      spacing 6
    elseif MAPSIZE_INCREDIBLE
      spacing 7
    elseif MAPSIZE_MONSTROUS
      spacing 8
    elseif MAPSIZE_LUDICROUS
      spacing 8
    endif
  }
```

---

### 482

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Give the map cliffs.
>
> The script has 15,369 characters in 765 lines. What stands where:
> 1-7 before the first section: 0 blocks, 0 `if`
> 8-11 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 12-66 <LAND_GENERATION>: 4 blocks, 0 `if`
> 67-204 <TERRAIN_GENERATION>: 14 blocks, 0 `if`
> 205-740 <OBJECTS_GENERATION>: 27 blocks, 16 `if`
> 741-752 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 753-765 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: FROZEN_MAP.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 750:
```rms
<CLIFF_GENERATION>

min_number_of_cliffs 3
max_number_of_cliffs 5
min_length_of_cliff  4
max_length_of_cliff  8
cliff_curliness      10
min_distance_cliffs  3
```

---

### 483

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add relics, please.
>
> The script has 27,246 characters in 545 lines. What stands where:
> 1-97 before the first section: 0 blocks, 3 `if`
> 98-128 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 129-185 <LAND_GENERATION>: 1 blocks, 0 `if`
> 186-196 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 197-206 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 207-300 <TERRAIN_GENERATION>: 7 blocks, 1 `if`
> 301-324 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 325-545 <OBJECTS_GENERATION>: 22 blocks, 1 `if`
>   327-331 create_object TOWN_CENTER for every player
>   333-338 create_object VILLAGER for every player
>   340-345 create_object SCOUT for every player
>   347-358 create_object STONE for every player
>   360-372 create_object GOLD for every player
>   374-382 create_object ROCK_1
>   384-394 create_object GOLD
>   396-406 create_object STONE
>   408-418 create_object STRAGGLER for every player
>   420-424 create_object_group HERDABLES
>   425-435 create_object HERDABLES for every player
>   437-448 create_object KERICEK for every player
>   450-455 create_object MELKARYBA
>   456-461 create_object FISH_A
>   462-467 create_object FISH_B
>   469-479 create_object HUNTABLE
>   481-490 create_object LURABLE_A for every player
>   491-500 create_object LURABLE_B for every player
>   502-509 create_object PREDATOR_A
>   510-517 create_object PREDATOR_B
>   519-523 create_object BIRDS_A
>   524-528 create_object BIRDS_B
>   531-545 if REGICIDE: KING, CASTLE
>
> Names that exist: HERDABLES, ROCK_1 = 623, LENGTH = 80, PH_EXTENDEDSEASONS, PH_ASIAN_B, PH_ASIAN, PH_AFRICAN_E, PH_AFRICAN_B, PH_TROPHICALEAST, PH_TROPHICALSOUTH, PH_FROZEN, PH_AUTUMN_B, PH_AUTUMN, PH_AFRICAN, PH_DESERT, PH_MEDISOUTH.
>
> Actor areas that are taken: 69 (ROCK_1).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 406:
```rms
/* Relic Placement */
create_object RELIC
{
  number_of_objects           2    /* Number of RELIC per-player */
  set_gaia_object_only            /* Required for gaia objects placed per-player */
  set_place_for_every_player          /* Places RELIC for each player land */
  min_distance_to_players       16    /* Minimum distance of RELIC generation from land origin */
  max_distance_to_players       32    /* Maximum distance of RELIC generation from land origin */
  temp_min_distance_group_placement   20    /* Avoid placement of this create_object type within 20 tiles */
  avoid_forest_zone           2    /* Avoid FOREST tile to prevent trapped RELIC */
  enable_tile_shuffling            /* Increases randomness of object positions */
}
```

---

### 484

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add patches of other ground.
>
> The script has 16,403 characters in 795 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-28 <LAND_GENERATION>: 1 blocks, 0 `if`
> 29-58 <TERRAIN_GENERATION>: 2 blocks, 0 `if`
>   30-39 create_terrain PINE_FOREST
>   40-49 create_terrain PINE_FOREST
>   50-53 dice: SPOTS, NO_SPOTS
>   55 #define STANDARD_RESOURCES #define TEAM_RANDOM
> 59-795 <OBJECTS_GENERATION>: 20 blocks, 29 `if`
>
> Names that exist: NO_SPOTS, SPOTS, SNOWPINE__, PINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`. `set_avoid_player_start_areas` keeps it away from the towns.

After line 54:
```rms
if SPOTS
create_terrain DIRT_SNOW
{
     base_terrain ICE
     land_percent 8
     number_of_clumps 50
     spacing_to_other_terrain_types 3
     set_avoid_player_start_areas
     set_scale_by_groups
}
elseif NO_SPOTS
endif
```

---

### 485

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: With infinite resources nobody needs the part with gold. Take it away there, but only there.
>
> The script has 91,830 characters in 5,091 lines. What stands where:
> 1-25 before the first section: 0 blocks, 1 `if`
> 26-74 <PLAYER_SETUP>: 0 blocks, 3 `if`
> 75-4532 <LAND_GENERATION>: 321 blocks, 2 `if`
> 4533-4891 <TERRAIN_GENERATION>: 35 blocks, 1 `if`
> 4892-5085 <OBJECTS_GENERATION>: 2 blocks, 3 `if`
>   4894 #define GNR_NORMALTC
>   4895 #define GNR_STARTVILLS_TRIPLE
>   4896 #define GNR_CLASSICSCOUT
>   4898 #define GNR_REGICIDECLASSIC
>   4899 #define GNR_6KER
>   4901 #define GNR_STARTINGGOLD
>   4903 #define GNR_STARTGOLD744CL
>   4904 #define GNR_SPLITSTARTGOLDS
>   4906 #define GNR_STARTINGSTONE
>   4907 #define GNR_STARTSTONE54CL
>   4909 #define GNR_GIVEHERD_A
>   4910 #define GNR_GIVEHERD_B
>   4912 #define GNR_HERD4CLASSIC_A
>   4913 #define GNR_HERD22CLASSIC_B
>   4915 #define GNR_GIVEHUNT
>   4917 #define GNR_HUNT4MODERN
>   4919 #define GNR_GIVELURES
>   4920 #define GNR_CLASSICLURES
>   4921 #define GNR_CLASSICPRED
>   4923 #define GNR_HOMESTRAGGLE
>   4924 #define GNR_NORMALBIRDS
>   4926-4935 if LUDIKRIS_MAP / else
>   4937 #define GNR_GIVERELICS
>   4938 #define GNR_RELICMODERN_PERPL
>   4940 #include_drs GeneratingObjects.inc
>   4942-4952 create_object HOUSE for every player
>   4954-5013 if MICHI_SPMARKETS: MARKET
>   5017-5045 create_object GOLD for every player
>   5049-5082 if INFINITE_RESOURCES / else: STONE
> 5086-5090 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 5091-5091 <CONNECTION_GENERATION>: 0 blocks, 0 `if`
>
> Names that exist: SPECIAL_MARKET = 1646, GNR_RELICMODERN_PERPL, GNR_GIVERELICS, GNR_FARSORIG_TYPE1, GNR_FARGORIG_TYPE1, GNR_FARSORIG_GIVE, GNR_FARGORIG_GIVE, GNR_NORMALBIRDS, GNR_HOMESTRAGGLE, GNR_CLASSICPRED, GNR_CLASSICLURES, GNR_GIVELURES, GNR_HUNT4MODERN, GNR_GIVEHUNT, GNR_HERD22CLASSIC_B, GNR_HERD4CLASSIC_A.
>
> Lines 5017 to 5045:
> ```rms
> create_object GOLD
> {
>   number_of_objects       4
>   group_placement_radius     3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    24
>   max_distance_to_players    42
>   find_closest
>   avoid_actor_area 6163
>   min_distance_group_placement  3
>   max_distance_to_other_zones  3
>   avoid_forest_zone 1
> if EMPIRE_WARS
>   avoid_actor_area 171
>   avoid_actor_area 40
>   avoid_actor_area 94
>   avoid_actor_area 8
>   avoid_actor_area 9
>   avoid_actor_area 99
>   avoid_actor_area 80 /* blacksmith */
>   avoid_actor_area 51
> else
>   avoid_actor_area 14 /* kericek */
>   avoid_actor_area 12
> endif
>
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** There is no word for "not", so the first half after `if INFINITE_RESOURCES` stays empty, and `else` serves every other game. They stay as they were. `set_place_for_every_player` gives the same to each player.

Instead of lines 5017 to 5045:
```rms
if INFINITE_RESOURCES
else

create_object GOLD
{
  number_of_objects       4
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    24
  max_distance_to_players    42
  find_closest
  avoid_actor_area 6163
  min_distance_group_placement  3
  max_distance_to_other_zones  3
  avoid_forest_zone 1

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

### 486

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Dress the map up a little.
>
> The script has 8,281 characters in 425 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-31 <LAND_GENERATION>: 2 blocks, 0 `if`
> 32-425 <OBJECTS_GENERATION>: 24 blocks, 4 `if`
>   33-39 create_object TOWN_CENTER for every player
>   41-46 create_object VILLAGER for every player
>   48-54 create_object SCOUT for every player
>   55-77 if REGICIDE: VILLAGER, KING, CASTLE
>   79-83 dice: RELICCOOL, RELICFEW, RELICBAD
>   85-115 create_object RELIC
>   119-128 create_object SHEEP for every player
>   130-139 create_object SHEEP for every player
>   141-150 create_object SHEEP for every player
>   152-161 create_object DEER for every player
>   163-172 create_object BOAR for every player
>   174-183 create_object BOAR for every player
>   186-197 create_object GOLD for every player
>   200-211 create_object GOLD for every player
>   214-226 create_object GOLD for every player
>   229-240 create_object STONE for every player
>   243-255 create_object STONE for every player
>   258-268 create_object FORAGE for every player
>   269-281 if LARGE_MAP: FORAGE
>   283-295 if HUGE_MAP: FORAGE
>   297-309 if GIGANTIC_MAP: FORAGE
>   311-319 create_object WOLF for every player
>   321-331 create_object WOLF
>   333-341 create_object TREE_I for every player
>   342-350 create_object TREE_I for every player
>   352-371 create_object TREE_I
>   373-392 create_object TREE_I
>   394-403 create_object TREE_I
>   404-407 dice: SCARY, NOT_THAT_SCARY
>   409-413 dice: SIXTEEN_OBJ, TWENTY_OBJ, TWENTYFOUR_OBJ
>   416 #const STORMY_DOG 862
>   417-425 create_object STORMY_DOG
>
> Names that exist: TWENTYFOUR_OBJ, TWENTY_OBJ, SIXTEEN_OBJ, NOT_THAT_SCARY, SCARY, STORMY_DOG = 862, RELICBAD, RELICFEW, RELICCOOL, GHOST_FOREST.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_scaling_to_map_size` makes the number grow with the map.

After line 414:
```rms
if SCARY

create_object SKELETON
{
if SIXTEEN_OBJ
  number_of_objects 24
elseif TWENTY_OBJ
  number_of_objects 30
elseif TWENTYFOUR_OBJ
  number_of_objects 36
endif

  set_gaia_object_only
  set_scaling_to_map_size
  terrain_to_place_on GRASS
  min_distance_to_players 10
  min_distance_group_placement 10
  max_distance_group_placement 20
}

create_object SKELETON
{
if SIXTEEN_OBJ
  number_of_objects 24
elseif TWENTY_OBJ
  number_of_objects 30
elseif TWENTYFOUR_OBJ
  number_of_objects 36
endif

  set_gaia_object_only
  set_scaling_to_map_size
  terrain_to_place_on GRASS
  min_distance_to_players 10
  min_distance_group_placement 10
  max_distance_group_placement 20
}
elseif NOT_THAT_SCARY
endif
```

---

### 487

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make the map fit for Regicide too.
>
> The script has 41,781 characters in 1,416 lines. What stands where:
> 1-668 before the first section: 0 blocks, 44 `if`
> 669-704 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 705-838 <LAND_GENERATION>: 14 blocks, 0 `if`
> 839-843 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 844-998 <TERRAIN_GENERATION>: 16 blocks, 1 `if`
> 999-1070 <CONNECTION_GENERATION>: 2 blocks, 0 `if`
> 1071-1416 <OBJECTS_GENERATION>: 24 blocks, 1 `if`
>   1076-1083 create_object VILLAGER for every player
>   1085-1111 if SINGLE_PLAYER_VERSION / else: TRANSPORT_SHIP, FISHING_SHIP
>   1114-1138 create_object RELIC
>   1142-1156 create_object BERRY_TYPE
>   1159-1173 create_object GOLD
>   1176-1191 create_object GOLD
>   1194-1210 create_object GOLD
>   1213-1227 create_object STONE
>   1230-1245 create_object STONE
>   1248-1259 create_object SHEEP_TYPE
>   1261-1272 create_object SHEEP_TYPE
>   1275-1286 create_object DEER_TYPE
>   1288-1297 create_object BOAR_TYPE
>   1301-1312 create_object BERRY_TYPE
>   1314-1334 create_object GOLD
>   1336-1355 create_object STONE
>   1360-1364 create_object PRIMARY_STRAGGLER_TREE_TYPE
>   1365-1369 create_object SECONDARY_STRAGGLER_TREE_TYPE
>   1370-1374 create_object TERTIARY_STRAGGLER_TREE_TYPE
>   1376-1380 create_object PRIMARY_STRAGGLER_TREE_TYPE
>   1383-1388 create_object SHORE_FISH_TYPE
>   1389-1396 create_object DEEP_FISH_TYPE
>   1397-1403 create_object FISH_TYPE
>   1404-1410 create_object SECONDARY_FISH_TYPE
>   1413-1416 create_object BIRD_TYPE
>
> Names that exist: BEACH_ICY = 37, DEEP_FISH_TYPE = 451, SHORE_FISH_TYPE = 69, SECONDARY_FISH_TYPE = 455, FISH_TYPE = 458, BIRD_TYPE = 816, DEER_TYPE = 65, BOAR_TYPE = 48, SHEEP_IS_COW, SHEEP_TYPE = 594, BERRY_TYPE = 59, SAVANNAH_ANIMALS, TROPICAL_ANIMALS, ASIAN_JUNGLE, TEMPERATE_JUNGLE, JUNGLE_ANIMALS.
>
> Actor areas that are taken: 101 (BERRY_TYPE), 102 (GOLD), 103 (GOLD), 104 (GOLD), 105 (STONE), 106 (STONE).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** All of it stands in `if REGICIDE`, so every other game stays as it was. `set_place_for_every_player` gives the same to each player.

After line 1074:
```rms
if REGICIDE
  create_object KING {
    set_place_for_every_player
    max_distance_to_players 3
    set_circular_placement
    find_closest
    force_placement
    ignore_terrain_restrictions
  }
endif
```

---

### 488

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make sure that the players can reach each other.
>
> The script has 58,561 characters in 1,728 lines. What stands where:
> 1-101 before the first section: 0 blocks, 2 `if`
> 102-131 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 132-458 <LAND_GENERATION>: 3 blocks, 11 `if`
> 459-488 <ELEVATION_GENERATION>: 3 blocks, 0 `if`
> 489-492 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 493-921 <TERRAIN_GENERATION>: 118 blocks, 0 `if`
> 922-1728 <OBJECTS_GENERATION>: 20 blocks, 4 `if`
>
> Names that exist: SPAWN_TERRAIN = 0, AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_TYPE_UNRESTRICTED, RELIC_SPACING = 12, RELIC_DISTANCE = 0, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 0, HUNTABLE_SMALL_PLACEMENT_ID = 10205, HUNTABLE_SMALL_TIGHT_GROUPING, HUNTABLE_SMALL_GROUPS = 1, HUNTABLE_SMALL_COUNT = 6, HUNTABLE_GROUPS = 1, HUNTABLE_COUNT = 3, HERDABLE_STARTING_COUNT_FOUR.
>
> Actor areas that are taken: 7000 (PLACEHOLDER_GENERIC), 8000 (ROCK_A), 1000 (FORAGE_BUSH), 11000 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1035 (HERDABLE_B), 1045 (HUNTABLE_B), 1046 (HUNTABLE_B), 1050 (LUREABLE_B), 1060 (FURBEARER_B).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 920:
```rms
<CONNECTION_GENERATION>
  create_connect_land_zones 10 20
  {
    replace_terrain WATER_SHALLOW SHALLOWS
    replace_terrain WATER_MEDIUM SHALLOWS
    replace_terrain WATER_DEEP SHALLOWS

    terrain_cost SPAWN_TERRAIN 1
    terrain_cost WATER_SHALLOW 2
    terrain_cost WATER_MEDIUM 3
    terrain_cost WATER_DEEP 4

    terrain_size WATER_SHALLOW 2 0
    terrain_size WATER_MEDIUM 2 0
    terrain_size WATER_DEEP 2 0
  }
```

---

### 489

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make the ground prettier with small things.
>
> The script has 22,377 characters in 1,042 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-30 <LAND_GENERATION>: 1 blocks, 0 `if`
> 31-121 <TERRAIN_GENERATION>: 4 blocks, 1 `if`
> 122-125 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 126-959 <OBJECTS_GENERATION>: 27 blocks, 29 `if`
>   126 #define TCMODE
>   127-133 create_object TOWN_CENTER for every player
>   133 #define INGENTING #define NORMALVILLS
>   134-139 create_object VILLAGER for every player
>   140-159 if MEMORIES / CAMEL_ANIMAL: LEGIONARY, CAMEL_
>   160 #define NIC
>   161-165 dice: JUSTONE, JUSTTWO, JUSTTHREE
>   166 #define HOVINKO
>   170-177 create_object SHIPWRECK2
>   179-186 create_object SEA_ROCKS_2
>   188-204 create_object SEA_ROCKS_1
>   206-211 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE, AVIAN_SQUAD_FOUR
>   213 #const STORMY_DOG 862
>   214-238 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / AVIAN_SQUAD_FOUR: HAWK, MACAW, STORMY_DOG
>   240-246 create_object DORADO
>   247-253 create_object TUNA
>   254-260 create_object SNAPPER
>   261-278 dice: 2 chances
>   280-286 create_object SHORE_FISH
>   287-293 dice: CAPTAINFINGRAND, CAPTAINFINGOOD, CAPTAINFINDECENT, CAPTAINFINBAD, CAPTAINFINOUCH
>   295-313 create_object DORADO
>   314-332 create_object TUNA
>   333-351 create_object SNAPPER
>   352-393 dice: 2 chances
>   395-401 create_object SHORE_FISH
>   402-407 create_object RELIC
>   408-411 dice: AMERICANSTYLE, EUROPEANSTYLE
>   413-421 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE and 1 more
>   423-425 if SPLITNOMAD / STANDARD_RESOURCES
>   427-442 if DEATH_MATCH / else
>   444-446 if SPLITNOMAD / STANDARD_RESOURCES
>   448 set_loose_grouping
>   449 set_gaia_object_only
>   450 set_place_for_every_player
>   451 min_distance_to_players 10
>   452 max_distance_to_players 22
>   453 }
>   454-477 if DEATH_MATCH / else
>   479-481 if SPLITNOMAD / STANDARD_RESOURCES
>   483-497 if DEATH_MATCH / else
>   499-501 if SPLITNOMAD / STANDARD_RESOURCES
>   503-517 if DEATH_MATCH / else
>   519-521 if SPLITNOMAD / STANDARD_RESOURCES
>   523-535 if DEATH_MATCH / else
>   537-539 if SPLITNOMAD / STANDARD_RESOURCES
>   ... more ...
> 960-1042 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: PINE__, FOREST__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 205:
```rms
create_object ROCK
{
  number_of_objects 100
if TINY_MAP
  number_of_objects 35
elseif SMALL_MAP
  number_of_objects 45
elseif MEDIUM_MAP
      number_of_objects 55
endif

  set_gaia_object_only
  terrain_to_place_on GRASS3
  min_distance_to_players 10
start_random
percent_chance 50
  temp_min_distance_group_placement 1
percent_chance 50
  temp_min_distance_group_placement 0
end_random

  max_distance_group_placement 20
}
```

---

### 490

> **They ask:** Add relics, please. I think of this: relic: 5, at least 20 tiles from the players.
>
> > *[Map of 6,246 characters, whole in the lesson itself.]*

**Vitruvius:** After the block `create_object STONE`, put this in:

```rms
create_object RELIC
{
number_of_objects 5
temp_min_distance_group_placement 25
min_distance_to_players 20
min_distance_group_placement 8
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart. I have read it, not played it.

---

### 491

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add woods. I think of this: hill forest, 100 percent in 512 clumps.
>
> The script has 35,343 characters in 768 lines. What stands where:
> 1-76 before the first section: 0 blocks, 2 `if`
> 77-93 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 94-228 <LAND_GENERATION>: 57 blocks, 2 `if`
> 229-238 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 239-242 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 243-436 <TERRAIN_GENERATION>: 19 blocks, 0 `if`
>   244 #include_drs includes/colour.inc
>   245 color_correction COLOUR_MOOD
>   248-255 create_terrain BASE_TERRAIN
>   257-265 create_terrain HILL_TERRAIN
>   267-275 create_terrain HILL_FOREST
>   277-288 create_terrain BASE_FOREST
>   290-302 create_terrain BLOCK_TERRAIN
>   304-313 create_terrain BASE_TERRAIN_VARIATION_A
>   315-324 create_terrain BASE_TERRAIN_VARIATION_B
>   326-333 create_terrain BASE_BLEND_A
>   335-343 create_terrain BASE_BLEND_B
>   345-352 create_terrain BASE_BLEND_C
>   354-361 create_terrain BASE_BLEND_D
>   363-370 create_terrain BASE_BLEND_A
>   372-380 create_terrain BASE_BLEND_B
>   382-389 create_terrain BASE_BLEND_C
>   391-398 create_terrain BASE_BLEND_D
>   400-408 create_terrain BASE_BLEND_B
>   410-417 create_terrain BASE_BLEND_C
>   419-426 create_terrain BASE_BLEND_D
>   428-435 create_terrain HILL_TERRAIN
> 437-453 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 454-768 <OBJECTS_GENERATION>: 12 blocks, 6 `if`
>
> Names that exist: HILL_TERRAIN = 76, HILL_FOREST = 19, AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_TYPE_UNRESTRICTED, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 0, HUNTABLE_SMALL_PLACEMENT_ID = 10205, HUNTABLE_SMALL_TIGHT_GROUPING, HUNTABLE_SMALL_GROUPS = 1, HUNTABLE_SMALL_COUNT = 8, HERDABLE_STARTING_COUNT_FOUR, STONE_SECONDARY, STONE_SECONDARY_CAA_B = 7001, STONE_SECONDARY_CAA_A = 7000.
>
> Actor areas that are taken: 7000 (ROCK_A), 7001 (PLACEHOLDER_GENERIC), 1500 (RELIC).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

After line 246:
```rms
  create_terrain HILL_FOREST
  {
    base_terrain HILL_TERRAIN
    land_percent 100
    number_of_clumps 512
    set_scale_by_groups
    height_limits 4 5
  }
```

---

### 492

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add the connections between the lands.
>
> The script has 15,131 characters in 760 lines. What stands where:
> 1-7 before the first section: 0 blocks, 0 `if`
> 8-11 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 12-66 <LAND_GENERATION>: 4 blocks, 0 `if`
> 67-204 <TERRAIN_GENERATION>: 14 blocks, 0 `if`
> 205-740 <OBJECTS_GENERATION>: 27 blocks, 16 `if`
> 741-750 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 751-760 <CLIFF_GENERATION>: 0 blocks, 0 `if`
>
> Names that exist: FROZEN_MAP.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 760:
```rms
<CONNECTION_GENERATION>
create_connect_all_players_land
{
  replace_terrain WATER         ICE
  replace_terrain MED_WATER     ICE
  replace_terrain DEEP_WATER    ICE
  terrain_cost    WATER         5
  terrain_cost    MED_WATER     7
  terrain_cost    DEEP_WATER    15
  terrain_size    WATER         2       1
  terrain_size    DEEP_WATER    2       1
  terrain_size    MED_WATER     2       1
}
```

---

[Next page](grow_v1_24.md)
