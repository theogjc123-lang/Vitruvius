# For the next class: small wishes about a real map, number by number, page 13 of 30

### 259

> **They ask:** A few more sheep for every player. Keep the relics 40 tiles apart.
>
> > *[Map of 4,711 characters, whole in the lesson itself.]*

**Vitruvius:** - **`create_object SHEEP`:** `number_of_objects` was 2 and is now 5. `set_place_for_every_player` gives it to all alike, so the game stays fair. The number is my choice; change it as you like.
- **`create_object RELIC`:** `temp_min_distance_group_placement` was 30 and is now 40. It keeps the relics apart from each other, and troubles nothing that is placed later.

**1.** This goes out:

```rms
create_object SHEEP
{
  number_of_objects 2
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 3
  max_distance_to_players 5
}
```

and this comes in:

```rms
create_object SHEEP
{
  number_of_objects 5
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 3
  max_distance_to_players 5
}
```

**2.** This goes out:

```rms
create_object RELIC
{
  number_of_objects 5
  terrain_to_place_on LAND
  temp_min_distance_group_placement 30
  max_distance_to_other_zones 5
}
```

and this comes in:

```rms
create_object RELIC
{
  number_of_objects 5
  terrain_to_place_on LAND
  temp_min_distance_group_placement 40
  max_distance_to_other_zones 5
}
```

All else stays as it was. I have read it, not played it.

---

### 260

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: I want many small woods instead of a few large ones. Look at `FOREST`.
>
> The script has 16,550 characters in 811 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-22 <LAND_GENERATION>: 1 blocks, 0 `if`
> 23-54 <TERRAIN_GENERATION>: 3 blocks, 0 `if`
>   25-33 create_terrain FOREST
>   35-42 create_terrain GRASS3
>   44-51 create_terrain GRASS
>   51 #define STANDARD_RESOURCES #define TEAM_RANDOM
> 55-811 <OBJECTS_GENERATION>: 26 blocks, 28 `if`
>
> Names that exist: FOREST__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 25 to 33:
> ```rms
> create_terrain FOREST
> {
>   base_terrain GRASS
>   number_of_clumps 40
>   spacing_to_other_terrain_types 5
>   land_percent 2
>   set_avoid_player_start_areas
>   set_scale_by_size
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_clumps` was 40 and is now 80. The trees stay about as many: the same ground is divided into more pieces, so each is smaller. The number is my choice; change it as you like.

Instead of lines 25 to 33:
```rms
create_terrain FOREST
{
  base_terrain GRASS
  number_of_clumps 80
  spacing_to_other_terrain_types 5
  land_percent 2
  set_avoid_player_start_areas
  set_scale_by_size
}
```

---

### 261

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Every player should have 4 berry bushes here, not 6.
>
> The script has 10,635 characters in 513 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-9 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 10-23 <LAND_GENERATION>: 1 blocks, 0 `if`
> 24-25 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 26-61 <TERRAIN_GENERATION>: 4 blocks, 0 `if`
> 62-513 <OBJECTS_GENERATION>: 27 blocks, 13 `if`
>   ... more ...
>   97-101 dice: JUSTONE, JUSTTWO, JUSTTHREE
>   102 #define HOVINKO
>   106-110 create_object TRANSPORT_SHIP for every player
>   111-116 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE, AVIAN_SQUAD_FOUR
>   118 #const STORMY_DOG 862
>   119-143 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / AVIAN_SQUAD_FOUR: HAWK, MACAW, STORMY_DOG
>   145-151 create_object DORADO
>   152-158 create_object TUNA
>   159-165 create_object SNAPPER
>   166-183 dice: 2 chances
>   185-191 create_object SHORE_FISH
>   192-197 create_object RELIC
>   198-201 dice: AMERICANSTYLE, EUROPEANSTYLE
>   203-211 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE and 1 more
>   213-215 if SPLITNOMAD / STANDARD_RESOURCES
>   217-232 if DEATH_MATCH / else
>   234-236 if SPLITNOMAD / STANDARD_RESOURCES
>   238-261 if DEATH_MATCH / else
>   263-265 if SPLITNOMAD / STANDARD_RESOURCES
>   267-281 if DEATH_MATCH / else
>   283-285 if SPLITNOMAD / STANDARD_RESOURCES
>   287-301 if DEATH_MATCH / else
>   303-305 if SPLITNOMAD / STANDARD_RESOURCES
>   307-319 if DEATH_MATCH / else
>   321-323 if SPLITNOMAD / STANDARD_RESOURCES
>   325-330 create_object SCOUT for every player
>   334-340 create_object MARLIN1
>   341-347 create_object DORADO
>   348-355 create_object RUBBLE_1_X_1
>   356-363 create_object RUBBLE_2_X_2
>   364-371 create_object RUBBLE_3_X_3
>   372-380 create_object STATUE
>   381-391 create_object GRAVE
>   395-404 create_object GOLD
>   405-414 create_object STONE
>   416-424 create_object SHEEP for every player
>   425-434 create_object SHEEP for every player
>   436-445 create_object FORAGE for every player
>   446-453 create_object BOAR for every player
>   454-462 create_object DEER for every player
>   465-476 create_object GOLD for every player
>   479-490 create_object STONE for every player
>   493 #define PINE__
>   496-504 create_object PINE_FOREST_TREE for every player
>   505-513 create_object PINE_FOREST_TREE for every player
>
> Names that exist: PINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 436 to 445:
> ```rms
> create_object FORAGE
> {
>   number_of_objects 6
>   set_tight_grouping
>   group_placement_radius 4
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 12
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_objects` was 6 and is now 4. `set_place_for_every_player` gives it to all alike, so the game stays fair.

Instead of lines 436 to 445:
```rms
create_object FORAGE
{
  number_of_objects 4
  set_tight_grouping
  group_placement_radius 4
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 12
}
```

---

### 262

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Every player should have 3 boars here, not 2. Fewer relics, please.
>
> The script has 7,703 characters in 378 lines. What stands where:
> 1-9 before the first section: 0 blocks, 0 `if`
> 10-12 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 13-85 <LAND_GENERATION>: 3 blocks, 0 `if`
> 86-114 <ELEVATION_GENERATION>: 1 blocks, 1 `if`
> 115-180 <TERRAIN_GENERATION>: 6 blocks, 0 `if`
> 181-358 <OBJECTS_GENERATION>: 17 blocks, 1 `if`
>   182-187 create_object TOWN_CENTER for every player
>   188-193 create_object SCOUT for every player
>   194-199 create_object VILLAGER for every player
>   200-210 create_object GOLD for every player
>   211-222 create_object GOLD for every player
>   223-234 create_object GOLD for every player
>   235-247 create_object STONE
>   248 if DEATH_MATCH
>   249 else
>     250-258 create_object SHEEP for every player
>     259-268 create_object SHEEP for every player
>     269-276 create_object BOAR for every player
>     277-286 create_object FORAGE for every player
>     287-295 create_object DEER for every player
>     296-303 create_object WOLF for every player
>     304-312 create_object SNOW_PINE_TREE for every player
>     313-321 create_object SNOW_PINE_TREE for every player
>   322 endif of DEATH_MATCH
>   324-331 create_object RELIC
>   332-336 create_object SHORE_FISH
>   337-357 if REGICIDE: VILLAGER, KING, CASTLE
> 359-378 <CLIFF_GENERATION>: 0 blocks, 1 `if`
>
> Names that exist: ICY_BEACH = 37, MOUNTAINSIDE.
>
> Lines 269 to 276:
> ```rms
> create_object BOAR
> {
>   number_of_objects 2
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 16
>   max_distance_to_players 22
> }
> ```
>
> Lines 324 to 331:
> ```rms
> create_object RELIC /* in center */
> {
>   number_of_objects 10
>   set_gaia_object_only
>   terrain_to_place_on DIRT_SNOW
>   temp_min_distance_group_placement 3
>   set_scaling_to_map_size
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_object BOAR`:** `number_of_objects` was 2 and is now 3. `set_place_for_every_player` gives it to all alike, so the game stays fair.
- **`create_object RELIC`:** `number_of_objects` was 10 and is now 9. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`. The number is my choice; change it as you like.

Instead of lines 269 to 276:
```rms
create_object BOAR
{
  number_of_objects 3
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 16
  max_distance_to_players 22
}
```

Instead of lines 324 to 331:
```rms
create_object RELIC /* in center */
{
  number_of_objects 9
  set_gaia_object_only
  terrain_to_place_on DIRT_SNOW
  temp_min_distance_group_placement 3
  set_scaling_to_map_size
}
```

---

### 263

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Every player should have 2 deer here, not 4. The boars should lie 18 to 28 tiles from the town.
>
> The script has 16,824 characters in 817 lines. What stands where:
> 1-3 before the first section: 0 blocks, 0 `if`
> 4-14 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 15-18 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 19-90 <LAND_GENERATION>: 3 blocks, 1 `if`
> 91-226 <TERRAIN_GENERATION>: 2 blocks, 4 `if`
> 227-800 <OBJECTS_GENERATION>: 20 blocks, 18 `if`
>   235-241 create_object TOWN_CENTER for every player
>   243-248 create_object VILLAGER for every player
>   250-256 create_object SCOUT for every player
>   257-279 if REGICIDE: VILLAGER, KING, CASTLE
>   281-285 dice: RELICCOOL, RELICFEW, RELICBAD
>   287-317 create_object RELIC
>   321 #include_drs land_and_water_resources.inc 54102
>   323-333 create_object SHEEP for every player
>   334-358 if DESERT_MAP / FROZEN_MAP / else: PALMTREE, SNOWPINETREE, OAKTREE
>   360-366 create_object DORADO
>   368-374 create_object SNAPPER
>   376-382 create_object SHORE_FISH
>   385-395 create_object FORAGE for every player
>   397-406 create_object SHEEP for every player
>   408-417 create_object SHEEP for every player
>   419-428 create_object DEER for every player
>   430-439 create_object BOAR for every player
>   442-454 create_object GOLD for every player
>   456-467 create_object GOLD for every player
>   470-481 create_object GOLD for every player
>   484-495 create_object STONE for every player
>   498-509 create_object STONE for every player
>   510-522 if TINY_MAP: GOLD
>   524-535 if SMALL_MAP: GOLD
>   537-549 if MEDIUM_MAP: GOLD
>   551-563 if LARGE_MAP: GOLD
>   565-577 if HUGE_MAP: GOLD
>   579-591 if GIGANTIC_MAP: GOLD
>   593-605 if TINY_MAP: STONE
>   607-619 if SMALL_MAP: STONE
>   621-633 if MEDIUM_MAP: STONE
>   635-647 if LARGE_MAP: STONE
>   649-661 if HUGE_MAP: STONE
>   663-675 if GIGANTIC_MAP: STONE
>   677-689 if LARGE_MAP: FORAGE
>   691-703 if HUGE_MAP: FORAGE
>   705-717 if GIGANTIC_MAP: FORAGE
>   719-727 create_object WOLF for every player
>   729-739 create_object WOLF
>   740-797 if DESERT_MAP / FROZEN_MAP / else: PALMTREE, SNOWPINETREE, OAK_FOREST_TREE
> 801-817 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: RELICBAD, RELICFEW, RELICCOOL, FROZEN_MAP, DESERT_MAP, TURK_OASIS.
>
> Lines 419 to 428:
> ```rms
> create_object DEER
> {
> number_of_objects 4
> number_of_groups 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 22
> }
> ```
>
> Lines 430 to 439:
> ```rms
> create_object BOAR
> {
>    number_of_objects 1
> number_of_groups 2
> set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 22
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_object DEER`:** `number_of_objects` was 4 and is now 2. `set_place_for_every_player` gives it to all alike, so the game stays fair.
- **`create_object BOAR`:** the ring was 12 to 22 tiles and is now 18 to 28. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

Instead of lines 419 to 428:
```rms
create_object DEER
{
number_of_objects 2
number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 22
}
```

Instead of lines 430 to 439:
```rms
create_object BOAR
{
   number_of_objects 1
number_of_groups 2
set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 18
  max_distance_to_players 28
}
```

---

### 264

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Sometimes `BASE_FOREST` grows right beside my Town Center. Stop that.
>
> The script has 34,356 characters in 1,059 lines. What stands where:
> 1-73 before the first section: 0 blocks, 2 `if`
> 74-90 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 91-171 <LAND_GENERATION>: 6 blocks, 0 `if`
> 172-181 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 182-185 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 186-407 <TERRAIN_GENERATION>: 42 blocks, 0 `if`
>   187 #include_drs includes/colour.inc
>   188 color_correction COLOUR_MOOD
>   190-197 create_terrain PLACEHOLDER_TERRAIN_A
>   199-204 create_terrain SPAWN_TERRAIN
>   206 create_terrain WATER_SHALLOW
>   207 create_terrain WATER_SHALLOW
>   208 create_terrain WATER_SHALLOW
>   209 create_terrain WATER_SHALLOW
>   211-218 create_terrain PLACEHOLDER_TERRAIN_A
>   220-225 create_terrain SPAWN_TERRAIN
>   227 create_terrain WATER_SHALLOW
>   228 create_terrain WATER_SHALLOW
>   229 create_terrain WATER_SHALLOW
>   230 create_terrain WATER_SHALLOW
>   232-239 create_terrain PLACEHOLDER_TERRAIN_A
>   241-246 create_terrain SPAWN_TERRAIN
>   248 create_terrain WATER_SHALLOW
>   249 create_terrain WATER_SHALLOW
>   250 create_terrain WATER_SHALLOW
>   251 create_terrain WATER_SHALLOW
>   253-260 create_terrain PLACEHOLDER_TERRAIN_A
>   262-267 create_terrain SPAWN_TERRAIN
>   269 create_terrain WATER_SHALLOW
>   270 create_terrain WATER_SHALLOW
>   271 create_terrain WATER_SHALLOW
>   272 create_terrain WATER_SHALLOW
>   274-281 create_terrain PLACEHOLDER_TERRAIN_A
>   283-288 create_terrain SPAWN_TERRAIN
>   290 create_terrain WATER_SHALLOW
>   291 create_terrain WATER_SHALLOW
>   292 create_terrain WATER_SHALLOW
>   293 create_terrain WATER_SHALLOW
>   295-302 create_terrain BASE_FOREST
>   304-312 create_terrain POND_TERRAIN
>   314-321 create_terrain WATER_MEDIUM
>   323-332 create_terrain BASE_BLEND_A
>   334-343 create_terrain BASE_BLEND_B
>   345-354 create_terrain BASE_BLEND_C
>   356-365 create_terrain BASE_BLEND_D
>   367-373 create_terrain BASE_FOREST_VARIATION_A
>   375-381 create_terrain BASE_FOREST_VARIATION_B
>   383-390 create_terrain WATER_MEDIUM
>   392-398 create_terrain POWDER_LIGHT
>   400-406 create_terrain POWDER_LIGHT
> 408-1059 <OBJECTS_GENERATION>: 15 blocks, 5 `if`
>
> Names that exist: AESTHETICS, EXTRA_STUFF, RELIC_TYPE_UNRESTRICTED, STRAGGLER_GROUPS = 16, SALTWATER_COUNT = 0, FRESHWATER_SPACING = 12, PREDATOR_GROUPS = 0, CAPTURE_RANDOM, CAPTURE_ACTOR_AREA_RADIUS = 24, CAPTURE_ZONE_DISTANCE = 8, CAPTURE_DISTANCE = 18, REGICIDE_SAFE, VILLAGER_DISTANCE = 0, VILLAGER_IGNORE_RESTRICTIONS, RESOURCE_RESTRICTION = 2, RESOURCE_SPACING_FAR = 20.
>
> Actor areas that are taken: 7000 (NERITIC_A), 7001 (PLACEHOLDER_GENERIC), 7002 (PLACEHOLDER_GENERIC), 2600 (TRANSPORT_SHIP), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1035 (HERDABLE_B), 1040 (HUNTABLE_SMALL_B), 1050 (LUREABLE_B), 1060 (FURBEARER_B), 8000 (SEA_ROCKS_A), 8001 (SKELETON).
>
> Lines 295 to 302:
> ```rms
>   create_terrain BASE_FOREST
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 12
>     number_of_clumps 24
>     set_scale_by_groups
>     spacing_to_other_terrain_types 2
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `set_avoid_player_start_areas 12` keeps this wood about 12 tiles from the middle of each player's land. The number behind it works only in the Definitive Edition. The number is my choice; change it as you like.

Instead of lines 295 to 302:
```rms
  create_terrain BASE_FOREST
  {
    base_terrain BASE_TERRAIN
    land_percent 12
    number_of_clumps 24
    set_scale_by_groups
    spacing_to_other_terrain_types 2
    set_avoid_player_start_areas 12
  }
```

---

### 265

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The berry bushes should lie 7 to 8 tiles from the town. The relics must lie at least 35 tiles from every town. Set the wolves from 2 to 4.
>
> The script has 7,160 characters in 444 lines. What stands where:
> 5-8 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 9-59 <LAND_GENERATION>: 3 blocks, 1 `if`
> 60-103 <TERRAIN_GENERATION>: 2 blocks, 1 `if`
> 104-430 <OBJECTS_GENERATION>: 22 blocks, 2 `if`
>   106-166 if DESERT_MAP / else: PALMTREE, OAKTREE
>   168-174 create_object TOWN_CENTER for every player
>   176-181 create_object VILLAGER for every player
>   183-189 create_object SCOUT for every player
>   191-215 if REGICIDE: VILLAGER, KING, CASTLE
>   217-225 create_object SHEEP for every player
>   227-237 create_object SHEEP for every player
>   239-248 create_object DEER for every player
>   250-259 create_object BOAR for every player
>   261-269 create_object BOAR for every player
>   271-281 create_object FORAGE for every player
>   283-294 create_object GOLD for every player
>   296-307 create_object GOLD for every player
>   309-320 create_object GOLD for every player
>   322-333 create_object STONE for every player
>   335-346 create_object STONE for every player
>   348-358 create_object GOLD
>   360-370 create_object STONE
>   372-378 create_object RELIC
>   380-388 create_object WOLF for every player
>   390-396 create_object SHORE_FISH
>   398-405 create_object DORADO
>   407-417 create_object SHEEP for every player
>   419-429 create_object WOLF
> 431-444 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: DESERT_MAP.
>
> Lines 271 to 281:
> ```rms
> create_object FORAGE
> {
> number_of_objects 6
> group_placement_radius 3
> set_tight_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 11
> max_distance_to_players 12
> min_distance_group_placement 5
> }
> ```
>
> Lines 372 to 378:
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
> Lines 419 to 429:
> ```rms
> create_object WOLF
> {
> number_of_groups 2
> number_of_objects 1
> set_loose_grouping
> set_scaling_to_map_size
> set_gaia_object_only
> temp_min_distance_group_placement 20
> min_distance_to_players 40
> min_distance_group_placement 12
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_object FORAGE`:** the ring was 11 to 12 tiles and is now 7 to 8. I moved both numbers: if the least were greater than the most, nothing would be placed at all.
- **`create_object RELIC`:** `min_distance_to_players` was 25 and is now 35. It is measured from the middle of each player's land. On a small map, too great a distance leaves no room and relics go missing, so count them on the smallest size you play.
- **`create_object WOLF`:** `number_of_groups` was 2 and is now 4. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.

Instead of lines 271 to 281:
```rms
create_object FORAGE
{
number_of_objects 6
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 7
max_distance_to_players 8
min_distance_group_placement 5
}
```

Instead of lines 372 to 378:
```rms
create_object RELIC
{
number_of_objects 5
min_distance_to_players 35
min_distance_group_placement 5
temp_min_distance_group_placement 20
}
```

Instead of lines 419 to 429:
```rms
create_object WOLF
{
number_of_groups 4
number_of_objects 1
set_loose_grouping
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 20
min_distance_to_players 40
min_distance_group_placement 12
}
```

---

### 266

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The wolves eat my villagers in the first minute. Keep them away from the towns. Fewer cliffs, please.
>
> The script has 26,258 characters in 1,213 lines. What stands where:
> 3-14 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 15-17 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 18-83 <LAND_GENERATION>: 1 blocks, 0 `if`
> 84-392 <TERRAIN_GENERATION>: 6 blocks, 5 `if`
> 393-1129 <OBJECTS_GENERATION>: 43 blocks, 17 `if`
>   ... more ...
>   648-656 create_object MARLIN2
>   660-671 create_object FORAGE for every player
>   675-686 create_object GOLD for every player
>   690-701 create_object GOLD for every player
>   705-716 create_object GOLD for every player
>   720-731 create_object STONE for every player
>   735-746 create_object STONE for every player
>   747-759 if TINY_MAP: GOLD
>   761-772 if SMALL_MAP: GOLD
>   774-786 if MEDIUM_MAP: GOLD
>   788-800 if LARGE_MAP: GOLD
>   802-814 if HUGE_MAP: GOLD
>   816-828 if GIGANTIC_MAP: GOLD
>   830-842 if TINY_MAP: STONE
>   844-856 if SMALL_MAP: STONE
>   858-870 if MEDIUM_MAP: STONE
>   872-884 if LARGE_MAP: STONE
>   886-898 if HUGE_MAP: STONE
>   900-912 if GIGANTIC_MAP: STONE
>   914-926 if LARGE_MAP: FORAGE
>   928-940 if HUGE_MAP: FORAGE
>   942-954 if GIGANTIC_MAP: FORAGE
>   956-964 create_object WOLF for every player
>   966-976 create_object WOLF
>   980-988 create_object SHEEP for every player
>   990-999 create_object SHEEP for every player
>   1001-1011 create_object DEER for every player
>   1013-1021 create_object BOAR for every player
>   1023-1030 create_object BOAR for every player
>   1031 if DESERT_MAP
>     1032-1040 create_object PALMTREE for every player
>     1041-1049 create_object PALMTREE for every player
>   1050 elseif ALPINE_MAP
>     1051-1059 create_object PINETREE for every player
>     1060-1068 create_object PINETREE for every player
>   1069 elseif FROZEN_MAP
>     1070-1078 create_object SNOWPINETREE for every player
>     1079-1087 create_object SNOWPINETREE for every player
>   1088 elseif TROPICAL_MAP
>     1089-1097 create_object JUNGLETREE for every player
>     1098-1106 create_object JUNGLETREE for every player
>   1107 else
>     1108-1116 create_object OAKTREE for every player
>     1117-1125 create_object OAKTREE for every player
>   1126 endif of DESERT_MAP
> 1130-1151 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 1152-1161 <CLIFF_GENERATION>: 0 blocks, 0 `if`
>   1154 min_number_of_cliffs 5
>   1155 max_number_of_cliffs 8
>   1156 min_length_of_cliff 4
>   1157 max_length_of_cliff 10
>   1158 cliff_curliness 10
>   1159 min_distance_cliffs 3
> 1162-1213 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: AVIAN_SQUAD_THREE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_ONE, TROPICAL_MAP, FROZEN_MAP, ASIAN_MAP, ALPINE_MAP, DESERT_MAP, CM_COASTAL, PACK2.
>
> Lines 966 to 976:
> ```rms
> create_object WOLF
> {
>   number_of_groups          2
>   set_loose_grouping
>   number_of_objects 1
>   set_scaling_to_map_size
>   set_gaia_object_only
>   min_distance_group_placement 12
>   min_distance_to_players    40
>   max_distance_to_players    120
> }
> ```
>
> Lines 1154 to 1155:
> ```rms
> min_number_of_cliffs 5
> max_number_of_cliffs 8
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_object WOLF`:** `min_distance_to_players` was 40 and is now 55. They begin that far away; they may still walk nearer. The number is my choice; change it as you like.
- **The cliffs:** now there are 3 to 7. The second number is 8 on purpose: **the greatest number is never reached**, so one writes one more than one wants. Cliffs do not grow with the map. The number is my choice; change it as you like.

Instead of lines 966 to 976:
```rms
create_object WOLF
{
  number_of_groups          2
  set_loose_grouping
  number_of_objects 1
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 12
  min_distance_to_players    55
  max_distance_to_players    120
}
```

Instead of lines 1154 to 1155:
```rms
min_number_of_cliffs 3
max_number_of_cliffs 8
```

---

### 267

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Give the lands of the players 65 percent of the map, not 50. More relics, please.
>
> The script has 15,030 characters in 739 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-28 <LAND_GENERATION>: 2 blocks, 0 `if`
>   8 base_terrain DIRT3
>   9-18 create_player_lands
>   19-27 create_land
> 29-44 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 45-97 <TERRAIN_GENERATION>: 6 blocks, 1 `if`
> 98-739 <OBJECTS_GENERATION>: 23 blocks, 28 `if`
>   98 #define TCMODE
>   99-105 create_object TOWN_CENTER for every player
>   105 #define INGENTING #define NORMALVILLS
>   106-111 create_object VILLAGER for every player
>   112-131 if MEMORIES / CAMEL_ANIMAL: LEGIONARY, CAMEL_
>   132 #define NIC
>   133-137 dice: JUSTONE, JUSTTWO, JUSTTHREE
>   138 #define HOVINKO
>   142-148 create_object FLOWER_BED
>   150-159 create_object DEER
>   160-165 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE, AVIAN_SQUAD_FOUR
>   167 #const STORMY_DOG 862
>   168-192 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / AVIAN_SQUAD_FOUR: HAWK, MACAW, STORMY_DOG
>   194-200 create_object DORADO
>   201-207 create_object TUNA
>   208-214 create_object SNAPPER
>   215-232 dice: 2 chances
>   234-240 create_object SHORE_FISH
>   241-246 create_object RELIC
>   247-250 dice: AMERICANSTYLE, EUROPEANSTYLE
>   252-260 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE and 1 more
>   262-264 if SPLITNOMAD / STANDARD_RESOURCES
>   266-281 if DEATH_MATCH / else
>   283-285 if SPLITNOMAD / STANDARD_RESOURCES
>   287-310 if DEATH_MATCH / else
>   312-314 if SPLITNOMAD / STANDARD_RESOURCES
>   316-330 if DEATH_MATCH / else
>   332-334 if SPLITNOMAD / STANDARD_RESOURCES
>   336-350 if DEATH_MATCH / else
>   352-354 if SPLITNOMAD / STANDARD_RESOURCES
>   356-368 if DEATH_MATCH / else
>   370-372 if SPLITNOMAD / STANDARD_RESOURCES
>   374-379 create_object SCOUT for every player
>   381-390 create_object SHEEP for every player
>   392-401 create_object SHEEP for every player
>   403-412 create_object SHEEP for every player
>   414-425 create_object GOLD for every player
>   428-439 create_object GOLD for every player
>   441-453 create_object GOLD for every player
>   455-466 create_object STONE for every player
>   469-481 create_object STONE for every player
>   483-493 create_object FORAGE for every player
>   494-505 if TINY_MAP: GOLD
>   507-518 if SMALL_MAP: GOLD
>   520-532 if MEDIUM_MAP: GOLD
>   ... more ...
>
> Names that exist: FOREST__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 9 to 18:
> ```rms
> create_player_lands
> {
>   terrain_type GRASS3
>   land_percent 50
>   top_border 15
>   bottom_border 15
>   right_border 15
>   left_border 15
>   base_size 9
> }
> ```
>
> Lines 241 to 246:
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

**Vitruvius:** - **`create_player_lands`:** `land_percent` was 50 and is now 65. That is for all players together: with eight, each has an eighth of it.
- **`create_object RELIC`:** `number_of_objects` was 5 and is now 8. The number is my choice; change it as you like.

Instead of lines 9 to 18:
```rms
create_player_lands
{
  terrain_type GRASS3
  land_percent 65
  top_border 15
  bottom_border 15
  right_border 15
  left_border 15
  base_size 9
}
```

Instead of lines 241 to 246:
```rms
create_object RELIC
{
   number_of_objects            8
   min_distance_to_players     25
   temp_min_distance_group_placement 20
}
```

---

### 268

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: `WOODS` should stand in 500 pieces, not 250.
>
> The script has 15,695 characters in 787 lines. What stands where:
> 2-24 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 25-47 <LAND_GENERATION>: 2 blocks, 0 `if`
> 48-77 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 78-126 <TERRAIN_GENERATION>: 6 blocks, 1 `if`
>   79-84 create_terrain ROCKS
>   85-90 create_terrain MED_WATER
>   91-96 create_terrain DEEP_WATER
>   97-105 create_terrain WOODS
>   106-112 create_terrain PATCH1
>   113-119 create_terrain PATCH2
>   119 #define STANDARD_RESOURCES
>   120-122 if TINY_MAP / SMALL_MAP
>   123 #define TEAM_RANDOM
> 127-787 <OBJECTS_GENERATION>: 24 blocks, 28 `if`
>
> Names that exist: PALM__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 97 to 105:
> ```rms
> create_terrain WOODS
> {
>   base_terrain GROUND
>   land_percent 23
>   number_of_clumps 250
>   set_scale_by_groups
>   set_avoid_player_start_areas
>   spacing_to_other_terrain_types 3
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_clumps` was 250 and is now 500. The trees stay about as many: the same ground is divided into more pieces, so each is smaller. `set_scale_by_groups` still multiplies the number on larger maps.

Instead of lines 97 to 105:
```rms
create_terrain WOODS
{
  base_terrain GROUND
  land_percent 23
  number_of_clumps 500
  set_scale_by_groups
  set_avoid_player_start_areas
  spacing_to_other_terrain_types 3
}
```

---

### 269

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Keep `PALM_DESERT` 15 tiles away from the middle of the towns.
>
> The script has 16,428 characters in 819 lines. What stands where:
> 2-8 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 9-27 <LAND_GENERATION>: 2 blocks, 0 `if`
> 28-50 <ELEVATION_GENERATION>: 3 blocks, 0 `if`
> 51-110 <TERRAIN_GENERATION>: 7 blocks, 1 `if`
>   52-58 create_terrain DIRT
>   59-66 create_terrain JUNGLE
>   67-73 create_terrain GRASS3
>   74-80 create_terrain FUNGUS
>   81-87 create_terrain DESERT
>   88-94 create_terrain PALM_DESERT
>   95-103 create_terrain SHALLOW
>   103 #define STANDARD_RESOURCES
>   104-106 if TINY_MAP / SMALL_MAP
>   107 #define TEAM_RANDOM
> 111-819 <OBJECTS_GENERATION>: 29 blocks, 28 `if`
>
> Names that exist: PALM__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 88 to 94:
> ```rms
> create_terrain PALM_DESERT
> {
>   base_terrain DIRT
>   land_percent 1
>   number_of_clumps 16
>   set_scale_by_groups
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `set_avoid_player_start_areas 15` keeps this wood about 15 tiles from the middle of each player's land. The number behind it works only in the Definitive Edition.

Instead of lines 88 to 94:
```rms
create_terrain PALM_DESERT
{
  base_terrain DIRT
  land_percent 1
  number_of_clumps 16
  set_scale_by_groups
  set_avoid_player_start_areas 15
}
```

---

### 270

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Keep `BASE_FOREST` 15 tiles away from the middle of the towns.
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
> Lines 3806 to 3814:
> ```rms
>   create_terrain BASE_FOREST
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 6
>     number_of_clumps 22
>     set_scale_by_groups
>     set_avoid_player_start_areas 12
>     spacing_to_other_terrain_types 1
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `set_avoid_player_start_areas` was 12 and is now 15 tiles, a little more or less. Other terrains have their own number.

Instead of lines 3806 to 3814:
```rms
  create_terrain BASE_FOREST
  {
    base_terrain BASE_TERRAIN
    land_percent 6
    number_of_clumps 22
    set_scale_by_groups
    set_avoid_player_start_areas 15
    spacing_to_other_terrain_types 1
  }
```

---

### 271

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: There is too little wood. Look at `BASE_FOREST_EDGE`.
>
> The script has 116,953 characters in 3,133 lines. What stands where:
> 1-266 before the first section: 0 blocks, 3 `if`
> 267-289 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 290-548 <LAND_GENERATION>: 135 blocks, 1 `if`
> 549-558 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 559-562 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 563-1951 <TERRAIN_GENERATION>: 154 blocks, 1 `if`
>   ... more ...
>   1072-1108 if COLLAPSE: COASTAL_TERRAIN
>   1110-1117 create_terrain PLACEHOLDER_TERRAIN_A
>   1119-1126 create_terrain MIDDLE_TERRAIN
>   1128-1135 create_terrain MIDDLE_TERRAIN
>   1137-1144 create_terrain PLACEHOLDER_TERRAIN_A
>   1146-1153 create_terrain COASTAL_TERRAIN
>   1155-1162 create_terrain MIDDLE_TERRAIN
>   1164-1171 create_terrain PLACEHOLDER_TERRAIN_A
>   1173-1180 create_terrain COASTAL_TERRAIN
>   1182-1189 create_terrain MIDDLE_TERRAIN
>   1191-1227 create_terrain CENTRE_TERRAIN
>   1229 create_terrain PLACEHOLDER_TERRAIN_A
>   1230 create_terrain PLACEHOLDER_TERRAIN_A
>   1231 create_terrain PLACEHOLDER_TERRAIN_A
>   1232 create_terrain PLACEHOLDER_TERRAIN_A
>   1234-1241 create_terrain MIDDLE_TERRAIN
>   1243 create_terrain CENTRE_TERRAIN
>   1244 create_terrain CENTRE_TERRAIN
>   1245 create_terrain CENTRE_TERRAIN
>   1246 create_terrain CENTRE_TERRAIN
>   1248-1254 create_terrain MIDDLE_TERRAIN
>   1256-1262 create_terrain CENTRE_BLEND
>   1264-1272 create_terrain BASE_FOREST_EDGE
>   1274-1281 create_terrain BASE_FOREST
>   1283-1289 create_terrain BASE_FOREST_VARIATION_A
>   1291-1297 create_terrain BASE_FOREST_VARIATION_B
>   1299-1305 create_terrain BASE_FOREST
>   1307-1315 create_terrain BASE_BLEND_A
>   1317-1326 create_terrain BASE_BLEND_B
>   1328-1336 create_terrain BASE_BLEND_C
>   1338-1346 create_terrain BASE_BLEND_D
>   1348-1355 create_terrain SHALLOWS
>   1357-1368 create_terrain WATER_MEDIUM
>   1370 create_terrain WATER_SHALLOW
>   1371 create_terrain WATER_SHALLOW
>   1372 create_terrain WATER_SHALLOW
>   1373 create_terrain WATER_SHALLOW
>   1375-1382 create_terrain WATER_SHALLOW
>   1384-1393 create_terrain MIDDLE_FOREST
>   1395-1402 create_terrain MIDDLE_FOREST_VARIATION
>   1404-1411 create_terrain WATER_SHALLOW
>   1413-1421 create_terrain WATER_MEDIUM
>   1423-1431 create_terrain PLACEHOLDER_TERRAIN_A
>   1433-1441 create_terrain WATER_SHALLOW
>   1443-1450 create_terrain WATER_MEDIUM
>   ... more ...
> 1952-3133 <OBJECTS_GENERATION>: 41 blocks, 3 `if`
>
> Names that exist: BLOOD_POOL = 1611, AESTHETICS, EXTRA_STUFF, RELIC_CAA_B = 2500, RELIC_CAA_A = 2010, RELIC_EDGE_DISTANCE = 6, RELIC_ZONE_DISTANCE = 8, RELIC_TYPE_UNRESTRICTED, STRAGGLER_CAA_A = 2502, SALTWATER_COUNT = 0, PREDATOR_GROUPS = 0, GOLD_PRIMARY, GOLD_PRIMARY_DISTANCE = 8, GOLD_PRIMARY_SIZE = 3, FORAGE_BUSH_PRIMARY, FORAGE_BUSH_PRIMARY_DISTANCE = 8.
>
> Actor areas that are taken: 1035 (HERDABLE_B), 1036 (HERDABLE_A), 1040 (HUNTABLE_SMALL_B), 1045 (HUNTABLE_B), 1046 (HUNTABLE_B), 1050 (LUREABLE_B), 1060 (FURBEARER_B), 1300 (M_STRAGGLER), 8000 (PLACEHOLDER_GENERIC_TILE), 8001 (SHIPWRECK_TRANSPORT), 8002 (PLACEHOLDER_HYBRID_TILE), 8003 (BARRELS), 8004 (TARGET_A), 8005 (CENTRE_AESTHETIC_A), 8006 (COASTAL_AESTHETIC), 8007 (STRAGGLER_COASTAL).
>
> Lines 1264 to 1272:
> ```rms
>   create_terrain BASE_FOREST_EDGE
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 12
>     number_of_clumps 18
>     set_scale_by_groups
>     set_avoid_player_start_areas
>     spacing_to_other_terrain_types 4
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 12 and is now 18. It is a share of the whole map, divided among the clumps, and only ground of `BASE_TERRAIN` can become wood. The number is my choice; change it as you like.

Instead of lines 1264 to 1272:
```rms
  create_terrain BASE_FOREST_EDGE
  {
    base_terrain BASE_TERRAIN
    land_percent 18
    number_of_clumps 18
    set_scale_by_groups
    set_avoid_player_start_areas
    spacing_to_other_terrain_types 4
  }
```

---

### 272

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Every player should have 6 deer here, not 4. Change the dorados from 6 to 3.
>
> The script has 7,160 characters in 444 lines. What stands where:
> 5-8 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 9-59 <LAND_GENERATION>: 3 blocks, 1 `if`
> 60-103 <TERRAIN_GENERATION>: 2 blocks, 1 `if`
> 104-430 <OBJECTS_GENERATION>: 22 blocks, 2 `if`
>   106-166 if DESERT_MAP / else: PALMTREE, OAKTREE
>   168-174 create_object TOWN_CENTER for every player
>   176-181 create_object VILLAGER for every player
>   183-189 create_object SCOUT for every player
>   191-215 if REGICIDE: VILLAGER, KING, CASTLE
>   217-225 create_object SHEEP for every player
>   227-237 create_object SHEEP for every player
>   239-248 create_object DEER for every player
>   250-259 create_object BOAR for every player
>   261-269 create_object BOAR for every player
>   271-281 create_object FORAGE for every player
>   283-294 create_object GOLD for every player
>   296-307 create_object GOLD for every player
>   309-320 create_object GOLD for every player
>   322-333 create_object STONE for every player
>   335-346 create_object STONE for every player
>   348-358 create_object GOLD
>   360-370 create_object STONE
>   372-378 create_object RELIC
>   380-388 create_object WOLF for every player
>   390-396 create_object SHORE_FISH
>   398-405 create_object DORADO
>   407-417 create_object SHEEP for every player
>   419-429 create_object WOLF
> 431-444 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: DESERT_MAP.
>
> Lines 239 to 248:
> ```rms
> create_object DEER
> {
> number_of_objects 4
> group_placement_radius 3
> set_loose_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 18
> max_distance_to_players 24
> }
> ```
>
> Lines 398 to 405:
> ```rms
> create_object DORADO
> {
> number_of_objects 6
> set_scaling_to_map_size
> set_gaia_object_only
> min_distance_group_placement 4
> max_distance_to_other_zones 4
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_object DEER`:** `number_of_objects` was 4 and is now 6. `set_place_for_every_player` gives it to all alike, so the game stays fair.
- **`create_object DORADO`:** `number_of_objects` was 6 and is now 3. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.

Instead of lines 239 to 248:
```rms
create_object DEER
{
number_of_objects 6
group_placement_radius 3
set_loose_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 18
max_distance_to_players 24
}
```

Instead of lines 398 to 405:
```rms
create_object DORADO
{
number_of_objects 3
set_scaling_to_map_size
set_gaia_object_only
min_distance_group_placement 4
max_distance_to_other_zones 4
}
```

---

### 273

> **They ask:** Every player should have 3 deer here, not 4.
>
> > *[Map of 7,912 characters, whole in the lesson itself.]*

**Vitruvius:** `number_of_objects` was 4 and is now 3. `set_place_for_every_player` gives it to all alike, so the game stays fair.

This goes out:

```rms
create_object DEER
{
number_of_objects 4
group_placement_radius 3
set_loose_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 18
max_distance_to_players 23
}
```

and this comes in:

```rms
create_object DEER
{
number_of_objects 3
group_placement_radius 3
set_loose_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 18
max_distance_to_players 23
}
```

All else stays as it was. I have read it, not played it.

---

### 274

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The relics lie in a heap. Scatter them.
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

**Vitruvius:** `temp_min_distance_group_placement` was 18 and is now 28. It keeps the relics apart from each other, and troubles nothing that is placed later. The number is my choice; change it as you like.

Instead of lines 931 to 953:
```rms
    create_object RELIC
    {
      set_place_for_every_player
      set_gaia_object_only
      number_of_objects 3
      min_distance_to_players 14
      max_distance_to_players 24
      temp_min_distance_group_placement 28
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

### 275

> **They ask:** My gold in the field has `max_distance_to_players 30`, but it lies anywhere. Why?

**Vitruvius:** The most works only together with `set_place_for_every_player` or `place_on_specific_land_id`. For gold that belongs to nobody, only the least distance counts. Take the line out, or place the gold for every player.

---

### 276

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Change `FOREST` from 9 to 7 percent.
>
> The script has 14,200 characters in 708 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-39 <LAND_GENERATION>: 2 blocks, 0 `if`
> 40-116 <TERRAIN_GENERATION>: 8 blocks, 1 `if`
>   44-50 create_terrain MED_WATER
>   52-58 create_terrain MED_WATER
>   60-66 create_terrain DEEP_WATER
>   68-74 create_terrain DEEP_WATER
>   76-82 create_terrain MED_WATER
>   84-90 create_terrain WATER
>   92-100 create_terrain FOREST
>   102-109 create_terrain GRASS2
>   109 #define STANDARD_RESOURCES
>   110-112 if TINY_MAP / SMALL_MAP
>   113 #define TEAM_RANDOM
> 117-708 <OBJECTS_GENERATION>: 26 blocks, 16 `if`
>
> Names that exist: FOREST__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 92 to 100:
> ```rms
> create_terrain FOREST
> {
>   base_terrain GRASS
> spacing_to_other_terrain_types 5
>   land_percent 9
>   number_of_clumps 10
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 9 and is now 7. It is a share of the whole map, divided among the clumps, and only ground of `GRASS` can become wood.

Instead of lines 92 to 100:
```rms
create_terrain FOREST
{
  base_terrain GRASS
spacing_to_other_terrain_types 5
  land_percent 7
  number_of_clumps 10
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 277

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Change `FOREST` from 4 to 2 percent.
>
> The script has 17,465 characters in 851 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-16 <LAND_GENERATION>: 1 blocks, 0 `if`
> 17-65 <TERRAIN_GENERATION>: 5 blocks, 0 `if`
>   18-26 create_terrain DESERT
>   27-35 create_terrain GRASS
>   36-44 create_terrain FOREST
>   45-53 create_terrain PALM_DESERT
>   54-62 create_terrain PALM_DESERT
>   62 #define STANDARD_RESOURCES #define TEAM_RANDOM
> 66-851 <OBJECTS_GENERATION>: 24 blocks, 29 `if`
>
> Names that exist: PALM__, FOREST__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT.
>
> Lines 36 to 44:
> ```rms
> create_terrain FOREST
> {
>   base_terrain GRASS
>   spacing_to_other_terrain_types 0
>   land_percent 4
>   number_of_clumps 14
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 4 and is now 2. It is a share of the whole map, divided among the clumps, and only ground of `GRASS` can become wood.

Instead of lines 36 to 44:
```rms
create_terrain FOREST
{
  base_terrain GRASS
  spacing_to_other_terrain_types 0
  land_percent 2
  number_of_clumps 14
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 278

> **They ask:** Bring the stone nearer to the towns. Bring the boars farther from the towns.
>
> > *[Map of 5,485 characters, whole in the lesson itself.]*

**Vitruvius:** - **`create_object STONE`:** the ring was 14 to 19 tiles and is now 11 to 16. I moved both numbers: if the least were greater than the most, nothing would be placed at all. The number is my choice; change it as you like.
- **`create_object BOAR`:** the ring was 16 to 20 tiles and is now 19 to 23. I moved both numbers: if the least were greater than the most, nothing would be placed at all. The number is my choice; change it as you like.

**1.** This goes out:

```rms
create_object STONE
{
number_of_objects 3
number_of_groups 2
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 14
max_distance_to_players 19
min_distance_group_placement 6
temp_min_distance_group_placement 6
min_distance_group_placement 4
}
```

and this comes in:

```rms
create_object STONE
{
number_of_objects 3
number_of_groups 2
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 11
max_distance_to_players 16
min_distance_group_placement 6
temp_min_distance_group_placement 6
min_distance_group_placement 4
}
```

**2.** This goes out:

```rms
create_object BOAR
{
number_of_objects 1
number_of_groups 2
set_place_for_every_player
set_gaia_object_only
min_distance_to_players 16
max_distance_to_players 20
}
```

and this comes in:

```rms
create_object BOAR
{
number_of_objects 1
number_of_groups 2
set_place_for_every_player
set_gaia_object_only
min_distance_to_players 19
max_distance_to_players 23
}
```

All else stays as it was. I have read it, not played it.

---

### 279

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The hills are too low.
>
> The script has 44,817 characters in 1,282 lines. What stands where:
> 1-69 before the first section: 0 blocks, 2 `if`
> 70-88 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 89-234 <LAND_GENERATION>: 1 blocks, 9 `if`
> 235-244 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>   236-243 create_elevation 5
> 245-248 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 249-382 <TERRAIN_GENERATION>: 31 blocks, 0 `if`
> 383-399 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 400-1282 <OBJECTS_GENERATION>: 23 blocks, 4 `if`
>
> Names that exist: AESTHETICS, EXTRA_STUFF, RELIC_TYPE_UNRESTRICTED, PREDATOR_GROUPS = 0, STONE_SECONDARY, STONE_PRIMARY, GOLD_TERTIARY, GOLD_SECONDARY, GOLD_PRIMARY, FORAGE_BUSH_PRIMARY, CAPTURE_RANDOM, REGICIDE_SAFE, RESOURCE_RESTRICTION = 2, RESOURCE_SPACING_FAR = 20, RESOURCE_SPACING_DEFAULT = 12, PRELIMINARIES.
>
> Actor areas that are taken: 7001 (PLACEHOLDER_GENERIC), 7002 (PLACEHOLDER_GENERIC), 1000 (FORAGE_BUSH), 11000 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1011 (GOLD), 11011 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1021 (STONE), 11021 (PLACEHOLDER_GENERIC), 1035 (HERDABLE_B), 1040 (HUNTABLE_SMALL_B), 1045 (HUNTABLE_B), 1050 (LUREABLE_B).
>
> Lines 236 to 243:
> ```rms
>   create_elevation 5
>   {
>     enable_balanced_elevation
>     base_terrain BASE_TERRAIN
>
>     number_of_tiles (6144 * MAPSCALE_AREA)
>     number_of_clumps (32 * MAPSCALE_AREA)
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The number behind `create_elevation` is the greatest height. It was 5 and is now 7. Hills on little ground cannot rise so high, so a few stay lower. The number is my choice; change it as you like.

Instead of lines 236 to 243:
```rms
  create_elevation 7
  {
    enable_balanced_elevation
    base_terrain BASE_TERRAIN

    number_of_tiles (6144 * MAPSCALE_AREA)
    number_of_clumps (32 * MAPSCALE_AREA)
  }
```

---

### 280

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Change `PALM_DESERT` from 6 to 4 percent.
>
> The script has 16,928 characters in 838 lines. What stands where:
> 2-7 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 8-25 <LAND_GENERATION>: 1 blocks, 0 `if`
> 26-87 <TERRAIN_GENERATION>: 7 blocks, 0 `if`
>   28-36 create_terrain PINE_FOREST
>   38-44 create_terrain SHALLOW
>   46-52 create_terrain BEACH
>   54-60 create_terrain BEACH
>   62-68 create_terrain DESERT
>   70-76 create_terrain PALM_DESERT
>   78-84 create_terrain WATER
>   84 #define STANDARD_RESOURCES #define TEAM_RANDOM
> 88-838 <OBJECTS_GENERATION>: 26 blocks, 28 `if`
>
> Names that exist: PINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 70 to 76:
> ```rms
> create_terrain PALM_DESERT
> {
> base_terrain DESERT
> number_of_clumps 35
> spacing_to_other_terrain_types 3
> land_percent 6
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 6 and is now 4. It is a share of the whole map, divided among the clumps, and only ground of `DESERT` can become wood.

Instead of lines 70 to 76:
```rms
create_terrain PALM_DESERT
{
base_terrain DESERT
number_of_clumps 35
spacing_to_other_terrain_types 3
land_percent 4
}
```

---

[Next page](tune_v1_14.md)
