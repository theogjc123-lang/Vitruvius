# For the next class: small wishes about a real map, number by number, page 22 of 30

### 460

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The hills should rise at most 6 steps, not 7. A little less gold for every player. Every player should have 9 stone piles here, not 10.
>
> The script has 14,732 characters in 578 lines. What stands where:
> 1-7 before the first section: 0 blocks, 0 `if`
> 8-52 <PLAYER_SETUP>: 0 blocks, 3 `if`
> 53-113 <LAND_GENERATION>: 2 blocks, 0 `if`
> 114-125 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>   117-123 create_elevation 7
> 126-137 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 138-245 <TERRAIN_GENERATION>: 25 blocks, 2 `if`
> 246-578 <OBJECTS_GENERATION>: 22 blocks, 5 `if`
>   249-258 create_object SNOW_PINE_TREE
>   261-265 create_object TOWN_CENTER for every player
>   266-273 if KINGGAME: CASTLE
>   276-286 create_object GOLD for every player
>   288-298 create_object STONE for every player
>   300-319 if KINGGAME: KING, VILLAGER
>   322-328 create_object VILLAGER for every player
>   331 #const ONGRID_PLACEHOLDER 278
>   332-350 if DE_AVAILABLE / else: TRANSPORT_SHIP
>   353-363 create_object SNOW_PINE_TREE for every player
>   364-374 create_object SNOW_PINE_TREE for every player
>   377-384 create_object BOAR for every player
>   386-398 if KINGGAME / else: SHEEP
>   401-432 create_object RELIC
>   435-441 create_object MAP_REVEALER for every player
>   443-450 create_object GRAVE
>   451 #const DLC_PENGUIN 639
>   452-463 if DE_AVAILABLE: DLC_PENGUIN
>   464-471 create_object SKELETON
>   474-488 create_object GOLD
>   490-504 create_object STONE
>   511-517 create_object SHIPWRECK
>   518-524 create_object SHIPWRECK2
>   527 #const ICE_PATCH 728
>   528-533 create_object ICE_PATCH
>   536-544 create_object MARLIN1
>   545-553 create_object MARLIN2
>   554-562 create_object SALMON
>   563-569 create_object SHORE_FISH
>   572-576 create_object HAWK
>   578 ´
>
> Names that exist: ICE_PATCH = 728, DLC_PENGUIN = 639, ONGRID_PLACEHOLDER = 278, DATA_MODE_FLAGS = 1, GAIA_SET_PLAYER_DATA = -10, ATTR_SET = 0, AMOUNT_GOLD = 3, GUARDSTATE_KING, KINGGAME, ICE_BEACH = 37, ICE_OTHER = 26, PLACEHOLDER = 16, SNOW_DIRT2 = 36.
>
> Lines 117 to 123:
> ```rms
> create_elevation  7
> {
>   base_terrain ICE
>   number_of_tiles 30000
>   number_of_clumps 300
>   set_scale_by_size
> }
> ```
>
> Lines 276 to 286:
> ```rms
> create_object GOLD
> {
>   number_of_objects 10
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 7
>   set_circular_placement
>   min_distance_group_placement 4
> }
> ```
>
> Lines 288 to 298:
> ```rms
> create_object STONE
> {
>   number_of_objects 10
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 7
>   set_circular_placement
>   min_distance_group_placement 4
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_elevation 7`:** the number behind `create_elevation` is the greatest height. It was 7 and is now 6.
- **`create_object GOLD`:** `number_of_objects` was 10 and is now 9. `set_place_for_every_player` gives it to all alike, so the game stays fair. The number is my choice; change it as you like.
- **`create_object STONE`:** `number_of_objects` was 10 and is now 9. `set_place_for_every_player` gives it to all alike, so the game stays fair.

Instead of lines 117 to 123:
```rms
create_elevation  6
{
  base_terrain ICE
  number_of_tiles 30000
  number_of_clumps 300
  set_scale_by_size
}
```

Instead of lines 276 to 286:
```rms
create_object GOLD
{
  number_of_objects 9
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 7
  set_circular_placement
  min_distance_group_placement 4
}
```

Instead of lines 288 to 298:
```rms
create_object STONE
{
  number_of_objects 9
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 7
  set_circular_placement
  min_distance_group_placement 4
}
```

---

### 461

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: I want many small woods instead of a few large ones. Look at `PINE_FOREST`.
>
> The script has 14,719 characters in 721 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-30 <LAND_GENERATION>: 2 blocks, 0 `if`
> 31-37 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 38-70 <TERRAIN_GENERATION>: 4 blocks, 0 `if`
>   39-47 create_terrain PINE_FOREST
>   48-54 create_terrain GRASS
>   55-61 create_terrain WATER
>   62-67 create_terrain MED_WATER
>   67 #define STANDARD_RESOURCES #define TEAM_RANDOM
> 71-721 <OBJECTS_GENERATION>: 23 blocks, 28 `if`
>
> Names that exist: PINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 39 to 47:
> ```rms
> create_terrain PINE_FOREST
> {
>   base_terrain GRASS3
>   land_percent 12
>   number_of_clumps 24
>   set_scale_by_groups
>   set_avoid_player_start_areas
>   spacing_to_other_terrain_types 3
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_clumps` was 24 and is now 48. The trees stay about as many: the same ground is divided into more pieces, so each is smaller. `set_scale_by_groups` still multiplies the number on larger maps. The number is my choice; change it as you like.

Instead of lines 39 to 47:
```rms
create_terrain PINE_FOREST
{
  base_terrain GRASS3
  land_percent 12
  number_of_clumps 48
  set_scale_by_groups
  set_avoid_player_start_areas
  spacing_to_other_terrain_types 3
}
```

---

### 462

> **They ask:** A few more berry bushes for every player.
>
> > *[Map of 5,564 characters, whole in the lesson itself.]*

**Vitruvius:** `number_of_objects` was 5 and is now 8. `set_place_for_every_player` gives it to all alike, so the game stays fair. The number is my choice; change it as you like.

This goes out:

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
number_of_objects 8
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

All else stays as it was. I have read it, not played it.

---

### 463

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The deer should lie 13 to 17 tiles from the town.
>
> The script has 25,071 characters in 1,134 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-89 <LAND_GENERATION>: 2 blocks, 0 `if`
> 90-132 <TERRAIN_GENERATION>: 4 blocks, 0 `if`
> 133-143 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 144-1110 <OBJECTS_GENERATION>: 57 blocks, 16 `if`
>   ... more ...
>   431 max_distance_to_players 22
>   432 }
>   433-456 if DEATH_MATCH / else
>   458-460 if SPLITNOMAD / STANDARD_RESOURCES
>   462-476 if DEATH_MATCH / else
>   478-480 if SPLITNOMAD / STANDARD_RESOURCES
>   482-496 if DEATH_MATCH / else
>   498-500 if SPLITNOMAD / STANDARD_RESOURCES
>   502-514 if DEATH_MATCH / else
>   516-518 if SPLITNOMAD / STANDARD_RESOURCES
>   520-525 create_object SCOUT for every player
>   526 max_distance_to_other_zones 7
>   527 }
>   529-539 create_object FORAGE for every player
>   540-552 if LARGE_MAP: FORAGE
>   554-566 if HUGE_MAP: FORAGE
>   568-580 if GIGANTIC_MAP: FORAGE
>   583-594 create_object GOLD for every player
>   597-608 create_object STONE for every player
>   611-621 create_object FORAGE for every player
>   624-632 create_object SHEEP for every player
>   635-644 create_object SHEEP for every player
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
>   ... more ...
> 1111-1134 <CONNECTION_GENERATION>: 0 blocks, 0 `if`
>
> Names that exist: PINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 647 to 657:
> ```rms
> create_object DEER
> {
>   number_of_objects          4
>   group_variance             1
>   group_placement_radius     3
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    16
>   max_distance_to_players    20
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The ring was 16 to 20 tiles and is now 13 to 17. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

Instead of lines 647 to 657:
```rms
create_object DEER
{
  number_of_objects          4
  group_variance             1
  group_placement_radius     3
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    13
  max_distance_to_players    17
}
```

---

### 464

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The players have too little land of their own. Keep the relics 18 tiles apart.
>
> The script has 16,982 characters in 835 lines. What stands where:
> 2-7 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 8-26 <LAND_GENERATION>: 1 blocks, 0 `if`
>   9 base_terrain DIRT
>   11-24 create_player_lands
> 27-75 <TERRAIN_GENERATION>: 5 blocks, 0 `if`
> 76-835 <OBJECTS_GENERATION>: 26 blocks, 28 `if`
>   76 #define TCMODE
>   77-83 create_object TOWN_CENTER for every player
>   83 #define INGENTING #define NORMALVILLS
>   84-89 create_object VILLAGER for every player
>   90-109 if MEMORIES / CAMEL_ANIMAL: LEGIONARY, CAMEL_
>   110 #define NIC
>   111-115 dice: JUSTONE, JUSTTWO, JUSTTHREE
>   116 #define HOVINKO
>   117-122 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE, AVIAN_SQUAD_FOUR
>   124 #const STORMY_DOG 862
>   125-149 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / AVIAN_SQUAD_FOUR: HAWK, MACAW, STORMY_DOG
>   151-157 create_object DORADO
>   158-164 create_object TUNA
>   165-171 create_object SNAPPER
>   172-189 dice: 2 chances
>   191-197 create_object SHORE_FISH
>   198-204 dice: CAPTAINFINGRAND, CAPTAINFINGOOD, CAPTAINFINDECENT, CAPTAINFINBAD, CAPTAINFINOUCH
>   206-224 create_object DORADO
>   225-243 create_object TUNA
>   244-262 create_object SNAPPER
>   263-304 dice: 2 chances
>   306-312 create_object SHORE_FISH
>   313-316 dice: AMERICANSTYLE, EUROPEANSTYLE
>   318-326 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE and 1 more
>   328-330 if SPLITNOMAD / STANDARD_RESOURCES
>   332-347 if DEATH_MATCH / else
>   349-351 if SPLITNOMAD / STANDARD_RESOURCES
>   353-376 if DEATH_MATCH / else
>   378-380 if SPLITNOMAD / STANDARD_RESOURCES
>   382-396 if DEATH_MATCH / else
>   398-400 if SPLITNOMAD / STANDARD_RESOURCES
>   402-416 if DEATH_MATCH / else
>   418-420 if SPLITNOMAD / STANDARD_RESOURCES
>   422-434 if DEATH_MATCH / else
>   436-438 if SPLITNOMAD / STANDARD_RESOURCES
>   440-445 create_object SCOUT for every player
>   447-456 create_object SHEEP for every player
>   458-467 create_object SHEEP for every player
>   469-478 create_object SHEEP for every player
>   480-489 create_object DEER for every player
>   491-500 create_object BOAR for every player
>   502-511 create_object BOAR for every player
>   514-525 create_object GOLD for every player
>   528-539 create_object GOLD for every player
>   541-553 create_object GOLD for every player
>   ... more ...
>
> Names that exist: FOREST__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 11 to 24:
> ```rms
> create_player_lands
> {
>      terrain_type GRASS
>      land_percent 88
>      base_size 14
>      border_fuzziness 20
>      clumping_factor 20
> left_border 5
> right_border 5
> top_border 5
> bottom_border 5
>      set_zone_by_team
>      other_zone_avoidance_distance 25
> }
> ```
>
> Lines 806 to 811:
> ```rms
> create_object RELIC
> {
>      number_of_objects 20
> terrain_to_place_on ROAD
>      temp_min_distance_group_placement 8
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_player_lands`:** `land_percent` was 88 and is now 98. That is for all players together: with eight, each has an eighth of it. The number is my choice; change it as you like.
- **`create_object RELIC`:** `temp_min_distance_group_placement` was 8 and is now 18. It keeps the relics apart from each other, and troubles nothing that is placed later.

Instead of lines 11 to 24:
```rms
create_player_lands
{
     terrain_type GRASS
     land_percent 98
     base_size 14
     border_fuzziness 20
     clumping_factor 20
left_border 5
right_border 5
top_border 5
bottom_border 5
     set_zone_by_team
     other_zone_avoidance_distance 25
}
```

Instead of lines 806 to 811:
```rms
create_object RELIC
{
     number_of_objects 20
terrain_to_place_on ROAD
     temp_min_distance_group_placement 18
}
```

---

### 465

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Fewer hills, but the same ground for all of them together.
>
> The script has 22,803 characters in 1,130 lines. What stands where:
> 1-6 before the first section: 0 blocks, 0 `if`
> 7-10 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 11-69 <LAND_GENERATION>: 1 blocks, 0 `if`
> 70-179 <TERRAIN_GENERATION>: 11 blocks, 0 `if`
> 180-1111 <OBJECTS_GENERATION>: 41 blocks, 24 `if`
> 1112-1122 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>   1114-1121 create_elevation 7
> 1123-1130 <CLIFF_GENERATION>: 0 blocks, 0 `if`
>
> Names that exist: LOW_FOOD, MED_FOOD, MED_STONE, MED_GOLD, LOW_STONE, LOW_GOLD, HIGH_STONE, HIGH_GOLD, HIGH_FOOD.
>
> Lines 1114 to 1121:
> ```rms
> create_elevation        7
> {
>   base_terrain                GRASS
>   number_of_clumps     14
>   number_of_tiles     3000
>   set_scale_by_groups
>   set_scale_by_size
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_clumps` was 14 and is now 7. `number_of_tiles` stays and is divided among them, so each hill is broader now. The number is my choice; change it as you like.

Instead of lines 1114 to 1121:
```rms
create_elevation        7
{
  base_terrain                GRASS
  number_of_clumps     7
  number_of_tiles     3000
  set_scale_by_groups
  set_scale_by_size
}
```

---

### 466

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: A few more deer for every player. The stone should lie 20 to 23 tiles from the town. The relics must lie at least 40 tiles from every town.
>
> The script has 5,828 characters in 371 lines. What stands where:
> 5-8 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 9-118 <LAND_GENERATION>: 9 blocks, 0 `if`
> 119-148 <TERRAIN_GENERATION>: 3 blocks, 0 `if`
> 149-371 <OBJECTS_GENERATION>: 19 blocks, 1 `if`
>   151-157 create_object TOWN_CENTER for every player
>   159-164 create_object VILLAGER for every player
>   166-172 create_object SCOUT for every player
>   174-182 create_object PINETREE for every player
>   184-192 create_object PINETREE for every player
>   194-218 if REGICIDE: VILLAGER, KING, CASTLE
>   220-228 create_object SHEEP for every player
>   230-239 create_object SHEEP for every player
>   241-250 create_object DEER for every player
>   252-259 create_object BOAR for every player
>   261-268 create_object BOAR for every player
>   270-277 create_object SHORE_FISH
>   279-290 create_object FORAGE for every player
>   292-304 create_object GOLD for every player
>   306-318 create_object STONE for every player
>   320-331 create_object GOLD
>   333-344 create_object STONE
>   346-352 create_object RELIC
>   354-361 create_object SHORE_FISH
>   363-371 create_object SALMON
>
> Names that exist: TOPBOTTOM, LEFTRIGHT.
>
> Lines 241 to 250:
> ```rms
> create_object DEER
> {
> number_of_objects 4
> group_placement_radius 3
> set_loose_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 16
> max_distance_to_players 19
> }
> ```
>
> Lines 306 to 318:
> ```rms
> create_object STONE
> {
> number_of_objects 4
> number_of_groups 2
> group_placement_radius 3
> set_tight_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 14
> max_distance_to_players 17
> min_distance_group_placement 7
> temp_min_distance_group_placement 9
> }
> ```
>
> Lines 346 to 352:
> ```rms
> create_object RELIC
> {
> number_of_objects 5
> min_distance_to_players 25
> min_distance_group_placement 5
> temp_min_distance_group_placement 20
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_object DEER`:** `number_of_objects` was 4 and is now 6. `set_place_for_every_player` gives it to all alike, so the game stays fair. The number is my choice; change it as you like.
- **`create_object STONE`:** the ring was 14 to 17 tiles and is now 20 to 23. I moved both numbers: if the least were greater than the most, nothing would be placed at all.
- **`create_object RELIC`:** `min_distance_to_players` was 25 and is now 40. It is measured from the middle of each player's land. On a small map, too great a distance leaves no room and relics go missing, so count them on the smallest size you play.

Instead of lines 241 to 250:
```rms
create_object DEER
{
number_of_objects 6
group_placement_radius 3
set_loose_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 16
max_distance_to_players 19
}
```

Instead of lines 306 to 318:
```rms
create_object STONE
{
number_of_objects 4
number_of_groups 2
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 20
max_distance_to_players 23
min_distance_group_placement 7
temp_min_distance_group_placement 9
}
```

Instead of lines 346 to 352:
```rms
create_object RELIC
{
number_of_objects 5
min_distance_to_players 40
min_distance_group_placement 5
temp_min_distance_group_placement 20
}
```

---

### 467

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Give the lands of the players 55 percent of the map, not 45. The deer should lie 10 to 26 tiles from the town.
>
> The script has 13,710 characters in 664 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-23 <LAND_GENERATION>: 1 blocks, 0 `if`
>   8 base_terrain PINE_FOREST
>   10-21 create_player_lands
> 24-64 <TERRAIN_GENERATION>: 4 blocks, 0 `if`
> 65-657 <OBJECTS_GENERATION>: 26 blocks, 16 `if`
>   65 #define TCMODE
>   66-72 create_object TOWN_CENTER for every player
>   72 #define INGENTING #define NORMALVILLS
>   73-78 create_object VILLAGER for every player
>   79-98 if MEMORIES / CAMEL_ANIMAL: LEGIONARY, CAMEL_
>   99 #define NIC
>   100-104 dice: JUSTONE, JUSTTWO, JUSTTHREE
>   105 #define HOVINKO
>   106-111 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE, AVIAN_SQUAD_FOUR
>   113 #const STORMY_DOG 862
>   114-138 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / AVIAN_SQUAD_FOUR: HAWK, MACAW, STORMY_DOG
>   140-146 create_object DORADO
>   147-153 create_object TUNA
>   154-160 create_object SNAPPER
>   161-178 dice: 2 chances
>   180-186 create_object SHORE_FISH
>   187-193 dice: CAPTAINFINGRAND, CAPTAINFINGOOD, CAPTAINFINDECENT, CAPTAINFINBAD, CAPTAINFINOUCH
>   195-213 create_object DORADO
>   214-232 create_object TUNA
>   233-251 create_object SNAPPER
>   252-293 dice: 2 chances
>   295-301 create_object SHORE_FISH
>   302-307 create_object RELIC
>   308-311 dice: AMERICANSTYLE, EUROPEANSTYLE
>   313-321 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE and 1 more
>   323-325 if SPLITNOMAD / STANDARD_RESOURCES
>   327-342 if DEATH_MATCH / else
>   344-346 if SPLITNOMAD / STANDARD_RESOURCES
>   348-371 if DEATH_MATCH / else
>   373-375 if SPLITNOMAD / STANDARD_RESOURCES
>   377-391 if DEATH_MATCH / else
>   393-395 if SPLITNOMAD / STANDARD_RESOURCES
>   397-411 if DEATH_MATCH / else
>   413-415 if SPLITNOMAD / STANDARD_RESOURCES
>   417-429 if DEATH_MATCH / else
>   431-433 if SPLITNOMAD / STANDARD_RESOURCES
>   435-440 create_object SCOUT for every player
>   442-451 create_object SHEEP for every player
>   453-462 create_object SHEEP for every player
>   464-473 create_object SHEEP for every player
>   475-484 create_object DEER for every player
>   486-495 create_object BOAR for every player
>   497-506 create_object BOAR for every player
>   509-520 create_object GOLD for every player
>   523-534 create_object GOLD for every player
>   ... more ...
> 658-664 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: PINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 10 to 21:
> ```rms
>   create_player_lands
>   {
>     terrain_type GRASS
>     land_percent 45
>     base_size 14
>     border_fuzziness 15
>     clumping_factor 15
>     left_border 6
>     right_border 6
>     top_border 6
>     bottom_border 6
>   }
> ```
>
> Lines 475 to 484:
> ```rms
> create_object DEER
> {
>   number_of_objects 4
>   number_of_groups 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 30
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_player_lands`:** `land_percent` was 45 and is now 55. That is for all players together: with eight, each has an eighth of it.
- **`create_object DEER`:** the ring was 14 to 30 tiles and is now 10 to 26. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

Instead of lines 10 to 21:
```rms
  create_player_lands
  {
    terrain_type GRASS
    land_percent 55
    base_size 14
    border_fuzziness 15
    clumping_factor 15
    left_border 6
    right_border 6
    top_border 6
    bottom_border 6
  }
```

Instead of lines 475 to 484:
```rms
create_object DEER
{
  number_of_objects 4
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 26
}
```

---

### 468

> **They ask:** Every player should have 4 gold piles here, not 5.
>
> > *[Map of 9,225 characters, whole in the lesson itself.]*

**Vitruvius:** `number_of_objects` was 5 and is now 4. `set_place_for_every_player` gives it to all alike, so the game stays fair.

This goes out:

```rms
create_object GOLD
{
  number_of_objects        5
  group_placement_radius      3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      10
  max_distance_to_players      18
  min_distance_group_placement  3
max_distance_to_other_zones  5
}
```

and this comes in:

```rms
create_object GOLD
{
  number_of_objects        4
  group_placement_radius      3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      10
  max_distance_to_players      18
  min_distance_group_placement  3
max_distance_to_other_zones  5
}
```

All else stays as it was. I have read it, not played it.

---

### 469

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: `WOODS2` should stand in 4 pieces, not 12. The relics lie too near the towns. Push them out.
>
> The script has 15,749 characters in 783 lines. What stands where:
> 2-28 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 29-38 <LAND_GENERATION>: 1 blocks, 0 `if`
> 39-53 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 54-126 <TERRAIN_GENERATION>: 9 blocks, 0 `if`
>   55-61 create_terrain PATCH1
>   62-68 create_terrain WOODS1
>   69-74 create_terrain GROUND
>   75-83 create_terrain WOODS1
>   84-92 create_terrain WOODS2
>   93-99 create_terrain PATCH1
>   100-106 create_terrain PATCH2
>   107-116 create_terrain BEACH
>   117-123 create_terrain WATER
>   123 #define STANDARD_RESOURCES #define TEAM_RANDOM
> 127-783 <OBJECTS_GENERATION>: 24 blocks, 28 `if`
>   127 #define TCMODE
>   128-134 create_object TOWN_CENTER for every player
>   134 #define INGENTING #define NORMALVILLS
>   135-140 create_object VILLAGER for every player
>   141-160 if MEMORIES / CAMEL_ANIMAL: LEGIONARY, CAMEL_
>   161 #define NIC
>   162-166 dice: JUSTONE, JUSTTWO, JUSTTHREE
>   167 #define HOVINKO
>   168-173 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE, AVIAN_SQUAD_FOUR
>   175 #const STORMY_DOG 862
>   176-200 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / AVIAN_SQUAD_FOUR: HAWK, MACAW, STORMY_DOG
>   202-208 create_object DORADO
>   209-215 create_object TUNA
>   216-222 create_object SNAPPER
>   223-240 dice: 2 chances
>   242-248 create_object SHORE_FISH
>   249-254 create_object RELIC
>   255-258 dice: AMERICANSTYLE, EUROPEANSTYLE
>   260-268 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE and 1 more
>   270-272 if SPLITNOMAD / STANDARD_RESOURCES
>   274-289 if DEATH_MATCH / else
>   291-293 if SPLITNOMAD / STANDARD_RESOURCES
>   295-318 if DEATH_MATCH / else
>   320-322 if SPLITNOMAD / STANDARD_RESOURCES
>   324-338 if DEATH_MATCH / else
>   340-342 if SPLITNOMAD / STANDARD_RESOURCES
>   344-358 if DEATH_MATCH / else
>   360-362 if SPLITNOMAD / STANDARD_RESOURCES
>   364-376 if DEATH_MATCH / else
>   378-380 if SPLITNOMAD / STANDARD_RESOURCES
>   382-387 create_object SCOUT for every player
>   389-398 create_object SHEEP for every player
>   400-409 create_object SHEEP for every player
>   411-420 create_object SHEEP for every player
>   422-431 create_object DEER for every player
>   433-442 create_object BOAR for every player
>   444-453 create_object BOAR for every player
>   456-467 create_object GOLD for every player
>   469-480 create_object GOLD for every player
>   483-495 create_object GOLD for every player
>   498-509 create_object STONE for every player
>   512-524 create_object STONE for every player
>   527-537 create_object FORAGE for every player
>   538-549 if TINY_MAP: GOLD
>   551-562 if SMALL_MAP: GOLD
>   ... more ...
>
> Names that exist: PINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 84 to 92:
> ```rms
> create_terrain WOODS2
> {
>   base_terrain GROUND
>   land_percent 3
>   number_of_clumps 12
>   set_scale_by_groups
>   set_avoid_player_start_areas
>   spacing_to_other_terrain_types 3
> }
> ```
>
> Lines 249 to 254:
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

**Vitruvius:** - **`create_terrain WOODS2`:** `number_of_clumps` was 12 and is now 4. The trees stay about as many: the same ground is divided into fewer, so each wood is larger. `set_scale_by_groups` still multiplies the number on larger maps.
- **`create_object RELIC`:** `min_distance_to_players` was 25 and is now 35. It is measured from the middle of each player's land. On a small map, too great a distance leaves no room and relics go missing, so count them on the smallest size you play. The number is my choice; change it as you like.

Instead of lines 84 to 92:
```rms
create_terrain WOODS2
{
  base_terrain GROUND
  land_percent 3
  number_of_clumps 4
  set_scale_by_groups
  set_avoid_player_start_areas
  spacing_to_other_terrain_types 3
}
```

Instead of lines 249 to 254:
```rms
create_object RELIC
{
   number_of_objects            5
   min_distance_to_players     35
   temp_min_distance_group_placement 20
}
```

---

### 470

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Bring the deer nearer to the towns.
>
> The script has 18,452 characters in 938 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-48 <LAND_GENERATION>: 0 blocks, 2 `if`
> 49-157 <TERRAIN_GENERATION>: 0 blocks, 8 `if`
> 158-938 <OBJECTS_GENERATION>: 24 blocks, 30 `if`
>   ... more ...
>   307-325 create_object TUNA
>   326-344 create_object SNAPPER
>   345-386 dice: 2 chances
>   388-394 create_object SHORE_FISH
>   395-400 create_object RELIC
>   401-404 dice: AMERICANSTYLE, EUROPEANSTYLE
>   406-414 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE and 1 more
>   416-418 if SPLITNOMAD / STANDARD_RESOURCES
>   420-435 if DEATH_MATCH / else
>   437-439 if SPLITNOMAD / STANDARD_RESOURCES
>   441-464 if DEATH_MATCH / else
>   466-468 if SPLITNOMAD / STANDARD_RESOURCES
>   470-484 if DEATH_MATCH / else
>   486-488 if SPLITNOMAD / STANDARD_RESOURCES
>   490-504 if DEATH_MATCH / else
>   506-508 if SPLITNOMAD / STANDARD_RESOURCES
>   510-522 if DEATH_MATCH / else
>   524-526 if SPLITNOMAD / STANDARD_RESOURCES
>   528-533 create_object SCOUT for every player
>   535-544 create_object SHEEP for every player
>   545-554 create_object SHEEP for every player
>   556-565 create_object SHEEP for every player
>   567-576 create_object DEER for every player
>   578-587 create_object BOAR for every player
>   589-598 create_object BOAR for every player
>   601-612 create_object GOLD for every player
>   615-626 create_object GOLD for every player
>   627-639 create_object GOLD for every player
>   642-653 create_object STONE for every player
>   656-668 create_object STONE for every player
>   670-680 create_object FORAGE for every player
>   681-692 if TINY_MAP: GOLD
>   694-705 if SMALL_MAP: GOLD
>   707-719 if MEDIUM_MAP: GOLD
>   721-733 if LARGE_MAP: GOLD
>   735-747 if HUGE_MAP: GOLD
>   749-761 if GIGANTIC_MAP: GOLD
>   763-775 if TINY_MAP: STONE
>   777-789 if SMALL_MAP: STONE
>   791-803 if MEDIUM_MAP: STONE
>   805-817 if LARGE_MAP: STONE
>   819-831 if HUGE_MAP: STONE
>   833-845 if GIGANTIC_MAP: STONE
>   847-859 if LARGE_MAP: FORAGE
>   861-873 if HUGE_MAP: FORAGE
>   ... more ...
>
> Names that exist: FOREST__, SNOWPINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT.
>
> Lines 567 to 576:
> ```rms
> create_object DEER
> {
>   number_of_objects 4
>   number_of_groups 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 30
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The ring was 14 to 30 tiles and is now 11 to 27. I moved both numbers: if the least were greater than the most, nothing would be placed at all. The number is my choice; change it as you like.

Instead of lines 567 to 576:
```rms
create_object DEER
{
  number_of_objects 4
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 11
  max_distance_to_players 27
}
```

---

### 471

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Change `PINE_FOREST` from 9 to 14 percent.
>
> The script has 15,445 characters in 770 lines. What stands where:
> 2-8 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 9-36 <LAND_GENERATION>: 1 blocks, 0 `if`
> 37-134 <TERRAIN_GENERATION>: 12 blocks, 0 `if`
>   39-44 create_terrain WATER
>   46-51 create_terrain WATER
>   53-58 create_terrain WATER
>   60-65 create_terrain WATER
>   67-72 create_terrain WATER
>   74-79 create_terrain WATER
>   81-86 create_terrain WATER
>   88-93 create_terrain WATER
>   97-103 create_terrain MED_WATER
>   105-111 create_terrain DEEP_WATER
>   113-121 create_terrain PINE_FOREST
>   123-131 create_terrain PALM_DESERT
>   131 #define STANDARD_RESOURCES #define TEAM_RANDOM
> 135-770 <OBJECTS_GENERATION>: 26 blocks, 16 `if`
>
> Names that exist: PINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 113 to 121:
> ```rms
> create_terrain PINE_FOREST
> {
>   base_terrain GRASS
>   spacing_to_other_terrain_types 5
>   land_percent 9
>   number_of_clumps 23
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 9 and is now 14. It is a share of the whole map, divided among the clumps, and only ground of `GRASS` can become wood.

Instead of lines 113 to 121:
```rms
create_terrain PINE_FOREST
{
  base_terrain GRASS
  spacing_to_other_terrain_types 5
  land_percent 14
  number_of_clumps 23
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 472

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: `PINE_FOREST` should stand in 7 pieces, not 15.
>
> The script has 17,154 characters in 847 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-64 <LAND_GENERATION>: 1 blocks, 1 `if`
> 65-106 <TERRAIN_GENERATION>: 3 blocks, 1 `if`
>   66-72 create_terrain SNOW
>   73-82 create_terrain PINE_FOREST
>   83-89 create_terrain MED_WATER
>   90-105 if BIG_BLUE_SNOW: SNOW_FOREST
> 107-110 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 111-847 <OBJECTS_GENERATION>: 20 blocks, 29 `if`
>
> Names that exist: PINE__, SNOWPINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT.
>
> Lines 73 to 82:
> ```rms
> create_terrain PINE_FOREST
> {
>     land_percent 11
>   base_terrain SNOW
>     number_of_clumps 15
>     clumping_factor 25
>     spacing_to_other_terrain_types 2
>     set_avoid_player_start_areas
>     set_scale_by_groups
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_clumps` was 15 and is now 7. The trees stay about as many: the same ground is divided into fewer, so each wood is larger. `set_scale_by_groups` still multiplies the number on larger maps.

Instead of lines 73 to 82:
```rms
create_terrain PINE_FOREST
{
    land_percent 11
  base_terrain SNOW
    number_of_clumps 7
    clumping_factor 25
    spacing_to_other_terrain_types 2
    set_avoid_player_start_areas
    set_scale_by_groups
}
```

---

### 473

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The deer should lie 20 to 36 tiles from the town.
>
> The script has 14,072 characters in 755 lines. What stands where:
> 4-10 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 11-74 <LAND_GENERATION>: 0 blocks, 1 `if`
> 75-108 <TERRAIN_GENERATION>: 0 blocks, 1 `if`
> 109-755 <OBJECTS_GENERATION>: 24 blocks, 18 `if`
>   110-116 create_object TOWN_CENTER for every player
>   118-123 create_object VILLAGER for every player
>   125-131 create_object SCOUT for every player
>   132-136 dice: RELICCOOL, RELICFEW, RELICBAD
>   138-168 create_object RELIC
>   169-173 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE
>   175-218 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE: HAWK, MACAW
>   220-224 dice: CAPTAINFINDECENT, CAPTAINFINBAD, CAPTAINFINOUCH
>   226-240 create_object DORADO
>   241-255 create_object TUNA
>   256-270 create_object SNAPPER
>   271-304 dice: 2 chances
>   306-312 create_object SHORE_FISH
>   316-324 create_object SHEEP for every player
>   326-335 create_object SHEEP for every player
>   337-346 create_object SHEEP for every player
>   348-358 create_object DEER for every player
>   360-368 create_object BOAR for every player
>   370-377 create_object BOAR for every player
>   381-391 create_object FORAGE for every player
>   395-406 create_object GOLD for every player
>   410-421 create_object GOLD for every player
>   425-436 create_object GOLD for every player
>   440-451 create_object STONE for every player
>   455-466 create_object STONE for every player
>   467-478 if TINY_MAP: GOLD
>   480-491 if SMALL_MAP: GOLD
>   493-505 if MEDIUM_MAP: GOLD
>   507-519 if LARGE_MAP: GOLD
>   521-533 if HUGE_MAP: GOLD
>   535-547 if GIGANTIC_MAP: GOLD
>   549-561 if TINY_MAP: STONE
>   563-575 if SMALL_MAP: STONE
>   577-589 if MEDIUM_MAP: STONE
>   591-603 if LARGE_MAP: STONE
>   605-617 if HUGE_MAP: STONE
>   619-631 if GIGANTIC_MAP: STONE
>   633-645 if LARGE_MAP: FORAGE
>   647-659 if HUGE_MAP: FORAGE
>   661-673 if GIGANTIC_MAP: FORAGE
>   675-683 create_object PINETREE for every player
>   684-692 create_object PINETREE for every player
>   694-702 create_object WOLF for every player
>   704-714 create_object WOLF
>   715-731 if MODE_1 / MODE_2
>   ... more ...
>
> Names that exist: CAPTAINFINOUCH, CAPTAINFINBAD, CAPTAINFINDECENT, AVIAN_SQUAD_THREE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_ONE, RELICBAD, RELICFEW, RELICCOOL, MODE_2, MODE_1, SY_CLIFFY_ARENA.
>
> Lines 348 to 358:
> ```rms
> create_object DEER
> {
>   number_of_objects          4
>   group_variance             1
>   group_placement_radius     3
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    14
>   max_distance_to_players    30
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The ring was 14 to 30 tiles and is now 20 to 36. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

Instead of lines 348 to 358:
```rms
create_object DEER
{
  number_of_objects          4
  group_variance             1
  group_placement_radius     3
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    20
  max_distance_to_players    36
}
```

---

### 474

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Keep `MOUNTAIN_FOREST` 10 tiles away from the middle of the towns.
>
> The script has 45,071 characters in 1,185 lines. What stands where:
> 1-71 before the first section: 0 blocks, 2 `if`
> 72-88 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 89-262 <LAND_GENERATION>: 70 blocks, 1 `if`
> 263-302 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 303-306 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 307-561 <TERRAIN_GENERATION>: 36 blocks, 0 `if`
>   ... more ...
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
>   528-535 create_terrain BASE_BLEND_C
>   537-544 create_terrain BASE_BLEND_D
>   546-552 create_terrain WATER_AZURE
>   554-560 create_terrain SHALLOWS
> 562-1185 <OBJECTS_GENERATION>: 21 blocks, 7 `if`
>
> Names that exist: FLAG_SET, FLAG_CHANCE, AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_TYPE_BALANCED, STRAGGLER_CAA_B = 7001, STRAGGLER_CAA_A = 7000, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 0, LUREABLE_COUNT = 1, HUNTABLE_SMALL_GROUPS = 1, HUNTABLE_SMALL_COUNT = 8, HUNTABLE_GROUPS = 1, HUNTABLE_COUNT = 4, HERDABLE_STARTING_COUNT_FOUR.
>
> Actor areas that are taken: 7000 (PLACEHOLDER_GENERIC), 7001 (PLACEHOLDER_GENERIC), 7002 (PLACEHOLDER_GENERIC), 7003 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 8000 (PLANT_DEAD), 5001 (SKELETON), 8001 (SKELETON), 8002 (FLAG_P), 8003 (BOULDER_B), 8004 (BOULDER_A), 8005 (BOULDER_A), 8006 (CACTUS).
>
> Lines 439 to 447:
> ```rms
>   create_terrain MOUNTAIN_FOREST
>   {
>     base_terrain MOUNTAIN_TERRAIN
>     land_percent 4
>     number_of_clumps 18
>     set_scale_by_groups
>     height_limits 2 4
>     spacing_to_other_terrain_types 2
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `set_avoid_player_start_areas 10` keeps this wood about 10 tiles from the middle of each player's land. The number behind it works only in the Definitive Edition.

Instead of lines 439 to 447:
```rms
  create_terrain MOUNTAIN_FOREST
  {
    base_terrain MOUNTAIN_TERRAIN
    land_percent 4
    number_of_clumps 18
    set_scale_by_groups
    height_limits 2 4
    spacing_to_other_terrain_types 2
    set_avoid_player_start_areas 10
  }
```

---

### 475

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Sometimes `BASE_FOREST` grows right beside my Town Center. Stop that.
>
> The script has 231,078 characters in 8,866 lines. What stands where:
> 1-1909 before the first section: 0 blocks, 75 `if`
> 1910-2212 <PLAYER_SETUP>: 0 blocks, 6 `if`
> 2213-2319 <LAND_GENERATION>: 4 blocks, 0 `if`
> 2320-2321 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 2322-5404 <TERRAIN_GENERATION>: 290 blocks, 20 `if`
>   ... more ...
>       4305-4310 create_terrain SPAWN_TERRAIN
>       4312-4317 create_terrain SPAWN_TERRAIN
>       4319-4324 create_terrain SPAWN_TERRAIN
>       4326-4331 create_terrain SPAWN_TERRAIN
>       4333-4338 create_terrain SPAWN_TERRAIN
>       4340-4345 create_terrain SPAWN_TERRAIN
>       4347-4352 create_terrain SPAWN_TERRAIN
>       4354-4359 create_terrain SPAWN_TERRAIN
>       4361-4366 create_terrain SPAWN_TERRAIN
>       4368-4373 create_terrain SPAWN_TERRAIN
>       4375-4380 create_terrain SPAWN_TERRAIN
>       4382-4387 create_terrain SPAWN_TERRAIN
>       4389-4394 create_terrain SPAWN_TERRAIN
>     4395 endif of DEBUG_MODE
>   4396 endif of SECURE_FOREST
>   4398-4405 create_terrain SPAWN_FOREST_PLACEHOLDER
>   4407-4413 create_terrain SPAWN_FOREST_VARIATION
>   4415-4421 create_terrain SPAWN_FOREST_VARIATION
>   4423-4430 create_terrain SPAWN_TERRAIN
>   4432-4439 create_terrain SPAWN_BLEND_A
>   4441-4449 create_terrain SPAWN_BLEND_B
>   4451-4458 create_terrain SPAWN_BLEND_C
>   4460-4467 create_terrain BASE_FOREST
>   4469-4475 create_terrain BASE_FOREST_VARIATION
>   4477-4484 create_terrain BASE_TERRAIN
>   4486-4493 create_terrain BASE_TERRAIN
>   4495-4502 create_terrain BASE_TERRAIN
>   4504-4511 create_terrain BASE_TERRAIN
>   4513-4520 create_terrain BASE_TERRAIN
>   4522-4529 create_terrain BASE_TERRAIN
>   4531-4538 create_terrain BASE_TERRAIN
>   4540-4547 create_terrain BASE_TERRAIN
>   4549-4556 create_terrain BASE_TERRAIN
>   4558-4565 create_terrain BASE_TERRAIN
>   4567-4574 create_terrain BASE_TERRAIN
>   4576-4583 create_terrain BASE_TERRAIN
>   4585-4592 create_terrain BASE_TERRAIN
>   4594-4601 create_terrain BASE_TERRAIN
>   4603-4610 create_terrain BASE_TERRAIN
>   4612-4619 create_terrain BASE_TERRAIN
>   4621-4628 create_terrain BASE_TERRAIN
>   4630-4637 create_terrain BASE_TERRAIN
>   4639-4646 create_terrain BASE_TERRAIN
>   4648-4655 create_terrain BASE_TERRAIN
>   4657-4664 create_terrain BASE_BLEND_A
>   ... more ...
> 5405-5417 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 5418-8866 <OBJECTS_GENERATION>: 126 blocks, 49 `if`
>
> Names that exist: AESTHETICS, PLACEMENT_B, PLACEMENT_A, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF.
>
> Actor areas that are taken: 1011 (MINING_CAMP), 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1310 (BARRACKS), 1320 (BLACKSMITH), 500 (FLOWERS_A), 501 (PLANT_SHRUB_GREEN), 101 (RELIC).
>
> Lines 4460 to 4467:
> ```rms
>   create_terrain BASE_FOREST
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 3
>     number_of_clumps 24
>     set_scale_by_groups
>     spacing_to_other_terrain_types 3
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `set_avoid_player_start_areas 12` keeps this wood about 12 tiles from the middle of each player's land. The number behind it works only in the Definitive Edition. The number is my choice; change it as you like.

Instead of lines 4460 to 4467:
```rms
  create_terrain BASE_FOREST
  {
    base_terrain BASE_TERRAIN
    land_percent 3
    number_of_clumps 24
    set_scale_by_groups
    spacing_to_other_terrain_types 3
    set_avoid_player_start_areas 12
  }
```

---

### 476

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The berry bushes should lie 6 to 8 tiles from the town. The deer should lie 11 to 27 tiles from the town.
>
> The script has 19,584 characters in 932 lines. What stands where:
> 1-9 before the first section: 0 blocks, 0 `if`
> 10-14 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 15-72 <LAND_GENERATION>: 2 blocks, 1 `if`
> 73-202 <TERRAIN_GENERATION>: 0 blocks, 4 `if`
> 203-894 <OBJECTS_GENERATION>: 25 blocks, 23 `if`
>   209-215 create_object TOWN_CENTER for every player
>   217-222 create_object VILLAGER for every player
>   224-230 create_object SCOUT for every player
>   232-242 create_object RELIC
>   244-250 create_object WALL for every player
>   254-277 if REGICIDE: VILLAGER, KING, CASTLE
>   281-291 create_object FORAGE for every player
>   295-306 create_object GOLD for every player
>   310-321 create_object GOLD for every player
>   325-336 create_object GOLD for every player
>   340-351 create_object STONE for every player
>   355-366 create_object STONE for every player
>   370-410 if TROPICAL_MAP / else: TURKEY, SHEEP
>   412-422 create_object DEER for every player
>   424-428 if TROPICAL_MAP / else: JAVELINA, BOAR
>   429 {
>   430 number_of_objects 1
>   431 set_loose_grouping
>   432 set_gaia_object_only
>   433 set_place_for_every_player
>   434 min_distance_to_players 16
>   435 max_distance_to_players 22
>   436 }
>   438-442 if TROPICAL_MAP / else: JAVELINA, BOAR
>   443 {
>   444 number_of_objects 1
>   445 set_gaia_object_only
>   446 set_place_for_every_player
>   447 min_distance_to_players 16
>   448 max_distance_to_players 22
>   449 }
>   451-471 if TROPICAL_MAP / else: JAGUAR, WOLF
>   475-487 if LARGE_MAP: FORAGE
>   489-501 if HUGE_MAP: FORAGE
>   503-515 if GIGANTIC_MAP: FORAGE
>   519-531 if TINY_MAP: GOLD
>   533-544 if SMALL_MAP: GOLD
>   546-558 if MEDIUM_MAP: GOLD
>   560-572 if LARGE_MAP: GOLD
>   574-586 if HUGE_MAP: GOLD
>   588-600 if GIGANTIC_MAP: GOLD
>   604-616 if TINY_MAP: STONE
>   618-630 if SMALL_MAP: STONE
>   632-644 if MEDIUM_MAP: STONE
>   646-658 if LARGE_MAP: STONE
>   ... more ...
> 895-932 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: ALPINE_MAP, ASIAN_MAP.
>
> Lines 281 to 291:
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
> Lines 412 to 422:
> ```rms
> create_object DEER
> {
>   number_of_objects          4
>   group_variance             1
>   group_placement_radius     3
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    14
>   max_distance_to_players    30
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_object FORAGE`:** the ring was 10 to 12 tiles and is now 6 to 8. I moved both numbers: if the least were greater than the most, nothing would be placed at all.
- **`create_object DEER`:** the ring was 14 to 30 tiles and is now 11 to 27. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

Instead of lines 281 to 291:
```rms
create_object FORAGE
{
  number_of_objects          6
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    6
  max_distance_to_players    8
  min_distance_group_placement  6
}
```

Instead of lines 412 to 422:
```rms
create_object DEER
{
  number_of_objects          4
  group_variance             1
  group_placement_radius     3
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    11
  max_distance_to_players    27
}
```

---

### 477

> **They ask:** Every player should have 4 boars here, not 2.
>
> > *[Map of 10,131 characters, whole in the lesson itself.]*

**Vitruvius:** `number_of_objects` was 2 and is now 4. `set_place_for_every_player` gives it to all alike, so the game stays fair.

This goes out:

```rms
create_object BOAR
{
  number_of_objects 2
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 16
  max_distance_to_players 22
}
```

and this comes in:

```rms
create_object BOAR
{
  number_of_objects 4
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 16
  max_distance_to_players 22
}
```

All else stays as it was. I have read it, not played it.

---

### 478

> **They ask:** The relics lie in a heap. Scatter them.
>
> > *[Map of 7,703 characters, whole in the lesson itself.]*

**Vitruvius:** `temp_min_distance_group_placement` was 3 and is now 9. It keeps the relics apart from each other, and troubles nothing that is placed later. The number is my choice; change it as you like.

This goes out:

```rms
create_object RELIC /* in center */
{
  number_of_objects 10
  set_gaia_object_only
  terrain_to_place_on DIRT_SNOW
  temp_min_distance_group_placement 3
  set_scaling_to_map_size
}
```

and this comes in:

```rms
create_object RELIC /* in center */
{
  number_of_objects 10
  set_gaia_object_only
  terrain_to_place_on DIRT_SNOW
  temp_min_distance_group_placement 9
  set_scaling_to_map_size
}
```

All else stays as it was. I have read it, not played it.

---

### 479

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Change `PINE_FOREST` from 6 to 9 percent.
>
> The script has 16,969 characters in 841 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-62 <LAND_GENERATION>: 5 blocks, 0 `if`
> 63-89 <TERRAIN_GENERATION>: 2 blocks, 1 `if`
>   65-74 create_terrain PINE_FOREST
>   76-82 create_terrain MED_WATER
>   82 #define STANDARD_RESOURCES
>   83-85 if TINY_MAP / SMALL_MAP
>   86 #define TEAM_RANDOM
> 90-841 <OBJECTS_GENERATION>: 26 blocks, 28 `if`
>
> Names that exist: PINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 65 to 74:
> ```rms
> create_terrain PINE_FOREST
> {
>   base_terrain GRASS2
>   land_percent 6
>   number_of_clumps 15
>   clumping_factor 15
>   spacing_to_other_terrain_types 5
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 6 and is now 9. It is a share of the whole map, divided among the clumps, and only ground of `GRASS2` can become wood.

Instead of lines 65 to 74:
```rms
create_terrain PINE_FOREST
{
  base_terrain GRASS2
  land_percent 9
  number_of_clumps 15
  clumping_factor 15
  spacing_to_other_terrain_types 5
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

[Next page](tune_v1_23.md)
