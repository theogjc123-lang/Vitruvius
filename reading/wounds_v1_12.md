# Bug and cure: real maps, broken and mended, page 12 of 34

### 329

> **They ask:** Only the wrong line and the right one, please.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DLC_ROK
> {
> base_terrain LAYER_A
> land_percent 100
> number_of_clumps 100
> }
>
> create_terrain DLC_ROCK
> {
> base_terrain GRASS
> land_percent 100
> spacing_to_other_terrain_types 6
> number_of_clumps 100
> }
>
> create_terrain DLC_ROCK
> {
> base_terrain GRASS
> land_percent 100
> spacing_to_other_terrain_types 6
> number_of_clumps 100
> }
>
> create_terrain VODA
> {
> base_terrain GRASS
> number_of_tiles 42
> number_of_clumps 1
> spacing_to_other_terrain_types 1
> set_avoid_player_start_areas
> }
>
> create_terrain DLC_FORESTDEAD
> {
> base_terrain GRASS
> number_of_tiles 84
> number_of_clumps 2
> spacing_to_other_terrain_types 1
> set_avoid_player_start_areas
> }
>
> create_terrain DLC_SAVANNAH
> {
> base_terrain DLC_ROCK
> land_percent 100
> number_of_clumps 100
> }
>
> create_terrain DLC_SAVANNAH
> {
> base_terrain DLC_ROCK
> land_percent 100
> number_of_clumps 100
> }
>
> create_terrain DLC_SAVANNAH
> {
> base_terrain DESERT
> land_percent 100
> spacing_to_other_terrain_types 6
> number_of_clumps 100
> }
>
> create_terrain DLC_SAVANNAH
> {
> base_terrain DESERT
> land_percent 100
> spacing_to_other_terrain_types 6
> number_of_clumps 100
> }
>
> create_terrain VODA
> {
> base_terrain DESERT
> number_of_tiles 42
> number_of_clumps 1
> spacing_to_other_terrain_types 1
> set_avoid_player_start_areas
> }
>
> create_terrain DLC_FORESTDEAD
> {
> base_terrain DESERT
> number_of_tiles 84
> number_of_clumps 2
> spacing_to_other_terrain_types 1
> set_avoid_player_start_areas
> }
>
> create_terrain DLC_DIRT4
> {
> base_terrain DLC_SAVANNAH
> land_percent 100
> number_of_clumps 100
> }
>
> create_terrain DLC_DIRT4
> {
> base_terrain DLC_SAVANNAH
> land_percent 100
> number_of_clumps 100
> }
>
> create_terrain DLC_DIRT4
> {
> base_terrain GRASS3
> land_percent 100
> spacing_to_other_terrain_types 6
> number_of_clumps 100
> }
>
> create_terrain DLC_DIRT4
> {
> base_terrain GRASS3
> land_percent 100
> spacing_to_other_terrain_types 6
> number_of_clumps 100
> }
>
> create_terrain VODA
> {
> base_terrain GRASS3
> number_of_tiles 42
> number_of_clumps 1
> spacing_to_other_terrain_types 1
> set_avoid_player_start_areas
> }
>
> create_terrain DLC_FORESTDEAD
> {
> base_terrain GRASS3
> number_of_tiles 84
> number_of_clumps 2
> spacing_to_other_terrain_types 1
> set_avoid_player_start_areas
> }
>
> create_terrain DLC_MOORLAND
> {
> base_terrain DLC_DIRT4
> land_percent 100
> number_of_clumps 100
> }
>
> create_terrain DLC_MOORLAND
> {
> base_terrain DLC_DIRT4
> land_percent 100
> number_of_clumps 100
> }
>
> create_terrain DLC_MOORLAND
> {
> base_terrain DIRT
> land_percent 100
> spacing_to_other_terrain_types 6
> number_of_clumps 100
> }
> ```

**Vitruvius:** Wrong:

```rms
create_terrain DLC_ROK
```

Right:

```rms
create_terrain DLC_ROCK
```

There is no `DLC_ROK`. The name is `DLC_ROCK`. The game does not complain of a name it does not know, so you only see it on the map.

---

### 330

> **They ask:** This is out of a real map, and I spoiled it. Find out how.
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
>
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
>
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

Put this in its place:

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

The rest of the piece is sound. The game has the last word.

---

### 331

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> <LAND_GENERATION>
>
> base_terrain LAYER_A
>
> create_land
> {
>   terrain_type                     LAYER_C
>   land_percent                     100
>   bottom_border    28
>   left_border    25
>   top_border    11
>   right_border    11
>   base_elevation 4
>   zone 81
>
> create_land
> {
>   terraiin_type                     LAYER_C
>   land_percent                     100
>   bottom_border    28
>   left_border    25
>   top_border    11
>   right_border    11
>   base_elevation 4
>   zone 81
> }
>
> create_land
> {
>   terrain_type                     LAYER_C
>   land_percent                     100
>   bottom_border    28
>   left_border    25
>   top_border    11
>   right_border    11
>   base_elevation 4
>   zone 81
> }
>
> create_land
> {
>   number_of_objects 3
>   terrain_type                     LAYER_C
>   land_percent                     100
>   bottom_border    28
>   left_border    25
>   top_border    11
>   right_border    11
>   base_elevation 4
>   zone 81
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** The block of `create_land` is opened and never closed: its `}` is missing. What follows is then read as if it still belonged to that block.

```rms
create_land
{
  terrain_type                     LAYER_C
  land_percent                     100
  bottom_border    28
  left_border    25
  top_border    11
  right_border    11
  base_elevation 4
  zone 81
}
```

**2.** In `create_land` the word `terraiin_type` is misspelt. It should be `terrain_type`. There is no error message for this, so the line simply does nothing.

```rms
create_land
{
  terrain_type                     LAYER_C
  land_percent                     100
  bottom_border    28
  left_border    25
  top_border    11
  right_border    11
  base_elevation 4
  zone 81
}
```

**3.** `number_of_objects 3` has no meaning inside `create_land`. It belongs in `create_object`. Here the game passes over it, so I took it out.

```rms
create_land
{
  terrain_type                     LAYER_C
  land_percent                     100
  bottom_border    28
  left_border    25
  top_border    11
  right_border    11
  base_elevation 4
  zone 81
}
```

I have read it, not played it: generate it once and look.

---

### 332

> **They ask:** I get the wrong case on some settings.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain GRASS_SNOW
> {
>      base_terrain WATER
>      spacing_to_other_terrain_types 5
> if LARGE_MAP
>      number_of_tiles 520
> else if HUGE_MAP
>      number_of_tiles 640
> elseif GIGANTIC_MAP
>      number_of_tiles 720
> else
>      number_of_tiles 360
> endif
>
>      number_of_clumps 1
>      set_avoid_player_start_areas
> }
>
> create_terrain DIRT_SNOW
> {
>      base_terrain WATER
>      spacing_to_other_terrain_types 5
> if LARGE_MAP
>      number_of_tiles 520
> elseif HUGE_MAP
>      number_of_tiles 640
> elseif GIGANTIC_MAP
>      number_of_tiles 720
> else
>      number_of_tiles 360
> endif
>
>      number_of_clumps 1
>      set_avoid_player_start_areas
> }
> ```

**Vitruvius:** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

The piece mended:

```rms
create_terrain GRASS_SNOW
{
     base_terrain WATER
     spacing_to_other_terrain_types 5
if LARGE_MAP
     number_of_tiles 520
elseif HUGE_MAP
     number_of_tiles 640
elseif GIGANTIC_MAP
     number_of_tiles 720
else
     number_of_tiles 360
endif

     number_of_clumps 1
     set_avoid_player_start_areas
}
```

Nothing else here troubles me. Try it in the game.

---

### 333

> **They ask:** Please check this before I share the map.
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

**Vitruvius:** I find no fault in it: every one of the 2 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. Leave it as it is. If something looks odd in the game, tell me what you see and show me the rest.

---

### 334

> **They ask:** Everything after a certain point is missing on the map, though each block looks right.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object WOLF
> {
> number_of_groups 2
> number_of_objects 1
> set_loose_grouping
> set_scaling_to_map_size
> set_gaia_object_only
> temp_min_distance_group_placement 10
> min_distance_to_players 40
> }
>
> create_object RELIC
> {
> number_of_objects 5
> min_distance_to_players 22
> min_distance_group_placement 5
> temp_min_distance_group_placement 15
> terrain_to_place_on ICE
> }
>
>
> create_elevation 7
> {
> base_terrain SNOW
> number_of_clumps 12
> number_of_tiles 1200
> set_scale_by_groups
> set_scale_by_size
> }
>
> <CLIFF_GENERATION>
> min_number_of_cliffs 5
> max_number_of_cliffs 10
> min_length_of_cliff 4
> max_length_of_cliff 8
> min_distance_cliffs 6
> ```

**Vitruvius:** The heading `<ELEVATION_GENERATION>` is missing before `create_elevation 7`. Each command belongs to its section, and without the heading this one stands in the section above.

Mended:

```rms
<ELEVATION_GENERATION>

create_elevation 7
{
base_terrain SNOW
number_of_clumps 12
number_of_tiles 1200
set_scale_by_groups
set_scale_by_size
}
```

Everything else may stay as it is. Generate the map and see.

---

### 335

> **They ask:** Only the wrong line and the right one, please.
>
> ```rms
> <TERRAIN_GENERATION>
>    create_terrain GRASS2
> {
>   base_terrain                   DIRT
>   number_of_clumps               1000
>   land_percent                   100
> }
>
>    create_terrain GRASS2
> {
>   base_terrain                   DIRT
>   number_of_clumps               1000
>   land_percent                   100
> }
>
>    create_terrain DIRT
> {
>   base_terrain                   DIRT3
>   number_of_clumps               36
>   spacing_to_other_terrain_types 0
>   land_percent                   8
>   set_scale_by_size
> }
>
>    create_terrain ROAD
> {
>   base_terrain                   DIRT
>   number_of_clumps               1000
>   spacing_to_other_terrain_types 2
>   land_percent                   100
> }
>    create_terrain DIRT3
> {
>   base_terrain                   DIRT
>   number_of_clumps               1000
>   land_percent                   100
> terrain_mask 2
> }
>    create_terrain DIRT3
> {
>   base_terrain                   DIRT
>   number_of_clumps               1000
>   land_percent                   100
> terrain_mask 2
> }
>    create_terrain DIRT
> {
>   base_terrain                   ROAD
>   number_of_clumps               1000
>   land_percent                   100
> }
>    create_terrain DIRT
> {
>   base_terrain                   ROAD
>   number_of_clumps               1000
>   land_percent                   1000
> }
>
>    create_terrain GRASS3
> {
>   base_terrain                   DLC_JUNGLELEAVES
>   number_of_clumps               36
>   spacing_to_other_terrain_types 0
>   land_percent                   12
>   set_scale_by_size
> }
>
>    create_terrain ROAD
> {
>   base_terrain                   GRASS3
>   number_of_clumps               1000
>   spacing_to_other_terrain_types 2
>   land_percent                   100
> }
>    create_terrain DLC_JUNGLELEAVES
> {
>   base_terrain                   GRASS3
>   number_of_clumps               1000
>   land_percent                   100
> terrain_mask 2
> }
>    create_terrain DLC_JUNGLELEAVES
> {
>   base_terrain                   GRASS3
>   number_of_clumps               1000
>   land_percent                   100
> terrain_mask 2
> }
>    create_terrain GRASS3
> {
>   base_terrain                   ROAD
>   number_of_clumps               1000
>   land_percent                   100
> }
>    create_terrain GRASS3
> {
>   base_terrain                   ROAD
>   number_of_clumps               1000
>   land_percent                   100
> }
>
> create_terrain DLC_NEWSHALLOW
> {
>   base_terrain                   SHALLOW
>   spacing_to_other_terrain_types 0
>   land_percent                   100
>   number_of_clumps               100
> }
> ```

**Vitruvius:** Wrong:

```rms
land_percent                   1000
```

Right:

```rms
land_percent                   100
```

`land_percent 1000` is more than the whole map. The value goes from 0 to 100. I suppose a zero slipped in, and wrote 100; look whether that is what you wanted.

---

### 336

> **They ask:** Give me a full list of what is broken, and the cure for each.
>
> ```rms
> <TERRAIN_GENERATION>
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
>   elseif LUDIKRIS_MAP  Spacing_to_other_terrain_types 80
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
> }
>
> create_terrain FOREST
> {
>   base_terrain GRASS3
>   number_of_clumps 8
>   spacing_to_other_terrain_types 7
>   land_percent 5
> }
> set_scale_by_groups
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** Commands are written in small letters only. `Spacing_to_other_terrain_types` is not the same word as `spacing_to_other_terrain_types`, so the game does not know it.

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

**2.** There is one `}` too many: the block of `create_terrain JUNGLE` is already closed when it comes.

```rms
create_terrain JUNGLE
{
  base_terrain GRASS2
  number_of_clumps 20
  spacing_to_other_terrain_types 3
  land_percent 12
  set_scale_by_groups
  clumping_factor 25
}
```

**3.** The block of `create_terrain FOREST` is closed one line too early, and `set_scale_by_groups` is left outside. A setting counts only between the braces.

```rms
create_terrain FOREST
{
  base_terrain GRASS3
  number_of_clumps 8
  spacing_to_other_terrain_types 7
  land_percent 5
  set_scale_by_groups
}
```

Everything else may stay as it is. Generate the map and see.

---

### 337

> **They ask:** Since my last change everyone starts with nothing.
>
> ```rms
> <LAND_GENERATION>
> create_player_lands
> {
>   land_id 8
>      terrain_type GRASS2
>      land_percent 100
>      base_size 11
>      border_fuzziness 100
>      clumping_factor 15
>      set_zone_by_team
> right_border 32
> bottom_border 32
> left_border 32
> top_border 32
> zone 1
> base_elevation 4
> }
>
> /* **************************************** */
> <TERRAIN_GENERATION>
>
> create_terrain LEAVES
> {
> base_terrain FOREST
> land_percent 100
> number_of_clumps 100
> spacing_to_other_terrain_types 1
> }
>
> create_terrain GRASS3
> {
> base_terrain LEAVES
> land_percent 100
> number_of_clumps 100
> spacing_to_other_terrain_types 26
> }
>
> create_terrain FOREST
> {
> base_terrain LEAVES
> land_percent 4
> number_of_clumps 85
> spacing_to_other_terrain_types 3
> height_limits 0 0
> }
>
> create_terrain PINE_FOREST
> {
> base_terrain GRASS3
> land_percent 14
> number_of_clumps 25
> spacing_to_other_terrain_types 3
> height_limits 0 0
> }
> ```

**Vitruvius:** `land_id` inside `create_player_lands` is the cause. A land with an id no longer counts as the land of a player, so what is placed with `set_place_for_every_player` is not placed, the Town Centers too. Give ids only to lands made with `create_land`.

The piece mended:

```rms
create_player_lands
{
     terrain_type GRASS2
     land_percent 100
     base_size 11
     border_fuzziness 100
     clumping_factor 15
     set_zone_by_team
right_border 32
bottom_border 32
left_border 32
top_border 32
zone 1
base_elevation 4
}
```

The rest of the piece is sound. The game has the last word.

---

### 338

> **They ask:** I want 998 to 1001 of these by lot, and it does not work.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object ARCHERY_RANGE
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
>
> create_object CASTLE
> {
>   number_of_objects rnd(998, 1001)
>   set_gaia_object_only
>   temp_min_distance_group_placement 27
>   actor_area_to_place_in 8140
>   actor_area 8150
>   actor_area_radius 5
>   avoid_actor_area 8008
> }
>
> create_object GUARD_AMAZONARCHER
> {
>   number_of_objects 999
>   set_gaia_object_only
>   temp_min_distance_group_placement 1
>   actor_area_to_place_in 8150
>   set_gaia_unconvertible
> }
> ```

**Vitruvius:** The game splits the script at every space, so `rnd(998, 1001)` falls in two. Write it in one piece: `rnd(998,1001)`.

The piece mended:

```rms
create_object CASTLE
{
  number_of_objects rnd(998,1001)
  set_gaia_object_only
  temp_min_distance_group_placement 27
  actor_area_to_place_in 8140
  actor_area 8150
  actor_area_radius 5
  avoid_actor_area 8008
}
```

Everything else may stay as it is. Generate the map and see. I take for granted that `GUARD_AMAZONARCHER` is defined in a part you did not send.

---

### 339

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> <OBJECTS_GENERATION>
> /*
> create_object FORTIFIED_PALISADE_WALL {
>   place_on_specific_land_id 2
>   number_of_objects 1000
>   set_gaia_object_only
>   set_gaia_unconvertible
>   min_distance_to_players 8
>   max_distance_to_players 8
> }
>
> create_object NEW_TRADE_WORKSHOP {
>   place_on_specific_land_id 2
>   find_closest
>   max_distance_to_players 8
>   set_gaia_object_only
> }
> create_object SIEGE_WORKSHOP {
>   place_on_specific_land_id 2
>   find_closest
>   max_distance_to_players 8
>   set_gaia_object_only
> }
> create_object HEAVY_SCORPION {
>   place_on_specific_land_id 2
>   find_closest
>   max_distance_to_players 8
>   set_gaia_object_only
>   set_gaia_unconvertible
>   avoid_forest_zone 2
> }
> create_object HALBERDIER {
>   number_of_objects
>   place_on_specific_land_id 2
>   find_closest
>   max_distance_to_players 8
>   set_circular_placement
>   set_gaia_object_only
>   set_gaia_unconvertible
>   temp_min_distance_group_placement 1
>   min_distance_group_placement 1
>   avoid_forest_zone 2
> }
> create_object HUNTING_WOLF {
>   number_of_objects 4
>   place_on_specific_land_id 2
>   find_closeest
>   max_distance_to_players 8
>   set_circular_placement
>   set_gaia_object_only
>   set_gaia_unconvertible
>   temp_min_distance_group_placement 2
>   min_distance_group_placement 1
>   avoid_forest_zone 2
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** This remark is never closed. To the game everything after `/*` is remark until its own `*/` comes, so the script after it is not read.

```rms
/*
create_object FORTIFIED_PALISADE_WALL {
  place_on_specific_land_id 2
  number_of_objects 1000
  set_gaia_object_only
  set_gaia_unconvertible
  min_distance_to_players 8
  max_distance_to_players 8
}
*/
```

**2.** `number_of_objects` stands there without its number. It needs one. Which you had, I cannot see; I wrote 12, so change it if you meant another.

```rms
create_object HALBERDIER {
  number_of_objects 12
  place_on_specific_land_id 2
  find_closest
  max_distance_to_players 8
  set_circular_placement
  set_gaia_object_only
  set_gaia_unconvertible
  temp_min_distance_group_placement 1
  min_distance_group_placement 1
  avoid_forest_zone 2
}
```

**3.** In `create_object HUNTING_WOLF` the word `find_closeest` is misspelt. It should be `find_closest`. There is no error message for this, so the line simply does nothing.

```rms
create_object HUNTING_WOLF {
  number_of_objects 4
  place_on_specific_land_id 2
  find_closest
  max_distance_to_players 8
  set_circular_placement
  set_gaia_object_only
  set_gaia_unconvertible
  temp_min_distance_group_placement 2
  min_distance_group_placement 1
  avoid_forest_zone 2
}
```

Nothing else here troubles me. Try it in the game. I take for granted that `NEW_TRADE_WORKSHOP` is defined in a part you did not send.

---

### 340

> **They ask:** Please find the mistake.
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
>   elseif LARGE_MAP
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
> /* for the oasis */
> create_object SHORE_FISH {
>   number_of_objects 9320
>   set_gaia_object_only
>   temp_min_distance_group_placement 1
> }
> create_object SALMON {
>   number_of_objects 9320
>   set_gaia_object_only
>   max_distance_to_other_zones 4
>   temp_min_distance_group_placement 12
> }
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
>   endif
>     group_placement_radius 2
>     set_tight grouping
>     set_gaia_object_only
>   min_distance_group_placement 4
>   min_distance_to_players 40
>   set_circular_placement
>   avoid_forest_zone 3
> }
> ```

**Vitruvius:** `set_tight grouping` must be one word: `set_tight_grouping`. Cut in two, it is no command, and the setting is lost.

Put this in its place:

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

Nothing else here troubles me. Try it in the game.

---

### 341

> **They ask:** I set the size in two ways, to be sure. Is that good?
>
> ```rms
> <LAND_GENERATION>
> create_land
> {
>   terrain_type WATER
>   land_percent 8
>   right_border 57
>   left_border 23
>   top_border 57
>   bottom_border 23
>   border_fuzziness 15
>   other_zone_avoidance_distance 0
>   clumping_factor 15
> }
>
> create_land
> {
>   terrain_type WATER
>   land_percent 8
>   right_border 57
>   left_border 23
>   top_border 23
>   bottom_border 57
>   border_fuzziness 15
>   other_zone_avoidance_distance 0
>   clumping_factor 15
> }
>
> create_land
> {
>   terrain_type WATER
>   land_percent 8
>   right_border 23
>   left_border 57
>   top_border 57
>   bottom_border 23
>   border_fuzziness 15
>   other_zone_avoidance_distance 0
>   clumping_factor 15
> }
>
> create_land
> {
>   terrain_type WATER
>   land_percent 8
>   number_of_tiles 400
>   right_border 23
>   left_border 57
>   top_border 23
>   bottom_border 57
>   border_fuzziness 15
>   other_zone_avoidance_distance 0
>   clumping_factor 15
> }
> ```

**Vitruvius:** You give the size of `create_land` twice, once in percent and once in tiles. Only one of them may stand there.

Here it is as it should be:

```rms
create_land
{
  terrain_type WATER
  land_percent 8
  right_border 23
  left_border 57
  top_border 23
  bottom_border 57
  border_fuzziness 15
  other_zone_avoidance_distance 0
  clumping_factor 15
}
```

I found nothing else wrong in what you sent.

---

### 342

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain SPAWN_BLEND_D
>   {
>     base_terrain SPAWN_TERRAIN
>
>     if SEASON_WINTER
>       land_percent 3
>       number_of_clumps 12
>     else
>       land_percent 6
>       number_of_clumps 24
>
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   if SEASON_WINTER
>     create_terrain SNOW_LIGHT
>     {
>       base_terrain SPAWN_TERRAIN
>       land_percent 12
>       number_of_clumps 32
>       clumping_factor -10
>       set_scale_by_groups
> }
> terrain_mask 1
>
>     create_terrain SNOW_LIGHT
>     {
>       base_terrain SPAWN_TERRAIN
>       land_percent 4
>       number_of_clumps 32
>       set_scale_by_groups
>       terrain_mask 1
>     }
> }
>
>     create_terrain SNOW_LIGHT
>     {
>       base_terrain SPAWN_TERRAIN
>       land_percent 2
>   number_of_tiles 900
>       number_of_clumps 24
>       set_scale_by_groups
>       terrain_mask 1
>     }
>   endif
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** `if SEASON_WINTER` is opened and never closed: `endif` is missing. Without it the condition goes on, and where it is false the game skips far more than you meant.

```rms
create_terrain SPAWN_BLEND_D
{
  base_terrain SPAWN_TERRAIN

  if SEASON_WINTER
    land_percent 3
    number_of_clumps 12
  else
    land_percent 6
    number_of_clumps 24
  endif

  set_scale_by_groups
  terrain_mask 1
}
```

**2.** `terrain_mask 1` stands below the `}` of `create_terrain SNOW_LIGHT`, outside every block, and there it means nothing. It belongs inside.

```rms
create_terrain SNOW_LIGHT
{
  base_terrain SPAWN_TERRAIN
  land_percent 12
  number_of_clumps 32
  clumping_factor -10
  set_scale_by_groups
  terrain_mask 1
}
```

**3.** Count the braces at `create_terrain SNOW_LIGHT`: one is opened and two are closed.

```rms
create_terrain SNOW_LIGHT
{
  base_terrain SPAWN_TERRAIN
  land_percent 4
  number_of_clumps 32
  set_scale_by_groups
  terrain_mask 1
}
```

**4.** You give the size of `create_terrain SNOW_LIGHT` twice, once in percent and once in tiles. Only one of them may stand there.

```rms
create_terrain SNOW_LIGHT
{
  base_terrain SPAWN_TERRAIN
  land_percent 2
  number_of_clumps 24
  set_scale_by_groups
  terrain_mask 1
}
```

Everything else may stay as it is. Generate the map and see. I take for granted that `SPAWN_BLEND_D`, `SPAWN_TERRAIN` are defined in a part you did not send.

---

### 343

> **They ask:** Since my last edit the map is a mess after one point.
>
> ```rms
> <CONNECTION_GENERATION>
> create_connect_all_players_land
> {
>   replace_terrain GRASS         GRASS
>   replace_terrain GRASS2        GRASS2
>   replace_terrain GRASS3        GRASS3
>   replace_terrain FOREST        GRASS3
>   replace_terrain JUNGLE        GRASS3
>
>   terrain_cost    FOREST        2
>   terrain_cost    JUNGLE        2
>   terrain_cost    GRASS         1
>   terrain_cost    GRASS2        1
>   terrain_cost    GRASS3        1
>   terrain_size    FOREST        2       1
>   terrain_size    JUNGLE        2       1
>   terrain_size    GRASS         1       0
>   terrain_size    GRASS2        1       0
>   terrain_size    GRASS3        1       0
>
> create_connect_teams_lands
> {
>   replace_terrain GRASS         GRASS
>   replace_terrain GRASS2        GRASS2
>   replace_terrain GRASS3        GRASS3
>   replace_terrain WATER         SHALLOW
>   replace_terrain MED_WATER     SHALLOW
>   replace_terrain DEEP_WATER    SHALLOW
>   replace_terrain FOREST        GRASS
>   replace_terrain JUNGLE        GRASS3
>   terrain_cost    WATER         7
>   terrain_cost    MED_WATER     7
>   terrain_cost    DEEP_WATER    7
>   terrain_cost    FOREST        4
>   terrain_cost    JUNGLE        4
>   terrain_cost    GRASS         2
>   terrain_cost    BEACH         4
>   terrain_size    WATER         2       1
>   terrain_size    MED_WATER     2       1
>   terrain_size    DEEP_WATER    2       1
>   terrain_size    GRASS         1       0
>   terrain_size    GRASS2        1       0
>   terrain_size    GRASS3        1       0
>   terrain_size    FOREST        2       1
>   terrain_size    JUNGLE        2       1
> }
> ```

**Vitruvius:** A `}` has been lost at the end of `create_connect_all_players_land`. Every `{` needs its partner, and here the next command begins while the block is still open.

Here it is as it should be:

```rms
create_connect_all_players_land
{
  replace_terrain GRASS         GRASS
  replace_terrain GRASS2        GRASS2
  replace_terrain GRASS3        GRASS3
  replace_terrain FOREST        GRASS3
  replace_terrain JUNGLE        GRASS3

  terrain_cost    FOREST        2
  terrain_cost    JUNGLE        2
  terrain_cost    GRASS         1
  terrain_cost    GRASS2        1
  terrain_cost    GRASS3        1
  terrain_size    FOREST        2       1
  terrain_size    JUNGLE        2       1
  terrain_size    GRASS         1       0
  terrain_size    GRASS2        1       0
  terrain_size    GRASS3        1       0
}
```

I have read it, not played it: generate it once and look.

---

### 344

> **They ask:** Check the braces and the spelling for me.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain WATER_SHALLOW { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>     base_terrain WATER_SHALLOW
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 3
>   }
>
>   create_terrain SPAWN_TERRAIN
>   {
>     base_terrain WATER_SHALLOW
>     number_of_tiles (256 * MAPSCALE_SIDE)
>     number_of_clumps (128 * MAPSCALE_SIDE)
>   }
>
>   create_terrain WATER_SHALLOW { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain WATER_SHALLOW { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain WATER_SHALLOW { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
> ```

**Vitruvius:** This piece is sound: every one of the 6 blocks is closed, and every command is spelled rightly and stands where it belongs. I take for granted that `SPAWN_TERRAIN` is defined in a part you did not send. If the map still misbehaves, the cause lies in another part: send me that one too.

---

### 345

> **They ask:** Did I define this rightly?
>
> ```rms
> <OBJECTS_GENERATION>
> #define GNR_GIVEHERD_B
>
> #define GNR_HERDBDIST_SCL
>
> #define GNR_HERD4CLASSIC_A
> #define GNR_HERD22CLASSIC_B
>
> #const HUNTABLE 65
>
> #define GNR_GIVEHUNT
> #define GNR_HUNT6MODERN
> #define GNR_HUNTDIST_SCL
>
> #const LURABLE_A 1139
> #const LURABLE_B 1139
>
> #const 60 LAYER_D
>
> #define GNR_FARLURABLES_20PLACED
> #define GNR_FARLURE_LAYERD
> #define GNR_FARLUREOVER_90PLACED
>
> #define GNR_GIVERELICS
> #define GNR_RELICMODERN_MEDIUM
>
> #const STRAGGLER 1146
> #define GNR_HOMESTRAGGLE
>
> #const BIRDS_A 96
> #define GNR_ABIRDS_ONLY
>
> #const MELKARYBA 1141
> #const FISH_A 455
> #const FISH_B 457
>
> #define GNR_STANDARDFISH
>
> #include_drs GeneratingObjects.inc
>
> /* DISTANT GOLD */
>
> create_object GOLD
> {
>   number_of_groups 180
>   number_of_objects 4
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   temp_min_distance_group_placement 35
>   max_distance_to_other_zones 1
> terrain_to_place_on DLC_JUNGLEGRASS
> }
>
> create_object GOLD
> {
>   number_of_groups 180
>   number_of_objects 4
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   temp_min_distance_group_placement 35
>   max_distance_to_other_zones 1
> terrain_to_place_on DLC_JUNGLELEAVES
> }
> ```

**Vitruvius:** Name and number have changed places. First comes the name: `#const LAYER_D 60`.

The piece mended:

```rms
#const LAYER_D 60
```

The rest is in order.

---

### 346

> **They ask:** Something in here is broken.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object BOAR
> {
>   number_of_objects          1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    10
>   max_distance_to_players    12
> }
>
> create_object OAKTREE
> {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 4
>   max_distance_to_players 5
>   min_distance_group_placement 2
> }
>
> create_object OAKTREE
> {
>   number_of_objects 3
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 8
>   min_distance_group_placement 2
> }
>
> create_object GOLD
> {
>   number_of_objects 2
>   number_of_groups 1
>   group_placement_radius 3
>   set_tight_grouping
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 16
>   min_distance_group_placement 5
>   max_distance_to_other_zones 7
> }
>
> create_object STONE
> {
>   number_of_objects 2
>   number_of_groups 1
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 14
>   min_distance_group_placement 5
>   max_distance_to_other_zones 7
> }
> if ALPINE_MAP
>   create_object MAP_REVEALER
> {
>   terrain_to_place_on        DIRT_SNOW
>   number_of_objects        999
>   set_place_for_every_player
> }
> elseif ASIAN_MAP
>   create_object MAP_REVEALER
> {
>   terrain_to_place_on        DESERT
>   number_of_objects        999
>   set_place_for_every_player
> }
> else
>    create_object MAP_REVEALER
> {
>   terrain_to_place_on        DESERT
>   number_of_objects        999
>   set_place_for_every_player
> }
> endif
> ```

**Vitruvius:** `set_tight_grouping` and `set_loose_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_tight_grouping`, which stands first; if you want the other, change the word.

Here it is as it should be:

```rms
create_object GOLD
{
  number_of_objects 2
  number_of_groups 1
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 16
  min_distance_group_placement 5
  max_distance_to_other_zones 7
}
```

I have read it, not played it: generate it once and look.

---

### 347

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
>     else if MEDIUM_MAP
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

**1.** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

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

### 348

> **They ask:** The name I defined is not known further down.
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
>     #const 16 MIDDLE_ELEVATION_CLUMPS
>
>     number_of_tiles (MIDDLE_ELEVATION_TILES * MAPSCALE_AREA)
>     number_of_clumps (MIDDLE_ELEVATION_CLUMPS * MAPSCALE_AREA)
>   }
> ```

**Vitruvius:** Name and number have changed places. First comes the name: `#const MIDDLE_ELEVATION_CLUMPS 16`.

Here it is as it should be:

```rms
#const MIDDLE_ELEVATION_CLUMPS 16
```

I have read it, not played it: generate it once and look. I take for granted that `ROCK_TERRAIN`, `MIDDLE_EDGE`, `SPAWN_TERRAIN` are defined in a part you did not send.

---

### 349

> **They ask:** Just show me the faulty line and its cure.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object BOAR
> {
> if PIGCOOL
>    number_of_objects 3
> number_of_groups 1
>   elseif PIGNORMAL
>    number_of_objects 2
> number_of_groups 1
>   elseif PIGBAD
>    number_of_objects 1
> number_of_groups 1
> endif
> set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   if EL_DORADO
>   min_distance_to_players 4
>   max_distance_to_players 4
>   else
>   min_distance_to_players 12
>   max_distance_to_players 22
> endif
> }
>
> /* ****************************************************** */
>
> /*         BERRIES             */
>
> /* ****************************************************** */
>
> if DEATH_MATCH
> start_random
>   percent_chance 100 #define APPLESROTTEN
> end_random
> else
> start random
>   percent_chance 2 #define APPLESHUGE
>   percent_chance 4 #define APPLESBIG
>   percent_chance 10 #define APPLESCOOL
>   percent_chance 34 #define APPLESNORMAL
>   percent_chance 25 #define APPLESBAD
>   percent_chance 15 #define APPLESTERRIBLE
>   percent_chance 10 #define APPLESROTTEN
> end_random
> endif
>
> /* NEAR FORAGE */
>
> create_object FORAGE
> {
> if APPLESHUGE
>   number_of_objects 10
>   number_of_groups 1
> elseif APPLESBIG
>   number_of_objects 6
>   number_of_groups 1
> elseif APPLESCOOL
>   number_of_objects 8
>   number_of_groups 1
> elseif APPLESNORMAL
>   number_of_objects 7
>   number_of_groups 1
> elseif APPLESBAD
>   number_of_objects 4
>   number_of_groups 1
> elseif APPLESTERRIBLE
>   number_of_objects 2
>   number_of_groups 1
> elseif APPLESROTTEN
>   number_of_objects 0
>   number_of_groups 0
> endif
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 8
>   max_distance_to_players 18
>   min_distance_group_placement 6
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

### 350

> **They ask:** Debug this piece of a random map script.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain LEAVES
> {
> if FROZEN_MAP
>    base_terrain       SNOW
> else
>   base_terrain                   GRASS
> endif
>   spacing_to_other_terrain_types 1
>   land_percent                   1
>   number_of_clumps               40
> }
>
> if FROZEN_MAP
>    create_terrain GRASS_SNOW
> else
>    create_terrain GRASS3
> endif
> {
>   if FROZEN_MAP
>    base_terrain       SNOW
> else
>   base_terrain                   GRASS
> endif
>   number_of_clumps               24
>   spacing_to_other_terrain_types 1
>   land_percent                   2
>   set_scale_by_size
> }
>
> // PONDS FOR DA FISHIES
>
> if FROZEN_MAP
>    create_terrain ICE
> else
>    create_terrain WATER
> endif
> {
> if FROZEN_MAP
>    base_terrain       SNOW
> else
>   base_terrain                   GRASS
> endif
>   spacing_to_other_terrain_types 1
>   land_percent                   1
>   number_of_clumps               4
>   set_avoid_player_start_areas
>   set_flat_terrain_only
> }
> ```

**Vitruvius:** `//` begins no remark in a map script, though it does in many languages. The game reads these words as commands. Remarks stand between `/*` and `*/`.

Here it is as it should be:

```rms
/* PONDS FOR DA FISHIES */
```

I have read it, not played it: generate it once and look.

---

### 351

> **They ask:** Give me a full list of what is broken, and the cure for each.
>
> ```rms
> <PLAYER_SETUP>
> start_random
> percent_chance 40
>     #define OAK
> percent_chance 50
>     #define PINE
> end_random
>
> if OAK
>   const GROUND 0
>   #const WOODS 10
>   #const PATCH 6
> elseif PINE
>   #const GROUND 9
>   #const WOODS 19
>   #const PATCH 3
> endif
>
> <LAND_GENERATION>
> base_terrain GROUND
> create_player_lands
> {
>   land_id 4
>   terrain_type GROUND
>   land_percent 5
>   top_border 5
>   bottom_border 5
>   right_border 5
>   left_border 5
>   base_size 15
>   other_zone_avoidance_distance 5
> }
> create_land
> {
>   terrain_type WATER
>   land_percent 100
>   top_border 35
>   bottom_border 35
>   right_border 35
>   left_border 35
> }
>
> <ELEVATION_GENERATION>
>
> <TERRAIN_GENERATION>
> create_terrain WOODS
> {
>   base_terrain GROUND
>   land_percent 100
>   number_of_clumps 100
>   set_scale_by_groups
> if TINY_MAP
>     spacing_to_other_terrain_types 30
> elseif SMALL_MAP
>     spacing_to_other_terrain_types 35
> elseif MEDIUM_MAP
>     spacing_to_other_terrain_types 40
> elseif LARGE_MAP
>     spacing_to_other_terrain_types 45
> elseif HUGE_MAP
>     spacing_to_other_terrain_types 50
> elseif GIGANTIC_MAP
>     spacing_to_other_terrain_types 55
> endif
>
>   set_avoid_player_start_areas
> }
> create_terrain MED_WATER
> {
>   min_distance_to_players 12
>   base_terrain WATER
>   land_percent 100
>   spacing_to_other_terrain_types 3
> }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** The chances add up to only 90. In the rest of the games none of them is drawn. Together they should make 100, so I raised the first of them.

```rms
start_random
percent_chance 50
    #define OAK
percent_chance 50
    #define PINE
end_random
```

**2.** The `#` is missing. Without it `const` is no word of this language, and the name gets no number.

```rms
#const GROUND 0
```

**3.** You gave the lands of the players a `land_id`. That cuts the tie between land and player, and `set_place_for_every_player` finds nobody. Take the line out.

```rms
create_player_lands
{
  terrain_type GROUND
  land_percent 5
  top_border 5
  bottom_border 5
  right_border 5
  left_border 5
  base_size 15
  other_zone_avoidance_distance 5
}
```

**4.** `min_distance_to_players 12` has no meaning inside `create_terrain`. It belongs in `create_object`. Here the game passes over it, so I took it out.

```rms
create_terrain MED_WATER
{
  base_terrain WATER
  land_percent 100
  spacing_to_other_terrain_types 3
}
```

Nothing else here troubles me. Try it in the game.

---

### 352

> **They ask:** The script looks fine in my editor, but the game ignores most of it.
>
> ```rms
>   /* Ooga Booga Booga*/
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
>   create_terrain FISH_CENTER
>   {
>     base_terrain FISH_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     spacing_to_other_terrain_types 5
>   }
>
>   create_terrain FISH_CENTER
>   {
>     base_terrain FISH_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     spacing_to_other_terrain_types 5
>   }
> ```

**Vitruvius:** `*/` sticks to the word before it, so the game does not see where the remark ends, and goes on treating the script as remark.

Mended:

```rms
/* Ooga Booga Booga */
```

I have read it, not played it: generate it once and look. I take for granted that `FISH_CENTER`, `FISH_TERRAIN` are defined in a part you did not send.

---

### 353

> **They ask:** Is anything wrong here?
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

**Vitruvius:** This piece is sound: every one of the 14 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. Whether it plays well is another question, and that one the game must answer.

---

### 354

> **They ask:** Part of my map is only there sometimes.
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
>
>     set_avoid_player_start_areas 2
>     height_limits 4 10
>   }
> ```

**Vitruvius:** `if 1_PLAYER_GAME` is opened and never closed: `endif` is missing. Without it the condition goes on, and where it is false the game skips far more than you meant.

So it should stand:

```rms
create_terrain SLOPE_FOREST
{
  base_terrain SLOPE_TERRAIN

  if 1_PLAYER_GAME
    number_of_tiles 290
    number_of_clumps 12
  elseif 2_PLAYER_GAME
    number_of_tiles 580
    number_of_clumps 24
  elseif 3_PLAYER_GAME
    number_of_tiles 870
    number_of_clumps 36
  elseif 4_PLAYER_GAME
    number_of_tiles 1160
    number_of_clumps 48
  elseif 5_PLAYER_GAME
    number_of_tiles 1450
    number_of_clumps 60
  elseif 6_PLAYER_GAME
    number_of_tiles 1740
    number_of_clumps 72
  elseif 7_PLAYER_GAME
    number_of_tiles 2030
    number_of_clumps 84
  elseif 8_PLAYER_GAME
    number_of_tiles 2320
    number_of_clumps 96
  endif

  set_avoid_player_start_areas 2
  height_limits 4 10
}
```

Everything else may stay as it is. Generate the map and see. I take for granted that `BASE_TERRAIN`, `SPAWN_TERRAIN`, `SLOPE_TERRAIN`, `BASE_FOREST`, `SLOPE_FOREST` are defined in a part you did not send.

---

### 355

> **They ask:** Just show me the faulty line and its cure.
>
> ```rms
> <LAND_GENERATION>
> base_terrain WATER
>
> create_player_lands
> {
>   terrain_type GRASS
>     land_percent 90
>   base_size 11 /* Old one was 12% lets try these new sizes */
>   if TINY_MAP
>   base_size 10
>   elseif HUGE_MAP
>   base_size 10
>   endif
>     left_border 20
>     right_border 20
>       start random
>       percent_chance 50
>   other_zone_avoidance_distance 4
>       percent_chance 50
>       other_zone_avoidance_distance 5
>       end_random
>   set_zone_by_team
>   border_fuzziness 9
>   if TINY_MAP
>   start_random
>     percent_chance 65 /* Removes the river on the main island */
>     zone 1
>     percent_chance 35 /* Keeps the river */
>   end_random
>   elseif SMALL_MAP
>   start_random
>     percent_chance 40
>     zone 1
>     percent_chance 60
>   end_random
>   elseif MEDIUM_MAP
>   start_random
>     percent_chance 40
>     zone 1
>     percent_chance 60
>   end_random
>   elseif LARGE_MAP
>   start_random
>     percent_chance 40
>     zone 1
>     percent_chance 60
>   end_random
>   elseif HUGE_MAP
>   start_random
>     percent_chance 70
>     zone 1
>     percent_chance 30
>   end_random
>   endif
>   if GIGANTIC_MAP
>   zone 0
>   endif
> }
>
> create_land
> {
>     terrain_type GRASS3
>     land_percent 25
>     right_border 90
>     left_border 0
>     top_border 0
>     bottom_border 0
>     border_fuzziness 15
>     clumping_factor 5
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

[Next page](wounds_v1_13.md)
