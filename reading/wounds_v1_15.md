# Bug and cure: real maps, broken and mended, page 15 of 35

### 416

> **They ask:** Give me a full list of what is broken, and the cure for each.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain LAYER_E
> {
>   base_terrain         LAYER_A        /* Terrain type to create new terrain from */
>   land_percent         4          /* How much LAYER_E is present on terrain in percent */
>   number_of_clumps        /* Number of clumps to be created */
>   set_scale_by_groups                /* Scales clumps by map size */
>   terrain_mask         1          /* 1 - new terrain is masked over the base terrain and inherits its properties */
> }
> /* Water depth creation */
> create_terrain MED_VODA
> {
>   base_terrain         VODA      /* Terrain type to create new terrain from */
>   land_percent           12      /* How much MED_VODA is present on terrain in percent */
>   number_of_clumps         128      /* Number of clumps to be created */
>   spacing_to_other_terrain_types   2      /* Distance to other terrain types */
>
> /* CONNECTION_GENERATION: Draws connections between lands and players */
> <CONNECTION_GENERATION>
> accumulate_connections       /* Allows you to replace terrains created in previous connections with new terrains */
> /* Connect all lands creating river crossings and tree clearing */
> create_connect_all_lands
> {
>   replace_terrain   WOODIES LAYER_A      /* Replace WOODIES with LAYER_A */
>   replace_terrain   WOODIES_B LAYER_A    /* Replace WOODIES_B with LAYER_B*/
>   replace_terrain   WOODIES_C LAYER_A    /* Replace WOODIES_C with LAYER_C */
>   replace_terrain    VODA MELCINA      /* Replace VODA with MELCINA */
>   // Terrain cost scale of 1-100 - lower values are more favorable - 0 = impassable
>   terrain_cost     LAYER_A       1
>   terrain_cost     LAYER_B       1
>   terrain_cost     LAYER_C       1
>   terrain_cost     LAYER_E       1
>   terrain_cost     WOODIES       10
>   terrain_cost     WOODIES_B       10
>   terrain_cost     WOODIES_C       10
>   terrain_cost     MELCINA       30
>   terrain_cost     VODA         50
>   terrain_cost    MED_VODA      100
>   terrain_cost     CLIFF_TILE       0
>   /* Terrain size radius and variance for replaced terrain */
>   terrain_size     VODA         2 0
>   terrain_size     MED_VODA       2 0
>   terrain_size     WOODIES       2 1
>   terrain_size      WOODIES_B      2 1
>   terrain_size      WOODIES_C      2 1
> }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** The value after `number_of_clumps` is missing. A word that waits for a number may not stand alone. The number itself is lost, so 1024 is my choice and not my knowledge.

```rms
create_terrain LAYER_E
{
  base_terrain         LAYER_A        /* Terrain type to create new terrain from */
  land_percent         4          /* How much LAYER_E is present on terrain in percent */
  number_of_clumps       1024        /* Number of clumps to be created */
  set_scale_by_groups                /* Scales clumps by map size */
  terrain_mask         1          /* 1 - new terrain is masked over the base terrain and inherits its properties */
}
```

**2.** A `}` has been lost at the end of `create_terrain MED_VODA`. Every `{` needs its partner, and here the next command begins while the block is still open.

```rms
create_terrain MED_VODA
{
  base_terrain         VODA      /* Terrain type to create new terrain from */
  land_percent           12      /* How much MED_VODA is present on terrain in percent */
  number_of_clumps         128      /* Number of clumps to be created */
  spacing_to_other_terrain_types   2      /* Distance to other terrain types */
}
```

**3.** `*/` sticks to the word before it, so the game does not see where the remark ends, and goes on treating the script as remark.

```rms
/* Replace WOODIES_B with LAYER_B */
```

**4.** That is a remark as C or XS writes it. Here only `/* ... */` is one, with spaces inside the marks.

```rms
/* Terrain cost scale of 1-100 - lower values are more favorable - 0 = impassable */
```

I found nothing else wrong in what you sent. I take for granted that `MED_VODA`, `CLIFF_TILE` are defined in a part you did not send.

---

### 417

> **They ask:** It works on some settings and not on others.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain SPAWN_FOREST
>   {
>     base_terrain SPAWN_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_avoid_player_start_areas
>
>     if TINY_MAP
>       spacing_to_other_terrain_types 4
>     elseif SMALL_MAP
>       spacing_to_other_terrain_types 4
>     elseif MEDIUM_MAP
>       spacing_to_other_terrain_types 5
>     elseif LARGE_MAP
>       spacing_to_other_terrain_types 6
>     elseif HUGE_MAP
>       spacing_to_other_terrain_types 7
>     elseif GIGANTIC_MAP
>       spacing_to_other_terrain_types 7
>     elseif LUDIKRIS_MAP
>       spacing_to_other_terrain_types 14
>   }
>
>   create_terrain CANAL_TERRAIN_BLEND
>   {
>     base_terrain CANAL_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     terrain_mask 1
>   }
> ```

**Vitruvius:** `if TINY_MAP` is opened and never closed: `endif` is missing. Without it the condition goes on, and where it is false the game skips far more than you meant.

So it should stand:

```rms
create_terrain SPAWN_FOREST
{
  base_terrain SPAWN_TERRAIN
  land_percent 100
  number_of_clumps 512
  set_avoid_player_start_areas

  if TINY_MAP
    spacing_to_other_terrain_types 4
  elseif SMALL_MAP
    spacing_to_other_terrain_types 4
  elseif MEDIUM_MAP
    spacing_to_other_terrain_types 5
  elseif LARGE_MAP
    spacing_to_other_terrain_types 6
  elseif HUGE_MAP
    spacing_to_other_terrain_types 7
  elseif GIGANTIC_MAP
    spacing_to_other_terrain_types 7
  elseif LUDIKRIS_MAP
    spacing_to_other_terrain_types 14
  endif
}
```

I have read it, not played it: generate it once and look. I take for granted that `SPAWN_FOREST`, `SPAWN_TERRAIN`, `CANAL_TERRAIN_BLEND`, `CANAL_TERRAIN` are defined in a part you did not send.

---

### 418

> **They ask:** I only changed a comment!
>
> ```rms
> <LAND_GENERATION>
> base_terrain VODA
>
> create_player_lands
> {
>   terrain_type                     LAYER_C
>
> if LUDIKRIS_MAP
>   land_percent                     7
> else
>   land_percent                     15
> endif
>
>   base_size                        9
>   border_fuzziness                 7
>   circle_radius        56 0
>   other_zone_avoidance_distance    12
>   clumping_factor                  15
> }
>
> /* ***FREE BIG ISLAND***
>
> create_land
> {
>     terrain_type                     LAYER_A
>     land_percent                     100
>     border_fuzziness                 10
>   if TINY_MAP
>     other_zone_avoidance_distance    12
>   elseif SMALL_MAP
>     other_zone_avoidance_distance    14
>   elseif MEDIUM_MAP
>     other_zone_avoidance_distance    15
>   else
>     other_zone_avoidance_distance    16
>   endif
>     left_border                      12
>     right_border         12
>     top_border           12
>     bottom_border                    12
> }
> ```

**Vitruvius:** The `*/` at the end of this remark is missing, and the remark swallows what comes after it. A later `*/` does not save you, for remarks may stand inside one another, and each needs its own end.

Put this in its place:

```rms
/* ***FREE BIG ISLAND*** */
```

I have read it, not played it: generate it once and look.

---

### 419

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> <OBJECTS_GENERATION>
> /* far stone */
> create_object STONE {
>   number_of_objects 4
>   group_placement_radius 2
>   set_tight_grouping
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 18
>   max_distance_to_players 22
>   set_circular_placement
>   min_distance_group_placement 4
>   max_distance_to_other_zones 4
>   avoid_forest_zone 2
>   avoid_actor_area 87
>   avoid_actor_area 88
>   avoid_actor_area 89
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
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `set_tight_grouping` and `set_loose_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_tight_grouping`, which stands first; if you want the other, change the word.

```rms
create_object STONE {
  number_of_objects 4
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 18
  max_distance_to_players 22
  set_circular_placement
  min_distance_group_placement 4
  max_distance_to_other_zones 4
  avoid_forest_zone 2
  avoid_actor_area 87
  avoid_actor_area 88
  avoid_actor_area 89
}
```

**2.** After `create_object RELIC` stands a second `}` that closes nothing. Take it out.

```rms
create_object RELIC {
  max_distance_to_other_zones 2
  avoid_forest_zone 2
  min_distance_to_players 25
  set_circular_placement
  min_distance_group_placement 1
  if TINY_MAP
    number_of_objects 5
    temp_min_distance_group_placement 35
  elseif SMALL_MAP
    number_of_objects 5
    temp_min_distance_group_placement 38
  elseif MEDIUM_MAP
    number_of_objects 5
    temp_min_distance_group_placement 38
  elseif LARGE_MAP
    number_of_objects 7
    temp_min_distance_group_placement 48
  elseif HUGE_MAP
    number_of_objects 8
    temp_min_distance_group_placement 52
  else
    number_of_objects 999
    temp_min_distance_group_placement 52
  endif
}
```

The rest is in order.

---

### 420

> **They ask:** Something in here is broken.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object BOAR_TYPE {
>   number_of_objects 1
>   number_of_groups 3
>   set_scaling_to_player_number
>   temp_min_distance_group_placement 12
>   set_gaia_object_only
>   min_distance_to_players 10
>   set_circular_placement
>   min_distance_to_map_edge 4
> }
>
> /* Resources by map size */
>
> create_object BERRY_TYPE {
>     number_of_groups 9320
>     number_of_objects 5
>     group_placement_radius 2
>     Set_Tight_Grouping
>     set_gaia_object_only
>   min_distance_group_placement 4
>     temp_min_distance_group_placement 30
>   avoid_forest_zone 2
>   avoid_actor_area 101
>   min_distance_to_map_edge 4
> }
> ```

**Vitruvius:** Commands are written in small letters only. `Set_Tight_Grouping` is not the same word as `set_tight_grouping`, so the game does not know it.

The piece mended:

```rms
create_object BERRY_TYPE {
    number_of_groups 9320
    number_of_objects 5
    group_placement_radius 2
    set_tight_grouping
    set_gaia_object_only
  min_distance_group_placement 4
    temp_min_distance_group_placement 30
  avoid_forest_zone 2
  avoid_actor_area 101
  min_distance_to_map_edge 4
}
```

The rest is in order. I take for granted that `BOAR_TYPE`, `BERRY_TYPE` are defined in a part you did not send.

---

### 421

> **They ask:** Tight or loose? I do not see what I get.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object CROCODILE
> {
>   number_of_groups 30
>   set_loose_grouping
>   set_tight_grouping
>   number_of_objects 1
>   set_gaia_object_only
>   temp_min_distance_group_placement 60
>   min_distance_to_players 60
>   set_circular_placement
> }
>
> create_object DORADO
> {
>   number_of_objects 999
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>   temp_min_distance_group_placement 8
> }
>
> create_object SHORE_FISH
> {
>   number_of_objects 999
>   set_scaling_to_map_size
>   temp_min_distance_group_placement 15
>   set_gaia_object_only
> }
>
> create_object AFROBOULDER_A
> {
>   number_of_objects 999
>   set_scaling_to_map_size
>   temp_min_distance_group_placement 160
>   set_gaia_object_only
>   min_distance_to_players 25
>   set_circular_placement
>   terrain_to_place_on SAVANNAH
> }
>
> create_object AFROBOULDER_B
> {
>   number_of_objects 999
>   set_scaling_to_map_size
>   temp_min_distance_group_placement 160
>   set_gaia_object_only
>   min_distance_to_players 25
>   set_circular_placement
>   terrain_to_place_on SAVANNAH
> }
>
> create_object AFROBOULDER_C
> {
>   number_of_objects 999
>   set_scaling_to_map_size
>   temp_min_distance_group_placement 160
>   set_gaia_object_only
>   min_distance_to_players 25
>   set_circular_placement
>   terrain_to_place_on SAVANNAH
> }
> ```

**Vitruvius:** `set_loose_grouping` and `set_tight_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_loose_grouping`, which stands first; if you want the other, change the word.

Here it is as it should be:

```rms
create_object CROCODILE
{
  number_of_groups 30
  set_loose_grouping
  number_of_objects 1
  set_gaia_object_only
  temp_min_distance_group_placement 60
  min_distance_to_players 60
  set_circular_placement
}
```

I found nothing else wrong in what you sent. I take for granted that `CROCODILE`, `AFROBOULDER_A`, `SAVANNAH`, `AFROBOULDER_B`, `AFROBOULDER_C` are defined in a part you did not send.

---

### 422

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <LAND_GENERATION>
> create_land {  terrain_type MED_WATER  base_size 2  number_of_tiles 5  land_position   39  1  }
> create_land {  terrain_type MED_WATER  base_size 2  number_of_tiles 5  land_position   37  1  }
> create_land {  terrain_type MED_WATER  base_size 2  number_of_tiles 5  land_position   35  1  }
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   34  1  }
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   32  1  }
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   31  2  }
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   29  2  }
> create_land {  terrain_type ME_DWATER  base_size 3  number_of_tiles 5  land_position   28  3  }
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   26  4  }
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   25  4  }
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   24  5  }
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   22  6  }
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   21  7  }
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   19  8  }
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   18  9  }
> create_land {  terrain_tpye MED_WATER  base_size 3  number_of_tiles 5  land_position   17  10  }
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   16  11  }
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   14  12  }
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   13  13  }
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   12  14  }
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   11  16  }
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   10  17  }
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   9  18  }
> }
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   8  19  }
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   7  21  }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `ME_DWATER` is a slip for `MED_WATER`. Names must be right to the last letter, and the game gives no warning.

```rms
create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   28  3  }
```

**2.** `terrain_tpye` is no command; the name is `terrain_type`. The game says nothing about it: it passes over the word, and the setting is lost.

```rms
create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   17  10  }
```

**3.** There is one `}` too many: the block of `create_land` is already closed when it comes.

```rms
create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   9  18  }
```

The rest of the piece is sound. The game has the last word.

---

### 423

> **They ask:** Read this and tell me what the game will stumble over.
>
> ```rms
> <LAND_GENERATION>
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   65  98  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   67  98  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   68  97  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   70  97  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   71  96  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   73  95  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size  number_of_tiles 1  land_position   74  95  clumping_factor 40 }
> ```

**Vitruvius:** `base_size` stands there without its number. It needs one. Which you had, I cannot see; I wrote 5, so change it if you meant another.

Put this in its place:

```rms
create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   74  95  clumping_factor 40 }
```

The rest of the piece is sound. The game has the last word.

---

### 424

> **They ask:** I think there is a mistake in this part. Where?
>
> > *[Map of 3,397 characters, whole in the lesson itself.]*

**Vitruvius:** Nothing is broken here: every one of the 23 blocks is closed, and every command is spelled rightly and stands where it belongs. I take for granted that `BASE_TERRAIN`, `BEACH_TERRAIN`, `LOCH_TERRAIN` are defined in a part you did not send. Whether it plays well is another question, and that one the game must answer.

---

### 425

> **They ask:** The script looks fine in my editor, but the game ignores most of it.
>
> ```rms
> <TERRAIN_GENERATION>
> /* Seasonal terrain mixing for land Decor */
> create_terrain LAYER_B
> {
>   base_terrain         LAYER_A        /* Terrain type to create new terrain from */
>   land_percent         12          /* How much LAYER_B is present on terrain in percent */
>   number_of_clumps       64          /* Number of clumps to be created */
>   set_scale_by_groups                /* Scales clumps by map size*/
>   terrain_mask         1          /* 1 - new terrain is masked over the base terrain and inherits its properties */
> }
> create_terrain LAYER_C
> {
>   base_terrain         LAYER_A        /* Terrain type to create new terrain from */
>   land_percent         6          /* How much LAYER_C is present on terrain in percent */
>   number_of_clumps       32          /* Number of clumps to be created */
>   set_scale_by_groups                /* Scales clumps by map size */
>   terrain_mask         1          /* 1 - new terrain is masked over the base terrain and inherits its properties */
> }
> ```

**Vitruvius:** Before `*/` a space is missing. The mark must stand alone, or the remark never ends.

So it should stand:

```rms
/* Scales clumps by map size */
```

The rest of the piece is sound. The game has the last word.

---

### 426

> **They ask:** How large will this get? I am confused by my own script.
>
> > *[Map of 4,679 characters, whole in the lesson itself.]*

**Vitruvius:** You give the size of `create_terrain DIRT` twice, once in percent and once in tiles. Only one of them may stand there.

Mended:

```rms
create_terrain DIRT
{
base_terrain DESERT
land_percent 100
number_of_clumps 1
}
```

The rest is in order. I take for granted that `SPECIALJUNGLELEAVES` is defined in a part you did not send.

---

### 427

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> > *[Map of 4,256 characters, whole in the lesson itself.]*

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

```rms
create_land
{
  terrain_type SPAWN_TERRAIN
  number_of_tiles SPAWN_TILES
  base_size SPAWN_BASE
  other_zone_avoidance_distance SPAWN_AVOIDANCE
  clumping_factor 15
  zone 4

  if 4_PLAYER_GAME
    if EAST_GENERATION
      land_position 62 88
    elseif SOUTH_GENERATION
      land_position 12 62
    elseif WEST_GENERATION
      land_position 38 12
    elseif NORTH_GENERATION
      land_position 88 38
    endif
  elseif 5_PLAYER_GAME
    if EAST_GENERATION
      land_position 71 86
    elseif SOUTH_GENERATION
      land_position 14 71
    elseif WEST_GENERATION
      land_position 30 14
    elseif NORTH_GENERATION
      land_position 86 30
    endif
  elseif 6_PLAYER_GAME
    if EAST_GENERATION
      land_position 76 82
    elseif SOUTH_GENERATION
      land_position 18 76
    elseif WEST_GENERATION
      land_position 24 18
    elseif NORTH_GENERATION
      land_position 82 24
    endif
  elseif 7_PLAYER_GAME
    if EAST_GENERATION
      land_position 79 79
    elseif SOUTH_GENERATION
      land_position 21 79
    elseif WEST_GENERATION
      land_position 21 21
    elseif NORTH_GENERATION
      land_position 79 21
    endif
  elseif 8_PLAYER_GAME
    if EAST_GENERATION
      land_position 82 77
    elseif SOUTH_GENERATION
      land_position 23 82
    elseif WEST_GENERATION
      land_position 18 23
    elseif NORTH_GENERATION
      land_position 77 18
    endif
  endif

  assign_to AT_TEAM -10 0 0
}
```

**2.** The `endif` that belongs to `if FIVE_GENERATION` is gone. Each `if` needs one, however many `elseif` stand between.

```rms
if FIVE_GENERATION
  create_land
  {
    terrain_type SPAWN_TERRAIN
    number_of_tiles SPAWN_TILES
    base_size SPAWN_BASE
    other_zone_avoidance_distance SPAWN_AVOIDANCE
    clumping_factor 15
    zone 5

    if 5_PLAYER_GAME
      if EAST_GENERATION
        land_position 61 90
      elseif SOUTH_GENERATION
        land_position 10 61
      elseif WEST_GENERATION
        land_position 39 10
      elseif NORTH_GENERATION
        land_position 90 39
      endif
    elseif 6_PLAYER_GAME
      if EAST_GENERATION
        land_position 68 87
      elseif SOUTH_GENERATION
        land_position 13 68
      elseif WEST_GENERATION
        land_position 32 13
      elseif NORTH_GENERATION
        land_position 87 32
      endif
    elseif 7_PLAYER_GAME
      if EAST_GENERATION
        land_position 73 84
      elseif SOUTH_GENERATION
        land_position 16 73
      elseif WEST_GENERATION
        land_position 27 16
      elseif NORTH_GENERATION
        land_position 84 27
      endif
    elseif 8_PLAYER_GAME
      if EAST_GENERATION
        land_position 77 82
      elseif SOUTH_GENERATION
        land_position 18 77
      elseif WEST_GENERATION
        land_position 23 18
      elseif NORTH_GENERATION
        land_position 82 23
      endif
    endif

    assign_to AT_TEAM -10 0 0
  }
endif
```

Nothing else here troubles me. Try it in the game. I take for granted that `SPAWN_TERRAIN`, `SPAWN_TILES`, `SPAWN_BASE`, `SPAWN_AVOIDANCE` are defined in a part you did not send.

---

### 428

> **They ask:** Since my last change everyone starts with nothing.
>
> ```rms
> /* ****************************************************** */
>
> <LAND_GENERATION>
> base_terrain WATER
>
> create_player_lands
> {
>   land_id 1
>   terrain_type GRASS
>   land_percent 100
>   base_size 13
>   border_fuzziness 15
>   clumping_factor 15
>   left_border 16
>   right_border 16
>   top_border 16
>   bottom_border 0
>   zone 1
>   other_zone_avoidance_distance 5
> }
>
> create_land
> {
>   terrain_type GRASS2
>   land_percent 1
>   base_size 1
>   left_border 0
>   right_border 0
>   top_border 0
>   bottom_border 84
>   border_fuzziness 15
>   clumping_factor 15
>   other_zone_avoidance_distance 9
>   land_id 330
> }
>
> create_land
> {
>   terrain_type GRASS2
>   land_percent 1
>   base_size 1
>   left_border 0
>   right_border 0
>   top_border 0
>   bottom_border 84
>   border_fuzziness 15
>   clumping_factor 15
>   other_zone_avoidance_distance 9
>   land_id 330
> }
>
> create_land
> {
>   terrain_type GRASS2
>   land_percent 1
>   base_size 1
>   left_border 0
>   right_border 0
>   top_border 0
>   bottom_border 84
>   border_fuzziness 15
>   clumping_factor 15
>   other_zone_avoidance_distance 9
>   land_id 331
> }
>
> create_land
> {
>   terrain_type GRASS2
>   land_percent 1
>   base_size 1
>   left_border 0
>   right_border 0
>   top_border 0
>   bottom_border 84
>   border_fuzziness 15
>   clumping_factor 15
>   other_zone_avoidance_distance 9
>   land_id 331
> }
> ```

**Vitruvius:** `land_id` inside `create_player_lands` is the cause. A land with an id no longer counts as the land of a player, so what is placed with `set_place_for_every_player` is not placed, the Town Centers too. Give ids only to lands made with `create_land`.

The piece mended:

```rms
create_player_lands
{
  terrain_type GRASS
  land_percent 100
  base_size 13
  border_fuzziness 15
  clumping_factor 15
  left_border 16
  right_border 16
  top_border 16
  bottom_border 0
  zone 1
  other_zone_avoidance_distance 5
}
```

I found nothing else wrong in what you sent.

---

### 429

> **They ask:** Short answer: which line, and what should it be?
>
> ```rms
> <LAND_GENERATION>
>   create_land
>   {
>     terrain_type MIDDLE_TERRAIN
>     land_percent 100
>     base_size 1
>
>     if TINY_MAP
>       top_border 32
>       left_border 32
>       right_border 32
>       Bottom_Border 32
>       land_position 65 65
>     elseif SMALL_MAP
>       top_border 31
>       left_border 31
>       right_border 31
>       bottom_border 31
>       land_position 65 65
>     elseif MEDIUM_MAP
>       top_border 29
>       left_border 29
>       right_border 29
>       bottom_border 29
>       land_position 66 66
>     elseif LARGE_MAP
>       top_border 27
>       left_border 27
>       right_border 27
>       bottom_border 27
>       land_position 67 67
>     elseif HUGE_MAP
>       top_border 25
>       left_border 25
>       right_border 25
>       bottom_border 25
>       land_position 68 68
>     elseif GIGANTIC_MAP
>       top_border 24
>       left_border 24
>       right_border 24
>       bottom_border 24
>       land_position 69 69
>     elseif LUDIKRIS_MAP
>       top_border 18
>       left_border 18
>       right_border 18
>       bottom_border 18
>       land_position 72 72
>     endif
>
>     top_border 32
>     left_border 32
>     right_border 32
>     bottom_border 32
>     land_position 65 65
>   }
>
>   create_land
>   {
>     terrain_type MIDDLE_TERRAIN
>     land_percent 100
>     base_size 9
>
>     if TINY_MAP
>       top_border 32
>       left_border 32
>       right_border 32
>       bottom_border 32
>       land_position 50 38
>     elseif SMALL_MAP
>       top_border 31
>       left_border 31
>       right_border 31
>       bottom_border 31
>       land_position 50 38
>     elseif MEDIUM_MAP
>       top_border 29
>       left_border 29
>       right_border 29
>       bottom_border 29
>       land_position 50 37
>     elseif LARGE_MAP
>       top_border 27
>       left_border 27
>       right_border 27
>       bottom_border 27
>       land_position 50 36
>     elseif HUGE_MAP
>       top_border 25
>       left_border 25
>       right_border 25
>       bottom_border 25
>       land_position 50 35
>     elseif GIGANTIC_MAP
>       top_border 24
>       left_border 24
>       right_border 24
>       bottom_border 24
>       land_position 50 34
>     elseif LUDIKRIS_MAP
>       top_border 18
>       left_border 18
>       right_border 18
>       bottom_border 18
>       land_position 50 30
>     endif
>
>     top_border 32
>     left_border 32
>     right_border 32
>     bottom_border 32
>     land_position 50 38
>   }
> ```

**Vitruvius:** Wrong:

```rms
Bottom_Border 32
```

Right:

```rms
bottom_border 32
```

`Bottom_Border` has capitals, and this language tells large letters from small ones. Commands are written small: `bottom_border`.

---

### 430

> **They ask:** Debug this piece of a random map script.
>
> ```rms
> <ELEVATION_GENERATION>
>   create_elevation 3
>   {
>     enable_balanced_elevation
>     base_terrain COASTAL_TERRAIN
>
>     number_of_tiles (256 * MAPSCALE_AREA)
>     number_of_clumps (16 * MAPSCALE_AREA)
>   }
>
> <CLIFF_GENERATION>
>   #include_drs includes/cliffs.inc
>   cliff_type CLIFF_TYPE
>
> <TERRAIN_GENERATION>
>   #include_drs includes/colour.inc
>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>     base_terrain WATER_SHALLOW
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 1
>   }
>
>   create_terrain SHALLOWS
>   {
>     base_terrain WATER_SHALLOW
>     number_of_tiles (256 * MAPSCALE_MODIFIER)
>     number_of_clumps (160 * MAPSCALE_MODIFIER)
>     set_scale_by_size
>     set_scale_by_groups
>   }
>
>   create_terrain WATER_SHALLOW
>   {
>     base_terrain PLACEHOLDER_TERRAIN_A
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain WATER_SHALLOW
>   {
>     base_terrain PLACEHOLDER_TERRAIN_A
>     land_percent 1
>     number_of_clumps 256
>     set_scale_by_groups
>   }
>
>   create_terrain WATER_SHALLOW
>   {
>     base_terrain PLACEHOLDER_TERRAIN_A
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain WATER_SHALLOW
>   {
>     base_terrain PLACEHOLDER_TERRAIN_A
>     land_percent 100
>   number_of_tiles 400
>     number_of_clumps 512
>     set_scale_by_groups
>   }
> ```

**Vitruvius:** `land_percent` and `number_of_tiles` exclude each other, and `create_terrain WATER_SHALLOW` has both. Keep one. I kept the percentage, for that grows with the size of the map.

Put this in its place:

```rms
create_terrain WATER_SHALLOW
{
  base_terrain PLACEHOLDER_TERRAIN_A
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
}
```

The rest of the piece is sound. The game has the last word. I take for granted that `COASTAL_TERRAIN` is defined in a part you did not send.

---

### 431

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <LAND_GENERATION>
> enable_waves 0
>
> base_terrain DLC_DIRT4
>
> create_player_lands
> {
>   land_id 3
>   terrain_type DLC_SAVANNAH
>   land_percent 0
>   base_size 19
>   circle_radius 39 0
>   border_fuzziness                   20
>   clumping_factor 20
>   other_zone_avoidance_distance 0
> }
>
> /* *********************************** */
> <TERRAIN_GENERATION>
>
>   color_correction  CC_DESERT
>
> /* PLAYER FOREST
>
> create_terrain ROAD
> {
> base_terrain DLC_SAVANNAH
> land_percent 100
> number_of_clumps 1
> }
>
> create_terrain ROAD2
> {
> base_terrain DLC_SAVANNAH
> land_percent 100
> number_of_clumps 1
> }
>
> create_terrain DLC_DESERTGRAVEL
> {
> base_terrain DLC_SAVANNAH
> land_percent 100
> number_of_clumps 1
> }
>
> create_terrain DIRT
> {
> base_terrain DLC_SAVANNAH
> land_percent 100
> number_of_clumps 1
> }
>
> create_terrain GRASS
> {
> base_terrain DLC_SAVANNAH
> land_percent 100
> number_of_clumps 1
> }
>
> create_terrain GRASS2
> {
> base_terrain DLC_SAVANNAH
> land_percent 100
> number_of_clumps 1
> }
>
> create_terrain GRASS3
> {
> base_terrain DLC_SAVANNAH
> land_percent 100
> number_of_clumps 1
> }
>
> create_terrain DLC_ACACIAFOREST
> {
> base_terrain DLC_SAVANNAH
> number_of_tiles 180
> number_of_clumps 3
> spacing_to_other_terrain_types 2
> set_avoid_player_start_areas
> }
>
> create_terrain DLC_BAOBABFOREST
> {
> base_terrain DLC_SAVANNAH
> number_of_tiles 80
> number_of_clumps 1
> spacing_to_other_terrain_types 0
> set_avoid_player_start_areas
> }
>
> create_terrain DLC_ACACIAFOREST
> {
> base_terrain ROAD
> number_of_tiles 180
> number_of_clumps 3
> spacing_to_other_terrain_types 2
> set_avoid_player_start_areas
> }
>
> create_terrain DLC_BAOBABFOREST
> {
> base_terrain ROAD
> number_of_tiles 80
> number_of_clumps 1
> spacing_to_other_terrain_types 0
> set_avoid_player_start_areas
> }
>
> create_terrain DLC_ACACIAFOREST
> {
> base_terrain ROAD2
> number_of_tiles 180
> number_of_clumps 3
> spacing_to_other_terrain_types 2
> set_avoid_player_start_areas
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** You gave the lands of the players a `land_id`. That cuts the tie between land and player, and `set_place_for_every_player` finds nobody. Take the line out.

```rms
create_player_lands
{
  terrain_type DLC_SAVANNAH
  land_percent 0
  base_size 19
  circle_radius 39 0
  border_fuzziness                   20
  clumping_factor 20
  other_zone_avoidance_distance 0
}
```

**2.** The `*/` at the end of this remark is missing, and the remark swallows what comes after it. A later `*/` does not save you, for remarks may stand inside one another, and each needs its own end.

```rms
/* PLAYER FOREST */
```

The rest of the piece is sound. The game has the last word. I take for granted that `DLC_BAOBABFOREST` is defined in a part you did not send.

---

### 432

> **They ask:** Since my last change everyone starts with nothing.
>
> ```rms
> <PLAYER_SETUP>
> ai_info_map_type CUSTOM 1 0 0
> behavior_version 1
>
> /* =================================================================================================== */
> <LAND_GENERATION>
>
> base_terrain GRASS
>
> create_player_lands {
>   land_id 6
>   number_of_tiles 1200
>   terrain_type UNDERBRUSH
>   base_size 14
>   circle_radius 30 0
>   left_border 8
>   right_border 8
>   top_border 8
>   bottom_border 8
>   other_zone_avoidance_distance 5
>   border_fuzziness 0
>   clumping_factor 20
> }
>
> create_land {
>   land_percent 100
>   terrain_type DLC_RAINFOREST
>   land_position 50 50
>   left_border 22
>   right_border 22
>   top_border 22
>   bottom_border 22
> }
>
> /* =================================================================================================== */
> <TERRAIN_GENERATION>
>
> create_terrain DLC_QUICKSAND {
>   base_terrain DLC_RAINFOREST
>   land_percent 100
>   if LUDIKRIS_MAP spacing_to_other_terrain_types 70
>   elseif GIGANTIC_MAP  spacing_to_other_terrain_types 31
>   elseif HUGE_MAP  spacing_to_other_terrain_types 27
>   elseif LARGE_MAP spacing_to_other_terrain_types 24
>   elseif MEDIUM_MAP  spacing_to_other_terrain_types 999
>   else spacing_to_other_terrain_types 999
>   endif
> }
>
> create_terrain DLC_ROCK {
>   base_terrain DLC_QUICKSAND
>   land_percent 100
>   number_of_clumps 9320
>   terrain_mask 1
> }
>
> create_terrain DLC_DRYGRASS { base_terrain UNDERBRUSH land_percent 100 set_avoid_player_start_areas 16 }
> create_terrain DLC_DRYGRASS { base_terrain UNDERBRUSH land_percent 100 set_avoid_player_start_areas 16 }
> create_terrain DLC_DRYGRASS { base_terrain UNDERBRUSH land_percent 100 set_avoid_player_start_areas 16 }
> create_terrain DLC_DRYGRASS { base_terrain UNDERBRUSH land_percent 100 set_avoid_player_start_areas 16 }
> create_terrain DLC_DRYGRASS { base_terrain UNDERBRUSH land_percent 100 set_avoid_player_start_areas 16 }
> create_terrain DLC_DRYGRASS { base_terrain UNDERBRUSH land_percent 100 set_avoid_player_start_areas 16 }
> create_terrain DLC_DRYGRASS { base_terrain UNDERBRUSH land_percent 100 set_avoid_player_start_areas 16 }
> create_terrain DLC_DRYGRASS { base_terrain UNDERBRUSH land_percent 100 set_avoid_player_start_areas 16 }
>
> create_terrain DLC_DRYGRASS {
>   base_terrain UNDERBRUSH
>   land_percent 100
>   number_of_clumps 9320
>   set_avoid_player_start_areas 16
> }
>
> create_terrain JUNGLE {
>   base_terrain GRASS
>   land_percent 7
>   number_of_clumps 14
>   set_scale_by_groups
>   spacing_to_other_terrain_types 2
> }
> ```

**Vitruvius:** `land_id` inside `create_player_lands` is the cause. A land with an id no longer counts as the land of a player, so what is placed with `set_place_for_every_player` is not placed, the Town Centers too. Give ids only to lands made with `create_land`.

Here it is as it should be:

```rms
create_player_lands {
  number_of_tiles 1200
  terrain_type UNDERBRUSH
  base_size 14
  circle_radius 30 0
  left_border 8
  right_border 8
  top_border 8
  bottom_border 8
  other_zone_avoidance_distance 5
  border_fuzziness 0
  clumping_factor 20
}
```

I found nothing else wrong in what you sent.

---

### 433

> **They ask:** Please check this before I share the map.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain SPAWN_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     height_limits 0 11
>   }
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain SLOPE_TERRAIN
>     land_percent 4
>     number_of_clumps 128
>     set_scale_by_groups
>     height_limits 1 2
>     terrain_mask 1
>   }
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain SLOPE_TERRAIN
>     land_percent 4
>     number_of_clumps 128
>     set_scale_by_groups
>     height_limits 1 2
>     terrain_mask 1
>   }
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain SLOPE_TERRAIN
>     number_of_tiles 128
>     number_of_clumps 128
>     set_scale_by_groups
>     height_limits 3 3
>     terrain_mask 1
>   }
>
>   create_terrain SPAWN_TERRAIN
>   {
>     base_terrain SLOPE_TERRAIN
>     number_of_tiles 64
>     number_of_clumps 64
>     set_scale_by_groups
>     height_limits 11 11
>     terrain_mask 1
>   }
>
>   create_terrain SLOPE_TERRAIN
>   {
>     base_terrain SPAWN_TERRAIN
>     number_of_tiles 128
>     number_of_clumps 80
>     set_scale_by_groups
>     height_limits 12 13
>     terrain_mask 1
>   }
>
>   create_terrain SLOPE_TERRAIN
>   {
>     base_terrain SPAWN_TERRAIN
>     number_of_tiles 256
>     number_of_clumps 80
>     set_scale_by_groups
>     height_limits 14 14
>     terrain_mask 1
>   }
>
>   create_terrain BASE_FOREST
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 6
>     number_of_clumps 256
>     set_avoid_player_start_areas 8
>     height_limits 0 0
>     set_flat_terrain_only
>   }
>
>   create_terrain SLOPE_FOREST
>   {
>     base_terrain SLOPE_TERRAIN
>
>     if 1_PLAYER_GAME
>       number_of_tiles 290
>       number_of_clumps 12
>     elseif 2_PLAYER_GAME
>       number_of_tiles 580
>       number_of_clumps 24
>     elseif 3_PLAYER_GAME
>       number_of_tiles 870
>       number_of_clumps 36
>     elseif 4_PLAYER_GAME
>       number_of_tiles 1160
>       number_of_clumps 48
>     elseif 5_PLAYER_GAME
>       number_of_tiles 1450
>       number_of_clumps 60
>     elseif 6_PLAYER_GAME
>       number_of_tiles 1740
>       number_of_clumps 72
>     elseif 7_PLAYER_GAME
>       number_of_tiles 2030
>       number_of_clumps 84
>     elseif 8_PLAYER_GAME
>       number_of_tiles 2320
>       number_of_clumps 96
>     endif
>
>     set_avoid_player_start_areas 2
>     height_limits 4 10
>   }
> ```

**Vitruvius:** I find no fault in it: every one of the 9 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. I take for granted that `BASE_TERRAIN`, `SPAWN_TERRAIN`, `SLOPE_TERRAIN`, `BASE_FOREST`, `SLOPE_FOREST` are defined in a part you did not send. Whether it plays well is another question, and that one the game must answer.

---

### 434

> **They ask:** What is wrong in this part of my map?
>
> ```rms
> <ELEVATION_GENERATION>
>
> create_elevation        5
> {
> if DESERT_MAP
>   base_terrain                DIRT
> else
>   base_terrain       GRASS
> endif
>   number_of_clumps     5
>   number_of_tiles     500
>   set_scale_by_groups
> }
>
> <ELEVATION_GENERATION>
> create_elevation        3
> {
> if DESERT_MAP
>   base_terrain                DIRT
> else
>   base_terrain       GRASS
>   number_of_clumps     10
>   number_of_tiles     600
>   set_scale_by_groups
> }
>
> /* ****************************************************** */
> <CLIFF_GENERATION>
> min_number_of_cliffs 5
> max_number_of_cliffs 10
> min_length_of_cliff  3
> max_length_of_cliff  10
> ```

**Vitruvius:** `if DESERT_MAP` is opened and never closed: `endif` is missing. Without it the condition goes on, and where it is false the game skips far more than you meant.

Here it is as it should be:

```rms
create_elevation        3
{
if DESERT_MAP
  base_terrain                DIRT
else
  base_terrain       GRASS
endif
  number_of_clumps     10
  number_of_tiles     600
  set_scale_by_groups
}
```

The rest is in order.

---

### 435

> **They ask:** Just show me the faulty line and its cure.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain FOREST
> {
>   base_terrain LEAVES
>   land_percent 1000
>   spacing_to_other_terrain_types 2
> }
>
> create_terrain FOREST
> {
>   base_terrain LEAVES
>   land_percent 100
>   spacing_to_other_terrain_types 2
> }
>
> create_terrain FOREST
> {
>   base_terrain LEAVES
>   land_percent 100
>   spacing_to_other_terrain_types 2
> }
>
> create_terrain FOREST
> {
>   base_terrain GRASS
>   land_percent 10
> number_of_clumps 25
>   clumping_factor 100
>   spacing_to_other_terrain_types 5
>   set_avoid_player_start_areas
>   set_scale_by_groups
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

### 436

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <PLAYER_SETUP>
>   ai_info_map_type ARABIA 0 0
>
>   if CONFINED_SETUP
>     #const CONFINED_INCREASE 1.2
>   else
>     #const CONFINED_INCREASE 1
>   endif
>
> <LAND_GENERATION>
>   base_terrain CONNECTION_TERRAIN
>
>   #const 256 SPAWN_TILES
>   #const SPAWN_BASE 6
>
>   #const AVOIDANCE_VALUE 14
>   #const BASE_ELEVATION 0
>
>   create_land
>   {
>   spacing_to_other_terrain_types 3
>     terrain_type SPAWN_TERRAIN
>     number_of_tiles SPAWN_TILES
>     base_size SPAWN_BASE
>     clumping_factor 20
>     assign_to_player 1
>     zone 1
>     other_zone_avoidance_distance AVOIDANCE_VALUE
>
>     if MAPSIZE_MINI
>       circle_radius 25 0
>     elseif MAPSIZE_TINY
>       circle_radius 26 0
>     elseif MAPSIZE_SMALL
>       circle_radius 30 0
>     elseif MAPSIZE_MEDIUM
>       circle_radius 32 0
>     elseif MAPSIZE_NORMAL
>       circle_radius 34 0
>     elseif MAPSIZE_LARGE
>       circle_radius 36 1
>     elseif MAPSIZE_HUGE
>       circle_radius 34 1
>     elseif MAPSIZE_GIANT
>       circle_radius 34 2
>     elseif MAPSIZE_MASSIVE
>       circle_radius 35 2
>     elseif MAPSIZE_ENORMOUS
>       circle_radius 35 2
>     elseif MAPSIZE_COLOSSAL
>       circle_radius 35 2
>     elseif MAPSIZE_INCREDIBLE
>       circle_radius 35 2
>     elseif MAPSIZE_MONSTROUS
>       circle_radius 35 2
>     elseif MAPSIZE_LUDICROUS
>       circle_radius 35 2
>     endif
>   }
>
>   create_land { terrain_type SPAWN_TERRAIN number_of_tiles SPAWN_TILES base_size SPAWN_BASE clumping_factor 20 assign_to_player 2 zone 2 other_zone_avoidance_distance AVOIDANCE_VALUE }
>   create_land { terrain_type SPAWN_TERRAIN number_of_tiles SPAWN_TILES base_size SPAWN_BASE clumping_factor 20 assign_to_player 3 zone 3 other_zone_avoidance_distance AVOIDANCE_VALUE }
>   create_land { terrain_type SPAWN_TERRAIN number_of_tiles SPAWN_TILES base_size SPAWN_BASE clumping_factor 20 assign_to_player 4 zone 4 other_zone_avoidance_distance AVOIDANCE_VALUE }
>   create_land { terrain_type SPAWN_TERRAIN number_of_tiles SPAWN_TILES basse_size SPAWN_BASE clumping_factor 20 assign_to_player 5 zone 5 other_zone_avoidance_distance AVOIDANCE_VALUE }
>   create_land { terrain_type SPAWN_TERRAIN number_of_tiles SPAWN_TILES base_size SPAWN_BASE clumping_factor 20 assign_to_player 6 zone 6 other_zone_avoidance_distance AVOIDANCE_VALUE }
>   create_land { Terrain_Type SPAWN_TERRAIN number_of_tiles SPAWN_TILES base_size SPAWN_BASE clumping_factor 20 assign_to_player 7 zone 7 other_zone_avoidance_distance AVOIDANCE_VALUE }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** Name and number have changed places. First comes the name: `#const SPAWN_TILES 256`.

```rms
#const SPAWN_TILES 256
```

**2.** `spacing_to_other_terrain_types 3` has no meaning inside `create_land`. It belongs in `create_terrain`. Here the game passes over it, so I took it out.

```rms
create_land
{
  terrain_type SPAWN_TERRAIN
  number_of_tiles SPAWN_TILES
  base_size SPAWN_BASE
  clumping_factor 20
  assign_to_player 1
  zone 1
  other_zone_avoidance_distance AVOIDANCE_VALUE

  if MAPSIZE_MINI
    circle_radius 25 0
  elseif MAPSIZE_TINY
    circle_radius 26 0
  elseif MAPSIZE_SMALL
    circle_radius 30 0
  elseif MAPSIZE_MEDIUM
    circle_radius 32 0
  elseif MAPSIZE_NORMAL
    circle_radius 34 0
  elseif MAPSIZE_LARGE
    circle_radius 36 1
  elseif MAPSIZE_HUGE
    circle_radius 34 1
  elseif MAPSIZE_GIANT
    circle_radius 34 2
  elseif MAPSIZE_MASSIVE
    circle_radius 35 2
  elseif MAPSIZE_ENORMOUS
    circle_radius 35 2
  elseif MAPSIZE_COLOSSAL
    circle_radius 35 2
  elseif MAPSIZE_INCREDIBLE
    circle_radius 35 2
  elseif MAPSIZE_MONSTROUS
    circle_radius 35 2
  elseif MAPSIZE_LUDICROUS
    circle_radius 35 2
  endif
}
```

**3.** `basse_size` is no command; the name is `base_size`. The game says nothing about it: it passes over the word, and the setting is lost.

```rms
create_land { terrain_type SPAWN_TERRAIN number_of_tiles SPAWN_TILES base_size SPAWN_BASE clumping_factor 20 assign_to_player 5 zone 5 other_zone_avoidance_distance AVOIDANCE_VALUE }
```

**4.** `Terrain_Type` has capitals, and this language tells large letters from small ones. Commands are written small: `terrain_type`.

```rms
create_land { terrain_type SPAWN_TERRAIN number_of_tiles SPAWN_TILES base_size SPAWN_BASE clumping_factor 20 assign_to_player 7 zone 7 other_zone_avoidance_distance AVOIDANCE_VALUE }
```

The rest of the piece is sound. The game has the last word. I take for granted that `CONNECTION_TERRAIN`, `SPAWN_TERRAIN` are defined in a part you did not send.

---

### 437

> **They ask:** Can you mend this?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object GOLD {
>   number_of_groups 1
>   number_of_objects rnd(4,8)
>   group_variance 1
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 9
>   max_distance_to_players 25
>   set_circular_placement
>   min_distance_group_placement 1
>   temp_min_distance_group_placement 15
>   terrain_to_place_on PLAYER_LAND_TERRAIN
> }
> create_object STONE {
>   number_of_groups 1
>   number_of_objects rnd(3,7)
>   group_variance 1
>   group_placement_radius 2
>   set_tight_grouping
>   set_place_for_every_player
>   min_distance_to_players 9
>   max_distance_to_players 25
>   set_circular_placement
>   min_distance_group_placement 1
>   temp_min_distance_group_placement 15
>   terrain_to_place_on PLAYER_LAND_TERRAIN
> }
>
> create_object DLC_PIG {
>   number_of_objects rnd(4,5)
>   group_variance 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 3
>   set_circular_placement
>   find_closest
>   min_distance_group_placement 1
> }
> create_object PLAYER_BOAR {
>   number_of_groups rnd(1,3)
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 15
>   max_distance_to_players 25
>   set_circular_placement
>   min_distance_group_placement 1
>   terrain_to_place_on PLAYER_LAND_TERRAIN
> }
> create_object PLAYER_SHEEP {
>   number_of_objects rnd(1,3)
>   number_of_groups rnd(1,2)
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 15
>   max_distance_to_players 25
>   set_circular_placement
>   min_distance_group_placement 1
>   terrain_to_place_on PLAYER_LAND_TERRAIN
> }
> ```

**Vitruvius:** For things that belong to nobody, such as STONE, `set_place_for_every_player` works only together with `set_gaia_object_only`. That line is gone.

Mended:

```rms
create_object STONE {
  number_of_groups 1
  number_of_objects rnd(3,7)
  group_variance 1
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 25
  set_circular_placement
  min_distance_group_placement 1
  temp_min_distance_group_placement 15
  terrain_to_place_on PLAYER_LAND_TERRAIN
}
```

Everything else may stay as it is. Generate the map and see. I take for granted that `PLAYER_LAND_TERRAIN`, `PLAYER_BOAR`, `PLAYER_SHEEP` are defined in a part you did not send.

---

### 438

> **They ask:** Something in here is broken.
>
> ```rms
> <LAND_GENERATION>
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   95  73  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   96  71  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   97  70  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   97  68  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   98  67  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   98  65  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size  number_of_tiles 1  land_position   98  64  clumping_factor 40 }
> ```

**Vitruvius:** The value after `base_size` is missing. A word that waits for a number may not stand alone. The number itself is lost, so 4 is my choice and not my knowledge.

Mended:

```rms
create_land {  terrain_type MED_WATER  base_size 4  number_of_tiles 1  land_position   98  64  clumping_factor 40 }
```

Nothing else here troubles me. Try it in the game.

---

### 439

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object WOLF
> {
>   number_of_groups          3
>   set_loose_grouping
>   start_random
>   percent_chance 105
>   number_of_objects 1
>   percent_chance 25
>   number_of_objects 2
>   end_random
>   set_scaling_to_map_size
>   set_gaia_object_only
>   min_distance_group_placement 10
>   min_distance_to_players    40
>   max_distance_to_players    120
> }
>
> create_elevation        3
> {
>   base_terrain       LEAVES
>   number_of_clumps     10
>   number_of_tiles     600
>   set_scale_by_groups
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** The chances add up to 130. Only the first 99 count, so what stands last is drawn less often than you wrote, or never. Together they should make 100, so I lowered the first of them.

```rms
create_object WOLF
{
  number_of_groups          3
  set_loose_grouping
  start_random
  percent_chance 75
  number_of_objects 1
  percent_chance 25
  number_of_objects 2
  end_random
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 10
  min_distance_to_players    40
  max_distance_to_players    120
}
```

**2.** `create_elevation 3` has no business in the section before it. Its own heading, `<ELEVATION_GENERATION>`, has been lost.

```rms
<ELEVATION_GENERATION>
create_elevation        3
{
  base_terrain       LEAVES
  number_of_clumps     10
  number_of_tiles     600
  set_scale_by_groups
}
```

The rest of the piece is sound. The game has the last word.

---

### 440

> **They ask:** The lots do not fall as I expect.
>
> ```rms
> <TERRAIN_GENERATION>
> #const DIRT4 42
> #const BAOBABS 49
>
> create_terrain BAOBABS
> {
>   base_terrain                   DIRT4
>   spacing_to_other_terrain_types 3
>   number_of_tiles  14
>   number_of_clumps               6
>   set_scale_by_groups
> }
>
> create_terrain ROAD
> {
>   base_terrain                   LEAVES
>   land_percent                   100
>   number_of_clumps               100
>   set_scale_by_groups
>   spacing_to_other_terrain_types 3
> }
>
> create_terrain GRASS
> {
>   base_terrain                   LEAVES
>   land_percent                   100
>   number_of_clumps               100
> }
>
> create_terrain SAVANNAH
> {
>   base_terrain                   GRASS
>   land_percent                   100
>   number_of_clumps               100
>   terrain_mask 1
> }
>
> create_terrain GRASS
> {
>   base_terrain                   ROAD
>   land_percent                   100
>   number_of_clumps               100
> }
>
> create_terrain GRASS
> {
>   base_terrain                   ROAD
>   land_percent                   100
>   number_of_clumps               100
> }
>
> create_terrain FOREST
> {
>   base_terrain                   GRASS
>   spacing_to_other_terrain_types 3
>   number_of_tiles  20
>   number_of_clumps               3
>   set_scale_by_groups
> }
>
> /* ****************************************************** */
>
> <OBJECTS_GENERATION>
>
> #define GNR_NORMALTC
> #define GNR_STARTVILLS
> #define GNR_CLASSICSCOUT
> #define GNR_REGICIDECLASSIC
>
> #const HERDABLE_A 1060
> #const HERDABLE_B 1060
>
> #define GNR_GIVEHERD_A
> #define GNR_GIVEHERD_B
>
> #define GNR_HERD4CLASSIC_A
> #define GNR_HERD22CLASSIC_B
> #define GNR_HERDBDIST_CL
>
> start_random
> percent_chance 40
> #const HUNTABLE 1019
> percent_chance 50
> #const HUNTABLE 1026
> end_random
>
> #define GNR_GIVEHUNT
> #define GNR_HUNT6MODERN
>
> #const LURABLE_A 1301
> #const LURABLE_B 1301
>
> #define GNR_GIVELURES
> #define GNR_CLASSICLURES
>
> #define GNR_STARTINGGOLD
> #define GNR_STARTINGSTONE
> #define GNR_STARTGOLD66M
> #define GNR_STARTSTONE44M
> #define GNR_STARTGS_3WBLOCK
>
> #define GNR_FARGMODERN_GIVE
> #define GNR_FARSMODERN_GIVE
> #define GNR_FARG_AVOID20PL
> #define GNR_FARS_AVOID20PL
> #define GNR_FARS_GENEROUS
> #define GNR_FARG_GENEROUS
>
> #const KERICEK 1059
> #define GNR_6KER
>
> #include_drs GeneratingObjects.inc
> ```

**Vitruvius:** The chances add up to only 90. In the rest of the games none of them is drawn. Together they should make 100, so I raised the first of them.

So it should stand:

```rms
start_random
percent_chance 50
#const HUNTABLE 1019
percent_chance 50
#const HUNTABLE 1026
end_random
```

Everything else may stay as it is. Generate the map and see. I take for granted that `SAVANNAH` is defined in a part you did not send.

---

### 441

> **They ask:** This is out of a real map, and I spoiled it. Find out how.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DIRT3
> {
>   base_terrain                   DLC_DRYGRASS
>   land_percent                   2
>   number_of_clumps               16
> spacing_to_other_terrain_types 0
> /*
> terrain_mask 1
> */
> }
>
> create_terrain ROAD2
> {
>   base_terrain                   ROAD
>   land_percent                   100
>   number_of_clumps               1000
> spacing_to_other_terrain_types 10
> }
>
> create_terrain DLC_DRYGRASS
> {
>   base_terrain                   ROAD2
>   land_percent                   100
>   number_of_clumps               1000
> spacing_to_other_terrain_types 0
> }
>
> create_terrain DLC_FORESTAUTUMN
> {
>   base_terrain                   DIRT3
>   land_percent                   2
>   number_of_clumps               14
> spacing_to_other_terrain_types 2
> }
>
> create_terrain DLC_BOGLAND
> {
>   base_terrain                   ROAD
>   land_percent                   1
>   number_of_clumps               14
> spacing_to_other_terrain_types 2
> ```

**Vitruvius:** `create_terrain DLC_BOGLAND` has no closing `}`. That one sign keeps the commands apart.

The piece mended:

```rms
create_terrain DLC_BOGLAND
{
  base_terrain                   ROAD
  land_percent                   1
  number_of_clumps               14
spacing_to_other_terrain_types 2
}
```

The rest is in order. I take for granted that `DLC_BOGLAND` is defined in a part you did not send.

---

### 442

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain HILL_TERRAIN
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     height_limits 3 12
>   }
> }
>
>   create_terrain BASE_BLEND_A
>   {
>     base_terrain HILL_TERRAIN
>     number_of_tiles (180 * MAPSCALE_SIDE)
>     number_of_clumps (80 * MAPSCALE_SIDE)
>     height_limits 14 14
>     terrain_mask 1
>   }
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain HILL_TERRAIN
>     land_percent 100
>   number_of_tiles 900
>     number_of_clumps 512
>     set_scale_by_groups
>     height_limits 12 12
>     terrain_mask 1
>   }
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain HILL_TERRAIN
>     number_of_tiles (64 * MAPSCALE_SIDE)
>     number_of_clumps (32 * MAPSCALE_SIDE)
>     height_limits 10 11
> }
> terrain_mask 1
>
>   create_terrain BASE_BLEND_A
>   {
>     base_terrain HILL_TERRAIN
>     number_of_tiles (256 * MAPSCALE_SIDE)
>     number_of_clumps (128 * MAPSCALE_SIDE)
>     height_limits 10 11
>     terrain_mask 1
>   }
>
>   create_terrain BASE_BLEND_B
>   {
>     base_terrain HILL_TERRAIN
>     number_of_tiles (256 * MAPSCALE_SIDE)
>     number_of_clumps (128 * MAPSCALE_SIDE)
>     height_limits 8 11
>     terrain_mask 1
>   }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** After `create_terrain HILL_TERRAIN` stands a second `}` that closes nothing. Take it out.

```rms
create_terrain HILL_TERRAIN
{
  base_terrain BASE_TERRAIN
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
  height_limits 3 12
}
```

**2.** `land_percent` and `number_of_tiles` exclude each other, and `create_terrain BASE_TERRAIN` has both. Keep one. I kept the percentage, for that grows with the size of the map.

```rms
create_terrain BASE_TERRAIN
{
  base_terrain HILL_TERRAIN
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
  height_limits 12 12
  terrain_mask 1
}
```

**3.** The block of `create_terrain BASE_TERRAIN` is closed one line too early, and `terrain_mask 1` is left outside. A setting counts only between the braces.

```rms
create_terrain BASE_TERRAIN
{
  base_terrain HILL_TERRAIN
  number_of_tiles (64 * MAPSCALE_SIDE)
  number_of_clumps (32 * MAPSCALE_SIDE)
  height_limits 10 11
  terrain_mask 1
}
```

Nothing else here troubles me. Try it in the game. I take for granted that `HILL_TERRAIN`, `BASE_TERRAIN`, `BASE_BLEND_A`, `BASE_BLEND_B` are defined in a part you did not send.

---

### 443

> **They ask:** I write comments the way I know from programming. Is that all right here?
>
> > *[Map of 3,215 characters, whole in the lesson itself.]*

**Vitruvius:** That is a remark as C or XS writes it. Here only `/* ... */` is one, with spaces inside the marks.

Put this in its place:

```rms
/* central island part */
```

I have read it, not played it: generate it once and look.

---

[Next page](wounds_v1_16.md)
