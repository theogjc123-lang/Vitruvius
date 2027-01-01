# Bug and cure: real maps, broken and mended, page 34 of 35

### 969

> **They ask:** Only the wrong line and the right one, please.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DEEP_WATER {
>   base_terrain SHALLOW
>   land_percent 99
>   number_of_clumps 999
>   spacing_to_other_terrain_types 5
> }
>
> create_terrain GRASS {
>   base_terrain SHALLOW
>   land_percent 99
>   number_of_clumps 999
>   spacing_to_other_terrain_types 1
> }
>
> create_terrain SHALLOW {
>   base_terrain DEEP_WATER
>   land_percent 99
>   number_of_clumps 999
> }
>
> create_terrain WATER {
>   base_terrain SHALLOW
>   land_percent 99
>   number_of_clumps 999
>   spacing_to_other_terrain_types 4
> }
>
> create_terrain BAMBOO {
>   base_terrain GRASS
>   land_percent 8
>   number_of_clumps 20
>   set_scale_by_groups
>   clumping_factor 100
>   height_limits 0 0
>   set_avoid_player_start_areas
> }
>
> create_terrain GRASS3 {
>   base_terrain GRASS
>   land_percent 99
>   number_of_clumps 999
>   height_limits 1 7
> }
>
> create_terrain BAMBOO {
>   base_terrain GRASS3
>   land_percent 1
>   number_of_clumps 3
>   set_scale_by_groups
>   spacing_to_other_terrain_types 2
> }
>
> create_terrain GRASS2 {
>   base_terrain GRASS
>   land_percent 99
>   number_of_clumps 999
>   spacing_to_other_terrain_types 2
> }
>
> <OBJECTS_GENERATION>
> create_object SNAPPER {
>   number_of_objects rnd(1, 3)
>   number_of_groups 999
>   group_placement_radius 1
>   temp_min_distance_group_placement 9
>   min_distance_group_placement 3
>   set_gaia_object_only
>   terrain_to_place_on WATER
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

### 970

> **They ask:** Everything after a certain point is missing on the map, though each block looks right.
>
> ```rms
> <PLAYER_SETUP>
> effect_amount GAIA_SET_ATTRIBUTE TURKEY ATTR_HITPOINTS 0
> effect_amount SET_ATTRIBUTE TURKEY ATTR_NAME_ID 5734
> effect_amount SET_ATTRIBUTE TURKEY ATTR_ICON_ID 157
>
> /* prevent relics on ice */
> effect_amount GAIA_SET_ATTRIBUTE RELIC ATTR_TERRAIN_ID 8
>
> /* =================================================================================================== */
> <LAND_GENERATION>
> base_terrain WATER
>
> create_player_lands {
>   terrain_type ICE_SHALLOWS
>   base_size 12
>   land_percent 78
>   left_border 16
>   right_border 16
>   top_border 16
>   bottom_border 16
>   border_fuzziness 1
>   zone 1
> }
>
> /* =================================================================================================== */
>
> create_elevation 3 {
>   base_terrain ICE_SHALLOWS
>   if TINY_MAP  number_of_clumps 10
>   elseif SMALL_MAP  number_of_clumps 15
>   elseif MEDIUM_MAP  number_of_clumps 20
>   elseif LARGE_MAP  number_of_clumps 27
>   elseif HUGE_MAP    number_of_clumps 33
>   elseif GIGANTIC_MAP  number_of_clumps 40
>   elseif LUDIKRIS_MAP  number_of_clumps 160
>   endif
>   number_of_tiles 1500
>   set_scale_by_size
>   enable_balanced_elevation
> }
>
> /* =================================================================================================== */
> <TERRAIN_GENERATION>
>
> color_correction CC_WINTER
>
> create_terrain DLC_NEWSHALLOW {
>   base_terrain ICE_SHALLOWS
>   land_percent 100
>   number_of_clumps 9320
>   set_scale_by_groups
>   terrain_mask 1
> }
> create_terrain SNOW_LIGHT {
>   base_layer DLC_NEWSHALLOW
>   land_percent 100
>   number_of_clumps 9320
>   set_scale_by_groups
>   spacing_to_other_terrain_types 2
>   terrain_mask 1
> }
> create_terrain SNOW_STRONG {
>   base_layer SNOW_LIGHT
>   land_percent 100
>   number_of_clumps 9320
>   set_scale_by_groups
>   spacing_to_other_terrain_types 1
>   terrain_mask 1
> }
> ```

**Vitruvius:** `create_elevation 3` has no business in the section before it. Its own heading, `<ELEVATION_GENERATION>`, has been lost.

Put this in its place:

```rms
<ELEVATION_GENERATION>

create_elevation 3 {
  base_terrain ICE_SHALLOWS
  if TINY_MAP  number_of_clumps 10
  elseif SMALL_MAP  number_of_clumps 15
  elseif MEDIUM_MAP  number_of_clumps 20
  elseif LARGE_MAP  number_of_clumps 27
  elseif HUGE_MAP    number_of_clumps 33
  elseif GIGANTIC_MAP  number_of_clumps 40
  elseif LUDIKRIS_MAP  number_of_clumps 160
  endif
  number_of_tiles 1500
  set_scale_by_size
  enable_balanced_elevation
}
```

The rest is in order. I take for granted that `ICE_SHALLOWS` is defined in a part you did not send.

---

### 971

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <OBJECTS_GENERATION>
> /* scattered stragglers */
> create_object DLC_DRAGONTREE {
>   terrain_to_place_on DLC_DRYGRASS
>   number_of_objects 20
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 8
>   min_distance_group_placement 1
>   temp_min_distance_group_placement 12
>   avoid_forest_zone 1
> }
>
> /* fish */
> create_object MARLIN1 {
>   number_of_objects 9999
>   place_on_specific_land_id 2
>   if LUDIKRIS_MAP max_distance_to_players 40
>   else      max_distance_to_players 10
>   endif
>   set_gaia_object_only
>   max_distance_to_other_zones 4
>   min_distance_group_placement 3
>   temp_min_distance_group_placement 5
> }
>
> create_object SALMON {
>   number_of_objects 9999
>   place_on_specific_land_id 2
>   if LUDIKRIS_MAP max_distance_to_players 43
>   else      max_distance_to_players 13
>   set_gaia_object_only
>   temp_min_distance_group_placement 3
> }
>
> /* birds*/
> create_object DLC_STORK {
>   number_of_objects 6
>   set_scaling_to_map_size
> }
> ´
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** The `endif` that belongs to `if LUDIKRIS_MAP` is gone. Each `if` needs one, however many `elseif` stand between.

```rms
create_object SALMON {
  number_of_objects 9999
  place_on_specific_land_id 2
  if LUDIKRIS_MAP max_distance_to_players 43
  else      max_distance_to_players 13
  endif
  set_gaia_object_only
  temp_min_distance_group_placement 3
}
```

**2.** `*/` sticks to the word before it, so the game does not see where the remark ends, and goes on treating the script as remark.

```rms
/* birds */
```

The rest is in order.

---

### 972

> **They ask:** I deleted something by accident, and I do not know what.
>
> > *[Map of 3,271 characters, whole in the lesson itself.]*

**Vitruvius:** A `}` has been lost at the end of `create_terrain DIRT3`. Every `{` needs its partner, and here the next command begins while the block is still open.

So it should stand:

```rms
create_terrain DIRT3
{
  base_terrain                   DIRT2
  land_percent                   100
  number_of_clumps               1000
}
```

Everything else may stay as it is. Generate the map and see.

---

### 973

> **They ask:** Is anything wrong here?
>
> ```rms
> <LAND_GENERATION>
>   base_terrain BASE_TERRAIN
>   enable_waves 0
>
>   create_land
>   {
>     terrain_type WATER_A
>     land_percent 100
>     base_size 4
>     top_border 24
>     left_border 24
>     right_border 24
>     bottom_border 24
>     land_position 50 50
>     land_id 420
>   }
>
>   create_player_lands
>   {
>     terrain_type PLACEHOLDER_TERRAIN
>     number_of_tiles 1200
>     base_size 12
>     clumping_factor 15
>     other_zone_avoidance_distance 2
>
>     if TINY_MAP
>       circle_radius 22 1
>     elseif SMALL_MAP
>       circle_radius 22 1
>     elseif MEDIUM_MAP
>       circle_radius 23 2
>     elseif LARGE_MAP
>       circle_radius 24 3
>     elseif HUGE_MAP
>       circle_radius 25 4
>     elseif GIGANTIC_MAP
>       circle_radius 26 5
>     elseif LUDIKRIS_MAP
>       circle_radius 28 6
>     endif
>   }
>
> <ELEVATION_GENERATION>
>
>   create_elevation 1
>   {
>     enable_balanced_elevation
>     base_terrain PLACEHOLDER_TERRAIN
>
>     if 2_PLAYER_GAME
>       number_of_tiles 128
>       number_of_clumps 64
>     elseif 3_PLAYER_GAME
>       number_of_tiles 192
>       number_of_clumps 96
>     elseif 4_PLAYER_GAME
>       number_of_tiles 256
>       number_of_clumps 128
>     elseif 5_PLAYER_GAME
>       number_of_tiles 320
>       number_of_clumps 160
>     elseif 6_PLAYER_GAME
>       number_of_tiles 384
>       number_of_clumps 192
>     elseif 7_PLAYER_GAME
>       number_of_tiles 448
>       number_of_clumps 224
>     elseif 8_PLAYER_GAME
>       number_of_tiles 512
>       number_of_clumps 256
>     endif
>   }
>
> <CLIFF_GENERATION>
>   if THEME_AFRICAN
>     cliff_type CT_DESERT
>   elseif THEME_EASTERN
>     cliff_type CT_DESERT
>   endif
> ```

**Vitruvius:** I find no fault in it: every one of the 3 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. I take for granted that `BASE_TERRAIN`, `WATER_A` are defined in a part you did not send. So I change nothing. I will not invent a fault to please you.

---

### 974

> **They ask:** Since I changed the lots, other things come and go too.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object BOAR {
>   number_of_groups 2
>   set_gaia_object_only
>   set_place_for_every_player
>   avoid_forest_zone 2
>   min_distance_to_players 16  /* further distances removed to make boar stealing harder and reduce unlucky map generations */
>   max_distance_to_players 19
>   set_circular_placement
> }
>
> /* neutral gold for ludkris only */
> if LUDIKRIS_MAP
>   create_object GOLD {
>     number_of_groups 9999
>     number_of_objects 4
>     temp_min_distance_group_placement 74
>     group_placement_radius 2
>     set_tight_grouping
>     set_gaia_object_only
>     min_distance_group_placement 4
>     min_distance_to_players 46
>     set_circular_placement
>     avoid_forest_zone 2
>     terrain_to_place_on GRASS
>   }
> endif
>
> /* neutral stone */
> create_object STONE {
>   if TINY_MAP    number_of_objects 2
>   elseif SMALL_MAP  number_of_objects 2
>   elseif MEDIUM_MAP
>     number_of_groups 9999
>     number_of_objects 3
>     temp_min_distance_group_placement 46
>   elseif LARGE_MAP
>     number_of_groups 9999
>     number_of_objects 4
>     temp_min_distance_group_placement 46
>   elseif HUGE_MAP
>     number_of_groups 9999
>     number_of_objects 4
>     temp_min_distance_group_placement 50
>   else
>     number_of_groups 9999
>     number_of_objects 4
>     temp_min_distance_group_placement 54
>   endif
>     group_placement_radius 2
>     set_tight_grouping
>     set_gaia_object_only
>   min_distance_group_placement 4
>   min_distance_to_players 36
>   set_circular_placement
>   avoid_forest_zone 2
>   terrain_to_place_on DESERT
> }
>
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
>     percent_chance 75  number_of_objects 1
>     percent_chance 25  number_of_objects 2
>   end_random
>   set_gaia_object_only
>   min_distance_group_placement 1
>   temp_min_distance_group_placement 60
>   avoid_forest_zone 2
>   min_distance_to_players 40
>   set_circular_placement
> }
>
> /* scattered stragglers */
> create_object DLC_DEADTREE {
>   terrain_to_place_on DESERT
>   number_of_objects 20
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 8
>   set_circular_placement
>   min_distance_group_placement 1
>   temp_min_distance_group_placement 12
>   avoid_forest_zone 1
> }
>
> /* birds */
> create_object DLC_VULTURE {
>   number_of_objects 6
>   set_scaling_to_map_size
> }
> ```

**Vitruvius:** The `end_random` that belongs to `start_random` is gone. Each `start_random` needs one after its last chance.

So it should stand:

```rms
create_object WOLF {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  start_random
    percent_chance 33
      min_distance_to_players 30
      max_distance_to_players 33
    percent_chance 33
      min_distance_to_players 34
      max_distance_to_players 37
    percent_chance 34
      min_distance_to_players 37
      max_distance_to_players 40
  end_random
  set_circular_placement
  temp_min_distance_group_placement 15
  avoid_forest_zone 2
}
```

Nothing else here troubles me. Try it in the game.

---

### 975

> **They ask:** Just show me the faulty line and its cure.
>
> > *[Map of 3,243 characters, whole in the lesson itself.]*

**Vitruvius:** Wrong:

```rms
// the outside
```

Right:

```rms
/* the outside */
```

That is a remark as C or XS writes it. Here only `/* ... */` is one, with spaces inside the marks.

---

### 976

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain EVIL_FOG { base_terrain DLC_WATER4 land_percent 100 number_of_clumps 9320 terrain_mask 1 }
>
> create_terrain ROAD_GRAVEL {
>   base_terrain GRAVEL_DEFAULT
>   land_percent 100
>   number_of_clumps 9320
>   height_limits 1 7
>   terrain_mask 2
> }
>
> create_terrain ROAD_GRAVEL {
>   base_terrain ROAD_GRAVEL
>   base_layer GRAVEL_DEFAULT
>   land_percent 100
>   number_of_clumps 9320
>   height_limits 2 7
>   terrain_mask 1
> }
>
> create_terrain WET_GRAVEL {
>   base_terrain GRAVEL_DEFAULT
>   land_percent 20
>   height_limits 0 0
>   number_of_clumps 20
>   spacing_to_other_terrain_types 1
>   set_flat_terrain_only
>   terrain_mask 2
> }
> create_terrain WET_GRAVEL {
>   base_terrain WET_GRAVEL
>   land_percent 100
>   height_limits 0 0
>   number_of_clumps 9320
>   spacing_to_other_terrain_types 2
>   set_flat_terrain_only
> }
>
> create_terrain DLC_DESERTGRAVEL {
>   base_terrain GRAVEL_DEFAULT
>   land_percent 5
>   height_limits 0 0
>   number_of_clumps
>   spacing_to_other_terrain_types 1
>   set_flat_terrain_only
>   terrain_mask 2
> }
> create_terrain DLC_DESERTGRAVEL {
>   base_terrain DLC_ESERTGRAVEL
>   land_percent 100
>   height_limits 0 0
>   number_of_clumps 9320
>   spacing_to_other_terrain_types 1
>   set_flat_terrain_only
> }
>
> // forests
> /*
> #const BUSH_FOREST 89
> create_terrain BUSH_FOREST {
>   base_terrain WET_GRAVEL
>   land_percent 4
>   number_of_clumps 16
>   set_scale_by_groups
>   set_avoid_player_start_areas
> }
> create_terrain BUSH_FOREST {
>   base_terrain GRAVEL_DEFAULT
>   land_percent 4
>   number_of_clumps 16
>   set_scale_by_groups
>   set_avoid_player_start_areas
> }
>
> create_terrain WET_GRAVEL {
>   base_terrain BUSH_FOREST
>   land_percent 100
>   number_of_clumps 9320
>   terrain_mask 1
> }
> */
>
> /* =================================================================================================== */
> <CONNECTION_GENERATION>
>
> accumulate_connections
>
> create_connect_all_lands {
>   replace_terrain BEACH DLC_WETBEACH
>   terrain_size GRAVEL_DEFAULT 999 0
>   terrain_size WET_GRAVEL 999 0
>   terrain_size DLC_DESERTGRAVEL 999 0
> }
>
> /* =================================================================================================== */
>
> /*
> create_object DLC_BAOBABTREE {
>   number_of_objects 9320
>   set_scaling_to_map_size
>   terrain_to_place_on BUSH_FOREST
>   set_gaia_object_only
> }
> */
>
> create_object ROCK_PILE {
>   number_of_objects 2
>   group_variance 2
>   group_placement_radius 2
>   number_of_groups 20
>   terrain_to_place_on DLC_WETBEACH
>   min_distance_group_placement 1
> }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** `number_of_clumps` stands there without its number. It needs one. Which you had, I cannot see; I wrote 10, so change it if you meant another.

```rms
create_terrain DLC_DESERTGRAVEL {
  base_terrain GRAVEL_DEFAULT
  land_percent 5
  height_limits 0 0
  number_of_clumps 10
  spacing_to_other_terrain_types 1
  set_flat_terrain_only
  terrain_mask 2
}
```

**2.** `DLC_ESERTGRAVEL` is a slip for `DLC_DESERTGRAVEL`. Names must be right to the last letter, and the game gives no warning.

```rms
create_terrain DLC_DESERTGRAVEL {
  base_terrain DLC_DESERTGRAVEL
  land_percent 100
  height_limits 0 0
  number_of_clumps 9320
  spacing_to_other_terrain_types 1
  set_flat_terrain_only
}
```

**3.** That is a remark as C or XS writes it. Here only `/* ... */` is one, with spaces inside the marks.

```rms
/* forests */
```

**4.** `create_object ROCK_PILE` has no business in the section before it. Its own heading, `<OBJECTS_GENERATION>`, has been lost.

```rms
<OBJECTS_GENERATION>

/*
create_object DLC_BAOBABTREE {
  number_of_objects 9320
  set_scaling_to_map_size
  terrain_to_place_on BUSH_FOREST
  set_gaia_object_only
}
*/

create_object ROCK_PILE {
  number_of_objects 2
  group_variance 2
  group_placement_radius 2
  number_of_groups 20
  terrain_to_place_on DLC_WETBEACH
  min_distance_group_placement 1
}
```

Everything else may stay as it is. Generate the map and see. I take for granted that `EVIL_FOG`, `WET_GRAVEL`, `ROCK_PILE` are defined in a part you did not send.

---

### 977

> **They ask:** I tidied up my conditions, and now half the map is missing.
>
> ```rms
> <TERRAIN_GENERATION>
> /* PRIMARY PATCH */
>
> if DESERT_MAP
>    create_terrain DESERT
> {
>   base_terrain                   DIRT
>   number_of_clumps               10
>   spacing_to_other_terrain_types 1
>   land_percent                   4
>   set_scale_by_size
> }
> elseif ALPINE_MAP
> create_terrain GRASS3
> {
>   base_terrain                   GRASS2
>   number_of_clumps               16
>   spacing_to_other_terrain_types 1
>   land_percent                   4
>   set_scale_by_size
> }
> elseif FROZEN_MAP
> create_terrain GRASS_SNOW
> {
>   base_terrain                   SNOW
>   number_of_clumps               16
>   spacing_to_other_terrain_types 1
>   land_percent                   4
>   set_scale_by_size
> }
> else
> create_terrain DIRT
> {
>   base_terrain                   GRASS
>   number_of_clumps               10
>   spacing_to_other_terrain_types 1
>   land_percent                   9
>   set_scale_by_size
> }
> ```

**Vitruvius:** `if DESERT_MAP` is opened and never closed: `endif` is missing. Without it the condition goes on, and where it is false the game skips far more than you meant.

The piece mended:

```rms
if DESERT_MAP
   create_terrain DESERT
{
  base_terrain                   DIRT
  number_of_clumps               10
  spacing_to_other_terrain_types 1
  land_percent                   4
  set_scale_by_size
}
elseif ALPINE_MAP
create_terrain GRASS3
{
  base_terrain                   GRASS2
  number_of_clumps               16
  spacing_to_other_terrain_types 1
  land_percent                   4
  set_scale_by_size
}
elseif FROZEN_MAP
create_terrain GRASS_SNOW
{
  base_terrain                   SNOW
  number_of_clumps               16
  spacing_to_other_terrain_types 1
  land_percent                   4
  set_scale_by_size
}
else
create_terrain DIRT
{
  base_terrain                   GRASS
  number_of_clumps               10
  spacing_to_other_terrain_types 1
  land_percent                   9
  set_scale_by_size
}
endif
```

I found nothing else wrong in what you sent.

---

### 978

> **They ask:** The random part of my map is not random.
>
> ```rms
> <OBJECTS_GENERATION>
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
> }
>
> /* far stone */
> create_object STONE {
>   number_of_objects 4
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   start_random
>     percent_chance 50
>       min_distance_to_players 20
>       max_distance_to_players 24
>     percent_chance 50
>       min_distance_to_players 22
>       max_distance_to_players 27
>   end_random
>   set_circular_placement
>   min_distance_group_placement 4
>   max_distance_to_other_zones 4
>   avoid_forest_zone 2
> }
>
> /* sheep - one less because of the the fish */
> create_object TURKEY {
>   number_of_objects 4
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 7
>   max_distance_to_players 8
>   set_circular_placement
>   avoid_forest_zone 2
> }
> create_object DLC_GOOSE {
>   number_of_objects 2
>   number_of_groups 2
>   set_gaia_object_only
>   set_place_for_every_player
>   start_random
>     percent_chance 20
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
> create_object DEER {
>   start_random
>     percent_chance 50  number_of_objects 4
>     percent_chance 50  number_of_objects 3
>   end_random
>   number_of_groups 1
>   group_placement_radius 3
>   set_gaia_object_only
>   set_place_for_every_player
>   avoid_forest_zone 2
>   start random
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
> ```

**Vitruvius:** `start random` must be one word: `start_random`. Cut in two, no lot begins here.

Mended:

```rms
create_object DEER {
  start_random
    percent_chance 50  number_of_objects 4
    percent_chance 50  number_of_objects 3
  end_random
  number_of_groups 1
  group_placement_radius 3
  set_gaia_object_only
  set_place_for_every_player
  avoid_forest_zone 2
  start_random
    percent_chance 20
      min_distance_to_players 14
      max_distance_to_players  17
    percent_chance 20
      min_distance_to_players 18
      max_distance_to_players 21
    percent_chance 20
      min_distance_to_players 21
      max_distance_to_players 24
    percent_chance 20
      min_distance_to_players 24
      max_distance_to_players 27
    percent_chance 20
      min_distance_to_players 27
      max_distance_to_players 30
  end_random
  set_circular_placement
}
```

I have read it, not played it: generate it once and look.

---

### 979

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DLC_MANGROVESHALLOW {
>   base_terrain DLC_JUNGLEGRASS
>   set_avoid_player_start_areas 27
>   land_percent 100
>   number_of_clumps 9320
> }
>
> create_terrain DLC_JUNGLEGRASS {
>   base_terrain DLC_MANGROVESHALLOW
>   spacing_to_other_terrain_types 11
>   land_percent 100
>   number_of_clumps 9320
> }
>
> create_terrain BEACH_SAND {
>   base_terrain DLC_JUNGLEGRASS
>   land_percent 100
>   number_of_clumps 9320
>   set_avoid_player_start_areas 25
> }
> create_terrain DESRT {
>   base_terrain BEACH_SAND
>   land_percent 100
>   number_of_clumps 9320
>   terrain_mask 1
> }
> create_terrain PALM_DESERT {
>   base_terrain BEACH_SAND
>   land_percent 1
>   number_of_clumps 12
>   set_scale_by_groups
>   spacing_to_other_terrain_types 3
>   terrain_mask 2
> }
> }
>
> create_terrain DESERT {
>   base_terrain DLC_JUNGLEGRASS
>   land_percent 100
>   number_of_clumps 9320
>   set_avoid_player_start_areas 23
> }
> create_terrain DIRT2 {
>   base_terrain DLC_JUNGLEGRASS
>   land_percent 100
>   number_of_clumps 9320
>   set_avoid_player_start_areas 21
> }
> create_terrain DIRT2 {
>   base_terrain DLC_JUNGLEGRASS
>   land_percent 100
>   number_of_clumps 9320
>   set_avoid_player_start_areas 18
>   terrain_mask 1
> }
>
> create_terrain WET_BEACH {
>   base_terrain DLC_MANGROVESHALLOW
>   land_percent 14
>   number_of_clumps 46
>   set_scale_by_groups
>   terrain_mask 1
> }
>
> create_terrain DLC_MANGROVEFOREST {
>   base_terrain DLC_MANGROVESHALLOW
>   land_percent 8
>   number_of_clumps 46
>   set_scale_by_groups
>   spacing_to_other_terrain_types 3
> }
>
> /* perfect water*/
> create_terrain WATER {
>   base_terrain DLC_WATER5
>   land_percent 100
>   number_of_clumps 9320
>   terrain_mask 1
>   spacing_to_other_terrain_types 1
> }
> create_terrain WATER {
>   base_terrain DLC_WATER5
>   land_percent 100
>   number_of_clumps 9320
>   spacing_to_other_terrain_types 2
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `DESRT` is a slip for `DESERT`. Names must be right to the last letter, and the game gives no warning.

```rms
create_terrain DESERT {
  base_terrain BEACH_SAND
  land_percent 100
  number_of_clumps 9320
  terrain_mask 1
}
```

**2.** After `create_terrain PALM_DESERT` stands a second `}` that closes nothing. Take it out.

```rms
create_terrain PALM_DESERT {
  base_terrain BEACH_SAND
  land_percent 1
  number_of_clumps 12
  set_scale_by_groups
  spacing_to_other_terrain_types 3
  terrain_mask 2
}
```

**3.** `*/` sticks to the word before it, so the game does not see where the remark ends, and goes on treating the script as remark.

```rms
/* perfect water */
```

Everything else may stay as it is. Generate the map and see. I take for granted that `BEACH_SAND`, `WET_BEACH` are defined in a part you did not send.

---

### 980

> **They ask:** I get the wrong case on some settings.
>
> ```rms
> <LAND_GENERATION>
>   create_land
>   {
>     terrain_type ISLAND_TERRAIN
>     number_of_tiles 256
>     base_size 4
>     top_border 30
>     right_border 30
>     left_border 30
>     bottom_border 30
>     land_position 50 50
>     land_id 420
>     zone 10
>     other_zone_avoidance_distance 8
>   }
>
>   create_land
>   {
>     terrain_type ISLAND_TERRAIN
>     number_of_tiles 256
>     base_size 4
>
>     if CONFINE_ISLANDS
>       top_border 30
>       right_border 30
>       left_border 30
>       bottom_border 30
>     elseif FARCICAL_ISLANDS
>       top_border 35
>       right_border 35
>       left_border 35
>       bottom_border 35
>     else
>       top_border 25
>       right_border 25
>       left_border 25
>       bottom_border 25
>     endif
>
>     land_id 500
>     zone 11
>     other_zone_avoidance_distance 8
>   }
>
>   create_land
>   {
>     terrain_type ISLAND_TERRAIN
>     number_of_tiles 256
>     base_size 4
>
>     if CONFINE_ISLANDS
>       top_border 30
>       right_border 30
>       left_border 30
>       bottom_border 30
>     elseif FARCICAL_ISLANDS
>       top_border 35
>       right_border 35
>       left_border 35
>       bottom_border 35
>     else
>       top_border 25
>       right_border 25
>       left_border 25
>       bottom_border 25
>     endif
>
>     land_id 500
>     zone 12
>     other_zone_avoidance_distance 8
>   }
>
>   if TINY_MAP
>   else
>     create_land
>     {
>       terrain_type ISLAND_TERRAIN
>       number_of_tiles 256
>       base_size 4
>
>       if CONFINE_ISLANDS
>         top_border 30
>         right_border 30
>         left_border 30
>         bottom_border 30
>       else if FARCICAL_ISLANDS
>         top_border 35
>         right_border 35
>         left_border 35
>         bottom_border 35
>       else
>         top_border 25
>         right_border 25
>         left_border 25
>         bottom_border 25
>       endif
>
>       land_id 500
>       zone 13
>       other_zone_avoidance_distance 8
>     }
>   endif
>
>   if TINY_MAP
>   elseif SMALL_MAP
>   else
>     create_land
>     {
>       terrain_type ISLAND_TERRAIN
>       number_of_tiles 256
>       base_size 4
>
>       if CONFINE_ISLANDS
>         top_border 30
>         right_border 30
>         left_border 30
>         bottom_border 30
>       elseif FARCICAL_ISLANDS
>         top_border 35
>         right_border 35
>         left_border 35
>         bottom_border 35
>       else
>         top_border 25
>         right_border 25
>         left_border 25
>         bottom_border 25
>       endif
>
>       land_id 500
>       zone 14
>       other_zone_avoidance_distance 8
>     }
>   endif
> ```

**Vitruvius:** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

The piece mended:

```rms
create_land
{
  terrain_type ISLAND_TERRAIN
  number_of_tiles 256
  base_size 4

  if CONFINE_ISLANDS
    top_border 30
    right_border 30
    left_border 30
    bottom_border 30
  elseif FARCICAL_ISLANDS
    top_border 35
    right_border 35
    left_border 35
    bottom_border 35
  else
    top_border 25
    right_border 25
    left_border 25
    bottom_border 25
  endif

  land_id 500
  zone 13
  other_zone_avoidance_distance 8
}
```

The rest of the piece is sound. The game has the last word. I take for granted that `ISLAND_TERRAIN` is defined in a part you did not send.

---

### 981

> **They ask:** Can you mend this?
>
> ```rms
> <PLAYER_SETUP>
>   effect_amount ADD_ATTRIBUTE SEA_TOWER ATTR_HITPOINTS 750 /* Adds another 500 hitpoints */
>   effect_amount SET_ATTRIBUTE SEA_TOWER ATTR_GARRISON_ARROWS 4 /* Sets the total number of arrows shot to four */
>   effect_amount SET_ATTRIBUTE SEA_TOWER ATTR_MAX_DUP_MISSILES 4 /* Sets the maximum number of arrows to four */
>   effect_amount SET_ATTRIBUTE SEA_TOWER ATTR_PROJECTILE_INTELLIGENCE 2 /* Missed shots do full damage */
>   effect_amount SET_ATTRIBUTE SEA_TOWER ATTR_MIN_RANGE 0 /* Removes the minimum range to avoid camping under it */
>   effect_amount SET_ATTRIBUTE SEA_TOWER ATTR_ACCURACY_PERCENT 75 /* Sets accuracy to slightly below maximum */
>   effect_percent ADD_ATTRIBUTE SEA_TOWER ATTR_ATTACK_DISPERSION 25 /* Allows missed shots to diverse more
>   effect_amount SET_ATTRIBUTE SEA_TOWER ATTR_HIT_MODE 1 /* Will collide with anything damagable in its path */
>
> <LAND_GENERATION>
>   base_terrain BASE_TERRAIN
>   enable_waves 0
>
>   create_land
>   {
>     terrain_type TERRAIN_SHALLOWS
>     land_percent 100
>     base_size 4
>
>     if TINY_MAP
>       top_border 23
>       left_border 23
>       right_border 23
>       bottom_border 23
>     elseif SMALL_MAP
>       top_border 23
>       left_border 23
>       right_border 23
>       bottom_border 23
>     elseif MEDIUM_MAP
>       top_border 21
>       left_border 21
>       right_border 21
>       bottom_border 21
>     elseif LARGE_MAP
>       top_border 20
>       left_border 20
>       right_border 20
>       bottom_border 20
>     elseif HUGE_MAP
>       top_border 18
>       left_border 18
>       right_border 18
>       bottom_border 18
>     elseif GIGANTIC_MAP
>       top_border 17
>       left_border 17
>       right_border 17
>       bottom_border 17
>     elseif LUDIKRIS_MAP
>       top_border 17
>       left_border 17
>       right_border 17
>       bottom_border 17
>     endif
>
>     land_position 50 50
>     land_id 420
>   }
>
>   create_player_lands
>   {
>     terrain_type SPAWN_TERRAIN
>     number_of_tiles 984
>     base_size 13
>     clumping_factor 15
>     zone 20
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
>       circle_radius 36 6
>     endif
>   }
> ```

**Vitruvius:** This remark is never closed. To the game everything after `/*` is remark until its own `*/` comes, so the script after it is not read.

Here it is as it should be:

```rms
/* Allows missed shots to diverse more */
```

The rest is in order. I take for granted that `BASE_TERRAIN`, `TERRAIN_SHALLOWS`, `SPAWN_TERRAIN` are defined in a part you did not send.

---

### 982

> **They ask:** Give me a full list of what is broken, and the cure for each.
>
> > *[Map of 3,594 characters, whole in the lesson itself.]*

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

```rms
elseif 8_PLAYER_GAME
```

**2.** There is one `}` too many: the block of `create_land` is already closed when it comes.

```rms
create_land
{
  terrain_type SPAWN_TERRAIN
  land_percent SPAWN_TILES
  base_size 0

  if 4_PLAYER_GAME
    if LOCH_ORIENTATION_B
      land_position 57 67
    elseif LOCH_ORIENTATION_A
      land_position 33 57
    endif
  elseif 5_PLAYER_GAME
    if TWO_A
      if LOCH_ORIENTATION_B
        land_position 60 60
      elseif LOCH_ORIENTATION_A
        land_position 40 60
      endif
    elseif TWO_B
      if LOCH_ORIENTATION_B
        land_position 40 40
      elseif LOCH_ORIENTATION_A
        land_position 60 40
      endif
    endif
  elseif 6_PLAYER_GAME
    if LOCH_ORIENTATION_B
      land_position 60 60
    elseif LOCH_ORIENTATION_A
      land_position 40 60
    endif
  elseif 7_PLAYER_GAME
    if TWO_A
      if LOCH_ORIENTATION_B
        land_position 75 45
      elseif LOCH_ORIENTATION_A
        land_position 55 75
      endif
    elseif TWO_B
      if LOCH_ORIENTATION_B
        land_position 25 55
      elseif LOCH_ORIENTATION_A
        land_position 45 25
      endif
    endif
  elseif 8_PLAYER_GAME
    if LOCH_ORIENTATION_B
      land_position 65 55
    elseif LOCH_ORIENTATION_A
      land_position 45 65
    endif
  endif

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

The rest is in order. I take for granted that `SPAWN_TERRAIN`, `SPAWN_TILES` are defined in a part you did not send.

---

### 983

> **They ask:** Debug this piece of a random map script.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object STONE
> {
> number_of_objects 5
> group_placement_radius 3
> set_tight_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 14
> max_distance_to_players 19
> min_distance_group_placement 9
> max_distance_to_other_zones 7
> }
>
> create_object RELIC
> {
> number_of_objects 1
> number_of_groups 10
> group_placement_radius 3
> set_tight_grouping
> set_gaia_object_only
> min_distance_group_placement 2
> temp_min_distance_group_placement 10
> terrain_to_place_on SNOW
> }
>
> create_object SHORE_FISH
> {
> number_of_objects 40
> set_scaling_to_map_size
> set_gaia_object_only
> temp_min_distance_group_placement 3
> min_distance_group_placement 3
> }
>
> create_object DORADO
> {
> number_of_objects 25
> set_scaling_to_map_size
> set_gaia_object_only
> temp_min_distance_group_placement 5
> min_distance_group_placement 3
> terrain_to_place_on MED_WATER
> }
>
> create_object GOLD
> {
> number_of_objects 7
> number_of_groups 3
> group_placement_radius 2
> set_tight_grouping
> set_gaia_object_only
> min_distance_group_placement 5
> temp_min_distance_group_placement 7
> set_scaling_to_map_size
> terrain_to_place_on SNOW
> }
>
> create_object STONE
> {
> number_of_objects 4
> number_of_groups 2
> group_placement_radius 2
> set_tight_grouping
> set_gaia_object_only
> min_distance_group_placement 5
> temp_min_distance_group_placement 8
> set_scaling_to_map_size
> terrain_to_place_on SNOW
> }
>
>
> create_elevation 7
> {
> base_terrain GRASS3
> number_of_tiles 9999
> number_of_clumps 9999
> }
>
> <CONNECTION_GENERATION>
>
> create_connect_all_lands
> {
> replace_terrain WATER SHALLOW
> replace_terrain MED_WATER SHALLOW
> replace_terrain DEEP_WATER SHALLOW
> terrain_cost WATER 4
> terrain_cost MED_WATER 4
> terrain_cost DEEP_WATER 4
> terrain_size WATER 1 0
> terrain_size MED_WATER 1 0
> terrain_size DEEP_WATER 1 0
> }
> ```

**Vitruvius:** The heading `<ELEVATION_GENERATION>` is missing before `create_elevation 7`. Each command belongs to its section, and without the heading this one stands in the section above.

So it should stand:

```rms
<ELEVATION_GENERATION>

create_elevation 7
{
base_terrain GRASS3
number_of_tiles 9999
number_of_clumps 9999
}
```

Everything else may stay as it is. Generate the map and see.

---

### 984

> **They ask:** Find the bug in this.
>
> ```rms
> <TERRAIN_GENERATION>
> #include_drs F_ColorCorrection.inc
>
> create_terrain WOODIES_B
> {
>   base_terrain                   LAYER_C
>   spacing_to_other_terrain_types 2
>   land_percent                   2
>   number_of_clumps               7 /* originally 3 6 */
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> #define WMASK_VODA
> #include_drs F_WaterMasking.inc
>
> /* PRIMARY FOREST */
>
>   create_terrain WOODIES
> {
>   base_terrain                   LAYER_A
>   spacing_to_other_terrain_types 2
>     if TINY_MAP
>   land_percent                   4
>   number_of_clumps               8
>   elseif SMALL_MAP
>   land_percent                   4
>   number_of_clumps               9
>   elseif MEDIUM_MAP
>   land_percent                   5
>   number_of_clumps               10
>   elseif LARGE_MAP
>   land_percent                   5
>   number_of_clumps               12
>   elseif LUDIKRIS_MAP
>   land_percent                   7
>   number_of_clumps               14
>   else
>   land_percent                   5
>   number_of_clumps               12
>   endif
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> /* PRIMARY PATCH */
>
>    create_terrain LAYER_B
> {
>   base_terrain                   LAYER_A
>   number_of_clumps               16
>   spacing_to_other_terrain_types 0
>   land_percent                   20
>   set_scale_by_size
>   terrain_mask 1
> }
>
> /* SECONDARY FOREST */
>
> /*
> create_terrain WOODIES_B
> {
>   base_terrain                   LAYER_A
>   spacing_to_other_terrain_types 3
>   land_percent                   1
>   number_of_clumps               3
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> */
>
> /* SECONDARY PATCH */
>
>    create_terrain LAYER_C
> {
>   base_terrain                   LAYER_A
>   number_of_clumps               24
>   spacing_to_other_terrain_types 0
>   land_percent                   2
>   set_scale_by_size
>   terrain_mask 1
> }
>
> /* PATCHING STARTING ISLANDS */
>
>    create_terrain LAYER_B
> {
>   base_terrain                   LAYER_C
>   number_of_clumps               16
>   spacing_to_other_terrain_types 0
>   land_percent                   4
>   set_scale_by_size
>   terrain_mask 2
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
>   terrain_mask 1
> }
> ```

**Vitruvius:** I find no fault in it: every one of the 6 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. If the map still misbehaves, the cause lies in another part: send me that one too.

---

### 985

> **They ask:** I set the size in two ways, to be sure. Is that good?
>
> ```rms
> <TERRAIN_GENERATION>
> if DESERT_MAP
>    create_terrain DESERT
> {
>   base_terrain                   DIRT
>   number_of_clumps               14
>   spacing_to_other_terrain_types 0
>   land_percent                   8
>   set_scale_by_size
> }
> elseif FROZEN_MAP
>    create_terrain SNOW
> {
>   base_terrain                   GRASS
>   number_of_clumps               20
>   spacing_to_other_terrain_types 0
>   land_percent                   12
>   number_of_tiles 200
>   set_scale_by_size
> }
> else
>   create_terrain DIRT
> {
>   base_terrain                   GRASS
>   number_of_clumps               10
>   spacing_to_other_terrain_types 0
>   land_percent                   12
>   set_scale_by_size
> }
> endif
> ```

**Vitruvius:** You give the size of `create_terrain SNOW` twice, once in percent and once in tiles. Only one of them may stand there.

Here it is as it should be:

```rms
create_terrain SNOW
{
  base_terrain                   GRASS
  number_of_clumps               20
  spacing_to_other_terrain_types 0
  land_percent                   12
  set_scale_by_size
}
```

I found nothing else wrong in what you sent.

---

### 986

> **They ask:** I deleted something by accident, and I do not know what.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain SALT_TERRAIN
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 1
>   }
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain SALT_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 2
>   }
>
>   create_terrain TERRAIN_SHALLOWS
>   {
>     base_terrain SALT_TERRAIN
>     number_of_tiles 180
>     number_of_clumps 180
>     set_scale_by_groups
>     beach_terrain BEACH_TERRAIN
>   }
>
>   create_terrain TERRAIN_SHALLOWS
>   {
>     base_terrain SALT_TERRAIN
>     number_of_tiles 180
>     number_of_clumps 180
>     set_scale_by_groups
>     terrain_mask 1
>
>   create_terrain PLACEHOLDER_TERRAIN
>   {
>     base_terrain FIRST_TRANSITION
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 3
>     beach_terrain BEACH_TERRAIN
>   }
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain FIRST_TRANSITION
>     land_percent 2
>     number_of_clumps 32
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain FIRST_TRANSITION
>   {
>     base_terrain PLACEHOLDER_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     beach_terrain BEACH_TERRAIN
>   }
> ```

**Vitruvius:** A `}` has been lost at the end of `create_terrain TERRAIN_SHALLOWS`. Every `{` needs its partner, and here the next command begins while the block is still open.

Put this in its place:

```rms
create_terrain TERRAIN_SHALLOWS
{
  base_terrain SALT_TERRAIN
  number_of_tiles 180
  number_of_clumps 180
  set_scale_by_groups
  terrain_mask 1
}
```

Nothing else here troubles me. Try it in the game. I take for granted that `SALT_TERRAIN`, `BASE_TERRAIN`, `TERRAIN_SHALLOWS`, `BEACH_TERRAIN`, `FIRST_TRANSITION` are defined in a part you did not send.

---

### 987

> **They ask:** Give me a full list of what is broken, and the cure for each.
>
> > *[Map of 4,495 characters, whole in the lesson itself.]*

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** The chances add up to only 90. In the rest of the games none of them is drawn. Together they should make 100, so I raised the first of them.

```rms
start_random
  percent_chance 30  #define OFFSET00
  percent_chance 15  #define OFFSET10
  percent_chance 5  #define OFFSET20
  percent_chance 5  #define OFFSET30
  percent_chance 5  #define OFFSET40
  percent_chance 10  #define OFFSET50
  percent_chance 5  #define OFFSET60
  percent_chance 5  #define OFFSET70
  percent_chance 5  #define OFFSET80
  percent_chance 15  #define OFFSET90
end_random
```

**2.** The `end_random` that belongs to `start_random` is gone. Each `start_random` needs one after its last chance.

```rms
start_random
  percent_chance 40  #define ISLAND1 #define ISLAND2
  percent_chance 40  #define ISLAND3 #define ISLAND4
  percent_chance 20  #define 4ISLANDS
end_random
```

I found nothing else wrong in what you sent. I take for granted that `FORTRESS_CASTLE`, `CITY_WALL`, `SEA_WALL` are defined in a part you did not send.

---

### 988

> **They ask:** The word is spelled right, I checked it, and still it does nothing.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain DLC_ROCK
> {
>   base_terrain LAYER_C
>   land_percent 100
>   number_of_clumps 100
>   height_limits 0 4
> }
>
>   create_terrain DLC_ROCK
> {
>   base_terrain LAYER_C
>   land_percent 100
>   number_of_clumps 100
>   height_limits 0 4
> }
>
>   create_terrain DLC_ROCK
> {
>   base_terrain LAYER_C
>   land_percent 100
>   number_of_clumps 100
>   height_limits 0 4
> }
>
>   create_terrain GRASS3
> {
>   base_terrain DLC_ROCK
>   land_percent 100
>   number_of_clumps 100
>   height_limits 4 7
>   terrain_mask 2
> }
>
>   create_terrain DLC_DRYGRASS
> {
>   base_terrain LAYER_A
>   land_percent 20
>   number_of_clumps 9
>   terrain_mask 1
>   set_scale_by_groups
> }
>
>   create_terrain LEAVES
> {
>   base_terrain GRASS
>   land_percent 3
>   number_of_clumps 20
>   terrain_mask 1
>   set_scale_by_groups
> }
>
>   create_terrain LAYER_G
> {
>   base_terrain DLC_ROCK
>   land_percent 100
>   number_of_clumps 100
>   height_limits 0 0
>   terrain_mask 2
> }
>
>   create_terrain LAYER_G
> {
>   base_terrain DLC_ROCK
>   land_percent 100
>   number_of_clumps 100
>   height_limits 0 0
>   terrain_mask 2
> }
>
>   create_terrain LAYER_G
> {
>   base_terrain DLC_ROCK
>   land_percent 100
>   number_of_clumps 100
>   height_limits 0 0
>   terrain_mask 2
> }
>
>   create_terrain LAYER_G
> {
>   base_terrain DLC_ROCK
>   land_percent 100
>   number_of_clumps 100
>   height_limits 0 0
>   terrain_mask 2
> }
>
>   create_terrain LAYER_G
> {
>   base_terrain DLC_ROCK
>   land_percent 100
>   Number_of_clumps 100
>   height_limits 0 0
>   terrain_mask 2
> }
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
>
> #define GNR_STARTGOLD66M
> #define GNR_SPLITSTARTGOLDS
>
> #define GNR_GIVEHERD_A
> #define GNR_GIVEHERD_B
>
> #define GNR_HERD4CLASSIC_A
> #define GNR_HERD22CLASSIC_B
> ```

**Vitruvius:** `Number_of_clumps` has capitals, and this language tells large letters from small ones. Commands are written small: `number_of_clumps`.

Here it is as it should be:

```rms
create_terrain LAYER_G
{
  base_terrain DLC_ROCK
  land_percent 100
  number_of_clumps 100
  height_limits 0 0
  terrain_mask 2
}
```

I have read it, not played it: generate it once and look. I take for granted that `LAYER_G` is defined in a part you did not send.

---

### 989

> **They ask:** Just show me the faulty line and its cure.
>
> ```rms
> <ELEVATION_GENERATION>
> #define GNRELEV_HEIGHT04
> #define GNRELEV_INTENSITY_D
> #define GNRELEV_LAY_D
>
> #include_drs GeneratingElevation.inc
>
> /* ****************************************************** */
>
> <CONNECTION_GENERATION>
>
> if AMAZTUN_FFA
>
> create_connect_to_nonplayer_land
> {
>   replace_terrain WOODIES  LAYER_A
>   terrain_cost    WOODIES   9 /* rasied from 4 */
>   terrain_cost    LAYER_C   1
>   terrain_size    WOODIES    6       0
> }
>
> else
>
> create_connect_all_players_land
> {
>   replace_terrain WOODIES  LAYER_A
>   terrain_cost    WOODIES   9
>   terrain_cost    LAYER_C   1
>   if TINY_MAP
>   terrain_size    WOODIES    7       0
>   else
>   terrain_size    WOODIES    6       0
>   endif
> }
>
> endif
>
> create_connect_teams_lands
> {
>   replace_terrain LAYER_A  CESTA
>   replace_terrain LAYER_B  CESTA
>   replace_terrain LAYER_C  CESTA
>   replace_terrain WOODIES   CESTA
>   replace_terrain WOODIES_B  CESTA
>   replace_terrain VODA  MELCINA
>   replace_terrain MED_WATER     MELCINA
>   terrain_cost    VODA  7
>   terrain_cost    MED_WATER     7
>   terrain_cost    ICE           7
>   terrain_cost    WOODIES  7
>   terrain_cost    WOODIES_B    7
>   terrain_cost    LAYER_A  2
>   terrain_ocst    LAYER_B  2
>   terrain_cost    LAYER_C  2
>   terrain_cost    BEACH         4
>   terrain_cost    CESTA   1
> if LUDIKRIS_MAP
>   terrain_size    VODA    3  1
>   terrain_size    MED_WATER     3       1
>   terrain_size    ICE           3       1
>   terrain_size    LAYER_A  3       0
>   terrain_size    LAYER_B  3       0
>   terrain_size    LAYER_C  3       0
>   terrain_size    WOODIES   3       0
>   terrain_size    WOODIES_B  3       0
> else
>   terrain_size    VODA  2       1
>   terrain_size    MED_WATER     2       1
>   terrain_size    ICE           2       1
>   terrain_size    LAYER_A  1       0
>   terrain_size    LAYER_B  1       0
>   terrain_size    LAYER_C  1       0
>   terrain_size    WOODIES   1       0
>   terrain_size    WOODIES_B  1       0
> endif
> }
> ```

**Vitruvius:** Wrong:

```rms
terrain_ocst    LAYER_B  2
```

Right:

```rms
terrain_cost    LAYER_B  2
```

`terrain_ocst` is no command; the name is `terrain_cost`. The game says nothing about it: it passes over the word, and the setting is lost.

---

### 990

> **They ask:** Can you mend this?
>
> ```rms
> <PLAYER_SETUP>
> grouped_by_team
>
> <LAND_GENERATION>
>
> base_terrain DESERT
>
> create_player_lands
> {
>   land_id 2
> terrain_type GRASS
> land_percent 11
> base_size 10
> set_zone_by_team
> other_zone_avoidance_distance 14
> bottom_border 2
> top_border 2
> left_border 2
> right_border 2hc
> }
>
> create_land
> {
> terrain_type DIRT3
> land_percent 70
> base_size 8
> base_elevation 3
> other_zone_avoidance_distance 14
> bottom_border 9
> top_border 9
> left_border 9
> right_border 9
> }
>
> <TERRAIN_GENERATION>
>
> create_terrain SHALLOW
> {
> base_terrain DESERT
> land_percent 100
> number_of_clumps 100
> height_limits 0 0
> spacing_to_other_terrain_types 1
> }
>
> create_terrain SHALLOW
> {
> base_terrain DESERT
> land_percent 100
> number_of_clumps 100
> height_limits 0 0
> spacing_to_other_terrain_types 1
> }
>
> create_terrain FOREST
> {
> base_terrain DIRT3
> land_percent 5
> number_of_clumps 12
> clumping_factor 25
> spacing_to_other_terrain_types 4
> set_avoid_player_start_areas
> set_scale_by_groups
> }
> ```

**Vitruvius:** `land_id` inside `create_player_lands` is the cause. A land with an id no longer counts as the land of a player, so what is placed with `set_place_for_every_player` is not placed, the Town Centers too. Give ids only to lands made with `create_land`.

The piece mended:

```rms
create_player_lands
{
terrain_type GRASS
land_percent 11
base_size 10
set_zone_by_team
other_zone_avoidance_distance 14
bottom_border 2
top_border 2
left_border 2
right_border 2hc
}
```

Everything else may stay as it is. Generate the map and see.

---

### 991

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object DLC_COW {
>   number_of_clumps 6
>   terrain_to_place_on GRASS
>   number_of_groups 999
>   temp_min_distance_group_placement 16
>   min_distance_group_placement 1
>   }
>
> create_object DLC_GOAT {
>   terrain_to_place_on DESERT
>   number_of_groups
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
>   number_of_objects 2
>   group_variance 2
>   group_placement_radius 3
> }
> temp_min_distance_group_placement 20
>
> // birds
> create_object HAWK {
>   number_of_objects 6
>   set_scaling_to_map_size
> }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** `number_of_clumps 6` has no meaning inside `create_object`. It belongs in `create_terrain` or `create_elevation`. Here the game passes over it, so I took it out.

```rms
create_object DLC_COW {
  terrain_to_place_on GRASS
  number_of_groups 999
  temp_min_distance_group_placement 16
  min_distance_group_placement 1
  }
```

**2.** The value after `number_of_groups` is missing. A word that waits for a number may not stand alone. The number itself is lost, so 999 is my choice and not my knowledge.

```rms
create_object DLC_GOAT {
  terrain_to_place_on DESERT
  number_of_groups 999
  temp_min_distance_group_placement 22
  min_distance_group_placement 1
  }
```

**3.** The block of `create_object DLC_OSTRICH` is closed one line too early, and `temp_min_distance_group_placement 20` is left outside. A setting counts only between the braces.

```rms
create_object DLC_OSTRICH {
  terrain_to_place_on DESERT
  number_of_groups 999
  number_of_objects 2
  group_variance 2
  group_placement_radius 3
  temp_min_distance_group_placement 20
  }
```

**4.** That is a remark as C or XS writes it. Here only `/* ... */` is one, with spaces inside the marks.

```rms
/* birds */
```

Everything else may stay as it is. Generate the map and see.

---

### 992

> **They ask:** The players have no Town Center any more! I only gave their lands a number.
>
> ```rms
> <LAND_GENERATION>
> create_player_lands {
>   land_id 6
>   terrain_type DIRT2
>   land_percent 22
>   base_size 9
>   border_fuzziness 75
>   other_zone_avoidance_distance 14
>   clumping_factor 15
>   left_border 2
>   right_border 2
>   top_border 2
>   bottom_border 2
>  }
>
> /* additional oases; scaled to map size */
> create_land {
>   terrain_type DIRT3
>   land_percent 3
>   base_size 9
>   border_fuzziness 20
>   other_zone_avoidance_distance 10
>   clumping_factor 12
>   zone 2
> }
>
> if SMALL_MAP  #define OASIS_3
> elseif MEDIUM_MAP  #define OASIS_3  #define OASIS_4
> elseif LARGE_MAP  #define OASIS_3  #define OASIS_4  #define OASIS_5
> elseif HUGE_MAP  #define OASIS_3  #define OASIS_4  #define OASIS_5  #define OASIS_6
> elseif GIGANTIC_MAP  #define OASIS_3  #define OASIS_4 #define OASIS_5  #define OASIS_6  #define OASIS_7
> elseif LUDIKRIS_MAP  #define OASIS_3  #define OASIS_4  #define OASIS_5  #define OASIS_6  #define OASIS_7  #define OASIS_8
> endif
> ```

**Vitruvius:** `land_id` inside `create_player_lands` is the cause. A land with an id no longer counts as the land of a player, so what is placed with `set_place_for_every_player` is not placed, the Town Centers too. Give ids only to lands made with `create_land`.

Here it is as it should be:

```rms
create_player_lands {
  terrain_type DIRT2
  land_percent 22
  base_size 9
  border_fuzziness 75
  other_zone_avoidance_distance 14
  clumping_factor 15
  left_border 2
  right_border 2
  top_border 2
  bottom_border 2
 }
```

I have read it, not played it: generate it once and look.

---

### 993

> **They ask:** Is anything wrong here?
>
> ```rms
> <LAND_GENERATION>
> base_terrain VODA
>
> create_player_lands
> {
>   terrain_type                     LAYER_A
>   land_percent                     95
>   base_size                        11
> start_random
>   percent_chance 50
>     left_border                    8
>     right_border                   8
>     top_border                     8
>     bottom_border                  8
> #define RIVERAROUND
>   percent_chance 50
> end_random
> border_fuzziness                   7
> other_zone_avoidance_distance      5
> clumping_factor                    15
> }
>
> if RIVERAROUND
> else
> enable_waves 0
> endif
>
> /* BONUS ISLAND */
>
> create_land
> {
>     terrain_type                     LAYER_A
>   land_percent                     1
>   border_fuzziness                 10
>   other_zone_avoidance_distance    7
>   land_id                          20
>   left_border                      25
>   right_border                     25
>   top_border                       25
>   bottom_border                    25
> }
> ```

**Vitruvius:** I find no fault in it: every one of the 2 blocks is closed, each `if` has its `endif` and the lots are closed and make a full hundred, and every command is spelled rightly and stands where it belongs. So I change nothing. I will not invent a fault to please you.

---

### 994

> **They ask:** The lots do not fall as I expect.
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

Put this in its place:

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

I found nothing else wrong in what you sent.

---

[Next page](wounds_v1_35.md)
