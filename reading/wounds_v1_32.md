# Bug and cure: real maps, broken and mended, page 32 of 35

### 911

> **They ask:** Give me a full list of what is broken, and the cure for each.
>
> ```rms
> <OBJECTS_GENERATION>
> /* SPECIAL STUFF FOR REGICIDE */
>
> if REGICIDE
> create_object VILLAGER
> {
>   number_of_objects             7
>   set_place_for_every_player
>   min_distance_to_players       6
>   max_distance_to_players       6
> }
>
> create_object KING
> {
>   set_place_for_every_player
>   min_distance_to_players       6
>   max_distance_to_players       6
> }
>
> endif
>
> /* NEAR FORAGE */
>
> create_object FORAGE
> {
>   number_of_objects          5
>   number_of_groups       150
>   group_placement_radius     3
>   set_tight_grouping
>   set_loose_grouping
>   set_gaia_object_only
>   temp_min_distance_group_placement  45
> }
>
> create_object GOLD
> {
>   number_of_objects          5
>   number_of_groups       150
>   group_placement_radius     3
>   set_tight_grouping
>   set_gaia_object_only
>   temp_min_distance_group_placement  25
>   max_distance_to_other_zones 7
>  }
>
> create_object STONE
> {
>   number_of_objects          4
>   number_of_groups       150
>   group_placement_radius     3
>   set_tight_grouping
>   set_gaia_object_only
>   temp_min_distance_group_placement  35
>   max_distance_to_other_zones 7
>  }
>
> create_object SHEEP
> {
>    number_of_objects 1
>    number_of_groups  150
>    set_loose grouping
>    set_gaia_object_only
>   temp_min_distance_group_placement  17
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `set_tight_grouping` and `set_loose_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_tight_grouping`, which stands first; if you want the other, change the word.

```rms
create_object FORAGE
{
  number_of_objects          5
  number_of_groups       150
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  temp_min_distance_group_placement  45
}
```

**2.** `set_loose grouping` must be one word: `set_loose_grouping`. Cut in two, it is no command, and the setting is lost.

```rms
create_object SHEEP
{
   number_of_objects 1
   number_of_groups  150
   set_loose_grouping
   set_gaia_object_only
  temp_min_distance_group_placement  17
}
```

The rest of the piece is sound. The game has the last word.

---

### 912

> **They ask:** What is wrong with my lots?
>
> ```rms
> <OBJECTS_GENERATION>
> /* medium gold */
> create_object GOLD {
>   ignore_terrain_restrictions
>   terrain_to_place_on SNOW_LIGHT
>   number_of_objects 4
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   start random
>     percent_chance 50
>       min_distance_to_players 17
>       max_distance_to_players 22
>     percent_chance 50
>       min_distance_to_players 20
>       max_distance_to_players 25
>   end_random
>   set_circular_placement
>   min_distance_group_placement 4
>   max_distance_to_other_zones 4
>   avoid_forest_zone 2
>   avoid_actor_area 1
> }
>
> /* far gold */
> /* using a trick to enable spawning even though the town center is on a water terrain */
> create_object GOLD {
>   ignore_terrain_restrictions
>   terrain_to_place_on SNOW_LIGHT
>   number_of_objects 4
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   start_random
>     percent_chance 50
>       min_distance_to_players 23
>       max_distance_to_players 28
>     percent_chance 50
>       min_distance_to_players 27
>       max_distance_to_players 32
>   end_random
>   set_circular_placement
>   min_distance_group_placement 4
>   max_distance_to_other_zones 4
>   avoid_forest_zone 2
>   avoid_actor_area 1
> }
>
> /* near stone */
> /* using a trick to enable spawning even though the town center is on a water terrain */
> create_object STONE {
>   ignore_terrain_restrictions
>   terrain_to_place_on SNOW_LIGHT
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
>   avoid_forest_zone 2
>   avoid_actor_area 1
> }
> ```

**Vitruvius:** `start random` must be one word: `start_random`. Cut in two, no lot begins here.

Put this in its place:

```rms
create_object GOLD {
  ignore_terrain_restrictions
  terrain_to_place_on SNOW_LIGHT
  number_of_objects 4
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  start_random
    percent_chance 50
      min_distance_to_players 17
      max_distance_to_players 22
    percent_chance 50
      min_distance_to_players 20
      max_distance_to_players 25
  end_random
  set_circular_placement
  min_distance_group_placement 4
  max_distance_to_other_zones 4
  avoid_forest_zone 2
  avoid_actor_area 1
}
```

I have read it, not played it: generate it once and look.

---

### 913

> **They ask:** My map behaves oddly. Is it this part?
>
> ```rms
> <TERRAIN_GENERATION>
>   if KING_OT_HILL
>     create_terrain KOTH_TERRAIN
>     {
>       base_terrain MIDDLE_FOREST
>       land_percent 100
>       number_of_clumps 512
>
>       if TINY_MAP
>         spacing_to_other_terrain_types 3
>       elseif SMALL_MAP
>         spacing_to_other_terrain_types 4
>       elseif MEDIUM_MAP
>         spacing_to_other_terrain_types 6
>       elseif LARGE_MAP
>         spacing_to_other_terrain_types 7
>       elseif HUGE_MAP
>         spacing_to_other_terrain_types 8
>       elseif GIGANTIC_MAP
>         spacing_to_other_terrain_types 9
>       elseif LUDIKRIS_MAP
>         spacing_to_other_terrain_types 34
>       endif
>     }
>
>     create_terrain ROCK_TERRAIN
>     {
>       base_terrain KOTH_TERRAIN
>       land_percent 100
>       number_of_clumps 512
>
>       if TINY_MAP
>         spacing_to_other_terrain_types 2
>       elseif SMALL_MAP
>         spacing_to_other_terrain_types 2
>       else
>         spacing_to_other_terrain_types 3
>       endif
>     }
>
>     create_terrain MIDDLE_FOREST
>     {
>       base_terrain KOTH_TERRAIN
>
>       if LUDIKRIS_MAP
>         number_of_tiles 4
>         number_of_clumps 4
>       else
>         number_of_tiles 32
>         number_of_clumps 32
>       endif
>
>       set_scale_by_groups
>     }
>
>     create_terrain KOTH_TERRAIN
>     {
>       base_terrain ROCK_TERRAIN
>       land_percent 100
>       number_of_clumps 512
>       terrain_mask 1
>     }
>   endif
>
>   create_terrain MIDDLE_FOREST_VARIATION_A
>   {
>     base_terrain MIDDLE_FOREST
>
>     if KING_OT_HILL
>       land_percent 4
>       number_of_clumps 128
>     else
>       land_percent 4
>       number_of_clumps 128
>     endif
>
>     set_scale_by_groups
>   }
>
>   create_terrain MIDDLE_FOREST_VARIATION_B
>   {
>     base_terrain MIDDLE_FOREST
>
>     if KING_OT_HILL
>       land_percent 2
>       number_of_clumps 128
>     else
>       land_percent 2
>       number_of_clumps 128
>     endif
>
>     set_scale_by_groups
>   }
> ```

**Vitruvius:** I find no fault in it: every one of the 6 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. I take for granted that `KOTH_TERRAIN`, `MIDDLE_FOREST`, `ROCK_TERRAIN`, `MIDDLE_FOREST_VARIATION_A`, `MIDDLE_FOREST_VARIATION_B` are defined in a part you did not send. If the map still misbehaves, the cause lies in another part: send me that one too.

---

### 914

> **They ask:** Everything after a certain point is missing on the map, though each block looks right.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object BOAR
> {
>   number_of_objects          1
>   number_of_groups    150
>   set_loose_grouping
>   set_gaia_object_only
>   temp_min_distance_group_placement  25
> }
>
> create_object HAWK
> {
>    number_of_objects         6
>    set_scaling_to_map_size
> }
>
> create_object PINETREE
> {
>   number_of_objects          30
>   set_gaia_object_only
>   set_scaling_to_map_size
>   temp_min_distance_group_placement  15
> }
>
> create_object SALMON
> {
>   number_of_objects 140
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>      min_distance_group_placement 7
> terrain_to_place_on WATER
> }
>
> create_object SNAPPER
> {
>   number_of_objects 140
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 4
>      min_distance_group_placement 7
> terrain_to_place_on WATER
> }
>
> create_object SALMON
> {
>   number_of_objects 140
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>      min_distance_group_placement 9
> terrain_to_place_on MED_WATER
> }
>
> create_object SNAPPER
> {
>   number_of_objects 140
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>      min_distance_group_placement 9
> terrain_to_place_on DEEP_WATER
> }
>
> create_object SHORE_FISH
> {
>   number_of_objects                   25
>   set_scaling_to_map_size
>   set_gaia_object_only
>  min_distance_group_placement  3
> }
>
> /* ****************************************************** */
>
>
> create_elevation        4
> {
>   base_terrain GRASS2
>   number_of_clumps     14
>   number_of_tiles     2000
>   set_scale_by_groups
>   set_scale_by_size
> }
> ```

**Vitruvius:** The heading `<ELEVATION_GENERATION>` is missing before `create_elevation 4`. Each command belongs to its section, and without the heading this one stands in the section above.

Here it is as it should be:

```rms
<ELEVATION_GENERATION>

create_elevation        4
{
  base_terrain GRASS2
  number_of_clumps     14
  number_of_tiles     2000
  set_scale_by_groups
  set_scale_by_size
}
```

I found nothing else wrong in what you sent.

---

### 915

> **They ask:** Short answer: which line, and what should it be?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DLC_DRYGRASS
> {
>   base_terrain                   DLC_DESERTGRAVEL
>   land_percent                   100
>   number_of_clumps               1000
> spacing_to_other_terrain_types 24
> }
>
> create_terrain GRASS
> {
>   base_terrain                   DIRT3
>   land_percent                   2
>   number_of_clumps               16
> spacing_to_other_terrain_types 0
> }
>
> create_terrain DIRT3
> {
>   base_terrain                   DLC_DSERTGRAVEL
>   land_percent                   100
>   number_of_clumps               1000
> spacing_to_other_terrain_types 0
> }
>
> create_terrain ROAD
> {
>   base_terrain                   DLC_DRYGRASS
>   land_percent                   100
>   number_of_clumps               1000
> spacing_to_other_terrain_types 10
> }
> ```

**Vitruvius:** Wrong:

```rms
base_terrain                   DLC_DSERTGRAVEL
```

Right:

```rms
base_terrain                   DLC_DESERTGRAVEL
```

There is no `DLC_DSERTGRAVEL`. The name is `DLC_DESERTGRAVEL`. The game does not complain of a name it does not know, so you only see it on the map.

---

### 916

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <TERRAIN_GENERATION>
>    create_terrain DLC_DRYGRASS
> {
>   base_terrain                   ROAD2
>   number_of_clumps               1000
>   land_percent                   100
> }
>
>    create_terrain ICE
> {
>   base_terrain                   DLC_DRYGRASS
>   number_of_clumps               50
>   land_percent                   1
>   terrain_mask 1
> }
>
>    create_terrain SNOW
> {
>   base_terrain                   DLC_DRYGRASS
>   number_of_clumps               1000
>   land_percent                   100
>   terrain_mask 1
> }
>
>    create_terrain SNOW
> {
>   base_terrain                   DLC_DRYGRASS
>   number_of_clumps               50
>   land_percent                   1
>   terrain_mask 2
> }
>
>   create_terrain SNOW_FOREST
> {
>   base_terrain                   SNOW
>   spacing_to_other_terrain_types 4
>   land_percent                   11 // 10
>   number_of_clumps               18 /* 12
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
>    create_terrain GRASS
> {
>   terrain_to_place_on GRASS
>   base_terrain                   SNOW
>   number_of_clumps               14
>   land_percent                   16
>   set_scale_by_size
> }
>
>    create_terrain ROAD
> {
>   base_terrain                   GRASS
>   number_of_clumps               100
>   spacing_to_other_terrain_types 2
>   land_percent                   100
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `//` begins no remark in a map script, though it does in many languages. The game reads these words as commands. Remarks stand between `/*` and `*/`.

```rms
/* 10 */
```

**2.** This remark is never closed. To the game everything after `/*` is remark until its own `*/` comes, so the script after it is not read.

```rms
/* 12 */
```

**3.** In `create_terrain GRASS` stands `terrain_to_place_on GRASS`, a word for `create_object`. `create_terrain` does not know it.

```rms
create_terrain GRASS
{
  base_terrain                   SNOW
  number_of_clumps               14
  land_percent                   16
  set_scale_by_size
}
```

I found nothing else wrong in what you sent.

---

### 917

> **They ask:** I want 11 to 14 of these by lot, and it does not work.
>
> ```rms
> /* =================================================================================================== */
> <OBJECTS_GENERATION>
>
> create_object SEA_ROCKS_1 {
>   number_of_objects 12
>   terrain_to_place_on DLC_NEWSHALLOW
> }
> create_object SEA_ROCKS_2 {
>   number_of_objects rnd(11, 14)
>   terrain_to_place_on DLC_NEWSHALLOW
> }
> create_object SEA_ROCKS_1 {
>   number_of_objects 100
>   terrain_to_place_on DLC_ROCK
>   set_scaling_to_map_size
>   actor_area 1337  /* keep boar off cliffs */
>   actor_area_radius 3
> }
> create_object SEA_ROCKS_2 {
>   number_of_objects 100
>   terrain_to_place_on DLC_ROCK
>   set_scaling_to_map_size
> }
>
> create_object PINETREE {
>   number_of_objects 20
>   number_of_groups 9320
>   temp_min_distance_group_placement 5
>   set_scaling_to_map_size
>   terrain_to_place_on LEAVES
> }
> create_object REEDTREE {
>   number_of_objects 1
>   number_of_groups 9320
>   group_variance 2
>   temp_min_distance_group_placement 6
>   set_scaling_to_map_size
>   terrain_to_place_on DLC_BEACH4
> }
>
> /* player starting objects */
>
> create_object TOWN_CENTER {
>   set_place_for_every_player
>   max_distance_to_players 0
>   actor_area 1030
>   actor_area_radius 30 /* to keep neutral resources away */
>   if TOP  layer_to_place_on SNOW_STRONG
>   elseif MIDDLE  terrain_to_place_on DIRT2 max_distance_to_players 1 find_closest
>   elseif BOTTOM  terrain_to_place_on DLC_DRYGRASS max_distance_to_players 1 find_closest
>   endif
> }
>
> create_object VILLAGER {
>   set_place_for_every_player
>   min_distance_to_players 5
>   max_distance_to_players 7
>   set_circular_placement
>   min_distance_group_placement 1
>   if TOP  layer_to_place_on SNOW_STRONG  max_distance_to_players 8
>   elseif MIDDLE  terrain_to_place_on DIRT3  max_distance_to_players 8
>   elseif BOTTOM  terrain_to_place_on GRASS2  max_distance_to_players 8
>   endif
> }
> ```

**Vitruvius:** The game splits the script at every space, so `rnd(11, 14)` falls in two. Write it in one piece: `rnd(11,14)`.

The piece mended:

```rms
create_object SEA_ROCKS_2 {
  number_of_objects rnd(11,14)
  terrain_to_place_on DLC_NEWSHALLOW
}
```

I found nothing else wrong in what you sent. I take for granted that `REEDTREE` is defined in a part you did not send.

---

### 918

> **They ask:** Can you mend this?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object GOLD
> {
> number_of_objects 5
> set_tight_grouping
> group_placement_radius 3
> set_place_for_every_player
> min_distance_to_players 17
> max_distance_to_players 22
> min_distance_group_placement 9
> }
>
> create_object STONE
> {
> number_of_objects 4
> group_placement_radius 2
> set_tight_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 19
> max_distance_to_players 24
> min_distance_group_placement 9
> }
>
> create_object GOLD
> {
> number_of_objects 4
> group_placement_radius 2
> set_tight_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 22
> max_distance_to_players 26
> min_distance_group_placement 8
> }
> ```

**Vitruvius:** `set_gaia_object_only` is missing. No player can own GOLD, so `set_place_for_every_player` needs it beside it, or nothing is placed.

The piece mended:

```rms
create_object GOLD
{
number_of_objects 5
set_tight_grouping
group_placement_radius 3
set_place_for_every_player
set_gaia_object_only
min_distance_to_players 17
max_distance_to_players 22
min_distance_group_placement 9
}
```

Everything else may stay as it is. Generate the map and see.

---

### 919

> **They ask:** I made a mess of this. What must I change?
>
> > *[Map of 3,316 characters, whole in the lesson itself.]*

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** `Number_Of_Tiles` has capitals, and this language tells large letters from small ones. Commands are written small: `number_of_tiles`.

```rms
create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   92  81  }
```

**2.** `base_size` stands there without its number. It needs one. Which you had, I cannot see; I wrote 3, so change it if you meant another.

```rms
create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   98  69  }
```

**3.** In `create_land` the word `basesize` is misspelt. It should be `base_size`. There is no error message for this, so the line simply does nothing.

```rms
create_land {  terrain_type MED_WATER  base_size 2  number_of_tiles 5  land_position   99  61  }
```

**4.** There is no `ME_DWATER`. The name is `MED_WATER`. The game does not complain of a name it does not know, so you only see it on the map.

```rms
create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   94  22  }
```

Nothing else here troubles me. Try it in the game.

---

### 920

> **They ask:** Is my random number written correctly?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object BLANKOBJECT
> {
>   number_of_objects 1
>   number_of_groups 1
>   set_gaia_object_only
>   actor_area_to_place_in 1795
>   actor_area 1796
>   actor_area_radius 2
> }
>
> create_object CASTLE
> {
>   number_of_objects rnd(1, 3)
>   number_of_groups 1
>   set_gaia_object_only
>   terrain_to_place_on DLC_DESERTGRAVEL
>   actor_area 10
>   actor_area_radius 36
> }
>
> #define BRCAMPS_ECOGRASS2
>
> /* forced camps on ICE */
>
> #const TEMPOBJECT 278
>
> create_object BLANKOBJECT
> {
>   number_of_objects 1
>   number_of_groups 9999
>   set_gaia_object_only
>   terrain_to_place_on SNOW
>   actor_area 4270
> if MAPSIZE_TINY
>   actor_area_radius 1
> elseif MAPSIZE_SMALL
>   actor_area_radius 2
> elseif MAPSIZE_MEDIUM
>   actor_area_radius 4
> else
>   actor_area_radius 8
> endif
> }
>
> create_object BLANKOBJECT
> {
>   number_of_objects 1
>   number_of_groups 9999
>   set_gaia_object_only
>   terrain_to_place_on WATER
>   actor_area 4271
>   actor_area_radius 3
> }
> ```

**Vitruvius:** The game splits the script at every space, so `rnd(1, 3)` falls in two. Write it in one piece: `rnd(1,3)`.

Here it is as it should be:

```rms
create_object CASTLE
{
  number_of_objects rnd(1,3)
  number_of_groups 1
  set_gaia_object_only
  terrain_to_place_on DLC_DESERTGRAVEL
  actor_area 10
  actor_area_radius 36
}
```

I have read it, not played it: generate it once and look.

---

### 921

> **They ask:** Can you mend this?
>
> ```rms
> <OBJECTS_GENERATION>
> /* sheep */
> create_object DLC_PIG {
>   number_of_objects 4
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 7
>   max_distance_to_players 8
>   set_circular_placement
>   avoid_forest_zone 2
> }
> create_object DLC_GOAT {
>   number_of_objects 2
>   number_of_groups 2
>   set_gaia_object_only
>   set_place_for_every_player
>   start_random
>     percent_chance 50
>       min_distance_to_players 14
>       max_distance_to_players 17
>     percent_chance 20
>       min_distance_to_players 18
>       max_distance_to_players 21
>     percent_chance 20
>       min_distance_to_players 20
>       max_distance_to_players 23
>     percent_chance 20
>       min_distance_to_players 24
>       max_distance_to_players 27
>     percent_chance 20
>       min_distance_to_players 27
>       max_distance_to_players 30
>   end_random
>   set_circular_placement
>   avoid_forest_zone 2
> }
> ```

**Vitruvius:** The chances add up to 130. Only the first 99 count, so what stands last is drawn less often than you wrote, or never. Together they should make 100, so I lowered the first of them.

The piece mended:

```rms
create_object DLC_GOAT {
  number_of_objects 2
  number_of_groups 2
  set_gaia_object_only
  set_place_for_every_player
  start_random
    percent_chance 20
      min_distance_to_players 14
      max_distance_to_players 17
    percent_chance 20
      min_distance_to_players 18
      max_distance_to_players 21
    percent_chance 20
      min_distance_to_players 20
      max_distance_to_players 23
    percent_chance 20
      min_distance_to_players 24
      max_distance_to_players 27
    percent_chance 20
      min_distance_to_players 27
      max_distance_to_players 30
  end_random
  set_circular_placement
  avoid_forest_zone 2
}
```

The rest of the piece is sound. The game has the last word.

---

### 922

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain BLOCKER_BLEND { base_terrain BLOCKER_TERRAIN land_percent 100 number_of_clumps 512 terrain_mask 1 }
>   create_terrain BLOCKER_BLEND { base_terrain BLOCKER_TERRAIN land_percent 100 number_of_clumps 512 terrain_mask 1 }
>   create_terrain BLOCKER_BLEND { base_terrain BLOCKER_TERRAIN land_percent 100 number_of_clumps 512 terrain_mask 1 }
>   create_terrain BLOCKER_BLEND { base_terrain BLOCKER_TERRAIN land_percent 100 number_of_clumps 512 terrain_mask 1 }
>
>   create_terrain COASTAL_TERRAIN { base_terrain SPAWN_FOREST land_percent 100 number_of_clumps 512 terrain_mask 1 }
>   create_terrain COASTAL_TERRAIN { base_terrain SPAWN_FOREST land_percent 100 number_of_clumps 512 terrain_mask 1 }
>   create_terrain COASTAL_TERRAIN { base_terrain SPAWN_FOREST land_percent 100 number_of_clumps 512 terrain_mask 1 }
>   create_terrain COASTAL_TERRAIN { base_terrain SPAWN_FOREST Land_Percent 100 number_of_clumps 512 terrain_mask 1 }
>   create_terrain COASTAL_TERRAIN { base_terrain SPAWN_FOREST land_percent 1000 number_of_clumps 512 terrain_mask 1 }
>   create_terrain COASTAL_TERRAIN { base_terrain SPAWN_FOREST land_percent 100 number_of_clumps 512 terrain_mask 1 }
>   create_terrain COASTAL_TERRAIN { base_terrain SPAWN_FOREST land_percent 100 number_of_clumps terrain_mask 1 }
>   create_terrain COASTAL_TERRAIN { base_terrain SPAWN_FOREST land_percent 100 number_of_clumps 512 terrain_mask 1 }
> }
>
> <CONNECTION_GENERATION>
>   accumulate_connections
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** Commands are written in small letters only. `Land_Percent` is not the same word as `land_percent`, so the game does not know it.

```rms
create_terrain COASTAL_TERRAIN { base_terrain SPAWN_FOREST land_percent 100 number_of_clumps 512 terrain_mask 1 }
```

**2.** A percentage cannot pass 100, and here it does. I took the zeros away, which leaves 100. If you meant another share, write that.

```rms
create_terrain COASTAL_TERRAIN { base_terrain SPAWN_FOREST land_percent 100 number_of_clumps 512 terrain_mask 1 }
```

**3.** `number_of_clumps` stands there without its number. It needs one. Which you had, I cannot see; I wrote 512, so change it if you meant another.

```rms
create_terrain COASTAL_TERRAIN { base_terrain SPAWN_FOREST land_percent 100 number_of_clumps 512 terrain_mask 1 }
```

**4.** There is one `}` too many: the block of `create_terrain COASTAL_TERRAIN` is already closed when it comes.

```rms
create_terrain COASTAL_TERRAIN { base_terrain SPAWN_FOREST land_percent 100 number_of_clumps 512 terrain_mask 1 }
```

The rest is in order. I take for granted that `BLOCKER_BLEND`, `BLOCKER_TERRAIN`, `COASTAL_TERRAIN`, `SPAWN_FOREST` are defined in a part you did not send.

---

### 923

> **They ask:** I set the size in two ways, to be sure. Is that good?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DLC_JUNGLELEAVES
> {
>   base_terrain                   DLC_JUNGLEGRASS
>   spacing_to_other_terrain_types 2
>   land_percent                   100
>   number_of_tiles 200
>   number_of_clumps               100
> }
>
> create_terrain DIRT3
> {
>   base_terrain                   DLC_JUNGLEGRASS
>   land_percent                   100
>   number_of_clumps               100
> terrain_mask 1
> }
>
> create_terrain DIRT3
> {
>   base_terrain                   DLC_JUNGLEGRASS
>   land_percent                   100
>   number_of_clumps               100
> terrain_mask 1
> }
>
> create_terrain DIRT3
> {
>   base_terrain                   DESERT
>   spacing_to_other_terrain_types 0
>   land_percent                   100
>   number_of_clumps               100
> }
>
> create_terrain DIRT3
> {
>   base_terrain                   DESERT
>   spacing_to_other_terrain_types 0
>   land_percent                   100
>   number_of_clumps               100
> }
> ```

**Vitruvius:** You give the size of `create_terrain DLC_JUNGLELEAVES` twice, once in percent and once in tiles. Only one of them may stand there.

So it should stand:

```rms
create_terrain DLC_JUNGLELEAVES
{
  base_terrain                   DLC_JUNGLEGRASS
  spacing_to_other_terrain_types 2
  land_percent                   100
  number_of_clumps               100
}
```

Nothing else here troubles me. Try it in the game.

---

### 924

> **They ask:** Find the bug in this.
>
> ```rms
> <LAND_GENERATION>
> create_land
> {
>   terrain_type                     VODA
> land_percent                  100
> base_size                     2
> right_border                   80
> top_border                    80
> zone 2
> }
>
> create_land
> {
>   terrain_type                     VODA
> land_percent                  100
> base_size                     2
> left_border                   80
> bottom_border                    80
> zone 3
> }
>
> create_land
> {
>   terrain_type                     VODA
> land_percent                  100
> base_size                     2
> right_border                   80
> bottom_border                    80
> zone 4
> }
>
> create_player_lands
> {
>   terrain_type                     LAYER_A
> land_percent                     4
> if LUDIKRIS_MAP
> base_size                        16
> else
> base_size                        13 /* increased from 12 */
> endif
> border_fuzziness                 20
> circle_radius 32 0
> }
>
> /* ****************************************************** */
> <TERRAIN_GENERATION>
>
> #include_drs F_ColorCorrection.inc
>
> create_terrain DLC_ROCK
> {
>   base_terrain                   LAYER_A
>   land_percent                   100
>   number_of_clumps               1
> }
>
> create_terrain DLC_DIRT4
> {
>   base_terrain                   LAYER_A
>   land_percent                   100
>   number_of_clumps               1
> }
>
> create_terrain GRASS3
> {
>   base_terrain                   LAYER_A
>   land_percent                   100
>   number_of_clumps               1
> }
>
> create_terrain DIRT2
> {
>   base_terrain                   LAYER_A
>   land_percent                   100
>   number_of_clumps               1
> }
>
> create_terrain DLC_DESERTGRAVEL
> {
>   base_terrain                   LAYER_A
>   land_percent                   100
>   number_of_clumps               1
> }
> ```

**Vitruvius:** Nothing is broken here: every one of the 9 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. So I change nothing. I will not invent a fault to please you.

---

### 925

> **They ask:** I want 9 to 12 of these by lot, and it does not work.
>
> ```rms
> <OBJECTS_GENERATION>
> /* ====================== LUDIKRIS */
> if LUDIKRIS_MAP
>
>   if INFINITE_RESOURCES
>   else
>
> create_object GOLD
> {
>   number_of_objects          9
>   number_of_groups       2
>   group_variance             1
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   place_on_specific_land_id 20
> }
>
> create_object GOLD
> {
>   number_of_objects          9
>   number_of_groups       2
>   group_variance             1
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   place_on_specific_land_id 21
> }
>
> create_object GOLD
> {
>   number_of_objects          9
>   group_variance             1
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   place_on_specific_land_id 22
> }
>
> create_object STONE
> {
>   number_of_objects          10
>   number_of_groups       2
>   group_variance             1
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   place_on_specific_land_id 23
> }
>
> create_object STONE
> {
>   number_of_objects          rnd(9, 12)
>   number_of_groups       2
>   group_variance             1
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   place_on_specific_land_id 24
> }
>
>   endif
> endif
> ```

**Vitruvius:** The game splits the script at every space, so `rnd(9, 12)` falls in two. Write it in one piece: `rnd(9,12)`.

So it should stand:

```rms
create_object STONE
{
  number_of_objects rnd(9,12)
  number_of_groups       2
  group_variance             1
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  place_on_specific_land_id 24
}
```

I found nothing else wrong in what you sent.

---

### 926

> **They ask:** check this please
>
> ```rms
> <PLAYER_SETUP>
>   #include_drs includes/gaia_civilisation.inc
>
>   #define WATER_DEFAULT
>   #include_drs includes/water_preset.inc
>   water_definition WD_SWAMP
>
>   random_placement
>
>   effect_amount GAIA_UPGRADE_UNIT TREE_AUTUMN TREE_MAPLE_AUTUMN 0
>
>   if CONFINED_SETUP
>     #const CONFINED_INCREASE 1.2
>   else
>     #const CONFINED_INCREASE = 1
>   endif
>
> <LAND_GENERATION>
>   base_terrain BASE_FOREST_TRANSITION_A
>   enable_waves 0
>
>   create_land
>   {
>     terrain_type INNER_TERRAIN
>     land_percent 100
>     top_border 28
>     bottom_border 28
>     left_border 28
>     right_border 28
>     land_position 50 50
>     land_id 420
>   }
>
>   create_player_lands
>   {
>     terrain_type INNER_TERRAIN
>     number_of_tiles 0
>     base_size 0
>     clumping_factor 15
>
>     if MAPSIZE_MINI
>       circle_radius 10
>     elseif MAPSIZE_TINY
>       circle_radius 10
>     elseif MAPSIZE_SMALL
>       circle_radius 12
>     elseif MAPSIZE_MEDIUM
>       circle_radius 13
>     elseif MAPSIZE_NORMAL
>       circle_radius 15
>     elseif MAPSIZE_LARGE
>       circle_radius 16
>     elseif MAPSIZE_HUGE
>       circle_radius 17
>     elseif MAPSIZE_GIANT
>       circle_radius 17
>     elseif MAPSIZE_MASSIVE
>       circle_radius 18
>     elseif MAPSIZE_ENORMOUS
>       circle_radius 18
>     elseif MAPSIZE_COLOSSAL
>       circle_radius 18
>     elseif MAPSIZE_INCREDIBLE
>       circle_radius 19
>     elseif MAPSIZE_MONSTROUS
>       circle_radius 19
>     elseif MAPSIZE_LUDICROUS
>       circle_radius 20
>     endif
>   }
>
>   create_land
>   {
>     terrain_type CORNER_EDGE
>     land_percent 100
>     base_size 2
>     top_border -10
>     left_border 80
>     right_border -10
>     bottom_border 80
>     border_fuzziness 3
>     land_position 90 10
>   }
>
>   create_land
>   {
>     terrain_type CORNER_EDGE
>     land_percent 100
>     base_size 2
>     top_border 80
>     left_border -10
>     right_border 80
>     bottom_border -10
>     border_fuzziness 3
>     land_position 10 90
>   }
>
>   create_land
>   {
>     terrain_type CORNER_EDGE
>     land_percent 100
>     base_size 2
>     top_border 80
>     left_border 80
>     right_border -10
>     bottom_border -10
>     border_fuzziness 3
>     land_position 90 90
>   }
>
>   create_land
>   {
>     terrain_type CORNER_EDGE
>     land_percent 100
>     base_size 2
>     top_border -10
>     left_border -10
>     right_border 80
>     bottom_border 80
>     border_fuzziness 3
>     land_position 10 10
>   }
> ```

**Vitruvius:** `#const` takes no `=`. Only spaces stand between the name and its number.

The piece mended:

```rms
#const CONFINED_INCREASE 1
```

The rest of the piece is sound. The game has the last word. I take for granted that `TREE_AUTUMN`, `BASE_FOREST_TRANSITION_A`, `INNER_TERRAIN`, `CORNER_EDGE` are defined in a part you did not send.

---

### 927

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <LAND_GENERATION>
>   if GENERATE_LAND_D
>     create_land
>     {
>       terrain_type SPAWN_TERRAIN
>       land_percent 4
>       base_size 8
>       set_circular_base
>       clumping_factor 15
>       other_zone_avoidance_distance 12
>       base_elevation 2
>       zone 10
>
>       land_position 55 80
>
>       if UNEVEN_TEAMS
>         assign_to AT_TEAM -10 0 0
>       else
>         if SWITCH_A
>           assign_to AT_TEAM 2 0 0
>         elseif SWITCH_B
>           assign_to AT_TEAM 1 0 0
>         endif
>       endif
>   endif
>
>   if GENERATE_LAND_E
>     create_land
>     {
>       terrain_type SPAWN_TERRAIN
>       land_percent 4
>       base_size 8
>       set_circular_base
>       clumping_factor 15
>       other_zone_avoidance_distance 12
>       base_elevation 2
>       zone 10
>
>       land_position 35 45
>
>       if UNEVEN_TEAMS
>         assign_to AT_TEAM -10 0 0
>       else
>         if SWITCH_A
>           assign_to AT_TEAM 1 0 0
>         else if SWITCH_B
>           assign_to AT_TEAM 2 0 0
>         endif
>       endif
>     }
>   endif
>
>   if GENERATE_LAND_F
>     create_land
>     {
>   number_of_objects 3
>       terrain_type SPAWN_TERRAIN
>       land_percent 4
>       base_size 8
>       set_circular_base
>       clumping_factor 15
>       other_zone_avoidance_distance 12
>       base_elevation 2
>       zone 10
>
>       land_position 55 65
>
>       if UNEVEN_TEAMS
>         assign_to AT_TEAM -10 0 0
>       else
>         if SWITCH_A
>           assign_to AT_TEAM 2 0 0
>         elseif SWITCH_B
>           assign_to AT_TEAM 1 0 0
>         endif
>       endif
>     }
>   endif
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** The block of `create_land` is opened and never closed: its `}` is missing. What follows is then read as if it still belonged to that block.

```rms
create_land
{
  terrain_type SPAWN_TERRAIN
  land_percent 4
  base_size 8
  set_circular_base
  clumping_factor 15
  other_zone_avoidance_distance 12
  base_elevation 2
  zone 10

  land_position 55 80

  if UNEVEN_TEAMS
    assign_to AT_TEAM -10 0 0
  else
    if SWITCH_A
      assign_to AT_TEAM 2 0 0
    elseif SWITCH_B
      assign_to AT_TEAM 1 0 0
    endif
  endif
}
```

**2.** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

```rms
create_land
{
  terrain_type SPAWN_TERRAIN
  land_percent 4
  base_size 8
  set_circular_base
  clumping_factor 15
  other_zone_avoidance_distance 12
  base_elevation 2
  zone 10

  land_position 35 45

  if UNEVEN_TEAMS
    assign_to AT_TEAM -10 0 0
  else
    if SWITCH_A
      assign_to AT_TEAM 1 0 0
    elseif SWITCH_B
      assign_to AT_TEAM 2 0 0
    endif
  endif
}
```

**3.** In `create_land` stands `number_of_objects 3`, a word for `create_object`. `create_land` does not know it.

```rms
create_land
{
  terrain_type SPAWN_TERRAIN
  land_percent 4
  base_size 8
  set_circular_base
  clumping_factor 15
  other_zone_avoidance_distance 12
  base_elevation 2
  zone 10

  land_position 55 65

  if UNEVEN_TEAMS
    assign_to AT_TEAM -10 0 0
  else
    if SWITCH_A
      assign_to AT_TEAM 2 0 0
    elseif SWITCH_B
      assign_to AT_TEAM 1 0 0
    endif
  endif
}
```

The rest of the piece is sound. The game has the last word. I take for granted that `SPAWN_TERRAIN` is defined in a part you did not send.

---

### 928

> **They ask:** check this please
>
> ```rms
> <LAND_GENERATION>
> create_land
> {
>   terrain_type                     ROAD
> number_of_tiles      12
> base_size                        1
> if MAPSIZE_TINY
> base_elevation 5
> elseif MAPSIZE_SMALL
> base_elevation 5
> elseif MAPSIZE_MEDIUM
> base_elevation 5
> else
> base_elevation 7
> endif
> land_position 50 50
> zone 4
> }
>
> create_land
> {
>   terrain_type                    DLC_DESERTGRAVEL
>   number_of_tiles 12
>   land_position 50 50
>   base_size                        0
>   zone 4
> if MAPSIZE_TINY
> base_elevation 5
> elseif MAPSIZE_SMALL
> base_elevation 5
> elseif MAPSIZE_MEDIUM
> base_elevation 5
> else
> base_elevation 7
> endif
> }
>
> /* center land */
>
> /* proper landing for bases */
>
> #const TEREN_A 12
> #const TEREN_B 25
> #const TEREN_C = 12
> #const TEREN_D 25
> #const TEREN_E 5
> ```

**Vitruvius:** `#const` takes no `=`. Only spaces stand between the name and its number.

The piece mended:

```rms
#const TEREN_C 12
```

I have read it, not played it: generate it once and look.

---

### 929

> **They ask:** Only the wrong line and the right one, please.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain LAYER_B
> {
> base_terrain SNOW
> number_of_clumps 9999
> land_percent 100
> set_scale_by_size
> }
> create_terrain LAYER_B
> {
> base_terrain SNOW
> number_of_clumps 9999
> land_percent 100
> set_scale_by_size
> }
> create_terrain LAYER_B
> {
> base_terrain SNOW
> number_of_clumps 9999
> land_percent 100
> set_scale_by_size
> }
> create_terrain LAYER_B
> {
> base_terrain SNOW
> number_of_clumps 9999
> land_percent 100
> set_scale_by_size
> }
> create_terrain LAYER_B
> {
> base_terrain SNOW
> number_of_clumps 9999
> land_percent 100
> set_scale_by_size
> }
> create_terrain LAYER_B
> {
> base_terrain SNOW
> number_of_clumps 9999
> land_percent 100
> set_scale_by_size
> }
>
> create_terrain LAYER_B
> {
> base_terrain DESERT
> number_of_clumps 9999
> land_percent 100
> set_scale_by_size
> }
> create_terrain LAYER_B
> {
> base_terrain DESERT
> number_of_clumps 9999
> land_percent 100
> set_scale_by_size
> }
> create_terrain LAYER_B
> {
> base_terrain DESERT
> number_of_clumps 9999
> land_percent 100
> set_scale_by_size
> }
> create_terrain LAYER_B
> {
> base_terrain DESERT
> number_of_clumps 9999
> land_percent 100
> set_scale_by_size
> }
> create_terrain LAYER_B
> {
> base_terrain DESERT
> number_of_clumps 9999
> land_percent 100
> set_scale_by_size
> }
>
> create_terrain LAYER_B
> {
> base_terrain DIRT
> number_of_clumps 9999
> land_percent 1000
> set_scale_by_size
> }
> ```

**Vitruvius:** Wrong:

```rms
land_percent 1000
```

Right:

```rms
land_percent 100
```

A percentage cannot pass 100, and here it does. I took the zeros away, which leaves 100. If you meant another share, write that.

---

### 930

> **They ask:** How large will this get? I am confused by my own script.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain GRASS2
> {
>   base_terrain DLC_DRYGRASS
>   land_percent 100
>   number_of_clumps 1000
>   height_limits 4 7
> }
>
>   create_terrain GRASS2
> {
>   base_terrain DLC_DRYGRASS
>   land_percent 100
>   number_of_clumps 1000
>   height_limits 4 7
> }
>
>   create_terrain GRASS2
> {
>   base_terrain DLC_DRYGRASS
>   land_percent 100
>   number_of_clumps 1000
>   height_limits 4 7
> }
>
>   create_terrain GRASS2
> {
>   base_terrain DLC_DRYGRASS
>   land_percent 100
>   number_of_clumps 1000
>   height_limits 4 7
> }
>
>   create_terrain GRASS2
> {
>   base_terrain DLC_DRYGRASS
>   land_percent 100
>   number_of_clumps 1000
>   height_limits 4 7
> }
>
>   create_terrain GRASS2
> {
>   base_terrain DLC_DRYGRASS
>   land_percent 100
>   number_of_clumps 1000
>   height_limits 4 7
> }
>
>   create_terrain GRASS2
> {
>   base_terrain DLC_DRYGRASS
>   land_percent 100
>   number_of_clumps 1000
>   height_limits 4 7
> }
>
>   create_terrain GRASS2
> {
>   base_terrain DLC_ROCK
>   land_percent 100
>   number_of_clumps 1000
>   height_limits 5 6
>   terrain_mask 1
> }
>
>   create_terrain GRASS2
> {
>   base_terrain LEAVES
>   land_percent 100
>   number_of_tiles 900
>   number_of_clumps 1000
>   height_limits 5 7
>   terrain_mask 1
> }
>
> #const THESPECIALMUD 76
>
>   create_terrain THESPECIALMUD
> {
>   base_terrain GRASS2
>   land_percent 2
>   number_of_clumps 180
>   height_limits 5 7
>   terrain_mask 1
> }
>
>   create_terrain THESPECIALMUD
> {
>   base_terrain GRASS
>   land_percent 1
>   number_of_clumps 40
>   terrain_mask 1
> }
>
>   create_terrain THESPECIALMUD
> {
>   base_terrain DLC_DRYGRASS
>   land_percent 4
>   number_of_clumps 40
>   terrain_mask 1
> }
>
> #define WMASK_VODA
> #include_drs F_WaterMasking.inc
>
> /* ****************************************************** */
> <OBJECTS_GENERATION>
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
> ```

**Vitruvius:** `land_percent` and `number_of_tiles` exclude each other, and `create_terrain GRASS2` has both. Keep one. I kept the percentage, for that grows with the size of the map.

Put this in its place:

```rms
create_terrain GRASS2
{
  base_terrain LEAVES
  land_percent 100
  number_of_clumps 1000
  height_limits 5 7
  terrain_mask 1
}
```

The rest of the piece is sound. The game has the last word.

---

### 931

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> <LAND_GENERATION>
>   create_land
>   {
>     terrain_type BASE_TERRAIN
>     land_percent 100
>     base_size 0
>     top_border 19
>     left_border 19
>     right_border 19
>     bottom_border 19
>
>     if TINY_MAP
>       land_position 25 75
>     elseif SMALL_MAP
>       land_position 25 75
>     elseif MEDIUM_MAP
>       land_position 24 76
>     elseif LARGE_MAP
>       land_position 24 76
>     elseif HUGE_MAP
>       land_position 23 77
>     else if GIGANTIC_MAP
>       land_position 23 77
>     elseif LUDIKRIS_MAP
>       land_position 18 82
>     endif
>
>     land_id 500
>   }
>
>   create_land
>   {
>     terrain_type BASE_TERRAIN
>     land_percent 100
>     base_size 0
>     top_border 19
>     left_border 19
>     right_border 19
>     bottom_border 19
>
>     if TINY_MAP
>       land_position 75 25
>     elseif SMALL_MAP
>       land_position 75 25
>     elseif MEDIUM_MAP
>       land_position 76 24
>     elseif LARGE_MAP
>       land_position 77 23
>     elseif HUGE_MAP
>       land_position 78 22
>     elseif GIGANTIC_MAP
>       land_position 79 21
>     elseif LUDIKRIS_MAP
>       land_position 82 18
>     endif
>
>     land_id 500
>
>   create_land
>   {
>     terrain_type BASE_TERRAIN
>     land_percent 100
>     base_size 0
>     top_border 19
>     left_border 19
>     right_border 19
>     bottom_border 19
>
>     if TINY_MAP
>       land_position 75 75
>     elseif SMALL_MAP
>       land_position 75 75
>     elseif MEDIUM_MAP
>       land_position 73 73
>     elseif LARGE_MAP
>       land_position 72 72
>     elseif HUGE_MAP
>       land_position 71 71
>     elseif GIGANTIC_MAP
>       land_position 70 70
>     elseif LUDIKRIS_MAP
>       land_position 66 66
>
>     land_id 500
>   }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

```rms
create_land
{
  terrain_type BASE_TERRAIN
  land_percent 100
  base_size 0
  top_border 19
  left_border 19
  right_border 19
  bottom_border 19

  if TINY_MAP
    land_position 25 75
  elseif SMALL_MAP
    land_position 25 75
  elseif MEDIUM_MAP
    land_position 24 76
  elseif LARGE_MAP
    land_position 24 76
  elseif HUGE_MAP
    land_position 23 77
  elseif GIGANTIC_MAP
    land_position 23 77
  elseif LUDIKRIS_MAP
    land_position 18 82
  endif

  land_id 500
}
```

**2.** The block of `create_land` is opened and never closed: its `}` is missing. What follows is then read as if it still belonged to that block.

```rms
create_land
{
  terrain_type BASE_TERRAIN
  land_percent 100
  base_size 0
  top_border 19
  left_border 19
  right_border 19
  bottom_border 19

  if TINY_MAP
    land_position 75 25
  elseif SMALL_MAP
    land_position 75 25
  elseif MEDIUM_MAP
    land_position 76 24
  elseif LARGE_MAP
    land_position 77 23
  elseif HUGE_MAP
    land_position 78 22
  elseif GIGANTIC_MAP
    land_position 79 21
  elseif LUDIKRIS_MAP
    land_position 82 18
  endif

  land_id 500
}
```

**3.** The `endif` that belongs to `if TINY_MAP` is gone. Each `if` needs one, however many `elseif` stand between.

```rms
create_land
{
  terrain_type BASE_TERRAIN
  land_percent 100
  base_size 0
  top_border 19
  left_border 19
  right_border 19
  bottom_border 19

  if TINY_MAP
    land_position 75 75
  elseif SMALL_MAP
    land_position 75 75
  elseif MEDIUM_MAP
    land_position 73 73
  elseif LARGE_MAP
    land_position 72 72
  elseif HUGE_MAP
    land_position 71 71
  elseif GIGANTIC_MAP
    land_position 70 70
  elseif LUDIKRIS_MAP
    land_position 66 66
  endif

  land_id 500
}
```

Everything else may stay as it is. Generate the map and see. I take for granted that `BASE_TERRAIN` is defined in a part you did not send.

---

### 932

> **They ask:** Please find the mistake.
>
> ```rms
> <OBJECTS_GENERATION>
> start_random
> percent_chance 42
> create_object YURT
> percent_chance 12
> create_object YURT2
> percent_chance 12
> create_object YURT3
> percent_chance 12
> create_object YURT4
> percent_chance 13
> create_object YURT5
> percent_chance 13
> create_object YURT6
> percent_chance 13
> create_object YURT7
> percent_chance 13
> create_object YURT8
> end_random
> {
>   number_of_objects 1
>   set_loose_grouping
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 12
> }
>
> create_object OUTPOST
>
> {
>   number_of_objects 1
>   number_of_groups 2
>   set_place_for_every_player
>   min_distance_group_placement 15
>   min_distance_to_players 15
>   max_distance_to_players 15
> }
>
> create_object SHEEP
> {
>    number_of_objects 4
>    number_of_groups 1
>    set_loose_grouping
>    set_gaia_object_only
>    set_place_for_every_player
>    min_distance_to_players 2
>    max_distance_to_players 4
> }
>
> create_object SHEEP
> {
>    number_of_objects 2
> number_of_groups 2
>    set_loose_grouping
>    set_gaia_object_only
>    set_place_for_every_player
>    min_distance_to_players 14
>    max_distance_to_players 20
> }
>
> create_object BOAR
> {
>      number_of_objects          1
>      number_of_groups     1
>      set_loose_grouping
>      set_gaia_object_only
>      set_place_for_every_player
>      min_distance_to_players    14
>      max_distance_to_players    20
> }
> ```

**Vitruvius:** The chances add up to 130. Only the first 99 count, so what stands last is drawn less often than you wrote, or never. Together they should make 100, so I lowered the first of them.

Put this in its place:

```rms
start_random
percent_chance 12
create_object YURT
percent_chance 12
create_object YURT2
percent_chance 12
create_object YURT3
percent_chance 12
create_object YURT4
percent_chance 13
create_object YURT5
percent_chance 13
create_object YURT6
percent_chance 13
create_object YURT7
percent_chance 13
create_object YURT8
end_random
```

I have read it, not played it: generate it once and look.

---

### 933

> **They ask:** Please check this before I share the map.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DESERT
> {
> base_terrain MAINLAND
> land_percent rnd(2,3)
> if GIGANTIC_MAP
> number_of_clumps rnd(100,300)
> elseif HUGE_MAP
> number_of_clumps rnd(100,300)
> elseif LARGE_MAP
> number_of_clumps rnd(80,250)
> elseif MEDIUM_MAP
> number_of_clumps rnd(60,220)
> elseif SMALL_MAP
> number_of_clumps rnd(40,150)
> elseif TINY_MAP
> number_of_clumps rnd(30,100)
> endif
> height_limits 0 0
> }
> create_terrain SHALLOW
> {
> base_terrain MAINLAND
> if GIGANTIC_MAP
> number_of_tiles rnd(200,300)
> number_of_clumps rnd(50,300)
> elseif HUGE_MAP
> number_of_tiles rnd(160,250)
> number_of_clumps rnd(40,250)
> elseif LARGE_MAP
> number_of_tiles rnd(120,220)
> number_of_clumps rnd(30,220)
> elseif MEDIUM_MAP
> number_of_tiles rnd(80,150)
> number_of_clumps rnd(20,150)
> elseif SMALL_MAP
> number_of_tiles rnd(60,100)
> number_of_clumps rnd(10,100)
> elseif TINY_MAP
> number_of_tiles rnd(45,80)
> number_of_clumps rnd(10,80)
> endif
> height_limits 0 0
> }
> create_terrain MAINLAND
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
> /* second layer */
> create_terrain LEAVES
> {
> base_terrain MAINLAND
> land_percent 100
> number_of_clumps 999
> spacing_to_other_terrain_types rnd(3,4)
> }
> create_terrain LEAVES
> {
> base_terrain MAINLAND
> land_percent 100
> number_of_clumps 999
> spacing_to_other_terrain_types rnd(3,4)
> }
> create_terrain DESERT
> {
> base_terrain MAINLAND
> land_percent 1
> if GIGANTIC_MAP
> number_of_clumps rnd(50,100)
> elseif HUGE_MAP
> number_of_clumps rnd(50,100)
> elseif LARGE_MAP
> number_of_clumps rnd(40,80)
> elseif MEDIUM_MAP
> number_of_clumps rnd(30,60)
> elseif SMALL_MAP
> number_of_clumps rnd(20,40)
> elseif TINY_MAP
> number_of_clumps rnd(15,30)
> endif
> height_limits 0 0
> }
> create_terrain DESERT
> {
> base_terrain MAINLAND
> land_percent 1
> if GIGANTIC_MAP
> number_of_clumps rnd(10,30)
> elseif HUGE_MAP
> number_of_clumps rnd(10,30)
> elseif LARGE_MAP
> number_of_clumps rnd(8,25)
> elseif MEDIUM_MAP
> number_of_clumps rnd(6,22)
> elseif SMALL_MAP
> number_of_clumps rnd(4,15)
> elseif TINY_MAP
> number_of_clumps rnd(3,10)
> endif
> height_limits 0 0
> }
> create_terrain MAINLAND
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
> /* deserts */
> create_terrain DESERT
> {
> base_terrain MAINLAND
> land_percent rnd(2,4)
> number_of_clumps rnd(1,3)
> set_flat_terrain_only
> terrain_mask 2
> height_limits 0 3
> clumping_factor rnd(12,25)
> }
> ```

**Vitruvius:** This piece is sound: every one of the 11 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. I take for granted that `MAINLAND` is defined in a part you did not send. So I change nothing. I will not invent a fault to please you.

---

### 934

> **They ask:** Part of my map is only there sometimes.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>
>   create_terrain BASE_BLEND_A
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 8
>     number_of_clumps 16
>     set_scale_by_groups
>
>     if NEARCTIC_TUNDRA
>       terrain_mask 2
>     else
>       terrain_mask 1
>   }
>
>   create_terrain BASE_BLEND_B
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 2
>     number_of_clumps 12
>     clumping_factor -10
>     set_scale_by_groups
>
>     if NEARCTIC_TUNDRA
>       terrain_mask 2
>     else
>       terrain_mask 1
>     endif
>   }
> ```

**Vitruvius:** `if NEARCTIC_TUNDRA` is opened and never closed: `endif` is missing. Without it the condition goes on, and where it is false the game skips far more than you meant.

So it should stand:

```rms
create_terrain BASE_BLEND_A
{
  base_terrain BASE_TERRAIN
  land_percent 8
  number_of_clumps 16
  set_scale_by_groups

  if NEARCTIC_TUNDRA
    terrain_mask 2
  else
    terrain_mask 1
  endif
}
```

I found nothing else wrong in what you sent. I take for granted that `BASE_TERRAIN`, `BASE_BLEND_A`, `BASE_BLEND_B` are defined in a part you did not send.

---

### 935

> **They ask:** Just show me the faulty line and its cure.
>
> ```rms
> <OBJECTS_GENERATION>
> /* =================================================================================================== */
> // sawmp
>
> create_object SWAMP_FORAGE {
>   number_of_groups 8
>   set_scaling_to_map_size
>   number_of_objects 5
>   group_variance 3
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_group_placement 1
>   temp_min_distance_group_placement 15
>   terrain_to_place_on SWAMP_TERRAIN
> }
>
> create_object ONGRID_PLACEHOLDER_1 {
>   second_object SWAMP_FISH
>   number_of_groups 3
>   set_scaling_to_map_size
>   set_gaia_object_only
>   temp_min_distance_group_placement 5
>   terrain_to_place_on SWAMP_TERRAIN
> }
> ```

**Vitruvius:** Wrong:

```rms
// sawmp
```

Right:

```rms
/* sawmp */
```

That is a remark as C or XS writes it. Here only `/* ... */` is one, with spaces inside the marks.

---

### 936

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <CLIFF_GENERATION>
>   cliff_type CLIFF_TYPE
>
> <TERRAIN_GENERATION>
>   #include_drs includes/colour.inc
>   color_correction COLOUR_MOOD
>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>     base_terrain SPAWN_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     spacing_to_other_terrain_types 2
>   }
>
>   create_terrain COASTAL_TERRAIN
>   {
>     base_terrain SPAWN_TERRAIN
>     land_percent 2
>     number_of_clumps 82
>     set_scale_by_groups
> }
> terrain_mask 1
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
>     spacing_to_other_terrain_types 4
>   }
>
>   create_terrain COASTAL_TERRAIN
>   {
>     base_terrain SPAWN_TERRAIN
>     land_percent 1
>     number_of_clumps 128
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain SPAWN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain SPAWN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain SPAWN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain SPAWN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain SPAWN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain SPAWN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain SPAWN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clummps 512 set_scale_by_groups }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `terrain_mask 1` stands below the `}` of `create_terrain COASTAL_TERRAIN`, outside every block, and there it means nothing. It belongs inside.

```rms
create_terrain COASTAL_TERRAIN
{
  base_terrain SPAWN_TERRAIN
  land_percent 2
  number_of_clumps 82
  set_scale_by_groups
  terrain_mask 1
}
```

**2.** In `create_terrain SPAWN_TERRAIN` the word `number_of_clummps` is misspelt. It should be `number_of_clumps`. There is no error message for this, so the line simply does nothing.

```rms
create_terrain SPAWN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
```

Everything else may stay as it is. Generate the map and see. I take for granted that `SPAWN_TERRAIN`, `COASTAL_TERRAIN` are defined in a part you did not send.

---

### 937

> **They ask:** This is out of a real map, and I spoiled it. Find out how.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object ONGRID_PLACEHOLDER {
>   place_on_specific_land_id 9
>   max_distance_to_players 0
>   actor_area 12
>   actor_area_radius 12
> }
> create_object ONGRID_PLACEHOLDER {
>   place_on_specific_land_id 9
>   max_distance_to_players 0
>   actor_area 11
>   actor_area_radius 11
> }
>
> create_object DOCK {
>   number_of_objects 12
>   place_on_specific_land_id 9
>   actor_area_to_place_in 11
>   find_closest
>   set_gaia_object_only
>   set_gaia_unconvertible
>   make_indestructible
> }
>
> create_object SEA_TOWER {
>   number_of_objects rnd(3, 6)
>   place_on_specific_land_id 9
>   min_distance_to_players 12
>   max_distance_to_players 12
>   find_closest
>   temp_min_distance_group_placement 11
>   actor_area 3
>   actor_area_radius 3
>   set_gaia_object_only
>   set_gaia_unconvertible
>   make_indestructible
> }
>
> create_object SEA_WALL {
>   number_of_objects 9320
>   actor_area_to_place_in 12
>   avoid_actor_area 11
>   avoid_actor_area 3
>   set_gaia_object_only
>   set_gaia_unconvertible
>   make_indestructible
> }
>
> create_object CITY_WALL {
>   number_of_objects 9320
>   actor_area_to_place_in 5
>   avoid_actor_area 4
>   set_gaia_object_only
>   set_gaia_unconvertible
>   make_indestructible
> }
>
> create_object SEA_WALL {
>   number_of_objects 9320
>   actor_area_to_place_in 6
>   avoid_actor_area 5
>   set_gaia_object_only
>   set_gaia_unconvertible
>   make_indestructible
> }
> ```

**Vitruvius:** The game splits the script at every space, so `rnd(3, 6)` falls in two. Write it in one piece: `rnd(3,6)`.

Put this in its place:

```rms
create_object SEA_TOWER {
  number_of_objects rnd(3,6)
  place_on_specific_land_id 9
  min_distance_to_players 12
  max_distance_to_players 12
  find_closest
  temp_min_distance_group_placement 11
  actor_area 3
  actor_area_radius 3
  set_gaia_object_only
  set_gaia_unconvertible
  make_indestructible
}
```

The rest is in order. I take for granted that `ONGRID_PLACEHOLDER`, `SEA_WALL`, `CITY_WALL` are defined in a part you did not send.

---

[Next page](wounds_v1_33.md)
