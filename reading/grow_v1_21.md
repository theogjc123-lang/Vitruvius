# For the next class: a finished map grows, piece by piece, page 21 of 34

### 430

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Look at `if ENABLE_CLIFFS / else`. We also want to play this on Tiny and on the largest maps. Let the numbers follow the size.
>
> The script has 202,850 characters in 7,129 lines. What stands where:
> 1-1921 before the first section: 0 blocks, 75 `if`
> 1922-2237 <PLAYER_SETUP>: 0 blocks, 7 `if`
> 2238-2279 <LAND_GENERATION>: 2 blocks, 0 `if`
> 2280-2310 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 2311-2330 <CLIFF_GENERATION>: 0 blocks, 2 `if`
>   2312-2316 if THEME_AFRICAN / THEME_EASTERN
>   2318-2329 if ENABLE_CLIFFS / else
> 2331-2947 <TERRAIN_GENERATION>: 78 blocks, 1 `if`
> 2948-7129 <OBJECTS_GENERATION>: 143 blocks, 61 `if`
>
> Names that exist: ENABLE_CLIFFS, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF, LIMIT_GENERATION.
>
> Actor areas that are taken: 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1300 (HOUSE), 1310 (BARRACKS), 1320 (BLACKSMITH), 500 (BOULDER_A), 501 (BOULDER_A), 502 (PLANT_DEAD), 101 (RELIC).
>
> Lines 2318 to 2329:
> ```rms
> if ENABLE_CLIFFS
>       min_number_of_cliffs 5734
>       max_number_of_cliffs 5734
>
>     min_length_of_cliff 1
>     max_length_of_cliff 4
>     cliff_curliness 80
>     min_distance_cliffs 0
> else
>     min_number_of_cliffs 0
>     max_number_of_cliffs 0
> endif
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 2318 to 2329:
```rms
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

### 431

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Every builder needs a little wood at hand. Add single trees. I think of this: reed tree, as many as find room for every player, at least 85 tiles from the players.
>
> The script has 18,936 characters in 928 lines. What stands where:
> 1-5 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 6-19 <LAND_GENERATION>: 1 blocks, 0 `if`
> 20-928 <OBJECTS_GENERATION>: 90 blocks, 1 `if`
>   ... more ...
>   480-489 create_object STONE for every player
>   490-499 create_object REED_TREE for every player
>   500-509 create_object FORAGE for every player
>   510-519 create_object GOLD for every player
>   520-529 create_object STONE for every player
>   530-539 create_object REED_TREE for every player
>   540-549 create_object FORAGE for every player
>   550-559 create_object GOLD for every player
>   560-569 create_object STONE for every player
>   570-579 create_object REED_TREE for every player
>   580-589 create_object FORAGE for every player
>   590-599 create_object GOLD for every player
>   600-609 create_object STONE for every player
>   610-619 create_object REED_TREE for every player
>   620-629 create_object FORAGE for every player
>   630-639 create_object GOLD for every player
>   640-649 create_object STONE for every player
>   650-659 create_object REED_TREE for every player
>   660-669 create_object FORAGE for every player
>   670-679 create_object GOLD for every player
>   680-689 create_object STONE for every player
>   690-699 create_object REED_TREE for every player
>   700-709 create_object FORAGE for every player
>   710-719 create_object GOLD for every player
>   720-729 create_object STONE for every player
>   730-739 create_object REED_TREE for every player
>   740-749 create_object FORAGE for every player
>   750-759 create_object GOLD for every player
>   760-769 create_object STONE for every player
>   770-779 create_object REED_TREE for every player
>   780-789 create_object FORAGE for every player
>   790-799 create_object GOLD for every player
>   800-809 create_object STONE for every player
>   810-819 create_object REED_TREE for every player
>   820-829 create_object FORAGE for every player
>   830-839 create_object GOLD for every player
>   840-849 create_object STONE for every player
>   850-859 create_object FORAGE for every player
>   860-869 create_object GOLD for every player
>   870-879 create_object STONE for every player
>   880-889 create_object REED_TREE for every player
>   890-899 create_object FORAGE for every player
>   900-909 create_object GOLD for every player
>   910-919 create_object STONE for every player
>   920-928 create_object REED_TREE for every player
>
> Names that exist: REED_TREE = 1350.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

After line 849:
```rms
create_object REED_TREE
{
  number_of_objects 9320
  set_place_for_every_player
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 85
  max_distance_to_players 85
  resource_delta 50
}
```

---

### 432

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: A lone scout should be in danger. Add predators. I think of this: jaguar: 2 for every player, at least 30 tiles from the players.
>
> The script has 15,107 characters in 723 lines. What stands where:
> 1-3 before the first section: 0 blocks, 0 `if`
> 4-14 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 15-18 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 19-31 <LAND_GENERATION>: 1 blocks, 0 `if`
> 32-124 <TERRAIN_GENERATION>: 10 blocks, 0 `if`
> 125-656 <OBJECTS_GENERATION>: 24 blocks, 16 `if`
>   133-139 create_object TOWN_CENTER for every player
>   141-146 create_object VILLAGER for every player
>   148-154 create_object SCOUT for every player
>   155-177 if REGICIDE: VILLAGER, KING, CASTLE
>   179-183 dice: RELICCOOL, RELICFEW, RELICBAD
>   185-215 create_object RELIC
>   221-232 create_object FORAGE for every player
>   236-247 create_object GOLD for every player
>   251-262 create_object GOLD for every player
>   266-277 create_object GOLD for every player
>   281-292 create_object STONE for every player
>   296-307 create_object STONE for every player
>   311-320 create_object TURKEY for every player
>   322-331 create_object TURKEY for every player
>   333-343 create_object DEER for every player
>   345-353 create_object JAVELINA for every player
>   355-362 create_object JAVELINA for every player
>   364-376 if LARGE_MAP: FORAGE
>   378-390 if HUGE_MAP: FORAGE
>   392-404 if GIGANTIC_MAP: FORAGE
>   406-417 if TINY_MAP: GOLD
>   419-430 if SMALL_MAP: GOLD
>   432-444 if MEDIUM_MAP: GOLD
>   446-458 if LARGE_MAP: GOLD
>   460-472 if HUGE_MAP: GOLD
>   474-486 if GIGANTIC_MAP: GOLD
>   488-500 if TINY_MAP: STONE
>   502-514 if SMALL_MAP: STONE
>   516-528 if MEDIUM_MAP: STONE
>   530-542 if LARGE_MAP: STONE
>   544-556 if HUGE_MAP: STONE
>   558-570 if GIGANTIC_MAP: STONE
>   572-580 create_object PALMTREE for every player
>   581-589 create_object PALMTREE for every player
>   591-595 create_object MACAW
>   597-613 create_object JAGUAR
>   615-624 create_object JAVELINA for every player
>   626-632 create_object PALMTREE
>   634-638 create_object PLANTS
>   640-646 create_object JUNGLETREE
>   648-653 create_object SHORE_FISH
> 657-666 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 667-676 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 677-723 <CONNECTION_GENERATION>: 2 blocks, 0 `if`
>
> Names that exist: RELICBAD, RELICFEW, RELICCOOL, TURK_YUCATAN.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

After line 363:
```rms
create_object JAGUAR
{
  number_of_objects          2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    30
  max_distance_to_players    40
}
```

---

### 433

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The ground looks painted with one brush. Mix it. I think of this: outside terrain, 100 percent in 512 clumps.
>
> The script has 192,505 characters in 6,622 lines. What stands where:
> 1-1886 before the first section: 0 blocks, 75 `if`
> 1887-2207 <PLAYER_SETUP>: 0 blocks, 5 `if`
> 2208-2286 <LAND_GENERATION>: 4 blocks, 0 `if`
> 2287-2317 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 2318-2614 <TERRAIN_GENERATION>: 31 blocks, 1 `if`
>   2319-2335 if THEME_AMERICAN / THEME_COLD / THEME_AFRICAN / THEME_EASTERN / THEME_TROPICAL / ...
>   2338-2344 create_terrain OUTSIDE_FOREST
>   2346-2353 create_terrain OUTSIDE_FOREST_VARIATION
>   2355 if COLLAPSE
>     2356-2363 create_terrain OUTSIDE_FOREST
>     2365-2372 create_terrain OUTSIDE_FOREST
>     2374-2381 create_terrain OUTSIDE_FOREST
>     2383-2390 create_terrain OUTSIDE_FOREST
>     2392-2399 create_terrain OUTSIDE_FOREST
>     2401-2408 create_terrain OUTSIDE_FOREST
>     2410-2417 create_terrain OUTSIDE_FOREST
>     2419-2426 create_terrain OUTSIDE_FOREST
>     2428-2435 create_terrain OUTSIDE_FOREST
>     2437-2444 create_terrain OUTSIDE_FOREST
>     2446-2453 create_terrain OUTSIDE_FOREST
>     2455-2462 create_terrain OUTSIDE_FOREST
>     2464-2471 create_terrain OUTSIDE_FOREST
>     2473-2480 create_terrain OUTSIDE_FOREST
>     2482-2489 create_terrain OUTSIDE_FOREST
>     2491-2498 create_terrain OUTSIDE_FOREST
>     2500-2507 create_terrain OUTSIDE_FOREST
>     2509-2516 create_terrain OUTSIDE_FOREST
>     2518-2525 create_terrain OUTSIDE_FOREST
>     2527-2534 create_terrain OUTSIDE_FOREST
>     2536-2543 create_terrain OUTSIDE_FOREST
>     2545-2552 create_terrain OUTSIDE_FOREST
>     2554-2561 create_terrain OUTSIDE_FOREST
>     2563-2570 create_terrain OUTSIDE_FOREST
>   2571 endif of COLLAPSE
>   2573-2579 create_terrain OUTSIDE_RING_BLEND
>   2581-2587 create_terrain OUTSIDE_TERRAIN
>   2589-2597 create_terrain BASE_BLEND_A
>   2599-2605 create_terrain BASE_TERRAIN
>   2607-2613 create_terrain BASE_TERRAIN
> 2615-2625 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 2626-6622 <OBJECTS_GENERATION>: 129 blocks, 59 `if`
>
> Names that exist: OUTSIDE_RING = 40, OUTSIDE_TERRAIN = 6, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF.
>
> Actor areas that are taken: 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1310 (BARRACKS), 1320 (BLACKSMITH), 500 (NUBIAN_PYRAMID), 501 (RUG), 502 (CACTUS), 503 (ANIMAL_SKELETON), 101 (RELIC).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

After line 2336:
```rms
  create_terrain OUTSIDE_TERRAIN
  {
    base_terrain OUTSIDE_RING
    land_percent 100
    number_of_clumps 512
    spacing_to_other_terrain_types 1
  }
```

---

### 434

> **They ask:** The herds are missing. Add them for every player. I think of this: sheep: 5 for every player, at least 6 tiles from the players; sheep: 1 for every player, at least 12 tiles from the players. Give me the whole map.
>
> > *[Map of 8,557 characters, whole in the lesson itself.]*

**Vitruvius:** > *[Map of 9,009 characters, whole in the lesson itself.]*

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player. The rest is as it was. I have read it, not played it.

---

### 435

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: There is too little forest. Add more. I think of this: forest a, 100 percent in 9320 clumps.
>
> The script has 46,563 characters in 1,736 lines. What stands where:
> 1-637 before the first section: 0 blocks, 37 `if`
> 638-675 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 676-769 <LAND_GENERATION>: 1 blocks, 5 `if`
> 770-811 <ELEVATION_GENERATION>: 1 blocks, 1 `if`
> 812-993 <TERRAIN_GENERATION>: 17 blocks, 1 `if`
>   814-818 if SNOWY_BIOME / SAVANNAH_BIOME / JUNGLE_BIOME / AUTUMN_BIOME
>   821-829 create_terrain MED_WATER
>   830-838 create_terrain DEEP_WATER
>   840-847 create_terrain LAND_A
>   849-856 create_terrain PLACEHOLDER_TERRAIN
>   858-864 create_terrain LAND_A
>   865-871 create_terrain LAND_A
>   875-888 create_terrain LAND_A
>   891-906 create_terrain FOREST_A
>   909-916 create_terrain LAND_A
>   919-927 create_terrain FOREST_A
>   930-937 create_terrain LAND_B
>   939-946 create_terrain LEAF_TYPE
>   949-957 create_terrain FOREST_A
>   960-967 create_terrain LAND_C
>   968-975 create_terrain LAND_D
>   978-984 create_terrain FOREST_B
>   985-991 create_terrain FOREST_C
> 994-1097 <CONNECTION_GENERATION>: 4 blocks, 1 `if`
> 1098-1736 <OBJECTS_GENERATION>: 34 blocks, 4 `if`
>
> Names that exist: FOREST_A = 13, LAND_A = 14, MASKING_UNIT = 127, OUTLAW = 158, REED_TREE = 1350, BEACH_ICY = 37, ROAD_KOTH = 40, SPECIAL_CENTER, ISLAND_27, ISLAND_26, ISLAND_25, SHORE_FISH_TYPE = 69, SECONDARY_FISH_TYPE = 455, FISH_TYPE = 458, BIRD_TYPE = 816, PREDATOR_TYPE = 126.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`. `set_avoid_player_start_areas` keeps it away from the towns.

After line 872:
```rms
/* generate black-forest-like conditions */
create_terrain FOREST_A
{
  base_terrain LAND_A
  spacing_to_other_terrain_types 0
  land_percent 100
  number_of_clumps 9320
  set_avoid_player_start_areas 17
  set_scale_by_groups
}
```

---

### 436

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make the ground prettier with small things.
>
> The script has 21,110 characters in 1,018 lines. What stands where:
> 5-8 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 9-60 <LAND_GENERATION>: 2 blocks, 0 `if`
> 61-284 <TERRAIN_GENERATION>: 7 blocks, 5 `if`
> 285-956 <OBJECTS_GENERATION>: 24 blocks, 20 `if`
>   ... more ...
>   371-382 create_object GOLD for every player
>   386-397 create_object STONE for every player
>   401-412 create_object STONE for every player
>   416-456 if TROPICAL_MAP / else: TURKEY, SHEEP
>   458-476 if TROPICAL_MAP / else: JAGUAR, WOLF
>   482-493 if TINY_MAP: GOLD
>   495-506 if SMALL_MAP: GOLD
>   508-520 if MEDIUM_MAP: GOLD
>   522-534 if LARGE_MAP: GOLD
>   536-548 if HUGE_MAP: GOLD
>   550-562 if GIGANTIC_MAP: GOLD
>   566-578 if TINY_MAP: STONE
>   580-592 if SMALL_MAP: STONE
>   594-606 if MEDIUM_MAP: STONE
>   608-620 if LARGE_MAP: STONE
>   622-634 if HUGE_MAP: STONE
>   636-648 if GIGANTIC_MAP: STONE
>   650 if DESERT_MAP
>     651-659 create_object PALMTREE for every player
>     660-668 create_object PALMTREE for every player
>   669 elseif ALPINE_MAP
>     670-678 create_object PINETREE for every player
>     679-687 create_object PINETREE for every player
>   688 elseif ASIAN_MAP
>     689-697 create_object BAMBOO_TREE for every player
>     698-706 create_object PINETREE for every player
>   707 elseif TROPICAL_MAP
>     708-716 create_object PALMTREE for every player
>     717-725 create_object OAKTREE for every player
>   726 elseif FROZEN_MAP
>     727-735 create_object SNOWPINETREE for every player
>     736-744 create_object SNOWPINETREE for every player
>   745 else
>     746-754 create_object OAKTREE for every player
>     755-763 create_object OAKTREE for every player
>   764 endif of DESERT_MAP
>   766-778 if TROPICAL_MAP / else: MACAW, HAWK
>   780-814 if TROPICAL_MAP / else: JAGUAR, WOLF
>   816-836 if TROPICAL_MAP / else: TURKEY, SHEEP
>   838-862 if ASIAN_MAP / ALPINE_MAP / else: BAMBOO_TREE, PINETREE, OAKTREE
>   865-871 create_object FISH
>   873-925 if ALPINE_MAP / ASIAN_MAP / else: SALMON, SNAPPER, TUNA, DORADO
>   927-933 create_object SHORE_FISH
>   935-943 create_object MARLIN1
>   945-953 create_object MARLIN2
> 957-973 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 974-983 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 984-1018 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: ALPINE_MAP, ASIAN_MAP.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_scaling_to_map_size` makes the number grow with the map.

After line 863:
```rms
create_object SKELETON
{
  number_of_objects               20
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players          8
  place_on_specific_land_id        4
}
```

---

### 437

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The map knows Regicide already. Now add the part with villager, king, castle for it.
>
> The script has 26,945 characters in 1,260 lines. What stands where:
> 1-9 before the first section: 0 blocks, 0 `if`
> 10-13 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 14-77 <LAND_GENERATION>: 1 blocks, 0 `if`
> 78-395 <TERRAIN_GENERATION>: 6 blocks, 5 `if`
> 396-1178 <OBJECTS_GENERATION>: 42 blocks, 18 `if`
>   400-406 create_object TOWN_CENTER for every player
>   408-413 create_object VILLAGER for every player
>   415-421 create_object SCOUT for every player
>   423-428 create_object RELIC
>   435-446 create_object FORAGE for every player
>   450-461 create_object GOLD for every player
>   465-476 create_object GOLD for every player
>   480-491 create_object GOLD for every player
>   495-506 create_object STONE for every player
>   510-521 create_object STONE for every player
>   525-537 if TINY_MAP: GOLD
>   539-550 if SMALL_MAP: GOLD
>   552-564 if MEDIUM_MAP: GOLD
>   566-578 if LARGE_MAP: GOLD
>   580-592 if HUGE_MAP: GOLD
>   594-606 if GIGANTIC_MAP: GOLD
>   610-622 if TINY_MAP: STONE
>   624-636 if SMALL_MAP: STONE
>   638-650 if MEDIUM_MAP: STONE
>   652-664 if LARGE_MAP: STONE
>   666-678 if HUGE_MAP: STONE
>   680-692 if GIGANTIC_MAP: STONE
>   694-706 if LARGE_MAP: FORAGE
>   708-720 if HUGE_MAP: FORAGE
>   722-734 if GIGANTIC_MAP: FORAGE
>   736-744 create_object WOLF for every player
>   746-756 create_object WOLF
>   760-768 create_object SHEEP for every player
>   770-779 create_object SHEEP for every player
>   781-791 create_object DEER for every player
>   793-801 create_object BOAR for every player
>   803-810 create_object BOAR for every player
>   814-821 if GOLDENHILL / else
>   823-850 create_object RELIC
>   854-859 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE, WHAT_IS_THAT
>   861-906 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / WHAT_IS_THAT: HAWK, MACAW, STORMY_DOG
>   908-956 if DESERT_MAP / ALPINE_MAP / FROZEN_MAP / ASIAN_MAP / TROPICAL_MAP / ...: PALMTREE, PINETREE, SNOWPINETREE, BAMBOO_TREE and 1 more
>   960 if DESERT_MAP
>     961-967 create_object DORADO
>     968-974 create_object SNAPPER
>   975 elseif ALPINE_MAP
>     976-982 create_object SALMON
>     983-989 create_object SNAPPER
>   990 elseif FROZEN_MAP
>     991-997 create_object SALMON
>   ... more ...
> 1179-1199 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 1200-1209 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 1210-1260 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: STORMY_DOG = 862, WHAT_IS_THAT, AVIAN_SQUAD_THREE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_ONE, RELICBAD, RELICFEW, RELICCOOL, TROPICAL_MAP, FROZEN_MAP, ASIAN_MAP, ALPINE_MAP, DESERT_MAP.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** All of it stands in `if REGICIDE`, so every other game stays as it was. `set_place_for_every_player` gives the same to each player.

After line 431:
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

---

### 438

> **They ask:** Every builder needs a little wood at hand. Add single trees. I think of this: tree: 2 for every player, at least 4 tiles from the players; tree: 3 for every player, at least 6 tiles from the players.
>
> > *[Map of 12,025 characters, whole in the lesson itself.]*

**Vitruvius:** After the second block `create_object SHORE_FISH`, put this in:

```rms
create_object TREE
{
    number_of_objects             2
    set_gaia_object_only
    set_place_for_every_player
    min_distance_to_players       4
    max_distance_to_players       5
    min_distance_group_placement  2
}
create_object TREE
{
    number_of_objects             3
    set_gaia_object_only
    set_place_for_every_player
    min_distance_to_players       6
   max_distance_to_players       8
    min_distance_group_placement  2
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player. I have read it, not played it.

---

### 439

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Look at `create_player_lands`. Make this fit for every map size.
>
> The script has 45,297 characters in 1,492 lines. What stands where:
> 1-325 before the first section: 0 blocks, 3 `if`
> 326-350 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 351-489 <LAND_GENERATION>: 10 blocks, 0 `if`
>   352 base_terrain BASE_TERRAIN
>   354-365 create_land
>   367-379 create_land
>   381-393 create_land
>   395-407 create_land
>   409-421 create_land
>   423-435 create_land
>   437-449 create_land
>   451-463 create_land
>   465-477 create_land
>   479-488 create_player_lands
> 490-499 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 500-503 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 504-1002 <TERRAIN_GENERATION>: 77 blocks, 2 `if`
> 1003-1492 <OBJECTS_GENERATION>: 12 blocks, 5 `if`
>
> Names that exist: BASE_TERRAIN = 124, AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_CAA_A = 7000, RELIC_TYPE_UNRESTRICTED, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 0, RIPARIAN_SPACING = 2, RIPARIAN_GROUPS = (1, HUNTABLE_SMALL_GROUPS = 1, HUNTABLE_SMALL_COUNT = 8, HUNTABLE_GROUPS = 1, HUNTABLE_COUNT = 4, GAME_CHICKEN, GAME_HUNTABLE.
>
> Actor areas that are taken: 7000 (PLACEHOLDER_GENERIC), 1035 (HERDABLE_B), 1040 (HUNTABLE_SMALL_B), 1060 (FURBEARER_B), 8000 (PLACEHOLDER_HYBRID_TILE), 8001 (STUMP_OBJECT).
>
> Lines 479 to 488:
> ```rms
> create_player_lands
>   {
>     terrain_type BASE_TERRAIN
>     number_of_tiles 2048
>     base_size 18
>     set_circular_base
>     clumping_factor 15
>     other_zone_avoidance_distance 2
>       circle_radius 42 2
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 479 to 488:
```rms
  create_player_lands
  {
    terrain_type BASE_TERRAIN
    number_of_tiles 2048
    base_size 18
    set_circular_base
    clumping_factor 15
    other_zone_avoidance_distance 2

    if MAPSIZE_MINI
      circle_radius 42 0
    elseif MAPSIZE_TINY
      circle_radius 42 1
    elseif MAPSIZE_SMALL
      circle_radius 42 1
    elseif MAPSIZE_MEDIUM
      circle_radius 42 2
    elseif MAPSIZE_NORMAL
      circle_radius 42 3
    elseif MAPSIZE_LARGE
      circle_radius 42 4
    elseif MAPSIZE_HUGE
      circle_radius 41 5
    elseif MAPSIZE_GIANT
      circle_radius 41 6
    elseif MAPSIZE_MASSIVE
      circle_radius 41 6
    elseif MAPSIZE_ENORMOUS
      circle_radius 40 6
    elseif MAPSIZE_COLOSSAL
      circle_radius 40 6
    elseif MAPSIZE_INCREDIBLE
      circle_radius 40 6
    elseif MAPSIZE_MONSTROUS
      circle_radius 39 6
    elseif MAPSIZE_LUDICROUS
      circle_radius 39 6
    endif
  }
```

---

### 440

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add the connections between the lands.
>
> The script has 39,978 characters in 1,354 lines. What stands where:
> 1-666 before the first section: 0 blocks, 44 `if`
> 667-702 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 703-836 <LAND_GENERATION>: 14 blocks, 0 `if`
> 837-841 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 842-998 <TERRAIN_GENERATION>: 16 blocks, 1 `if`
> 999-1354 <OBJECTS_GENERATION>: 24 blocks, 2 `if`
>
> Names that exist: TERTIARY_FOREST_TYPE = 10, SECONDARY_FOREST_TYPE = 10, PRIMARY_FOREST_TYPE = 13, ISLAND_LAND_TYPE = 0, QUATERNARY_LAND_TYPE = 9, TERTIARY_LAND_TYPE = 6, SECONDARY_LAND_TYPE = 3, PRIMARY_LAND_TYPE = 14, SINGLE_PLAYER_VERSION, DEEP_FISH_TYPE = 451, SHORE_FISH_TYPE = 69, SECONDARY_FISH_TYPE = 455, FISH_TYPE = 458, BIRD_TYPE = 816, DEER_TYPE = 65, BOAR_TYPE = 48.
>
> Actor areas that are taken: 101 (BERRY_TYPE), 102 (GOLD), 103 (GOLD), 104 (GOLD), 105 (STONE), 106 (STONE).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 996:
```rms
<CONNECTION_GENERATION>

#const BEACH_ICY 37

accumulate_connections

create_connect_all_players_land {
  if SINGLE_PLAYER_VERSION
    replace_terrain WATER SHALLOW
    replace_terrain MED_WATER SHALLOW
  endif
  replace_terrain BEACH SHALLOW
  replace_terrain BEACH_ICY SHALLOW
  replace_terrain PRIMARY_LAND_TYPE SHALLOW
  replace_terrain SECONDARY_LAND_TYPE SHALLOW
  replace_terrain TERTIARY_LAND_TYPE SHALLOW
  replace_terrain QUATERNARY_LAND_TYPE SHALLOW
  replace_terrain PRIMARY_FOREST_TYPE SHALLOW
  replace_terrain SECONDARY_FOREST_TYPE SHALLOW
  replace_terrain TERTIARY_FOREST_TYPE SHALLOW

  terrain_cost WATER 1
  if SINGLE_PLAYER_VERSION
    terrain_cost MED_WATER 10
    terrain_cost DEEP_WATER 15
  else
    terrain_cost MED_WATER 1
    terrain_cost DEEP_WATER 1
  endif
  terrain_cost BEACH 12
  terrain_cost BEACH_ICY 12
  terrain_cost PRIMARY_LAND_TYPE 12
  terrain_cost SECONDARY_LAND_TYPE 12
  terrain_cost TERTIARY_LAND_TYPE 12
  terrain_cost QUATERNARY_LAND_TYPE 12
  terrain_cost ISLAND_LAND_TYPE 15
  terrain_cost PRIMARY_FOREST_TYPE 15
  terrain_cost SECONDARY_FOREST_TYPE 15
  terrain_cost TERTIARY_FOREST_TYPE 15

  terrain_size PRIMARY_LAND_TYPE 3 1
  terrain_size SECONDARY_LAND_TYPE 3 1
  terrain_size TERTIARY_LAND_TYPE 3 1
  terrain_size QUATERNARY_LAND_TYPE 3 1
  terrain_size PRIMARY_FOREST_TYPE 2 0
  terrain_size SECONDARY_FOREST_TYPE 2 0
  terrain_size TERTIARY_FOREST_TYPE 2 0
}

create_connect_all_lands {
  replace_terrain WATER SHALLOW
  replace_terrain MED_WATER SHALLOW

  terrain_cost WATER 12
  terrain_cost MED_WATER 12
  terrain_cost DEEP_WATER 0
  terrain_cost BEACH 12
  terrain_cost BEACH_ICY 12
  terrain_cost PRIMARY_LAND_TYPE 1
  terrain_cost SECONDARY_LAND_TYPE 1
  terrain_cost TERTIARY_LAND_TYPE 1
  terrain_cost QUATERNARY_LAND_TYPE 1
  terrain_cost ISLAND_LAND_TYPE 1
  terrain_cost PRIMARY_FOREST_TYPE 1
  terrain_cost SECONDARY_FOREST_TYPE 1
  terrain_cost TERTIARY_FOREST_TYPE 1

  terrain_size WATER 3 1
  terrain_size MED_WATER 3 1
}
```

---

### 441

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: There is too little forest. Add more.
>
> The script has 29,336 characters in 975 lines. What stands where:
> 1-79 before the first section: 0 blocks, 2 `if`
> 80-96 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 97-118 <LAND_GENERATION>: 2 blocks, 0 `if`
> 119-131 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 132-135 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 136-340 <TERRAIN_GENERATION>: 19 blocks, 0 `if`
>   137 #include_drs includes/colour.inc
>   138 color_correction COLOUR_MOOD
>   140-147 create_terrain BASE_TERRAIN
>   149-158 create_terrain SPAWN_FOREST
>   160-169 create_terrain SPAWN_FOREST
>   171-179 create_terrain SPAWN_FOREST_VARIATION_A
>   181-188 create_terrain SPAWN_FOREST_VARIATION_B
>   190-197 create_terrain SPAWN_FOREST
>   199-211 create_terrain SPAWN_TERRAIN
>   213-221 create_terrain SHALLOW
>   223-231 create_terrain WATER_MEDIUM
>   233-242 create_terrain WATER_DEEP
>   245-253 create_terrain WATER_AZURE
>   255-263 create_terrain SPAWN_BLEND_A
>   265-273 create_terrain SPAWN_BLEND_A
>   275-284 create_terrain SPAWN_BLEND_B
>   286-295 create_terrain SPAWN_BLEND_C
>   297-305 create_terrain SPAWN_BLEND_D
>   307-315 create_terrain SPAWN_BLEND_E
>   317-327 create_terrain SPAWN_BLEND_F
>   329-339 create_terrain SPAWN_BLEND_F
> 341-975 <OBJECTS_GENERATION>: 15 blocks, 4 `if`
>
> Names that exist: BEACH_TERRAIN = 52, AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_TYPE_BALANCED, STRAGGLER_GROUPS = 16, PREDATOR_GROUPS = 8, REEDS_SPACING = 12, LUREABLE_ADDITIONAL_COUNT = 2, LUREABLE_COUNT = 3, HUNTABLE_DISTANCE = 16, HUNTABLE_GROUPS = 2, HUNTABLE_COUNT = 4, HERDABLE_GROUPS = 3, HERDABLE_COUNT = 3, HERDABLE_STARTING_COUNT_SIX.
>
> Actor areas that are taken: 7000 (PLACEHOLDER_GENERIC), 1000 (FORAGE_BUSH), 11000 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1040 (HUNTABLE_SMALL_B), 1045 (HUNTABLE_B), 1300 (FELLED_TREE), 0 (STUMP), 8000 (OLD_STONE_HEAD).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

After line 243:
```rms
  create_terrain SHALLOWS_MANGROVE
  {
    base_terrain WATER_SHALLOW
    number_of_tiles 128
    number_of_clumps 48
    set_scale_by_groups
    terrain_mask 1
    beach_terrain BEACH_TERRAIN
  }
```

---

### 442

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: It is flat as a table. Add hills.
>
> The script has 45,796 characters in 1,706 lines. What stands where:
> 1-637 before the first section: 0 blocks, 37 `if`
> 638-675 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 676-771 <LAND_GENERATION>: 1 blocks, 5 `if`
> 772-963 <TERRAIN_GENERATION>: 18 blocks, 1 `if`
> 964-1067 <CONNECTION_GENERATION>: 4 blocks, 1 `if`
> 1068-1706 <OBJECTS_GENERATION>: 34 blocks, 4 `if`
>
> Names that exist: ROAD_KOTH = 40, SPECIAL_CENTER, LEAF_TYPE = 14, MASKING_UNIT = 127, OUTLAW = 158, REED_TREE = 1350, BEACH_ICY = 37, ISLAND_27, ISLAND_26, ISLAND_25, SHORE_FISH_TYPE = 69, SECONDARY_FISH_TYPE = 455, FISH_TYPE = 458, BIRD_TYPE = 816, PREDATOR_TYPE = 126, DEER_TYPE = 65.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 769:
```rms
<ELEVATION_GENERATION>

create_elevation 3
{
  enable_balanced_elevation
  base_terrain LEAF_TYPE
  if TINY_MAP      number_of_clumps 8
  elseif SMALL_MAP  number_of_clumps 10
  elseif MEDIUM_MAP  number_of_clumps 12
  elseif LARGE_MAP  number_of_clumps 16
  elseif HUGE_MAP    number_of_clumps 20
  elseif GIGANTIC_MAP number_of_clumps 24
  elseif LUDIKRIS_MAP  number_of_clumps 36
  endif
  start_random
    percent_chance 10  number_of_tiles 3000
    percent_chance 20  number_of_tiles 2500
    percent_chance 50  number_of_tiles 2000
    percent_chance 20  number_of_tiles 1500
  end_random
  if DE_AVAILABLE set_scale_by_size
  else      set_scale_by_groups
  endif
  spacing 5
}

/* in ctr or koth */
if SPECIAL_CENTER
  if LUDIKRIS_MAP    create_elevation 7
  elseif GIGANTIC_MAP  create_elevation 6
  elseif HUGE_MAP    create_elevation 5
  else        create_elevation 4
  endif
  {
    base_terrain ROAD_KOTH
    number_of_tiles 99999
    number_of_clumps 9320
    spacing 2
  }
endif
```

---

### 443

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add patches of other ground. I think of this: med water, 25 percent in 10 clumps; deep water, 9 percent in 6 clumps.
>
> The script has 20,935 characters in 1,000 lines. What stands where:
> 2-7 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 8-135 <LAND_GENERATION>: 2 blocks, 6 `if`
> 136-147 <TERRAIN_GENERATION>: 1 blocks, 0 `if`
>   139-146 create_terrain FOREST
> 148-221 <ELEVATION_GENERATION>: 0 blocks, 7 `if`
> 222-1000 <OBJECTS_GENERATION>: 18 blocks, 25 `if`
>
> Names that exist: APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP, STONELIKESHIT.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

After line 137:
```rms
create_terrain MED_WATER
{
base_terrain WATER
number_of_clumps               10
spacing_to_other_terrain_types 2
land_percent 25
}

create_terrain DEEP_WATER
{
base_terrain MED_WATER
number_of_clumps               6
spacing_to_other_terrain_types 3
land_percent 9
}
```

---

### 444

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Every player should have a herd.
>
> The script has 16,379 characters in 661 lines. What stands where:
> 1-12 before the first section: 0 blocks, 0 `if`
> 13-48 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 49-94 <LAND_GENERATION>: 4 blocks, 0 `if`
> 95-227 <TERRAIN_GENERATION>: 32 blocks, 0 `if`
> 228-661 <OBJECTS_GENERATION>: 32 blocks, 2 `if`
>   231-239 create_object BLANKOBJECT for every player
>   240-249 create_object BIRCH_TREE for every player
>   251-259 create_object BLANKOBJECT for every player
>   260-269 create_object BIRCH_TREE for every player
>   271-279 create_object BLANKOBJECT
>   280-289 create_object BIRCH_TREE
>   291-299 create_object BLANKOBJECT
>   300-309 create_object BIRCH_TREE
>   311-316 create_object RELIC
>   318-325 create_object BIRCH_TREE
>   329-332 create_object PAGAN_SHRINE for every player
>   334-341 create_object TOWN_CENTER for every player
>   343-356 create_object DLC_ORANGEBUSH for every player
>   358-372 create_object STONE for every player
>   374-389 create_object GOLD for every player
>   391-396 create_object VILLAGER for every player
>   397-399 if REGICIDE / else: KING, DLC_AOE1PRIEST
>   400 {
>   401 set_place_for_every_player
>   402 min_distance_to_players 3
>   403 find_closest
>   404 avoid_actor_area 777
>   405 actor_area 778
>   406 }
>   409-417 create_object BLANKOBJECT for every player
>   419-430 create_object BOAR for every player
>   432-445 create_object SHEEP for every player
>   447-460 create_object DEER for every player
>   462-472 create_object RELIC for every player
>   475-487 create_object DLC_ORANGEBUSH
>   489-502 create_object STONE
>   504-518 create_object GOLD
>   520-535 create_object FORAGE
>   537-550 create_object DEER
>   552-561 create_object WOLF for every player
>   567-580 create_object FORAGE
>   582-595 create_object GOLD
>   597-610 create_object STONE
>   612-642 if TINY_MAP / else: SHEEP, DEER, BOAR
>   645-655 create_object DLC_BEAR
>   658-661 create_object FALCON
>
> Names that exist: PAGAN_SHRINE = 1712, PRIEST_WITH_RELIC = 1400, FALCON = 1056, BLANKOBJECT = 647, DIRT_MUD = 76, UNDERBRUSH = 71, OAK_BUSH_FOREST = 20.
>
> Actor areas that are taken: 6013 (BLANKOBJECT), 6003 (BLANKOBJECT), 6011 (BLANKOBJECT), 6002 (BLANKOBJECT), 901 (TOWN_CENTER), 902 (DLC_ORANGEBUSH), 903 (STONE), 904 (GOLD), 777 (VILLAGER), 778 (DLC_AOE1PRIEST), 6010 (BLANKOBJECT), 801 (DLC_ORANGEBUSH), 802 (STONE), 803 (GOLD), 804 (FORAGE).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

After line 407:
```rms
create_object SHEEP {
  number_of_objects 4
  set_place_for_every_player
  min_distance_to_players 4
  find_closest
  avoid_actor_area 777
  avoid_actor_area 778
}
```

---

### 445

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make the ground more varied. I think of this: snow light, 100 percent in 9320 clumps; snow light, 100 percent in 9320 clumps; snow light, 100 percent in 9320 clumps; snow light, 100 percent in 9320 clumps; snow light, 100 percent in 9320 clumps.
>
> The script has 31,188 characters in 1,269 lines. What stands where:
> 1-5 before the first section: 0 blocks, 0 `if`
> 6-11 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 12-29 <LAND_GENERATION>: 1 blocks, 0 `if`
> 30-62 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 63-104 <CLIFF_GENERATION>: 0 blocks, 1 `if`
> 105-221 <TERRAIN_GENERATION>: 60 blocks, 0 `if`
>   ... more ...
>   145 create_terrain SNOW_LIGHT
>   147 create_terrain SNOW_HEAVY
>   148 create_terrain SNOW_FOREST
>   149 create_terrain SNOW_LIGHT
>   150 create_terrain SNOW_LIGHT
>   151 create_terrain SNOW_LIGHT
>   152 create_terrain SNOW_LIGHT
>   153 create_terrain SNOW_LIGHT
>   155 create_terrain SNOW_HEAVY
>   156 create_terrain SNOW_FOREST
>   157 create_terrain SNOW_LIGHT
>   158 create_terrain SNOW_LIGHT
>   159 create_terrain SNOW_LIGHT
>   160 create_terrain SNOW_LIGHT
>   161 create_terrain SNOW_LIGHT
>   163 create_terrain SNOW_HEAVY
>   164 create_terrain SNOW_FOREST
>   165 create_terrain SNOW_LIGHT
>   166 create_terrain SNOW_LIGHT
>   167 create_terrain SNOW_LIGHT
>   168 create_terrain SNOW_LIGHT
>   169 create_terrain SNOW_LIGHT
>   171 create_terrain SNOW_HEAVY
>   172 create_terrain SNOW_FOREST
>   173 create_terrain SNOW_LIGHT
>   174 create_terrain SNOW_LIGHT
>   175 create_terrain SNOW_LIGHT
>   176 create_terrain SNOW_LIGHT
>   177 create_terrain SNOW_LIGHT
>   179 create_terrain SNOW_HEAVY
>   180 create_terrain SNOW_FOREST
>   181 create_terrain SNOW_LIGHT
>   182 create_terrain SNOW_LIGHT
>   183 create_terrain SNOW_LIGHT
>   184 create_terrain SNOW_LIGHT
>   185 create_terrain SNOW_LIGHT
>   187 create_terrain SNOW_HEAVY
>   188 create_terrain SNOW_FOREST
>   189 create_terrain SNOW
>   190 create_terrain SNOW
>   191 create_terrain SNOW
>   192 create_terrain SNOW
>   195-202 create_terrain UNDERBRUSH_SNOW
>   204-211 create_terrain LEAVES
>   213-220 create_terrain ICYSHORE
> 222-1269 <OBJECTS_GENERATION>: 44 blocks, 15 `if`
>
> Names that exist: SNOW_HEAVY = 74, SNOW_LIGHT = 73, DEATH_MATCH, BLANKOBJECT = 647, UNDERBRUSH_SNOW = 72.
>
> Actor areas that are taken: 8 (LUMBER_CAMP), 71 (VILLAGER), 9 (LUMBER_CAMP), 72 (VILLAGER), 99 (LUMBER_CAMP), 73 (VILLAGER), 80 (BLACKSMITH), 51 (BARRACKS), 1212 (BLANKOBJECT), 61 (GOLD), 62 (GOLD), 63 (STONE), 65 (STONE), 1409 (BLANKOBJECT), 66 (GOLD), 67 (STONE).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

After line 188:
```rms
create_terrain SNOW_LIGHT { base_terrain SNOW_HEAVY land_percent 100 number_of_clumps 9320 }
create_terrain SNOW_LIGHT { base_terrain SNOW_HEAVY land_percent 100 number_of_clumps 9320 }
create_terrain SNOW_LIGHT { base_terrain SNOW_HEAVY land_percent 100 number_of_clumps 9320 }
create_terrain SNOW_LIGHT { base_terrain SNOW_HEAVY land_percent 100 number_of_clumps 9320 }
create_terrain SNOW_LIGHT { base_terrain SNOW_HEAVY land_percent 100 number_of_clumps 9320 }

/* clean up */
create_terrain SNOW { base_terrain SNOW_LIGHT land_percent 100 number_of_clumps 9320 }
```

---

### 446

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The ground looks painted with one brush. Mix it.
>
> The script has 16,537 characters in 817 lines. What stands where:
> 1-6 before the first section: 0 blocks, 0 `if`
> 7-10 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 11-73 <LAND_GENERATION>: 4 blocks, 0 `if`
> 74-155 <TERRAIN_GENERATION>: 3 blocks, 1 `if`
>   81-119 if TROPICAL_MAP / else: JUNGLE, FOREST
>   123-131 create_terrain JUNGLE
>   135-142 create_terrain DIRT
>   146-153 create_terrain GRASS3
> 156-817 <OBJECTS_GENERATION>: 27 blocks, 22 `if`
>
> Names that exist: TROPICAL_MAP.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`. `set_avoid_player_start_areas` keeps it away from the towns.

After line 77:
```rms
create_terrain SHALLOW
{
base_terrain                  WATER
number_of_clumps               9
land_percent                   7
set_scale_by_size
}

create_terrain SHALLOW
{
base_terrain                  WATER
number_of_clumps               15
land_percent                   1
set_scale_by_size
}

create_terrain SHALLOW
{
base_terrain                 GRASS
number_of_clumps               12
land_percent                   4
set_avoid_player_start_areas
set_scale_by_size
}

create_terrain SHALLOW
{
base_terrain                 GRASS
number_of_clumps               20
land_percent                   1
set_avoid_player_start_areas
set_scale_by_size
}

create_terrain MED_WATER
{
base_terrain WATER
number_of_clumps               20
spacing_to_other_terrain_types 2
land_percent 15
}

create_terrain DEEP_WATER
{
base_terrain MED_WATER
number_of_clumps               10
spacing_to_other_terrain_types 2
land_percent 5
}
```

---

### 447

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The players have too little gold or stone at home. Help them, all alike. I think of this: stone: 2 groups of 4 for every player, at least 8 tiles from the players; gold: 2 groups of 4 for every player, at least 10 tiles from the players.
>
> The script has 26,313 characters in 530 lines. What stands where:
> 1-97 before the first section: 0 blocks, 3 `if`
> 98-128 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 129-185 <LAND_GENERATION>: 1 blocks, 0 `if`
> 186-196 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 197-206 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 207-300 <TERRAIN_GENERATION>: 7 blocks, 1 `if`
> 301-324 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 325-530 <OBJECTS_GENERATION>: 21 blocks, 1 `if`
>   327-331 create_object TOWN_CENTER for every player
>   333-338 create_object VILLAGER for every player
>   340-345 create_object SCOUT for every player
>   347-355 create_object ROCK_1
>   357-367 create_object GOLD
>   369-379 create_object STONE
>   381-391 create_object RELIC for every player
>   393-403 create_object STRAGGLER for every player
>   405-409 create_object_group HERDABLES
>   410-420 create_object HERDABLES for every player
>   422-433 create_object KERICEK for every player
>   435-440 create_object MELKARYBA
>   441-446 create_object FISH_A
>   447-452 create_object FISH_B
>   454-464 create_object HUNTABLE
>   466-475 create_object LURABLE_A for every player
>   476-485 create_object LURABLE_B for every player
>   487-494 create_object PREDATOR_A
>   495-502 create_object PREDATOR_B
>   504-508 create_object BIRDS_A
>   509-513 create_object BIRDS_B
>   516-530 if REGICIDE: KING, CASTLE
>
> Names that exist: HERDABLES, ROCK_1 = 623, LENGTH = 80, PH_EXTENDEDSEASONS, PH_ASIAN_B, PH_ASIAN, PH_AFRICAN_E, PH_AFRICAN_B, PH_TROPHICALEAST, PH_TROPHICALSOUTH, PH_FROZEN, PH_AUTUMN_B, PH_AUTUMN, PH_AFRICAN, PH_DESERT, PH_MEDISOUTH.
>
> Actor areas that are taken: 69 (ROCK_1).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

After line 345:
```rms
/* Near Stone */
create_object STONE
{
  number_of_objects           4    /* How many STONE tiles per group */
  number_of_groups           2    /* How many groups of STONE per player */
  set_tight_grouping              /* Grouping type set to tight for this STONE */
  set_gaia_object_only            /* Required for gaia objects placed per-player */
  set_place_for_every_player          /* Places STONE for each player land */
  min_distance_to_players       8    /* Minimum distance of STONE generation from player origin */
  max_distance_to_players       16    /* Maximum distance of STONE generation from player origin */
  avoid_forest_zone           2    /* Avoid FOREST tile to prevent trapped Resource */
  enable_tile_shuffling            /* Increases randomness of object positions */
}
/* Near Gold */
create_object GOLD
{
  number_of_objects           4    /* How many GOLD tiles per group */
  number_of_groups           2    /* How many groups of GOLD per player */
  set_tight_grouping              /* Grouping type set to tight for this GOLD */
  set_gaia_object_only            /* Required for gaia objects placed per-player */
  set_place_for_every_player          /* Places GOLD for each player land */
  min_distance_to_players       10    /* Minimum distance of GOLD generation from player origin */
  max_distance_to_players       16    /* Maximum distance of GOLD generation from player origin */
  min_distance_group_placement     4    /* Minimum distance between group members */
  avoid_forest_zone 2              /* Avoid FOREST tile to prevent trapped Resource */
  enable_tile_shuffling            /* Increases randomness of object positions */
}
```

---

### 448

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The ground looks painted with one brush. Mix it.
>
> The script has 28,451 characters in 957 lines. What stands where:
> 1-83 before the first section: 0 blocks, 2 `if`
> 84-102 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 103-185 <LAND_GENERATION>: 3 blocks, 0 `if`
> 186-222 <ELEVATION_GENERATION>: 4 blocks, 0 `if`
> 223-226 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 227-586 <TERRAIN_GENERATION>: 98 blocks, 0 `if`
>   ... more ...
>   412 create_terrain BASE_TERRAIN
>   413 create_terrain BASE_TERRAIN
>   414 create_terrain BASE_TERRAIN
>   416-424 create_terrain BASE_FOREST
>   426-434 create_terrain BASE_FOREST_VARIATION_A
>   436-443 create_terrain BASE_FOREST_VARIATION_B
>   445-450 create_terrain SPAWN_FOREST_VARIATION
>   452-459 create_terrain WATER_SHALLOW
>   461-468 create_terrain WATER_MEDIUM
>   470-477 create_terrain PLACEHOLDER_TERRAIN_A
>   479-486 create_terrain WATER_SHALLOW
>   488 create_terrain WATER_MEDIUM
>   489 create_terrain WATER_MEDIUM
>   490 create_terrain WATER_MEDIUM
>   491 create_terrain WATER_MEDIUM
>   492 create_terrain WATER_MEDIUM
>   493 create_terrain WATER_MEDIUM
>   494 create_terrain WATER_MEDIUM
>   495 create_terrain WATER_MEDIUM
>   497-503 create_terrain WATER_SHALLOW
>   505-511 create_terrain SHALLOWS
>   513-519 create_terrain SHALLOWS
>   521-528 create_terrain BASE_BLEND_A
>   530-537 create_terrain BASE_BLEND_A
>   539-547 create_terrain BASE_BLEND_B
>   549-557 create_terrain BASE_BLEND_B
>   559-566 create_terrain BASE_BLEND_C
>   568 create_terrain BASE_TERRAIN
>   569 create_terrain BASE_TERRAIN
>   570 create_terrain BASE_TERRAIN
>   571 create_terrain BASE_TERRAIN
>   572 create_terrain BASE_TERRAIN
>   573 create_terrain BASE_TERRAIN
>   574 create_terrain BASE_TERRAIN
>   575 create_terrain BASE_TERRAIN
>   576 create_terrain BASE_TERRAIN
>   577 create_terrain BASE_TERRAIN
>   578 create_terrain BASE_TERRAIN
>   579 create_terrain BASE_TERRAIN
>   580 create_terrain BASE_TERRAIN
>   581 create_terrain BASE_TERRAIN
>   582 create_terrain BASE_TERRAIN
>   583 create_terrain BASE_TERRAIN
>   584 create_terrain BASE_TERRAIN
>   585 create_terrain BASE_TERRAIN
> 587-957 <OBJECTS_GENERATION>: 11 blocks, 6 `if`
>
> Names that exist: BASE_TERRAIN = 60, BASE_FOREST_VARIATION_B = 18, BASE_FOREST_VARIATION_A = 104, BASE_FOREST = 113, AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_ACTOR_AREA_RADIUS = 2, RELIC_EDGE_DISTANCE = 4, RELIC_CLIFF_DISTANCE = 2, RELIC_FOREST_DISTANCE = 2, RELIC_ZONE_DISTANCE = 4, RELIC_TYPE_UNRESTRICTED, SALTWATER_COUNT = 0, PREDATOR_COUNT = 0, HUNTABLE_SMALL_GROUPS = 1.
>
> Actor areas that are taken: 7000 (PLACEHOLDER_GENERIC), 7001 (PLACEHOLDER_GENERIC), 7002 (PLACEHOLDER_GENERIC), 1000 (FORAGE_BUSH), 1230 (PLACEHOLDER_WATER_TILE), 1500 (RELIC), 8000 (SEA_ROCKS_A), 8001 (PLANT_BUSH).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

After line 583:
```rms
  create_terrain BASE_TERRAIN { base_terrain BASE_FOREST_VARIATION_A land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
  create_terrain BASE_TERRAIN { base_terrain BASE_FOREST_VARIATION_B land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
  create_terrain BASE_TERRAIN { base_terrain BASE_FOREST land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
  create_terrain BASE_TERRAIN { base_terrain BASE_FOREST_VARIATION_A land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
  create_terrain BASE_TERRAIN { base_terrain BASE_FOREST_VARIATION_B land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
  create_terrain BASE_TERRAIN { base_terrain BASE_FOREST land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
```

---

### 449

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: I want more trees to cut, and walls of forest.
>
> The script has 18,625 characters in 690 lines. What stands where:
> 1-13 before the first section: 0 blocks, 0 `if`
> 14-20 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 21-75 <LAND_GENERATION>: 6 blocks, 0 `if`
> 76-86 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 87-269 <TERRAIN_GENERATION>: 53 blocks, 0 `if`
>   ... more ...
>   109 create_terrain PLACEHOLDER_2
>   111 create_terrain PLACEHOLDER_1
>   112 create_terrain MEDITERRANEAN_FOREST
>   113 create_terrain PLACEHOLDER_2
>   114 create_terrain PLACEHOLDER_2
>   116 create_terrain PLACEHOLDER_1
>   117 create_terrain MEDITERRANEAN_FOREST
>   118 create_terrain PLACEHOLDER_2
>   119 create_terrain PLACEHOLDER_2
>   121 create_terrain PLACEHOLDER_1
>   122 create_terrain MEDITERRANEAN_FOREST
>   123 create_terrain PLACEHOLDER_2
>   124 create_terrain PLACEHOLDER_2
>   126 create_terrain PLACEHOLDER_1
>   127 create_terrain MEDITERRANEAN_FOREST
>   128 create_terrain PLACEHOLDER_2
>   129 create_terrain PLACEHOLDER_2
>   131 create_terrain PLACEHOLDER_1
>   132 create_terrain MEDITERRANEAN_FOREST
>   133 create_terrain PLACEHOLDER_2
>   134 create_terrain PLACEHOLDER_2
>   136 create_terrain PLACEHOLDER_1
>   137 create_terrain PLACEHOLDER_2
>   138 create_terrain PLACEHOLDER_2
>   140 create_terrain PLACEHOLDER_1
>   141 create_terrain MEDITERRANEAN_FOREST
>   142 create_terrain PLACEHOLDER_2
>   143 create_terrain PLACEHOLDER_2
>   146 create_terrain WET_GRAVEL
>   147 create_terrain WET_GRAVEL
>   148 create_terrain WET_GRAVEL
>   149 create_terrain WET_GRAVEL
>   150 create_terrain WET_GRAVEL
>   153-158 create_terrain GRASS3
>   159-164 create_terrain GRASS3
>   165-170 create_terrain GRASS3
>   171-177 create_terrain GRASS3
>   180-186 create_terrain DLC_DRYGRASS
>   188-194 create_terrain DIRT3
>   196-202 create_terrain DLC_DRYGRASS
>   205-211 create_terrain MUD
>   212-218 create_terrain LEAVES
>   219-225 create_terrain UNDERBRUSH_LEAVES
>   228-234 create_terrain DLC_WATER4
>   236-241 create_terrain DLC_WATER4
>   ... more ...
> 270-690 <OBJECTS_GENERATION>: 24 blocks, 3 `if`
>
> Names that exist: PLACEHOLDER_1 = 68, PLACEHOLDER_2 = 69, FALCON = 1056, WET_GRAVEL = 81, MUD = 76, UNDERBRUSH_LEAVES = 71, GRAVEL = 70.
>
> Actor areas that are taken: 11 (DLC_ORANGEBUSH), 12 (GOLD), 6 (DLC_GOAT).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`. `set_avoid_player_start_areas` keeps it away from the towns.

After line 136:
```rms
create_terrain MEDITERRANEAN_FOREST { base_terrain PLACEHOLDER_1 number_of_clumps 4 number_of_tiles 200 spacing_to_other_terrain_types 0 set_avoid_player_start_areas height_limits 0 0 }
```

---

### 450

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add some birds, only for beauty. I think of this: falcon: 4.
>
> The script has 16,458 characters in 664 lines. What stands where:
> 1-12 before the first section: 0 blocks, 0 `if`
> 13-48 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 49-94 <LAND_GENERATION>: 4 blocks, 0 `if`
> 95-227 <TERRAIN_GENERATION>: 32 blocks, 0 `if`
> 228-664 <OBJECTS_GENERATION>: 32 blocks, 2 `if`
>   231-239 create_object BLANKOBJECT for every player
>   240-249 create_object BIRCH_TREE for every player
>   251-259 create_object BLANKOBJECT for every player
>   260-269 create_object BIRCH_TREE for every player
>   271-279 create_object BLANKOBJECT
>   280-289 create_object BIRCH_TREE
>   291-299 create_object BLANKOBJECT
>   300-309 create_object BIRCH_TREE
>   311-316 create_object RELIC
>   318-325 create_object BIRCH_TREE
>   329-332 create_object PAGAN_SHRINE for every player
>   334-341 create_object TOWN_CENTER for every player
>   343-356 create_object DLC_ORANGEBUSH for every player
>   358-372 create_object STONE for every player
>   374-389 create_object GOLD for every player
>   391-396 create_object VILLAGER for every player
>   397-399 if REGICIDE / else: KING, DLC_AOE1PRIEST
>   400 {
>   401 set_place_for_every_player
>   402 min_distance_to_players 3
>   403 find_closest
>   404 avoid_actor_area 777
>   405 actor_area 778
>   406 }
>   408-415 create_object SHEEP for every player
>   417-425 create_object BLANKOBJECT for every player
>   427-438 create_object BOAR for every player
>   440-453 create_object SHEEP for every player
>   455-468 create_object DEER for every player
>   470-480 create_object RELIC for every player
>   483-495 create_object DLC_ORANGEBUSH
>   497-510 create_object STONE
>   512-526 create_object GOLD
>   528-543 create_object FORAGE
>   545-558 create_object DEER
>   560-569 create_object WOLF for every player
>   575-588 create_object FORAGE
>   590-603 create_object GOLD
>   605-618 create_object STONE
>   620-650 if TINY_MAP / else: SHEEP, DEER, BOAR
>   653-663 create_object DLC_BEAR
>
> Names that exist: FALCON = 1056, PAGAN_SHRINE = 1712, PRIEST_WITH_RELIC = 1400, BLANKOBJECT = 647, DIRT_MUD = 76, UNDERBRUSH = 71, OAK_BUSH_FOREST = 20.
>
> Actor areas that are taken: 6013 (BLANKOBJECT), 6003 (BLANKOBJECT), 6011 (BLANKOBJECT), 6002 (BLANKOBJECT), 901 (TOWN_CENTER), 902 (DLC_ORANGEBUSH), 903 (STONE), 904 (GOLD), 777 (VILLAGER), 778 (DLC_AOE1PRIEST), 6010 (BLANKOBJECT), 801 (DLC_ORANGEBUSH), 802 (STONE), 803 (GOLD), 804 (FORAGE).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_scaling_to_map_size` makes the number grow with the map.

After line 664:
```rms
/* birds */
create_object FALCON {
  number_of_objects 4
  set_scaling_to_map_size
}
```

---

[Next page](grow_v1_22.md)
