# For the next class: a finished map grows, piece by piece, page 8 of 34

### 144

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: It always looks the same. Let the game choose between several looks.
>
> The script has 16,740 characters in 808 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-43 <LAND_GENERATION>: 3 blocks, 0 `if`
>   8 base_terrain GRASS
>   9-17 create_player_lands
>   20-30 create_land
>   31-41 create_land
> 44-75 <TERRAIN_GENERATION>: 3 blocks, 0 `if`
> 76-787 <OBJECTS_GENERATION>: 22 blocks, 28 `if`
> 788-808 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: PINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 19 to 41:
> ```rms
> /* ****************************************************** */
> create_land
> {
>     terrain_type WATER
>     land_percent 20
>     right_border 33
>     left_border 64
>     top_border 1
>     bottom_border 20
>   border_fuzziness 15
>     clumping_factor 5
> }
> create_land
> {
>     terrain_type WATER
>     land_percent 20
>     right_border 64
>     left_border 33
>     top_border 20
>   bottom_border 1
>     border_fuzziness 15
>     clumping_factor 5
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The dice are thrown once, at the top. Every place below asks for the same name, so the ground and the woods always belong together.

After line 17:
```rms
start_random
percent_chance 50 #define SMALL_RIVER
percent_chance 50 #define LARGE_RIVER
end_random
```

Instead of lines 19 to 41:
```rms
if SMALL_RIVER
/* ****************************************************** */
create_land
{
    terrain_type WATER
    land_percent 20
    right_border 33
    left_border 64
    top_border 1
    bottom_border 20
  border_fuzziness 15
    clumping_factor 5
}
create_land
{
    terrain_type WATER
    land_percent 20
    right_border 64
    left_border 33
    top_border 20
  bottom_border 1
    border_fuzziness 15
    clumping_factor 5
}
elseif LARGE_RIVER
/* ****************************************************** */
create_land
{
    terrain_type WATER
    land_percent 20
    right_border 28
    left_border 64
    top_border 1
    bottom_border 20
  border_fuzziness 15
    clumping_factor 10
}
create_land
{
    terrain_type WATER
    land_percent 20
    right_border 64
    left_border 28
    top_border 20
  bottom_border 1
    border_fuzziness 15
    clumping_factor 10
}
endif
```

---

### 145

> **They ask:** There should be mines outside the towns, for the later game. I think of this: gold: 6 groups of 4; stone: 4 groups of 4.
>
> > *[Map of 11,980 characters, whole in the lesson itself.]*

**Vitruvius:** After the second block `create_object SHORE_FISH`, put this in:

```rms
create_object GOLD /* extra */
{
  number_of_objects 4
  number_of_groups 6
  group_variance 1
  set_tight_grouping
  group_placement_radius 3
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_group_placement 5
  temp_min_distance_group_placement 7
  terrain_to_place_on DIRT
}
create_object STONE /* extra */
{
  number_of_objects 4
  number_of_groups 4
  group_variance 1
  set_tight_grouping
  group_placement_radius 3
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_group_placement 5
  temp_min_distance_group_placement 7
  terrain_to_place_on DIRT
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart. I have read it, not played it.

---

### 146

> **They ask:** Let it work with Regicide as well. Other games must stay as they are.
>
> > *[Map of 4,203 characters, whole in the lesson itself.]*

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

> **They ask:** Now this: The open ground is too bare. Scatter single trees. I think of this: snowpinetree: 2 for every player, at least 4 tiles from the players; snowpinetree: 3 for every player, at least 6 tiles from the players; snowpinetree: 30, at least 8 tiles from the players.

**Vitruvius:** Right below the line `<OBJECTS_GENERATION>`, put this in:

```rms
create_object SNOWPINETREE
{
number_of_objects 2
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 4
max_distance_to_players 5
min_distance_group_placement 2
}

create_object SNOWPINETREE
{
number_of_objects 3
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 6
max_distance_to_players 8
min_distance_group_placement 2
}

create_object SNOWPINETREE
{
number_of_objects 30
set_gaia_object_only
set_scaling_to_map_size
min_distance_to_players 8
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

> **They ask:** Thank you. Next: A lone scout should be in danger. Add predators.

**Vitruvius:** After the block `create_object STONE`, put this in:

```rms
create_object WOLF
{
number_of_objects 2
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 32
max_distance_to_players 45
temp_min_distance_group_placement 10
}

create_object WOLF
{
number_of_groups 2
number_of_objects 1
set_loose_grouping
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 10
min_distance_to_players 40
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

> **They ask:** Now this: Every player should have a herd. I think of this: sheep: 4 for every player, at least 9 tiles from the players; sheep: 2 groups of 2 for every player, at least 14 tiles from the players.

**Vitruvius:** After the `endif` of `if REGICIDE`, put this in:

```rms
create_object SHEEP
{
number_of_objects 4
set_loose_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 9
max_distance_to_players 10
}

create_object SHEEP
{
number_of_objects 2
number_of_groups  2
set_loose_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 14
max_distance_to_players 27
min_distance_group_placement 3
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

> **They ask:** Now the whole file, with everything in it.

**Vitruvius:** Here it is, with Regicide, loose trees, the wild beasts and the herds of the players in their places:

> *[Map of 5,802 characters, whole in the lesson itself.]*

I have read it, not played it. Make it a few times and look at it before you show it to friends.

---

### 147

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Scatter some herds for the scouts to find.
>
> The script has 16,594 characters in 797 lines. What stands where:
> 1-9 before the first section: 0 blocks, 0 `if`
> 10-14 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 15-74 <LAND_GENERATION>: 2 blocks, 0 `if`
> 75-254 <TERRAIN_GENERATION>: 2 blocks, 5 `if`
> 255-771 <OBJECTS_GENERATION>: 27 blocks, 12 `if`
>   259-265 create_object TOWN_CENTER for every player
>   267-272 create_object VILLAGER for every player
>   274-280 create_object SCOUT for every player
>   282 if DESERT_MAP
>     283-291 create_object PALMTREE for every player
>     292-300 create_object PALMTREE for every player
>   301 elseif ALPINE_MAP
>     302-310 create_object PINETREE for every player
>     311-319 create_object PINETREE for every player
>   320 elseif ASIAN_MAP
>     321-329 create_object BAMBOO_TREE for every player
>     330-338 create_object PINETREE for every player
>   339 else
>     340-348 create_object OAKTREE for every player
>     349-357 create_object OAKTREE for every player
>   358 endif of DESERT_MAP
>   362-384 if REGICIDE: VILLAGER, KING, CASTLE
>   388-398 create_object FORAGE for every player
>   402-411 create_object GOLD for every player
>   415-424 create_object STONE for every player
>   428-436 create_object SHEEP for every player
>   438-446 create_object SHEEP for every player
>   448-458 create_object DEER for every player
>   460-464 create_object HAWK
>   466-490 if DESERT_MAP / ALPINE_MAP / else: PALMTREE, PINETREE, OAKTREE
>   492-544 if DESERT_MAP / ALPINE_MAP / else: DORADO, SNAPPER, SALMON, TUNA
>   546-552 create_object SHORE_FISH
>   554-562 create_object MARLIN1
>   564-572 create_object MARLIN2
>   577-583 create_object RELIC
>   585-593 create_object BOAR
>   596-607 create_object GOLD
>   609-620 create_object STONE
>   622-633 create_object FORAGE
>   635-643 create_object WOLF
>   647-658 if LARGE_MAP: FORAGE
>   660-671 if HUGE_MAP: FORAGE
>   673-684 if GIGANTIC_MAP: FORAGE
>   686-698 if LARGE_MAP: GOLD
>   700-712 if HUGE_MAP: GOLD
>   714-726 if GIGANTIC_MAP: GOLD
>   728-740 if LARGE_MAP: STONE
>   742-754 if HUGE_MAP: STONE
>   756-768 if GIGANTIC_MAP: STONE
> 772-789 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 790-797 <CLIFF_GENERATION>: 0 blocks, 0 `if`
>
> Names that exist: ALPINE_MAP, DESERT_MAP.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground.

After line 594:
```rms
create_object SHEEP
{
   number_of_objects 4
   set_gaia_object_only
   set_scaling_to_player_number
   min_distance_to_players    25
place_on_specific_land_id     21
}
```

---

### 148

> **They ask:** Every player should have a herd. I think of this: turkey: 4 for every player, at least 9 tiles from the players; turkey: 2 groups of 2 for every player, at least 14 tiles from the players.
>
> > *[Map of 4,864 characters, whole in the lesson itself.]*

**Vitruvius:** After the `endif` of `if REGICIDE`, put this in:

```rms
create_object TURKEY
{
number_of_objects 4
set_loose_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 9
max_distance_to_players 10
}

create_object TURKEY
{
number_of_objects 2
number_of_groups 2
set_loose_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 14
max_distance_to_players 19
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player. I have read it, not played it.

---

### 149

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Give the land some height.
>
> The script has 30,563 characters in 1,058 lines. What stands where:
> 1-239 before the first section: 0 blocks, 0 `if`
> 240-245 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 246-335 <LAND_GENERATION>: 6 blocks, 3 `if`
> 336-486 <TERRAIN_GENERATION>: 47 blocks, 1 `if`
> 487-513 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 514-1058 <OBJECTS_GENERATION>: 33 blocks, 4 `if`
>
> Names that exist: HILL_A = 76, LAND_B = 77, LAND_A1 = 5, ONGRID_PLACEHOLDER_2 = 1613, ONGRID_PLACEHOLDER = 278, PLACEHOLDER_2 = 69, PLACEHOLDER_1 = 68, SHOREFISH_TYPE = 69, BIRD_TYPE = 1056, PREDATOR_TYPE = 126, DEER_TYPE = 65, BOAR_TYPE = 48, SHEEP_IS_COW, SHEEP_TYPE = 1245, BERRY_TYPE = 59, ALPINE_ANIMALS.
>
> Actor areas that are taken: 1040 (TOWN_CENTER), 1014 (ONGRID_PLACEHOLDER_2), 1018 (ONGRID_PLACEHOLDER_2), 1022 (ONGRID_PLACEHOLDER_2), 1026 (ONGRID_PLACEHOLDER_2), 1030 (ONGRID_PLACEHOLDER_2), 1035 (ONGRID_PLACEHOLDER_2), 11 (BERRY_TYPE), 6 (SHEEP_TYPE).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 333:
```rms
<ELEVATION_GENERATION>

create_elevation 3 {
  base_terrain LAND_A1
  base_layer HILL_A
  if TINY_MAP number_of_tiles 2000
  elseif SMALL_MAP number_of_tiles 3000
  elseif MEDIUM_MAP number_of_tiles 4000
  elseif LARGE_MAP number_of_tiles 5712
  elseif HUGE_MAP number_of_tiles 6854
  elseif GIGANTIC_MAP number_of_tiles 8282
  elseif LUDIKRIS_MAP number_of_tiles 32844
  endif
  number_of_clumps 12
  set_scale_by_groups
  enable_balanced_elevation
}

/* add some on the player lands */
create_elevation 2 {
  base_terrain LAND_B
  if 1_PLAYER_GAME  number_of_tiles 100 number_of_clumps 4
  elseif 2_PLAYER_GAME number_of_tiles 200 number_of_clumps 8
  elseif 3_PLAYER_GAME number_of_tiles 300 number_of_clumps 12
  elseif 4_PLAYER_GAME number_of_tiles 400 number_of_clumps 16
  elseif 5_PLAYER_GAME number_of_tiles 500 number_of_clumps 20
  elseif 6_PLAYER_GAME number_of_tiles 600 number_of_clumps 24
  elseif 7_PLAYER_GAME number_of_tiles 700 number_of_clumps 28
  elseif 8_PLAYER_GAME number_of_tiles 800 number_of_clumps 32
  endif
  set_scale_by_groups
  enable_balanced_elevation
}
```

---

### 150

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add patches of other ground.
>
> The script has 239,975 characters in 8,942 lines. What stands where:
> 1-1912 before the first section: 0 blocks, 75 `if`
> 1913-2250 <PLAYER_SETUP>: 0 blocks, 7 `if`
> 2251-2689 <LAND_GENERATION>: 39 blocks, 3 `if`
> 2690-2749 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 2750-5139 <TERRAIN_GENERATION>: 209 blocks, 21 `if`
>   ... more ...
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
>       4550-4555 create_terrain SPAWN_TERRAIN
>       4557-4562 create_terrain SPAWN_TERRAIN
>       4564-4569 create_terrain SPAWN_TERRAIN
>       4571-4576 create_terrain SPAWN_TERRAIN
>       4578-4583 create_terrain SPAWN_TERRAIN
>       4585-4590 create_terrain SPAWN_TERRAIN
>       4592-4597 create_terrain SPAWN_TERRAIN
>       4599-4604 create_terrain SPAWN_TERRAIN
>       4606-4611 create_terrain SPAWN_TERRAIN
>       4613-4618 create_terrain SPAWN_TERRAIN
>       4620-4625 create_terrain SPAWN_TERRAIN
>       4627-4632 create_terrain SPAWN_TERRAIN
>       4634-4639 create_terrain SPAWN_TERRAIN
>       4641-4646 create_terrain SPAWN_TERRAIN
>       4648-4653 create_terrain SPAWN_TERRAIN
>       4655-4660 create_terrain SPAWN_TERRAIN
>       4662-4667 create_terrain SPAWN_TERRAIN
>       4669-4674 create_terrain SPAWN_TERRAIN
>       4676-4681 create_terrain SPAWN_TERRAIN
>       4683-4688 create_terrain SPAWN_TERRAIN
>       4690-4695 create_terrain SPAWN_TERRAIN
>       4697-4702 create_terrain SPAWN_TERRAIN
>       4704-4709 create_terrain SPAWN_TERRAIN
>   ... more ...
> 5140-5150 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 5151-8942 <OBJECTS_GENERATION>: 145 blocks, 46 `if`
>
> Names that exist: REPLACE_E = 33, REPLACE_D = 87, SPAWN_TERRAIN = 25, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A.
>
> Actor areas that are taken: 1011 (MINING_CAMP), 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1310 (BARRACKS), 1320 (BLACKSMITH), 510 (FLAME_A), 514 (PLANT_DEAD), 101 (RELIC).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

After line 4548:
```rms
      create_terrain SPAWN_TERRAIN
      {
        base_terrain REPLACE_D
        land_percent 100
        number_of_clumps 512
      }

      create_terrain SPAWN_TERRAIN
      {
        base_terrain REPLACE_D
        land_percent 100
        number_of_clumps 512
      }

      create_terrain SPAWN_TERRAIN
      {
        base_terrain REPLACE_D
        land_percent 100
        number_of_clumps 512
      }

      create_terrain SPAWN_TERRAIN
      {
        base_terrain REPLACE_E
        land_percent 100
        number_of_clumps 512
      }

      create_terrain SPAWN_TERRAIN
      {
        base_terrain REPLACE_E
        land_percent 100
        number_of_clumps 512
      }

      create_terrain SPAWN_TERRAIN
      {
        base_terrain REPLACE_E
        land_percent 100
        number_of_clumps 512
      }
```

---

### 151

> **They ask:** Connect the players. Give me the whole map.
>
> > *[Map of 5,092 characters, whole in the lesson itself.]*

**Vitruvius:** > *[Map of 5,395 characters, whole in the lesson itself.]*

It is a section of its own, and it stands where the game expects it. The rest is as it was. I have read it, not played it.

---

### 152

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make sure that the players can reach each other.
>
> The script has 41,960 characters in 1,455 lines. What stands where:
> 1-236 before the first section: 0 blocks, 1 `if`
> 237-259 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 260-316 <LAND_GENERATION>: 2 blocks, 0 `if`
> 317-341 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 342-345 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 346-736 <TERRAIN_GENERATION>: 41 blocks, 1 `if`
> 737-1455 <OBJECTS_GENERATION>: 18 blocks, 5 `if`
>
> Names that exist: OUTSIDE_FOREST_EDGE_B = 89, OUTSIDE_FOREST_EDGE_A = 48, OUTSIDE_FOREST_FAR = 112, OUTSIDE_FOREST_EXTRA = 113, OUTSIDE_FOREST = 112, EDGE_TERRAIN = 11, AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_TYPE_UNRESTRICTED, STRAGGLER_SPACING = 12, STRAGGLER_DISTANCE = 28, STRAGGLER_RADIUS = 7, STRAGGLER_GROUPS = 1024, STRAGGLER_COUNT = 3, LUREABLE_DISTANCE = 12.
>
> Actor areas that are taken: 1000 (FORAGE_BUSH), 11000 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1011 (GOLD), 11011 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1040 (HUNTABLE_SMALL_B), 1045 (HUNTABLE_B), 8000 (BOULDER_A), 8001 (ROCK_A).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 735:
```rms
<CONNECTION_GENERATION>
  create_connect_to_nonplayer_land
  {
    replace_terrain OUTSIDE_FOREST EDGE_TERRAIN
    terrain_cost OUTSIDE_FOREST 5
    terrain_size OUTSIDE_FOREST 6 1

    replace_terrain OUTSIDE_FOREST_EXTRA EDGE_TERRAIN
    terrain_cost OUTSIDE_FOREST_EXTRA 5
    terrain_size OUTSIDE_FOREST_EXTRA 6 1

    replace_terrain OUTSIDE_FOREST_FAR EDGE_TERRAIN
    terrain_cost OUTSIDE_FOREST_FAR 5
    terrain_size OUTSIDE_FOREST_FAR 6 1

    replace_terrain OUTSIDE_FOREST_EDGE_A EDGE_TERRAIN
    terrain_cost OUTSIDE_FOREST_EDGE_A 5
    terrain_size OUTSIDE_FOREST_EDGE_A 6 1

    replace_terrain OUTSIDE_FOREST_EDGE_B EDGE_TERRAIN
    terrain_cost OUTSIDE_FOREST_EDGE_B 5
    terrain_size OUTSIDE_FOREST_EDGE_B 6 1
  }
```

---

### 153

> **They ask:** Make the ground more varied. I think of this: desert, 30 percent in 30 clumps.
>
> > *[Map of 12,558 characters, whole in the lesson itself.]*

**Vitruvius:** Right below the line `<TERRAIN_GENERATION>`, put this in:

```rms
create_terrain DESERT
{
base_terrain WATER
land_percent 30
number_of_clumps  30
  spacing_to_other_terrain_types 10
}
```

Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`. I have read it, not played it.

---

### 154

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make the ground more varied.
>
> The script has 39,942 characters in 1,392 lines. What stands where:
> 1-344 before the first section: 0 blocks, 3 `if`
> 345-365 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 366-416 <LAND_GENERATION>: 2 blocks, 0 `if`
> 417-426 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 427-432 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 433-830 <TERRAIN_GENERATION>: 39 blocks, 2 `if`
>   ... more ...
>   491 #const PLAYER_FOREST_TILES 105
>   492 #const PLAYER_FOREST_CLUMPS 6
>   494 #const PLAYER_FOREST_AVOIDANCE 4
>   495 #const PLAYER_FOREST_AVOIDANCE_EXTERNAL 0
>   496 #const PLAYER_FOREST_MIN_HEIGHT 0
>   497 #const PLAYER_FOREST_MAX_HEIGHT 7
>   498 #const PLAYER_FOREST_SPAWN_AVOIDANCE 0
>   499 #const PLAYER_FOREST_TEAM_DEDUCTION 0.72
>   501 #include_drs includes/forest.inc
>   503-510 create_terrain PLACEHOLDER_TERRAIN_A
>   512-519 create_terrain BASE_TERRAIN
>   521-528 create_terrain BASE_TERRAIN
>   530-537 create_terrain PLACEHOLDER_TERRAIN_A
>   539-546 create_terrain COASTAL_TERRAIN
>   548-555 create_terrain BASE_TERRAIN
>   557-563 create_terrain PLACEHOLDER_TERRAIN_A
>   565-572 create_terrain COASTAL_TERRAIN
>   574-581 create_terrain BASE_TERRAIN
>   583-590 create_terrain BASE_TERRAIN
>   592-599 create_terrain BASE_TERRAIN
>   601-608 create_terrain BASE_TERRAIN
>   610-618 create_terrain BASE_FOREST
>   620-626 create_terrain BASE_FOREST_VARIATION
>   628-644 create_terrain BASE_BLEND_A
>   646-663 create_terrain BASE_BLEND_B
>   665-682 create_terrain BASE_BLEND_C
>   684-702 create_terrain BASE_BLEND_D
>   704-708 if NEARCTIC_TEMPERATE / PALAEARCTIC_EUROPE_TAIGA
>   710-750 if COLD_THEME: SNOW_LIGHT, SNOW, ICE
>   752-759 create_terrain COASTAL_TERRAIN
>   761-777 create_terrain BASE_BLEND_A
>   779-787 create_terrain SPAWN_BLEND_A
>   789-797 create_terrain SPAWN_BLEND_B
>   799-808 create_terrain SPAWN_BLEND_C
>   810-818 create_terrain BLOCKER_TERRAIN
>   820 create_terrain BLOCKER_BLEND
>   821 create_terrain BLOCKER_BLEND
>   822 create_terrain BLOCKER_BLEND
>   823 create_terrain BLOCKER_BLEND
>   824 create_terrain BLOCKER_BLEND
>   825 create_terrain COASTAL_TERRAIN
>   826 create_terrain COASTAL_TERRAIN
>   827 create_terrain COASTAL_TERRAIN
>   828 create_terrain COASTAL_TERRAIN
>   829 create_terrain COASTAL_TERRAIN
> 831-851 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 852-1392 <OBJECTS_GENERATION>: 8 blocks, 5 `if`
>
> Names that exist: BLOCKER_BLEND = 0, BLOCKER_TERRAIN = 40, COASTAL_TERRAIN = 102, SPAWN_FOREST = 19, AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_TYPE_BALANCED, LUREABLE_DISTANCE = 12, HUNTABLE_SMALL_DISTANCE = 12, HUNTABLE_SMALL_GROUPS = 1, HUNTABLE_SMALL_COUNT = 6, HERDABLE_DISTANCE = 14, HERDABLE_STARTING_COUNT_FOUR, STONE_PRIMARY, STONE_PRIMARY_DISTANCE = 10.
>
> Actor areas that are taken: 7000 (PLACEHOLDER_GENERIC), 7001 (PLACEHOLDER_GENERIC), 1000 (FORAGE_BUSH), 11000 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1040 (HUNTABLE_SMALL_B), 1045 (HUNTABLE_B).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

After line 824:
```rms
  create_terrain BLOCKER_BLEND { base_terrain BLOCKER_TERRAIN land_percent 100 number_of_clumps 512 terrain_mask 1 }
  create_terrain BLOCKER_BLEND { base_terrain BLOCKER_TERRAIN land_percent 100 number_of_clumps 512 terrain_mask 1 }
  create_terrain BLOCKER_BLEND { base_terrain BLOCKER_TERRAIN land_percent 100 number_of_clumps 512 terrain_mask 1 }

  create_terrain COASTAL_TERRAIN { base_terrain SPAWN_FOREST land_percent 100 number_of_clumps 512 terrain_mask 1 }
  create_terrain COASTAL_TERRAIN { base_terrain SPAWN_FOREST land_percent 100 number_of_clumps 512 terrain_mask 1 }
  create_terrain COASTAL_TERRAIN { base_terrain SPAWN_FOREST land_percent 100 number_of_clumps 512 terrain_mask 1 }
```

---

### 155

> **They ask:** I want more trees to cut, and walls of forest. I think of this: forest, 20 percent in 60 clumps.
>
> > *[Map of 3,786 characters, whole in the lesson itself.]*

**Vitruvius:** After the block `create_terrain LAND`, put this in:

```rms
create_terrain FOREST
{
  base_terrain LAND
  land_percent 20
  number_of_clumps 60
  set_scale_by_groups
  spacing_to_other_terrain_types 2
}
```

Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

> **They ask:** Thank you. Next: The open ground is too bare. Scatter single trees.

**Vitruvius:** After the block `create_object SHEEP`, put this in:

```rms
create_object OAKTREE
{
  number_of_objects 2
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 3
  max_distance_to_players 5
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

> **They ask:** Good. We also want to play Regicide on it. Add what is missing.

**Vitruvius:** After the block `create_object OAKTREE`, put this in:

```rms
if REGICIDE
create_object KING
{
  number_of_objects 1
  set_place_for_every_player
  min_distance_to_players 3
  max_distance_to_players 5
}
endif
```

All of it stands in `if REGICIDE`, so every other game stays as it was. `set_place_for_every_player` gives the same to each player.

> **They ask:** That works. There should be mines outside the towns, for the later game.

**Vitruvius:** After the `endif` of `if REGICIDE`, put this in:

```rms
create_object GOLD /* Should generate four groups around each player */
{
  number_of_objects 2
  number_of_groups 4
  set_scaling_to_player_number
  set_tight_grouping
  temp_min_distance_group_placement 17
  terrain_to_place_on STRIP
}

create_object STONE /* Should generate four groups around each player */
{
  number_of_objects 2
  number_of_groups 4
  set_scaling_to_player_number
  set_tight_grouping
  temp_min_distance_group_placement 17
  terrain_to_place_on STRIP
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

> **They ask:** Now the whole file, with everything in it.

**Vitruvius:** Here it is, with the woods, loose trees, Regicide and mines in the field in their places:

> *[Map of 4,711 characters, whole in the lesson itself.]*

I have read it, not played it. Make it a few times and look at it before you show it to friends.

---

### 156

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Put game into the open country.
>
> The script has 16,218 characters in 655 lines. What stands where:
> 1-12 before the first section: 0 blocks, 0 `if`
> 13-48 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 49-94 <LAND_GENERATION>: 4 blocks, 0 `if`
> 95-227 <TERRAIN_GENERATION>: 32 blocks, 0 `if`
> 228-655 <OBJECTS_GENERATION>: 32 blocks, 2 `if`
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
>   546-555 create_object WOLF for every player
>   561-574 create_object FORAGE
>   576-589 create_object GOLD
>   591-604 create_object STONE
>   606-636 if TINY_MAP / else: SHEEP, DEER, BOAR
>   639-649 create_object DLC_BEAR
>   652-655 create_object FALCON
>
> Names that exist: PAGAN_SHRINE = 1712, PRIEST_WITH_RELIC = 1400, FALCON = 1056, BLANKOBJECT = 647, DIRT_MUD = 76, UNDERBRUSH = 71, OAK_BUSH_FOREST = 20.
>
> Actor areas that are taken: 6013 (BLANKOBJECT), 6003 (BLANKOBJECT), 6011 (BLANKOBJECT), 6002 (BLANKOBJECT), 901 (TOWN_CENTER), 902 (DLC_ORANGEBUSH), 903 (STONE), 904 (GOLD), 777 (VILLAGER), 778 (DLC_AOE1PRIEST), 6010 (BLANKOBJECT), 801 (DLC_ORANGEBUSH), 802 (STONE), 803 (GOLD), 804 (FORAGE).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 544:
```rms
create_object DEER {
  number_of_objects 2
  number_of_groups 1
  set_loose_grouping
  place_on_specific_land_id 11
  set_gaia_object_only
  min_distance_to_players 11
  find_closest
  avoid_actor_area 6011
  avoid_actor_area 901
  avoid_forest_zone 2
  min_distance_group_placement 2
  temp_min_distance_group_placement 9
}
```

---

### 157

> **They ask:** It is too safe out there. Add wild beasts. I think of this: wolf: 1, at least 40 tiles from the players. Give me the whole map.
>
> > *[Map of 5,182 characters, whole in the lesson itself.]*

**Vitruvius:** > *[Map of 5,372 characters, whole in the lesson itself.]*

Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart. The rest is as it was. I have read it, not played it.

---

### 158

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: In King of the Hill, leave out the part with water a, water b.
>
> The script has 187,399 characters in 6,394 lines. What stands where:
> 1-1898 before the first section: 0 blocks, 76 `if`
> 1899-2217 <PLAYER_SETUP>: 0 blocks, 5 `if`
> 2218-2258 <LAND_GENERATION>: 2 blocks, 0 `if`
> 2259-2289 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 2290-2529 <TERRAIN_GENERATION>: 25 blocks, 1 `if`
>   2291-2307 if THEME_AMERICAN / THEME_COLD / THEME_AFRICAN / THEME_EASTERN / THEME_TROPICAL / ...
>   2309-2315 create_terrain BASE_TERRAIN
>   2317-2323 create_terrain BASE_PLACEHOLDER
>   2325-2331 create_terrain BASE_EDGE
>   2333-2338 create_terrain BASE_TERRAIN
>   2340-2346 create_terrain BASE_PLACEHOLDER
>   2348-2354 create_terrain SNOW
>   2356-2363 create_terrain SNOW_STRONG
>   2365-2370 create_terrain BASE_TERRAIN
>   2372-2378 create_terrain BASE_PLACEHOLDER
>   2380-2387 create_terrain SNOW_LIGHT
>   2389-2394 create_terrain BASE_TERRAIN
>   2396-2404 create_terrain BASE_TERRAIN
>   2406-2414 create_terrain WATER_A
>   2416-2425 create_terrain WATER_B
>   2427-2435 create_terrain MIDDLE_BLEND
>   2437-2445 create_terrain SPAWN_BLEND
>   2447-2455 create_terrain SPAWN_BLEND
>   2457-2465 create_terrain BASE_FOREST
>   2467-2474 create_terrain BASE_FOREST_VARIATION_A
>   2476-2483 create_terrain BASE_FOREST_VARIATION_B
>   2485-2492 create_terrain BASE_FOREST_VARIATION_C
>   2494-2501 create_terrain SNOW_LIGHT
>   2503-2510 create_terrain BASE_BLEND_A
>   2512-2519 create_terrain BASE_BLEND_B
>   2521-2528 create_terrain BASE_BLEND_C
> 2530-2540 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 2541-6394 <OBJECTS_GENERATION>: 121 blocks, 50 `if`
>
> Names that exist: WATER_B = 23, WATER_A = 1, MIDDLE_TERRAIN = 4, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A.
>
> Actor areas that are taken: 1010 (PH_GENERIC_OFF), 1011 (MINING_CAMP), 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1300 (HOUSE), 1310 (BARRACKS), 1320 (BLACKSMITH), 101 (RELIC).
>
> Lines 2406 to 2425:
> ```rms
> create_terrain WATER_A
>     {
>       base_terrain MIDDLE_TERRAIN
>       land_percent 100
>       number_of_clumps 512
>       set_scale_by_groups
>       set_avoid_player_start_areas
>       spacing_to_other_terrain_types 8
>     }
>
>     create_terrain WATER_B
>     {
>       base_terrain WATER_A
>       land_percent 100
>       number_of_clumps 512
>       set_scale_by_groups
>       set_avoid_player_start_areas
>       spacing_to_other_terrain_types 3
>       terrain_mask 1
>     }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** There is no word for "not", so the first half after `if KING_OT_HILL` stays empty, and `else` serves every other game. They stay as they were. `set_avoid_player_start_areas` keeps it away from the towns.

Instead of lines 2406 to 2425:
```rms
  if KING_OT_HILL
  else
    create_terrain WATER_A
    {
      base_terrain MIDDLE_TERRAIN
      land_percent 100
      number_of_clumps 512
      set_scale_by_groups
      set_avoid_player_start_areas
      spacing_to_other_terrain_types 8
    }

    create_terrain WATER_B
    {
      base_terrain WATER_A
      land_percent 100
      number_of_clumps 512
      set_scale_by_groups
      set_avoid_player_start_areas
      spacing_to_other_terrain_types 3
      terrain_mask 1
    }
  endif
```

---

### 159

> **They ask:** Make the ground prettier with small things. I think of this: plants: 200.
>
> > *[Map of 13,412 characters, whole in the lesson itself.]*

**Vitruvius:** After the block `create_object PALMTREE`, put this in:

```rms
create_object PLANTS
{
  number_of_objects          200
  set_gaia_object_only
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. I have read it, not played it.

---

### 160

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add woods. I think of this: palm desert, 4 percent in 20 clumps.
>
> The script has 15,854 characters in 775 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-72 <LAND_GENERATION>: 5 blocks, 0 `if`
> 73-97 <TERRAIN_GENERATION>: 2 blocks, 0 `if`
>   75-84 create_terrain PALM_DESERT
>   86-95 create_terrain SHALLOW
> 98-114 <ELEVATION_GENERATION>: 1 blocks, 1 `if`
> 115-754 <OBJECTS_GENERATION>: 22 blocks, 28 `if`
> 755-775 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: PALM__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`. `set_avoid_player_start_areas` keeps it away from the towns.

After line 96:
```rms
create_terrain PALM_DESERT
{
     base_terrain DESERT
     spacing_to_other_terrain_types 5
     land_percent 4
     number_of_clumps 20
     clumping_factor 100
     set_avoid_player_start_areas
     set_scale_by_groups
}
```

---

### 161

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Put game into the open country.
>
> The script has 28,491 characters in 1,010 lines. What stands where:
> 1-9 before the first section: 0 blocks, 0 `if`
> 10-217 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 218-327 <LAND_GENERATION>: 9 blocks, 0 `if`
> 328-337 <TERRAIN_GENERATION>: 1 blocks, 0 `if`
> 338-464 <CONNECTION_GENERATION>: 7 blocks, 0 `if`
> 465-1010 <OBJECTS_GENERATION>: 49 blocks, 2 `if`
>   467-470 create_object TOWN_CENTER for every player
>   473-479 create_object VILLAGER for every player
>   481-487 create_object SCOUT for every player
>   489-512 if REGICIDE: KING, VILLAGER, CASTLE
>   514-523 create_object SHEEP for every player
>   525-530 create_object FARM for every player
>   532-540 create_object HOUSE for every player
>   543-562 create_object GOLD for every player
>   565-582 create_object STONE for every player
>   584-612 create_object DLC_PIG for every player
>   614-645 create_object DEER for every player
>   647-657 create_object BOAR for every player
>   660-672 create_object FORAGE
>   675-684 create_object WOLF
>   688-693 create_object MAP_REVEALER for every player
>   695-707 if KING_OT_HILL / else: MONUMENT
>   709-715 create_object LONG_SWORDSMAN
>   718-727 create_object SPAWN_MONASTERY
>   728-734 create_object RELIC for every player
>   735-742 create_object SPAWN_MARKET_C
>   743-750 create_object SPAWN_TRADE_WORKSHOP
>   751-758 create_object SPAWN_FORTRESS_CASTLE
>   759-766 create_object SPAWN_UNIVERSITY
>   767-774 create_object SPAWN_SIEGE_WORKSHOP
>   775-782 create_object SPAWN_BLACKSMITH
>   783-790 create_object SPAWN_BARRACKS_C
>   791-798 create_object SPAWN_STABLE_C
>   801-808 create_object SPAWN_TRADE_WORKSHOP
>   809-816 create_object SPAWN_BLACKSMITH_F
>   817-824 create_object SPAWN_STABLE_F
>   825-832 create_object SPAWN_BARRACKS_F
>   833-840 create_object SPAWN_ARCHERY_RANGE
>   843-851 create_object SPAWN_MARKET
>   852-860 create_object SPAWN_BARRACKS
>   861-869 create_object SPAWN_STABLE
>   871-879 create_object FOLWARK
>   880-888 create_object SPAWN_MILL_F
>   889-897 create_object SPAWN_MILL
>   901-908 create_object SPAWN_HOUSE_C
>   909-916 create_object SPAWN_HOUSE_F
>   917-924 create_object SPAWN_GUARD_TOWER
>   926-932 create_object SPAWN_HOUSE_F
>   933-941 create_object SPAWN_WATCH_TOWER
>   943-951 create_object SPAWN_HOUSE_F
>   952-960 create_object SPAWN_HOUSE
>   ... more ...
>
> Names that exist: RUBBLE_OUTPOST = 1405, SPAWN_OUTPOST = 1700, RUBBLE_WATCH_TOWER = 1436, SPAWN_WATCH_TOWER = 1696, RUBBLE_GUARD_TOWER = 1437, SPAWN_GUARD_TOWER = 1695, RUBBLE_MILL = 1404, SPAWN_MILL = 1694, RUBBLE_MILL_F = 1411, SPAWN_MILL_F = 1693, RUBBLE_FOLWARK = 1528, SPAWN_FOLWARK = 1654, FOLWARK = 1734, RUBBLE_BARRACKS = 1402, SPAWN_BARRACKS = 1645, RUBBLE_ARCHERY_RANGE = 1415.
>
> Actor areas that are taken: 87 (GOLD), 89 (STONE), 2 (SPAWN_MONASTERY).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 673:
```rms
create_object DEER {
    number_of_groups 9320
    set_gaia_object_only
  min_distance_group_placement 1
  number_of_objects 1
  min_distance_to_players 40
  set_circular_placement
  temp_min_distance_group_placement 15
  place_on_forest_zone
}
```

---

### 162

> **They ask:** I have a small map that works. How do I make a large one out of it without breaking it?

**Vitruvius:** One thing at a time, and the map stays whole after every step.

1. Say what the map still lacks: relics, hills, another game mode.
2. Add that one piece, in the section where it belongs.
3. Make the map ten times and look at it.
4. Keep a copy before the next step.

If something breaks, it was the last thing you added. Whoever adds ten things at once must search ten places.

---

### 163

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The ground looks painted with one brush. Mix it. I think of this: grass, 99 percent in 999 clumps; leaves, 99 percent in 999 clumps.
>
> The script has 17,645 characters in 879 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-64 <LAND_GENERATION>: 3 blocks, 0 `if`
> 65-73 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 74-191 <TERRAIN_GENERATION>: 16 blocks, 1 `if`
>   75-79 create_terrain BAMBOO
>   81-86 create_terrain LEAVES
>   88-93 create_terrain BAMBOO
>   95-99 create_terrain GRASS
>   101-106 create_terrain GRASS2
>   108-113 create_terrain GRASS3
>   115-120 create_terrain BAMBOO
>   122-127 create_terrain LEAVES
>   129-134 create_terrain GRASS2
>   136-140 create_terrain BAMBOO
>   143-150 create_terrain PALM_DESERT
>   152-157 create_terrain SNOW
>   159-164 create_terrain GRASS
>   166-171 create_terrain BAMBOO
>   173-177 create_terrain GRASS3
>   179-184 create_terrain GRASS2
>   184 #define STANDARD_RESOURCES
>   185-187 if TINY_MAP / SMALL_MAP
>   188 #define TEAM_RANDOM
> 192-870 <OBJECTS_GENERATION>: 21 blocks, 29 `if`
> 871-879 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: PALM__, BAMBOO__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

After line 141:
```rms
create_terrain GRASS {
  base_terrain GRASS2
  land_percent 99
  number_of_clumps 999
}

create_terrain ICE {
  base_terrain GRASS3
  land_percent 99
  number_of_clumps 999
if TINY_MAP
    spacing_to_other_terrain_types 10
elseif SMALL_MAP
    spacing_to_other_terrain_types 11
elseif MEDIUM_MAP
    spacing_to_other_terrain_types 13
elseif LARGE_MAP
    spacing_to_other_terrain_types 15
else
    spacing_to_other_terrain_types 18
endif

}

create_terrain LEAVES {
  base_terrain ICE
  land_percent 99
  number_of_clumps 999
  spacing_to_other_terrain_types 3
}
```

---

### 164

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make the map fit for Regicide too.
>
> The script has 46,250 characters in 1,723 lines. What stands where:
> 1-637 before the first section: 0 blocks, 37 `if`
> 638-675 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 676-769 <LAND_GENERATION>: 1 blocks, 5 `if`
> 770-811 <ELEVATION_GENERATION>: 1 blocks, 1 `if`
> 812-1003 <TERRAIN_GENERATION>: 18 blocks, 1 `if`
> 1004-1107 <CONNECTION_GENERATION>: 4 blocks, 1 `if`
> 1108-1723 <OBJECTS_GENERATION>: 34 blocks, 3 `if`
>   1111 #const REED_TREE 1350
>   1112-1130 if DE_AVAILABLE / else: REED_TREE, ROCK
>   1133-1137 create_object TOWN_CENTER for every player
>   1139-1145 create_object VILLAGER for every player
>   1147-1153 create_object SCOUT for every player
>   1156 #const OUTLAW 158
>   1157 #const MASKING_UNIT 127
>   1159-1184 if SPECIAL_CENTER: MAP_REVEALER, OUTLAW, MASKING_UNIT
>   1187-1213 create_object RELIC
>   1216-1228 create_object BERRY_TYPE for every player
>   1231-1243 create_object GOLD for every player
>   1246-1264 create_object GOLD for every player
>   1267-1285 create_object GOLD for every player
>   1288-1300 create_object STONE for every player
>   1303-1321 create_object STONE for every player
>   1323 if DEATH_MATCH
>   1324 elseif DEFEND_WONDER
>   1325 else
>     1326-1337 create_object SHEEP_TYPE for every player
>     1338-1365 create_object SHEEP_TYPE for every player
>     1367-1396 create_object DEER_TYPE for every player
>     1398-1406 create_object BOAR_TYPE for every player
>     1407-1415 create_object BOAR_TYPE for every player
>     1417-1436 create_object PREDATOR_TYPE for every player
>     1439-1448 create_object STRAGGLER_A for every player
>     1449-1458 create_object STRAGGLER_B for every player
>   1459 endif of DEATH_MATCH
>   1463-1473 create_object GOLD
>   1475-1485 create_object STONE
>   1487-1497 create_object GOLD
>   1499-1509 create_object STONE
>   1511-1521 create_object GOLD
>   1523-1533 create_object STONE
>   1539-1556 create_object GOLD
>   1559-1576 create_object STONE
>   1579-1592 create_object BERRY_TYPE
>   1595-1605 create_object STRAGGLER_A
>   1606-1616 create_object STRAGGLER_B
>   1617-1627 create_object STRAGGLER_C
>   1630-1690 if DEATH_MATCH / DEFEND_WONDER / else: PREDATOR_TYPE, DEER_TYPE, SHEEP_TYPE
>   1695-1701 create_object SHORE_FISH_TYPE
>   1703-1709 create_object FISH_TYPE
>   1710-1716 create_object SECONDARY_FISH_TYPE
>   1719-1723 create_object BIRD_TYPE
>
> Names that exist: MASKING_UNIT = 127, OUTLAW = 158, REED_TREE = 1350, BEACH_ICY = 37, ROAD_KOTH = 40, SPECIAL_CENTER, ISLAND_27, ISLAND_26, ISLAND_25, SHORE_FISH_TYPE = 69, SECONDARY_FISH_TYPE = 455, FISH_TYPE = 458, BIRD_TYPE = 816, PREDATOR_TYPE = 126, DEER_TYPE = 65, BOAR_TYPE = 48.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** All of it stands in `if REGICIDE`, so every other game stays as it was. `set_place_for_every_player` gives the same to each player.

After line 1154:
```rms
if REGICIDE
  create_object KING {
    set_place_for_every_player
    min_distance_to_players 6
    set_circular_placement
    find_closest
    min_distance_group_placement 1
  }
  create_object VILLAGER {
    number_of_objects 7
    set_place_for_every_player
    min_distance_to_players 6
    max_distance_to_players 8
    set_circular_placement
  }
  create_object CASTLE {
    set_place_for_every_player
    min_distance_to_players 7
    max_distance_to_players 10
    set_circular_placement
    min_distance_group_placement 2
  }
endif
```

---

### 165

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make this fit for every map size.
>
> The script has 79,913 characters in 2,118 lines. What stands where:
> 1-273 before the first section: 0 blocks, 1 `if`
>   12 #const MAPSCALE_MODIFIER 1
>   14 #include_drs includes/scaling.inc
>   21 #define COLLAPSE
>   25-31 dice: AFROTROPICAL_TROPICAL, NEOTROPICAL_TROPICAL, INDOMALAYAN_TROPICAL, PALAEARCTIC_ASIA_TEMPERATE, PALAEARCTIC_EUROPE_TEMPERATE
>   41 #define NOMAD_TREATY
>   46 #define OVERWRITES
>   47-48 if OVERWRITES
>   50 #define MAP_CONSTANTS
>   51 if MAP_CONSTANTS
>     52 if AFROTROPICAL_TROPICAL
>       53 #const STRAGGLER_SPAWN 1051
>       54 #const STRAGGLER_NEUTRAL 1052
>       56 #const BEACH_TERRAIN 2
>       58 #const SPAWN_TERRAIN 42
>       59 #const SPAWN_BLEND 76
>       60 #const SPAWN_FADE 6
>       62 #const BASE_FOREST 49
>       63 #const BASE_EDGE 6
>       64 #const BASE_TERRAIN 41
>       65 #const BASE_BLEND_A 7
>       66 #const BASE_BLEND_B 29
>       67 #const BASE_BLEND_C 31
>       68 #const BASE_BLEND_D 6
>       70 #const MIDDLE_FOREST 48
>       71 #const MIDDLE_EDGE 6
>       72 #const MIDDLE_TERRAIN 76
>       73 #const MIDDLE_BLEND_A 102
>       74 #const MIDDLE_BLEND_B 41
>       75 #const MIDDLE_BLEND_C 6
>       76 #const MIDDLE_BLEND_D 6
>       77 #const MIDDLE_BLEND_E 3
>       78 #const MIDDLE_BLEND_F 6
>       79 #const MIDDLE_BLEND_G 3
>       81 #const CIRCLE_TERRAIN 48
>       82 #const CIRCLE_TERRAIN_VARIATION 48
>       83 #const CIRCLE_TERRAIN_EDGE 89
>       85 #const MARKET_TERRAIN 24
>       87 #const GOLD_SECONDARY_TERRAIN 76
>       88 #const GOLD_TERTIARY_TERRAIN 41
>       89 #const GOLD_ADDITIONAL_TERRAIN 41
>       90 #const STONE_SECONDARY_TERRAIN 76
>       91 #const STONE_ADDITIONAL_TERRAIN 41
>       92 #const PREDATOR_TERRAIN 41
>       93 #const STRAGGLER_TERRAIN 41
>       94 #const RELIC_TERRAIN 41
>   ... more ...
> 274-290 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 291-466 <LAND_GENERATION>: 130 blocks, 1 `if`
>   292 base_terrain BASE_TERRAIN
>   294 #const CIRCLE_TILES 36
>   295 #const CIRCLE_BASE 2
>   297 #const CIRCLE_CLUMPING 15
>   298 #const CIRCLE_AVOIDANCE 0
>   299 #const CIRCLE_ELEVATION 0
>   300 #const CIRCLE_IDENTIFICATION 500
>   302 if COLLAPSE
>     303 create_land
>     304 create_land
>     305 create_land
>     306 create_land
>     307 create_land
>     308 create_land
>     309 create_land
>     310 create_land
>     311 create_land
>     312 create_land
>     313 create_land
>     314 create_land
>     315 create_land
>     316 create_land
>     317 create_land
>     318 create_land
>     319 create_land
>     320 create_land
>     321 create_land
>     322 create_land
>     323 create_land
>     324 create_land
>     325 create_land
>     326 create_land
>     327 create_land
>     328 create_land
>     329 create_land
>     330 create_land
>     331 create_land
>     332 create_land
>     333 create_land
>     334 create_land
>     335 create_land
>     336 create_land
>     337 create_land
>     338 create_land
>     339 create_land
>   ... more ...
> 467-503 <ELEVATION_GENERATION>: 3 blocks, 0 `if`
> 504-507 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 508-1443 <TERRAIN_GENERATION>: 108 blocks, 0 `if`
> 1444-2118 <OBJECTS_GENERATION>: 16 blocks, 13 `if`
>   1445 if TERRAIN_DEBUGGING
>   1446 else
>     1447 #define PRELIMINARIES
>     1448-1481 if PRELIMINARIES: PLACEHOLDER_GENERIC
>     1483 #include_drs includes/town_centres.inc
>     1484 #include_drs includes/villagers.inc
>     1485 #include_drs includes/scouts.inc
>     1487 #define WALL_ENABLE
>     1488 #const WALL_RADIUS 16
>     1490-1498 create_object PLACEMENT_BLOCKER for every player
>     1500-1509 create_object PLACEMENT_BLOCKER for every player
>     1511 #include_drs includes/walls.inc
>     1512 #include_drs includes/defend_wonder.inc
>     1514 #define REGICIDE_BACKWARD
>     1516 #include_drs includes/regicide.inc
>     1517 #include_drs includes/capture_relic.inc
>     1519 if NOMAD_START
>     1520 else
>       1521 #include_drs includes/stragglers.inc
>       1523 #const FORAGE_BUSH_PRIMARY_DISTANCE 10
>       1524 #define FORAGE_BUSH_PRIMARY
>       1526 #const GOLD_PRIMARY_DISTANCE 10
>       1527 #define GOLD_PRIMARY
>       1529 #const GOLD_SECONDARY_DISTANCE 20
>       1530 #define GOLD_SECONDARY
>       1532 #const GOLD_TERTIARY_DISTANCE 26
>       1533 #define GOLD_TERTIARY
>       1535 #const GOLD_ADDITIONAL_FOREST_DISTANCE 4
>       1536 #define GOLD_ADDITIONAL
>       1538 #const STONE_PRIMARY_DISTANCE 10
>       1539 #define STONE_PRIMARY
>       1541 #const STONE_SECONDARY_DISTANCE 20
>       1542 #define STONE_SECONDARY
>       1544 #const STONE_ADDITIONAL_FOREST_DISTANCE 4
>       1545 #define STONE_ADDITIONAL
>       1547 #include_drs includes/starting_resources.inc
>       1549-1601 if DEATH_MATCH / INFINITE_RESOURCES / else
>     1602 endif of NOMAD_START
>     1604 if INFINITE_RESOURCES
>     1605 else
>       1606-1676 create_object FORAGE_BUSH
>       1678-1686 create_object PLACEHOLDER_GENERIC
>       1688-1760 create_object HUNTABLE_B
>     1761 endif of INFINITE_RESOURCES
>     1763-1767 if DEATH_MATCH / else
>   ... more ...
>
> Names that exist: CIRCLE_BASE = 2, CIRCLE_TILES = 36, MIDDLE_TERRAIN = 76, MAPSCALE_MODIFIER = 1, AESTHETICS, LIMITED_LUMBER_CAMPS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_TYPE_UNRESTRICTED, STRAGGLER_GROUPS = 16, LUREABLE_SPACING = 12, LUREABLE_DISTANCE = 12, HUNTABLE_SMALL_CAA_A = 7000, HUNTABLE_CAA_A = 7000, HUNTABLE_SMALL_DISTANCE = 12, HUNTABLE_SMALL_GROUPS = 1.
>
> Actor areas that are taken: 7000 (PLACEHOLDER_GENERIC), 7001 (PLACEHOLDER_GENERIC), 1000 (FORAGE_BUSH), 11000 (PLACEHOLDER_GENERIC), 1045 (HUNTABLE_B), 1500 (RELIC), 8000 (PAGODA_B), 8001 (RUGS), 8002 (BARRELS), 8004 (PLANT_WEEDS), 8003 (ROCK), 0 (STUMP).
>
> Lines 12 to 12:
> ```rms
> #const MAPSCALE_MODIFIER 1
> ```
>
> Lines 294 to 295:
> ```rms
> #const CIRCLE_TILES 36
>     #const CIRCLE_BASE 2
> ```
>
> Lines 1784 to 1816:
> ```rms
> create_object RELIC
>     {
>         number_of_objects 4
>
>       min_distance_to_players 32
>       temp_min_distance_group_placement 16
>       terrain_to_place_on MIDDLE_TERRAIN
>
>       min_distance_group_placement 1
>       max_distance_to_other_zones 2
>       avoid_forest_zone 2
>       avoid_cliff_zone 2
>       min_distance_to_map_edge 4
>
>       actor_area 1500
>       actor_area_radius 1
>
>       avoid_actor_area 10102 /* Minimum Primary Forage Bush Distance */
>       avoid_actor_area 10112 /* Minimum Secondary Forage Bush Distance */
>       avoid_actor_area 10122 /* Minimum Tertiary Forage Bush Distance */
>       avoid_actor_area 10202 /* Minimum Primary Gold Distance */
>       avoid_actor_area 10212 /* Minimum Secondary Gold Distance */
>       avoid_actor_area 10222 /* Minimum Tertiary Gold Distance */
>       avoid_actor_area 10302 /* Minimum Primary Stone Distance */
>       avoid_actor_area 10312 /* Minimum Secondary Stone Distance */
>       avoid_actor_area 10322 /* Minimum Tertiary Stone Distance */
>
>       avoid_actor_area RELIC_CAA_A
>       avoid_actor_area RELIC_CAA_B
>       avoid_actor_area RELIC_CAA_C
>       avoid_actor_area RELIC_CAA_D
>       avoid_actor_area RELIC_CAA_E
>     }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes. `temp_min_distance_group_placement` keeps the groups of one block apart.

Instead of lines 12 to 12:
```rms
if MAPSIZE_MASSIVE
  #const MAPSCALE_MODIFIER 0.9592 /* 265 */
elseif MAPSIZE_ENORMOUS
  #const MAPSCALE_MODIFIER 0.908 /* 272 */
elseif MAPSIZE_COLOSSAL
  #const MAPSCALE_MODIFIER 0.8793 /* 281 */
elseif MAPSIZE_INCREDIBLE
  #const MAPSCALE_MODIFIER 0.8139 /* 293 */
elseif MAPSIZE_MONSTROUS
  #const MAPSCALE_MODIFIER 0.7555 /* 302 */
elseif MAPSIZE_LUDICROUS
  #const MAPSCALE_MODIFIER 0.6667 /* 320 */
else
  #const MAPSCALE_MODIFIER 1
endif
```

Instead of lines 294 to 295:
```rms
  if MAPSIZE_MINI
    #const CIRCLE_TILES 18
    #const CIRCLE_BASE 1
  elseif MAPSIZE_TINY
    #const CIRCLE_TILES 36
    #const CIRCLE_BASE 2
  elseif MAPSIZE_SMALL
    #const CIRCLE_TILES 36
    #const CIRCLE_BASE 2
  elseif MAPSIZE_MEDIUM
    #const CIRCLE_TILES 36
    #const CIRCLE_BASE 2
  elseif MAPSIZE_NORMAL
    #const CIRCLE_TILES 70
    #const CIRCLE_BASE 3
  elseif MAPSIZE_LARGE
    #const CIRCLE_TILES 70
    #const CIRCLE_BASE 3
  elseif MAPSIZE_HUGE
    #const CIRCLE_TILES 70
    #const CIRCLE_BASE 3
  elseif MAPSIZE_GIANT
    #const CIRCLE_TILES 104
    #const CIRCLE_BASE 4
  elseif MAPSIZE_MASSIVE
    #const CIRCLE_TILES 104
    #const CIRCLE_BASE 4
  elseif MAPSIZE_ENORMOUS
    #const CIRCLE_TILES 104
    #const CIRCLE_BASE 4
  elseif MAPSIZE_COLOSSAL
    #const CIRCLE_TILES 104
    #const CIRCLE_BASE 4
  elseif MAPSIZE_INCREDIBLE
    #const CIRCLE_TILES 142
    #const CIRCLE_BASE 5
  elseif MAPSIZE_MONSTROUS
    #const CIRCLE_TILES 196
    #const CIRCLE_BASE 6
  elseif MAPSIZE_LUDICROUS
    #const CIRCLE_TILES 278
    #const CIRCLE_BASE 7
  endif
```

Instead of lines 1784 to 1816:
```rms
    create_object RELIC
    {
      if MAPSIZE_MINI
        number_of_objects 2
      elseif MAPSIZE_TINY
        number_of_objects 3
      elseif MAPSIZE_SMALL
        number_of_objects 4
      elseif MAPSIZE_MEDIUM
        number_of_objects 4
      elseif MAPSIZE_NORMAL
        number_of_objects 5
      elseif MAPSIZE_LARGE
        number_of_objects 6
      elseif MAPSIZE_HUGE
        number_of_objects 6
      elseif MAPSIZE_GIANT
        number_of_objects 6
      elseif MAPSIZE_MASSIVE
        number_of_objects 7
      elseif MAPSIZE_ENORMOUS
        number_of_objects 8
      elseif MAPSIZE_COLOSSAL
        number_of_objects 8
      elseif MAPSIZE_INCREDIBLE
        number_of_objects 9
      elseif MAPSIZE_MONSTROUS
        number_of_objects 10
      elseif MAPSIZE_LUDICROUS
        number_of_objects 12
      endif

      min_distance_to_players 32
      temp_min_distance_group_placement 16
      terrain_to_place_on MIDDLE_TERRAIN

      min_distance_group_placement 1
      max_distance_to_other_zones 2
      avoid_forest_zone 2
      avoid_cliff_zone 2
      min_distance_to_map_edge 4

      actor_area 1500
      actor_area_radius 1

      avoid_actor_area 10102 /* Minimum Primary Forage Bush Distance */
      avoid_actor_area 10112 /* Minimum Secondary Forage Bush Distance */
      avoid_actor_area 10122 /* Minimum Tertiary Forage Bush Distance */
      avoid_actor_area 10202 /* Minimum Primary Gold Distance */
      avoid_actor_area 10212 /* Minimum Secondary Gold Distance */
      avoid_actor_area 10222 /* Minimum Tertiary Gold Distance */
      avoid_actor_area 10302 /* Minimum Primary Stone Distance */
      avoid_actor_area 10312 /* Minimum Secondary Stone Distance */
      avoid_actor_area 10322 /* Minimum Tertiary Stone Distance */

      avoid_actor_area RELIC_CAA_A
      avoid_actor_area RELIC_CAA_B
      avoid_actor_area RELIC_CAA_C
      avoid_actor_area RELIC_CAA_D
      avoid_actor_area RELIC_CAA_E
    }
```

---

[Next page](grow_v1_09.md)
