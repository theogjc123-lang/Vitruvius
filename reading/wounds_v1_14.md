# Bug and cure: real maps, broken and mended, page 14 of 35

### 388

> **They ask:** Debug this piece of a random map script.
>
> ```rms
> <OBJECTS_GENERATION>
> if DEATH_MATCH
> elseif INFINITE_RESOURCES
> else
>
> create_object DEER
> {
>   number_of_groups 250
>   number_of_objects 3
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   temp_min_distance_group_placement 18
>   max_distance_to_other_zones 4
>   terrain_to_place_on DLC_JUNGLELEAVES
> }
>
> endif
>
> if EMPIRE_WARS
> elseif DEATH_MATCH
> elseif INFINITE_RESOURCES
> else
>
> create_object DLC_RAINTREE
> {
>   number_of_clumps 6
>   number_of_objects             2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players       4
>   max_distance_to_players       5
>   min_distance_group_placement  2
> }
> create_object DLC_RAINTREE
> {
>   number_of_objects             3
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players       6
>   max_distance_to_players       8
>   min_distance_group_placement  2
> }
>
> endif
>
> create_object MACAW
> {
>    number_of_objects         4
>    set_scaling_to_map_size
> }
>
> create_object DLC_MANGROVE_TREE
> {
>   number_of_objects          26
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players    12
>  terrain_to_place_on DLC_WATER5
>   avoid_forest_zone 2
> }
> ```

**Vitruvius:** In `create_object DLC_RAINTREE` stands `number_of_clumps 6`, a word for `create_terrain` or `create_elevation`. `create_object` does not know it.

Mended:

```rms
create_object DLC_RAINTREE
{
  number_of_objects             2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players       4
  max_distance_to_players       5
  min_distance_group_placement  2
}
```

Everything else may stay as it is. Generate the map and see.

---

### 389

> **They ask:** Only the wrong line and the right one, please.
>
> ```rms
> <ELEVATION_GENERATION>
> create_elevation        4
> {
> if DESERT_MAP
>   base_terrain                DESERT
> else
>   base_terrain                DIRT
> endif
>   number_of_clumps     15
>   start_random
>   percent_chance 50
>   number_of_tiles     800
>   percent_chance 50
>   number_of_tiles     1600
>   end_random
>   set_scale_by_groups
>   set_scale_by_size
> }
>
> create_elevation        4
> {
> if DESERT_MAP
>   base_terrain                DESERT
> else
>   base_terrain                DIRT
> endif
>   number_of_clumps     15
>   start random
>   percent_chance 50
>   number_of_tiles     800
>   percent_chance 50
>   number_of_tiles     1600
>   end_random
>   set_scale_by_groups
>   set_scale_by_size
> }
> ```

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

### 390

> **They ask:** My editor marks a bracket in red, but I do not see why.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object ELITE_SKIRMISHER {
>   number_of_objects 12
>   place_on_specific_land_id 2
>   find_closest
>   max_distance_to_players 8
>   set_circular_placement
>   set_gaia_object_only
>   set_gaia_unconvertible
>   temp_min_distance_group_placement 2
>   avoid_forest_zone 2
> }
>
> /* scattered stuff */
>
> create_object DOCK {
>   number_of_objects 9320
>   min_distance_to_players 12
>   set_gaia_object_only
>   temp_min_distance_group_placement 10
>   min_distance_group_placement 2
> }
>
> create_object NEW_TRADE_WORKSHOP {
>   number_of_objects 9320
>   min_distance_to_players 20
>   avoid_actor_area 1020
>   avoid_forest_zone 1
>   max_distance_to_other_zones 3
>   set_gaia_object_only
>   temp_min_distance_group_placement 34
>   min_distance_group_placement 4
> }
> }
> ```

**Vitruvius:** Count the braces at `create_object NEW_TRADE_WORKSHOP`: one is opened and two are closed.

The piece mended:

```rms
create_object NEW_TRADE_WORKSHOP {
  number_of_objects 9320
  min_distance_to_players 20
  avoid_actor_area 1020
  avoid_forest_zone 1
  max_distance_to_other_zones 3
  set_gaia_object_only
  temp_min_distance_group_placement 34
  min_distance_group_placement 4
}
```

I have read it, not played it: generate it once and look. I take for granted that `NEW_TRADE_WORKSHOP` is defined in a part you did not send.

---

### 391

> **They ask:** Give me a full list of what is broken, and the cure for each.
>
> > *[Map of 3,397 characters, whole in the lesson itself.]*

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** The `*/` at the end of this remark is missing, and the remark swallows what comes after it. A later `*/` does not save you, for remarks may stand inside one another, and each needs its own end.

```rms
/* scattered gold and stone  */
```

**2.** `set_tight grouping` must be one word: `set_tight_grouping`. Cut in two, it is no command, and the setting is lost.

```rms
create_object GOLD {
  if TINY_MAP
    number_of_objects 3
    number_of_groups 4
    temp_min_distance_group_placement 30
  elseif SMALL_MAP
    number_of_objects 3
    number_of_groups 4
    temp_min_distance_group_placement 30
  elseif MEDIUM_MAP
    number_of_objects 3
    number_of_groups 6
    temp_min_distance_group_placement 30
  elseif LARGE_MAP
    number_of_objects 3
    number_of_groups 6
    temp_min_distance_group_placement 30
  elseif HUGE_MAP
    number_of_objects 4
    number_of_groups 8
    temp_min_distance_group_placement 30
  elseif GIGANTIC_MAP
    number_of_objects 4
    number_of_groups 10
    temp_min_distance_group_placement 30
  elseif LUDIKRIS_MAP
     number_of_objects 4
     number_of_groups 30
     temp_min_distance_group_placement 44
  endif
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 40
  set_circular_placement
  avoid_actor_area 6666
  avoid_actor_area 6667
  avoid_actor_area 606
  actor_area 66
  actor_area_radius 5
  min_distance_group_placement 6
  terrain_to_place_on DIRT
}
```

**3.** `if TINY_MAP` is opened and never closed: `endif` is missing. Without it the condition goes on, and where it is false the game skips far more than you meant.

```rms
create_object STONE {
  if TINY_MAP
    number_of_objects 2
    number_of_groups 4
    temp_min_distance_group_placement 30
  elseif SMALL_MAP
    number_of_objects 2
    number_of_groups 4
    temp_min_distance_group_placement 30
  elseif MEDIUM_MAP
    number_of_objects 3
    number_of_groups 6
    temp_min_distance_group_placement 30
  elseif LARGE_MAP
    number_of_objects 4
    number_of_groups 6
    temp_min_distance_group_placement 30
  elseif HUGE_MAP
    number_of_objects 4
    number_of_groups 8
    temp_min_distance_group_placement 30
  elseif GIGANTIC_MAP
    number_of_objects 4
    number_of_groups 9320
    temp_min_distance_group_placement 30
  elseif LUDIKRIS_MAP
    number_of_objects 4
    number_of_groups 9320
    temp_min_distance_group_placement 44
  endif
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 40
  set_circular_placement
  avoid_actor_area 6666
  avoid_actor_area 6667
  avoid_actor_area 606
  actor_area 67
  actor_area_radius 5
  min_distance_group_placement 6
  terrain_to_place_on DIRT
}
```

**4.** There is one `}` too many: the block of `create_object DLC_VULTURE` is already closed when it comes.

```rms
create_object DLC_VULTURE {
  number_of_objects 6
  set_scaling_to_map_size
}
```

Nothing else here troubles me. Try it in the game. I take for granted that `EASTERN_SWORDSMAN` is defined in a part you did not send.

---

### 392

> **They ask:** Is my comment style correct?
>
> ```rms
> <OBJECTS_GENERATION>
> // near forage
> create_object BERRY_TYPE
> {
>   number_of_objects 6
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 8
>   max_distance_to_players 10
>   set_circular_placement
>   min_distance_group_placement 4
>   avoid_forest_zone 1
> }
>
> /* near gold */
> create_object GOLD
> {
>   number_of_objects 7
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 14
>   set_circular_placement
>   min_distance_group_placement 4
>   avoid_forest_zone 1
> }
> ```

**Vitruvius:** That is a remark as C or XS writes it. Here only `/* ... */` is one, with spaces inside the marks.

So it should stand:

```rms
/* near forage */
```

I found nothing else wrong in what you sent. I take for granted that `BERRY_TYPE` is defined in a part you did not send.

---

### 393

> **They ask:** Does this hold together?
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain SPAWN_BLEND_A
>   {
>     base_terrain SPAWN_TERRAIN
>     land_percent 4
>     number_of_clumps 6
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain SPAWN_BLEND_B
>   {
>     base_terrain SPAWN_TERRAIN
>     land_percent 2
>     number_of_clumps 8
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain SPAWN_BLEND_C
>   {
>     base_terrain SPAWN_TERRAIN
>     land_percent 6
>     number_of_clumps 8
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain SNOW_LIGHT
>   {
>     base_terrain SPAWN_TERRAIN
>     land_percent 1
>     number_of_clumps 8
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain SNOW_LIGHT
>   {
>     base_terrain SPAWN_TERRAIN
>     land_percent 2
>     number_of_clumps 8
>     set_scale_by_groups
>     terrain_mask 1
>   }
> ```

**Vitruvius:** Nothing is broken here: every one of the 5 blocks is closed, and every command is spelled rightly and stands where it belongs. I take for granted that `SPAWN_BLEND_A`, `SPAWN_TERRAIN`, `SPAWN_BLEND_B`, `SPAWN_BLEND_C` are defined in a part you did not send. If the map still misbehaves, the cause lies in another part: send me that one too.

---

### 394

> **They ask:** Please find the mistake.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     spacing_to_other_terrain_types 2
>     beach_terrain BEACH_TERRAIN
>   }
>
>   create_terrain COASTAL_TERRAIN
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 2
>     number_of_clumps 128
>     beach_terrain BEACH_TERRAIN
>     terrain_mask 2
>   }
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain PLACEHOLDER_TERRAIN_A
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     beach_terrain BEACH_TERRAIN
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     spacing_to_other_terrain_types 2
>   }
>
>   create_terrain COASTAL_TERRAIN
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 1
>     number_of_clumps 64
>     beach_terrain BEACH_TERRAIN
>     terrain_mask 2
>   }
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain PLACEHOLDER_TERRAIN_A
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     beach_terrain BEACH_TERRAIN
>   }
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain PLACEHOLDER_TERRAIN_A
>     land_percent 1000
>     number_of_clumps 512
>     set_scale_by_groups
>     beach_terrain BEACH_TERRAIN
>   }
> ```

**Vitruvius:** A percentage cannot pass 100, and here it does. I took the zeros away, which leaves 100. If you meant another share, write that.

Put this in its place:

```rms
create_terrain BASE_TERRAIN
{
  base_terrain PLACEHOLDER_TERRAIN_A
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
  beach_terrain BEACH_TERRAIN
}
```

Nothing else here troubles me. Try it in the game. I take for granted that `BASE_TERRAIN`, `BEACH_TERRAIN`, `COASTAL_TERRAIN` are defined in a part you did not send.

---

### 395

> **They ask:** Short answer: which line, and what should it be?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object DLC_GOOSE {
>   number_of_groups 5
>   set_scaling_to_map_size
>   set_gaia_object_only
>   temp_min_distance_group_placement 12
>   terrain_to_place_on DLC_WETBEACH
>   min_distance_to_players 30
>   set_circular_placement
> }
> create_object DLC_GOOSE {
>   number_of_groups 4
>   set_scaling_to_map_size
>   set_gaia_object_only
>   temp_min_distance_group_placement 13
>   terrain_to_place_on ICYSHORE
>   min_distance_to_players 30
>   set_circular_placement
> }
> create_object DLC_GOOSE {
>   number_of_groups 4
>   set_scaling_to_map_size
>   set_gaia_object_only
>   temp_min_distance_group_placement 13
>   terrain_to_place_on BEACH_WHITE
>   min_distance_to_players 30
>   set_circular_placement
> }
>
> /* birds */
> create_object BIRD_TYPE_A {
>   number_of_objects rnd(1, 3)
>   set_scaling_to_map_size
> }
> create_object BIRD_TYPE_B {
>   number_of_objects 1
>   set_scaling_to_map_size
> }
> create_object BIRD_TYPE_C {
>   number_of_objects 1
>   set_scaling_to_map_size
> }
> create_object BIRD_TYPE_D {
>   number_of_objects 1
>   set_scaling_to_map_size
> }
> create_object BIRD_TYPE_E {
>   number_of_objects 1
>   set_scaling_to_map_size
> }
> ```

**Vitruvius:** Wrong:

```rms
number_of_objects rnd(1, 3)
```

Right:

```rms
number_of_objects rnd(1,3)
```

The game splits the script at every space, so `rnd(1, 3)` falls in two. Write it in one piece: `rnd(1,3)`.

---

### 396

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <OBJECTS_GENERATION>
> /* near stone
> create_object STONE {
>   number_of_objects 3
>   number_of_groups 2
>   group_placement_radius 1
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 15
>   max_distance_to_players 10
>   set_circular_placement
>   min_distance_group_placement 3
>   max_distance_to_other_zones 4
>   temp_min_distance_group_placement 8
>   avoid_forest_zone 3
>   avoid_actor_area 6730
> }
>
> // relics
> create_object RELIC {
>   terrain_to_place_on DIRT3
>   min_distance_group_placement 1
>   if TINY_MAP
>     number_of_objects 5
>     Temp_Min_Distance_Group_Placement 11
>   elseif SMALL_MAP
>     number_of_objects 5
>     temp_min_distance_group_placement 12
>   elseif MEDIUM_MAP
>     number_of_objects 5
>     temp_min_distance_group_placement 13
>   elseif LARGE_MAP
>     number_of_objects 7
>     temp_min_distance_group_placement 14
>   elseif HUGE_MAP
>     number_of_objects 8
>     temp_min_distance_group_placement 15
>   else
>     number_of_objects 999
>     temp_min_distance_group_placement 35
>   endif
> }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** The `*/` at the end of this remark is missing, and the remark swallows what comes after it. A later `*/` does not save you, for remarks may stand inside one another, and each needs its own end.

```rms
/* near stone */
```

**2.** `STONE` must lie at least 15 tiles from the players and at most 10. No tile does both, so none is placed. The two numbers have changed places.

```rms
create_object STONE {
  number_of_objects 3
  number_of_groups 2
  group_placement_radius 1
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 15
  set_circular_placement
  min_distance_group_placement 3
  max_distance_to_other_zones 4
  temp_min_distance_group_placement 8
  avoid_forest_zone 3
  avoid_actor_area 6730
}
```

**3.** That is a remark as C or XS writes it. Here only `/* ... */` is one, with spaces inside the marks.

```rms
/* relics */
```

**4.** Commands are written in small letters only. `Temp_Min_Distance_Group_Placement` is not the same word as `temp_min_distance_group_placement`, so the game does not know it.

```rms
create_object RELIC {
  terrain_to_place_on DIRT3
  min_distance_group_placement 1
  if TINY_MAP
    number_of_objects 5
    temp_min_distance_group_placement 11
  elseif SMALL_MAP
    number_of_objects 5
    temp_min_distance_group_placement 12
  elseif MEDIUM_MAP
    number_of_objects 5
    temp_min_distance_group_placement 13
  elseif LARGE_MAP
    number_of_objects 7
    temp_min_distance_group_placement 14
  elseif HUGE_MAP
    number_of_objects 8
    temp_min_distance_group_placement 15
  else
    number_of_objects 999
    temp_min_distance_group_placement 35
  endif
}
```

Everything else may stay as it is. Generate the map and see.

---

### 397

> **They ask:** Read this and tell me what the game will stumble over.
>
> ```rms
> <LAND_GENERATION>
> create_land {
>   terrain_type GRAVEL
>   land_percent 100
>   if TINY_MAP base_size 12
>   else base_size 14
>   endif
>   land_position 61 15
>   bottom_border 70
>   right_border 12
>   left_border 33
>   top_border -10
>   border_fuzziness 10
>   clumping_factor 5
>   zone 1
>   other_zone_avoidance_distance 2
>   base_elevation 12
>   if 2_PLAYER_GAME
>     if T1_LEFT assign_to_player 1
>     elseif T1_RIGHT assign_to_player 2
>     endif
>   elseif 2V2_VERTICAL
>     if T1_LEFT assign_to AT_TEAM 1 0 0
>     elseif T1_RIGHT assign_to AT_TEAM 2 0 0
>     endif
>   elseif 3V3
>     if T1_LEFT assign_to AT_TEAM 1 0 0
>     elseif T1_RIGHT assign_to AT_TEAM 2 0 0
>     endif
>   elseif 4V4
>     if T1_LEFT assign_to AT_TEAM 1 0 0
>     else if T1_RIGHT assign_to AT_TEAM 2 0 0
>     endif
>   elseif ASSIGN_LAND_1 assign_to AT_TEAM -10 0 0
>   else land_id 12
>   endif
> }
>
> create_land {
>   terrain_type WET_GRAVEL
>   land_percent 100
>   if TINY_MAP base_size 12
>   else base_size 14
>   endif
>   land_position 85 41
>   left_border 70
>   top_border 12
>   bottom_border 33
>   right_border -10
>   border_fuzziness 10
>   clumping_factor 5
>   zone 2
>   other_zone_avoidance_distance 2
>   base_elevation 12
>   if 2_PLAYER_GAME
>     if T1_LEFT assign_to_player 2
>     elseif T1_RIGHT assign_to_player 1
>     endif
>   elseif 2V2_VERTICAL
>     if T1_LEFT assign_to AT_TEAM 2 0 0
>     elseif T1_RIGHT assign_to AT_TEAM 1 0 0
>     endif
>   elseif 3V3
>     if T1_LEFT assign_to AT_TEAM 2 0 0
>     elseif T1_RIGHT assign_to AT_TEAM 1 0 0
>     endif
>   elseif 4V4
>     if T1_LEFT assign_to AT_TEAM 2 0 0
>     elseif T1_RIGHT assign_to AT_TEAM 1 0 0
>     endif
>   elseif ASSIGN_LAND_2 assign_to AT_TEAM -10 0 0
>   else land_id 12
>   endif
> }
> ```

**Vitruvius:** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

The piece mended:

```rms
create_land {
  terrain_type GRAVEL
  land_percent 100
  if TINY_MAP base_size 12
  else base_size 14
  endif
  land_position 61 15
  bottom_border 70
  right_border 12
  left_border 33
  top_border -10
  border_fuzziness 10
  clumping_factor 5
  zone 1
  other_zone_avoidance_distance 2
  base_elevation 12
  if 2_PLAYER_GAME
    if T1_LEFT assign_to_player 1
    elseif T1_RIGHT assign_to_player 2
    endif
  elseif 2V2_VERTICAL
    if T1_LEFT assign_to AT_TEAM 1 0 0
    elseif T1_RIGHT assign_to AT_TEAM 2 0 0
    endif
  elseif 3V3
    if T1_LEFT assign_to AT_TEAM 1 0 0
    elseif T1_RIGHT assign_to AT_TEAM 2 0 0
    endif
  elseif 4V4
    if T1_LEFT assign_to AT_TEAM 1 0 0
    elseif T1_RIGHT assign_to AT_TEAM 2 0 0
    endif
  elseif ASSIGN_LAND_1 assign_to AT_TEAM -10 0 0
  else land_id 12
  endif
}
```

I have read it, not played it: generate it once and look. I take for granted that `GRAVEL`, `WET_GRAVEL` are defined in a part you did not send.

---

### 398

> **They ask:** Something is incomplete here.
>
> ```rms
> <OBJECTS_GENERATION>
> if EMPIRE_WARS
>
> create_object BLANKOBJECT
> {
>   set_place_for_every_player
>   number_of_objects 1
>   second_object LUMBER_CAMP
>   place_on_forest_zone 0
>   find_closest
>   actor_area 8
>   actor_area_radius 4
>   avoid_actor_area 94
>   avoid_actor_area 40
>  }
>
> create_object VILLAGER
> {
>   set_place_for_every_player
>   number_of_objects 4
>   actor_area_to_place_in 8
>   actor_area 71
>   actor_area_radius 3
>   avoid_forest_zone 0
>   force_placement
>  }
>
> create_object BLANKOBJECT
> {
>   set_place_for_every_player
>   number_of_objects 1
>   place_on_forest_zone 0
>   find_closest
>   actor_area 9
>   actor_area_radius 4
>   second_object LUMBER_CAMP
>   avoid_actor_area 8
>   avoid_actor_area 94
>   avoid_actor_area 40
>  }
>
> create_object VILLAGER
> {
>   set_place_for_every_player
>   number_of_objects 4  /* increased from 3 */
>   actor_area_to_place_in 9
>   actor_area 72
>   actor_area_radius 3
>   avoid_forest_zone 0
>   force_placement
>  }
>
> create_object BLANKOBJECT
> {
>   set_place_for_every_player
>   number_of_objects
>   place_on_forest_zone 0
>   avoid_actor_area 8
>   avoid_actor_area 9
>   avoid_actor_area 94
>   avoid_actor_area 40
>   find_closest
>   actor_area 99
>   actor_area_radius 4
>   second_object LUMBER_CAMP
>  }
>
> create_object VILLAGER
> {
>   set_place_for_every_player
>   number_of_objects 4
>   actor_area_to_place_in 99
>   actor_area 73
>   actor_area_radius 3
>   avoid_forest_zone 0
>   force_placement
>  }
>
> endif
> ```

**Vitruvius:** The value after `number_of_objects` is missing. A word that waits for a number may not stand alone. The number itself is lost, so 1 is my choice and not my knowledge.

So it should stand:

```rms
create_object BLANKOBJECT
{
  set_place_for_every_player
  number_of_objects 1
  place_on_forest_zone 0
  avoid_actor_area 8
  avoid_actor_area 9
  avoid_actor_area 94
  avoid_actor_area 40
  find_closest
  actor_area 99
  actor_area_radius 4
  second_object LUMBER_CAMP
 }
```

The rest of the piece is sound. The game has the last word.

---

### 399

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <LAND_GENERATION>
> base_terrain WATER
>
> #define FROZEN_MAP
>
> create_player_lands
> {
>   land_id 5
> terrain_type                     SNOW
> land_percent                     70
> base_size                        9
> border_fuzziness                 15
> set_zone_by_team
> other_zone_avoidance_distance    6
> }
>
> create_land
> {
>   terrain_type                     SNOW
>   land_percent                     1
>   border_fuzziness                 10
>   other_zone_avoidance_distance    7
>   land_id                          20
>   left_border                      5
>   right_bodrer                     5
>   top_border                       5
>   bottom_border                    5
> }
>
> create_land
> {
>   terrain_type                     SNOW
>   land_percent                     1
>   border_fuzziness                 10
>   other_zone_avoidance_distance    7
>   land_id                          23
>   left_border                      5
>   right_border                     5
>   top_border                       5
>   bottom_border                    5
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** You gave the lands of the players a `land_id`. That cuts the tie between land and player, and `set_place_for_every_player` finds nobody. Take the line out.

```rms
create_player_lands
{
terrain_type                     SNOW
land_percent                     70
base_size                        9
border_fuzziness                 15
set_zone_by_team
other_zone_avoidance_distance    6
}
```

**2.** In `create_land` the word `right_bodrer` is misspelt. It should be `right_border`. There is no error message for this, so the line simply does nothing.

```rms
create_land
{
  terrain_type                     SNOW
  land_percent                     1
  border_fuzziness                 10
  other_zone_avoidance_distance    7
  land_id                          20
  left_border                      5
  right_border                     5
  top_border                       5
  bottom_border                    5
}
```

I have read it, not played it: generate it once and look.

---

### 400

> **They ask:** Something in here is broken.
>
> ```rms
> <ELEVATION_GENERATION>
>
> <TERRAIN_GENERATION>
> create_terrain GRASS2
> {
>   base_terrain BEACH
>   land_percent 100
>   number_of_clumps 1000
> }
> create_terrain DESERT
> {
>   base_terrain GASS
>   land_percent 100
>   number_of_clumps 1000
>   spacing_to_other_terrain_types 5
> }
> create_terrain DIRT
> {
>   base_terrain DESERT
>   land_percent 100
>   number_of_clumps 1000
>   set_scale_by_groups
>   if TINY_MAP
>     spacing_to_other_terrain_types 15
>   elseif SMALL_MAP
>     spacing_to_other_terrain_types 18
>   elseif MEDIUM_MAP
>     spacing_to_other_terrain_types 21
>   elseif LARGE_MAP
>     spacing_to_other_terrain_types 24
>   elseif HUGE_MAP
>     spacing_to_other_terrain_types 27
>   elseif GIGANTIC_MAP
>     spacing_to_other_terrain_types 30
>   endif
> }
> create_terrain PALM_DESERT
> {
>   base_terrain DESERT
>   land_percent 5
>   number_of_clumps 250
>   set_scale_by_groups
> }
> ```

**Vitruvius:** `GASS` is a slip for `GRASS`. Names must be right to the last letter, and the game gives no warning.

Here it is as it should be:

```rms
create_terrain DESERT
{
  base_terrain GRASS
  land_percent 100
  number_of_clumps 1000
  spacing_to_other_terrain_types 5
}
```

I have read it, not played it: generate it once and look.

---

### 401

> **They ask:** check this please
>
> ```rms
> <OBJECTS_GENERATION>
> /* extra stone */
> create_object STONE {
>   if TINY_MAP
>     number_of_objects 3
>     number_of_groups 3
>     temp_min_distance_group_placement 38
>   elseif SMALL_MAP
>     number_of_objects 3
>     number_of_groups 4
>     temp_min_distance_group_placement 42
>   elseif MEDIUM_MAP
>     number_of_groups 9320
>     number_of_objects 3
>     temp_min_distance_group_placement 48
>   elseif LARGE_MAP
>     number_of_groups 9320
>     number_of_objects 4
>     temp_min_distance_group_placement 50
>   elseif HUGE_MAP
>     number_of_groups 9320
>     number_of_objects 4
>     temp_min_distance_group_placement 54
>   else
>     number_of_groups 9320
>     number_of_objects 4
>     temp_min_distance_group_placement 58
>   endif
>     group_placement_radius 2
>     set_tight_grouping
>     set_gaia_object_only
>   min_distance_group_placement 4
>   min_distance_to_players 45
>   set_circular_placement
>   avoid_forest_zone 2
>   terrain_to_place_on DLC_DRYGRASS
> }
>
> if DEATH_MATCH
> elseif DEFEND_WONDER
> else
>
> /* extra animals  */
> create_object DLC_OSTRICH {
>   number_of_groups 9320
>   number_of_objects 3
>   set_gaia_object_only
>   temp_min_distance_group_placement 60
>   min_distance_to_players 50
>   set_circular_placement
>   avoid_forest_zone 2
> }
> if TINY_MAP
> else
> create_object DLC_GOAT {
>   number_of_groups 9320
>   set_gaia_object_only
>   number_of_objects 2
>   temp_min_distance_group_placement 70
>   min_distance_to_players 40
>   set_circular_placement
>   avoid_forest_zone 2
> }
> create_object BOAR {
>   number_of_groups 9320
>   set_gaia_object_only
>   number_of_objects 2
>   temp_min_distance_group_placement 80
>   min_distance_to_players 40
>   set_circular_placement
>   avoid_forest_zone 2
> }
> endif
>
> /* scattered wolves */
> create_object WOLF {
>   number_of_groups 9320
>   set_loose_grouping
>   start_random
>     percent_chance 75  number_of_objects 1
>     percent_chance 25  number_of_objects 2
>   set_gaia_object_only
>   min_distance_group_placement 1
>   temp_min_distance_group_placement 50
>   avoid_forest_zone 2
>   min_distance_to_players 50
>   set_circular_placement
>   terrain_to_place_on DLC_DRYGRASS
> }
>
> /* personal stragglers */
> create_object DLC_ACACIATREE {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 4
>   max_distance_to_players 5
>   set_circular_placement
>   min_distance_group_placement 1
> }
> create_object DLC_ACACIATREE {
>   number_of_objects 3
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 8
>   set_circular_placement
>   min_distance_group_placement 1
> }
>
> /* scattered stragglers */
> create_object DLC_DRAGONTREE {
>   number_of_objects 30
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 9
>   set_circular_placement
>   min_distance_group_placement 1
>   temp_min_distance_group_placement 12
>   avoid_forest_zone 1
> }
> endif
>
> /* birds */
> create_object FALCON {
>   number_of_objects 6
>   set_scaling_to_map_size
>   terrain_to_place_on DLC_ROCK
> }
> ```

**Vitruvius:** The `end_random` that belongs to `start_random` is gone. Each `start_random` needs one after its last chance.

So it should stand:

```rms
create_object WOLF {
  number_of_groups 9320
  set_loose_grouping
  start_random
    percent_chance 75  number_of_objects 1
    percent_chance 25  number_of_objects 2
  end_random
  set_gaia_object_only
  min_distance_group_placement 1
  temp_min_distance_group_placement 50
  avoid_forest_zone 2
  min_distance_to_players 50
  set_circular_placement
  terrain_to_place_on DLC_DRYGRASS
}
```

I have read it, not played it: generate it once and look. I take for granted that `FALCON` is defined in a part you did not send.

---

### 402

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain WATER
> {
> base_terrain DLC_CRACKED
> land_percent 2
> number_of_clumps 10
> spacing_to_other_terrain_types 1
> set_avoid_player_start_areas
> }
>
> create_terrain DLC_SAVANNAH
> {
> base_terrain ROAD
> land_percent 100
> number_of_clumps 100
>
> create_terrain DLC_SAVANNAH
> {
> base_terrain ROAD
> land_percent 1000
> number_of_clumps 100
> }
>
> create_terrain DLC_SAVANNAH
> {
> base_terrain ROAD
> land_percent 100
> number_of_clumps 100
> }
>
> create_terrain DLC_SAVANNAH
> {
> base_terrain ROAD2
> land_percent 100
> number_of_clumps 100
> }
>
> create_terrain DLC_SAVANNAH
> {
> base_terrain ROAD2
> land_percent 100
> number_of_clumps 100
> }
>
> create_terrain DLC_SAVANNAH
> {
> base_terrain ROAD2
> land_percent 100
> number_of_clumps 100
> }
>
> create_terrain DLC_SAVANNAH
> {
> base_terrain DLC_DESERTGRAVEL
> land_percent 100
> number_of_clumps 100
> }
>
> create_terrain DLC_SAVANNAH
> {
> base_terrain DLC_DESERTGRAVEL
> land_percent 100
> }
> number_of_clumps 100
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** The block of `create_terrain DLC_SAVANNAH` is opened and never closed: its `}` is missing. What follows is then read as if it still belonged to that block.

```rms
create_terrain DLC_SAVANNAH
{
base_terrain ROAD
land_percent 100
number_of_clumps 100
}
```

**2.** `land_percent 1000` is more than the whole map. The value goes from 0 to 100. I suppose a zero slipped in, and wrote 100; look whether that is what you wanted.

```rms
create_terrain DLC_SAVANNAH
{
base_terrain ROAD
land_percent 100
number_of_clumps 100
}
```

**3.** The block of `create_terrain DLC_SAVANNAH` is closed one line too early, and `number_of_clumps 100` is left outside. A setting counts only between the braces.

```rms
create_terrain DLC_SAVANNAH
{
base_terrain DLC_DESERTGRAVEL
land_percent 100
number_of_clumps 100
}
```

I found nothing else wrong in what you sent.

---

### 403

> **They ask:** Read this and tell me what the game will stumble over.
>
> > *[Map of 3,291 characters, whole in the lesson itself.]*

**Vitruvius:** The `end_random` that belongs to `start_random` is gone. Each `start_random` needs one after its last chance.

Put this in its place:

```rms
start_random
percent_chance 50 #define ROTATE_LEFT
percent_chance 50 #define ROTATE_RIGHT
end_random
```

I have read it, not played it: generate it once and look. I take for granted that `DLC_BOGLAND` is defined in a part you did not send.

---

### 404

> **They ask:** Check the braces and the spelling for me.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DESERT
> {
> base_terrain LEAVES
> land_percent 100
> number_of_clumps 9999
> }
> create_terrain DESERT
> {
> base_terrain LEAVES
> land_percent 100
> number_of_clumps 9999
> }
> create_terrain MAINLAND
> {
> base_terrain LEAVES
> land_percent 100
> number_of_clumps 9999
> }
>
> /* hill tops */
> create_terrain SNOW
> {
> base_terrain MAINLAND
> land_percent rnd(2,4)
> if GIGANTIC_MAP
> number_of_clumps rnd(10,50)
> elseif HUGE_MAP
> number_of_clumps rnd(10,50)
> elseif LARGE_MAP
> number_of_clumps rnd(8,40)
> elseif MEDIUM_MAP
> number_of_clumps rnd(6,30)
> elseif SMALL_MAP
> number_of_clumps rnd(4,25)
> elseif TINY_MAP
> number_of_clumps rnd(3,20)
> endif
> height_limits 5 7
> terrain_mask 2
> clumping_factor rnd(12,25)
> }
> create_terrain SNOW
> {
> base_terrain MAINLAND
> land_percent rnd(1,2)
> if GIGANTIC_MAP
> number_of_clumps rnd(10,50)
> elseif HUGE_MAP
> number_of_clumps rnd(10,50)
> elseif LARGE_MAP
> number_of_clumps rnd(8,40)
> elseif MEDIUM_MAP
> number_of_clumps rnd(6,30)
> elseif SMALL_MAP
> number_of_clumps rnd(4,25)
> elseif TINY_MAP
> number_of_clumps rnd(3,20)
> endif
> height_limits 4 6
> terrain_mask 2
> clumping_factor rnd(12,25)
> }
> create_terrain LEAVES
> {
> base_terrain SNOW
> land_percent 100
> number_of_clumps 9999
> spacing_to_other_terrain_types 1
> height_limits 5 7
> }
> create_terrain SNOW
> {
> base_terrain LEAVES
> land_percent 100
> number_of_clumps 9999
> }
> create_terrain ICE
> {
> base_terrain SNOW
> if GIGANTIC_MAP
> number_of_tiles rnd(40,80)
> number_of_clumps rnd(2,10)
> elseif HUGE_MAP
> number_of_tiles rnd(35,70)
> number_of_clumps rnd(2,9)
> elseif LARGE_MAP
> number_of_tiles rnd(30,60)
> number_of_clumps rnd(2,8)
> elseif MEDIUM_MAP
> number_of_tiles rnd(25,50)
> number_of_clumps rnd(1,7)
> elseif SMALL_MAP
> number_of_tiles rnd(20,40)
> number_of_clumps rnd(1,6)
> elseif TINY_MAP
> number_of_tiles rnd(15,30)
> number_of_clumps rnd(1,5)
> endif
> height_limits 7 7
> set_flat_terrain_only
> spacing_to_other_terrain_types 2
> clumping_factor rnd(12,25)
> }
> create_terrain LEAVES
> {
> base_terrain SNOW
> if GIGANTIC_MAP
> number_of_tiles rnd(50,200)
> number_of_clumps rnd(10,30)
> elseif HUGE_MAP
> number_of_tiles rnd(50,200)
> number_of_clumps rnd(10,30)
> elseif LARGE_MAP
> number_of_tiles rnd(40,180)
> number_of_clumps rnd(8,25)
> elseif MEDIUM_MAP
> number_of_tiles rnd(33,150)
> number_of_clumps rnd(6,20)
> elseif SMALL_MAP
> number_of_tiles rnd(22,100)
> number_of_clumps rnd(5,15)
> elseif TINY_MAP
> number_of_tiles rnd(18,80)
> number_of_clumps rnd(4,12)
> endif
> height_limits 5 7
> set_flat_terrain_only
> terrain_mask 1
> clumping_factor rnd(12,25)
> }
> ```

**Vitruvius:** This piece is sound: every one of the 9 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. I take for granted that `MAINLAND` is defined in a part you did not send. Leave it as it is. If something looks odd in the game, tell me what you see and show me the rest.

---

### 405

> **They ask:** I added one line and nothing changes.
>
> > *[Map of 3,258 characters, whole in the lesson itself.]*

**Vitruvius:** In `create_terrain BASE_TERRAIN` stands `min_distance_to_players 12`, a word for `create_object`. `create_terrain` does not know it.

So it should stand:

```rms
create_terrain BASE_TERRAIN
{
  base_terrain RESTRICTION_TERRAIN
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
  terrain_mask 1
}
```

Nothing else here troubles me. Try it in the game. I take for granted that `BASE_BLEND_C`, `BASE_TERRAIN`, `BEACH_FOREST`, `BEACH_TERRAIN`, `RESTRICTION_TERRAIN` are defined in a part you did not send.

---

### 406

> **They ask:** How large will this get? I am confused by my own script.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DLC_DRYGRASS
> {
>   base_terrain                   GRASS
>   land_percent                   2
>   number_of_clumps               19
> terrain_mask 1
> }
>
> create_terrain DIRT
> {
>   base_terrain                   DIRT3
>   land_percent                   100
>   number_of_clumps               1000
>   spacing_to_other_terrain_types 2
> }
>
> create_terrain GRASS
> {
>   base_terrain                   DIRT3
>   land_percent                   100
>   number_of_clumps               1000
> terrain_mask 1
> }
>
> create_terrain DIRT3
> {
>   base_terrain                   DIRT
>   land_percent                   100
>   number_of_clumps               1000
> }
>
> create_terrain DIRT3
> {
>   base_terrain                   DIRT
>   land_percent                   100
>   number_of_clumps               1000
> }
>
> create_terrain FOREST
> {
>   base_terrain                   DIRT3
>   spacing_to_other_terrain_types 3
>   land_percent                   5
>   number_of_clumps               4
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> create_terrain DLC_DRYGRASS
> {
>   base_terrain                   DIRT3
>   land_percent                   1
>   number_of_clumps               12
> terrain_mask 1
> }
>
> create_terrain JUNGLE
> {
>   base_terrain                   GRASS3
>   spacing_to_other_terrain_types 3
>   land_percent                   3
>   number_of_tiles 400
>   number_of_clumps               7
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
>    create_terrain DLC_JUNGLEGRASS
> {
>   base_terrain                   GRASS3
>   number_of_clumps               19
>   land_percent                   9
>   set_scale_by_size
> }
>
>    create_terrain ROAD
> {
>   base_terrain                   DLC_JUNGLEGRASS
>   number_of_clumps               1000
>   spacing_to_other_terrain_types 2
>   land_percent                   100
> }
> ```

**Vitruvius:** You give the size of `create_terrain JUNGLE` twice, once in percent and once in tiles. Only one of them may stand there.

Mended:

```rms
create_terrain JUNGLE
{
  base_terrain                   GRASS3
  spacing_to_other_terrain_types 3
  land_percent                   3
  number_of_clumps               7
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

The rest is in order.

---

### 407

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DLC_ROADGRAVEL { base__terrain CLIFF_TERRAIN land_percent 100 number_of_clumps 9320 }
> create_terrain DLC_ROADGRAVEL { base_terrain CLIFF_TERRAIN land_percent 100 number_of_clumps 9320 }
> create_terrain DLC_ROADGRAVEL { base_terrain CLIFF_TERRAIN land_percent 100 number_of_clumps 9320 }
> create_terrain DLC_ROADGRAVEL { base_terrain CLIFF_TERRAIN land_percent 100 number_of_clumps 9320 }
> create_terrain DLC_ROADGRAVEL { base_terrain CLIFF_TERRAIN land_percent 100 number_of_clumps 9320 }
> create_terrain DLC_ROADGRAVEL { base_terrain CLIFF_TERRAIN land_percent 100 number_of_clumps 9320 }
>
> create_terrain GRAVEL { base_terrain WTER land_percent 100 number_of_clumps 9320 }
> create_terrain WET_GRAVEL { base_terrain GRAVEL land_percent 100 number_of_clumps 9320 height_limits 0 0 }
>
> create_terrain DLC_DESERTGRAVEL { base_terrain BUSH_FOREST land_percent 1000 number_of_clumps 9320 terrain_mask 1 }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** In `create_terrain DLC_ROADGRAVEL` the word `base__terrain` is misspelt. It should be `base_terrain`. There is no error message for this, so the line simply does nothing.

```rms
create_terrain DLC_ROADGRAVEL { base_terrain CLIFF_TERRAIN land_percent 100 number_of_clumps 9320 }
```

**2.** There is no `WTER`. The name is `WATER`. The game does not complain of a name it does not know, so you only see it on the map.

```rms
create_terrain GRAVEL { base_terrain WATER land_percent 100 number_of_clumps 9320 }
```

**3.** A percentage cannot pass 100, and here it does. I took the zeros away, which leaves 100. If you meant another share, write that.

```rms
create_terrain DLC_DESERTGRAVEL { base_terrain BUSH_FOREST land_percent 100 number_of_clumps 9320 terrain_mask 1 }
```

Nothing else here troubles me. Try it in the game. I take for granted that `CLIFF_TERRAIN`, `GRAVEL`, `WET_GRAVEL`, `BUSH_FOREST` are defined in a part you did not send.

---

### 408

> **They ask:** Do any of my settings contradict each other?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object DLC_DEADTREE {
>   number_of_groups 250
>   number_of_objects 2
>   set_loose_grouping
>   min_distance_group_placement 1
>   set_gaia_object_only
>   min_distance_to_players 9
>   set_circular_placement
>   terrain_to_place_on LEAVES
>   set_scaling_to_map_size
> }
>
> create_object TREE_G {
>   number_of_groups 250
>   number_of_objects 2
>   set_loose_grouping
>   min_distance_group_placement 1
>   set_gaia_object_only
>   min_distance_to_players 9
>   set_circular_placement
>   terrain_to_place_on LEAVES
>   set_scaling_to_map_size
> }
>
> /* extra eye-candy */
>
> create_object STUMP {
>   number_of_groups 450
>   number_of_objects 4
>   group_variance 3
>   set_loose_grouping
>   min_distance_group_placement 0
>   set_gaia_object_only
>   min_distance_to_players 9
>   set_circular_placement
>   set_scaling_to_map_size
> }
>
> create_object SKELETON {
>   number_of_objects 15
>   set_scaling_to_map_size
> }
>
> create_object BROKEN_CART {
>   number_of_objects 2
>   set_scaling_to_map_size
>   min_distance_to_players 18
>   set_circular_placement
>   temp_min_distance_group_placement 30
>   min_distance_group_placement 2
> }
>
> create_object GRAVE {
>   number_of_objects 4
>   set_scaling_to_map_size
>   min_distance_to_players 9
>   set_circular_placement
> }
>
> create_object RUINS {
>   number_of_objects 1
>   set_scaling_to_map_size
>   min_distance_to_players 40
>   set_circular_placement
>   temp_min_distance_group_placement 40
>   min_distance_group_placement 3
> }
>
> create_object DLC_VULTURE {
>   number_of_objects 5
>   set_scaling_to_map_size
> }
>
> /* a couple more trees */
> create_object TREE_I {
>   number_of_groups 25
>   number_of_objects 1
>   set_loose_grouping
>   temp_min_distance_group_placement 7
>   set_gaia_object_only
>   min_distance_to_players 25
>   set_circular_placement
>   set_scaling_to_map_size
>   min_distance_group_placement 4
> }
> create_object TREE_F {
>   number_of_groups 25
>   number_of_objects 1
>   set_loose_grouping
>   set_tight_grouping
>   temp_min_distance_group_placement 7
>   set_gaia_object_only
>   min_distance_to_players 25
>   set_circular_placement
>   set_scaling_to_map_size
>   min_distance_group_placement 4
> }
> create_object TREE_G {
>   number_of_groups 25
>   number_of_objects 1
>   set_loose_grouping
>   temp_min_distance_group_placement 7
>   set_gaia_object_only
>   min_distance_to_players 25
>   set_circular_placement
>   set_scaling_to_map_size
>   min_distance_group_placement 4
> }
> ```

**Vitruvius:** `set_loose_grouping` and `set_tight_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_loose_grouping`, which stands first; if you want the other, change the word.

So it should stand:

```rms
create_object TREE_F {
  number_of_groups 25
  number_of_objects 1
  set_loose_grouping
  temp_min_distance_group_placement 7
  set_gaia_object_only
  min_distance_to_players 25
  set_circular_placement
  set_scaling_to_map_size
  min_distance_group_placement 4
}
```

The rest of the piece is sound. The game has the last word.

---

### 409

> **They ask:** Short answer: which line, and what should it be?
>
> ```rms
> <OBJECTS_GENERATION>
> /* NEAR FORAGE */
>
> create_object FORAGE
> {
> if LR_HAMBURGER
>   number_of_objects 2
> elseif LR_MEATBALLS
>   number_of_objects 0
> elseif LR_BORDERDISPUTE
>   number_of_objects 0
> else
>   number_of_objects 6
> endif
>   number_of_groups 1
>   group_placement_radius 3
>   set_tight grouping
>   set_gaia_object_only
>   set_place_for_every_player
> if LR_HAMBURGER
>   min_distance_to_players 6
>   max_distance_to_players 16
> else
>   min_distance_to_players 8
>   max_distance_to_players 18
> endif
>   min_distance_group_placement 6
> }
>
> if LR_BORDERDISPUTE
>
> if TINY_MAP
> create_object BOAR
> {
>      number_of_objects 4
>      set_gaia_object_only
> terrain_to_place_on LEAVES
> }
> endif
> if SMALL_MAP
> create_object BOAR
> {
>      number_of_objects 6
>      set_gaia_object_only
> terrain_to_place_on LEAVES
> }
> endif
> if MEDIUM_MAP
> create_object BOAR
> {
>      number_of_objects 8
>      set_gaia_object_only
> terrain_to_place_on LEAVES
> }
> endif
> if LARGE_MAP
> create_object BOAR
> {
>      number_of_objects 12
>      set_gaia_object_only
> terrain_to_place_on LEAVES
> }
> endif
> if HUGE_MAP
> create_object BOAR
> {
>      number_of_objects 16
>      set_gaia_object_only
> terrain_to_place_on LEAVES
> }
> endif
> if GIGANTIC_MAP
> create_object BOAR
> {
>      number_of_objects 16
>      set_gaia_object_only
> terrain_to_place_on LEAVES
> }
> endif
>
> endif
> ```

**Vitruvius:** Wrong:

```rms
set_tight grouping
```

Right:

```rms
set_tight_grouping
```

`set_tight grouping` must be one word: `set_tight_grouping`. Cut in two, it is no command, and the setting is lost.

---

### 410

> **They ask:** Is a comment able to break a map?
>
> ```rms
> <TERRAIN_GENERATION>
> if DE_AVAILABLE  color_correction CC_WINTER  endif
>
> /* special terrain for the top of the center so we can place stuff on it */
> create_terrain ICE_OTHER
> {
>   base_terrain ICE
>   land_percent 100
>   number_of_clumps 9320
>   height_limits 7 7
> }
>
> /* get rid of the placeholder land */
> create_terrain MED_WATER {  base_terrain PLACEHOLDER  land_percent 100  number_of_clumps 9320  }
>
> /* a bunch more times to get rid of those nastily persistant grass patches */
> create_terrain MED_WATER {  base_terrain PLACEHOLDER  land_percent 100  number_of_clumps 9320  }
> create_terrain MED_WATER {  base_terrain PLACEHOLDER  land_percent 100  number_of_clumps 9320  }
> create_terrain MED_WATER {  base_terrain PLACEHOLDER  land_percent 100  number_of_clumps 9320  }
> create_terrain MED_WATER {  base_terrain PLACEHOLDER  land_percent 100  number_of_clumps 9320  }
> create_terrain MED_WATER {  base_terrain PLACEHOLDER  land_percent 100  number_of_clumps 9320  }
> create_terrain MED_WATER {  base_terrain PLACEHOLDER  land_percent 100  number_of_clumps 9320  }
> create_terrain MED_WATER {  base_terrain PLACEHOLDER  land_percent 100  number_of_clumps 9320  }
> create_terrain MED_WATER {  base_terrain PLACEHOLDER  land_percent 100  number_of_clumps 9320  }
> create_terrain MED_WATER {  base_terrain PLACEHOLDER  land_percent 100  number_of_clumps 9320  }
> /* good enough - doesn't need to be 100 perfect*/
>
> /* the actual islands come now */
> /* starting islands */
> create_terrain WATER
> {
>   base_terrain DEEP_WATER
>   land_percent 100
>   number_of_clumps 9320
>   set_avoid_player_start_areas 13
> }
> create_terrain DIRT_SNOW
> {
>   base_terrain DEEP_WATER
>   land_percent 100
>   number_of_clumps 9320
>   spacing_to_other_terrain_types 0
> }
> ```

**Vitruvius:** `*/` sticks to the word before it, so the game does not see where the remark ends, and goes on treating the script as remark.

Mended:

```rms
/* good enough - doesn't need to be 100 perfect */
```

Everything else may stay as it is. Generate the map and see. I take for granted that `ICE_OTHER`, `PLACEHOLDER` are defined in a part you did not send.

---

### 411

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DIRT2
> {
>   base_terrain                   ROAD
>   land_percent                   100
>   number_of_clumps               1000
> }
>
> create_terrain ROAD
> {
>   base_terrain                   DIRT
>   land_percent                   100
>   number_of_clumps               1000
> }
> spacing_to_other_terrain_types 3
>
> create_terrain DIT3
> {
>   base_terrain                   DIRT
>   land_percent                   100
>   number_of_clumps               1000
> terrain_mask 1
> }
>
> create_terrain DIRT3
> {
>   base_terrain                   DIRT
>   land_percent                   100
>   number_of_clumps               1000
> terrain_mask 1
> }
>
> create_terrain DIRT
> {
>   base_terrain                   ROAD
>   land_percent                   100
>   number_of_clumps               1000
> }
>
> create_terrain DIRT
> {
>   min_distance_to_players 12
>   base_terrain                   ROAD
>   land_percent                   100
>   number_of_clumps               1000
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `spacing_to_other_terrain_types 3` stands below the `}` of `create_terrain ROAD`, outside every block, and there it means nothing. It belongs inside.

```rms
create_terrain ROAD
{
  base_terrain                   DIRT
  land_percent                   100
  number_of_clumps               1000
  spacing_to_other_terrain_types 3
}
```

**2.** There is no `DIT3`. The name is `DIRT3`. The game does not complain of a name it does not know, so you only see it on the map.

```rms
create_terrain DIRT3
{
  base_terrain                   DIRT
  land_percent                   100
  number_of_clumps               1000
terrain_mask 1
}
```

**3.** In `create_terrain DIRT` stands `min_distance_to_players 12`, a word for `create_object`. `create_terrain` does not know it.

```rms
create_terrain DIRT
{
  base_terrain                   ROAD
  land_percent                   100
  number_of_clumps               1000
}
```

The rest of the piece is sound. The game has the last word.

---

### 412

> **They ask:** Is my random number written correctly?
>
> ```rms
> <OBJECTS_GENERATION>
> #define GNR_LUREDIST_SCL
>
> #define GNR_HOMESTRAGGLE
> #define GNR_NORMALBIRDS
>
> #define GNR_STANDARDFISH
> #define GNR_BIGFISH_DENSE
>
> #define GNR_MAPSTRAGGLE
>
> #define GNR_EMP_NOBARRACKS
> #define EMP_W_GIVEKERSUB
>
> #include_drs GeneratingObjects.inc
>
> if DEATH_MATCH
> else
>   create_object PREDATOR_A
>   {
>   number_of_groups          1
>   set_loose_grouping
>   number_of_objects 2
>   set_scaling_to_player_number
>   set_gaia_object_only
>   temp_min_distance_group_placement 40
>   terrain_to_place_on GRASS
>   }
> endif
> if INFINITE_RESOURCES
> else
>   create_object GOLD
>   {
>   number_of_objects 4
>   number_of_groups 1
>   set_tight_grouping
>   terrain_to_place_on GRASS
>   min_distance_group_placement 2
>   temp_min_distance_group_placement 40
>   set_gaia_object_only
>   set_scaling_to_player_number
>   find_closest_to_map_edge
>
>   actor_area 85
>   actor_area_radius 5
>   avoid_actor_area 5
>   avoid_forest_zone 2
>   min_distance_to_map_edge 2
>   max_distance_to_other_zones 2
>   }
>
>   create_object STONE
>   {
>   number_of_objects 4
>   number_of_groups 1
>   set_tight_grouping
>   terrain_to_place_on GRASS
>   min_distance_group_placement 2
>   temp_min_distance_group_placement 40
>   set_gaia_object_only
>   set_scaling_to_player_number
>   find_closest_to_map_edge
>
>   actor_area 95
>   actor_area_radius 5
>   avoid_actor_area 5
>   avoid_actor_area 85
>   avoid_forest_zone 2
>   min_distance_to_map_edge 2
>   max_distance_to_other_zones 2
>   }
> endif
>
> if DEATH_MATCH
> elseif INFINITE_RESOURCES
> else
>   if TINY_MAP
>   elseif SMALL_MAP
>   elseif MEDIUM_MAP
>   else
>
>     create_object KERICEK
>     {
>     number_of_groups           9999
>     number_of_objects          rnd(3, 6)
>     group_placement_radius     2
>     set_tight_grouping
>     set_gaia_object_only
>     terrain_to_place_on GRASS
>     avoid_forest_zone 1
>     min_distance_group_placement 1
>     avoid_actor_area 85
>     avoid_actor_area 95
>     temp_min_distance_group_placement  40
>     }
>   endif
> endif
> create_object PORT
> {
> set_gaia_object_only
> min_distance_to_players 0
> max_distance_to_players 0
> set_gaia_unconvertible
> place_on_specific_land_id 500
> actor_area 5010
> actor_area_radius 10
> make_indestructible
> }
>
> create_object OYSTERS
> {
> second_object PLANT_WEEDS
> number_of_objects 2
> number_of_groups 9999
> set_gaia_object_only
> temp_min_distance_group_placement 12
> min_distance_group_placement 2
> terrain_to_place_on BEACH
> max_distance_to_other_zones 1
> avoid_actor_area 5010
> actor_area 1210
> actor_area_radius 2
> }
> ```

**Vitruvius:** The game splits the script at every space, so `rnd(3, 6)` falls in two. Write it in one piece: `rnd(3,6)`.

Put this in its place:

```rms
create_object KERICEK
{
number_of_groups           9999
number_of_objects rnd(3,6)
group_placement_radius     2
set_tight_grouping
set_gaia_object_only
terrain_to_place_on GRASS
avoid_forest_zone 1
min_distance_group_placement 1
avoid_actor_area 85
avoid_actor_area 95
temp_min_distance_group_placement  40
}
```

The rest of the piece is sound. The game has the last word. I take for granted that `PORT`, `PLANT_WEEDS` are defined in a part you did not send.

---

### 413

> **They ask:** Does this hold together?
>
> ```rms
> <OBJECTS_GENERATION>
> /* extra gold */
> create_object GOLD {
>   if TINY_MAP
>     number_of_groups 4
>     number_of_objects 2
>     temp_min_distance_group_placement 52
>   elseif SMALL_MAP
>     number_of_groups 3
>     number_of_objects 3
>     temp_min_distance_group_placement 56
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
>   endif
>     group_placement_radius 2
>     set_tight_grouping
>     set_gaia_object_only
>   min_distance_group_placement 4
>   avoid_actor_area 6040
>   avoid_forest_zone 3
>   min_distance_to_map_edge 3
> }
>
> create_object WOLF {
>   number_of_objects 3
>   set_gaia_object_only
>   set_scaling_to_player_number
>   avoid_actor_area 6040
>   avoid_actor_area 8016
>   temp_min_distance_group_placement 15
>   avoid_forest_zone 2
>   min_distance_group_placement 1
> }
>
> /* scattered stragglers */
> create_object DLC_DEADTREE {
>   number_of_objects 10
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 9
>   set_circular_placement
>   min_distance_group_placement 1
>   temp_min_distance_group_placement 12
>   avoid_forest_zone 1
>   terrain_to_place_on GRAVEL_DEFAULT
> }
> create_object DLC_AFRICANBUSH {
>   number_of_objects 10
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 9
>   set_circular_placement
>   min_distance_group_placement 1
>   temp_min_distance_group_placement 12
>   avoid_forest_zone 1
>   terrain_to_place_on DIRT3
>   layer_to_place_on FARM_DEAD
> }
> ```

**Vitruvius:** Nothing is broken here: every one of the 4 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. Whether it plays well is another question, and that one the game must answer.

---

### 414

> **They ask:** What is wrong in this part of my map?
>
> ```rms
> <LAND_GENERATION>
>   #const RIVER_WIDTH = 10
>
>   create_land
>   {
>     terrain_type ISLAND_TERRAIN
>
>     if SMALL_ISLAND
>       number_of_tiles 124
>       base_size 4
>     elseif MEDIUM_ISLAND
>       number_of_tiles 248
>       base_size 6
>     elseif LARGE_ISLAND
>       number_of_tiles 480
>       base_size 8
>     elseif HUGE_ISLAND
>       number_of_tiles 760
>       base_size 10
>     endif
>
>     set_circular_base
>     clumping_factor 15
>     top_border BORDER_CONSTRAINT
>     left_border BORDER_CONSTRAINT
>     right_border BORDER_CONSTRAINT
>     bottom_border BORDER_CONSTRAINT
>     other_zone_avoidance_distance RIVER_WIDTH
>     zone 50
>     land_position 50 50
>     land_id 500
>   }
>
>   create_land
>   {
>     terrain_type ISLAND_TERRAIN
>
>     if SMALL_ISLAND
>       number_of_tiles 124
>       base_size 4
>     elseif MEDIUM_ISLAND
>       number_of_tiles 248
>       base_size 6
>     elseif LARGE_ISLAND
>       number_of_tiles 480
>       base_size 8
>     elseif HUGE_ISLAND
>       number_of_tiles 760
>       base_size 10
>     endif
>
>     clumping_factor 15
>     top_border BORDER_CONSTRAINT
>     left_border BORDER_CONSTRAINT
>     right_border BORDER_CONSTRAINT
>     bottom_border BORDER_CONSTRAINT
>     other_zone_avoidance_distance RIVER_WIDTH
>     zone 51
>     land_id 500
>   }
> ```

**Vitruvius:** `#const` takes no `=`. Only spaces stand between the name and its number.

Mended:

```rms
#const RIVER_WIDTH 10
```

The rest is in order. I take for granted that `ISLAND_TERRAIN`, `BORDER_CONSTRAINT` are defined in a part you did not send.

---

### 415

> **They ask:** Short answer: which line, and what should it be?
>
> ```rms
> <TERRAIN_GENERATION>
> /* SECONDARY PATCH */
>
> if DESERT_MAP
>    create_terrain DIRT3
> {
>   base_terrain                   DIRT
>   number_of_clumps               24
>   spacing_to_other_terrain_types 0
>   land_percent                   2
>   set_scale_by_size
> }
> else if FROZEN_MAP
>    create_terrain GRASS_SNOW
> {
>   base_terrain                   GRASS
>   number_of_clumps               24
>   spacing_to_other_terrain_types 0
>   land_percent                   2
>   set_scale_by_size
> }
> else
> create_terrain GRASS3
> {
>   base_terrain                   GRASS
>   number_of_clumps               24
>   spacing_to_other_terrain_types 0
>   land_percent                   2
>   set_scale_by_size
> }
> endif
> ```

**Vitruvius:** Wrong:

```rms
else if FROZEN_MAP
```

Right:

```rms
elseif FROZEN_MAP
```

`else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

---

[Next page](wounds_v1_15.md)
