# Bug and cure: real maps, broken and mended, page 8 of 35

### 221

> **They ask:** check this please
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain FOREST { base_terrain UNDERBRUSH land_percent 100 number_of_clumps 9320 spacing_to_other_terrain_types 0 }
> create_terrain UNDERBRUSH { base_terrain LEAVES land_percent 1 spacing_to_other_terrain_types 4 }
> create_terrain FOREST { base_terrain UNDERBRUSH land_percent 100 number_of_clumps 9320 spacing_to_other_terrain_types 0 }
> create_terrain UNDERBRUSH { base_terrain LEAVES land_percent 1 spacing_to_other_terrain_types 4 }
> create_terrain FOREST { base_terrain UNDERBRUSH land_percent 100 number_of_clumps 9320 spacing_to_other_terrain_types 0 }
> create_terrain UNDERBRUSH { base_terrain LEAVES land_percent 1 spacing_to_other_terrain_types 4 }
> create_terrain FOREST { base_terrain UNDERBRUSH land_percent 100 number_of_clumps 9320 spacing_to_other_terrain_types 0 }
> create_terrain UNDERBRUSH { base_terrain LEAVES land_percent 1 spacing_to_other_terrain_types 4 }
> create_terrain FOREST { base_terrain UNDERBRUSH land_percent 100 number_of_clumps 9320 spacing_to_other_terrain_types 0 }
>
> if YES_CLEARINGS
> /* clearings replace one forest each */
> create_terrain GRASS { base_terrain FOREST land_percent 100 }
> create_terrain GRASS { base_terrain FOREST land_percent 100 }
> create_terrain GRASS { base_terrain FOREST land_percent 100 }
> create_terrain GRASS { base_terrain FOREST land_percent 100 }
> create_terrain GRASS { base_terrain FOREST land_percent 100 }
> create_terrain GRASS { base_terrain FOREST land_percent 100 }
> create_terrain GRASS { base_terrain FOREST land_percent 100 }
> create_terrain GRASS { base_terrain FOREST land_percent 100 }
> if GIGANTIC_MAP
>   create_terrain GRASS { base_terrain FOREST land_percent 100 }
>   create_terrain GRASS { base_terrain FOREST land_percent 100 }
> elseif LUDIKRIS_MAP
>   create_terrain GRASS { base_terrain FOREST land_percent 100 }
>   create_terrain GRASS { base_terrain FOREST land_percent 100 }
>   create_terrain GRASS { base_terrain FOREST land_percent 100 }
>   create_terrain GRASS { base_terrain FOREST land_percent 100 }
>   create_terrain GRASS { base_terrain FOREST land_percent 100 }
> endif
> ```

**Vitruvius:** The `endif` that belongs to `if YES_CLEARINGS` is gone. Each `if` needs one, however many `elseif` stand between.

Here it is as it should be:

```rms
if YES_CLEARINGS
/* clearings replace one forest each */
create_terrain GRASS { base_terrain FOREST land_percent 100 }
create_terrain GRASS { base_terrain FOREST land_percent 100 }
create_terrain GRASS { base_terrain FOREST land_percent 100 }
create_terrain GRASS { base_terrain FOREST land_percent 100 }
create_terrain GRASS { base_terrain FOREST land_percent 100 }
create_terrain GRASS { base_terrain FOREST land_percent 100 }
create_terrain GRASS { base_terrain FOREST land_percent 100 }
create_terrain GRASS { base_terrain FOREST land_percent 100 }
if GIGANTIC_MAP
  create_terrain GRASS { base_terrain FOREST land_percent 100 }
  create_terrain GRASS { base_terrain FOREST land_percent 100 }
elseif LUDIKRIS_MAP
  create_terrain GRASS { base_terrain FOREST land_percent 100 }
  create_terrain GRASS { base_terrain FOREST land_percent 100 }
  create_terrain GRASS { base_terrain FOREST land_percent 100 }
  create_terrain GRASS { base_terrain FOREST land_percent 100 }
  create_terrain GRASS { base_terrain FOREST land_percent 100 }
endif
endif
```

The rest of the piece is sound. The game has the last word.

---

### 222

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <PLAYER_SETUP>
>   if PALAEARCTIC_MIDDLE_EAST_DESERT
>     effect_amount GAIA_UPGRADE_UNIT TREE_DRAGON TREE_DEAD 0
>   elseif PALAEARCTIC_ASIA_TEMPERATE
>     effect_amount GAIA_UPGRADE_UNIT TREE_BIRCH TREE_MAPLE_AUTUMN 0
>   elseif NEARCTIC_TUNDRA
>     effect_amount GAIA_UPGRADE_UNIT TREE_AUTUMN_SNOW BUSH_SNOW 0
>
>   if CONFINED_SETUP
>     #const CONFINED_INCREASE 1.2
>   else
>     #const 1 CONFINED_INCREASE
>   endif
>
> <LAND_GENERATION>
>   base_terrain BASE_TERRAIN
>
>   create_land
>   {
>     terrain_type MIDDLE_TERRAIN
>     land_percent 100
>     base_size 4
>     top_border 42
>     left_border 42
>     right_border 42
>     bottom_border 42
>     land_position 50 50
>     land_id 420
>   }
>
>   create_land
>   {
>     terrain_type MIDDLE_FOREST
>     land_percent 100
>     base_size 0
>     top_border 26
>     left_border 26
>     right_border 26
>     bottom_border 26
>     border_fuzziness 8
>     land_position 32 32
>     land_id 500
>   }
>
>   create_land
>   {
>     terrain_type MIDDLE_FOREST
>     land_percent 100
>     base_size 0
>     top_border 26
>     left_border 26
>     right_border 26
>     bottom_border 26
>     border_fuzziness 8
>     land_position 68 32
>     land_id 500
>   }
>
>   create_land
>   {
>     terrain_type MIDDLE_FOREST
>     land_percent 100
>     base_size 0
>     top_border 26
>     left_border 26
>     right_border 26
>     bottom_border 26
>     border_fuzziness 8
>     land_position 32 68
>     land_id 500
>   }
>
>   create_land
>   {
>     terrain_type MIDDLE_FOREST
>     land_percent 100
>     base_size 0
>     top_border 26
>     left_border 26
>     right_border 26
>     bottom_border 26
>     border_fuzziness 8
>     land_position 68 68
>     land_id 500
>   }
>
>   create_land
>   {
>     terrain_type MIDDLE_FOREST
>     land_percent 100
>     base_size 1
>     top_border 26
>     left_border 26
>     right_border 26
>     bottom_border 26
>     border_fuzziness 8
>     land_position 50 70
>     land_id 500
>   }
>
>   create_land
>   {
>     terrain_type MIDDLE_FOREST
>     land_percent 100
>     base_size 1
>     top_border 26
>     left_border 26
>     right_border 26
>     bottom_border 26
>     border_fuzziness 8
>     land_position 70 50
>     land_id 500
>   }
>
>   create_land
>   {
>     terrain_type MIDDLE_FOREST
>     land_percent 100
>     base_size 1
>     top_border 26
>     left_border 26
>     right_border 26
>     bottom_border 26
>     border_fuzziness 8
>     land_position 30 50
>     land_id 500
>
>   create_land
>   {
>     terrain_type MIDDLE_FOREST
>     land_percent 100
>   number_of_tiles 900
>     base_size 1
>     top_border 26
>     left_border 26
>     right_border 26
>     bottom_border 26
>     border_fuzziness 8
>     land_position 50 30
>     land_id 500
>   }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** The `endif` that belongs to `if PALAEARCTIC_MIDDLE_EAST_DESERT` is gone. Each `if` needs one, however many `elseif` stand between.

```rms
if PALAEARCTIC_MIDDLE_EAST_DESERT
  effect_amount GAIA_UPGRADE_UNIT TREE_DRAGON TREE_DEAD 0
elseif PALAEARCTIC_ASIA_TEMPERATE
  effect_amount GAIA_UPGRADE_UNIT TREE_BIRCH TREE_MAPLE_AUTUMN 0
elseif NEARCTIC_TUNDRA
  effect_amount GAIA_UPGRADE_UNIT TREE_AUTUMN_SNOW BUSH_SNOW 0
endif
```

**2.** Name and number have changed places. First comes the name: `#const CONFINED_INCREASE 1`.

```rms
#const CONFINED_INCREASE 1
```

**3.** A `}` has been lost at the end of `create_land`. Every `{` needs its partner, and here the next command begins while the block is still open.

```rms
create_land
{
  terrain_type MIDDLE_FOREST
  land_percent 100
  base_size 1
  top_border 26
  left_border 26
  right_border 26
  bottom_border 26
  border_fuzziness 8
  land_position 30 50
  land_id 500
}
```

**4.** You give the size of `create_land` twice, once in percent and once in tiles. Only one of them may stand there.

```rms
create_land
{
  terrain_type MIDDLE_FOREST
  land_percent 100
  base_size 1
  top_border 26
  left_border 26
  right_border 26
  bottom_border 26
  border_fuzziness 8
  land_position 50 30
  land_id 500
}
```

Everything else may stay as it is. Generate the map and see. I take for granted that `BUSH_SNOW`, `BASE_TERRAIN`, `MIDDLE_TERRAIN`, `MIDDLE_FOREST` are defined in a part you did not send.

---

### 223

> **They ask:** I think I mistyped a name somewhere.
>
> ```rms
> <TERRAIN_GENERATION>
>    create_terrain ATACAMALEAVES
> {
>   base_terrain                   LAYER_C
>   number_of_clumps               30
>   land_percent                   1
>   terrain_mask 1
> }
>
>    create_terrain DC_DRYGRASS
> {
>   base_terrain                   LAYER_C
>   number_of_clumps               20
>   land_percent                   1
> }
>
>    create_terrain LAYER_E
> {
>   base_terrain                   LAYER_C
>   number_of_clumps               1000
>   land_percent                   100
>   terrain_mask 1
> }
>
>    create_terrain LAYER_E
> {
>   base_terrain                   LAYER_C
>   number_of_clumps               1000
>   land_percent                   100
>   terrain_mask 1
> }
>
>    create_terrain LAYER_C
> {
>   base_terrain                   LAYER_A
>   number_of_clumps               24
>   spacing_to_other_terrain_types 0
>   land_percent                   6
>   set_scale_by_size
>   terrain_mask 1
> }
> ```

**Vitruvius:** `DC_DRYGRASS` is a slip for `DLC_DRYGRASS`. Names must be right to the last letter, and the game gives no warning.

Here it is as it should be:

```rms
create_terrain DLC_DRYGRASS
{
  base_terrain                   LAYER_C
  number_of_clumps               20
  land_percent                   1
}
```

I have read it, not played it: generate it once and look. I take for granted that `ATACAMALEAVES` is defined in a part you did not send.

---

### 224

> **They ask:** Does this hold together?
>
> ```rms
> /* ****************************************************** */
> <PLAYER_SETUP>
> random_placement
>
> /* ****************************************************** */
> <LAND_GENERATION>
> base_terrain DESERT
>
> create_player_lands
> {
>   terrain_type  DIRT
>   land_percent                     0
>   base_size                        20
>   border_fuzziness                 15
>   clumping_factor                  15
> }
>
> /* ****************************************************** */
> <TERRAIN_GENERATION>
>
> /* PRIMARY FOREST */
> create_terrain PALM_DESERT
> {
>   base_terrain                   DESERT
>   spacing_to_other_terrain_types 8
>   land_percent                   7
>   number_of_clumps               9
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> ```

**Vitruvius:** I find no fault in it: every one of the 2 blocks is closed, and every command is spelled rightly and stands where it belongs. Whether it plays well is another question, and that one the game must answer.

---

### 225

> **They ask:** Is every line here in its right place?
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain SPAWN_BLEND_F
>   {
>     base_terrain SPAWN_TERRAIN
>     land_percent 2
>     number_of_clumps 12
>     set_scale_by_groups
>     clumping_factor -5
>     spacing_to_other_terrain_types 2
>     terrain_mask 2
>     beach_terrain BEACH_TERRAIN
>   }
>
>   create_terrain SPAWN_BLEND_F
>   {
>   number_of_objects 5
>     base_terrain SPAWN_TERRAIN
>     land_percent 2
>     number_of_clumps 12
>     set_scale_by_groups
>     clumping_factor -5
>     spacing_to_other_terrain_types 2
>     terrain_mask 2
>     beach_terrain BEACH_TERRAIN
>   }
> ```

**Vitruvius:** In `create_terrain SPAWN_BLEND_F` stands `number_of_objects 5`, a word for `create_object`. `create_terrain` does not know it.

Here it is as it should be:

```rms
create_terrain SPAWN_BLEND_F
{
  base_terrain SPAWN_TERRAIN
  land_percent 2
  number_of_clumps 12
  set_scale_by_groups
  clumping_factor -5
  spacing_to_other_terrain_types 2
  terrain_mask 2
  beach_terrain BEACH_TERRAIN
}
```

Everything else may stay as it is. Generate the map and see. I take for granted that `SPAWN_BLEND_F`, `SPAWN_TERRAIN`, `BEACH_TERRAIN` are defined in a part you did not send.

---

### 226

> **They ask:** I removed a line that looked like a title. Was that wrong?
>
> ```rms
> <LAND_GENERATION>
>   base_terrain FISH_TERRAIN
>   enable_waves 0
>
>   create_player_lands
>   {
>     terrain_type FISH_TERRAIN
>     number_of_tiles 78
>     base_size 2
>     clumping_factor 15
>     base_elevation 2
>     other_zone_avoidance_distance 10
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
>     endif
>   }
>
>   create_land
>   {
>     terrain_type MIDDLE_FOREST
>     land_percent 100
>     base_size 2
>
>     if TINY_MAP
>       border_fuzziness 3
>     elseif SMALL_MAP
>       border_fuzziness 3
>     elseif MEDIUM_MAP
>       border_fuzziness 2
>     elseif LARGE_MAP
>       border_fuzziness 1
>     elseif HUGE_MAP
>       border_fuzziness 1
>     elseif GIGANTIC_MAP
>       border_fuzziness 1
>     elseif LUDIKRIS_MAP
>       border_fuzziness 1
>     endif
>
>     if LUDIKRIS_MAP
>       top_border 40
>       left_border 40
>       right_border 40
>       bottom_border 40
>     else
>       top_border 45
>       left_border 45
>       right_border 45
>       bottom_border 45
>     endif
>
>     other_zone_avoidance_distance 10
>     land_position 50 50
>     land_id 420
>   }
>
>
>   create_elevation 5
>   {
>     enable_balanced_elevation
>     base_terrain BASE_TERRAIN
>
>     if TINY_MAP
>       number_of_tiles 1434
>       number_of_clumps 67
>     elseif SMALL_MAP
>       number_of_tiles 2150
>       number_of_clumps 101
>     elseif MEDIUM_MAP
>       number_of_tiles 2867
>       number_of_clumps 134
>     elseif LARGE_MAP
>       number_of_tiles 4096
>       number_of_clumps 192
>     elseif HUGE_MAP
>       number_of_tiles 4915
>       number_of_clumps 230
>     elseif GIGANTIC_MAP
>       number_of_tiles 5939
>       number_of_clumps 278
>     elseif LUDIKRIS_MAP
>       number_of_tiles 23552
>       number_of_clumps 1104
>     endif
>   }
> ```

**Vitruvius:** The heading `<ELEVATION_GENERATION>` is missing before `create_elevation 5`. Each command belongs to its section, and without the heading this one stands in the section above.

Here it is as it should be:

```rms
<ELEVATION_GENERATION>

  create_elevation 5
  {
    enable_balanced_elevation
    base_terrain BASE_TERRAIN

    if TINY_MAP
      number_of_tiles 1434
      number_of_clumps 67
    elseif SMALL_MAP
      number_of_tiles 2150
      number_of_clumps 101
    elseif MEDIUM_MAP
      number_of_tiles 2867
      number_of_clumps 134
    elseif LARGE_MAP
      number_of_tiles 4096
      number_of_clumps 192
    elseif HUGE_MAP
      number_of_tiles 4915
      number_of_clumps 230
    elseif GIGANTIC_MAP
      number_of_tiles 5939
      number_of_clumps 278
    elseif LUDIKRIS_MAP
      number_of_tiles 23552
      number_of_clumps 1104
    endif
  }
```

Nothing else here troubles me. Try it in the game. I take for granted that `FISH_TERRAIN`, `MIDDLE_FOREST`, `BASE_TERRAIN` are defined in a part you did not send.

---

### 227

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DEEP_WATER {
>   base_terrain MED_WATER
>   land_percent 100
>   number_of_clumps 999
>   spacing_to_other_terrain_types 2
> }
> create_terrain DLC_WATER4 {
>   base_terrain DEEP_WATER
>   land_percent 100
>   number_of_clumps 999
>   spacing_to_other_terrain_types 1
>   terrain_mask 1
> }
> create_terrain DLC_WATER4 {
>   base_terrain DEEP_WATER
>   land_percent 100
>   number_of_clumps 999
>   spacing_to_other_terrain_types 2
>
> /* =================================================================================================== */
> <CONNECTION_GENERATION>
>
> create_connect_all_players_land {
>   replace_terrain GRASS SHALLOW
>   replace_terrain BEACH SHALLOW
>   replace_terrain FOREST SHALLOW
>
>   terrain_cost GRASS 2
>   terrain_cost FOREST 2
>   terrain_cost DLC_WATER5 2
>   terrain_cost WATER 2
>   terrain_cost MED_WATER 2
>   terrain_cost DEEP_WATER 2
>   terrain_cost DLC_WATER4 2
>   terrain_cost SHALLOW 1
>   terrain_cost BEACH 15
>   terrain_cost GRASS2 15
>
>   terrain_size GRASS 2 0
>   terrain_size FOREST 2 0
>   terrain_size SHALLOW 2 0
> }
>
> /* ===================================================================================================
> <OBJECTS_GENERATION>
>
> #const 278 DEAD_FISHTRAP
>
> create_object TRANSPORT_SHIP {
>   set_place_for_every_player
>   max_distance_to_players 0
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** A `}` has been lost at the end of `create_terrain DLC_WATER4`. Every `{` needs its partner, and here the next command begins while the block is still open.

```rms
create_terrain DLC_WATER4 {
  base_terrain DEEP_WATER
  land_percent 100
  number_of_clumps 999
  spacing_to_other_terrain_types 2
}
```

**2.** This remark is never closed. To the game everything after `/*` is remark until its own `*/` comes, so the script after it is not read.

```rms
/* =================================================================================================== */
```

**3.** Name and number have changed places. First comes the name: `#const DEAD_FISHTRAP 278`.

```rms
#const DEAD_FISHTRAP 278
```

I found nothing else wrong in what you sent.

---

### 228

> **They ask:** Can you mend this?
>
> ```rms
> <OBJECTS_GENERATION>
> /* Neutral Trade Workshop */
> create_object T_WORKSHOP
> {
>   number_of_objects           rnd(1, 3)      /* Only 1 T_WORKSHOP */
>   set_gaia_object_only                  /* T_WORKSHOP belongs to Gaia */
>   set_gaia_unconvertible                  /* Cannot be converted */
>   place_on_specific_land_id       11        /* Places on central city land (ID 11) */
>     make_indestructible                         /* Makes object indestructible */
>   find_closest                      /* Places at closest valid location */
>   actor_area               700      /* Actor area ID 700 */
>   actor_area_radius           4      /* 4-tile radius for actor area */
> }
> /* Military Building Decoration */
> create_object SIEGE_WORKSHOP
> {
>   number_of_objects           1      /* 1 SIEGE_WORKSHOP per group */
>   number_of_groups           4      /* 4 groups total */
>   set_scaling_to_map_size                  /* Scales with map size */
>   temp_min_distance_group_placement   30      /* Avoids other SIEGE_WORKSHOP within 30 tiles */
>   min_distance_to_players       25        /* Minimum 25 tiles from players */
>   set_gaia_object_only                  /* Belongs to Gaia */
>   set_gaia_unconvertible                  /* Cannot be converted */
>   terrain_to_place_on       DLC_ROADGRAVEL  /* Places on DLC_ROADGRAVEL terrain */
>   avoid_actor_area           99      /* Avoids actor area 99 */
>   avoid_actor_area           700      /* Avoids actor area 700 */
>   actor_area               5000    /* Actor area ID 5000 */
>   actor_area_radius           8      /* 8-tile radius for actor area */
>   min_distance_to_map_edge       16        /* Minimum 16 tiles from map edge */
> }
> ```

**Vitruvius:** The game splits the script at every space, so `rnd(1, 3)` falls in two. Write it in one piece: `rnd(1,3)`.

Put this in its place:

```rms
create_object T_WORKSHOP
{
  number_of_objects rnd(1,3)      /* Only 1 T_WORKSHOP */
  set_gaia_object_only                  /* T_WORKSHOP belongs to Gaia */
  set_gaia_unconvertible                  /* Cannot be converted */
  place_on_specific_land_id       11        /* Places on central city land (ID 11) */
    make_indestructible                         /* Makes object indestructible */
  find_closest                      /* Places at closest valid location */
  actor_area               700      /* Actor area ID 700 */
  actor_area_radius           4      /* 4-tile radius for actor area */
}
```

Everything else may stay as it is. Generate the map and see. I take for granted that `T_WORKSHOP` is defined in a part you did not send.

---

### 229

> **They ask:** Short answer: which line, and what should it be?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain GRASS { base_terrain DLC_ROCK land_percent 100 spacing_to_other_terrain_types 1 height_limits 0 0 terrain_mask 2 }
> create_terrain GRASS { base_terrain DLC_ROCK land_percent 1000 spacing_to_other_terrain_types 1 height_limits 0 0 terrain_mask 2 }
> create_terrain GRASS { base_terrain DLC_ROCK land_percent 100 spacing_to_other_terrain_types 1 height_limits 0 0 terrain_mask 2 }
> create_terrain GRASS { base_terrain DLC_ROCK land_percent 100 spacing_to_other_terrain_types 1 height_limits 0 0 terrain_mask 2 }
> create_terrain GRASS { base_terrain DLC_ROCK land_percent 100 spacing_to_other_terrain_types 1 height_limits 0 0 terrain_mask 2 }
> create_terrain GRASS { base_terrain DLC_ROCK land_percent 100 number_of_clumps 9320 spacing_to_other_terrain_types 1 height_limits 0 0 terrain_mask 2 }
> ```

**Vitruvius:** Wrong:

```rms
create_terrain GRASS { base_terrain DLC_ROCK land_percent 1000 spacing_to_other_terrain_types 1 height_limits 0 0 terrain_mask 2 }
```

Right:

```rms
create_terrain GRASS { base_terrain DLC_ROCK land_percent 100 spacing_to_other_terrain_types 1 height_limits 0 0 terrain_mask 2 }
```

A percentage cannot pass 100, and here it does. I took the zeros away, which leaves 100. If you meant another share, write that.

---

### 230

> **They ask:** Do any of my settings contradict each other?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object STONE
> {
>   number_of_groups 180
>   number_of_objects 4
>   group_placement_radius 2
>   set_tight_grouping
>   set_loose_grouping
>   set_gaia_object_only
>   temp_min_distance_group_placement 29
>   max_distance_to_other_zones 1
>   min_distance_to_players 28
> terrain_to_place_on DLC_JUNGLELEAVES
> }
>
> create_object DLC_ROCKBEACH
> {
>   number_of_objects 999
>      set_scaling_to_map_size
>      temp_min_distance_group_placement 60
>      set_gaia_object_only
> terrain_to_place_on DLC_WATER5
> }
> ```

**Vitruvius:** `set_tight_grouping` and `set_loose_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_tight_grouping`, which stands first; if you want the other, change the word.

Here it is as it should be:

```rms
create_object STONE
{
  number_of_groups 180
  number_of_objects 4
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  temp_min_distance_group_placement 29
  max_distance_to_other_zones 1
  min_distance_to_players 28
terrain_to_place_on DLC_JUNGLELEAVES
}
```

I found nothing else wrong in what you sent.

---

### 231

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain THAMES_BANK { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain THAMES_BANK { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
> }
>   create_terrain THAMES_BANK { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain THAMES_BANK { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain THAMES_BANK { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain THAMES_BANK { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_cluumps 512 set_scale_by_groups }
>   create_terrain THAMES_BANK { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain THAMES_BANK { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>
>   create_terrain PLACEHOLDER_TERRAIN_B
>   {
>     base_terrain NORTHERN_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 6
>   }
>
>   create_terrain THAMES_BANK
>   {
>     base_terrain NORTHERN_TERRAIN
>     number_of_tiles (128 * MAPSCALE_SIDE)
>     number_of_clumps (64 * MAPSCALE_SIDE)
>     spacing_to_specific_terrain PLACEHOLDER_TERRAIN_B 5
>     terrain_mask 1
>   }
>
>   create_terrain THAMES_BANK
>   {
>     base_terrain NORTHERN_TERRAIN
>     number_of_tiles (128 * MAPSCALE_SIDE)
>     number_of_clumps (64 * MAPSCALE_SIDE)
>     spacing_to_specific_terrain PLACEHOLDER_TERRAIN_B 2
>     Terrain_Mask 1
>   }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** There is one `}` too many: the block of `create_terrain THAMES_BANK` is already closed when it comes.

```rms
create_terrain THAMES_BANK { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
```

**2.** In `create_terrain THAMES_BANK` the word `number_of_cluumps` is misspelt. It should be `number_of_clumps`. There is no error message for this, so the line simply does nothing.

```rms
create_terrain THAMES_BANK { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
```

**3.** `Terrain_Mask` has capitals, and this language tells large letters from small ones. Commands are written small: `terrain_mask`.

```rms
create_terrain THAMES_BANK
{
  base_terrain NORTHERN_TERRAIN
  number_of_tiles (128 * MAPSCALE_SIDE)
  number_of_clumps (64 * MAPSCALE_SIDE)
  spacing_to_specific_terrain PLACEHOLDER_TERRAIN_B 2
  terrain_mask 1
}
```

The rest of the piece is sound. The game has the last word. I take for granted that `THAMES_BANK`, `NORTHERN_TERRAIN` are defined in a part you did not send.

---

### 232

> **They ask:** Is my comment style correct?
>
> ```rms
> <TERRAIN_GENERATION>
> // PRIMARY PATCH
>
> create_terrain LAYER_B
> {
>   base_terrain                   LAYER_A
>   number_of_clumps               10
>   spacing_to_other_terrain_types 1
>   land_percent                   4
>   set_scale_by_size
>   terrain_mask 1
> }
>
> /* SECONDARY PATCH */
>
> create_terrain LAYER_C
> {
>   base_terrain                   LAYER_A
>   number_of_clumps               24
>   spacing_to_other_terrain_types 1
>   land_percent                   2
>   set_scale_by_size
>   terrain_mask 1
> }
>
> /* LAYER E+F Patch */
>
>    create_terrain LAYER_E
> {
>   base_terrain                   LAYER_A
>   number_of_clumps               20
>   spacing_to_other_terrain_types 0
>   land_percent                   2
>   set_scale_by_size
> terrain_mask 1
> }
> ```

**Vitruvius:** That is a remark as C or XS writes it. Here only `/* ... */` is one, with spaces inside the marks.

Put this in its place:

```rms
/* PRIMARY PATCH */
```

Nothing else here troubles me. Try it in the game.

---

### 233

> **They ask:** Is anything wrong here?
>
> > *[Map of 3,370 characters, whole in the lesson itself.]*

**Vitruvius:** I find no fault in it: every one of the 15 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. I take for granted that `FIRST_TRANSITION`, `BASE_TERRAIN`, `SECOND_TRANSITION`, `OUTSIDE_TERRAIN` are defined in a part you did not send. If the map still misbehaves, the cause lies in another part: send me that one too.

---

### 234

> **They ask:** I deleted a number by mistake, I think. Where?
>
> ```rms
> <LAND_GENERATION>
>   if TINY_MAP
>   elseif SMALL_MAP
>   elseif LUDIKRIS_MAP
>   else
>     #define NO_SECOND_FOREST
>   endif
>
>   if NO_SECOND_FOREST
>   else
>     create_player_lands
>     {
>       terrain_type MEADOW_TERRAIN
>
>       if LUDIKRIS_MAP
>         number_of_tiles 1024
>       else
>         number_of_tiles 300
>       endif
>
>       if LUDIKRIS_MAP
>         base_size 12
>       else
>         base_size 6
>       endif
>
>       clumping_factor 15
>       other_zone_avoidance_distance 16
>       base_elevation 4
>       land_id 501
>       zone 2
>     }
>   endif
>
>   create_land
>   {
>     terrain_type CORNER_TERRAIN
>     land_percent 100
>     base_size
>     top_border 92
>     left_border 92
>     right_border -10
>     bottom_border -10
>     base_elevation 0
>     land_position 99 99
>   }
> ```

**Vitruvius:** `base_size` stands there without its number. It needs one. Which you had, I cannot see; I wrote 0, so change it if you meant another.

Here it is as it should be:

```rms
create_land
{
  terrain_type CORNER_TERRAIN
  land_percent 100
  base_size 0
  top_border 92
  left_border 92
  right_border -10
  bottom_border -10
  base_elevation 0
  land_position 99 99
}
```

The rest of the piece is sound. The game has the last word. I take for granted that `MEADOW_TERRAIN`, `CORNER_TERRAIN` are defined in a part you did not send.

---

### 235

> **They ask:** Only the wrong line and the right one, please.
>
> ```rms
> <TERRAIN_GENERATION>
> /* Placing WOODIES */
> create_terrain WOODIES
> {
>   base_terrain           LAYER_A      /* Terrain type to create new terrain from */
>   spacing_to_other_terrain_types   0        /* Distance to other terrain types */
>   land_percent           48        /* How much WOODIES is present on terrain in percent */
>   number_of_clumps         1024      /* Number of clumps to be created */
>   set_scale_by_groups                /* Scale clumps by map size */
>   set_avoid_player_start_areas          /* Sets terrain generation to avoid player base area */
>   clumping_factor         rnd(8,10)    /* How much WOODIES prefer to be together next to other tiles of the same clump. */
> }
> /* Placing WOODIES_B */
> create_terrain WOODIES_B
> {
>   base_terrain           WOODIES      /* Terrain type to create new terrain from */
>   spacing_to_other_terrain_types   0        /* Distance to other terrain types */
>   land_percent           20        /* How much WOODIES_B is present on terrain in percent */
>   number_of_clumps         256        /* Number of clumps to be created */
>   set_scale_by_groups                /* Scale clumps by map size */
>   set_avoid_player_start_areas          /* Sets terrain generation to avoid player base area */
>   clumping_factor         rnd(8,10)    /* How much WOODIES_B prefer to be together next to other tiles of the same clump. */
> }
> /* Placing WOODIES_C */
> create_terrain WOODIES_C
> {
>   base_terrain           WOODIES      /* Terrain type to create new terrain from */
>   spacing_to_other_terrain_types   0        /* Distance to other terrain types */
>   land_percent           4        /* How much WOODIES_C is present on terrain in percent */
>   number_of_clumps         256        /* Number of clumps to be created */
>   set_scale_by_groups                /* Scale clumps by map size */
>   set_avoid_player_start_areas          /* Sets terrain generation to avoid player base area */
>   clumping_factor         rnd(1,3)    /* How much WOODIES_C prefer to be together next to other tiles of the same clump. */
> }
> /* Seasonal terrain mixing for land Decor */
> create_terrain LAYER_B
> {
>   base_terrain         LAYER_A        /* Terrain type to create new terrain from */
>   land_percent         8          /* How much LAYER_B is present on terrain in percent */
>   number_of_clumps       2048        /* Number of clumps to be created */
>   set_scale_by_groups                /* Scales clumps by map size */
>   terrain_mask         1          /* 1 - new terrain is masked over the base terrain and inherits its properties */
> }
> create_terrain LAYER_C
> {
>   base_terrain         LAYER_A        /* Terrain type to create new terrain from */
>   land_percent         6          /* How much LAYER_C is present on terrain in percent */
>   number_of_clumps       1024        /* Number of clumps to be created */
>   set_scale_by_groups                // Scales clumps by map size
>   terrain_mask         1          /* 1 - new terrain is masked over the base terrain and inherits its properties */
> }
> ```

**Vitruvius:** Wrong:

```rms
set_scale_by_groups                // Scales clumps by map size
```

Right:

```rms
set_scale_by_groups                /* Scales clumps by map size */
```

`//` begins no remark in a map script, though it does in many languages. The game reads these words as commands. Remarks stand between `/*` and `*/`.

---

### 236

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object DEER
> {
>    number_of_objects 4
>    number_of_groups 999
>    set_loose_grouping
>   set_tight_grouping
>    set_gaia_object_only
> temp_min_distance_group_placement 22
>   avoid_forest_zone 1
> }
>
> create_object GOLD
> {
>   number_of_groups 999
>   number_of_objects 4
>   group_placement_radius 3
>   set_tight grouping
>   set_gaia_object_only
> temp_min_distance_group_placement 25
>   max_distance_to_other_zones 3
>   avoid_forest_zone 1
>   actor_area 66
>   actor_area_radius 3
> }
>
> create_object STONE
> {
>   number_of_groups 999
>   number_of_objects 3
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
> temp_min_distance_group_placement 25
>   max_distance_to_other_zones 3
>   avoid_forest_zone 1
>   actor_area 67
>   actor_area_radius 3
> }
>
> create_object RELIC
> {
>   number_of_objects 1
>   number_of_groups 150
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   temp_min_distance_group_placement 50
>   avoid_forest_zone 1
> }
>
> create_object FORAGE
> {
>   number_of_groups 999
>   number_of_objects 4
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
> temp_min_distance_group_placement 60
>   max_distance_to_other_zones 3
>   avoid_forest_zone 1
> }
>
> create_object OAKTREE
> {
>    number_of_objects 4
>    number_of_groups 999
>    set_loose_grouping
>    set_gaia_object_only
> temp_min_distance_group_placement 35
>   avoid_actor_area 66
>   avoid_actor_area 67
>   avoid_forest_zone 2
> }
>
> create_object TREE_I
> {
>    number_of_objects 1
>    number_of_groups 6
> terrain_to_place_on DIRT2
> temp_min_distance_group_placement 14
>   avoid_actor_area 66
>   avoid_actor_area 67
>   avoid_forest_zone 2
> }
>
> create_object TREE_F
> {
>    number_of_objects 1
>    number_of_groups 6
> terrain_to_place_on DIRT2
> temp_min_distance_group_placement 14
>   avoid_actor_area 66
>   avoid_actor_area 67
>   avoid_forest_zone 2
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `set_loose_grouping` and `set_tight_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_loose_grouping`, which stands first; if you want the other, change the word.

```rms
create_object DEER
{
   number_of_objects 4
   number_of_groups 999
   set_loose_grouping
   set_gaia_object_only
temp_min_distance_group_placement 22
  avoid_forest_zone 1
}
```

**2.** `set_tight grouping` must be one word: `set_tight_grouping`. Cut in two, it is no command, and the setting is lost.

```rms
create_object GOLD
{
  number_of_groups 999
  number_of_objects 4
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
temp_min_distance_group_placement 25
  max_distance_to_other_zones 3
  avoid_forest_zone 1
  actor_area 66
  actor_area_radius 3
}
```

I found nothing else wrong in what you sent.

---

### 237

> **They ask:** Can you mend this?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain FOREST
> {
>   base_terrain                   GRASS2
>   spacing_to_other_terrain_types 4
>   land_percent                   1
>   number_of_clumps               7
>   set_avoid_player_start_areas
> }
> set_scale_by_groups
>
> create_terrain BAMBOO
> {
>   base_terrain                   GRASS
>   spacing_to_other_terrain_types 3
>   land_percent                   3
>   number_of_clumps               6
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> create_terrain FOREST
> {
>   base_terrain                   PINE_FOREST
>   spacing_to_other_terrain_types 0
>   land_percent                   2
>   number_of_clumps               16
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> create_terrain PINE_FOREST
> {
>   base_terrain                   DIRT3
>   spacing_to_other_terrain_types 3
>   land_percent                   4
>   number_of_clumps               8
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> create_terrain BAMBOO
> {
>   base_terrain                   DIRT2
>   spacing_to_other_terrain_types 2
>   land_percent                   2
>   number_of_clumps               6
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> ```

**Vitruvius:** `set_scale_by_groups` stands below the `}` of `create_terrain FOREST`, outside every block, and there it means nothing. It belongs inside.

The piece mended:

```rms
create_terrain FOREST
{
  base_terrain                   GRASS2
  spacing_to_other_terrain_types 4
  land_percent                   1
  number_of_clumps               7
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

Everything else may stay as it is. Generate the map and see.

---

### 238

> **They ask:** Debug this piece of a random map script.
>
> ```rms
> <LAND_GENERATION>
>
> base_terrain DIRT3
>
> create_player_lands {
>   land_id 1
>   terrain_type GRASS
>   land_percent 100
>   base_size 0
>   circle_radius 30
>   left_border 15  right_border 15 top_border 15 bottom_border 15
>   border_fuzziness 100
>   zone 1
> }
>
> create_land {
>   terrain_type SHALLOW
>   land_percent 100
>   base_size 0
>   land_position 50 50
>   if TINY_MAP  left_border 46 right_border 46 top_border 46 bottom_border 46
>   elseif SMALL_MAP  left_border 46 right_border 46 top_border 46 bottom_border 46
>   elseif MEDIUM_MAP  left_border 45 right_border 45 top_border 45 bottom_border 45
>   else  left_border 44 right_border 44 top_border 44 bottom_border 44
>   endif
>   border_fuzziness 100
>   zone 1
>   land_id 1
> }
>
> /* =================================================================================================== */
> <TERRAIN_GENERATION>
>
> create_terrain WATER {
>   base_terrain SHALLOW
>   land_percent 100
>   number_of_clumps 9320
>   spacing_to_other_terrain_types 1
> }
> create_terrain MED_WATER {
>   base_terrain WATER
>   land_percent 100
>   number_of_clumps 9320
>   spacing_to_other_terrain_types 1
>   terrain_mask 1
> }
>
> create_terrain FOREST {
>   base_terrain DIRT3
>   land_percent 100
>   number_of_clumps 9320
>   spacing_to_other_terrain_types 0
> }
>
> create_terrain DEAD_FARM {
>   base_terrain FOREST
>   land_percent 100
>   number_of_clumps 9320
>   spacing_to_other_terrain_types 4
> }
>
> create_terrain DLC_BLACK {
>   base_terrain DEAD_FARM
>   land_percent 100
>   number_of_clumps 9320
>   spacing_to_other_terrain_types 1
> }
>
> create_terrain DLC_BLACK {
>   base_terrain DEAD_FARM
>   land_percent 100
>   number_of_clumps 9320
>   spacing_to_other_terrain_types 1
> }
>
> create_terrain GRASS2 {
>   base_terrain GRASS
>   land_percent 100
>   number_of_clumps 9320
>   set_avoid_player_start_areas
> }
> ```

**Vitruvius:** You gave the lands of the players a `land_id`. That cuts the tie between land and player, and `set_place_for_every_player` finds nobody. Take the line out.

So it should stand:

```rms
create_player_lands {
  terrain_type GRASS
  land_percent 100
  base_size 0
  circle_radius 30
  left_border 15  right_border 15 top_border 15 bottom_border 15
  border_fuzziness 100
  zone 1
}
```

The rest is in order. I take for granted that `DEAD_FARM` is defined in a part you did not send.

---

### 239

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> <LAND_GENERATION>
> base_terrain GRASS3
>
> create_player_lands
> {
>   land_id 6
> terrain_type GRASS2
> land_percent 100
> top_border 28
> bottom_border 28
> left_border 28
> right_border 27
> base_size 7
> base_elevation 0
> other_zone_avoidance_distance 8
> set_zone_by_team
> }
>
> <TERRAIN_GENERATION>
>
> create_terrain JUNGLE
> {
> base_terrain GRSS3
> land_percent 100
> height_limits 6 6
> }
>
> create_terrain GRASS
> {
> base_terrain GRASS3
> land_percent 100
>   number_of_tiles 400
> height_limits 7 7
> }
>
> create_terrain JUNGLE
> {
> base_terrain GRASS
> land_percent 6
> number_of_clumps 12
> set_scale_by_groups
> spacing_to_other_terrain_types 7
> }
>
> create_terrain JUNGLE
> {
> base_terrain GRASS3
> land_percent 3
> number_of_clumps 10
> set_scale_by_groups
> spacing_to_other_terrain_types 4
> }
>
>
> create_object JUNGLETREE
> {
> number_of_objects 2
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 4
> max_distance_to_players 5
> min_distance_group_placement 2
> }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** `land_id` inside `create_player_lands` is the cause. A land with an id no longer counts as the land of a player, so what is placed with `set_place_for_every_player` is not placed, the Town Centers too. Give ids only to lands made with `create_land`.

```rms
create_player_lands
{
terrain_type GRASS2
land_percent 100
top_border 28
bottom_border 28
left_border 28
right_border 27
base_size 7
base_elevation 0
other_zone_avoidance_distance 8
set_zone_by_team
}
```

**2.** `GRSS3` is a slip for `GRASS3`. Names must be right to the last letter, and the game gives no warning.

```rms
create_terrain JUNGLE
{
base_terrain GRASS3
land_percent 100
height_limits 6 6
}
```

**3.** `land_percent` and `number_of_tiles` exclude each other, and `create_terrain GRASS` has both. Keep one. I kept the percentage, for that grows with the size of the map.

```rms
create_terrain GRASS
{
base_terrain GRASS3
land_percent 100
height_limits 7 7
}
```

**4.** `create_object JUNGLETREE` has no business in the section before it. Its own heading, `<OBJECTS_GENERATION>`, has been lost.

```rms
<OBJECTS_GENERATION>

create_object JUNGLETREE
{
number_of_objects 2
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 4
max_distance_to_players 5
min_distance_group_placement 2
}
```

The rest of the piece is sound. The game has the last word.

---

### 240

> **They ask:** I only changed a comment!
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain SOUTHERN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
>   create_terrain SOUTHERN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
>   create_terrain SOUTHERN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>     base_terrain SOUTHERN_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     spacing_to_other_terrain_types 1
>   }
>
>   create_terrain SOUTHERN_TRANSITION { base_terrain SOUTHERN_TERRAIN land_percent 100 number_of_clumps 512 terrain_mask 2 }
>   create_terrain SOUTHERN_TRANSITION { base_terrain SOUTHERN_TERRAIN land_percent 100 number_of_clumps 512 terrain_mask 2 }
>   create_terrain SOUTHERN_TRANSITION { base_terrain SOUTHERN_TERRAIN land_percent 100 number_of_clumps 512 terrain_mask 2 }
>   create_terrain SOUTHERN_TRANSITION { base_terrain SOUTHERN_TERRAIN land_percent 100 number_of_clumps 512 terrain_mask 2 }
>
>   create_terrain SOUTHERN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
>   create_terrain SOUTHERN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
>   create_terrain SOUTHERN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
>   create_terrain SOUTHERN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>     base_terrain SOUTHERN_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     spacing_to_other_terrain_types 1
>   }
>
>   create_terrain SOUTHERN_TRANSITION
>   {
>     base_terrain SOUTHERN_TERRAIN
>     land_percent 1 /* Blending Value
>     number_of_clumps 256
>     terrain_mask 1
>   }
>
>   create_terrain SOUTHERN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
>   create_terrain SOUTHERN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
>   create_terrain SOUTHERN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
>   create_terrain SOUTHERN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
>
>   create_terrain SOUTHERN_TERRAIN
>   {
>     base_terrain SOUTHERN_TRANSITION
>     land_percent 1 /* Blending Value */
>     number_of_clumps 128
>     terrain_mask 1
>   }
> ```

**Vitruvius:** This remark is never closed. To the game everything after `/*` is remark until its own `*/` comes, so the script after it is not read.

So it should stand:

```rms
/* Blending Value */
```

Everything else may stay as it is. Generate the map and see. I take for granted that `SOUTHERN_TERRAIN`, `SOUTHERN_TRANSITION` are defined in a part you did not send.

---

### 241

> **They ask:** I ask for GOLD for every player, and nobody gets any.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object TOWN_CENTER
> {
>   set_place_for_every_player
>   max_distance_to_players 0
> }
>
> create_object VILLAGER
> {
>   number_of_objects 3
>   set_place_for_every_player
>   max_distance_to_players 4
>   set_circular_placement
>   find_closest
>   force_placement
> }
>
> if REGICIDE
> create_object KING
> {
>   set_place_for_every_player
>   max_distance_to_players 4
>   set_circular_placement
>   find_closest
> }
> endif
>
> #const REED_TREE 1350
>
> create_object REED_TREE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 5
>   max_distance_to_players 5
>   resource_delta 50
> }
> create_object FORAGE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 6
>   max_distance_to_players 6
>   resource_delta -25
> }
> create_object GOLD
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_scaling_to_map_size
>   min_distance_to_players 7
>   max_distance_to_players 7
>   resource_delta -700
> }
> create_object STONE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 8
>   max_distance_to_players 8
>   resource_delta -250
> }
> create_object REED_TREE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 9
>   max_distance_to_players 9
>   resource_delta 50
> }
> create_object FORAGE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 10
>   max_distance_to_players 10
>   resource_delta -25
> }
> ```

**Vitruvius:** For things that belong to nobody, such as GOLD, `set_place_for_every_player` works only together with `set_gaia_object_only`. That line is gone.

The piece mended:

```rms
create_object GOLD
{
  number_of_objects 9320
  set_place_for_every_player
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 7
  max_distance_to_players 7
  resource_delta -700
}
```

Nothing else here troubles me. Try it in the game.

---

### 242

> **They ask:** Give me a full list of what is broken, and the cure for each.
>
> > *[Map of 3,849 characters, whole in the lesson itself.]*

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** Before `*/` a space is missing. The mark must stand alone, or the remark never ends.

```rms
/* Select Player Starting Resources */
```

**2.** The `end_random` that belongs to `start_random` is gone. Each `start_random` needs one after its last chance.

```rms
start_random
percent_chance    98
#define      ONE_TC
percent_chance    2
#define      NO_TC
percent_chance    0
#define      TWO_TC
percent_chance    0
#define      THREE_TC
end_random
```

**3.** `start random` must be one word: `start_random`. Cut in two, no lot begins here.

```rms
start_random
percent_chance    92
#define      ONE_SCOUT
percent_chance    4
#define      NO_SCOUT
percent_chance    4
#define      TWO_SCOUT
end_random
```

I found nothing else wrong in what you sent.

---

### 243

> **They ask:** This is out of a real map, and I spoiled it. Find out how.
>
> ```rms
> <TERRAIN_GENERATION>
>    create_terrain LAYER_B
> {
>   base_terrain                   BEACH
>   number_of_clumps               1000
>   spacing_to_other_terrain_types 0
>   land_percent                   100
>   set_scale_by_size
> }
>
>    create_terrain LAYER_B
> {
>   base_terrain                   BEACH
>   number_of_clumps               1000
>   spacing_to_other_terrain_types 0
>   land_percent                   100
>   set_scale_by_size
> }
>
>    create_terrain LAYER_B
> {
>   base_terrain                   BEACH
>   number_of_clumps               1000
>   spacing_to_other_terrain_types 0
>   land_percent                   100
>   set_scale_by_size
> }
>
>    create_terrain LAYER_B
> {
>   min_distance_to_players 12
>   base_terrain                   BEACH
>   number_of_clumps               1000
>   spacing_to_other_terrain_types 0
>   land_percent                   100
>   set_scale_by_size
> }
>
>    create_terrain LAYER_B
> {
>   base_terrain                   BEACH
>   number_of_clumps               1000
>   spacing_to_other_terrain_types 0
>   land_percent                   100
>   set_scale_by_size
> }
>
>    create_terrain LAYER_B
> {
>   base_terrain                   BEACH
>   number_of_clumps               1000
>   spacing_to_other_terrain_types 0
>   land_percent                   100
>   set_scale_by_size
> }
> ```

**Vitruvius:** `min_distance_to_players 12` has no meaning inside `create_terrain`. It belongs in `create_object`. Here the game passes over it, so I took it out.

Here it is as it should be:

```rms
create_terrain LAYER_B
{
  base_terrain                   BEACH
  number_of_clumps               1000
  spacing_to_other_terrain_types 0
  land_percent                   100
  set_scale_by_size
}
```

The rest is in order.

---

### 244

> **They ask:** I think there is a mistake in this part. Where?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object GOLD {
>   number_of_objects 3
>     number_of_groups 9320
>     group_placement_radius 2
>     set_tight_grouping
>     set_gaia_object_only
>   min_distance_group_placement 4
>   min_distance_to_players 35
>   set_circular_placement
>   temp_min_distance_group_placement 31
>   avoid_forest_zone 1
>   terrain_to_place_on DIRT3
>   layer_to_place_on DIRT_MUD
> }
>
> create_object STONE {
>   number_of_objects 2
>     number_of_groups 9320
>     group_placement_radius 2
>     set_tight_grouping
>     set_gaia_object_only
>   min_distance_group_placement 4
>   min_distance_to_players 35
>   set_circular_placement
>   temp_min_distance_group_placement 34
>   avoid_forest_zone 1
>   terrain_to_place_on DIRT3
>   layer_to_place_on DIRT_MUD
> }
>
> if TINY_MAP
> else
>   /* extra animals  */
>   create_object SHEEP {
>     number_of_groups 9320
>     set_gaia_object_only
>     number_of_objects 2
>     temp_min_distance_group_placement 70
>     min_distance_to_players 40
>     set_circular_placement
>     avoid_forest_zone 1
>   }
>   create_object DEER {
>     number_of_groups 9320
>     number_of_objects 3
>     set_gaia_object_only
>     temp_min_distance_group_placement 60
>     min_distance_to_players 40
>     set_circular_placement
>     avoid_forest_zone 1
>   }
>   create_object BOAR {
>     number_of_groups 9320
>     set_gaia_object_only
>     number_of_objects 2
>     temp_min_distance_group_placement 80
>     min_distance_to_players 40
>     set_circular_placement
>     avoid_forest_zone 1
>   }
> endif
>
> /* scattered bears */
> create_object DLC_BEAR {
>   number_of_groups 9320
>   set_loose_grouping
>   number_of_objects 1
>   set_gaia_object_only
>   min_distance_group_placement 1
>   temp_min_distance_group_placement 60
>   avoid_forest_zone 1
>   min_distance_to_players 40
>   set_circular_placement
> }
>
> /* birds */
> create_object FALCON {
>   number_of_objects 4
>   set_scaling_to_map_size
> }
> ```

**Vitruvius:** Nothing is broken here: every one of the 7 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. I take for granted that `FALCON` is defined in a part you did not send. So I change nothing. I will not invent a fault to please you.

---

### 245

> **They ask:** I get the wrong case on some settings.
>
> ```rms
> <ELEVATION_GENERATION>
>
>   create_elevation 2
>   {
>     enable_balanced_elevation
>     base_terrain SPAWN_TERRAIN
>
>     if TINY_MAP
>       number_of_tiles 717
>       number_of_clumps 45
>     elseif SMALL_MAP
>       number_of_tiles 1075
>       number_of_clumps 67
>     elseif MEDIUM_MAP
>       number_of_tiles 1434
>       number_of_clumps 90
>     elseif LARGE_MAP
>       number_of_tiles 2048
>       number_of_clumps 128
>     elseif HUGE_MAP
>       number_of_tiles 2458
>       number_of_clumps 154
>     elseif GIGANTIC_MAP
>       number_of_tiles 2970
>       number_of_clumps 186
>     elseif LUDIKRIS_MAP
>       number_of_tiles 11776
>       number_of_clumps 736
>     endif
>   }
>
> <CLIFF_GENERATION>
>   if ENABLE_CLIFFS
>
>     if TINY_MAP
>       min_number_of_cliffs 4
>       max_number_of_cliffs 7
>     elseif SMALL_MAP
>       min_number_of_cliffs 6
>       max_number_of_cliffs 11
>     elseif MEDIUM_MAP
>       min_number_of_cliffs 8
>       max_number_of_cliffs 14
>     else if LARGE_MAP
>       min_number_of_cliffs 12
>       max_number_of_cliffs 20
>     elseif HUGE_MAP
>       min_number_of_cliffs 14
>       max_number_of_cliffs 24
>     elseif GIGANTIC_MAP
>       min_number_of_cliffs 17
>       max_number_of_cliffs 29
>     elseif LUDIKRIS_MAP
>       min_number_of_cliffs 69
>       max_number_of_cliffs 115
>     endif
>
>     min_length_of_cliff 4
>     max_length_of_cliff 6
>     cliff_curliness 10
>     min_distance_cliffs 2
>   else
>     min_number_of_cliffs 0
>     max_number_of_cliffs 0
>   endif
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
>   elseif THEME_MANGROVE
>     color_correction CC_JUNGLE
>   elseif THEME_AUTUMN
>     color_correction CC_AUTUMN
>   elseif THEME_AUTUMN_COLD
>     color_correction CC_WINTER
>   endif
>
>   create_terrain WATER_A
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 1
>     set_flat_terrain_only
>     height_limits 0 0
>   }
> ```

**Vitruvius:** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

Put this in its place:

```rms
if TINY_MAP
  min_number_of_cliffs 4
  max_number_of_cliffs 7
elseif SMALL_MAP
  min_number_of_cliffs 6
  max_number_of_cliffs 11
elseif MEDIUM_MAP
  min_number_of_cliffs 8
  max_number_of_cliffs 14
elseif LARGE_MAP
  min_number_of_cliffs 12
  max_number_of_cliffs 20
elseif HUGE_MAP
  min_number_of_cliffs 14
  max_number_of_cliffs 24
elseif GIGANTIC_MAP
  min_number_of_cliffs 17
  max_number_of_cliffs 29
elseif LUDIKRIS_MAP
  min_number_of_cliffs 69
  max_number_of_cliffs 115
endif
```

I have read it, not played it: generate it once and look. I take for granted that `SPAWN_TERRAIN`, `WATER_A`, `BASE_TERRAIN` are defined in a part you did not send.

---

### 246

> **They ask:** I removed a line that looked like a title. Was that wrong?
>
> ```rms
> <PLAYER_SETUP>
>   water_definition WATER_PRESET
>
>   random_placement
>   ai_info_map_type MONGOLIA 0 0
>
>   if CONFINED_SETUP
>     #const CONFINED_INCREASE 1.2
>   else
>     #const CONFINED_INCREASE 1
>   endif
>
> <LAND_GENERATION>
>   base_terrain BASE_TERRAIN
>
>   create_player_lands
>   {
>     terrain_type SPAWN_PLACEHOLDER
>     number_of_tiles 1024
>     base_size 12
>     clumping_factor 15
>     other_zone_avoidance_distance 2
>
>     if MAPSIZE_MINI
>       circle_radius 33 0
>     elseif MAPSIZE_TINY
>       circle_radius 34 1
>     elseif MAPSIZE_SMALL
>       circle_radius 34 1
>     elseif MAPSIZE_MEDIUM
>       circle_radius 35 2
>     elseif MAPSIZE_NORMAL
>       circle_radius 36 3
>     elseif MAPSIZE_LARGE
>       circle_radius 37 4
>     elseif MAPSIZE_HUGE
>       circle_radius 38 5
>     elseif MAPSIZE_GIANT
>       circle_radius 39 6
>     elseif MAPSIZE_MASSIVE
>       circle_radius 39 6
>     elseif MAPSIZE_ENORMOUS
>       circle_radius 39 6
>     elseif MAPSIZE_COLOSSAL
>       circle_radius 39 6
>     elseif MAPSIZE_INCREDIBLE
>       circle_radius 39 6
>     elseif MAPSIZE_MONSTROUS
>       circle_radius 39 6
>     elseif MAPSIZE_LUDICROUS
>       circle_radius 39 6
>     endif
>   }
>
>   create_elevation 5
>   {
>     enable_balanced_elevation
>     base_terrain BASE_TERRAIN
>
>     number_of_tiles (512 * MAPSCALE_AREA)
>     number_of_clumps (32 * MAPSCALE_AREA)
>   }
>
> <CLIFF_GENERATION>
>   #define CLIFF_ENABLE
>   #const CLIFF_MINIMUM_COUNT 48
>   #const CLIFF_MAXIMUM_COUNT 64
>   #const CLIFF_MINIMUM_LENGTH 6
>   #const CLIFF_MAXIMUM_LENGTH 10
>
>   #include_drs includes/cliffs.inc
>   cliff_type CLIFF_TYPE
>
> <TERRAIN_GENERATION>
>   #include_drs includes/colour.inc
>   color_correction COLOUR_MOOD
>
>   create_terrain BASE_FOREST
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 8
>     number_of_clumps 64
>     set_scale_by_groups
>     set_avoid_player_start_areas 22
>     spacing_to_other_terrain_types 1
>   }
>
>   #const PLAYER_FOREST_TILES 160
>   #const PLAYER_FOREST_CLUMPS 4
>   #const PLAYER_FOREST_AVOIDANCE 6
>   #const PLAYER_FOREST_AVOIDANCE_EXTERNAL 0
>   #const PLAYER_FOREST_MIN_HEIGHT 0
>   #const PLAYER_FOREST_MAX_HEIGHT 7
>   #const PLAYER_FOREST_SPAWN_AVOIDANCE 0
>   #const PLAYER_FOREST_TEAM_DEDUCTION 0.72
>   #const PLAYER_FOREST_POND_TILES 8
>   #const PLAYER_FOREST_POND_CLUMPS 1
>
>   #include_drs includes/forest.inc
>
>   create_terrain BASE_BLEND_A
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 24
>     number_of_clumps 32
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain BASE_BLEND_B
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 18
>     number_of_clumps 24
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain BASE_BLEND_C
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 4
>     number_of_clumps 24
>     set_scale_by_groups
>     terrain_mask 2
>   }
> ```

**Vitruvius:** The heading `<ELEVATION_GENERATION>` is missing before `create_elevation 5`. Each command belongs to its section, and without the heading this one stands in the section above.

Mended:

```rms
<ELEVATION_GENERATION>
  create_elevation 5
  {
    enable_balanced_elevation
    base_terrain BASE_TERRAIN

    number_of_tiles (512 * MAPSCALE_AREA)
    number_of_clumps (32 * MAPSCALE_AREA)
  }
```

The rest is in order. I take for granted that `BASE_TERRAIN`, `BASE_FOREST`, `BASE_BLEND_A`, `BASE_BLEND_B`, `BASE_BLEND_C` are defined in a part you did not send.

---

[Next page](wounds_v1_09.md)
