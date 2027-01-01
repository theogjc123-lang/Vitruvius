# For the next class: small wishes about a real map, number by number, page 10 of 30

### 194

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Keep `OUTSIDE_FOREST` 12 tiles away from the middle of the towns.
>
> The script has 220,855 characters in 7,980 lines. What stands where:
> 1-1927 before the first section: 0 blocks, 75 `if`
> 1928-2240 <PLAYER_SETUP>: 0 blocks, 7 `if`
> 2241-2891 <LAND_GENERATION>: 14 blocks, 0 `if`
> 2892-2957 <ELEVATION_GENERATION>: 3 blocks, 0 `if`
> 2958-2992 <CLIFF_GENERATION>: 0 blocks, 1 `if`
> 2993-3867 <TERRAIN_GENERATION>: 90 blocks, 1 `if`
>   ... more ...
>     3469-3476 create_terrain POND_OVERLAY
>     3478-3485 create_terrain POND_OVERLAY
>     3487-3494 create_terrain POND_OVERLAY
>     3496-3503 create_terrain POND_OVERLAY
>     3505-3512 create_terrain POND_OVERLAY
>     3514-3521 create_terrain POND_OVERLAY
>     3523-3530 create_terrain POND_OVERLAY
>     3532-3539 create_terrain POND_OVERLAY
>     3541-3548 create_terrain POND_OVERLAY
>     3550-3557 create_terrain POND_OVERLAY
>     3559-3566 create_terrain POND_OVERLAY
>     3568-3575 create_terrain POND_OVERLAY
>     3577-3584 create_terrain POND_OVERLAY
>     3586-3593 create_terrain POND_OVERLAY
>     3595-3602 create_terrain POND_OVERLAY
>     3604-3611 create_terrain POND_OVERLAY
>     3613-3620 create_terrain POND_OVERLAY
>     3622-3629 create_terrain POND_OVERLAY
>     3631-3638 create_terrain POND_OVERLAY
>   3639 endif of COLLAPSE
>   3641-3649 create_terrain MIDDLE_TERRAIN_BLEND
>   3651-3657 create_terrain WATER_B
>   3659-3667 create_terrain BEACH_TERRAIN
>   3669-3674 create_terrain WATER_A
>   3676-3682 create_terrain WATER_B
>   3684-3690 create_terrain WATER_C
>   3692-3700 create_terrain WATER_A
>   3702-3710 create_terrain WATER_A
>   3712-3718 create_terrain PLACEHOLDER_TERRAIN
>   3720-3728 create_terrain WATER_A
>   3730-3738 create_terrain WATER_A
>   3740-3745 create_terrain WATER_C
>   3747-3755 create_terrain WATER_A
>   3757-3765 create_terrain WATER_B
>   3767-3775 create_terrain TERRAIN_SHALLOWS
>   3777-3785 create_terrain TERRAIN_SHALLOWS
>   3787-3795 create_terrain TERRAIN_SHALLOWS
>   3797-3804 create_terrain OUTSIDE_FOREST
>   3806-3814 create_terrain BASE_FOREST
>   3816-3823 create_terrain BASE_FOREST_BLEND
>   3825-3831 create_terrain BASE_FOREST_VARIATION_A
>   3833-3839 create_terrain BASE_FOREST_VARIATION_B
>   3841-3848 create_terrain OUTSIDE_TERRAIN_BLEND
>   3850-3857 create_terrain MIDDLE_TERRAIN
>   3859-3866 create_terrain FIRST_TRANSITION
> 3868-7980 <OBJECTS_GENERATION>: 135 blocks, 62 `if`
>
> Names that exist: AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF, LIMIT_GENERATION, TOWN_HERDABLE.
>
> Actor areas that are taken: 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1300 (HOUSE), 1310 (BARRACKS), 1320 (BLACKSMITH), 501 (PH_LAND_ON), 503 (PH_WATER_ON), 504 (PH_WATER_ON), 505 (MOUNTAIN_GRASS_A), 101 (RELIC).
>
> Lines 3797 to 3804:
> ```rms
>   create_terrain OUTSIDE_FOREST
>   {
>     base_terrain OUTSIDE_TERRAIN
>     land_percent 4
>     number_of_clumps 32
>     set_scale_by_groups
>     spacing_to_other_terrain_types 1
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `set_avoid_player_start_areas 12` keeps this wood about 12 tiles from the middle of each player's land. The number behind it works only in the Definitive Edition.

Instead of lines 3797 to 3804:
```rms
  create_terrain OUTSIDE_FOREST
  {
    base_terrain OUTSIDE_TERRAIN
    land_percent 4
    number_of_clumps 32
    set_scale_by_groups
    spacing_to_other_terrain_types 1
    set_avoid_player_start_areas 12
  }
```

---

### 195

> **They ask:** Fewer berry bushes for every player. Each pile of this gold should hold 200 more. Make these stone piles poorer, but keep their number.
>
> > *[Map of 5,828 characters, whole in the lesson itself.]*

**Vitruvius:** - **`create_object FORAGE`:** `number_of_objects` was 5 and is now 3. `set_place_for_every_player` gives it to all alike, so the game stays fair. The number is my choice; change it as you like.
- **`create_object GOLD`:** `resource_delta 200` changes what each pile holds; the number of piles stays. Look at it in a real game, for a test from the scenario editor does not show it.
- **`create_object STONE`:** `resource_delta -100` changes what each pile holds; the number of piles stays. Look at it in a real game, for a test from the scenario editor does not show it. The number is my choice; change it as you like.

**1.** This goes out:

```rms
create_object FORAGE
{
number_of_objects 5
number_of_groups 1
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 10
max_distance_to_players 12
min_distance_group_placement 6
}
```

and this comes in:

```rms
create_object FORAGE
{
number_of_objects 3
number_of_groups 1
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 10
max_distance_to_players 12
min_distance_group_placement 6
}
```

**2.** This goes out:

```rms
create_object GOLD
{
number_of_objects 6
number_of_groups 2
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 12
max_distance_to_players 15
min_distance_group_placement 7
temp_min_distance_group_placement 9
}
```

and this comes in:

```rms
create_object GOLD
{
number_of_objects 6
number_of_groups 2
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 12
max_distance_to_players 15
min_distance_group_placement 7
temp_min_distance_group_placement 9
resource_delta 200
}
```

**3.** This goes out:

```rms
create_object STONE
{
number_of_objects 4
number_of_groups 2
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 14
max_distance_to_players 17
min_distance_group_placement 7
temp_min_distance_group_placement 9
}
```

and this comes in:

```rms
create_object STONE
{
number_of_objects 4
number_of_groups 2
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 14
max_distance_to_players 17
min_distance_group_placement 7
temp_min_distance_group_placement 9
resource_delta -100
}
```

All else stays as it was. I have read it, not played it.

---

### 196

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Fewer hills, but the same ground for all of them together.
>
> The script has 14,702 characters in 718 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-18 <LAND_GENERATION>: 1 blocks, 0 `if`
> 19-27 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>   20-26 create_elevation 1
> 28-58 <TERRAIN_GENERATION>: 3 blocks, 1 `if`
> 59-718 <OBJECTS_GENERATION>: 24 blocks, 28 `if`
>
> Names that exist: PALM__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 20 to 26:
> ```rms
> create_elevation 1
> {
>   base_terrain GRASS
>   number_of_tiles 1250
>   number_of_clumps 32
>   set_scale_by_groups
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_clumps` was 32 and is now 16. `number_of_tiles` stays and is divided among them, so each hill is broader now. `set_scale_by_groups` raises the number of hills on larger maps, but not the ground they share. The number is my choice; change it as you like.

Instead of lines 20 to 26:
```rms
create_elevation 1
{
  base_terrain GRASS
  number_of_tiles 1250
  number_of_clumps 16
  set_scale_by_groups
}
```

---

### 197

> **They ask:** Every player should have 6 gold piles here, not 5. A little more stone for every player. Let the relics in the field grow with the number of players.
>
> > *[Map of 7,168 characters, whole in the lesson itself.]*

**Vitruvius:** - **`create_object GOLD`:** `number_of_objects` was 5 and is now 6. `set_place_for_every_player` gives it to all alike, so the game stays fair.
- **`create_object STONE`:** `number_of_objects` was 5 and is now 8. `set_place_for_every_player` gives it to all alike, so the game stays fair. The number is my choice; change it as you like.
- **`create_object RELIC`:** `set_scaling_to_player_number` multiplies `number_of_objects`: twice for two players, eight times for eight. So your number now counts for **one** player; make it smaller if that is too much.

**1.** This goes out:

```rms
create_object GOLD {
  number_of_objects 5
  number_of_groups 1
  set_gaia_object_only
  set_place_for_every_player
  set_tight_grouping
  terrain_to_place_on GRASS2
  min_distance_to_players 9
  max_distance_to_players 15
  max_distance_to_other_zones 8
  min_distance_group_placement 7
}
```

and this comes in:

```rms
create_object GOLD {
  number_of_objects 6
  number_of_groups 1
  set_gaia_object_only
  set_place_for_every_player
  set_tight_grouping
  terrain_to_place_on GRASS2
  min_distance_to_players 9
  max_distance_to_players 15
  max_distance_to_other_zones 8
  min_distance_group_placement 7
}
```

**2.** This goes out:

```rms
create_object STONE {
  number_of_objects 5
  number_of_groups 1
  set_gaia_object_only
  set_place_for_every_player
  set_tight_grouping
  terrain_to_place_on GRASS2
  min_distance_to_players 9
  max_distance_to_players 18
  max_distance_to_other_zones 6
  min_distance_group_placement 7
}
```

and this comes in:

```rms
create_object STONE {
  number_of_objects 8
  number_of_groups 1
  set_gaia_object_only
  set_place_for_every_player
  set_tight_grouping
  terrain_to_place_on GRASS2
  min_distance_to_players 9
  max_distance_to_players 18
  max_distance_to_other_zones 6
  min_distance_group_placement 7
}
```

**3.** This goes out:

```rms
create_object RELIC
{
  number_of_objects 5
  min_distance_to_players 25
  set_gaia_object_only
  temp_min_distance_group_placement 25
}
```

and this comes in:

```rms
create_object RELIC
{
  number_of_objects 5
  min_distance_to_players 25
  set_gaia_object_only
  temp_min_distance_group_placement 25
  set_scaling_to_player_number
}
```

All else stays as it was. I have read it, not played it.

---

### 198

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Change `BASE_FOREST` from 8 to 5 percent.
>
> The script has 55,549 characters in 1,866 lines. What stands where:
> 1-78 before the first section: 0 blocks, 2 `if`
> 79-95 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 96-872 <LAND_GENERATION>: 52 blocks, 8 `if`
> 873-891 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 892-895 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 896-1302 <TERRAIN_GENERATION>: 72 blocks, 0 `if`
>   ... more ...
>   950-956 create_terrain PLACEHOLDER_TERRAIN_E
>   958-964 create_terrain PLACEHOLDER_TERRAIN_E
>   966-972 create_terrain PLACEHOLDER_TERRAIN_E
>   974-981 create_terrain WATER_SHALLOW
>   983-989 create_terrain SHALLOWS
>   991-997 create_terrain WATER_SHALLOW
>   999-1006 create_terrain PLACEHOLDER_TERRAIN_E
>   1008-1015 create_terrain WATER_SHALLOW
>   1017-1023 create_terrain SHALLOWS
>   1025-1031 create_terrain WATER_SHALLOW
>   1033-1040 create_terrain LOCH_TERRAIN
>   1042-1049 create_terrain BASE_TERRAIN
>   1051-1058 create_terrain PLACEHOLDER_TERRAIN_A
>   1060-1066 create_terrain SEABED_TERRAIN
>   1068-1074 create_terrain SEABED_TERRAIN
>   1076-1082 create_terrain WATER_SHALLOW
>   1084-1091 create_terrain PLACEHOLDER_TERRAIN_A
>   1093-1099 create_terrain SHALLOWS
>   1101-1107 create_terrain SHALLOWS
>   1109-1115 create_terrain WATER_SHALLOW
>   1117-1125 create_terrain WATER_MEDIUM
>   1127-1134 create_terrain PLACEHOLDER_TERRAIN_A
>   1136-1143 create_terrain LOCH_TERRAIN
>   1145-1152 create_terrain LOCH_TERRAIN
>   1154-1160 create_terrain LOCH_TERRAIN
>   1162-1168 create_terrain LOCH_TERRAIN
>   1170 create_terrain SPAWN_TERRAIN
>   1171 create_terrain SPAWN_TERRAIN
>   1172 create_terrain SPAWN_TERRAIN
>   1173 create_terrain SPAWN_TERRAIN
>   1174 create_terrain SPAWN_TERRAIN
>   1175 create_terrain SPAWN_TERRAIN
>   1176 create_terrain SPAWN_TERRAIN
>   1177 create_terrain SPAWN_TERRAIN
>   1179-1189 create_terrain BASE_FOREST
>   1191-1198 create_terrain BASE_BLEND_A
>   1200-1207 create_terrain BASE_BLEND_B
>   1209-1216 create_terrain BASE_BLEND_C
>   1218-1225 create_terrain BASE_BLEND_D
>   1227-1234 create_terrain BASE_BLEND_E
>   1236-1244 create_terrain LOCH_BLEND_A
>   1246-1254 create_terrain LOCH_BLEND_B
>   1256-1264 create_terrain LOCH_BLEND_C
>   1266-1274 create_terrain LOCH_BLEND_D
>   1276-1284 create_terrain LOCH_BLEND_D
> 1303-1866 <OBJECTS_GENERATION>: 18 blocks, 5 `if`
>
> Names that exist: AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 1024, HUNTABLE_SMALL_PLACEMENT_ID = 10205, HUNTABLE_SMALL_TIGHT_GROUPING, HUNTABLE_SMALL_GROUPS = 1, HUNTABLE_SMALL_COUNT = 6, HERDABLE_CAA_A = 7003, HERDABLE_STARTING_COUNT_FOUR, STONE_PRIMARY, STONE_PRIMARY_ZONE_DISTANCE = 14, GOLD_SECONDARY, GOLD_SECONDARY_ZONE_DISTANCE = 14, GOLD_PRIMARY.
>
> Actor areas that are taken: 7000 (PLACEHOLDER_GENERIC), 7001 (PLACEHOLDER_GENERIC), 7002 (PLACEHOLDER_GENERIC), 7003 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1500 (RELIC), 8000 (ROCK_A), 8001 (ROCK_A), 8002 (ROCK_A), 8003 (PLACEHOLDER_GENERIC).
>
> Lines 1179 to 1189:
> ```rms
>   create_terrain BASE_FOREST
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 8
>     number_of_clumps 24
>     set_scale_by_groups
>     set_avoid_player_start_areas
>     spacing_to_specific_terrain LOCH_TERRAIN 4
>     spacing_to_specific_terrain LOCH_FOREST 4
>     terrain_mask 2
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 8 and is now 5. It is a share of the whole map, divided among the clumps, and only ground of `BASE_TERRAIN` can become wood.

Instead of lines 1179 to 1189:
```rms
  create_terrain BASE_FOREST
  {
    base_terrain BASE_TERRAIN
    land_percent 5
    number_of_clumps 24
    set_scale_by_groups
    set_avoid_player_start_areas
    spacing_to_specific_terrain LOCH_TERRAIN 4
    spacing_to_specific_terrain LOCH_FOREST 4
    terrain_mask 2
  }
```

---

### 199

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Give the lands of the players 21 percent of the map, not 30. Keep the relics 32 tiles apart.
>
> The script has 13,129 characters in 636 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-27 <LAND_GENERATION>: 2 blocks, 0 `if`
>   8 base_terrain WATER
>   10-15 create_player_lands
>   17-25 create_land
> 28-49 <TERRAIN_GENERATION>: 2 blocks, 0 `if`
> 50-636 <OBJECTS_GENERATION>: 26 blocks, 16 `if`
>   50 #define TCMODE
>   51-57 create_object TOWN_CENTER for every player
>   57 #define INGENTING #define NORMALVILLS
>   58-63 create_object VILLAGER for every player
>   64-83 if MEMORIES / CAMEL_ANIMAL: LEGIONARY, CAMEL_
>   84 #define NIC
>   85-89 dice: JUSTONE, JUSTTWO, JUSTTHREE
>   90 #define HOVINKO
>   91-96 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE, AVIAN_SQUAD_FOUR
>   98 #const STORMY_DOG 862
>   99-123 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / AVIAN_SQUAD_FOUR: HAWK, MACAW, STORMY_DOG
>   125-131 create_object DORADO
>   132-138 create_object TUNA
>   139-145 create_object SNAPPER
>   146-163 dice: 2 chances
>   165-171 create_object SHORE_FISH
>   172-178 dice: CAPTAINFINGRAND, CAPTAINFINGOOD, CAPTAINFINDECENT, CAPTAINFINBAD, CAPTAINFINOUCH
>   180-198 create_object DORADO
>   199-217 create_object TUNA
>   218-236 create_object SNAPPER
>   237-278 dice: 2 chances
>   280-286 create_object SHORE_FISH
>   287-292 create_object RELIC
>   293-296 dice: AMERICANSTYLE, EUROPEANSTYLE
>   298-306 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE and 1 more
>   308-310 if SPLITNOMAD / STANDARD_RESOURCES
>   312-327 if DEATH_MATCH / else
>   329-331 if SPLITNOMAD / STANDARD_RESOURCES
>   333-356 if DEATH_MATCH / else
>   358-360 if SPLITNOMAD / STANDARD_RESOURCES
>   362-376 if DEATH_MATCH / else
>   378-380 if SPLITNOMAD / STANDARD_RESOURCES
>   382-396 if DEATH_MATCH / else
>   398-400 if SPLITNOMAD / STANDARD_RESOURCES
>   402-414 if DEATH_MATCH / else
>   416-418 if SPLITNOMAD / STANDARD_RESOURCES
>   420-425 create_object SCOUT for every player
>   427-436 create_object SHEEP for every player
>   437-446 create_object SHEEP for every player
>   448-457 create_object SHEEP for every player
>   459-468 create_object DEER for every player
>   470-479 create_object BOAR for every player
>   481-490 create_object BOAR for every player
>   493-504 create_object GOLD for every player
>   507-518 create_object GOLD for every player
>   ... more ...
>
> Names that exist: BAMBOO__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 10 to 15:
> ```rms
> create_player_lands
> {
>      terrain_type GRASS3
> land_percent 30
>      base_size 16
> }
> ```
>
> Lines 287 to 292:
> ```rms
> create_object RELIC
> {
>    number_of_objects            5
>    min_distance_to_players     25
>    temp_min_distance_group_placement 20
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_player_lands`:** `land_percent` was 30 and is now 21. That is for all players together: with eight, each has an eighth of it.
- **`create_object RELIC`:** `temp_min_distance_group_placement` was 20 and is now 32. It keeps the relics apart from each other, and troubles nothing that is placed later.

Instead of lines 10 to 15:
```rms
create_player_lands
{
     terrain_type GRASS3
land_percent 21
     base_size 16
}
```

Instead of lines 287 to 292:
```rms
create_object RELIC
{
   number_of_objects            5
   min_distance_to_players     25
   temp_min_distance_group_placement 32
}
```

---

### 200

> **They ask:** Every player should have 4 berry bushes here, not 6. Each pile of this stone should hold 100 less. Let the gold in the field grow with the number of players.
>
> > *[Map of 5,215 characters, whole in the lesson itself.]*

**Vitruvius:** - **`create_object FORAGE`:** `number_of_objects` was 6 and is now 4. `set_place_for_every_player` gives it to all alike, so the game stays fair.
- **`create_object STONE`:** `resource_delta -100` changes what each pile holds; the number of piles stays. Look at it in a real game, for a test from the scenario editor does not show it.
- **`create_object GOLD`:** `set_scaling_to_player_number` multiplies `number_of_groups`: twice for two players, eight times for eight. So your number now counts for **one** player; make it smaller if that is too much.

**1.** This goes out:

```rms
create_object FORAGE
{
number_of_objects 6
number_of_groups 1
set_tight_grouping
group_placement_radius 3
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 10
max_distance_to_players 12
min_distance_group_placement 6
}
```

and this comes in:

```rms
create_object FORAGE
{
number_of_objects 4
number_of_groups 1
set_tight_grouping
group_placement_radius 3
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 10
max_distance_to_players 12
min_distance_group_placement 6
}
```

**2.** This goes out:

```rms
create_object STONE
{
number_of_objects 5
number_of_groups 2
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 15
max_distance_to_players 25
min_distance_group_placement 8
max_distance_to_other_zones 7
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
min_distance_to_players 15
max_distance_to_players 25
min_distance_group_placement 8
max_distance_to_other_zones 7
resource_delta -100
}
```

**3.** This goes out:

```rms
create_object GOLD
{
number_of_objects 12
number_of_groups 1
set_tight_grouping
set_gaia_object_only
terrain_to_place_on DESERT
}
```

and this comes in:

```rms
create_object GOLD
{
number_of_objects 12
number_of_groups 1
set_tight_grouping
set_gaia_object_only
terrain_to_place_on DESERT
set_scaling_to_player_number
}
```

All else stays as it was. I have read it, not played it.

---

### 201

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: `PALM_DESERT` should stand in 24 pieces, not 12.
>
> The script has 12,109 characters in 588 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-19 <LAND_GENERATION>: 1 blocks, 0 `if`
> 20-21 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 22-85 <TERRAIN_GENERATION>: 6 blocks, 1 `if`
>   23-41 create_terrain GRASS2
>   42-49 create_terrain PALM_DESERT
>   50-58 create_terrain JUNGLE
>   59-64 create_terrain MED_WATER
>   65-71 create_terrain DIRT
>   72-78 create_terrain DIRT
>   78 #define STANDARD_RESOURCES
>   79-81 if TINY_MAP / SMALL_MAP
>   82 #define TEAM_RANDOM
> 86-580 <OBJECTS_GENERATION>: 24 blocks, 16 `if`
> 581-588 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: PALM__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 42 to 49:
> ```rms
> create_terrain PALM_DESERT
> {
>   base_terrain DESERT
>   land_percent 2
>   number_of_clumps 12
>   set_scale_by_groups
>   set_avoid_player_start_areas
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_clumps` was 12 and is now 24. The trees stay about as many: the same ground is divided into more pieces, so each is smaller. `set_scale_by_groups` still multiplies the number on larger maps.

Instead of lines 42 to 49:
```rms
create_terrain PALM_DESERT
{
  base_terrain DESERT
  land_percent 2
  number_of_clumps 24
  set_scale_by_groups
  set_avoid_player_start_areas
}
```

---

### 202

> **They ask:** I want 9 relics instead of 5. More hills, but the same ground for all of them together. I want 5 to 7 cliffs.
>
> > *[Map of 5,565 characters, whole in the lesson itself.]*

**Vitruvius:** - **`create_object RELIC`:** `number_of_objects` was 5 and is now 9.
- **`create_elevation 7`:** `number_of_clumps` was 20 and is now 40. `number_of_tiles` stays and is divided among them, so each hill is smaller now. The number is my choice; change it as you like.
- **The cliffs:** now there are 5 to 7. The second number is 8 on purpose: **the greatest number is never reached**, so one writes one more than one wants. Cliffs do not grow with the map.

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
number_of_objects 9
min_distance_to_players 25
min_distance_group_placement 5
temp_min_distance_group_placement 20
}
```

**2.** This goes out:

```rms
create_elevation 7
{
base_terrain DIRT
number_of_clumps 20
number_of_tiles 2500
set_scale_by_groups
set_scale_by_size
}
```

and this comes in:

```rms
create_elevation 7
{
base_terrain DIRT
number_of_clumps 40
number_of_tiles 2500
set_scale_by_groups
set_scale_by_size
}
```

**3.** This goes out:

```rms
min_number_of_cliffs 30
max_number_of_cliffs 45
```

and this comes in:

```rms
min_number_of_cliffs 5
max_number_of_cliffs 8
```

All else stays as it was. I have read it, not played it.

---

### 203

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Every player should have 9 berry bushes here, not 6.
>
> The script has 27,362 characters in 1,284 lines. What stands where:
> 1-9 before the first section: 0 blocks, 0 `if`
> 10-13 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 14-77 <LAND_GENERATION>: 1 blocks, 0 `if`
> 78-395 <TERRAIN_GENERATION>: 6 blocks, 5 `if`
> 396-1202 <OBJECTS_GENERATION>: 42 blocks, 19 `if`
>   400-406 create_object TOWN_CENTER for every player
>   408-413 create_object VILLAGER for every player
>   415-421 create_object SCOUT for every player
>   423-428 create_object RELIC
>   432-455 if REGICIDE: VILLAGER, KING, CASTLE
>   459-470 create_object FORAGE for every player
>   474-485 create_object GOLD for every player
>   489-500 create_object GOLD for every player
>   504-515 create_object GOLD for every player
>   519-530 create_object STONE for every player
>   534-545 create_object STONE for every player
>   549-561 if TINY_MAP: GOLD
>   563-574 if SMALL_MAP: GOLD
>   576-588 if MEDIUM_MAP: GOLD
>   590-602 if LARGE_MAP: GOLD
>   604-616 if HUGE_MAP: GOLD
>   618-630 if GIGANTIC_MAP: GOLD
>   634-646 if TINY_MAP: STONE
>   648-660 if SMALL_MAP: STONE
>   662-674 if MEDIUM_MAP: STONE
>   676-688 if LARGE_MAP: STONE
>   690-702 if HUGE_MAP: STONE
>   704-716 if GIGANTIC_MAP: STONE
>   718-730 if LARGE_MAP: FORAGE
>   732-744 if HUGE_MAP: FORAGE
>   746-758 if GIGANTIC_MAP: FORAGE
>   760-768 create_object WOLF for every player
>   770-780 create_object WOLF
>   784-792 create_object SHEEP for every player
>   794-803 create_object SHEEP for every player
>   805-815 create_object DEER for every player
>   817-825 create_object BOAR for every player
>   827-834 create_object BOAR for every player
>   838-845 if GOLDENHILL / else
>   847-874 create_object RELIC
>   878-883 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE, WHAT_IS_THAT
>   885-930 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / WHAT_IS_THAT: HAWK, MACAW, STORMY_DOG
>   932-980 if DESERT_MAP / ALPINE_MAP / FROZEN_MAP / ASIAN_MAP / TROPICAL_MAP / ...: PALMTREE, PINETREE, SNOWPINETREE, BAMBOO_TREE and 1 more
>   984 if DESERT_MAP
>     985-991 create_object DORADO
>     992-998 create_object SNAPPER
>   999 elseif ALPINE_MAP
>     1000-1006 create_object SALMON
>     1007-1013 create_object SNAPPER
>   1014 elseif FROZEN_MAP
>   ... more ...
> 1203-1223 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 1224-1233 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 1234-1284 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: STORMY_DOG = 862, WHAT_IS_THAT, AVIAN_SQUAD_THREE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_ONE, RELICBAD, RELICFEW, RELICCOOL, TROPICAL_MAP, FROZEN_MAP, ASIAN_MAP, ALPINE_MAP, DESERT_MAP.
>
> Lines 459 to 470:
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
>   max_distance_to_other_zones 7
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_objects` was 6 and is now 9. `set_place_for_every_player` gives it to all alike, so the game stays fair.

Instead of lines 459 to 470:
```rms
create_object FORAGE
{
  number_of_objects          9
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    12
  min_distance_group_placement  6
  max_distance_to_other_zones 7
}
```

---

### 204

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The relics must lie at least 35 tiles from every town.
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
> Lines 573 to 579:
> ```rms
> create_object RELIC
> {
>    number_of_objects             5
>    min_distance_to_players       25
>    temp_min_distance_group_placement 20
> place_on_specific_land_id     21
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `min_distance_to_players` was 25 and is now 35. It is measured from the middle of each player's land. On a small map, too great a distance leaves no room and relics go missing, so count them on the smallest size you play.

Instead of lines 573 to 579:
```rms
create_object RELIC
{
   number_of_objects             5
   min_distance_to_players       35
   temp_min_distance_group_placement 20
place_on_specific_land_id     21
}
```

---

### 205

> **They ask:** Fewer deer for every player.
>
> > *[Map of 10,635 characters, whole in the lesson itself.]*

**Vitruvius:** `number_of_objects` was 4 and is now 3. `set_place_for_every_player` gives it to all alike, so the game stays fair. The number is my choice; change it as you like.

This goes out:

```rms
create_object DEER
{
  number_of_objects 4
  set_place_for_every_player
  set_gaia_object_only
  set_loose_grouping
  min_distance_to_players 18
  max_distance_to_players 24
}
```

and this comes in:

```rms
create_object DEER
{
  number_of_objects 3
  set_place_for_every_player
  set_gaia_object_only
  set_loose_grouping
  min_distance_to_players 18
  max_distance_to_players 24
}
```

All else stays as it was. I have read it, not played it.

---

### 206

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Change `BASE_FOREST` from 6 to 9 percent.
>
> The script has 173,998 characters in 6,099 lines. What stands where:
> 1-1888 before the first section: 0 blocks, 75 `if`
> 1889-2207 <PLAYER_SETUP>: 0 blocks, 5 `if`
> 2208-2378 <LAND_GENERATION>: 11 blocks, 2 `if`
> 2379-2381 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 2382-2646 <TERRAIN_GENERATION>: 25 blocks, 1 `if`
>   2383-2399 if THEME_AMERICAN / THEME_COLD / THEME_AFRICAN / THEME_EASTERN / THEME_TROPICAL / ...
>   2401-2407 create_terrain FISH_CENTER
>   2409-2415 create_terrain FISH_CENTER
>   2417-2423 create_terrain FISH_CENTER
>   2425-2431 create_terrain FISH_CENTER
>   2433-2439 create_terrain FISH_CENTER
>   2441-2447 create_terrain FISH_CENTER
>   2449-2455 create_terrain FISH_CENTER
>   2457-2463 create_terrain FISH_CENTER
>   2465-2488 create_terrain FISH_WATER
>   2490-2497 create_terrain FISH_TERRAIN
>   2499-2506 create_terrain FISH_TERRAIN
>   2508-2515 create_terrain FISH_TERRAIN
>   2517-2524 create_terrain FISH_TERRAIN
>   2526-2533 create_terrain FISH_TERRAIN
>   2535-2542 create_terrain FISH_TERRAIN
>   2544-2551 create_terrain FISH_TERRAIN
>   2553-2560 create_terrain FISH_TERRAIN
>   2562-2570 create_terrain BASE_FOREST
>   2572-2579 create_terrain BASE_BLEND_A
>   2581-2588 create_terrain BASE_BLEND_B
>   2590-2597 create_terrain BASE_BLEND_C
>   2599-2620 create_terrain TERRAIN_SHALLOWS
>   2622-2628 create_terrain WATER_A
>   2630-2637 create_terrain WATER_C
>   2639-2645 create_terrain MIDDLE_BLEND
> 2647-2657 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 2658-6099 <OBJECTS_GENERATION>: 128 blocks, 46 `if`
>
> Names that exist: AESTHETICS, PLACEMENT_B, PLACEMENT_A, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF.
>
> Actor areas that are taken: 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1310 (BARRACKS), 1320 (BLACKSMITH), 500 (PH_GENERIC_ON), 501 (ROCK_B), 502 (PH_GENERIC_ON), 101 (RELIC).
>
> Lines 2562 to 2570:
> ```rms
>   create_terrain BASE_FOREST
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 6
>     number_of_clumps 16
>     set_scale_by_groups
>     set_avoid_player_start_areas
>     spacing_to_other_terrain_types 6
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 6 and is now 9. It is a share of the whole map, divided among the clumps, and only ground of `BASE_TERRAIN` can become wood.

Instead of lines 2562 to 2570:
```rms
  create_terrain BASE_FOREST
  {
    base_terrain BASE_TERRAIN
    land_percent 9
    number_of_clumps 16
    set_scale_by_groups
    set_avoid_player_start_areas
    spacing_to_other_terrain_types 6
  }
```

---

### 207

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: I want fewer but larger woods. Look at `FOREST`.
>
> The script has 17,244 characters in 837 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-33 <LAND_GENERATION>: 1 blocks, 0 `if`
> 34-51 <TERRAIN_GENERATION>: 2 blocks, 0 `if`
>   35-44 create_terrain FOREST
>   45-50 create_terrain MED_WATER
> 52-55 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 56-816 <OBJECTS_GENERATION>: 26 blocks, 28 `if`
> 817-837 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: FOREST__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 35 to 44:
> ```rms
> create_terrain FOREST
> {
> base_terrain GRASS2
> land_percent 14
> number_of_clumps 25
> clumping_factor 100
> spacing_to_other_terrain_types 5
> set_avoid_player_start_areas
> set_scale_by_groups
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_clumps` was 25 and is now 8. The trees stay about as many: the same ground is divided into fewer, so each wood is larger. `set_scale_by_groups` still multiplies the number on larger maps. The number is my choice; change it as you like.

Instead of lines 35 to 44:
```rms
create_terrain FOREST
{
base_terrain GRASS2
land_percent 14
number_of_clumps 8
clumping_factor 100
spacing_to_other_terrain_types 5
set_avoid_player_start_areas
set_scale_by_groups
}
```

---

### 208

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Keep `FOREST` 10 tiles away from the middle of the towns.
>
> The script has 187,942 characters in 11,988 lines. What stands where:
> 1-43 before the first section: 0 blocks, 0 `if`
> 44-87 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 88-11119 <LAND_GENERATION>: 1574 blocks, 0 `if`
> 11120-11128 <ELEVATION_GENERATION>: 5 blocks, 0 `if`
> 11129-11283 <TERRAIN_GENERATION>: 138 blocks, 0 `if`
>   ... more ...
>   11192 create_terrain ICE
>   11193 create_terrain DIRT3
>   11193 create_terrain DIRT3
>   11194 create_terrain ICE
>   11195 create_terrain DIRT3
>   11195 create_terrain DIRT3
>   11196 create_terrain ICE
>   11197 create_terrain DIRT3
>   11197 create_terrain DIRT3
>   11198 create_terrain ICE
>   11199 create_terrain DIRT3
>   11199 create_terrain DIRT3
>   11200 create_terrain ICE
>   11201 create_terrain DIRT3
>   11201 create_terrain DIRT3
>   11202 create_terrain ICE
>   11203 create_terrain DIRT3
>   11203 create_terrain DIRT3
>   11204 create_terrain ICE
>   11205 create_terrain DIRT3
>   11205 create_terrain DIRT3
>   11208-11215 create_terrain BUSH_FOREST
>   11217-11222 create_terrain FOREST
>   11225 create_terrain GRASS
>   11228 create_terrain GRAVEL_DEFAULT
>   11229 create_terrain GRAVEL_DEFAULT
>   11230 create_terrain GRAVEL_DEFAULT
>   11231 create_terrain GRAVEL_DEFAULT
>   11232 create_terrain GRAVEL_DEFAULT
>   11233 create_terrain GRAVEL_DEFAULT
>   11234 create_terrain GRAVEL_DEFAULT
>   11235 create_terrain GRAVEL_DEFAULT
>   11236 create_terrain GRAVEL_DEFAULT
>   11237 create_terrain GRAVEL_DEFAULT
>   11238 create_terrain GRAVEL_DEFAULT
>   11239 create_terrain GRAVEL_DEFAULT
>   11240 create_terrain GRAVEL_DEFAULT
>   11242 create_terrain GRASS
>   11243 create_terrain GRASS
>   11244 create_terrain GRASS
>   11245 create_terrain GRASS
>   11246 create_terrain GRASS
>   11247 create_terrain GRASS
>   11248 create_terrain GRASS
>   11249 create_terrain GRASS
>   ... more ...
> 11284-11294 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 11295-11988 <OBJECTS_GENERATION>: 39 blocks, 12 `if`
>
> Names that exist: FRONT_GOLD, FRONT_FORAGE, EQUALITY_C, EQUALITY_B, EQUALITY_A, GRASS_PATCH_GREEN = 301, EW_DEFAULT, EW_POST, EW_IMPERIAL, EW_CASTLE, EW_FEUDAL, EW_DARK, EW_REVEALER = 851, LUMBERJACK_MALE = 123, LUMBERJACK_FEMALE = 218, LAZY_VILLAGER = 1285.
>
> Actor areas that are taken: 6013 (PH_NEUTRAL_OFF), 6022 (PH_NEUTRAL_OFF), 6040 (PH_NEUTRAL_OFF), 5100 (PH_NEUTRAL_OFF), 5101 (PH_NEUTRAL_OFF), 5103 (PH_NEUTRAL_OFF), 5104 (PH_NEUTRAL_OFF), 20 (PH_NEUTRAL_OFF), 1113 (HERDABLE_A), 21 (HERDABLE_B), 30 (BOAR), 2 (PH_PLAYER_OFF), 11 (S_STRAGGLER), 1300 (HOUSE), 87 (GOLD), 88 (GOLD).
>
> Lines 11217 to 11222:
> ```rms
> create_terrain FOREST {
>   base_terrain GRASS
>   number_of_clumps 9
>   land_percent 4
>   set_scale_by_groups
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `set_avoid_player_start_areas 10` keeps this wood about 10 tiles from the middle of each player's land. The number behind it works only in the Definitive Edition.

Instead of lines 11217 to 11222:
```rms
create_terrain FOREST {
  base_terrain GRASS
  number_of_clumps 9
  land_percent 4
  set_scale_by_groups
  set_avoid_player_start_areas 10
}
```

---

### 209

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Change `BASE_FOREST` from 4 to 6 percent.
>
> The script has 35,502 characters in 776 lines. What stands where:
> 1-76 before the first section: 0 blocks, 2 `if`
> 77-93 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 94-228 <LAND_GENERATION>: 57 blocks, 2 `if`
> 229-238 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 239-242 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 243-444 <TERRAIN_GENERATION>: 20 blocks, 0 `if`
>   244 #include_drs includes/colour.inc
>   245 color_correction COLOUR_MOOD
>   247-254 create_terrain HILL_FOREST
>   256-263 create_terrain BASE_TERRAIN
>   265-273 create_terrain HILL_TERRAIN
>   275-283 create_terrain HILL_FOREST
>   285-296 create_terrain BASE_FOREST
>   298-310 create_terrain BLOCK_TERRAIN
>   312-321 create_terrain BASE_TERRAIN_VARIATION_A
>   323-332 create_terrain BASE_TERRAIN_VARIATION_B
>   334-341 create_terrain BASE_BLEND_A
>   343-351 create_terrain BASE_BLEND_B
>   353-360 create_terrain BASE_BLEND_C
>   362-369 create_terrain BASE_BLEND_D
>   371-378 create_terrain BASE_BLEND_A
>   380-388 create_terrain BASE_BLEND_B
>   390-397 create_terrain BASE_BLEND_C
>   399-406 create_terrain BASE_BLEND_D
>   408-416 create_terrain BASE_BLEND_B
>   418-425 create_terrain BASE_BLEND_C
>   427-434 create_terrain BASE_BLEND_D
>   436-443 create_terrain HILL_TERRAIN
> 445-461 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 462-776 <OBJECTS_GENERATION>: 12 blocks, 6 `if`
>
> Names that exist: AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_TYPE_UNRESTRICTED, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 0, HUNTABLE_SMALL_PLACEMENT_ID = 10205, HUNTABLE_SMALL_TIGHT_GROUPING, HUNTABLE_SMALL_GROUPS = 1, HUNTABLE_SMALL_COUNT = 8, HERDABLE_STARTING_COUNT_FOUR, STONE_SECONDARY, STONE_SECONDARY_CAA_B = 7001, STONE_SECONDARY_CAA_A = 7000, STONE_SECONDARY_DISTANCE = 18, STONE_PRIMARY.
>
> Actor areas that are taken: 7000 (ROCK_A), 7001 (PLACEHOLDER_GENERIC), 1500 (RELIC).
>
> Lines 285 to 296:
> ```rms
>   create_terrain BASE_FOREST
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 4
>     number_of_clumps 36
>     set_scale_by_groups
>     set_avoid_player_start_areas
>     spacing_to_other_terrain_types 2
>     set_flat_terrain_only
>     height_limits 0 0
>     terrain_mask 2
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 4 and is now 6. It is a share of the whole map, divided among the clumps, and only ground of `BASE_TERRAIN` can become wood.

Instead of lines 285 to 296:
```rms
  create_terrain BASE_FOREST
  {
    base_terrain BASE_TERRAIN
    land_percent 6
    number_of_clumps 36
    set_scale_by_groups
    set_avoid_player_start_areas
    spacing_to_other_terrain_types 2
    set_flat_terrain_only
    height_limits 0 0
    terrain_mask 2
  }
```

---

### 210

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The hills are too low.
>
> The script has 15,079 characters in 736 lines. What stands where:
> 2-8 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 9-41 <LAND_GENERATION>: 2 blocks, 0 `if`
> 42-50 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>   43-49 create_elevation 1
> 51-74 <TERRAIN_GENERATION>: 2 blocks, 1 `if`
> 75-736 <OBJECTS_GENERATION>: 24 blocks, 28 `if`
>
> Names that exist: SNOWPINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 43 to 49:
> ```rms
> create_elevation 1
> {
>   base_terrain SNOW
>   number_of_tiles 1250
>   number_of_clumps 24
>   set_scale_by_groups
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The number behind `create_elevation` is the greatest height. It was 1 and is now 6. Hills on little ground cannot rise so high, so a few stay lower. The number is my choice; change it as you like.

Instead of lines 43 to 49:
```rms
create_elevation 6
{
  base_terrain SNOW
  number_of_tiles 1250
  number_of_clumps 24
  set_scale_by_groups
}
```

---

### 211

> **They ask:** Bring the deer nearer to the towns. I want 9 relics instead of 5.
>
> > *[Map of 4,942 characters, whole in the lesson itself.]*

**Vitruvius:** - **`create_object DEER`:** the ring was 11 to 14 tiles and is now 7 to 10. I moved both numbers: if the least were greater than the most, nothing would be placed at all. The number is my choice; change it as you like.
- **`create_object RELIC`:** `number_of_objects` was 5 and is now 9.

**1.** This goes out:

```rms
create_object DEER
{
number_of_objects 4
number_of_groups 1
set_loose_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 11
max_distance_to_players 14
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
min_distance_to_players 7
max_distance_to_players 10
}
```

**2.** This goes out:

```rms
create_object RELIC
{
terrain_to_place_on DIRT3
number_of_objects 5
temp_min_distance_group_placement 20
}
```

and this comes in:

```rms
create_object RELIC
{
terrain_to_place_on DIRT3
number_of_objects 9
temp_min_distance_group_placement 20
}
```

All else stays as it was. I have read it, not played it.

---

### 212

> **They ask:** The water has too many shore fishs.
>
> > *[Map of 5,215 characters, whole in the lesson itself.]*

**Vitruvius:** `number_of_objects` was 40 and is now 20. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`. The number is my choice; change it as you like.

This goes out:

```rms
create_object SHORE_FISH
{
number_of_objects 40
set_gaia_object_only
set_scaling_to_map_size
temp_min_distance_group_placement 6
}
```

and this comes in:

```rms
create_object SHORE_FISH
{
number_of_objects 20
set_gaia_object_only
set_scaling_to_map_size
temp_min_distance_group_placement 6
}
```

All else stays as it was. I have read it, not played it.

---

### 213

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The hills are too low.
>
> The script has 40,642 characters in 1,399 lines. What stands where:
> 1-344 before the first section: 0 blocks, 3 `if`
> 345-365 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 366-416 <LAND_GENERATION>: 2 blocks, 0 `if`
> 417-426 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>   418-425 create_elevation 3
> 427-432 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 433-837 <TERRAIN_GENERATION>: 45 blocks, 2 `if`
> 838-858 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 859-1399 <OBJECTS_GENERATION>: 8 blocks, 5 `if`
>
> Names that exist: AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_TYPE_BALANCED, LUREABLE_DISTANCE = 12, HUNTABLE_SMALL_DISTANCE = 12, HUNTABLE_SMALL_GROUPS = 1, HUNTABLE_SMALL_COUNT = 6, HERDABLE_DISTANCE = 14, HERDABLE_STARTING_COUNT_FOUR, STONE_PRIMARY, STONE_PRIMARY_DISTANCE = 10, GOLD_PRIMARY, GOLD_PRIMARY_DISTANCE = 10, FORAGE_BUSH_PRIMARY, FORAGE_BUSH_PRIMARY_DISTANCE = 10.
>
> Actor areas that are taken: 7000 (PLACEHOLDER_GENERIC), 7001 (PLACEHOLDER_GENERIC), 1000 (FORAGE_BUSH), 11000 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1040 (HUNTABLE_SMALL_B), 1045 (HUNTABLE_B).
>
> Lines 418 to 425:
> ```rms
>   create_elevation 3
>   {
>     enable_balanced_elevation
>     base_terrain BASE_TERRAIN
>
>     number_of_tiles (1024 * MAPSCALE_AREA)
>     number_of_clumps (24 * MAPSCALE_AREA)
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The number behind `create_elevation` is the greatest height. It was 3 and is now 6. Hills on little ground cannot rise so high, so a few stay lower. The number is my choice; change it as you like.

Instead of lines 418 to 425:
```rms
  create_elevation 6
  {
    enable_balanced_elevation
    base_terrain BASE_TERRAIN

    number_of_tiles (1024 * MAPSCALE_AREA)
    number_of_clumps (24 * MAPSCALE_AREA)
  }
```

---

### 214

> **They ask:** Bring the stone farther from the towns. More relics, please.
>
> > *[Map of 6,385 characters, whole in the lesson itself.]*

**Vitruvius:** - **`create_object STONE`:** the ring was 10 to 14 tiles and is now 13 to 17. I moved both numbers: if the least were greater than the most, nothing would be placed at all. The number is my choice; change it as you like.
- **`create_object RELIC`:** `number_of_objects` was 5 and is now 11. The number is my choice; change it as you like.

**1.** This goes out:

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
number_of_objects 5
number_of_groups 1
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 13
max_distance_to_players 17
min_distance_group_placement 4
}
```

**2.** This goes out:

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
number_of_objects 11
temp_min_distance_group_placement 25
min_distance_to_players 20
min_distance_group_placement 8
}
```

All else stays as it was. I have read it, not played it.

---

### 215

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Bring the stone farther from the towns.
>
> The script has 17,782 characters in 889 lines. What stands where:
> 4-8 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 9-85 <LAND_GENERATION>: 3 blocks, 0 `if`
> 86-118 <ELEVATION_GENERATION>: 0 blocks, 1 `if`
> 119-419 <TERRAIN_GENERATION>: 12 blocks, 4 `if`
> 420-883 <OBJECTS_GENERATION>: 33 blocks, 3 `if`
>   424-430 create_object TOWN_CENTER for every player
>   432-437 create_object VILLAGER for every player
>   439-445 create_object SCOUT for every player
>   446-467 if REGICIDE: VILLAGER, KING, CASTLE
>   469-474 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE, AVIAN_SQUAD_FOUR
>   476 #const STORMY_DOG 862
>   477-510 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / AVIAN_SQUAD_FOUR: HAWK, MACAW, STORMY_DOG
>   514-519 create_object RELIC
>   523-533 create_object FORAGE for every player
>   535-543 create_object SHEEP for every player
>   544-553 create_object SHEEP for every player
>   555-564 create_object DEER for every player
>   566-574 create_object BOAR for every player
>   576-584 create_object OAKTREE for every player
>   586-594 create_object OAKTREE for every player
>   596-608 create_object GOLD for every player
>   610-622 create_object STONE for every player
>   623-644 if ALPINE_MAP / ASIAN_MAP / else: MAP_REVEALER
>   646 if ASIAN_MAP
>     648-657 create_object BAMBOO_TREE
>     659-668 create_object BAMBOO_TREE
>     670-679 create_object BAMBOO_TREE
>     681-690 create_object BAMBOO_TREE
>   691 elseif ALPINE_MAP
>     693-702 create_object SNOWPINETREE
>     704-713 create_object SNOWPINETREE
>     715-724 create_object SNOWPINETREE
>     726-735 create_object SNOWPINETREE
>   736 else
>     738-747 create_object OAKTREE
>     749-758 create_object OAKTREE
>     760-769 create_object OAKTREE
>     771-780 create_object OAKTREE
>   781 endif of ASIAN_MAP
>   783-792 create_object OAKTREE for every player
>   794-803 create_object MARLIN1 for every player
>   804 if ALPINE_MAP
>     805-816 create_object STONE
>     818-829 create_object GOLD
>   830 elseif ASIAN_MAP
>     831-842 create_object STONE
>     844-855 create_object GOLD
>   856 else
>     857-868 create_object STONE
>     870-881 create_object GOLD
>   ... more ...
> 884-889 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: STORMY_DOG = 862, AVIAN_SQUAD_FOUR, AVIAN_SQUAD_THREE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_ONE, ALPINE_MAP, ASIAN_MAP, WSVG_ELDORADO.
>
> Lines 610 to 622:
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

**Vitruvius:** The ring was 10 to 14 tiles and is now 13 to 17. I moved both numbers: if the least were greater than the most, nothing would be placed at all. The number is my choice; change it as you like.

Instead of lines 610 to 622:
```rms
create_object STONE
{
  number_of_objects 2
  number_of_groups 1
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 13
  max_distance_to_players 17
  min_distance_group_placement 5
  max_distance_to_other_zones 7
}
```

---

### 216

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The players have too little land of their own. Every player should have 7 deer here, not 6.
>
> The script has 15,690 characters in 699 lines. What stands where:
> 2-8 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 9-29 <LAND_GENERATION>: 2 blocks, 0 `if`
>   10 base_terrain SNOW
>   12-21 create_land
>   23-28 create_player_lands
> 30-122 <TERRAIN_GENERATION>: 13 blocks, 0 `if`
> 123-166 <ELEVATION_GENERATION>: 0 blocks, 2 `if`
> 167-699 <OBJECTS_GENERATION>: 25 blocks, 13 `if`
>   167 #define TCMODE
>   168-174 create_object TOWN_CENTER for every player
>   174 #define INGENTING #define NORMALVILLS
>   175-180 create_object VILLAGER for every player
>   181-200 if MEMORIES / CAMEL_ANIMAL: LEGIONARY, CAMEL_
>   201 #define NIC
>   202-206 dice: JUSTONE, JUSTTWO, JUSTTHREE
>   207 #define HOVINKO
>   208-213 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE, AVIAN_SQUAD_FOUR
>   215 #const STORMY_DOG 862
>   216-240 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / AVIAN_SQUAD_FOUR: HAWK, MACAW, STORMY_DOG
>   242-248 create_object DORADO
>   249-255 create_object TUNA
>   256-262 create_object SNAPPER
>   263-280 dice: 2 chances
>   282-288 create_object SHORE_FISH
>   289-295 dice: CAPTAINFINGRAND, CAPTAINFINGOOD, CAPTAINFINDECENT, CAPTAINFINBAD, CAPTAINFINOUCH
>   297-315 create_object DORADO
>   316-334 create_object TUNA
>   335-353 create_object SNAPPER
>   354-395 dice: 2 chances
>   397-403 create_object SHORE_FISH
>   404-409 create_object RELIC
>   410-413 dice: AMERICANSTYLE, EUROPEANSTYLE
>   415-423 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE and 1 more
>   425-427 if SPLITNOMAD / STANDARD_RESOURCES
>   429-444 if DEATH_MATCH / else
>   446-448 if SPLITNOMAD / STANDARD_RESOURCES
>   450-473 if DEATH_MATCH / else
>   475-477 if SPLITNOMAD / STANDARD_RESOURCES
>   479-493 if DEATH_MATCH / else
>   495-497 if SPLITNOMAD / STANDARD_RESOURCES
>   499-513 if DEATH_MATCH / else
>   515-517 if SPLITNOMAD / STANDARD_RESOURCES
>   519-531 if DEATH_MATCH / else
>   533-535 if SPLITNOMAD / STANDARD_RESOURCES
>   537-542 create_object SCOUT for every player
>   546-556 create_object DEER
>   558-570 create_object GOLD
>   572-584 create_object STONE
>   586-594 create_object SHEEP for every player
>   596-605 create_object SHEEP for every player
>   607-616 create_object BOAR for every player
>   618-626 create_object DEER for every player
>   628-639 create_object GOLD for every player
>   ... more ...
>
> Names that exist: SNOWPINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 23 to 28:
> ```rms
>   create_player_lands
>   {
>     terrain_type              GRASS_SNOW
>     land_percent              10
>     base_size                6
>   }
> ```
>
> Lines 618 to 626:
> ```rms
>   create_object DEER
>   {
>     number_of_objects            6
>     set_loose_grouping
>     set_gaia_object_only
>     set_place_for_every_player
>     min_distance_to_players          18
>     max_distance_to_players          18
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_player_lands`:** `land_percent` was 10 and is now 13. That is for all players together: with eight, each has an eighth of it. The number is my choice; change it as you like.
- **`create_object DEER`:** `number_of_objects` was 6 and is now 7. `set_place_for_every_player` gives it to all alike, so the game stays fair.

Instead of lines 23 to 28:
```rms
  create_player_lands
  {
    terrain_type              GRASS_SNOW
    land_percent              13
    base_size                6
  }
```

Instead of lines 618 to 626:
```rms
  create_object DEER
  {
    number_of_objects            7
    set_loose_grouping
    set_gaia_object_only
    set_place_for_every_player
    min_distance_to_players          18
    max_distance_to_players          18
  }
```

---

### 217

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: 12 hills instead of 24.
>
> The script has 15,800 characters in 782 lines. What stands where:
> 2-48 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 49-67 <LAND_GENERATION>: 2 blocks, 0 `if`
> 68-76 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>   69-75 create_elevation 1
> 77-126 <TERRAIN_GENERATION>: 4 blocks, 1 `if`
> 127-782 <OBJECTS_GENERATION>: 24 blocks, 28 `if`
>
> Names that exist: APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP, STONELIKESHIT.
>
> Lines 69 to 75:
> ```rms
> create_elevation 1
> {
>   base_terrain GROUND
>   number_of_tiles 2500
>   number_of_clumps 24
>   set_scale_by_groups
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_clumps` was 24 and is now 12. `number_of_tiles` stays and is divided among them, so each hill is broader now. `set_scale_by_groups` raises the number of hills on larger maps, but not the ground they share.

Instead of lines 69 to 75:
```rms
create_elevation 1
{
  base_terrain GROUND
  number_of_tiles 2500
  number_of_clumps 12
  set_scale_by_groups
}
```

---

[Next page](tune_v1_11.md)
