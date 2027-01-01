# For the next class: a finished map grows, piece by piece, page 2 of 34

### 22

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The players have too little gold or stone at home. Help them, all alike. I think of this: gold: 4 for every player, at least 16 tiles from the players; gold: 4 for every player, at least 18 tiles from the players.
>
> The script has 186,675 characters in 11,932 lines. What stands where:
> 1-43 before the first section: 0 blocks, 0 `if`
> 44-87 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 88-11119 <LAND_GENERATION>: 1574 blocks, 0 `if`
> 11120-11128 <ELEVATION_GENERATION>: 5 blocks, 0 `if`
> 11129-11283 <TERRAIN_GENERATION>: 138 blocks, 0 `if`
> 11284-11294 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 11295-11932 <OBJECTS_GENERATION>: 36 blocks, 12 `if`
>   ... more ...
>     11663 actor_area_to_place_in 11
>     11664 place_on_forest_zone
>     11665 actor_area 2
>     11666 actor_area_radius 0
>     11667 avoid_actor_area 2
>     11668 }
>     11669-11671 if EQUALITY_B / else: LUMBERJACK_MALE, LUMBERJACK_FEMALE
>     11672 {
>     11673 set_place_for_every_player
>     11674 actor_area_to_place_in 11
>     11675 place_on_forest_zone
>     11676 actor_area 2
>     11677 actor_area_radius 0
>     11678 avoid_actor_area 2
>     11679 }
>     11680-11682 if EQUALITY_C / else: LUMBERJACK_MALE, LUMBERJACK_FEMALE
>     11683 {
>     11684 set_place_for_every_player
>     11685 actor_area_to_place_in 11
>     11686 place_on_forest_zone
>     11687 actor_area 2
>     11688 actor_area_radius 0
>     11689 avoid_actor_area 2
>     11690 min_distance_group_placement 3
>     11691 }
>     11693-11708 create_object HOUSE for every player
>   11709 endif of EW_DARK
>   11711-11722 if EW_DARK / else: DLC_PIG
>   11724-11727 dice: FRONT_FORAGE, FRONT_GOLD
>   11730-11746 create_object FORAGE for every player
>   11750-11758 create_object DLC_DEADTREE for every player
>   11760-11769 create_object DLC_DEADTREE for every player
>   11771-11797 create_object RELIC
>   11799-11809 create_object DEER
>   11811-11823 create_object ONGRID_PLACEHOLDER
>   11826-11855 create_object GOLD
>   11857-11866 create_object WOLF
>   11869-11879 create_object DLC_DEADTREE
>   11880-11891 create_object DLC_AFRICANBUSH
>   11892-11903 create_object DLC_AFRICANBUSH
>   11904-11914 create_object OAKTREE
>   11917-11920 create_object FALCON
>   11921-11924 create_object HAWK
>   11925-11928 create_object DLC_VULTURE
>   11929-11932 create_object DLC_STORK
>
> Names that exist: FRONT_GOLD, FRONT_FORAGE, EQUALITY_C, EQUALITY_B, EQUALITY_A, GRASS_PATCH_GREEN = 301, EW_DEFAULT, EW_POST, EW_IMPERIAL, EW_CASTLE, EW_FEUDAL, EW_DARK, EW_REVEALER = 851, LUMBERJACK_MALE = 123, LUMBERJACK_FEMALE = 218, LAZY_VILLAGER = 1285.
>
> Actor areas that are taken: 6007 (PH_NEUTRAL_OFF), 6010 (PH_NEUTRAL_OFF), 6013 (PH_NEUTRAL_OFF), 6022 (PH_NEUTRAL_OFF), 6040 (PH_NEUTRAL_OFF), 5100 (PH_NEUTRAL_OFF), 5101 (PH_NEUTRAL_OFF), 5103 (PH_NEUTRAL_OFF), 5104 (PH_NEUTRAL_OFF), 20 (PH_NEUTRAL_OFF), 1113 (HERDABLE_A), 21 (HERDABLE_B), 30 (BOAR), 2 (PH_PLAYER_OFF), 11 (S_STRAGGLER), 1300 (HOUSE).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

After line 11747:
```rms
/* near gold */
create_object GOLD {
  number_of_objects 7
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 11
  max_distance_to_players 14
  set_circular_placement
  min_distance_group_placement 4
  avoid_forest_zone 3
  actor_area 87
  actor_area_radius 7
  if FRONT_GOLD  find_closest_to_map_center
  else avoid_actor_area 7016
  endif
}

/* medium gold */
create_object GOLD {
  number_of_objects 4
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 16
  max_distance_to_players 20
  set_circular_placement
  min_distance_group_placement 4
  max_distance_to_other_zones 4
  avoid_forest_zone 3
  avoid_actor_area 87
  actor_area 88
  actor_area_radius 9
  find_closest_to_map_center
  avoid_actor_area 7016
}

/* far gold */
create_object GOLD {
  number_of_objects 4
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 18
  max_distance_to_players 24
  set_circular_placement
  min_distance_group_placement 4
  max_distance_to_other_zones 4
  avoid_forest_zone 3
  avoid_actor_area 87
  avoid_actor_area 88
  find_closest_to_map_edge
}
```

---

### 23

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: On Medium it is right, but it does not change with the size of the map. Mend that.
>
> The script has 198,494 characters in 6,972 lines. What stands where:
> 1-1930 before the first section: 0 blocks, 75 `if`
> 1931-2246 <PLAYER_SETUP>: 0 blocks, 7 `if`
> 2247-2278 <LAND_GENERATION>: 1 blocks, 0 `if`
> 2279-2338 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 2339-2367 <CLIFF_GENERATION>: 0 blocks, 1 `if`
>   2340-2366 if KING_OT_HILL / CAPTURE_THE_RELIC / else
> 2368-3007 <TERRAIN_GENERATION>: 62 blocks, 2 `if`
> 3008-6972 <OBJECTS_GENERATION>: 147 blocks, 60 `if`
>
> Names that exist: ENABLE_CLIFFS, THEME_AFRICAN, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF.
>
> Actor areas that are taken: 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1300 (HOUSE), 1310 (BARRACKS), 1320 (BLACKSMITH), 500 (BOULDER_A), 501 (TREE_ACACIA), 502 (PH_GENERIC_ON), 503 (PH_GENERIC_ON), 504 (ROCK_B), 505 (PH_GENERIC_ON), 101 (RELIC).
>
> Lines 2340 to 2366:
> ```rms
> if KING_OT_HILL
>     min_number_of_cliffs 0
>     max_number_of_cliffs 0
> elseif CAPTURE_THE_RELIC
>     min_number_of_cliffs 0
>     max_number_of_cliffs 0
> else
> if THEME_AFRICAN
>       cliff_type CT_DESERT
> elseif THEME_EASTERN
>       cliff_type CT_DESERT
> endif
>
> if ENABLE_CLIFFS
>         min_number_of_cliffs 5734
>         max_number_of_cliffs 5734
>
>       min_length_of_cliff 1
>       max_length_of_cliff 4
>       cliff_curliness 80
>       min_distance_cliffs 0
> else
>       min_number_of_cliffs 0
>       max_number_of_cliffs 0
> endif
>
> endif
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 2340 to 2366:
```rms
  if KING_OT_HILL
    min_number_of_cliffs 0
    max_number_of_cliffs 0
  elseif CAPTURE_THE_RELIC
    min_number_of_cliffs 0
    max_number_of_cliffs 0
  else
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
  endif
```

---

### 24

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make fishing worth the boats.
>
> The script has 35,576 characters in 751 lines. What stands where:
> 40-502 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 503-512 <LAND_GENERATION>: 5 blocks, 0 `if`
> 513-531 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 532-566 <TERRAIN_GENERATION>: 12 blocks, 1 `if`
> 567-574 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 575-751 <OBJECTS_GENERATION>: 70 blocks, 10 `if`
>   577 create_object TOWN_CENTER for every player
>   578 create_object VILLAGER for every player
>   579 create_object SCOUT for every player
>   581-585 if REGICIDE: VILLAGER, KING, CASTLE
>   588 create_object DORADO
>   589 create_object MARLIN1
>   590 create_object GREAT_FISH_MARLIN
>   591 create_object SNAPPER
>   592 create_object FISH
>   596-597 create_object 有好果子吃 for every player
>   599-600 create_object GOLD for every player
>   602-603 create_object STONE for every player
>   605-606 create_object 有好果子吃 for every player
>   608-609 create_object GOLD for every player
>   611-612 create_object STONE for every player
>   614 create_object 有好果子吃
>   616 create_object GOLD
>   618 create_object STONE
>   620 create_object 有好果子吃
>   622 create_object 有好果子吃
>   624 create_object GOLD
>   626 create_object GOLD
>   628 create_object GOLD
>   630 create_object STONE
>   632 create_object STONE
>   634 create_object STONE
>   637-649 if 解放生产力: RELIC
>   651 create_object RELIC
>   652 create_object RELIC
>   653 create_object RELIC
>   656 create_object 看看鸟
>   659 create_object 家禽甲 for every player
>   660 create_object 家禽甲 for every player
>   661 create_object 家禽甲 for every player
>   662 create_object 家禽甲
>   663 create_object 家禽甲
>   664 create_object 家禽乙
>   665 create_object 家禽乙
>   666 create_object 家禽乙
>   667 create_object 家禽丙
>   668 create_object 家禽丙
>   669 create_object 牲畜甲 for every player
>   670 create_object 牲畜甲 for every player
>   671 create_object 牲畜甲
>   672 create_object 牲畜甲
>   ... more ...
>
> Names that exist: 亲马, 牛子, 草泥马, 兔崽子, 唧唧, 吃牛牛, 林间森林装饰 = 110, 主题森林装饰 = 21, 层林尽染, 吃草泥马, 群居野马, 大楚兴, 吃兔, 吃鸡, 小块地情趣物品 = 710, 大块地情趣物品 = 859.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_scaling_to_map_size` makes the number grow with the map.

After line 587:
```rms
create_object     SHORE_FISH { resource_delta rnd(-99,400) number_of_objects 1 set_scaling_to_map_size set_gaia_object_only max_distance_to_other_zones 0 }
create_object     SHORE_FISH { resource_delta rnd(-99,1900) number_of_objects 2 set_scaling_to_map_size set_gaia_object_only max_distance_to_other_zones 0 }
create_object     SHORE_FISH { resource_delta rnd(-99,2400) number_of_objects 3 set_scaling_to_map_size set_gaia_object_only max_distance_to_other_zones 0 }
create_object     SHORE_FISH { resource_delta rnd(-99,4900) number_of_objects 2 set_scaling_to_map_size set_gaia_object_only max_distance_to_other_zones 0 }
create_object     DLC_BOXTURTLE { resource_delta rnd(-99,9900) number_of_objects 2 set_scaling_to_map_size set_gaia_object_only max_distance_to_other_zones 0 }
create_object     SALMON { number_of_objects 1 resource_delta rnd(-99,2333) set_scaling_to_map_size set_gaia_object_only max_distance_to_other_zones 2 }
```

---

### 25

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: It is flat as a table. Add hills.
>
> The script has 14,946 characters in 728 lines. What stands where:
> 2-8 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 9-42 <LAND_GENERATION>: 2 blocks, 0 `if`
> 43-66 <TERRAIN_GENERATION>: 2 blocks, 1 `if`
> 67-728 <OBJECTS_GENERATION>: 24 blocks, 28 `if`
>
> Names that exist: SNOWPINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 41:
```rms
<ELEVATION_GENERATION>
create_elevation 1
{
  base_terrain SNOW
  number_of_tiles 1250
  number_of_clumps 24
  set_scale_by_groups
}
```

---

### 26

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: It works, but it looks empty. Add ornaments.
>
> The script has 42,879 characters in 1,263 lines. What stands where:
> 1-77 before the first section: 0 blocks, 2 `if`
> 78-97 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 98-196 <LAND_GENERATION>: 2 blocks, 1 `if`
> 197-206 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 207-210 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 211-354 <TERRAIN_GENERATION>: 14 blocks, 0 `if`
> 355-371 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 372-1263 <OBJECTS_GENERATION>: 18 blocks, 5 `if`
>   ... more ...
>     415 #include_drs includes/scouts.inc
>     416 #include_drs includes/walls.inc
>     418 #include_drs includes/defend_wonder.inc
>     419 #include_drs includes/regicide.inc
>     420 #include_drs includes/capture_relic.inc
>     422-474 if NOMAD_START / else
>     476 if INFINITE_RESOURCES
>     477 else
>       478-547 create_object FORAGE_BUSH
>       549-557 create_object PLACEHOLDER_GENERIC
>       559-619 create_object GOLD
>       621-629 create_object PLACEHOLDER_GENERIC
>       631-691 create_object STONE
>       693-701 create_object PLACEHOLDER_GENERIC
>       703-769 create_object HUNTABLE_B
>       771-841 create_object FURBEARER_B
>     842 endif of INFINITE_RESOURCES
>     844-848 if DEATH_MATCH / else
>     850 #include_drs includes/neritic.inc
>     851 #include_drs includes/oysters.inc
>     853 #const FRESHWATER_COUNT 0
>     855 #include_drs includes/aquatic_freshwater.inc
>     857 #const SALTWATER_COUNT 0
>     859 #include_drs includes/aquatic_saltwater.inc
>     861-866 if DEATH_MATCH / else
>     868-895 create_object RELIC
>     897 #include_drs includes/remote_resources.inc
>     899 #define EXTRA_STUFF
>     900 if EXTRA_STUFF
>       901-911 if EMPIRE_WARS_MODE / ESCALATION_MODE
>       913 #define AESTHETICS
>       914 if AESTHETICS
>         915 #include_drs includes/birds.inc
>         917-962 create_object ROCK_A
>         964-1010 create_object ROCK_A
>         1012-1058 create_object ROCK_A
>         1060-1106 create_object ROCK_A
>         1108-1154 create_object ROCK_A
>         1156-1202 create_object ROCK_A
>         1204-1221 create_object FELLED_TREE
>         1223-1240 create_object FELLED_TREE
>         1242-1259 create_object FELLED_TREE
>       1261 endif of AESTHETICS
>     1262 endif of EXTRA_STUFF
>   1263 endif of TERRAIN_DEBUGGING
>
> Names that exist: BASE_TERRAIN = 100, AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 0, LUREABLE_DISTANCE = 10, HUNTABLE_SMALL_PLACEMENT_ID = 10205, HUNTABLE_SMALL_TIGHT_GROUPING, HUNTABLE_SMALL_DISTANCE = 10, HUNTABLE_SMALL_GROUPS = 1, HUNTABLE_SMALL_COUNT = 6, HERDABLE_DISTANCE = 10, HERDABLE_STARTING_COUNT_FOUR, STONE_SECONDARY, STONE_SECONDARY_DISTANCE = 14.
>
> Actor areas that are taken: 7000 (ROCK_A), 7001 (PLACEHOLDER_GENERIC), 1000 (FORAGE_BUSH), 11000 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1045 (HUNTABLE_B), 1060 (FURBEARER_B), 1011 (RELIC), 8000 (ROCK_A), 8001 (ROCK_A), 8002 (FELLED_TREE).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_scaling_to_map_size` makes the number grow with the map.

After line 1260:
```rms
        create_object STUMP
        {
          number_of_objects 32
          set_scaling_to_map_size
          terrain_to_place_on BASE_TERRAIN

          actor_area 8003
          actor_area_radius 0

          avoid_actor_area 1300 /* Neutral Straggler */
          avoid_actor_area 11300 /* Neutral Straggler, Avoider */
          avoid_actor_area 1310 /* Coastal Straggler */
          avoid_actor_area 11310 /* Coastal Straggler, Avoider */
          avoid_actor_area 1320 /* Reeds */

          avoid_actor_area 8002 /* Felled Tree */
          avoid_actor_area 8003 /* Stump */
        }
```

---

### 27

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make the ground more varied. I think of this: spawn terrain, 100 percent in 512 clumps; spawn terrain, 100 percent in 512 clumps; spawn terrain, 100 percent in 512 clumps; spawn terrain, 100 percent in 512 clumps; spawn terrain, 100 percent in 512 clumps.
>
> The script has 203,661 characters in 7,066 lines. What stands where:
> 1-1940 before the first section: 0 blocks, 75 `if`
> 1941-2253 <PLAYER_SETUP>: 0 blocks, 7 `if`
> 2254-2308 <LAND_GENERATION>: 3 blocks, 0 `if`
> 2309-2339 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 2340-2374 <CLIFF_GENERATION>: 0 blocks, 1 `if`
> 2375-2904 <TERRAIN_GENERATION>: 55 blocks, 1 `if`
>   2376-2392 if THEME_AMERICAN / THEME_COLD / THEME_AFRICAN / THEME_EASTERN / THEME_TROPICAL / ...
>   2394-2403 create_terrain WATER_A
>   2405 if COLLAPSE
>     2407-2415 create_terrain SPAWN_TERRAIN
>     2417-2425 create_terrain SPAWN_TERRAIN
>     2427-2435 create_terrain SPAWN_TERRAIN
>     2437-2445 create_terrain SPAWN_TERRAIN
>     2447-2455 create_terrain SPAWN_TERRAIN
>     2457-2465 create_terrain SPAWN_TERRAIN
>     2467-2475 create_terrain SPAWN_TERRAIN
>     2477-2485 create_terrain SPAWN_TERRAIN
>     2487-2495 create_terrain SPAWN_TERRAIN
>     2497-2505 create_terrain SPAWN_TERRAIN
>   2506 endif of COLLAPSE
>   2508-2515 create_terrain PLACEHOLDER_TERRAIN
>   2517-2524 create_terrain NEUTRAL_TRANSITION
>   2526-2533 create_terrain NEUTRAL_TRANSITION
>   2535-2542 create_terrain NEUTRAL_TRANSITION
>   2544-2551 create_terrain NEUTRAL_TRANSITION
>   2553-2559 create_terrain NEUTRAL_TERRAIN
>   2561-2568 create_terrain PLACEHOLDER_TERRAIN
>   2570-2577 create_terrain SPAWN_TRANSITION
>   2579-2586 create_terrain SPAWN_TRANSITION
>   2588-2595 create_terrain SPAWN_TRANSITION
>   2597-2604 create_terrain SPAWN_TRANSITION
>   2606-2612 create_terrain SPAWN_TERRAIN
>   2614-2621 create_terrain NEUTRAL_FOREST
>   2623-2630 create_terrain NEUTRAL_FOREST
>   2632-2638 create_terrain NEUTRAL_FOREST_VARIATION
>   2640-2647 create_terrain PLACEHOLDER_TERRAIN
>   2649-2656 create_terrain SPAWN_BLEND_A
>   2658-2664 create_terrain SPAWN_TERRAIN
>   2666-2674 create_terrain SPAWN_FOREST
>   2676 if COLLAPSE
>     2677-2684 create_terrain SPAWN_FOREST_BLEND
>     2686-2693 create_terrain SPAWN_FOREST_BLEND
>     2695-2702 create_terrain SPAWN_FOREST_BLEND
>     2704-2711 create_terrain SPAWN_FOREST_BLEND
>     2713-2720 create_terrain SPAWN_FOREST_BLEND
>     2722-2729 create_terrain SPAWN_FOREST_BLEND
>     2731-2738 create_terrain SPAWN_FOREST_BLEND
>     2740-2747 create_terrain SPAWN_FOREST_BLEND
>     2749-2756 create_terrain SPAWN_FOREST_BLEND
>     2758-2765 create_terrain SPAWN_FOREST_BLEND
>     2767-2774 create_terrain SPAWN_FOREST_BLEND
>   ... more ...
> 2905-2916 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 2917-7066 <OBJECTS_GENERATION>: 132 blocks, 64 `if`
>
> Names that exist: BASE_TERRAIN = 52, SPAWN_TERRAIN = 0, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF.
>
> Actor areas that are taken: 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1300 (HOUSE), 1310 (BARRACKS), 1320 (BLACKSMITH), 500 (PH_LAND_ON), 501 (WELL), 502 (BARRELS), 503 (PH_WATER_ON), 101 (RELIC).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

After line 2405:
```rms
    create_terrain SPAWN_TERRAIN
    {
      base_terrain BASE_TERRAIN
      land_percent 100
      number_of_clumps 512
      set_scale_by_groups
      set_flat_terrain_only
      height_limits 1 1
    }

    create_terrain SPAWN_TERRAIN
    {
      base_terrain BASE_TERRAIN
      land_percent 100
      number_of_clumps 512
      set_scale_by_groups
      set_flat_terrain_only
      height_limits 1 1
    }

    create_terrain SPAWN_TERRAIN
    {
      base_terrain BASE_TERRAIN
      land_percent 100
      number_of_clumps 512
      set_scale_by_groups
      set_flat_terrain_only
      height_limits 1 1
    }

    create_terrain SPAWN_TERRAIN
    {
      base_terrain BASE_TERRAIN
      land_percent 100
      number_of_clumps 512
      set_scale_by_groups
      set_flat_terrain_only
      height_limits 1 1
    }

    create_terrain SPAWN_TERRAIN
    {
      base_terrain BASE_TERRAIN
      land_percent 100
      number_of_clumps 512
      set_scale_by_groups
      set_flat_terrain_only
      height_limits 1 1
    }

    create_terrain SPAWN_TERRAIN
    {
      base_terrain BASE_TERRAIN
      land_percent 100
      number_of_clumps 512
      set_scale_by_groups
      set_flat_terrain_only
      height_limits 1 1
    }
```

---

### 28

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add mines near every town.
>
> The script has 21,960 characters in 913 lines. What stands where:
> 1-112 before the first section: 0 blocks, 4 `if`
> 113-124 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 125-496 <LAND_GENERATION>: 21 blocks, 1 `if`
> 497-567 <TERRAIN_GENERATION>: 11 blocks, 0 `if`
> 568-579 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 580-913 <OBJECTS_GENERATION>: 24 blocks, 2 `if`
>   582-585 create_object TOWN_CENTER for every player
>   587-596 create_object STONE_WALL for every player
>   598-604 create_object VILLAGER for every player
>   606-612 create_object SCOUT for every player
>   614-637 if REGICIDE: KING, VILLAGER, CASTLE
>   639-658 if LUDIKRIS_MAP / else: RELIC
>   661-674 create_object FORAGE for every player
>   678-686 create_object SHEEP for every player
>   689-699 create_object SHEEP for every player
>   701-710 create_object BOAR for every player
>   712-727 create_object DEER for every player
>   730-738 create_object STRAGGLER_A for every player
>   739-747 create_object STRAGGLER_B for every player
>   749-756 create_object STRAGGLER_A for every player
>   758-765 create_object STRAGGLER_B for every player
>   770-779 create_object FORAGE
>   782-818 create_object GOLD
>   821-857 create_object STONE
>   859-867 create_object WOLF
>   869-882 create_object WOLF
>   884-889 create_object STRAGGLER_A
>   891-896 create_object STRAGGLER_B
>   898-901 create_object HAWK
>   902-905 create_object DLC_STORK
>   906-909 create_object DLC_VULTURE
>   910-913 create_object FALCON
>
> Names that exist: USE_RANDOM_PLACEMENT, Team2_first, Team1_first, Left-Right, Up-Down, UpLeft-LowRight, LowLeft-UpRight, 4v3or4v4, 3v2or3v3, 2v2, 1v1, USE_DIRECT_PLACEMENT, TERTIARY_LAND_PATCH = 3, SECONDARY_LAND_PATCH = 9, PRIMARY_LAND_PATCH = 6, LAND_BASE_TILE = 9.
>
> Actor areas that are taken: 11 (FORAGE).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

After line 675:
```rms
/* near gold */
create_object GOLD {
  number_of_objects 7
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 16
  set_circular_placement
  min_distance_group_placement 4
  avoid_forest_zone 3
  actor_area 2001
  actor_area_radius 10
}

/* medium gold */
create_object GOLD {
  number_of_objects 4
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 13
  max_distance_to_players 17
  set_circular_placement
  min_distance_group_placement 4
  avoid_forest_zone 2
  avoid_actor_area 2001
  actor_area 2002
  actor_area_radius 10
}

/* far gold */
create_object GOLD {
  number_of_objects 4
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 25
  max_distance_to_players 28
  min_distance_group_placement 4
  avoid_forest_zone 2
  avoid_actor_area 2001
  avoid_actor_area 2002
  actor_area 2003
  actor_area_radius 10
}

/* near stone */
create_object STONE {
  number_of_objects 5
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 13
  max_distance_to_players 17
  set_circular_placement
  min_distance_group_placement 4
  avoid_forest_zone 2
  avoid_actor_area 2001
  avoid_actor_area 2002
  avoid_actor_area 2003
  actor_area 2004
  actor_area_radius 10
}

/* far stone */
create_object STONE {
  number_of_objects 4
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 25
  max_distance_to_players 28
  min_distance_group_placement 4
  avoid_forest_zone 2
  avoid_actor_area 2001
  avoid_actor_area 2002
  avoid_actor_area 2003
  avoid_actor_area 2004
  actor_area 2005
  actor_area_radius 10
}
```

---

### 29

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Look at `if INDEPENDENT_FOREST / else`. It is made for one number of players only. Make it fit for the others.
>
> The script has 197,332 characters in 7,327 lines. What stands where:
> 1-1926 before the first section: 0 blocks, 75 `if`
> 1927-2245 <PLAYER_SETUP>: 0 blocks, 5 `if`
> 2246-2317 <LAND_GENERATION>: 1 blocks, 1 `if`
> 2318-2325 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 2326-4309 <TERRAIN_GENERATION>: 189 blocks, 12 `if`
>   2327-2343 if THEME_AMERICAN / THEME_COLD / THEME_AFRICAN / THEME_EASTERN / THEME_TROPICAL / ...
>   2345-2351 create_terrain SLOPE_TERRAIN
>   2353-2359 create_terrain PLACEHOLDER_TERRAIN
>   2362 #define DYNAMIC_SIZE
>   2363 #define ENABLE_AVOIDANCE
>   2364 #define AVOID_SPAWN
>   2365 if SECURE_FOREST
>     2366-2410 if 1_PLAYER_GAME / 2_PLAYER_GAME / 3_PLAYER_GAME / 4_PLAYER_GAME / 5_PLAYER_GAME / ...
>     2412-2424 if INDEPENDENT_FOREST / else
>     2426-2441 if ONE_GENERATION: REPLACE_A
>     2443-2458 if TWO_GENERATION: REPLACE_B
>     2460-2475 if THREE_GENERATION: REPLACE_C
>     2477-2492 if FOUR_GENERATION: REPLACE_D
>     2494-2509 if FIVE_GENERATION: REPLACE_E
>     2511-2526 if SIX_GENERATION: REPLACE_F
>     2528-2543 if SEVEN_GENERATION: REPLACE_G
>     2545-2560 if EIGHT_GENERATION: REPLACE_H
>     2562-2568 create_terrain ORIGIN_PLACEHOLDER
>     2570-2576 create_terrain ORIGIN_PLACEHOLDER
>     2578-2584 create_terrain ORIGIN_PLACEHOLDER
>     2586-2592 create_terrain ORIGIN_PLACEHOLDER
>     2594-2600 create_terrain ORIGIN_PLACEHOLDER
>     2602-2608 create_terrain ORIGIN_PLACEHOLDER
>     2610-2616 create_terrain ORIGIN_PLACEHOLDER
>     2618-2624 create_terrain ORIGIN_PLACEHOLDER
>     2626-2632 create_terrain ORIGIN_PLACEHOLDER
>     2634-2640 create_terrain ORIGIN_PLACEHOLDER
>     2642-2648 create_terrain ORIGIN_PLACEHOLDER
>     2650-2656 create_terrain ORIGIN_PLACEHOLDER
>     2658-2664 create_terrain ORIGIN_PLACEHOLDER
>     2666-2672 create_terrain ORIGIN_PLACEHOLDER
>     2674-2680 create_terrain ORIGIN_PLACEHOLDER
>     2682-2688 create_terrain ORIGIN_PLACEHOLDER
>     2690-2696 create_terrain ORIGIN_PLACEHOLDER
>     2698-2704 create_terrain ORIGIN_PLACEHOLDER
>     2706-2712 create_terrain ORIGIN_PLACEHOLDER
>     2714-2720 create_terrain ORIGIN_PLACEHOLDER
>     2722-2728 create_terrain ORIGIN_PLACEHOLDER
>     2730-2736 create_terrain ORIGIN_PLACEHOLDER
>     2738-2744 create_terrain ORIGIN_PLACEHOLDER
>     2746-2752 create_terrain ORIGIN_PLACEHOLDER
>     2754-2760 create_terrain ORIGIN_PLACEHOLDER
>     2762-2768 create_terrain ORIGIN_PLACEHOLDER
>     2770-2776 create_terrain ORIGIN_PLACEHOLDER
>     2778-2784 create_terrain ORIGIN_PLACEHOLDER
>   ... more ...
> 4310-4329 <CONNECTION_GENERATION>: 2 blocks, 0 `if`
> 4330-7327 <OBJECTS_GENERATION>: 105 blocks, 49 `if`
>
> Names that exist: INVALID_FOREST, VALID_FOREST, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF.
>
> Actor areas that are taken: 1130 (PH_GENERIC_ON), 1010 (PH_GENERIC_OFF), 1011 (MINING_CAMP), 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1310 (BARRACKS), 1320 (BLACKSMITH), 101 (RELIC).
>
> Lines 2412 to 2424:
> ```rms
> if INDEPENDENT_FOREST
>       #define VALID_FOREST
> else
> if MEDIUM_MAP
>           #define VALID_FOREST
> endif
>
> if VALID_FOREST
> else
>         #define INVALID_FOREST
> endif
>
> endif
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the numbers of players in order and takes the first that is true. For four players nothing changes.

Instead of lines 2412 to 2424:
```rms
    if INDEPENDENT_FOREST
      #define VALID_FOREST
    else
      if 2_PLAYER_GAME
        if TINY_MAP
          #define VALID_FOREST
        endif
      elseif 3_PLAYER_GAME
        if SMALL_MAP
          #define VALID_FOREST
        endif
      elseif 4_PLAYER_GAME
        if MEDIUM_MAP
          #define VALID_FOREST
        endif
      elseif 6_PLAYER_GAME
        if LARGE_MAP
          #define VALID_FOREST
        endif
      elseif 8_PLAYER_GAME
        if HUGE_MAP
          #define VALID_FOREST
        elseif GIGANTIC_MAP
          #define VALID_FOREST
        elseif LUDIKRIS_MAP
          #define VALID_FOREST
        endif
      endif

      if VALID_FOREST
      else
        #define INVALID_FOREST
      endif
    endif
```

---

### 30

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make fishing worth the boats.
>
> The script has 36,748 characters in 914 lines. What stands where:
> 1-26 before the first section: 0 blocks, 0 `if`
> 27-53 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 54-254 <LAND_GENERATION>: 159 blocks, 1 `if`
> 255-258 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 259-409 <TERRAIN_GENERATION>: 16 blocks, 1 `if`
> 410-448 <CONNECTION_GENERATION>: 3 blocks, 0 `if`
> 449-914 <OBJECTS_GENERATION>: 39 blocks, 4 `if`
>   ... more ...
>   494-498 create_object TOWN_CENTER for every player
>   500-506 create_object ONGRID_PLACEHOLDER_2 for every player
>   507-513 create_object ONGRID_PLACEHOLDER_2 for every player
>   514-520 create_object ONGRID_PLACEHOLDER_2 for every player
>   521-527 create_object ONGRID_PLACEHOLDER_2 for every player
>   528-534 create_object ONGRID_PLACEHOLDER_2 for every player
>   535-541 create_object ONGRID_PLACEHOLDER_2 for every player
>   542-548 create_object ONGRID_PLACEHOLDER_2 for every player
>   549-555 create_object ONGRID_PLACEHOLDER_2 for every player
>   556-562 create_object ONGRID_PLACEHOLDER_2 for every player
>   564-571 create_object VILLAGER for every player
>   572-574 if REGICIDE / else: KING, SCOUT
>   575 {
>   576 set_place_for_every_player
>   577 actor_area_to_place_in 1006
>   578 avoid_actor_area 777
>   579 max_distance_to_players 20
>   580 set_circular_placement
>   581 }
>   582-600 if REGICIDE: VILLAGER, CASTLE
>   602-645 if SINGLE_EYE / else: VILLAGER, KING, SCOUT, CASTLE
>   647-649 if EMPIRE_WARS
>   651-657 create_object MARLIN1
>   658-667 create_object DLC_MANGROVE_TREE for every player
>   668-677 create_object DLC_MANGROVE_TREE for every player
>   679-692 create_object DLC_ORANGEBUSH for every player
>   694-707 create_object GOLD for every player
>   709-723 create_object GOLD for every player
>   725-740 create_object STONE for every player
>   742-759 create_object STONE for every player
>   762-773 create_object GOLD for every player
>   776-786 create_object ONGRID_PLACEHOLDER_2 for every player
>   787-793 create_object STONE for every player
>   795-804 create_object DLC_ELEPHANT for every player
>   806-816 create_object DLC_IBEX for every player
>   818-830 create_object DLC_GOAT for every player
>   831-837 create_object DLC_GOAT for every player
>   840-851 create_object DLC_GOAT for every player
>   853-862 create_object WOLF
>   866-873 create_object STRAGGLER_A for every player
>   874-881 create_object STRAGGLER_A for every player
>   884-893 create_object STRAGGLER_A
>   896-899 create_object DLC_VULTURE
>   902-908 create_object DLC_ANIMALSKELETON
>   909-914 create_object SKELETON
>
> Names that exist: PROJ = 676, INVIS_COMBATANT = 94, BLACK_TILE = 306, FLAME4 = 1336, ONGRID_PLACEHOLDER_2 = 1613, ONGRID_PLACEHOLDER = 278, STRAGGLER_A = 1250, GRAVEL = 70, MUD = 76, WET_ROCK = 82, UNDERBRUSH_LEAVES = 71, EVIL_FOG = 69, WATER_BROWN = 96, SINGLE_EYE, DOUBLE_EYE.
>
> Actor areas that are taken: 1010 (ONGRID_PLACEHOLDER_2), 1012 (ONGRID_PLACEHOLDER_2), 1015 (ONGRID_PLACEHOLDER_2), 1020 (ONGRID_PLACEHOLDER_2), 1026 (ONGRID_PLACEHOLDER_2), 1030 (ONGRID_PLACEHOLDER_2), 1036 (ONGRID_PLACEHOLDER_2), 777 (VILLAGER), 778 (VILLAGER), 20 (DLC_ORANGEBUSH), 21 (GOLD), 22 (GOLD), 23 (STONE), 25 (STONE), 10 (ONGRID_PLACEHOLDER_2), 6 (DLC_GOAT).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 863:
```rms
create_object SALMON {
  number_of_objects 9
  min_distance_to_players 3
  place_on_specific_land_id 15
  temp_min_distance_group_placement 6
}
create_object SHORE_FISH {
  number_of_objects 4
  min_distance_to_players 5
  place_on_specific_land_id 15
  temp_min_distance_group_placement 10
  terrain_to_place_on DLC_GRAVELBEACH
  max_distance_to_players 30
  ignore_terrain_restrictions
}
```

---

### 31

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Put game into the open country. I think of this: ostrich: 180 groups of 4.
>
> The script has 37,941 characters in 1,946 lines. What stands where:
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
>   1624-1636 create_object GOATEE
>   1638 #const ELEPHANT 1301
>   1640-1651 create_object ELEPHANT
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
> Names that exist: OSTRICH = 1026, SAVANNAH = 41, GNRELEV_LAY_D, GNRELEV_INTENSITY_H, GNRELEV_HEIGHT02, LAYER_D = 41, AFROBUSH = 1053, AFROBOULDER_C = 1050, AFROBOULDER_B = 1049, AFROBOULDER_A = 1048, ACCACIASTUMP = 1063, ORANGEBUSH = 1059, STORK = 1028, ELEPHANT = 1301, ZEBRA = 1019, GOATEE = 1060.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 1622:
```rms
create_object OSTRICH
{
  number_of_groups 180
  number_of_objects 4
  group_placement_radius 3
  set_loose_grouping
  set_gaia_object_only
  temp_min_distance_group_placement 18
  min_distance_group_placement 3
  terrain_to_place_on SAVANNAH
  avoid_forest_zone 2
}
```

---

### 32

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: On Medium it is right, but it does not change with the size of the map. Mend that.
>
> The script has 17,610 characters in 852 lines. What stands where:
> 2-8 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 9-23 <LAND_GENERATION>: 1 blocks, 0 `if`
> 24-69 <TERRAIN_GENERATION>: 4 blocks, 0 `if`
> 70-80 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>   71-78 create_elevation 7
> 81-95 <CLIFF_GENERATION>: 0 blocks, 1 `if`
>   82 min_number_of_cliffs 5
>   83 max_number_of_cliffs 8
>   84 min_length_of_cliff 4
>   85 max_length_of_cliff 10
>   86 cliff_curliness 5
>   87 min_distance_cliffs 3
>   88 #define STANDARD_RESOURCES
>   89-91 if TINY_MAP / SMALL_MAP
>   92 #define TEAM_RANDOM
> 96-852 <OBJECTS_GENERATION>: 26 blocks, 28 `if`
>
> Names that exist: SNOWPINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 71 to 78:
> ```rms
> create_elevation        7
>   {
>     base_terrain        SNOW
>     number_of_clumps      15
>     number_of_tiles        3000
>     set_scale_by_groups
>     set_scale_by_size
>   }
> ```
>
> Lines 82 to 87:
> ```rms
> min_number_of_cliffs      5
>   max_number_of_cliffs      8
>   min_length_of_cliff        4
>   max_length_of_cliff        10
>   cliff_curliness          5
>   min_distance_cliffs        3
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 71 to 78:
```rms
if TINY_MAP
  create_elevation        4
  {
    base_terrain        SNOW
    number_of_clumps      10
    number_of_tiles        2000
    set_scale_by_groups
    set_scale_by_size
  }
else
  create_elevation        7
  {
    base_terrain        SNOW
    number_of_clumps      15
    number_of_tiles        3000
    set_scale_by_groups
    set_scale_by_size
  }
endif
```

Instead of lines 82 to 87:
```rms
if TINY_MAP
  min_number_of_cliffs      4
  max_number_of_cliffs      6
  min_length_of_cliff        3
  max_length_of_cliff        6
  cliff_curliness          0
  min_distance_cliffs        3
else
  min_number_of_cliffs      5
  max_number_of_cliffs      8
  min_length_of_cliff        4
  max_length_of_cliff        10
  cliff_curliness          5
  min_distance_cliffs        3
endif
```

---

### 33

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Each player needs more to mine at home.
>
> The script has 19,548 characters in 717 lines. What stands where:
> 1-12 before the first section: 0 blocks, 0 `if`
> 13-21 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 22-108 <LAND_GENERATION>: 6 blocks, 0 `if`
> 109-128 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 129-220 <TERRAIN_GENERATION>: 40 blocks, 1 `if`
> 221-239 <CONNECTION_GENERATION>: 0 blocks, 1 `if`
> 240-717 <OBJECTS_GENERATION>: 33 blocks, 4 `if`
>   243-247 create_object REED_TREE
>   248-254 create_object DLC_ELEPHANT
>   257-260 create_object TOWN_CENTER for every player
>   262-271 create_object BLANKOBJECT for every player
>   272-281 create_object BLANKOBJECT for every player
>   282-291 create_object BLANKOBJECT for every player
>   292-301 create_object BLANKOBJECT for every player
>   302-311 create_object BLANKOBJECT for every player
>   312-321 create_object BLANKOBJECT for every player
>   323-331 create_object BLANKOBJECT for every player
>   333-339 create_object VILLAGER for every player
>   341-347 create_object SCOUT for every player
>   349-371 if REGICIDE: KING, VILLAGER, CASTLE
>   373-375 if EMPIRE_WARS
>   377-379 if INFINITE_RESOURCES / DEFEND_WONDER
>   382-395 create_object DLC_ORANGEBUSH for every player
>   398-417 create_object GOLD for every player
>   418-426 create_object BLANKOBJECT for every player
>   429 if DEATH_MATCH
>   430 else
>     433-443 create_object DLC_GOAT for every player
>     444-450 create_object DLC_GOAT for every player
>     453-464 create_object DLC_GOAT for every player
>     466-482 create_object DLC_OSTRICH for every player
>     484-500 create_object DLC_LION for every player
>   502 endif of DEATH_MATCH
>   507-533 create_object RELIC
>   536-540 create_object SHORE_FISH
>   541-546 create_object SALMON
>   549-578 create_object GOLD
>   581-614 create_object STONE
>   616 if DEATH_MATCH
>   617 else
>     619-642 if TINY_MAP / else: DLC_GOAT, DLC_OSTRICH
>     645-658 create_object DLC_LION
>     661-669 create_object PALMTREE for every player
>     670-678 create_object PALMTREE for every player
>   679 endif of DEATH_MATCH
>   682-692 create_object TREE_F
>   693-703 create_object TREE_I
>   706-709 create_object DLC_VULTURE
>   710-713 create_object HAWK
>   714-717 create_object FALCON
>
> Names that exist: DEATH_MATCH, BLANKOBJECT = 647, ONGRID_PLACEHOLDER_2 = 1613, FALCON = 1056, DRY_BUSH = 1365, REED_TREE = 1350, SAND = 79, PLACEHOLDER_1 = 16.
>
> Actor areas that are taken: 6009 (BLANKOBJECT), 6011 (BLANKOBJECT), 6013 (BLANKOBJECT), 6015 (BLANKOBJECT), 6017 (BLANKOBJECT), 6020 (BLANKOBJECT), 6023 (BLANKOBJECT), 14 (DLC_ORANGEBUSH), 12 (GOLD), 1212 (BLANKOBJECT), 6 (DLC_GOAT).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

After line 427:
```rms
create_object GOLD
{
  number_of_objects 4
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 18
  find_closest
  avoid_actor_area 6017
  max_distance_to_other_zones 7
  avoid_forest_zone 1
  avoid_cliff_zone 3
  actor_area 61
  actor_area_radius 5
    avoid_actor_area 14 /* berries */
    avoid_actor_area 1400
    avoid_actor_area 12 /* Primary gold, only use if no ew */
  avoid_actor_area 1212 /* blank object on the primary gold - further distance than actor area 12 */
  min_distance_group_placement 3
}

create_object GOLD
{
  number_of_objects 4
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 21
  find_closest
  avoid_actor_area 6020
  min_distance_group_placement 3
  max_distance_to_other_zones 7
  avoid_forest_zone 1
  avoid_cliff_zone 3
  actor_area 62
  actor_area_radius 5
    avoid_actor_area 14 /* berries */
    avoid_actor_area 1400
    avoid_actor_area 12 /* Primary gold, only use if no ew */
  avoid_actor_area 61  /* medium gold */
  avoid_actor_area 1212  /* blank object on the primary gold - further distance than actor area 12 */
  min_distance_group_placement 3
}

create_object STONE
{
  number_of_objects 5
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  find_closest
  avoid_actor_area 6011
  min_distance_group_placement 3
  max_distance_to_other_zones 7
  avoid_forest_zone 1
  avoid_cliff_zone 3
  actor_area 63
  actor_area_radius 12
    avoid_actor_area 14 /* berries */
    avoid_actor_area 1400
    avoid_actor_area 12 /* Primary gold, only use if no ew */
  avoid_actor_area 61  /* medium gold */
  avoid_actor_area 62  /* far gold */
}

create_object STONE
{
  number_of_objects 4
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 16
  find_closest
  avoid_actor_area 6015
  min_distance_group_placement 3
  max_distance_to_other_zones 7
  avoid_forest_zone 1
  avoid_cliff_zone 3
  actor_area 65
  actor_area_radius 5
    avoid_actor_area 14 /* berries */
    avoid_actor_area 1400
    avoid_actor_area 12 /* Primary gold, only use if no ew */
    avoid_actor_area 61 /* medium gold */
    avoid_actor_area 62 /* far gold */
    avoid_actor_area 63 /* near stone */
}
```

---

### 34

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: On Medium it is right, but it does not change with the size of the map. Mend that.
>
> The script has 97,224 characters in 3,672 lines. What stands where:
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
>   698-775 create_land
>   776-803 create_land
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
> Lines 776 to 803:
> ```rms
> create_land
> {
> terrain_type MAINLAND
> number_of_tiles rnd(3000,7500)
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
> zone 13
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

Instead of lines 776 to 803:
```rms
create_land
{
terrain_type MAINLAND
if GIGANTIC_MAP
number_of_tiles rnd(5000,10000)
start_random
percent_chance 30
other_zone_avoidance_distance rnd(6,12)
percent_chance 40
other_zone_avoidance_distance rnd(3,6)
percent_chance 30
other_zone_avoidance_distance 3
end_random
elseif HUGE_MAP
number_of_tiles rnd(4000,9000)
start_random
percent_chance 30
other_zone_avoidance_distance rnd(6,12)
percent_chance 40
other_zone_avoidance_distance rnd(3,6)
percent_chance 30
other_zone_avoidance_distance 3
end_random
elseif LARGE_MAP
number_of_tiles rnd(3500,8500)
start_random
percent_chance 30
other_zone_avoidance_distance rnd(6,11)
percent_chance 40
other_zone_avoidance_distance rnd(3,6)
percent_chance 30
other_zone_avoidance_distance 3
end_random
elseif MEDIUM_MAP
number_of_tiles rnd(3000,7500)
start_random
percent_chance 30
other_zone_avoidance_distance rnd(6,10)
percent_chance 40
other_zone_avoidance_distance rnd(3,6)
percent_chance 30
other_zone_avoidance_distance 3
end_random
elseif SMALL_MAP
number_of_tiles rnd(2500,6000)
start_random
percent_chance 30
other_zone_avoidance_distance rnd(6,9)
percent_chance 40
other_zone_avoidance_distance rnd(3,6)
percent_chance 30
other_zone_avoidance_distance 3
end_random
elseif TINY_MAP
number_of_tiles rnd(2000,5000)
start_random
percent_chance 30
other_zone_avoidance_distance rnd(5,8)
percent_chance 40
other_zone_avoidance_distance rnd(3,5)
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
zone 13
percent_chance 30
zone 1
end_random
border_fuzziness rnd(12,30)
clumping_factor rnd(2,18)
}
```

---

### 35

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add patches of other ground. I think of this: snow, 100 percent in 1337 clumps.
>
> The script has 15,538 characters in 693 lines. What stands where:
> 2-8 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 9-29 <LAND_GENERATION>: 2 blocks, 0 `if`
> 30-116 <TERRAIN_GENERATION>: 12 blocks, 0 `if`
>   31-37 create_terrain DIRT2
>   39-44 create_terrain SNOW
>   45-50 create_terrain SNOW
>   51-56 create_terrain SNOW
>   58-65 create_terrain SNOW_FOREST
>   67-75 create_terrain SNOW_FOREST
>   77-83 create_terrain GRASS
>   85-90 create_terrain GRASS_SNOW
>   91-96 create_terrain GRASS_SNOW
>   97-102 create_terrain GRASS_SNOW
>   104-109 create_terrain SNOW
>   110-115 create_terrain SNOW
> 117-160 <ELEVATION_GENERATION>: 0 blocks, 2 `if`
> 161-693 <OBJECTS_GENERATION>: 25 blocks, 13 `if`
>
> Names that exist: SNOWPINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

After line 115:
```rms
  create_terrain                SNOW
  {
    base_terrain              DIRT2
    land_percent              100
    number_of_clumps            1337
  }
```

---

### 36

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Let this follow the number of players.
>
> The script has 29,067 characters in 954 lines. What stands where:
> 1-83 before the first section: 0 blocks, 2 `if`
> 84-102 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 103-185 <LAND_GENERATION>: 3 blocks, 0 `if`
> 186-222 <ELEVATION_GENERATION>: 4 blocks, 0 `if`
> 223-226 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 227-592 <TERRAIN_GENERATION>: 104 blocks, 0 `if`
> 593-954 <OBJECTS_GENERATION>: 11 blocks, 6 `if`
>   594 if TERRAIN_DEBUGGING
>   595 else
>     596 #define PRELIMINARIES
>     597-644 if PRELIMINARIES: PLACEHOLDER_GENERIC
>     646 #include_drs includes/town_centres.inc
>     647 #include_drs includes/villagers.inc
>     648 #include_drs includes/scouts.inc
>     649 #include_drs includes/walls.inc
>     651 #include_drs includes/defend_wonder.inc
>     652 #include_drs includes/regicide.inc
>     653 #include_drs includes/capture_relic.inc
>     655-715 if NOMAD_START / else
>     717-740 if INFINITE_RESOURCES / else: FORAGE_BUSH
>     742-748 if DEATH_MATCH / else
>     750 #include_drs includes/neritic.inc
>     751 #include_drs includes/oysters.inc
>     753-772 create_object PLACEHOLDER_WATER_TILE
>     774-792 create_object PLACEHOLDER_WATER_TILE
>     794 #const SALTWATER_COUNT 0
>     796 #include_drs includes/aquatic_saltwater.inc
>     798-803 if DEATH_MATCH / else
>     805 #define RELIC_TYPE_UNRESTRICTED
>     806 #const RELIC_ZONE_DISTANCE 4
>     807 #const RELIC_FOREST_DISTANCE 2
>     808 #const RELIC_CLIFF_DISTANCE 2
>     809 #const RELIC_EDGE_DISTANCE 4
>     810 #const RELIC_ACTOR_AREA_RADIUS 2
>     812-835 create_object RELIC
>     837 #include_drs includes/remote_resources.inc
>     839 #define EXTRA_STUFF
>     840 if EXTRA_STUFF
>       841-851 if EMPIRE_WARS_MODE / ESCALATION_MODE
>       853 #define AESTHETICS
>       854 if AESTHETICS
>         855-859 create_object BIRD_A
>         861-865 create_object BIRD_B
>         867-880 create_object SEA_ROCKS_A
>         882-895 create_object SEA_ROCKS_B
>         897-909 create_object PLANT_BUSH
>         911-923 create_object PLANT_FLOWERS
>         925-937 create_object PLANT_LAVENDER
>         939-951 create_object PLANT_SHRUB
>       952 endif of AESTHETICS
>     953 endif of EXTRA_STUFF
>   954 endif of TERRAIN_DEBUGGING
>
> Names that exist: RELIC_ACTOR_AREA_RADIUS = 2, BASE_TERRAIN = 60, AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_EDGE_DISTANCE = 4, RELIC_CLIFF_DISTANCE = 2, RELIC_FOREST_DISTANCE = 2, RELIC_ZONE_DISTANCE = 4, RELIC_TYPE_UNRESTRICTED, SALTWATER_COUNT = 0, PREDATOR_COUNT = 0, HUNTABLE_SMALL_GROUPS = 1, HUNTABLE_SMALL_COUNT = 5, HUNTABLE_GROUPS = 1, HUNTABLE_COUNT = 2.
>
> Actor areas that are taken: 7000 (PLACEHOLDER_GENERIC), 7001 (PLACEHOLDER_GENERIC), 7002 (PLACEHOLDER_GENERIC), 1000 (FORAGE_BUSH), 1230 (PLACEHOLDER_WATER_TILE), 1500 (RELIC), 8000 (SEA_ROCKS_A), 8001 (PLANT_BUSH).
>
> Lines 812 to 835:
> ```rms
> create_object RELIC
>     {
>       place_on_specific_land_id 500
>       set_gaia_object_only
>         number_of_objects 2
>         temp_min_distance_group_placement 24
>
>       max_distance_to_players 20
>       set_circular_placement
>       terrain_to_place_on BASE_TERRAIN
>
>       ignore_terrain_restrictions
>       max_distance_to_other_zones 4
>       avoid_forest_zone 2
>       avoid_cliff_zone 2
>       min_distance_to_map_edge 2
>
>       actor_area 1500
>       actor_area_radius RELIC_ACTOR_AREA_RADIUS
>
>       avoid_actor_area 10102 /* Minimum Primary Forage Bush Distance */
>       avoid_actor_area 10202 /* Minimum Primary Gold Distance */
>       avoid_actor_area 10302 /* Minimum Primary Stone Distance */
>     }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the numbers of players in order and takes the first that is true. For four players nothing changes. `temp_min_distance_group_placement` keeps the groups of one block apart.

Instead of lines 812 to 835:
```rms
    create_object RELIC
    {
      place_on_specific_land_id 500
      set_gaia_object_only

      if 1_PLAYER_GAME
        number_of_objects 4
        temp_min_distance_group_placement 12
      elseif 2_PLAYER_GAME
        number_of_objects 3
        temp_min_distance_group_placement 18
      else
        number_of_objects 2
        temp_min_distance_group_placement 24
      endif

      max_distance_to_players 20
      set_circular_placement
      terrain_to_place_on BASE_TERRAIN

      ignore_terrain_restrictions
      max_distance_to_other_zones 4
      avoid_forest_zone 2
      avoid_cliff_zone 2
      min_distance_to_map_edge 2

      actor_area 1500
      actor_area_radius RELIC_ACTOR_AREA_RADIUS

      avoid_actor_area 10102 /* Minimum Primary Forage Bush Distance */
      avoid_actor_area 10202 /* Minimum Primary Gold Distance */
      avoid_actor_area 10302 /* Minimum Primary Stone Distance */
    }
```

---

[Next page](grow_v1_03.md)
