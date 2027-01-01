# For the next class: small wishes about a real map, number by number, page 12 of 30

### 238

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Every player should have 3 stone piles here, not 2.
>
> The script has 6,660 characters in 380 lines. What stands where:
> 4-8 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 9-27 <LAND_GENERATION>: 1 blocks, 0 `if`
> 28-106 <TERRAIN_GENERATION>: 9 blocks, 0 `if`
> 107-380 <OBJECTS_GENERATION>: 16 blocks, 2 `if`
>   111-117 create_object TOWN_CENTER for every player
>   119-124 create_object VILLAGER for every player
>   126-132 create_object SCOUT for every player
>   133-154 if REGICIDE: VILLAGER, KING, CASTLE
>   156-161 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE, AVIAN_SQUAD_FOUR
>   163 #const STORMY_DOG 862
>   164-197 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / AVIAN_SQUAD_FOUR: HAWK, MACAW, STORMY_DOG
>   201-206 create_object RELIC
>   208-217 create_object SHEEP for every player
>   219-228 create_object SHEEP for every player
>   230-239 create_object DEER for every player
>   243-255 create_object GOLD for every player
>   259-269 create_object GOLD
>   273-285 create_object STONE for every player
>   289-317 create_object STONE
>   319-328 create_object OAKTREE for every player
>   329-332 dice: CAPTAINFINDECENT, CAPTAINFINBAD
>   334-346 create_object DORADO
>   347-359 create_object TUNA
>   360-372 create_object SNAPPER
>   374-380 create_object SHORE_FISH
>
> Names that exist: CAPTAINFINBAD, CAPTAINFINDECENT, STORMY_DOG = 862, AVIAN_SQUAD_FOUR, AVIAN_SQUAD_THREE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_ONE, WSVG_MEATBALLS.
>
> Lines 273 to 285:
> ```rms
> create_object STONE
> {
>   number_of_groups 1
>   number_of_objects 2
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 8
>   min_distance_group_placement 1
> max_distance_to_other_zones 1
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_objects` was 2 and is now 3. `set_place_for_every_player` gives it to all alike, so the game stays fair.

Instead of lines 273 to 285:
```rms
create_object STONE
{
  number_of_groups 1
  number_of_objects 3
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
  min_distance_group_placement 1
max_distance_to_other_zones 1
}
```

---

### 239

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Every player should have 5 deer here, not 4.
>
> The script has 18,463 characters in 1,034 lines. What stands where:
> 38-47 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 48-52 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 53-127 <LAND_GENERATION>: 3 blocks, 1 `if`
> 128-384 <TERRAIN_GENERATION>: 2 blocks, 28 `if`
> 385-1033 <OBJECTS_GENERATION>: 34 blocks, 5 `if`
>   386-392 create_object TOWN_CENTER for every player
>   394-399 create_object VILLAGER for every player
>   401-407 create_object SCOUT for every player
>   408-430 if REGICIDE: VILLAGER, KING, CASTLE
>   432-436 dice: RELICCOOL, RELICFEW, RELICBAD
>   438-468 create_object RELIC
>   469-474 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE, WHAT_IS_THAT
>   476-525 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / WHAT_IS_THAT: HAWK, MACAW, STORMY_DOG
>   527-534 create_object BOAR for every player
>   535-547 if DEATH_MATCH / else
>   551-584 create_object FORAGE for every player
>   585-596 if DEATH_MATCH / else
>   600-624 create_object GOLD for every player
>   628-652 create_object GOLD for every player
>   654-678 create_object GOLD for every player
>   679-690 if DEATH_MATCH / else
>   694-718 create_object STONE for every player
>   722-745 create_object STONE for every player
>   749-757 create_object WOLF for every player
>   759-769 create_object WOLF
>   771-782 create_object FORAGE for every player
>   784-791 create_object BOAR for every player
>   793-801 create_object BOAR for every player
>   803-818 create_object STONE for every player
>   822-833 create_object GOLD for every player
>   837-848 create_object GOLD for every player
>   850-866 create_object STONE for every player
>   868-877 create_object SHEEP for every player
>   879-894 create_object SHEEP for every player
>   896-906 create_object DEER for every player
>   908-916 create_object OAKTREE for every player
>   917-925 create_object PINETREE for every player
>   927-935 create_object WOLF for every player
>   937-947 create_object WOLF
>   951-966 create_object GOLD
>   968-983 create_object STONE
>   985-998 create_object OAKTREE
>   1000-1006 create_object PINETREE
>   1009-1013 create_object HAWK
>   1017-1024 create_object SNAPPER
>   1026-1032 create_object SHORE_FISH
> 1034-1034 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
>
> Names that exist: RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONELIKESHIT, RANOUTOFGOLDDAMMIT, GOLDALMOSTGONE, GOLDTOOLITTLE, GOLDNOTSOGOOD, GOLDGOOD, GOLDENOUGH, GOLDLIKESHIT, APPLESTERRIBLE, APPLESBAD.
>
> Lines 896 to 906:
> ```rms
> create_object DEER
> {
>   number_of_objects        4
>   group_placement_radius      3
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players      18
>   max_distance_to_players      24
>   min_distance_group_placement  9
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_objects` was 4 and is now 5. `set_place_for_every_player` gives it to all alike, so the game stays fair.

Instead of lines 896 to 906:
```rms
create_object DEER
{
  number_of_objects        5
  group_placement_radius      3
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      18
  max_distance_to_players      24
  min_distance_group_placement  9
}
```

---

### 240

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The hills should rise at most 5 steps, not 2.
>
> The script has 12,440 characters in 606 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-30 <LAND_GENERATION>: 2 blocks, 0 `if`
> 31-39 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>   32-38 create_elevation 2
> 40-82 <TERRAIN_GENERATION>: 5 blocks, 0 `if`
> 83-597 <OBJECTS_GENERATION>: 26 blocks, 16 `if`
> 598-606 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: PALM__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 32 to 38:
> ```rms
> create_elevation 2
> {
>   base_terrain DIRT
>   number_of_tiles 1250
>   number_of_clumps 24
>   set_scale_by_groups
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The number behind `create_elevation` is the greatest height. It was 2 and is now 5. Hills on little ground cannot rise so high, so a few stay lower.

Instead of lines 32 to 38:
```rms
create_elevation 5
{
  base_terrain DIRT
  number_of_tiles 1250
  number_of_clumps 24
  set_scale_by_groups
}
```

---

### 241

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: On large maps there is too little gold for everyone. On large maps there is too little stone for everyone.
>
> The script has 13,945 characters in 691 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-50 <LAND_GENERATION>: 3 blocks, 0 `if`
> 51-53 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 54-176 <TERRAIN_GENERATION>: 16 blocks, 1 `if`
> 177-691 <OBJECTS_GENERATION>: 26 blocks, 16 `if`
>   ... more ...
>   218-223 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE, AVIAN_SQUAD_FOUR
>   225 #const STORMY_DOG 862
>   226-250 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / AVIAN_SQUAD_FOUR: HAWK, MACAW, STORMY_DOG
>   252-258 create_object DORADO
>   259-265 create_object TUNA
>   266-272 create_object SNAPPER
>   273-290 dice: 2 chances
>   292-298 create_object SHORE_FISH
>   299-304 create_object RELIC
>   305-308 dice: AMERICANSTYLE, EUROPEANSTYLE
>   310-318 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE and 1 more
>   320-322 if SPLITNOMAD / STANDARD_RESOURCES
>   324-339 if DEATH_MATCH / else
>   341-343 if SPLITNOMAD / STANDARD_RESOURCES
>   345-368 if DEATH_MATCH / else
>   370-372 if SPLITNOMAD / STANDARD_RESOURCES
>   374-388 if DEATH_MATCH / else
>   390-392 if SPLITNOMAD / STANDARD_RESOURCES
>   394-408 if DEATH_MATCH / else
>   410-412 if SPLITNOMAD / STANDARD_RESOURCES
>   414-426 if DEATH_MATCH / else
>   428-430 if SPLITNOMAD / STANDARD_RESOURCES
>   432-437 create_object SCOUT for every player
>   439-448 create_object SHEEP for every player
>   450-459 create_object SHEEP for every player
>   461-470 create_object SHEEP for every player
>   471-480 create_object DEER for every player
>   482-491 create_object BOAR for every player
>   493-502 create_object BOAR for every player
>   504-515 create_object GOLD for every player
>   518-529 create_object GOLD for every player
>   531-543 create_object GOLD for every player
>   545-556 create_object STONE for every player
>   559-571 create_object STONE for every player
>   573-583 create_object FORAGE for every player
>   584-596 if LARGE_MAP: FORAGE
>   598-610 if HUGE_MAP: FORAGE
>   612-624 if GIGANTIC_MAP: FORAGE
>   628-638 create_object GOLD
>   640-650 create_object STONE
>   653 #define SNOWPINE__
>   655-663 create_object OAKTREE
>   665-671 create_object PINETREE
>   674-682 create_object SNOW_PINE_TREE for every player
>   683-691 create_object SNOW_PINE_TREE for every player
>
> Names that exist: SNOWPINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 628 to 638:
> ```rms
> create_object GOLD
> {
>   number_of_objects        6
>   number_of_groups    8
>   group_placement_radius      3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_group_placement  7
>   group_variance 1
> terrain_to_place_on  GRASS_SNOW
> }
> ```
>
> Lines 640 to 650:
> ```rms
> create_object STONE
> {
>   number_of_objects        5
>   number_of_groups    4
>   group_placement_radius      2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_group_placement  7
>   group_variance 1
> terrain_to_place_on  GRASS_SNOW
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_object GOLD`:** `set_scaling_to_map_size` multiplies `number_of_groups`, and the number you have now counts for a map of 100 by 100 tiles. So every larger map gets more. The number is my choice; change it as you like.
- **`create_object STONE`:** `set_scaling_to_map_size` multiplies `number_of_groups`, and the number you have now counts for a map of 100 by 100 tiles. So every larger map gets more. The number is my choice; change it as you like.

Instead of lines 628 to 638:
```rms
create_object GOLD
{
  number_of_objects        6
  number_of_groups    8
  group_placement_radius      3
  set_tight_grouping
  set_gaia_object_only
  min_distance_group_placement  7
  group_variance 1
terrain_to_place_on  GRASS_SNOW
set_scaling_to_map_size
}
```

Instead of lines 640 to 650:
```rms
create_object STONE
{
  number_of_objects        5
  number_of_groups    4
  group_placement_radius      2
  set_tight_grouping
  set_gaia_object_only
  min_distance_group_placement  7
  group_variance 1
terrain_to_place_on  GRASS_SNOW
set_scaling_to_map_size
}
```

---

### 242

> **They ask:** The berry bushes should lie 14 to 16 tiles from the town. Change the salmons from 12 to 24.
>
> > *[Map of 10,958 characters, whole in the lesson itself.]*

**Vitruvius:** - **`create_object FORAGE`:** the ring was 8 to 10 tiles and is now 14 to 16. I moved both numbers: if the least were greater than the most, nothing would be placed at all.
- **`create_object SALMON`:** `number_of_objects` was 12 and is now 24. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.

**1.** This goes out:

```rms
create_object FORAGE
{
  number_of_objects      5
  number_of_groups      1
  min_distance_to_players    8
  max_distance_to_players    10
  set_gaia_object_only
  set_place_for_every_player
  set_tight_grouping
  min_distance_group_placement    4
}
```

and this comes in:

```rms
create_object FORAGE
{
  number_of_objects      5
  number_of_groups      1
  min_distance_to_players    14
  max_distance_to_players    16
  set_gaia_object_only
  set_place_for_every_player
  set_tight_grouping
  min_distance_group_placement    4
}
```

**2.** This goes out:

```rms
create_object SALMON
{
  number_of_objects          12
  set_gaia_object_only
  min_distance_group_placement 1
  set_scaling_to_map_size
}
```

and this comes in:

```rms
create_object SALMON
{
  number_of_objects          24
  set_gaia_object_only
  min_distance_group_placement 1
  set_scaling_to_map_size
}
```

All else stays as it was. I have read it, not played it.

---

### 243

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Keep the relics 22 tiles apart.
>
> The script has 25,046 characters in 969 lines. What stands where:
> 1-5 before the first section: 0 blocks, 0 `if`
> 6-11 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 12-487 <LAND_GENERATION>: 19 blocks, 2 `if`
> 488-512 <ELEVATION_GENERATION>: 6 blocks, 0 `if`
> 513-615 <TERRAIN_GENERATION>: 45 blocks, 0 `if`
> 616-671 <CONNECTION_GENERATION>: 3 blocks, 1 `if`
> 672-969 <OBJECTS_GENERATION>: 26 blocks, 1 `if`
>   675-679 create_object DLC_DRAGONTREE
>   682-685 create_object TOWN_CENTER for every player
>   687-693 create_object VILLAGER for every player
>   695-701 create_object SCOUT for every player
>   703-711 if REGICIDE: KING
>   714-727 create_object DLC_ORANGEBUSH for every player
>   730-747 create_object GOLD for every player
>   750-767 create_object GOLD for every player
>   770-783 create_object STONE for every player
>   785-795 create_object BOAR for every player
>   797-807 create_object SHEEP for every player
>   808-820 create_object SHEEP for every player
>   822-836 create_object DLC_IBEX for every player
>   838-846 create_object DLC_DEADTREE for every player
>   850-861 create_object STONE
>   863-871 create_object STONE
>   873-883 create_object GOLD
>   885-891 create_object RELIC
>   893-903 create_object GOLD
>   905-910 create_object DLC_BEAR
>   912-918 create_object DEER
>   921-929 create_object OLIVE_TREE
>   930-938 create_object CYPRESS_TREE
>   939-947 create_object ITALIAN_PINETREE
>   949-952 create_object DLC_STORK
>   957-962 create_object DLC_BOXTURTLE
>   963-969 create_object FISH_PERCH
>
> Names that exist: ASSIGN_LAND_9, ASSIGN_LAND_1, ASSIGN_LAND_6, ASSIGN_LAND_4, ASSIGN_LAND_8, ASSIGN_LAND_2, ASSIGN_LAND_7, ASSIGN_LAND_3, ASSIGN_LAND_5, BALANCED_TEAMS, T1_DOWN, T1_UP, BEACH_BUILDABLE = 80, GRAVEL = 70.
>
> Actor areas that are taken: 14 (DLC_ORANGEBUSH), 15 (GOLD).
>
> Lines 885 to 891:
> ```rms
> create_object RELIC {
>   number_of_objects 5
>   max_distance_to_other_zones 1
>   min_distance_group_placement 1
>   temp_min_distance_group_placement 10
>   layer_to_place_on BEACH_BUILDABLE
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `temp_min_distance_group_placement` was 10 and is now 22. It keeps the relics apart from each other, and troubles nothing that is placed later.

Instead of lines 885 to 891:
```rms
create_object RELIC {
  number_of_objects 5
  max_distance_to_other_zones 1
  min_distance_group_placement 1
  temp_min_distance_group_placement 22
  layer_to_place_on BEACH_BUILDABLE
}
```

---

### 244

> **They ask:** The deer should lie 17 to 21 tiles from the town.
>
> > *[Map of 12,676 characters, whole in the lesson itself.]*

**Vitruvius:** The ring was 20 to 24 tiles and is now 17 to 21. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

This goes out:

```rms
create_object DEER
{
  number_of_objects 4
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 20
  max_distance_to_players 24
}
```

and this comes in:

```rms
create_object DEER
{
  number_of_objects 4
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 17
  max_distance_to_players 21
}
```

All else stays as it was. I have read it, not played it.

---

### 245

> **They ask:** I raised `min_distance_to_players` and now the gold is gone. What happened?

**Vitruvius:** The least is now greater than the most, and then nothing is placed, without any warning. If your block says `max_distance_to_players 12`, a least of 15 leaves no ring at all. Move both numbers together: 15 and 19, for instance.

---

### 246

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: `SPAWN_FOREST` should stand in 36 pieces, not 18.
>
> The script has 58,983 characters in 1,744 lines. What stands where:
> 1-101 before the first section: 0 blocks, 2 `if`
> 102-131 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 132-458 <LAND_GENERATION>: 3 blocks, 11 `if`
> 459-488 <ELEVATION_GENERATION>: 3 blocks, 0 `if`
> 489-492 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 493-920 <TERRAIN_GENERATION>: 118 blocks, 0 `if`
>   ... more ...
>   659 create_terrain SPAWN_TERRAIN
>   660 create_terrain SPAWN_TERRAIN
>   662-669 create_terrain THAMES_BLEND_A
>   671-677 create_terrain THAMES_BLEND_B
>   679-686 create_terrain PLACEHOLDER_TERRAIN_C
>   688-694 create_terrain BEACH_GRAVEL
>   696 create_terrain WATER_SHALLOW
>   697 create_terrain WATER_SHALLOW
>   698 create_terrain WATER_SHALLOW
>   699 create_terrain WATER_SHALLOW
>   700 create_terrain WATER_SHALLOW
>   701 create_terrain WATER_SHALLOW
>   702 create_terrain WATER_SHALLOW
>   703 create_terrain WATER_SHALLOW
>   704 create_terrain WATER_SHALLOW
>   705 create_terrain WATER_SHALLOW
>   706 create_terrain WATER_SHALLOW
>   707 create_terrain WATER_SHALLOW
>   708 create_terrain WATER_SHALLOW
>   709 create_terrain WATER_SHALLOW
>   710 create_terrain WATER_SHALLOW
>   711 create_terrain WATER_SHALLOW
>   713-721 create_terrain WATER_MEDIUM
>   723-732 create_terrain NORTHERN_FOREST
>   734-743 create_terrain SPAWN_FOREST
>   745-751 create_terrain SOUTHERN_BLEND_A
>   753-759 create_terrain SOUTHERN_BLEND_B
>   761-767 create_terrain SOUTHERN_BLEND_C
>   769-775 create_terrain SOUTHERN_BLEND_D
>   777-783 create_terrain SOUTHERN_BLEND_E
>   785-791 create_terrain SOUTHERN_BLEND_F
>   793-799 create_terrain SOUTHERN_BLEND_G
>   801-807 create_terrain SOUTHERN_BLEND_H
>   809-815 create_terrain SOUTHERN_BLEND_I
>   817-823 create_terrain SOUTHERN_BLEND_J
>   825-832 create_terrain SPAWN_BLEND_A
>   834-842 create_terrain SPAWN_BLEND_B
>   844-851 create_terrain SPAWN_BLEND_C
>   853-860 create_terrain SPAWN_BLEND_D
>   862-869 create_terrain NORTHERN_BLEND_A
>   871-879 create_terrain NORTHERN_BLEND_B
>   881-888 create_terrain NORTHERN_BLEND_C
>   890-897 create_terrain NORTHERN_BLEND_D
>   899-908 create_terrain NORTHERN_FOUNDATION_A
>   910-919 create_terrain NORTHERN_FOUNDATION_B
> 921-937 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 938-1744 <OBJECTS_GENERATION>: 20 blocks, 4 `if`
>
> Names that exist: AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_TYPE_UNRESTRICTED, RELIC_SPACING = 12, RELIC_DISTANCE = 0, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 0, HUNTABLE_SMALL_PLACEMENT_ID = 10205, HUNTABLE_SMALL_TIGHT_GROUPING, HUNTABLE_SMALL_GROUPS = 1, HUNTABLE_SMALL_COUNT = 6, HUNTABLE_GROUPS = 1, HUNTABLE_COUNT = 3, HERDABLE_STARTING_COUNT_FOUR, STONE_SECONDARY.
>
> Actor areas that are taken: 7000 (PLACEHOLDER_GENERIC), 8000 (ROCK_A), 1000 (FORAGE_BUSH), 11000 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1035 (HERDABLE_B), 1045 (HUNTABLE_B), 1046 (HUNTABLE_B), 1050 (LUREABLE_B), 1060 (FURBEARER_B).
>
> Lines 734 to 743:
> ```rms
>   create_terrain SPAWN_FOREST
>   {
>     base_terrain SPAWN_TERRAIN
>     land_percent 4
>     number_of_clumps 18
>     set_scale_by_groups
>     set_avoid_player_start_areas
>     spacing_to_other_terrain_types 2
>     terrain_mask 2
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_clumps` was 18 and is now 36. The trees stay about as many: the same ground is divided into more pieces, so each is smaller. `set_scale_by_groups` still multiplies the number on larger maps.

Instead of lines 734 to 743:
```rms
  create_terrain SPAWN_FOREST
  {
    base_terrain SPAWN_TERRAIN
    land_percent 4
    number_of_clumps 36
    set_scale_by_groups
    set_avoid_player_start_areas
    spacing_to_other_terrain_types 2
    terrain_mask 2
  }
```

---

### 247

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Bring the stone farther from the towns.
>
> The script has 6,660 characters in 380 lines. What stands where:
> 4-8 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 9-27 <LAND_GENERATION>: 1 blocks, 0 `if`
> 28-106 <TERRAIN_GENERATION>: 9 blocks, 0 `if`
> 107-380 <OBJECTS_GENERATION>: 16 blocks, 2 `if`
>   111-117 create_object TOWN_CENTER for every player
>   119-124 create_object VILLAGER for every player
>   126-132 create_object SCOUT for every player
>   133-154 if REGICIDE: VILLAGER, KING, CASTLE
>   156-161 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE, AVIAN_SQUAD_FOUR
>   163 #const STORMY_DOG 862
>   164-197 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / AVIAN_SQUAD_FOUR: HAWK, MACAW, STORMY_DOG
>   201-206 create_object RELIC
>   208-217 create_object SHEEP for every player
>   219-228 create_object SHEEP for every player
>   230-239 create_object DEER for every player
>   243-255 create_object GOLD for every player
>   259-269 create_object GOLD
>   273-285 create_object STONE for every player
>   289-317 create_object STONE
>   319-328 create_object OAKTREE for every player
>   329-332 dice: CAPTAINFINDECENT, CAPTAINFINBAD
>   334-346 create_object DORADO
>   347-359 create_object TUNA
>   360-372 create_object SNAPPER
>   374-380 create_object SHORE_FISH
>
> Names that exist: CAPTAINFINBAD, CAPTAINFINDECENT, STORMY_DOG = 862, AVIAN_SQUAD_FOUR, AVIAN_SQUAD_THREE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_ONE, WSVG_MEATBALLS.
>
> Lines 273 to 285:
> ```rms
> create_object STONE
> {
>   number_of_groups 1
>   number_of_objects 2
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 8
>   min_distance_group_placement 1
> max_distance_to_other_zones 1
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The ring was 6 to 8 tiles and is now 9 to 11. I moved both numbers: if the least were greater than the most, nothing would be placed at all. The number is my choice; change it as you like.

Instead of lines 273 to 285:
```rms
create_object STONE
{
  number_of_groups 1
  number_of_objects 2
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 11
  min_distance_group_placement 1
max_distance_to_other_zones 1
}
```

---

### 248

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Every player should have 4 stone piles here, not 6.
>
> The script has 16,634 characters in 801 lines. What stands where:
> 1-6 before the first section: 0 blocks, 0 `if`
> 7-10 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 11-70 <LAND_GENERATION>: 2 blocks, 0 `if`
> 71-250 <TERRAIN_GENERATION>: 2 blocks, 5 `if`
> 251-775 <OBJECTS_GENERATION>: 28 blocks, 12 `if`
>   255-261 create_object TOWN_CENTER for every player
>   263-268 create_object VILLAGER for every player
>   270-276 create_object SCOUT for every player
>   278 if DESERT_MAP
>     279-287 create_object PALMTREE for every player
>     288-296 create_object PALMTREE for every player
>   297 elseif ALPINE_MAP
>     298-306 create_object PINETREE for every player
>     307-315 create_object PINETREE for every player
>   316 elseif ASIAN_MAP
>     317-325 create_object BAMBOO_TREE for every player
>     326-334 create_object PINETREE for every player
>   335 else
>     336-344 create_object OAKTREE for every player
>     345-353 create_object OAKTREE for every player
>   354 endif of DESERT_MAP
>   358-380 if REGICIDE: VILLAGER, KING, CASTLE
>   384-394 create_object FORAGE for every player
>   398-407 create_object GOLD for every player
>   411-420 create_object STONE for every player
>   424-432 create_object SHEEP for every player
>   434-442 create_object SHEEP for every player
>   444-454 create_object DEER for every player
>   456-460 create_object HAWK
>   462-486 if DESERT_MAP / ALPINE_MAP / else: PALMTREE, PINETREE, OAKTREE
>   488-540 if DESERT_MAP / ALPINE_MAP / else: DORADO, SNAPPER, SALMON, TUNA
>   542-548 create_object SHORE_FISH
>   550-558 create_object MARLIN1
>   560-568 create_object MARLIN2
>   573-579 create_object RELIC
>   581-589 create_object BOAR
>   591-598 create_object SHEEP
>   600-611 create_object GOLD
>   613-624 create_object STONE
>   626-637 create_object FORAGE
>   639-647 create_object WOLF
>   651-662 if LARGE_MAP: FORAGE
>   664-675 if HUGE_MAP: FORAGE
>   677-688 if GIGANTIC_MAP: FORAGE
>   690-702 if LARGE_MAP: GOLD
>   704-716 if HUGE_MAP: GOLD
>   718-730 if GIGANTIC_MAP: GOLD
>   732-744 if LARGE_MAP: STONE
>   746-758 if HUGE_MAP: STONE
>   760-772 if GIGANTIC_MAP: STONE
> 776-793 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 794-801 <CLIFF_GENERATION>: 0 blocks, 0 `if`
>
> Names that exist: ALPINE_MAP, DESERT_MAP.
>
> Lines 411 to 420:
> ```rms
> create_object STONE
> {
>   number_of_objects          6
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    7
>   max_distance_to_other_zones  5
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_objects` was 6 and is now 4. `set_place_for_every_player` gives it to all alike, so the game stays fair.

Instead of lines 411 to 420:
```rms
create_object STONE
{
  number_of_objects          4
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    7
  max_distance_to_other_zones  5
}
```

---

### 249

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Every player should have 6 sheep here, not 4.
>
> The script has 18,386 characters in 817 lines. What stands where:
> 2-7 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 8-115 <LAND_GENERATION>: 2 blocks, 7 `if`
> 116-134 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 135-246 <TERRAIN_GENERATION>: 14 blocks, 0 `if`
> 247-258 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 259-817 <OBJECTS_GENERATION>: 38 blocks, 2 `if`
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
>   799-807 create_object SKELETON
>   809-817 create_object CACTUS
>
> Names that exist: REED_TREE = 1350, OASIS_8, OASIS_7, OASIS_6, OASIS_5, OASIS_4, OASIS_3.
>
> Lines 402 to 411:
> ```rms
> create_object SHEEP {
>   number_of_objects 4
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 6
>   set_circular_placement
>   find_closest
>   avoid_actor_area 777
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_objects` was 4 and is now 6. `set_place_for_every_player` gives it to all alike, so the game stays fair.

Instead of lines 402 to 411:
```rms
create_object SHEEP {
  number_of_objects 6
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 6
  set_circular_placement
  find_closest
  avoid_actor_area 777
}
```

---

### 250

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Give the lands of the players 61 percent of the map, not 87. There is too little wood. Look at `JUNGLE`.
>
> The script has 13,079 characters in 639 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-20 <LAND_GENERATION>: 1 blocks, 0 `if`
>   8 base_terrain DIRT
>   10-19 create_player_lands
> 21-57 <TERRAIN_GENERATION>: 2 blocks, 0 `if`
>   23-32 create_terrain JUNGLE
>   33-45 dice: 1 chances
>   47-56 create_terrain DESERT
> 58-69 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 70-639 <OBJECTS_GENERATION>: 24 blocks, 16 `if`
>
> Names that exist: JUNGLE_, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 10 to 19:
> ```rms
> create_player_lands
> {
>      terrain_type GRASS3
>      land_percent 87
>      base_size 14
>      border_fuzziness 2
>      clumping_factor 4
> set_zone_by_team
> other_zone_avoidance_distance 15
> }
> ```
>
> Lines 23 to 32:
> ```rms
>   create_terrain JUNGLE
>   {
>   base_terrain GRASS3
>     land_percent 14
>     number_of_clumps 25
>     clumping_factor 15
>     spacing_to_other_terrain_types 4
>     set_avoid_player_start_areas
>     set_scale_by_groups
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_player_lands`:** `land_percent` was 87 and is now 61. That is for all players together: with eight, each has an eighth of it.
- **`create_terrain JUNGLE`:** `land_percent` was 14 and is now 21. It is a share of the whole map, divided among the clumps, and only ground of `GRASS3` can become wood. The number is my choice; change it as you like.

Instead of lines 10 to 19:
```rms
create_player_lands
{
     terrain_type GRASS3
     land_percent 61
     base_size 14
     border_fuzziness 2
     clumping_factor 4
set_zone_by_team
other_zone_avoidance_distance 15
}
```

Instead of lines 23 to 32:
```rms
  create_terrain JUNGLE
  {
  base_terrain GRASS3
    land_percent 21
    number_of_clumps 25
    clumping_factor 15
    spacing_to_other_terrain_types 4
    set_avoid_player_start_areas
    set_scale_by_groups
  }
```

---

### 251

> **They ask:** The hills should rise at most 6 steps, not 5.
>
> > *[Map of 7,234 characters, whole in the lesson itself.]*

**Vitruvius:** The number behind `create_elevation` is the greatest height. It was 5 and is now 6. Hills on little ground cannot rise so high, so a few stay lower.

This goes out:

```rms
create_elevation 5
{
base_terrain GRASS
number_of_clumps 10
number_of_tiles 1500
set_scale_by_groups
set_scale_by_size
}
```

and this comes in:

```rms
create_elevation 6
{
base_terrain GRASS
number_of_clumps 10
number_of_tiles 1500
set_scale_by_groups
set_scale_by_size
}
```

All else stays as it was. I have read it, not played it.

---

### 252

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The deer should lie 7 to 32 tiles from the town.
>
> The script has 16,603 characters in 877 lines. What stands where:
> 2-39 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 40-291 <LAND_GENERATION>: 11 blocks, 4 `if`
> 292-293 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 294-349 <TERRAIN_GENERATION>: 1 blocks, 2 `if`
> 350-877 <OBJECTS_GENERATION>: 27 blocks, 14 `if`
>   ... more ...
>   399-423 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / AVIAN_SQUAD_FOUR: HAWK, MACAW, STORMY_DOG
>   425-431 create_object DORADO
>   432-438 create_object TUNA
>   439-445 create_object SNAPPER
>   446-463 dice: 2 chances
>   465-471 create_object SHORE_FISH
>   472-477 create_object RELIC
>   478-481 dice: AMERICANSTYLE, EUROPEANSTYLE
>   483-491 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE and 1 more
>   493-495 if SPLITNOMAD / STANDARD_RESOURCES
>   497-512 if DEATH_MATCH / else
>   514-516 if SPLITNOMAD / STANDARD_RESOURCES
>   518-541 if DEATH_MATCH / else
>   543-545 if SPLITNOMAD / STANDARD_RESOURCES
>   547-561 if DEATH_MATCH / else
>   563-565 if SPLITNOMAD / STANDARD_RESOURCES
>   567-581 if DEATH_MATCH / else
>   583-585 if SPLITNOMAD / STANDARD_RESOURCES
>   587-599 if DEATH_MATCH / else
>   601-603 if SPLITNOMAD / STANDARD_RESOURCES
>   605-610 create_object SCOUT for every player
>   616-626 create_object FORAGE for every player
>   629-636 create_object BOAR for every player
>   638-646 create_object BOAR for every player
>   649-659 create_object STONE for every player
>   662-685 create_object STONE
>   688-698 create_object GOLD for every player
>   701-711 create_object STONE for every player
>   714-724 create_object GOLD for every player
>   726-757 create_object GOLD
>   759-769 create_object GOLD for every player
>   772-780 create_object SHEEP for every player
>   782-791 create_object SHEEP for every player
>   794-804 create_object DEER for every player
>   805-811 if DRY_CANYONS / SNOWY_CANYONS / else
>   813 if FOREST__
>     816-825 create_object OAK_FOREST_TREE for every player
>     826-834 create_object OAK_FOREST_TREE for every player
>   835 elseif PINE__
>     838-846 create_object PINE_FOREST_TREE for every player
>     847-855 create_object PINE_FOREST_TREE for every player
>   856 elseif PALM__
>     859-867 create_object PALM_FOREST_TREE for every player
>     868-876 create_object PALM_FOREST_TREE for every player
>   877 endif of FOREST__
>
> Names that exist: FOREST__, PINE__, PALM__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH.
>
> Lines 794 to 804:
> ```rms
> create_object DEER
> {
>   number_of_objects        4
>   group_variance          1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players      10
>   max_distance_to_players     35
>   min_distance_group_placement  9
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The ring was 10 to 35 tiles and is now 7 to 32. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

Instead of lines 794 to 804:
```rms
create_object DEER
{
  number_of_objects        4
  group_variance          1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      7
  max_distance_to_players     32
  min_distance_group_placement  9
}
```

---

### 253

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: I want 3 relics instead of 2.
>
> The script has 41,239 characters in 825 lines. What stands where:
> 1-59 before the first section: 0 blocks, 2 `if`
> 60-88 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 89-190 <LAND_GENERATION>: 10 blocks, 0 `if`
> 191-210 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 211-324 <TERRAIN_GENERATION>: 11 blocks, 1 `if`
> 325-433 <CONNECTION_GENERATION>: 8 blocks, 0 `if`
> 434-825 <OBJECTS_GENERATION>: 30 blocks, 1 `if`
>   436-444 create_object WALL
>   446-453 if REGICIDE: KING
>   455-460 create_object VILLAGER for every player
>   462-468 create_object BIRDS_A
>   469-475 create_object BIRDS_B
>   477-489 create_object CASTLE_RUINS
>   490-500 create_object RUBBLE_1_X_1
>   502-512 create_object T_WORKSHOP
>   514-529 create_object SIEGE_WORKSHOP
>   530-542 create_object BARRACKS_F
>   543-555 create_object BLACKSMITH
>   556-568 create_object STABLE
>   569-581 create_object ARCHERY_RANGE
>   583-594 create_object MARKET_STALL
>   596-606 create_object GOODS
>   608-622 create_object HOUSE_F
>   624-636 create_object RUBBLE_1_X_1
>   637-648 create_object RUBBLE_2_X_2
>   649-661 create_object CRATER
>   663-672 create_object RELIC
>   674-685 create_object HERDABLE_A
>   686-697 create_object HERDABLE_B
>   699-710 create_object HUNTABLE
>   712-723 create_object LURABLE_A
>   724-735 create_object LURABLE_B
>   737-743 create_object PREDATOR_A
>   744-750 create_object PREDATOR_B
>   752 if INFINITE_RESOURCES
>   753 else
>     754-770 create_object TEMPOBJECT
>     771-788 create_object STONE
>     789-806 create_object GOLD
>     807-824 create_object KERICEK
>   825 endif of INFINITE_RESOURCES
>
> Names that exist: CASTLE_RUINS = 1837, MARKET_STALL = 2284, GOODS = 1321, T_WORKSHOP = 1647, TEMP_TERRAIN = 128, TEMPOBJECT = 278, LENGTH = 80, PH_EXTENDEDSEASONS, PH_AUTUMN_B, PH_ASIAN_B, PH_ASIAN, PH_TROPHICALEAST, PH_TROPHICALSOUTH_B, PH_TROPHICALSOUTH, PH_FROZEN, PH_AUTUMN.
>
> Actor areas that are taken: 99 (WALL), 9999 (CASTLE_RUINS), 700 (T_WORKSHOP), 5000 (SIEGE_WORKSHOP), 5002 (MARKET_STALL), 660 (HOUSE_F), 666 (RUBBLE_1_X_1), 777 (RUBBLE_2_X_2), 888 (CRATER), 6000 (TEMPOBJECT).
>
> Lines 663 to 672:
> ```rms
> create_object RELIC
> {
>   number_of_objects           2      /* Number of RELIC per-player */
>   set_scaling_to_player_number          /* Scales number of RELIC by player count */
>   min_distance_to_players       8      /* Minimum distance of RELIC generation from land origin */
>   min_distance_to_map_edge   (LENGTH / 4)    /* Limiting distance to map edge - Scaled for mapsize */
>   temp_min_distance_group_placement   8      /* Avoid placement of this create_object type within 8 tiles */
>   enable_tile_shuffling              /* Increases randomness of object positions */
>   avoid_forest_zone           2      /* Avoid FOREST tile to prevent trapped RELIC */
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_objects` was 2 and is now 3. That is for one player: `set_scaling_to_player_number` multiplies it.

Instead of lines 663 to 672:
```rms
create_object RELIC
{
  number_of_objects           3      /* Number of RELIC per-player */
  set_scaling_to_player_number          /* Scales number of RELIC by player count */
  min_distance_to_players       8      /* Minimum distance of RELIC generation from land origin */
  min_distance_to_map_edge   (LENGTH / 4)    /* Limiting distance to map edge - Scaled for mapsize */
  temp_min_distance_group_placement   8      /* Avoid placement of this create_object type within 8 tiles */
  enable_tile_shuffling              /* Increases randomness of object positions */
  avoid_forest_zone           2      /* Avoid FOREST tile to prevent trapped RELIC */
}
```

---

### 254

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Change the shore fishs from 5 to 2.
>
> The script has 15,367 characters in 762 lines. What stands where:
> 1-11 before the first section: 0 blocks, 0 `if`
> 12-17 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 18-87 <LAND_GENERATION>: 3 blocks, 1 `if`
> 88-234 <TERRAIN_GENERATION>: 2 blocks, 4 `if`
> 235-251 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 252-762 <OBJECTS_GENERATION>: 22 blocks, 17 `if`
>   254 #include_drs land_and_water_resources.inc 54102
>   258-264 create_object TOWN_CENTER for every player
>   266-271 create_object VILLAGER for every player
>   273-279 create_object SCOUT for every player
>   283-305 if REGICIDE: VILLAGER, KING, CASTLE
>   307-317 create_object SHEEP for every player
>   319-343 if DESERT_MAP / FROZEN_MAP / else: PALMTREE, SNOWPINETREE, OAKTREE
>   345-351 create_object DORADO
>   353-359 create_object SNAPPER
>   361-367 create_object SHORE_FISH
>   369-378 create_object SHEEP for every player
>   380-389 create_object SHEEP for every player
>   391-401 create_object SHEEP for every player
>   403-413 create_object DEER for every player
>   415-424 create_object BOAR for every player
>   426-435 create_object BOAR for every player
>   438-449 create_object GOLD for every player
>   452-463 create_object GOLD for every player
>   466-477 create_object GOLD for every player
>   480-491 create_object STONE for every player
>   494-506 create_object STONE for every player
>   510-521 if TINY_MAP: GOLD
>   523-534 if SMALL_MAP: GOLD
>   536-548 if MEDIUM_MAP: GOLD
>   550-562 if LARGE_MAP: GOLD
>   564-576 if HUGE_MAP: GOLD
>   578-590 if GIGANTIC_MAP: GOLD
>   594-606 if TINY_MAP: STONE
>   608-620 if SMALL_MAP: STONE
>   622-634 if MEDIUM_MAP: STONE
>   636-648 if LARGE_MAP: STONE
>   650-662 if HUGE_MAP: STONE
>   664-676 if GIGANTIC_MAP: STONE
>   679-689 create_object FORAGE for every player
>   691-703 if LARGE_MAP: FORAGE
>   705-717 if HUGE_MAP: FORAGE
>   719-731 if GIGANTIC_MAP: FORAGE
>   733-738 create_object RELIC
>   740-748 create_object WOLF for every player
>   750-760 create_object WOLF
>
> Names that exist: FROZEN_MAP, DESERT_MAP.
>
> Lines 361 to 367:
> ```rms
> create_object SHORE_FISH
> {
>   number_of_objects                   5
>   set_scaling_to_map_size
>   min_distance_group_placement         5
>   set_gaia_object_only
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_objects` was 5 and is now 2. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.

Instead of lines 361 to 367:
```rms
create_object SHORE_FISH
{
  number_of_objects                   2
  set_scaling_to_map_size
  min_distance_group_placement         5
  set_gaia_object_only
}
```

---

### 255

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: A little more gold for every player.
>
> The script has 47,876 characters in 1,752 lines. What stands where:
> 1-86 before the first section: 0 blocks, 2 `if`
> 87-104 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 105-210 <LAND_GENERATION>: 6 blocks, 0 `if`
> 211-230 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 231-234 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 235-867 <TERRAIN_GENERATION>: 69 blocks, 2 `if`
> 868-884 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 885-1752 <OBJECTS_GENERATION>: 26 blocks, 4 `if`
>   886 if TERRAIN_DEBUGGING
>   887 else
>     888 #define PRELIMINARIES
>     889-940 if PRELIMINARIES: PLACEHOLDER_GENERIC
>     942 #include_drs includes/town_centres.inc
>     943 #include_drs includes/villagers.inc
>     944 #include_drs includes/scouts.inc
>     945 #include_drs includes/walls.inc
>     947 #include_drs includes/defend_wonder.inc
>     948 #include_drs includes/regicide.inc
>     949 #include_drs includes/capture_relic.inc
>     951-1011 create_object LUREABLE_A for every player
>     1013-1033 create_object GOLD for every player
>     1035 if INFINITE_RESOURCES
>     1036 else
>       1037-1108 create_object GOLD
>       1110-1118 create_object PLACEHOLDER_GENERIC
>       1120-1191 create_object STONE
>       1193-1201 create_object PLACEHOLDER_GENERIC
>       1203-1273 create_object HERDABLE_B
>       1275-1349 create_object HUNTABLE_B
>       1351-1419 create_object FURBEARER_B
>     1420 endif of INFINITE_RESOURCES
>     1422-1428 if DEATH_MATCH / else
>     1430 #include_drs includes/neritic.inc
>     1431 #include_drs includes/oysters.inc
>     1433 #const FRESHWATER_COUNT 0
>     1435 #include_drs includes/aquatic_freshwater.inc
>     1437 #const SALTWATER_COUNT 0
>     1439 #include_drs includes/aquatic_saltwater.inc
>     1441-1446 if DEATH_MATCH / else
>     1448 #define RELIC_TYPE_UNRESTRICTED
>     1449 #const RELIC_DISTANCE 0
>     1451 #include_drs includes/relics.inc
>     1452 #include_drs includes/remote_resources.inc
>     1454 #define EXTRA_STUFF
>     1455 if EXTRA_STUFF
>       1456-1466 if EMPIRE_WARS_MODE / ESCALATION_MODE
>       1468 #define AESTHETICS
>       1469 if AESTHETICS
>         1470 #include_drs includes/birds.inc
>         1472-1486 create_object ROCK_A
>         1488-1499 create_object GRASS_SINGLE_GREEN
>         1501-1512 create_object GRASS_SINGLE_GREEN
>         1514-1525 create_object GRASS_SINGLE_GREEN
>   ... more ...
>
> Names that exist: AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_DISTANCE = 0, RELIC_TYPE_UNRESTRICTED, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 0, PREDATOR_GROUPS = 0, RESOURCE_RESTRICTION = 2, RESOURCE_SPACING_FAR = 18, RESOURCE_SPACING_DEFAULT = 10, PRELIMINARIES, CONFINED_INCREASE = 1, WATER_DEFAULT, INNER_FOREST_BLEND = 76, INNER_FOREST = 92.
>
> Actor areas that are taken: 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1035 (HERDABLE_B), 1045 (HUNTABLE_B), 1060 (FURBEARER_B), 8000 (ROCK_A), 8001 (GRASS_SINGLE_GREEN), 8002 (GRASS_SINGLE_GREEN), 8003 (GRASS_SINGLE_GREEN), 8004 (GRASS_SINGLE_GREEN), 8005 (GRASS_SINGLE_GREEN), 8006 (GRASS_SINGLE_GREEN), 8007 (SEA_ROCKS_A), 8008 (TREE_REEDS).
>
> Lines 1013 to 1033:
> ```rms
>     create_object GOLD
>     {
>       set_place_for_every_player
>       set_gaia_object_only
>       number_of_objects 2
>       set_tight_grouping
>       min_distance_to_players 12
>       set_circular_placement
>       find_closest
>       terrain_to_place_on INNER_TERRAIN
>       ignore_terrain_restrictions
>
>       min_distance_group_placement 1
>       max_distance_to_other_zones 4
>       avoid_forest_zone 2
>       avoid_cliff_zone 2
>       min_distance_to_map_edge 4
>
>       actor_area 200
>       actor_area_radius 4
>     }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_objects` was 2 and is now 4. `set_place_for_every_player` gives it to all alike, so the game stays fair. The number is my choice; change it as you like.

Instead of lines 1013 to 1033:
```rms
    create_object GOLD
    {
      set_place_for_every_player
      set_gaia_object_only
      number_of_objects 4
      set_tight_grouping
      min_distance_to_players 12
      set_circular_placement
      find_closest
      terrain_to_place_on INNER_TERRAIN
      ignore_terrain_restrictions

      min_distance_group_placement 1
      max_distance_to_other_zones 4
      avoid_forest_zone 2
      avoid_cliff_zone 2
      min_distance_to_map_edge 4

      actor_area 200
      actor_area_radius 4
    }
```

---

### 256

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Change the shore fishs from 25 to 50.
>
> The script has 18,463 characters in 1,034 lines. What stands where:
> 38-47 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 48-52 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 53-127 <LAND_GENERATION>: 3 blocks, 1 `if`
> 128-384 <TERRAIN_GENERATION>: 2 blocks, 28 `if`
> 385-1033 <OBJECTS_GENERATION>: 34 blocks, 5 `if`
>   386-392 create_object TOWN_CENTER for every player
>   394-399 create_object VILLAGER for every player
>   401-407 create_object SCOUT for every player
>   408-430 if REGICIDE: VILLAGER, KING, CASTLE
>   432-436 dice: RELICCOOL, RELICFEW, RELICBAD
>   438-468 create_object RELIC
>   469-474 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE, WHAT_IS_THAT
>   476-525 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / WHAT_IS_THAT: HAWK, MACAW, STORMY_DOG
>   527-534 create_object BOAR for every player
>   535-547 if DEATH_MATCH / else
>   551-584 create_object FORAGE for every player
>   585-596 if DEATH_MATCH / else
>   600-624 create_object GOLD for every player
>   628-652 create_object GOLD for every player
>   654-678 create_object GOLD for every player
>   679-690 if DEATH_MATCH / else
>   694-718 create_object STONE for every player
>   722-745 create_object STONE for every player
>   749-757 create_object WOLF for every player
>   759-769 create_object WOLF
>   771-782 create_object FORAGE for every player
>   784-791 create_object BOAR for every player
>   793-801 create_object BOAR for every player
>   803-818 create_object STONE for every player
>   822-833 create_object GOLD for every player
>   837-848 create_object GOLD for every player
>   850-866 create_object STONE for every player
>   868-877 create_object SHEEP for every player
>   879-894 create_object SHEEP for every player
>   896-906 create_object DEER for every player
>   908-916 create_object OAKTREE for every player
>   917-925 create_object PINETREE for every player
>   927-935 create_object WOLF for every player
>   937-947 create_object WOLF
>   951-966 create_object GOLD
>   968-983 create_object STONE
>   985-998 create_object OAKTREE
>   1000-1006 create_object PINETREE
>   1009-1013 create_object HAWK
>   1017-1024 create_object SNAPPER
>   1026-1032 create_object SHORE_FISH
> 1034-1034 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
>
> Names that exist: RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONELIKESHIT, RANOUTOFGOLDDAMMIT, GOLDALMOSTGONE, GOLDTOOLITTLE, GOLDNOTSOGOOD, GOLDGOOD, GOLDENOUGH, GOLDLIKESHIT, APPLESTERRIBLE, APPLESBAD.
>
> Lines 1026 to 1032:
> ```rms
> create_object SHORE_FISH
> {
>   number_of_objects                   25
>   set_scaling_to_map_size
>   set_gaia_object_only
>  min_distance_group_placement  3
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_objects` was 25 and is now 50. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.

Instead of lines 1026 to 1032:
```rms
create_object SHORE_FISH
{
  number_of_objects                   50
  set_scaling_to_map_size
  set_gaia_object_only
 min_distance_group_placement  3
}
```

---

### 257

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The hills are too low.
>
> The script has 35,502 characters in 776 lines. What stands where:
> 1-76 before the first section: 0 blocks, 2 `if`
> 77-93 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 94-228 <LAND_GENERATION>: 57 blocks, 2 `if`
> 229-238 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>   230-237 create_elevation 5
> 239-242 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 243-444 <TERRAIN_GENERATION>: 20 blocks, 0 `if`
> 445-461 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 462-776 <OBJECTS_GENERATION>: 12 blocks, 6 `if`
>
> Names that exist: AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_TYPE_UNRESTRICTED, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 0, HUNTABLE_SMALL_PLACEMENT_ID = 10205, HUNTABLE_SMALL_TIGHT_GROUPING, HUNTABLE_SMALL_GROUPS = 1, HUNTABLE_SMALL_COUNT = 8, HERDABLE_STARTING_COUNT_FOUR, STONE_SECONDARY, STONE_SECONDARY_CAA_B = 7001, STONE_SECONDARY_CAA_A = 7000, STONE_SECONDARY_DISTANCE = 18, STONE_PRIMARY.
>
> Actor areas that are taken: 7000 (ROCK_A), 7001 (PLACEHOLDER_GENERIC), 1500 (RELIC).
>
> Lines 230 to 237:
> ```rms
>   create_elevation 5
>   {
>     enable_balanced_elevation
>     base_terrain BASE_TERRAIN
>
>     number_of_tiles (512 * MAPSCALE_AREA)
>     number_of_clumps (32 * MAPSCALE_AREA)
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The number behind `create_elevation` is the greatest height. It was 5 and is now 6. Hills on little ground cannot rise so high, so a few stay lower. The number is my choice; change it as you like.

Instead of lines 230 to 237:
```rms
  create_elevation 6
  {
    enable_balanced_elevation
    base_terrain BASE_TERRAIN

    number_of_tiles (512 * MAPSCALE_AREA)
    number_of_clumps (32 * MAPSCALE_AREA)
  }
```

---

### 258

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Change `BASE_FOREST` from 8 to 12 percent.
>
> The script has 45,071 characters in 1,185 lines. What stands where:
> 1-71 before the first section: 0 blocks, 2 `if`
> 72-88 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 89-262 <LAND_GENERATION>: 70 blocks, 1 `if`
> 263-302 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 303-306 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 307-561 <TERRAIN_GENERATION>: 36 blocks, 0 `if`
>   308 #include_drs includes/colour.inc
>   309 color_correction COLOUR_MOOD
>   311 create_terrain MOUNTAIN_TERRAIN
>   312 create_terrain MOUNTAIN_TERRAIN
>   313 create_terrain MOUNTAIN_TERRAIN
>   314 create_terrain MOUNTAIN_TERRAIN
>   316-324 create_terrain SNOW_STRONG
>   326-333 create_terrain SNOW
>   335-342 create_terrain SNOW_LIGHT
>   344-352 create_terrain BASE_FOREST
>   354 #const PLAYER_FOREST_TILES 120
>   355 #const PLAYER_FOREST_CLUMPS 4
>   356 #const PLAYER_FOREST_AVOIDANCE 6
>   357 #const PLAYER_FOREST_AVOIDANCE_EXTERNAL 0
>   358 #const PLAYER_FOREST_MIN_HEIGHT 0
>   359 #const PLAYER_FOREST_MAX_HEIGHT 7
>   360 #const PLAYER_FOREST_SPAWN_AVOIDANCE 0
>   361 #const PLAYER_FOREST_TEAM_DEDUCTION 0.72
>   362 #const PLAYER_FOREST_POND_TILES 8
>   363 #const PLAYER_FOREST_POND_CLUMPS 1
>   365 #include_drs includes/forest.inc
>   367-374 create_terrain BASE_TERRAIN
>   376-383 create_terrain BASE_BLEND_B
>   385-392 create_terrain BASE_BLEND_C
>   394-401 create_terrain MOUNTAIN_TERRAIN
>   403-410 create_terrain BASE_BLEND_A
>   412-419 create_terrain BASE_BLEND_B
>   421-428 create_terrain BASE_BLEND_C
>   430-437 create_terrain BASE_TERRAIN
>   439-447 create_terrain MOUNTAIN_FOREST
>   449 create_terrain MOUNTAIN_TERRAIN
>   450 create_terrain MOUNTAIN_TERRAIN
>   451 create_terrain MOUNTAIN_TERRAIN
>   452 create_terrain MOUNTAIN_TERRAIN
>   453 create_terrain MOUNTAIN_TERRAIN
>   454 create_terrain MOUNTAIN_TERRAIN
>   455 create_terrain MOUNTAIN_TERRAIN
>   456 create_terrain MOUNTAIN_TERRAIN
>   458-465 create_terrain WATER_SHALLOW
>   467-476 create_terrain MOUNTAIN_TERRAIN_BLEND_C
>   478-487 create_terrain MOUNTAIN_TERRAIN_BLEND_A
>   489-497 create_terrain MOUNTAIN_TERRAIN_BLEND_A
>   499-507 create_terrain MOUNTAIN_TERRAIN_BLEND_B
>   509-516 create_terrain BASE_BLEND_A
>   518-526 create_terrain BASE_BLEND_B
>   ... more ...
> 562-1185 <OBJECTS_GENERATION>: 21 blocks, 7 `if`
>
> Names that exist: FLAG_SET, FLAG_CHANCE, AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_TYPE_BALANCED, STRAGGLER_CAA_B = 7001, STRAGGLER_CAA_A = 7000, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 0, LUREABLE_COUNT = 1, HUNTABLE_SMALL_GROUPS = 1, HUNTABLE_SMALL_COUNT = 8, HUNTABLE_GROUPS = 1, HUNTABLE_COUNT = 4, HERDABLE_STARTING_COUNT_FOUR.
>
> Actor areas that are taken: 7000 (PLACEHOLDER_GENERIC), 7001 (PLACEHOLDER_GENERIC), 7002 (PLACEHOLDER_GENERIC), 7003 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 8000 (PLANT_DEAD), 5001 (SKELETON), 8001 (SKELETON), 8002 (FLAG_P), 8003 (BOULDER_B), 8004 (BOULDER_A), 8005 (BOULDER_A), 8006 (CACTUS).
>
> Lines 344 to 352:
> ```rms
>   create_terrain BASE_FOREST
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 8
>     number_of_clumps 18
>     set_scale_by_groups
>     set_avoid_player_start_areas
>     spacing_to_other_terrain_types 4
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 8 and is now 12. It is a share of the whole map, divided among the clumps, and only ground of `BASE_TERRAIN` can become wood.

Instead of lines 344 to 352:
```rms
  create_terrain BASE_FOREST
  {
    base_terrain BASE_TERRAIN
    land_percent 12
    number_of_clumps 18
    set_scale_by_groups
    set_avoid_player_start_areas
    spacing_to_other_terrain_types 4
  }
```

---

[Next page](tune_v1_13.md)
