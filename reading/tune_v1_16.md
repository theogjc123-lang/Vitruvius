# For the next class: small wishes about a real map, number by number, page 16 of 30

### 326

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Fewer berry bushes for every player.
>
> The script has 5,565 characters in 324 lines. What stands where:
> 5-8 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 9-19 <LAND_GENERATION>: 1 blocks, 0 `if`
> 20-42 <TERRAIN_GENERATION>: 2 blocks, 0 `if`
> 43-307 <OBJECTS_GENERATION>: 22 blocks, 1 `if`
>   45-53 create_object PINETREE for every player
>   55-63 create_object PINETREE for every player
>   65-71 create_object PINETREE
>   73-79 create_object TOWN_CENTER for every player
>   81-86 create_object VILLAGER for every player
>   88-94 create_object SCOUT for every player
>   96-120 if REGICIDE: VILLAGER, KING, CASTLE
>   122-130 create_object SHEEP for every player
>   132-142 create_object SHEEP for every player
>   144-153 create_object DEER for every player
>   155-164 create_object BOAR for every player
>   166-174 create_object BOAR for every player
>   176-186 create_object FORAGE for every player
>   188-199 create_object GOLD for every player
>   201-212 create_object GOLD for every player
>   214-225 create_object GOLD for every player
>   227-238 create_object STONE for every player
>   240-251 create_object STONE for every player
>   253-264 create_object GOLD
>   266-277 create_object STONE
>   279-287 create_object WOLF for every player
>   289-298 create_object WOLF
>   300-306 create_object RELIC
> 308-318 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 319-324 <CLIFF_GENERATION>: 0 blocks, 0 `if`
>
> Lines 176 to 186:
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
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_objects` was 6 and is now 5. `set_place_for_every_player` gives it to all alike, so the game stays fair. The number is my choice; change it as you like.

Instead of lines 176 to 186:
```rms
create_object FORAGE
{
number_of_objects 5
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 11
max_distance_to_players 12
min_distance_group_placement 5
}
```

---

### 327

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The deer should lie 18 to 34 tiles from the town.
>
> The script has 18,618 characters in 944 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-60 <LAND_GENERATION>: 4 blocks, 0 `if`
> 61-191 <TERRAIN_GENERATION>: 15 blocks, 0 `if`
> 192-944 <OBJECTS_GENERATION>: 26 blocks, 28 `if`
>   ... more ...
>   341-359 create_object TUNA
>   360-378 create_object SNAPPER
>   379-420 dice: 2 chances
>   422-428 create_object SHORE_FISH
>   429-434 create_object RELIC
>   435-438 dice: AMERICANSTYLE, EUROPEANSTYLE
>   440-448 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE and 1 more
>   450-452 if SPLITNOMAD / STANDARD_RESOURCES
>   454-469 if DEATH_MATCH / else
>   471-473 if SPLITNOMAD / STANDARD_RESOURCES
>   475-498 if DEATH_MATCH / else
>   500-502 if SPLITNOMAD / STANDARD_RESOURCES
>   504-518 if DEATH_MATCH / else
>   520-522 if SPLITNOMAD / STANDARD_RESOURCES
>   524-538 if DEATH_MATCH / else
>   540-542 if SPLITNOMAD / STANDARD_RESOURCES
>   544-556 if DEATH_MATCH / else
>   558-560 if SPLITNOMAD / STANDARD_RESOURCES
>   562-567 create_object SCOUT for every player
>   569-578 create_object SHEEP for every player
>   579-588 create_object SHEEP for every player
>   590-599 create_object SHEEP for every player
>   601-610 create_object DEER for every player
>   612-621 create_object BOAR for every player
>   623-632 create_object BOAR for every player
>   635-646 create_object GOLD for every player
>   649-660 create_object GOLD for every player
>   661-673 create_object GOLD for every player
>   676-687 create_object STONE for every player
>   690-702 create_object STONE for every player
>   704-714 create_object FORAGE for every player
>   715-726 if TINY_MAP: GOLD
>   728-739 if SMALL_MAP: GOLD
>   741-753 if MEDIUM_MAP: GOLD
>   755-767 if LARGE_MAP: GOLD
>   769-781 if HUGE_MAP: GOLD
>   783-795 if GIGANTIC_MAP: GOLD
>   797-809 if TINY_MAP: STONE
>   811-823 if SMALL_MAP: STONE
>   825-837 if MEDIUM_MAP: STONE
>   839-851 if LARGE_MAP: STONE
>   853-865 if HUGE_MAP: STONE
>   867-879 if GIGANTIC_MAP: STONE
>   881-893 if LARGE_MAP: FORAGE
>   895-907 if HUGE_MAP: FORAGE
>   ... more ...
>
> Names that exist: SNOWPINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 601 to 610:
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

**Vitruvius:** The ring was 14 to 30 tiles and is now 18 to 34. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

Instead of lines 601 to 610:
```rms
create_object DEER
{
  number_of_objects 4
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 18
  max_distance_to_players 34
}
```

---

### 328

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Every player should have 7 stone piles here, not 5.
>
> The script has 6,666 characters in 372 lines. What stands where:
> 1-2 before the first section: 0 blocks, 0 `if`
> 3-5 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 6-37 <LAND_GENERATION>: 5 blocks, 0 `if`
> 38-59 <TERRAIN_GENERATION>: 2 blocks, 0 `if`
> 60-353 <OBJECTS_GENERATION>: 21 blocks, 4 `if`
>   67-73 create_object TOWN_CENTER for every player
>   75-80 create_object VILLAGER for every player
>   82-88 create_object SCOUT for every player
>   93-116 if REGICIDE: VILLAGER, KING, CASTLE
>   120-130 create_object FORAGE for every player
>   134-145 create_object GOLD for every player
>   149-160 create_object STONE for every player
>   164-172 create_object SHEEP for every player
>   174-183 create_object SHEEP for every player
>   185-195 create_object DEER for every player
>   197-201 if TROPICAL_MAP / else: JAVELINA, BOAR
>   202 {
>   203 number_of_objects 1
>   204 set_loose_grouping
>   205 set_gaia_object_only
>   206 set_place_for_every_player
>   207 min_distance_to_players 16
>   208 max_distance_to_players 22
>   209 }
>   211-215 if TROPICAL_MAP / else: JAVELINA, BOAR
>   216 {
>   217 number_of_objects 1
>   218 set_gaia_object_only
>   219 set_place_for_every_player
>   220 min_distance_to_players 16
>   221 max_distance_to_players 22
>   222 }
>   224-242 if TROPICAL_MAP / else: JAGUAR, WOLF
>   244-251 create_object TREE_F for every player
>   253-260 create_object TREE_F for every player
>   262-267 create_object TREE_F
>   269-277 create_object GRAVE
>   279-287 create_object SKELETON
>   289-295 create_object RUINS
>   297-303 create_object TREE_I
>   305-312 create_object RELIC
>   314-323 create_object GOLD
>   325-334 create_object STONE
>   336-343 create_object SHORE_FISH
>   345-352 create_object SALMON
> 354-372 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
>
> Lines 149 to 160:
> ```rms
> create_object STONE
> {
>   number_of_objects          5
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    14
>   max_distance_to_players    18
>   min_distance_group_placement  7
>   max_distance_to_other_zones  7
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_objects` was 5 and is now 7. `set_place_for_every_player` gives it to all alike, so the game stays fair.

Instead of lines 149 to 160:
```rms
create_object STONE
{
  number_of_objects          7
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    14
  max_distance_to_players    18
  min_distance_group_placement  7
  max_distance_to_other_zones  7
}
```

---

### 329

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: A few more berry bushes for every player. I want 8 to 12 cliffs.
>
> The script has 20,602 characters in 1,019 lines. What stands where:
> 4-13 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 14-79 <LAND_GENERATION>: 2 blocks, 0 `if`
> 80-293 <TERRAIN_GENERATION>: 7 blocks, 5 `if`
> 294-956 <OBJECTS_GENERATION>: 22 blocks, 17 `if`
>   295-301 create_object TOWN_CENTER for every player
>   303-308 create_object VILLAGER for every player
>   310-316 create_object SCOUT for every player
>   317-321 dice: RELICCOOL, RELICFEW, RELICBAD
>   323-353 create_object RELIC
>   354-358 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE
>   360-403 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE: HAWK, MACAW
>   405-409 dice: CAPTAINFINDECENT, CAPTAINFINBAD, CAPTAINFINOUCH
>   411-425 create_object DORADO
>   426-440 create_object TUNA
>   441-455 create_object SNAPPER
>   456-489 dice: 2 chances
>   491-497 create_object SHORE_FISH
>   501-510 create_object SHEEP for every player
>   512-521 create_object SHEEP for every player
>   523-532 create_object SHEEP for every player
>   534-543 create_object DEER for every player
>   545-554 create_object BOAR for every player
>   556-565 create_object BOAR for every player
>   568-579 create_object GOLD for every player
>   582-593 create_object GOLD for every player
>   596-608 create_object GOLD for every player
>   611-622 create_object STONE for every player
>   625-637 create_object STONE for every player
>   640-651 create_object FORAGE for every player
>   652-663 if TINY_MAP: GOLD
>   665-676 if SMALL_MAP: GOLD
>   678-690 if MEDIUM_MAP: GOLD
>   692-704 if LARGE_MAP: GOLD
>   706-718 if HUGE_MAP: GOLD
>   720-732 if GIGANTIC_MAP: GOLD
>   734-746 if TINY_MAP: STONE
>   748-760 if SMALL_MAP: STONE
>   762-774 if MEDIUM_MAP: STONE
>   776-788 if LARGE_MAP: STONE
>   790-802 if HUGE_MAP: STONE
>   804-816 if GIGANTIC_MAP: STONE
>   818-831 if LARGE_MAP: FORAGE
>   833-846 if HUGE_MAP: FORAGE
>   848-861 if GIGANTIC_MAP: FORAGE
>   863-905 dice: 2 chances
>   907-931 if ASIAN_MAP / ALPINE_MAP / else: BAMBOO_TREE, PINETREE, OAKTREE
>   933-941 create_object WOLF for every player
>   943-953 create_object WOLF
> 957-974 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 975-984 <CLIFF_GENERATION>: 0 blocks, 0 `if`
>   977 min_number_of_cliffs 5
>   978 max_number_of_cliffs 8
>   979 min_length_of_cliff 4
>   980 max_length_of_cliff 10
>   981 cliff_curliness 10
>   982 min_distance_cliffs 3
> 985-1019 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: CAPTAINFINOUCH, CAPTAINFINBAD, CAPTAINFINDECENT, AVIAN_SQUAD_THREE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_ONE, RELICBAD, RELICFEW, RELICCOOL, ALPINE_MAP, ASIAN_MAP, SY_CONTINENTAL.
>
> Lines 640 to 651:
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
>   max_distance_to_other_zones  7
> }
> ```
>
> Lines 977 to 978:
> ```rms
> min_number_of_cliffs 5
> max_number_of_cliffs 8
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_object FORAGE`:** `number_of_objects` was 6 and is now 7. `set_place_for_every_player` gives it to all alike, so the game stays fair. The number is my choice; change it as you like.
- **The cliffs:** now there are 8 to 12. The second number is 13 on purpose: **the greatest number is never reached**, so one writes one more than one wants. Cliffs do not grow with the map.

Instead of lines 640 to 651:
```rms
create_object FORAGE
{
  number_of_objects          7
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    12
  min_distance_group_placement  6
  max_distance_to_other_zones  7
}
```

Instead of lines 977 to 978:
```rms
min_number_of_cliffs 8
max_number_of_cliffs 13
```

---

### 330

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Change the shore fishs from 12 to 6.
>
> The script has 15,279 characters in 731 lines. What stands where:
> 1-3 before the first section: 0 blocks, 0 `if`
> 4-14 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 15-18 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 19-31 <LAND_GENERATION>: 1 blocks, 0 `if`
> 32-124 <TERRAIN_GENERATION>: 10 blocks, 0 `if`
> 125-664 <OBJECTS_GENERATION>: 25 blocks, 16 `if`
>   133-139 create_object TOWN_CENTER for every player
>   141-146 create_object VILLAGER for every player
>   148-154 create_object SCOUT for every player
>   155-177 if REGICIDE: VILLAGER, KING, CASTLE
>   179-183 dice: RELICCOOL, RELICFEW, RELICBAD
>   185-215 create_object RELIC
>   221-232 create_object FORAGE for every player
>   236-247 create_object GOLD for every player
>   251-262 create_object GOLD for every player
>   266-277 create_object GOLD for every player
>   281-292 create_object STONE for every player
>   296-307 create_object STONE for every player
>   311-320 create_object TURKEY for every player
>   322-331 create_object TURKEY for every player
>   333-343 create_object DEER for every player
>   345-353 create_object JAVELINA for every player
>   355-362 create_object JAVELINA for every player
>   364-371 create_object JAGUAR for every player
>   372-384 if LARGE_MAP: FORAGE
>   386-398 if HUGE_MAP: FORAGE
>   400-412 if GIGANTIC_MAP: FORAGE
>   414-425 if TINY_MAP: GOLD
>   427-438 if SMALL_MAP: GOLD
>   440-452 if MEDIUM_MAP: GOLD
>   454-466 if LARGE_MAP: GOLD
>   468-480 if HUGE_MAP: GOLD
>   482-494 if GIGANTIC_MAP: GOLD
>   496-508 if TINY_MAP: STONE
>   510-522 if SMALL_MAP: STONE
>   524-536 if MEDIUM_MAP: STONE
>   538-550 if LARGE_MAP: STONE
>   552-564 if HUGE_MAP: STONE
>   566-578 if GIGANTIC_MAP: STONE
>   580-588 create_object PALMTREE for every player
>   589-597 create_object PALMTREE for every player
>   599-603 create_object MACAW
>   605-621 create_object JAGUAR
>   623-632 create_object JAVELINA for every player
>   634-640 create_object PALMTREE
>   642-646 create_object PLANTS
>   648-654 create_object JUNGLETREE
>   656-661 create_object SHORE_FISH
> 665-674 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 675-684 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 685-731 <CONNECTION_GENERATION>: 2 blocks, 0 `if`
>
> Names that exist: RELICBAD, RELICFEW, RELICCOOL, TURK_YUCATAN.
>
> Lines 656 to 661:
> ```rms
> create_object SHORE_FISH
> {
>   number_of_objects          12
>   set_gaia_object_only
>   set_scaling_to_map_size
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_objects` was 12 and is now 6. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.

Instead of lines 656 to 661:
```rms
create_object SHORE_FISH
{
  number_of_objects          6
  set_gaia_object_only
  set_scaling_to_map_size
}
```

---

### 331

> **They ask:** The relics lie in a heap. Scatter them.
>
> > *[Map of 6,025 characters, whole in the lesson itself.]*

**Vitruvius:** `temp_min_distance_group_placement` was 20 and is now 26. It keeps the relics apart from each other, and troubles nothing that is placed later. The number is my choice; change it as you like.

This goes out:

```rms
create_object RELIC
{
  number_of_objects 5
  min_distance_to_players 25
  set_gaia_object_only
  temp_min_distance_group_placement 20
}
```

and this comes in:

```rms
create_object RELIC
{
  number_of_objects 5
  min_distance_to_players 25
  set_gaia_object_only
  temp_min_distance_group_placement 26
}
```

All else stays as it was. I have read it, not played it.

---

### 332

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: I want 8 relics instead of 5. The hills should rise at most 5 steps, not 7.
>
> The script has 5,802 characters in 339 lines. What stands where:
> 5-8 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 9-33 <LAND_GENERATION>: 2 blocks, 0 `if`
> 34-45 <TERRAIN_GENERATION>: 1 blocks, 0 `if`
> 46-322 <OBJECTS_GENERATION>: 23 blocks, 1 `if`
>   48-56 create_object SNOWPINETREE for every player
>   58-66 create_object SNOWPINETREE for every player
>   68-74 create_object SNOWPINETREE
>   76-82 create_object TOWN_CENTER for every player
>   84-89 create_object VILLAGER for every player
>   91-97 create_object SCOUT for every player
>   99-123 if REGICIDE: VILLAGER, KING, CASTLE
>   125-133 create_object SHEEP for every player
>   135-145 create_object SHEEP for every player
>   147-156 create_object DEER for every player
>   158-167 create_object BOAR for every player
>   169-177 create_object BOAR for every player
>   179-189 create_object FORAGE for every player
>   191-202 create_object GOLD for every player
>   204-215 create_object GOLD for every player
>   217-228 create_object GOLD for every player
>   230-241 create_object STONE for every player
>   243-254 create_object STONE for every player
>   256-265 create_object SHEEP for every player
>   267-278 create_object GOLD
>   280-291 create_object STONE
>   293-301 create_object WOLF for every player
>   303-312 create_object WOLF
>   314-321 create_object RELIC
> 323-333 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>   325-332 create_elevation 7
> 334-339 <CLIFF_GENERATION>: 0 blocks, 0 `if`
>
> Lines 314 to 321:
> ```rms
> create_object RELIC
> {
> number_of_objects 5
> min_distance_to_players 22
> min_distance_group_placement 5
> temp_min_distance_group_placement 15
> terrain_to_place_on ICE
> }
> ```
>
> Lines 325 to 332:
> ```rms
> create_elevation 7
> {
> base_terrain SNOW
> number_of_clumps 12
> number_of_tiles 1200
> set_scale_by_groups
> set_scale_by_size
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_object RELIC`:** `number_of_objects` was 5 and is now 8.
- **`create_elevation 7`:** the number behind `create_elevation` is the greatest height. It was 7 and is now 5.

Instead of lines 314 to 321:
```rms
create_object RELIC
{
number_of_objects 8
min_distance_to_players 22
min_distance_group_placement 5
temp_min_distance_group_placement 15
terrain_to_place_on ICE
}
```

Instead of lines 325 to 332:
```rms
create_elevation 5
{
base_terrain SNOW
number_of_clumps 12
number_of_tiles 1200
set_scale_by_groups
set_scale_by_size
}
```

---

### 333

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: A few more berry bushes for every player.
>
> The script has 23,858 characters in 1,000 lines. What stands where:
> 1-112 before the first section: 0 blocks, 4 `if`
> 113-124 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 125-496 <LAND_GENERATION>: 21 blocks, 1 `if`
> 497-567 <TERRAIN_GENERATION>: 11 blocks, 0 `if`
> 568-579 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 580-1000 <OBJECTS_GENERATION>: 29 blocks, 2 `if`
>   582-585 create_object TOWN_CENTER for every player
>   587-596 create_object STONE_WALL for every player
>   598-604 create_object VILLAGER for every player
>   606-612 create_object SCOUT for every player
>   614-637 if REGICIDE: KING, VILLAGER, CASTLE
>   639-658 if LUDIKRIS_MAP / else: RELIC
>   661-674 create_object FORAGE for every player
>   677-690 create_object GOLD for every player
>   693-707 create_object GOLD for every player
>   710-724 create_object GOLD for every player
>   727-743 create_object STONE for every player
>   746-762 create_object STONE for every player
>   765-773 create_object SHEEP for every player
>   776-786 create_object SHEEP for every player
>   788-797 create_object BOAR for every player
>   799-814 create_object DEER for every player
>   817-825 create_object STRAGGLER_A for every player
>   826-834 create_object STRAGGLER_B for every player
>   836-843 create_object STRAGGLER_A for every player
>   845-852 create_object STRAGGLER_B for every player
>   857-866 create_object FORAGE
>   869-905 create_object GOLD
>   908-944 create_object STONE
>   946-954 create_object WOLF
>   956-969 create_object WOLF
>   971-976 create_object STRAGGLER_A
>   978-983 create_object STRAGGLER_B
>   985-988 create_object HAWK
>   989-992 create_object DLC_STORK
>   993-996 create_object DLC_VULTURE
>   997-1000 create_object FALCON
>
> Names that exist: USE_RANDOM_PLACEMENT, Team2_first, Team1_first, Left-Right, Up-Down, UpLeft-LowRight, LowLeft-UpRight, 4v3or4v4, 3v2or3v3, 2v2, 1v1, USE_DIRECT_PLACEMENT, TERTIARY_LAND_PATCH = 3, SECONDARY_LAND_PATCH = 9, PRIMARY_LAND_PATCH = 6, LAND_BASE_TILE = 9.
>
> Actor areas that are taken: 11 (FORAGE), 2001 (GOLD), 2002 (GOLD), 2003 (GOLD), 2004 (STONE), 2005 (STONE).
>
> Lines 661 to 674:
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

**Vitruvius:** `number_of_objects` was 6 and is now 8. `set_place_for_every_player` gives it to all alike, so the game stays fair. The number is my choice; change it as you like.

Instead of lines 661 to 674:
```rms
create_object FORAGE {
  number_of_objects 8
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 13
  set_circular_placement
  min_distance_group_placement 4
  avoid_forest_zone 3
  actor_area 11
  actor_area_radius 11
}
```

---

### 334

> **They ask:** Fewer hills, but the same ground for all of them together.
>
> > *[Map of 11,818 characters, whole in the lesson itself.]*

**Vitruvius:** `number_of_clumps` was 24 and is now 12. `number_of_tiles` stays and is divided among them, so each hill is broader now. `set_scale_by_groups` raises the number of hills on larger maps, but not the ground they share. The number is my choice; change it as you like.

This goes out:

```rms
create_elevation 3
{
  base_terrain GRASS3
  number_of_tiles 2500
  number_of_clumps 24
  set_scale_by_groups
}
```

and this comes in:

```rms
create_elevation 3
{
  base_terrain GRASS3
  number_of_tiles 2500
  number_of_clumps 12
  set_scale_by_groups
}
```

All else stays as it was. I have read it, not played it.

---

### 335

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: `PINE_FOREST` should stand in 50 pieces, not 25.
>
> The script has 17,871 characters in 906 lines. What stands where:
> 2-13 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 14-89 <LAND_GENERATION>: 4 blocks, 0 `if`
> 90-121 <TERRAIN_GENERATION>: 3 blocks, 0 `if`
>   92-100 create_terrain PINE_FOREST
>   102-109 create_terrain GRASS3
>   111-118 create_terrain GRASS
>   118 #define STANDARD_RESOURCES #define TEAM_RANDOM
> 122-906 <OBJECTS_GENERATION>: 24 blocks, 29 `if`
>
> Names that exist: PINE__, FOREST__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT.
>
> Lines 92 to 100:
> ```rms
> create_terrain PINE_FOREST
> {
>   base_terrain GRASS
>   number_of_clumps 25
>   spacing_to_other_terrain_types 3
>   land_percent 10
>   set_avoid_player_start_areas
>   set_scale_by_size
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_clumps` was 25 and is now 50. The trees stay about as many: the same ground is divided into more pieces, so each is smaller.

Instead of lines 92 to 100:
```rms
create_terrain PINE_FOREST
{
  base_terrain GRASS
  number_of_clumps 50
  spacing_to_other_terrain_types 3
  land_percent 10
  set_avoid_player_start_areas
  set_scale_by_size
}
```

---

### 336

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Keep `BEACH_FOREST` 15 tiles away from the middle of the towns.
>
> The script has 197,372 characters in 6,951 lines. What stands where:
> 1-1920 before the first section: 0 blocks, 75 `if`
> 1921-2241 <PLAYER_SETUP>: 0 blocks, 7 `if`
> 2242-2295 <LAND_GENERATION>: 3 blocks, 0 `if`
> 2296-2326 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 2327-2361 <CLIFF_GENERATION>: 0 blocks, 1 `if`
> 2362-3084 <TERRAIN_GENERATION>: 79 blocks, 1 `if`
>   ... more ...
>   2704-2711 create_terrain PLACEHOLDER_TERRAIN
>   2713-2720 create_terrain BEACH_TERRAIN
>   2722-2728 create_terrain WATER_A
>   2730-2737 create_terrain PLACEHOLDER_TERRAIN
>   2739-2746 create_terrain BEACH_TERRAIN
>   2748-2754 create_terrain WATER_A
>   2756-2763 create_terrain BEACH_DARK
>   2765-2772 create_terrain BEACH_DARK
>   2774-2780 create_terrain WATER_B
>   2782-2788 create_terrain WATER_C
>   2790-2797 create_terrain WATER_A
>   2799-2806 create_terrain WATER_A
>   2808-2814 create_terrain PLACEHOLDER_TERRAIN
>   2816-2823 create_terrain WATER_A
>   2825-2832 create_terrain WATER_A
>   2834-2839 create_terrain WATER_C
>   2841-2848 create_terrain WATER_A
>   2850-2857 create_terrain WATER_B
>   2859-2866 create_terrain TERRAIN_SHALLOWS
>   2868-2875 create_terrain TERRAIN_SHALLOWS
>   2877-2884 create_terrain TERRAIN_SHALLOWS
>   2886-2893 create_terrain BASE_FOREST
>   2895-2901 create_terrain BASE_TERRAIN
>   2903-2911 create_terrain BASE_BLEND_A
>   2913-2920 create_terrain BASE_BLEND_B
>   2922-2929 create_terrain BASE_BLEND_C
>   2931-2937 create_terrain BEACH_FOREST
>   2939 if COLLAPSE
>     2940-2947 create_terrain BASE_TERRAIN
>     2949-2956 create_terrain BASE_TERRAIN
>     2958-2965 create_terrain BASE_TERRAIN
>     2967-2974 create_terrain BASE_TERRAIN
>     2976-2983 create_terrain BASE_TERRAIN
>     2985-2992 create_terrain BASE_TERRAIN
>     2994-3001 create_terrain BASE_TERRAIN
>     3003-3010 create_terrain BASE_TERRAIN
>     3012-3019 create_terrain BASE_TERRAIN
>     3021-3028 create_terrain BASE_TERRAIN
>     3030-3037 create_terrain BASE_TERRAIN
>     3039-3046 create_terrain BASE_TERRAIN
>     3048-3055 create_terrain BASE_TERRAIN
>     3057-3064 create_terrain BASE_TERRAIN
>     3066-3073 create_terrain BASE_TERRAIN
>     3075-3082 create_terrain BASE_TERRAIN
>   3083 endif of COLLAPSE
> 3085-6951 <OBJECTS_GENERATION>: 126 blocks, 69 `if`
>
> Names that exist: AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF, SYMBIOSIS_D, SYMBIOSIS_C.
>
> Actor areas that are taken: 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1300 (HOUSE), 1310 (BARRACKS), 1320 (BLACKSMITH), 502 (TREE_PALM), 503 (BOULDER_A), 504 (PH_WATER_ON), 505 (PH_COMPOSITE_ON), 101 (RELIC).
>
> Lines 2931 to 2937:
> ```rms
>   create_terrain BEACH_FOREST
>   {
>     base_terrain BEACH_TERRAIN
>     land_percent 1
>     number_of_clumps 16
>     set_scale_by_groups
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `set_avoid_player_start_areas 15` keeps this wood about 15 tiles from the middle of each player's land. The number behind it works only in the Definitive Edition.

Instead of lines 2931 to 2937:
```rms
  create_terrain BEACH_FOREST
  {
    base_terrain BEACH_TERRAIN
    land_percent 1
    number_of_clumps 16
    set_scale_by_groups
    set_avoid_player_start_areas 15
  }
```

---

### 337

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Keep `OAK_BUSH_FOREST` 30 tiles away from the middle of the towns. Each pile of this stone should hold 100 more.
>
> The script has 16,543 characters in 669 lines. What stands where:
> 1-12 before the first section: 0 blocks, 0 `if`
> 13-48 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 49-94 <LAND_GENERATION>: 4 blocks, 0 `if`
> 95-227 <TERRAIN_GENERATION>: 32 blocks, 0 `if`
>   99-104 create_terrain GRASS
>   106-110 create_terrain DIRT_MUD
>   112-117 create_terrain DIRT3
>   119-126 create_terrain LEAVES
>   128-135 create_terrain DIRT_MUD
>   139 create_terrain GRASS3
>   140 create_terrain DIRT3
>   142 create_terrain GRASS3
>   143 create_terrain DIRT3
>   145 create_terrain GRASS3
>   146 create_terrain DIRT3
>   148 create_terrain GRASS3
>   149 create_terrain DIRT3
>   151 create_terrain GRASS3
>   152 create_terrain DIRT3
>   154 create_terrain GRASS3
>   155 create_terrain DIRT3
>   157 create_terrain GRASS3
>   158 create_terrain DIRT3
>   160 create_terrain GRASS3
>   161 create_terrain DIRT3
>   163 create_terrain GRASS3
>   164 create_terrain DIRT3
>   166 create_terrain GRASS3
>   167 create_terrain DIRT3
>   169-175 create_terrain LEAVES
>   176-183 create_terrain DIRT_MUD
>   187-194 create_terrain OAK_BUSH_FOREST
>   198-204 create_terrain UNDERBRUSH
>   205-211 create_terrain LEAVES
>   212-218 create_terrain GRASS2
>   219-225 create_terrain DLC_JUNGLEGRASS
> 228-669 <OBJECTS_GENERATION>: 33 blocks, 2 `if`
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
>   440-453 create_object SHEEP for every player
>   455-468 create_object DEER for every player
>   470-480 create_object RELIC for every player
>   483-495 create_object DLC_ORANGEBUSH
>   497-510 create_object STONE
>   512-526 create_object GOLD
>   528-543 create_object FORAGE
>   545-558 create_object DEER
>   560-569 create_object WOLF for every player
>   575-588 create_object FORAGE
>   590-603 create_object GOLD
>   605-618 create_object STONE
>   620-650 if TINY_MAP / else: SHEEP, DEER, BOAR
>   653-663 create_object DLC_BEAR
>   666-669 create_object FALCON
>
> Names that exist: PAGAN_SHRINE = 1712, PRIEST_WITH_RELIC = 1400, FALCON = 1056, BLANKOBJECT = 647, DIRT_MUD = 76, UNDERBRUSH = 71, OAK_BUSH_FOREST = 20.
>
> Actor areas that are taken: 6013 (BLANKOBJECT), 6003 (BLANKOBJECT), 6011 (BLANKOBJECT), 6002 (BLANKOBJECT), 901 (TOWN_CENTER), 902 (DLC_ORANGEBUSH), 903 (STONE), 904 (GOLD), 777 (VILLAGER), 778 (DLC_AOE1PRIEST), 6010 (BLANKOBJECT), 801 (DLC_ORANGEBUSH), 802 (STONE), 803 (GOLD), 804 (FORAGE).
>
> Lines 187 to 194:
> ```rms
> create_terrain OAK_BUSH_FOREST {
>   base_terrain GRASS
>   land_percent 14
>   number_of_clumps 46
>   set_scale_by_groups
>   set_avoid_player_start_areas 25
>   spacing_to_other_terrain_types 2
> }
> ```
>
> Lines 358 to 372:
> ```rms
> create_object STONE {
>   number_of_objects 6
>   group_placement_radius 2
>   set_tight_grouping
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 8
>   find_closest
>   min_distance_group_placement 2
>   avoid_forest_zone 3
>   actor_area 903
>   actor_area_radius 7
>   avoid_actor_area 901
>   avoid_actor_area 902
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_terrain OAK_BUSH_FOREST`:** `set_avoid_player_start_areas` was 25 and is now 30 tiles, a little more or less. Other terrains have their own number.
- **`create_object STONE`:** `resource_delta 100` changes what each pile holds; the number of piles stays. Look at it in a real game, for a test from the scenario editor does not show it.

Instead of lines 187 to 194:
```rms
create_terrain OAK_BUSH_FOREST {
  base_terrain GRASS
  land_percent 14
  number_of_clumps 46
  set_scale_by_groups
  set_avoid_player_start_areas 30
  spacing_to_other_terrain_types 2
}
```

Instead of lines 358 to 372:
```rms
create_object STONE {
  number_of_objects 6
  group_placement_radius 2
  set_tight_grouping
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 8
  find_closest
  min_distance_group_placement 2
  avoid_forest_zone 3
  actor_area 903
  actor_area_radius 7
  avoid_actor_area 901
  avoid_actor_area 902
  resource_delta 100
}
```

---

### 338

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Give the lands of the players 61 percent of the map, not 87.
>
> The script has 13,214 characters in 643 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-22 <LAND_GENERATION>: 1 blocks, 0 `if`
>   8 base_terrain SHALLOW
>   10-21 create_player_lands
> 23-53 <TERRAIN_GENERATION>: 3 blocks, 0 `if`
> 54-643 <OBJECTS_GENERATION>: 26 blocks, 16 `if`
>
> Names that exist: PINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 10 to 21:
> ```rms
> create_player_lands
> {
>      terrain_type GRASS2
>      land_percent 87
>      base_size 14
>      border_fuzziness 2
>      clumping_factor 4
> right_border 11
> bottom_border 11
> left_border 11
> top_border 11
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 87 and is now 61. That is for all players together: with eight, each has an eighth of it.

Instead of lines 10 to 21:
```rms
create_player_lands
{
     terrain_type GRASS2
     land_percent 61
     base_size 14
     border_fuzziness 2
     clumping_factor 4
right_border 11
bottom_border 11
left_border 11
top_border 11
}
```

---

### 339

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: 48 hills instead of 24.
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

**Vitruvius:** `number_of_clumps` was 24 and is now 48. `number_of_tiles` stays and is divided among them, so each hill is smaller now. `set_scale_by_groups` raises the number of hills on larger maps, but not the ground they share.

Instead of lines 32 to 38:
```rms
create_elevation 2
{
  base_terrain DIRT
  number_of_tiles 1250
  number_of_clumps 48
  set_scale_by_groups
}
```

---

### 340

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Every player should have 4 sheep here, not 3. A few more boars for every player.
>
> The script has 187,942 characters in 11,988 lines. What stands where:
> 1-43 before the first section: 0 blocks, 0 `if`
> 44-87 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 88-11119 <LAND_GENERATION>: 1574 blocks, 0 `if`
> 11120-11128 <ELEVATION_GENERATION>: 5 blocks, 0 `if`
> 11129-11283 <TERRAIN_GENERATION>: 138 blocks, 0 `if`
> 11284-11294 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 11295-11988 <OBJECTS_GENERATION>: 39 blocks, 12 `if`
>   11297-11304 if TINY_MAP / SMALL_MAP / MEDIUM_MAP / LARGE_MAP / HUGE_MAP / ...: 60, 72, 84, 100 and 3 more
>   11306-11313 create_object BLANKOBJECT for every player
>   11314-11320 create_object BLANKOBJECT
>   11322-11326 create_object PH_NEUTRAL_OFF for every player
>   11327-11331 create_object PH_NEUTRAL_OFF for every player
>   11332-11336 create_object PH_NEUTRAL_OFF for every player
>   11337-11341 create_object PH_NEUTRAL_OFF for every player
>   11342-11346 create_object PH_NEUTRAL_OFF for every player
>   11347-11351 create_object PH_NEUTRAL_OFF for every player
>   11352-11356 create_object PH_NEUTRAL_OFF for every player
>   11360-11371 create_object ROCK2
>   11373-11377 create_object DLC_DEADTREE
>   11379-11387 create_object DLC_GRANARY for every player
>   11388-11394 create_object SHEEP for every player
>   11395-11397 create_object SHORE_FISH
>   11398 #const GRASS_PATCH_GREEN 301
>   11399-11405 create_object PLANT
>   11407-11413 if EW_DARK: EW_REVEALER
>   11415-11418 create_object TOWN_CENTER for every player
>   11420-11427 create_object SCOUT for every player
>   11429-11437 if EW_DARK / else: VILLAGER
>   11438-11462 if REGICIDE: KING, VILLAGER, CASTLE
>   11464-11510 if EW_DARK: PH_NEUTRAL_OFF
>   11512-11538 if EW_DARK: PH_NEUTRAL_OFF, HERDABLE_A
>   11540-11560 create_object HERDABLE_B for every player
>   11562-11577 create_object BOAR for every player
>   11579-11632 if EW_DARK: PH_PLAYER_OFF
>   11634-11646 if EW_DARK: S_STRAGGLER
>   11648 if EW_DARK
>     11649-11651 dice: EQUALITY_A
>     11652-11654 dice: EQUALITY_B
>     11655-11657 dice: EQUALITY_C
>     11658-11660 if EQUALITY_A / else: LUMBERJACK_MALE, LUMBERJACK_FEMALE
>     11661 {
>     11662 set_place_for_every_player
>     11663 actor_area_to_place_in 11
>     11664 place_on_forest_zone
>     11665 actor_area 2
>     11666 actor_area_radius 0
>     11667 avoid_actor_area 2
>     11668 }
>     11669-11671 if EQUALITY_B / else: LUMBERJACK_MALE, LUMBERJACK_FEMALE
>     11672 {
>     11673 set_place_for_every_player
>     11674 actor_area_to_place_in 11
>   ... more ...
>
> Names that exist: FRONT_GOLD, FRONT_FORAGE, EQUALITY_C, EQUALITY_B, EQUALITY_A, GRASS_PATCH_GREEN = 301, EW_DEFAULT, EW_POST, EW_IMPERIAL, EW_CASTLE, EW_FEUDAL, EW_DARK, EW_REVEALER = 851, LUMBERJACK_MALE = 123, LUMBERJACK_FEMALE = 218, LAZY_VILLAGER = 1285.
>
> Actor areas that are taken: 6013 (PH_NEUTRAL_OFF), 6022 (PH_NEUTRAL_OFF), 6040 (PH_NEUTRAL_OFF), 5100 (PH_NEUTRAL_OFF), 5101 (PH_NEUTRAL_OFF), 5103 (PH_NEUTRAL_OFF), 5104 (PH_NEUTRAL_OFF), 20 (PH_NEUTRAL_OFF), 1113 (HERDABLE_A), 21 (HERDABLE_B), 30 (BOAR), 2 (PH_PLAYER_OFF), 11 (S_STRAGGLER), 1300 (HOUSE), 87 (GOLD), 88 (GOLD).
>
> Lines 11388 to 11394:
> ```rms
> create_object SHEEP {
>   number_of_objects 3
>   set_place_for_every_player
>   temp_min_distance_group_placement 5
>   find_closest
>   terrain_to_place_on GRASS2
> }
> ```
>
> Lines 11562 to 11577:
> ```rms
> create_object BOAR
> {
>   set_place_for_every_player
>   set_gaia_object_only
>   number_of_objects 2
>   find_closest
>   temp_min_distance_group_placement 14
>   min_distance_group_placement 1
>   max_distance_to_other_zones 4
>   avoid_forest_zone 2
>   actor_area 30
>   actor_area_radius 8
>   min_distance_to_players 15
>   set_circular_placement
>   avoid_actor_area 7016 /* middle */
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_object SHEEP`:** `number_of_objects` was 3 and is now 4. `set_place_for_every_player` gives it to all alike, so the game stays fair.
- **`create_object BOAR`:** `number_of_objects` was 2 and is now 3. `set_place_for_every_player` gives it to all alike, so the game stays fair. The number is my choice; change it as you like.

Instead of lines 11388 to 11394:
```rms
create_object SHEEP {
  number_of_objects 4
  set_place_for_every_player
  temp_min_distance_group_placement 5
  find_closest
  terrain_to_place_on GRASS2
}
```

Instead of lines 11562 to 11577:
```rms
create_object BOAR
{
  set_place_for_every_player
  set_gaia_object_only
  number_of_objects 3
  find_closest
  temp_min_distance_group_placement 14
  min_distance_group_placement 1
  max_distance_to_other_zones 4
  avoid_forest_zone 2
  actor_area 30
  actor_area_radius 8
  min_distance_to_players 15
  set_circular_placement
  avoid_actor_area 7016 /* middle */
}
```

---

### 341

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Bring the gold nearer to the towns.
>
> The script has 10,301 characters in 495 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-21 <LAND_GENERATION>: 1 blocks, 0 `if`
> 22-23 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 24-59 <TERRAIN_GENERATION>: 4 blocks, 0 `if`
> 60-495 <OBJECTS_GENERATION>: 25 blocks, 13 `if`
>   ... more ...
>   74-93 if MEMORIES / CAMEL_ANIMAL: LEGIONARY, CAMEL_
>   94 #define NIC
>   95-99 dice: JUSTONE, JUSTTWO, JUSTTHREE
>   100 #define HOVINKO
>   101-106 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE, AVIAN_SQUAD_FOUR
>   108 #const STORMY_DOG 862
>   109-133 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / AVIAN_SQUAD_FOUR: HAWK, MACAW, STORMY_DOG
>   135-141 create_object DORADO
>   142-148 create_object TUNA
>   149-155 create_object SNAPPER
>   156-173 dice: 2 chances
>   175-181 create_object SHORE_FISH
>   182-187 create_object RELIC
>   188-191 dice: AMERICANSTYLE, EUROPEANSTYLE
>   193-201 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE and 1 more
>   203-205 if SPLITNOMAD / STANDARD_RESOURCES
>   207-222 if DEATH_MATCH / else
>   224-226 if SPLITNOMAD / STANDARD_RESOURCES
>   228-251 if DEATH_MATCH / else
>   253-255 if SPLITNOMAD / STANDARD_RESOURCES
>   257-271 if DEATH_MATCH / else
>   273-275 if SPLITNOMAD / STANDARD_RESOURCES
>   277-291 if DEATH_MATCH / else
>   293-295 if SPLITNOMAD / STANDARD_RESOURCES
>   297-309 if DEATH_MATCH / else
>   311-313 if SPLITNOMAD / STANDARD_RESOURCES
>   315-320 create_object SCOUT for every player
>   324-329 create_object MARLIN1
>   330-337 create_object RUBBLE_1_X_1
>   338-345 create_object RUBBLE_2_X_2
>   346-353 create_object RUBBLE_3_X_3
>   354-362 create_object STATUE
>   363-373 create_object GRAVE
>   377-386 create_object GOLD
>   387-396 create_object STONE
>   398-406 create_object SHEEP for every player
>   407-416 create_object SHEEP for every player
>   418-427 create_object FORAGE for every player
>   428-435 create_object BOAR for every player
>   436-444 create_object DEER for every player
>   447-458 create_object GOLD for every player
>   461-472 create_object STONE for every player
>   475 #define PINE__
>   478-486 create_object PINE_FOREST_TREE for every player
>   487-495 create_object PINE_FOREST_TREE for every player
>
> Names that exist: PINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 447 to 458:
> ```rms
> create_object GOLD
> {
>   number_of_objects          7
>   group_placement_radius     3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    12
>   max_distance_to_players    16
>   min_distance_group_placement  7
>   max_distance_to_other_zones  7
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The ring was 12 to 16 tiles and is now 8 to 12. I moved both numbers: if the least were greater than the most, nothing would be placed at all. The number is my choice; change it as you like.

Instead of lines 447 to 458:
```rms
create_object GOLD
{
  number_of_objects          7
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    8
  max_distance_to_players    12
  min_distance_group_placement  7
  max_distance_to_other_zones  7
}
```

---

### 342

> **They ask:** Bring the deer farther from the towns.
>
> > *[Map of 5,395 characters, whole in the lesson itself.]*

**Vitruvius:** The ring was 18 to 21 tiles and is now 24 to 27. I moved both numbers: if the least were greater than the most, nothing would be placed at all. The number is my choice; change it as you like.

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
max_distance_to_players 21
}
```

and this comes in:

```rms
create_object DEER
{
number_of_objects 4
group_placement_radius 3
set_loose_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 24
max_distance_to_players 27
}
```

All else stays as it was. I have read it, not played it.

---

### 343

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: A few more berry bushes for every player.
>
> The script has 18,936 characters in 924 lines. What stands where:
> 4-7 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 8-41 <LAND_GENERATION>: 2 blocks, 0 `if`
> 42-53 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 54-108 <TERRAIN_GENERATION>: 5 blocks, 0 `if`
> 109-924 <OBJECTS_GENERATION>: 39 blocks, 31 `if`
>   113-119 create_object TOWN_CENTER for every player
>   121-126 create_object VILLAGER for every player
>   128-134 create_object SCOUT for every player
>   136-143 create_object SHIPWRECK for every player
>   145-153 create_object SKELETON for every player
>   155-160 create_object RELIC
>   165-188 if REGICIDE: VILLAGER, KING, CASTLE
>   192-202 create_object FORAGE for every player
>   206-217 create_object GOLD for every player
>   221-229 create_object SHEEP for every player
>   230-239 create_object SHEEP for every player
>   243-252 create_object FORAGE
>   254-263 create_object FORAGE
>   265-276 if LARGE_MAP: FORAGE
>   278-289 if LARGE_MAP: FORAGE
>   291-302 if HUGE_MAP: FORAGE
>   304-315 if HUGE_MAP: FORAGE
>   317-329 if GIGANTIC_MAP: FORAGE
>   331-343 if GIGANTIC_MAP: FORAGE
>   347-356 create_object GOLD
>   358-367 create_object GOLD
>   369-380 if TINY_MAP: GOLD
>   382-393 if TINY_MAP: GOLD
>   395-406 if SMALL_MAP: GOLD
>   408-419 if SMALL_MAP: GOLD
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
>   ... more ...
>
> Names that exist: ALPINE_MAP.
>
> Lines 192 to 202:
> ```rms
> create_object FORAGE
> {
>   number_of_objects          6
>   group_placement_radius     3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    8
>   max_distance_to_players    10
>   min_distance_group_placement  6
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_objects` was 6 and is now 8. `set_place_for_every_player` gives it to all alike, so the game stays fair. The number is my choice; change it as you like.

Instead of lines 192 to 202:
```rms
create_object FORAGE
{
  number_of_objects          8
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    8
  max_distance_to_players    10
  min_distance_group_placement  6
}
```

---

### 344

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The woods are too thick. Look at `BASE_FOREST`.
>
> The script has 43,476 characters in 1,281 lines. What stands where:
> 1-77 before the first section: 0 blocks, 2 `if`
> 78-97 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 98-196 <LAND_GENERATION>: 2 blocks, 1 `if`
> 197-206 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 207-210 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 211-354 <TERRAIN_GENERATION>: 14 blocks, 0 `if`
>   212 #include_drs includes/colour.inc
>   213 color_correction COLOUR_MOOD
>   215-222 create_terrain BASE_TERRAIN
>   224-233 create_terrain BASE_FOREST
>   235-242 create_terrain BASE_BLEND_A
>   244-251 create_terrain BASE_BLEND_B
>   253-260 create_terrain BASE_BLEND_C
>   262-269 create_terrain BASE_BLEND_D
>   271-278 create_terrain BASE_BLEND_E
>   280-287 create_terrain BASE_BLEND_F
>   289-296 create_terrain BASE_BLEND_G
>   298-321 create_terrain SPAWN_FOREST
>   323-329 create_terrain SPAWN_BLEND_A
>   331-337 create_terrain SPAWN_BLEND_B
>   339-345 create_terrain SPAWN_BLEND_C
>   347-353 create_terrain SPAWN_BLEND_D
> 355-371 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 372-1281 <OBJECTS_GENERATION>: 19 blocks, 5 `if`
>
> Names that exist: AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 0, LUREABLE_DISTANCE = 10, HUNTABLE_SMALL_PLACEMENT_ID = 10205, HUNTABLE_SMALL_TIGHT_GROUPING, HUNTABLE_SMALL_DISTANCE = 10, HUNTABLE_SMALL_GROUPS = 1, HUNTABLE_SMALL_COUNT = 6, HERDABLE_DISTANCE = 10, HERDABLE_STARTING_COUNT_FOUR, STONE_SECONDARY, STONE_SECONDARY_DISTANCE = 14, STONE_SECONDARY_SIZE = 2.
>
> Actor areas that are taken: 7000 (ROCK_A), 7001 (PLACEHOLDER_GENERIC), 1000 (FORAGE_BUSH), 11000 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1045 (HUNTABLE_B), 1060 (FURBEARER_B), 1011 (RELIC), 8000 (ROCK_A), 8001 (ROCK_A), 8002 (FELLED_TREE), 8003 (STUMP).
>
> Lines 224 to 233:
> ```rms
>   create_terrain BASE_FOREST
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 8
>     number_of_clumps 32
>     set_scale_by_groups
>     spacing_to_other_terrain_types 3
>     set_avoid_player_start_areas
>     terrain_mask 2
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 8 and is now 6. It is a share of the whole map, divided among the clumps, and only ground of `BASE_TERRAIN` can become wood. The number is my choice; change it as you like.

Instead of lines 224 to 233:
```rms
  create_terrain BASE_FOREST
  {
    base_terrain BASE_TERRAIN
    land_percent 6
    number_of_clumps 32
    set_scale_by_groups
    spacing_to_other_terrain_types 3
    set_avoid_player_start_areas
    terrain_mask 2
  }
```

---

### 345

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: There is too little wood. Look at `ACACIA_FOREST`.
>
> The script has 38,208 characters in 1,958 lines. What stands where:
> 1-99 before the first section: 0 blocks, 6 `if`
> 100-113 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 114-1347 <LAND_GENERATION>: 60 blocks, 1 `if`
> 1348-1471 <TERRAIN_GENERATION>: 14 blocks, 0 `if`
>   1350 color_correction CC_DESERT
>   1352-1359 create_terrain SAVANNAH
>   1361-1368 create_terrain SAVANNAH
>   1370-1377 create_terrain SAVANNAH
>   1379-1386 create_terrain WATER
>   1388-1395 create_terrain WATER
>   1397-1405 create_terrain ACACIA_FOREST
>   1409-1414 create_terrain SAVANNAH
>   1416-1423 create_terrain DIRT4
>   1425-1431 create_terrain ROAD
>   1432-1438 create_terrain SAVANNAH
>   1439-1445 create_terrain SAVANNAH
>   1446-1451 create_terrain DIRT4
>   1452-1457 create_terrain DIRT4
>   1459-1467 create_terrain GRASSDRY
>   1469 #define WMASK_NOSEASONS
>   1470 #include_drs F_WaterMasking.inc
> 1472-1937 <OBJECTS_GENERATION>: 21 blocks, 4 `if`
> 1938-1947 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 1948-1958 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: GNRELEV_LAY_D, GNRELEV_INTENSITY_H, GNRELEV_HEIGHT02, LAYER_D = 41, AFROBUSH = 1053, AFROBOULDER_C = 1050, AFROBOULDER_B = 1049, AFROBOULDER_A = 1048, ACCACIASTUMP = 1063, ORANGEBUSH = 1059, STORK = 1028, ELEPHANT = 1301, OSTRICH = 1026, ZEBRA = 1019, GOATEE = 1060, WMASK_NOSEASONS.
>
> Lines 1397 to 1405:
> ```rms
> create_terrain ACACIA_FOREST
> {
> base_terrain SAVANNAH
> land_percent 9
> number_of_clumps 10 /* from 20 */
> spacing_to_other_terrain_types 3
> set_avoid_player_start_areas
> set_scale_by_groups /* for better forest generation on larger maps */
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 9 and is now 11. It is a share of the whole map, divided among the clumps, and only ground of `SAVANNAH` can become wood. The number is my choice; change it as you like.

Instead of lines 1397 to 1405:
```rms
create_terrain ACACIA_FOREST
{
base_terrain SAVANNAH
land_percent 11
number_of_clumps 10 /* from 20 */
spacing_to_other_terrain_types 3
set_avoid_player_start_areas
set_scale_by_groups /* for better forest generation on larger maps */
}
```

---

### 346

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: I want 12 to 16 cliffs.
>
> The script has 15,528 characters in 773 lines. What stands where:
> 1-7 before the first section: 0 blocks, 0 `if`
> 8-11 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 12-66 <LAND_GENERATION>: 4 blocks, 0 `if`
> 67-204 <TERRAIN_GENERATION>: 14 blocks, 0 `if`
> 205-740 <OBJECTS_GENERATION>: 27 blocks, 16 `if`
> 741-750 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 751-760 <CLIFF_GENERATION>: 0 blocks, 0 `if`
>   753 min_number_of_cliffs 3
>   754 max_number_of_cliffs 5
>   755 min_length_of_cliff 4
>   756 max_length_of_cliff 8
>   757 cliff_curliness 10
>   758 min_distance_cliffs 3
> 761-773 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: FROZEN_MAP.
>
> Lines 753 to 754:
> ```rms
> min_number_of_cliffs 3
> max_number_of_cliffs 5
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Now there are 12 to 16. The second number is 17 on purpose: **the greatest number is never reached**, so one writes one more than one wants. Cliffs do not grow with the map.

Instead of lines 753 to 754:
```rms
min_number_of_cliffs 12
max_number_of_cliffs 17
```

---

### 347

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: There is too little wood. Look at `BAMBOO`.
>
> The script has 15,826 characters in 801 lines. What stands where:
> 2-62 <PLAYER_SETUP>: 0 blocks, 9 `if`
> 63-75 <LAND_GENERATION>: 1 blocks, 0 `if`
> 76-106 <TERRAIN_GENERATION>: 3 blocks, 1 `if`
>   77-82 create_terrain GRASS
>   84-92 create_terrain BAMBOO
>   94-99 create_terrain GRASS2
>   99 #define STANDARD_RESOURCES
>   100-102 if TINY_MAP / SMALL_MAP
>   103 #define TEAM_RANDOM
> 107-777 <OBJECTS_GENERATION>: 20 blocks, 29 `if`
> 778-801 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: FOREST__, BAMBOO__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT.
>
> Lines 84 to 92:
> ```rms
> create_terrain BAMBOO {
>   base_terrain GRASS
>   land_percent 12
>   number_of_clumps 15
>   set_scale_by_groups
>   set_avoid_player_start_areas
>   spacing_to_other_terrain_types 8
>   clumping_factor 100
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 12 and is now 14. It is a share of the whole map, divided among the clumps, and only ground of `GRASS` can become wood. The number is my choice; change it as you like.

Instead of lines 84 to 92:
```rms
create_terrain BAMBOO {
  base_terrain GRASS
  land_percent 14
  number_of_clumps 15
  set_scale_by_groups
  set_avoid_player_start_areas
  spacing_to_other_terrain_types 8
  clumping_factor 100
}
```

---

[Next page](tune_v1_17.md)
