# For the next class: a finished map grows, piece by piece, page 28 of 34

### 569

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add patches of other ground. I think of this: wall blend, 100 percent in 512 clumps; wall blend, 100 percent in 512 clumps; wall blend, 100 percent in 512 clumps; wall blend, 100 percent in 512 clumps; wall blend, 100 percent in 512 clumps.
>
> The script has 238,654 characters in 5,462 lines. What stands where:
> 1-139 before the first section: 0 blocks, 1 `if`
> 140-187 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 188-233 <ELEVATION_GENERATION>: 5 blocks, 0 `if`
> 234-237 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 238-2229 <TERRAIN_GENERATION>: 819 blocks, 14 `if`
>   ... more ...
>   794 create_terrain WALL_BLEND
>   795 create_terrain WALL_BLEND
>   796 create_terrain WALL_BLEND
>   797 create_terrain WALL_BLEND
>   798 create_terrain WALL_BLEND
>   799 create_terrain WALL_BLEND
>   800 create_terrain WALL_BLEND
>   801 create_terrain WALL_BLEND
>   802 create_terrain WALL_BLEND
>   803 create_terrain WALL_BLEND
>   804 create_terrain WALL_BLEND
>   805 create_terrain WALL_BLEND
>   806 create_terrain WALL_BLEND
>   807 create_terrain WALL_BLEND
>   808 create_terrain WALL_BLEND
>   809 create_terrain WALL_BLEND
>   810 create_terrain WALL_BLEND
>   811 create_terrain WALL_BLEND
>   812 create_terrain WALL_BLEND
>   813 create_terrain WALL_BLEND
>   814 create_terrain WALL_BLEND
>   815 create_terrain WALL_BLEND
>   816 create_terrain WALL_BLEND
>   817 create_terrain WALL_BLEND
>   818 create_terrain WALL_BLEND
>   819 create_terrain WALL_BLEND
>   820 create_terrain WALL_BLEND
>   821 create_terrain WALL_BLEND
>   822 create_terrain WALL_BLEND
>   823 create_terrain WALL_BLEND
>   824 create_terrain WALL_BLEND
>   825 create_terrain WALL_BLEND
>   826 create_terrain WALL_BLEND
>   827 create_terrain WALL_BLEND
>   828 create_terrain WALL_BLEND
>   829 create_terrain WALL_BLEND
>   830 create_terrain WALL_BLEND
>   831 create_terrain WALL_BLEND
>   832 create_terrain WALL_BLEND
>   833 create_terrain WALL_BLEND
>   834 create_terrain WALL_BLEND
>   835 create_terrain WALL_BLEND
>   836 create_terrain WALL_BLEND
>   837 create_terrain WALL_BLEND
>   838 create_terrain WALL_BLEND
>   ... more ...
> 2230-5462 <OBJECTS_GENERATION>: 96 blocks, 3 `if`
>
> Names that exist: WALL_BLEND = 76, WALL_TERRAIN = 40, AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_TYPE_UNRESTRICTED, SALTWATER_CAA_A = 2500, SALTWATER_COUNT = 1024, FRESHWATER_CAA_A = 2502, FRESHWATER_ZONE_DISTANCE = 2, FRESHWATER_COUNT = 1024, LUREABLE_DISTANCE = 12, HUNTABLE_SMALL_GROUPS = 1, HUNTABLE_SMALL_COUNT = 8, HERDABLE_DISTANCE = 16, HERDABLE_STARTING_COUNT_FOUR.
>
> Actor areas that are taken: 1001 (FORAGE_BUSH), 11001 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1021 (STONE), 11021 (PLACEHOLDER_GENERIC), 1030 (WILD_CHICKEN_BLACK), 1035 (HERDABLE_B), 1045 (HUNTABLE_B), 1050 (LUREABLE_B), 180 (TIGER), 190 (TREE_PINE), 1190 (PLACEHOLDER_GENERIC), 8000 (SEA_ROCKS_A).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

After line 815:
```rms
  create_terrain WALL_BLEND { base_terrain WALL_TERRAIN land_percent 100 number_of_clumps 512 terrain_mask 1 }
  create_terrain WALL_BLEND { base_terrain WALL_TERRAIN land_percent 100 number_of_clumps 512 terrain_mask 1 }
  create_terrain WALL_BLEND { base_terrain WALL_TERRAIN land_percent 100 number_of_clumps 512 terrain_mask 1 }
  create_terrain WALL_BLEND { base_terrain WALL_TERRAIN land_percent 100 number_of_clumps 512 terrain_mask 1 }
  create_terrain WALL_BLEND { base_terrain WALL_TERRAIN land_percent 100 number_of_clumps 512 terrain_mask 1 }
  create_terrain WALL_BLEND { base_terrain WALL_TERRAIN land_percent 100 number_of_clumps 512 terrain_mask 1 }
```

---

### 570

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The herds are missing. Add them for every player.
>
> The script has 18,371 characters in 672 lines. What stands where:
> 1-13 before the first section: 0 blocks, 0 `if`
> 14-20 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 21-75 <LAND_GENERATION>: 6 blocks, 0 `if`
> 76-86 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 87-270 <TERRAIN_GENERATION>: 54 blocks, 0 `if`
> 271-672 <OBJECTS_GENERATION>: 22 blocks, 3 `if`
>   273-276 create_object TOWN_CENTER for every player
>   278-284 create_object VILLAGER for every player
>   286-292 create_object SCOUT for every player
>   294-316 if REGICIDE: KING, VILLAGER, CASTLE
>   318-320 if EMPIRE_WARS
>   323-337 create_object DLC_ORANGEBUSH for every player
>   340-355 create_object GOLD for every player
>   358-374 create_object GOLD for every player
>   377-392 create_object STONE for every player
>   394 if DEATH_MATCH
>   395 elseif DEFEND_WONDER
>   396 else
>     399-408 create_object BOAR for every player
>     411-431 create_object DLC_GOAT for every player
>     433-461 create_object DLC_OSTRICH for every player
>   463 endif of DEATH_MATCH
>   465-490 create_object RELIC
>   493-497 create_object SHORE_FISH
>   498-503 create_object FISH_PERCH
>   504-509 create_object FISH_PERCH
>   512-542 create_object GOLD
>   545-579 create_object STONE
>   581 if DEATH_MATCH
>   582 elseif DEFEND_WONDER
>   583 else
>     586-594 create_object DLC_OSTRICH
>     595-615 if TINY_MAP / else: DLC_GOAT, BOAR
>     618-632 create_object WOLF
>     635-643 create_object DLC_ACACIATREE for every player
>     644-652 create_object DLC_ACACIATREE for every player
>     655-664 create_object DLC_DRAGONTREE
>   665 endif of DEATH_MATCH
>   668-672 create_object FALCON
>
> Names that exist: PLACEHOLDER_2 = 69, PLACEHOLDER_1 = 68, FALCON = 1056, WET_GRAVEL = 81, MUD = 76, UNDERBRUSH_LEAVES = 71, GRAVEL = 70.
>
> Actor areas that are taken: 11 (DLC_ORANGEBUSH), 12 (GOLD).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

After line 397:
```rms
/* starting sheep - start with 1 under your control */
create_object DLC_GOAT {
  number_of_objects 3
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 7
  set_circular_placement
  find_closest
  actor_area 6
  actor_area_radius 1
}
create_object DLC_GOAT {
  number_of_objects 1
  set_place_for_every_player
  min_distance_to_players 7
  set_circular_placement
  actor_area_to_place_in 6
}
```

---

### 571

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Each player needs more to mine at home.
>
> The script has 564,665 characters in 23,450 lines. What stands where:
> 1-1908 before the first section: 0 blocks, 75 `if`
> 1909-2227 <PLAYER_SETUP>: 0 blocks, 5 `if`
> 2228-17637 <LAND_GENERATION>: 426 blocks, 12 `if`
> 17638-17639 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 17640-19726 <TERRAIN_GENERATION>: 193 blocks, 13 `if`
> 19727-23450 <OBJECTS_GENERATION>: 123 blocks, 55 `if`
>   ... more ...
>     20974-20981 if 1_PLAYER_GAME / 2_PLAYER_GAME / 3_PLAYER_GAME / 4_PLAYER_GAME / 5_PLAYER_GAME / ...
>     20983 if INFINITE_RESOURCES
>     20984 else
>       20985-21006 create_object PH_GENERIC_OFF for every player
>       21008 if DEATH_MATCH
>       21009 else
>         21011-21041 create_object SHRUB for every player
>         21043-21088 if EW_FEUDAL / else: PH_GENERIC_OFF
>       21089 endif of DEATH_MATCH
>       21092-21124 create_object GOLD for every player
>       21126-21171 if EW_FEUDAL / else: PH_GENERIC_OFF
>       21175-21196 create_object PH_GENERIC_OFF for every player
>       21199-21237 create_object STONE for every player
>       21239-21284 if EW_FEUDAL / else: PH_GENERIC_OFF
>       21288-21309 create_object PH_GENERIC_OFF for every player
>       21312-21352 create_object GOLD for every player
>       21354-21399 if EW_FEUDAL / else: PH_GENERIC_OFF
>       21403-21424 create_object PH_GENERIC_OFF for every player
>       21427-21469 create_object STONE for every player
>       21471-21516 if EW_FEUDAL / else: PH_GENERIC_OFF
>       21519-21563 create_object GOLD for every player
>       21565-21610 if EW_FEUDAL / else: PH_GENERIC_OFF
>     21614 endif of INFINITE_RESOURCES
>     21616 if DEATH_MATCH
>     21617 elseif INFINITE_RESOURCES
>     21618 else
>       21619 if EMPIRE_WARS
>         21620-21635 create_object PH_GENERIC_OFF for every player
>         21637-21654 create_object PH_GENERIC_OFF for every player
>         21656-21672 create_object PH_GENERIC_OFF for every player
>         21674-21690 create_object PH_GENERIC_OFF for every player
>       21691 endif of EMPIRE_WARS
>       21693-21712 if EMPIRE_WARS: PH_GENERIC_ON, PH_GENERIC_OFF
>       21714-21732 create_object HERDABLE_A for every player
>       21734-21749 create_object HERDABLE_A for every player
>       21751-21766 create_object HERDABLE_A for every player
>       21768-21789 if FAT_HERDABLE / else: HERDABLE_A
>       21791-21850 if EW_FEUDAL / else: HERDABLE_A
>       21852-21890 create_object PH_GENERIC_OFF for every player
>       21892-21910 create_object LUREABLE_A for every player
>       21912-21928 if COMBINE_UNGULATE
>       21930-21934 if SYMBIOSIS_A / else: UNGULATE_B, UNGULATE_A
>       21935 {
>       21936 set_place_for_every_player
>       21937 set_gaia_object_only
>   ... more ...
>
> Names that exist: INTROVERTED_RESOURCES, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF, SYMBIOSIS_D.
>
> Actor areas that are taken: 1011 (MINING_CAMP), 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1310 (BARRACKS), 1320 (BLACKSMITH), 500 (PH_WATER_ON), 501 (PH_WATER_ON), 101 (RELIC).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

After line 21613:
> *[Map of 3,223 characters, whole in the lesson itself.]*

---

### 572

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: It is flat as a table. Add hills.
>
> The script has 14,616 characters in 716 lines. What stands where:
> 2-11 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 12-35 <LAND_GENERATION>: 2 blocks, 0 `if`
> 36-73 <TERRAIN_GENERATION>: 4 blocks, 1 `if`
> 74-716 <OBJECTS_GENERATION>: 22 blocks, 28 `if`
>
> Names that exist: MIDTERR = 14, PALM__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 34:
```rms
<ELEVATION_GENERATION>
create_elevation 1
{
  base_terrain MIDTERR
  number_of_tiles 625
  number_of_clumps 24
  set_scale_by_groups
}
create_elevation 3
{
  base_terrain MIDTERR
  number_of_tiles 625
  number_of_clumps 24
  set_scale_by_groups
}
create_elevation 5
{
  base_terrain MIDTERR
  number_of_tiles 625
  number_of_clumps 24
  set_scale_by_groups
}
```

---

### 573

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The ground looks painted with one brush. Mix it. I think of this: leaves, 1 percent.
>
> The script has 24,953 characters in 968 lines. What stands where:
> 1-5 before the first section: 0 blocks, 0 `if`
> 6-11 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 12-487 <LAND_GENERATION>: 19 blocks, 2 `if`
> 488-512 <ELEVATION_GENERATION>: 6 blocks, 0 `if`
> 513-614 <TERRAIN_GENERATION>: 44 blocks, 0 `if`
>   515 color_correction CC_DESERT
>   517 create_terrain GRAVEL
>   519 create_terrain DLC_BEACH2
>   521 create_terrain DLC_DESERTGRAVEL
>   522 create_terrain DLC_DESERTGRAVEL
>   524 create_terrain LEAVES
>   525 create_terrain MEDITERRANEAN_FOREST
>   526 create_terrain LEAVES
>   527 create_terrain MEDITERRANEAN_FOREST
>   528 create_terrain LEAVES
>   529 create_terrain MEDITERRANEAN_FOREST
>   530 create_terrain LEAVES
>   531 create_terrain MEDITERRANEAN_FOREST
>   532 create_terrain LEAVES
>   533 create_terrain MEDITERRANEAN_FOREST
>   534 create_terrain LEAVES
>   535 create_terrain MEDITERRANEAN_FOREST
>   536 create_terrain LEAVES
>   537 create_terrain MEDITERRANEAN_FOREST
>   538 create_terrain LEAVES
>   539 create_terrain MEDITERRANEAN_FOREST
>   540 create_terrain LEAVES
>   541 create_terrain MEDITERRANEAN_FOREST
>   542 create_terrain LEAVES
>   543 create_terrain MEDITERRANEAN_FOREST
>   544 create_terrain LEAVES
>   545 create_terrain MEDITERRANEAN_FOREST
>   546 create_terrain LEAVES
>   547 create_terrain MEDITERRANEAN_FOREST
>   548 create_terrain LEAVES
>   549 create_terrain MEDITERRANEAN_FOREST
>   550 create_terrain MEDITERRANEAN_FOREST
>   551 create_terrain LEAVES
>   552 create_terrain MEDITERRANEAN_FOREST
>   555 create_terrain DIRT
>   556 create_terrain DLC_DRYGRASS
>   558 create_terrain DLC_ACACIAFOREST
>   561-567 create_terrain WATER
>   568-573 create_terrain WATER
>   574-580 create_terrain MED_WATER
>   581-586 create_terrain MED_WATER
>   587-593 create_terrain DEEP_WATER
>   594-599 create_terrain DEEP_WATER
>   600-606 create_terrain DLC_WATER4
>   607-612 create_terrain DLC_WATER4
> 615-670 <CONNECTION_GENERATION>: 3 blocks, 1 `if`
> 671-968 <OBJECTS_GENERATION>: 26 blocks, 1 `if`
>
> Names that exist: ASSIGN_LAND_9, ASSIGN_LAND_1, ASSIGN_LAND_6, ASSIGN_LAND_4, ASSIGN_LAND_8, ASSIGN_LAND_2, ASSIGN_LAND_7, ASSIGN_LAND_3, ASSIGN_LAND_5, BALANCED_TEAMS, T1_DOWN, T1_UP, BEACH_BUILDABLE = 80, GRAVEL = 70.
>
> Actor areas that are taken: 14 (DLC_ORANGEBUSH), 15 (GOLD).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

After line 549:
```rms
create_terrain LEAVES { base_terrain GRASS land_percent 1 spacing_to_other_terrain_types 4 }
```

---

### 574

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add woods.
>
> The script has 239,700 characters in 8,939 lines. What stands where:
> 1-1912 before the first section: 0 blocks, 75 `if`
> 1913-2250 <PLAYER_SETUP>: 0 blocks, 7 `if`
> 2251-2689 <LAND_GENERATION>: 39 blocks, 3 `if`
> 2690-2749 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 2750-5136 <TERRAIN_GENERATION>: 214 blocks, 21 `if`
>   ... more ...
>       3499-3505 create_terrain PLACEHOLDER_TERRAIN
>       3507-3513 create_terrain PLACEHOLDER_TERRAIN
>       3515-3521 create_terrain PLACEHOLDER_TERRAIN
>       3523-3529 create_terrain PLACEHOLDER_TERRAIN
>       3531-3537 create_terrain PLACEHOLDER_TERRAIN
>       3539-3545 create_terrain PLACEHOLDER_TERRAIN
>       3547-3553 create_terrain PLACEHOLDER_TERRAIN
>       3555-3561 create_terrain PLACEHOLDER_TERRAIN
>       3563-3569 create_terrain PLACEHOLDER_TERRAIN
>       3571-3577 create_terrain PLACEHOLDER_TERRAIN
>       3579-3585 create_terrain PLACEHOLDER_TERRAIN
>       3587-3593 create_terrain PLACEHOLDER_TERRAIN
>     3594 endif of INVALID_FOREST
>     3596 if VALID_FOREST
>       3597-3640 create_terrain SPAWN_FOREST
>       3642-3661 if ENABLE_EXTRA_CLUMP: EXTRA_CLUMP_TERRAIN
>       3663-3706 create_terrain SPAWN_FOREST
>       3708-3727 if ENABLE_EXTRA_CLUMP: EXTRA_CLUMP_TERRAIN
>       3729-3772 create_terrain SPAWN_FOREST
>       3774-3793 if ENABLE_EXTRA_CLUMP: EXTRA_CLUMP_TERRAIN
>       3795-3838 create_terrain SPAWN_FOREST
>       3840-3859 if ENABLE_EXTRA_CLUMP: EXTRA_CLUMP_TERRAIN
>       3862-3881 if ENABLE_EXTRA_CLUMP: EXTRA_CLUMP_TERRAIN
>       3883-3926 create_terrain SPAWN_FOREST
>       3928-3947 if ENABLE_EXTRA_CLUMP: EXTRA_CLUMP_TERRAIN
>       3949-3992 create_terrain SPAWN_FOREST
>       3994-4013 if ENABLE_EXTRA_CLUMP: EXTRA_CLUMP_TERRAIN
>       4015-4058 create_terrain SPAWN_FOREST
>       4060-4079 if ENABLE_EXTRA_CLUMP: EXTRA_CLUMP_TERRAIN
>     4080 else
>       4081-4119 create_terrain SPAWN_FOREST
>     4120 endif of VALID_FOREST
>     4122 if DEBUG_MODE
>     4123 else
>       4124-4129 create_terrain SPAWN_TERRAIN
>       4131-4136 create_terrain SPAWN_TERRAIN
>       4138-4143 create_terrain SPAWN_TERRAIN
>       4145-4150 create_terrain SPAWN_TERRAIN
>       4152-4157 create_terrain SPAWN_TERRAIN
>       4159-4164 create_terrain SPAWN_TERRAIN
>       4166-4171 create_terrain SPAWN_TERRAIN
>       4173-4178 create_terrain SPAWN_TERRAIN
>       4180-4188 if ORIGIN_CONSTANT / else: SPAWN_TERRAIN
>       4190-4195 create_terrain SPAWN_TERRAIN
>       4197-4202 create_terrain SPAWN_TERRAIN
>   ... more ...
> 5137-5147 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 5148-8939 <OBJECTS_GENERATION>: 145 blocks, 46 `if`
>
> Names that exist: REPLACE_E = 33, SPAWN_FOREST = 20, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF.
>
> Actor areas that are taken: 1011 (MINING_CAMP), 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1310 (BARRACKS), 1320 (BLACKSMITH), 510 (FLAME_A), 514 (PLANT_DEAD), 101 (RELIC).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`. `set_avoid_player_start_areas` keeps it away from the towns.

After line 3860:
```rms
      create_terrain SPAWN_FOREST
      {
        base_terrain REPLACE_E

        if TEAMS_CONNECTED
          number_of_tiles 157
          number_of_clumps 3
          set_scale_by_groups
        else
          if DYNAMIC_SIZE
            if MEDIUM_MAP
              number_of_tiles 209
              number_of_clumps 4
            elseif LARGE_MAP
              number_of_tiles 198
              number_of_clumps 4
            elseif HUGE_MAP
              number_of_tiles 187
              number_of_clumps 4
            elseif LUDIKRIS_MAP
              number_of_tiles 880
              number_of_clumps 16
            else
              number_of_tiles 220
              number_of_clumps 4
            endif
          else
            number_of_tiles 220
            number_of_clumps 4
          endif
        endif

        if AVOID_SPAWN
          set_avoid_player_start_areas
        endif

        if AVOID_SPAWN_SPECIFIC
          set_avoid_player_start_areas $SpawnAvoidance
        endif

        if ENABLE_AVOIDANCE
          spacing_to_other_terrain_types 0
        endif
      }
```

---

### 575

> **They ask:** I want to add a second `start_random` inside the first one. May I?

**Vitruvius:** No, they cannot stand inside each other. Throw the first dice only for a name, with `#define`, and ask for that name later:

```rms
start_random
percent_chance 50 #define DRY
percent_chance 50 #define WET
end_random

if WET
start_random
percent_chance 50 #define ONE_LAKE
percent_chance 50 #define TWO_LAKES
end_random
endif
```

---

### 576

> **They ask:** We also want to play Regicide on it. Add what is missing.
>
> > *[Map of 4,892 characters, whole in the lesson itself.]*

**Vitruvius:** After the block `create_object RELIC`, put this in:

```rms
if REGICIDE

create_object KING
{
  set_place_for_every_player
  min_distance_to_players       6
  max_distance_to_players       8
}

create_object WATCH_TOWER
{
  number_of_objects             1
  set_place_for_every_player
  min_distance_to_players    3
  max_distance_to_players    6
}

endif
```

All of it stands in `if REGICIDE`, so every other game stays as it was. `set_place_for_every_player` gives the same to each player. I have read it, not played it.

---

### 577

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add hunting for each player.
>
> The script has 26,155 characters in 953 lines. What stands where:
> 1-25 before the first section: 0 blocks, 0 `if`
> 26-56 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 57-90 <LAND_GENERATION>: 5 blocks, 0 `if`
> 91-108 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 109-203 <TERRAIN_GENERATION>: 10 blocks, 0 `if`
> 204-953 <OBJECTS_GENERATION>: 40 blocks, 12 `if`
>   ... more ...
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
>     679-701 create_object SHEEP for every player
>     702-724 create_object SHEEP for every player
>   726 endif of EW_DARK
>   729-742 create_object FORAGE for every player
>   745-760 create_object GOLD for every player
>   761-775 create_object GOLD for every player
>   778-791 create_object STONE for every player
>   793-820 create_object DEER for every player
>   822-837 create_object WOLF for every player
>   840-847 create_object DLC_DEADTREE for every player
>   849-860 create_object DLC_DEADTREE for every player
>   862-867 create_object DLC_DEADTREE
>   869-876 create_object GRAVE
>   878-885 create_object SKELETON
>   887-893 create_object RUINS
>   895-901 create_object RUINED_TEMPLE
>   903-908 create_object DLC_DEADTREE
>   910-917 create_object RELIC
>   919-928 create_object GOLD
>   930-939 create_object STONE
>   941-947 create_object DLC_ANIMALSKELETON
>   950-953 create_object DLC_VULTURE
>
> Names that exist: EQUALITY_C, EQUALITY_B, EQUALITY_A, EW_DEFAULT, EW_POST, EW_IMPERIAL, EW_CASTLE, EW_FEUDAL, EW_REVEALER = 851, EW_DARK, LUMBERJACK_MALE = 123, LUMBERJACK_FEMALE = 218, LAZY_VILLAGER = 1285, PH_PLAYER_OFF = 647, PH_NEUTRAL_OFF = 346, S_STRAGGLER = 1250.
>
> Actor areas that are taken: 1026 (ONGRID_PLACEHOLDER_2), 1030 (ONGRID_PLACEHOLDER_2), 1035 (ONGRID_PLACEHOLDER_2), 5100 (PH_NEUTRAL_OFF), 5101 (PH_NEUTRAL_OFF), 5103 (PH_NEUTRAL_OFF), 5104 (PH_NEUTRAL_OFF), 20 (HERDABLE_A), 1113 (HERDABLE_A), 21 (HERDABLE_B), 30 (LUREABLE_A), 2 (PH_PLAYER_OFF), 11 (S_STRAGGLER), 1300 (HOUSE), 6 (SHEEP), 10012 (GOLD).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

After line 676:
```rms
create_object BOAR {
  number_of_groups 2
  set_gaia_object_only
  set_place_for_every_player
  avoid_forest_zone 2
  avoid_actor_area 1014
  avoid_actor_area 1234
  max_distance_to_players 18
  set_circular_placement
  min_distance_group_placement 2
}
```

---

### 578

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make sure that the players can reach each other.
>
> The script has 204,644 characters in 7,114 lines. What stands where:
> 1-1940 before the first section: 0 blocks, 75 `if`
> 1941-2253 <PLAYER_SETUP>: 0 blocks, 7 `if`
> 2254-2308 <LAND_GENERATION>: 3 blocks, 0 `if`
> 2309-2339 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 2340-2374 <CLIFF_GENERATION>: 0 blocks, 1 `if`
> 2375-2964 <TERRAIN_GENERATION>: 61 blocks, 1 `if`
> 2965-7114 <OBJECTS_GENERATION>: 132 blocks, 64 `if`
>
> Names that exist: WATER_A = 1, CONNECTION_TERRAIN = 4, BASE_TERRAIN = 52, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A.
>
> Actor areas that are taken: 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1300 (HOUSE), 1310 (BARRACKS), 1320 (BLACKSMITH), 500 (PH_LAND_ON), 501 (WELL), 502 (BARRELS), 503 (PH_WATER_ON), 101 (RELIC).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 2963:
```rms
<CONNECTION_GENERATION>
  create_connect_to_nonplayer_land
  {
    replace_terrain WATER_A CONNECTION_TERRAIN
    replace_terrain WATER_A CONNECTION_TERRAIN

    terrain_cost BASE_TERRAIN 1
    terrain_cost WATER_A 1

    terrain_size WATER_A 10 1
  }
```

---

### 579

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: King of the Hill should do without the part with nubian pyramid, rug. Every other game keeps it.
>
> The script has 192,598 characters in 6,626 lines. What stands where:
> 1-1886 before the first section: 0 blocks, 75 `if`
> 1887-2207 <PLAYER_SETUP>: 0 blocks, 5 `if`
> 2208-2286 <LAND_GENERATION>: 4 blocks, 0 `if`
> 2287-2317 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 2318-2621 <TERRAIN_GENERATION>: 32 blocks, 1 `if`
> 2622-2632 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 2633-6626 <OBJECTS_GENERATION>: 131 blocks, 58 `if`
>   ... more ...
>         5593-5641 if EW_DARK: VILLAGER, PH_COMPOSITE_OFF, HOUSE
>         5643 if EW_FEUDAL
>           5644-5650 create_object FARM for every player
>           5656-5706 if ENABLE_FORAGERS: PH_GENERIC_OFF, MILL, VILLAGER
>           5712-5761 if ENABLE_HUNTERS: PH_GENERIC_OFF, MILL, VILLAGER
>           5767-5816 if ENABLE_FISHERMEN: PH_GENERIC_OFF, MILL, VILLAGER
>           5822-5859 if ENABLE_DOCK: PH_GENERIC_ON
>           5865-5874 create_object PH_GENERIC_OFF for every player
>           5876-5893 create_object MINING_CAMP for every player
>           5895-5910 create_object VILLAGER for every player
>           5912-5922 create_object PH_GENERIC_OFF for every player
>           5928-5956 create_object LUMBER_CAMP for every player
>           5958-5977 create_object VILLAGER for every player
>           5979-5989 create_object PH_GENERIC_OFF for every player
>           5995-6024 create_object LUMBER_CAMP for every player
>           6026-6046 create_object VILLAGER for every player
>           6048-6058 create_object PH_GENERIC_OFF for every player
>           6064-6094 create_object LUMBER_CAMP for every player
>           6096-6117 create_object VILLAGER for every player
>           6119-6129 create_object PH_GENERIC_OFF for every player
>           6131-6159 create_object HOUSE for every player
>           6161-6187 create_object BARRACKS for every player
>           6189-6217 create_object BLACKSMITH for every player
>         6218 endif of EW_FEUDAL
>       6219 endif of EMPIRE_WARS
>       6221 #define AESTHETICS
>       6222 if AESTHETICS
>         6223-6227 create_object BIRD_A
>         6229-6233 create_object BIRD_B
>         6235-6243 create_object NUBIAN_PYRAMID
>         6245-6255 create_object RUG
>         6257-6285 create_object CACTUS
>         6287-6312 create_object ANIMAL_SKELETON
>         6314-6339 create_object WILDLIFE
>       6340 endif of AESTHETICS
>     6341 endif of EXTRA_STUFF
>     6343 if BALANCED_RELICS
>       6344 if LUDIKRIS_MAP
>         6345-6365 create_object RELIC
>       6366 else
>         6367-6501 create_object RELIC
>         6503-6623 create_object RELIC for every player
>       6624 endif of LUDIKRIS_MAP
>     6625 endif of BALANCED_RELICS
>   6626 endif of TERRAIN_DEBUGGING
>
> Names that exist: RUG = 711, NUBIAN_PYRAMID = 1563, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF.
>
> Actor areas that are taken: 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1310 (BARRACKS), 1320 (BLACKSMITH), 500 (NUBIAN_PYRAMID), 501 (RUG), 502 (CACTUS), 503 (ANIMAL_SKELETON), 101 (RELIC).
>
> Lines 6235 to 6255:
> ```rms
> create_object NUBIAN_PYRAMID
>           {
>             min_distance_to_players 0
>             max_distance_to_players 0
>             place_on_specific_land_id 420
>
>             actor_area 500
>             actor_area_radius 4
>           }
>
>           create_object RUG
>           {
>             number_of_objects 4
>             min_distance_to_players 2
>             max_distance_to_players 3
>             temp_min_distance_group_placement 2
>             place_on_specific_land_id 420
>
>             actor_area 501
>             actor_area_radius 2
>           }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** There is no word for "not", so the first half after `if KING_OT_HILL` stays empty, and `else` serves every other game. They stay as they were. `temp_min_distance_group_placement` keeps the groups of one block apart.

Instead of lines 6235 to 6255:
```rms
        if KING_OT_HILL
        else
          create_object NUBIAN_PYRAMID
          {
            min_distance_to_players 0
            max_distance_to_players 0
            place_on_specific_land_id 420

            actor_area 500
            actor_area_radius 4
          }

          create_object RUG
          {
            number_of_objects 4
            min_distance_to_players 2
            max_distance_to_players 3
            temp_min_distance_group_placement 2
            place_on_specific_land_id 420

            actor_area 501
            actor_area_radius 2
          }
        endif
```

---

### 580

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Every builder needs a little wood at hand. Add single trees.
>
> The script has 46,026 characters in 1,714 lines. What stands where:
> 1-639 before the first section: 0 blocks, 37 `if`
> 640-677 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 678-771 <LAND_GENERATION>: 1 blocks, 5 `if`
> 772-813 <ELEVATION_GENERATION>: 1 blocks, 1 `if`
> 814-1005 <TERRAIN_GENERATION>: 18 blocks, 1 `if`
> 1006-1109 <CONNECTION_GENERATION>: 4 blocks, 1 `if`
> 1110-1714 <OBJECTS_GENERATION>: 31 blocks, 4 `if`
>   1113 #const REED_TREE 1350
>   1114-1132 if DE_AVAILABLE / else: REED_TREE, ROCK
>   1135-1139 create_object TOWN_CENTER for every player
>   1141-1147 create_object VILLAGER for every player
>   1149-1155 create_object SCOUT for every player
>   1157-1179 if REGICIDE: KING, VILLAGER, CASTLE
>   1181 #const OUTLAW 158
>   1182 #const MASKING_UNIT 127
>   1184-1209 if SPECIAL_CENTER: MAP_REVEALER, OUTLAW, MASKING_UNIT
>   1212-1238 create_object RELIC
>   1241-1253 create_object BERRY_TYPE for every player
>   1256-1268 create_object GOLD for every player
>   1271-1289 create_object GOLD for every player
>   1292-1310 create_object GOLD for every player
>   1313-1325 create_object STONE for every player
>   1328-1346 create_object STONE for every player
>   1348 if DEATH_MATCH
>   1349 elseif DEFEND_WONDER
>   1350 else
>     1351-1362 create_object SHEEP_TYPE for every player
>     1363-1390 create_object SHEEP_TYPE for every player
>     1392-1421 create_object DEER_TYPE for every player
>     1423-1431 create_object BOAR_TYPE for every player
>     1432-1440 create_object BOAR_TYPE for every player
>     1442-1461 create_object PREDATOR_TYPE for every player
>     1464-1473 create_object STRAGGLER_A for every player
>     1474-1483 create_object STRAGGLER_B for every player
>   1484 endif of DEATH_MATCH
>   1488-1498 create_object GOLD
>   1500-1510 create_object STONE
>   1512-1522 create_object GOLD
>   1524-1534 create_object STONE
>   1536-1546 create_object GOLD
>   1548-1558 create_object STONE
>   1564-1581 create_object GOLD
>   1584-1601 create_object STONE
>   1604-1617 create_object BERRY_TYPE
>   1621-1681 if DEATH_MATCH / DEFEND_WONDER / else: PREDATOR_TYPE, DEER_TYPE, SHEEP_TYPE
>   1686-1692 create_object SHORE_FISH_TYPE
>   1694-1700 create_object FISH_TYPE
>   1701-1707 create_object SECONDARY_FISH_TYPE
>   1710-1714 create_object BIRD_TYPE
>
> Names that exist: STRAGGLER_C = 411, STRAGGLER_B = 349, STRAGGLER_A = 351, MASKING_UNIT = 127, OUTLAW = 158, REED_TREE = 1350, BEACH_ICY = 37, ROAD_KOTH = 40, SPECIAL_CENTER, ISLAND_27, ISLAND_26, ISLAND_25, SHORE_FISH_TYPE = 69, SECONDARY_FISH_TYPE = 455, FISH_TYPE = 458, BIRD_TYPE = 816.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 1618:
```rms
/* scattered stragglers */
create_object STRAGGLER_A
{
  number_of_objects 8
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 8
  set_circular_placement
  min_distance_group_placement 1
  temp_min_distance_group_placement 12
  avoid_forest_zone 1
}
create_object STRAGGLER_B
{
  number_of_objects 8
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 8
  set_circular_placement
  min_distance_group_placement 1
  temp_min_distance_group_placement 12
  avoid_forest_zone 1
}
create_object STRAGGLER_C
{
  number_of_objects 8
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 8
  set_circular_placement
  min_distance_group_placement 1
  temp_min_distance_group_placement 12
  avoid_forest_zone 1
}
```

---

### 581

> **They ask:** There is too little forest. Add more.
>
> > *[Map of 14,871 characters, whole in the lesson itself.]*

**Vitruvius:** Right below the line `<TERRAIN_GENERATION>`, put this in:

```rms
create_terrain JUNGLE
{
  base_terrain GRASS2
  land_percent 15
  number_of_clumps 32
  set_scale_by_groups
  set_avoid_player_start_areas
  spacing_to_other_terrain_types 3
}
```

Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`. `set_avoid_player_start_areas` keeps it away from the towns. I have read it, not played it.

---

### 582

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The ground looks painted with one brush. Mix it.
>
> The script has 182,738 characters in 6,347 lines. What stands where:
> 1-1983 before the first section: 0 blocks, 81 `if`
> 1984-2302 <PLAYER_SETUP>: 0 blocks, 5 `if`
> 2303-2377 <LAND_GENERATION>: 3 blocks, 0 `if`
> 2378-2408 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 2409-2691 <TERRAIN_GENERATION>: 23 blocks, 1 `if`
>   2410-2426 if THEME_AMERICAN / THEME_COLD / THEME_AFRICAN / THEME_EASTERN / THEME_TROPICAL / ...
>   2428-2434 create_terrain SNOW
>   2436-2442 create_terrain HILL_TERRAIN
>   2444-2451 create_terrain HILL_TERRAIN
>   2453-2466 create_terrain SNOW
>   2468-2482 create_terrain SNOW_STRONG
>   2484-2497 create_terrain SNOW
>   2500-2509 create_terrain BASE_FOREST
>   2511-2540 create_terrain HILL_FOREST
>   2542-2548 create_terrain BASE_FOREST
>   2550-2556 create_terrain HILL_FOREST
>   2558-2565 create_terrain SNOW
>   2567-2574 create_terrain HILL_BLEND
>   2576-2584 create_terrain HILL_BLEND
>   2586-2593 create_terrain ROCK_TERRAIN
>   2595-2602 create_terrain SNOW_LIGHT
>   2604-2611 create_terrain SNOW_STRONG
>   2613-2619 create_terrain BASE_BLEND_A
>   2621-2627 create_terrain BASE_BLEND_B
>   2629-2636 create_terrain BASE_BLEND_C
>   2638-2646 create_terrain SNOW_LIGHT
>   2648-2656 create_terrain ROCK_TERRAIN
>   2658-2681 create_terrain LAVA_TERRAIN
>   2683-2690 create_terrain SNOW
> 2692-2702 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 2703-6347 <OBJECTS_GENERATION>: 114 blocks, 51 `if`
>
> Names that exist: SNOW_LIGHT = 73, HILL_TERRAIN = 0, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF.
>
> Actor areas that are taken: 1130 (PH_GENERIC_ON), 1010 (PH_GENERIC_OFF), 1011 (MINING_CAMP), 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1310 (BARRACKS), 1320 (BLACKSMITH), 101 (RELIC).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

After line 2498:
```rms
  create_terrain SNOW_LIGHT
  {
    base_terrain HILL_TERRAIN

    if LUDIKRIS_MAP
      number_of_tiles 48
    else
      land_percent 1
    endif

    number_of_clumps 16
    set_scale_by_groups
    height_limits 8 9
    terrain_mask 1
  }

  create_terrain SNOW_LIGHT
  {
    base_terrain HILL_TERRAIN

    if LUDIKRIS_MAP
      number_of_tiles 48
    else
      land_percent 1
    endif

    number_of_clumps 16
    set_scale_by_groups
    height_limits 6 7
    terrain_mask 1
  }
```

---

### 583

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Dress the map up a little. I think of this: shipwreck: 5, at least 6 tiles from the players.
>
> The script has 26,561 characters in 1,405 lines. What stands where:
> 1-56 before the first section: 0 blocks, 4 `if`
> 57-65 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 66-414 <LAND_GENERATION>: 12 blocks, 0 `if`
> 415-480 <ELEVATION_GENERATION>: 0 blocks, 6 `if`
> 481-513 <CLIFF_GENERATION>: 0 blocks, 1 `if`
> 514-691 <TERRAIN_GENERATION>: 18 blocks, 0 `if`
> 692-709 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 710-1405 <OBJECTS_GENERATION>: 68 blocks, 2 `if`
>   ... more ...
>   865-875 create_object ROCK
>   877-883 create_object SKELETON
>   887-895 create_object MOUNTAIN_1
>   897-905 create_object MOUNTAIN_2
>   909-916 create_object OAK_FOREST_TREE
>   918-925 create_object PINE_FOREST_TREE
>   927-934 create_object DESERT_TREE_A
>   936-943 create_object DESERT_TREE_B
>   945-952 create_object SNOW_PINE_TREE
>   954-961 create_object SNOW_TREE_A
>   965-984 create_object RELIC
>   986-994 create_object FORAGE
>   995-1003 create_object FORAGE
>   1004-1012 create_object ORANGE_BUSH
>   1014-1020 create_object GOLD
>   1022-1028 create_object STONE
>   1030-1040 create_object SHEEP
>   1042-1052 create_object TURKEY
>   1053-1063 create_object COW
>   1064-1074 create_object GOAT
>   1076-1082 create_object SEA_ROCKS_1
>   1084-1090 create_object SEA_ROCKS_2
>   1093-1101 create_object SHIPWRECK2
>   1103-1109 create_object FLOWERS_2
>   1111-1117 create_object FLOWERS_4
>   1119-1125 create_object FLOWERS_3
>   1127-1133 create_object FLOWERS_1
>   1135-1141 create_object FLOWER_BED
>   1143-1149 create_object GRASS_PATCH
>   1153-1159 create_object MARLIN1
>   1161-1167 create_object MARLIN2
>   1169-1174 create_object DORADO
>   1176-1181 create_object SALMON
>   1183-1188 create_object SNAPPER
>   1190-1195 create_object TUNA
>   1197-1203 create_object SHORE_FISH
>   1205-1211 create_object FISH
>   1215-1219 create_object MACAW
>   1221-1225 create_object HAWK
>   1227-1235 create_object BOAR
>   1237-1244 create_object JAVELINA
>   1245-1252 create_object BOAR
>   1253-1255 if DLC / else: DLC_ELEPHANT, JAVELINA
>   1256 {
>   1257 number_of_objects 5
>   ... more ...
>
> Names that exist: GRASS_PATCH = 709, WILD_CAMEL = 835, ZEBRA = 65, GOAT = 594, ORANGE_BUSH = 59, DESERT_TREE_B = 351, DESERT_TREE_A = 351, IBEX = 65, COW = 594, SNOW_TREE_A = 413, SNOW_LEAVES = 34, JUNK_SHIP = 15, OUTLAW = 158, PERCH = 53, M_LUMBERJACK = 123, F_LUMBERJACK = 218.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 1091:
```rms
create_object SHIPWRECK
{
  number_of_objects 5
  set_scaling_to_map_size
  terrain_to_place_on SHALLOW
  min_distance_to_players 6
   set_circular_placement
  temp_min_distance_group_placement 20
}
```

---

### 584

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: We also want to play this on Tiny and on the largest maps. Let the numbers follow the size.
>
> The script has 25,900 characters in 855 lines. What stands where:
> 1-68 before the first section: 0 blocks, 2 `if`
> 69-85 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 86-105 <LAND_GENERATION>: 2 blocks, 0 `if`
>   87 base_terrain BASE_TERRAIN
>   89-96 create_land
>   98-104 create_player_lands
> 106-115 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 116-119 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 120-257 <TERRAIN_GENERATION>: 14 blocks, 0 `if`
> 258-855 <OBJECTS_GENERATION>: 15 blocks, 4 `if`
>
> Names that exist: SPAWN_TERRAIN = 5, AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_FOREST_DISTANCE = 1, RELIC_TYPE_BALANCED, PREDATOR_GROUPS = 12, LUREABLE_GROUPS = 0, HUNTABLE_ADDITIONAL_COUNT = 4, HUNTABLE_ADDITIONAL_DISTANCE = 18, HUNTABLE_ADDITIONAL_GROUPS = 1, HUNTABLE_COUNT = 4, HUNTABLE_DISTANCE = 14, HUNTABLE_GROUPS = 1, HUNTABLE_SMALL_COUNT = 6, HUNTABLE_SMALL_DISTANCE = 12.
>
> Actor areas that are taken: 7000 (PLACEHOLDER_GENERIC), 1000 (FORAGE_BUSH), 11000 (PLACEHOLDER_GENERIC), 1050 (LUREABLE_B), 1060 (FURBEARER_B), 8000 (SEA_ROCKS_B).
>
> Lines 98 to 104:
> ```rms
> create_player_lands
>   {
>     terrain_type SPAWN_TERRAIN
>     number_of_tiles 0
>     base_size 0
>       circle_radius 35 2
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 98 to 104:
```rms
  create_player_lands
  {
    terrain_type SPAWN_TERRAIN
    number_of_tiles 0
    base_size 0

    if MAPSIZE_MINI
      circle_radius 33 0
    elseif MAPSIZE_TINY
      circle_radius 34 1
    elseif MAPSIZE_SMALL
      circle_radius 34 1
    elseif MAPSIZE_MEDIUM
      circle_radius 35 2
    elseif MAPSIZE_NORMAL
      circle_radius 36 3
    elseif MAPSIZE_LARGE
      circle_radius 37 4
    elseif MAPSIZE_HUGE
      circle_radius 38 5
    elseif MAPSIZE_GIANT
      circle_radius 39 6
    elseif MAPSIZE_MASSIVE
      circle_radius 39 6
    elseif MAPSIZE_ENORMOUS
      circle_radius 39 6
    elseif MAPSIZE_COLOSSAL
      circle_radius 39 6
    elseif MAPSIZE_INCREDIBLE
      circle_radius 39 6
    elseif MAPSIZE_MONSTROUS
      circle_radius 39 6
    elseif MAPSIZE_LUDICROUS
      circle_radius 39 6
    endif
  }
```

---

### 585

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make this fit for every map size.
>
> The script has 18,510 characters in 837 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-128 <LAND_GENERATION>: 4 blocks, 1 `if`
>   8 base_terrain WATER
>   9-21 create_player_lands
>   23-36 create_land
>   38-51 create_land
>   53-66 create_land
>   67-126 if TINYCENTRAL / else
> 129-170 <TERRAIN_GENERATION>: 0 blocks, 1 `if`
> 171-817 <OBJECTS_GENERATION>: 30 blocks, 16 `if`
> 818-837 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: PINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 9 to 21:
> ```rms
> create_player_lands
>   {
>     terrain_type  GRASS
>     land_percent                     30
>     base_size                        13
>     border_fuzziness                 15
>     clumping_factor                  15
>     other_zone_avoidance_distance    9
>     left_border                      0
>     right_border                     0
>     top_border                       0
>     bottom_border                    0
>   }
> ```
>
> Lines 23 to 36:
> ```rms
> create_land
> {
>   terrain_type  GRASS
>   land_percent                     1
>   base_size                        3
>   left_border                      25
>   right_border                     25
>   top_border                       25
>   bottom_border                    25
>   border_fuzziness                 15
>   clumping_factor                  11
>   other_zone_avoidance_distance    7
>   land_id                          20
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 9 to 21:
```rms
if TINY_MAP
  #define TINYCENTRAL
  create_player_lands
  {
    terrain_type  GRASS
    land_percent                     30
    base_size                        13
    border_fuzziness                 15
    clumping_factor                  15
    other_zone_avoidance_distance    9
    left_border                      8
    right_border                     8
    top_border                       8
    bottom_border                    8
  }
else
  create_player_lands
  {
    terrain_type  GRASS
    land_percent                     30
    base_size                        13
    border_fuzziness                 15
    clumping_factor                  15
    other_zone_avoidance_distance    9
    left_border                      0
    right_border                     0
    top_border                       0
    bottom_border                    0
  }
endif
```

Instead of lines 23 to 36:
```rms
if TINY_MAP
else
create_land
{
  terrain_type  GRASS
  land_percent                     1
  base_size                        3
  left_border                      25
  right_border                     25
  top_border                       25
  bottom_border                    25
  border_fuzziness                 15
  clumping_factor                  11
  other_zone_avoidance_distance    7
  land_id                          20
}
endif
```

---

### 586

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The map knows Regicide already. Now add the part with villager, king, castle for it.
>
> The script has 19,409 characters in 1,040 lines. What stands where:
> 38-42 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 43-130 <LAND_GENERATION>: 3 blocks, 0 `if`
> 131-184 <TERRAIN_GENERATION>: 6 blocks, 0 `if`
> 185-1022 <OBJECTS_GENERATION>: 30 blocks, 12 `if`
>   ... more ...
>   276-325 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / WHAT_IS_THAT: HAWK, MACAW, STORMY_DOG
>   327-334 create_object BOAR for every player
>   335-347 if DEATH_MATCH / else
>   351-384 create_object FORAGE for every player
>   385-396 if DEATH_MATCH / else
>   400-424 create_object GOLD for every player
>   428-452 create_object GOLD for every player
>   454-478 create_object GOLD for every player
>   479-490 if DEATH_MATCH / else
>   494-518 create_object STONE for every player
>   522-545 create_object STONE for every player
>   546-549 dice: CAPTAINFINBAD, CAPTAINFINOUCH
>   551-563 create_object DORADO
>   564-576 create_object TUNA
>   577-589 create_object SNAPPER
>   590-619 dice: 2 chances
>   621-627 create_object SHORE_FISH
>   628-631 dice: ISLAND_DECENT, ISLAND_BAD
>   633-675 if ISLAND_DECENT / ISLAND_BAD: GOLD
>   677-686 create_object SHEEP for every player
>   688-697 create_object SHEEP for every player
>   699-708 create_object SHEEP for every player
>   710-719 create_object DEER for every player
>   721-730 create_object BOAR for every player
>   733-744 create_object GOLD for every player
>   747-769 create_object GOLD for every player
>   770-798 if TINY_MAP / else: GOLD
>   801-823 create_object STONE for every player
>   824-846 if TINY_MAP / else: STONE
>   849-860 create_object FORAGE for every player
>   861-874 if LARGE_MAP: FORAGE
>   876-889 if HUGE_MAP: FORAGE
>   891-904 if GIGANTIC_MAP: FORAGE
>   906-914 create_object PALM_FOREST_TREE for every player
>   915-923 create_object PALM_FOREST_TREE for every player
>   925-928 dice: DETAIL_SHIPS, NO_DETAILS
>   930-944 if DETAIL_SHIPS / NO_SHIPS
>   946 if SHIP1
>     948-964 create_object SHIPWRECK
>   965 elseif SHIP2
>     967-983 create_object SHIPWRECK2
>   984 elseif BOTH
>     986-1002 create_object SHIPWRECK2
>     1004-1020 create_object SHIPWRECK
>   1021 endif of SHIP1
> 1023-1040 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: TEN_OBJ, EIGHT_OBJ, FOUR_OBJ, BOTH, SHIP2, SHIP1, NO_DETAILS, DETAIL_SHIPS, ISLAND_BAD, ISLAND_DECENT, CAPTAINFINOUCH, CAPTAINFINBAD, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** All of it stands in `if REGICIDE`, so every other game stays as it was. `set_place_for_every_player` gives the same to each player.

After line 923:
```rms
if REGICIDE /* regicide objects */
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
  max_distance_to_other_zones 7
}
endif
```

---

### 587

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add relics, please.
>
> The script has 34,316 characters in 736 lines. What stands where:
> 1-76 before the first section: 0 blocks, 2 `if`
> 77-93 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 94-228 <LAND_GENERATION>: 57 blocks, 2 `if`
> 229-238 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 239-242 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 243-444 <TERRAIN_GENERATION>: 20 blocks, 0 `if`
> 445-461 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 462-736 <OBJECTS_GENERATION>: 12 blocks, 5 `if`
>   ... more ...
>     577 else
>       578 #include_drs includes/stragglers.inc
>       580 #const FORAGE_BUSH_PRIMARY_CAA_A 7000
>       581 #const FORAGE_BUSH_PRIMARY_CAA_A 7000
>       582 #define FORAGE_BUSH_PRIMARY
>       584 #const GOLD_PRIMARY_DISTANCE 12
>       585 #const GOLD_PRIMARY_CAA_A 7000
>       586 #const GOLD_PRIMARY_CAA_B 7001
>       587 #define GOLD_PRIMARY
>       589 #const GOLD_SECONDARY_DISTANCE 14
>       590 #const GOLD_SECONDARY_CAA_A 7000
>       591 #const GOLD_SECONDARY_CAA_B 7001
>       592 #define GOLD_SECONDARY
>       594 #const GOLD_TERTIARY_DISTANCE 18
>       595 #const GOLD_TERTIARY_CAA_A 7000
>       596 #const GOLD_TERTIARY_CAA_B 7001
>       597 #define GOLD_TERTIARY
>       599 #const STONE_PRIMARY_DISTANCE 14
>       600 #const STONE_PRIMARY_CAA_A 7000
>       601 #const STONE_PRIMARY_CAA_B 7001
>       602 #define STONE_PRIMARY
>       604 #const STONE_SECONDARY_DISTANCE 18
>       605 #const STONE_SECONDARY_CAA_A 7000
>       606 #const STONE_SECONDARY_CAA_B 7001
>       607 #define STONE_SECONDARY
>       609-618 create_object GOLD
>       620 #include_drs includes/starting_resources.inc
>       622-641 if DEATH_MATCH / INFINITE_RESOURCES / else
>     642 endif of NOMAD_START
>     646-650 if DEATH_MATCH / else
>     652 #include_drs includes/neritic.inc
>     653 #include_drs includes/oysters.inc
>     655 #const FRESHWATER_COUNT 0
>     657 #include_drs includes/aquatic_freshwater.inc
>     659 #const SALTWATER_COUNT 0
>     661 #include_drs includes/aquatic_saltwater.inc
>     663-668 if DEATH_MATCH / else
>     671 #include_drs includes/remote_resources.inc
>     673 #define EXTRA_STUFF
>     674 if EXTRA_STUFF
>       675-685 if EMPIRE_WARS_MODE / ESCALATION_MODE
>       687 #define AESTHETICS
>       688-734 if AESTHETICS: STUMP, WILD_ANIMAL, SIGN
>     735 endif of EXTRA_STUFF
>   736 endif of TERRAIN_DEBUGGING
>
> Names that exist: AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 0, HUNTABLE_SMALL_PLACEMENT_ID = 10205, HUNTABLE_SMALL_TIGHT_GROUPING, HUNTABLE_SMALL_GROUPS = 1, HUNTABLE_SMALL_COUNT = 8, HERDABLE_STARTING_COUNT_FOUR, STONE_SECONDARY, STONE_SECONDARY_CAA_B = 7001, STONE_SECONDARY_CAA_A = 7000, STONE_SECONDARY_DISTANCE = 18, STONE_PRIMARY, STONE_PRIMARY_CAA_B = 7001.
>
> Actor areas that are taken: 7000 (ROCK_A), 7001 (PLACEHOLDER_GENERIC).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground.

After line 669:
```rms
    if 2_PLAYER_GAME
      create_object RELIC
      {
        place_on_specific_land_id 700
        set_gaia_object_only
        number_of_objects 1
        min_distance_to_players 12
        max_distance_to_players 14
        set_circular_placement
        find_closest_to_map_edge

        actor_area 1500
        actor_area_radius 1

        avoid_actor_area 10102 /* Minimum Primary Forage Bush Distance */
        avoid_actor_area 10202 /* Minimum Primary Gold Distance */
        avoid_actor_area 10302 /* Minimum Primary Stone Distance */
      }

      create_object RELIC
      {
        place_on_specific_land_id 800
        set_gaia_object_only
        number_of_objects 1
        min_distance_to_players 12
        max_distance_to_players 14
        set_circular_placement
        find_closest_to_map_edge

        actor_area 1500
        actor_area_radius 1

        avoid_actor_area 10102 /* Minimum Primary Forage Bush Distance */
        avoid_actor_area 10202 /* Minimum Primary Gold Distance */
        avoid_actor_area 10302 /* Minimum Primary Stone Distance */
      }
    else
      #define RELIC_TYPE_UNRESTRICTED
      #include_drs includes/relics.inc
    endif
```

---

### 588

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add hills, so that high ground counts.
>
> The script has 187,398 characters in 11,981 lines. What stands where:
> 1-43 before the first section: 0 blocks, 0 `if`
> 44-87 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 88-11121 <LAND_GENERATION>: 1574 blocks, 0 `if`
> 11122-11276 <TERRAIN_GENERATION>: 138 blocks, 0 `if`
> 11277-11287 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 11288-11981 <OBJECTS_GENERATION>: 39 blocks, 12 `if`
>
> Names that exist: WET_ROCK = 82, FRONT_GOLD, FRONT_FORAGE, EQUALITY_C, EQUALITY_B, EQUALITY_A, GRASS_PATCH_GREEN = 301, EW_DEFAULT, EW_POST, EW_IMPERIAL, EW_CASTLE, EW_FEUDAL, EW_DARK, EW_REVEALER = 851, LUMBERJACK_MALE = 123, LUMBERJACK_FEMALE = 218.
>
> Actor areas that are taken: 6013 (PH_NEUTRAL_OFF), 6022 (PH_NEUTRAL_OFF), 6040 (PH_NEUTRAL_OFF), 5100 (PH_NEUTRAL_OFF), 5101 (PH_NEUTRAL_OFF), 5103 (PH_NEUTRAL_OFF), 5104 (PH_NEUTRAL_OFF), 20 (PH_NEUTRAL_OFF), 1113 (HERDABLE_A), 21 (HERDABLE_B), 30 (BOAR), 2 (PH_PLAYER_OFF), 11 (S_STRAGGLER), 1300 (HOUSE), 87 (GOLD), 88 (GOLD).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 11119:
```rms
<ELEVATION_GENERATION>

create_elevation 1 { base_terrain WET_ROCK number_of_tiles 999999 enable_balanced_elevation spacing 4 }
create_elevation 1 { base_terrain WET_ROCK number_of_tiles 999999 enable_balanced_elevation spacing 4 }
create_elevation 1 { base_terrain WET_ROCK number_of_tiles 999999 enable_balanced_elevation spacing 4 }
create_elevation 1 { base_terrain WET_ROCK number_of_tiles 999999 enable_balanced_elevation spacing 4 }
create_elevation 1 { base_terrain WET_ROCK number_of_tiles 999999 enable_balanced_elevation spacing 4 }
```

---

[Next page](grow_v1_29.md)
