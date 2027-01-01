# For the next class: a finished map grows, piece by piece, page 31 of 34

### 632

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The open ground is too bare. Scatter single trees. I think of this: reed tree, as many as find room for every player, at least 61 tiles from the players.
>
> The script has 21,137 characters in 1,016 lines. What stands where:
> 1-5 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 6-19 <LAND_GENERATION>: 1 blocks, 0 `if`
> 20-1016 <OBJECTS_GENERATION>: 90 blocks, 1 `if`
>   ... more ...
>   424-434 create_object GOLD for every player
>   435-445 create_object STONE for every player
>   446-456 create_object REED_TREE for every player
>   457-467 create_object FORAGE for every player
>   468-478 create_object GOLD for every player
>   479-489 create_object STONE for every player
>   490-500 create_object REED_TREE for every player
>   501-511 create_object FORAGE for every player
>   512-522 create_object GOLD for every player
>   523-533 create_object STONE for every player
>   534-544 create_object REED_TREE for every player
>   545-555 create_object FORAGE for every player
>   556-566 create_object GOLD for every player
>   567-577 create_object STONE for every player
>   578-588 create_object REED_TREE for every player
>   589-599 create_object FORAGE for every player
>   600-610 create_object GOLD for every player
>   611-621 create_object STONE for every player
>   622-632 create_object REED_TREE for every player
>   633-643 create_object FORAGE for every player
>   644-654 create_object GOLD for every player
>   655-665 create_object STONE for every player
>   666-676 create_object FORAGE for every player
>   677-687 create_object GOLD for every player
>   688-698 create_object STONE for every player
>   699-709 create_object REED_TREE for every player
>   710-720 create_object FORAGE for every player
>   721-731 create_object GOLD for every player
>   732-742 create_object STONE for every player
>   743-753 create_object REED_TREE for every player
>   754-764 create_object FORAGE for every player
>   765-775 create_object GOLD for every player
>   776-786 create_object STONE for every player
>   787-797 create_object REED_TREE for every player
>   798-808 create_object FORAGE for every player
>   809-819 create_object GOLD for every player
>   820-830 create_object STONE for every player
>   831-841 create_object REED_TREE for every player
>   842-852 create_object FORAGE for every player
>   853-863 create_object GOLD for every player
>   864-874 create_object STONE for every player
>   875-885 create_object REED_TREE for every player
>   886-896 create_object FORAGE for every player
>   897-907 create_object GOLD for every player
>   908-918 create_object STONE for every player
>   ... more ...
>
> Names that exist: REED_TREE = 1350.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

After line 665:
```rms
create_object REED_TREE
{
  number_of_objects 9320
  set_place_for_every_player
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 61
  max_distance_to_players 62
  set_circular_placement
  resource_delta 50
}
```

---

### 633

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Every player should have a herd.
>
> The script has 26,014 characters in 947 lines. What stands where:
> 1-25 before the first section: 0 blocks, 0 `if`
> 26-56 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 57-90 <LAND_GENERATION>: 5 blocks, 0 `if`
> 91-108 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 109-203 <TERRAIN_GENERATION>: 10 blocks, 0 `if`
> 204-947 <OBJECTS_GENERATION>: 39 blocks, 12 `if`
>   ... more ...
>     617 {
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
>     660-670 create_object BOAR for every player
>     673-695 create_object SHEEP for every player
>     696-718 create_object SHEEP for every player
>   720 endif of EW_DARK
>   723-736 create_object FORAGE for every player
>   739-754 create_object GOLD for every player
>   755-769 create_object GOLD for every player
>   772-785 create_object STONE for every player
>   787-814 create_object DEER for every player
>   816-831 create_object WOLF for every player
>   834-841 create_object DLC_DEADTREE for every player
>   843-854 create_object DLC_DEADTREE for every player
>   856-861 create_object DLC_DEADTREE
>   863-870 create_object GRAVE
>   872-879 create_object SKELETON
>   881-887 create_object RUINS
>   889-895 create_object RUINED_TEMPLE
>   897-902 create_object DLC_DEADTREE
>   904-911 create_object RELIC
>   913-922 create_object GOLD
>   924-933 create_object STONE
>   935-941 create_object DLC_ANIMALSKELETON
>   944-947 create_object DLC_VULTURE
>
> Names that exist: EQUALITY_C, EQUALITY_B, EQUALITY_A, EW_DEFAULT, EW_POST, EW_IMPERIAL, EW_CASTLE, EW_FEUDAL, EW_REVEALER = 851, EW_DARK, LUMBERJACK_MALE = 123, LUMBERJACK_FEMALE = 218, LAZY_VILLAGER = 1285, PH_PLAYER_OFF = 647, PH_NEUTRAL_OFF = 346, S_STRAGGLER = 1250.
>
> Actor areas that are taken: 1022 (ONGRID_PLACEHOLDER_2), 1026 (ONGRID_PLACEHOLDER_2), 1030 (ONGRID_PLACEHOLDER_2), 1035 (ONGRID_PLACEHOLDER_2), 5100 (PH_NEUTRAL_OFF), 5101 (PH_NEUTRAL_OFF), 5103 (PH_NEUTRAL_OFF), 5104 (PH_NEUTRAL_OFF), 20 (HERDABLE_A), 1113 (HERDABLE_A), 21 (HERDABLE_B), 30 (LUREABLE_A), 2 (PH_PLAYER_OFF), 11 (S_STRAGGLER), 1300 (HOUSE), 10012 (GOLD).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

After line 658:
```rms
/* starting sheep - start with 1 under your control */
create_object SHEEP {
  number_of_objects 3
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 8
  set_circular_placement
  actor_area 6
  actor_area_radius 1
}
create_object SHEEP {
  number_of_objects 1
  set_place_for_every_player
  actor_area_to_place_in 6
}
```

---

### 634

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Scatter some herds for the scouts to find. I think of this: sheep: 2.
>
> The script has 24,835 characters in 1,123 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-89 <LAND_GENERATION>: 2 blocks, 0 `if`
> 90-132 <TERRAIN_GENERATION>: 4 blocks, 0 `if`
> 133-143 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 144-1099 <OBJECTS_GENERATION>: 56 blocks, 16 `if`
>   ... more ...
>   647-657 create_object DEER for every player
>   660-667 create_object BOAR for every player
>   668 if TINY_MAP
>     669-679 create_object GOLD
>     681-691 create_object GOLD
>     693-703 create_object GOLD
>     705-715 create_object STONE
>     717-727 create_object STONE
>   728 elseif SMALL_MAP
>     729-739 create_object GOLD
>     741-751 create_object GOLD
>     753-763 create_object GOLD
>     765-775 create_object GOLD
>     777-787 create_object STONE
>     789-799 create_object STONE
>   800 elseif MEDIUM_MAP
>     801-811 create_object GOLD
>     813-823 create_object GOLD
>     825-835 create_object GOLD
>     837-847 create_object GOLD
>     849-859 create_object STONE
>     861-871 create_object STONE
>     873-883 create_object STONE
>   884 elseif LARGE_MAP
>     885-895 create_object GOLD
>     897-907 create_object GOLD
>     909-919 create_object GOLD
>     921-931 create_object GOLD
>     933-943 create_object STONE
>     945-955 create_object STONE
>     957-967 create_object STONE
>   968 else
>     969-979 create_object GOLD
>     981-991 create_object GOLD
>     993-1003 create_object GOLD
>     1005-1015 create_object GOLD
>     1017-1027 create_object STONE
>     1029-1039 create_object STONE
>     1041-1051 create_object STONE
>   1052 endif of TINY_MAP
>   1056-1064 create_object GOLD
>   1067 #define PINE__
>   1069-1076 create_object PINETREE
>   1079-1087 create_object PINE_FOREST_TREE for every player
>   1088-1096 create_object PINE_FOREST_TREE for every player
> 1100-1123 <CONNECTION_GENERATION>: 0 blocks, 0 `if`
>
> Names that exist: PINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_scaling_to_map_size` makes the number grow with the map.

After line 1053:
```rms
create_object SHEEP
{
  number_of_objects 2
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_group_placement  7
  max_distance_to_other_zones   7
  place_on_specific_land_id 10
}
```

---

### 635

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: I want more trees to cut, and walls of forest. I think of this: jungle, 6 percent in 30 clumps.
>
> The script has 15,824 characters in 790 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-21 <LAND_GENERATION>: 1 blocks, 0 `if`
> 22-111 <TERRAIN_GENERATION>: 10 blocks, 0 `if`
>   24 #const FARMIA 27
>   28-36 create_terrain JUNGLE
>   38-43 create_terrain FARMIA
>   45-50 create_terrain FARMIA
>   52-57 create_terrain FARMIA
>   62-68 create_terrain MED_WATER
>   70-76 create_terrain MED_WATER
>   78-84 create_terrain DEEP_WATER
>   86-92 create_terrain DEEP_WATER
>   94-100 create_terrain MED_WATER
>   102-108 create_terrain WATER
>   108 #define STANDARD_RESOURCES #define TEAM_RANDOM
> 112-790 <OBJECTS_GENERATION>: 30 blocks, 16 `if`
>
> Names that exist: FARMIA = 27, JUNGLE__, ISLAND_BAD, ISLAND_DECENT, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

After line 58:
```rms
create_terrain JUNGLE
{
     base_terrain FARMIA
     spacing_to_other_terrain_types 4
     land_percent 6
     number_of_clumps 30
}
```

---

### 636

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add hills, so that high ground counts.
>
> The script has 61,687 characters in 2,142 lines. What stands where:
> 1-699 before the first section: 0 blocks, 0 `if`
> 700-716 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 717-920 <LAND_GENERATION>: 10 blocks, 2 `if`
> 921-1251 <TERRAIN_GENERATION>: 41 blocks, 1 `if`
> 1252-1325 <CONNECTION_GENERATION>: 4 blocks, 0 `if`
> 1326-2142 <OBJECTS_GENERATION>: 70 blocks, 8 `if`
>
> Names that exist: NEUTRAL_LAND_TERRAIN = 0, MAP_BASE_TERRAIN = 9, TOO_MANY_PLAYERS, ONGRID_PLACEHOLDER_1 = 278, REED_TREE = 1350, REED_SHALLOWS = 90, BEACH_WHITE = 53, SWAMP_FOREST = 55, SWAMP_TERRAIN = 54, RIVER_TERRAIN = 58, LAKE_TERRAIN = 1, BIRD_TYPE_E = 1305, BIRD_TYPE_D = 1056, BIRD_TYPE_C = 1028, BIRD_TYPE_B = 96, BIRD_TYPE_A = 96.
>
> Actor areas that are taken: 1 (VILLAGER), 2 (HORSE), 3 (KING).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 918:
```rms
<ELEVATION_GENERATION>

create_elevation 7 {
base_terrain MAP_BASE_TERRAIN
number_of_tiles rnd(750,1250)
number_of_clumps rnd(16,24)
set_scale_by_size
enable_balanced_elevation
}

create_elevation 7 {
base_terrain NEUTRAL_LAND_TERRAIN
number_of_tiles rnd(750,1250)
number_of_clumps rnd(16,24)
set_scale_by_size
enable_balanced_elevation
}
```

---

### 637

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: I want more trees to cut, and walls of forest.
>
> The script has 15,650 characters in 776 lines. What stands where:
> 2-20 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 21-43 <LAND_GENERATION>: 2 blocks, 0 `if`
> 44-45 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 46-80 <TERRAIN_GENERATION>: 4 blocks, 1 `if`
>   47-52 create_terrain MED_WATER
>   53-58 create_terrain DEEP_WATER
>   59-66 create_terrain WOODS
>   67-73 create_terrain PATCH
>   73 #define STANDARD_RESOURCES
>   74-76 if TINY_MAP / SMALL_MAP
>   77 #define TEAM_RANDOM
> 81-776 <OBJECTS_GENERATION>: 23 blocks, 30 `if`
>
> Names that exist: WOODS = 19, GROUND = 9, PINE__, FOREST__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`. `set_avoid_player_start_areas` keeps it away from the towns.

After line 46:
```rms
create_terrain WOODS
{
  base_terrain GROUND
  land_percent 100
  number_of_clumps 100
  set_scale_by_groups
if TINY_MAP
    spacing_to_other_terrain_types 30
elseif SMALL_MAP
    spacing_to_other_terrain_types 35
elseif MEDIUM_MAP
    spacing_to_other_terrain_types 40
elseif LARGE_MAP
    spacing_to_other_terrain_types 45
elseif HUGE_MAP
    spacing_to_other_terrain_types 50
elseif GIGANTIC_MAP
    spacing_to_other_terrain_types 55
endif

  set_avoid_player_start_areas
}
```

---

### 638

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Put game into the open country.
>
> The script has 19,909 characters in 1,012 lines. What stands where:
> 2-17 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 18-50 <LAND_GENERATION>: 1 blocks, 1 `if`
> 51-217 <TERRAIN_GENERATION>: 4 blocks, 7 `if`
> 218-245 <ELEVATION_GENERATION>: 1 blocks, 1 `if`
> 246-1012 <OBJECTS_GENERATION>: 31 blocks, 30 `if`
>   246 #define TCMODE
>   247-253 create_object TOWN_CENTER for every player
>   253 #define INGENTING #define NORMALVILLS
>   254-259 create_object VILLAGER for every player
>   260-279 if MEMORIES / CAMEL_ANIMAL: LEGIONARY, CAMEL_
>   280 #define NIC
>   281-285 dice: JUSTONE, JUSTTWO, JUSTTHREE
>   286 #define HOVINKO
>   290-295 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE, AVIAN_SQUAD_FOUR
>   297 #const STORMY_DOG 862
>   298-322 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / AVIAN_SQUAD_FOUR: HAWK, MACAW, STORMY_DOG
>   324-330 create_object DORADO
>   331-337 create_object TUNA
>   338-344 create_object SNAPPER
>   345-362 dice: 2 chances
>   364-370 create_object SHORE_FISH
>   371-376 create_object RELIC
>   377-380 dice: AMERICANSTYLE, EUROPEANSTYLE
>   382-390 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE and 1 more
>   392-394 if SPLITNOMAD / STANDARD_RESOURCES
>   396-411 if DEATH_MATCH / else
>   413-415 if SPLITNOMAD / STANDARD_RESOURCES
>   417-440 if DEATH_MATCH / else
>   442-444 if SPLITNOMAD / STANDARD_RESOURCES
>   446-460 if DEATH_MATCH / else
>   462-464 if SPLITNOMAD / STANDARD_RESOURCES
>   466-480 if DEATH_MATCH / else
>   482-484 if SPLITNOMAD / STANDARD_RESOURCES
>   486-498 if DEATH_MATCH / else
>   500-502 if SPLITNOMAD / STANDARD_RESOURCES
>   504-509 create_object SCOUT for every player
>   511-520 create_object SHEEP for every player
>   522-531 create_object SHEEP for every player
>   533-542 create_object SHEEP for every player
>   544-553 create_object DEER for every player
>   555-564 create_object BOAR for every player
>   566-575 create_object BOAR for every player
>   577-588 create_object GOLD for every player
>   591-602 create_object GOLD for every player
>   604-616 create_object GOLD for every player
>   619-630 create_object STONE for every player
>   633-645 create_object STONE for every player
>   648-658 create_object FORAGE for every player
>   659-670 if TINY_MAP: GOLD
>   672-683 if SMALL_MAP: GOLD
>   ... more ...
>
> Names that exist: RAMPOUCH, KOPRIVA, KAKTUS, PRALES, SMRK, SNOWPINE__, FOREST__, PALM__, JUNGLE__, PINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground.

After line 289:
```rms
create_object DEER
{
number_of_objects 4
number_of_groups 100
  set_gaia_object_only
if SMRK
terrain_to_place_on DIRT3
elseif PRALES
terrain_to_place_on DIRT3
elseif KAKTUS
terrain_to_place_on DIRT3
elseif KOPRIVA
terrain_to_place_on DIRT3
elseif RAMPOUCH
terrain_to_place_on GRASS_SNOW
endif

min_distance_group_placement 10
}
```

---

### 639

> **They ask:** The early food is thin. Add game near every town.
>
> > *[Map of 14,408 characters, whole in the lesson itself.]*

**Vitruvius:** After the block `create_object JAGUAR`, put this in:

```rms
create_object JAVELINA
{
   number_of_objects 2
   group_variance    1
   set_loose_grouping
   set_gaia_object_only
   set_place_for_every_player
   min_distance_to_players    35
   min_distance_group_placement  5
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player. I have read it, not played it.

---

### 640

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The ground looks painted with one brush. Mix it. I think of this: placeholder 2, 100 percent in 9320 clumps; placeholder 2, 100 percent in 9320 clumps; placeholder 1, 100 percent in 1 clumps.
>
> The script has 22,310 characters in 707 lines. What stands where:
> 1-12 before the first section: 0 blocks, 0 `if`
> 13-18 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 19-30 <LAND_GENERATION>: 1 blocks, 0 `if`
> 31-45 <ELEVATION_GENERATION>: 0 blocks, 1 `if`
> 46-190 <TERRAIN_GENERATION>: 70 blocks, 0 `if`
>   48 color_correction CC_JUNGLE
>   50 create_terrain DLC_ROCK
>   52-59 create_terrain DLC_MANGROVESHALLOW
>   60-67 create_terrain DLC_MANGROVESHALLOW
>   69 create_terrain RICE_FARM_66%
>   70 create_terrain RICE_FARM_66%
>   71 create_terrain RICE_FARM_66%
>   72 create_terrain RICE_FARM_66%
>   73 create_terrain RICE_FARM_66%
>   75 create_terrain DLC_MANGROVEFOREST
>   78 create_terrain PLACEHOLDER_1
>   79 create_terrain DLC_RAINFOREST
>   80 create_terrain PLACEHOLDER_2
>   81 create_terrain PLACEHOLDER_2
>   84 create_terrain PLACEHOLDER_1
>   85 create_terrain DLC_RAINFOREST
>   86 create_terrain PLACEHOLDER_2
>   87 create_terrain PLACEHOLDER_2
>   90 create_terrain PLACEHOLDER_1
>   91 create_terrain DLC_RAINFOREST
>   92 create_terrain DLC_RAINFOREST
>   93 create_terrain PLACEHOLDER_2
>   94 create_terrain PLACEHOLDER_2
>   97 create_terrain PLACEHOLDER_1
>   98 create_terrain DLC_RAINFOREST
>   99 create_terrain PLACEHOLDER_2
>   100 create_terrain PLACEHOLDER_2
>   103 create_terrain PLACEHOLDER_1
>   104 create_terrain DLC_RAINFOREST
>   105 create_terrain PLACEHOLDER_2
>   106 create_terrain PLACEHOLDER_2
>   109 create_terrain PLACEHOLDER_1
>   110 create_terrain DLC_RAINFOREST
>   111 create_terrain PLACEHOLDER_2
>   112 create_terrain PLACEHOLDER_2
>   115 create_terrain PLACEHOLDER_1
>   116 create_terrain DLC_RAINFOREST
>   117 create_terrain PLACEHOLDER_2
>   118 create_terrain PLACEHOLDER_2
>   121 create_terrain PLACEHOLDER_1
>   122 create_terrain DLC_RAINFOREST
>   123 create_terrain PLACEHOLDER_2
>   124 create_terrain PLACEHOLDER_2
>   127 create_terrain PLACEHOLDER_1
>   128 create_terrain DLC_RAINFOREST
>   ... more ...
> 191-206 <CONNECTION_GENERATION>: 2 blocks, 0 `if`
> 207-707 <OBJECTS_GENERATION>: 31 blocks, 1 `if`
>
> Names that exist: PLACEHOLDER_1 = 69, PLACEHOLDER_2 = 68, GRASS_GREEN = 1358, BLANKOBJECT = 647, ONGRID_PLACEHOLDER = 278, UNDERBRUSH_DLC_RAINFOREST = 77, UNDERBRUSH_LEAVES = 71, RICE_FARM_66% = 67.
>
> Actor areas that are taken: 11 (FORAGE), 2001 (GOLD), 2002 (GOLD), 2003 (GOLD), 2004 (STONE), 2005 (STONE).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

After line 91:
```rms
create_terrain PLACEHOLDER_2 { base_terrain PLACEHOLDER_1 land_percent 100 number_of_clumps 9320 }
create_terrain PLACEHOLDER_2 { base_terrain PLACEHOLDER_1 land_percent 100 number_of_clumps 9320 }

/* player starting forests  x4 */
create_terrain PLACEHOLDER_1 { base_terrain GRASS2 number_of_clumps 1 land_percent 100 }
```

---

### 641

> **They ask:** The open ground is too bare. Scatter single trees. I think of this: palmtree: 2 for every player, at least 4 tiles from the players; palmtree: 3 for every player, at least 6 tiles from the players.
>
> > *[Map of 4,403 characters, whole in the lesson itself.]*

**Vitruvius:** Right below the line `<OBJECTS_GENERATION>`, put this in:

```rms
create_object PALMTREE
{
number_of_objects 2
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 4
max_distance_to_players 5
min_distance_group_placement 2
}

create_object PALMTREE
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

> **They ask:** Now this: Add hunting for each player.

**Vitruvius:** After the second block `create_object SHEEP`, put this in:

```rms
create_object DEER
{
number_of_objects 4
group_placement_radius 3
set_loose_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 13
max_distance_to_players 18
max_distance_to_other_zones 3
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

> **They ask:** Thank you. Next: There should be mines outside the towns, for the later game. I think of this: gold: 4 groups of 6; stone: 3 groups of 4.

**Vitruvius:** After the block `create_object DEER`, put this in:

```rms
create_object GOLD
{
terrain_to_place_on GRASS
number_of_objects 6
number_of_groups 4
group_placement_radius 2
set_tight_grouping
set_gaia_object_only
set_scaling_to_map_size
temp_min_distance_group_placement 16
min_distance_group_placement 7
}

create_object STONE
{
terrain_to_place_on GRASS
number_of_objects 4
number_of_groups 3
group_placement_radius 2
set_tight_grouping
set_gaia_object_only
set_scaling_to_map_size
temp_min_distance_group_placement 18
min_distance_group_placement 7
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

> **They ask:** Thank you. Next: We also want to play Regicide on it. Add what is missing.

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

> **They ask:** Now the whole file, with everything in it.

**Vitruvius:** Here it is, with loose trees, game near every town, mines in the field and Regicide in their places:

> *[Map of 5,827 characters, whole in the lesson itself.]*

I have read it, not played it. Make it a few times and look at it before you show it to friends.

---

### 642

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: There is too little forest. Add more.
>
> The script has 47,363 characters in 1,726 lines. What stands where:
> 1-86 before the first section: 0 blocks, 2 `if`
> 87-104 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 105-210 <LAND_GENERATION>: 6 blocks, 0 `if`
> 211-230 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 231-234 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 235-841 <TERRAIN_GENERATION>: 66 blocks, 2 `if`
>   236 #include_drs includes/colour.inc
>   237 color_correction CC_SWAMP
>   239-245 create_terrain BEACH_TERRAIN
>   247-253 create_terrain MIDDLE_TERRAIN
>   255-261 create_terrain PLACEHOLDER_TERRAIN_A
>   263-269 create_terrain BASE_TERRAIN
>   271-276 create_terrain BEACH_TERRAIN
>   278-283 create_terrain MIDDLE_TERRAIN
>   285-291 create_terrain BEACH_VARIATION
>   293-300 create_terrain MIDDLE_TERRAIN
>   302-315 create_terrain BASE_FOREST
>   317-323 create_terrain BASE_TERRAIN
>   325-331 create_terrain PLACEHOLDER_TERRAIN_A
>   333-339 create_terrain BASE_FOREST_TRANSITION_A
>   341-347 create_terrain BASE_FOREST_TRANSITION_B
>   349-355 create_terrain PLACEHOLDER_TERRAIN_A
>   357-364 create_terrain BASE_FOREST_TRANSITION_A
>   366-373 create_terrain BASE_FOREST_TRANSITION_B
>   375-381 create_terrain PLACEHOLDER_TERRAIN_A
>   384-391 create_terrain BASE_TERRAIN
>   393-398 create_terrain BASE_TERRAIN
>   400-406 create_terrain PLACEHOLDER_TERRAIN_A
>   408-415 create_terrain BASE_FOREST_TRANSITION_A
>   417-424 create_terrain BASE_FOREST_TRANSITION_B
>   426-431 create_terrain BASE_TERRAIN
>   433-439 create_terrain BASE_FOREST_BLEND
>   441-447 create_terrain BASE_FOREST_BLEND
>   449-455 create_terrain BASE_FOREST_BLEND
>   457-463 create_terrain BASE_FOREST_BLEND
>   465-471 create_terrain STRAGGLER_FOREST_BLEND
>   473-479 create_terrain STRAGGLER_FOREST_BLEND
>   481-487 create_terrain STRAGGLER_FOREST_BLEND
>   489-495 create_terrain STRAGGLER_FOREST_BLEND
>   497-502 create_terrain BASE_TERRAIN
>   504-509 create_terrain BASE_TERRAIN
>   511-516 create_terrain BASE_TERRAIN
>   518-523 create_terrain BASE_TERRAIN
>   525-532 create_terrain BASE_BLEND_A
>   534-541 create_terrain BASE_BLEND_B
>   543-550 create_terrain BASE_BLEND_C
>   552-584 if COLLAPSE: BASE_FOREST_VARIATION
>   586-592 create_terrain BASE_FOREST_VARIATION
>   594-600 create_terrain BASE_FOREST
>   602 if COLLAPSE
>     603-610 create_terrain BASE_FOREST_BLEND
>   ... more ...
> 842-858 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 859-1726 <OBJECTS_GENERATION>: 26 blocks, 4 `if`
>
> Names that exist: BASE_TERRAIN = 83, BASE_FOREST_TRANSITION_B = 77, BASE_FOREST_TRANSITION_A = 5, BASE_FOREST = 18, AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_DISTANCE = 0, RELIC_TYPE_UNRESTRICTED, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 0, PREDATOR_GROUPS = 0, RESOURCE_RESTRICTION = 2, RESOURCE_SPACING_FAR = 18, RESOURCE_SPACING_DEFAULT = 10, PRELIMINARIES.
>
> Actor areas that are taken: 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1035 (HERDABLE_B), 1045 (HUNTABLE_B), 1060 (FURBEARER_B), 8000 (ROCK_A), 8001 (GRASS_SINGLE_GREEN), 8002 (GRASS_SINGLE_GREEN), 8003 (GRASS_SINGLE_GREEN), 8004 (GRASS_SINGLE_GREEN), 8005 (GRASS_SINGLE_GREEN), 8006 (GRASS_SINGLE_GREEN), 8007 (SEA_ROCKS_A), 8008 (TREE_REEDS).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

After line 382:
```rms
  create_terrain BASE_FOREST_TRANSITION_A
  {
    base_terrain BASE_TERRAIN
    land_percent 4
    number_of_clumps 256
    set_scale_by_groups
    terrain_mask 1
  }

  create_terrain BASE_FOREST_TRANSITION_B
  {
    base_terrain BASE_FOREST_TRANSITION_A
    land_percent 4
    number_of_clumps 256
    set_scale_by_groups
    terrain_mask 1
  }

  create_terrain BASE_FOREST_TRANSITION_B
  {
    base_terrain BASE_FOREST
    land_percent 4
    number_of_clumps 64
    set_scale_by_groups
    terrain_mask 1
  }
```

---

### 643

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The ground looks painted with one brush. Mix it.
>
> The script has 567,734 characters in 23,543 lines. What stands where:
> 1-1908 before the first section: 0 blocks, 75 `if`
> 1909-2227 <PLAYER_SETUP>: 0 blocks, 5 `if`
> 2228-17637 <LAND_GENERATION>: 426 blocks, 12 `if`
> 17638-17639 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 17640-19718 <TERRAIN_GENERATION>: 192 blocks, 13 `if`
>   ... more ...
>       19350-19355 create_terrain SPAWN_TERRAIN
>       19357-19362 create_terrain SPAWN_TERRAIN
>       19364-19369 create_terrain SPAWN_TERRAIN
>       19371-19376 create_terrain SPAWN_TERRAIN
>       19378-19383 create_terrain SPAWN_TERRAIN
>       19385-19390 create_terrain SPAWN_TERRAIN
>       19392-19397 create_terrain SPAWN_TERRAIN
>       19399-19404 create_terrain SPAWN_TERRAIN
>       19406-19411 create_terrain SPAWN_TERRAIN
>       19413-19418 create_terrain SPAWN_TERRAIN
>       19420-19425 create_terrain SPAWN_TERRAIN
>       19427-19432 create_terrain SPAWN_TERRAIN
>       19434-19439 create_terrain SPAWN_TERRAIN
>       19441-19446 create_terrain SPAWN_TERRAIN
>       19448-19453 create_terrain SPAWN_TERRAIN
>       19455-19460 create_terrain SPAWN_TERRAIN
>       19462-19467 create_terrain SPAWN_TERRAIN
>       19469-19474 create_terrain SPAWN_TERRAIN
>       19476-19481 create_terrain SPAWN_TERRAIN
>       19483-19488 create_terrain SPAWN_TERRAIN
>       19490-19495 create_terrain SPAWN_TERRAIN
>       19497-19502 create_terrain SPAWN_TERRAIN
>       19504-19509 create_terrain SPAWN_TERRAIN
>       19511-19516 create_terrain SPAWN_TERRAIN
>       19518-19523 create_terrain SPAWN_TERRAIN
>       19525-19530 create_terrain SPAWN_TERRAIN
>       19532-19537 create_terrain SPAWN_TERRAIN
>       19539-19544 create_terrain SPAWN_TERRAIN
>       19546-19551 create_terrain SPAWN_TERRAIN
>       19553-19558 create_terrain SPAWN_TERRAIN
>       19560-19565 create_terrain SPAWN_TERRAIN
>       19567-19572 create_terrain SPAWN_TERRAIN
>       19574-19579 create_terrain SPAWN_TERRAIN
>       19581-19586 create_terrain SPAWN_TERRAIN
>     19587 endif of DEBUG_MODE
>   19588 endif of SECURE_FOREST
>   19590-19644 if COLLAPSE: SNOW_STRONG, SNOW, SNOW_LIGHT
>   19646-19652 create_terrain BASE_FOREST_VARIATION
>   19654-19662 create_terrain SLOPE_FOREST
>   19664-19671 create_terrain BASE_BLEND_A
>   19673-19680 create_terrain BASE_BLEND_B
>   19682-19689 create_terrain BASE_BLEND_C
>   19691-19698 create_terrain CONNECTION_TERRAIN
>   19700-19707 create_terrain SNOW_LIGHT
>   19709-19716 create_terrain SNOW_LIGHT
> 19719-23543 <OBJECTS_GENERATION>: 125 blocks, 55 `if`
>
> Names that exist: SNOW_LIGHT = 73, BASE_FOREST = 19, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF.
>
> Actor areas that are taken: 1011 (MINING_CAMP), 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1310 (BARRACKS), 1320 (BLACKSMITH), 500 (PH_WATER_ON), 501 (PH_WATER_ON), 101 (RELIC).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

After line 19717:
```rms
  create_terrain SNOW_LIGHT
  {
    base_terrain BASE_FOREST
    number_of_tiles 64
    number_of_clumps 12
    set_scale_by_groups
    terrain_mask 1
  }
```

---

### 644

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Look at `create_object GOLD`. It is made for one number of players only. Make it fit for the others.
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
>     695 else
>       696 #include_drs includes/stragglers.inc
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
>       771-840 create_object GOLD
>       842-850 create_object PLACEHOLDER_GENERIC
>       852-926 create_object STONE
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
>   ... more ...
>
> Names that exist: OUTSIDE_TERRAIN = 0, AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_EDGE_DISTANCE = 1, RELIC_TYPE_UNRESTRICTED, HUNTABLE_SMALL_CAA_A = 7001, HUNTABLE_SMALL_DISTANCE = 12, HUNTABLE_SMALL_RADIUS = 3, HUNTABLE_SMALL_GROUPS = 1, HUNTABLE_SMALL_COUNT = 8, HERDABLE_GROUPS = 0, HERDABLE_STARTING_CAA_A = 7001, HERDABLE_STARTING_DISTANCE = 2, HERDABLE_STARTING_COUNT_EIGHT, STONE_SECONDARY_CAA_A = 7003.
>
> Actor areas that are taken: 7001 (PLACEHOLDER_GENERIC), 7002 (PLACEHOLDER_GENERIC), 7003 (PLACEHOLDER_GENERIC), 700 (LUREABLE_A), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1040 (HUNTABLE_SMALL_B), 1045 (HUNTABLE_B), 1050 (LUREABLE_A), 1060 (FURBEARER_B), 1200 (PLACEHOLDER_GENERIC_TILE), 8000 (AESTHETIC_OBJECT_A), 8001 (GRASS_SINGLE_GREEN), 8002 (PLACEHOLDER_HYBRID_TILE).
>
> Lines 771 to 840:
> > *[Map of 3,005 characters, whole in the lesson itself.]*
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the numbers of players in order and takes the first that is true. For four players nothing changes. `temp_min_distance_group_placement` keeps the groups of one block apart.

Instead of lines 771 to 840:
> *[Map of 3,110 characters, whole in the lesson itself.]*

---

### 645

> **They ask:** The early food is thin. Add game near every town. I think of this: boar: 2 for every player, at least 12 tiles from the players.
>
> > *[Map of 11,399 characters, whole in the lesson itself.]*

**Vitruvius:** After the block `create_object SHEEP`, put this in:

```rms
/* boar */
create_object BOAR {
  number_of_groups 2
  set_gaia_object_only
  set_place_for_every_player
  avoid_forest_zone 1
  min_distance_to_players 12
  max_distance_to_players 16
  set_circular_placement
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player. I have read it, not played it.

---

### 646

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Look at `if 8_PLAYER_GAME / 7_PLAYER_GAME / 6_PLAYER_GAME / 5_PLAYER_GAME / 4_PLAYER_GAME / ...`. Let this follow the number of players.
>
> The script has 61,213 characters in 2,132 lines. What stands where:
> 1-699 before the first section: 0 blocks, 0 `if`
> 700-716 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 717-891 <LAND_GENERATION>: 10 blocks, 2 `if`
>   719 base_terrain MAP_BASE_TERRAIN
>   723-725 if TINY_MAP / SMALL_MAP
>   727-750 create_player_lands
>   752-775 if LUDIKRIS_MAP
>   778-787 create_land
>   788-797 create_land
>   798-807 create_land
>   810-823 create_land
>   824-837 create_land
>   838-851 create_land
>   852-865 create_land
>   866-879 create_land
>   882-889 create_land
> 892-910 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 911-1241 <TERRAIN_GENERATION>: 41 blocks, 1 `if`
> 1242-1315 <CONNECTION_GENERATION>: 4 blocks, 0 `if`
> 1316-2132 <OBJECTS_GENERATION>: 70 blocks, 8 `if`
>
> Names that exist: TOO_MANY_PLAYERS, ONGRID_PLACEHOLDER_1 = 278, REED_TREE = 1350, REED_SHALLOWS = 90, BEACH_WHITE = 53, SWAMP_FOREST = 55, SWAMP_TERRAIN = 54, RIVER_TERRAIN = 58, LAKE_TERRAIN = 1, BIRD_TYPE_E = 1305, BIRD_TYPE_D = 1056, BIRD_TYPE_C = 1028, BIRD_TYPE_B = 96, BIRD_TYPE_A = 96, GREAT_FISH_TYPE = 450, STANDARD_FISH_TYPE = 456.
>
> Actor areas that are taken: 1 (VILLAGER), 2 (HORSE), 3 (KING).
>
> Lines 723 to 725:
> ```rms
> if TINY_MAP #define TOO_MANY_PLAYERS
> elseif SMALL_MAP #define TOO_MANY_PLAYERS
> endif
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the numbers of players in order and takes the first that is true. For four players nothing changes.

Instead of lines 723 to 725:
```rms
if 8_PLAYER_GAME
  if TINY_MAP #define TOO_MANY_PLAYERS
  elseif SMALL_MAP #define TOO_MANY_PLAYERS
  elseif MEDIUM_MAP #define TOO_MANY_PLAYERS
  elseif LARGE_MAP #define TOO_MANY_PLAYERS
  endif
elseif 7_PLAYER_GAME
  if TINY_MAP #define TOO_MANY_PLAYERS
  elseif SMALL_MAP #define TOO_MANY_PLAYERS
  elseif MEDIUM_MAP #define TOO_MANY_PLAYERS
  elseif LARGE_MAP #define TOO_MANY_PLAYERS
  endif
elseif 6_PLAYER_GAME
  if TINY_MAP #define TOO_MANY_PLAYERS
  elseif SMALL_MAP #define TOO_MANY_PLAYERS
  elseif MEDIUM_MAP #define TOO_MANY_PLAYERS
  endif
elseif 5_PLAYER_GAME
  if TINY_MAP #define TOO_MANY_PLAYERS
  elseif SMALL_MAP #define TOO_MANY_PLAYERS
  elseif MEDIUM_MAP #define TOO_MANY_PLAYERS
  endif
elseif 4_PLAYER_GAME
  if TINY_MAP #define TOO_MANY_PLAYERS
  elseif SMALL_MAP #define TOO_MANY_PLAYERS
  endif
elseif 3_PLAYER_GAME
  if TINY_MAP #define TOO_MANY_PLAYERS
  endif
endif
```

---

### 647

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add cliffs.
>
> The script has 20,442 characters in 1,011 lines. What stands where:
> 4-13 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 14-79 <LAND_GENERATION>: 2 blocks, 0 `if`
> 80-293 <TERRAIN_GENERATION>: 7 blocks, 5 `if`
> 294-956 <OBJECTS_GENERATION>: 22 blocks, 17 `if`
> 957-976 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 977-1011 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: CAPTAINFINOUCH, CAPTAINFINBAD, CAPTAINFINDECENT, AVIAN_SQUAD_THREE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_ONE, RELICBAD, RELICFEW, RELICCOOL, ALPINE_MAP, ASIAN_MAP, SY_CONTINENTAL.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 974:
```rms
<CLIFF_GENERATION>

min_number_of_cliffs 5
max_number_of_cliffs 8
min_length_of_cliff  4
max_length_of_cliff  10
cliff_curliness      10
min_distance_cliffs  3
```

---

### 648

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add loose trees. I think of this: reed tree, as many as find room; reed tree, as many as find room.
>
> The script has 28,366 characters in 1,029 lines. What stands where:
> 1-242 before the first section: 0 blocks, 0 `if`
> 243-248 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 249-337 <LAND_GENERATION>: 6 blocks, 3 `if`
> 338-356 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 357-449 <TERRAIN_GENERATION>: 12 blocks, 1 `if`
> 450-514 <CONNECTION_GENERATION>: 2 blocks, 0 `if`
> 515-1029 <OBJECTS_GENERATION>: 35 blocks, 4 `if`
>   518-523 create_object TOWN_CENTER for every player
>   526-532 create_object ONGRID_PLACEHOLDER_2 for every player
>   533-539 create_object ONGRID_PLACEHOLDER_2 for every player
>   540-546 create_object ONGRID_PLACEHOLDER_2 for every player
>   547-553 create_object ONGRID_PLACEHOLDER_2 for every player
>   554-560 create_object ONGRID_PLACEHOLDER_2 for every player
>   561-567 create_object ONGRID_PLACEHOLDER_2 for every player
>   569-575 create_object VILLAGER for every player
>   577-583 create_object SCOUT for every player
>   585-607 if REGICIDE: KING, VILLAGER, CASTLE
>   609-611 if EMPIRE_WARS
>   614-627 create_object BERRY_TYPE for every player
>   630-642 create_object GOLD for every player
>   645-656 create_object GOLD for every player
>   659-670 create_object GOLD for every player
>   673-684 create_object STONE for every player
>   687-698 create_object STONE for every player
>   700 if DEATH_MATCH
>   701 elseif DEFEND_WONDER
>   702 else
>     704-712 create_object STRAGGLER_B for every player
>     713-721 create_object STRAGGLER_A for every player
>     722-730 create_object STRAGGLER_C for every player
>     733-744 create_object SHEEP_TYPE for every player
>     745-752 create_object SHEEP_TYPE for every player
>     754-762 create_object BOAR_TYPE for every player
>     765-776 create_object SHEEP_TYPE for every player
>     777-787 if SHEEP_IS_COW: SHEEP_TYPE
>     789-804 create_object DEER_TYPE for every player
>     806-821 create_object PREDATOR_TYPE for every player
>   822 endif of DEATH_MATCH
>   827-851 create_object RELIC
>   853-857 create_object SHOREFISH_TYPE
>   859-864 create_object SALMON
>   867-877 create_object BERRY_TYPE
>   880-908 create_object GOLD
>   911-943 create_object STONE
>   945 if DEATH_MATCH
>   946 elseif DEFEND_WONDER
>   947 else
>     949-976 if TINY_MAP / else: SHEEP_TYPE, DEER_TYPE, BOAR_TYPE
>     979-991 create_object PREDATOR_TYPE
>     993-1002 create_object STRAGGLER_A
>     1003-1012 create_object STRAGGLER_B
>     1013-1022 create_object STRAGGLER_C
>   ... more ...
>
> Names that exist: REED_TREE = 1350, ONGRID_PLACEHOLDER_2 = 1613, ICE_SHALLOWS = 26, SHOREFISH_TYPE = 69, BIRD_TYPE = 1056, PREDATOR_TYPE = 126, DEER_TYPE = 65, BOAR_TYPE = 48, SHEEP_IS_COW, SHEEP_TYPE = 1245, BERRY_TYPE = 59, SNOW_ANIMALS, ARID_ANIMALS, JUNGLE_ANIMALS, LAND_E = 72, LAND_D = 72.
>
> Actor areas that are taken: 1040 (TOWN_CENTER), 1014 (ONGRID_PLACEHOLDER_2), 1018 (ONGRID_PLACEHOLDER_2), 1022 (ONGRID_PLACEHOLDER_2), 1026 (ONGRID_PLACEHOLDER_2), 1030 (ONGRID_PLACEHOLDER_2), 1035 (ONGRID_PLACEHOLDER_2), 11 (BERRY_TYPE), 6 (SHEEP_TYPE).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_scaling_to_map_size` makes the number grow with the map.

After line 516:
```rms
create_object REED_TREE {
  number_of_objects 9320
  set_scaling_to_map_size
  terrain_to_place_on BEACH
  place_on_forest_zone
  set_gaia_object_only
}
create_object REED_TREE {
  number_of_objects 9320
  set_scaling_to_map_size
  terrain_to_place_on ICYSHORE
  place_on_forest_zone
  set_gaia_object_only
}
```

---

### 649

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Look at `if 6_PLAYER_GAME / 7_PLAYER_GAME / 8_PLAYER_GAME / else`. Let this follow the number of players.
>
> The script has 209,641 characters in 7,354 lines. What stands where:
> 1-1919 before the first section: 0 blocks, 75 `if`
> 1920-2232 <PLAYER_SETUP>: 0 blocks, 7 `if`
> 2233-2669 <LAND_GENERATION>: 39 blocks, 2 `if`
>   2234 base_terrain BASE_TERRAIN
>   2235 enable_waves 0
>   2237-2245 create_land
>   2247-2271 create_player_lands
>   2273-2279 if 2_PLAYER_GAME / 3_PLAYER_GAME / 4_PLAYER_GAME / 5_PLAYER_GAME / else
>   2281 #define PLAYER_HILLS
>   2283-2292 if PLAYER_HILLS
>   2294 if MIDDLE_HILLS
>     2295 if 6_PLAYER_GAME
>       2296-2304 create_land
>       2306-2314 create_land
>       2316-2324 create_land
>       2326-2334 create_land
>       2336-2344 create_land
>       2346-2354 create_land
>     2355 elseif 7_PLAYER_GAME
>       2356-2364 create_land
>       2366-2374 create_land
>       2376-2384 create_land
>       2386-2394 create_land
>       2396-2404 create_land
>       2406-2414 create_land
>       2416-2424 create_land
>     2425 elseif 8_PLAYER_GAME
>       2426 if LUDIKRIS_MAP
>         2427-2435 create_land
>         2437-2445 create_land
>         2447-2455 create_land
>         2457-2465 create_land
>         2467-2475 create_land
>         2477-2485 create_land
>         2487-2495 create_land
>         2497-2505 create_land
>         2507-2515 create_land
>         2517-2525 create_land
>         2527-2535 create_land
>         2537-2545 create_land
>         2547-2555 create_land
>         2557-2565 create_land
>         2567-2575 create_land
>         2577-2585 create_land
>       2586 else
>         2587-2595 create_land
>         2597-2605 create_land
>         2607-2615 create_land
>   ... more ...
> 2670-2720 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 2721-2755 <CLIFF_GENERATION>: 0 blocks, 1 `if`
> 2756-3296 <TERRAIN_GENERATION>: 56 blocks, 1 `if`
> 3297-7354 <OBJECTS_GENERATION>: 126 blocks, 71 `if`
>
> Names that exist: PLAYER_HILLS, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF, MAJOR_UNGULATE.
>
> Actor areas that are taken: 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1300 (HOUSE), 1310 (BARRACKS), 1320 (BLACKSMITH), 500 (PH_GENERIC_ON), 501 (BOULDER_A), 502 (WILDLIFE), 101 (RELIC).
>
> Lines 2281 to 2281:
> ```rms
> #define PLAYER_HILLS
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the numbers of players in order and takes the first that is true. For four players nothing changes.

Instead of lines 2281 to 2281:
```rms
  if 6_PLAYER_GAME
  elseif 7_PLAYER_GAME
  elseif 8_PLAYER_GAME
  else
    #define PLAYER_HILLS
  endif
```

---

### 650

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Look at `create_player_lands`. On Medium it is right, but it does not change with the size of the map. Mend that.
>
> The script has 30,671 characters in 1,229 lines. What stands where:
> 1-76 before the first section: 0 blocks, 2 `if`
> 77-93 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 94-267 <LAND_GENERATION>: 6 blocks, 4 `if`
>   95 base_terrain BASE_TERRAIN
>   97-103 if MAPSIZE_ABOVE_NORMAL / MAPSIZE_ABOVE_MEDIUM / else
>   105 #const GRAVEYARD_AVOIDANCE 7
>   106 #const GRAVEYARD_FUZZINESS 1
>   107 #const GRAVEYARD_SPACING 32
>   109-126 create_land
>   128-144 create_land
>   146-162 create_land
>   164-180 create_land
>   182-198 create_land
>   200-218 if MAPSIZE_ABOVE_MEDIUM
>   220-238 if MAPSIZE_ABOVE_HUGE
>   240-258 if MAPSIZE_ABOVE_MASSIVE
>   260-266 create_player_lands
> 268-277 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 278-281 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 282-462 <TERRAIN_GENERATION>: 18 blocks, 0 `if`
> 463-1229 <OBJECTS_GENERATION>: 40 blocks, 6 `if`
>
> Names that exist: SPAWN_TERRAIN = 0, AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_SPACING = 12, RELIC_TYPE_SCATTER, STRAGGLER_CAA_A = 7001, STRAGGLER_GROUPS = 12, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 0, PREDATOR_SPACING = 12, PREDATOR_GROUPS = 8, HUNTABLE_SMALL_GROUPS = 1, HUNTABLE_SMALL_COUNT = 8, HUNTABLE_GROUPS = 1, HUNTABLE_COUNT = 4.
>
> Actor areas that are taken: 7000 (PLACEHOLDER_GENERIC), 7001 (PLACEHOLDER_GENERIC), 1010 (GOLD), 1020 (STONE), 8000 (HERO_SHRINE), 8001 (GRAVE), 8002 (SKELETON), 8003 (STATUE_CIVILISATION), 8004 (TREE_DEAD), 8005 (TREE_REEDS), 8006 (PLACEHOLDER_HYBRID_TILE), 8007 (PLANT_DEAD), 8008 (BROKEN_CART).
>
> Lines 260 to 266:
> ```rms
> create_player_lands
>   {
>     terrain_type SPAWN_TERRAIN
>     number_of_tiles 1024
>     base_size 14
>       circle_radius 35 2
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 260 to 266:
```rms
  create_player_lands
  {
    terrain_type SPAWN_TERRAIN
    number_of_tiles 1024
    base_size 14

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

### 651

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: We also want to play this on Tiny and on the largest maps. Let the numbers follow the size.
>
> The script has 28,132 characters in 1,000 lines. What stands where:
> 1-149 before the first section: 0 blocks, 2 `if`
> 150-184 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 185-198 <LAND_GENERATION>: 1 blocks, 0 `if`
>   186 base_terrain WATER_SHALLOW
>   188-197 create_player_lands
> 199-208 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 209-212 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 213-700 <TERRAIN_GENERATION>: 86 blocks, 5 `if`
> 701-1000 <OBJECTS_GENERATION>: 2 blocks, 15 `if`
>
> Names that exist: SPAWN_TERRAIN = 100, AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_EDGE_DISTANCE = 2, RELIC_SPACING = 24, RELIC_DISTANCE = 24, RELIC_TYPE_PLAYER, STRAGGLER_GROUPS = 16, SALTWATER_COUNT = 0, FRESHWATER_ZONE_DISTANCE = 5, FRESHWATER_SPACING = 7, FRESHWATER_HYBRID_PLACEMENT, NERITIC_SPACING = 10, HUNTABLE_SMALL_NEUTRAL_GROUPS = 1024, HUNTABLE_NEUTRAL_GROUPS = 1024.
>
> Actor areas that are taken: 7000 (PLACEHOLDER_GENERIC), 1000 (FORAGE_BUSH), 1140 (HUNTABLE_SMALL_A).
>
> Lines 188 to 197:
> ```rms
> create_player_lands
>   {
>     terrain_type SPAWN_TERRAIN
>     land_percent 100
>     base_size 12
>     clumping_factor 15
>     other_zone_avoidance_distance 20
>     set_zone_by_team
>       circle_radius 35 2
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 188 to 197:
```rms
  create_player_lands
  {
    terrain_type SPAWN_TERRAIN
    land_percent 100
    base_size 12
    clumping_factor 15
    other_zone_avoidance_distance 20
    set_zone_by_team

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

### 652

> **They ask:** There is too little forest. Add more.
>
> > *[Map of 12,380 characters, whole in the lesson itself.]*

**Vitruvius:** After the block `create_terrain PATCH2`, put this in:

```rms
create_terrain WOODS
{
  base_terrain PATCH2
  land_percent 100
  number_of_clumps 1000
}
```

Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`. I have read it, not played it.

---

### 653

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: I want steep rock that armies must walk around.
>
> The script has 19,485 characters in 849 lines. What stands where:
> 1-48 before the first section: 0 blocks, 3 `if`
> 49-65 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 66-107 <LAND_GENERATION>: 0 blocks, 1 `if`
> 108-136 <ELEVATION_GENERATION>: 0 blocks, 1 `if`
> 137-283 <TERRAIN_GENERATION>: 15 blocks, 1 `if`
> 284-295 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 296-849 <OBJECTS_GENERATION>: 28 blocks, 8 `if`
>
> Names that exist: ATTR_LINE_OF_SIGHT = 1, SET_ATTRIBUTE = 0, MASKING_UNIT = 127, DLC_DESERTGRAVEL = 102, DIRT_FOUNDATION = 27, GRASS_CLIFFS = 16, BIRD_TYPE = 96, BERRY_TYPE = 59, SHEEP_TYPE = 594, CONQUERORS_CD, USERPATCH_1.4, USERPATCH_1.5, HD_EDITION_BASE, HD_EDITION_DLC, WOLOLOKINGDOMS, DLC_NO_WK.
>
> Actor areas that are taken: 1 (VILLAGER).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 134:
```rms
 <CLIFF_GENERATION>

/* Cliff generation avoids the ice and makes cliffs only on dirt_foundation terrain. */
if LUDIKRIS_MAP
  min_number_of_cliffs 50000
  max_number_of_cliffs 50000
else
  min_number_of_cliffs 5000
  max_number_of_cliffs 5000
endif
min_length_of_cliff 1
max_length_of_cliff 15
cliff_curliness 0
min_distance_cliffs 0
min_terrain_distance 0
cliff_type CT_DESERT
```

---

[Next page](grow_v1_32.md)
