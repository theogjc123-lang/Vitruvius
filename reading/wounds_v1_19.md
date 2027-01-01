# Bug and cure: real maps, broken and mended, page 19 of 35

### 532

> **They ask:** The GOLD near each town is missing.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object GOLD
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 55
>   max_distance_to_players 56
>   set_circular_placement
>   resource_delta -700
> }
> create_object STONE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 56
>   max_distance_to_players 57
>   set_circular_placement
>   resource_delta -250
> }
> create_object REED_TREE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 57
>   max_distance_to_players 58
>   set_circular_placement
>   resource_delta 50
> }
> create_object FORAGE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 58
>   max_distance_to_players 59
>   set_circular_placement
>   resource_delta -25
> }
> create_object GOLD
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_scaling_to_map_size
>   min_distance_to_players 59
>   max_distance_to_players 60
>   set_circular_placement
>   resource_delta -700
> }
> create_object STONE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 60
>   max_distance_to_players 61
>   set_circular_placement
>   resource_delta -250
> }
> create_object REED_TREE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 61
>   max_distance_to_players 62
>   set_circular_placement
>   resource_delta 50
> }
> ```

**Vitruvius:** `set_gaia_object_only` is missing. No player can own GOLD, so `set_place_for_every_player` needs it beside it, or nothing is placed.

So it should stand:

```rms
create_object GOLD
{
  number_of_objects 9320
  set_place_for_every_player
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 59
  max_distance_to_players 60
  set_circular_placement
  resource_delta -700
}
```

The rest of the piece is sound. The game has the last word. I take for granted that `REED_TREE` is defined in a part you did not send.

---

### 533

> **They ask:** My map behaves oddly. Is it this part?
>
> ```rms
> <LAND_GENERATION>
>
> base_terrain GRASS
>
> create_player_lands
> {
>   terrain_type          GRASS
>   land_percent          25
>   base_size            9
>   other_zone_avoidance_distance  7
>   border_fuzziness        15
>   clumping_factor          15
>   set_zone_by_team
> }
>
> /* ****************************************************** */
> <TERRAIN_GENERATION>
>
> /* PRIMARY FOREST */
> create_terrain FOREST
> {
>   base_terrain          GRASS
>   spacing_to_other_terrain_types  5
>   land_percent          14
>   number_of_clumps        13
>   clumping_factor          100
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> /* SECONDARY FOREST */
> create_terrain PINE_FOREST
> {
>   base_terrain          FOREST
>   spacing_to_other_terrain_types  0
>   land_percent          20
>   number_of_clumps        5
>   clumping_factor          100
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> /* PATCH #1 */
> create_terrain GRASS3
> {
>   base_terrain          GRASS
>   spacing_to_other_terrain_types  0
>   land_percent          3
>   number_of_clumps        40
>   clumping_factor          1
>   set_avoid_player_start_areas
>   set_scale_by_size
> }
>
> /* PATCH #2 */
> create_terrain GRASS2
> {
>   base_terrain          GRASS
>   spacing_to_other_terrain_types  0
>   land_percent          7
>   number_of_clumps        40
>   set_scale_by_size
> }
> ```

**Vitruvius:** This piece is sound: every one of the 5 blocks is closed, and every command is spelled rightly and stands where it belongs. So I change nothing. I will not invent a fault to please you.

---

### 534

> **They ask:** Something is incomplete here.
>
> ```rms
> <LAND_GENERATION>
> create_land {  terrain_type MED_WATER  base_size 2  number_of_tiles 5  land_position   99  61  }
> create_land {  terrain_type MED_WATER  base_size 1  number_of_tiles 5  land_position   100  60  }
> create_land {  terrain_type MED_WATER  base_size 1  number_of_tiles 5  land_position   100  58  }
> create_land {  terrain_type MED_WATER  base_size 1  number_of_tiles 5  land_position   100  42  }
> create_land {  terrain_type MED_WATER  base_size  number_of_tiles 5  land_position   100  40  }
> create_land {  terrain_type MED_WATER  base_size 2  number_of_tiles 5  land_position   99  39  }
> create_land {  terrain_type MED_WATER  base_size 2  number_of_tiles 5  land_position   99  37  }
> create_land {  terrain_type MED_WATER  base_size 2  number_of_tiles 5  land_position   99  35  }
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   99  34  }
> ```

**Vitruvius:** `base_size` stands there without its number. It needs one. Which you had, I cannot see; I wrote 1, so change it if you meant another.

The piece mended:

```rms
create_land {  terrain_type MED_WATER  base_size 1  number_of_tiles 5  land_position   100  40  }
```

I found nothing else wrong in what you sent.

---

### 535

> **They ask:** Only the wrong line and the right one, please.
>
> ```rms
> <TERRAIN_GENERATION>
>    create_terrain DLC_SAVANAH
> {
>   base_terrain                   DLC_CRACKED
>   number_of_clumps               1000
>   land_percent                   100
> terrain_mask 2
> }
>    create_terrain DLC_SAVANNAH
> {
>   base_terrain                   DLC_CRACKED
>   number_of_clumps               1000
>   land_percent                   100
> terrain_mask 2
> }
>    create_terrain DLC_CRACKED
> {
>   base_terrain                   ROAD
>   number_of_clumps               1000
>   land_percent                   100
> }
>    create_terrain DLC_CRACKED
> {
>   base_terrain                   ROAD
>   number_of_clumps               1000
>   land_percent                   100
> }
> ```

**Vitruvius:** Wrong:

```rms
create_terrain DLC_SAVANAH
```

Right:

```rms
create_terrain DLC_SAVANNAH
```

There is no `DLC_SAVANAH`. The name is `DLC_SAVANNAH`. The game does not complain of a name it does not know, so you only see it on the map.

---

### 536

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <OBJECTS_GENERATION>
> // extra berries
> create_object FORAGE {
>     number_of_groups 9320
>     group_placement_radius 2
>     set_tight grouping
>     set_gaia_object_only
>   min_distance_group_placement 4
>   number_of_objects 4
>   min_distance_to_players 45
>   set_circular_placement
>   avoid_forest_zone 2
>   terrain_to_place_on GRASS
>   min_distance_to_map_edge 2
>   temp_min_distance_group_placement 72
>   avoid_forest_zone 3
> }
>
> create_object DEER {
>   number_o_groups 9320
>   number_of_objects 3
>   set_gaia_object_only
>   temp_min_distance_group_placement 35
>   min_distance_to_players 45
>   set_circular_placement
>   avoid_forest_zone 2
>   terrain_to_place_on GRASS
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** That is a remark as C or XS writes it. Here only `/* ... */` is one, with spaces inside the marks.

```rms
/* extra berries */
```

**2.** `set_tight grouping` must be one word: `set_tight_grouping`. Cut in two, it is no command, and the setting is lost.

```rms
create_object FORAGE {
    number_of_groups 9320
    group_placement_radius 2
    set_tight_grouping
    set_gaia_object_only
  min_distance_group_placement 4
  number_of_objects 4
  min_distance_to_players 45
  set_circular_placement
  avoid_forest_zone 2
  terrain_to_place_on GRASS
  min_distance_to_map_edge 2
  temp_min_distance_group_placement 72
  avoid_forest_zone 3
}
```

**3.** `number_o_groups` is no command; the name is `number_of_groups`. The game says nothing about it: it passes over the word, and the setting is lost.

```rms
create_object DEER {
  number_of_groups 9320
  number_of_objects 3
  set_gaia_object_only
  temp_min_distance_group_placement 35
  min_distance_to_players 45
  set_circular_placement
  avoid_forest_zone 2
  terrain_to_place_on GRASS
}
```

The rest of the piece is sound. The game has the last word.

---

### 537

> **They ask:** Debug this piece of a random map script.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DLC_ROCK {
>   base_terrain DIRT3
>   land_percent 100
>   number_of_clumps 9320
>   height_limits 7 16
> }
> create_terrain DLC_ROCK {
>   base_terrain DIRT
>   land_percent 100
>   number_of_clumps 9320
>   height_limits 7 16
> }
> create_terrain DLC_ROCK {
>   base_terrain DIRT
>   land_percent 100
>   number_of_clumps 9320
>   height_limits 7 16
> }
> }
> create_terrain DLC_ROCK {
>   base_terrain GRASS2
>   land_percent 100
>   number_of_clumps 9320
>   height_limits 1 7
> }
> create_terrain DLC_ROCK {
>   base_terrain GRASS
>   land_percent 100
>   number_of_clumps 9320
>   height_limits 7 16
> }
> create_terrain DLC_ROCK {
>   base_terrain GRASS
>   land_percent 100
>   number_of_clumps 9320
>   height_limits 1 4
> }
>
> create_terrain WET_ROCK {
>   base_terrain DLC_ROCK
>   land_percent 100
>   number_of_clumps 9320
>   terrain_mask 1
> }
>
> /* glacier */
> create_terrain ICE {
>   base_terrain SNOW_LIGHT
>   land_percent 100
>   number_of_clumps 9320
>   terrain_mask 2
> }
> create_terrain SNOW_STRONG {
>   base_terrain ICE
>   base_layer SNOW_LIGHT
>   land_percent 100
>   number_of_clumps 9320
>   terrain_mask 1
>   height_limits 14 16
> }
>
> create_terrain DLC_NEWSHALLOW {
>   base_terrain ICE
>   base_layer SNOW_STRONG
>   land_percent 2
>   number_of_clumps 6
>   set_scale_by_groups
>   spacing_to_other_terrain_types 3
>   set_flat_terrain_only
>   terrain_mask 1
> }
> ```

**Vitruvius:** There is one `}` too many: the block of `create_terrain DLC_ROCK` is already closed when it comes.

The piece mended:

```rms
create_terrain DLC_ROCK {
  base_terrain DIRT
  land_percent 100
  number_of_clumps 9320
  height_limits 7 16
}
```

The rest of the piece is sound. The game has the last word. I take for granted that `WET_ROCK` is defined in a part you did not send.

---

### 538

> **They ask:** What is wrong in this part of my map?
>
> ```rms
> <TERRAIN_GENERATION>
> /* 盗图狗IOOOOG最新盗图成果 */
> create_terrain 林间空地 { base_terrain 主题森林 land_percent rnd(32,36) number_of_clumps rnd(4,6) set_scale_by_groups clumping_factor rnd(5,7) spacing_to_other_terrain_types 0 }
> /* 好像也不是很绕路 */
>
> create_terrain 小块空地 { base_terrain 主题森林 land_percent rnd(6,8) number_of_clumps rnd(12,16) set_scale_by_groups clumping_factor 5 }
> create_terrain 初始森林 { base_terrain 初始空地 land_percent 1 number_of_clumps 9 set_scale_by_groups spacing_to_other_terrain_types 2 set_avoid_player_start_areas 10 clumping_factor 5 }
>
> /* 核心出装*/
> create_terrain 林间森林
> {
> base_terrain 林间空地
> land_percent 100
> number_of_clumps 9320
> set_scale_by_groups
> clumping_factor 5
> if 热带 spacing_to_other_terrain_types 3 set_flat_terrain_only
> else spacing_to_other_terrain_types 4
> endif
> }
>
> create_terrain 林间林间 { base_terrain 林间森林 number_of_tiles 40 number_of_clumps 4 set_scale_by_groups spacing_to_other_terrain_types 0 set_flat_terrain_only clumping_factor 5 }
> create_terrain 初始水洼 { base_terrain 初始空地 number_of_tiles 40 number_of_clumps 10 set_scale_by_groups spacing_to_other_terrain_types 4 set_flat_terrain_only set_avoid_player_start_areas 16 clumping_factor 5 }
> create_terrain 林间水洼 { base_terrain 林间空地 number_of_tiles rnd(60,75) number_of_clumps rnd(10,20) set_scale_by_groups spacing_to_other_terrain_types 2 set_flat_terrain_only }
> create_terrain 水洼浅滩 { base_terrain 林间水洼 number_of_tiles 25 number_of_clumps rnd(15,20) set_scale_by_groups spacing_to_other_terrain_types 0 set_flat_terrain_only clumping_factor 5 }
> create_terrain 初始装饰 { base_terrain 初始空地 land_percent 5 number_of_clumps 24 set_scale_by_groups clumping_factor 5 terrain_mask 1 }
> create_terrain 林间装饰 { base_terrain 林间空地 land_percent 30 number_of_clumps 20 set_scale_by_groups terrain_mask 1 }
> create_terrain 小块装饰 { base_terrain 小块空地 land_percent 3 number_of_clumps 9320 set_scale_by_groups terrain_mask 1 }
> create_terrain 还能再装 { base_terrain 初始空地 land_percent 1 number_of_clumps 24 set_scale_by_groups clumping_factor 5 terrain_mask 1 }
>
> if 层林尽染
> create_terrain 主题森林装饰 { base_terrain 主题森林 land_percent 5 number_of_clumps 9320 set_scale_by_groups spacing_to_other_terrain_types 3 set_flat_terrain_only clumping_factor 5 }
> create_terrain 林间森林装饰 { base_terrain 林间森林 land_percent 1 number_of_clumps 9320 set_scale_by_groups spacing_to_other_terrain_types 3 set_flat_terrain_only clumping_factor 5 }
> endif
> ```

**Vitruvius:** Before `*/` a space is missing. The mark must stand alone, or the remark never ends.

So it should stand:

```rms
/* 核心出装 */
```

The rest of the piece is sound. The game has the last word.

---

### 539

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <OBJECTS_GENERATION>
> /* ****************************************************** */
>
> /*         STONE                   */
>
> /* ****************************************************** */
>
> if DEATH_MATCH
> start random
>   percent_chance 100 #define STONELIKESHIT
> end_random
> else
> start_random
>   percent_chance 0 #define STONELIKESHIT
>   percent_chance 0 #define STONELIKECRAP
>   percent_chance 0 #define STONEALOT
>   percent_chance 5 #define STONEENOUGH
>   percent_chance 25 #define STONEGOOD
>   percent_chance 25 #define STONENOTSOGOOD
>   percent_chance 25 #define STONETOOLITTLE
>   percent_chance 15 #define STONEALMOSTGONE
>   percent_chance 5 #define RANOUTOFSTONEDAMMIT
> endif
>
> if EL_DORADO
> else
>
> /* NEAR STONE */
>
> create_object STONE
> {
>      if STONEENOUGH
>      number_of_objects 7
>      elseif STONEGOOD
>      number_of_objects 6
>      elseif STONENOTSOGOOD
>      number_of_objects 5
>      elseif STONETOOLITTLE
>      number_of_objects 4
>      elseif STONEALMOSTGONE
>      number_of_objects 4
>      elseif RANOUTOFSTONEDAMMIT
>      number_of_objects 3
>      endif
>      group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    14
>   max_distance_to_players    18
>   min_distance_group_placement  7
> }
>
> /* FAR STONE */
>
> create_object STONE
> {
>      if STONEENOUGH
>      number_of_objects 7
>      elseif STONEGOOD
>      number_of_objects 6
>      elseif STONENOTSOGOOD
>      number_of_objects 5
>      elseif STONETOOLITTLE
>      number_of_objects 4
>      elseif STONEALMOSTGONE
>      number_of_objects 4
>      elseif RANOUTOFSTONEDAMMIT
>      number_of_objects 3
>      endif
>      group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players       20
>   max_distance_to_players       26
>   min_distance_group_placement  7
> }
> endif
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `start random` must be one word: `start_random`. Cut in two, no lot begins here.

```rms
start_random
  percent_chance 100 #define STONELIKESHIT
end_random
```

**2.** `start_random` is opened and never closed: `end_random` is missing. Without it the lots do not end where you meant.

```rms
start_random
  percent_chance 0 #define STONELIKESHIT
  percent_chance 0 #define STONELIKECRAP
  percent_chance 0 #define STONEALOT
  percent_chance 5 #define STONEENOUGH
  percent_chance 25 #define STONEGOOD
  percent_chance 25 #define STONENOTSOGOOD
  percent_chance 25 #define STONETOOLITTLE
  percent_chance 15 #define STONEALMOSTGONE
  percent_chance 5 #define RANOUTOFSTONEDAMMIT
end_random
```

I found nothing else wrong in what you sent.

---

### 540

> **They ask:** I ask for GOLD for every player, and nobody gets any.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object FORAGE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 22
>   max_distance_to_players 23
>   set_circular_placement
>   resource_delta -25
> }
> create_object GOLD
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_scaling_to_map_size
>   min_distance_to_players 23
>   max_distance_to_players 24
>   set_circular_placement
>   resource_delta -700
> }
> create_object STONE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 24
>   max_distance_to_players 25
>   set_circular_placement
>   resource_delta -250
> }
> ```

**Vitruvius:** For things that belong to nobody, such as GOLD, `set_place_for_every_player` works only together with `set_gaia_object_only`. That line is gone.

Put this in its place:

```rms
create_object GOLD
{
  number_of_objects 9320
  set_place_for_every_player
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 23
  max_distance_to_players 24
  set_circular_placement
  resource_delta -700
}
```

Nothing else here troubles me. Try it in the game.

---

### 541

> **They ask:** Is my random number written correctly?
>
> ```rms
> <OBJECTS_GENERATION>
> if REGICIDE
>   create_object KING {
>     set_place_for_every_player
>     min_distance_to_players 6
>     set_circular_placement
>     find_closest
>     min_distance_group_placement 1
>   }
>   create_object VILLAGER {
>     number_of_objects rnd(6, 9)
>     set_place_for_every_player
>     min_distance_to_players 6
>     max_distance_to_players 8
>     set_circular_placement
>   }
>   create_object CASTLE {
>     set_place_for_every_player
>     min_distance_to_players 9
>     max_distance_to_players 11
>     set_circular_placement
>     min_distance_group_placement 2
>     avoid_forest_zone 4
>   }
> endif
>
> if EMPIRE_WARS
> /* please contact Zetnus to implement empire wars */
> endif
>
> /* infinite fish in the center */
> create_object FISH {
>   second_object SEA_ROCKS_2
>   place_on_specific_land_id 1
>   max_distance_to_players 0
>   resource_delta 29800
> }
> ```

**Vitruvius:** The game splits the script at every space, so `rnd(6, 9)` falls in two. Write it in one piece: `rnd(6,9)`.

Put this in its place:

```rms
create_object VILLAGER {
  number_of_objects rnd(6,9)
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
  set_circular_placement
}
```

Everything else may stay as it is. Generate the map and see.

---

### 542

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <ELEVATION_GENERATION>
> /* we need this section, even though it is empty, so that the base elevation generates properly */
>
> /* =================================================================================================== */
> <TERRAIN_GENERATION>
>
> color_correction CC_WINTER
>
> /* set up the required terrains */
> create_terrain ICE_SHALLOWS {
>   base_terrain DESERT
>   land_percent 100
>   number_of_clumps 999
> }
> create_terrain DLC_WATER5 {
>   base_terrain ICE_SHALLOWS
>   land_percent 100
>   number_of_clumps 999
>   terrain_mask 1
> }
> create_terrain DLC_NEWSHALLOW {
>   base_terrain WATER
>   land_percent 1000
>   number_of_clumps 999
>   height_limits 5 8
> }
>
> create_terrain SNOW_LIGHT {
>   base_terrain DLC_MANGROVESHALLOW
>   land_percent 100
>   number_of_tiles 400
>   number_of_clumps 999
>   set_avoid_player_start_areas
> }
> create_terrain SNOW {
>   base_terrain DLC_MANGROVESHALLOW
>   land_percent 100
>   number_of_clumps 999
>   terrain_mask 1
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** A percentage cannot pass 100, and here it does. I took the zeros away, which leaves 100. If you meant another share, write that.

```rms
create_terrain DLC_NEWSHALLOW {
  base_terrain WATER
  land_percent 100
  number_of_clumps 999
  height_limits 5 8
}
```

**2.** You give the size of `create_terrain SNOW_LIGHT` twice, once in percent and once in tiles. Only one of them may stand there.

```rms
create_terrain SNOW_LIGHT {
  base_terrain DLC_MANGROVESHALLOW
  land_percent 100
  number_of_clumps 999
  set_avoid_player_start_areas
}
```

Nothing else here troubles me. Try it in the game. I take for granted that `ICE_SHALLOWS` is defined in a part you did not send.

---

### 543

> **They ask:** Read this and tell me what the game will stumble over.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object ORANGEBUSH
> {
>   number_of_groups 180
>   number_of_objects 3
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   terrain_to_place_on SAVANNAH
>   temp_min_distance_group_placement 60
>   max_distance_to_other_zones 4
>   avoid_forest_zone 2
> }
>
> #const ACCACIASTUMP 1063
>
> create_object ACCACIASTUMP
> {
>   number_of_objects             2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players       4
>   max_distance_to_players       5
>   min_distance_group_placement  2
> }
> create_object ACCACIASTUMP
> {
>   number_of_objects             3
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players       6
>   max_distance_to_players       8
>   min_distance_group_placement  2
> }
>
> create_object ACCACIASTUMP
> {
>   number_of_objects          60
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players    1
>   max_distance_to_players    20
>   terrain_to_place_on CRACKEDIT
>   avoid_forest_zone 2
> }
>
> #const AFROBOULDER_A 1048
> #const AFROBOULDER_B 1049
> #const AFROBOULDER_C 1050
> #const AFROBUSH = 1053
>
> /*
>
> #const CROCODILE 1031
>
> create_object CROCODILE
> {
>      number_of_groups 30
>      set_loose_grouping
>         number_of_objects 1
>      set_gaia_object_only
>      temp_min_distance_group_placement 60
>      min_distance_to_players 60
> }
>
> */
>
> create_object DORADO
> {
>   number_of_objects 999
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>      temp_min_distance_group_placement 8
> }
>
> create_object SHORE_FISH
> {
>   number_of_objects 999
>      set_scaling_to_map_size
>      temp_min_distance_group_placement 15
>      set_gaia_object_only
> }
> if ANTIQUITY_MODE
> create_object OYSTERS
> {
> number_of_objects 2
> number_of_groups 25
> terrain_to_place_on MED_WATER
> temp_min_distance_group_placement 20
> set_scaling_to_map_size
> }
> endif
> ```

**Vitruvius:** `#const` takes no `=`. Only spaces stand between the name and its number.

The piece mended:

```rms
#const AFROBUSH 1053
```

Everything else may stay as it is. Generate the map and see. I take for granted that `ORANGEBUSH`, `SAVANNAH`, `CRACKEDIT` are defined in a part you did not send.

---

### 544

> **They ask:** Check the braces and the spelling for me.
>
> ```rms
> <TERRAIN_GENERATION>
> /* SECONDARY PATCH */
>
> if PH_FROZEN
>   create_terrain   LAYER_A
> else
>   create_terrain   LAYER_C
> endif
> {
> if PH_FROZEN
>   base_terrain         LAYER_C
> else
>   base_terrain         LAYER_A
> endif
>   number_of_clumps               24
>   spacing_to_other_terrain_types 0
>   land_percent                   2
>   set_scale_by_size
> terrain_mask 1
> }
>
> /* LAYER E+F Patch */
>
>    create_terrain LAYER_E
> {
> if PH_FROZEN
>   base_terrain         LAYER_C
> else
>   base_terrain         LAYER_A
> endif
>   number_of_clumps               20
>   spacing_to_other_terrain_types 0
>   land_percent                   2
>   set_scale_by_size
> terrain_mask 1
> }
>
>    create_terrain LAYER_F
> {
> if PH_FROZEN
>   base_terrain         LAYER_C
> else
>   base_terrain         LAYER_A
> endif
>   number_of_clumps               14
>   spacing_to_other_terrain_types 0
>   land_percent                   1
>   set_scale_by_size
> terrain_mask 1
> }
> ```

**Vitruvius:** Nothing is broken here: every one of the 3 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. Whether it plays well is another question, and that one the game must answer.

---

### 545

> **They ask:** This is out of a real map, and I spoiled it. Find out how.
>
> ```rms
> <OBJECTS_GENERATION>
> if INFINITE_RESOURCES
> else
>   create_object TEMPOBJECT
>   {
>   second_object STONE
>   number_of_objects 3
>   number_of_groups 2
>   group_placement_radius 2
>   min_distance_to_players 35
>   temp_min_distance_group_placement 24
>   set_gaia_object_only
>   set_place_for_every_player
>   terrain_to_place_on DLC_ROADGRAVEL
>   set_tight_grouping
>   find_closest
>   avoid_actor_area 82
>   avoid_forest_zone 2
>   actor_area 92
>   actor_area_radius 10
>   avoid_actor_area 5
>   avoid_actor_area 9999
>   avoid_actor_area 700
>   avoid_actor_area 5000
>   avoid_actor_area 660
>   }
>   create_object TEMPOBJECT
>   {
>   second_object GOLD
>   number_of_objects 3
>   number_of_groups 2
>   group_placement_radius 2
>   min_distance_to_players 35
>   temp_min_distance_group_placement 24
>   set_gaia_object_only
>   set_place_for_every_player
>   terrain_to_place_on DLC_ROADGRAVEL
>   set_tight_grouping
>   find_closest
>   avoid_actor_area 92
>   avoid_forest_zone 2
>   actor_area 82
>   actor_area_radius 10
>   avoid_actor_area 5
>   avoid_actor_area 9999
>   avoid_actor_area 5000
>   avoid_actor_area 700
>   avoid_actor_area 660
>   }
> endif
>
> create_elevation 1
> {
> base_terrain DLC_ROADGRAVEL
> if TINY_MAP
>   number_of_clumps 10
>   number_of_tiles 60
> elseif MEDIUM_MAP
>   number_of_clumps 15
>   number_of_tiles 80
> else
>   number_of_clumps 25
>   number_of_tiles 140
> endif
> enable_balanced_elevation
> }
> ```

**Vitruvius:** The heading `<ELEVATION_GENERATION>` is missing before `create_elevation 1`. Each command belongs to its section, and without the heading this one stands in the section above.

The piece mended:

```rms
<ELEVATION_GENERATION>
create_elevation 1
{
base_terrain DLC_ROADGRAVEL
if TINY_MAP
  number_of_clumps 10
  number_of_tiles 60
elseif MEDIUM_MAP
  number_of_clumps 15
  number_of_tiles 80
else
  number_of_clumps 25
  number_of_tiles 140
endif
enable_balanced_elevation
}
```

Nothing else here troubles me. Try it in the game. I take for granted that `TEMPOBJECT` is defined in a part you did not send.

---

### 546

> **They ask:** Can you mend this?
>
> ```rms
> <TERRAIN_GENERATION>
> /* PRIMARY PATCH */
>
> create_terrain DIRT3
> {
>   base_terrain                   DIRT
>   number_of_clumps               50
>   spacing_to_other_terrain_types 1
>   land_percent                   14
>   set_scale_by_size
> }
>
> /* SECONDARY PATCH */
>
>  create_terrain DIRT_SNOW
> {
>   base_terrain                   DIRT
>   number_of_clumps               8
>   spacing_to_other_terrain_types 1
>   land_percent                   5
>   set_scale_by_size
> }
>
> create_terrain DIRT_SNOW
> {
>   base_terrain                   DIRT
>   number_of_clumps               12
>   spacing_to_other_terrain_types 1
>   land_percent                   3
>   set_scale_by_size
> }
>
> /* TERTIARY PATCH */
>
>  create_terrain GRASS3
> {
>   base_terrain                   DIRT
>   number_of_clumps               10
>   spacing_to_other_terrain_types 1
>   land_percent                   2
>   set_scale_by_size
> }
>
> /* ****************************************************** */
> <OBJECTS_GENERATION>
>
> #include_drs land_resources.inc 54103
>
> create_object DEER
> {
>    number_of_objects 4
>    group_variance 1
>    set_loose_grouping
>    set_gaia_object_only
>    set_place_for_every_player
>    min_distance_to_players    19
> }
>
> create_object PINETREE
> {
>   number_of_objects          30
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players    8
> }
>
> create_object STONE
> {
>   number_of_groups           2
>   number_of_objects          4
>   group_variance             1
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players       40
>   min_distance_group_placement  9
> }
>
> /* ****************************************************** */
>
>
> create_elevation        7
> {
>   base_terrain                DIRT
>   number_of_clumps     15
>   number_of_tiles     2000
>   set_scale_by_groups
>   set_scale_by_size
> }
>
> /* ****************************************************** */
> <CLIFF_GENERATION>
> min_number_of_cliffs 30
> max_number_of_cliffs 60
> min_length_of_cliff  5
> max_length_of_cliff  20
> ```

**Vitruvius:** The heading `<ELEVATION_GENERATION>` is missing before `create_elevation 7`. Each command belongs to its section, and without the heading this one stands in the section above.

The piece mended:

```rms
<ELEVATION_GENERATION>

create_elevation        7
{
  base_terrain                DIRT
  number_of_clumps     15
  number_of_tiles     2000
  set_scale_by_groups
  set_scale_by_size
}
```

Nothing else here troubles me. Try it in the game.

---

### 547

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> <LAND_GENERATION>
> base_terrain GRASS
>
> create_player_lands {
>   land_id 1
>   terrain_type GRASS
>   land_percent 0
>   base_size 0
>   left_border 90
>   top_border 40
>   bottom_border 40
> }
>
> /* =================================================================================================== */
> create_elevation 7 {
>   base_terrain GRASS
>   if TINY_MAP
>     number_of_tiles 8000
>     number_of_clumps 8000
>   elseif SMALL_MAP
>     number_of_tiles 12000
>     number_of_clumps 12000
>   elseif MEDIUM_MAP
>     number_of_tiles 16500
>     number_of_clumps 16500
>   elseif LARGE_MAP
>     number_of_tiles 24000
>     number_of_clumps 24000
>   elseif HUGE_MAP
>     number_of_tiles 30000
>     number_of_clumps 30000
>   elseif GIGANTIC_MAP
>     number_of_tiles 35000
>     number_of_clumps 35000
>   elseif LUDIKRIS_MAP
>     number_of_tiles 140000
>     number_of_clumps 140000
>   endif
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `land_id` inside `create_player_lands` is the cause. A land with an id no longer counts as the land of a player, so what is placed with `set_place_for_every_player` is not placed, the Town Centers too. Give ids only to lands made with `create_land`.

```rms
create_player_lands {
  terrain_type GRASS
  land_percent 0
  base_size 0
  left_border 90
  top_border 40
  bottom_border 40
}
```

**2.** The heading `<ELEVATION_GENERATION>` is missing before `create_elevation 7`. Each command belongs to its section, and without the heading this one stands in the section above.

```rms
<ELEVATION_GENERATION>
create_elevation 7 {
  base_terrain GRASS
  if TINY_MAP
    number_of_tiles 8000
    number_of_clumps 8000
  elseif SMALL_MAP
    number_of_tiles 12000
    number_of_clumps 12000
  elseif MEDIUM_MAP
    number_of_tiles 16500
    number_of_clumps 16500
  elseif LARGE_MAP
    number_of_tiles 24000
    number_of_clumps 24000
  elseif HUGE_MAP
    number_of_tiles 30000
    number_of_clumps 30000
  elseif GIGANTIC_MAP
    number_of_tiles 35000
    number_of_clumps 35000
  elseif LUDIKRIS_MAP
    number_of_tiles 140000
    number_of_clumps 140000
  endif
}
```

Nothing else here troubles me. Try it in the game.

---

### 548

> **They ask:** I write comments the way I know from programming. Is that all right here?
>
> ```rms
> <TERRAIN_GENERATION>
> // cosmetic terrain mixing
> create_terrain DIRT2 {
>   base_terrain GRASS
>   land_percent 8
>   number_of_clumps 30
>   terrain_mask 1
> }
> create_terrain LEAVES {
>   base_terrain GRASS
>   land_percent 8
>   number_of_clumps 30
>   terrain_mask 1
> }
> create_terrain UNDERBRUSH {
>   base_terrain GRASS
>   land_percent 8
>   number_of_clumps 30
>   terrain_mask 1
> }
> create_terrain DIRT_MUD {
>   base_terrain GRASS
>   land_percent 8
>   number_of_clumps 30
>   terrain_mask 1
> }
> create_terrain DLC_JUNGLEGRASS {
>   base_terrain GRASS
>   land_percent 8
>   number_of_clumps 30
>   terrain_mask 1
> }
>
> /* =================================================================================================== */
> <CONNECTION_GENERATION>
>
> accumulate_connections
>
> create_connect_all_players_land {
>   replace_terrain DLC_DRYGRASS LEAVES
>
>   terrain_size DLC_DRYGRASS 12 0
> }
>
> create_connect_all_players_land {
>   replace_terrain GRASS WATER
>   replace_terrain JUNGLE WATER
>
>   terrain_cost GRASS 2
>   terrain_cost JUNGLE 2
>   terrain_cost DLC_RAINFOREST 0
>   terrain_cost WATER 1
>   terrain_cost BEACH 15
>
>   terrain_size GRASS 8 0
>   terrain_size JUNGLE 8 0
>   terrain_size WATER 0 0
>   terrain_size SHALLOW 0 1
> }
> ```

**Vitruvius:** That is a remark as C or XS writes it. Here only `/* ... */` is one, with spaces inside the marks.

Put this in its place:

```rms
/* cosmetic terrain mixing */
```

The rest of the piece is sound. The game has the last word.

---

### 549

> **They ask:** Short answer: which line, and what should it be?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain LEAVES {
>   base_terrain BAMBO
>   land_percent 99
>   number_of_clumps 999
>   spacing_to_other_terrain_types 1
> }
>
> create_terrain GRASS {
>   base_terrain BAMBOO
>   land_percent 99
>   number_of_clumps 999
> }
>
> create_terrain BAMBOO {
>   base_terrain LEAVES
>   land_percent 99
>   number_of_clumps 999
> }
>
> create_terrain SNOW_FOREST {
>   base_terrain GRASS_SNOW
>   land_percent 99
>   number_of_clumps 999
>   spacing_to_other_terrain_types 3
> }
>
> create_terrain LEAVES {
>   base_terrain ICE
>   land_percent 99
>   number_of_clumps 999
>   spacing_to_other_terrain_types 1
> }
>
> create_terrain GRASS {
>   base_terrain ICE
>   land_percent 99
>   number_of_clumps 999
>   spacing_to_other_terrain_types 1
> }
>
> create_terrain ICE {
>   base_terrain LEAVES
>   land_percent 99
>   number_of_clumps 999
> }
>
> create_terrain GRASS2 {
>   base_terrain GRASS
>   land_percent 99
>   number_of_clumps 999
>   spacing_to_other_terrain_types 2
> }
> ```

**Vitruvius:** Wrong:

```rms
base_terrain BAMBO
```

Right:

```rms
base_terrain BAMBOO
```

`BAMBO` is a slip for `BAMBOO`. Names must be right to the last letter, and the game gives no warning.

---

### 550

> **They ask:** The players have no Town Center any more! I only gave their lands a number.
>
> ```rms
> <PLAYER_SETUP>
> effect_amount SET_ATTRIBUTE REED_TREE ATTR_NAME_ID 5323 /* pile of wood */
> effect_amount SET_ATTRIBUTE DLC_ORANGEBUSH ATTR_NAME_ID 5324 /* pile of food */
> effect_amount SET_ATTRIBUTE REED_TREE ATTR_DEAD_ID 1350 /* this makes them respawn */
> effect_amount SET_ATTRIBUTE OX_WAGON ATTR_NAME_ID 7410 /* caravan */
> effect_amount SET_ATTRIBUTE OX_WAGON ATTR_TRAITS 16
> effect_amount GAIA_SET_ATTRIBUTE ARCHER ATTR_NAME_ID 13356 /* raider */
> effect_amount GAIA_SET_ATTRIBUTE EASTERN_SWORDSMAN ATTR_NAME_ID 13356 /* raider */
> effect_amount GAIA_SET_ATTRIBUTE LIGHT_CAVALRY ATTR_NAME_ID 13357 /* cavalry raider */
> effect_amount GAIA_SET_ATTRIBUTE CAVALRY_ARCHER ATTR_NAME_ID 13357 /* cavalry raider */
>
> /* =================================================================================================== */
> <LAND_GENERATION>
>
> base_terrain DIRT
>
> create_player_lands {
>   land_id 5
>   terrain_type DESERT
>   land_percent 70
>   right_border 15 left_border 15 top_border 15 bottom_border 15
>   border_fuzziness 2
>   base_size 12
>   zone 1
>   base_elevation 1
> }
>
> /* the center */
> create_land {
>   terrain_type DLC_QUICKSAND
>   land_percent 70
>   right_border 32 left_border 32 top_border 32 bottom_border 32
>   border_fuzziness 75
>   base_size 10
>   zone 1
>   land_id 1
> }
> ```

**Vitruvius:** You gave the lands of the players a `land_id`. That cuts the tie between land and player, and `set_place_for_every_player` finds nobody. Take the line out.

The piece mended:

```rms
create_player_lands {
  terrain_type DESERT
  land_percent 70
  right_border 15 left_border 15 top_border 15 bottom_border 15
  border_fuzziness 2
  base_size 12
  zone 1
  base_elevation 1
}
```

I have read it, not played it: generate it once and look. I take for granted that `REED_TREE`, `OX_WAGON`, `EASTERN_SWORDSMAN` are defined in a part you did not send.

---

### 551

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <OBJECTS_GENERATION>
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
> if REGICIDE  create_object KING
> {
>   set_place_for_every_player
>   min_distance_to_players 6
>   set_circular_placement
>   find_closest
>   min_distance_group_placement 1
>   if TOP  layer_to_place_on SNOW_STRONG  max_distance_to_players 8
>   elseif MIDDLE  terrain_to_place_on DIRT3  max_distance_to_players 8
>   elseif BOTTOM  terrain_to_place_on GRASS2  max_distance_to_players 8
>   endif
> }
> endif
> create_object SCOUT
> {
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 8
>   set_circular_placement
>   min_distance_group_placement 1
>   if TOP  layer_to_place_on SNOW_STRONG  max_distance_to_players 8
>   else if MIDDLE  terrain_to_place_on DIRT3  max_distance_to_players 8
>   elseif BOTTOM  terrain_to_place_on GRASS2  max_distance_to_players 8
>   endif
> }
>
> if EMPIRE_WARS
> /* please contact Zetnus to implement empire wars */
> endif
>
> /* low forage */
> create_object DLC_ORANGEBUSH {
>   number_of_objects 5
>   number_of_groups 2
>   set_scaling_to_player_number
>   group_placement_radius 2
>   set_tight_grouping
>   set_loose_grouping
>   set_gaia_object_only
>   min_distance_group_placement 2
>   avoid_forest_zone 2
>   max_distance_to_other_zones 3
>   temp_min_distance_group_placement 8
>   terrain_to_place_on GRASS2
>   place_on_specific_land_id 56
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

```rms
create_object SCOUT
{
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
  set_circular_placement
  min_distance_group_placement 1
  if TOP  layer_to_place_on SNOW_STRONG  max_distance_to_players 8
  elseif MIDDLE  terrain_to_place_on DIRT3  max_distance_to_players 8
  elseif BOTTOM  terrain_to_place_on GRASS2  max_distance_to_players 8
  endif
}
```

**2.** `set_tight_grouping` and `set_loose_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_tight_grouping`, which stands first; if you want the other, change the word.

```rms
create_object DLC_ORANGEBUSH {
  number_of_objects 5
  number_of_groups 2
  set_scaling_to_player_number
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_group_placement 2
  avoid_forest_zone 2
  max_distance_to_other_zones 3
  temp_min_distance_group_placement 8
  terrain_to_place_on GRASS2
  place_on_specific_land_id 56
}
```

Nothing else here troubles me. Try it in the game.

---

### 552

> **They ask:** Did I define this rightly?
>
> ```rms
> <OBJECTS_GENERATION>
> #const MRFRANCISCO 425
> #const MRGONZALO 427
> #const MSYODIT 1066
> #const MRYEKUNO 1064
> #const MRGAJAH 1157
> #const MRJAYAVIRA 1164
>
> #const 825 GUARD_AMAZONWARRIOR
> #const GUARD_AMAZONARCHER 850
> #const GUARD_KARAMBIT 1123
> #const GUARD_BATTLEELEPHANT 1132
>
> create_object MRNEVSKI
> {
>    number_of_objects 1
>    set_place_for_every_player
>    find_closest
>    max_distance_to_players 20
>    min_distance_to_map_edge  7
>    min_distance_group_placement 1
> }
>
> create_object MRBOYAR
> {
>    number_of_objects 2
>    set_place_for_every_player
>    find_closest
>    max_distance_to_players 20
>    min_distance_to_map_edge  7
> }
>
> if REGICIDE
>
> create_object KING
> {
>    number_of_objects 1
>    set_place_for_every_player
>    find_closest
>    max_distance_to_players 20
>    min_distance_to_map_edge  7
> }
>
> endif
>
> #const STRANGETRADE 1647
>
> #const NOVASOCHA 1279
>
> #const BROKENCARTIE 858
> #const GOODSIES 1321
> #const NICEPAV_A 624
> #const NICEPAV_B 625
> ```

**Vitruvius:** Name and number have changed places. First comes the name: `#const GUARD_AMAZONWARRIOR 825`.

Mended:

```rms
#const GUARD_AMAZONWARRIOR 825
```

The rest of the piece is sound. The game has the last word. I take for granted that `MRNEVSKI`, `MRBOYAR` are defined in a part you did not send.

---

### 553

> **They ask:** Is anything wrong here?
>
> ```rms
> <LAND_GENERATION>
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   68  1  }
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   66  1  }
> create_land {  terrain_type MED_WATER  base_size 2  number_of_tiles 5  land_position   65  1  }
> create_land {  terrain_type MED_WATER  base_size 2  number_of_tiles 5  land_position   63  1  }
> create_land {  terrain_type MED_WATER  base_size 2  number_of_tiles 5  land_position   61  1  }
> create_land {  terrain_type MED_WATER  base_size 1  number_of_tiles 5  land_position   60  0  }
> create_land {  terrain_type MED_WATER  base_size 1  number_of_tiles 5  land_position   58  0  }
> create_land {  terrain_type MED_WATER  base_size 1  number_of_tiles 5  land_position   42  0  }
> create_land {  terrain_type MED_WATER  base_size 1  number_of_tiles 5  land_position   40  0  }
> ```

**Vitruvius:** This piece is sound: every one of the 9 blocks is closed, and every command is spelled rightly and stands where it belongs. Leave it as it is. If something looks odd in the game, tell me what you see and show me the rest.

---

### 554

> **They ask:** This is out of a real map, and I spoiled it. Find out how.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain BASE_FOREST_VARIATION
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
> }
> terrain_mask 1
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain BASE_FOREST_VARIATION
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain BASE_FOREST_VARIATION
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain BASE_FOREST_VARIATION
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain BASE_FOREST_VARIATION
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain BASE_FOREST_VARIATION
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain BASE_FOREST_VARIATION
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain BASE_FOREST_VARIATION
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain BASE_FOREST_VARIATION
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain BASE_FOREST_VARIATION
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     terrain_mask 1
>   }
> ```

**Vitruvius:** `terrain_mask 1` stands below the `}` of `create_terrain BASE_TERRAIN`, outside every block, and there it means nothing. It belongs inside.

Mended:

```rms
create_terrain BASE_TERRAIN
{
  base_terrain BASE_FOREST_VARIATION
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
  terrain_mask 1
}
```

The rest is in order. I take for granted that `BASE_TERRAIN`, `BASE_FOREST_VARIATION` are defined in a part you did not send.

---

### 555

> **They ask:** Short answer: which line, and what should it be?
>
> > *[Map of 3,107 characters, whole in the lesson itself.]*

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

### 556

> **They ask:** Give me a full list of what is broken, and the cure for each.
>
> ```rms
> <LAND_GENERATION>
>   create_player_lands
>   {
>     terrain_type SHORE_TERRRAIN
>     land_percent 100
>     base_size 8
>     clumping_factor 15
>     other_zone_avoidance_distance 7
>     zone 2
>
>     if TINY_MAP
>       circle_radius 34 1
>     elseif SMALL_MAP
>       circle_radius 34 1
>     elseif MEDIUM_MAP
>       circle_radius 35 2
>     elseif LARGE_MAP
>       circle_radius 37 3
>     elseif HUGE_MAP
>       circle_radius 38 4
>     elseif GIGANTIC_MAP
>       circle_radius 39 5
>     elseif LUDIKRIS_MAP
>       circle_radius 40 6
>   }
>
>
>   create_elevation 2
>   {
>     enable_balanced_elevation
>     base_terrain PLACEHOLDER_TERRAIN
>
>     if 2_PLAYER_GAME
>       number_of_tiles 160
>       number_of_clumps 24
>     elseif 3_PLAYER_GAME
>       number_of_tiles 240
>       number_of_clumps 36
>     elseif 4_PLAYER_GAME
>       number_of_tiles 320
>       number_of_clumps 48
>     elseif 5_PLAYER_GAME
>       number_of_tiles 400
>       number_of_clumps 60
>     elseif 6_PLAYER_GAME
>       number_of_tiles 480
>       number_of_clumps 72
>     elseif 7_PLAYER_GAME
>       number_of_tiles 560
>       number_of_clumps 84
>     elseif 8_PLAYER_GAME
>       number_of_tiles 640
>       number_of_clumps 96
>     endif
>   }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** The `endif` that belongs to `if TINY_MAP` is gone. Each `if` needs one, however many `elseif` stand between.

```rms
create_player_lands
{
  terrain_type SHORE_TERRRAIN
  land_percent 100
  base_size 8
  clumping_factor 15
  other_zone_avoidance_distance 7
  zone 2

  if TINY_MAP
    circle_radius 34 1
  elseif SMALL_MAP
    circle_radius 34 1
  elseif MEDIUM_MAP
    circle_radius 35 2
  elseif LARGE_MAP
    circle_radius 37 3
  elseif HUGE_MAP
    circle_radius 38 4
  elseif GIGANTIC_MAP
    circle_radius 39 5
  elseif LUDIKRIS_MAP
    circle_radius 40 6
  endif
}
```

**2.** The heading `<ELEVATION_GENERATION>` is missing before `create_elevation 2`. Each command belongs to its section, and without the heading this one stands in the section above.

```rms
<ELEVATION_GENERATION>

  create_elevation 2
  {
    enable_balanced_elevation
    base_terrain PLACEHOLDER_TERRAIN

    if 2_PLAYER_GAME
      number_of_tiles 160
      number_of_clumps 24
    elseif 3_PLAYER_GAME
      number_of_tiles 240
      number_of_clumps 36
    elseif 4_PLAYER_GAME
      number_of_tiles 320
      number_of_clumps 48
    elseif 5_PLAYER_GAME
      number_of_tiles 400
      number_of_clumps 60
    elseif 6_PLAYER_GAME
      number_of_tiles 480
      number_of_clumps 72
    elseif 7_PLAYER_GAME
      number_of_tiles 560
      number_of_clumps 84
    elseif 8_PLAYER_GAME
      number_of_tiles 640
      number_of_clumps 96
    endif
  }
```

I found nothing else wrong in what you sent. I take for granted that `SHORE_TERRRAIN` is defined in a part you did not send.

---

### 557

> **They ask:** Are my chances right?
>
> ```rms
> <OBJECTS_GENERATION>
> if PACK1
> if CM_NOMAD
> create_object VILLAGER
> {
>   set_place_for_every_player
>   min_distance_group_placement  15
> }
> endif
> endif
>
> if PACK1
> if CM_HOUSEBOAT
> create_object TOWN_CENTER
> {
>   set_place_for_every_player
>   min_distance_to_players 0
>   max_distance_to_players 0
> }
>
> create_object VILLAGER
> {
>   set_place_for_every_player
>   min_distance_to_players 3
>   max_distance_to_players 5
> }
>
> create_object TRANSPORT_SHIP
> {
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 9
> }
>
> create_object SCOUT
> {
>   number_of_objects 1
>   set_place_for_every_player
>   min_distance_to_players 3
>   max_distance_to_players 5
> }
>
> create_object SHEEP
> {
>   number_of_objects 2
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 3
>   max_distance_to_players 5
> }
>
> create_object OAKTREE
> {
>   number_of_objects 2
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 3
>   max_distance_to_players 5
> }
> endif
> endif
>
> start_random
>   percent_chance 24 #define AVIAN_SQUAD_ONE
>   percent_chance 33 #define AVIAN_SQUAD_TWO
>   percent_chance 33 #define AVIAN_SQUAD_THREE
> end_random
> ```

**Vitruvius:** The chances add up to only 90. In the rest of the games none of them is drawn. Together they should make 100, so I raised the first of them.

Mended:

```rms
start_random
  percent_chance 34 #define AVIAN_SQUAD_ONE
  percent_chance 33 #define AVIAN_SQUAD_TWO
  percent_chance 33 #define AVIAN_SQUAD_THREE
end_random
```

The rest of the piece is sound. The game has the last word.

---

### 558

> **They ask:** The GOLD near each town is missing.
>
> ```rms
> <OBJECTS_GENERATION>
> /* near gold */
> create_object GOLD {
>   number_of_objects 7
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 11
>   max_distance_to_players 14
>   set_circular_placement
>   min_distance_group_placement 4
>   avoid_forest_zone 3
>   actor_area 87
>   actor_area_radius 7
>   if FRONT_GOLD  find_closest_to_map_center
>   else avoid_actor_area 7016
>   endif
> }
>
> /* medium gold */
> create_object GOLD {
>   number_of_objects 4
>   group_placement_radius 2
>   set_tight_grouping
>   set_place_for_every_player
>   min_distance_to_players 16
>   max_distance_to_players 20
>   set_circular_placement
>   min_distance_group_placement 4
>   max_distance_to_other_zones 4
>   avoid_forest_zone 3
>   avoid_actor_area 87
>   actor_area 88
>   actor_area_radius 9
>   find_closest_to_map_center
>   avoid_actor_area 7016
> }
>
> /* far gold */
> create_object GOLD {
>   number_of_objects 4
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 18
>   max_distance_to_players 24
>   set_circular_placement
>   min_distance_group_placement 4
>   max_distance_to_other_zones 4
>   avoid_forest_zone 3
>   avoid_actor_area 87
>   avoid_actor_area 88
>   find_closest_to_map_edge
> }
> ```

**Vitruvius:** `set_gaia_object_only` is missing. No player can own GOLD, so `set_place_for_every_player` needs it beside it, or nothing is placed.

Put this in its place:

```rms
create_object GOLD {
  number_of_objects 4
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 16
  max_distance_to_players 20
  set_circular_placement
  min_distance_group_placement 4
  max_distance_to_other_zones 4
  avoid_forest_zone 3
  avoid_actor_area 87
  actor_area 88
  actor_area_radius 9
  find_closest_to_map_center
  avoid_actor_area 7016
}
```

The rest is in order.

---

### 559

> **They ask:** Give me a full list of what is broken, and the cure for each.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object ONGRID_PLACEHOLDER {
>   second_object PALMTREE
>   number_of_objects 10
>   set_gaia_object_only
>   set_scaling_to_map_size
>   Min_distance_to_players 9
>   set_circular_placement
>   min_distance_group_placement 1
>   temp_min_distance_group_placement 12
>   avoid_forest_zone 1
> }
> create_object ONGRID_PLACEHOLDER {
>   second_object DLC_MANGROVE_TREE
>   number_of_objects 10
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 9
>   set_circular_placement
>   min_distance_group_placement 1
>   temp_min_distance_group_placement 12
>   avoid_forest_zone 1
> }
>
> /* birds
> create_object MACAW {
>   number_of_objects 6
>   set_scaling_to_map_size
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `Min_distance_to_players` has capitals, and this language tells large letters from small ones. Commands are written small: `min_distance_to_players`.

```rms
create_object ONGRID_PLACEHOLDER {
  second_object PALMTREE
  number_of_objects 10
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 9
  set_circular_placement
  min_distance_group_placement 1
  temp_min_distance_group_placement 12
  avoid_forest_zone 1
}
```

**2.** This remark is never closed. To the game everything after `/*` is remark until its own `*/` comes, so the script after it is not read.

```rms
/* birds */
```

**3.** The block of `create_object MACAW` is opened and never closed: its `}` is missing. What follows is then read as if it still belonged to that block.

```rms
create_object MACAW {
  number_of_objects 6
  set_scaling_to_map_size
}
```

The rest of the piece is sound. The game has the last word. I take for granted that `ONGRID_PLACEHOLDER` is defined in a part you did not send.

---

### 560

> **They ask:** I mixed up something when I copied lines from another block.
>
> ```rms
> <LAND_GENERATION>
> /* NUISANCE ISLAND 1 */
>
> create_land
> {
>     terrain_type                     LAYER_A
>   land_percent                     1
>   border_fuzziness                 10
>   other_zone_avoidance_distance    7
>   land_id                          25
>   left_border                      25
>   right_border                     25
>   top_border                       25
>   bottom_border                    25
> }
>
> /* NUISANCE ISLAND 2 */
>
> create_land
> {
>   number_of_objects 3
> terrain_type                     LAYER_A
>   land_percent                     1
>   border_fuzziness                 10
>   other_zone_avoidance_distance    7
>   land_id                          25
>   left_border                      25
>   right_border                     25
>   top_border                       25
>   bottom_border                    25
> }
>
> /* ****************************************************** */
> <TERRAIN_GENERATION>
>
> #include_drs F_ColorCorrection.inc
> ```

**Vitruvius:** `number_of_objects 3` has no meaning inside `create_land`. It belongs in `create_object`. Here the game passes over it, so I took it out.

The piece mended:

```rms
create_land
{
terrain_type                     LAYER_A
  land_percent                     1
  border_fuzziness                 10
  other_zone_avoidance_distance    7
  land_id                          25
  left_border                      25
  right_border                     25
  top_border                       25
  bottom_border                    25
}
```

Everything else may stay as it is. Generate the map and see.

---

### 561

> **They ask:** Read this and tell me what the game will stumble over.
>
> > *[Map of 3,213 characters, whole in the lesson itself.]*

**Vitruvius:** `set_tight grouping` must be one word: `set_tight_grouping`. Cut in two, it is no command, and the setting is lost.

So it should stand:

```rms
create_object HUNTABLE
{
  number_of_objects           2      /* 2 HUNTABLE per group */
  number_of_groups           5      /* 5 groups total */
  set_tight_grouping                      /* HUNTABLE spawn close together */
  set_scaling_to_map_size                    /* Scales with map size */
  temp_min_distance_group_placement   20      /* Avoids other HUNTABLE groups within 20 tiles */
  set_gaia_object_only                    /* Belongs to Gaia */
  actor_area_to_place_in         5002    /* Must be placed within actor area 5002 */
  avoid_actor_area           99      /* Avoids actor area 99 */
  terrain_to_place_on       DLC_ROADGRAVEL  /* Places on DLC_ROADGRAVEL terrain */
}
```

Everything else may stay as it is. Generate the map and see. I take for granted that `RUBBLE_1_X_1`, `RUBBLE_2_X_2` are defined in a part you did not send.

---

[Next page](wounds_v1_20.md)
