# For the next class: a finished map grows, piece by piece, page 17 of 34

### 345

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add woods.
>
> The script has 200,587 characters in 7,159 lines. What stands where:
> 1-1913 before the first section: 0 blocks, 75 `if`
> 1914-2236 <PLAYER_SETUP>: 0 blocks, 5 `if`
> 2237-2416 <LAND_GENERATION>: 7 blocks, 2 `if`
> 2417-2449 <ELEVATION_GENERATION>: 4 blocks, 0 `if`
> 2450-3250 <TERRAIN_GENERATION>: 99 blocks, 2 `if`
>   2451-2467 if THEME_AMERICAN / THEME_COLD / THEME_AFRICAN / THEME_EASTERN / THEME_TROPICAL / ...
>   2469 if COLLAPSE
>     2470-2475 create_terrain MEADOW_PLACEHOLDER_A
>     2477-2482 create_terrain MEADOW_PLACEHOLDER_B
>     2484-2489 create_terrain MEADOW_PLACEHOLDER_C
>     2491-2496 create_terrain MEADOW_PLACEHOLDER_D
>     2498-2503 create_terrain MEADOW_PLACEHOLDER_E
>     2505-2510 create_terrain MEADOW_PLACEHOLDER_F
>     2512-2517 create_terrain MEADOW_PLACEHOLDER_G
>     2519-2524 create_terrain MEADOW_PLACEHOLDER_H
>     2526-2531 create_terrain MEADOW_PLACEHOLDER_I
>     2533-2538 create_terrain MEADOW_PLACEHOLDER_J
>     2540-2545 create_terrain MEADOW_PLACEHOLDER_K
>     2547-2552 create_terrain MEADOW_PLACEHOLDER_L
>     2554-2559 create_terrain MEADOW_PLACEHOLDER_M
>     2561-2566 create_terrain MEADOW_PLACEHOLDER_N
>     2568-2573 create_terrain MEADOW_PLACEHOLDER_O
>     2575-2580 create_terrain MEADOW_PLACEHOLDER_P
>     2583-2589 create_terrain MEADOW_FOREST
>     2591-2597 create_terrain MEADOW_FOREST
>     2599-2605 create_terrain MEADOW_FOREST
>     2607-2613 create_terrain MEADOW_FOREST
>     2615-2621 create_terrain MEADOW_FOREST
>     2623-2629 create_terrain MEADOW_FOREST
>     2631-2637 create_terrain MEADOW_FOREST
>     2639-2645 create_terrain MEADOW_FOREST
>     2647-2653 create_terrain MEADOW_FOREST
>     2655-2661 create_terrain MEADOW_FOREST
>     2663-2668 create_terrain MEADOW_TERRAIN
>     2670-2675 create_terrain MEADOW_TERRAIN
>     2677-2682 create_terrain MEADOW_TERRAIN
>     2684-2689 create_terrain MEADOW_TERRAIN
>     2691-2696 create_terrain MEADOW_TERRAIN
>     2698-2703 create_terrain MEADOW_TERRAIN
>     2705-2710 create_terrain MEADOW_TERRAIN
>     2712-2717 create_terrain MEADOW_TERRAIN
>     2719-2724 create_terrain MEADOW_TERRAIN
>     2726-2731 create_terrain MEADOW_TERRAIN
>     2733-2738 create_terrain MEADOW_TERRAIN
>     2740-2745 create_terrain MEADOW_TERRAIN
>     2747-2752 create_terrain MEADOW_TERRAIN
>     2754-2759 create_terrain MEADOW_TERRAIN
>     2761-2766 create_terrain MEADOW_TERRAIN
>     2768-2773 create_terrain MEADOW_TERRAIN
>     2775-2780 create_terrain MEADOW_TERRAIN
>   ... more ...
> 3251-3261 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 3262-7159 <OBJECTS_GENERATION>: 129 blocks, 51 `if`
>
> Names that exist: MEADOW_PLACEHOLDER_F = 17, MEADOW_PLACEHOLDER_E = 14, MEADOW_PLACEHOLDER_D = 13, MEADOW_PLACEHOLDER_C = 11, MEADOW_PLACEHOLDER_B = 6, MEADOW_PLACEHOLDER_A = 5, MEADOW_FOREST = 10, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C.
>
> Actor areas that are taken: 1011 (MINING_CAMP), 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1310 (BARRACKS), 1320 (BLACKSMITH), 500 (GRAVE), 501 (SHIPWRECK_B), 101 (RELIC).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

After line 2581:
```rms
    create_terrain MEADOW_FOREST
    {
      base_terrain MEADOW_PLACEHOLDER_A
      number_of_tiles 230
      number_of_clumps 24
      clumping_factor 100
    }

    create_terrain MEADOW_FOREST
    {
      base_terrain MEADOW_PLACEHOLDER_B
      number_of_tiles 230
      number_of_clumps 24
      clumping_factor 100
    }

    create_terrain MEADOW_FOREST
    {
      base_terrain MEADOW_PLACEHOLDER_C
      number_of_tiles 230
      number_of_clumps 24
      clumping_factor 100
    }

    create_terrain MEADOW_FOREST
    {
      base_terrain MEADOW_PLACEHOLDER_D
      number_of_tiles 230
      number_of_clumps 24
      clumping_factor 100
    }

    create_terrain MEADOW_FOREST
    {
      base_terrain MEADOW_PLACEHOLDER_E
      number_of_tiles 230
      number_of_clumps 24
      clumping_factor 100
    }

    create_terrain MEADOW_FOREST
    {
      base_terrain MEADOW_PLACEHOLDER_F
      number_of_tiles 230
      number_of_clumps 24
      clumping_factor 100
    }
```

---

### 346

> **They ask:** There should be mines outside the towns, for the later game. I think of this: gold: 2 groups of 3, at least 40 tiles from the players; stone: 3, at least 40 tiles from the players.
>
> > *[Map of 3,404 characters, whole in the lesson itself.]*

**Vitruvius:** After the second block `create_object STONE`, put this in:

```rms
create_object GOLD
{
number_of_objects 3
number_of_groups 2
group_placement_radius 2
set_tight_grouping
set_gaia_object_only
min_distance_to_players 40
set_scaling_to_map_size
temp_min_distance_group_placement 20
min_distance_group_placement 12
terrain_to_place_on GRASS
}

create_object STONE
{
number_of_objects 3
number_of_groups 1
group_placement_radius 2
set_tight_grouping
set_gaia_object_only
min_distance_to_players 40
set_scaling_to_map_size
temp_min_distance_group_placement 20
min_distance_group_placement 12
terrain_to_place_on GRASS
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

> **They ask:** Good. The herds are missing. Add them for every player.

**Vitruvius:** After the `endif` of `if REGICIDE`, put this in:

```rms
create_object SHEEP
{
number_of_objects 4
set_loose_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 9
max_distance_to_players 10
}

create_object SHEEP
{
number_of_objects 2
number_of_groups  2
set_loose_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 14
max_distance_to_players 21
min_distance_group_placement 3
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

> **They ask:** Thank you. Next: Every builder needs a little wood at hand. Add single trees. I think of this: pinetree: 2 for every player, at least 4 tiles from the players; pinetree: 3 for every player, at least 6 tiles from the players; pinetree: 30, at least 8 tiles from the players.

**Vitruvius:** Right below the line `<OBJECTS_GENERATION>`, put this in:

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

create_object PINETREE
{
number_of_objects 30
set_gaia_object_only
set_scaling_to_map_size
min_distance_to_players 8
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

> **They ask:** That works. Give every player something to hunt.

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
max_distance_to_players 20
}

create_object BOAR
{
number_of_objects 1
set_loose_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 15
max_distance_to_players 20
min_distance_group_placement 3
}

create_object BOAR
{
number_of_objects 1
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 15
max_distance_to_players 20
min_distance_group_placement 3
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

> **They ask:** Now the whole file, with everything in it.

**Vitruvius:** Here it is, with mines in the field, the herds of the players, loose trees and game near every town in their places:

> *[Map of 5,372 characters, whole in the lesson itself.]*

I have read it, not played it. Make it a few times and look at it before you show it to friends.

---

### 347

> **They ask:** The open ground is too bare. Scatter single trees.
>
> > *[Map of 3,678 characters, whole in the lesson itself.]*

**Vitruvius:** After the block `create_object SCOUT`, put this in:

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

> **They ask:** Good. Make the map fit for Regicide too.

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

> **They ask:** Good. There should be mines outside the towns, for the later game. I think of this: gold: 2 groups of 3, at least 36 tiles from the players; stone: 3, at least 36 tiles from the players.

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
temp_min_distance_group_placement 24
min_distance_group_placement 12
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
temp_min_distance_group_placement 28
min_distance_group_placement 12
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

> **They ask:** Good. There is too little forest. Add more. I think of this: pine forest, 2 percent in 6 clumps; forest, 8 percent in 16 clumps.

**Vitruvius:** Right below the line `<TERRAIN_GENERATION>`, put this in:

```rms
create_terrain PINE_FOREST
{
base_terrain GRASS
land_percent 2
number_of_clumps 6
spacing_to_other_terrain_types 5
set_avoid_player_start_areas
set_scale_by_groups
}

create_terrain FOREST
{
base_terrain GRASS
spacing_to_other_terrain_types 5
land_percent 8
number_of_clumps 16
set_avoid_player_start_areas
set_scale_by_groups
}
```

Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`. `set_avoid_player_start_areas` keeps it away from the towns.

> **They ask:** That is all. Give me the whole map now, please.

**Vitruvius:** Here it is, with loose trees, Regicide, mines in the field and the woods in their places:

> *[Map of 5,216 characters, whole in the lesson itself.]*

I have read it, not played it. Make it a few times and look at it before you show it to friends.

---

### 348

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Every player should have a herd. I think of this: sheep: 2 groups of 2 for every player, at least 13 tiles from the players.
>
> The script has 16,218 characters in 655 lines. What stands where:
> 1-12 before the first section: 0 blocks, 0 `if`
> 13-48 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 49-94 <LAND_GENERATION>: 4 blocks, 0 `if`
> 95-227 <TERRAIN_GENERATION>: 32 blocks, 0 `if`
> 228-655 <OBJECTS_GENERATION>: 32 blocks, 2 `if`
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
>   441-454 create_object DEER for every player
>   456-466 create_object RELIC for every player
>   469-481 create_object DLC_ORANGEBUSH
>   483-496 create_object STONE
>   498-512 create_object GOLD
>   514-529 create_object FORAGE
>   531-544 create_object DEER
>   546-555 create_object WOLF for every player
>   561-574 create_object FORAGE
>   576-589 create_object GOLD
>   591-604 create_object STONE
>   606-636 if TINY_MAP / else: SHEEP, DEER, BOAR
>   639-649 create_object DLC_BEAR
>   652-655 create_object FALCON
>
> Names that exist: PAGAN_SHRINE = 1712, PRIEST_WITH_RELIC = 1400, FALCON = 1056, BLANKOBJECT = 647, DIRT_MUD = 76, UNDERBRUSH = 71, OAK_BUSH_FOREST = 20.
>
> Actor areas that are taken: 6013 (BLANKOBJECT), 6003 (BLANKOBJECT), 6011 (BLANKOBJECT), 6002 (BLANKOBJECT), 901 (TOWN_CENTER), 902 (DLC_ORANGEBUSH), 903 (STONE), 904 (GOLD), 777 (VILLAGER), 778 (DLC_AOE1PRIEST), 6010 (BLANKOBJECT), 801 (DLC_ORANGEBUSH), 802 (STONE), 803 (GOLD), 804 (FORAGE).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 439:
```rms
create_object SHEEP {
  number_of_objects 2
  number_of_groups 2
  set_loose_grouping
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 13
  find_closest
  avoid_actor_area 6013
  avoid_actor_area 901
  avoid_forest_zone 2
  min_distance_group_placement 2
  temp_min_distance_group_placement 13
}
```

---

### 349

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: It is flat as a table. Add hills.
>
> The script has 186,791 characters in 6,367 lines. What stands where:
> 1-1898 before the first section: 0 blocks, 76 `if`
> 1899-2217 <PLAYER_SETUP>: 0 blocks, 5 `if`
> 2218-2259 <LAND_GENERATION>: 2 blocks, 0 `if`
> 2260-2502 <TERRAIN_GENERATION>: 23 blocks, 2 `if`
> 2503-2513 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 2514-6367 <OBJECTS_GENERATION>: 121 blocks, 50 `if`
>
> Names that exist: BASE_EDGE = 32, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF, DEAD_FISH_TRAP = 278.
>
> Actor areas that are taken: 1010 (PH_GENERIC_OFF), 1011 (MINING_CAMP), 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1300 (HOUSE), 1310 (BARRACKS), 1320 (BLACKSMITH), 101 (RELIC).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 2258:
```rms
<ELEVATION_GENERATION>

  create_elevation 2
  {
    enable_balanced_elevation
    base_terrain BASE_EDGE

    if TINY_MAP
      number_of_tiles 515
      number_of_clumps 67
    elseif SMALL_MAP
      number_of_tiles 773
      number_of_clumps 101
    elseif MEDIUM_MAP
      number_of_tiles 1030
      number_of_clumps 134
    elseif LARGE_MAP
      number_of_tiles 1472
      number_of_clumps 192
    elseif HUGE_MAP
      number_of_tiles 1766
      number_of_clumps 230
    elseif GIGANTIC_MAP
      number_of_tiles 2134
      number_of_clumps 278
    elseif LUDIKRIS_MAP
      number_of_tiles 8464
      number_of_clumps 1104
    endif
  }
```

---

### 350

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add patches of other ground.
>
> The script has 198,045 characters in 6,939 lines. What stands where:
> 1-1930 before the first section: 0 blocks, 75 `if`
> 1931-2246 <PLAYER_SETUP>: 0 blocks, 7 `if`
> 2247-2278 <LAND_GENERATION>: 1 blocks, 0 `if`
> 2279-2338 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 2339-2387 <CLIFF_GENERATION>: 0 blocks, 1 `if`
> 2388-2974 <TERRAIN_GENERATION>: 56 blocks, 2 `if`
>   ... more ...
>   2602-2609 create_terrain PLACEHOLDER_TERRAIN
>   2611-2618 create_terrain SECOND_TRANSITION
>   2620-2626 create_terrain OUTSIDE_TERRAIN
>   2628-2635 create_terrain PLACEHOLDER_TERRAIN
>   2637-2644 create_terrain SECOND_TRANSITION
>   2646-2652 create_terrain OUTSIDE_TERRAIN
>   2654-2661 create_terrain BASE_TERRAIN
>   2663-2670 create_terrain OUTSIDE_TERRAIN
>   2672-2678 create_terrain FORAGE_TERRAIN
>   2680 if COLLAPSE
>     2681-2688 create_terrain OUTSIDE_TERRAIN
>     2690-2697 create_terrain OUTSIDE_TERRAIN
>     2699-2706 create_terrain OUTSIDE_TERRAIN
>     2708-2715 create_terrain OUTSIDE_TERRAIN
>     2717-2724 create_terrain OUTSIDE_TERRAIN
>     2726-2733 create_terrain OUTSIDE_TERRAIN
>     2735-2742 create_terrain OUTSIDE_TERRAIN
>     2744-2751 create_terrain OUTSIDE_TERRAIN
>     2753-2760 create_terrain OUTSIDE_TERRAIN
>     2762-2769 create_terrain OUTSIDE_TERRAIN
>     2771-2778 create_terrain OUTSIDE_TERRAIN
>     2780-2787 create_terrain OUTSIDE_TERRAIN
>     2789-2796 create_terrain OUTSIDE_TERRAIN
>     2798-2805 create_terrain OUTSIDE_TERRAIN
>     2807-2814 create_terrain OUTSIDE_TERRAIN
>     2816-2823 create_terrain OUTSIDE_TERRAIN
>   2824 endif of COLLAPSE
>   2826-2834 create_terrain SPAWN_FOREST
>   2836-2843 create_terrain OUTSIDE_TERRAIN_BLEND_A
>   2845-2852 create_terrain OUTSIDE_TERRAIN_BLEND_B
>   2854-2862 create_terrain BASE_BLEND_A
>   2864-2871 create_terrain BASE_BLEND_B
>   2873-2880 create_terrain BASE_BLEND_C
>   2882 if COLLAPSE
>     2884-2891 create_terrain FIRST_TRANSITION
>     2893-2900 create_terrain FIRST_TRANSITION
>     2902-2909 create_terrain FIRST_TRANSITION
>     2911-2918 create_terrain FIRST_TRANSITION
>     2920-2927 create_terrain FIRST_TRANSITION
>     2929-2936 create_terrain FIRST_TRANSITION
>     2938-2945 create_terrain FIRST_TRANSITION
>     2947-2954 create_terrain FIRST_TRANSITION
>     2956-2963 create_terrain FIRST_TRANSITION
>     2965-2972 create_terrain FIRST_TRANSITION
>   2973 endif of COLLAPSE
> 2975-6939 <OBJECTS_GENERATION>: 147 blocks, 60 `if`
>
> Names that exist: SALT_TERRAIN = 40, FIRST_TRANSITION = 41, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF.
>
> Actor areas that are taken: 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1300 (HOUSE), 1310 (BARRACKS), 1320 (BLACKSMITH), 500 (BOULDER_A), 501 (TREE_ACACIA), 502 (PH_GENERIC_ON), 503 (PH_GENERIC_ON), 504 (ROCK_B), 505 (PH_GENERIC_ON), 101 (RELIC).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

After line 2882:
```rms
    create_terrain FIRST_TRANSITION
    {
      base_terrain SALT_TERRAIN
      land_percent 100
      number_of_clumps 512
      set_scale_by_groups
      terrain_mask 1
    }

    create_terrain FIRST_TRANSITION
    {
      base_terrain SALT_TERRAIN
      land_percent 100
      number_of_clumps 512
      set_scale_by_groups
      terrain_mask 1
    }

    create_terrain FIRST_TRANSITION
    {
      base_terrain SALT_TERRAIN
      land_percent 100
      number_of_clumps 512
      set_scale_by_groups
      terrain_mask 1
    }

    create_terrain FIRST_TRANSITION
    {
      base_terrain SALT_TERRAIN
      land_percent 100
      number_of_clumps 512
      set_scale_by_groups
      terrain_mask 1
    }

    create_terrain FIRST_TRANSITION
    {
      base_terrain SALT_TERRAIN
      land_percent 100
      number_of_clumps 512
      set_scale_by_groups
      terrain_mask 1
    }

    create_terrain FIRST_TRANSITION
    {
      base_terrain SALT_TERRAIN
      land_percent 100
      number_of_clumps 512
      set_scale_by_groups
      terrain_mask 1
    }
```

---

### 351

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Every player should have a herd. I think of this: goat: 3 for every player; goat: 1 for every player; goat: 2 groups of 2 for every player.
>
> The script has 36,401 characters in 895 lines. What stands where:
> 1-26 before the first section: 0 blocks, 0 `if`
> 27-53 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 54-254 <LAND_GENERATION>: 159 blocks, 1 `if`
> 255-258 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 259-409 <TERRAIN_GENERATION>: 16 blocks, 1 `if`
> 410-448 <CONNECTION_GENERATION>: 3 blocks, 0 `if`
> 449-895 <OBJECTS_GENERATION>: 38 blocks, 4 `if`
>   ... more ...
>   487-493 create_object TOWN_CENTER for every player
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
>   819-828 create_object WOLF
>   830-835 create_object SALMON
>   836-844 create_object SHORE_FISH
>   847-854 create_object STRAGGLER_A for every player
>   855-862 create_object STRAGGLER_A for every player
>   865-874 create_object STRAGGLER_A
>   877-880 create_object DLC_VULTURE
>   883-889 create_object DLC_ANIMALSKELETON
>   890-895 create_object SKELETON
>
> Names that exist: PROJ = 676, INVIS_COMBATANT = 94, BLACK_TILE = 306, FLAME4 = 1336, ONGRID_PLACEHOLDER_2 = 1613, ONGRID_PLACEHOLDER = 278, STRAGGLER_A = 1250, GRAVEL = 70, MUD = 76, WET_ROCK = 82, UNDERBRUSH_LEAVES = 71, EVIL_FOG = 69, WATER_BROWN = 96, SINGLE_EYE, DOUBLE_EYE.
>
> Actor areas that are taken: 1006 (ONGRID_PLACEHOLDER_2), 1010 (ONGRID_PLACEHOLDER_2), 1012 (ONGRID_PLACEHOLDER_2), 1015 (ONGRID_PLACEHOLDER_2), 1020 (ONGRID_PLACEHOLDER_2), 1026 (ONGRID_PLACEHOLDER_2), 1030 (ONGRID_PLACEHOLDER_2), 1036 (ONGRID_PLACEHOLDER_2), 777 (VILLAGER), 778 (VILLAGER), 20 (DLC_ORANGEBUSH), 21 (GOLD), 22 (GOLD), 23 (STONE), 25 (STONE), 10 (ONGRID_PLACEHOLDER_2).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 817:
```rms
create_object DLC_GOAT {
  number_of_objects 3
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  avoid_actor_area 1006
  terrain_to_place_on DIRT3
  find_closest
  actor_area 6
  actor_area_radius 1
  max_distance_to_players 20
  set_circular_placement
}
create_object DLC_GOAT {
  number_of_objects 1
  set_place_for_every_player
  actor_area_to_place_in 6
  max_distance_to_players 20
  set_circular_placement
}

/* far sheep */
create_object DLC_GOAT {
  number_of_objects 2
  number_of_groups 2
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  avoid_actor_area 1015
  max_distance_to_players 19
  set_circular_placement
  temp_min_distance_group_placement 7
  avoid_forest_zone 1
}
```

---

### 352

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add patches of other ground. I think of this: glacis blend, 100 percent in 512 clumps; glacis blend, 100 percent in 512 clumps; glacis blend, 100 percent in 512 clumps; glacis blend, 100 percent in 512 clumps; glacis blend, 100 percent in 512 clumps.
>
> The script has 44,588 characters in 1,483 lines. What stands where:
> 1-81 before the first section: 0 blocks, 2 `if`
> 82-100 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 101-165 <LAND_GENERATION>: 3 blocks, 0 `if`
> 166-167 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 168-171 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 172-514 <TERRAIN_GENERATION>: 67 blocks, 0 `if`
>   173 #include_drs includes/colour.inc
>   174 color_correction COLOUR_MOOD
>   176-183 create_terrain SPAWN_TERRAIN
>   185-192 create_terrain PLACEHOLDER_TERRAIN_B
>   194-201 create_terrain SHALLOWS
>   203-209 create_terrain GLACIS_TERRAIN
>   211-218 create_terrain BASE_TERRAIN
>   220-227 create_terrain PLACEHOLDER_TERRAIN_C
>   229 create_terrain GLACIS_BLEND
>   230 create_terrain GLACIS_BLEND
>   232 create_terrain BASE_TERRAIN
>   233 create_terrain BASE_TERRAIN
>   234 create_terrain BASE_TERRAIN
>   235 create_terrain BASE_TERRAIN
>   236 create_terrain BASE_TERRAIN
>   237 create_terrain BASE_TERRAIN
>   238 create_terrain BASE_TERRAIN
>   239 create_terrain BASE_TERRAIN
>   241-249 create_terrain GLACIS_BLEND
>   251-259 create_terrain GLACIS_BLEND
>   261-269 create_terrain GLACIS_BLEND
>   271-279 create_terrain GLACIS_BLEND
>   281-289 create_terrain GLACIS_TERRAIN
>   291-298 create_terrain PLACEHOLDER_TERRAIN_B
>   300-307 create_terrain GLACIS_TERRAIN
>   309 create_terrain SPAWN_TERRAIN
>   310 create_terrain SPAWN_TERRAIN
>   311 create_terrain SPAWN_TERRAIN
>   312 create_terrain SPAWN_TERRAIN
>   313 create_terrain SPAWN_TERRAIN
>   314 create_terrain SPAWN_TERRAIN
>   315 create_terrain SPAWN_TERRAIN
>   316 create_terrain SPAWN_TERRAIN
>   318-325 create_terrain WATER_SHALLOW
>   327-334 create_terrain PLACEHOLDER_TERRAIN_A
>   336-344 create_terrain GLACIS_BLEND
>   346-354 create_terrain GLACIS_BLEND
>   356-363 create_terrain GLACIS_BLEND
>   365-372 create_terrain GLACIS_BLEND
>   374 create_terrain BASE_TERRAIN
>   375 create_terrain BASE_TERRAIN
>   376 create_terrain BASE_TERRAIN
>   377 create_terrain BASE_TERRAIN
>   378 create_terrain BASE_TERRAIN
>   379 create_terrain BASE_TERRAIN
>   ... more ...
> 515-516 <CONNECTION_GENERATION>: 0 blocks, 0 `if`
> 517-1483 <OBJECTS_GENERATION>: 42 blocks, 3 `if`
>
> Names that exist: GLACIS_BLEND = 70, BASE_TERRAIN = 76, BEACH_TERRAIN = 108, AESTHETICS, EXTRA_STUFF, RELIC_TYPE_UNRESTRICTED, RELIC_CAA_A = 7002, RELIC_SPACING = 24, RELIC_DISTANCE = 0, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 0, LUREABLE_ZONE_AVOIDANCE = 2, HERDABLE_ZONE_AVOIDANCE = 0, HERDABLE_STARTING_COUNT_FOUR, STONE_SECONDARY, STONE_SECONDARY_DISTANCE = 20.
>
> Actor areas that are taken: 7004 (PLACEHOLDER_GENERIC_TILE), 7005 (PLACEHOLDER_GENERIC_TILE), 1000 (FORAGE_BUSH), 11000 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1040 (HUNTABLE_SMALL_B), 1060 (FURBEARER_B), 1200 (PLACEHOLDER_AMPHIBIOUS_TILE), 5010 (MILL), 5011 (VILLAGER), 8000 (FELLED_TREE), 8001 (STUMP), 8002 (SKELETON).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

After line 228:
```rms
  create_terrain GLACIS_BLEND { base_terrain BASE_TERRAIN land_percent 100 number_of_clumps 512 set_scale_by_groups beach_terrain BEACH_TERRAIN }
  create_terrain GLACIS_BLEND { base_terrain BASE_TERRAIN land_percent 100 number_of_clumps 512 set_scale_by_groups beach_terrain BEACH_TERRAIN }
  create_terrain GLACIS_BLEND { base_terrain BASE_TERRAIN land_percent 100 number_of_clumps 512 set_scale_by_groups beach_terrain BEACH_TERRAIN }
  create_terrain GLACIS_BLEND { base_terrain BASE_TERRAIN land_percent 100 number_of_clumps 512 set_scale_by_groups beach_terrain BEACH_TERRAIN }
  create_terrain GLACIS_BLEND { base_terrain BASE_TERRAIN land_percent 100 number_of_clumps 512 set_scale_by_groups beach_terrain BEACH_TERRAIN }
  create_terrain GLACIS_BLEND { base_terrain BASE_TERRAIN land_percent 100 number_of_clumps 512 set_scale_by_groups beach_terrain BEACH_TERRAIN }
```

---

### 353

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: It is flat as a table. Add hills.
>
> The script has 15,493 characters in 760 lines. What stands where:
> 2-9 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 10-32 <LAND_GENERATION>: 2 blocks, 0 `if`
> 33-89 <TERRAIN_GENERATION>: 5 blocks, 1 `if`
> 90-760 <OBJECTS_GENERATION>: 25 blocks, 28 `if`
>
> Names that exist: ROCKS = 40, PALM__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 31:
```rms
<ELEVATION_GENERATION>
create_elevation 7
{
  base_terrain ROCKS
  number_of_tiles 99999
  number_of_clumps 24
  set_scale_by_size
  spacing 2
}
```

---

### 354

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: There is too little forest. Add more. I think of this: meadow forest in 24 clumps; meadow forest in 24 clumps; meadow forest in 24 clumps; meadow forest in 24 clumps.
>
> The script has 200,915 characters in 7,175 lines. What stands where:
> 1-1913 before the first section: 0 blocks, 75 `if`
> 1914-2236 <PLAYER_SETUP>: 0 blocks, 5 `if`
> 2237-2416 <LAND_GENERATION>: 7 blocks, 2 `if`
> 2417-2449 <ELEVATION_GENERATION>: 4 blocks, 0 `if`
> 2450-3266 <TERRAIN_GENERATION>: 101 blocks, 2 `if`
>   ... more ...
>     2512-2517 create_terrain MEADOW_PLACEHOLDER_G
>     2519-2524 create_terrain MEADOW_PLACEHOLDER_H
>     2526-2531 create_terrain MEADOW_PLACEHOLDER_I
>     2533-2538 create_terrain MEADOW_PLACEHOLDER_J
>     2540-2545 create_terrain MEADOW_PLACEHOLDER_K
>     2547-2552 create_terrain MEADOW_PLACEHOLDER_L
>     2554-2559 create_terrain MEADOW_PLACEHOLDER_M
>     2561-2566 create_terrain MEADOW_PLACEHOLDER_N
>     2568-2573 create_terrain MEADOW_PLACEHOLDER_O
>     2575-2580 create_terrain MEADOW_PLACEHOLDER_P
>     2582-2588 create_terrain MEADOW_FOREST
>     2590-2596 create_terrain MEADOW_FOREST
>     2598-2604 create_terrain MEADOW_FOREST
>     2606-2612 create_terrain MEADOW_FOREST
>     2614-2620 create_terrain MEADOW_FOREST
>     2622-2628 create_terrain MEADOW_FOREST
>     2630-2636 create_terrain MEADOW_FOREST
>     2638-2644 create_terrain MEADOW_FOREST
>     2646-2652 create_terrain MEADOW_FOREST
>     2654-2660 create_terrain MEADOW_FOREST
>     2662-2668 create_terrain MEADOW_FOREST
>     2670-2676 create_terrain MEADOW_FOREST
>     2679-2684 create_terrain MEADOW_TERRAIN
>     2686-2691 create_terrain MEADOW_TERRAIN
>     2693-2698 create_terrain MEADOW_TERRAIN
>     2700-2705 create_terrain MEADOW_TERRAIN
>     2707-2712 create_terrain MEADOW_TERRAIN
>     2714-2719 create_terrain MEADOW_TERRAIN
>     2721-2726 create_terrain MEADOW_TERRAIN
>     2728-2733 create_terrain MEADOW_TERRAIN
>     2735-2740 create_terrain MEADOW_TERRAIN
>     2742-2747 create_terrain MEADOW_TERRAIN
>     2749-2754 create_terrain MEADOW_TERRAIN
>     2756-2761 create_terrain MEADOW_TERRAIN
>     2763-2768 create_terrain MEADOW_TERRAIN
>     2770-2775 create_terrain MEADOW_TERRAIN
>     2777-2782 create_terrain MEADOW_TERRAIN
>     2784-2789 create_terrain MEADOW_TERRAIN
>     2791-2796 create_terrain MEADOW_TERRAIN
>     2798-2803 create_terrain MEADOW_TERRAIN
>     2805-2810 create_terrain MEADOW_TERRAIN
>     2812-2817 create_terrain MEADOW_TERRAIN
>     2819-2824 create_terrain MEADOW_TERRAIN
>     2826-2831 create_terrain MEADOW_TERRAIN
>     2833-2838 create_terrain MEADOW_TERRAIN
>   ... more ...
> 3267-3277 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 3278-7175 <OBJECTS_GENERATION>: 129 blocks, 51 `if`
>
> Names that exist: MEADOW_PLACEHOLDER_P = 50, MEADOW_PLACEHOLDER_O = 49, MEADOW_PLACEHOLDER_N = 48, MEADOW_PLACEHOLDER_M = 45, MEADOW_FOREST = 10, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B.
>
> Actor areas that are taken: 1011 (MINING_CAMP), 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1310 (BARRACKS), 1320 (BLACKSMITH), 500 (GRAVE), 501 (SHIPWRECK_B), 101 (RELIC).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

After line 2677:
```rms
    create_terrain MEADOW_FOREST
    {
      base_terrain MEADOW_PLACEHOLDER_M
      number_of_tiles 230
      number_of_clumps 24
      clumping_factor 100
    }

    create_terrain MEADOW_FOREST
    {
      base_terrain MEADOW_PLACEHOLDER_N
      number_of_tiles 230
      number_of_clumps 24
      clumping_factor 100
    }

    create_terrain MEADOW_FOREST
    {
      base_terrain MEADOW_PLACEHOLDER_O
      number_of_tiles 230
      number_of_clumps 24
      clumping_factor 100
    }

    create_terrain MEADOW_FOREST
    {
      base_terrain MEADOW_PLACEHOLDER_P
      number_of_tiles 230
      number_of_clumps 24
      clumping_factor 100
    }
```

---

### 355

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make the ground more varied.
>
> The script has 44,506 characters in 1,368 lines. What stands where:
> 1-234 before the first section: 0 blocks, 1 `if`
> 235-273 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 274-492 <LAND_GENERATION>: 1 blocks, 9 `if`
> 493-502 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 503-506 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 507-635 <TERRAIN_GENERATION>: 36 blocks, 0 `if`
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
>   562-569 create_terrain SPAWN_FOREST
>   571-579 create_terrain RESTRICTIVE_TERRAIN
>   581-588 create_terrain SPAWN_BLEND_A
>   590-597 create_terrain SPAWN_BLEND_B
>   599-606 create_terrain SPAWN_BLEND_C
>   608-615 create_terrain SPAWN_BLEND_D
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
>   633 create_terrain SPAWN_TERRAIN
>   634 create_terrain SPAWN_TERRAIN
> 636-652 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 653-1368 <OBJECTS_GENERATION>: 29 blocks, 3 `if`
>
> Names that exist: SPAWN_TERRAIN = 60, SPAWN_FOREST_VARIATION = 110, SPAWN_FOREST_EDGE = 19, SPAWN_FOREST = 10, AESTHETICS, EXTRA_STUFF, RELIC_DISTANCE = 0, RELIC_TYPE_UNRESTRICTED, REGICIDE_SAFE, PRELIMINARIES, GENERATE_LAND_8, GENERATE_LAND_7, GENERATE_LAND_6, GENERATE_LAND_5, GENERATE_LAND_4, GENERATE_LAND_3.
>
> Actor areas that are taken: 1000 (FORAGE_BUSH), 11000 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1035 (HERDABLE_B), 1040 (HUNTABLE_SMALL_B), 1045 (HUNTABLE_B), 1050 (LUREABLE_B).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

After line 623:
```rms
  create_terrain SPAWN_TERRAIN { base_terrain SPAWN_FOREST_EDGE land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
  create_terrain SPAWN_TERRAIN { base_terrain SPAWN_FOREST_VARIATION land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
  create_terrain SPAWN_TERRAIN { base_terrain SPAWN_FOREST land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
  create_terrain SPAWN_TERRAIN { base_terrain SPAWN_FOREST_EDGE land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
  create_terrain SPAWN_TERRAIN { base_terrain SPAWN_FOREST_VARIATION land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
  create_terrain SPAWN_TERRAIN { base_terrain SPAWN_FOREST land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
```

---

### 356

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add fish, please. I think of this: dorado; tuna; snapper.
>
> The script has 17,579 characters in 853 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-16 <LAND_GENERATION>: 1 blocks, 0 `if`
> 17-27 <TERRAIN_GENERATION>: 1 blocks, 0 `if`
> 28-43 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 44-853 <OBJECTS_GENERATION>: 29 blocks, 28 `if`
>   44 #define TCMODE
>   45-51 create_object TOWN_CENTER for every player
>   51 #define INGENTING #define NORMALVILLS
>   52-57 create_object VILLAGER for every player
>   58-77 if MEMORIES / CAMEL_ANIMAL: LEGIONARY, CAMEL_
>   78 #define NIC
>   79-83 dice: JUSTONE, JUSTTWO, JUSTTHREE
>   84 #define HOVINKO
>   88-94 create_object TRADE_WORKSHOP for every player
>   96-106 create_object BROKEN_CART for every player
>   108-116 create_object RUGS
>   118-130 create_object RUGS for every player
>   132-144 create_object RUGS for every player
>   146-158 create_object RUGS for every player
>   159-164 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE, AVIAN_SQUAD_FOUR
>   166 #const STORMY_DOG 862
>   167-191 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / AVIAN_SQUAD_FOUR: HAWK, MACAW, STORMY_DOG
>   193-210 dice: 2 chances
>   212-218 create_object SHORE_FISH
>   219-225 dice: CAPTAINFINGRAND, CAPTAINFINGOOD, CAPTAINFINDECENT, CAPTAINFINBAD, CAPTAINFINOUCH
>   227-245 create_object DORADO
>   246-264 create_object TUNA
>   265-283 create_object SNAPPER
>   284-325 dice: 2 chances
>   327-333 create_object SHORE_FISH
>   334-339 create_object RELIC
>   340-343 dice: AMERICANSTYLE, EUROPEANSTYLE
>   345-353 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE and 1 more
>   355-357 if SPLITNOMAD / STANDARD_RESOURCES
>   359-374 if DEATH_MATCH / else
>   376-378 if SPLITNOMAD / STANDARD_RESOURCES
>   380-403 if DEATH_MATCH / else
>   405-407 if SPLITNOMAD / STANDARD_RESOURCES
>   409-423 if DEATH_MATCH / else
>   425-427 if SPLITNOMAD / STANDARD_RESOURCES
>   429-443 if DEATH_MATCH / else
>   445-447 if SPLITNOMAD / STANDARD_RESOURCES
>   449-461 if DEATH_MATCH / else
>   463-465 if SPLITNOMAD / STANDARD_RESOURCES
>   467-472 create_object SCOUT for every player
>   474-483 create_object SHEEP for every player
>   485-494 create_object SHEEP for every player
>   496-505 create_object SHEEP for every player
>   507-516 create_object DEER for every player
>   518-527 create_object BOAR for every player
>   ... more ...
>
> Names that exist: PALM__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_scaling_to_map_size` makes the number grow with the map.

After line 192:
```rms
create_object DORADO
{
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 5
     min_distance_group_placement 4
}
create_object TUNA
{
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 4
     min_distance_group_placement 4
}
create_object SNAPPER
{
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 5
     min_distance_group_placement 4
}
```

---

### 357

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: It is flat as a table. Add hills.
>
> The script has 228,144 characters in 8,337 lines. What stands where:
> 1-1922 before the first section: 0 blocks, 75 `if`
> 1923-2235 <PLAYER_SETUP>: 0 blocks, 7 `if`
> 2236-2339 <LAND_GENERATION>: 4 blocks, 0 `if`
> 2340-2374 <CLIFF_GENERATION>: 0 blocks, 1 `if`
> 2375-4607 <TERRAIN_GENERATION>: 194 blocks, 20 `if`
> 4608-8337 <OBJECTS_GENERATION>: 119 blocks, 64 `if`
>
> Names that exist: PLACEHOLDER_TERRAIN = 64, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF, LIMIT_GENERATION.
>
> Actor areas that are taken: 1010 (PH_GENERIC_OFF), 1011 (MINING_CAMP), 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1300 (HOUSE), 1310 (BARRACKS), 1320 (BLACKSMITH), 101 (RELIC).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 2338:
```rms
<ELEVATION_GENERATION>

  create_elevation 3
  {
    enable_balanced_elevation
    base_terrain PLACEHOLDER_TERRAIN

    if 2_PLAYER_GAME
      number_of_tiles 1024
      number_of_clumps 48
    elseif 3_PLAYER_GAME
      number_of_tiles 1536
      number_of_clumps 72
    elseif 4_PLAYER_GAME
      number_of_tiles 2048
      number_of_clumps 96
    elseif 5_PLAYER_GAME
      number_of_tiles 2560
      number_of_clumps 120
    elseif 6_PLAYER_GAME
      number_of_tiles 3072
      number_of_clumps 144
    elseif 7_PLAYER_GAME
      number_of_tiles 3584
      number_of_clumps 168
    elseif 8_PLAYER_GAME
      number_of_tiles 4096
      number_of_clumps 192
    endif
  }
```

---

### 358

> **They ask:** Let this follow the number of players.
>
> > *[Map of 13,964 characters, whole in the lesson itself.]*

**Vitruvius:** Take this out:

```rms
create_object FORAGE {
  number_of_objects 5
    number_of_groups 9320
    group_placement_radius 2
    set_tight_grouping
    set_gaia_object_only
  min_distance_group_placement 4
  temp_min_distance_group_placement 112
  min_distance_to_players 40
  terrain_to_place_on CENTER_TERRAIN_TYPE
}
```

and put this in its place:

```rms
if 2_PLAYER_GAME
else
create_object FORAGE {
  number_of_objects 5
    number_of_groups 9320
    group_placement_radius 2
    set_tight_grouping
    set_gaia_object_only
  min_distance_group_placement 4
  temp_min_distance_group_placement 112
  min_distance_to_players 40
  terrain_to_place_on CENTER_TERRAIN_TYPE
}
endif
```

The game asks the numbers of players in order and takes the first that is true. For four players nothing changes. `temp_min_distance_group_placement` keeps the groups of one block apart. I have read it, not played it.

---

### 359

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Give the land some height.
>
> The script has 173,455 characters in 5,898 lines. What stands where:
> 1-1888 before the first section: 0 blocks, 75 `if`
> 1889-2207 <PLAYER_SETUP>: 0 blocks, 5 `if`
> 2208-2263 <LAND_GENERATION>: 2 blocks, 1 `if`
> 2264-2389 <TERRAIN_GENERATION>: 12 blocks, 1 `if`
> 2390-2400 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 2401-5898 <OBJECTS_GENERATION>: 125 blocks, 48 `if`
>
> Names that exist: TRELLE_TERRAIN = 100, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF, WALL_PLACEHOLDER = 278.
>
> Actor areas that are taken: 1011 (MINING_CAMP), 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1310 (BARRACKS), 1320 (BLACKSMITH), 500 (BONFIRE), 501 (PH_GENERIC_ON), 101 (RELIC).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 2262:
```rms
<ELEVATION_GENERATION>
  create_elevation 3
  {
    enable_balanced_elevation
    base_terrain TRELLE_TERRAIN
    number_of_tiles 100000
    number_of_clumps 100000
  }
```

---

### 360

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Look at `create_terrain SECOND_TRANSITION`. On Medium it is right, but it does not change with the size of the map. Mend that.
>
> The script has 220,456 characters in 7,965 lines. What stands where:
> 1-1927 before the first section: 0 blocks, 75 `if`
> 1928-2240 <PLAYER_SETUP>: 0 blocks, 7 `if`
> 2241-2891 <LAND_GENERATION>: 14 blocks, 0 `if`
> 2892-2957 <ELEVATION_GENERATION>: 3 blocks, 0 `if`
> 2958-2992 <CLIFF_GENERATION>: 0 blocks, 1 `if`
> 2993-3852 <TERRAIN_GENERATION>: 90 blocks, 1 `if`
>   2994-3010 if THEME_AMERICAN / THEME_COLD / THEME_AFRICAN / THEME_EASTERN / THEME_TROPICAL / ...
>   3012-3019 create_terrain PLACEHOLDER_TERRAIN
>   3021-3028 create_terrain BASE_TERRAIN
>   3030-3036 create_terrain MIDDLE_TERRAIN
>   3038-3045 create_terrain PLACEHOLDER_TERRAIN
>   3047-3054 create_terrain BASE_TERRAIN
>   3056-3063 create_terrain MIDDLE_TERRAIN
>   3065-3087 create_terrain WATER_A
>   3089-3096 create_terrain PLACEHOLDER_TERRAIN
>   3098-3105 create_terrain BASE_TERRAIN
>   3107-3113 create_terrain FIRST_TRANSITION
>   3115-3122 create_terrain PLACEHOLDER_TERRAIN
>   3124-3131 create_terrain BASE_TERRAIN
>   3133-3139 create_terrain FIRST_TRANSITION
>   3141-3148 create_terrain SECOND_TRANSITION
>   3150-3157 create_terrain PLACEHOLDER_TERRAIN
>   3159-3166 create_terrain FIRST_TRANSITION
>   3168-3174 create_terrain SECOND_TRANSITION
>   3176-3183 create_terrain PLACEHOLDER_TERRAIN
>   3185-3192 create_terrain FIRST_TRANSITION
>   3194-3200 create_terrain SECOND_TRANSITION
>   3202-3224 create_terrain OUTSIDE_TERRAIN
>   3226-3233 create_terrain PLACEHOLDER_TERRAIN
>   3235-3242 create_terrain SECOND_TRANSITION
>   3244-3250 create_terrain OUTSIDE_TERRAIN
>   3252-3259 create_terrain PLACEHOLDER_TERRAIN
>   3261-3268 create_terrain SECOND_TRANSITION
>   3270-3276 create_terrain OUTSIDE_TERRAIN
>   3278-3285 create_terrain BASE_TERRAIN
>   3287-3294 create_terrain OUTSIDE_TERRAIN
>   3296-3304 create_terrain POND_TERRAIN
>   3306-3314 create_terrain POND_TERRAIN
>   3316-3324 create_terrain POND_TERRAIN
>   3326-3334 create_terrain POND_TERRAIN
>   3336 if COLLAPSE
>     3337-3344 create_terrain POND_OVERLAY
>     3346-3353 create_terrain POND_OVERLAY
>     3355-3362 create_terrain POND_OVERLAY
>     3364-3371 create_terrain POND_OVERLAY
>     3373-3380 create_terrain POND_OVERLAY
>     3382-3389 create_terrain POND_OVERLAY
>     3391-3398 create_terrain POND_OVERLAY
>     3400-3407 create_terrain POND_OVERLAY
>     3409-3416 create_terrain POND_OVERLAY
>     3418-3425 create_terrain POND_OVERLAY
>   ... more ...
> 3853-7965 <OBJECTS_GENERATION>: 135 blocks, 62 `if`
>
> Names that exist: SECOND_TRANSITION = 11, FIRST_TRANSITION = 3, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF.
>
> Actor areas that are taken: 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1300 (HOUSE), 1310 (BARRACKS), 1320 (BLACKSMITH), 501 (PH_LAND_ON), 503 (PH_WATER_ON), 504 (PH_WATER_ON), 505 (MOUNTAIN_GRASS_A), 101 (RELIC).
>
> Lines 3141 to 3148:
> ```rms
> create_terrain SECOND_TRANSITION
>   {
>     base_terrain FIRST_TRANSITION
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>       spacing_to_other_terrain_types 9
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 3141 to 3148:
```rms
  create_terrain SECOND_TRANSITION
  {
    base_terrain FIRST_TRANSITION
    land_percent 100
    number_of_clumps 512
    set_scale_by_groups

    if TINY_MAP
      spacing_to_other_terrain_types 7
    elseif SMALL_MAP
      spacing_to_other_terrain_types 8
    elseif MEDIUM_MAP
      spacing_to_other_terrain_types 9
    elseif LARGE_MAP
      spacing_to_other_terrain_types 10
    elseif HUGE_MAP
      spacing_to_other_terrain_types 11
    elseif GIGANTIC_MAP
      spacing_to_other_terrain_types 12
    elseif LUDIKRIS_MAP
      spacing_to_other_terrain_types 16
    endif
  }
```

---

### 361

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: There is too little forest. Add more.
>
> The script has 52,125 characters in 1,649 lines. What stands where:
> 1-667 before the first section: 0 blocks, 11 `if`
> 668-686 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 687-773 <LAND_GENERATION>: 2 blocks, 0 `if`
> 774-867 <ELEVATION_GENERATION>: 1 blocks, 4 `if`
> 868-887 <CLIFF_GENERATION>: 0 blocks, 1 `if`
> 888-1167 <TERRAIN_GENERATION>: 43 blocks, 6 `if`
>   ... more ...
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
>   1151 create_terrain BASE_FOREST_BLEND
>   1152 create_terrain BASE_FOREST_BLEND
>   1153 create_terrain BASE_FOREST_BLEND
>   1154 create_terrain BASE_FOREST_BLEND
>   1156-1166 if NEARCTIC_TEMPERATE: SNOW_LIGHT
> 1168-1649 <OBJECTS_GENERATION>: 7 blocks, 8 `if`
>
> Names that exist: BASE_FOREST_BLEND = 0, BASE_FOREST_VARIATION_B = 104, AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_TYPE_BALANCED, HUNTABLE_ADDITIONAL_DISTANCE = rnd(36,40), HUNTABLE_ADDITIONAL_GROUPS = 1, HUNTABLE_DISTANCE = rnd(20,28), HUNTABLE_SMALL_DISTANCE = 18, HUNTABLE_SMALL_GROUPS = 1, HUNTABLE_SMALL_COUNT = 8, HUNTABLE_GROUPS = 1, HUNTABLE_COUNT = 4, GAME_CHICKEN, GAME_HUNTABLE.
>
> Actor areas that are taken: 8000 (WILD_ANIMAL), 8001 (AESTHETIC_FLAT), 8002 (AESTHETIC_GROUPED), 8003 (AESTHETIC_SCATTER), 8010 (SOLID_OBJECT), 8011 (SOLID_SURROUND).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

After line 1154:
```rms
  create_terrain BASE_FOREST_BLEND { base_terrain BASE_FOREST_VARIATION_B land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
  create_terrain BASE_FOREST_BLEND { base_terrain BASE_FOREST_VARIATION_B land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
```

---

### 362

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: We also want to play this on Tiny and on the largest maps. Let the numbers follow the size.
>
> The script has 220,538 characters in 7,965 lines. What stands where:
> 1-1927 before the first section: 0 blocks, 75 `if`
> 1928-2240 <PLAYER_SETUP>: 0 blocks, 7 `if`
> 2241-2876 <LAND_GENERATION>: 14 blocks, 0 `if`
>   2242 base_terrain FIRST_TRANSITION
>   2243 enable_waves 0
>   2245-2294 create_land
>   2296-2351 create_land
>   2353-2408 create_land
>   2410-2465 create_land
>   2467-2522 create_land
>   2524-2579 create_land
>   2581-2636 create_land
>   2638-2693 create_land
>   2695-2750 create_land
>   2752-2779 create_land
>   2781-2808 create_land
>   2810-2822 create_land
>   2824-2851 create_land
>   2853-2875 create_player_lands
> 2877-2942 <ELEVATION_GENERATION>: 3 blocks, 0 `if`
> 2943-2977 <CLIFF_GENERATION>: 0 blocks, 1 `if`
> 2978-3852 <TERRAIN_GENERATION>: 90 blocks, 1 `if`
> 3853-7965 <OBJECTS_GENERATION>: 135 blocks, 62 `if`
>
> Names that exist: BASE_TERRAIN = 0, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF, LIMIT_GENERATION.
>
> Actor areas that are taken: 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1300 (HOUSE), 1310 (BARRACKS), 1320 (BLACKSMITH), 501 (PH_LAND_ON), 503 (PH_WATER_ON), 504 (PH_WATER_ON), 505 (MOUNTAIN_GRASS_A), 101 (RELIC).
>
> Lines 2810 to 2822:
> ```rms
> create_land
>   {
>     terrain_type BASE_TERRAIN
>     land_percent 100
>     base_size 0
>     top_border 19
>     left_border 19
>     right_border 19
>     bottom_border 19
>       land_position 76 24
>
>     land_id 500
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 2810 to 2822:
```rms
  create_land
  {
    terrain_type BASE_TERRAIN
    land_percent 100
    base_size 0
    top_border 19
    left_border 19
    right_border 19
    bottom_border 19

    if TINY_MAP
      land_position 75 25
    elseif SMALL_MAP
      land_position 75 25
    elseif MEDIUM_MAP
      land_position 76 24
    elseif LARGE_MAP
      land_position 77 23
    elseif HUGE_MAP
      land_position 78 22
    elseif GIGANTIC_MAP
      land_position 79 21
    elseif LUDIKRIS_MAP
      land_position 82 18
    endif

    land_id 500
  }
```

---

[Next page](grow_v1_18.md)
