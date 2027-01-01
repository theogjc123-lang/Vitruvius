# For the next class: a finished map grows, piece by piece, page 33 of 34

### 672

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Give Empire Wars its own version of the part with stone.
>
> The script has 91,645 characters in 5,083 lines. What stands where:
> 1-25 before the first section: 0 blocks, 1 `if`
> 26-74 <PLAYER_SETUP>: 0 blocks, 3 `if`
> 75-4532 <LAND_GENERATION>: 321 blocks, 2 `if`
> 4533-4891 <TERRAIN_GENERATION>: 35 blocks, 1 `if`
> 4892-5077 <OBJECTS_GENERATION>: 1 blocks, 4 `if`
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
>   5017-5050 if INFINITE_RESOURCES / else: GOLD
>   5054-5074 if INFINITE_RESOURCES / else: STONE
> 5078-5082 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 5083-5083 <CONNECTION_GENERATION>: 0 blocks, 0 `if`
>
> Names that exist: SPECIAL_MARKET = 1646, GNR_RELICMODERN_PERPL, GNR_GIVERELICS, GNR_FARSORIG_TYPE1, GNR_FARGORIG_TYPE1, GNR_FARSORIG_GIVE, GNR_FARGORIG_GIVE, GNR_NORMALBIRDS, GNR_HOMESTRAGGLE, GNR_CLASSICPRED, GNR_CLASSICLURES, GNR_GIVELURES, GNR_HUNT4MODERN, GNR_GIVEHUNT, GNR_HERD22CLASSIC_B, GNR_HERD4CLASSIC_A.
>
> Lines 5054 to 5074:
> ```rms
> if INFINITE_RESOURCES
> else
>
> create_object STONE
> {
>   number_of_objects       3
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
>   avoid_actor_area 14 /* kericek */
>   avoid_actor_area 12
> }
> endif
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** What stands after `if EMPIRE_WARS` counts in that mode, and what stands after `else` in all other games. They stay as they were. `set_place_for_every_player` gives the same to each player.

Instead of lines 5054 to 5074:
```rms
if INFINITE_RESOURCES
else

create_object STONE
{
  number_of_objects       3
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

### 673

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: I want steep rock that armies must walk around.
>
> The script has 27,368 characters in 1,137 lines. What stands where:
> 1-247 before the first section: 0 blocks, 3 `if`
> 248-264 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 265-398 <LAND_GENERATION>: 6 blocks, 0 `if`
> 399-409 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 410-764 <TERRAIN_GENERATION>: 29 blocks, 2 `if`
> 765-1137 <OBJECTS_GENERATION>: 3 blocks, 8 `if`
>
> Names that exist: AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_TYPE_BALANCED, AQUATIC_COUNT_FOUR, AQUATIC_COUNT_THREE, AQUATIC_COUNT_TWO, AQUATIC_COUNT_ONE, LUREABLE_ADDITIONAL_GROUPS = 4, LUREABLE_ADDITIONAL_COUNT = 1, LUREABLE_GROUPS = 4, HUNTABLE_ADDITIONAL_GROUPS = 1, HUNTABLE_ADDITIONAL_COUNT = 8, HUNTABLE_GROUPS = 1, HUNTABLE_COUNT = 8, HUNTABLE_SMALL_GROUPS = 1.
>
> Actor areas that are taken: 1230 (PLACEHOLDER_WATER_TILE), 8001 (AESTHETIC_A), 8002 (AESTHETIC_B), 8003 (AESTHETIC_B).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 408:
```rms
<CLIFF_GENERATION>
  #define CLIFF_ENABLE
  #const CLIFF_MINIMUM_COUNT 4
  #const CLIFF_MAXIMUM_COUNT 16

  #include_drs includes/cliffs.inc
  cliff_type CLIFF_TYPE
```

---

### 674

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make this fit for every map size.
>
> The script has 18,966 characters in 854 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-145 <LAND_GENERATION>: 3 blocks, 2 `if`
>   8 base_terrain WATER
>   9-38 if TINY_MAP / else
>   40-53 create_land
>   55-68 create_land
>   70-83 create_land
>   84-143 if TINYCENTRAL / else
> 146-187 <TERRAIN_GENERATION>: 0 blocks, 1 `if`
> 188-834 <OBJECTS_GENERATION>: 30 blocks, 16 `if`
> 835-854 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: PINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 40 to 53:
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

Instead of lines 40 to 53:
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

### 675

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add the connections between the lands.
>
> The script has 19,356 characters in 984 lines. What stands where:
> 4-13 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 14-79 <LAND_GENERATION>: 2 blocks, 0 `if`
> 80-293 <TERRAIN_GENERATION>: 7 blocks, 5 `if`
> 294-956 <OBJECTS_GENERATION>: 22 blocks, 17 `if`
> 957-974 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 975-984 <CLIFF_GENERATION>: 0 blocks, 0 `if`
>
> Names that exist: CAPTAINFINOUCH, CAPTAINFINBAD, CAPTAINFINDECENT, AVIAN_SQUAD_THREE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_ONE, RELICBAD, RELICFEW, RELICCOOL, ALPINE_MAP, ASIAN_MAP, SY_CONTINENTAL.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 984:
```rms
<CONNECTION_GENERATION>
create_connect_all_players_land
{
  replace_terrain WATER         SHALLOW
  replace_terrain MED_WATER         SHALLOW
  replace_terrain DEEP_WATER         SHALLOW
  terrain_cost    WATER         7
  terrain_cost    MED_WATER     9
  terrain_cost    DEEP_WATER    15
  terrain_cost    FOREST        7
  terrain_cost    BAMBOO        7
  terrain_cost    PALM_DESERT   7
  terrain_cost    PINE_FOREST   7
  terrain_cost    SHALLOW       3
  terrain_cost    DESERT        1
  terrain_cost    DIRT2         2
  terrain_cost    DIRT3         3
  terrain_cost    GRASS         2
  terrain_cost    GRASS2        2
  terrain_cost    GRASS3        2
  terrain_cost    BEACH         7
  terrain_size    WATER         3       1
  terrain_size    MED_WATER     3       1
  terrain_size    DEEP_WATER    3       1
  terrain_size    GRASS2        0       0
  terrain_size    GRASS3        0       0
  terrain_size    GRASS         0       0
  terrain_size    FOREST        0       0
  terrain_size    BAMBOO        0       0
  terrain_size    PINE_FOREST   0       0
  terrain_size    PALM_DESERT   0       0
  terrain_size    DESERT        0       0
  terrain_size    DIRT2         0       0
  terrain_size    DIRT3         0       0
}
```

---

### 676

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The water is empty. Put fish into it. I think of this: salmon, as many as find room.
>
> The script has 28,532 characters in 1,037 lines. What stands where:
> 1-242 before the first section: 0 blocks, 0 `if`
> 243-248 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 249-337 <LAND_GENERATION>: 6 blocks, 3 `if`
> 338-356 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 357-449 <TERRAIN_GENERATION>: 12 blocks, 1 `if`
> 450-514 <CONNECTION_GENERATION>: 2 blocks, 0 `if`
> 515-1037 <OBJECTS_GENERATION>: 36 blocks, 4 `if`
>   ... more ...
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
>   875-885 create_object BERRY_TYPE
>   888-916 create_object GOLD
>   919-951 create_object STONE
>   953 if DEATH_MATCH
>   954 elseif DEFEND_WONDER
>   955 else
>     957-984 if TINY_MAP / else: SHEEP_TYPE, DEER_TYPE, BOAR_TYPE
>     987-999 create_object PREDATOR_TYPE
>     1001-1010 create_object STRAGGLER_A
>     1011-1020 create_object STRAGGLER_B
>     1021-1030 create_object STRAGGLER_C
>   1031 endif of DEATH_MATCH
>   1034-1037 create_object BIRD_TYPE
>
> Names that exist: ONGRID_PLACEHOLDER_2 = 1613, REED_TREE = 1350, ICE_SHALLOWS = 26, SHOREFISH_TYPE = 69, BIRD_TYPE = 1056, PREDATOR_TYPE = 126, DEER_TYPE = 65, BOAR_TYPE = 48, SHEEP_IS_COW, SHEEP_TYPE = 1245, BERRY_TYPE = 59, SNOW_ANIMALS, ARID_ANIMALS, JUNGLE_ANIMALS, LAND_E = 72, LAND_D = 72.
>
> Actor areas that are taken: 1040 (TOWN_CENTER), 1014 (ONGRID_PLACEHOLDER_2), 1018 (ONGRID_PLACEHOLDER_2), 1022 (ONGRID_PLACEHOLDER_2), 1026 (ONGRID_PLACEHOLDER_2), 1030 (ONGRID_PLACEHOLDER_2), 1035 (ONGRID_PLACEHOLDER_2), 11 (BERRY_TYPE), 6 (SHEEP_TYPE).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 872:
```rms
create_object SALMON {
  number_of_objects 9320
  set_gaia_object_only
  max_distance_to_other_zones 4
  temp_min_distance_group_placement 6
}
```

---

### 677

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Give this map other looks beside this one, chosen by dice.
>
> The script has 57,965 characters in 1,708 lines. What stands where:
> 1-101 before the first section: 0 blocks, 2 `if`
> 102-131 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 132-422 <LAND_GENERATION>: 3 blocks, 11 `if`
>   133 base_terrain THAMES_BANK
>   135-145 create_land
>   147-159 create_land
>   161-179 if 2_PLAYER_GAME / 2_TEAM_GAME
>   181-184 if EVEN_TEAMS / else
>   187-231 if 1_PLAYER_GAME / 2_PLAYER_GAME / 3_PLAYER_GAME / 4_PLAYER_GAME / 5_PLAYER_GAME / ...
>   233-253 if GENERATE_LAND_A
>   255-275 if GENERATE_LAND_B
>   277-297 if GENERATE_LAND_C
>   299-319 if GENERATE_LAND_D
>   321-341 if GENERATE_LAND_E
>   343-363 if GENERATE_LAND_F
>   365-385 if GENERATE_LAND_G
>   387-407 if GENERATE_LAND_H
>   409-421 create_land
> 423-452 <ELEVATION_GENERATION>: 3 blocks, 0 `if`
> 453-456 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 457-884 <TERRAIN_GENERATION>: 118 blocks, 0 `if`
> 885-901 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 902-1708 <OBJECTS_GENERATION>: 20 blocks, 4 `if`
>
> Names that exist: GENERATE_LAND_H, GENERATE_LAND_G, GENERATE_LAND_F, GENERATE_LAND_E, GENERATE_LAND_D, GENERATE_LAND_C, GENERATE_LAND_B, GENERATE_LAND_A, UNEVEN_TEAMS, SPAWN_TERRAIN = 0, AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_TYPE_UNRESTRICTED, RELIC_SPACING = 12, RELIC_DISTANCE = 0.
>
> Actor areas that are taken: 7000 (PLACEHOLDER_GENERIC), 8000 (ROCK_A), 1000 (FORAGE_BUSH), 11000 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1035 (HERDABLE_B), 1045 (HUNTABLE_B), 1046 (HUNTABLE_B), 1050 (LUREABLE_B), 1060 (FURBEARER_B).
>
> Lines 233 to 253:
> ```rms
> if GENERATE_LAND_A
>     create_land
>     {
>       terrain_type SPAWN_TERRAIN
>       land_percent 100
>       base_size 8
>       set_circular_base
>       clumping_factor 15
>       other_zone_avoidance_distance 12
>       base_elevation 2
>       zone 10
>
>       land_position 25 25
> if UNEVEN_TEAMS
>         assign_to AT_TEAM -10 0 0
> else
>           assign_to AT_TEAM 1 0 0
> endif
>
>     }
> endif
> ```
>
> Lines 255 to 275:
> ```rms
> if GENERATE_LAND_B
>     create_land
>     {
>       terrain_type SPAWN_TERRAIN
>       land_percent 100
>       base_size 8
>       set_circular_base
>       clumping_factor 15
>       other_zone_avoidance_distance 12
>       base_elevation 2
>       zone 10
>
>       land_position 75 75
> if UNEVEN_TEAMS
>         assign_to AT_TEAM -10 0 0
> else
>           assign_to AT_TEAM 2 0 0
> endif
>
>     }
> endif
> ```
>
> Lines 277 to 297:
> ```rms
> if GENERATE_LAND_C
>     create_land
>     {
>       terrain_type SPAWN_TERRAIN
>       land_percent 4
>       base_size 8
>       set_circular_base
>       clumping_factor 15
>       other_zone_avoidance_distance 12
>       base_elevation 2
>       zone 10
>
>       land_position 20 45
> if UNEVEN_TEAMS
>         assign_to AT_TEAM -10 0 0
> else
>           assign_to AT_TEAM 1 0 0
> endif
>
>     }
> endif
> ```
>
> Lines 299 to 319:
> ```rms
> if GENERATE_LAND_D
>     create_land
>     {
>       terrain_type SPAWN_TERRAIN
>       land_percent 4
>       base_size 8
>       set_circular_base
>       clumping_factor 15
>       other_zone_avoidance_distance 12
>       base_elevation 2
>       zone 10
>
>       land_position 55 80
> if UNEVEN_TEAMS
>         assign_to AT_TEAM -10 0 0
> else
>           assign_to AT_TEAM 2 0 0
> endif
>
>     }
> endif
> ```
>
> Lines 321 to 341:
> ```rms
> if GENERATE_LAND_E
>     create_land
>     {
>       terrain_type SPAWN_TERRAIN
>       land_percent 4
>       base_size 8
>       set_circular_base
>       clumping_factor 15
>       other_zone_avoidance_distance 12
>       base_elevation 2
>       zone 10
>
>       land_position 35 45
> if UNEVEN_TEAMS
>         assign_to AT_TEAM -10 0 0
> else
>           assign_to AT_TEAM 1 0 0
> endif
>
>     }
> endif
> ```
>
> Lines 343 to 363:
> ```rms
> if GENERATE_LAND_F
>     create_land
>     {
>       terrain_type SPAWN_TERRAIN
>       land_percent 4
>       base_size 8
>       set_circular_base
>       clumping_factor 15
>       other_zone_avoidance_distance 12
>       base_elevation 2
>       zone 10
>
>       land_position 55 65
> if UNEVEN_TEAMS
>         assign_to AT_TEAM -10 0 0
> else
>           assign_to AT_TEAM 2 0 0
> endif
>
>     }
> endif
> ```
>
> Lines 365 to 385:
> ```rms
> if GENERATE_LAND_G
>     create_land
>     {
>       terrain_type SPAWN_TERRAIN
>       land_percent 4
>       base_size 8
>       set_circular_base
>       clumping_factor 15
>       other_zone_avoidance_distance 12
>       base_elevation 2
>       zone 10
>
>       land_position 12 12
> if UNEVEN_TEAMS
>         assign_to AT_TEAM -10 0 0
> else
>           assign_to AT_TEAM 1 0 0
> endif
>
>     }
> endif
> ```
>
> Lines 387 to 407:
> ```rms
> if GENERATE_LAND_H
>     create_land
>     {
>       terrain_type SPAWN_TERRAIN
>       land_percent 4
>       base_size 8
>       set_circular_base
>       clumping_factor 15
>       other_zone_avoidance_distance 12
>       base_elevation 2
>       zone 10
>
>       land_position 88 88
> if UNEVEN_TEAMS
>         assign_to AT_TEAM -10 0 0
> else
>           assign_to AT_TEAM 2 0 0
> endif
>
>     }
> endif
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The dice are thrown once, at the top. Every place below asks for the same name, so the ground and the woods always belong together.

After line 185:
```rms
  start_random
    percent_chance 50 #define SWITCH_A
    percent_chance 50 #define SWITCH_B
  end_random
```

Instead of lines 233 to 253:
```rms
  if GENERATE_LAND_A
    create_land
    {
      terrain_type SPAWN_TERRAIN
      land_percent 100
      base_size 8
      set_circular_base
      clumping_factor 15
      other_zone_avoidance_distance 12
      base_elevation 2
      zone 10

      land_position 25 25

      if UNEVEN_TEAMS
        assign_to AT_TEAM -10 0 0
      else
        if SWITCH_A
          assign_to AT_TEAM 1 0 0
        elseif SWITCH_B
          assign_to AT_TEAM 2 0 0
        endif
      endif
    }
  endif
```

Instead of lines 255 to 275:
```rms
  if GENERATE_LAND_B
    create_land
    {
      terrain_type SPAWN_TERRAIN
      land_percent 100
      base_size 8
      set_circular_base
      clumping_factor 15
      other_zone_avoidance_distance 12
      base_elevation 2
      zone 10

      land_position 75 75

      if UNEVEN_TEAMS
        assign_to AT_TEAM -10 0 0
      else
        if SWITCH_A
          assign_to AT_TEAM 2 0 0
        elseif SWITCH_B
          assign_to AT_TEAM 1 0 0
        endif
      endif
    }
  endif
```

Instead of lines 277 to 297:
```rms
  if GENERATE_LAND_C
    create_land
    {
      terrain_type SPAWN_TERRAIN
      land_percent 4
      base_size 8
      set_circular_base
      clumping_factor 15
      other_zone_avoidance_distance 12
      base_elevation 2
      zone 10

      land_position 20 45

      if UNEVEN_TEAMS
        assign_to AT_TEAM -10 0 0
      else
        if SWITCH_A
          assign_to AT_TEAM 1 0 0
        elseif SWITCH_B
          assign_to AT_TEAM 2 0 0
        endif
      endif
    }
  endif
```

Instead of lines 299 to 319:
```rms
  if GENERATE_LAND_D
    create_land
    {
      terrain_type SPAWN_TERRAIN
      land_percent 4
      base_size 8
      set_circular_base
      clumping_factor 15
      other_zone_avoidance_distance 12
      base_elevation 2
      zone 10

      land_position 55 80

      if UNEVEN_TEAMS
        assign_to AT_TEAM -10 0 0
      else
        if SWITCH_A
          assign_to AT_TEAM 2 0 0
        elseif SWITCH_B
          assign_to AT_TEAM 1 0 0
        endif
      endif
    }
  endif
```

Instead of lines 321 to 341:
```rms
  if GENERATE_LAND_E
    create_land
    {
      terrain_type SPAWN_TERRAIN
      land_percent 4
      base_size 8
      set_circular_base
      clumping_factor 15
      other_zone_avoidance_distance 12
      base_elevation 2
      zone 10

      land_position 35 45

      if UNEVEN_TEAMS
        assign_to AT_TEAM -10 0 0
      else
        if SWITCH_A
          assign_to AT_TEAM 1 0 0
        elseif SWITCH_B
          assign_to AT_TEAM 2 0 0
        endif
      endif
    }
  endif
```

Instead of lines 343 to 363:
```rms
  if GENERATE_LAND_F
    create_land
    {
      terrain_type SPAWN_TERRAIN
      land_percent 4
      base_size 8
      set_circular_base
      clumping_factor 15
      other_zone_avoidance_distance 12
      base_elevation 2
      zone 10

      land_position 55 65

      if UNEVEN_TEAMS
        assign_to AT_TEAM -10 0 0
      else
        if SWITCH_A
          assign_to AT_TEAM 2 0 0
        elseif SWITCH_B
          assign_to AT_TEAM 1 0 0
        endif
      endif
    }
  endif
```

Instead of lines 365 to 385:
```rms
  if GENERATE_LAND_G
    create_land
    {
      terrain_type SPAWN_TERRAIN
      land_percent 4
      base_size 8
      set_circular_base
      clumping_factor 15
      other_zone_avoidance_distance 12
      base_elevation 2
      zone 10

      land_position 12 12

      if UNEVEN_TEAMS
        assign_to AT_TEAM -10 0 0
      else
        if SWITCH_A
          assign_to AT_TEAM 1 0 0
        elseif SWITCH_B
          assign_to AT_TEAM 2 0 0
        endif
      endif
    }
  endif
```

Instead of lines 387 to 407:
```rms
  if GENERATE_LAND_H
    create_land
    {
      terrain_type SPAWN_TERRAIN
      land_percent 4
      base_size 8
      set_circular_base
      clumping_factor 15
      other_zone_avoidance_distance 12
      base_elevation 2
      zone 10

      land_position 88 88

      if UNEVEN_TEAMS
        assign_to AT_TEAM -10 0 0
      else
        if SWITCH_A
          assign_to AT_TEAM 2 0 0
        elseif SWITCH_B
          assign_to AT_TEAM 1 0 0
        endif
      endif
    }
  endif
```

---

### 678

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Each player needs more to mine at home.
>
> The script has 18,732 characters in 918 lines. What stands where:
> 1-5 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 6-19 <LAND_GENERATION>: 1 blocks, 0 `if`
> 20-918 <OBJECTS_GENERATION>: 89 blocks, 1 `if`
>   22-26 create_object TOWN_CENTER for every player
>   28-36 create_object VILLAGER for every player
>   38-46 if REGICIDE: KING
>   48 #const REED_TREE 1350
>   50-59 create_object REED_TREE for every player
>   60-69 create_object FORAGE for every player
>   70-79 create_object GOLD for every player
>   80-89 create_object STONE for every player
>   90-99 create_object REED_TREE for every player
>   100-109 create_object FORAGE for every player
>   110-119 create_object REED_TREE for every player
>   120-129 create_object FORAGE for every player
>   130-139 create_object GOLD for every player
>   140-149 create_object STONE for every player
>   150-159 create_object REED_TREE for every player
>   160-169 create_object FORAGE for every player
>   170-179 create_object GOLD for every player
>   180-189 create_object STONE for every player
>   190-199 create_object REED_TREE for every player
>   200-209 create_object FORAGE for every player
>   210-219 create_object GOLD for every player
>   220-229 create_object STONE for every player
>   230-239 create_object REED_TREE for every player
>   240-249 create_object FORAGE for every player
>   250-259 create_object GOLD for every player
>   260-269 create_object STONE for every player
>   270-279 create_object REED_TREE for every player
>   280-289 create_object FORAGE for every player
>   290-299 create_object GOLD for every player
>   300-309 create_object STONE for every player
>   310-319 create_object REED_TREE for every player
>   320-329 create_object FORAGE for every player
>   330-339 create_object GOLD for every player
>   340-349 create_object STONE for every player
>   350-359 create_object REED_TREE for every player
>   360-369 create_object FORAGE for every player
>   370-379 create_object GOLD for every player
>   380-389 create_object STONE for every player
>   390-399 create_object REED_TREE for every player
>   400-409 create_object FORAGE for every player
>   410-419 create_object GOLD for every player
>   420-429 create_object STONE for every player
>   430-439 create_object REED_TREE for every player
>   440-449 create_object FORAGE for every player
>   450-459 create_object GOLD for every player
>   ... more ...
>
> Names that exist: REED_TREE = 1350.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

After line 109:
```rms
create_object GOLD
{
  number_of_objects 9320
  set_place_for_every_player
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 11
  max_distance_to_players 11
  resource_delta -700
}
create_object STONE
{
  number_of_objects 9320
  set_place_for_every_player
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 12
  max_distance_to_players 12
  resource_delta -250
}
```

---

### 679

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: We also want to play this on Tiny and on the largest maps. Let the numbers follow the size.
>
> The script has 35,705 characters in 1,495 lines. What stands where:
> 2-22 <PLAYER_SETUP>: 0 blocks, 0 `if`
>   3 random_placement #define GIGA_PACK7 #define NC_FAIR_SALTMARS
>   7 #include_drs random_map.def 54000
>   8-12 dice: FULL_WATER, TOP_BOTTOM_WATER, LEFT_RIGHT_WATER
>   14-19 dice: ONE_EXTRA_ISLAND, TWO_EXTRA_ISLANDS, THREE_EXTRA_ISLANDS, FOUR_EXTRA_ISLANDS
>   21 #define BORDER_WIDTH_7
> 23-836 <LAND_GENERATION>: 11 blocks, 0 `if`
> 837-943 <TERRAIN_GENERATION>: 9 blocks, 1 `if`
> 944-1478 <OBJECTS_GENERATION>: 24 blocks, 17 `if`
> 1479-1495 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: BORDER_WIDTH_7, JUNGLE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT.
>
> Lines 21 to 21:
> ```rms
> #define BORDER_WIDTH_7
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 21 to 21:
```rms
if TINY_MAP
  #define BORDER_WIDTH_8
elseif SMALL_MAP
  #define BORDER_WIDTH_7
elseif MEDIUM_MAP
  #define BORDER_WIDTH_7
elseif LARGE_MAP
  #define BORDER_WIDTH_6
elseif HUGE_MAP
  #define BORDER_WIDTH_5
elseif GIGANTIC_MAP
  #define BORDER_WIDTH_4
endif
```

---

### 680

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: It is flat as a table. Add hills.
>
> The script has 97,345 characters in 3,671 lines. What stands where:
> 1-177 before the first section: 0 blocks, 6 `if`
> 178-183 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 184-1131 <LAND_GENERATION>: 243 blocks, 2 `if`
> 1132-3230 <TERRAIN_GENERATION>: 105 blocks, 9 `if`
> 3231-3671 <OBJECTS_GENERATION>: 24 blocks, 1 `if`
>
> Names that exist: MAINLAND = 76, GIGANTIC_MAP, ICE_CROSSING_MIX2 = 59, ICE_CROSSING_MIX1 = 95, MIDDLE_LAKE, SWAMP_SHALLOW = 111, ICE_CROSSING = 26, ICE_BEACH = 37, OUTER_TERRAIN = 23, LARGE_HUNT = 48, SMALL_HUNT = 1239, BIG_FISH2 = 455, BIG_FISH = 455, BIRD = 1028, HERDABLE = 1060, TERRAIN_BLOCKER = 1613.
>
> Actor areas that are taken: 50000 (TERRAIN_BLOCKER), 50001 (TERRAIN_BLOCKER), 50002 (TERRAIN_BLOCKER), 50003 (TERRAIN_BLOCKER), 50004 (TERRAIN_BLOCKER), 10005 (GOLD), 10006 (STONE), 100051 (GOLD), 100061 (STONE), 10007 (FORAGE).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 1130:
```rms
<ELEVATION_GENERATION>

create_elevation rnd(1,3)
{
base_terrain MAINLAND
enable_balanced_elevation
if GIGANTIC_MAP
number_of_clumps rnd(30,60)
number_of_tiles rnd(3000,6000)
elseif HUGE_MAP
number_of_clumps rnd(20,40)
number_of_tiles rnd(2000,4000)
elseif LARGE_MAP
number_of_clumps rnd(16,32)
number_of_tiles rnd(1600,3200)
elseif MEDIUM_MAP
number_of_clumps rnd(14,28)
number_of_tiles rnd(1400,2800)
elseif SMALL_MAP
number_of_clumps rnd(11,22)
number_of_tiles rnd(1100,2200)
elseif TINY_MAP
number_of_clumps rnd(7,14)
number_of_tiles rnd(700,1400)
endif
}

create_elevation 7
{
base_terrain MAINLAND
enable_balanced_elevation
if GIGANTIC_MAP
number_of_clumps rnd(15,30)
number_of_tiles rnd(1500,2250)
elseif HUGE_MAP
number_of_clumps rnd(12,24)
number_of_tiles rnd(1200,1800)
elseif LARGE_MAP
number_of_clumps rnd(10,20)
number_of_tiles rnd(900,1400)
elseif MEDIUM_MAP
number_of_clumps rnd(8,16)
number_of_tiles rnd(600,1000)
elseif SMALL_MAP
number_of_clumps rnd(5,10)
number_of_tiles rnd(350,650)
elseif TINY_MAP
number_of_clumps rnd(3,6)
number_of_tiles rnd(250,400)
endif
}
```

---

### 681

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Let this follow the number of players.
>
> The script has 173,789 characters in 6,086 lines. What stands where:
> 1-1888 before the first section: 0 blocks, 75 `if`
> 1889-2207 <PLAYER_SETUP>: 0 blocks, 5 `if`
> 2208-2378 <LAND_GENERATION>: 11 blocks, 2 `if`
> 2379-2381 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 2382-2633 <TERRAIN_GENERATION>: 25 blocks, 1 `if`
>   2383-2399 if THEME_AMERICAN / THEME_COLD / THEME_AFRICAN / THEME_EASTERN / THEME_TROPICAL / ...
>   2401-2407 create_terrain FISH_CENTER
>   2409-2415 create_terrain FISH_CENTER
>   2417-2423 create_terrain FISH_CENTER
>   2425-2431 create_terrain FISH_CENTER
>   2433-2439 create_terrain FISH_CENTER
>   2441-2447 create_terrain FISH_CENTER
>   2449-2455 create_terrain FISH_CENTER
>   2457-2463 create_terrain FISH_CENTER
>   2465-2475 create_terrain FISH_WATER
>   2477-2484 create_terrain FISH_TERRAIN
>   2486-2493 create_terrain FISH_TERRAIN
>   2495-2502 create_terrain FISH_TERRAIN
>   2504-2511 create_terrain FISH_TERRAIN
>   2513-2520 create_terrain FISH_TERRAIN
>   2522-2529 create_terrain FISH_TERRAIN
>   2531-2538 create_terrain FISH_TERRAIN
>   2540-2547 create_terrain FISH_TERRAIN
>   2549-2557 create_terrain BASE_FOREST
>   2559-2566 create_terrain BASE_BLEND_A
>   2568-2575 create_terrain BASE_BLEND_B
>   2577-2584 create_terrain BASE_BLEND_C
>   2586-2607 create_terrain TERRAIN_SHALLOWS
>   2609-2615 create_terrain WATER_A
>   2617-2624 create_terrain WATER_C
>   2626-2632 create_terrain MIDDLE_BLEND
> 2634-2644 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 2645-6086 <OBJECTS_GENERATION>: 128 blocks, 46 `if`
>
> Names that exist: FISH_WATER = 15, FISH_TERRAIN = 76, AESTHETICS, PLACEMENT_B, PLACEMENT_A, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A.
>
> Actor areas that are taken: 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1310 (BARRACKS), 1320 (BLACKSMITH), 500 (PH_GENERIC_ON), 501 (ROCK_B), 502 (PH_GENERIC_ON), 101 (RELIC).
>
> Lines 2465 to 2475:
> ```rms
> create_terrain FISH_WATER
>   {
>     base_terrain FISH_TERRAIN
>       number_of_tiles 46
>       number_of_clumps 46
>       number_of_tiles 28
>       number_of_clumps 28
>
>     set_scale_by_groups
>     spacing_to_other_terrain_types 1
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the numbers of players in order and takes the first that is true. For four players nothing changes.

Instead of lines 2465 to 2475:
```rms
  create_terrain FISH_WATER
  {
    base_terrain FISH_TERRAIN

    if 4_PLAYER_GAME
    elseif 5_PLAYER_GAME
    elseif 6_PLAYER_GAME
    elseif 7_PLAYER_GAME
    elseif 8_PLAYER_GAME
    else
      number_of_tiles 46
      number_of_clumps 46
    endif

    if 2_PLAYER_GAME
    elseif 3_PLAYER_GAME
    else
      number_of_tiles 28
      number_of_clumps 28
    endif

    set_scale_by_groups
    spacing_to_other_terrain_types 1
  }
```

---

### 682

> **They ask:** The early food is thin. Add game near every town. I think of this: deer: 4 for every player, at least 18 tiles from the players; boar: 1 for every player, at least 16 tiles from the players; boar: 1 for every player, at least 16 tiles from the players.
>
> > *[Map of 4,226 characters, whole in the lesson itself.]*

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
max_distance_to_players 24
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

> **They ask:** That works. Add loose trees. I think of this: pinetree: 2 for every player, at least 4 tiles from the players; pinetree: 3 for every player, at least 6 tiles from the players; pinetree: 32, at least 8 tiles from the players.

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
number_of_objects 32
set_gaia_object_only
set_scaling_to_map_size
min_distance_to_players 8
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

> **They ask:** Thank you. Next: I want steep rock that armies must walk around.

**Vitruvius:** After the block `create_elevation 7`, put this in:

```rms
<CLIFF_GENERATION>
min_number_of_cliffs 30
max_number_of_cliffs 45
min_length_of_cliff 4
max_length_of_cliff 9
min_distance_cliffs 6
```

It is a section of its own, and it stands where the game expects it.

> **They ask:** Thank you. Next: There is too little forest. Add more.

**Vitruvius:** Right below the line `<TERRAIN_GENERATION>`, put this in:

```rms
create_terrain PINE_FOREST
{
base_terrain DIRT
land_percent 12
number_of_clumps 13
set_avoid_player_start_areas
set_scale_by_groups
spacing_to_other_terrain_types 3
}
```

Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`. `set_avoid_player_start_areas` keeps it away from the towns.

> **They ask:** That is all. Give me the whole map now, please.

**Vitruvius:** Here it is, with game near every town, loose trees, the cliffs and the woods in their places:

> *[Map of 5,565 characters, whole in the lesson itself.]*

I have read it, not played it. Make it a few times and look at it before you show it to friends.

---

### 683

> **They ask:** Add loose trees.
>
> > *[Map of 14,386 characters, whole in the lesson itself.]*

**Vitruvius:** After the block `create_object DLC_ORANGEBUSH`, put this in:

```rms
/* straggler trees */
create_object DLC_DRAGONTREE {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 5
  set_circular_placement
  min_distance_group_placement 1
}
create_object DLC_DRAGONTREE {
  number_of_objects 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
  set_circular_placement
  min_distance_group_placement 1
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player. I have read it, not played it.

---

### 684

> **They ask:** Every builder needs a little wood at hand. Add single trees. I think of this: jungletree: 2 for every player, at least 5 tiles from the players; oaktree: 3 for every player, at least 6 tiles from the players.
>
> > *[Map of 5,127 characters, whole in the lesson itself.]*

**Vitruvius:** After the `endif` of `if REGICIDE`, put this in:

```rms
create_object JUNGLETREE
{
number_of_objects 2
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 5
max_distance_to_players 7
min_distance_group_placement 2
}

create_object OAKTREE
{
number_of_objects 3
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 6
max_distance_to_players 8
min_distance_group_placement 2
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player. I have read it, not played it.

---

### 685

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: In Death Match, leave out the part with o straggler.
>
> The script has 197,328 characters in 6,948 lines. What stands where:
> 1-1920 before the first section: 0 blocks, 75 `if`
> 1921-2241 <PLAYER_SETUP>: 0 blocks, 7 `if`
> 2242-2295 <LAND_GENERATION>: 3 blocks, 0 `if`
> 2296-2326 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 2327-2361 <CLIFF_GENERATION>: 0 blocks, 1 `if`
> 2362-3084 <TERRAIN_GENERATION>: 79 blocks, 1 `if`
> 3085-6948 <OBJECTS_GENERATION>: 127 blocks, 68 `if`
>   ... more ...
>         5292 find_closest
>         5294-5296 if EMPIRE_WARS_MODE
>         5298 max_distance_to_other_zones 2
>         5299 avoid_forest_zone 4
>         5300 avoid_cliff_zone 2
>         5301 min_distance_to_map_edge 4
>         5303 actor_area 4000
>         5304 actor_area_radius 1
>         5306 avoid_actor_area 30
>         5307 avoid_actor_area 40
>         5308 avoid_actor_area 70
>         5309 avoid_actor_area 700
>         5310 avoid_actor_area 802
>         5311 avoid_actor_area 812
>         5312 avoid_actor_area 822
>         5313 avoid_actor_area 902
>         5314 avoid_actor_area 912
>         5316 avoid_actor_area 5000
>         5318-5322 if EMPIRE_WARS_MODE / else
>         5323 }
>       5324 endif of DEATH_MATCH
>     5325 endif of NOMAD_START
>     5327-5354 create_object O_STRAGGLER
>     5356-5400 if LEGACY_RELICS: RELIC
>     5402-5438 if INFINITE_RESOURCES / else: GOLD, PH_GENERIC_ON
>     5440-5450 create_object NERITIC_A
>     5452-5463 create_object NERITIC_A
>     5465-5479 create_object PH_WATER_ON
>     5481-5497 create_object PH_WATER_ON
>     5499-5513 create_object TREE_REEDS
>     5515-5531 create_object TREE_REEDS
>     5533 #define EXTRA_STUFF
>     5534 if EXTRA_STUFF
>       5535 if EMPIRE_WARS_MODE
>         5537-5540 dice: LM_A, LF_A
>         5542-5550 if CENTRALISE_OBJECT / else: LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF
>         5551 {
>         5552 set_place_for_every_player
>         5553 min_distance_to_players 1
>         5554 actor_area_to_place_in 2000
>         5556 actor_area 1000
>         5557 actor_area_radius 0
>         5559 avoid_actor_area 1000
>         5560 avoid_actor_area 5102
>         5561 avoid_actor_area 5103
>   ... more ...
>
> Names that exist: O_STRAGGLER = 1248, BASE_TERRAIN = 14, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF.
>
> Actor areas that are taken: 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1300 (HOUSE), 1310 (BARRACKS), 1320 (BLACKSMITH), 502 (TREE_PALM), 503 (BOULDER_A), 504 (PH_WATER_ON), 505 (PH_COMPOSITE_ON), 101 (RELIC).
>
> Lines 5327 to 5354:
> ```rms
> create_object O_STRAGGLER
>       {
>         number_of_objects 8
>         min_distance_to_players 16
>         set_scaling_to_map_size
>         min_distance_to_players 12
>         temp_min_distance_group_placement 2
>         terrain_to_place_on BASE_TERRAIN
>
>         min_distance_group_placement 1
>         max_distance_to_other_zones 4
>         avoid_forest_zone 2
>         avoid_cliff_zone 2
>         min_distance_to_map_edge 2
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
>       }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** There is no word for "not", so the first half after `if DEATH_MATCH` stays empty, and `else` serves every other game. They stay as they were. `temp_min_distance_group_placement` keeps the groups of one block apart.

Instead of lines 5327 to 5354:
```rms
    if DEATH_MATCH
    else
      create_object O_STRAGGLER
      {
        number_of_objects 8
        min_distance_to_players 16
        set_scaling_to_map_size
        min_distance_to_players 12
        temp_min_distance_group_placement 2
        terrain_to_place_on BASE_TERRAIN

        min_distance_group_placement 1
        max_distance_to_other_zones 4
        avoid_forest_zone 2
        avoid_cliff_zone 2
        min_distance_to_map_edge 2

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
      }
    endif
```

---

### 686

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add cliffs.
>
> The script has 197,951 characters in 6,944 lines. What stands where:
> 1-1930 before the first section: 0 blocks, 75 `if`
> 1931-2246 <PLAYER_SETUP>: 0 blocks, 7 `if`
> 2247-2278 <LAND_GENERATION>: 1 blocks, 0 `if`
> 2279-2339 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 2340-2979 <TERRAIN_GENERATION>: 62 blocks, 2 `if`
> 2980-6944 <OBJECTS_GENERATION>: 147 blocks, 60 `if`
>
> Names that exist: ENABLE_CLIFFS, THEME_AFRICAN, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF.
>
> Actor areas that are taken: 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1300 (HOUSE), 1310 (BARRACKS), 1320 (BLACKSMITH), 500 (BOULDER_A), 501 (TREE_ACACIA), 502 (PH_GENERIC_ON), 503 (PH_GENERIC_ON), 504 (ROCK_B), 505 (PH_GENERIC_ON), 101 (RELIC).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 2338:
```rms
<CLIFF_GENERATION>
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

### 687

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The open ground is too bare. Scatter single trees. I think of this: bamboo tree: 2 for every player, at least 4 tiles from the players; pinetree: 3 for every player, at least 6 tiles from the players.
>
> The script has 17,022 characters in 848 lines. What stands where:
> 1-6 before the first section: 0 blocks, 0 `if`
> 7-10 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 11-73 <LAND_GENERATION>: 4 blocks, 0 `if`
> 74-204 <TERRAIN_GENERATION>: 9 blocks, 1 `if`
> 205-848 <OBJECTS_GENERATION>: 25 blocks, 22 `if`
>   ... more ...
>   424 number_of_objects 1
>   425 set_gaia_object_only
>   426 set_place_for_every_player
>   427 min_distance_to_players 16
>   428 max_distance_to_players 22
>   429 }
>   431-451 if TROPICAL_MAP / else: JAGUAR, WOLF
>   453-463 create_object FORAGE
>   467-479 if LARGE_MAP: FORAGE
>   481-493 if HUGE_MAP: FORAGE
>   495-507 if GIGANTIC_MAP: FORAGE
>   511-522 if TINY_MAP: GOLD
>   524-535 if SMALL_MAP: GOLD
>   537-549 if MEDIUM_MAP: GOLD
>   551-563 if LARGE_MAP: GOLD
>   565-577 if HUGE_MAP: GOLD
>   579-591 if GIGANTIC_MAP: GOLD
>   595-607 if TINY_MAP: STONE
>   609-621 if SMALL_MAP: STONE
>   623-635 if MEDIUM_MAP: STONE
>   637-649 if LARGE_MAP: STONE
>   651-663 if HUGE_MAP: STONE
>   665-677 if GIGANTIC_MAP: STONE
>   679 if DESERT_MAP
>     680-688 create_object PALMTREE for every player
>     689-697 create_object PALMTREE for every player
>   698 elseif ALPINE_MAP
>     699-707 create_object PINETREE for every player
>     708-716 create_object PINETREE for every player
>   717 elseif ASIAN_MAP
>   718 elseif TROPICAL_MAP
>     719-727 create_object PALMTREE for every player
>     728-736 create_object OAKTREE for every player
>   737 elseif FROZEN_MAP
>     738-746 create_object SNOWPINETREE for every player
>     747-755 create_object SNOWPINETREE for every player
>   756 else
>     757-765 create_object OAKTREE for every player
>     766-774 create_object OAKTREE for every player
>   775 endif of DESERT_MAP
>   777-789 if TROPICAL_MAP / else: MACAW, HAWK
>   791-825 if TROPICAL_MAP / else: JAGUAR, WOLF
>   827-833 create_object PALMTREE
>   835-841 create_object FISH
>   843-848 create_object SHORE_FISH
>
> Names that exist: TROPICAL_MAP.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

After line 717:
```rms
create_object BAMBOO_TREE
{
  number_of_objects             2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players       4
  max_distance_to_players       5
  min_distance_group_placement  2
}
create_object PINETREE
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

### 688

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Every builder needs a little wood at hand. Add single trees.
>
> The script has 22,450 characters in 1,045 lines. What stands where:
> 2-11 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 12-70 <LAND_GENERATION>: 2 blocks, 1 `if`
> 71-192 <TERRAIN_GENERATION>: 0 blocks, 4 `if`
> 193-212 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 213-223 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 224-1007 <OBJECTS_GENERATION>: 33 blocks, 29 `if`
>   ... more ...
>   523-532 create_object SHEEP for every player
>   533-542 create_object DEER for every player
>   543-552 create_object BOAR for every player
>   554-563 create_object BOAR for every player
>   566-577 create_object GOLD for every player
>   580-591 create_object GOLD for every player
>   594-606 create_object GOLD for every player
>   609-620 create_object STONE for every player
>   623-635 create_object STONE for every player
>   637-647 create_object FORAGE for every player
>   648-659 if TINY_MAP: GOLD
>   661-672 if SMALL_MAP: GOLD
>   674-686 if MEDIUM_MAP: GOLD
>   688-700 if LARGE_MAP: GOLD
>   702-714 if HUGE_MAP: GOLD
>   716-728 if GIGANTIC_MAP: GOLD
>   730-742 if TINY_MAP: STONE
>   744-756 if SMALL_MAP: STONE
>   758-770 if MEDIUM_MAP: STONE
>   772-784 if LARGE_MAP: STONE
>   786-798 if HUGE_MAP: STONE
>   800-812 if GIGANTIC_MAP: STONE
>   814-826 if LARGE_MAP: FORAGE
>   828-840 if HUGE_MAP: FORAGE
>   842-854 if GIGANTIC_MAP: FORAGE
>   858-869 create_object RELIC
>   871-881 create_object FORAGE
>   882 if DESERT_MAP
>     883-891 create_object PALMTREE for every player
>     892-900 create_object PALMTREE for every player
>   901 elseif ALPINE_MAP
>     902-910 create_object PINETREE for every player
>     911-919 create_object PINETREE for every player
>   920 elseif ASIAN_MAP
>     921-929 create_object BAMBOO_TREE for every player
>     930-938 create_object PINETREE for every player
>   939 elseif TROPICAL_MAP
>     940-948 create_object PALMTREE for every player
>     949-957 create_object OAKTREE for every player
>   958 elseif FROZEN_MAP
>   959 else
>     960-968 create_object OAKTREE for every player
>     969-977 create_object OAKTREE for every player
>   978 endif of DESERT_MAP
>   980-1004 if ASIAN_MAP / ALPINE_MAP / else: BAMBOO_TREE, PINETREE, OAKTREE
> 1008-1045 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP, STONELIKESHIT.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

After line 958:
```rms
create_object SNOWPINETREE
{
  number_of_objects             2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players       4
  max_distance_to_players       5
  min_distance_group_placement  2
}
create_object SNOWPINETREE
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

### 689

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: We also want to play Regicide on it. Add what is missing.
>
> The script has 27,221 characters in 541 lines. What stands where:
> 1-97 before the first section: 0 blocks, 3 `if`
> 98-128 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 129-185 <LAND_GENERATION>: 1 blocks, 0 `if`
> 186-196 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 197-206 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 207-300 <TERRAIN_GENERATION>: 7 blocks, 1 `if`
> 301-324 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 325-541 <OBJECTS_GENERATION>: 23 blocks, 0 `if`
>   327-331 create_object TOWN_CENTER for every player
>   333-338 create_object VILLAGER for every player
>   340-345 create_object SCOUT for every player
>   347-358 create_object STONE for every player
>   360-372 create_object GOLD for every player
>   374-382 create_object ROCK_1
>   384-394 create_object GOLD
>   396-406 create_object STONE
>   408-418 create_object RELIC for every player
>   420-430 create_object STRAGGLER for every player
>   432-436 create_object_group HERDABLES
>   437-447 create_object HERDABLES for every player
>   449-460 create_object KERICEK for every player
>   462-467 create_object MELKARYBA
>   468-473 create_object FISH_A
>   474-479 create_object FISH_B
>   481-491 create_object HUNTABLE
>   493-502 create_object LURABLE_A for every player
>   503-512 create_object LURABLE_B for every player
>   514-521 create_object PREDATOR_A
>   522-529 create_object PREDATOR_B
>   531-535 create_object BIRDS_A
>   536-540 create_object BIRDS_B
>
> Names that exist: HERDABLES, ROCK_1 = 623, LENGTH = 80, PH_EXTENDEDSEASONS, PH_ASIAN_B, PH_ASIAN, PH_AFRICAN_E, PH_AFRICAN_B, PH_TROPHICALEAST, PH_TROPHICALSOUTH, PH_FROZEN, PH_AUTUMN_B, PH_AUTUMN, PH_AFRICAN, PH_DESERT, PH_MEDISOUTH.
>
> Actor areas that are taken: 69 (ROCK_1).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** All of it stands in `if REGICIDE`, so every other game stays as it was. `set_place_for_every_player` gives the same to each player.

After line 541:
```rms
/* Regicide game mode - spawns KING and CASTLE when Regicide is active */
if REGICIDE
create_object KING
{
  set_place_for_every_player          /* Places KING for each player land */
  min_distance_to_players       4    /* Minimum distance of KING generation from player origin */
  find_closest                         /* Placed at closest valid location to land origin */
}
create_object CASTLE
{
  set_place_for_every_player          /* Places CASTLE for each player land */
  min_distance_to_players       8    /* Minimum distance of CASTLE generation from player origin */
  max_distance_to_players        16    /* Maximum distance of CASTLE generation from player origin */
  find_closest                /* Place at closest valid location to land origin */
}
endif
```

---

### 690

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Give the map cliffs.
>
> The script has 30,868 characters in 1,237 lines. What stands where:
> 1-5 before the first section: 0 blocks, 0 `if`
> 6-11 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 12-29 <LAND_GENERATION>: 1 blocks, 0 `if`
> 30-64 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 65-189 <TERRAIN_GENERATION>: 66 blocks, 0 `if`
> 190-1237 <OBJECTS_GENERATION>: 44 blocks, 15 `if`
>
> Names that exist: DEATH_MATCH, BLANKOBJECT = 647, SNOW_HEAVY = 74, SNOW_LIGHT = 73, UNDERBRUSH_SNOW = 72.
>
> Actor areas that are taken: 8 (LUMBER_CAMP), 71 (VILLAGER), 9 (LUMBER_CAMP), 72 (VILLAGER), 99 (LUMBER_CAMP), 73 (VILLAGER), 80 (BLACKSMITH), 51 (BARRACKS), 1212 (BLANKOBJECT), 61 (GOLD), 62 (GOLD), 63 (STONE), 65 (STONE), 1409 (BLANKOBJECT), 66 (GOLD), 67 (STONE).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 62:
```rms
<CLIFF_GENERATION>
cliff_type CT_SNOW

/* possibly reduce */
if TINY_MAP
  min_number_of_cliffs 5
  max_number_of_cliffs 8
  min_length_of_cliff 4
  max_length_of_cliff 6
elseif SMALL_MAP
  min_number_of_cliffs 8
  max_number_of_cliffs 12
  min_length_of_cliff 4
  max_length_of_cliff 7
elseif MEDIUM_MAP
  min_number_of_cliffs 11
  max_number_of_cliffs 16
  min_length_of_cliff 5
  max_length_of_cliff 8
elseif LARGE_MAP
  min_number_of_cliffs 16
  max_number_of_cliffs 24
  min_length_of_cliff 6
  max_length_of_cliff 9
elseif HUGE_MAP
  min_number_of_cliffs 19
  max_number_of_cliffs 27
  min_length_of_cliff 6
  max_length_of_cliff 10
elseif GIGANTIC_MAP
  min_number_of_cliffs 23
  max_number_of_cliffs 34
  min_length_of_cliff 6
  max_length_of_cliff 10
elseif LUDIKRIS_MAP
  min_number_of_cliffs 92
  max_number_of_cliffs 138
  min_length_of_cliff 6
  max_length_of_cliff 10
endif
```

---

[Next page](grow_v1_34.md)
