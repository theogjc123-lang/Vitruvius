# Bug and cure: real maps, broken and mended, page 19 of 34

### 530

> **They ask:** The game acts as if the script ended in the middle.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain JUNGLE
> {
>   base_terrain                   GRASS3
>   spacing_to_other_terrain_types 5
>   land_percent                   12
>   number_of_clumps               15
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> /* PRIMARY PATCH
>
> create_terrain SHALLOW
> {
>   base_terrain                   WATER
>   number_of_clumps               8
>   spacing_to_other_terrain_types 0
>   land_percent                   8
>   set_scale_by_size
> }
>
> create_terrain WATER
> {
>   base_terrain                   GRASS3
>   spacing_to_other_terrain_types 5
>   land_percent                   1
>   number_of_clumps               5
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> /* PRIMARY PATCH */
>
> create_terrain DIRT3
> {
>   base_terrain                   GRASS3
>   number_of_clumps               8
>   spacing_to_other_terrain_types 0
>   land_percent                   6
>   set_scale_by_size
> }
> ```

**Vitruvius:** This remark is never closed. To the game everything after `/*` is remark until its own `*/` comes, so the script after it is not read.

The piece mended:

```rms
/* PRIMARY PATCH */
```

The rest is in order.

---

### 531

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <LAND_GENERATION>
> if GIGANTIC_MAP
> create_land
> {
> if DESERT_MAP
>     terrain_type                     DIRT
> elseif ALPINE_MAP
>     terrain_type                     GRASS2
> else
>     terrain_type                     GRASS
> endif
>
>   land_percent                     1
>   border_fuzziness                 10
>   other_zone_avoidance_distance    7
>   land_id                          21
>   left_border                      20
>   right_border                     20
>   top_border                       20
>   bottom_border                    20
> }
>
> create_land
> {
> if DESERT_MAP
>     terrain_type                     DIRT
> elseif ALPINE_MAP
>     terrain_type                     GASS2
> else
>     terrain_type                     GRASS
> endif
>
>   land_percent                     1
>   border_fuzziness                 10
>   other_zone_avoidance_distance    7
>   land_id                          22
>   left_border                      20
>   right_border                     20
>   top_border                       20
>   bottom_border                    20
> }
>
> create_land
> {
> if DESERT_MAP
>     terrain_type                     DIRT
> elseif ALPINE_MAP
>     terrain_type                     GRASS2
> else
>     terrain_type                     GRASS
> endif
>
>   land_percent                     1
>   border_fuzziness                 10
>   other_zone_avoidance_distance    7
>   land_id                          24
>   left_border                      20
>   right_border                     20
>   top_border                       20
>   bottom_border                    20
> }
> }
> endif
>
> /* ******************************************************
>
> create_terrain MED_WATER
> {
> base_terrain WATER
> number_of_clumps               10
> spacing_to_other_terrain_types 2
> land_percent 40
> }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** `GASS2` is a slip for `GRASS2`. Names must be right to the last letter, and the game gives no warning.

```rms
create_land
{
if DESERT_MAP
    terrain_type                     DIRT
elseif ALPINE_MAP
    terrain_type                     GRASS2
else
    terrain_type                     GRASS
endif

  land_percent                     1
  border_fuzziness                 10
  other_zone_avoidance_distance    7
  land_id                          22
  left_border                      20
  right_border                     20
  top_border                       20
  bottom_border                    20
}
```

**2.** After `create_land` stands a second `}` that closes nothing. Take it out.

```rms
create_land
{
if DESERT_MAP
    terrain_type                     DIRT
elseif ALPINE_MAP
    terrain_type                     GRASS2
else
    terrain_type                     GRASS
endif

  land_percent                     1
  border_fuzziness                 10
  other_zone_avoidance_distance    7
  land_id                          24
  left_border                      20
  right_border                     20
  top_border                       20
  bottom_border                    20
}
```

**3.** The `*/` at the end of this remark is missing, and the remark swallows what comes after it. A later `*/` does not save you, for remarks may stand inside one another, and each needs its own end.

```rms
/* ****************************************************** */
```

**4.** `create_terrain MED_WATER` has no business in the section before it. Its own heading, `<TERRAIN_GENERATION>`, has been lost.

```rms
<TERRAIN_GENERATION>

create_terrain MED_WATER
{
base_terrain WATER
number_of_clumps               10
spacing_to_other_terrain_types 2
land_percent 40
}
```

Nothing else here troubles me. Try it in the game.

---

### 532

> **They ask:** I get the wrong case on some settings.
>
> ```rms
> <LAND_GENERATION>
>   base_terrain BASE_TERRAIN
>   enable_waves 0
>
>   create_land
>   {
>     terrain_type BASE_TERRAIN
>     land_percent 100
>     base_size 2
>     top_border 32
>     left_border 32
>     right_border 32
>     bottom_border 32
>     land_position 40 40
>     base_elevation 16
>   }
>
>   create_land
>   {
>     terrain_type LAVA_TERRAIN
>
>     if TINY_MAP
>       base_size 5
>       number_of_tiles 160
>     elseif SMALL_MAP
>       base_size 6
>       number_of_tiles 240
>     elseif MEDIUM_MAP
>       base_size 11
>       number_of_tiles 650
>     elseif LARGE_MAP
>       base_size 14
>       number_of_tiles 1100
>     elseif HUGE_MAP
>       base_size 16
>       number_of_tiles 1400
>     else if GIGANTIC_MAP
>       base_size 18
>       number_of_tiles 1750
>     elseif LUDIKRIS_MAP
>       base_size 46
>       number_of_tiles 10000
>     endif
>
>     clumping_factor 15
>     land_position 50 50
>     base_elevation 12
>     land_id 420
>   }
> ```

**Vitruvius:** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

Mended:

```rms
create_land
{
  terrain_type LAVA_TERRAIN

  if TINY_MAP
    base_size 5
    number_of_tiles 160
  elseif SMALL_MAP
    base_size 6
    number_of_tiles 240
  elseif MEDIUM_MAP
    base_size 11
    number_of_tiles 650
  elseif LARGE_MAP
    base_size 14
    number_of_tiles 1100
  elseif HUGE_MAP
    base_size 16
    number_of_tiles 1400
  elseif GIGANTIC_MAP
    base_size 18
    number_of_tiles 1750
  elseif LUDIKRIS_MAP
    base_size 46
    number_of_tiles 10000
  endif

  clumping_factor 15
  land_position 50 50
  base_elevation 12
  land_id 420
}
```

The rest of the piece is sound. The game has the last word. I take for granted that `BASE_TERRAIN`, `LAVA_TERRAIN` are defined in a part you did not send.

---

### 533

> **They ask:** Is anything wrong here?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DLC_JUNGLEGRASS
> {
>   base_terrain                   LEAVES
>   spacing_to_other_terrain_types 0
>   land_percent                   100
>   number_of_clumps               100
> }
>
> create_terrain DLC_JUNGLELEAVES
> {
>   base_terrain                   GRASS3
>   spacing_to_other_terrain_types 0
>   land_percent                   100
>   number_of_clumps               100
> }
>
> create_terrain DLC_JUNGLELEAVES
> {
>   base_terrain                   GRASS3
>   spacing_to_other_terrain_types 0
>   land_percent                   100
>   number_of_clumps               100
> }
>
> create_terrain DLC_WATER5
> {
> base_terrain WATER
> number_of_clumps 100
> spacing_to_other_terrain_types 0
> land_percent 100
> }
>
> #define AZUREMASKING
> #include_drs F_WaterMasking.inc
>
> create_terrain DLC_JUNGLEROAD
> {
> base_terrain ROAD
> number_of_clumps 100
> land_percent 100
> }
>
> create_terrain DLC_JUNGLEROAD
> {
> base_terrain ROAD
> number_of_clumps 100
> land_percent 100
> }
>
> create_terrain DLC_JUNGLEROAD
> {
> base_terrain ROAD
> number_of_clumps 100
> land_percent 100
> }
>
> create_terrain DLC_JUNGLEROAD
> {
> base_terrain ROAD
> number_of_clumps 100
> land_percent 100
> }
>
> create_terrain DLC_JUNGLEROAD
> {
> base_terrain ROAD
> number_of_clumps 100
> land_percent 100
> }
> ```

**Vitruvius:** This piece is sound: every one of the 9 blocks is closed, and every command is spelled rightly and stands where it belongs. I take for granted that `DLC_JUNGLEROAD` is defined in a part you did not send. Whether it plays well is another question, and that one the game must answer.

---

### 534

> **They ask:** The players have no Town Center any more! I only gave their lands a number.
>
> ```rms
> /* ****************************************************** */
>
> <LAND_GENERATION>
>
> base_terrain PALM_DESERT
>
> create_player_lands
> {
>   land_id 9
>      terrain_type GRASS
>      land_percent 100
>      base_size 9
>      border_fuzziness 100
>      clumping_factor 20
>      set_zone_by_team
> right_border 20
> bottom_border 20
> left_border 20
> top_border 20
>      other_zone_avoidance_distance 4
> }
>
> /* **************************************** */
> <TERRAIN_GENERATION>
>
> create_terrain WATER
> {
> base_terrain PALM_DESERT
> land_percent 100
> }
>
> create_terrain GRASS2
> {
> base_terrain WATER
> number_of_clumps 10
> spacing_to_other_terrain_types 9
> land_percent 60
> }
>
> create_terrain BAMBOO
> {
> base_terrain GRASS2
> number_of_clumps 100
> spacing_to_other_terrain_types 6
> land_percent 8
> }
>
> create_terrain MED_WATER
> {
> base_terrain WATER
> number_of_clumps 10
> spacing_to_other_terrain_types 2
> land_percent 40
> }
> ```

**Vitruvius:** You gave the lands of the players a `land_id`. That cuts the tie between land and player, and `set_place_for_every_player` finds nobody. Take the line out.

Put this in its place:

```rms
create_player_lands
{
     terrain_type GRASS
     land_percent 100
     base_size 9
     border_fuzziness 100
     clumping_factor 20
     set_zone_by_team
right_border 20
bottom_border 20
left_border 20
top_border 20
     other_zone_avoidance_distance 4
}
```

I have read it, not played it: generate it once and look.

---

### 535

> **They ask:** Only the wrong line and the right one, please.
>
> > *[Map of 3,321 characters, whole in the lesson itself.]*

**Vitruvius:** Wrong:

```rms
create_terrain FOREST { base_terrain UNDERBRUSH land_percent 1000 number_of_clumps 9320 spacing_to_other_terrain_types 0 }
```

Right:

```rms
create_terrain FOREST { base_terrain UNDERBRUSH land_percent 100 number_of_clumps 9320 spacing_to_other_terrain_types 0 }
```

A percentage cannot pass 100, and here it does. I took the zeros away, which leaves 100. If you meant another share, write that.

---

### 536

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> <LAND_GENERATION>
> start random
> percent_chance 25
>   #define WINTER
> percent_chance 25
>   #define SPRING
> percent_chance 25
>   #define SUMMER
> percent_chance 25
>   #define AUTUMN
> end_random
>
> if WINTER
> base_terrain ICE
> elseif SPRING
> base_terrain ICE
> elseif SUMMER
> base_terrain WATER
> else
> base_terrain WATER
> endif
>
> if WINTER
> create_player_lands
> {
>   land_id 7
> terrain_type SNOW
> land_percent 100
> base_size 15
> set_zone_by_team
> other_zone_avoidance_distance 20
> }
> else
> create_player_lands
> {
> terrain_type GRASS2
> land_percent 100
>   number_of_tiles 900
> base_size 15
> set_zone_by_team
> other_zone_avoidance_distance 20
> }
> endif
>
> <TERRAIN_GENERATION>
> if SPRING
> create_terrain FOREST
> {
>   base_terrain GRASS2
>   land_percent 20
>   number_of_clumps 30
>   clumping_factor 50
>   set_scale_by_groups
>   set_avoid_player_start_areas
>   spacing_to_other_terrain_types 3
> }
> endif
>
> if AUTUMN
> create_terrain FOREST
> {
>   base_terrain GRASS2
>   land_percent 20
>   number_of_clumps 30
>   clumping_factor 50
>   set_scale_by_groups
>   set_avoid_player_start_areas
>   spacing_to_other_terrain_types 3
> }
> endif
>
> if SUMMER
> create_terrain FOREST
> {
>   base_terrain GRASS2
>   land_percent 20
>   number_of_clumps 30
>   clumping_factor 50
>   set_avoid_player_start_areas
>   set_scale_by_groups
>   spacing_to_other_terrain_types 3
> }
> endif
>
> if WINTER
> create_terrain SNOW_FOREST
> {
>   base_terrain SNOW
>   land_percent 20
>   number_of_clumps 30
>   clumping_factor 50
>   set_avoid_player_start_areas
>   set_scale_by_groups
>   spacing_to_other_terrain_types 3
> }
> endif
>
> if AUTUMN
> create_terrain LEAVES
> {
>   base_terrain GRASS2
>   land_percent 10
>   number_of_clumps 90
>   set_scale_by_groups
> }
> endif
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `start random` must be one word: `start_random`. Cut in two, no lot begins here.

```rms
start_random
percent_chance 25
  #define WINTER
percent_chance 25
  #define SPRING
percent_chance 25
  #define SUMMER
percent_chance 25
  #define AUTUMN
end_random
```

**2.** `land_id` inside `create_player_lands` is the cause. A land with an id no longer counts as the land of a player, so what is placed with `set_place_for_every_player` is not placed, the Town Centers too. Give ids only to lands made with `create_land`.

```rms
create_player_lands
{
terrain_type SNOW
land_percent 100
base_size 15
set_zone_by_team
other_zone_avoidance_distance 20
}
```

**3.** You give the size of `create_player_lands` twice, once in percent and once in tiles. Only one of them may stand there.

```rms
create_player_lands
{
terrain_type GRASS2
land_percent 100
base_size 15
set_zone_by_team
other_zone_avoidance_distance 20
}
```

Nothing else here troubles me. Try it in the game.

---

### 537

> **They ask:** Please find the mistake.
>
> ```rms
> <TERRAIN_GENERATION>
>    create_terrain LAYER_C
> {
>    base_terrain LAYER_F
>   land_percent                   100
>   number_of_clumps               1000
> }
>
>    create_terrain LAYER_C
> {
>    base_terrain LAYER_F
>   land_percent                   100
>   number_of_clumps               1000
> }
>
>    create_terrain LAYER_C
> {
>    base_terrain LAYER_F
>   land_percent                   100
>   number_of_clumps               1000
> }
>
>    create_terrain LAYER_C
> {
>    base_terrain LAYER_B
>   land_percent                   100
>   number_of_clumps               1000
>
> create_terrain LAYER_B
> {
>    base_terrain       LAYER_C
>   spacing_to_other_terrain_types 1
>   land_percent                   3
>   number_of_clumps               26
>   terrain_mask 2
> }
>
> create_terrain LAYER_B
> {
>    base_terrain       LAYER_C
>   spacing_to_other_terrain_types 1
>   land_percent                   2
>   number_of_clumps               40
>   terrain_mask 2
> }
> ```

**Vitruvius:** A `}` has been lost at the end of `create_terrain LAYER_C`. Every `{` needs its partner, and here the next command begins while the block is still open.

So it should stand:

```rms
create_terrain LAYER_C
{
   base_terrain LAYER_B
  land_percent                   100
  number_of_clumps               1000
}
```

Nothing else here troubles me. Try it in the game.

---

### 538

> **They ask:** Something in here is broken.
>
> ```rms
> <PLAYER_SETUP>
> start_random
> percent_chance 50
>     #define HOT
> percent_chance 50
>     #define NOT
> end_random
>
> if HOT
>   #const GROUND 6
>   #const WOODS 13
>   #const PATCH1 9
>   #const PATCH2 11
> else
>   #const 12 GROUND
>   #const WOODS 17
>   #const PATCH1 9
>   #const PATCH2 6
> endif
>
> <LAND_GENERATION>
> base_terrain ROCKS
> create_player_lands
> {
>   terrain_type GROUND
>   land_percent 100
>   base_size 9
>   base_elevation 7
>   other_zone_avoidance_distance 20
> }
>
> <ELEVATION_GENERATION>
>
> <TERRAIN_GENERATION>
> create_terrain WOODS
> {
>   base_terrain GROUND
>   land_percent 15
>   number_of_clumps 24
>   set_scale_by_groups
>   set_avoid_player_start_areas
> }
> create_terrain PATCH1
> {
>   base_terrain GROUND
>   land_percent 15
>   number_of_clumps 24
>   set_scale_by_groups
> }
> create_terrain PATCH2
> {
>   base_terrain ROCKS
>   land_percent 100
>   height_limits 0 0
>   spacing_to_other_terrain_types 7
> }
> create_terrain SHALLOW
> {
>   base_terrain PATCH2
>   number_of_clumps 8
>   set_scale_by_groups
>   land_percent 2
> }
> create_terrain WATER
> {
>   base_terrain SHALLOW
>   number_of_clumps 8
>   set_scale_by_groups
>   number_of_tiles 50
> } #define STANDARD_RESOURCES #define TEAM_RANDOM
>
> /* ****************************************************** */
>
> <OBJECTS_GENERATION> #define TCMODE
> ```

**Vitruvius:** Name and number have changed places. First comes the name: `#const GROUND 12`.

Mended:

```rms
#const GROUND 12
```

The rest is in order. I take for granted that `ROCKS` is defined in a part you did not send.

---

### 539

> **They ask:** There are several mistakes in here. Find them all.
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
>   if DEATH_MATCH
>   else
>     create_terrain WATER_A
>     {
>       base_terrain BASE_FOREST
>       number_of_tiles 16
>       number_of_clumps 2
>       set_scale_by_groups
> }
> spacing_to_other_terrain_types 1
>   endif
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** The `endif` that belongs to `if COLLAPSE` is gone. Each `if` needs one, however many `elseif` stand between.

```rms
if COLLAPSE
  create_terrain BASE_FOREST_BLEND
  {
    base_terrain BASE_FOREST
    land_percent 100
    number_of_clumps 512
    set_scale_by_groups
    terrain_mask 1
  }

  create_terrain BASE_FOREST_BLEND
  {
    base_terrain BASE_FOREST
    land_percent 100
    number_of_clumps 512
    set_scale_by_groups
    terrain_mask 1
  }

  create_terrain BASE_FOREST_BLEND
  {
    base_terrain BASE_FOREST
    land_percent 100
    number_of_clumps 512
    set_scale_by_groups
    terrain_mask 1
  }

  create_terrain BASE_FOREST_BLEND
  {
    base_terrain BASE_FOREST
    land_percent 100
    number_of_clumps 512
    set_scale_by_groups
    terrain_mask 1
  }

  create_terrain BASE_FOREST_BLEND
  {
    base_terrain BASE_FOREST
    land_percent 100
    number_of_clumps 512
    set_scale_by_groups
    terrain_mask 1
  }

  create_terrain BASE_FOREST_BLEND
  {
    base_terrain BASE_FOREST
    land_percent 100
    number_of_clumps 512
    set_scale_by_groups
    terrain_mask 1
  }

  create_terrain BASE_FOREST_BLEND
  {
    base_terrain BASE_FOREST
    land_percent 100
    number_of_clumps 512
    set_scale_by_groups
    terrain_mask 1
  }

  create_terrain BASE_FOREST_BLEND
  {
    base_terrain BASE_FOREST
    land_percent 100
    number_of_clumps 512
    set_scale_by_groups
    terrain_mask 1
  }
endif
```

**2.** The block of `create_terrain WATER_A` is closed one line too early, and `spacing_to_other_terrain_types 1` is left outside. A setting counts only between the braces.

```rms
create_terrain WATER_A
{
  base_terrain BASE_FOREST
  number_of_tiles 16
  number_of_clumps 2
  set_scale_by_groups
  spacing_to_other_terrain_types 1
}
```

I found nothing else wrong in what you sent. I take for granted that `BASE_FOREST_BLEND`, `BASE_FOREST`, `WATER_A` are defined in a part you did not send.

---

### 540

> **They ask:** One setting is ignored.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object     DLC_BOXTURTLE { resource_delta rnd(-99,9900) number_of_objects 2 set_scaling_to_map_size set_gaia_object_only max_distance_to_other_zones 0 }
> create_object     SALMON { number_of_objects 1 resource_delta rnd(-99,2333) set_scaling_to_map_size set_gaia_object_only max_distance_to_other_zones 2 }
> create_object     DORADO { number_of_objects 1 resource_delta rnd(-99,2333) set_scaling_to_map_size set_gaia_object_only max_distance_to_other_zones 2 }
> create_object     MARLIN1 { number_of_objects 1 resource_delta rnd(-99,9900) set_scaling_to_map_size set_gaia_object_only max_distance_to_other_zones 2 }
> create_object     GREAT_FISH_MARLIN { number_of_objects 1 resource_delta rnd(-99,9900) set_scaling_to_map_size set_gaia_object_only max_distance_to_other_zones 4 }
> create_object     SNAPPER { number_of_objects 1 resource_delta rnd(-99,2333) set_scaling_to_map_size set_gaia_object_only max_distance_to_other_zones 2 }
> create_object     FISH { number_of_objects 1 resource_delta rnd(-99,9900) set_scaling_to_map_size set_gaia_object_only max_distance_to_other_zones 2 }
>
> /* 资源 */
> /* avoid_other_land_zones 2 是动物世界版本新增加内容，很好 */
> create_object 有好果子吃
> { resource_delta rnd(-124,125) set_circular_placement number_of_objects 6 number_of_groups 1 set_place_for_every_player set_gaia_object_only min_distance_to_players 10 max_distance_to_players 12 set_tight_grouping min_distance_group_placement 6 }
>
> create_object GOLD
> { resource_delta rnd(-799,1200) set_circular_placement number_of_objects 8 number_of_groups 1 set_place_for_every_player set_gaia_object_only min_distance_to_players 14 max_distance_to_players 16 set_tight grouping min_distance_group_placement 6 }
> ```

**Vitruvius:** `set_tight grouping` must be one word: `set_tight_grouping`. Cut in two, it is no command, and the setting is lost.

Mended:

```rms
create_object GOLD
{ resource_delta rnd(-799,1200) set_circular_placement number_of_objects 8 number_of_groups 1 set_place_for_every_player set_gaia_object_only min_distance_to_players 14 max_distance_to_players 16 set_tight_grouping min_distance_group_placement 6 }
```

The rest is in order.

---

### 541

> **They ask:** Look at my numbers, please. Is one impossible?
>
> ```rms
> /* =================================================================================================== */
> <TERRAIN_GENERATION>
>
> color_correction CC_JUNGLE
>
> create_terrain DLC_ROCK { base_terrain GRASS land_percent 100 number_of_clumps 9320 height_limits 1 7 }
>
> create_terrain DLC_MANGROVESHALLOW {
>   base_terrain DLC_ROCK
>   land_percent 100
>   number_of_clumps 9320
>   height_limits 1 7
>   spacing_to_other_terrain_types 1
>   set_flat_terrain_only
> }
> create_terrain DLC_MANGROVESHALLOW {
>   base_terrain DLC_ROCK
>   land_percent 1000
>   number_of_clumps 9320
>   height_limits 1 7
>   spacing_to_other_terrain_types 1
>   set_flat_terrain_only
> }
>
> create_terrain RICE_FARM_66% { base_terrain DLC_MANGROVESHALLOW land_percent 100 number_of_clumps 9320 height_limits 1 7 terrain_mask 2 }
> create_terrain RICE_FARM_66% { base_terrain DLC_MANGROVESHALLOW land_percent 100 number_of_clumps 9320 height_limits 1 7 terrain_mask 2 }
> create_terrain RICE_FARM_66% { base_terrain DLC_MANGROVESHALLOW land_percent 100 number_of_clumps 9320 height_limits 1 7 terrain_mask 2 }
> create_terrain RICE_FARM_66% { base_terrain DLC_MANGROVESHALLOW land_percent 100 number_of_clumps 9320 height_limits 1 7 terrain_mask 2 }
> ```

**Vitruvius:** A percentage cannot pass 100, and here it does. I took the zeros away, which leaves 100. If you meant another share, write that.

The piece mended:

```rms
create_terrain DLC_MANGROVESHALLOW {
  base_terrain DLC_ROCK
  land_percent 100
  number_of_clumps 9320
  height_limits 1 7
  spacing_to_other_terrain_types 1
  set_flat_terrain_only
}
```

Nothing else here troubles me. Try it in the game.

---

### 542

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <TERRAIN_GENERATION>
>
> #const 41 SAVANNAH
>
> create_terrain VODA
> {
>   base_terrain                   WATER
>   land_percent                   100
>   number_of_tiles 400
>   number_of_clumps               1000
> }
>
> create_terrain VODA
> {
>   base_terrain                   DIRT
>   land_percent                   1
>   number_of_clumps               6
> }
>
> create_terrain VODA
> {
>   Base_Terrain                   DIRT
>   land_percent                   1
>   number_of_clumps               6
> }
>
> create_terrain VODA
> {
>   base_terrain                   DIRT
>   land_percent                   1
>   number_of_clumps               6
> }
>
> create_terrain VODA
> {
>   base_terrain                   DIRT
>   land_percent                   1
>   number_of_clumps               6
> }
>
> create_terrain LAYER_A
> {
>   base_terrain                   DIRT
>   land_percent                   100
>   number_of_clumps               1000
> }
>
> create_terrain LAYER_A
> {
>   base_terrain                   DIRT
>   land_percent                   100
>   number_of_clumps               1000
> }
>
> create_terrain LAYER_A
> {
>   base_terrain                   DIRT
>   land_percent                   100
>   number_of_clumps               1000
> }
>
> create_terrain LAYER_A
> {
>   base_terrain                   DIRT
>   land_eprcent                   100
>   number_of_clumps               1000
> }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** Name and number have changed places. First comes the name: `#const SAVANNAH 41`.

```rms
#const SAVANNAH 41
```

**2.** `land_percent` and `number_of_tiles` exclude each other, and `create_terrain VODA` has both. Keep one. I kept the percentage, for that grows with the size of the map.

```rms
create_terrain VODA
{
  base_terrain                   WATER
  land_percent                   100
  number_of_clumps               1000
}
```

**3.** `Base_Terrain` has capitals, and this language tells large letters from small ones. Commands are written small: `base_terrain`.

```rms
create_terrain VODA
{
  base_terrain                   DIRT
  land_percent                   1
  number_of_clumps               6
}
```

**4.** In `create_terrain LAYER_A` the word `land_eprcent` is misspelt. It should be `land_percent`. There is no error message for this, so the line simply does nothing.

```rms
create_terrain LAYER_A
{
  base_terrain                   DIRT
  land_percent                   100
  number_of_clumps               1000
}
```

The rest is in order.

---

### 543

> **They ask:** I removed a line that looked like a title. Was that wrong?
>
> ```rms
> <ELEVATION_GENERATION>
> if TINY_MAP
>   create_elevation 5
> elseif SMALL_MAP
>   create_elevation 5
> elseif MEDIUM_MAP
>   create_elevation 6
> elseif LARGE_MAP
>   create_elevation 6
> elseif HUGE_MAP
>   create_elevation 7
> elseif GIGANTIC_MAP
>   create_elevation 7
> endif
>
> {
>   number_of_tiles 10000
>   number_of_clumps 1000
>   base_terrain ICE
>   set_scale_by_groups
> }
> create_elevation 3
> {
>   number_of_tiles 2500
>   number_of_clumps 24
>   base_terrain GRASS_SNOW
>   set_scale_by_groups
> }
>
> create_terrain DIRT_SNOW
> {
>   base_terrain ICE
>   land_percent 100
> if TINY_MAP
>     height_limits 5 5
> elseif SMALL_MAP
>     height_limits 5 5
> elseif MEDIUM_MAP
>     height_limits 6 6
> elseif LARGE_MAP
>     height_limits 6 6
> elseif HUGE_MAP
>     height_limits 7 7
> elseif GIGANTIC_MAP
>     height_limits 7 7
> endif
>
> }
> ```

**Vitruvius:** `create_terrain DIRT_SNOW` has no business in the section before it. Its own heading, `<TERRAIN_GENERATION>`, has been lost.

Here it is as it should be:

```rms
<TERRAIN_GENERATION>
create_terrain DIRT_SNOW
{
  base_terrain ICE
  land_percent 100
if TINY_MAP
    height_limits 5 5
elseif SMALL_MAP
    height_limits 5 5
elseif MEDIUM_MAP
    height_limits 6 6
elseif LARGE_MAP
    height_limits 6 6
elseif HUGE_MAP
    height_limits 7 7
elseif GIGANTIC_MAP
    height_limits 7 7
endif

}
```

I found nothing else wrong in what you sent.

---

### 544

> **They ask:** Is anything wrong here?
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
>   number_of_objects 1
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

**Vitruvius:** I find no fault in it: every one of the 4 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. So I change nothing. I will not invent a fault to please you.

---

### 545

> **They ask:** I removed a line that looked like a title. Was that wrong?
>
> ```rms
> <LAND_GENERATION>
> create_player_lands
> {
>   terrain_type GROUND
>   land_percent 100
> if TINY_MAP
>     base_size 15
> elseif SMALL_MAP
>     base_size 21
> elseif MEDIUM_MAP
>     base_size 22
> elseif LARGE_MAP
>     base_size 23
> elseif HUGE_MAP
>     base_size 24
> elseif GIGANTIC_MAP
>     base_size 25
> endif
>
>   set_zone_by_team
>   other_zone_avoidance_distance 7
> }
>
> create_elevation 2
> {
>   base_terrain GROUND
>   number_of_tiles 1250
>   number_of_clumps 24
>   set_scale_by_groups
> }
>
> <TERRAIN_GENERATION>
> create_terrain MED_WATER
> {
>   base_terrain WATER
>   land_percent 100
>   number_of_clumps 100
>   spacing_to_other_terrain_types 2
> }
> create_terrain WOODS
> {
>   base_terrain GROUND
>   land_percent 12
>   number_of_clumps 24
>   set_scale_by_groups
>   set_avoid_player_start_areas
>   spacing_to_other_terrain_types 2
> }
> ```

**Vitruvius:** The heading `<ELEVATION_GENERATION>` is missing before `create_elevation 2`. Each command belongs to its section, and without the heading this one stands in the section above.

The piece mended:

```rms
<ELEVATION_GENERATION>
create_elevation 2
{
  base_terrain GROUND
  number_of_tiles 1250
  number_of_clumps 24
  set_scale_by_groups
}
```

Everything else may stay as it is. Generate the map and see. I take for granted that `GROUND`, `WOODS` are defined in a part you did not send.

---

### 546

> **They ask:** check this please
>
> ```rms
> <OBJECTS_GENERATION>
> /* 2nd gold */
>
> if INFINITE_RESOURCES
> else
>
> create_object GOLD
> {
>   number_of_objects          4
>   group_placement_radius     3
>   set_tight grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    13
>   max_distance_to_players    60
>   find_closest
>   avoid_actor_area 6159
>   max_distance_to_other_zones  5
>   avoid_forest_zone 2
>
>   actor_area 61
>   actor_area_radius 10
>
>     if EMPIRE_WARS
>
>   avoid_actor_area 171
>   avoid_actor_area 40
>   avoid_actor_area 94
>   avoid_actor_area 8
>   avoid_actor_area 9
>   avoid_actor_area 99
>   avoid_actor_area 80 /* blacksmith */
>   avoid_actor_area 51 /* barracks */
>
>     else
>
>   avoid_actor_area 14 /* kericek */
>   avoid_actor_area 12 /* Primary gold, only use if no ew */
>
>     endif
>
>     if GNR_SPLITSTARTGOLDS
>   avoid_actor_area 2670
>     endif
>
>   min_distance_group_placement 3
> }
>
> endif
>
> /* 3rd gold */
>
> if INFINITE_RESOURCES
> else
>
> create_object GOLD
> {
>   number_of_objects          3
>   group_placement_radius     3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    19
>   max_distance_to_players    60
>   /* find_closest */
>   avoid_actor_area 6159
>   max_distance_to_other_zones  2
>   avoid_forest_zone 1
>
>   actor_area 62
>   actor_area_radius 5
>   avoid_actor_area 61
>
>     if EMPIRE_WARS
>
>   avoid_actor_area 171
>   avoid_actor_area 40
>   avoid_actor_area 94
>   avoid_actor_area 8
>   avoid_actor_area 9
>   avoid_actor_area 99
>   avoid_actor_area 80 /* blacksmith */
>   avoid_actor_area 51 /* barracks */
>
>     else
>
>   avoid_actor_area 14 /* kericek */
>   avoid_actor_area 12 /* Primary gold, only use if no ew */
>
>     endif
>
>     if GNR_SPLITSTARTGOLDS
>   avoid_actor_area 2670
>     endif
>
>   min_distance_group_placement 3
> }
>
> endif
> ```

**Vitruvius:** `set_tight grouping` must be one word: `set_tight_grouping`. Cut in two, it is no command, and the setting is lost.

Put this in its place:

```rms
create_object GOLD
{
  number_of_objects          4
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    13
  max_distance_to_players    60
  find_closest
  avoid_actor_area 6159
  max_distance_to_other_zones  5
  avoid_forest_zone 2

  actor_area 61
  actor_area_radius 10

    if EMPIRE_WARS

  avoid_actor_area 171
  avoid_actor_area 40
  avoid_actor_area 94
  avoid_actor_area 8
  avoid_actor_area 9
  avoid_actor_area 99
  avoid_actor_area 80 /* blacksmith */
  avoid_actor_area 51 /* barracks */

    else

  avoid_actor_area 14 /* kericek */
  avoid_actor_area 12 /* Primary gold, only use if no ew */

    endif

    if GNR_SPLITSTARTGOLDS
  avoid_actor_area 2670
    endif

  min_distance_group_placement 3
}
```

I found nothing else wrong in what you sent.

---

### 547

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <OBJECTS_GENERATION>
> /*eyecandy.  Also to block fish from spawning up there */
> create_object GRAVE
> {
>   number_of_objects 50
>   set_gaia_object_only
>   temp_min_distance_group_placement 4
>   place_on_specific_land_id 1
>   terrain_to_place_on ICE_OTHER
> }
> #const 639 DLC_PENGUIN
> if DE_AVAILABLE  // agressive gaia penguins
>   create_object DLC_PENGUIN
>   {
>     number_of_objects 50
>     set_gaia_object_only
>     set_gaia_unconvertible
>     temp_min_distance_group_placement 4
>     place_on_specific_land_id 1
>     max_distance_to_players 25
>     set_circular_placement
>   }
> endif
> create_object SKELETON
> {
>   number_of_objects 50
>   set_gaia_object_only
>   min_distance_group_placement 3
>   place_on_specific_land_id 1
>   terrain_to_place_on ICE_OTHER
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `/*` sticks to the word behind it. The game splits the script at spaces, so it does not see the mark, and reads your remark as commands.

```rms
/* eyecandy.  Also to block fish from spawning up there */
```

**2.** Name and number have changed places. First comes the name: `#const DLC_PENGUIN 639`.

```rms
#const DLC_PENGUIN 639
```

**3.** That is a remark as C or XS writes it. Here only `/* ... */` is one, with spaces inside the marks.

```rms
/* agressive gaia penguins */
```

Nothing else here troubles me. Try it in the game. I take for granted that `ICE_OTHER` is defined in a part you did not send.

---

### 548

> **They ask:** What is wrong in this part of my map?
>
> ```rms
> <OBJECTS_GENERATION>
> if LARGE_MAP
> create_object STONE
> {
>   number_of_groups           1
>   number_of_objects          6
>   group_variance             1
>   group_placement_radius     2
>   set_tight_grouping
>   set_loose_grouping
>   set_gaia_object_only
>   min_distance_group_placement  7
>   place_on_specific_land_id     21
> }
> endif
>
> if HUGE_MAP
> create_object STONE
> {
>   number_of_groups           2
>   number_of_objects          6
>   group_variance             1
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_group_placement  7
>   place_on_specific_land_id     21
> }
> endif
>
> if GIGANTIC_MAP
> create_object STONE
> {
>   number_of_groups           3
>   number_of_objects          6
>   group_variance             1
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_group_placement  7
>   place_on_specific_land_id     21
> }
> endif
> ```

**Vitruvius:** `set_tight_grouping` and `set_loose_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_tight_grouping`, which stands first; if you want the other, change the word.

Mended:

```rms
create_object STONE
{
  number_of_groups           1
  number_of_objects          6
  group_variance             1
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  min_distance_group_placement  7
  place_on_specific_land_id     21
}
```

The rest of the piece is sound. The game has the last word.

---

### 549

> **They ask:** Only the wrong line and the right one, please.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object DLC_COW {
>   terrain_to_place_on GRASS
>   number_of_groups 999
>   temp_min_distance_group_placement 16
>   min_distance_group_placement 1
>   }
>
> create_object DLC_GOAT {
>   terrain_to_place_on DESERT
>   number_of_groups 999
>   temp_min_distance_group_placement 22
>   min_distance_group_placement 1
>   }
>
> create_object GAZELLE {
>   terrain_to_place_on GRASS
>   number_of_groups 999
>   number_of_objects 2
>   group_variance 2
>   group_placement_radius 3
>   temp_min_distance_group_placement 14
>   }
>
> create_object DLC_OSTRICH {
>   terrain_to_place_on DESERT
>   number_of_groups 999
>   number_of_objects rnd(1, 4)
>   group_variance 2
>   group_placement_radius 3
>   temp_min_distance_group_placement 20
>   }
>
> /* birds */
> create_object HAWK {
>   number_of_objects 6
>   set_scaling_to_map_size
> }
> ```

**Vitruvius:** Wrong:

```rms
number_of_objects rnd(1, 4)
```

Right:

```rms
number_of_objects rnd(1,4)
```

The game splits the script at every space, so `rnd(1, 4)` falls in two. Write it in one piece: `rnd(1,4)`.

---

### 550

> **They ask:** Debug this piece of a random map script.
>
> ```rms
> <ELEVATION_GENERATION>
>
> create_elevation        7
> {
> if DESERT_MAP
>   base_terrain                DIRT
> else if ASIAN_MAP
>   base_terrain                GRASS2
> else
>   base_terrain                GRASS
> endif
>   number_of_clumps     14
>   number_of_tiles     1000
>   set_scale_by_groups
>   set_scale_by_size
> }
>
> /* ****************************************************** */
> <CONNECTION_GENERATION>
> create_connect_all_players_land
> {
>   replace_terrain WATER         SHALLOW
>   replace_terrain MED_WATER     SHALLOW
>   replace_terrain DEEP_WATER    SHALLOW
>   terrain_cost    WATER         7
>   terrain_cost    MED_WATER     9
>   terrain_cost    DEEP_WATER    15
>   terrain_cost    FOREST        7
>   terrain_cost    BAMBOO        7
>   terrain_cost    PALM_DESERT   7
>   terrain_cost    SHALLOW       3
>   terrain_cost    DESERT        1
>   terrain_cost    DIRT          1
>   terrain_cost    DIRT          2
>   terrain_cost    DIRT          3
>   terrain_cost    GRASS         2
>   terrain_cost    BEACH         7
>   terrain_size    WATER         3       1
>   terrain_size    MED_WATER     3       1
>   terrain_size    DEEP_WATER    3       1
>   terrain_size    GRASS         0       0
>   terrain_size    FOREST        0       0
>   terrain_size    BAMBOO        0       0
>   terrain_size    PALM_DESERT   0       0
>   terrain_size    DESERT        0       0
> }
> ```

**Vitruvius:** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

Put this in its place:

```rms
create_elevation        7
{
if DESERT_MAP
  base_terrain                DIRT
elseif ASIAN_MAP
  base_terrain                GRASS2
else
  base_terrain                GRASS
endif
  number_of_clumps     14
  number_of_tiles     1000
  set_scale_by_groups
  set_scale_by_size
}
```

The rest is in order.

---

### 551

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <ELEVATION_GENERATION>
> if LARGE_MAP
> create_elevation        7
> {
>   base_terrain                     GRASS
>   number_of_clumps     20
>   number_of_tiles     2400
>   set_scale_by_groups
>   set_scale_by_size
> endif
>
> if HUGE_MAP
> create_elevation        7
> {
>   base_terrain                     GRASS
>   number_of_clumps     20
>   number_of_tiles     3000
>   set_scale_by_groups
>   set_scale_by_size
> }
>
> if GIGANTIC_MAP
> create_elevation        7
> {
>   base_terrain                     GRASS
>   number_of_clumps     20
>   number_of_tiles     3500
>   set_scale_by_groups
>   set_scale_by_size
> }
> }
> endif
>  #define STANDARD_RESOURCES
> if TINY_MAP #define TEAM_RANDOM
> elseif SMALL_MAP #define TEAM_RANDOM
> endif
>  #define TEAM_RANDOM
>
> /* ******************************************************
>
> <OBJECTS_GENERATION> #define TCMODE
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** `create_elevation 7` has no closing `}`. That one sign keeps the commands apart.

```rms
create_elevation        7
{
  base_terrain                     GRASS
  number_of_clumps     20
  number_of_tiles     2400
  set_scale_by_groups
  set_scale_by_size
}
```

**2.** The `endif` that belongs to `if HUGE_MAP` is gone. Each `if` needs one, however many `elseif` stand between.

```rms
if HUGE_MAP
create_elevation        7
{
  base_terrain                     GRASS
  number_of_clumps     20
  number_of_tiles     3000
  set_scale_by_groups
  set_scale_by_size
}
endif
```

**3.** After `create_elevation 7` stands a second `}` that closes nothing. Take it out.

```rms
create_elevation        7
{
  base_terrain                     GRASS
  number_of_clumps     20
  number_of_tiles     3500
  set_scale_by_groups
  set_scale_by_size
}
```

**4.** This remark is never closed. To the game everything after `/*` is remark until its own `*/` comes, so the script after it is not read.

```rms
/* ****************************************************** */
```

I have read it, not played it: generate it once and look.

---

### 552

> **They ask:** My random part has swallowed what comes after it.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object FORAGE
> {
>   if TINY_MAP
>     number_of_groups      0
>   elseif SMALL_MAP
>     number_of_groups      0
>   elseif MEDIUM_MAP
>     number_of_groups      0
>   elseif LARGE_MAP
>     number_of_groups      1
>   elseif HUGE_MAP
>     number_of_groups      2
>   elseif GIGANTIC_MAP
>     number_of_groups      3
>   endif
>   number_of_objects        5
>   group_placement_radius      3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players      40
>   max_distance_to_players      120
>   min_distance_group_placement  9
> }
>
> /* BIRDIES */
> create_object HAWK
> {
>   number_of_objects        4
>   set_scaling_to_map_size
> }
>
> /* RELICS */
>
> if GOLDENHILL
> else
> start_random
>   percent_chance 15 #define RELICCOOL
>   percent_chance 35 #define RELICFEW
>   percent_chance 50 #define RELICBAD
> end_random
> endif
>
> create_object RELIC
> {
> if RELICCOOL
>   number_of_objects 1
>   number_of_groups 5
> elseif RELICFEW
>   number_of_objects 1
>   start_random
>   percent_chance 50
>   number_of_groups 5
>   percent_chance 50
>   number_of_groups 4
> elseif RELICBAD
>   number_of_objects 1
>   start_random
>   percent_chance 50
>   number_of_groups 3
>   percent_chance 50
>   number_of_groups 2
>   end_random
> endif
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 25
>   min_distance_group_placement 20
> }
>
> /* Captain Fin */
>
> /* FISH by Captain Fin */
>
> start_random
> percent_chance 0 #define CAPTAINFINDECENT
> percent_chance 50 #define CAPTAINFINBAD
> percent_chance 50 #define CAPTAINFINOUCH
> end_random
> create_object DORADO
> {
> if CAPTAINFINDECENT
>   number_of_objects 16
> elseif CAPTAINFINBAD
>   number_of_objects 13
> elseif CAPTAINFINOUCH
>   number_of_objects 10
> endif
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>      min_distance_group_placement 4
> }
> create_object TUNA
> {
> if CAPTAINFINDECENT
>   number_of_objects 16
> elseif CAPTAINFINBAD
>   number_of_objects 13
> elseif CAPTAINFINOUCH
>   number_of_objects 10
> endif
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 4
>      min_distance_group_placement 4
> }
> create_object SNAPPER
> {
> if CAPTAINFINDECENT
>   number_of_objects 16
> elseif CAPTAINFINBAD
>   number_of_objects 13
> elseif CAPTAINFINOUCH
>   number_of_objects 10
> endif
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>      min_distance_group_placement 4
> }
> ```

**Vitruvius:** `start_random` is opened and never closed: `end_random` is missing. Without it the lots do not end where you meant.

Here it is as it should be:

```rms
create_object RELIC
{
if RELICCOOL
  number_of_objects 1
  number_of_groups 5
elseif RELICFEW
  number_of_objects 1
  start_random
  percent_chance 50
  number_of_groups 5
  percent_chance 50
  number_of_groups 4
  end_random
elseif RELICBAD
  number_of_objects 1
  start_random
  percent_chance 50
  number_of_groups 3
  percent_chance 50
  number_of_groups 2
  end_random
endif
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 25
  min_distance_group_placement 20
}
```

I found nothing else wrong in what you sent.

---

### 553

> **They ask:** Does this hold together?
>
> ```rms
> <PLAYER_SETUP>
> if DSMAP /* define terms for seasons */
>   #const GROUND 6 /* dirt1 */
>   #const WOODS 13 /* palm forest */
>   #const FOODA 594 /* sheep */
>   #const DDIRT 14
> else
>   #const GROUND 0 /* grass ground */
>   #const WOODS 17 /* jungle forest */
>   #const FOODA 833 /* turkey */
>   #const DDIRT 9
> endif
>
> <LAND_GENERATION>
> base_terrain WATER
> create_player_lands
> {
>   terrain_type GROUND
> if TINY_MAP
>   land_percent 25
> else
>   land_percent 35
> endif
>
>   base_size 10
>   border_fuzziness 15
>   other_zone_avoidance_distance 12
>   left_border 5
>   right_border 5
>   top_border 5
>   bottom_border 5
> }
> create_land /* middle */
> {
>   terrain_type GROUND
>   land_percent 25
>   left_border 30 right_border 30
>   top_border 30 bottom_border 30 /* center of the map */
>   clumping_factor 15
>   other_zone_avoidance_distance 5
>   land_id 111
> }
> ```

**Vitruvius:** I find no fault in it: every one of the 2 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. If the map still misbehaves, the cause lies in another part: send me that one too.

---

### 554

> **They ask:** Something is incomplete here.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain SPAWN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_B land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain SPAWN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_B land_percent 100 number_of_clumps set_scale_by_groups }
>   create_terrain SPAWN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_B land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain SPAWN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_B land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain SPAWN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_B land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain SPAWN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_B land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain SPAWN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_B land_percent 100 number_of_clumps 512 set_scale_by_groups }
> ```

**Vitruvius:** The value after `number_of_clumps` is missing. A word that waits for a number may not stand alone. The number itself is lost, so 512 is my choice and not my knowledge.

Put this in its place:

```rms
create_terrain SPAWN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_B land_percent 100 number_of_clumps 512 set_scale_by_groups }
```

Everything else may stay as it is. Generate the map and see. I take for granted that `SPAWN_TERRAIN` is defined in a part you did not send.

---

### 555

> **They ask:** Just show me the faulty line and its cure.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object JAVELINA {
>   number_of_groups 2
>   set_gaia_object_only
>   set_place_for_every_player
>   avoid_forest_zone 2
>   min_distance_to_players 14
>   find_closest
>   set_circular_placement
>   min_distance_group_placement 2
>   temp_min_distance_group_placement 6
>   terrain_to_place_on DLC_MANGROVESHALLOW
> }
>
> /* far sheep */
> create_object TURKEY {
>   number_of_objects 2
>   number_of_groups 2
>   temp_min_distance_group_placement 18
>   set_loose grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 25
>   find_closest
>   set_circular_placement
>   avoid_forest_zone 2
>   min_distance_group_placement 2
>   terrain_to_place_on GRASS
> }
>
> /* personal stragglers */
> create_object PALMTREE {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 4
>   max_distance_to_players 5
>   set_circular_placement
>   min_distance_group_placement 1
> }
> create_object PALMTREE {
>   number_of_objects 3
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 8
>   set_circular_placement
>   min_distance_group_placement 1
> }
>
> /* =================================================================================================== */
> /* scattered map resources */
>
> create_object RELIC {
>   avoid_forest_zone 3
>   min_distance_to_players 28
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
>   terrain_to_place_on GRASS
> }
> ```

**Vitruvius:** Wrong:

```rms
set_loose grouping
```

Right:

```rms
set_loose_grouping
```

`set_loose grouping` must be one word: `set_loose_grouping`. Cut in two, it is no command, and the setting is lost.

---

### 556

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain WATER_SHALLOW { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
> }
>   create_terrain WATER_SHALLOW { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
>   create_terrain WATER_SHALLOW { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
>   create_terrain WATER_SHALLOW { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
>   create_terrain WATER_SHALLOW { base_terrain PLACEHOLDER_TERRAIN_A land_percent 1000 number_of_clumps 512 }
>   create_terrain WATER_SHALLOW { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
>   create_terrain WATER_SHALLOW { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
>   create_terrain WATER_SHALLOW { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** Count the braces at `create_terrain WATER_SHALLOW`: one is opened and two are closed.

```rms
create_terrain WATER_SHALLOW { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
```

**2.** A percentage cannot pass 100, and here it does. I took the zeros away, which leaves 100. If you meant another share, write that.

```rms
create_terrain WATER_SHALLOW { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
```

**3.** `number_of_clumps` stands there without its number. It needs one. Which you had, I cannot see; I wrote 512, so change it if you meant another.

```rms
create_terrain WATER_SHALLOW { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
```

I found nothing else wrong in what you sent.

---

### 557

> **They ask:** Are my chances right?
>
> ```rms
> <PLAYER_SETUP>
>
> random_placement
> ai_info_map_type CUSTOM 0 0 0
> behavior_version 1
>
> /* =================================================================================================== */
> <LAND_GENERATION>
>
> base_terrain WET_GRAVEL
>
> /* the ridge */
> create_land {
>   terrain_type GRAVEL
>   start_random
>     percent_chance 55 land_position 40 60
>     percent_chance 25 land_position 40 40
>     percent_chance 25 land_position 60 40
>     percent_chance 25 land_position 60 60
>   end_random
>   left_border 30  right_border 30  top_border 30  bottom_border 30
>   base_elevation 16
>   base_size 0
> }
>
> /* the lake */
> create_land {
>   terrain_type DLC_GRAVELBEACH
>   land_position 45 45
>   left_border 40  right_border 40  top_border 40  bottom_border 40
>   base_elevation 8
> }
> create_land {
>   terrain_type DLC_GRAVELBEACH
>   land_position 55 55
>   left_border 40  right_border 40  top_border 40  bottom_border 40
>   base_elevation 8
> }
> create_land {
>   terrain_type DLC_GRAVELBEACH
>   land_position 55 45
>   left_border 40  right_border 40  top_border 40  bottom_border 40
>   base_elevation 8
> }
> create_land {
>   terrain_type DLC_GRAVELBEACH
>   land_position 45 55
>   left_border 40  right_border 40  top_border 40  bottom_border 40
>   base_elevation 8
> }
>
> /* the player pits */
> create_player_lands {
>   terrain_type DLC_DESERTGRAVEL
>   base_elevation 0
>   base_size 10
>   circle_radius 48 0
>   other_zone_avoidance_distance 8
>   number_of_tiles 1336
> }
>
> /* =================================================================================================== */
> <ELEVATION_GENERATION>
>
> create_elevation 5 {
>   base_terrain WET_GRAVEL
>   number_of_tiles 9320
>   set_scale_by_size
>   number_of_clumps 9320
>   enable_balanced_elevation
> }
> ```

**Vitruvius:** The chances add up to 130. Only the first 99 count, so what stands last is drawn less often than you wrote, or never. Together they should make 100, so I lowered the first of them.

So it should stand:

```rms
create_land {
  terrain_type GRAVEL
  start_random
    percent_chance 25 land_position 40 60
    percent_chance 25 land_position 40 40
    percent_chance 25 land_position 60 40
    percent_chance 25 land_position 60 60
  end_random
  left_border 30  right_border 30  top_border 30  bottom_border 30
  base_elevation 16
  base_size 0
}
```

The rest of the piece is sound. The game has the last word. I take for granted that `WET_GRAVEL`, `GRAVEL` are defined in a part you did not send.

---

### 558

> **They ask:** This is out of a real map, and I spoiled it. Find out how.
>
> ```rms
> <LAND_GENERATION>
> create_land
> {
>   terrain_type  GRASS
>   land_percent                     1
>   base_size                        1
>   left_border                      0
>   right_border                     0
>   top_border                       0
>   bottom_border                    80
>   border_fuzziness                 15
>   clumping_factor                  15
>   other_zone_avoidance_distance    9
>   land_id                          331
> }
>
> create_land
> {
>   terrain_type  GRAS
>   land_percent                     1
>   base_size                        1
>   left_border                      0
>   right_border                     0
>   top_border                       0
>   bottom_border                    80
>   border_fuzziness                 15
>   clumping_factor                  15
>   other_zone_avoidance_distance    9
>   land_id                          331
> }
> ```

**Vitruvius:** `GRAS` is a slip for `GRASS`. Names must be right to the last letter, and the game gives no warning.

So it should stand:

```rms
create_land
{
  terrain_type  GRASS
  land_percent                     1
  base_size                        1
  left_border                      0
  right_border                     0
  top_border                       0
  bottom_border                    80
  border_fuzziness                 15
  clumping_factor                  15
  other_zone_avoidance_distance    9
  land_id                          331
}
```

Nothing else here troubles me. Try it in the game.

---

[Next page](wounds_v1_20.md)
