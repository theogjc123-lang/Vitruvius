# Bug and cure: real maps, broken and mended, page 2 of 34

### 45

> **They ask:** Please find the mistake.
>
> ```rms
> /* ****************************************************** */
> <TERRAIN_GENERATION>
> create_terrain PINE_FOREST
> {
>   land_percent 9
>   number_of_clumps 7
>   clumping_factor 25
>   spacing_to_other_terrain_types 5
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> /* PATCHES */
> create_terrain DIRT3
> {
>   base_terrain GRASS
>   number_of_clumps
>   spacing_to_other_terrain_types 0
>   land_percent 3
>   set_scale_by_groups
> }
>
> create_terrain GRASS3
> {
>   base_terrain GRASS
>   number_of_clumps 8
>   spacing_to_other_terrain_types 0
>   land_percent 8
>   set_scale_by_groups
> }
> ```

**Vitruvius:** `number_of_clumps` stands there without its number. It needs one. Which you had, I cannot see; I wrote 5, so change it if you meant another.

So it should stand:

```rms
create_terrain DIRT3
{
  base_terrain GRASS
  number_of_clumps 5
  spacing_to_other_terrain_types 0
  land_percent 3
  set_scale_by_groups
}
```

Everything else may stay as it is. Generate the map and see.

---

### 46

> **They ask:** The lots do not fall as I expect.
>
> ```rms
> <OBJECTS_GENERATION>
> start_random
> percent_chance 50 #define JUSTONE
> percent_chance 30 #define JUSTTWO
> percent_chance 20 #define JUSTTHREE
> end_random
>  #define HOVINKO
> start_random
> percent_chance 23 #define AVIAN_SQUAD_ONE
> percent_chance 33 #define AVIAN_SQUAD_TWO
> percent_chance 33 #define AVIAN_SQUAD_THREE
> percent_chance 1 #define AVIAN_SQUAD_FOUR
> end_random
>
> #const STORMY_DOG 862
> if AVIAN_SQUAD_ONE
> create_object HAWK
> {
>    number_of_objects 3
> }
> create_object MACAW
> {
>    number_of_objects 3
> }
> elseif AVIAN_SQUAD_TWO
> create_object HAWK
> {
>    number_of_objects 3
> }
> elseif AVIAN_SQUAD_THREE
> create_object MACAW
> {
>    number_of_objects 3
> }
> elseif AVIAN_SQUAD_FOUR
> create_object STORMY_DOG
> {
>    number_of_objects 1
> }
> endif
>
> create_object DORADO
> {
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>      min_distance_group_placement 4
> }
> ```

**Vitruvius:** The chances add up to only 90. In the rest of the games none of them is drawn. Together they should make 100, so I raised the first of them.

Mended:

```rms
start_random
percent_chance 33 #define AVIAN_SQUAD_ONE
percent_chance 33 #define AVIAN_SQUAD_TWO
percent_chance 33 #define AVIAN_SQUAD_THREE
percent_chance 1 #define AVIAN_SQUAD_FOUR
end_random
```

The rest is in order.

---

### 47

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <OBJECTS_GENERATION>
> if EMPIRE_WARS
> else
> /* goats to find */
> create_object DLC_GOAT {
>   set_gaia_object_only
>   number_of_objects 2
>   number_of_groups 2
>   set_loose_grouping
>   set_place_for_every_player
>   min_distance_to_players 14
>   find_closest
>   avoid_actor_area 6015
>   min_distance_group_placement 1
> }
>
> /* ibex to hunt
> create_object DLC_IBEX {
>   set_gaia_object_only
>   number_of_objects 3
>   number_of_groups 3
>   set_loose_grouping
>   set_place_for_every_player
>   min_distance_to_players 23
>   find_closest
>   avoid_actor_area 6023
>   min_distance_group_placement 5
>   temp_min_distance_group_placement 18
> }
> }
> endif
>
> /* scattered wood */
> create_object REED_TREE {
>   clumping_factor 20
>   number_of_objects 2
>   group_placement_radius 1
>   number_of_groups 9320
>   set_scaling_to_map_size
>   terrain_to_place_on DLC_SAVANNAH
>   temp_min_distance_group_placement 25
>   resource_delta 99950
>   second_object BLOCKER
>   actor_area 999
>   actor_area_radius 0
>   min_distance_to_players 26
>   set_circular_placement
> }
>
> create_object CRATER {
>   number_of_objects 9320
>   set_scaling_to_map_size
>     set_gaia_object_only
>     actor_area_to_place_in 999
>     second_object LUMBER
>   actor_area 606
>   actor_area_radius 6
> }
>
> /* bandit camps */
> create_object RELIC {
>   number_of_objects 8
>   terrain_to_place_on DIRT
>   layer_to_place_on DLC_CRACKED
>   temp_min_distance_group_placement 60
>   actor_area 6666
>   Actor_area_radius 5
>   avoid_actor_area 12
>   avoid_actor_area 13
>   avoid_actor_area 14
>   avoid_actor_area 61
>   avoid_actor_area 606
>   min_distance_group_placement 1
>   second_object DLC_GALLOW
> }
> create_object TENT_A {
>   number_of_objects 8
>   set_gaia_object_only
>   set_gaia_unconvertible
>   actor_area_to_place_in 6666
>   temp_min_distance_group_placement 30
>   min_distance_group_placement 1
>   actor_area 6667
>   actor_area_radius 8
>   avoid_actor_area 606
> }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** This remark is never closed. To the game everything after `/*` is remark until its own `*/` comes, so the script after it is not read.

```rms
/* ibex to hunt */
```

**2.** Count the braces at `create_object DLC_IBEX`: one is opened and two are closed.

```rms
create_object DLC_IBEX {
  set_gaia_object_only
  number_of_objects 3
  number_of_groups 3
  set_loose_grouping
  set_place_for_every_player
  min_distance_to_players 23
  find_closest
  avoid_actor_area 6023
  min_distance_group_placement 5
  temp_min_distance_group_placement 18
}
```

**3.** `clumping_factor 20` has no meaning inside `create_object`. It belongs in `create_land` or `create_terrain`. Here the game passes over it, so I took it out.

```rms
create_object REED_TREE {
  number_of_objects 2
  group_placement_radius 1
  number_of_groups 9320
  set_scaling_to_map_size
  terrain_to_place_on DLC_SAVANNAH
  temp_min_distance_group_placement 25
  resource_delta 99950
  second_object BLOCKER
  actor_area 999
  actor_area_radius 0
  min_distance_to_players 26
  set_circular_placement
}
```

**4.** `Actor_area_radius` has capitals, and this language tells large letters from small ones. Commands are written small: `actor_area_radius`.

```rms
create_object RELIC {
  number_of_objects 8
  terrain_to_place_on DIRT
  layer_to_place_on DLC_CRACKED
  temp_min_distance_group_placement 60
  actor_area 6666
  actor_area_radius 5
  avoid_actor_area 12
  avoid_actor_area 13
  avoid_actor_area 14
  avoid_actor_area 61
  avoid_actor_area 606
  min_distance_group_placement 1
  second_object DLC_GALLOW
}
```

The rest is in order. I take for granted that `REED_TREE`, `BLOCKER`, `LUMBER`, `TENT_A` are defined in a part you did not send.

---

### 48

> **They ask:** check this please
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
>       bottom_border 32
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
>     else if SMALL_MAP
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

**Vitruvius:** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

Put this in its place:

```rms
create_land
{
  terrain_type MIDDLE_TERRAIN
  land_percent 100
  base_size 9

  if TINY_MAP
    top_border 32
    left_border 32
    right_border 32
    bottom_border 32
    land_position 50 38
  elseif SMALL_MAP
    top_border 31
    left_border 31
    right_border 31
    bottom_border 31
    land_position 50 38
  elseif MEDIUM_MAP
    top_border 29
    left_border 29
    right_border 29
    bottom_border 29
    land_position 50 37
  elseif LARGE_MAP
    top_border 27
    left_border 27
    right_border 27
    bottom_border 27
    land_position 50 36
  elseif HUGE_MAP
    top_border 25
    left_border 25
    right_border 25
    bottom_border 25
    land_position 50 35
  elseif GIGANTIC_MAP
    top_border 24
    left_border 24
    right_border 24
    bottom_border 24
    land_position 50 34
  elseif LUDIKRIS_MAP
    top_border 18
    left_border 18
    right_border 18
    bottom_border 18
    land_position 50 30
  endif

  top_border 32
  left_border 32
  right_border 32
  bottom_border 32
  land_position 50 38
}
```

I have read it, not played it: generate it once and look. I take for granted that `MIDDLE_TERRAIN` is defined in a part you did not send.

---

### 49

> **They ask:** Only the wrong line and the right one, please.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain PLACEHOLDER_TERRAIN
>   {
>     base_terrain MIDDLE_TERRAIN
>     land_percent 1000
>     number_of_clumps 512
>     spacing_to_other_terrain_types 2
>   }
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain MIDDLE_TERRAIN
>     land_percent 4
>     number_of_clumps 80
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain MIDDLE_TERRAIN
>   {
>     base_terrain PLACEHOLDER_TERRAIN
>     land_percent 100
>     number_of_clumps 512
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

A percentage cannot pass 100, and here it does. I took the zeros away, which leaves 100. If you meant another share, write that.

---

### 50

> **They ask:** I set the size in two ways, to be sure. Is that good?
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
>    create_terrain DLC_DRYGRASS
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
>   number_of_tiles 900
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

**Vitruvius:** You give the size of `create_terrain LAYER_E` twice, once in percent and once in tiles. Only one of them may stand there.

Here it is as it should be:

```rms
create_terrain LAYER_E
{
  base_terrain                   LAYER_C
  number_of_clumps               1000
  land_percent                   100
  terrain_mask 1
}
```

Everything else may stay as it is. Generate the map and see. I take for granted that `ATACAMALEAVES` is defined in a part you did not send.

---

### 51

> **They ask:** There are several mistakes in here. Find them all.
>
> > *[Map of 3,150 characters, whole in the lesson itself.]*

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `/*` sticks to the word behind it. The game splits the script at spaces, so it does not see the mark, and reads your remark as commands.

```rms
/* MAP INDEPENDENT STARTS HERE !!!!!!!!!!!!!!!!!!!!!!!!!! */
```

**2.** `start_random` is opened and never closed: `end_random` is missing. Without it the lots do not end where you meant.

```rms
create_terrain MED_WATER
{
base_terrain WATER
start_random
percent_chance 50
    number_of_clumps               12
percent_chance 50
    number_of_clumps               15
end_random

start_random
percent_chance 33
    spacing_to_other_terrain_types 1
percent_chance 33
    spacing_to_other_terrain_types 2
percent_chance 34
    spacing_to_other_terrain_types 3
end_random

start_random
percent_chance 50
    land_percent                   20
percent_chance 50
    land_percent                   30
end_random

}
```

I found nothing else wrong in what you sent.

---

### 52

> **They ask:** I want 5 to 8 of these by lot, and it does not work.
>
> ```rms
> <OBJECTS_GENERATION>
> if EW_DARK
> else
> /* near sheep */
> create_object DLC_PIG {
>   number_of_objects 4
>   set_loose_grouping
>   set_place_for_every_player
>   min_distance_to_players 4
>   set_circular_placement
>   find_closest
> }
> endif
>
> start_random
>   percent_chance 50 #define FRONT_FORAGE
>   percent_chance 50 #define FRONT_GOLD
> end_random
>
> /* near forage */
> create_object FORAGE {
>   number_of_objects rnd(5, 8)
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 13
>   set_circular_placement
>   min_distance_group_placement 4
>   avoid_forest_zone 3
>   actor_area 11
>   actor_area_radius 11
>   if FRONT_FORAGE  find_closest_to_map_center
>   else avoid_actor_area 7016
>   endif
> }
> ```

**Vitruvius:** The game splits the script at every space, so `rnd(5, 8)` falls in two. Write it in one piece: `rnd(5,8)`.

So it should stand:

```rms
create_object FORAGE {
  number_of_objects rnd(5,8)
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 13
  set_circular_placement
  min_distance_group_placement 4
  avoid_forest_zone 3
  actor_area 11
  actor_area_radius 11
  if FRONT_FORAGE  find_closest_to_map_center
  else avoid_actor_area 7016
  endif
}
```

I have read it, not played it: generate it once and look.

---

### 53

> **They ask:** Please check this before I share the map.
>
> ```rms
> <TERRAIN_GENERATION>
> if ASIAN_MAP
>    create_terrain GRASS3
> {
>   base_terrain                   GRASS2
>   number_of_clumps               8
>   spacing_to_other_terrain_types 0
>   land_percent                   4
>   set_scale_by_size
> }
> elseif ALPINE_MAP
> create_terrain GRASS3
> {
>   base_terrain                   GRASS2
>   number_of_clumps               8
>   spacing_to_other_terrain_types 0
>   land_percent                   6
>   set_scale_by_size
> }
> else
> create_terrain DIRT
> {
>   base_terrain                   GRASS
>   number_of_clumps               8
>   spacing_to_other_terrain_types 0
>   land_percent                   9
>   set_scale_by_size
> }
> endif
>
> if ASIAN_MAP
> create_terrain BAMBOO
> {
> base_terrain                   GRASS3
>
>   spacing_to_other_terrain_types 3
>   land_percent                   1
>   number_of_clumps               3
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> elseif ALPINE_MAP
> create_terrain FOREST
> {
> base_terrain                   GRASS3
>
>   spacing_to_other_terrain_types 3
>   land_percent                   1
>   number_of_clumps               3
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> else
> create_terrain PALM_DESERT
> {
>   base_terrain                   DIRT
>   spacing_to_other_terrain_types 3
>   land_percent                   1
>   number_of_clumps               3
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> endif
>
> if ASIAN_MAP
>    create_terrain DIRT3
> {
>   base_terrain                   GRASS2
>   number_of_clumps               24
>   spacing_to_other_terrain_types 0
>   land_percent                   2
>   set_scale_by_size
> }
> elseif ALPINE_MAP
> create_terrain DIRT3
> {
>   base_terrain                   GRASS2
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

**Vitruvius:** Nothing is broken here: every one of the 9 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. Whether it plays well is another question, and that one the game must answer.

---

### 54

> **They ask:** Can you mend this?
>
> ```rms
> <OBJECTS_GENERATION>
> /* back gold */
> create_object GOLD {
>   number_of_objects 2
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   avoid_actor_area 1012
>   find_closest
>   min_distance_group_placement 3
>   avoid_forest_zone 2
>   actor_area 21
>   actor_area_radius 9
>   terrain_to_place_on DIRT3
> }
> /* front gold */
> create_object GOLD {
>   number_of_objects 2
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   avoid_actor_area 1012
>   min_distance_group_placement 3
>   avoid_forest_zone 2
>   actor_area 22
>   actor_area_radius 7
>   avoid_actor_area 20
>   terrain_to_place_on DLC_DESERTGRAVEL
>   find_closest
> }
> /* back stone */
> create_object STONE {
>   number_of_objects 5
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   avoid_actor_area 1015
>   min_distance_to_players 14
>   max_distance_to_players 6
>   min_distance_group_placement 3
>   avoid_forest_zone 2
>   actor_area 23
>   actor_area_radius 8
>   terrain_to_place_on DIRT3
>   avoid_actor_area 21
> }
> /* this stone can be anywhere */
> create_object STONE {
>   number_of_objects 4
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   avoid_actor_area 1012
>   min_distance_to_players 6
>   max_distance_to_players 19
>   min_distance_group_placement 3
>   avoid_forest_zone 2
>   actor_area 25
>   actor_area_radius 7
>   avoid_actor_area 20
>   avoid_actor_area 21
>   avoid_actor_area 22
>   avoid_actor_area 23
> }
>
> /* far gold in the center */
> create_object GOLD {
>   set_gaia_object_only
>   set_place_for_every_player
>   number_of_objects 3
>   number_of_groups 2
>   set_tight_grouping
>   avoid_actor_area 1030
>   temp_min_distance_group_placement 8
>   terrain_to_place_on DLC_CRACKED
>   find_closest
>   ignore_terrain_restrictions
> }
>
> /* far stone */
> create_object ONGRID_PLACEHOLDER_2 {
>   set_gaia_object_only
>   set_place_for_every_player
>   number_of_objects 2
>   avoid_actor_area 1036
>   temp_min_distance_group_placement 10
>   terrain_to_place_on DLC_DESERTGRAVEL
>   find_closest
>   actor_area 10
>   avoid_forest_zone 2
> }
> create_object STONE {
>   set_gaia_object_only
>   set_place_for_every_player
>   number_of_objects 3
>   set_tight_grouping
>   actor_area_to_place_in 10
> }
> ```

**Vitruvius:** `STONE` must lie at least 14 tiles from the players and at most 6. No tile does both, so none is placed. The two numbers have changed places.

Here it is as it should be:

```rms
create_object STONE {
  number_of_objects 5
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  avoid_actor_area 1015
  min_distance_to_players 6
  max_distance_to_players 14
  min_distance_group_placement 3
  avoid_forest_zone 2
  actor_area 23
  actor_area_radius 8
  terrain_to_place_on DIRT3
  avoid_actor_area 21
}
```

The rest is in order. I take for granted that `ONGRID_PLACEHOLDER_2` is defined in a part you did not send.

---

### 55

> **They ask:** Just show me the faulty line and its cure.
>
> ```rms
> <TERRAIN_GENERATION>
>    create_terrain LAYER_B
> {
>   base_terrain                   ROAD
>   number_of_clumps               1000
>   land_percent                   100
> }
>
>    create_terrain LAYER_C
> {
>   base_terrain                   LAYER_A
>   number_of_clumps               24
>   spacing_to_other_terrain_types 0
>   land_percent                   rnd(6,9)
>   set_scale_by_size
> terrain_mask 1
> }
>
> /* COLOR CORRECTION CHUNK */
>
> if PH_DESERT
>   color_correction  CC_DESERT
> else if PH_AFRICAN
>   color_correction  CC_DESERT
> elseif PH_TROPHICALSOUTH
>   color_correction  CC_JUNGLE
> elseif PH_TROPHICALEAST
>   color_correction  CC_JUNGLE
> elseif PH_AUTUMN
>   color_correction  CC_AUTUMN
> elseif PH_FROZEN
>   color_correction  CC_WINTER
> else
> endif
>
> <OBJECTS_GENERATION>
>
> #define GNR_NORMALTC
> #define GNR_STARTVILLS
> #define GNR_CLASSICSCOUT
>
> #define GNR_REGICIDE_SPECIALTOWER /* only tower + king */
>
> #define GNR_RESCLOSE
> #define GNR_EMP_W_LIMITED
>
> #define GNR_6KER
>
> #define GNR_GIVEHERD_A
> #define GNR_GIVEHERD_B
>
> #define GNR_HERD4CLASSIC_A
> #define GNR_HERD22CLASSIC_B
>
> #define GNR_GIVEHUNT
> #define GNR_HUNT4MODERN
>
> #define GNR_GIVELURES
> #define GNR_CLASSICLURES_THREE
>
> #define GNR_STARTINGGOLD
> #define GNR_STARTINGSTONE
> #define GNR_STARTGOLD4M
> #define GNR_STARTSTONE3M
>
> #define GNR_STARTGS_5WBLOCK
>
> #define GNR_FARGMODERN_GIVE
> ```

**Vitruvius:** Wrong:

```rms
else if PH_AFRICAN
```

Right:

```rms
elseif PH_AFRICAN
```

`else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

---

### 56

> **They ask:** Give me a full list of what is broken, and the cure for each.
>
> ```rms
> <TERRAIN_GENERATION>
> if DESERT_MAP
>   create_terrain PALM_DESERT
> {
>   base_terrain                   DIRT
>   spacing_to_other_terrain_types 5
>   land_percent                   9
>   number_of_clumps               10
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> elseif ALPINE_MAP
> create_terrain PINE_FOREST
> {
>   base_terrain                   GRSS2
>   spacing_to_other_terrain_types 5
>   land_percent                   9
>   number_of_clumps               10
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> elseif FROZEN_MAP
> create_terrain SNOW_FOREST
> {
>   base_terrain                   SNOW
>   spacing_to_other_terrain_types 5
>   land_percent                   9
>   number_of_clumps               10
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> elseif ASIAN_MAP
> create_terrain PINE_FOREST
> {
>   base_terrain                   GRASS2
>   spacing_to_other_terrain_types 5
>   land_percent                   9
>   number_of_clumps               10
>   set_avoid_player_start_areas
> }
> set_scale_by_groups
> elseif TROPICAL_MAP
> create_terrain JUNGLE
> {
>   base_terrain                   GRASS
>   spacing_to_other_terrain_types 5
>   land_percent                   9
>   number_of_clumps               10
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> else
> create_terrain FOREST
> {
>   base_terrain                   GRASS
>   spacing_to_other_terrain_types 5
>   land_percent                   9
>   number_of_clumps               10
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> endif
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** There is no `GRSS2`. The name is `GRASS2`. The game does not complain of a name it does not know, so you only see it on the map.

```rms
create_terrain PINE_FOREST
{
  base_terrain                   GRASS2
  spacing_to_other_terrain_types 5
  land_percent                   9
  number_of_clumps               10
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

**2.** The block of `create_terrain PINE_FOREST` is closed one line too early, and `set_scale_by_groups` is left outside. A setting counts only between the braces.

```rms
create_terrain PINE_FOREST
{
  base_terrain                   GRASS2
  spacing_to_other_terrain_types 5
  land_percent                   9
  number_of_clumps               10
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

I found nothing else wrong in what you sent.

---

### 57

> **They ask:** Since my last change everyone starts with nothing.
>
> ```rms
> <PLAYER_SETUP>
> nomad_resources
>
> <LAND_GENERATION>
> base_terrain WATER
>
> create_player_lands
> {
>   land_id 7
> terrain_type DIRT3
> land_percent 100
> top_border 40
> bottom_border 40
> left_border 40
> right_border 40
> clumping_factor 15
> base_size 2
> set_zone_randomly
> }
>
> create_land
> {
> terrain_type DIRT
> land_percent 1
> land_position 15 50
> clumping_factor 15
> }
>
> create_land
> {
> terrain_type DIRT
> land_percent 1
> land_position 85 50
> clumping_factor 15
> }
>
> create_land
> {
> terrain_type DIRT
> land_percent 1
> land_position 50 15
> clumping_factor 15
> }
>
> create_land
> {
> terrain_type DIRT
> land_percent 1
> land_position 50 85
> clumping_factor 15
> }
>
> create_land
> {
> terrain_type DIRT
> land_percent 1
> land_position 1 1
> clumping_factor 15
> }
>
> create_land
> {
> terrain_type DIRT
> land_percent 1
> land_position 1 99
> clumping_factor 15
> }
>
> create_land
> {
> terrain_type DIRT
> land_percent 1
> land_position 99 1
> clumping_factor 15
> }
>
> create_land
> {
> terrain_type DIRT
> land_percent 1
> land_position 99 99
> clumping_factor 15
> }
>
> <TERRAIN_GENERATION>
>
> create_terrain GRASS2
> {
> base_terrain DIRT
> land_percent 100
> number_of_clumps 999
> }
>
> create_terrain GRASS2
> {
> base_terrain WATER
> land_percent 100
> number_of_clumps 999
> spacing_to_other_terrain_types 10
> }
>
> create_terrain DEEP_WATER
> {
> base_terrain WATER
> land_percent 100
> number_of_clumps 999
> }
> ```

**Vitruvius:** You gave the lands of the players a `land_id`. That cuts the tie between land and player, and `set_place_for_every_player` finds nobody. Take the line out.

The piece mended:

```rms
create_player_lands
{
terrain_type DIRT3
land_percent 100
top_border 40
bottom_border 40
left_border 40
right_border 40
clumping_factor 15
base_size 2
set_zone_randomly
}
```

Everything else may stay as it is. Generate the map and see.

---

### 58

> **They ask:** One line here does nothing. Which?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain WOODIES
> {
>   base_terrain                   WOODIES_B
>   land_percent                   6
>   number_of_clumps               140
>   terrain_mask 2
> }
>
> /* small player forests */
>
>   create_terrain WOODIES_B
> {
>   base_terrain                   LAYER_A
>   spacing_to_other_terrain_types 1
>   land_percent                   2
>   number_of_clumps               18
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> /* gold spots */
>
>   create_terrain LAYER_E
> {
>   base_terrain                   LAYER_F
>   spacing_to_other_terrain_types 3
>   land_percent                   1
>   number_of_clumps               10
>   set_aavoid_player_start_areas
>   set_scale_by_groups
> }
>
> /* in case water is added later */
>
> #define WMASK_VODA
> #include_drs F_WaterMasking.inc
> ```

**Vitruvius:** `set_aavoid_player_start_areas` is no command; the name is `set_avoid_player_start_areas`. The game says nothing about it: it passes over the word, and the setting is lost.

Put this in its place:

```rms
create_terrain LAYER_E
{
  base_terrain                   LAYER_F
  spacing_to_other_terrain_types 3
  land_percent                   1
  number_of_clumps               10
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

I found nothing else wrong in what you sent.

---

### 59

> **They ask:** Give me a full list of what is broken, and the cure for each.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain LAYER_B
> {
>   base_terrain                   LAYER_C
>   spacing_to_other_terrain_types 1
>   land_percent                   1000
>   number_of_clumps               1000
> }
>
> create_terrain LAYER_B
> {
>   base_terrain                   LAYER_C
>   spacing_to_other_terrain_types 1
>   land_percent                   100
>   number_of_clumps               1000
> }
> }
>
> create_terrain LAYER_B
> {
>   terrain_to_place_on GRASS
>   base_terrain                   LAYER_C
>   spacing_to_other_terrain_types 1
>   land_percent                   100
>   number_of_clumps               1000
> }
>
> #include_drs F_ColorCorrection.inc
>
> #define WMASK_VODA
> #include_drs F_WaterMasking.inc
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** A percentage cannot pass 100, and here it does. I took the zeros away, which leaves 100. If you meant another share, write that.

```rms
create_terrain LAYER_B
{
  base_terrain                   LAYER_C
  spacing_to_other_terrain_types 1
  land_percent                   100
  number_of_clumps               1000
}
```

**2.** There is one `}` too many: the block of `create_terrain LAYER_B` is already closed when it comes.

```rms
create_terrain LAYER_B
{
  base_terrain                   LAYER_C
  spacing_to_other_terrain_types 1
  land_percent                   100
  number_of_clumps               1000
}
```

**3.** In `create_terrain LAYER_B` stands `terrain_to_place_on GRASS`, a word for `create_object`. `create_terrain` does not know it.

```rms
create_terrain LAYER_B
{
  base_terrain                   LAYER_C
  spacing_to_other_terrain_types 1
  land_percent                   100
  number_of_clumps               1000
}
```

Nothing else here troubles me. Try it in the game.

---

### 60

> **They ask:** One line here does nothing. Which?
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain WATER_SHALLOW
>   {
>     base_terrain SHALLOWS
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrainn_types 2
>   }
>
>   create_terrain SHALLOWS
>   {
>     base_terrain WATER_SHALLOW
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain WATER_SHALLOW
>   {
>     base_terrain PLACEHOLDER_TERRAIN_E
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN_E
>   {
>     base_terrain SHALLOWS
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_specific_terrain WATER_SHALLOW 1
>   }
>
>   create_terrain WATER_SHALLOW
>   {
>     base_terrain SHALLOWS
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     terrain_mask 2
>   }
> ```

**Vitruvius:** `spacing_to_other_terrainn_types` is no command; the name is `spacing_to_other_terrain_types`. The game says nothing about it: it passes over the word, and the setting is lost.

The piece mended:

```rms
create_terrain WATER_SHALLOW
{
  base_terrain SHALLOWS
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
  spacing_to_other_terrain_types 2
}
```

Everything else may stay as it is. Generate the map and see. I take for granted that `PLACEHOLDER_TERRAIN_E` is defined in a part you did not send.

---

### 61

> **They ask:** Is a comment able to break a map?
>
> ```rms
> <TERRAIN_GENERATION>
> /* outside forest */
> create_terrain FOREST { base_terrain LEAVES land_percent 100 set_avoid_player_start_areas 23 }
> create_terrain FOREST { base_terrain LEAVES land_percent 100 set_avoid_player_start_areas 23 }
> create_terrain FOREST { base_terrain LEAVES land_percent 100 set_avoid_player_start_areas 23 }
> create_terrain FOREST { base_terrain LEAVES land_percent 100 set_avoid_player_start_areas 23 }
> create_terrain FOREST { base_terrain LEAVES land_percent 100 set_avoid_player_start_areas 23 }
> create_terrain FOREST { base_terrain LEAVES land_percent 100 set_avoid_player_start_areas 23 }
> create_terrain FOREST { base_terrain LEAVES land_percent 100 set_avoid_player_start_areas 23 }
> create_terrain FOREST { base_terrain LEAVES land_percent 100 set_avoid_player_start_areas 23 }
> create_terrain FOREST { base_terrain LEAVES land_percent 100 set_avoid_player_start_areas 23 }
> create_terrain FOREST { base_terrain LEAVES land_percent 100 set_avoid_player_start_areas 23 }
>
> create_terrain GRASS { base_terrain LEAVES land_percent 100 number_of_clumps 9320 spacing_to_other_terrain_types 4 terrain_mask 2 }
>
> /* small forests*/
> create_terrain FOREST {
>   base_terrain GRASS
>   spacing_to_other_terrain_types 5
>   land_percent 1
>   number_of_clumps 3
>   set_scale_by_groups
>   set_avoid_player_start_areas 32
> }
>
> /* cosmetic terrain mixing */
> create_terrain UNDERBRUSH {
>   base_terrain GRASS
>   land_percent 6
>   number_of_clumps 4
>   set_scale_by_groups
>   terrain_mask 2
>   set_avoid_player_start_areas 30
> }
> create_terrain UNDERBRUSH {
>   base_terrain UNDERBRUSH
>   base_layer GRASS
>   land_percent 100
>   number_of_clumps 9320
>   set_scale_by_groups
>   spacing_to_other_terrain_types 2
> }
>
> create_terrain LEAVES {
>   base_terrain GRASS
>   land_percent 4
>   number_of_clumps 3
>   set_scale_by_groups
>   terrain_mask 2
>   set_avoid_player_start_areas 30
> }
> create_terrain LEAVES {
>   base_terrain LEAVES
>   base_layer GRASS
>   land_percent 100
>   number_of_clumps 9320
>   set_scale_by_groups
>   spacing_to_other_terrain_types 2
>   set_avoid_player_start_areas 30
> }
>
> create_terrain GRASS3 {
>   base_terrain GRASS
>   land_percent 2
>   number_of_clumps 2
>   set_scale_by_groups
>   terrain_mask 2
>   set_avoid_player_start_areas 30
> }
> create_terrain GRASS3 {
>   base_terrain GRASS3
>   base_layer GRASS
>   land_percent 100
>   number_of_clumps 9320
>   set_scale_by_groups
>   spacing_to_other_terrain_types 2
> }
> ```

**Vitruvius:** `*/` sticks to the word before it, so the game does not see where the remark ends, and goes on treating the script as remark.

So it should stand:

```rms
/* small forests */
```

The rest is in order.

---

### 62

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> <OBJECTS_GENERATION>
> if DEATH_MATCH
> else
> create_object TURKEY /* primary */
> {
>      number_of_objects 4
>      set_loose_grouping
>      set_gaia_object_only
>      set_place_for_every_player
>      min_distance_to_players    11
>      max_distance_to_players    9
>   terrain_to_place_on GRASS
> }
> create_object TURKEY /* secondary */
> {
>      number_of_objects 2
>   number_of_groups 2
>      set_loose_grouping
>   set_tight_grouping
>      set_gaia_object_only
>      set_place_for_every_player
>      min_distance_to_players    14
>      max_distance_to_players    30
>   terrain_to_place_on GRASS
> }
> create_object JAGUAR
> {
>   number_of_objects 3
>   set_scaling_to_player_number
>   set_gaia_object_only
>   min_distance_to_players 30
>   max_distance_to_players 40
> }
> create_object FORAGE
> {
>   number_of_objects 6
>   set_tight_grouping
>   group_placement_radius 4
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 12
>   terrain_to_place_on GRASS
> }
> create_object BOAR
> {
>   number_of_objects 2
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 16
>   max_distance_to_players 22
>   terrain_to_place_on GRASS
> }
> create_object DEER
> {
>   number_of_objects 4
>   set_place_for_every_player
>   set_gaia_object_only
>   set_loose_grouping
>   min_distance_to_players 18
>   max_distance_to_players 24
>   terrain_to_place_on GRASS
> }
> create_object JUNGLETREE /* straggler trees */
> {
>     number_of_objects             2
>     set_gaia_object_only
>     set_place_for_every_player
>     min_distance_to_players       4
>     max_distance_to_players       5
>     min_distance_group_placement  2
> }
> create_object JUNGLETREE
> {
>     number_of_objects             3
>     set_gaia_object_only
>     set_place_for_every_player
>     min_distance_to_players       6
>    max_distance_to_players       8
>     min_distance_group_placement  2
> }
> endif
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** In `create_object TURKEY` the least distance, 11, is greater than the greatest, 9. The game finds no such place and lays nothing, without a word.

```rms
create_object TURKEY /* primary */
{
     number_of_objects 4
     set_loose_grouping
     set_gaia_object_only
     set_place_for_every_player
     min_distance_to_players    9
     max_distance_to_players    11
  terrain_to_place_on GRASS
}
```

**2.** `set_loose_grouping` and `set_tight_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_loose_grouping`, which stands first; if you want the other, change the word.

```rms
create_object TURKEY /* secondary */
{
     number_of_objects 2
  number_of_groups 2
     set_loose_grouping
     set_gaia_object_only
     set_place_for_every_player
     min_distance_to_players    14
     max_distance_to_players    30
  terrain_to_place_on GRASS
}
```

**3.** For things that belong to nobody, such as FORAGE, `set_place_for_every_player` works only together with `set_gaia_object_only`. That line is gone.

```rms
create_object FORAGE
{
  number_of_objects 6
  set_tight_grouping
  group_placement_radius 4
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 12
  terrain_to_place_on GRASS
}
```

I found nothing else wrong in what you sent.

---

### 63

> **They ask:** The players have no Town Center any more! I only gave their lands a number.
>
> ```rms
> <LAND_GENERATION>
> base_terrain MED_WATER
>
> create_player_lands
> {
>   land_id 2
> terrain_type WATER
> left_border 32
> right_border 32
> top_border 32
> bottom_border 32
> border_fuzziness 20
> land_percent 30
> base_size 6
> other_zone_avoidance_distance 1
> clumping_factor 12
> }
>
> create_land
> {
> terrain_type SHALLOW
> left_border 79
> right_border 0
> top_border 0
> bottom_border 0
> land_percent 100
> border_fuzziness 15
> zone 10
> other_zone_avoidance_distance 0
> }
>
> create_land
> {
> terrain_type SHALLOW
> left_border 0
> right_border 0
> top_border 0
> bottom_border 79
> land_percent 100
> border_fuzziness 15
> zone 10
> other_zone_avoidance_distance 0
> }
>
> create_land
> {
> terrain_type SHALLOW
> left_border 0
> right_border 0
> top_border 79
> bottom_border 0
> land_percent 100
> border_fuzziness 15
> zone 10
> other_zone_avoidance_distance 0
> }
> ```

**Vitruvius:** `land_id` inside `create_player_lands` is the cause. A land with an id no longer counts as the land of a player, so what is placed with `set_place_for_every_player` is not placed, the Town Centers too. Give ids only to lands made with `create_land`.

Mended:

```rms
create_player_lands
{
terrain_type WATER
left_border 32
right_border 32
top_border 32
bottom_border 32
border_fuzziness 20
land_percent 30
base_size 6
other_zone_avoidance_distance 1
clumping_factor 12
}
```

Everything else may stay as it is. Generate the map and see.

---

### 64

> **They ask:** Is anything wrong here?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object STONE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 28
>   max_distance_to_players 29
>   set_circular_placement
>   resource_delta -250
> }
> create_object REED_TREE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 29
>   max_distance_to_players 30
>   set_circular_placement
>   resource_delta 50
> }
> create_object FORAGE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 30
>   max_distance_to_players 31
>   set_circular_placement
>   resource_delta -25
> }
> create_object GOLD
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 31
>   max_distance_to_players 32
>   set_circular_placement
>   resource_delta -700
> }
> create_object STONE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 32
>   max_distance_to_players 33
>   set_circular_placement
>   resource_delta -250
> }
> create_object REED_TREE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 33
>   max_distance_to_players 34
>   set_circular_placement
>   resource_delta 50
> }
> create_object FORAGE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 34
>   max_distance_to_players 35
>   set_circular_placement
>   resource_delta -25
> }
> create_object GOLD
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 35
>   max_distance_to_players 36
>   set_circular_placement
>   resource_delta -700
> }
> create_object STONE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 36
>   max_distance_to_players 37
>   set_circular_placement
>   resource_delta -250
> }
> create_object REED_TREE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 37
>   max_distance_to_players 38
>   set_circular_placement
>   resource_delta 50
> }
> ```

**Vitruvius:** I find no fault in it: every one of the 10 blocks is closed, and every command is spelled rightly and stands where it belongs. I take for granted that `REED_TREE` is defined in a part you did not send. So I change nothing. I will not invent a fault to please you.

---

### 65

> **They ask:** Something in here is broken.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object SHEEP
> {
>   number_of_objects        4
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players      10
>   max_distance_to_players      12
>   max_distance_to_other_zones  7
> }
>
> create_object SHEEP
> {
>   number_of_groups        2
>   number_of_objects        2
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>       if TINY_MAP
>       min_distance_to_players      14
>   max_distance_to_players      25
>       else
>   min_distance_to_players      14
>   max_distance_to_players      25
>       endif
> }
>
> create_object DEER
> {
>   number_of_objects        4
>   group_placement_radius      3
>   set_loose grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players      18
>   max_distance_to_players      24
>   min_distance_group_placement  9
>   max_distance_to_other_zones  10
> }
>
> create_object OAKTREE
> {
>   number_of_objects        2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players      4
>   max_distance_to_players      5
>   min_distance_group_placement  2
> }
> create_object PINETREE
> {
>   number_of_objects        3
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players      6
>   max_distance_to_players      8
>   min_distance_group_placement  2
> }
>
> create_object WOLF
> {
>   number_of_objects          2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_group_placement 12
>   min_distance_to_players    30
>   max_distance_to_players    40
> }
>
> create_object WOLF
> {
>   number_of_groups          2
>   set_loose_grouping
>   number_of_objects 1
>   set_scaling_to_map_size
>   set_gaia_object_only
>   min_distance_group_placement 12
>   min_distance_to_players    40
>   max_distance_to_players    120
> }
>
> /* COME AND GET IT */
>
> create_object GOLD
> {
>   number_of_objects        3
>   group_variance                 1
>   number_of_groups    8
>   group_placement_radius      3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_group_placement  7
> if WHOLEFTTHEFRIDGEOPEN
> terrain_to_place_on  GRASS_SNOW
> else
> terrain_to_place_on  DESERT
> endif
> }
>
> create_object STONE
> {
>   number_of_objects        3
>   group_variance                 1
>   number_of_groups    4
>   group_placement_radius      3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_group_placement  7
> if WHOLEFTTHEFRIDGEOPEN
> terrain_to_place_on  GRASS_SNOW
> else
> terrain_to_place_on  DESERT
> endif
> }
> ```

**Vitruvius:** `set_loose grouping` must be one word: `set_loose_grouping`. Cut in two, it is no command, and the setting is lost.

So it should stand:

```rms
create_object DEER
{
  number_of_objects        4
  group_placement_radius      3
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      18
  max_distance_to_players      24
  min_distance_group_placement  9
  max_distance_to_other_zones  10
}
```

The rest is in order.

---

### 66

> **They ask:** Is my random number written correctly?
>
> ```rms
> <OBJECTS_GENERATION>
> /* small huts */
> create_object DLC_AFRICANHUT_A {
>   number_of_objects 1
>   place_on_specific_land_id 1
>   set_gaia_object_only
>   set_gaia_unconvertible
>   terrain_to_place_on DLC_DRYGRASS
>   make_indestructible
> }
> create_object DLC_AFRICANHUT_B {
>   number_of_objects 1
>   place_on_specific_land_id 1
>   set_gaia_object_only
>   set_gaia_unconvertible
>   terrain_to_place_on DLC_DRYGRASS
>   make_indestructible
> }
> create_object DLC_AFRICANHUT_D {
>   number_of_objects rnd(1, 3)
>   place_on_specific_land_id 1
>   set_gaia_object_only
>   set_gaia_unconvertible
>   terrain_to_place_on DLC_DRYGRASS
>   make_indestructible
> }
> create_object DLC_AFRICANHUT_E {
>   number_of_objects 1
>   place_on_specific_land_id 1
>   set_gaia_object_only
>   set_gaia_unconvertible
>   terrain_to_place_on DLC_DRYGRASS
>   make_indestructible
> }
> create_object DLC_AFRICANHUT_F {
>   number_of_objects 1
>   place_on_specific_land_id 1
>   set_gaia_object_only
>   set_gaia_unconvertible
>   terrain_to_place_on DLC_DRYGRASS
>   make_indestructible
> }
> create_object DLC_AFRICANHUT_G {
>   number_of_objects 1
>   place_on_specific_land_id 1
>   set_gaia_object_only
>   set_gaia_unconvertible
>   terrain_to_place_on DLC_DRYGRASS
>   make_indestructible
> }
>
> create_object DLC_FENCE {
>   number_of_objects 9320
>   terrain_to_place_on MUD
>   set_gaia_object_only
>   set_gaia_unconvertible
> }
> ```

**Vitruvius:** The game splits the script at every space, so `rnd(1, 3)` falls in two. Write it in one piece: `rnd(1,3)`.

Here it is as it should be:

```rms
create_object DLC_AFRICANHUT_D {
  number_of_objects rnd(1,3)
  place_on_specific_land_id 1
  set_gaia_object_only
  set_gaia_unconvertible
  terrain_to_place_on DLC_DRYGRASS
  make_indestructible
}
```

The rest is in order. I take for granted that `MUD` is defined in a part you did not send.

---

### 67

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <LAND_GENERATION>
> base_terrain WATER
>
> create_player_lands
> {
>   terrain_type GRASS
>   land_percent 100
>   number_of_tiles 200
>   left_border 0
>   right_border 0
>   top_border 0
>   bottom_border 0
>   base_size 13
>   border_fuzziness 15
>   clumping_factor 15
>   other_zone_avoidance_distance 5
>   set_zone_by_team
> }
>
> create_land
> {
>   terrain_type WATER
>   land_percent 30
>   left_border 25
>   right_border 25
>   top_border 25
>   Bottom_Border 25
>   border_fuzziness 15
>   clumping_factor 11
> }
>
> /* ******************************************************
> create_terrain PINE_FOREST
> {
>   land_percent 10
>   number_of_clumps 9
>   clumping_factor 25
>   spacing_to_other_terrain_types 3
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** You give the size of `create_player_lands` twice, once in percent and once in tiles. Only one of them may stand there.

```rms
create_player_lands
{
  terrain_type GRASS
  land_percent 100
  left_border 0
  right_border 0
  top_border 0
  bottom_border 0
  base_size 13
  border_fuzziness 15
  clumping_factor 15
  other_zone_avoidance_distance 5
  set_zone_by_team
}
```

**2.** Commands are written in small letters only. `Bottom_Border` is not the same word as `bottom_border`, so the game does not know it.

```rms
create_land
{
  terrain_type WATER
  land_percent 30
  left_border 25
  right_border 25
  top_border 25
  bottom_border 25
  border_fuzziness 15
  clumping_factor 11
}
```

**3.** The `*/` at the end of this remark is missing, and the remark swallows what comes after it. A later `*/` does not save you, for remarks may stand inside one another, and each needs its own end.

```rms
/* ****************************************************** */
```

**4.** `create_terrain PINE_FOREST` has no business in the section before it. Its own heading, `<TERRAIN_GENERATION>`, has been lost.

```rms
<TERRAIN_GENERATION>
create_terrain PINE_FOREST
{
  land_percent 10
  number_of_clumps 9
  clumping_factor 25
  spacing_to_other_terrain_types 3
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

I found nothing else wrong in what you sent.

---

### 68

> **They ask:** What is wrong with my lots?
>
> ```rms
> /* ****************************************************** */
>
> <PLAYER_SETUP>
> start random
> percent_chance 60
> random_placement
> percent_chance 40
> grouped_by_team
> end_random
>
> <LAND_GENERATION>
> base_terrain GRASS
>
> create_land
> {
>   terrain_type JUNGLE
>   land_percent 100
>   border_fuzziness 15
>   clumping_factor 20
> top_border 90
> bottom_border 0
> }
>
> create_land
> {
>   terrain_type JUNGLE
>   land_percent 100
>   border_fuzziness 15
>   clumping_factor 20
> top_border 0
> bottom_border 90
> }
>
> create_land
> {
>   terrain_type WATER
>   land_percent 100
>   border_fuzziness 15
>   clumping_factor 20
> left_border 90
> right_border 0
> }
>
> create_land
> {
>   terrain_type WATER
>   land_percent 100
>   border_fuzziness 15
>   clumping_factor 20
> left_border 0
> right_border 90
> }
> ```

**Vitruvius:** `start random` must be one word: `start_random`. Cut in two, no lot begins here.

So it should stand:

```rms
start_random
percent_chance 60
random_placement
percent_chance 40
grouped_by_team
end_random
```

I have read it, not played it: generate it once and look.

---

### 69

> **They ask:** Only the wrong line and the right one, please.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object BOAR
> {
>   number_of_objects          2
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    16
>   max_distance_to_players    22
>   min_distance_group_placement  3
> }
>
> create_object WOLF
> {
>   number_of_objects          2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_group_placement 12
>   min_distance_to_players    30
>   max_distance_to_players    40
> }
>
> create_object HAWK
> {
>    number_of_objects         6
>    set_scaling_to_map_size
> }
>
> /* EXTRA GOLD */
>
> if TINY_MAP
> create_object GOLD
> {
>   number_of_groups           2
>   number_of_objects          3
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players       40
>   min_distance_group_placement  9
> }
> endif
>
> if SMALL_MAP
> create_object GOLD
> {
>   number_of_groups           2
>   number_of_objects          3
>   group_placement_radius     2
>   set_tight grouping
>   set_gaia_object_only
>   min_distance_to_players       40
>   min_distance_group_placement  9
> }
> endif
>
> if MEDIUM_MAP
> create_object GOLD
> {
>   number_of_groups           3
>   number_of_objects          3
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players       40
>   min_distance_group_placement  9
> }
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

### 70

> **They ask:** This is out of a real map, and I spoiled it. Find out how.
>
> ```rms
> <LAND_GENERATION>
>   create_land
>   {
>     terrain_type MOUNTAIN_TERRAIN
>     land_percent 100
>     base_size 0
>     top_border 18
>     left_border 18
>     right_border 18
>     bottom_border 18
>     land_position 50 20
>     land_id 500
>
>   create_land
>   {
>     terrain_type MOUNTAIN_TERRAIN
>     land_percent 100
>     base_size 0
>     top_border 18
>     left_border 18
>     right_border 18
>     bottom_border 18
>     land_position 20 50
>     land_id 500
>   }
>
>   create_land
>   {
>     terrain_type MOUNTAIN_TERRAIN
>     land_percent 100
>     base_size 0
>     top_border 18
>     left_border 18
>     right_border 18
>     bottom_border 18
>     land_position 80 50
>     land_id 500
>   }
>
>   create_land
>   {
>     terrain_type MOUNTAIN_TERRAIN
>     land_percent 100
>     base_size 0
>     top_border 18
>     left_border 18
>     right_border 18
>     bottom_border 18
>     land_position 50 80
>     land_id 500
>   }
>
>   create_player_lands
>   {
>     terrain_type SPAWN_PLACEHOLDER
>     number_of_tiles 1024
>     base_size 12
>     clumping_factor 15
>     other_zone_avoidance_distance 2
>     circle_radius 42 0
>   }
> ```

**Vitruvius:** `create_land` has no closing `}`. That one sign keeps the commands apart.

Mended:

```rms
create_land
{
  terrain_type MOUNTAIN_TERRAIN
  land_percent 100
  base_size 0
  top_border 18
  left_border 18
  right_border 18
  bottom_border 18
  land_position 50 20
  land_id 500
}
```

The rest is in order. I take for granted that `MOUNTAIN_TERRAIN` is defined in a part you did not send.

---

### 71

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <LAND_GENERATION>
> create_player_lands
> {
>   land_id 2
>   terrain_type        LAYER_A
>   land_percent                     100
>   base_size                        12
>   circle_radius   29 0
>   other_zone_avoidance_distance    0
>   top_border    17
>   bottom_border    17
>   left_border    17
>   right_border    17
>   zone 1
>   base_elevation 5
> }
>
> create_land
> {
>   terrain_type         LAYER_G
>   number_of_tiles       45
>   base_size                        2
>   land_position 96 rnd(9,24)
>   zone 1
> }
>
> create_land
> {
>   terrain_type         LAYER_G
>   number_of_tiles       45
>   base_size                        2
>   land_position 96 rnd(36,44)
>   zone 1
> }
>
> create_land
> {
>   terrain_type         LAYER_G
>   number_of_tiles       45
>   base_size                        2
>   land_position 96 rnd(56,64)
>   zone 1
> }
>
> create_land
> {
>   terrain_type         LAYER_G
>   number_of_tiles       45
>   base_size                        2
>   land_position 96 rnd(76,91)
>   zone 1
> }
>
> create_land
> {
>   terrain_type         LAYER_G
>   number_of_tiles       45
>   base_size                        2
>   land_position 4 rnd(9,24)
> }
> zone 1
>
> create_land
> {
>   terrain_type         LAYER_G
>   number_of_tiles       45
>   base_size                        2
>   land_position 4 rnd(36,44)
>   zone 1
> }
>
> create_land
> {
>   terrain_type         LAYER_G
>   number_of_tiles       45
>   base_size                        2
>   land_position 4 rnd(56,64)
>   zone 1
> }
>
> create_land
> {
>   terrain_type         LAYER_G
>   number_of_tiles       45
>   base_size                        2
>   land_position 4 rnd(76,91)
>   zone 1
> }
>
> create_land
> {
>   terrain_type         LAYER_G
>   number_of_tiles       45
>   base_size                        2
>   land_position rnd(76,91) 96
>   zone 1
> }
>
> create_land
> {
>   terrain_type         LAYER_G
>   number_of_tiles       45
>   base_size                        2
>   land_position rnd(56,64) 96
>   zone 1
> }
>
> create_land
> {
>   terrain_type         LAYER_G
>   number_of_tiles       45
>   base_size                        2
>   land_position rnd(36,44) 96
>   zone 1
> }
>
> create_land
> {
>   terrain_type         LAYER_G
>   number_of_tiles       45
>   base_size                        2
>   land_position rnd(9,24) 96
>   zone 1
> }
>
> create_land
> {
>   terrain_type         LAYER_G
>   number_of_tiles       45
>   base_size                        2
>   land_position rnd(76,91) 4
>   zone 1
> }
>
> create_land
> {
>   terrain_type         LAYER_G
>   number_of_tiles       45
>   base_size
>   land_position rnd(56,64) 4
>   zone 1
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `land_id` inside `create_player_lands` is the cause. A land with an id no longer counts as the land of a player, so what is placed with `set_place_for_every_player` is not placed, the Town Centers too. Give ids only to lands made with `create_land`.

```rms
create_player_lands
{
  terrain_type        LAYER_A
  land_percent                     100
  base_size                        12
  circle_radius   29 0
  other_zone_avoidance_distance    0
  top_border    17
  bottom_border    17
  left_border    17
  right_border    17
  zone 1
  base_elevation 5
}
```

**2.** The block of `create_land` is closed one line too early, and `zone 1` is left outside. A setting counts only between the braces.

```rms
create_land
{
  terrain_type         LAYER_G
  number_of_tiles       45
  base_size                        2
  land_position 4 rnd(9,24)
  zone 1
}
```

**3.** The value after `base_size` is missing. A word that waits for a number may not stand alone. The number itself is lost, so 2 is my choice and not my knowledge.

```rms
create_land
{
  terrain_type         LAYER_G
  number_of_tiles       45
  base_size                        2
  land_position rnd(56,64) 4
  zone 1
}
```

The rest is in order. I take for granted that `LAYER_G` is defined in a part you did not send.

---

[Next page](wounds_v1_03.md)
