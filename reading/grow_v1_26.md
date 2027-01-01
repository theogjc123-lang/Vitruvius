# For the next class: a finished map grows, piece by piece, page 26 of 34

### 531

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add fish, please. I think of this: shore fish: 10.
>
> The script has 21,779 characters in 1,042 lines. What stands where:
> 2-8 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 9-38 <LAND_GENERATION>: 1 blocks, 1 `if`
> 39-190 <TERRAIN_GENERATION>: 0 blocks, 5 `if`
> 191-205 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 206-220 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 221-232 <CLIFF_GENERATION>: 0 blocks, 1 `if`
> 233-1042 <OBJECTS_GENERATION>: 35 blocks, 30 `if`
>   ... more ...
>   544-553 create_object SHEEP for every player
>   555-564 create_object SHEEP for every player
>   566-575 create_object SHEEP for every player
>   577-586 create_object DEER for every player
>   588-597 create_object BOAR for every player
>   599-608 create_object BOAR for every player
>   610-621 create_object GOLD for every player
>   624-635 create_object GOLD for every player
>   638-650 create_object GOLD for every player
>   653-664 create_object STONE for every player
>   667-679 create_object STONE for every player
>   681-691 create_object FORAGE for every player
>   692-703 if TINY_MAP: GOLD
>   705-716 if SMALL_MAP: GOLD
>   718-730 if MEDIUM_MAP: GOLD
>   732-744 if LARGE_MAP: GOLD
>   746-758 if HUGE_MAP: GOLD
>   760-772 if GIGANTIC_MAP: GOLD
>   774-786 if TINY_MAP: STONE
>   788-800 if SMALL_MAP: STONE
>   802-814 if MEDIUM_MAP: STONE
>   816-828 if LARGE_MAP: STONE
>   830-842 if HUGE_MAP: STONE
>   844-856 if GIGANTIC_MAP: STONE
>   858-870 if LARGE_MAP: FORAGE
>   872-884 if HUGE_MAP: FORAGE
>   886-898 if GIGANTIC_MAP: FORAGE
>   900-911 if DESERT_MAP / ALPINE_MAP / FROZEN_MAP / ASIAN_MAP / else: SNOWPINETREE
>   913-934 if DESERT_MAP / FROZEN_MAP / else: PALMTREE, SNOWPINETREE, OAKTREE
>   936 if FOREST__
>     939-948 create_object OAK_FOREST_TREE for every player
>     949-957 create_object OAK_FOREST_TREE for every player
>   958 elseif PINE__
>     961-969 create_object PINE_FOREST_TREE for every player
>     970-978 create_object PINE_FOREST_TREE for every player
>   979 elseif PALM__
>     982-990 create_object PALM_FOREST_TREE for every player
>     991-999 create_object PALM_FOREST_TREE for every player
>   1000 elseif SNOWPINE__
>     1003-1011 create_object SNOW_PINE_TREE for every player
>     1012-1020 create_object SNOW_PINE_TREE for every player
>   1021 elseif BAMBOO__
>     1024-1032 create_object BAMBOO_TREE for every player
>     1033-1041 create_object BAMBOO_TREE for every player
>   1042 endif of FOREST__
>
> Names that exist: DESERT_MAP, FOREST__, BAMBOO__, SNOWPINE__, PINE__, PALM__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_scaling_to_map_size` makes the number grow with the map.

After line 899:
```rms
if DESERT_MAP
create_object DORADO
{
  number_of_objects                   5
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
else
create_object DORADO
{
  number_of_objects                   2
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones         4
}
create_object TUNA
{
  number_of_objects                  3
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
endif

create_object SHORE_FISH
{
  number_of_objects                   10
  set_scaling_to_map_size
  min_distance_group_placement         3
  set_gaia_object_only
}
```

---

### 532

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make this fit for every map size.
>
> The script has 27,224 characters in 1,011 lines. What stands where:
> 1-32 before the first section: 0 blocks, 0 `if`
> 33-51 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 52-77 <LAND_GENERATION>: 2 blocks, 0 `if`
> 78-104 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 105-181 <TERRAIN_GENERATION>: 51 blocks, 0 `if`
> 182-1011 <OBJECTS_GENERATION>: 70 blocks, 3 `if`
>   ... more ...
>   585 if EMPIRE_WARS
>   586 else
>     587-592 create_object DRY_BUSH for every player
>     593-599 create_object VILLAGER for every player
>     600-607 create_object MULE_CART for every player
>     608-610 if REGICIDE / else: KING, CAMEL_SCOUT
>     611 {
>     612 set_place_for_every_player
>     613 min_distance_to_players 3
>     614 min_distance_group_placement 1
>     615 actor_area_to_place_in 2
>     616 avoid_actor_area 1
>     617 actor_area 3
>     618 actor_area_radius 2
>     619 }
>     620-630 create_object DLC_GOAT for every player
>     631-642 create_object DLC_GOAT for every player
>     645-659 create_object REED_TREE for every player
>     661-670 create_object CRATER for every player
>     673-687 create_object DLC_ORANGEBUSH for every player
>     690-707 create_object GOLD for every player
>   708 endif of EMPIRE_WARS
>   711-731 create_object STONE for every player
>   733-761 if EMPIRE_WARS / else: DLC_GOAT, DLC_IBEX
>   764-777 create_object REED_TREE
>   779-787 create_object CRATER
>   790-804 create_object RELIC
>   805-815 create_object TENT_A
>   816-824 create_object TENT_B
>   825-833 create_object TENT_C
>   834-842 create_object TENT_D
>   843-851 create_object TENT_E
>   853-861 create_object LIGHT_CAVALRY
>   862-870 create_object LIGHT_CAVALRY
>   871-879 create_object CAVALRY_ARCHER
>   880-888 create_object EASTERN_SWORDSMAN
>   889-897 create_object ARCHER
>   898-906 create_object EASTERN_SWORDSMAN
>   907-914 create_object ARCHER
>   915-923 create_object EASTERN_SWORDSMAN
>   924-932 create_object ARCHER
>   935-951 create_object GOLD
>   953-995 create_object STONE
>   997-1006 create_object DLC_WILD_CAMEL
>   1008-1011 create_object DLC_VULTURE
>
> Names that exist: MULE_CART = 1808, DRY_BUSH = 1365, REED_TREE = 1350, LUMBER = 1320, OX_WAGON = 1273, TENT_E = 1101, TENT_D = 1100, TENT_C = 1099, TENT_B = 1098, TENT_A = 1097, CAMEL_SCOUT = 897, EASTERN_SWORDSMAN = 894, SEAGULLS = 303, BLOCKER = 1776, ONGRID_PLACEHOLDER_2 = 1613, ON_GRID = 1291.
>
> Actor areas that are taken: 12 (GOLD), 10 (MINING_CAMP), 171 (VILLAGER), 80 (BLACKSMITH), 51 (BARRACKS), 1 (VILLAGER), 2 (MULE_CART), 3 (CAMEL_SCOUT), 4 (DLC_GOAT), 5 (DLC_GOAT), 62 (STONE), 606 (CRATER), 6666 (RELIC), 6667 (TENT_A), 66 (GOLD), 67 (STONE).
>
> Lines 935 to 951:
> ```rms
> create_object GOLD {
>     number_of_objects 3
>     number_of_groups 6
>     temp_min_distance_group_placement 30
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 40
>   set_circular_placement
>   avoid_actor_area 6666
>   avoid_actor_area 6667
>   avoid_actor_area 606
>   actor_area 66
>   actor_area_radius 5
>   min_distance_group_placement 6
>   terrain_to_place_on DIRT
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes. `temp_min_distance_group_placement` keeps the groups of one block apart.

Instead of lines 935 to 951:
```rms
create_object GOLD {
  if TINY_MAP
    number_of_objects 3
    number_of_groups 4
    temp_min_distance_group_placement 30
  elseif SMALL_MAP
    number_of_objects 3
    number_of_groups 4
    temp_min_distance_group_placement 30
  elseif MEDIUM_MAP
    number_of_objects 3
    number_of_groups 6
    temp_min_distance_group_placement 30
  elseif LARGE_MAP
    number_of_objects 3
    number_of_groups 6
    temp_min_distance_group_placement 30
  elseif HUGE_MAP
    number_of_objects 4
    number_of_groups 8
    temp_min_distance_group_placement 30
  elseif GIGANTIC_MAP
    number_of_objects 4
    number_of_groups 10
    temp_min_distance_group_placement 30
  elseif LUDIKRIS_MAP
     number_of_objects 4
     number_of_groups 30
     temp_min_distance_group_placement 44
  endif
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 40
  set_circular_placement
  avoid_actor_area 6666
  avoid_actor_area 6667
  avoid_actor_area 606
  actor_area 66
  actor_area_radius 5
  min_distance_group_placement 6
  terrain_to_place_on DIRT
}
```

---

### 533

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Look at `if TINY_MAP / MEDIUM_MAP / else`. We also want to play this on Tiny and on the largest maps. Let the numbers follow the size.
>
> The script has 16,247 characters in 831 lines. What stands where:
> 38-44 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 45-49 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 50-82 <LAND_GENERATION>: 2 blocks, 0 `if`
>   51 base_terrain WATER
>   52-65 create_player_lands
>   67-80 create_land
> 83-147 <TERRAIN_GENERATION>: 7 blocks, 0 `if`
> 148-809 <OBJECTS_GENERATION>: 33 blocks, 5 `if`
> 810-811 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 812-831 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: CAPTAINFINOUCH, CAPTAINFINBAD, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONELIKESHIT, RANOUTOFGOLDDAMMIT, GOLDALMOSTGONE, GOLDTOOLITTLE, GOLDNOTSOGOOD, GOLDGOOD, GOLDENOUGH, GOLDLIKESHIT.
>
> Lines 52 to 65:
> ```rms
> create_player_lands
>   {
>     terrain_type GRASS
>     land_percent 35
>     left_border 6
>     right_border 6
>     top_border 6
>     bottom_border 6
>     base_size 14
>     border_fuzziness 13
>     clumping_factor 8
>     other_zone_avoidance_distance 14
>     set_zone_by_team
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 52 to 65:
```rms
if TINY_MAP
  create_player_lands
  {
    terrain_type GRASS
    land_percent 35
    left_border 6
    right_border 6
    top_border 6
    bottom_border 6
    base_size 14
    border_fuzziness 13
    clumping_factor 8
    other_zone_avoidance_distance 14
    set_zone_by_team
  }
elseif MEDIUM_MAP
  create_player_lands
  {
    terrain_type GRASS
    land_percent 35
    left_border 6
    right_border 6
    top_border 6
    bottom_border 6
    base_size 14
    border_fuzziness 13
    clumping_factor 8
    other_zone_avoidance_distance 14
    set_zone_by_team
  }
else
  create_player_lands
  {
    terrain_type GRASS
    land_percent 35
    left_border 6
    right_border 6
    top_border 6
    bottom_border 6
    base_size 14
    border_fuzziness 13
    clumping_factor 8
    other_zone_avoidance_distance 14
    set_zone_by_team
  }
endif
```

---

### 534

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: There is too little forest. Add more.
>
> The script has 15,640 characters in 776 lines. What stands where:
> 2-28 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 29-38 <LAND_GENERATION>: 1 blocks, 0 `if`
> 39-53 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 54-119 <TERRAIN_GENERATION>: 8 blocks, 0 `if`
>   55-61 create_terrain PATCH1
>   62-67 create_terrain GROUND
>   68-76 create_terrain WOODS1
>   77-85 create_terrain WOODS2
>   86-92 create_terrain PATCH1
>   93-99 create_terrain PATCH2
>   100-109 create_terrain BEACH
>   110-116 create_terrain WATER
>   116 #define STANDARD_RESOURCES #define TEAM_RANDOM
> 120-776 <OBJECTS_GENERATION>: 24 blocks, 28 `if`
>
> Names that exist: PATCH1 = 6, WOODS1 = 19, PINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

After line 61:
```rms
create_terrain WOODS1
{
  base_terrain PATCH1
  land_percent 5
  number_of_clumps 24
  set_scale_by_groups
}
```

---

### 535

> **They ask:** Add cliffs.
>
> > *[Map of 7,125 characters, whole in the lesson itself.]*

**Vitruvius:** After the block `create_elevation 5`, put this in:

```rms
<CLIFF_GENERATION>
min_number_of_cliffs 3
max_number_of_cliffs 9
min_length_of_cliff 3
max_length_of_cliff 7
```

It is a section of its own, and it stands where the game expects it. I have read it, not played it.

---

### 536

> **They ask:** The players have too little gold or stone at home. Help them, all alike. I think of this: gold: 7 for every player, at least 12 tiles from the players; gold: 4 for every player, at least 16 tiles from the players; gold: 4 for every player, at least 20 tiles from the players; stone: 5 for every player, at least 13 tiles from the players; stone: 4 for every player, at least 18 tiles from the players.
>
> > *[Map of 14,545 characters, whole in the lesson itself.]*

**Vitruvius:** After the block `create_object DLC_ORANGEBUSH`, put this in:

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
  max_distance_to_other_zones 4
  avoid_forest_zone 3
  actor_area 87
  actor_area_radius 7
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
  avoid_forest_zone 2
  avoid_actor_area 87
  actor_area 88
  actor_area_radius 9
}

/* far gold */
create_object GOLD {
  number_of_objects 4
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 20
  max_distance_to_players 24
  set_circular_placement
  min_distance_group_placement 4
  max_distance_to_other_zones 4
  avoid_forest_zone 2
  avoid_actor_area 87
  avoid_actor_area 88
}

/* near stone */
create_object STONE {
  number_of_objects 5
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 13
  max_distance_to_players 18
  set_circular_placement
  min_distance_group_placement 4
  max_distance_to_other_zones 4
  avoid_forest_zone 2
  avoid_actor_area 87
  avoid_actor_area 88
  actor_area 89
  actor_area_radius 9
}

/* far stone */
create_object STONE {
  number_of_objects 4
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 18
  max_distance_to_players 22
  set_circular_placement
  min_distance_group_placement 4
  max_distance_to_other_zones 4
  avoid_forest_zone 2
  avoid_actor_area 87
  avoid_actor_area 88
  avoid_actor_area 89
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player. I have read it, not played it.

---

### 537

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: It is flat as a table. Add hills.
>
> The script has 33,602 characters in 977 lines. What stands where:
> 1-75 before the first section: 0 blocks, 2 `if`
> 76-92 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 93-165 <LAND_GENERATION>: 16 blocks, 1 `if`
> 166-169 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 170-440 <TERRAIN_GENERATION>: 53 blocks, 0 `if`
> 441-457 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 458-977 <OBJECTS_GENERATION>: 12 blocks, 5 `if`
>
> Names that exist: CONNECTION_TERRAIN = 76, AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 0, LUREABLE_SPACING = 10, LUREABLE_GROUPS = 4, HERDABLE_STARTING_COUNT_FOUR, STONE_PRIMARY, STONE_PRIMARY_DISTANCE = 8, GOLD_PRIMARY, GOLD_PRIMARY_DISTANCE = 8, FORAGE_BUSH_PRIMARY, FORAGE_BUSH_PRIMARY_DISTANCE = 8, RESOURCE_RESTRICTION = 1.
>
> Actor areas that are taken: 7000 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1011 (GOLD), 11011 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1040 (HUNTABLE_SMALL_B), 1045 (HUNTABLE_B).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 164:
```rms
<ELEVATION_GENERATION>
  create_elevation 10
  {
    enable_balanced_elevation
    base_terrain CONNECTION_TERRAIN

    number_of_tiles 100000
    number_of_clumps 64
  }
```

---

### 538

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add loose trees. I think of this: palmtree: 2 for every player, at least 4 tiles from the players; palmtree: 3 for every player, at least 6 tiles from the players.
>
> The script has 18,506 characters in 906 lines. What stands where:
> 4-7 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 8-41 <LAND_GENERATION>: 2 blocks, 0 `if`
> 42-53 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 54-108 <TERRAIN_GENERATION>: 5 blocks, 0 `if`
> 109-906 <OBJECTS_GENERATION>: 37 blocks, 31 `if`
>   ... more ...
>   421-433 if MEDIUM_MAP: GOLD
>   435-447 if MEDIUM_MAP: GOLD
>   449-461 if LARGE_MAP: GOLD
>   463-475 if LARGE_MAP: GOLD
>   477-489 if HUGE_MAP: GOLD
>   491-503 if HUGE_MAP: GOLD
>   505-517 if GIGANTIC_MAP: GOLD
>   519-531 if GIGANTIC_MAP: GOLD
>   535-545 create_object STONE
>   547-557 create_object STONE
>   559-571 if TINY_MAP: STONE
>   573-585 if TINY_MAP: STONE
>   587-599 if SMALL_MAP: STONE
>   601-613 if SMALL_MAP: STONE
>   615-627 if MEDIUM_MAP: STONE
>   629-641 if MEDIUM_MAP: STONE
>   643-655 if LARGE_MAP: STONE
>   657-669 if LARGE_MAP: STONE
>   671-683 if HUGE_MAP: STONE
>   685-697 if HUGE_MAP: STONE
>   699-711 if GIGANTIC_MAP: STONE
>   713-725 if GIGANTIC_MAP: STONE
>   728-732 create_object MACAW
>   734-744 create_object FORAGE
>   746-755 create_object TURKEY for every player
>   757-765 create_object DEER for every player
>   767-773 create_object PALMTREE
>   775-783 create_object FLOWERS_2
>   785-792 create_object FLOWERS_1
>   796 if DESERT_MAP
>     797-803 create_object DORADO
>     804-810 create_object SNAPPER
>   811 elseif ALPINE_MAP
>     812-818 create_object SALMON
>     819-825 create_object SNAPPER
>   826 elseif FROZEN_MAP
>     827-833 create_object SALMON
>     834-840 create_object SNAPPER
>   841 elseif ASIAN_MAP
>     842-848 create_object TUNA
>     849-855 create_object SNAPPER
>   856 else
>     857-863 create_object DORADO
>     864-870 create_object TUNA
>     871-877 create_object SNAPPER
>   ... more ...
>
> Names that exist: ALPINE_MAP.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

After line 726:
```rms
create_object PALMTREE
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

---

### 539

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Look at `if MAPSIZE_ENORMOUS / MAPSIZE_COLOSSAL / MAPSIZE_INCREDIBLE / MAPSIZE_MONSTROUS / MAPSIZE_LUDICROUS / ...`. Make this fit for every map size.
>
> The script has 44,625 characters in 1,168 lines. What stands where:
> 1-71 before the first section: 0 blocks, 2 `if`
> 72-88 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 89-245 <LAND_GENERATION>: 70 blocks, 0 `if`
>   90 base_terrain BASE_TERRAIN
>   92-104 create_land
>   106 if MAPSIZE_MINI
>   107 elseif MAPSIZE_TINY
>   108 else
>     109 #const CIRCLE_TERRAIN 76
>     111 #const CIRCLE_TILES 32
>     112 #const CIRCLE_BASE 3
>     114 #const CIRCLE_CLUMPING 15
>     115 #const CIRCLE_AVOIDANCE 0
>     116 #const CIRCLE_ELEVATION 7
>     117 #const CIRCLE_IDENTIFICATION 600
>     118 create_land
>     119 create_land
>     120 create_land
>     121 create_land
>     122 create_land
>     123 create_land
>     124 create_land
>     125 create_land
>     126 create_land
>     127 create_land
>     128 create_land
>     129 create_land
>     130 create_land
>     131 create_land
>     132 create_land
>     133 create_land
>     134 create_land
>     135 create_land
>     136 create_land
>     137 create_land
>     138 create_land
>     139 create_land
>     140 create_land
>     141 create_land
>     142 create_land
>     143 create_land
>     144 create_land
>     145 create_land
>     146 create_land
>     147 create_land
>     148 create_land
>     149 create_land
>     150 create_land
>   ... more ...
> 246-285 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 286-289 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 290-544 <TERRAIN_GENERATION>: 36 blocks, 0 `if`
> 545-1168 <OBJECTS_GENERATION>: 21 blocks, 7 `if`
>
> Names that exist: CIRCLE_BASE = 3, CIRCLE_TILES = 32, FLAG_SET, FLAG_CHANCE, AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_TYPE_BALANCED, STRAGGLER_CAA_B = 7001, STRAGGLER_CAA_A = 7000, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 0, LUREABLE_COUNT = 1, HUNTABLE_SMALL_GROUPS = 1, HUNTABLE_SMALL_COUNT = 8, HUNTABLE_GROUPS = 1.
>
> Actor areas that are taken: 7000 (PLACEHOLDER_GENERIC), 7001 (PLACEHOLDER_GENERIC), 7002 (PLACEHOLDER_GENERIC), 7003 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 8000 (PLANT_DEAD), 5001 (SKELETON), 8001 (SKELETON), 8002 (FLAG_P), 8003 (BOULDER_B), 8004 (BOULDER_A), 8005 (BOULDER_A), 8006 (CACTUS).
>
> Lines 111 to 112:
> ```rms
> #const CIRCLE_TILES 32
>       #const CIRCLE_BASE 3
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 111 to 112:
```rms
    if MAPSIZE_ENORMOUS
      #const CIRCLE_TILES 64
      #const CIRCLE_BASE 3
    elseif MAPSIZE_COLOSSAL
      #const CIRCLE_TILES 96
      #const CIRCLE_BASE 4
    elseif MAPSIZE_INCREDIBLE
      #const CIRCLE_TILES 96
      #const CIRCLE_BASE 4
    elseif MAPSIZE_MONSTROUS
      #const CIRCLE_TILES 96
      #const CIRCLE_BASE 4
    elseif MAPSIZE_LUDICROUS
      #const CIRCLE_TILES 142
      #const CIRCLE_BASE 5
    else
      #const CIRCLE_TILES 32
      #const CIRCLE_BASE 3
    endif
```

---

### 540

> **They ask:** Look at `create_terrain DIRT3`. Make this fit for every map size.
>
> > *[Map of 13,693 characters, whole in the lesson itself.]*

**Vitruvius:** Take this out:

```rms
create_terrain DIRT3
{
  base_terrain          DIRT
  spacing_to_other_terrain_types  0
  land_percent          0
    number_of_clumps      200

  clumping_factor          1
  set_scale_by_size
}
```

and put this in its place:

```rms
create_terrain DIRT3
{
  base_terrain          DIRT
  spacing_to_other_terrain_types  0
  land_percent          0
if TINY_MAP
    number_of_clumps      100
else
    number_of_clumps      200
endif

  clumping_factor          1
  set_scale_by_size
}
```

The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes. I have read it, not played it.

---

### 541

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Connect the players.
>
> The script has 22,898 characters in 1,141 lines. What stands where:
> 4-8 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 9-11 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 12-60 <LAND_GENERATION>: 1 blocks, 0 `if`
> 61-309 <TERRAIN_GENERATION>: 6 blocks, 5 `if`
> 310-1107 <OBJECTS_GENERATION>: 35 blocks, 18 `if`
> 1108-1127 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 1128-1141 <CLIFF_GENERATION>: 0 blocks, 0 `if`
>
> Names that exist: ROAD_SNOWY = 38, ICY_SHORE = 37, FROZEN_MAP, AVIAN_SQUAD_THREE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_ONE, RELICBAD, RELICFEW, RELICCOOL, CAPTAINFINOUCH, CAPTAINFINBAD, CAPTAINFINDECENT, ALPINE_MAP, DESERT_MAP, TEAMISLANDS.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 1141:
```rms
<CONNECTION_GENERATION>
create_connect_teams_lands
{
if FROZEN_MAP
  replace_terrain GRASS         ROAD_SNOWY
  replace_terrain GRASS2        ROAD_SNOWY
  replace_terrain GRASS3        ROAD_SNOWY
  replace_terrain GRASS_SNOW    ROAD_SNOWY
  replace_terrain DIRT_SNOW     ROAD_SNOWY
  replace_terrain SNOW          ROAD_SNOWY
  replace_terrain WATER         GRASS_SNOW
  replace_terrain MED_WATER     GRASS_SNOW
  replace_terrain DEEP_WATER    GRASS_SNOW
  replace_terrain BEACH         GRASS_SNOW
  replace_terrain ICY_SHORE  GRASS_SNOW
  replace_terrain FOREST        ROAD_SNOWY
  replace_terrain PALM_DESERT   ROAD_SNOWY
  replace_terrain PINE_FOREST   ROAD_SNOWY
  replace_terrain SNOW_FOREST   ROAD_SNOWY
  replace_terrain DESERT        ROAD_SNOWY
  replace_terrain DIRT          ROAD_SNOWY
  replace_terrain DIRT2         ROAD_SNOWY
  replace_terrain DIRT3         ROAD_SNOWY
else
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
endif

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
  terrain_cost    ICY_SHORE  2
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

### 542

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Look at `create_player_lands`. On Medium it is right, but it does not change with the size of the map. Mend that.
>
> The script has 240,485 characters in 8,968 lines. What stands where:
> 1-1912 before the first section: 0 blocks, 75 `if`
> 1913-2250 <PLAYER_SETUP>: 0 blocks, 7 `if`
> 2251-2674 <LAND_GENERATION>: 39 blocks, 3 `if`
>   2252 base_terrain BASE_TERRAIN
>   2253 enable_waves 0
>   2255-2262 create_land
>   2264-2271 create_player_lands
>   2273-2279 if 2_PLAYER_GAME / 3_PLAYER_GAME / 4_PLAYER_GAME / 5_PLAYER_GAME / else
>   2281-2286 if 6_PLAYER_GAME / 7_PLAYER_GAME / 8_PLAYER_GAME / else
>   2288-2297 if PLAYER_HILLS
>   2299 if MIDDLE_HILLS
>     2300 if 6_PLAYER_GAME
>       2301-2309 create_land
>       2311-2319 create_land
>       2321-2329 create_land
>       2331-2339 create_land
>       2341-2349 create_land
>       2351-2359 create_land
>     2360 elseif 7_PLAYER_GAME
>       2361-2369 create_land
>       2371-2379 create_land
>       2381-2389 create_land
>       2391-2399 create_land
>       2401-2409 create_land
>       2411-2419 create_land
>       2421-2429 create_land
>     2430 elseif 8_PLAYER_GAME
>       2431 if LUDIKRIS_MAP
>         2432-2440 create_land
>         2442-2450 create_land
>         2452-2460 create_land
>         2462-2470 create_land
>         2472-2480 create_land
>         2482-2490 create_land
>         2492-2500 create_land
>         2502-2510 create_land
>         2512-2520 create_land
>         2522-2530 create_land
>         2532-2540 create_land
>         2542-2550 create_land
>         2552-2560 create_land
>         2562-2570 create_land
>         2572-2580 create_land
>         2582-2590 create_land
>       2591 else
>         2592-2600 create_land
>         2602-2610 create_land
>         2612-2620 create_land
>   ... more ...
> 2675-2734 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 2735-5165 <TERRAIN_GENERATION>: 215 blocks, 21 `if`
> 5166-5176 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 5177-8968 <OBJECTS_GENERATION>: 145 blocks, 46 `if`
>
> Names that exist: WALL_TERRAIN = 40, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF, INVALID_FOREST.
>
> Actor areas that are taken: 1011 (MINING_CAMP), 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1310 (BARRACKS), 1320 (BLACKSMITH), 510 (FLAME_A), 514 (PLANT_DEAD), 101 (RELIC).
>
> Lines 2264 to 2271:
> ```rms
> create_player_lands
>   {
>     terrain_type WALL_TERRAIN
>     number_of_tiles 0
>     base_size 17
>     other_zone_avoidance_distance 6
>       circle_radius 35 0
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 2264 to 2271:
```rms
  create_player_lands
  {
    terrain_type WALL_TERRAIN
    number_of_tiles 0
    base_size 17
    other_zone_avoidance_distance 6

    if TINY_MAP
      circle_radius 34 0
    elseif SMALL_MAP
      circle_radius 34 0
    elseif MEDIUM_MAP
      circle_radius 35 0
    elseif LARGE_MAP
      circle_radius 37 0
    elseif HUGE_MAP
      circle_radius 38 0
    elseif GIGANTIC_MAP
      circle_radius 39 0
    elseif LUDIKRIS_MAP
      circle_radius 40 0
    endif
  }
```

---

### 543

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The ground looks painted with one brush. Mix it. I think of this: ice in 6 clumps; thedeepmud in 1000 clumps; thedeepmud in 1000 clumps; water in 12 clumps; water in 12 clumps.
>
> The script has 142,894 characters in 7,525 lines. What stands where:
> 3-29 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 30-2512 <LAND_GENERATION>: 110 blocks, 4 `if`
> 2513-3132 <TERRAIN_GENERATION>: 66 blocks, 1 `if`
>   ... more ...
>     2809-2814 create_terrain ROAD2
>     2816-2821 create_terrain ROAD2
>     2823-2828 create_terrain ROAD2
>   2830 endif of BR_ROAD2MASKING
>   2834-2849 create_terrain DLC_ROCK
>   2851-2866 create_terrain WATER
>   2868-2882 create_terrain SNOW
>   2886-2892 create_terrain SNOW
>   2894-2900 create_terrain SNOW
>   2902-2907 create_terrain SNOW
>   2909-2915 create_terrain SNOW
>   2917-2923 create_terrain SNOW
>   2925 #const ICY_SHORE 37
>   2927-2932 create_terrain ICY_SHORE
>   2934 #const THEDEEPMUD 76
>   2936 if MAPSIZE_TINY
>     2938-2944 create_terrain ICE
>     2946-2951 create_terrain THEDEEPMUD
>     2953-2958 create_terrain THEDEEPMUD
>     2960-2966 create_terrain WATER
>     2968-2974 create_terrain WATER
>     2976-2982 create_terrain SNOW
>   2984 elseif MAPSIZE_SMALL
>     2986-2992 create_terrain ICE
>     2994-2999 create_terrain THEDEEPMUD
>     3001-3006 create_terrain THEDEEPMUD
>     3008-3014 create_terrain WATER
>     3016-3022 create_terrain WATER
>     3024-3030 create_terrain SNOW
>   3032 elseif MAPSIZE_MEDIUM
>     3034-3040 create_terrain ICE
>     3042-3047 create_terrain THEDEEPMUD
>     3049-3054 create_terrain THEDEEPMUD
>     3056-3062 create_terrain WATER
>     3064-3070 create_terrain WATER
>     3072-3078 create_terrain SNOW
>   3080 elseif LUDIKRIS_MAP
>     3082-3088 create_terrain ICE
>     3090-3095 create_terrain THEDEEPMUD
>     3097-3102 create_terrain THEDEEPMUD
>     3104-3110 create_terrain WATER
>     3112-3118 create_terrain WATER
>     3120-3126 create_terrain SNOW
>   3128 else
>   3131 endif of MAPSIZE_TINY
> 3133-3161 <ELEVATION_GENERATION>: 1 blocks, 2 `if`
> 3162-7525 <OBJECTS_GENERATION>: 373 blocks, 4 `if`
>
> Names that exist: THEDEEPMUD = 76, ICY_SHORE = 37, ACTIVATE_MIL_MEDIUM, ACTIVATE_MIL_SMALL, ECOCAMPTERRAIN = 6, ACTIVATE_TRADE_MEDIUM, ACTIVATE_TRADE_SMALL, STRANGETORCH = 1377, TEMPOBJECT = 278, BRCAMPS_ECOGRASS2, BLANKOBJECT = 647, PEKNASOCHA = 1279, SOMEBARRELS = 1330, NICEPAV_C = 626, NICEPAV_B = 625, NICEPAV_A = 624.
>
> Actor areas that are taken: 523 (MAP_REVEALER), 530 (STABLE), 532 (MAP_REVEALER), 531 (FLAG_A), 533 (MAP_REVEALER), 540 (STABLE), 542 (MAP_REVEALER), 541 (FLAG_A), 543 (MAP_REVEALER), 550 (ARCHERY_RANGE), 552 (MAP_REVEALER), 551 (FLAG_A), 553 (MAP_REVEALER), 11 (FLAG_C), 900 (DOCK), 2741 (STRANGETRADE).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

After line 3129:
```rms
create_terrain ICE
{
  base_terrain                   ICY_SHORE
  number_of_tiles    240
  number_of_clumps               6
  spacing_to_other_terrain_types 6
}

create_terrain THEDEEPMUD
{
  base_terrain                   ICE
  number_of_tiles    1000
  number_of_clumps               1000
}

create_terrain THEDEEPMUD
{
  base_terrain                   ICE
  number_of_tiles    1000
  number_of_clumps               1000
}

create_terrain WATER
{
  base_terrain                   ICY_SHORE
  number_of_tiles    1000
  number_of_clumps               12
  spacing_to_other_terrain_types 1
}

create_terrain WATER
{
  base_terrain                   ICY_SHORE
  number_of_tiles    400
  number_of_clumps               12
  spacing_to_other_terrain_types 1
}

create_terrain SNOW
{
  base_terrain                   THEDEEPMUD
  number_of_tiles    1000
  number_of_clumps               1000
  terrain_mask 1
}
```

---

### 544

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Look at `create_land`. Make this fit for every map size.
>
> The script has 43,895 characters in 1,306 lines. What stands where:
> 1-234 before the first section: 0 blocks, 1 `if`
> 235-273 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 274-424 <LAND_GENERATION>: 1 blocks, 9 `if`
>   275 base_terrain OUTSIDE_TERRAIN
>   277-289 create_land
>   291-335 if 1_PLAYER_GAME / 2_PLAYER_GAME / 3_PLAYER_GAME / 4_PLAYER_GAME / 5_PLAYER_GAME / ...
>   337-346 if GENERATE_LAND_1
>   348-357 if GENERATE_LAND_2
>   359-368 if GENERATE_LAND_3
>   370-379 if GENERATE_LAND_4
>   381-390 if GENERATE_LAND_5
>   392-401 if GENERATE_LAND_6
>   403-412 if GENERATE_LAND_7
>   414-423 if GENERATE_LAND_8
> 425-434 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 435-438 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 439-573 <TERRAIN_GENERATION>: 42 blocks, 0 `if`
> 574-590 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 591-1306 <OBJECTS_GENERATION>: 29 blocks, 3 `if`
>
> Names that exist: BEACH_TERRAIN = 52, AESTHETICS, EXTRA_STUFF, RELIC_DISTANCE = 0, RELIC_TYPE_UNRESTRICTED, REGICIDE_SAFE, PRELIMINARIES, GENERATE_LAND_8, GENERATE_LAND_7, GENERATE_LAND_6, GENERATE_LAND_5, GENERATE_LAND_4, GENERATE_LAND_3, GENERATE_LAND_2, GENERATE_LAND_1, CONFINED_INCREASE = 1.
>
> Actor areas that are taken: 1000 (FORAGE_BUSH), 11000 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1035 (HERDABLE_B), 1040 (HUNTABLE_SMALL_B), 1045 (HUNTABLE_B), 1050 (LUREABLE_B).
>
> Lines 277 to 289:
> ```rms
> create_land
>   {
>     terrain_type BEACH_TERRAIN
>     land_percent 100
>     base_size 4
>       top_border 3
>       left_border 3
>       right_border 4
>       bottom_border 4
>
>     land_position 50 50
>     land_id 420
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 277 to 289:
```rms
  create_land
  {
    terrain_type BEACH_TERRAIN
    land_percent 100
    base_size 4

    if MAPSIZE_MINI
      top_border 4
      left_border 4
      right_border 5
      bottom_border 5
    elseif MAPSIZE_TINY
      top_border 4
      left_border 4
      right_border 5
      bottom_border 5
    elseif MAPSIZE_SMALL
      top_border 4
      left_border 4
      right_border 5
      bottom_border 5
    elseif MAPSIZE_MEDIUM
      top_border 3
      left_border 3
      right_border 4
      bottom_border 4
    elseif MAPSIZE_NORMAL
      top_border 3
      left_border 3
      right_border 3
      bottom_border 3
    elseif MAPSIZE_LARGE
      top_border 3
      left_border 3
      right_border 3
      bottom_border 3
    elseif MAPSIZE_HUGE
      top_border 3
      left_border 3
      right_border 3
      bottom_border 3
    elseif MAPSIZE_GIANT
      top_border 3
      left_border 3
      right_border 3
      bottom_border 3
    elseif MAPSIZE_MASSIVE
      top_border 3
      left_border 3
      right_border 3
      bottom_border 3
    elseif MAPSIZE_ENORMOUS
      top_border 2
      left_border 2
      right_border 2
      bottom_border 2
    elseif MAPSIZE_COLOSSAL
      top_border 2
      left_border 2
      right_border 2
      bottom_border 2
    elseif MAPSIZE_INCREDIBLE
      top_border 2
      left_border 2
      right_border 2
      bottom_border 2
    elseif MAPSIZE_MONSTROUS
      top_border 2
      left_border 2
      right_border 2
      bottom_border 2
    elseif MAPSIZE_LUDICROUS
      top_border 2
      left_border 2
      right_border 2
      bottom_border 2
    endif

    land_position 50 50
    land_id 420
  }
```

---

### 545

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Look at `create_object STONE`. Let this follow the number of players.
>
> The script has 52,051 characters in 1,604 lines. What stands where:
> 1-192 before the first section: 0 blocks, 1 `if`
> 193-213 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 214-266 <LAND_GENERATION>: 2 blocks, 0 `if`
> 267-277 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 278-281 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 282-603 <TERRAIN_GENERATION>: 76 blocks, 1 `if`
> 604-620 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 621-1604 <OBJECTS_GENERATION>: 32 blocks, 5 `if`
>   ... more ...
>       698 #define FORAGE_BUSH_PRIMARY
>       699 #const FORAGE_BUSH_PRIMARY_DISTANCE 8
>       700 #const FORAGE_BUSH_PRIMARY_CAA_A 7002
>       701 #define GOLD_PRIMARY
>       702 #const GOLD_PRIMARY_DISTANCE 8
>       703 #const GOLD_PRIMARY_CAA_A 7002
>       704 #define GOLD_SECONDARY
>       705 #const GOLD_SECONDARY_DISTANCE 12
>       706 #const GOLD_SECONDARY_CAA_A 7003
>       707 #define STONE_PRIMARY
>       708 #const STONE_PRIMARY_DISTANCE 8
>       709 #const STONE_PRIMARY_CAA_A 7002
>       710 #define STONE_SECONDARY
>       711 #const STONE_SECONDARY_DISTANCE 12
>       712 #const STONE_SECONDARY_CAA_A 7003
>       714 #include_drs includes/starting_resources.inc
>       716-766 if DEATH_MATCH / INFINITE_RESOURCES / else: LUREABLE_A
>     767 endif of NOMAD_START
>     769 if INFINITE_RESOURCES
>     770 else
>       771-845 create_object GOLD
>       847-855 create_object PLACEHOLDER_GENERIC
>       857-926 create_object STONE
>       928-936 create_object PLACEHOLDER_GENERIC
>       938-1015 create_object HUNTABLE_SMALL_B
>       1017-1094 create_object HUNTABLE_B
>       1096-1160 create_object LUREABLE_A
>       1162-1235 create_object FURBEARER_B
>     1236 endif of INFINITE_RESOURCES
>     1238-1242 if DEATH_MATCH / else
>     1244-1256 create_object PLACEHOLDER_GENERIC_TILE for every player
>     1258 #include_drs includes/oysters.inc
>     1259 #include_drs includes/aquatic_freshwater.inc
>     1260 #include_drs includes/aquatic_saltwater.inc
>     1262-1267 if DEATH_MATCH / else
>     1269 #define RELIC_TYPE_UNRESTRICTED
>     1270 #const RELIC_EDGE_DISTANCE 1
>     1272 #include_drs includes/relics.inc
>     1274 #define EXTRA_STUFF
>     1275 if EXTRA_STUFF
>       1276-1286 if EMPIRE_WARS_MODE / ESCALATION_MODE
>       1288 #define AESTHETICS
>       1289 if AESTHETICS
>         1290 #include_drs includes/birds.inc
>         1292-1305 create_object AESTHETIC_OBJECT_A
>   ... more ...
>
> Names that exist: OUTSIDE_TERRAIN = 0, AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_EDGE_DISTANCE = 1, RELIC_TYPE_UNRESTRICTED, HUNTABLE_SMALL_CAA_A = 7001, HUNTABLE_SMALL_DISTANCE = 12, HUNTABLE_SMALL_RADIUS = 3, HUNTABLE_SMALL_GROUPS = 1, HUNTABLE_SMALL_COUNT = 8, HERDABLE_GROUPS = 0, HERDABLE_STARTING_CAA_A = 7001, HERDABLE_STARTING_DISTANCE = 2, HERDABLE_STARTING_COUNT_EIGHT, STONE_SECONDARY_CAA_A = 7003.
>
> Actor areas that are taken: 7001 (PLACEHOLDER_GENERIC), 7002 (PLACEHOLDER_GENERIC), 7003 (PLACEHOLDER_GENERIC), 700 (LUREABLE_A), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1040 (HUNTABLE_SMALL_B), 1045 (HUNTABLE_B), 1050 (LUREABLE_A), 1060 (FURBEARER_B), 1200 (PLACEHOLDER_GENERIC_TILE), 8000 (AESTHETIC_OBJECT_A), 8001 (GRASS_SINGLE_GREEN), 8002 (PLACEHOLDER_HYBRID_TILE).
>
> Lines 857 to 926:
> > *[Map of 3,006 characters, whole in the lesson itself.]*
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the numbers of players in order and takes the first that is true. For four players nothing changes. `temp_min_distance_group_placement` keeps the groups of one block apart.

Instead of lines 857 to 926:
> *[Map of 3,111 characters, whole in the lesson itself.]*

---

### 546

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make sure that the players can reach each other.
>
> The script has 16,192 characters in 698 lines. What stands where:
> 1-8 before the first section: 0 blocks, 0 `if`
> 9-15 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 16-38 <LAND_GENERATION>: 1 blocks, 0 `if`
> 39-68 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 69-227 <TERRAIN_GENERATION>: 22 blocks, 0 `if`
> 228-698 <OBJECTS_GENERATION>: 27 blocks, 3 `if`
>
> Names that exist: OAK_BUSH_FOREST = 20, ONGRID_PLACEHOLDER = 278, WET_SAND = 80, UNDERBURSH_JUNGLE = 77.
>
> Actor areas that are taken: 11 (DLC_ORANGEBUSH), 87 (GOLD), 88 (GOLD), 89 (STONE), 6 (SHEEP).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 225:
```rms
<CONNECTION_GENERATION>

/* just in case */
create_connect_all_players_land {
  replace_terrain OAK_BUSH_FOREST LEAVES
  replace_terrain MEDITERRANEAN_FOREST LEAVES
  replace_terrain PALM_DESERT  LEAVES

  terrain_cost OAK_BUSH_FOREST 7
  terrain_cost MEDITERRANEAN_FOREST 7
  terrain_cost PALM_DESERT 7
}
```

---

### 547

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: We also want to play this on Tiny and on the largest maps. Let the numbers follow the size.
>
> The script has 15,613 characters in 786 lines. What stands where:
> 2-47 <PLAYER_SETUP>: 0 blocks, 8 `if`
>   3 random_placement #define GIGA_PACK6 #define PRECUT_MICHI
>   4-11 dice: MANY_CUTS, SOME_CUTS, FEW_CUTS
>   13 #define B3
>   14 #define S6
>   16-18 if B8
>   20-22 if B6
>   24-26 if B4
>   28-30 if B3
>   32-34 if S3
>   36-38 if S4
>   40-42 if S6
>   44-46 if S8
> 48-60 <LAND_GENERATION>: 1 blocks, 0 `if`
> 61-91 <TERRAIN_GENERATION>: 3 blocks, 1 `if`
> 92-762 <OBJECTS_GENERATION>: 20 blocks, 29 `if`
> 763-786 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: S10, FOREST__, BAMBOO__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH.
>
> Lines 13 to 14:
> ```rms
> #define B3
>   #define S6
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 13 to 14:
```rms
if GIGANTIC_MAP
  #define B8
elseif HUGE_MAP
  #define B6
  #define S10
elseif LARGE_MAP
  #define B4
  #define S8
elseif MEDIUM_MAP
  #define B3
  #define S6
elseif SMALL_MAP
  #define B2
  #define S4
elseif TINY_MAP
  #define S3
endif
```

---

### 548

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Give the land some height.
>
> The script has 43,278 characters in 1,272 lines. What stands where:
> 1-77 before the first section: 0 blocks, 2 `if`
> 78-97 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 98-197 <LAND_GENERATION>: 2 blocks, 1 `if`
> 198-201 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 202-345 <TERRAIN_GENERATION>: 14 blocks, 0 `if`
> 346-362 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 363-1272 <OBJECTS_GENERATION>: 19 blocks, 5 `if`
>
> Names that exist: SPAWN_TERRAIN = 0, AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 0, LUREABLE_DISTANCE = 10, HUNTABLE_SMALL_PLACEMENT_ID = 10205, HUNTABLE_SMALL_TIGHT_GROUPING, HUNTABLE_SMALL_DISTANCE = 10, HUNTABLE_SMALL_GROUPS = 1, HUNTABLE_SMALL_COUNT = 6, HERDABLE_DISTANCE = 10, HERDABLE_STARTING_COUNT_FOUR, STONE_SECONDARY, STONE_SECONDARY_DISTANCE = 14.
>
> Actor areas that are taken: 7000 (ROCK_A), 7001 (PLACEHOLDER_GENERIC), 1000 (FORAGE_BUSH), 11000 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1045 (HUNTABLE_B), 1060 (FURBEARER_B), 1011 (RELIC), 8000 (ROCK_A), 8001 (ROCK_A), 8002 (FELLED_TREE), 8003 (STUMP).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 196:
```rms
<ELEVATION_GENERATION>
  create_elevation 0
  {
    enable_balanced_elevation
    base_terrain SPAWN_TERRAIN

    number_of_tiles (128 * MAPSCALE_AREA)
    number_of_clumps (32 * MAPSCALE_AREA)
  }
```

---

### 549

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Look at `if 2_PLAYER_GAME / 4_PLAYER_GAME / 5_PLAYER_GAME / 6_PLAYER_GAME / 7_PLAYER_GAME / ...`. Let this follow the number of players.
>
> The script has 23,062 characters in 962 lines. What stands where:
> 1-74 before the first section: 0 blocks, 4 `if`
>   1-6 dice: ASIAN_MAP, ALPINE_MAP
>   8 #const GRASS_OTHER 16
>   9 #const UNDERBRUSH 71
>   10 #const FALCON 1056
>   12-33 if ALPINE_MAP / ASIAN_MAP / else
>   35 #define USE_DIRECT_PLACEMENT
>   36-41 if 2_TEAM_GAME
>   44-62 if 1v1 / else
>   65-72 if 2_TEAM_GAME
> 75-86 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 87-458 <LAND_GENERATION>: 21 blocks, 1 `if`
> 459-529 <TERRAIN_GENERATION>: 11 blocks, 0 `if`
> 530-541 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 542-962 <OBJECTS_GENERATION>: 29 blocks, 2 `if`
>
> Names that exist: USE_DIRECT_PLACEMENT, USE_RANDOM_PLACEMENT, Team2_first, Team1_first, Left-Right, Up-Down, UpLeft-LowRight, LowLeft-UpRight, 2v2, TERTIARY_LAND_PATCH = 3, SECONDARY_LAND_PATCH = 9, PRIMARY_LAND_PATCH = 6, LAND_BASE_TILE = 9, STRAGGLER_B = 349, FOREST_PATCH = 10, STRAGGLER_A = 349.
>
> Actor areas that are taken: 11 (FORAGE), 2001 (GOLD), 2002 (GOLD), 2003 (GOLD), 2004 (STONE), 2005 (STONE).
>
> Lines 35 to 41:
> ```rms
> #define USE_DIRECT_PLACEMENT
> if 2_TEAM_GAME
> if TEAM1_SIZE2
>       #define 2v2
> endif
>
> endif
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the numbers of players in order and takes the first that is true. For four players nothing changes.

Instead of lines 35 to 41:
```rms
if 2_PLAYER_GAME
  #define USE_DIRECT_PLACEMENT
  #define 1v1
elseif 4_PLAYER_GAME
  #define USE_DIRECT_PLACEMENT
  if 2_TEAM_GAME
    if TEAM1_SIZE2
      #define 2v2
    endif
  endif
elseif 5_PLAYER_GAME
  if 2_TEAM_GAME
    if TEAM1_SIZE3
      #define USE_DIRECT_PLACEMENT
      #define 3v2or3v3
    elseif TEAM2_SIZE3
      #define USE_DIRECT_PLACEMENT
      #define 3v2or3v3
    endif
  endif
elseif 6_PLAYER_GAME
  if 2_TEAM_GAME
    if TEAM1_SIZE3
      #define USE_DIRECT_PLACEMENT
      #define 3v2or3v3
    endif
  endif
elseif 7_PLAYER_GAME
  if 2_TEAM_GAME
    if TEAM1_SIZE4
      #define USE_DIRECT_PLACEMENT
      #define 4v3or4v4
    elseif TEAM2_SIZE4
      #define USE_DIRECT_PLACEMENT
      #define 4v3or4v4
    endif
  endif
elseif 8_PLAYER_GAME
  if 2_TEAM_GAME
    if TEAM1_SIZE4
      #define USE_DIRECT_PLACEMENT
      #define 4v3or4v4
    endif
  endif
endif
```

---

### 550

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Give the land some height.
>
> The script has 29,222 characters in 972 lines. What stands where:
> 1-79 before the first section: 0 blocks, 2 `if`
> 80-96 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 97-119 <LAND_GENERATION>: 2 blocks, 0 `if`
> 120-123 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 124-337 <TERRAIN_GENERATION>: 20 blocks, 0 `if`
> 338-972 <OBJECTS_GENERATION>: 15 blocks, 4 `if`
>
> Names that exist: SPAWN_TERRAIN = 60, AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_TYPE_BALANCED, STRAGGLER_GROUPS = 16, PREDATOR_GROUPS = 8, REEDS_SPACING = 12, LUREABLE_ADDITIONAL_COUNT = 2, LUREABLE_COUNT = 3, HUNTABLE_DISTANCE = 16, HUNTABLE_GROUPS = 2, HUNTABLE_COUNT = 4, HERDABLE_GROUPS = 3, HERDABLE_COUNT = 3, HERDABLE_STARTING_COUNT_SIX.
>
> Actor areas that are taken: 7000 (PLACEHOLDER_GENERIC), 1000 (FORAGE_BUSH), 11000 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1040 (HUNTABLE_SMALL_B), 1045 (HUNTABLE_B), 1300 (FELLED_TREE), 0 (STUMP), 8000 (OLD_STONE_HEAD).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 118:
```rms
<ELEVATION_GENERATION>
  create_elevation 5
  {
    enable_balanced_elevation
    base_terrain SPAWN_TERRAIN

    #const SPAWN_ELEVATION_TILES 768
    #const SPAWN_ELEVATION_CLUMPS 48

    number_of_tiles (SPAWN_ELEVATION_TILES * MAPSCALE_AREA)
    number_of_clumps (SPAWN_ELEVATION_CLUMPS * MAPSCALE_AREA)
  }
```

---

[Next page](grow_v1_27.md)
