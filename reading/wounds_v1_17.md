# Bug and cure: real maps, broken and mended, page 17 of 35

### 469

> **They ask:** Short answer: which line, and what should it be?
>
> ```rms
> <OBJECTS_GENERATION>
> /* near forage */
> create_object DLC_ORANGEBUSH {
>   number_of_objects 6
>   group_placement_adius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 5
>   max_distance_to_players 12
>   set_circular_placement
>   min_distance_group_placement 4
>   max_distance_to_other_zones 3
>   avoid_forest_zone 3
>   actor_area 2000
>   actor_area_radius 10
> }
>
> /* near gold */
> create_object GOLD {
>   number_of_objects 5
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 5
>   max_distance_to_players 12
>   set_circular_placement
>   min_distance_group_placement 4
>   max_distance_to_other_zones 3
>   avoid_forest_zone 3
>   avoid_actor_area 2000
>   actor_area 2001
>   actor_area_radius 10
> }
>
> /* near stone */
> create_object STONE {
>   number_of_objects 4
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 7
>   max_distance_to_players 14
>   set_circular_placement
>   min_distance_group_placement 4
>   max_distance_to_other_zones 3
>   avoid_forest_zone 3
>   avoid_actor_area 2000
>   avoid_actor_area 2001
>   actor_area 2002
>   actor_area_radius 10
> }
>
> create_object DLC_ORANGEBUSH {
>     number_of_groups 9320
>   number_of_objects 6
>     group_placement_radius 2
>     set_tight_grouping
>     set_gaia_object_only
>   min_distance_group_placement 4
>   temp_min_distance_group_placement 28
>   avoid_forest_zone 2
>   max_distance_to_other_zones 2
>   avoid_actor_area 2000
>   avoid_actor_area 2001
>   avoid_actor_area 2002
>   min_distance_to_players 20
>   set_circular_placement
> }
> ```

**Vitruvius:** Wrong:

```rms
group_placement_adius 2
```

Right:

```rms
group_placement_radius 2
```

In `create_object DLC_ORANGEBUSH` the word `group_placement_adius` is misspelt. It should be `group_placement_radius`. There is no error message for this, so the line simply does nothing.

---

### 470

> **They ask:** My editor marks a bracket in red, but I do not see why.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain SPAWN_FADE
>   {
>     base_terrain SPAWN_TERRAIN
>     number_of_tiles (24 * PLAYER_COUNT)
>     number_of_clumps (12 * PLAYER_COUNT)
>     terrain_mask 1
>   }
>
>   create_terrain SPAWN_TERRAIN
>   {
>     base_terrain PLACEHOLDER_TERRAIN_A
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>     base_terrain SPAWN_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 6
>   }
>
>   create_terrain SPAWN_FADE
>   {
>     base_terrain SPAWN_TERRAIN
>     number_of_tiles (8 * PLAYER_COUNT)
>     number_of_clumps (4 * PLAYER_COUNT)
>     terrain_mask 1
>   }
>
>   create_terrain SPAWN_FADE
>   {
>     base_terrain SPAWN_TERRAIN
>     number_of_tiles (40 * PLAYER_COUNT)
>     number_of_clumps (20 * PLAYER_COUNT)
>     terrain_mask 1
>   }
> }
> ```

**Vitruvius:** Count the braces at `create_terrain SPAWN_FADE`: one is opened and two are closed.

Put this in its place:

```rms
create_terrain SPAWN_FADE
{
  base_terrain SPAWN_TERRAIN
  number_of_tiles (40 * PLAYER_COUNT)
  number_of_clumps (20 * PLAYER_COUNT)
  terrain_mask 1
}
```

I have read it, not played it: generate it once and look. I take for granted that `SPAWN_FADE`, `SPAWN_TERRAIN` are defined in a part you did not send.

---

### 471

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <CONNECTION_GENERATION>
> /* middle path */
> create_connect_all_players_land {
> replace_terrain SHALLOW DLC_WETBEACH
> replace_terrain DIRT3 DIRT2
> replace_terrain PINE_FOREST DIRT3
> replace_terrain OAK_BUSH_FOREST DIR3
>
> terrain_cost GRAVEL 0
> terrain_cost WET_GRAVEL 0
> terrain_cost GRASS2 0
> terrain_cost DLC_DRYGRASS 0
> terrain_cost PINE_FOREST 500
> terrain_cost OAK_BUSH_FOREST 500
> terrain_cost DLC_ROCK 0
> terrain_cost GRASS 0
> terrain_cost DIRT3 5
> terrain_cost SHALLOW 5
>
> terrain_size SHALLOW 1 0
> terrain_size DIRT2 0 1
> }
>
> /* make sure the corners don't have trapped resources */
> create_connect_all_lands {
> replace_terrain PINE_FOREST DIRT3
> replace_terrain OAK_BUSH_FOREST DIRT3
>
> terrain_cost GRAVEL 0
> terrain_cost WET_GRAVEL 0
> terrain_cost GRASS2 0
> terrain_cost DLC_DRYGRASS 0
> terrain_cost DLC_WATER5 0
> terrain_cost ICE 0
> terrain_cost SHALLOW 0
> terrain_cost PINE_FOREST 500
> terrain_cost OAK_BUSH_FOREST 500
>
> }
>
> /* put pine trees on these leaves later
> create_connect_all_lands {
> replace_terrain GRASS LEAVES
> }
> terrain_size GRASS2 999 0
>
> /* custom beaches */
> create_connect_all_lands {
> replace_terrain BEACH DLC_BEACH4
> terrain_size BEACH 999 0
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `DIR3` is a slip for `DIRT3`. Names must be right to the last letter, and the game gives no warning.

```rms
create_connect_all_players_land {
replace_terrain SHALLOW DLC_WETBEACH
replace_terrain DIRT3 DIRT2
replace_terrain PINE_FOREST DIRT3
replace_terrain OAK_BUSH_FOREST DIRT3

terrain_cost GRAVEL 0
terrain_cost WET_GRAVEL 0
terrain_cost GRASS2 0
terrain_cost DLC_DRYGRASS 0
terrain_cost PINE_FOREST 500
terrain_cost OAK_BUSH_FOREST 500
terrain_cost DLC_ROCK 0
terrain_cost GRASS 0
terrain_cost DIRT3 5
terrain_cost SHALLOW 5

terrain_size SHALLOW 1 0
terrain_size DIRT2 0 1
}
```

**2.** This remark is never closed. To the game everything after `/*` is remark until its own `*/` comes, so the script after it is not read.

```rms
/* put pine trees on these leaves later */
```

**3.** The block of `create_connect_all_lands` is closed one line too early, and `terrain_size GRASS2 999 0` is left outside. A setting counts only between the braces.

```rms
create_connect_all_lands {
replace_terrain GRASS LEAVES
terrain_size GRASS2 999 0
}
```

Everything else may stay as it is. Generate the map and see. I take for granted that `OAK_BUSH_FOREST`, `GRAVEL`, `WET_GRAVEL` are defined in a part you did not send.

---

### 472

> **They ask:** Sometimes this part is missing altogether.
>
> ```rms
> <LAND_GENERATION>
>
> base_terrain GRASS2
>
> start_random
> percent_chance 40
> #define LEFTRIGHT
> percent_chance 50
> #define TOPBOTTOM
> end_random
>
> if LEFTRIGHT
>
> create_land
> {
> terrain_type JUNGLE
> land_percent 100
> border_fuzziness 15
> clumping_factor 20
> top_border 91
> bottom_border 0
> }
>
> create_land
> {
> terrain_type JUNGLE
> land_percent 100
> border_fuzziness 15
> clumping_factor 20
> top_border 0
> bottom_border 91
> }
>
> create_land
> {
> terrain_type WATER
> land_percent 100
> border_fuzziness 15
> clumping_factor 20
> left_border 0
> right_border 90
> }
>
> create_land
> {
> terrain_type WATER
> land_percent 100
> border_fuzziness 15
> clumping_factor 20
> left_border 90
> right_border 0
> }
>
> elseif TOPBOTTOM
>
> create_land
> {
> terrain_type WATER
> land_percent 100
> border_fuzziness 15
> clumping_factor 20
> top_border 90
> bottom_border 0
> }
>
> create_land
> {
> terrain_type WATER
> land_percent 100
> border_fuzziness 15
> clumping_factor 20
> top_border 0
> bottom_border 90
> }
>
> create_land
> {
> terrain_type JUNGLE
> land_percent 100
> border_fuzziness 15
> clumping_factor 20
> left_border 0
> right_border 91
> }
>
> create_land
> {
> terrain_type JUNGLE
> land_percent 100
> border_fuzziness 15
> clumping_factor 20
> left_border 91
> right_border 0
> }
>
> endif
> ```

**Vitruvius:** The chances add up to only 90. In the rest of the games none of them is drawn. Together they should make 100, so I raised the first of them.

Put this in its place:

```rms
start_random
percent_chance 50
#define LEFTRIGHT
percent_chance 50
#define TOPBOTTOM
end_random
```

I have read it, not played it: generate it once and look.

---

### 473

> **They ask:** Check the braces and the spelling for me.
>
> ```rms
> <OBJECTS_GENERATION>
> /* =================================================================================================== */
>
> /* candy for the eyes */
>
> /* place shipwrecks on the tiny bits of beach that are still left over */
> create_object SHIPWRECK
> {
>   number_of_objects 9320
>   temp_min_distance_group_placement 30
>   min_distance_group_placement  1
>   terrain_to_place_on BEACH
> }
> create_object SHIPWRECK2
> {
>   number_of_objects 9320
>   temp_min_distance_group_placement 30
>   min_distance_group_placement  1
>   terrain_to_place_on BEACH
> }
>
> /* and a bit of ice */
> #const ICE_PATCH 728
> create_object ICE_PATCH
> {
>   number_of_objects 9320
>   temp_min_distance_group_placement 6
>   terrain_to_place_on GRASS_SNOW
> }
>
> /* fish */
> create_object MARLIN1
> {
>   number_of_objects 500
>   set_scaling_to_map_size
>   set_gaia_object_only
>   terrain_to_place_on DEEP_WATER
>   min_distance_group_placement 5
>   temp_min_distance_group_placement 15
> }
> create_object MARLIN2
> {
>   number_of_objects 500
>   set_scaling_to_map_size
>   set_gaia_object_only
>   terrain_to_place_on DEEP_WATER
>   min_distance_group_placement 5
>   temp_min_distance_group_placement 15
> }
> create_object SALMON
> {
>   number_of_objects 9320
>   terrain_to_place_on WATER
>   set_scaling_to_map_size
>   set_gaia_object_only
>   min_distance_group_placement 4
>   temp_min_distance_group_placement 10
> }
> create_object SHORE_FISH
> {
>   number_of_objects 9320
>   set_scaling_to_map_size
>   set_gaia_object_only
>   temp_min_distance_group_placement 8
> }
>
> /* birds */
> create_object HAWK
> {
>   number_of_objects 4
>   set_scaling_to_map_size
> }
>
> ´
> ```

**Vitruvius:** Nothing is broken here: every one of the 8 blocks is closed, and every command is spelled rightly and stands where it belongs. Leave it as it is. If something looks odd in the game, tell me what you see and show me the rest.

---

### 474

> **They ask:** check this please
>
> ```rms
> <OBJECTS_GENERATION>
> /* personal straggler trees */
> create_object DLC_DEADTREE {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 4
>   set_circular_placement
>   find_closest
> }
>
> create_object DLC_DEADTREE {
>   if EW_DARK  number_of_objects 2
>   else  number_of_objects 3
>   endif
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 8
>   max_distance_to_players 10
>   set_circular_placement
> }
>
> create_object RELIC {
>   max_distance_to_other_zones 2
>   avoid_forest_zone 2
>   min_distance_to_players 25
>   set_circular_placement
>   min_distance_group_placement 1
>   if TINY_MAP
>     number_of_objects 5
>     temp_min_distance_group_placement 37
>   elseif SMALL_MAP
>     number_of_objects 5
>     temp_min_distance_group_placement 38
>   elseif MEDIUM_MAP
>     number_of_objects 5
>     temp_min_distance_group_placement 38
>   elseif LARGE_MAP
>     number_of_objects 7
>     temp_min_distance_group_placement 48
>   elseif HUGE_MAP
>     number_of_objects 8
>     temp_min_distance_group_placement 52
>   else
>     number_of_objects 999
>     temp_min_distance_group_placement 52
>   endif
>   avoid_actor_area 7016
> }
>
> create_object DEER {
>   number_of_objects 2
>   number_of_groups 6
>   group_placement_radius 3
>   set_loose_grouping
>   temp_min_distance_group_placement 15
>   set_gaia_object_only
>   set_scaling_to_player_number
>   avoid_forest_zone 2
>   terrain_to_place_on GRASS
> }
>
> create_object ONGRID_PLACEHOLDER {
>   second_object STONE
>   number_of_objects 2
>   number_of_groups 10
>   set_tight_grouping
>   set_scaling_to_player_number
>   temp_min_distance_group_placement 12
>   min_distance_group_placement 2
>   set_gaia_object_only
>   terrain_to_place_on DLC_ROCK
>   avoid_actor_area 8016
>   avoid_actor_area 1234
> }
> ```

**Vitruvius:** `DLC_DEADTREE` must lie at least 6 tiles from the players and at most 4. No tile does both, so none is placed. The two numbers have changed places.

So it should stand:

```rms
create_object DLC_DEADTREE {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 6
  set_circular_placement
  find_closest
}
```

The rest of the piece is sound. The game has the last word. I take for granted that `ONGRID_PLACEHOLDER` is defined in a part you did not send.

---

### 475

> **They ask:** Just show me the faulty line and its cure.
>
> ```rms
> <LAND_GENERATION>
> base_terrain GRASS
> create_player_lands
> {
>   terrain_type GRASS
>   land_percent 3
>   base_size 12
> }
> create_land
> {
>   terrain_type SHALLOW
>   land_percent 100
>   top_border 25
>   bottom_border 25
>   right_border 25
>   left_border 25
>   zone 1
> }
>
> <ELEVATION_GENERATION>
> create_elevation 2
> {
>   base_terrain GRASS
>   number_of_tiles 1250
>   number_of_clumps 24
>   set_scale_by_groups
> }
>
> <TERRAIN_GENERATION>
> create_terrain WATER
> {
>   base_terrain SHALLOW
>   land_percent 100
>   if TINY_MAP
>     spacing_to_other_terrain_types 10
>   elseif SMALL_MAP
>     spacing_to_other_terrain_types 15
>   elseif MEDIUM_MAP
>     spacing_to_other_terrain_types 20
>   elseif LARGE_MAP
>     spacing_to_other_terrain_types 25
>   elseif HUGE_MAP
>     spacing_to_other_terrain_types 30
>   elseif GIGANTIC_MAP
>     spacing_to_other_terrain_types 35
>   endif
> }
> create_terrain GRASS2
> {
>   base_terrain SHALLOW
>   land_percent 100
>   number_of_clumps 10000
>   set_scale_by_groups
> }
> create_terrain MED_WATER
> {
>   base_terrain WATER
>   land_percent 100
>   spacing_to_other_terrain_types 5
> }
> create_terrain JUNGLE
> {
>   base_terrain GRASS
>   land_percent 5
>   number_of_clumps 8
>   set_scale_by_groups
>   set_avoid_player_start_areas
>   spacing_to_other_terrain_types 5
> }
> create_terrain JUNGLE
> {
>   base_terrain GRASS2
>   land_percent 8
>   number_of_clumps 150
>   set_scale_by_groups
> }
> create_terrain SHALLOW
> {
>   base_terrain GRASS
>   land_percent 5
>   number_of_clumps 8
>   set_scale_by_groups
>   set_avoid_player_start_areas
>   set_flat_terrain_only
>   height_limits 0 0
>   spacing_to_other_terrain_types 3
> }
> create_terrain GRASS3
> {
>   base_terrain GRASS
>   land_percent 5
>   number_of_clumps 12
>   set_scale_by_groups
> }
> create_terrain DIRT
> {
>   base_terrain GRASS
>   land_percent 5
>   number_of_clumps 12
>   set_scale_by_groups
> }
>
> <OBJECTS_GENERATION>
> create_object TOWN_CENTER
> {
>   set_place_for_every_player
>   min_distance_to_players 0
>   max_distance_to_players 0
> }
> create_object VILLAGER
> {
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 6
> }
> create_object SCOUT
> {
>   set_place_for_every_player
>   min_distance_to_players 7
>   max_distance_to_players 9
> }
> create_object GOLD /*primary */
> {
>     number_of_objects          7
>     group_placement_radius     3
>     set_tight_grouping
>     set_gaia_object_only
>     set_place_for_every_player
>     min_distance_to_players    12
>     max_distance_to_players    16
>     min_distance_group_placement  7
>   terrain_to_place_on GRASS
> }
> ```

**Vitruvius:** Wrong:

```rms
create_object GOLD /*primary */
```

Right:

```rms
create_object GOLD /* primary */
```

Between `/*` and the first word a space is missing. Without it this is no remark to the game.

---

### 476

> **They ask:** More than one thing is wrong here. Mend them.
>
> > *[Map of 3,318 characters, whole in the lesson itself.]*

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** There is no `DLCROCK`. The name is `DLC_ROCK`. The game does not complain of a name it does not know, so you only see it on the map.

```rms
create_land { number_of_tiles 0 base_size 2 land_position 61 26 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
```

**2.** `base_size` stands there without its number. It needs one. Which you had, I cannot see; I wrote 2, so change it if you meant another.

```rms
create_land { number_of_tiles 0 base_size 2 land_position 69 31 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
```

I found nothing else wrong in what you sent.

---

### 477

> **They ask:** This is out of a real map, and I spoiled it. Find out how.
>
> ```rms
> <OBJECTS_GENERATION>
> /* neutral gold */
> create_object GOLD {
>   terrain_to_place_on DLC_DRYGRASS
>   if TINY_MAP
>     number_of_groups 2
>     number_of_objects 3
>     temp_min_distance_group_placement 52
>   else if SMALL_MAP
>     number_of_groups 3
>     number_of_objects 3
>     temp_min_distance_group_placement 56
>   elseif MEDIUM_MAP
>     number_of_groups 9999
>     number_of_objects 4
>     temp_min_distance_group_placement 56
>   elseif LARGE_MAP
>     number_of_groups 9999
>     number_of_objects 4
>     temp_min_distance_group_placement 56
>   else
>     number_of_groups 9999
>     number_of_objects 4
>     temp_min_distance_group_placement 64
>   endif
>     group_placement_radius 2
>     set_tight_grouping
>     set_gaia_object_only
>   min_distance_group_placement 4
>   min_distance_to_players 36
>   set_circular_placement
>   avoid_forest_zone 3
> }
>
> /* neutral stone */
> create_object STONE {
>   terrain_to_place_on DLC_DRYGRASS
>   if TINY_MAP    number_of_objects 2
>   elseif SMALL_MAP  number_of_objects 2
>   elseif MEDIUM_MAP
>     number_of_groups 9999
>     number_of_objects 3
>     temp_min_distance_group_placement 56
>   elseif LARGE_MAP
>     number_of_groups 9999
>     number_of_objects 4
>     temp_min_distance_group_placement 56
>   elseif HUGE_MAP
>     number_of_groups 9999
>     number_of_objects 4
>     temp_min_distance_group_placement 60
>   else
>     number_of_groups 9999
>     number_of_objects 4
>     temp_min_distance_group_placement 64
>   endif
>     group_placement_radius 2
>     set_tight_grouping
>     set_gaia_object_only
>   min_distance_group_placement 4
>   min_distance_to_players 36
>   set_circular_placement
>   avoid_forest_zone 3
> }
> ```

**Vitruvius:** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

So it should stand:

```rms
create_object GOLD {
  terrain_to_place_on DLC_DRYGRASS
  if TINY_MAP
    number_of_groups 2
    number_of_objects 3
    temp_min_distance_group_placement 52
  elseif SMALL_MAP
    number_of_groups 3
    number_of_objects 3
    temp_min_distance_group_placement 56
  elseif MEDIUM_MAP
    number_of_groups 9999
    number_of_objects 4
    temp_min_distance_group_placement 56
  elseif LARGE_MAP
    number_of_groups 9999
    number_of_objects 4
    temp_min_distance_group_placement 56
  else
    number_of_groups 9999
    number_of_objects 4
    temp_min_distance_group_placement 64
  endif
    group_placement_radius 2
    set_tight_grouping
    set_gaia_object_only
  min_distance_group_placement 4
  min_distance_to_players 36
  set_circular_placement
  avoid_forest_zone 3
}
```

The rest is in order.

---

### 478

> **They ask:** The name I defined is not known further down.
>
> > *[Map of 4,514 characters, whole in the lesson itself.]*

**Vitruvius:** `#const` takes no `=`. Only spaces stand between the name and its number.

Mended:

```rms
#const CONFINED_INCREASE 1
```

I have read it, not played it: generate it once and look. I take for granted that `TREE_BAMBOO`, `TREE_JUNGLE`, `TREE_OAK_FOREST`, `OUTSIDE_TERRAIN`, `BEACH_TERRAIN` are defined in a part you did not send.

---

### 479

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> <TERRAIN_GENERATION>
> #include_drs F_WaterMasking.inc
>
> // PRIMARY FOREST
> create_terrain FOREST
> {
>   base_terrain                   GRASS
>   spacing_to_other_terrain_types 3
>   land_percent                   1
>   number_of_clumps               4
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> create_terrain FOREST
> {
>   base_terrain                   DIRT3
>   spacing_to_other_terrain_types 3
>   land_percent                   4
>   number_of_clumps               8
>   set_avoid_player_start_areas
>   set_scale_by_groups
>
> create_terrain DIRT3
> {
>   base_terrain                   GRASS
>   number_of_clumps               8
>   spacing_to_other_terrain_types 0
>   land_percent                   1
>   set_scale_by_size
>   terrain_msak 1
> }
>
> create_terrain ROAD
> {
>   base_terrain                   DIRT
>   number_of_clumps               100
>   spacing_to_other_terrain_types 2
>   land_percent                   100
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `//` begins no remark in a map script, though it does in many languages. The game reads these words as commands. Remarks stand between `/*` and `*/`.

```rms
/* PRIMARY FOREST */
```

**2.** A `}` has been lost at the end of `create_terrain FOREST`. Every `{` needs its partner, and here the next command begins while the block is still open.

```rms
create_terrain FOREST
{
  base_terrain                   DIRT3
  spacing_to_other_terrain_types 3
  land_percent                   4
  number_of_clumps               8
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

**3.** `terrain_msak` is no command; the name is `terrain_mask`. The game says nothing about it: it passes over the word, and the setting is lost.

```rms
create_terrain DIRT3
{
  base_terrain                   GRASS
  number_of_clumps               8
  spacing_to_other_terrain_types 0
  land_percent                   1
  set_scale_by_size
  terrain_mask 1
}
```

I found nothing else wrong in what you sent.

---

### 480

> **They ask:** Look at my numbers, please. Is one impossible?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DLC_DRYGRASS
> {
>   base_terrain                   GRASS
>   land_percent                   100
>   number_of_clumps               1000
> }
>
> create_terrain GRASS
> {
>   base_terrain                   DIRT2
>   land_percent                   100
>   number_of_clumps               1000
> }
>
> create_terrain GRASS
> {
>   base_terrain                   DIRT2
>   land_percent                   100
>   number_of_clumps               1000
> }
>
> create_terrain DIRT3
> {
>   base_terrain                   DESERT
>   land_percent                   100
>   number_of_clumps               1000
> }
>
> create_terrain DIRT3
> {
>   base_terrain                   DESERT
>   land_percent                   100
>   number_of_clumps               1000
> }
>
> create_terrain DIRT3
> {
>   base_terrain                   DESERT
>   land_percent                   100
>   number_of_clumps               1000
> }
>
> create_terrain DIRT3
> {
>   base_terrain                   DESERT
>   land_percent                   100
>   number_of_clumps               1000
> }
>
> create_terrain DLC_DRYGRASS
> {
>   base_terrain                   LEAVES
>   land_percent                   100
>   number_of_clumps               1000
> }
>
> create_terrain DLC_DRYGRASS
> {
>   base_terrain                   LEAVES
>   land_percent                   1000
>   number_of_clumps               1000
> }
>
> create_terrain DLC_FORESTAUTUMN
> {
>   base_terrain                   DLC_DRYGRASS
>   land_percent                   10
>   number_of_clumps               60
> spacing_to_other_terrain_types 3
> set_avoid_player_start_areas
> }
>
> create_terrain DLC_FORESTDEAD
> {
>   base_terrain                   GRASS
>   land_percent                   2
>   number_of_clumps               30
> spacing_to_other_terrain_types 3
> set_avoid_player_start_areas
> }
>
> /*
>
> create_terrain SNOW
> {
>   base_terrain                   DIRT3
>   land_percent                   1
>   number_of_clumps               2
> terrain_mask 1
> }
>
> create_terrain SNOW
> {
>   base_terrain                   DIRT3
>   land_percent                   1
>   number_of_clumps               2
> terrain_mask 1
> }
>
> create_terrain SNOW
> {
>   base_terrain                   DIRT3
>   land_percent                   1
>   number_of_clumps               2
> terrain_mask 1
> }
>
> create_terrain SNOW
> {
>   base_terrain                   DIRT3
>   land_percent                   1
>   number_of_clumps               2
> terrain_mask 1
> }
> */
>
> create_terrain SNOW
> {
>   base_terrain                   GRASS
>   land_percent                   4
>   number_of_clumps               94
> terrain_mask 2
> }
> ```

**Vitruvius:** `land_percent 1000` is more than the whole map. The value goes from 0 to 100. I suppose a zero slipped in, and wrote 100; look whether that is what you wanted.

The piece mended:

```rms
create_terrain DLC_DRYGRASS
{
  base_terrain                   LEAVES
  land_percent                   100
  number_of_clumps               1000
}
```

The rest is in order.

---

### 481

> **They ask:** check this please
>
> ```rms
> <OBJECTS_GENERATION>
> create_object FIRE_TOWER
> {
>   number_of_objects 1
>   number_of_groups 3
>   set_gaia_object_only
>   actor_area_to_place_in 943
>   temp_min_distance_group_placement 6
> }
>
> create_object MRLEGGO
> {
>   number_of_objects 6
>   number_of_groups 4
>   set_gaia_object_only
>   actor_area_to_place_in 943
>   temp_min_distance_group_placement 6
>   set_gaia_unconvertible
> }
>
> create_object MRCENTUR
> {
>   number_of_objects 2
>   number_of_groups 3
>   set_gaia_object_only
>   actor_area_to_place_in 943
>   temp_min_distance_group_placement 6
>   set_gaia_unconvertible
> }
>
> create_object HEAVY_SCORPION
> {
>   number_of_objects 1
>   number_of_groups 1
>   set_gaia_object_only
>   actor_area_to_place_in 943
>   temp_min_distance_group_placement 6
>   set_gaia_unconvertible
> }
>
> create_object CASTLE /* originally FLAG_B */
> {
>   number_of_objects 1
>   set_gaia_object_only
>   terrain_to_place_on ROAD
> /*
>   actor_area_to_place_in 10
>   avoid_actor_area 11
>   actor_area 950
>   actor_area_radius 2
>   min_distance_group_placement 1
>   avoid_actor_area 901
>   avoid_actor_area 911
>   avoid_actor_area 921
>   avoid_actor_area 931
>   avoid_actor_area 941
> }
> ```

**Vitruvius:** This remark is never closed. To the game everything after `/*` is remark until its own `*/` comes, so the script after it is not read.

Mended:

```rms
/*
  actor_area_to_place_in 10
  avoid_actor_area 11
*/
```

I have read it, not played it: generate it once and look. I take for granted that `MRLEGGO`, `MRCENTUR` are defined in a part you did not send.

---

### 482

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object DLC_RAINTREE {
>   number_of_objects 15
>   set_gaia_object_only
>   set_scaling_to_map_size
>   Min_Distance_To_Players 9
>   set_circular_placement
>   min_distance_group_placement 1
>   temp_min_distance_group_placement 12
>   avoid_forest_zone 1
>   terrain_to_place_on GRASS
> }
> create_object DLC_MANGROVE_TREE {
>   number_of_objects 10
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 9
>   set_circular_placement
>   min_distance_group_placement 1
>   temp_min_distance_group_placement 6
>   avoid_forest_zone 1
>   terrain_to_place_on DLC_MANGROVESHALLOW
> }
>
> /* birds */
> create_object MACAW {
>   number_of_objects 6
>   set_scaling_to_map_size
> }
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** Commands are written in small letters only. `Min_Distance_To_Players` is not the same word as `min_distance_to_players`, so the game does not know it.

```rms
create_object DLC_RAINTREE {
  number_of_objects 15
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 9
  set_circular_placement
  min_distance_group_placement 1
  temp_min_distance_group_placement 12
  avoid_forest_zone 1
  terrain_to_place_on GRASS
}
```

**2.** There is one `}` too many: the block of `create_object MACAW` is already closed when it comes.

```rms
create_object MACAW {
  number_of_objects 6
  set_scaling_to_map_size
}
```

The rest is in order.

---

### 483

> **They ask:** The ground is not as I ordered it.
>
> ```rms
> <ELEVATION_GENERATION>
>
> create_elevation        2
> {
>   base_terrain                DIRT
>   number_of_clumps     10
>   number_of_tiles     1400
>   set_scale_by_groups
>   set_scale_by_size
> }
>
> create_elevation        2
> {
>   base_terrain                DIRT2
>   number_of_clumps     5
>   number_of_tiles     1400
>   set_scale_by_groups
>   set_scale_by_size
> }
>
> create_elevation        4
> {
>   base_terrain                LEAVES
>   number_of_clumps     1
>   number_of_tiles     2000
> }
>
> /* ****************************************************** */
> <TERRAIN_GENERATION>
>
> create_terrain DESERT
> {
>   base_terrain                   DIRT2
>   spacing_to_other_terrain_types 0
>   land_percent                   100
>   number_of_clumps               100
> }
>
> create_terrain DESERT
> {
>   base_terrain                   DIRT2
>   spacing_to_other_terrain_types 0
>   land_percent                   100
>   number_of_clumps               100
> }
>
> create_terrain DLC_JUNGLEGRSAS
> {
>   base_terrain                   DIRT
>   spacing_to_other_terrain_types 0
>   land_percent                   100
>   number_of_clumps               100
> }
>
> create_terrain DLC_JUNGLEGRASS
> {
>   base_terrain                   DIRT
>   spacing_to_other_terrain_types 0
>   land_percent                   100
>   number_of_clumps               100
> }
>
> create_terrain DLC_JUNGLEGRASS
> {
>   base_terrain                   GRASS2
>   spacing_to_other_terrain_types 0
>   land_percent                   100
>   number_of_clumps               100
> }
>
> create_terrain DLC_JUNGLEGRASS
> {
>   base_terrain                   GRASS2
>   spacing_to_other_terrain_types 0
>   land_percent                   100
>   number_of_clumps               100
> }
> ```

**Vitruvius:** There is no `DLC_JUNGLEGRSAS`. The name is `DLC_JUNGLEGRASS`. The game does not complain of a name it does not know, so you only see it on the map.

Put this in its place:

```rms
create_terrain DLC_JUNGLEGRASS
{
  base_terrain                   DIRT
  spacing_to_other_terrain_types 0
  land_percent                   100
  number_of_clumps               100
}
```

The rest of the piece is sound. The game has the last word.

---

### 484

> **They ask:** Check the braces and the spelling for me.
>
> ```rms
> <LAND_GENERATION>
> if ANTIQUITY_MODE
>   start_random
>     percent_chance 10 #define SNOW_ON
>     percent_chance 90 #define SNOW_OFF
>   end_random
> else
>   start_random
>     percent_chance 40 #define SNOW_ON
>     percent_chance 60 #define SNOW_OFF
>   end_random
> endif
>
> if SNOW_ON
> base_terrain SNOW
> elseif SNOW_OFF
> base_terrain DLC_DRYGRASS
> endif
>
> create_land
> {
> if SNOW_ON
> terrain_type DIRT3 /* DLC_FORESTDEAD */
> elseif SNOW_OFF
> terrain_type LEAVES /* DLC_FORESTAUTUMN */
> endif
> land_percent 80
> left_border 24
> right_border 24
> top_border 24
> bottom_border 24
> border_fuzziness 14
> base_elevation 3
> }
>
> create_player_lands
> {
> if SNOW_ON
> terrain_type SNOW
> elseif SNOW_OFF
> terrain_type DLC_DRYGRASS
> endif
>   land_percent 6
>   base_size 12
>   border_fuzziness 1
> clumping_factor 15
>
> left_border 8
> right_border 8
> top_border 8
> bottom_border 8
>
> other_zone_avoidance_distance 0
> base_elevation 0
> set_zone_by_team
> circle_radius 31
>
> }
>
> create_land
> {
> if SNOW_ON
> terrain_type DLC_BOGLAND /* DLC_FORESTDEAD */
> elseif SNOW_OFF
> terrain_type DLC_BOGLAND /* DLC_FORESTAUTUMN */
> endif
> land_percent 21
> left_border 46
> right_border 46
> top_border 46
> bottom_border 46
> base_elevation 7
> }
>
> create_land
> {
> if SNOW_ON
> terrain_type DLC_FORESTDEAD
> elseif SNOW_OFF
> terrain_type DLC_FORESTAUTUMN
> endif
> land_percent 100
> left_border 92
> }
> ```

**Vitruvius:** I find no fault in it: every one of the 4 blocks is closed, each `if` has its `endif` and the lots are closed and make a full hundred, and every command is spelled rightly and stands where it belongs. I take for granted that `DLC_BOGLAND` is defined in a part you did not send. If the map still misbehaves, the cause lies in another part: send me that one too.

---

### 485

> **They ask:** I tidied up my conditions, and now half the map is missing.
>
> ```rms
> <LAND_GENERATION>
>   create_land
>   {
>     terrain_type PYRAMID_TERRAIN
>     number_of_tiles 128
>     base_size 4
>     land_position 50 50
>     land_id 420
>   }
>
>   create_player_lands
>   {
>     terrain_type SPAWN_TERRAIN
>     number_of_tiles 0
>     base_size 0
>
>     if TINY_MAP
>       circle_radius 20 0
>     elseif SMALL_MAP
>       circle_radius 21 0
>     elseif MEDIUM_MAP
>       circle_radius 22 0
>     elseif LARGE_MAP
>       circle_radius 23 0
>     elseif HUGE_MAP
>       circle_radius 24 0
>     elseif GIGANTIC_MAP
>       circle_radius 25 0
>     elseif LUDIKRIS_MAP
>       circle_radius 26 0
>   }
> ```

**Vitruvius:** `if TINY_MAP` is opened and never closed: `endif` is missing. Without it the condition goes on, and where it is false the game skips far more than you meant.

Put this in its place:

```rms
create_player_lands
{
  terrain_type SPAWN_TERRAIN
  number_of_tiles 0
  base_size 0

  if TINY_MAP
    circle_radius 20 0
  elseif SMALL_MAP
    circle_radius 21 0
  elseif MEDIUM_MAP
    circle_radius 22 0
  elseif LARGE_MAP
    circle_radius 23 0
  elseif HUGE_MAP
    circle_radius 24 0
  elseif GIGANTIC_MAP
    circle_radius 25 0
  elseif LUDIKRIS_MAP
    circle_radius 26 0
  endif
}
```

Nothing else here troubles me. Try it in the game. I take for granted that `PYRAMID_TERRAIN`, `SPAWN_TERRAIN` are defined in a part you did not send.

---

### 486

> **They ask:** What is wrong in this part of my map?
>
> ```rms
> <PLAYER_SETUP>
>   random_placement
>   ai_info_map_type ARABIA 0 0 0
>
> start_random
> percent_chance 40
> #define SAVCA
> percent_chance 50
> #define POUST
> end_random
>
> <LAND_GENERATION>
> base_terrain LEAVES
>
> #const DIRT4 42
> #const SAVANNAH 41
>
> if HUGE_MAP
>
> create_land
> {
>      terrain_type LEAVES
>      land_percent 0
>      base_size 28
>      land_position 99 99
>      zone 1
> }
> create_land
> {
>      terrain_type LEAVES
>      land_percent 0
>      base_size rnd(24,26)
>      land_position 95 99
>      zone 1
> }
> create_land
> {
>      terrain_type LEAVES
>      land_percent 0
>      base_size rnd(22,24)
>      land_position 90 99
>      zone 1
> }
> create_land
> {
>      terrain_type LEAVES
>      land_percent 0
>      base_size rnd(21,23)
>      land_position 85 99
>      zone 1
> }
> create_land
> {
>      terrain_type LEAVES
>      land_percent 0
>      base_size rnd(20,22)
>      land_position 80 99
>      zone 1
> }
>
> create_land
> {
>      terrain_type LEAVES
>      land_percent 0
>      base_size rnd(24,26)
>      land_position 99 95
>      zone 1
> }
> create_land
> {
>      terrain_type LEAVES
>      land_percent 0
>      base_size rnd(22,24)
>      land_position 99 90
>      zone 1
> }
> create_land
> {
>      terrain_type LEAVES
>      land_percent 0
>      base_size rnd(21,23)
>      land_position 99 85
>      zone 1
> }
> create_land
> {
>      terrain_type LEAVES
>      land_percent 0
>      base_size rnd(20,22)
>      land_position 99 80
>      zone 1
> }
>
> create_land
> {
>      terrain_type LEAVES
>      land_percent 0
>      base_size 28
>      land_position 1 1
>      zone 1
> }
> create_land
> {
>      terrain_type LEAVES
>      land_percent 0
>      base_size rnd(24,26)
>      land_position 5 1
>      zone 1
> }
> create_land
> {
>      terrain_type LEAVES
>      land_percent 0
>      base_size rnd(22,24)
>      land_position 10 1
>      zone 1
> }
> create_land
> {
>      terrain_type LEAVES
>      land_percent 0
>      base_size rnd(21,23)
>      land_position 15 1
>      zone 1
> }
> create_land
> {
>      terrain_type LEAVES
>      land_percent 0
>      base_size rnd(20,22)
>      land_position 20 1
>      zone 1
> }
>
> create_land
> {
>      terrain_type LEAVES
>      land_percent 0
>      base_size rnd(24,26)
>      land_position 1 5
>      zone 1
> }
> create_land
> {
>      terrain_type LEAVES
>      land_percent 0
>      base_size rnd(22,24)
>      land_position 1 10
>      zone 1
> }
> create_land
> {
>      terrain_type LEAVES
>      land_percent 0
>      base_size rnd(21,23)
>      land_position 1 15
>      zone 1
> }
> create_land
> {
>      terrain_type LEAVES
>      land_percent 0
>      base_size rnd(20,22)
>      land_position 1 20
>      zone 1
> }
> endif
> ```

**Vitruvius:** The chances add up to only 90. In the rest of the games none of them is drawn. Together they should make 100, so I raised the first of them.

Here it is as it should be:

```rms
start_random
percent_chance 50
#define SAVCA
percent_chance 50
#define POUST
end_random
```

I found nothing else wrong in what you sent.

---

### 487

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain WATER
> {
> base_terrain GRASS
> spacing_to_other_terrain_types 2
> land_percent 100
> }
>
> create_terrain WATER
> {
> base_terrain GRASS
> spacing_to_other_terrain_types 2
> land_percent 100
> }
>
> create_terrain WATER
> {
> base_terrain GRASS
> spacing_to_other_terrain_types 2
> land_percent 100
> }
>
> create_terrain PINE_FOREST
> {
> base_terrain GRASS2
> land_percent 120
> number_of_clumps 34
> spacing_to_other_terrain_types 4
>   clumping_factor                25
> }
>
> // MIXING WATER
>
> create_terrain MED_WATER
> {
> base_terrain WATER
> number_of_clumps 6
> spacing_to_other_terrain_types 3
> land_percent 40
> }
>
> create_terrain DEEP_WATER
> {
> base_terrain MED_WATER
> number_of_clumps 6
> spacing_to_other_terrain_types 5
> land_percent 5
>
> create_terrain DEEP_WATER
> {
>   terrain_to_place_on GRASS
> base_terrain MED_WATER
> number_of_clumps 20
> spacing_to_other_terrain_types 1
> land_percent 1
> }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** A percentage cannot pass 100, and here it does. I took the zeros away, which leaves 12. If you meant another share, write that.

```rms
create_terrain PINE_FOREST
{
base_terrain GRASS2
land_percent 12
number_of_clumps 34
spacing_to_other_terrain_types 4
  clumping_factor                25
}
```

**2.** That is a remark as C or XS writes it. Here only `/* ... */` is one, with spaces inside the marks.

```rms
/* MIXING WATER */
```

**3.** A `}` has been lost at the end of `create_terrain DEEP_WATER`. Every `{` needs its partner, and here the next command begins while the block is still open.

```rms
create_terrain DEEP_WATER
{
base_terrain MED_WATER
number_of_clumps 6
spacing_to_other_terrain_types 5
land_percent 5
}
```

**4.** In `create_terrain DEEP_WATER` stands `terrain_to_place_on GRASS`, a word for `create_object`. `create_terrain` does not know it.

```rms
create_terrain DEEP_WATER
{
base_terrain MED_WATER
number_of_clumps 20
spacing_to_other_terrain_types 1
land_percent 1
}
```

Everything else may stay as it is. Generate the map and see.

---

### 488

> **They ask:** Why has my `set_scale_by_size` no effect?
>
> ```rms
> <ELEVATION_GENERATION>
> create_elevation        3
> {
>   base_terrain                DESERT
>   number_of_clumps     7
>   number_of_tiles     800
>   set_scale_by_groups
> }
> set_scale_by_size
>
> create_elevation        3
> {
>   base_terrain                DIRT
>   number_of_clumps     7
>   number_of_tiles     800
>   set_scale_by_groups
>   set_scale_by_size
> }
>
> create_elevation        1
> {
>   base_terrain                GRASS
>   number_of_clumps     7
>   number_of_tiles     800
>   set_scale_by_groups
>   set_scale_by_size
> }
> ```

**Vitruvius:** The block of `create_elevation 3` is closed one line too early, and `set_scale_by_size` is left outside. A setting counts only between the braces.

So it should stand:

```rms
create_elevation        3
{
  base_terrain                DESERT
  number_of_clumps     7
  number_of_tiles     800
  set_scale_by_groups
  set_scale_by_size
}
```

The rest of the piece is sound. The game has the last word.

---

### 489

> **They ask:** Short answer: which line, and what should it be?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DESERT
> {
>   base_terrain                   DIRT
>   number_of_clumps               8
>   spacing_to_other_terrain_types 0
>   land_percent                   3
>   set_scale_by_size
>   terrain_mask 1
> }
>
> create_terrain GRASS3
> {
>   base_terrain                   DIRT
>   number_of_clumps               8
>   spacing_to_other_terrain_types 0
>   land_percent                   3
>   set_scale_by_size
>   terrain_mask 1
> }
>
> create_terrain ROAD
> {
>   base_terrain                   DESERT
>   number_of_clumps
>   spacing_to_other_terrain_types 2
>   land_percent                   100
> }
>
> create_terrain DIRT
> {
>   base_terrain                   DESERT
>   number_of_clumps               1000
>   land_percent                   100
>   terrain_mask 1
> }
>
> create_terrain DESERT
> {
>   base_terrain                   ROAD
>   number_of_clumps               1000
>   land_percent                   100
> }
> ```

**Vitruvius:** Wrong:

```rms
number_of_clumps
```

Right:

```rms
number_of_clumps               1000
```

The value after `number_of_clumps` is missing. A word that waits for a number may not stand alone. The number itself is lost, so 1000 is my choice and not my knowledge.

---

### 490

> **They ask:** My DLC_MANGROVE_TREE never appears, and the block looks right to me.
>
> ```rms
> <OBJECTS_GENERATION>
> if EMPIRE_WARS
> /* please contact Zetnus to implement empire wars */
> endif
>
> create_object MARLIN1 {
>   number_of_objects 700
>   terrain_to_place_on DLC_MANGROVESHALLOW
>   min_distance_to_players 4
>   set_circular_placement
>   temp_min_distance_group_placement 5
> }
> create_object DLC_MANGROVE_TREE {
>   number_of_objects 2
>   terrain_to_place_on DLC_MANGROVESHALLOW
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 5
>   max_distance_to_players 4
>   set_circular_placement
>   min_distance_group_placement 1
> }
> create_object DLC_MANGROVE_TREE {
>   number_of_objects 3
>   terrain_to_place_on DLC_MANGROVESHALLOW
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 8
>   set_circular_placement
>   min_distance_group_placement 1
> }
>
> create_object DLC_ORANGEBUSH {
>   number_of_objects 6
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_group_placement 3
>   avoid_forest_zone 3
>   avoid_actor_area 1010
>   terrain_to_place_on DLC_DESERTGRAVEL
>   find_closest
>   actor_area 20
>   actor_area_radius 6
> }
> ```

**Vitruvius:** In `create_object DLC_MANGROVE_TREE` the least distance, 5, is greater than the greatest, 4. The game finds no such place and lays nothing, without a word.

Here it is as it should be:

```rms
create_object DLC_MANGROVE_TREE {
  number_of_objects 2
  terrain_to_place_on DLC_MANGROVESHALLOW
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 5
  set_circular_placement
  min_distance_group_placement 1
}
```

Everything else may stay as it is. Generate the map and see.

---

### 491

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <OBJECTS_GENERATION>
> /* - reserved for castle areas
> create_object GUARD_AMAZONARCHER
> {
>   number_of_objects 999
>   set_gaia_object_only
>   temp_min_distance_group_placement 6
>   actor_area_to_place_in 8140
>   set_gaia_unconvertible
> }
>
> create_object BARRACKS
> {
> if TINY_MAP
>   number_of_objects 5
> elseif SMALL_MAP
>   number_of_objects 8
> elseif MEDIUM_MAP
>   number_of_objects 10
> elseif LARGE_MAP
>   number_of_objects 15
> elseif HUGE_MAP
>   number_of_objects 20
> elseif GIGANTIC_MAP
>   number_of_objects 24
> elseif LUDIKRIS_MAP
>   number_of_objects 80
> endif
>   set_gaia_object_only
>   temp_min_distance_group_placement 27
>   actor_area_to_place_in 8140
>   min_distance_group_placement 3
> }
> }
>
> create_object STABLE
> {
> if TINY_MAP
>   number_of_objects 5
> elseif SMALL_MAP
>   number_of_objects 8
> elseif MEDIUM_MAP
>   number_of_objects 10
> elseif LARGE_MAP
>   number_of_objects 15
> elseif HUGE_MAP
>   number_of_objects 20
> elseif GIGANTIC_MAP
>   number_of_objects 24
> elseif LUDIKRIS_MAP
>   number_of_objects 80
>   set_gaia_object_only
>   temp_min_distance_group_placement 27
>   actor_area_to_place_in 8140
>   min_distance_group_placement 3
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** The `*/` at the end of this remark is missing, and the remark swallows what comes after it. A later `*/` does not save you, for remarks may stand inside one another, and each needs its own end.

```rms
/* - reserved for castle areas
create_object GUARD_AMAZONARCHER
{
  number_of_objects 999
  set_gaia_object_only
  temp_min_distance_group_placement 6
  actor_area_to_place_in 8140
  set_gaia_unconvertible
}
*/
```

**2.** After `create_object BARRACKS` stands a second `}` that closes nothing. Take it out.

```rms
create_object BARRACKS
{
if TINY_MAP
  number_of_objects 5
elseif SMALL_MAP
  number_of_objects 8
elseif MEDIUM_MAP
  number_of_objects 10
elseif LARGE_MAP
  number_of_objects 15
elseif HUGE_MAP
  number_of_objects 20
elseif GIGANTIC_MAP
  number_of_objects 24
elseif LUDIKRIS_MAP
  number_of_objects 80
endif
  set_gaia_object_only
  temp_min_distance_group_placement 27
  actor_area_to_place_in 8140
  min_distance_group_placement 3
}
```

**3.** The `endif` that belongs to `if TINY_MAP` is gone. Each `if` needs one, however many `elseif` stand between.

```rms
create_object STABLE
{
if TINY_MAP
  number_of_objects 5
elseif SMALL_MAP
  number_of_objects 8
elseif MEDIUM_MAP
  number_of_objects 10
elseif LARGE_MAP
  number_of_objects 15
elseif HUGE_MAP
  number_of_objects 20
elseif GIGANTIC_MAP
  number_of_objects 24
elseif LUDIKRIS_MAP
  number_of_objects 80
endif
  set_gaia_object_only
  temp_min_distance_group_placement 27
  actor_area_to_place_in 8140
  min_distance_group_placement 3
}
```

I have read it, not played it: generate it once and look.

---

### 492

> **They ask:** I set the size in two ways, to be sure. Is that good?
>
> ```rms
> <LAND_GENERATION>
> create_land
> {
>   terrain_type        LAYER_E
>   land_percent                     100
>   base_size                        2
>   top_border    32
>   bottom_border    32
>   left_border    32
>   right_border    32
>   zone 1
>   base_elevation 6
> }
>
> create_land
> {
>   terrain_type        LAYER_E
>   land_percent                     100
>   number_of_tiles 900
>   base_size                        2
>   top_border    32
>   bottom_border    32
>   left_border    32
>   right_border    32
>   zone 1
>   base_elevation 6
> }
>
> create_land
> {
>   terrain_type        LAYER_E
>   land_percent                     100
>   base_size                        2
>   top_border    32
>   bottom_border    32
>   left_border    32
>   right_border    32
>   zone 1
>   base_elevation 6
> }
> ```

**Vitruvius:** You give the size of `create_land` twice, once in percent and once in tiles. Only one of them may stand there.

The piece mended:

```rms
create_land
{
  terrain_type        LAYER_E
  land_percent                     100
  base_size                        2
  top_border    32
  bottom_border    32
  left_border    32
  right_border    32
  zone 1
  base_elevation 6
}
```

The rest is in order.

---

### 493

> **They ask:** My map behaves oddly. Is it this part?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain BLACK
> {
> base_terrain DEEP_WATER
> number_of_clumps 100
> spacing_to_other_terrain_types 0
> land_percent 100
> }
>
> create_terrain BLACK
> {
> base_terrain DEEP_WATER
> number_of_clumps 100
> spacing_to_other_terrain_types 0
> land_percent 100
> }
>
> create_terrain FOREST
> {
> base_terrain DLC_DIRT4
> number_of_clumps 1000
> land_percent 100
> }
>
> create_terrain FOREST
> {
> base_terrain DLC_DIRT4
> number_of_clumps 1000
> land_percent 100
> }
>
> create_terrain FOREST
> {
> base_terrain DLC_DIRT4
> number_of_clumps 1000
> land_percent 100
> }
>
> #const FOREST_PLACEHOLDER 29
>
> create_terrain PINE_FOREST
> {
> base_terrain FOREST_PLACEHOLDER
> number_of_clumps 1000
> land_percent 100
> }
>
> create_terrain PINE_FOREST
> {
> base_terrain FOREST_PLACEHOLDER
> number_of_clumps 1000
> land_percent 100
> }
>
> create_terrain PINE_FOREST
> {
> base_terrain FOREST_PLACEHOLDER
> number_of_clumps 1000
> land_percent 100
> }
>
> create_terrain PINE_FOREST
> {
> base_terrain FOREST
> number_of_clumps 40
> land_percent 1
> }
>
> create_terrain SNOW_FOREST
> {
> base_terrain PINE_FOREST
> number_of_clumps 40
> land_percent 60
> spacing_to_other_terrain_types 3
> }
>
> create_terrain GRASS3
> {
> base_terrain LEAVES
> number_of_clumps 1000
> land_percent 100
> terrain_mask 2
> }
>
> create_terrain GRASS3
> {
> base_terrain LEAVES
> number_of_clumps 1000
> land_percent 100
> terrain_mask 2
> }
> ```

**Vitruvius:** Nothing is broken here: every one of the 12 blocks is closed, and every command is spelled rightly and stands where it belongs. Leave it as it is. If something looks odd in the game, tell me what you see and show me the rest.

---

### 494

> **They ask:** Is my random number written correctly?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object ROCK {
>   number_of_objects rnd(1, 4)
>   group_variance 2
>   group_placement_radius 2
>   number_of_groups 20
>   terrain_to_place_on DLC_WETBEACH
>   min_distance_group_placement 1
> }
>
> /* neutral docks */
>
> create_actor_area 1 1 1 0  create_actor_area 1 1 11 10
> if TINY_MAP
>   create_actor_area 118 1 2 0  create_actor_area 118 1 12 10
>   create_actor_area 1 118 3 0  create_actor_area 1 118 13 10
>   create_actor_area 118 118 4 0  create_actor_area 118 118 14 10
> elseif SMALL_MAP
>   create_actor_area 142 1 2 0  create_actor_area 142 1 12 10
>   create_actor_area 1 142 3 0  create_actor_area 1 142 13 10
>   create_actor_area 142 142 4 0  create_actor_area 142 142 14 10
> elseif MEDIUM_MAP
>   create_actor_area 166 1 2 0  create_actor_area 166 1 12 10
>   create_actor_area 1 166 3 0  create_actor_area 1 166 13 10
>   create_actor_area 166 166 4 0  create_actor_area 166 166 14 10
> elseif LARGE_MAP
>   create_actor_area 198 1 2 0  create_actor_area 198 1 12 12
>   create_actor_area 1 198 3 0  create_actor_area 1 198 13 12
>   create_actor_area 198 198 4 0  create_actor_area 198 198 14 12
> elseif HUGE_MAP
>   create_actor_area 218 1 2 0  create_actor_area 218 1 12 15
>   create_actor_area 1 218 3 0  create_actor_area 1 218 13 15
>   create_actor_area 218 218 4 0  create_actor_area 218 218 14 15
> elseif GIGANTIC_MAP
>   create_actor_area 238 1 2 0  create_actor_area 238 1 12 20
>   create_actor_area 1 238 3 0  create_actor_area 1 238 3 20
>   create_actor_area 238 238 4 0  create_actor_area 238 238 14 20
> elseif LUDIKRIS_MAP
>   create_actor_area 478 1 2 0  create_actor_area 478 1 2 25
>   create_actor_area 1 478 3 0  create_actor_area 1 478 3 25
>   create_actor_area 478 478 4 0  create_actor_area 478 478 4 25
> endif
> ```

**Vitruvius:** The game splits the script at every space, so `rnd(1, 4)` falls in two. Write it in one piece: `rnd(1,4)`.

Put this in its place:

```rms
create_object ROCK {
  number_of_objects rnd(1,4)
  group_variance 2
  group_placement_radius 2
  number_of_groups 20
  terrain_to_place_on DLC_WETBEACH
  min_distance_group_placement 1
}
```

I found nothing else wrong in what you sent.

---

### 495

> **They ask:** Just show me the faulty line and its cure.
>
> > *[Map of 3,178 characters, whole in the lesson itself.]*

**Vitruvius:** Wrong:

```rms
start random
```

Right:

```rms
start_random
```

`start random` must be one word: `start_random`. Cut in two, no lot begins here.

---

### 496

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain MIDDLE_TERRAIN
>   {
>   number_of_objects 5
>     base_terrain PLACEHOLDER_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     beach_terrain BEACH_TERRAIN
>   }
>
>   create_terrain WATER_A
>   {
>     base_terrain MIDDLE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>
>     if TINY_MAP
>       spacing_to_other_terrain_types 8
>     else if SMALL_MAP
>       spacing_to_other_terrain_types 10
>     elseif MEDIUM_MAP
>       spacing_to_other_terrain_types 12
>     elseif LARGE_MAP
>       spacing_to_other_terrain_types 14
>     elseif HUGE_MAP
>       spacing_to_other_terrain_types 15
>     elseif GIGANTIC_MAP
>       spacing_to_other_terrain_types 17
>     elseif LUDIKRIS_MAP
>       spacing_to_other_terrain_types 34
>     endif
>   }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** In `create_terrain MIDDLE_TERRAIN` stands `number_of_objects 5`, a word for `create_object`. `create_terrain` does not know it.

```rms
create_terrain MIDDLE_TERRAIN
{
  base_terrain PLACEHOLDER_TERRAIN
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
  beach_terrain BEACH_TERRAIN
}
```

**2.** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

```rms
create_terrain WATER_A
{
  base_terrain MIDDLE_TERRAIN
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups

  if TINY_MAP
    spacing_to_other_terrain_types 8
  elseif SMALL_MAP
    spacing_to_other_terrain_types 10
  elseif MEDIUM_MAP
    spacing_to_other_terrain_types 12
  elseif LARGE_MAP
    spacing_to_other_terrain_types 14
  elseif HUGE_MAP
    spacing_to_other_terrain_types 15
  elseif GIGANTIC_MAP
    spacing_to_other_terrain_types 17
  elseif LUDIKRIS_MAP
    spacing_to_other_terrain_types 34
  endif
}
```

The rest of the piece is sound. The game has the last word. I take for granted that `MIDDLE_TERRAIN`, `BEACH_TERRAIN`, `WATER_A` are defined in a part you did not send.

---

### 497

> **They ask:** Is my random number written correctly?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object ARCHERY_RANGE
> {
>   number_of_objects 1
>   set_gaia_object_only
>   actor_area_to_place_in 932
>   min_distance_group_placement 2
> }
>
> create_object SIEGE_WORKSHOP
> {
>   number_of_objects 1
>   set_gaia_object_only
>   actor_area_to_place_in 932
>   min_distance_group_placement 2
> }
>
> create_object FLOWERS_1
> {
>   number_of_objects rnd(1, 3)
>   number_of_groups 1
>   set_gaia_object_only
>   actor_area_to_place_in 932
> }
>
> create_object FLOWERS_2
> {
>   number_of_objects 1
>   number_of_groups 1
>   set_gaia_object_only
>   actor_area_to_place_in 932
> }
>
> create_object FLOWERS_3
> {
>   number_of_objects 1
>   number_of_groups 2
>   set_gaia_object_only
>   actor_area_to_place_in 932
> }
>
> create_object STRANGETRADE
> {
>   number_of_objects 1
>   number_of_groups 1
>   set_gaia_object_only
>   actor_area_to_place_in 933
> }
>
> create_object FIRE_TOWER
> {
>   number_of_objects 1
>   number_of_groups 3
>   set_gaia_object_only
>   actor_area_to_place_in 933
>   temp_min_distance_group_placement 6
> }
>
> create_object MRLEGGO
> {
>   number_of_objects 6
>   number_of_groups 4
>   set_gaia_object_only
>   actor_area_to_place_in 933
>   temp_min_distance_group_placement 6
>   set_gaia_unconvertible
> }
> ```

**Vitruvius:** The game splits the script at every space, so `rnd(1, 3)` falls in two. Write it in one piece: `rnd(1,3)`.

So it should stand:

```rms
create_object FLOWERS_1
{
  number_of_objects rnd(1,3)
  number_of_groups 1
  set_gaia_object_only
  actor_area_to_place_in 932
}
```

I have read it, not played it: generate it once and look. I take for granted that `STRANGETRADE`, `MRLEGGO` are defined in a part you did not send.

---

### 498

> **They ask:** Is a comment able to break a map?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain PLACEHOLDER_2 { base_terrain PLACEHOLDER_1 land_percent 100 number_of_clumps 9320 }
> /* player starting forests  x3 */
> create_terrain PLACEHOLDER_1 { base_terrain LAND_B number_of_clumps 1 land_percent 100 }
> create_terrain FOREST_A { base_terrain PLACEHOLDER_1 number_of_clumps 3 number_of_tiles 150 spacing_to_other_terrain_types 2 set_avoid_player_start_areas 15 }
> create_terrain PLACEHOLDER_2 { base_terrain PLACEHOLDER_1 land_percent 100 number_of_clumps 9320 }
> create_terrain PLACEHOLDER_2 { base_terrain PLACEHOLDER_1 land_percent 100 number_of_clumps 9320 }
> /* player starting forests  x4 */
> create_terrain PLACEHOLDER_1 { base_terrain LAND_B number_of_clumps 1 land_percent 100 }
> create_terrain FOREST_A { base_terrain PLACEHOLDER_1 number_of_clumps 3 number_of_tiles 150 spacing_to_other_terrain_types 2 set_avoid_player_start_areas 15 }
> create_terrain PLACEHOLDER_2 { base_terrain PLACEHOLDER_1 land_percent 100 number_of_clumps 9320 }
> create_terrain PLACEHOLDER_2 { base_terrain PLACEHOLDER_1 land_percent 100 number_of_clumps 9320 }
> /* player starting forests  x5 */
> create_terrain PLACEHOLDER_1 { base_terrain LAND_B number_of_clumps 1 land_percent 100 }
> create_terrain FOREST_A { base_terrain PLACEHOLDER_1 number_of_clumps 3 number_of_tiles 150 spacing_to_other_terrain_types 2 set_avoid_player_start_areas 15 }
> create_terrain PLACEHOLDER_2 { base_terrain PLACEHOLDER_1 land_percent 100 number_of_clumps 9320 }
> create_terrain PLACEHOLDER_2 { base_terrain PLACEHOLDER_1 land_percent 100 number_of_clumps 9320 }
> /*player starting forests  x6 */
> create_terrain PLACEHOLDER_1 { base_terrain LAND_B number_of_clumps 1 land_percent 100 }
> ```

**Vitruvius:** Between `/*` and the first word a space is missing. Without it this is no remark to the game.

So it should stand:

```rms
/* player starting forests  x6 */
```

The rest of the piece is sound. The game has the last word. I take for granted that `PLACEHOLDER_2`, `PLACEHOLDER_1`, `LAND_B`, `FOREST_A` are defined in a part you did not send.

---

[Next page](wounds_v1_18.md)
