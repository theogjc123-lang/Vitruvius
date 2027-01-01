# Bug and cure: real maps, broken and mended, page 3 of 34

### 72

> **They ask:** My GOLD never appears, and the block looks right to me.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object DEER
> {
> number_of_objects 4
> group_placement_radius 3
> set_loose_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 19
> max_distance_to_players 22
> }
>
> create_object BOAR
> {
> number_of_objects 1
> set_loose_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 15
> max_distance_to_players 20
> }
>
> create_object BOAR
> {
> number_of_objects 1
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 15
> max_distance_to_players 20
> }
>
> create_object BOAR
> {
> number_of_groups 1
> number_of_objects 2
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 33
> max_distance_to_players 38
> }
>
> create_object GOLD
> {
> number_of_objects 7
> group_placement_radius 3
> set_tight_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 13
> max_distance_to_players 16
> min_distance_group_placement 8
> max_distance_to_other_zones 7
> }
>
> create_object GOLD
> {
> number_of_objects 4
> group_placement_radius 3
> set_tight_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 25
> max_distance_to_players 19
> min_distance_group_placement 9
> max_distance_to_other_zones 7
> }
>
> create_object GOLD
> {
> number_of_objects 4
> group_placement_radius 3
> set_tight_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 26
> max_distance_to_players 31
> min_distance_group_placement 9
> max_distance_to_other_zones 7
> }
>
> create_object STONE
> {
> number_of_objects 5
> group_placement_radius 3
> set_tight_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 14
> max_distance_to_players 19
> min_distance_group_placement 8
> max_distance_to_other_zones 7
> }
>
> create_object STONE
> {
> number_of_objects 4
> group_placement_radius 3
> set_tight_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 21
> max_distance_to_players 29
> min_distance_group_placement 9
> max_distance_to_other_zones 7
> }
>
> create_object FORAGE
> {
> number_of_objects 6
> group_placement_radius 3
> set_tight_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 10
> max_distance_to_players 12
> min_distance_group_placement 5
> max_distance_to_other_zones 3
> }
>
> create_object SHORE_FISH
> {
> number_of_objects 35
> set_scaling_to_map_size
> set_gaia_object_only
> temp_min_distance_group_placement 4
> min_distance_group_placement 3
> }
> ```

**Vitruvius:** `GOLD` must lie at least 25 tiles from the players and at most 19. No tile does both, so none is placed. The two numbers have changed places.

Mended:

```rms
create_object GOLD
{
number_of_objects 4
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 19
max_distance_to_players 25
min_distance_group_placement 9
max_distance_to_other_zones 7
}
```

The rest is in order.

---

### 73

> **They ask:** Check the braces and the spelling for me.
>
> ```rms
> <OBJECTS_GENERATION>
> /* more resources */
>
> create_object GOLD {
>   number_of_groups 1
>   number_of_objects 4
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   max_distance_to_players 40
>   set_circular_placement
>   avoid_actor_area 1030
>   min_distance_group_placement 4
>   max_distance_to_other_zones 2
>   avoid_forest_zone 2
>   temp_min_distance_group_placement 16
>   terrain_to_place_on DIRT3
>   place_on_specific_land_id 3478
> }
>
> create_object SHEEP {
>   number_of_groups 1
>   number_of_objects 2
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   max_distance_to_players 40
>   set_circular_placement
>   avoid_actor_area 1030
>   min_distance_group_placement 1
>   max_distance_to_other_zones 1
>   avoid_forest_zone 1
>   temp_min_distance_group_placement 16
>   place_on_specific_land_id 3478
> }
>
> create_object BLANKOBJECT {
>   second_object DLC_IBEX
>   number_of_objects 3
>   number_of_groups 3
>   group_placement_radius 3
>   set_loose_grouping
>   set_gaia_object_only
>   set_scaling_to_player_number
>   min_distance_group_placement 1
>   temp_min_distance_group_placement 10
>   terrain_to_place_on ICE
>   layer_to_place_on DLC_NEWSHALLOW
> }
>
> create_object DLC_IBEX {
>   number_of_groups 9320
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_group_placement 1
>   temp_min_distance_group_placement 8
>   terrain_to_place_on DLC_ROCK
> }
>
> create_object WOLF {
>   number_of_groups 2
>   number_of_objects 2
>   set_loose_grouping
>   set_gaia_object_only
>   max_distance_to_players 35
>   set_circular_placement
>   avoid_actor_area 1030
>   min_distance_group_placement 1
>   avoid_forest_zone 1
>   temp_min_distance_group_placement 19
>   terrain_to_place_on DIRT3
>   place_on_specific_land_id 3478
> }
> ```

**Vitruvius:** I find no fault in it: every one of the 5 blocks is closed, and every command is spelled rightly and stands where it belongs. So I change nothing. I will not invent a fault to please you.

---

### 74

> **They ask:** check this please
>
> ```rms
> <OBJECTS_GENERATION>
> create_object LOWLAND_DEER {
>   number_of_groups 2
>   set_scaling_to_map_size
>   number_of_objects 2
>   group_variance 1
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_group_placement 1
>   temp_min_distance_group_placement 15
>   terrain_to_place_on LOW_MAP_BASE_TERRAIN
> }
> create_object LOWLAND_BOAR {
>   number_of_groups 1
>   set_scaling_to_map_size
>   set_gaia_object_only
>   min_distance_group_placement 1
>   temp_min_distance_group_placement 20
>   terrain_to_place_on LOW_MAP_BASE_TERRAIN
> }
> if NOMAD_VERSION
> else
> create_object LOWLAND_PREDATOR {
>   number_of_groups 2
>   set_scaling_to_map_size
>   number_of_objects 1
>   group_variance 2
>   set_loose_grouping
>   set_gaia_object_only
>   temp_min_distance_group_placement 15
>   min_distance_group_placement 1
>   terrain_to_place_on LOW_MAP_BASE_TERRAIN
> }
> ```

**Vitruvius:** The `endif` that belongs to `if NOMAD_VERSION` is gone. Each `if` needs one, however many `elseif` stand between.

Here it is as it should be:

```rms
if NOMAD_VERSION
else
create_object LOWLAND_PREDATOR {
  number_of_groups 2
  set_scaling_to_map_size
  number_of_objects 1
  group_variance 2
  set_loose_grouping
  set_gaia_object_only
  temp_min_distance_group_placement 15
  min_distance_group_placement 1
  terrain_to_place_on LOW_MAP_BASE_TERRAIN
}
endif
```

Everything else may stay as it is. Generate the map and see. I take for granted that `LOWLAND_DEER`, `LOW_MAP_BASE_TERRAIN`, `LOWLAND_BOAR`, `LOWLAND_PREDATOR` are defined in a part you did not send.

---

### 75

> **They ask:** Only the wrong line and the right one, please.
>
> > *[Map of 3,377 characters, whole in the lesson itself.]*

**Vitruvius:** Wrong:

```rms
base_terrain                   DLC_JUNGLELEVES
```

Right:

```rms
base_terrain                   DLC_JUNGLELEAVES
```

There is no `DLC_JUNGLELEVES`. The name is `DLC_JUNGLELEAVES`. The game does not complain of a name it does not know, so you only see it on the map.

---

### 76

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object GOLD
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_scaling_to_map_size
>   min_distance_to_players 15
>   max_distance_to_players 16
>   set_circular_placement
>   resource_delta -700
> }
> create_object STONE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 17
>   max_distance_to_players 16
>   set_circular_placement
>   resource_delta -250
> }
> create_object REED_TREE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 17
>   max_distance_to_players 18
>   set_circulra_placement
>   resource_delta 50
> }
> create_object FORAGE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 18
>   max_distance_to_players 19
>   set_circular_placement
>   resource_delta -25
> }
> create_object GOLD
> {
>   land_percent 10
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 19
>   max_distance_to_players 20
>   set_circular_placement
>   resource_delta -700
> }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** For things that belong to nobody, such as GOLD, `set_place_for_every_player` works only together with `set_gaia_object_only`. That line is gone.

```rms
create_object GOLD
{
  number_of_objects 9320
  set_place_for_every_player
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 15
  max_distance_to_players 16
  set_circular_placement
  resource_delta -700
}
```

**2.** `STONE` must lie at least 17 tiles from the players and at most 16. No tile does both, so none is placed. The two numbers have changed places.

```rms
create_object STONE
{
  number_of_objects 9320
  set_place_for_every_player
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 16
  max_distance_to_players 17
  set_circular_placement
  resource_delta -250
}
```

**3.** In `create_object REED_TREE` the word `set_circulra_placement` is misspelt. It should be `set_circular_placement`. There is no error message for this, so the line simply does nothing.

```rms
create_object REED_TREE
{
  number_of_objects 9320
  set_place_for_every_player
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 17
  max_distance_to_players 18
  set_circular_placement
  resource_delta 50
}
```

**4.** In `create_object GOLD` stands `land_percent 10`, a word for `create_land` or `create_terrain`. `create_object` does not know it.

```rms
create_object GOLD
{
  number_of_objects 9320
  set_place_for_every_player
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 19
  max_distance_to_players 20
  set_circular_placement
  resource_delta -700
}
```

I found nothing else wrong in what you sent. I take for granted that `REED_TREE` is defined in a part you did not send.

---

### 77

> **They ask:** Sometimes this part is missing altogether.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object SHEEP {
>   number_of_objects 2
>   number_of_groups 2
>   set_gaia_object_only
>   set_place_for_every_player
>   start_random
>     percent_chance 10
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
>
> create_object GAZELLE {
>   start_random
>     percent_chance 50  number_of_objects 4
>     percent_chance 50  number_of_objects 3
>   end_random
>   number_of_groups 1
>   group_placement_radius 3
>   set_gaia_object_only
>   set_place_for_every_player
>   avoid_forest_zone 2
>   start_random
>     percent_chance 20
>       min_distance_to_players 14
>       max_distance_to_players  17
>     percent_chance 20
>       min_distance_to_players 18
>       max_distance_to_players 21
>     percent_chance 20
>       min_distance_to_players 21
>       max_distance_to_players 24
>     percent_chance 20
>       min_distance_to_players 24
>       max_distance_to_players 27
>     percent_chance 20
>       min_distance_to_players 27
>       max_distance_to_players 30
>   end_random
>   set_circular_placement
> }
>
> create_object BOAR {
>   number_of_groups 2
>   set_gaia_object_only
>   set_place_for_every_player
>   avoid_forest_zone 2
>   min_distance_to_players 16  /* further distances removed to make boar stealing harder and reduce unlucky map generations */
>   max_distance_to_players 19
>   set_circular_placement
> }
> ```

**Vitruvius:** The chances add up to only 90. In the rest of the games none of them is drawn. Together they should make 100, so I raised the first of them.

Mended:

```rms
create_object SHEEP {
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

The rest is in order.

---

### 78

> **They ask:** Please find the mistake.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object RELIC {
>   max_distance_to_other_zones 2
>   avoid_forest_zone 2
>   min_distance_to_players 30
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
>
> create_object DLC_VULTURE {
>   number_of_objects 6
>   set_scaling_to_map_size
> }
>
> create_object WOLF
> {
>   number_of_groups 6
>   set_loose_grouping
>   start_random
>     percent_chance 75  number_of_objects 1
>     percent_chance 25  number_of_objects 2
>   set_scaling_to_map_size
>   set_gaia_object_only
>   min_distance_group_placement 2
>   temp_min_distance_group_placement 16
>   min_distance_to_players 40
>   set_circular_placement
> }
>
> create_object FISH {
>   number_of_objects 7
>   set_scaling_to_map_size
>   set_gaia_object_only
> }
> ```

**Vitruvius:** `start_random` is opened and never closed: `end_random` is missing. Without it the lots do not end where you meant.

Here it is as it should be:

```rms
create_object WOLF
{
  number_of_groups 6
  set_loose_grouping
  start_random
    percent_chance 75  number_of_objects 1
    percent_chance 25  number_of_objects 2
  end_random
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 2
  temp_min_distance_group_placement 16
  min_distance_to_players 40
  set_circular_placement
}
```

Everything else may stay as it is. Generate the map and see.

---

### 79

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <PLAYER_SETUP>
>   grouped_by_team
>   ai_info_map_type GHOST_LAKE 0 0 0
>
> <LAND_GENERATION>
>
> base_terrain LAYER_E
>
> create_player_lands
> {
> if PH_FROZEN
>   terrain_type                     LAYER_C
> else
>   terrain_type                     LAYER_A
> endif
>   land_percent            8 // originally 6
>   base_size                          13 /* originally 12 */
>   circle_radius          46 0
>   border_fuzziness                   15
>   zone                               1
>   other_zone_avoidance_distance      14
>   clumping_factor                    15
> }
>
> create_land
> {
> if PH_FROZEN
>   terrain_type                     LAYER_A
> else
>   terrain_type                     LAYER_C
> endif
>   land_percent           100
>   base_size                          12
>   border_fuzziness                   15
>   zone                               2
>   other_zone_avoidance_distance      14
>   clumping_factor                    15
>   if TINY_MAP
>   bottom_border    18
>   top_border     18
>   left_border      18
>   right_border     18
>   elseif SMALL_MAP
>   bottom_border    17
>   top_border     17
>   left_border      17
>   right_border     17
>   elseif MEDIUM_MAP
>   bottom_border    16
>   top_border     16
>   left_border      16
>   right_border     16
>   else
>   bottom_border    14
>   top_border     14
>   left_border      14
>   right_border     14
>   endif
>
> if TINY_MAP
>   base_elevation 5
> else if SMALL_MAP
>   base_elevation 5
> else
>   base_elevation 7
> endif
> }
>
> /* ******************************************************
> <TERRAIN_GENERATION>
>
> #include_drs F_ColorCorrection.inc
>
> #define WMASK_VODA
> #include_drs F_WaterMasking.inc
>
>   create_terrain MELCINA
> {
>   base_terrain                   LAYER_E
>   spacing_to_other_terrain_types 1
>   land_percent                   100
>   number_of_clumps               1000
>   set_flat_terrain_only
> }
> height_limits 0 0
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** `//` begins no remark in a map script, though it does in many languages. The game reads these words as commands. Remarks stand between `/*` and `*/`.

```rms
/* originally 6 */
```

**2.** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

```rms
create_land
{
if PH_FROZEN
  terrain_type                     LAYER_A
else
  terrain_type                     LAYER_C
endif
  land_percent           100
  base_size                          12
  border_fuzziness                   15
  zone                               2
  other_zone_avoidance_distance      14
  clumping_factor                    15
  if TINY_MAP
  bottom_border    18
  top_border     18
  left_border      18
  right_border     18
  elseif SMALL_MAP
  bottom_border    17
  top_border     17
  left_border      17
  right_border     17
  elseif MEDIUM_MAP
  bottom_border    16
  top_border     16
  left_border      16
  right_border     16
  else
  bottom_border    14
  top_border     14
  left_border      14
  right_border     14
  endif

if TINY_MAP
  base_elevation 5
elseif SMALL_MAP
  base_elevation 5
else
  base_elevation 7
endif
}
```

**3.** This remark is never closed. To the game everything after `/*` is remark until its own `*/` comes, so the script after it is not read.

```rms
/* ****************************************************** */
```

**4.** `height_limits 0 0` stands below the `}` of `create_terrain MELCINA`, outside every block, and there it means nothing. It belongs inside.

```rms
create_terrain MELCINA
{
  base_terrain                   LAYER_E
  spacing_to_other_terrain_types 1
  land_percent                   100
  number_of_clumps               1000
  set_flat_terrain_only
  height_limits 0 0
}
```

I found nothing else wrong in what you sent.

---

### 80

> **They ask:** The name I defined is not known further down.
>
> > *[Map of 4,500 characters, whole in the lesson itself.]*

**Vitruvius:** `#const` takes no `=`. Only spaces stand between the name and its number.

Mended:

```rms
#const ROCK_KOTH 40
```

I have read it, not played it: generate it once and look. I take for granted that `ABGAL` is defined in a part you did not send.

---

### 81

> **They ask:** Everything after a certain point is missing on the map, though each block looks right.
>
> ```rms
> <OBJECTS_GENERATION>
> if AVIAN_SQUAD_ONE
> create_object HAWK
> {
> start_random
> percent_chance 50
>    number_of_objects 4
> percent_chance 50
>    number_of_objects 6
> end_random
>
> }
> create_object MACAW
> {
> start_random
> percent_chance 50
>    number_of_objects 4
> percent_chance 50
>    number_of_objects 6
> end_random
>
> }
> elseif AVIAN_SQUAD_TWO
> create_object HAWK
> {
> start_random
> percent_chance 50
>    number_of_objects 4
> percent_chance 50
>    number_of_objects 6
> end_random
>
> }
> elseif AVIAN_SQUAD_THREE
> create_object MACAW
> {
> start_random
> percent_chance 50
>    number_of_objects 4
> percent_chance 50
>    number_of_objects 6
> end_random
>
> }
> endif
>
>
> create_elevation        7
> {
> if DESERT_MAP
>   base_terrain                DIRT
> elseif ALPINE_MAP
>   base_terrain                GRASS2
> elseif FROZEN_MAP
>   base_terrain                SNOW
> else
>   base_terrain                GRASS
> endif
>
>   number_of_clumps     14
>   number_of_tiles     1200
>   set_scale_by_groups
>   set_scale_by_size
> }
>
> <CLIFF_GENERATION>
>
> min_number_of_cliffs 3
> max_number_of_cliffs 5
> min_length_of_cliff  4
> max_length_of_cliff  8
> cliff_curliness      10
> min_distance_cliffs  3
>
> /* ****************************************************** */
>
> #const ICY_SHORE 37
> #const ROAD_SNOWY 38
> ```

**Vitruvius:** `create_elevation 7` has no business in the section before it. Its own heading, `<ELEVATION_GENERATION>`, has been lost.

So it should stand:

```rms
<ELEVATION_GENERATION>

create_elevation        7
{
if DESERT_MAP
  base_terrain                DIRT
elseif ALPINE_MAP
  base_terrain                GRASS2
elseif FROZEN_MAP
  base_terrain                SNOW
else
  base_terrain                GRASS
endif

  number_of_clumps     14
  number_of_tiles     1200
  set_scale_by_groups
  set_scale_by_size
}
```

Everything else may stay as it is. Generate the map and see.

---

### 82

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <OBJECTS_GENERATION>
> /* BAA BAA */
>
> if TROPICAL_MAP
> create_object TURKEY
> {
>    number_of_objects
>    set_loose_grouping
>    set_gaia_object_only
>    set_place_for_every_player
>    min_distance_to_players    10
>    max_distance_to_players    12
> }
> create_object TURKEY
> {
>    number_of_objects 2
>    number_of_groups  2
>    set_loose_grouping
>    set_gaia_object_only
>    set_place_for_every_player
>    min_distance_to_players    14
>    max_distance_to_players    30
> }
> else
> create_object SHEEP
> {
>    number_of_objects 4
>    set_loose grouping
>    set_gaia_object_only
>    set_place_for_every_player
>    min_distance_to_players    10
>    max_distance_to_players    12
> }
> create_object SHEEP
> {
>    number_of_objects 2
>    number_of_groups 2
>    set_loose_grouping
>   set_tight_grouping
>    set_gaia_object_only
>    set_place_for_every_player
>    min_distance_to_players    14
>    max_distance_to_players    30
> }
> endif
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `number_of_objects` stands there without its number. It needs one. Which you had, I cannot see; I wrote 4, so change it if you meant another.

```rms
create_object TURKEY
{
   number_of_objects 4
   set_loose_grouping
   set_gaia_object_only
   set_place_for_every_player
   min_distance_to_players    10
   max_distance_to_players    12
}
```

**2.** `set_loose grouping` must be one word: `set_loose_grouping`. Cut in two, it is no command, and the setting is lost.

```rms
create_object SHEEP
{
   number_of_objects 4
   set_loose_grouping
   set_gaia_object_only
   set_place_for_every_player
   min_distance_to_players    10
   max_distance_to_players    12
}
```

**3.** `set_loose_grouping` and `set_tight_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_loose_grouping`, which stands first; if you want the other, change the word.

```rms
create_object SHEEP
{
   number_of_objects 2
   number_of_groups 2
   set_loose_grouping
   set_gaia_object_only
   set_place_for_every_player
   min_distance_to_players    14
   max_distance_to_players    30
}
```

I found nothing else wrong in what you sent.

---

### 83

> **They ask:** Is my random number written correctly?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object TRANSPORT_SHIP
> {
>   set_place_for_every_player
>   terrain_to_place_on MED_WATER
> }
> create_object MAP_REVEALER
> {
>   set_place_for_every_player
>   number_of_objects rnd(999, 1002)
>   set_scaling_to_map_size
>   temp_min_distance_group_placement 3
>   terrain_to_place_on MED_WATER
> }
> create_object GOLD
> {
>   number_of_objects 2
>   number_of_groups 100
>   set_tight_grouping
>   set_scaling_to_map_size
>   min_distance_group_placement 3
>   temp_min_distance_group_placement 15
>   terrain_to_place_on GRASS
> }
> create_object STONE
> {
>   number_of_objects 2
>   number_of_groups 100
>   set_tight_grouping
>   set_scaling_to_map_size
>   min_distance_group_placement 3
>   temp_min_distance_group_placement 15
>   terrain_to_place_on GRASS
> }
> create_object GOLD /* outer */
> {
>   number_of_objects 5
>   number_of_groups 8
>   set_tight_grouping
>   group_placement_radius 2
>   set_scaling_to_map_size
>   min_distance_group_placement 7
>   temp_min_distance_group_placement 20
>   max_distance_to_other_zones 7
>   terrain_to_place_on DIRT
> }
> create_object STONE /* outer */
> {
>   number_of_objects 4
>   number_of_groups 6
>   set_tight_grouping
>   group_placement_radius 2
>   set_scaling_to_map_size
>   min_distance_group_placement 7
>   temp_min_distance_group_placement 20
>   max_distance_to_other_zones 7
>   terrain_to_place_on DIRT
> }
> ```

**Vitruvius:** The game splits the script at every space, so `rnd(999, 1002)` falls in two. Write it in one piece: `rnd(999,1002)`.

The piece mended:

```rms
create_object MAP_REVEALER
{
  set_place_for_every_player
  number_of_objects rnd(999,1002)
  set_scaling_to_map_size
  temp_min_distance_group_placement 3
  terrain_to_place_on MED_WATER
}
```

I have read it, not played it: generate it once and look.

---

### 84

> **They ask:** Is anything wrong here?
>
> ```rms
> <OBJECTS_GENERATION>
> /* near forage */
> create_object DLC_ORANGEBUSH {
>   number_of_objects 6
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

**Vitruvius:** This piece is sound: every one of the 4 blocks is closed, and every command is spelled rightly and stands where it belongs. So I change nothing. I will not invent a fault to please you.

---

### 85

> **They ask:** Please find the mistake.
>
> ```rms
> <LAND_GENERATION>
> /* BONUS ISLAND */
>
> create_land
> {
>   terrain_type                     SNOW
>   land_percent                     1
>   border_fuzziness                 10
>   other_zone_avoidance_distance    7
>   land_id                          20
>   left_border                      5
>   right_border                     5
>   top_border                       5
>   bottom_border                    5
> }
> }
>
> /* NUISANCE ISLAND 1 */
>
> create_land
> {
>   terrain_type                     SNOW
>   land_percent                     1
>   border_fuzziness                 10
>   other_zone_avoidance_distance    7
>   land_id                          25
>   left_border                      5
>   right_border                     5
>   top_border                       5
>   bottom_border                    5
> }
> ```

**Vitruvius:** There is one `}` too many: the block of `create_land` is already closed when it comes.

The piece mended:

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

Nothing else here troubles me. Try it in the game.

---

### 86

> **They ask:** Do any of my settings contradict each other?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object FOODA /* primary sheep/turkeys */
> {
>      number_of_objects 4
>      set_loose_grouping
>      set_gaia_object_only
>      set_place_for_every_player
>      min_distance_to_players    10
>      max_distance_to_players    12
>       max_distance_to_other_zones 7
> }
> create_object FOODA /* secondary sheep/turkeys */
> {
>      number_of_objects 2
>   number_of_groups 2
>      set_loose_grouping
>      set_gaia_object_only
>      set_place_for_every_player
>      min_distance_to_players    14
>      max_distance_to_players    30
>       max_distance_to_other_zones 7
> }
> create_object FORAGE /* close */
> {
>   number_of_objects 6
>   set_tight_grouping
>   set_loose_grouping
>   group_placement_radius 4
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 12
>   max_distance_to_other_zones 7
> }
> ```

**Vitruvius:** `set_tight_grouping` and `set_loose_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_tight_grouping`, which stands first; if you want the other, change the word.

Put this in its place:

```rms
create_object FORAGE /* close */
{
  number_of_objects 6
  set_tight_grouping
  group_placement_radius 4
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 12
  max_distance_to_other_zones 7
}
```

The rest is in order. I take for granted that `FOODA` is defined in a part you did not send.

---

### 87

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <LAND_GENERATION>
> base_terrain LEAVES
> create_player_lands
> {
>   land_id 6
>     terrain_type LEAVES
>     number_of_tiles 0
>     left_border 5
>     right_border 5
>     top_border 5
>     bottom_border 5
>   base_size 10
>   circle_radius 40 0
> }
>
> <OBJECTS_GENERATION>
>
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
>
> const REED_TREE 1350
>
> create_object REED_TREE
> {
>   number_of_objects 9320
>   Set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 5
>   max_distance_to_players 6
>   set_circular_placement
>   resource_delta 50
> }
> create_object FORAGE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 6
>   max_distance_to_players 7
>   set_circular_placement
>   resource_delta -25
> }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** You gave the lands of the players a `land_id`. That cuts the tie between land and player, and `set_place_for_every_player` finds nobody. Take the line out.

```rms
create_player_lands
{
    terrain_type LEAVES
    number_of_tiles 0
    left_border 5
    right_border 5
    top_border 5
    bottom_border 5
  base_size 10
  circle_radius 40 0
}
```

**2.** `if REGICIDE` is opened and never closed: `endif` is missing. Without it the condition goes on, and where it is false the game skips far more than you meant.

```rms
if REGICIDE
create_object KING
{
  set_place_for_every_player
  max_distance_to_players 4
  set_circular_placement
  find_closest
}
endif
```

**3.** The `#` is missing. Without it `const` is no word of this language, and the name gets no number.

```rms
#const REED_TREE 1350
```

**4.** `Set_place_for_every_player` has capitals, and this language tells large letters from small ones. Commands are written small: `set_place_for_every_player`.

```rms
create_object REED_TREE
{
  number_of_objects 9320
  set_place_for_every_player
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 5
  max_distance_to_players 6
  set_circular_placement
  resource_delta 50
}
```

Everything else may stay as it is. Generate the map and see.

---

### 88

> **They ask:** Please find the mistake.
>
> ```rms
> /* ****************************************************** */
>
> <ELEVATION_GENERATION>
>
> create_elevation        7
> {
> if DESERT_MAP
>   base_terrain                DIRT
> elseif ALPINE_MAP
>   base_terrain                GRASS2
> elseif FROZEN_MAP
>   base_terrain                SNOW
> elseif ASIAN_MAP
>   base_terrain                GRASS2
> else
>   base_terrain                GRASS
>
>   number_of_clumps     14
>   number_of_tiles     2000
>   set_scale_by_groups
>   set_scale_by_size
> }
>
> <CLIFF_GENERATION>
>
> min_number_of_cliffs 5
> max_number_of_cliffs 8
> min_length_of_cliff  4
> max_length_of_cliff  10
> cliff_curliness      10
> min_distance_cliffs  3
>
> /* ****************************************************** */
> <CONNECTION_GENERATION>
> create_connect_all_players_land
> {
> if FROZEN_MAP
>   replace_terrain WATER         ICE
>   replace_terrain MED_WATER     ICE
>   replace_terrain DEEP_WATER    ICE
> else
>   replace_terrain WATER         SHALLOW
>   replace_terrain MED_WATER     SHALLOW
>   replace_terrain DEEP_WATER    SHALLOW
> endif
>
>   terrain_cost    WATER         7
>   terrain_cost    MED_WATER     9
>   terrain_cost    DEEP_WATER    15
>   terrain_cost    FOREST        7
>   terrain_cost    PINE_FOREST   7
>   terrain_cost    PALM_DESERT   7
>   terrain_cost    SNOW_FOREST   7
>   terrain_cost    JUNGLE        7
>   terrain_cost    SHALLOW       3
>   terrain_cost    DESERT        2
>   terrain_cost    DIRT          2
>   terrain_cost    DIRT2         2
>   terrain_cost    DIRT3         2
>   terrain_cost    DIRT_SNOW     2
>   terrain_cost    GRASS         2
>   terrain_cost    GRASS2        2
>   terrain_cost    GRASS3        2
>   terrain_cost    GRASS_SNOW    2
>   terrain_cost    SNOW          2
>   terrain_cost    BEACH         7
>   terrain_size    WATER         2       1
>   terrain_size    MED_WATER     2       1
>   terrain_size    DEEP_WATER    2       1
>   terrain_size    GRASS         0       0
>   terrain_size    GRASS2        0       0
>   terrain_size    GRASS3        0       0
>   terrain_size    GRASS_SNOW    0       0
>   terrain_size    SNOW          0       0
>   terrain_size    DIRT          0       0
>   terrain_size    DIRT2         0       0
>   terrain_size    DIRT3         0       0
>   terrain_size    DIRT_SNOW     0       0
>   terrain_size    SNOW_FOREST   0       0
>   terrain_size    FOREST        0       0
>   terrain_size    PINE_FOREST   0       0
>   terrain_size    PALM_DESERT   0       0
>   terrain_size    JUNGLE        0       0
>   terrain_size    DESERT        0       0
> }
> ```

**Vitruvius:** `if DESERT_MAP` is opened and never closed: `endif` is missing. Without it the condition goes on, and where it is false the game skips far more than you meant.

Here it is as it should be:

```rms
create_elevation        7
{
if DESERT_MAP
  base_terrain                DIRT
elseif ALPINE_MAP
  base_terrain                GRASS2
elseif FROZEN_MAP
  base_terrain                SNOW
elseif ASIAN_MAP
  base_terrain                GRASS2
else
  base_terrain                GRASS
endif

  number_of_clumps     14
  number_of_tiles     2000
  set_scale_by_groups
  set_scale_by_size
}
```

I found nothing else wrong in what you sent.

---

### 89

> **They ask:** Only the wrong line and the right one, please.
>
> ```rms
> <TERRAIN_GENERATION>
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
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain PLACEHOLDER_TERRAIN_A
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     beach_terrain BEACH_TERRAIN
>   }
> ```

**Vitruvius:** Wrong:

```rms
land_percent 1000
```

Right:

```rms
land_percent 100
```

`land_percent 1000` is more than the whole map. The value goes from 0 to 100. I suppose a zero slipped in, and wrote 100; look whether that is what you wanted.

---

### 90

> **They ask:** The first part works and the rest does not. Where is the break?
>
> ```rms
> <LAND_GENERATION>
> base_terrain WATER
>
> #define FROZEN_MAP
>
> create_player_lands
> {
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
>   right_border                     5
>   top_border                       5
>   bottom_border                    5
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

**Vitruvius:** `create_land` has no closing `}`. That one sign keeps the commands apart.

The piece mended:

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

Nothing else here troubles me. Try it in the game.

---

### 91

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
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
>   terrain_to_place_on LAVES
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
> // a couple more trees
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

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** There is no `LAVES`. The name is `LEAVES`. The game does not complain of a name it does not know, so you only see it on the map.

```rms
create_object DLC_DEADTREE {
  number_of_groups 250
  number_of_objects 2
  set_loose_grouping
  min_distance_group_placement 1
  set_gaia_object_only
  min_distance_to_players 9
  set_circular_placement
  terrain_to_place_on LEAVES
  set_scaling_to_map_size
}
```

**2.** `//` begins no remark in a map script, though it does in many languages. The game reads these words as commands. Remarks stand between `/*` and `*/`.

```rms
/* a couple more trees */
```

The rest of the piece is sound. The game has the last word.

---

### 92

> **They ask:** Are my chances right?
>
> ```rms
> <OBJECTS_GENERATION>
> start_random
> percent_chance 40 #define CAPTAINFINBAD
> percent_chance 50 #define CAPTAINFINOUCH
> end_random
>
> create_object DORADO
> {
> if CAPTAINFINBAD
>   number_of_objects 9
> elseif CAPTAINFINOUCH
>   number_of_objects 8
> endif
>
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>      min_distance_group_placement 4
> }
> create_object TUNA
> {
> if CAPTAINFINBAD
>   number_of_objects 9
> elseif CAPTAINFINOUCH
>   number_of_objects 8
> endif
>
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 4
>      min_distance_group_placement 4
> }
> create_object SNAPPER
> {
> if CAPTAINFINBAD
>   number_of_objects 9
> elseif CAPTAINFINOUCH
>   number_of_objects 8
> endif
>
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>      min_distance_group_placement 4
> }
> ```

**Vitruvius:** The chances add up to only 90. In the rest of the games none of them is drawn. Together they should make 100, so I raised the first of them.

The piece mended:

```rms
start_random
percent_chance 50 #define CAPTAINFINBAD
percent_chance 50 #define CAPTAINFINOUCH
end_random
```

The rest of the piece is sound. The game has the last word.

---

### 93

> **They ask:** I think there is a mistake in this part. Where?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain PINE_FOREST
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
>
> create_terrain SNOW_FOREST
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
>
> create_terrain ICE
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
>
> create_terrain MED_WATER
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

**Vitruvius:** Nothing is broken here: every one of the 4 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. Whether it plays well is another question, and that one the game must answer.

---

### 94

> **They ask:** The random part of my map is not random.
>
> > *[Map of 3,317 characters, whole in the lesson itself.]*

**Vitruvius:** `start random` must be one word: `start_random`. Cut in two, no lot begins here.

Mended:

```rms
create_object SHEEP
{
  number_of_objects 2
  number_of_groups 2
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  start_random
    percent_chance 20
      min_distance_to_players 14
      avoid_actor_area 6013
    percent_chance 20
      min_distance_to_players 16
      avoid_actor_area 6015
    percent_chance 20
      min_distance_to_players 18
      avoid_actor_area 6017
    percent_chance 20
      min_distance_to_players 21
      avoid_actor_area 6020
    percent_chance 20
      min_distance_to_players 24
      avoid_actor_area 6023
  end_random
  find_closest
  avoid_forest_zone 2
  avoid_cliff_zone 3
  max_distance_to_other_zones 2
  if EMPIRE_WARS
    avoid_actor_area 12
    avoid_actor_area 14
  endif
  min_distance_group_placement 2
}
```

Nothing else here troubles me. Try it in the game.

---

### 95

> **They ask:** Short answer: which line, and what should it be?
>
> > *[Map of 3,216 characters, whole in the lesson itself.]*

**Vitruvius:** Wrong:

```rms
/* terrain mixing*/
```

Right:

```rms
/* terrain mixing */
```

`*/` sticks to the word before it, so the game does not see where the remark ends, and goes on treating the script as remark.

---

### 96

> **They ask:** There are several mistakes in here. Find them all.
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
> /* PLAYER FOREST */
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
>   number_of_tiles 400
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

**Vitruvius:** Three things are wrong, from top to bottom.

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

**2.** You give the size of `create_terrain DIRT` twice, once in percent and once in tiles. Only one of them may stand there.

```rms
create_terrain DIRT
{
base_terrain DLC_SAVANNAH
land_percent 100
number_of_clumps 1
}
```

**3.** A `}` has been lost at the end of `create_terrain DLC_ACACIAFOREST`. Every `{` needs its partner, and here the next command begins while the block is still open.

```rms
create_terrain DLC_ACACIAFOREST
{
base_terrain ROAD
number_of_tiles 180
number_of_clumps 3
spacing_to_other_terrain_types 2
set_avoid_player_start_areas
}
```

I have read it, not played it: generate it once and look. I take for granted that `DLC_BAOBABFOREST` is defined in a part you did not send.

---

### 97

> **They ask:** This is out of a real map, and I spoiled it. Find out how.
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
> else if SMALL_MAP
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

**Vitruvius:** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

Here it is as it should be:

```rms
create_terrain LEAVES
{
base_terrain SNOW
if GIGANTIC_MAP
number_of_tiles rnd(50,200)
number_of_clumps rnd(10,30)
elseif HUGE_MAP
number_of_tiles rnd(50,200)
number_of_clumps rnd(10,30)
elseif LARGE_MAP
number_of_tiles rnd(40,180)
number_of_clumps rnd(8,25)
elseif MEDIUM_MAP
number_of_tiles rnd(33,150)
number_of_clumps rnd(6,20)
elseif SMALL_MAP
number_of_tiles rnd(22,100)
number_of_clumps rnd(5,15)
elseif TINY_MAP
number_of_tiles rnd(18,80)
number_of_clumps rnd(4,12)
endif
height_limits 5 7
set_flat_terrain_only
terrain_mask 1
clumping_factor rnd(12,25)
}
```

I have read it, not played it: generate it once and look. I take for granted that `MAINLAND` is defined in a part you did not send.

---

### 98

> **They ask:** The word is spelled right, I checked it, and still it does nothing.
>
> ```rms
> <LAND_GENERATION>
> create_player_lands
> {
> if ASIAN_MAP
>   terrain_type                     GRASS
> elseif ALPINE_MAP
>   terrain_type                     GRASS
> else
>   terrain_type                     GRASS3
> endif
> land_percent                     20
> base_size                        12
> left_border                      3
> right_border                     3
> top_border                       3
> bottom_border                    3
> border_fuzziness                 1
> other_zone_avoidance_distance    30
> }
>
> /* ****************************************************** */
> <TERRAIN_GENERATION>
>
> /* PRIMARY FOREST */
>
> if ASIAN_MAP
>   create_terrain BAMBOO
> {
>   base_terrain                   GRASS2
>   spacing_to_other_terrain_types 5
>   Land_Percent                   1
>   number_of_clumps               3
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> elseif ALPINE_MAP
> create_terrain PINE_FOREST
> {
>   base_terrain                   GRASS2
>   spacing_to_other_terrain_types 5
>   land_percent                   1
>   number_of_clumps               3
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> else
> create_terrain FOREST
> {
>   base_terrain                   GRASS
>   spacing_to_other_terrain_types 5
>   land_percent                   1
>   number_of_clumps               3
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> endif
> ```

**Vitruvius:** `Land_Percent` has capitals, and this language tells large letters from small ones. Commands are written small: `land_percent`.

Mended:

```rms
create_terrain BAMBOO
{
  base_terrain                   GRASS2
  spacing_to_other_terrain_types 5
  land_percent                   1
  number_of_clumps               3
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

Everything else may stay as it is. Generate the map and see.

---

### 99

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> <OBJECTS_GENERATION>
> #const LURABLE_A 1139
> #const LURABLE_B 1139
>
> #define GNR_GIVELURES
> #define GNR_GROUPEDLURES_TWO
>
> #const LAYER_D 12
>
> #define GNR_LURETERRAIN_LAYERD
> #define GNR_LUREDIST_OPENDIST
>
> #const BIRDS_A 96
> #define GNR_ABIRDS_ONLY
>
> #const MELKARYBA 1141
> #define GNR_SMALLFISHONLY
>
> #define GNR_FARLURABLES_20PLACED
> #define GNR_FARLURE_LAYERC
> #const LAYER_C = 60
> #define GNR_FARLUREOVER_90PLACED
>
> #define GNR_STARTINGGOLD
> #define GNR_STARTGOLD4M
> #define GNR_STARTG_PLACELAYERD
> #define GNR_STARTG_OPENDISTANCE
>
> #define GNR_GIVERELICS
> #define GNR_RELICMODERN_MEDIUM
>
> #const STRAGGLER 1146
> #define GNR_HOMESTRAGGLE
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
>   set_loose_grouping
>   set_gaia_object_only
>   temp_min_distance_group_placement 34
>   min_distance_to_players 28
>   max_distance_to_other_zones 1
> terrain_to_place_on DLC_JUNGLEGRASS
> }
>
> create_object GOLD
> {
>   number_of_groups 180
>   number_of_objects 4
>   group_placement_radius
>   set_tight_grouping
>   set_gaia_object_only
>   temp_min_distance_group_placement 29
>   max_distance_to_other_zones 1
>   min_distance_to_players 28
> terrain_to_place_on DLC_JUNGLELEAVES
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `#const` takes no `=`. Only spaces stand between the name and its number.

```rms
#const LAYER_C 60
```

**2.** `set_tight_grouping` and `set_loose_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_tight_grouping`, which stands first; if you want the other, change the word.

```rms
create_object GOLD
{
  number_of_groups 180
  number_of_objects 4
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  temp_min_distance_group_placement 34
  min_distance_to_players 28
  max_distance_to_other_zones 1
terrain_to_place_on DLC_JUNGLEGRASS
}
```

**3.** The value after `group_placement_radius` is missing. A word that waits for a number may not stand alone. The number itself is lost, so 2 is my choice and not my knowledge.

```rms
create_object GOLD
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

The rest of the piece is sound. The game has the last word.

---

[Next page](wounds_v1_04.md)
