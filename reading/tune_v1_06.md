# For the next class: small wishes about a real map, number by number, page 6 of 30

### 111

> **They ask:** The relics lie too near the towns. Push them out. Make these gold piles richer, but not more of them. Each pile of this stone should hold 200 more.
>
> > *[Map of 5,564 characters, whole in the lesson itself.]*

**Vitruvius:** - **`create_object RELIC`:** `min_distance_to_players` was 25 and is now 33. It is measured from the middle of each player's land. On a small map, too great a distance leaves no room and relics go missing, so count them on the smallest size you play. The number is my choice; change it as you like.
- **`create_object GOLD`:** `resource_delta 200` changes what each pile holds; the number of piles stays. Look at it in a real game, for a test from the scenario editor does not show it. The number is my choice; change it as you like.
- **`create_object STONE`:** `resource_delta 200` changes what each pile holds; the number of piles stays. Look at it in a real game, for a test from the scenario editor does not show it.

**1.** This goes out:

```rms
create_object RELIC
{
number_of_objects 5
min_distance_to_players 25
min_distance_group_placement 5
temp_min_distance_group_placement 20
}
```

and this comes in:

```rms
create_object RELIC
{
number_of_objects 5
min_distance_to_players 33
min_distance_group_placement 5
temp_min_distance_group_placement 20
}
```

**2.** This goes out:

```rms
create_object GOLD
{
number_of_objects 7
number_of_groups 2
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 12
max_distance_to_players 16
min_distance_group_placement 8
}
```

and this comes in:

```rms
create_object GOLD
{
number_of_objects 7
number_of_groups 2
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 12
max_distance_to_players 16
min_distance_group_placement 8
resource_delta 200
}
```

**3.** This goes out:

```rms
create_object STONE
{
number_of_objects 5
number_of_groups 2
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 14
max_distance_to_players 18
min_distance_group_placement 8
}
```

and this comes in:

```rms
create_object STONE
{
number_of_objects 5
number_of_groups 2
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 14
max_distance_to_players 18
min_distance_group_placement 8
resource_delta 200
}
```

All else stays as it was. I have read it, not played it.

---

### 112

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The boars should lie 16 to 18 tiles from the town. A little more gold for every player. Every player should have 4 stone piles here, not 2.
>
> The script has 22,157 characters in 1,082 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-83 <LAND_GENERATION>: 3 blocks, 0 `if`
> 84-122 <ELEVATION_GENERATION>: 0 blocks, 1 `if`
> 123-428 <TERRAIN_GENERATION>: 12 blocks, 5 `if`
> 429-1082 <OBJECTS_GENERATION>: 34 blocks, 16 `if`
>   ... more ...
>   626-640 if DEATH_MATCH / else
>   642-644 if SPLITNOMAD / STANDARD_RESOURCES
>   646-660 if DEATH_MATCH / else
>   662-664 if SPLITNOMAD / STANDARD_RESOURCES
>   666-678 if DEATH_MATCH / else
>   680-682 if SPLITNOMAD / STANDARD_RESOURCES
>   684-689 create_object SCOUT for every player
>   690-711 if ALPINE_MAP / ASIAN_MAP / else: MAP_REVEALER
>   713-722 create_object MARLIN1 for every player
>   723 if ALPINE_MAP
>     724-735 create_object STONE
>     737-748 create_object GOLD
>   749 elseif ASIAN_MAP
>     750-761 create_object STONE
>     763-774 create_object GOLD
>   775 else
>     776-787 create_object STONE
>     789-800 create_object GOLD
>   801 endif of ALPINE_MAP
>   805-815 create_object FORAGE for every player
>   817-825 create_object SHEEP for every player
>   826-835 create_object SHEEP for every player
>   837-846 create_object DEER for every player
>   848-856 create_object BOAR for every player
>   858-870 create_object GOLD for every player
>   872-884 create_object STONE for every player
>   885-889 if ASIAN_MAP / else
>   891 if ASIAN_MAP
>     893-902 create_object BAMBOO_TREE
>     904-913 create_object BAMBOO_TREE
>     915-924 create_object BAMBOO_TREE
>     926-935 create_object BAMBOO_TREE
>   936 elseif ALPINE_MAP
>     938-947 create_object SNOWPINETREE
>     949-958 create_object SNOWPINETREE
>     960-969 create_object SNOWPINETREE
>     971-980 create_object SNOWPINETREE
>   981 else
>     983-992 create_object OAKTREE
>     994-1003 create_object OAKTREE
>     1005-1014 create_object OAKTREE
>     1016-1025 create_object OAKTREE
>   1026 endif of ASIAN_MAP
>   1028-1071 if FOREST__ / BAMBOO__: OAK_FOREST_TREE, BAMBOO_TREE
>   1073-1082 dice: 1 chances
>
> Names that exist: FOREST__, BAMBOO__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT.
>
> Lines 848 to 856:
> ```rms
> create_object BOAR
> {
>   number_of_objects          1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    10
>   max_distance_to_players    12
> }
> ```
>
> Lines 858 to 870:
> ```rms
> create_object GOLD
> {
>   number_of_objects 2
>   number_of_groups 1
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 16
>   min_distance_group_placement 5
>   max_distance_to_other_zones 7
> }
> ```
>
> Lines 872 to 884:
> ```rms
> create_object STONE
> {
>   number_of_objects 2
>   number_of_groups 1
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 14
>   min_distance_group_placement 5
>   max_distance_to_other_zones 7
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_object BOAR`:** the ring was 10 to 12 tiles and is now 16 to 18. I moved both numbers: if the least were greater than the most, nothing would be placed at all.
- **`create_object GOLD`:** `number_of_objects` was 2 and is now 4. `set_place_for_every_player` gives it to all alike, so the game stays fair. The number is my choice; change it as you like.
- **`create_object STONE`:** `number_of_objects` was 2 and is now 4. `set_place_for_every_player` gives it to all alike, so the game stays fair.

Instead of lines 848 to 856:
```rms
create_object BOAR
{
  number_of_objects          1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    16
  max_distance_to_players    18
}
```

Instead of lines 858 to 870:
```rms
create_object GOLD
{
  number_of_objects 4
  number_of_groups 1
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 16
  min_distance_group_placement 5
  max_distance_to_other_zones 7
}
```

Instead of lines 872 to 884:
```rms
create_object STONE
{
  number_of_objects 4
  number_of_groups 1
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 14
  min_distance_group_placement 5
  max_distance_to_other_zones 7
}
```

---

### 113

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The hills should rise at most 6 steps, not 7.
>
> The script has 15,528 characters in 773 lines. What stands where:
> 1-7 before the first section: 0 blocks, 0 `if`
> 8-11 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 12-66 <LAND_GENERATION>: 4 blocks, 0 `if`
> 67-204 <TERRAIN_GENERATION>: 14 blocks, 0 `if`
> 205-740 <OBJECTS_GENERATION>: 27 blocks, 16 `if`
> 741-750 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>   743-749 create_elevation 7
> 751-760 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 761-773 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: FROZEN_MAP.
>
> Lines 743 to 749:
> ```rms
> create_elevation        7
> {
>   number_of_clumps     14
>   number_of_tiles     1200
>   set_scale_by_groups
>   set_scale_by_size
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The number behind `create_elevation` is the greatest height. It was 7 and is now 6.

Instead of lines 743 to 749:
```rms
create_elevation        6
{
  number_of_clumps     14
  number_of_tiles     1200
  set_scale_by_groups
  set_scale_by_size
}
```

---

### 114

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Change `PRIMARY_FOREST_TYPE` from 6 to 8 percent.
>
> The script has 41,977 characters in 1,424 lines. What stands where:
> 1-666 before the first section: 0 blocks, 44 `if`
> 667-702 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 703-836 <LAND_GENERATION>: 14 blocks, 0 `if`
> 837-841 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 842-996 <TERRAIN_GENERATION>: 16 blocks, 1 `if`
>   844-848 if SNOWY_BIOME / SAVANNAH_BIOME / JUNGLE_BIOME / AUTUMN_BIOME
>   851-857 create_terrain ISLAND_LAND_TYPE
>   858-864 create_terrain ISLAND_LAND_TYPE
>   867-874 create_terrain PRIMARY_FOREST_TYPE
>   877-883 create_terrain SECONDARY_LAND_TYPE
>   886-893 create_terrain SECONDARY_FOREST_TYPE
>   896-903 create_terrain TERTIARY_FOREST_TYPE
>   906-913 create_terrain TERTIARY_LAND_TYPE
>   916-923 create_terrain QUATERNARY_LAND_TYPE
>   926-935 create_terrain WATER
>   938-944 create_terrain SHALLOW
>   947-953 create_terrain MED_WATER
>   955-960 create_terrain DEEP_WATER
>   962-968 create_terrain MED_WATER
>   970-976 create_terrain DEEP_WATER
>   978-985 create_terrain MED_WATER
>   987-993 create_terrain WATER
> 997-1068 <CONNECTION_GENERATION>: 2 blocks, 0 `if`
> 1069-1424 <OBJECTS_GENERATION>: 24 blocks, 2 `if`
>
> Names that exist: BEACH_ICY = 37, DEEP_FISH_TYPE = 451, SHORE_FISH_TYPE = 69, SECONDARY_FISH_TYPE = 455, FISH_TYPE = 458, BIRD_TYPE = 816, DEER_TYPE = 65, BOAR_TYPE = 48, SHEEP_IS_COW, SHEEP_TYPE = 594, BERRY_TYPE = 59, SAVANNAH_ANIMALS, TROPICAL_ANIMALS, ASIAN_JUNGLE, TEMPERATE_JUNGLE, JUNGLE_ANIMALS.
>
> Actor areas that are taken: 101 (BERRY_TYPE), 102 (GOLD), 103 (GOLD), 104 (GOLD), 105 (STONE), 106 (STONE).
>
> Lines 867 to 874:
> ```rms
> create_terrain PRIMARY_FOREST_TYPE {
>   base_terrain                   PRIMARY_LAND_TYPE
>   spacing_to_other_terrain_types 6
>   land_percent                   6
>   number_of_clumps               12
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 6 and is now 8. It is a share of the whole map, divided among the clumps, and only ground of `PRIMARY_LAND_TYPE` can become wood.

Instead of lines 867 to 874:
```rms
create_terrain PRIMARY_FOREST_TYPE {
  base_terrain                   PRIMARY_LAND_TYPE
  spacing_to_other_terrain_types 6
  land_percent                   8
  number_of_clumps               12
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 115

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: A few more boars for every player.
>
> The script has 8,492 characters in 465 lines. What stands where:
> 4-8 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 9-12 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 13-60 <LAND_GENERATION>: 1 blocks, 1 `if`
> 61-125 <TERRAIN_GENERATION>: 4 blocks, 1 `if`
> 126-447 <OBJECTS_GENERATION>: 17 blocks, 1 `if`
>   127-133 create_object TOWN_CENTER for every player
>   135-140 create_object VILLAGER for every player
>   142-148 create_object SCOUT for every player
>   149-153 dice: RELICCOOL, RELICFEW, RELICBAD
>   155-185 create_object RELIC
>   186-190 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE
>   192-235 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE: HAWK, MACAW
>   237-241 dice: CAPTAINFINDECENT, CAPTAINFINBAD, CAPTAINFINOUCH
>   243-257 create_object DORADO
>   258-272 create_object TUNA
>   273-287 create_object SNAPPER
>   288-321 dice: 2 chances
>   323-329 create_object SHORE_FISH
>   333-342 create_object SHEEP for every player
>   344-353 create_object SHEEP for every player
>   355-364 create_object SHEEP for every player
>   366-375 create_object DEER for every player
>   377-386 create_object BOAR for every player
>   388-398 create_object GOLD
>   400-410 create_object STONE
>   412-420 create_object PINETREE for every player
>   422-430 create_object PINETREE for every player
>   431-444 dice: 1 chances
> 448-465 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
>
> Names that exist: CAPTAINFINOUCH, CAPTAINFINBAD, CAPTAINFINDECENT, AVIAN_SQUAD_THREE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_ONE, RELICBAD, RELICFEW, RELICCOOL, SY_SEIZE_THE_HUMP.
>
> Lines 377 to 386:
> ```rms
> create_object BOAR
> {
>   number_of_objects 2
>   number_of_groups 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 9
>   max_distance_to_players 16
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_objects` was 2 and is now 4. `set_place_for_every_player` gives it to all alike, so the game stays fair. The number is my choice; change it as you like.

Instead of lines 377 to 386:
```rms
create_object BOAR
{
  number_of_objects 4
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 16
}
```

---

### 116

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: I want many small woods instead of a few large ones. Look at `MANGROVE_FOREST`.
>
> The script has 228,821 characters in 8,367 lines. What stands where:
> 1-1922 before the first section: 0 blocks, 75 `if`
> 1923-2235 <PLAYER_SETUP>: 0 blocks, 7 `if`
> 2236-2338 <LAND_GENERATION>: 4 blocks, 0 `if`
> 2339-2369 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 2370-2404 <CLIFF_GENERATION>: 0 blocks, 1 `if`
> 2405-4637 <TERRAIN_GENERATION>: 194 blocks, 20 `if`
>   ... more ...
>       4318-4323 create_terrain SPAWN_TERRAIN
>       4325-4330 create_terrain SPAWN_TERRAIN
>       4332-4337 create_terrain SPAWN_TERRAIN
>       4339-4344 create_terrain SPAWN_TERRAIN
>       4346-4351 create_terrain SPAWN_TERRAIN
>       4353-4358 create_terrain SPAWN_TERRAIN
>       4360-4365 create_terrain SPAWN_TERRAIN
>       4367-4372 create_terrain SPAWN_TERRAIN
>       4374-4379 create_terrain SPAWN_TERRAIN
>       4381-4386 create_terrain SPAWN_TERRAIN
>       4388-4393 create_terrain SPAWN_TERRAIN
>       4395-4400 create_terrain SPAWN_TERRAIN
>       4402-4407 create_terrain SPAWN_TERRAIN
>       4409-4414 create_terrain SPAWN_TERRAIN
>       4416-4421 create_terrain SPAWN_TERRAIN
>       4423-4428 create_terrain SPAWN_TERRAIN
>       4430-4435 create_terrain SPAWN_TERRAIN
>       4437-4442 create_terrain SPAWN_TERRAIN
>       4444-4449 create_terrain SPAWN_TERRAIN
>       4451-4456 create_terrain SPAWN_TERRAIN
>       4458-4463 create_terrain SPAWN_TERRAIN
>       4465-4470 create_terrain SPAWN_TERRAIN
>       4472-4477 create_terrain SPAWN_TERRAIN
>       4479-4484 create_terrain SPAWN_TERRAIN
>       4486-4491 create_terrain SPAWN_TERRAIN
>       4493-4498 create_terrain SPAWN_TERRAIN
>       4500-4505 create_terrain SPAWN_TERRAIN
>       4507-4512 create_terrain SPAWN_TERRAIN
>       4514-4519 create_terrain SPAWN_TERRAIN
>       4521-4526 create_terrain SPAWN_TERRAIN
>       4528-4533 create_terrain SPAWN_TERRAIN
>       4535-4540 create_terrain SPAWN_TERRAIN
>       4542-4547 create_terrain SPAWN_TERRAIN
>       4549-4554 create_terrain SPAWN_TERRAIN
>     4555 endif of DEBUG_MODE
>   4556 endif of SECURE_FOREST
>   4558-4565 create_terrain BASE_BLEND_A
>   4567-4575 create_terrain BASE_BLEND_B
>   4577-4584 create_terrain BASE_BLEND_C
>   4586-4593 create_terrain WATER_A
>   4595-4601 create_terrain MANGROVE_FOREST
>   4603-4610 create_terrain MANGROVE_TERRAIN_BLEND_A
>   4612-4619 create_terrain MANGROVE_TERRAIN_BLEND_B
>   4621-4628 create_terrain MANGROVE_TERRAIN_BLEND_C
>   4630-4636 create_terrain TRANSITION_TERRAIN_BLEND
> 4638-8367 <OBJECTS_GENERATION>: 119 blocks, 64 `if`
>
> Names that exist: AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF, LIMIT_GENERATION, TOWN_HERDABLE.
>
> Actor areas that are taken: 1010 (PH_GENERIC_OFF), 1011 (MINING_CAMP), 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1300 (HOUSE), 1310 (BARRACKS), 1320 (BLACKSMITH), 101 (RELIC).
>
> Lines 4595 to 4601:
> ```rms
>   create_terrain MANGROVE_FOREST
>   {
>     base_terrain WATER_A
>     land_percent 1
>     number_of_clumps 64
>     set_scale_by_groups
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_clumps` was 64 and is now 128. The trees stay about as many: the same ground is divided into more pieces, so each is smaller. `set_scale_by_groups` still multiplies the number on larger maps. The number is my choice; change it as you like.

Instead of lines 4595 to 4601:
```rms
  create_terrain MANGROVE_FOREST
  {
    base_terrain WATER_A
    land_percent 1
    number_of_clumps 128
    set_scale_by_groups
  }
```

---

### 117

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Sometimes `FOREST` grows right beside my Town Center. Stop that.
>
> The script has 15,623 characters in 770 lines. What stands where:
> 2-10 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 11-13 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 14-40 <LAND_GENERATION>: 2 blocks, 0 `if`
> 41-73 <TERRAIN_GENERATION>: 3 blocks, 1 `if`
>   43-49 create_terrain PINE_FOREST
>   51-57 create_terrain FOREST
>   59-66 create_terrain GRASS3
>   66 #define STANDARD_RESOURCES
>   67-69 if TINY_MAP / SMALL_MAP
>   70 #define TEAM_RANDOM
> 74-770 <OBJECTS_GENERATION>: 23 blocks, 29 `if`
>
> Names that exist: PINE__, FOREST__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT.
>
> Lines 51 to 57:
> ```rms
> create_terrain FOREST
> {
> base_terrain GRASS3
> land_percent 12
> number_of_clumps 35
> distance_to_other_terrain_types 2
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `set_avoid_player_start_areas 15` keeps this wood about 15 tiles from the middle of each player's land. The number behind it works only in the Definitive Edition. The number is my choice; change it as you like.

Instead of lines 51 to 57:
```rms
create_terrain FOREST
{
base_terrain GRASS3
land_percent 12
number_of_clumps 35
distance_to_other_terrain_types 2
set_avoid_player_start_areas 15
}
```

---

### 118

> **They ask:** The berry bushes should lie 13 to 15 tiles from the town. A little more stone for every player. The relics must lie at least 28 tiles from every town.
>
> > *[Map of 6,385 characters, whole in the lesson itself.]*

**Vitruvius:** - **`create_object FORAGE`:** the ring was 10 to 12 tiles and is now 13 to 15. I moved both numbers: if the least were greater than the most, nothing would be placed at all.
- **`create_object STONE`:** `number_of_objects` was 5 and is now 6. `set_place_for_every_player` gives it to all alike, so the game stays fair. The number is my choice; change it as you like.
- **`create_object RELIC`:** `min_distance_to_players` was 20 and is now 28. It is measured from the middle of each player's land. On a small map, too great a distance leaves no room and relics go missing, so count them on the smallest size you play.

**1.** This goes out:

```rms
create_object FORAGE
{
number_of_objects 6
number_of_groups 1
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 10
max_distance_to_players 12
min_distance_group_placement 4
}
```

and this comes in:

```rms
create_object FORAGE
{
number_of_objects 6
number_of_groups 1
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 13
max_distance_to_players 15
min_distance_group_placement 4
}
```

**2.** This goes out:

```rms
create_object STONE
{
number_of_objects 5
number_of_groups 1
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 10
max_distance_to_players 14
min_distance_group_placement 4
}
```

and this comes in:

```rms
create_object STONE
{
number_of_objects 6
number_of_groups 1
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 10
max_distance_to_players 14
min_distance_group_placement 4
}
```

**3.** This goes out:

```rms
create_object RELIC
{
number_of_objects 5
temp_min_distance_group_placement 25
min_distance_to_players 20
min_distance_group_placement 8
}
```

and this comes in:

```rms
create_object RELIC
{
number_of_objects 5
temp_min_distance_group_placement 25
min_distance_to_players 28
min_distance_group_placement 8
}
```

All else stays as it was. I have read it, not played it.

---

### 119

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Keep `OUTSIDE_FOREST` 15 tiles away from the middle of the towns.
>
> The script has 45,340 characters in 1,374 lines. What stands where:
> 1-234 before the first section: 0 blocks, 1 `if`
> 235-273 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 274-492 <LAND_GENERATION>: 1 blocks, 9 `if`
> 493-502 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 503-506 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 507-641 <TERRAIN_GENERATION>: 42 blocks, 0 `if`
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
>   635 create_terrain SPAWN_TERRAIN
>   636 create_terrain SPAWN_TERRAIN
>   637 create_terrain SPAWN_TERRAIN
>   638 create_terrain SPAWN_TERRAIN
>   639 create_terrain SPAWN_TERRAIN
>   640 create_terrain SPAWN_TERRAIN
> 642-658 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 659-1374 <OBJECTS_GENERATION>: 29 blocks, 3 `if`
>
> Names that exist: AESTHETICS, EXTRA_STUFF, RELIC_DISTANCE = 0, RELIC_TYPE_UNRESTRICTED, REGICIDE_SAFE, PRELIMINARIES, GENERATE_LAND_8, GENERATE_LAND_7, GENERATE_LAND_6, GENERATE_LAND_5, GENERATE_LAND_4, GENERATE_LAND_3, GENERATE_LAND_2, GENERATE_LAND_1, CONFINED_INCREASE = 1, WATER_POND.
>
> Actor areas that are taken: 1000 (FORAGE_BUSH), 11000 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1035 (HERDABLE_B), 1040 (HUNTABLE_SMALL_B), 1045 (HUNTABLE_B), 1050 (LUREABLE_B).
>
> Lines 511 to 517:
> ```rms
>   create_terrain OUTSIDE_FOREST
>   {
>     base_terrain OUTSIDE_TERRAIN
>     number_of_tiles (512 * MAPSCALE_SIDE)
>     number_of_clumps (128 * MAPSCALE_SIDE)
>     spacing_to_other_terrain_types 2
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `set_avoid_player_start_areas 15` keeps this wood about 15 tiles from the middle of each player's land. The number behind it works only in the Definitive Edition.

Instead of lines 511 to 517:
```rms
  create_terrain OUTSIDE_FOREST
  {
    base_terrain OUTSIDE_TERRAIN
    number_of_tiles (512 * MAPSCALE_SIDE)
    number_of_clumps (128 * MAPSCALE_SIDE)
    spacing_to_other_terrain_types 2
    set_avoid_player_start_areas 15
  }
```

---

### 120

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: `PINE_FOREST` should stand in 30 pieces, not 15.
>
> The script has 15,764 characters in 749 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-42 <LAND_GENERATION>: 3 blocks, 0 `if`
> 43-79 <TERRAIN_GENERATION>: 4 blocks, 0 `if`
>   45-53 create_terrain PINE_FOREST
>   55-62 create_terrain GRASS3
>   64-70 create_terrain LEAVES
>   72-78 create_terrain LEAVES
> 80-94 <ELEVATION_GENERATION>: 1 blocks, 1 `if`
> 95-749 <OBJECTS_GENERATION>: 24 blocks, 28 `if`
>
> Names that exist: PINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 45 to 53:
> ```rms
> create_terrain PINE_FOREST
> {
>   base_terrain                   GRASS
>   spacing_to_other_terrain_types 5
>   land_percent                   5
>   number_of_clumps               15
>   set_scale_by_groups
>   set_avoid_player_start_areas
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_clumps` was 15 and is now 30. The trees stay about as many: the same ground is divided into more pieces, so each is smaller. `set_scale_by_groups` still multiplies the number on larger maps.

Instead of lines 45 to 53:
```rms
create_terrain PINE_FOREST
{
  base_terrain                   GRASS
  spacing_to_other_terrain_types 5
  land_percent                   5
  number_of_clumps               30
  set_scale_by_groups
  set_avoid_player_start_areas
}
```

---

### 121

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: There is too little wood. Look at `BASE_FOREST`.
>
> The script has 240,796 characters in 8,983 lines. What stands where:
> 1-1912 before the first section: 0 blocks, 75 `if`
> 1913-2250 <PLAYER_SETUP>: 0 blocks, 7 `if`
> 2251-2689 <LAND_GENERATION>: 39 blocks, 3 `if`
> 2690-2749 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 2750-5180 <TERRAIN_GENERATION>: 215 blocks, 21 `if`
>   2751-2767 if THEME_AMERICAN / THEME_COLD / THEME_AFRICAN / THEME_EASTERN / THEME_TROPICAL / ...
>   2769-2775 create_terrain ROCK_TERRAIN
>   2777-2784 create_terrain ROCK_TERRAIN
>   2786-2792 create_terrain SPAWN_TERRAIN
>   2794-2800 create_terrain WALL_TERRAIN_BLEND
>   2802-2811 create_terrain BASE_FOREST
>   2813-2819 create_terrain BASE_FOREST_VARIATION_A
>   2821-2827 create_terrain FALLEN_FOREST
>   2829-2835 create_terrain BASE_FOREST_VARIATION_B
>   2837-2857 if DEATH_MATCH / else: STRAGGLER_FOREST, STRAGGLER_FOREST_VARIATION
>   2859 #define INDEPENDENT_FOREST
>   2864 if SECURE_FOREST
>     2865-2909 if 1_PLAYER_GAME / 2_PLAYER_GAME / 3_PLAYER_GAME / 4_PLAYER_GAME / 5_PLAYER_GAME / ...
>     2911-2944 if INDEPENDENT_FOREST / else
>     2946-2961 if ONE_GENERATION: REPLACE_A
>     2963-2978 if TWO_GENERATION: REPLACE_B
>     2980-2995 if THREE_GENERATION: REPLACE_C
>     2997-3012 if FOUR_GENERATION: REPLACE_D
>     3014-3029 if FIVE_GENERATION: REPLACE_E
>     3031-3046 if SIX_GENERATION: REPLACE_F
>     3048-3063 if SEVEN_GENERATION: REPLACE_G
>     3065-3080 if EIGHT_GENERATION: REPLACE_H
>     3082-3088 create_terrain ORIGIN_PLACEHOLDER
>     3090-3096 create_terrain ORIGIN_PLACEHOLDER
>     3098-3104 create_terrain ORIGIN_PLACEHOLDER
>     3106-3112 create_terrain ORIGIN_PLACEHOLDER
>     3114-3120 create_terrain ORIGIN_PLACEHOLDER
>     3122-3128 create_terrain ORIGIN_PLACEHOLDER
>     3130-3136 create_terrain ORIGIN_PLACEHOLDER
>     3138-3144 create_terrain ORIGIN_PLACEHOLDER
>     3146-3152 create_terrain ORIGIN_PLACEHOLDER
>     3154-3160 create_terrain ORIGIN_PLACEHOLDER
>     3162-3168 create_terrain ORIGIN_PLACEHOLDER
>     3170-3176 create_terrain ORIGIN_PLACEHOLDER
>     3178-3184 create_terrain ORIGIN_PLACEHOLDER
>     3186-3192 create_terrain ORIGIN_PLACEHOLDER
>     3194-3200 create_terrain ORIGIN_PLACEHOLDER
>     3202-3208 create_terrain ORIGIN_PLACEHOLDER
>     3210-3216 create_terrain ORIGIN_PLACEHOLDER
>     3218-3224 create_terrain ORIGIN_PLACEHOLDER
>     3226-3232 create_terrain ORIGIN_PLACEHOLDER
>     3234-3240 create_terrain ORIGIN_PLACEHOLDER
>     3242-3248 create_terrain ORIGIN_PLACEHOLDER
>     3250-3256 create_terrain ORIGIN_PLACEHOLDER
>     3258-3264 create_terrain ORIGIN_PLACEHOLDER
>   ... more ...
> 5181-5191 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 5192-8983 <OBJECTS_GENERATION>: 145 blocks, 46 `if`
>
> Names that exist: AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF, INVALID_FOREST, VALID_FOREST.
>
> Actor areas that are taken: 1011 (MINING_CAMP), 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1310 (BARRACKS), 1320 (BLACKSMITH), 510 (FLAME_A), 514 (PLANT_DEAD), 101 (RELIC).
>
> Lines 2802 to 2811:
> ```rms
>   create_terrain BASE_FOREST
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 12
>     number_of_clumps 12
>     set_scale_by_groups
>     set_avoid_player_start_areas
>     height_limits 0 1
>     spacing_to_other_terrain_types 4
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 12 and is now 14. It is a share of the whole map, divided among the clumps, and only ground of `BASE_TERRAIN` can become wood. The number is my choice; change it as you like.

Instead of lines 2802 to 2811:
```rms
  create_terrain BASE_FOREST
  {
    base_terrain BASE_TERRAIN
    land_percent 14
    number_of_clumps 12
    set_scale_by_groups
    set_avoid_player_start_areas
    height_limits 0 1
    spacing_to_other_terrain_types 4
  }
```

---

### 122

> **They ask:** How do I keep relics apart without pushing everything else away?

**Vitruvius:** With `temp_min_distance_group_placement`. It counts only within its own block. `min_distance_group_placement` also holds for everything placed later, so a large number there leaves no room for what follows.

---

### 123

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The berry bushes should lie 15 to 19 tiles from the town.
>
> The script has 26,408 characters in 964 lines. What stands where:
> 1-25 before the first section: 0 blocks, 0 `if`
> 26-56 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 57-90 <LAND_GENERATION>: 5 blocks, 0 `if`
> 91-108 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 109-203 <TERRAIN_GENERATION>: 10 blocks, 0 `if`
> 204-964 <OBJECTS_GENERATION>: 41 blocks, 12 `if`
>   ... more ...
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
>     677-687 create_object BOAR for every player
>     690-712 create_object SHEEP for every player
>     713-735 create_object SHEEP for every player
>   737 endif of EW_DARK
>   740-753 create_object FORAGE for every player
>   756-771 create_object GOLD for every player
>   772-786 create_object GOLD for every player
>   789-802 create_object STONE for every player
>   804-831 create_object DEER for every player
>   833-848 create_object WOLF for every player
>   851-858 create_object DLC_DEADTREE for every player
>   860-871 create_object DLC_DEADTREE for every player
>   873-878 create_object DLC_DEADTREE
>   880-887 create_object GRAVE
>   889-896 create_object SKELETON
>   898-904 create_object RUINS
>   906-912 create_object RUINED_TEMPLE
>   914-919 create_object DLC_DEADTREE
>   921-928 create_object RELIC
>   930-939 create_object GOLD
>   941-950 create_object STONE
>   952-958 create_object DLC_ANIMALSKELETON
>   961-964 create_object DLC_VULTURE
>
> Names that exist: EQUALITY_C, EQUALITY_B, EQUALITY_A, EW_DEFAULT, EW_POST, EW_IMPERIAL, EW_CASTLE, EW_FEUDAL, EW_REVEALER = 851, EW_DARK, LUMBERJACK_MALE = 123, LUMBERJACK_FEMALE = 218, LAZY_VILLAGER = 1285, PH_PLAYER_OFF = 647, PH_NEUTRAL_OFF = 346, S_STRAGGLER = 1250.
>
> Actor areas that are taken: 1026 (ONGRID_PLACEHOLDER_2), 1030 (ONGRID_PLACEHOLDER_2), 1035 (ONGRID_PLACEHOLDER_2), 5100 (PH_NEUTRAL_OFF), 5101 (PH_NEUTRAL_OFF), 5103 (PH_NEUTRAL_OFF), 5104 (PH_NEUTRAL_OFF), 20 (HERDABLE_A), 1113 (HERDABLE_A), 21 (HERDABLE_B), 30 (LUREABLE_A), 2 (PH_PLAYER_OFF), 11 (S_STRAGGLER), 1300 (HOUSE), 6 (SHEEP), 10012 (GOLD).
>
> Lines 740 to 753:
> ```rms
> create_object FORAGE {
>   number_of_objects 6
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 9
>   max_distance_to_players 13
>   set_circular_placement
>   min_distance_group_placement 4
>   avoid_forest_zone 3
>   actor_area 11
>   actor_area_radius 11
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The ring was 9 to 13 tiles and is now 15 to 19. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

Instead of lines 740 to 753:
```rms
create_object FORAGE {
  number_of_objects 6
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 15
  max_distance_to_players 19
  set_circular_placement
  min_distance_group_placement 4
  avoid_forest_zone 3
  actor_area 11
  actor_area_radius 11
}
```

---

### 124

> **They ask:** Every player should have 2 deer here, not 4. Change the shore fishs from 30 to 45. The hills are too low.
>
> > *[Map of 5,827 characters, whole in the lesson itself.]*

**Vitruvius:** - **`create_object DEER`:** `number_of_objects` was 4 and is now 2. `set_place_for_every_player` gives it to all alike, so the game stays fair.
- **`create_object SHORE_FISH`:** `number_of_objects` was 30 and is now 45. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.
- **`create_elevation 5`:** the number behind `create_elevation` is the greatest height. It was 5 and is now 6. Hills on little ground cannot rise so high, so a few stay lower. The number is my choice; change it as you like.

**1.** This goes out:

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

and this comes in:

```rms
create_object DEER
{
number_of_objects 2
group_placement_radius 3
set_loose_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 13
max_distance_to_players 18
max_distance_to_other_zones 3
}
```

**2.** This goes out:

```rms
create_object SHORE_FISH
{
number_of_objects 30
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 5
min_distance_group_placement 3
}
```

and this comes in:

```rms
create_object SHORE_FISH
{
number_of_objects 45
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 5
min_distance_group_placement 3
}
```

**3.** This goes out:

```rms
create_elevation 5
{
base_terrain GRASS
number_of_clumps 3
number_of_tiles 300
set_scale_by_groups
set_scale_by_size
}
```

and this comes in:

```rms
create_elevation 6
{
base_terrain GRASS
number_of_clumps 3
number_of_tiles 300
set_scale_by_groups
set_scale_by_size
}
```

All else stays as it was. I have read it, not played it.

---

### 125

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Bring the gold farther from the towns.
>
> The script has 13,199 characters in 635 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-30 <LAND_GENERATION>: 2 blocks, 0 `if`
> 31-39 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 40-105 <TERRAIN_GENERATION>: 7 blocks, 1 `if`
> 106-602 <OBJECTS_GENERATION>: 23 blocks, 14 `if`
>   ... more ...
>   114-119 create_object VILLAGER for every player
>   120-139 if MEMORIES / CAMEL_ANIMAL: LEGIONARY, CAMEL_
>   140 #define NIC
>   141-145 dice: JUSTONE, JUSTTWO, JUSTTHREE
>   146 #define HOVINKO
>   147-152 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE, AVIAN_SQUAD_FOUR
>   154 #const STORMY_DOG 862
>   155-179 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / AVIAN_SQUAD_FOUR: HAWK, MACAW, STORMY_DOG
>   181-187 create_object DORADO
>   188-194 create_object TUNA
>   195-201 create_object SNAPPER
>   202-219 dice: 2 chances
>   221-227 create_object SHORE_FISH
>   228-233 create_object RELIC
>   234-237 dice: AMERICANSTYLE, EUROPEANSTYLE
>   239-247 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE and 1 more
>   249-251 if SPLITNOMAD / STANDARD_RESOURCES
>   253-268 if DEATH_MATCH / else
>   270-272 if SPLITNOMAD / STANDARD_RESOURCES
>   274-297 if DEATH_MATCH / else
>   299-301 if SPLITNOMAD / STANDARD_RESOURCES
>   303-317 if DEATH_MATCH / else
>   319-321 if SPLITNOMAD / STANDARD_RESOURCES
>   323-337 if DEATH_MATCH / else
>   339-341 if SPLITNOMAD / STANDARD_RESOURCES
>   343-355 if DEATH_MATCH / else
>   357-359 if SPLITNOMAD / STANDARD_RESOURCES
>   361-366 create_object SCOUT for every player
>   370-378 create_object SNAPPER
>   380-388 create_object FISH_DORADO
>   390-398 create_object TUNA
>   400-408 create_object MARLIN1
>   410-418 create_object MARLIN2
>   420-428 create_object SHORE_FISH
>   432-452 create_object GOLD
>   454-464 create_object STONE
>   466-478 create_object FORAGE for every player
>   480-489 create_object SHEEP for every player
>   491-498 create_object BOAR for every player
>   500-510 create_object SHEEP for every player
>   512-524 create_object GOLD for every player
>   526-538 create_object STONE for every player
>   540-549 create_object DEER for every player
>   550-555 dice: BAMBOO__, PALM__
>   557-599 if PALM__ / BAMBOO__: PALM_FOREST_TREE, BAMBOO_TREE
> 603-635 <CONNECTION_GENERATION>: 0 blocks, 1 `if`
>
> Names that exist: PALM__, BAMBOO__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT.
>
> Lines 512 to 524:
> ```rms
> create_object GOLD
> {
>   number_of_objects 5
>   number_of_groups 1
>   set_gaia_object_only
>   set_place_for_every_player
>   set_tight_grouping
>   terrain_to_place_on GRASS2
>   min_distance_to_players 9
>   max_distance_to_players 15
>   max_distance_to_other_zones 8
>   min_distance_group_placement 7
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The ring was 9 to 15 tiles and is now 15 to 21. I moved both numbers: if the least were greater than the most, nothing would be placed at all. The number is my choice; change it as you like.

Instead of lines 512 to 524:
```rms
create_object GOLD
{
  number_of_objects 5
  number_of_groups 1
  set_gaia_object_only
  set_place_for_every_player
  set_tight_grouping
  terrain_to_place_on GRASS2
  min_distance_to_players 15
  max_distance_to_players 21
  max_distance_to_other_zones 8
  min_distance_group_placement 7
}
```

---

### 126

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Every player should have 4 berry bushes here, not 6.
>
> The script has 15,150 characters in 755 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-34 <LAND_GENERATION>: 2 blocks, 0 `if`
> 35-755 <OBJECTS_GENERATION>: 29 blocks, 17 `if`
>   ... more ...
>   184-202 create_object TUNA
>   203-221 create_object SNAPPER
>   222-263 dice: 2 chances
>   265-271 create_object SHORE_FISH
>   272-277 create_object RELIC
>   278-281 dice: AMERICANSTYLE, EUROPEANSTYLE
>   283-291 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE and 1 more
>   293-295 if SPLITNOMAD / STANDARD_RESOURCES
>   297-312 if DEATH_MATCH / else
>   314-316 if SPLITNOMAD / STANDARD_RESOURCES
>   318-341 if DEATH_MATCH / else
>   343-345 if SPLITNOMAD / STANDARD_RESOURCES
>   347-361 if DEATH_MATCH / else
>   363-365 if SPLITNOMAD / STANDARD_RESOURCES
>   367-381 if DEATH_MATCH / else
>   383-385 if SPLITNOMAD / STANDARD_RESOURCES
>   387-399 if DEATH_MATCH / else
>   401-403 if SPLITNOMAD / STANDARD_RESOURCES
>   405-410 create_object SCOUT for every player
>   412-421 create_object SHEEP for every player
>   422-431 create_object SHEEP for every player
>   433-442 create_object SHEEP for every player
>   444-453 create_object DEER for every player
>   455-464 create_object BOAR for every player
>   466-475 create_object BOAR for every player
>   478-489 create_object GOLD for every player
>   492-503 create_object GOLD for every player
>   506-517 create_object STONE for every player
>   520-532 create_object STONE for every player
>   534-544 create_object FORAGE for every player
>   545-557 if LARGE_MAP: FORAGE
>   559-571 if HUGE_MAP: FORAGE
>   573-585 if GIGANTIC_MAP: FORAGE
>   587-590 dice: ISLAND_DECENT, ISLAND_BAD
>   592 if ISLAND_DECENT
>     594-613 create_object GOLD
>     615-634 create_object STONE
>   635 elseif ISLAND_BAD
>     637-656 create_object GOLD
>     658-677 create_object STONE
>   678 endif of ISLAND_DECENT
>   681 #define PALM__
>   684-692 create_object PALM_FOREST_TREE for every player
>   693-701 create_object PALM_FOREST_TREE for every player
>   702-755 if TINY_MAP / else
>
> Names that exist: PALM__, ISLAND_BAD, ISLAND_DECENT, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH.
>
> Lines 534 to 544:
> ```rms
> create_object FORAGE
> {
>   number_of_objects          6
>   group_placement_radius     3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    10
>   max_distance_to_players    12
>   min_distance_group_placement  6
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_objects` was 6 and is now 4. `set_place_for_every_player` gives it to all alike, so the game stays fair.

Instead of lines 534 to 544:
```rms
create_object FORAGE
{
  number_of_objects          4
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    12
  min_distance_group_placement  6
}
```

---

### 127

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: I want 8 relics instead of 3.
>
> The script has 33,773 characters in 986 lines. What stands where:
> 1-75 before the first section: 0 blocks, 2 `if`
> 76-92 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 93-164 <LAND_GENERATION>: 16 blocks, 1 `if`
> 165-174 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 175-178 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 179-449 <TERRAIN_GENERATION>: 53 blocks, 0 `if`
> 450-466 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 467-986 <OBJECTS_GENERATION>: 12 blocks, 5 `if`
>   468 if TERRAIN_DEBUGGING
>   469 else
>     470 #define PRELIMINARIES
>     471-488 if PRELIMINARIES: PLACEHOLDER_GENERIC
>     490 #include_drs includes/town_centres.inc
>     491 #include_drs includes/villagers.inc
>     492 #include_drs includes/scouts.inc
>     494 #include_drs includes/defend_wonder.inc
>     495 #include_drs includes/regicide.inc
>     496 #include_drs includes/capture_relic.inc
>     498-528 if NOMAD_START / else
>     530 if INFINITE_RESOURCES
>     531 else
>       532-599 create_object GOLD
>       601-609 create_object PLACEHOLDER_GENERIC
>       611-679 create_object GOLD
>       681-689 create_object PLACEHOLDER_GENERIC
>       691-758 create_object STONE
>       760-768 create_object PLACEHOLDER_GENERIC
>       770-784 create_object HUNTABLE_SMALL_B
>       786-800 create_object HUNTABLE_SMALL_B
>       802-816 create_object HUNTABLE_SMALL_B
>       818-832 create_object HUNTABLE_SMALL_B
>       834-904 create_object HUNTABLE_B
>     905 endif of INFINITE_RESOURCES
>     907-911 if DEATH_MATCH / else
>     913 #include_drs includes/neritic.inc
>     914 #include_drs includes/oysters.inc
>     916 #const FRESHWATER_COUNT 0
>     918 #include_drs includes/aquatic_freshwater.inc
>     920 #const SALTWATER_COUNT 0
>     922 #include_drs includes/aquatic_saltwater.inc
>     924-929 if DEATH_MATCH / else
>     931-953 create_object RELIC for every player
>     955 #include_drs includes/remote_resources.inc
>     957 #define EXTRA_STUFF
>     958-985 if EXTRA_STUFF: OUTPOST
>   986 endif of TERRAIN_DEBUGGING
>
> Names that exist: AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 0, LUREABLE_SPACING = 10, LUREABLE_GROUPS = 4, HERDABLE_STARTING_COUNT_FOUR, STONE_PRIMARY, STONE_PRIMARY_DISTANCE = 8, GOLD_PRIMARY, GOLD_PRIMARY_DISTANCE = 8, FORAGE_BUSH_PRIMARY, FORAGE_BUSH_PRIMARY_DISTANCE = 8, RESOURCE_RESTRICTION = 1, RESOURCE_SPACING_FAR = 10.
>
> Actor areas that are taken: 7000 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1011 (GOLD), 11011 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1040 (HUNTABLE_SMALL_B), 1045 (HUNTABLE_B).
>
> Lines 931 to 953:
> ```rms
>     create_object RELIC
>     {
>       set_place_for_every_player
>       set_gaia_object_only
>       number_of_objects 3
>       min_distance_to_players 14
>       max_distance_to_players 24
>       temp_min_distance_group_placement 18
>       layer_to_place_on CONNECTION_BLEND
>
>       min_distance_group_placement 1
>       max_distance_to_other_zones 8
>       avoid_forest_zone 1
>       avoid_cliff_zone 1
>       min_distance_to_map_edge 2
>
>       actor_area 1011
>       actor_area_radius 2
>
>       avoid_actor_area 10102 /* Minimum Primary Forage Bush Distance */
>       avoid_actor_area 10202 /* Minimum Primary Gold Distance */
>       avoid_actor_area 10302 /* Minimum Primary Stone Distance */
>     }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_objects` was 3 and is now 8.

Instead of lines 931 to 953:
```rms
    create_object RELIC
    {
      set_place_for_every_player
      set_gaia_object_only
      number_of_objects 8
      min_distance_to_players 14
      max_distance_to_players 24
      temp_min_distance_group_placement 18
      layer_to_place_on CONNECTION_BLEND

      min_distance_group_placement 1
      max_distance_to_other_zones 8
      avoid_forest_zone 1
      avoid_cliff_zone 1
      min_distance_to_map_edge 2

      actor_area 1011
      actor_area_radius 2

      avoid_actor_area 10102 /* Minimum Primary Forage Bush Distance */
      avoid_actor_area 10202 /* Minimum Primary Gold Distance */
      avoid_actor_area 10302 /* Minimum Primary Stone Distance */
    }
```

---

### 128

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Bring the deer nearer to the towns.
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

**Vitruvius:** The ring was 18 to 24 tiles and is now 14 to 20. I moved both numbers: if the least were greater than the most, nothing would be placed at all. The number is my choice; change it as you like.

Instead of lines 896 to 906:
```rms
create_object DEER
{
  number_of_objects        4
  group_placement_radius      3
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      14
  max_distance_to_players      20
  min_distance_group_placement  9
}
```

---

### 129

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The relics must lie at least 28 tiles from every town. Every player should have 7 sheep here, not 4. Every player should have 3 boars here, not 2.
>
> The script has 30,736 characters in 1,544 lines. What stands where:
> 1-17 before the first section: 0 blocks, 2 `if`
> 18-79 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 80-1058 <LAND_GENERATION>: 38 blocks, 2 `if`
> 1059-1080 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 1081-1155 <TERRAIN_GENERATION>: 9 blocks, 0 `if`
> 1156-1198 <CONNECTION_GENERATION>: 0 blocks, 2 `if`
> 1199-1544 <OBJECTS_GENERATION>: 24 blocks, 5 `if`
>     1201 #const SEA_TOWER 785
>     1202 #const JUNK_SHIP 15
>     1203 #const PERCH_FISH 53
>     1204 #const OUTLAW 158
>     1205 #const ICE_PATCH 728
>     1206 #const FLAT_BOAT 438
>     1209 #const REED_TREE 1350
>     1210-1219 if DE_AVAILABLE: REED_TREE
>     1221-1234 if DE_AVAILABLE / else: DLC_COW, TOWN_CENTER
>     1236-1244 create_object SEA_TOWER for every player
>     1246-1252 create_object VILLAGER for every player
>     1255-1260 create_object ABGAL for every player
>     1263-1269 create_object RELIC for every player
>     1272-1280 if REGICIDE: KING
>     1283 if DE_AVAILABLE
>       1284-1293 create_object FORAGE for every player
>       1294-1303 create_object GOLD for every player
>       1304-1313 create_object STONE for every player
>       1314-1324 create_object OAKTREE for every player
>     1325 elseif UP_EXTENSION
>       1326-1334 create_object FORAGE for every player
>       1335-1343 create_object GOLD for every player
>       1344-1352 create_object STONE for every player
>     1353 else
>       1354-1364 create_object FORAGE for every player
>       1365-1378 create_object GOLD for every player
>       1379-1390 create_object STONE for every player
>     1391 endif of DE_AVAILABLE
>     1394-1403 create_object SHEEP for every player
>     1406-1414 create_object BOAR for every player
>     1418-1424 create_object DORADO
>     1425-1431 create_object MARLIN1
>     1434-1439 create_object MAP_REVEALER for every player
>     1440 #const ROCK_KOTH 40
>     1441-1446 create_object MAP_REVEALER for every player
>     1447-1458 create_object GOLD
>     1459-1469 if NO_CENTER / else: OUTLAW
>     1472-1476 create_object MACAW
>     1480-1492 create_object SEA_ROCKS_1
>     1494-1506 create_object SEA_ROCKS_2
>     1508-1544 if DE_AVAILABLE / else: SEA_ROCKS_2, SEA_ROCKS_1, SHIPWRECK, SHIPWRECK2
>   1544 endif of DE_AVAILABLE
>
> Names that exist: ROCK_KOTH = 40, REED_TREE = 1350, FLAT_BOAT = 438, ICE_PATCH = 728, OUTLAW = 158, PERCH_FISH = 53, JUNK_SHIP = 15, SEA_TOWER = 785, DLC_WETBEACH = 107, NO_CENTER, 2v2v2v2, 4v4, 2v2v2, 3v3, 12%_H, 12%_G.
>
> Lines 1263 to 1269:
> ```rms
> create_object RELIC
> {
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 13
>   max_distance_to_players 15
> }
> ```
>
> Lines 1394 to 1403:
> ```rms
> create_object SHEEP
> {
>    number_of_objects 4
>    set_loose_grouping
>    set_gaia_object_only
>    set_place_for_every_player
>    min_distance_to_players 8
>    max_distance_to_players 16
>    set_circular_placement
> }
> ```
>
> Lines 1406 to 1414:
> ```rms
> create_object BOAR
> {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 12
>   set_circular_placement
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_object RELIC`:** `min_distance_to_players` was 13 and is now 28. It is measured from the middle of each player's land. On a small map, too great a distance leaves no room and relics go missing, so count them on the smallest size you play.
- **`create_object SHEEP`:** `number_of_objects` was 4 and is now 7. `set_place_for_every_player` gives it to all alike, so the game stays fair.
- **`create_object BOAR`:** `number_of_objects` was 2 and is now 3. `set_place_for_every_player` gives it to all alike, so the game stays fair.

Instead of lines 1263 to 1269:
```rms
create_object RELIC
{
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 28
  max_distance_to_players 15
}
```

Instead of lines 1394 to 1403:
```rms
create_object SHEEP
{
   number_of_objects 7
   set_loose_grouping
   set_gaia_object_only
   set_place_for_every_player
   min_distance_to_players 8
   max_distance_to_players 16
   set_circular_placement
}
```

Instead of lines 1406 to 1414:
```rms
create_object BOAR
{
  number_of_objects 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 12
  set_circular_placement
}
```

---

[Next page](tune_v1_07.md)
