# Bug and cure: real maps, broken and mended, page 26 of 35

### 739

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <OBJECTS_GENERATION>
> /* =================================================================================================== */
> /* scattered map resources */
>
> create_object RELIC {
>   max_distance_to_other_zones 2
>   avoid_forest_zone 2
>   actor_area 6023
>   min_distance_group_placement 1
>   min_distance_to_players 25
>   set_circular_placement
>   if TINY_MAP
>     number_of_objects 5
>     temp_min_distance_group_placement 36
>   elseif SMALL_MAP
>     number_of_objects 5
>     temp_min_distance_group_placement 39
>   elseif MEDIUM_MAP
>     number_of_objects 5
>     temp_min_distance_group_placement 39
>   else if LARGE_MAP
>     number_of_objects 7
>     temp_min_distance_group_placement 49
>   elseif HUGE_MAP
>     number_of_objects 8
>     temp_min_distance_group_placement 53
>   else
>     number_of_objects 999
>     temp_min_distance_group_placement 53
>   endif
> }
>
> /* for the oasis
> create_object SHORE_FISH {
>   number_of_objects 9320
>   set_gaia_object_only
>   temp_min_distance_group_placement 1
> }
> create_object SALMON {
>   number_of_objects 9320
>   set_gaia_object_only
>   max_distance_to_other_zones 4
> }
> temp_min_distance_group_placement 12
>
> /* extra gold */
> create_object GOLD {
>   if TINY_MAP
>     number_of_groups 4
>     number_of_objects 3
>     temp_min_distance_group_placement 46
>   elseif SMALL_MAP
>     number_of_groups 5
>     number_of_objects 3
>     temp_min_distance_group_placement 52
>   elseif MEDIUM_MAP
>     number_of_groups 9320
>     number_of_objects 4
>     temp_min_distance_group_placement 56
>   elseif LARGE_MAP
>     number_of_groups 9320
>     number_of_objects 4
>     temp_min_distance_group_placement 56
>   else
>     number_of_groups 9320
>     number_of_objects 4
>     temp_min_distance_group_placement 64
>     group_placement_radius 2
>     set_tight_grouping
>     set_gaia_object_only
>   min_distance_group_placement 4
>   min_distance_to_players 40
>   set_circular_placement
>   avoid_forest_zone 3
> }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

```rms
create_object RELIC {
  max_distance_to_other_zones 2
  avoid_forest_zone 2
  actor_area 6023
  min_distance_group_placement 1
  min_distance_to_players 25
  set_circular_placement
  if TINY_MAP
    number_of_objects 5
    temp_min_distance_group_placement 36
  elseif SMALL_MAP
    number_of_objects 5
    temp_min_distance_group_placement 39
  elseif MEDIUM_MAP
    number_of_objects 5
    temp_min_distance_group_placement 39
  elseif LARGE_MAP
    number_of_objects 7
    temp_min_distance_group_placement 49
  elseif HUGE_MAP
    number_of_objects 8
    temp_min_distance_group_placement 53
  else
    number_of_objects 999
    temp_min_distance_group_placement 53
  endif
}
```

**2.** The `*/` at the end of this remark is missing, and the remark swallows what comes after it. A later `*/` does not save you, for remarks may stand inside one another, and each needs its own end.

```rms
/* for the oasis */
```

**3.** `temp_min_distance_group_placement 12` stands below the `}` of `create_object SALMON`, outside every block, and there it means nothing. It belongs inside.

```rms
create_object SALMON {
  number_of_objects 9320
  set_gaia_object_only
  max_distance_to_other_zones 4
  temp_min_distance_group_placement 12
}
```

**4.** The `endif` that belongs to `if TINY_MAP` is gone. Each `if` needs one, however many `elseif` stand between.

```rms
create_object GOLD {
  if TINY_MAP
    number_of_groups 4
    number_of_objects 3
    temp_min_distance_group_placement 46
  elseif SMALL_MAP
    number_of_groups 5
    number_of_objects 3
    temp_min_distance_group_placement 52
  elseif MEDIUM_MAP
    number_of_groups 9320
    number_of_objects 4
    temp_min_distance_group_placement 56
  elseif LARGE_MAP
    number_of_groups 9320
    number_of_objects 4
    temp_min_distance_group_placement 56
  else
    number_of_groups 9320
    number_of_objects 4
    temp_min_distance_group_placement 64
  endif
    group_placement_radius 2
    set_tight_grouping
    set_gaia_object_only
  min_distance_group_placement 4
  min_distance_to_players 40
  set_circular_placement
  avoid_forest_zone 3
}
```

I found nothing else wrong in what you sent.

---

### 740

> **They ask:** I think I mistyped a name somewhere.
>
> ```rms
> /* =================================================================================================== */
> <OBJECTS_GENERATION>
>
> create_object VILLAGER {
>   set_place_for_every_player
>   terrain_to_place_on GRASS
>   temp_min_distance_group_placement 15
>   min_distance_group_placement 3
>   avoid_forest_zone 2
>   actor_area 1
>   actor_area_radius 7
>   avoid_actor_area 1
> }
>
> if REGICIDE
>   create_object KING {
>     set_place_for_every_player
>     terrain_to_place_on GRASS
>     min_distance_group_placement 3
>     avoid_forest_zone 2
>   }
> endif
>
> /* DE relic balance */
> create_object RELIC {
>   terrain_to_place_on DLC_ROCK
>   min_distance_group_placement 1
>   if TINY_MAP
>     number_of_objects 5
>     temp_min_distance_group_placement 35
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
> }
>
> create_object FORAGE {
>   terrain_to_place_on GRASS
>   number_of_objects 5
>   number_of_groups 999
>   set_tight_grouping
>   temp_min_distance_group_placement 16
>   min_distance_group_placement 3
>   avoid_forest_zone 2
>   }
>
> create_object DLC_ORANGEBUSH {
>   terrain_to_place_on DESERT
>   number_of_objects 3
>   number_of_groups 999
>   set_tight_grouping
>   temp_min_distance_group_placement 30
>   min_distance_group_placement 3
>   avoid_forest_zone 2
>   }
>
> create_object GOLD {
>   terrain_to_place_on GRSS
>   number_of_objects 3
>   number_of_groups 999
>   set_tight_grouping
>   temp_min_distance_group_placement 24
>   min_distance_group_placement 3
>   avoid_forest_zone 2
>   }
> ```

**Vitruvius:** `GRSS` is a slip for `GRASS`. Names must be right to the last letter, and the game gives no warning.

The piece mended:

```rms
create_object GOLD {
  terrain_to_place_on GRASS
  number_of_objects 3
  number_of_groups 999
  set_tight_grouping
  temp_min_distance_group_placement 24
  min_distance_group_placement 3
  avoid_forest_zone 2
  }
```

I have read it, not played it: generate it once and look.

---

### 741

> **They ask:** Everything after a certain point is missing on the map, though each block looks right.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain WATER {
>   base_layer DLC_WATER5
>   land_percent 100
>   number_of_clumps 9320
>   set_scale_by_groups
>   terrain_mask 1
> }
> create_terrain MED_WATER {
>   base_layer WATER
>   land_percent 100
>   number_of_clumps 9320
>   terrain_mask 1
>   spacing_to_other_terrain_types 1
> }
>
> create_terrain DLC_WATER5 {
>   base_terrain DLC_MANGROVESHALLOW
>   land_percent 6
>   number_of_clumps 12
>   set_scale_by_groups
>   terrain_mask 1
>   spacing_to_other_terrain_types 1
> }
> create_terrain WATER {
>   base_layer DLC_WATER5
>   land_percent 100
>   number_of_clumps 9320
>   set_scale_by_groups
>   terrain_mask 1
> }
> create_terrain MED_WATER {
>   base_layer WATER
>   land_percent 100
>   number_of_clumps 9320
>   terrain_mask 1
>   spacing_to_other_terrain_types 1
> }
> create_terrain DLC_WATER5 {
>   base_terrain DLC_MANGROVESHALLOW
>   land_percent 3
>   number_of_clumps 6
>   set_scale_by_groups
>   terrain_mask 1
>   spacing_to_other_terrain_types 1
> }
>
> /* =================================================================================================== */
> <CONNECTION_GENERATION>
>
> /* custom beaches */
> create_connect_all_lands {
>   replace_terrain BEACH DLC_GRAVELBEACH
>   terrain_size BEACH 999 0
> }
>
> /* just in case the forests clump too much */
> create_connect_all_players_land {
>   replace_terrain DLC_REEDSFOREST DLC_MANGROVESHALLOW
>   terrain_cost DLC_REEDSBEACH 9999
>   terrain_cost DLC_REEDSFOREST 9999
>   terrain_size DLC_REEDSBEACH 3 0
>   terrain_size DLC_REEDSFOREST 3 0
> }
>
> /* =================================================================================================== */
>
> create_object TOWN_CENTER {
>   set_place_for_every_player
>   max_distance_to_players 0
>   actor_area 1028
>   actor_area_radius 28
> }
> ```

**Vitruvius:** The heading `<OBJECTS_GENERATION>` is missing before `create_object TOWN_CENTER`. Each command belongs to its section, and without the heading this one stands in the section above.

Here it is as it should be:

```rms
<OBJECTS_GENERATION>

create_object TOWN_CENTER {
  set_place_for_every_player
  max_distance_to_players 0
  actor_area 1028
  actor_area_radius 28
}
```

I found nothing else wrong in what you sent. I take for granted that `DLC_REEDSFOREST` is defined in a part you did not send.

---

### 742

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> <OBJECTS_GENERATION>
> /*outside */
> create_object DLC_BOULDER_A {
>   number_of_objects 25
>   terrain_to_place_on DLC_CRACKED
>   set_scaling_to_map_size
>   actor_area 3333
>   actor_area_radius 2
> }
> create_object DLC_BOULDER_B {
>   number_of_objects 15
>   terrain_to_place_on DLC_CRACKED
>   set_scaling_to_map_size
>   actor_area 3333
>   actor_area_radius 2
> }
> create_object DLC_BOULDER_C {
>   number_of_objects 10
>   terrain_to_place_on BEACH
>   set_scaling_to_map_size
>   temp_min_distance_group_placement 3
>   actor_area 3333
>   actor_area_radius 2
> }
> create_object DLC_BOULDER_B {
>   number_of_objects
>   terrain_to_place_on BEACH
>   set_scaling_to_map_size
>   temp_min_distance_group_placement 2
>   actor_area 3333
>   actor_area_radius 2
> }
> create_object ROCK_2 {
>   number_of_objects 30
>   terrain_to_place_on BEACH
>   set_scaling_to_map_size
>   temp_min_distance_group_placement 1
>   actor_area 3333
>   actor_area_radius 2
> }
> create_object DLC_BOULDER_A {
>   number_of_objects 9320
>   terrain_to_place_on BEACH
>   set_scaling_to_map_size
>   actor_area 3333
>   actor_area_radius 2
> }
>
> create_object RELIC
> {
>   if TINY_MAP
>     number_of_objects 5
>     temp_min_distance_group_placement 35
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
>   min_distance_to_players 25
>   set_circular_placement
>   avoid_forest_zone 2
>   min_distance_group_placement 1
>   avoid_actor_area 3333
>   terrain_to_place_on DLC_CRACKED
> }
>
> create_object WOLF {
>   number_of_groups 2
>   set_gaia_object_only
>   set_scaling_to_player_number
>   min_distance_to_players 25
>   set_circular_placement
>   temp_min_distance_group_placement 18
>   terrain_to_place_on DLC_CRACKED
>   min_distance_group_placement 1
>   actor_area 67
>   actor_area_radius 18
> }
>
> create_object JAGUAR {
>   number_of_groups 2
>   set_gaia_object_only
>   set_scaling_to_player_number
>   min_distance_to_players 25
>   set_circular_placement
>   temp_min_distance_group_placement 18
>   terrain_to_place_on DLC_CRACKED
>   min_distance_group_placement 1
>   avoid_actor_area 67
> }
>
> create_object DLC_IBEX {
>   number_of_groups 3
>   set_gaia_object_only
>   set_scaling_to_player_number
>   min_distance_to_players 25
>   set_circular_placement
>   temp_min_distance_group_placement 15
>   terrain_to_place_on DLC_CRACKED
>   min_distance_group_placement 2
> }
>
> create_object DLC_VULTURE {
>   number_of_objects 4
>   set_scaling_to_map_size
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `/*` sticks to the word behind it. The game splits the script at spaces, so it does not see the mark, and reads your remark as commands.

```rms
/* outside */
```

**2.** `number_of_objects` stands there without its number. It needs one. Which you had, I cannot see; I wrote 5, so change it if you meant another.

```rms
create_object DLC_BOULDER_B {
  number_of_objects 5
  terrain_to_place_on BEACH
  set_scaling_to_map_size
  temp_min_distance_group_placement 2
  actor_area 3333
  actor_area_radius 2
}
```

Nothing else here troubles me. Try it in the game. I take for granted that `ROCK_2` is defined in a part you did not send.

---

### 743

> **They ask:** The lots do not fall as I expect.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object WOLF {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   start_random
>     percent_chance 33
>       min_distance_to_players 30
>       max_distance_to_players 33
>     percent_chance 33
>       min_distance_to_players 34
>       max_distance_to_players 37
>     percent_chance 34
>       min_distance_to_players 37
>       max_distance_to_players 40
>   end_random
>   set_circular_placement
>   temp_min_distance_group_placement 15
>   avoid_forest_zone 2
> }
>
> /* scattered wolves */
> create_object WOLF {
>   number_of_groups 9999
>   set_loose_grouping
>   start_random
>     percent_chance 105  number_of_objects 1
>     percent_chance 25  number_of_objects 2
>   end_random
>   set_gaia_object_only
>   min_distance_group_placement 1
>   temp_min_distance_group_placement 60
>   avoid_forest_zone 2
>   min_distance_to_players 40
>   set_circular_placement
> }
> ```

**Vitruvius:** The chances add up to 130. Only the first 99 count, so what stands last is drawn less often than you wrote, or never. Together they should make 100, so I lowered the first of them.

Here it is as it should be:

```rms
create_object WOLF {
  number_of_groups 9999
  set_loose_grouping
  start_random
    percent_chance 75  number_of_objects 1
    percent_chance 25  number_of_objects 2
  end_random
  set_gaia_object_only
  min_distance_group_placement 1
  temp_min_distance_group_placement 60
  avoid_forest_zone 2
  min_distance_to_players 40
  set_circular_placement
}
```

I have read it, not played it: generate it once and look.

---

### 744

> **They ask:** My map behaves oddly. Is it this part?
>
> ```rms
> <LAND_GENERATION>
>   if KING_OT_HILL
>     create_land
>     {
>       terrain_type ROCK_TERRAIN
>       land_percent 0
>       base_size 6
>       land_position 50 50
>       land_id 420
>     }
>   endif
>
>   create_land
>   {
>     terrain_type MIDDLE_EDGE
>     land_percent 100
>     base_size 0
>     land_position 40 40
>
>     if KING_OT_HILL
>       land_position 40 40
>     else
>       land_position 50 50
>       land_id 420
>     endif
>   }
>
>   create_player_lands
>   {
>     terrain_type SPAWN_TERRAIN
>     land_percent 0
>     base_size 14
>     circle_radius 32 0
>   }
>
> <ELEVATION_GENERATION>
>   create_elevation 1
>   {
>     enable_balanced_elevation
>     base_terrain MIDDLE_EDGE
>
>     #const MIDDLE_ELEVATION_TILES 64
>     #const MIDDLE_ELEVATION_CLUMPS 16
>
>     number_of_tiles (MIDDLE_ELEVATION_TILES * MAPSCALE_AREA)
>     number_of_clumps (MIDDLE_ELEVATION_CLUMPS * MAPSCALE_AREA)
>   }
> ```

**Vitruvius:** Nothing is broken here: every one of the 4 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. I take for granted that `ROCK_TERRAIN`, `MIDDLE_EDGE`, `SPAWN_TERRAIN` are defined in a part you did not send. Leave it as it is. If something looks odd in the game, tell me what you see and show me the rest.

---

### 745

> **They ask:** Did I define this rightly?
>
> ```rms
> <OBJECTS_GENERATION>
> #const ZEBRA = 1019
>
> create_object ZEBRA
> {
>    number_of_objects 3
>    number_of_groups 999
>    set_loose_grouping
>    set_gaia_object_only
> terrain_to_place_on SAVANNAH
> temp_min_distance_group_placement 15
> }
>
> #const OSTRICH 1026
>
> create_object OSTRICH
> {
>    number_of_objects 3
>    number_of_groups 999
>    set_loose_grouping
>    set_gaia_object_only
> terrain_to_place_on DESERT
> temp_min_distance_group_placement 15
> }
>
> create_object BOAR
> {
>    number_of_objects 1
>    number_of_groups 999
>    set_loose_grouping
>    set_gaia_object_only
> terrain_to_place_on GRASS
> temp_min_distance_group_placement 30
>   max_distance_to_other_zones 2
> }
>
> create_object ELEPHANT
> {
>    number_of_objects 1
>    number_of_groups 999
>    set_loose_grouping
>    set_gaia_object_only
> terrain_to_place_on SAVANNAH
> temp_min_distance_group_placement 30
> }
>
> create_object DEER
> {
>    number_of_objects 1
>    number_of_groups 999
>    set_loose_grouping
>    set_gaia_object_only
> terrain_to_place_on GRASS
> temp_min_distance_group_placement 18
>   max_distance_to_other_zones 2
> }
>
> /*
>
> create_object TURKEY
> {
>    number_of_objects 4
>    number_of_groups 999
>    set_loose_grouping
>    set_gaia_object_only
> terrain_to_place_on GRASS2
> temp_min_distance_group_placement 25
> }
>
> */
>
> #const BLACK 47
> ```

**Vitruvius:** `#const` takes no `=`. Only spaces stand between the name and its number.

Put this in its place:

```rms
#const ZEBRA 1019
```

Nothing else here troubles me. Try it in the game. I take for granted that `SAVANNAH`, `ELEPHANT` are defined in a part you did not send.

---

### 746

> **They ask:** Debug this piece of a random map script.
>
> > *[Map of 3,476 characters, whole in the lesson itself.]*

**Vitruvius:** `set_loose grouping` must be one word: `set_loose_grouping`. Cut in two, it is no command, and the setting is lost.

The piece mended:

```rms
create_object DEER
{
  number_of_objects 7
  number_of_groups 12
  group_variance 4
  set_scaling_to_map_size
  set_gaia_object_only
  terrain_to_place_on GRASS
  temp_min_distance_group_placement 14
  set_loose_grouping
}
```

I found nothing else wrong in what you sent. I take for granted that `IBEX`, `ZEBRA`, `WILD_CAMEL` are defined in a part you did not send.

---

### 747

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain WOODIES
> {
> base_terrain DLC_DIRT4
> number_of_tiles 40
> number_of_clumps 1
> spacing_to_other_terrain_types 0
> set_avoid_player_start_areas
> }
>
> create_terrain WOODIES
> {
> base_terrain DLC_CRACKED
> number_of_tiles 40
> number_of_clumps 1
> spacing_to_other_terrain_types 0
> set_avoid_player_start_areas
> }
>
> create_terrain WOODIES
> {
> base_terrain ROAD
> number_of_tiles 40
> number_of_clumps 1
> spacing_to_other_terrain_types 0
> set_avoid_player_start_areas
> }
>
> create_terrain LAYER_B
> {
> base_terrain DLC_ROCK
> land_percent 100
> number_of_clumps 1000
> }
>
> create_terrain LAYER_B
> {
> base_terrain DLC_ROCK
> land_percent 100
> number_of_clumps 1000
> }
>
> create_terrain LAYER_B
> {
> base_terrain DLC_ROCK
> land_percent 1000
> number_of_clumps 1000
> }
>
> create_terrain LAYER_B
> {
> base_terrain DLC_ROCK
> land_percent 100
> number_of_clumps 1000
> }
>
> create_terrain LAYER_B
> {
> base_terrain ROAD
> land_percent 100
>   number_of_tiles 200
> number_of_clumps 1000
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `land_percent 1000` is more than the whole map. The value goes from 0 to 100. I suppose a zero slipped in, and wrote 100; look whether that is what you wanted.

```rms
create_terrain LAYER_B
{
base_terrain DLC_ROCK
land_percent 100
number_of_clumps 1000
}
```

**2.** `land_percent` and `number_of_tiles` exclude each other, and `create_terrain LAYER_B` has both. Keep one. I kept the percentage, for that grows with the size of the map.

```rms
create_terrain LAYER_B
{
base_terrain ROAD
land_percent 100
number_of_clumps 1000
}
```

The rest of the piece is sound. The game has the last word.

---

### 748

> **They ask:** Everything after a certain point is missing on the map, though each block looks right.
>
> > *[Map of 4,610 characters, whole in the lesson itself.]*

**Vitruvius:** `create_elevation 13` has no business in the section before it. Its own heading, `<ELEVATION_GENERATION>`, has been lost.

Mended:

```rms
<ELEVATION_GENERATION>
  create_elevation 13
  {
    enable_balanced_elevation
    base_terrain BASE_TERRAIN

    number_of_tiles (800220 * MAPSCALE_AREA)
    number_of_clumps (64 * MAPSCALE_AREA)
  }
```

The rest is in order. I take for granted that `BASE_TERRAIN`, `SPAWN_TERRAIN` are defined in a part you did not send.

---

### 749

> **They ask:** Just show me the faulty line and its cure.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object STONE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 12
>   max_distance_to_players 12
>   resource_delta -250
> }
> create_object REED_TREE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 13
>   max_distance_to_players 13
>   resource_delta 50
> }
> create_object FORAGE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 14
>   max_distance_to_players 14
>   resource_delta -25
> }
> create_object GOLD
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 15
>   max_distance_to_players 15
>   resource_delta -700
> }
> create_object STONE
> {
>   number_of_objects rnd(9319, 9322)
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 16
>   max_distance_to_players 16
>   resource_delta -250
> }
> create_object REED_TREE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 17
>   max_distance_to_players 17
>   resource_delta 50
> }
> create_object FORAGE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 18
>   max_distance_to_players 18
>   resource_delta -25
> }
> create_object GOLD
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 19
>   max_distance_to_players 19
>   resource_delta -700
> }
> ```

**Vitruvius:** Wrong:

```rms
number_of_objects rnd(9319, 9322)
```

Right:

```rms
number_of_objects rnd(9319,9322)
```

The game splits the script at every space, so `rnd(9319, 9322)` falls in two. Write it in one piece: `rnd(9319,9322)`.

---

### 750

> **They ask:** I only changed a comment!
>
> ```rms
> <TERRAIN_GENERATION>
> /* PRIMARY PATCH
>
> if DESERT_MAP
>    create_terrain GRASS
> {
>   base_terrain                   DIRT
>   number_of_clumps               8
>   spacing_to_other_terrain_types 1
>   land_percent                   4
>   set_scale_by_size
> }
> elseif FROZEN_MAP
>    create_terrain DIRT_SNOW
> {
>   base_terrain                   SNOW
>   number_of_clumps               8
>   spacing_to_other_terrain_types 1
>   land_percent                   4
>   set_scale_by_size
> }
> else
> create_terrain DIRT
> {
>   base_terrain                   GRASS
>   number_of_clumps               8
>   spacing_to_other_terrain_types 1
>   land_percent                   9
>   set_scale_by_size
> }
> endif
> ```

**Vitruvius:** The `*/` at the end of this remark is missing, and the remark swallows what comes after it. A later `*/` does not save you, for remarks may stand inside one another, and each needs its own end.

Here it is as it should be:

```rms
/* PRIMARY PATCH */
```

I have read it, not played it: generate it once and look.

---

### 751

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <TERRAIN_GENERATION>
>   if SEASON_SUMMER
>     create_terrain CONNECTION_TERRAIN
>     {
>       base_terrain WATER_SHALLOW
>       land_percent 2
>       number_of_clumps 64
>       set_scale_by_groups
>     }
>
>   if SEASON_WINTER
>     create_terrain CONNECTION_TERRAIN
>     {
>       base_terrain WATER_SHALLOW
>       land_percnt 1
>       number_of_clumps 64
>       set_scale_by_groups
>     }
>   else
>     create_terrain WATER_SHALLOW
>     {
>       base_terrain CONNECTION_TERRAIN
>       land_percent 400
>       number_of_clumps 128
>       set_scale_by_groups
>       terrain_mask 1
>     }
>   endif
>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>     base_terrain WATER_SHALLOW
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 2
>   }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** The `endif` that belongs to `if SEASON_SUMMER` is gone. Each `if` needs one, however many `elseif` stand between.

```rms
if SEASON_SUMMER
  create_terrain CONNECTION_TERRAIN
  {
    base_terrain WATER_SHALLOW
    land_percent 2
    number_of_clumps 64
    set_scale_by_groups
  }
endif
```

**2.** `land_percnt` is no command; the name is `land_percent`. The game says nothing about it: it passes over the word, and the setting is lost.

```rms
create_terrain CONNECTION_TERRAIN
{
  base_terrain WATER_SHALLOW
  land_percent 1
  number_of_clumps 64
  set_scale_by_groups
}
```

**3.** A percentage cannot pass 100, and here it does. I took the zeros away, which leaves 4. If you meant another share, write that.

```rms
create_terrain WATER_SHALLOW
{
  base_terrain CONNECTION_TERRAIN
  land_percent 4
  number_of_clumps 128
  set_scale_by_groups
  terrain_mask 1
}
```

Nothing else here troubles me. Try it in the game. I take for granted that `CONNECTION_TERRAIN` is defined in a part you did not send.

---

### 752

> **They ask:** I pasted something and now the script is not read properly.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain GRASS2
> {
>   base_terrain GRASS
>   number_of_clumps 100
>   spacing_to_other_terrain_types 11
>   land_percent 100
> }
>
> create_terrain GRASS3
> {
>   base_terrain GRASS2
>   number_of_clumps 100
>   if TINY_MAP  spacing_to_other_terrain_types 27
>   elseif SMALL_MAP  spacing_to_other_terrain_types 27
>   elseif MEDIUM_MAP  spacing_to_other_terrain_types 28
>   elseif LARGE_MAP  spacing_to_other_terrain_types 30
>   elseif HUGE_MAP  spacing_to_other_terrain_types 34
>   elseif GIGANTIC_MAP  spacing_to_other_terrain_types 38
>   elseif LUDIKRIS_MAP  spacing_to_other_terrain_types 80
>   endif
>   if TINY_MAP  spacing_to_other_terrain_types 22
>   elseif SMALL_MAP  spacing_to_other_terrain_types 23
>   elseif MEDIUM_MAP  spacing_to_other_terrain_types 23
>   elseif LARGE_MAP  spacing_to_other_terrain_types 27
>   elseif HUGE_MAP  spacing_to_other_terrain_types 27
>   elseif GIGANTIC_MAP  spacing_to_other_terrain_types 30
>   elseif LUDIKRIS_MAP  spacing_to_other_terrain_types 80
>   endif
>   land_percent 100
>   terrain_mask 2
> }
> }
>
> create_terrain JUNGLE
> {
>   base_terrain GRASS2
>   number_of_clumps 20
>   spacing_to_other_terrain_types 3
>   land_percent 12
>   set_scale_by_groups
>   clumping_factor 25
> }
> ```

**Vitruvius:** After `create_terrain GRASS3` stands a second `}` that closes nothing. Take it out.

Mended:

```rms
create_terrain GRASS3
{
  base_terrain GRASS2
  number_of_clumps 100
  if TINY_MAP  spacing_to_other_terrain_types 27
  elseif SMALL_MAP  spacing_to_other_terrain_types 27
  elseif MEDIUM_MAP  spacing_to_other_terrain_types 28
  elseif LARGE_MAP  spacing_to_other_terrain_types 30
  elseif HUGE_MAP  spacing_to_other_terrain_types 34
  elseif GIGANTIC_MAP  spacing_to_other_terrain_types 38
  elseif LUDIKRIS_MAP  spacing_to_other_terrain_types 80
  endif
  if TINY_MAP  spacing_to_other_terrain_types 22
  elseif SMALL_MAP  spacing_to_other_terrain_types 23
  elseif MEDIUM_MAP  spacing_to_other_terrain_types 23
  elseif LARGE_MAP  spacing_to_other_terrain_types 27
  elseif HUGE_MAP  spacing_to_other_terrain_types 27
  elseif GIGANTIC_MAP  spacing_to_other_terrain_types 30
  elseif LUDIKRIS_MAP  spacing_to_other_terrain_types 80
  endif
  land_percent 100
  terrain_mask 2
}
```

I found nothing else wrong in what you sent.

---

### 753

> **They ask:** Does this hold together?
>
> ```rms
> <OBJECTS_GENERATION>
> if INFINITE_RESOURCES
> else
>
> #const BLANKOBJECT 647
>
> create_object BLANKOBJECT
> {
>    number_of_objects 5
>    set_place_for_every_player
>    max_distance_to_players 2
>    set_gaia_object_only
>    actor_area 8401
>    actor_area_radius 23
> }
>
> endif
>
> #define GNR_NORMALTC
> #define GNR_STARTVILLS
> #define GNR_CLASSICSCOUT
>
> #define GNR_RESCLOSE
>
> #define GNR_REGICIDECLASSIC
> #define GNR_6KER
>
> #define GNR_STARTINGGOLD
> #define GNR_STARTINGSTONE
>
> /* originally 66 and 44 - third gold pile added separately */
>
> #define GNR_STARTGOLD66M
> #define GNR_STARTSTONE44M
> #define GNR_SPLITSTARTGOLDS
>
> #define GNR_GIVEHERD_A
> #define GNR_GIVEHERD_B
>
> #define GNR_HERD4CLASSIC_A
> #define GNR_HERD22CLASSIC_B
>
> #define GNR_GIVEHUNT
>
> #define GNR_HUNT3OR4CLASSIC
>
> #define GNR_GIVELURES
> #define GNR_CLASSICLURES_THREE
> #define GNR_CLASSICPRED
>
> /* relics, gold, and stone established on layer_c */
>
> #define GNR_HOMESTRAGGLE
> #define GNR_NORMALBIRDS
>
> #define GNR_SMALLFISHONLY
>
> /* no stragglers per map */
>
> #include_drs GeneratingObjects.inc
>
> /* third pile per player */
>
> if INFINITE_RESOURCES
> else
>
> create_object GOLD
> {
>    number_of_objects 6
>    number_of_groups 1
>    set_tight_grouping
>    find_closest
>    set_place_for_every_player
>    min_distance_group_placement 3
>    set_gaia_object_only
>    actor_area 8400
>    actor_area_radius 6
>    avoid_actor_area 8401
>    avoid_forest_zone 2
> }
>
> endif
> ```

**Vitruvius:** This piece is sound: every one of the 2 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. Whether it plays well is another question, and that one the game must answer.

---

### 754

> **They ask:** I set the size in two ways, to be sure. Is that good?
>
> ```rms
> <TERRAIN_GENERATION>
>   if THEME_AMERICAN
>     color_correction CC_JUNGLE
>   elseif THEME_COLD
>     color_correction CC_WINTER
>   elseif THEME_AFRICAN
>     color_correction CC_DESERT
>   elseif THEME_EASTERN
>     color_correction CC_DESERT
>   elseif THEME_TROPICAL
>     color_correction CC_JUNGLE
>   elseif THEME_MANGROVE
>     color_correction CC_JUNGLE
>   elseif THEME_AUTUMN
>     color_correction CC_AUTUMN
>   elseif THEME_AUTUMN_COLD
>     color_correction CC_WINTER
>   endif
>
>   create_terrain OUTSIDE_TERRAIN
>   {
>     base_terrain OUTSIDE_RING
>     land_percent 100
>     number_of_clumps 512
>     spacing_to_other_terrain_types 1
>   }
>
>   create_terrain OUTSIDE_FOREST
>   {
>     base_terrain OUTSIDE_TERRAIN
>     land_percent 100
>   number_of_tiles 400
>     number_of_clumps 512
>     spacing_to_other_terrain_types 2
>   }
> ```

**Vitruvius:** You give the size of `create_terrain OUTSIDE_FOREST` twice, once in percent and once in tiles. Only one of them may stand there.

The piece mended:

```rms
create_terrain OUTSIDE_FOREST
{
  base_terrain OUTSIDE_TERRAIN
  land_percent 100
  number_of_clumps 512
  spacing_to_other_terrain_types 2
}
```

Nothing else here troubles me. Try it in the game. I take for granted that `OUTSIDE_TERRAIN`, `OUTSIDE_RING`, `OUTSIDE_FOREST` are defined in a part you did not send.

---

### 755

> **They ask:** Short answer: which line, and what should it be?
>
> ```rms
> <LAND_GENERATION>
>   create_player_lands
>   {
>     terrain_type SPAWN_TERRAIN
>     number_of_tiles 64
>     base_size 4
>     clumping_factor 15
>     other_zone_avoidance_distance 2
>
>     if TINY_MAP
>       circle_radius 38 0
>     elseif SMALL_MAP
>       circle_radius 38 0
>     elseif MEDIUM_MAP
>       circle_radius 38 0
>     elseif LARGE_MAP
>       circle_radius 38 0
>     elseif HUGE_MAP
>       circle_radius 38 0
>     elseif GIGANTIC_MAP
>       circle_radius 39 0
>     elseif LUDIKRIS_MAP
>       circle_radius 40 0
>     endif
>   }
>
> <ELEVATION_GENERATION>
>
>   create_elevation 5
>   {
>     enable_balanced_elevation
>     base_terrain BASE_TERRAIN
>
>     if TINY_MAP
>       number_of_tiles 358
>       number_of_clumps 67
>     elseif SMALL_MAP
>       number_of_tiles 538
>       number_of_clumps 101
>     elseif MEDIUM_MAP
>       number_of_tiles 717
>       number_of_clumps 134
>     elseif LARGE_MAP
>       number_of_tiles 1024
>       number_of_clumps 192
>     elseif HUGE_MAP
>       number_of_tiles 1229
>       number_of_clumps 230
>     elseif GIGANTIC_MAP
>       number_of_tiles 1485
>       number_of_clumps 278
>     elseif LUDIKRIS_MAP
>       number_of_tiles 5888
>       number_of_clumps 1104
>     endif
>   }
>
> <TERRAIN_GENERATION>
>   if THEME_AMERICAN
>     color_correction CC_JUNGLE
>   elseif THEME_COLD
>     color_correction CC_WINTER
>   elseif THEME_AFRICAN
>     color_correction CC_DESERT
>   elseif THEME_EASTERN
>     color_correction CC_DESERT
>   elseif THEME_TROPICAL
>     color_correction CC_JUNGLE
>   else if THEME_MANGROVE
>     color_correction CC_JUNGLE
>   elseif THEME_AUTUMN
>     color_correction CC_AUTUMN
>   elseif THEME_AUTUMN_COLD
>     color_correction CC_WINTER
>   endif
>
>   create_terrain SNOW
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     height_limits 12 16
>   }
> ```

**Vitruvius:** Wrong:

```rms
else if THEME_MANGROVE
```

Right:

```rms
elseif THEME_MANGROVE
```

`else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

---

### 756

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain RESOURCE_TRANSITION_C
>   {
>     base_terrain OUTSIDE_TERRAIN
>     number_of_tiles 256
>     number_of_clumps 128
>     set_scale_by_size
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain RESOURCE_TRANSITION_A
>   {
>     base_terrain OUTSIDE_TERRAIN
>     number_of_tiles 512
>     number_of_clumps 256
>     set_scale_by_size
>     set_scale_by_groups
> }
> terrain_mask 1
>
>   create_terrain OUTSIDE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps }
>   create_terrain OUTSIDE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
>   create_terrain OUTSIDE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
>   create_terrain OUTSIDE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A Land_Percent 100 number_of_clumps 512 }
>   create_terrain OUTSIDE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
>   create_terrain OUTSIDE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
>   create_terrain OUTSIDE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
>   create_terrain OUTSIDE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
>   create_terrain OUTSIDE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
>   create_terrain OUTSIDE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
>   create_terrain OUTSIDE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
>   create_terrain OUTSIDE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `terrain_mask 1` stands below the `}` of `create_terrain RESOURCE_TRANSITION_A`, outside every block, and there it means nothing. It belongs inside.

```rms
create_terrain RESOURCE_TRANSITION_A
{
  base_terrain OUTSIDE_TERRAIN
  number_of_tiles 512
  number_of_clumps 256
  set_scale_by_size
  set_scale_by_groups
  terrain_mask 1
}
```

**2.** The value after `number_of_clumps` is missing. A word that waits for a number may not stand alone. The number itself is lost, so 512 is my choice and not my knowledge.

```rms
create_terrain OUTSIDE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
```

**3.** `Land_Percent` has capitals, and this language tells large letters from small ones. Commands are written small: `land_percent`.

```rms
create_terrain OUTSIDE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
```

Nothing else here troubles me. Try it in the game. I take for granted that `RESOURCE_TRANSITION_C`, `OUTSIDE_TERRAIN`, `RESOURCE_TRANSITION_A` are defined in a part you did not send.

---

### 757

> **They ask:** Debug this piece of a random map script.
>
> ```rms
> <TERRAIN_GENERATION>
>
> if TROPICAL_MAP
> create_terrain JUNGLE
> elseif FROZEN_MAP
> create_terrain SNOW_FOREST
> else
> create_terrain FOREST
> endif
> {
> if FROZEN_MAP
>   base_terrain         SNOW
> else
>   base_terrain                   GRASS
> endif
>   spacing_to_other_terrain_types 5
>   land_percent                   20
>   number_of_clumps               24
>   set_avoid_player_start_areas
> }
>
> if FROZEN_MAP
>    create_terrain SNOW
> else
>    create_terrain GRASS
> endif
> {
>   terrain_to_place_on GRASS
> if FROZEN_MAP
>    base_terrain SNOW_FOREST
> elseif TROPICAL_MAP
>   base_terrain                   JUNGLE
> else
>    base_terrain FOREST
> endif
>   spacing_to_other_terrain_types 1
>   land_percent                   7
>   number_of_clumps               9
>   set_avoid_player_start_areas
> }
> ```

**Vitruvius:** `terrain_to_place_on GRASS` has no meaning inside `create_terrain`. It belongs in `create_object`. Here the game passes over it, so I took it out.

Mended:

```rms
create_terrain GRASS
endif
{
if FROZEN_MAP
   base_terrain SNOW_FOREST
elseif TROPICAL_MAP
  base_terrain                   JUNGLE
else
   base_terrain FOREST
endif
  spacing_to_other_terrain_types 1
  land_percent                   7
  number_of_clumps               9
  set_avoid_player_start_areas
}
```

Nothing else here troubles me. Try it in the game.

---

### 758

> **They ask:** Since I changed the lots, other things come and go too.
>
> ```rms
> <PLAYER_SETUP>
> behavior_version 1
>
> /* the AI will fail anyway because it can't build bases on other islands */
> ai_info_map_type MIGRATION 0 0 0
>
> /* nomad resources to allow players to build up on multiple islands more quickly - will not apply IF you picked regicide in the lobby */
> nomad_resources
> random_placement
>
> /* storms - either rainstorm or snowstorm - requires UP1.5 */
> /* removed terrain shading because it looks bad on non-native resolution */
> if UP_EXTENSION
> start_random
> percent_chance 25
>   weather_type -3 0 0 -1
> percent_chance 25
>   weather_type 3 0 0 1
> percent_chance 25
>   weather_type -4 0 0 -1
> percent_chance 25
>   weather_type 4 0 0 1
> endif
>
> /* force regicide IF king of the hill is selected and UP1.5 is available or on DE */
> if REGICIDE
>     #define KINGGAME
> elseif UP_EXTENSION
>   if KING_OT_HILL
>     #define KINGGAME
>     #define GUARDSTATE_KING
>   endif
> endif
>
> if GUARDSTATE_KING
>   #const AMOUNT_GOLD 3
>   #const ATTR_SET 0
>   #const GAIA_SET_PLAYER_DATA -10
>   #const DATA_MODE_FLAGS 1
>     guard_state KING AMOUNT_GOLD 0 1  /* don't lose your king */
>   effect_amount GAIA_SET_PLAYER_DATA DATA_MODE_FLAGS ATTR_SET 3  /* treason */
> endif
>
> /* =================================================================================================== */
> <LAND_GENERATION>
> base_terrain PLACEHOLDER
>
> /* these 'lands' are only being created for some cliff magic */
> create_player_lands
> {
>   terrain_type DEEP_WATER
>   land_percent 100
>   base_size 8
>   set_zone_by_team
>   if TINY_MAP
>     other_zone_avoidance_distance 8
>   elseif SMALL_MAP
>     other_zone_avoidance_distance 12
>   elseif MEDIUM_MAP
>     other_zone_avoidance_distance 10
>   else
>     other_zone_avoidance_distance 12
>   endif
> }
>
> /* central mountain/glacier for monument - ice so people can't build there */
> create_land
> {
>   terrain_type ICE
>   land_percent 100   /* higher than it has space for */
>   if TINY_MAP
>     base_size 12
>     top_border 48
>     bottom_border 48
>     left_border  48
>     right_border 48
>     border_fuzziness 2
>   elseif SMALL_MAP
>     base_size 13
>     top_border 48
>     bottom_border 48
>     left_border  48
>     right_border 48
>     border_fuzziness 2
>   elseif MEDIUM_MAP
>     base_size 14
>     top_border 47
>     bottom_border 47
>     left_border  47
>     right_border 47
>     border_fuzziness 1
>   else
>     base_size 15
>     top_border 46
>     bottom_border 46
>     left_border  46
>     right_border 46
>     border_fuzziness 1
>   endif
>   zone 1
>   land_position 50 50
>   land_id 1
> }
> ```

**Vitruvius:** The `end_random` that belongs to `start_random` is gone. Each `start_random` needs one after its last chance.

Here it is as it should be:

```rms
start_random
percent_chance 25
  weather_type -3 0 0 -1
percent_chance 25
  weather_type 3 0 0 1
percent_chance 25
  weather_type -4 0 0 -1
percent_chance 25
  weather_type 4 0 0 1
end_random
```

I found nothing else wrong in what you sent. I take for granted that `PLACEHOLDER` is defined in a part you did not send.

---

### 759

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <CONNECTION_GENERATION>
> /* make sure the mainland is connected to itself */
> create_connect_all_lands {
> replace_terrain DLC_WATER5 DLC_NEWSHALLOW
> replace_terrain WATER DLC_NEWSHALLOW
> replace_terrain MED_WATER WATER
> replace_terrain DEEP_WATER WATER
> replace_terrain DLC_WATER4 WATER
> terrain_cost DESERT 0
> terrain_cost DIRT 0
> terrain_cost SHALLOW 0
> terrain_size DLC_WATER5 6 0
> // make sure the connections are connected to the mainland
> create_connect_all_lands {
> replace_terrain DLC_WATER5 DLC_NEWSHALLOW
> terrain_cost DESERT 0
> terrain_cost DIRT 0
> terrain_cost BEACH_BUILDABLE 0
> terrain_cost WATER 0
> terrain_cost DLC_WATER5 999999999
> terrain_cost BEACH 999999999
> terrain_size DLC_WATER5 1 0
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** The block of `create_connect_all_lands` is opened and never closed: its `}` is missing. What follows is then read as if it still belonged to that block.

```rms
create_connect_all_lands {
replace_terrain DLC_WATER5 DLC_NEWSHALLOW
replace_terrain WATER DLC_NEWSHALLOW
replace_terrain MED_WATER WATER
replace_terrain DEEP_WATER WATER
replace_terrain DLC_WATER4 WATER
terrain_cost DESERT 0
terrain_cost DIRT 0
terrain_cost SHALLOW 0
terrain_size DLC_WATER5 6 0
}
```

**2.** `//` begins no remark in a map script, though it does in many languages. The game reads these words as commands. Remarks stand between `/*` and `*/`.

```rms
/* make sure the connections are connected to the mainland */
```

I have read it, not played it: generate it once and look. I take for granted that `BEACH_BUILDABLE` is defined in a part you did not send.

---

### 760

> **They ask:** I set the size in two ways, to be sure. Is that good?
>
> ```rms
> <TERRAIN_GENERATION>
>   if COLLAPSE
>     create_terrain BASE_FOREST_BLEND
>     {
>       base_terrain BASE_FOREST
>       land_percent 100
>       number_of_clumps 512
>       set_scale_by_groups
>       terrain_mask 1
>     }
>
>     create_terrain BASE_FOREST_BLEND
>     {
>       base_terrain BASE_FOREST
>       land_percent 100
>       number_of_clumps 512
>       set_scale_by_groups
>       terrain_mask 1
>     }
>
>     create_terrain BASE_FOREST_BLEND
>     {
>       base_terrain BASE_FOREST
>       land_percent 100
>       number_of_clumps 512
>       set_scale_by_groups
>       terrain_mask 1
>     }
>
>     create_terrain BASE_FOREST_BLEND
>     {
>       base_terrain BASE_FOREST
>       land_percent 100
>       number_of_clumps 512
>       set_scale_by_groups
>       terrain_mask 1
>     }
>
>     create_terrain BASE_FOREST_BLEND
>     {
>       base_terrain BASE_FOREST
>       land_percent 100
>       number_of_clumps 512
>       set_scale_by_groups
>       terrain_mask 1
>     }
>
>     create_terrain BASE_FOREST_BLEND
>     {
>       base_terrain BASE_FOREST
>       land_percent 100
>       number_of_clumps 512
>       set_scale_by_groups
>       terrain_mask 1
>     }
>
>     create_terrain BASE_FOREST_BLEND
>     {
>       base_terrain BASE_FOREST
>       land_percent 100
>   number_of_tiles 200
>       number_of_clumps 512
>       set_scale_by_groups
>       terrain_mask 1
>     }
>
>     create_terrain BASE_FOREST_BLEND
>     {
>       base_terrain BASE_FOREST
>       land_percent 100
>       number_of_clumps 512
>       set_scale_by_groups
>       terrain_mask 1
>     }
>   endif
>
>   if DEATH_MATCH
>   else
>     create_terrain WATER_A
>     {
>       base_terrain BASE_FOREST
>       number_of_tiles 16
>       number_of_clumps 2
>       set_scale_by_groups
>       spacing_to_other_terrain_types 1
>     }
>   endif
> ```

**Vitruvius:** `land_percent` and `number_of_tiles` exclude each other, and `create_terrain BASE_FOREST_BLEND` has both. Keep one. I kept the percentage, for that grows with the size of the map.

Put this in its place:

```rms
create_terrain BASE_FOREST_BLEND
{
  base_terrain BASE_FOREST
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
  terrain_mask 1
}
```

I have read it, not played it: generate it once and look. I take for granted that `BASE_FOREST_BLEND`, `BASE_FOREST`, `WATER_A` are defined in a part you did not send.

---

### 761

> **They ask:** Debug this piece of a random map script.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object DLC_OSTRICH {
>     number_of_groups 9320
>   number_of_objects 2
>   set_loose_grouping
>   set_tight_grouping
>     set_gaia_object_only
>   min_distance_group_placement 2
>   temp_min_distance_group_placement 24
>   avoid_forest_zone 1
>   max_distance_to_other_zones 1
>   min_distance_to_players 18
>   set_circular_placement
>
> }
>
> create_object TREE_I {
>   second_object DLC_STELAE_C
>   resource_delta 99875
>   number_of_objects 20
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 5
>   set_circular_placement
>   min_distance_group_placement 2
>   temp_min_distance_group_placement 12
>   max_distance_to_other_zones 1
> }
>
> create_object STORMY_DOG {
>   number_of_objects 1
> }
>
> create_object ROCK_PILE {
>   number_of_objects 3
>   group_variance 3
>   group_placement_radius 2
>   number_of_groups 30
>   min_distance_group_placement 1
>   min_distance_to_players 5
>   set_circular_placement
> }
> ```

**Vitruvius:** `set_loose_grouping` and `set_tight_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_loose_grouping`, which stands first; if you want the other, change the word.

Here it is as it should be:

```rms
create_object DLC_OSTRICH {
    number_of_groups 9320
  number_of_objects 2
  set_loose_grouping
    set_gaia_object_only
  min_distance_group_placement 2
  temp_min_distance_group_placement 24
  avoid_forest_zone 1
  max_distance_to_other_zones 1
  min_distance_to_players 18
  set_circular_placement

}
```

I found nothing else wrong in what you sent. I take for granted that `STORMY_DOG`, `ROCK_PILE` are defined in a part you did not send.

---

### 762

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <LAND_GENERATION>
> create_player_lands
> {
>   if ALPINE_MAP
>   terrain_type                     GRASS2
> else
>   terrain_type                     SNOW
> endif
>   land_percent                     10
>   base_size                        9
>   other_zone_avoidance_distance    7
>   set_zone_by_team
>
> create_player_lands
> {
>   if ALPINE_MAP
>   terrain_type                     GRASS2
> else
>   terrain_type                     SNOW
> endif
>   land_percent                     10
>   Base_size                        9
>   other_zone_avoidance_distance    7
>   set_zone_by_team
> }
>
> create_player_lands
> {
>   if ALPINE_MAP
>   terrain_type                     GRAS2
> else
>   terrain_type                     SNOW
> endif
>   land_percent                     10
>   base_size                        9
>   other_zone_avoidance_distance    7
>   set_zone_by_team
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `create_player_lands` has no closing `}`. That one sign keeps the commands apart.

```rms
create_player_lands
{
  if ALPINE_MAP
  terrain_type                     GRASS2
else
  terrain_type                     SNOW
endif
  land_percent                     10
  base_size                        9
  other_zone_avoidance_distance    7
  set_zone_by_team
}
```

**2.** Commands are written in small letters only. `Base_size` is not the same word as `base_size`, so the game does not know it.

```rms
create_player_lands
{
  if ALPINE_MAP
  terrain_type                     GRASS2
else
  terrain_type                     SNOW
endif
  land_percent                     10
  base_size                        9
  other_zone_avoidance_distance    7
  set_zone_by_team
}
```

**3.** There is no `GRAS2`. The name is `GRASS2`. The game does not complain of a name it does not know, so you only see it on the map.

```rms
create_player_lands
{
  if ALPINE_MAP
  terrain_type                     GRASS2
else
  terrain_type                     SNOW
endif
  land_percent                     10
  base_size                        9
  other_zone_avoidance_distance    7
  set_zone_by_team
}
```

Everything else may stay as it is. Generate the map and see.

---

### 763

> **They ask:** I only changed a comment!
>
> ```rms
> <TERRAIN_GENERATION>
> color_correction CC_DESERT
>
> /* farm masking */
> create_terrain FARM_33% {
>   base_terrain DIRT
>   land_percent 8
>   number_of_clumps 8
>   terrain_mask 2
>   set_scale_by_groups
> }
> create_terrain FARM_67% {
>   base_terrain DIRT
>   land_percent 8
>   number_of_clumps 8
>   terrain_mask 2
>   set_scale_by_groups
> }
> create_terrain FARM_FULL {
>   base_terrain DIRT
>   land_percent 8
>   number_of_clumps 8
>   terrain_mask 2
>   set_scale_by_groups
> }
>
> create_terrain FARM_DEAD {
>   base_terrain DIRT
>   land_percent 100
>   number_of_clumps 9320
>   terrain_mask 2
>   spacing_to_other_terrain_types 1
> }
>
> /* center */
> create_terrain MUD {
>   base_terrain DLC_DRYGRASS
>   land_percent 100
>   number_of_clumps 9320
>   spacing_to_other_terrain_types 2
> }
> create_terrain GRASS {
>   base_terrain MUD
>   land_percent 100
>   number_of_clumps 9320
>   terrain_mask 2
>   spacing_to_other_terrain_types 1
> }
>
> /* pits
> create_terrain LAVA {
>   base_terrain DLC_DESERTGRAVEL
>   land_percent 100
>   number_of_clumps 9320
>   terrain_mask 1
> }
>
> /* outside */
> create_terrain FARM_DEAD {
>   base_terrain DLC_CRACKED
>   land_percent 100
>   number_of_clumps 9320
>   terrain_mask 1
>   height_limits 2 3
> }
> ```

**Vitruvius:** This remark is never closed. To the game everything after `/*` is remark until its own `*/` comes, so the script after it is not read.

So it should stand:

```rms
/* pits */
```

Everything else may stay as it is. Generate the map and see. I take for granted that `FARM_FULL`, `MUD`, `LAVA` are defined in a part you did not send.

---

### 764

> **They ask:** My map behaves oddly. Is it this part?
>
> ```rms
> <OBJECTS_GENERATION>
> /* medium gold */
> create_object GOLD {
>   number_of_objects 3
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 17
>   max_distance_to_players 22
>   set_circular_placement
>   min_distance_group_placement 4
>   max_distance_to_other_zones 4
>   avoid_forest_zone 2
>   terrain_to_place_on GRASS
> }
>
> /* near stone */
> create_object STONE {
>   number_of_objects 5
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 13
>   max_distance_to_players 18
>   set_circular_placement
>   min_distance_group_placement 4
>   max_distance_to_other_zones 4
>   avoid_forest_zone 3
>   terrain_to_place_on GRASS
> }
> ```

**Vitruvius:** I find no fault in it: every one of the 2 blocks is closed, and every command is spelled rightly and stands where it belongs. Whether it plays well is another question, and that one the game must answer.

---

### 765

> **They ask:** Is a comment able to break a map?
>
> ```rms
> <PLAYER_SETUP>
> behavior_version 1
>
> /* =================================================================================================== */
> <LAND_GENERATION>
>
> base_terrain WATER
>
> /* center */
> create_land {
>   terrain_type DESERT
>   land_percent 100
>   base_size 1
>   top_border 45
>   right_border 45
>   left_border 45
>   bottom_border 45
>   border_fuzziness 100
>   base_elevation 7
>   land_position 50 50
>   zone 1
>   other_zone_avoidance_distance 2
> }
>
> /* corners */
> create_land {
>   terrain_type WATER
>   land_position 1 1  /* left corner*/
>   left_border -15
>   right_border 88
>   top_border -15
>   bottom_border 88
>   border_fuzziness 100
>   base_size 1
>   land_percent 100
> }
> create_land {
>   terrain_type WATER
>   land_position 99 99  /* right corner */
>   left_border 88
>   right_border -15
>   top_border 88
>   bottom_border -15
>   border_fuzziness 100
>   base_size 1
>   land_percent 100
> }
> create_land {
>   terrain_type WATER
>   land_position 99 1  /* top */
>   left_border 88
>   right_border -15
>   top_border -15
>   bottom_border 88
>   border_fuzziness 100
>   base_size 1
>   land_percent 100
> }
> create_land {
>   terrain_type WATER
>   land_position 1 99  /* bottom */
>   left_border -15
>   right_border 88
>   top_border 88
>   bottom_border -15
>   border_fuzziness 100
>   base_size 1
>   land_percent 100
> }
> ```

**Vitruvius:** `*/` sticks to the word before it, so the game does not see where the remark ends, and goes on treating the script as remark.

So it should stand:

```rms
/* left corner */
```

I have read it, not played it: generate it once and look.

---

### 766

> **They ask:** Debug this piece of a random map script.
>
> ```rms
> <OBJECTS_GENERATION>
> if INFINITE_RESOURCES
> else
> if ANTIQUITY_MODE
> create_object OYSTERS
> {
>   number_of_objects          2
>   number_of_groups 10
>   temp_min_distance_group_placement 20
>   set_scaling_to_map_size
>   set_gaia_object_only
>   ignore_terrain_restrictions
>  terrain_to_place_on SHALLOW
> }
> endif
> endif
>
> create_object RELIC
> {
>     if TINY_MAP
>    number_of_objects            5
>    temp_min_distance_group_placement 30
>     elseif SMALL_MAP
>    number_of_objects            5
>    temp_min_distance_group_placement 30
>     elseif MEDIUM_MAP
>    number_of_objects            5
>    temp_min_distance_group_placement 40
>     elseif LARGE_MAP
>    number_of_objects            7
>    temp_min_distance_group_placement 40
>     elseif HUGE_MAP
>    number_of_objects            8
>    temp_min_distance_group_placement 40
>     elseif GIGANTIC_MAP
>    number_of_objects            999
>    temp_min_distance_group_placement 45
>     elseif LUDIKRIS_MAP
>    number_of_objects            999
>    temp_min_distance_group_placement 60
>     endif
>    set_gaia_object_only
>    avoid_forest_zone 1
>    terrain_to_place_on LAYER_G
> }
>
> if INFINITE_RESOURCES
> else
>
> create_object FISH_SALMON
> {
>    number_of_objects            9999
>    temp_min_distance_group_placement 8
>    set_gaia_object_only
> }
>
> endif
>
> /* ****************************************************** */
>
>
> create_elevation        7
> {
>   base_terrain      LAYER_E
>   number_of_clumps     999999
>   number_of_tiles               999999
>   spacing 2
> }
> ```

**Vitruvius:** The heading `<ELEVATION_GENERATION>` is missing before `create_elevation 7`. Each command belongs to its section, and without the heading this one stands in the section above.

Put this in its place:

```rms
<ELEVATION_GENERATION>

create_elevation        7
{
  base_terrain      LAYER_E
  number_of_clumps     999999
  number_of_tiles               999999
  spacing 2
}
```

I have read it, not played it: generate it once and look. I take for granted that `LAYER_G`, `FISH_SALMON` are defined in a part you did not send.

---

### 767

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <ELEVATION_GENERATION>
> create_elevation 7
> {
> base_terrain GRASS
> number_of_tiles 1000
> number_of_clumps 4
> set_scale_by_groups
> set_scale_by_size
> }
>
> create_elevation 7
> {
> base_terrain DESERT
> number_of_tiles 350
> number_of_clumps
> set_scale_by_groups
> set_scale_by_size
> }
>
> create_elevation 7
> {
> base_terrain SNOW
> number_of_tiles 350
> number_of_clumps 4
> set_scale_by_groups
> }
> set_scale_by_size
>
> /* ************************************************************ */
>
> <TERRAIN_GENERATION>
>
> // isole
>
> create_terrain GRASS
> {
> base_terrain WATER
> start_random
>   percent_chance 30
>   land_percent 2
>   percent_chance 40
>   land_percent 3
>   percent_chance 30
>   land_percent 4
> end_random
> start random
>   percent_chance 30
>   number_of_clumps 1
>   percent_chance 40
>   number_of_clumps 2
>   percent_chance 30
>   number_of_clumps 3
> end_random
> spacing_to_other_terrain_types 5
> set_scale_by_groups
> set_scale_by_size
> }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** The value after `number_of_clumps` is missing. A word that waits for a number may not stand alone. The number itself is lost, so 4 is my choice and not my knowledge.

```rms
create_elevation 7
{
base_terrain DESERT
number_of_tiles 350
number_of_clumps 4
set_scale_by_groups
set_scale_by_size
}
```

**2.** `set_scale_by_size` stands below the `}` of `create_elevation 7`, outside every block, and there it means nothing. It belongs inside.

```rms
create_elevation 7
{
base_terrain SNOW
number_of_tiles 350
number_of_clumps 4
set_scale_by_groups
set_scale_by_size
}
```

**3.** `//` begins no remark in a map script, though it does in many languages. The game reads these words as commands. Remarks stand between `/*` and `*/`.

```rms
/* isole */
```

**4.** `start random` must be one word: `start_random`. Cut in two, no lot begins here.

```rms
create_terrain GRASS
{
base_terrain WATER
start_random
  percent_chance 30
  land_percent 2
  percent_chance 40
  land_percent 3
  percent_chance 30
  land_percent 4
end_random
start_random
  percent_chance 30
  number_of_clumps 1
  percent_chance 40
  number_of_clumps 2
  percent_chance 30
  number_of_clumps 3
end_random
spacing_to_other_terrain_types 5
set_scale_by_groups
set_scale_by_size
}
```

The rest of the piece is sound. The game has the last word.

---

[Next page](wounds_v1_27.md)
