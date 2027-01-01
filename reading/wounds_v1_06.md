# Bug and cure: real maps, broken and mended, page 6 of 35

### 162

> **They ask:** Give me a full list of what is broken, and the cure for each.
>
> ```rms
> <LAND_GENERATION>
>   base_terrain WATER_SHALLOW
>
>   create_land
>   {
>     terrain_type SHALLOWS
>     land_percent 1000
>     base_size 2
>     clumping_factor 15
>     top_border 44
>     left_border 44
>     right_border 44
>     bottom_border 44
>     land_position 50 50
>     land_id 420
>   }
>
>   create_player_lands
>   {
>     terrain_type COASTAL_TERRAIN
>     land_percent 100
>     base_size 4
>     clumping_factor 15
>     top_border 12
>     left_border 12
>     right_border 12
>     bottom_border 12
>     border_fuzziness 6
>
>     if MAPSIZE_MINI
>       circle_radius 27 0
>     elseif MAPSIZE_TINY
>       circle_radius 28 0
>     elseif MAPSIZE_SMALL
>       circle_radius 28 0
>     elseif MAPSIZE_MEDIUM
>       circle_radius 29 0
>     elseif MAPSIZE_NORMAL
>       circle_radius 30 0
>     elseif MAPSIZE_LARGE
>       circle_radius 31 0
>     elseif MAPSIZE_HUGE
>       circle_radius 32 0
>     elseif MAPSIZE_GIANT
>       circle_radius 33 0
>     elseif MAPSIZE_MASSIVE
>       circle_radius 33 0
>     elseif MAPSIZE_ENORMOUS
>       circle_radius 33 0
>     elseif MAPSIZE_COLOSSAL
>       circle_radius 33 0
>     elseif MAPSIZE_INCREDIBLE
>       circle_radius 33 0
>     else if MAPSIZE_MONSTROUS
>       circle_radius 33 0
>     elseif MAPSIZE_LUDICROUS
>       circle_radius 33 0
>     endif
>   }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `land_percent 1000` is more than the whole map. The value goes from 0 to 100. I suppose a zero slipped in, and wrote 100; look whether that is what you wanted.

```rms
create_land
{
  terrain_type SHALLOWS
  land_percent 100
  base_size 2
  clumping_factor 15
  top_border 44
  left_border 44
  right_border 44
  bottom_border 44
  land_position 50 50
  land_id 420
}
```

**2.** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

```rms
create_player_lands
{
  terrain_type COASTAL_TERRAIN
  land_percent 100
  base_size 4
  clumping_factor 15
  top_border 12
  left_border 12
  right_border 12
  bottom_border 12
  border_fuzziness 6

  if MAPSIZE_MINI
    circle_radius 27 0
  elseif MAPSIZE_TINY
    circle_radius 28 0
  elseif MAPSIZE_SMALL
    circle_radius 28 0
  elseif MAPSIZE_MEDIUM
    circle_radius 29 0
  elseif MAPSIZE_NORMAL
    circle_radius 30 0
  elseif MAPSIZE_LARGE
    circle_radius 31 0
  elseif MAPSIZE_HUGE
    circle_radius 32 0
  elseif MAPSIZE_GIANT
    circle_radius 33 0
  elseif MAPSIZE_MASSIVE
    circle_radius 33 0
  elseif MAPSIZE_ENORMOUS
    circle_radius 33 0
  elseif MAPSIZE_COLOSSAL
    circle_radius 33 0
  elseif MAPSIZE_INCREDIBLE
    circle_radius 33 0
  elseif MAPSIZE_MONSTROUS
    circle_radius 33 0
  elseif MAPSIZE_LUDICROUS
    circle_radius 33 0
  endif
}
```

The rest is in order. I take for granted that `COASTAL_TERRAIN` is defined in a part you did not send.

---

### 163

> **They ask:** check this please
>
> > *[Map of 4,555 characters, whole in the lesson itself.]*

**Vitruvius:** Name and number have changed places. First comes the name: `#const REED_TREE 1350`.

Mended:

```rms
#const REED_TREE 1350
```

The rest is in order.

---

### 164

> **They ask:** I think there is a mistake in this part. Where?
>
> > *[Map of 3,086 characters, whole in the lesson itself.]*

**Vitruvius:** Nothing is broken here: every one of the 3 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. So I change nothing. I will not invent a fault to please you.

---

### 165

> **They ask:** The word is spelled right, I checked it, and still it does nothing.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain LAYER_A
> {
> base_terrain LAYER_C
> spacing_to_other_terrain_types 0
> land_percent 100
> number_of_clumps 1000
> }
>
> create_terrain LAYER_A
> {
> base_terrain LAYER_C
> spacing_to_other_terrain_types 0
> land_percent 100
> number_of_clumps 1000
> }
>
> create_terrain LAYER_A
> {
> Base_terrain LAYER_C
> spacing_to_other_terrain_types 0
> land_percent 100
> number_of_clumps 1000
> }
>
> create_terrain WOODIES_B
> {
> base_terrain LAYER_B
> spacing_to_other_terrain_types 5
> land_percent 1
> number_of_clumps 3
> set_avoid_player_start_areas
> set_scale_by_groups
> }
>
> create_terrain WOODIES
> {
> base_terrain LAYER_A
> land_percent 60
> number_of_clumps 9999
> set_avoid_player_start_areas 20
> set_scale_by_groups
> spacing_to_other_terrain_types 3
> }
>
> create_terrain LAYER_C
> {
> base_terrain LAYER_A
> number_of_clumps 12
> spacing_to_other_terrain_types 0
> land_percent 10
> set_scale_by_groups
> }
> ```

**Vitruvius:** `Base_terrain` has capitals, and this language tells large letters from small ones. Commands are written small: `base_terrain`.

Put this in its place:

```rms
create_terrain LAYER_A
{
base_terrain LAYER_C
spacing_to_other_terrain_types 0
land_percent 100
number_of_clumps 1000
}
```

The rest of the piece is sound. The game has the last word.

---

### 166

> **They ask:** Everything after a certain point is missing on the map, though each block looks right.
>
> > *[Map of 3,363 characters, whole in the lesson itself.]*

**Vitruvius:** The heading `<ELEVATION_GENERATION>` is missing before `create_elevation 5`. Each command belongs to its section, and without the heading this one stands in the section above.

So it should stand:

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

Everything else may stay as it is. Generate the map and see. I take for granted that `BASE_TERRAIN`, `SPAWN_TERRAIN` are defined in a part you did not send.

---

### 167

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <OBJECTS_GENERATION>
> if DEATH_MATCH
> else
>
> create_object DLC_MANGROVE_TREE
> {
>   number_of_objects          3
>   number_of_groups        999
>   temp_min_distance_group_placement 16
>   set_tight grouping
>   set_gaia_object_only
>   set_scaling_to_map_size
>   if EMPIRE_WARS
>   min_distance_to_players    35
>   else
>   min_distance_to_players    8
>   endif
>   avoid_actor_area 12
>   avoid_actor_area 14
>   avoid_actor_area 149
>   avoid_actor_area 61
>   avoid_actor_area 62
>   avoid_actor_area 63
>   avoid_actor_area 65
>   avoid_actor_area 66
>   avoid_actor_area 67
>   terrain_to_place_on DLC_MANGROVESHALLOW
>
>   avoid_forest_zone 2
>
> }
>
> create_object DLC_RAINTREE
> {
>   number_of_objects          34
>   set_gaia_object_only
>   set_scaling_to_map_size
>   if EMPIRE_WARS
>   min_distance_to_players    35
>   else
>   min_distance_to_players    8
>   endif
>   avoid_actor_area 12
>   avoid_actor_area 14
>   avoid_actor_area 149
>   avoid_actor_area 61
>   avoid_actor_area 62
>   avoid_actor_area 63
>   avoid_actor_area 65
>   avoid_actor_area 66
>   avoid_actor_area 67
>   terrain_to_place_on LAYER_A
>
>   avoid_forest_zone 2
>
> }
> }
>
> endif
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `set_tight grouping` must be one word: `set_tight_grouping`. Cut in two, it is no command, and the setting is lost.

```rms
create_object DLC_MANGROVE_TREE
{
  number_of_objects          3
  number_of_groups        999
  temp_min_distance_group_placement 16
  set_tight_grouping
  set_gaia_object_only
  set_scaling_to_map_size
  if EMPIRE_WARS
  min_distance_to_players    35
  else
  min_distance_to_players    8
  endif
  avoid_actor_area 12
  avoid_actor_area 14
  avoid_actor_area 149
  avoid_actor_area 61
  avoid_actor_area 62
  avoid_actor_area 63
  avoid_actor_area 65
  avoid_actor_area 66
  avoid_actor_area 67
  terrain_to_place_on DLC_MANGROVESHALLOW

  avoid_forest_zone 2

}
```

**2.** There is one `}` too many: the block of `create_object DLC_RAINTREE` is already closed when it comes.

```rms
create_object DLC_RAINTREE
{
  number_of_objects          34
  set_gaia_object_only
  set_scaling_to_map_size
  if EMPIRE_WARS
  min_distance_to_players    35
  else
  min_distance_to_players    8
  endif
  avoid_actor_area 12
  avoid_actor_area 14
  avoid_actor_area 149
  avoid_actor_area 61
  avoid_actor_area 62
  avoid_actor_area 63
  avoid_actor_area 65
  avoid_actor_area 66
  avoid_actor_area 67
  terrain_to_place_on LAYER_A

  avoid_forest_zone 2

}
```

Nothing else here troubles me. Try it in the game.

---

### 168

> **They ask:** Did I define this rightly?
>
> > *[Map of 4,560 characters, whole in the lesson itself.]*

**Vitruvius:** Name and number have changed places. First comes the name: `#const FROZEN_SHORE 37`.

Put this in its place:

```rms
#const FROZEN_SHORE 37
```

The rest of the piece is sound. The game has the last word.

---

### 169

> **They ask:** Only the wrong line and the right one, please.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain SPAWN_BLEND_B
>   {
>     base_terrain SPAWN_TERRAIN
>     number_of_tiles (106 * PLAYER_COUNT)
>     number_of_clumps (6 * PLAYER_COUNT)
>     terrain_mask 2
>   }
>
>   create_terrain SPAWN_BLEND_C
>   {
>     base_terrain SPAWN_TERRAIN
>     number_of_tiles (88 * PLAYER_COUNT)
>     number_of_clumps (10 * PLAYER_COUNT)
>     terrain_mask 1
>   }
>
>   create_terrain SPAWN_BLEND_D
>   {
>     base_terrain SPAWN_TERRAIN
>     number_of_tiles (84 * PLAYER_COUNT)
>     number_of_clumps (12 * PLAYER_COUNT)
>     terrain_mmask 1
>   }
>
>   create_terrain SPAWN_BLEND_A
>   {
>     base_terrain SPAWN_TERRAIN
>     number_of_tiles (128 * PLAYER_COUNT)
>     number_of_clumps (18 * PLAYER_COUNT)
>     clumping_factor -10
>     terrain_mask 2
>   }
>
>   create_terrain SPAWN_BLEND_B
>   {
>     base_terrain SPAWN_TERRAIN
>     number_of_tiles (106 * PLAYER_COUNT)
>     number_of_clumps (12 * PLAYER_COUNT)
>     clumping_factor -10
>     terrain_mask 2
>   }
> ```

**Vitruvius:** Wrong:

```rms
terrain_mmask 1
```

Right:

```rms
terrain_mask 1
```

In `create_terrain SPAWN_BLEND_D` the word `terrain_mmask` is misspelt. It should be `terrain_mask`. There is no error message for this, so the line simply does nothing.

---

### 170

> **They ask:** What is wrong with my lots?
>
> ```rms
> <OBJECTS_GENERATION>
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
>   max_distance_to_other_zones  7
> }
>
> /* ****************************************************** */
>
> /*         GOLD                   */
>
> /* ****************************************************** */
>
> if DEATH_MATCH
> start random
>   percent_chance 100 #define GOLDLIKESHIT
> end_random
> else
> start_random
>   percent_chance 0 #define GOLDLIKESHIT
>   percent_chance 0 #define GOLDLIKECRAP
>   percent_chance 0 #define GOLDALOT
>   percent_chance 5 #define GOLDENOUGH
>   percent_chance 25 #define GOLDGOOD
>   percent_chance 25 #define GOLDNOTSOGOOD
>   percent_chance 25 #define GOLDTOOLITTLE
>   percent_chance 15 #define GOLDALMOSTGONE
>   percent_chance 5 #define RANOUTOFGOLDDAMMIT
> end_random
> endif
>
> /* NEAR GOLD */
>
> create_object GOLD
> {
>      if GOLDENOUGH
>      number_of_objects 7
>      elseif GOLDGOOD
>      number_of_objects 6
>      elseif GOLDNOTSOGOOD
>      number_of_objects 5
>      elseif GOLDTOOLITTLE
>      number_of_objects 4
>      elseif GOLDALMOSTGONE
>      number_of_objects 4
>      elseif RANOUTOFGOLDDAMMIT
>      number_of_objects 3
>      endif
>      group_placement_radius     3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    12
>   max_distance_to_players    16
>   min_distance_group_placement  7
>   if LARGE_MAP
>   elseif HUGE_MAP
>   max_distance_to_other_zones  4
>   else
>   max_distance_to_other_zones  7
>   endif
> }
> ```

**Vitruvius:** `start random` must be one word: `start_random`. Cut in two, no lot begins here.

Put this in its place:

```rms
start_random
  percent_chance 100 #define GOLDLIKESHIT
end_random
```

I found nothing else wrong in what you sent.

---

### 171

> **They ask:** Give me a full list of what is broken, and the cure for each.
>
> ```rms
> <LAND_GENERATION>
>   base_terrain BASE_TERRAIN
>
>   create_land
>   {
>     terrain_type MIDDLE_TERRAIN
>     land_percent 100
>     left_border 42
>     right_border 42
>     top_border 42
>     bottom_border 42
>     base_elevation 4
>     land_position 50 50
> }
> land_id 420
>
>   create_player_lands
>   {
>     terrain_type SPAWN_TERRAIN
>     number_of_tiles 462
>     base_size 8
>     clumping_factor 15
>     top_border 4
>     left_border 4
>     right_border 4
>     bottom_border 4
>     base_elevation 3
>
>     if MAPSIZE_MINI
>       circle_radius 33 0
>     elseif MAPSIZE_TINY
>       circle_radius 34 0
>     elseif MAPSIZE_SMALL
>       circle_radius 34 0
>     elseif MAPSIZE_MEDIUM
>       circle_radius 35 0
>     elseif MAPSIZE_NORMAL
>       circle_radius 36 0
>     elseif MAPSIZE_LARGE
>       circle_radius 37 0
>     elseif MAPSIZE_HUGE
>       circle_radius 38 0
>     elseif MAPSIZE_GIANT
>       circle_radius 39 0
>     elseif MAPSIZE_MASSIVE
>       circle_radius 39 0
>     elseif MAPSIZE_ENORMOUS
>       circle_radius 39 0
>     elseif MAPSIZE_COLOSSAL
>       circle_radius 39 0
>     elseif MAPSIZE_INCREDIBLE
>       circle_radius 39 0
>     elseif MAPSIZE_MONSTROUS
>       circle_radius 39 0
>     elseif MAPSIZE_LUDICROUS
>       circle_radius 39 0
>   }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** The block of `create_land` is closed one line too early, and `land_id 420` is left outside. A setting counts only between the braces.

```rms
create_land
{
  terrain_type MIDDLE_TERRAIN
  land_percent 100
  left_border 42
  right_border 42
  top_border 42
  bottom_border 42
  base_elevation 4
  land_position 50 50
  land_id 420
}
```

**2.** The `endif` that belongs to `if MAPSIZE_MINI` is gone. Each `if` needs one, however many `elseif` stand between.

```rms
create_player_lands
{
  terrain_type SPAWN_TERRAIN
  number_of_tiles 462
  base_size 8
  clumping_factor 15
  top_border 4
  left_border 4
  right_border 4
  bottom_border 4
  base_elevation 3

  if MAPSIZE_MINI
    circle_radius 33 0
  elseif MAPSIZE_TINY
    circle_radius 34 0
  elseif MAPSIZE_SMALL
    circle_radius 34 0
  elseif MAPSIZE_MEDIUM
    circle_radius 35 0
  elseif MAPSIZE_NORMAL
    circle_radius 36 0
  elseif MAPSIZE_LARGE
    circle_radius 37 0
  elseif MAPSIZE_HUGE
    circle_radius 38 0
  elseif MAPSIZE_GIANT
    circle_radius 39 0
  elseif MAPSIZE_MASSIVE
    circle_radius 39 0
  elseif MAPSIZE_ENORMOUS
    circle_radius 39 0
  elseif MAPSIZE_COLOSSAL
    circle_radius 39 0
  elseif MAPSIZE_INCREDIBLE
    circle_radius 39 0
  elseif MAPSIZE_MONSTROUS
    circle_radius 39 0
  elseif MAPSIZE_LUDICROUS
    circle_radius 39 0
  endif
}
```

The rest is in order. I take for granted that `BASE_TERRAIN`, `MIDDLE_TERRAIN`, `SPAWN_TERRAIN` are defined in a part you did not send.

---

### 172

> **They ask:** The FORAGE near each town is missing.
>
> ```rms
> <OBJECTS_GENERATION>
> if REGICIDE
>   create_object KING {
>     set_place_for_every_player
>     min_distance_to_players 9
>     max_distance_to_players 9
>   }
> else
>   create_object SCOUT {
>     set_place_for_every_player
>     min_distance_to_players 9
>     max_distance_to_players 9
>   }
> endif
>
> create_object FORAGE {
>   number_of_objects 6
>   group_placement_radius 2
>   set_tight_grouping
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 12
>   min_distance_group_placement 5
>   max_distance_to_other_zones 3
>   terrain_to_place_on GRASS2
> }
>
> create_object SHEEP {
>   number_of_objects 1
>   number_of_groups 4
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 2
>   max_distance_to_players 4
> }
>
> create_object SHEEP {
>   number_of_objects 2
>   number_of_groups 2
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 22
>   terrain_to_place_on GRASS
> }
>
> create_object DEER {
>   number_of_objects 4
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 16
>   max_distance_to_players 23
> }
>
> create_object BOAR {
>   number_of_objects 1
>   number_of_groups 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 16
>   max_distance_to_players 20
>   terrain_to_place_on GRASS
> }
>
> create_object GOLD {
>   number_of_objects 7
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 13
>   min_distance_group_placement 5
>   max_distance_to_other_zones 6
>   terrain_to_place_on GRASS2
> }
>
> create_object STONE {
>   number_of_objects 5
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 21
>   max_distance_to_players 28
>   min_distance_group_placement 5
>   max_distance_to_other_zones 3
>   terrain_to_place_on GRASS2
> }
>
> create_object GOLD {
>   number_of_objects 4
>   number_of_groups 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 16
>   max_distance_to_players 28
>   min_distance_group_placement 5
>   max_distance_to_other_zones 3
>   terrain_to_place_on GRASS2
> }
>
> create_object STONE {
>   number_of_objects 4
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 25
>   max_distance_to_players 33
>   min_distance_group_placement 5
>   max_distance_to_other_zones 2
>   terrain_to_place_on GRASS2
> }
>
> create_object PALMTREE {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 4
>   max_distance_to_players 5
>   min_distance_group_placement 2
> }
>
> create_object PALMTREE {
>   number_of_objects 3
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 8
>   min_distance_group_placement 2
> }
>
> create_object RELIC
> {
>   number_of_objects 5
>   min_distance_to_players 25
>   set_gaia_object_only
>   temp_min_distance_group_placement 20
> }
> ```

**Vitruvius:** For things that belong to nobody, such as FORAGE, `set_place_for_every_player` works only together with `set_gaia_object_only`. That line is gone.

Put this in its place:

```rms
create_object FORAGE {
  number_of_objects 6
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 12
  min_distance_group_placement 5
  max_distance_to_other_zones 3
  terrain_to_place_on GRASS2
}
```

I have read it, not played it: generate it once and look.

---

### 173

> **They ask:** My map behaves oddly. Is it this part?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DIRT2 { base_terrain GRASS2 spacing_to_other_terrain_types 1 number_of_clumps 9320 land_percent 100 }
> create_terrain DLC_DESERTGRAVEL { base_terrain DIRT2 spacing_to_other_terrain_types 1 number_of_clumps 9320 land_percent 100 }
> create_terrain REED_FOREST { base_terrain DLC_DESERTGRAVEL spacing_to_other_terrain_types 1 number_of_clumps 9320 land_percent 100 }
>
> create_terrain REED_FOREST { base_terrain GRASS set_avoid_player_start_areas 13 number_of_clumps 9320 land_percent 100 }
> create_terrain GRASS2 { base_terrain REED_FOREST spacing_to_other_terrain_types 1 number_of_clumps 9320 land_percent 100 }
> create_terrain DIRT2 { base_terrain GRASS2 spacing_to_other_terrain_types 1 number_of_clumps 9320 land_percent 100 }
> create_terrain DLC_DESERTGRAVEL { base_terrain DIRT2 spacing_to_other_terrain_types 1 number_of_clumps 9320 land_percent 100 }
> create_terrain REED_FOREST { base_terrain DLC_DESERTGRAVEL spacing_to_other_terrain_types 1 number_of_clumps 9320 land_percent 100 }
>
> create_terrain REED_FOREST { base_terrain GRASS set_avoid_player_start_areas 13 number_of_clumps 9320 land_percent 100 }
> create_terrain GRASS2 { base_terrain REED_FOREST spacing_to_other_terrain_types 1 number_of_clumps 9320 land_percent 100 }
> create_terrain DIRT2 { base_terrain GRASS2 spacing_to_other_terrain_types 1 number_of_clumps 9320 land_percent 100 }
> create_terrain DLC_DESERTGRAVEL { base_terrain DIRT2 spacing_to_other_terrain_types 1 number_of_clumps 9320 land_percent 100 }
> create_terrain REED_FOREST { base_terrain DLC_DESERTGRAVEL spacing_to_other_terrain_types 1 number_of_clumps 9320 land_percent 100 }
>
> create_terrain REED_FOREST { base_terrain GRASS set_avoid_player_start_areas 13 number_of_clumps 9320 land_percent 100 }
> create_terrain GRASS2 { base_terrain REED_FOREST spacing_to_other_terrain_types 1 number_of_clumps 9320 land_percent 100 }
> create_terrain DIRT2 { base_terrain GRASS2 spacing_to_other_terrain_types 1 number_of_clumps 9320 land_percent 100 }
> create_terrain DLC_DESERTGRAVEL { base_terrain DIRT2 spacing_to_other_terrain_types 1 number_of_clumps 9320 land_percent 100 }
> create_terrain REED_FOREST { base_terrain DLC_DESERTGRAVEL spacing_to_other_terrain_types 1 number_of_clumps 9320 land_percent 100 }
>
> create_terrain REED_FOREST { base_terrain GRASS set_avoid_player_start_areas 13 number_of_clumps 9320 land_percent 100 }
> ```

**Vitruvius:** Nothing is broken here: every one of the 19 blocks is closed, and every command is spelled rightly and stands where it belongs. I take for granted that `REED_FOREST` is defined in a part you did not send. So I change nothing. I will not invent a fault to please you.

---

### 174

> **They ask:** The lots do not fall as I expect.
>
> > *[Map of 3,319 characters, whole in the lesson itself.]*

**Vitruvius:** The chances add up to 130. Only the first 99 count, so what stands last is drawn less often than you wrote, or never. Together they should make 100, so I lowered the first of them.

So it should stand:

```rms
start_random
  percent_chance 50 #define GOLD_IN_CORNERS
  percent_chance 50 #define STONE_IN_CORNERS
end_random
```

I have read it, not played it: generate it once and look.

---

### 175

> **They ask:** Short answer: which line, and what should it be?
>
> ```rms
> <LAND_GENERATION>
>   base_terrain BASE_TERRAIN
>   enable_waves 0
>
>   create_land
>   {
>     terrain_type MIDDLE_SLOPE
>     land_percent 100
>     top_border 20
>     bottom_border 20
>     left_border 20
>     right_border 20
>     land_position 50 50
>     base_elevation 0
>     land_id 420
>   }
>
>   create_player_lands
>   {
>     terrain_type SPAWN_TERRAIN
>     number_of_tiles 1024
>     base_size 12
>     clumping_factor 15
>     top_border 2
>     left_border 2
>     right_border 2
>     bottom_border 2
>     border_fuzziness 1
>     base_elevation 7
>
>     if TINY_MAP
>       circle_radius 34 0
>     elseif SMALL_MAP
>       circle_radius 34 0
>     elseif MEDIUM_MAP
>       circle_radius 35 0
>     elseif LARGE_MAP
>       circle_radius 37 0
>     elseif HUGE_MAP
>       circle_radius 38 0
>     elseif GIGANTIC_MAP
>       circle_radius 38 0
>     else if LUDIKRIS_MAP
>       circle_radius 34 0
>     endif
>   }
>
> <ELEVATION_GENERATION>
>   create_elevation 7
>   {
>     enable_balanced_elevation
>     base_terrain BASE_TERRAIN
>     number_of_tiles 400000
>     number_of_clumps 8
>   }
>
>   create_elevation 7
>   {
>     enable_balanced_elevation
>     base_terrain BASE_TERRAIN
>     number_of_tiles 400000
>     number_of_clumps 32
>   }
>
>   create_elevation 7
>   {
>     enable_balanced_elevation
>     base_terrain BASE_TERRAIN
>     number_of_tiles 400000
>     number_of_clumps 512
>   }
> ```

**Vitruvius:** Wrong:

```rms
else if LUDIKRIS_MAP
```

Right:

```rms
elseif LUDIKRIS_MAP
```

`else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

---

### 176

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <PLAYER_SETUP>
>   ai_info_map_type NOMAD 0 0 0
>
> <LAND_GENERATION>
> base_terrain WATER
> create_land {  terrain_type MED_WATER  base_size 1  number_of_tiles 5  land_position   58  100  }
> create_land {  terrain_type MED_WATER  base_size 1  number_of_tiles 5  land_position   60  100  }
> create_land {  terrain_type MED_WATER  base_size 2  number_of_tiles 5  land_position   61  99  }
> create_land {  terrain_type MED_WATER  base_size 2  number_of_tiles 5  land_position   63  99  }
> create_land {  terrain_type MED_WATER  base_size 2  number_of_tiles 5  land_position   65  99  }
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   66  99  }
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   68  99  }
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   69  98  }
> create_land {  terrain_type MED_WATER  base_size  number_of_tiles 5  land_position   71  98  }
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   72  97  }
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   74  96  }
> create_land {  terrain_type MED_WATRE  base_size 3  number_of_tiles 5  land_position   75  96  }
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   76  95  }
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   78  94  }
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   79  93  }
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   81  92  }
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   82  91  }
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   83  90  }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** The value after `base_size` is missing. A word that waits for a number may not stand alone. The number itself is lost, so 3 is my choice and not my knowledge.

```rms
create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   71  98  }
```

**2.** `MED_WATRE` is a slip for `MED_WATER`. Names must be right to the last letter, and the game gives no warning.

```rms
create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   75  96  }
```

I have read it, not played it: generate it once and look.

---

### 177

> **They ask:** My STRAGGLER_B never appears, and the block looks right to me.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object STRAGGLER_A {
>   number_of_objects 2
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 8
>   max_distance_to_players 19
>   min_distance_group_placement 1
> }
>
> create_object STRAGGLER_B {
>   number_of_objects 2
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 19
>   max_distance_to_players 8
>   min_distance_group_placement 1
> }
>
> /* scatter resources evenly across the map */
>
> /* extra berries */
> create_object FORAGE {
>   number_of_objects 5
>     number_of_groups 9320
>     group_placement_radius 2
>     set_tight_grouping
>     set_gaia_object_only
>   min_distance_group_placement 4
>   temp_min_distance_group_placement 112
>   min_distance_to_players 40
> }
> ```

**Vitruvius:** In `create_object STRAGGLER_B` the least distance, 19, is greater than the greatest, 8. The game finds no such place and lays nothing, without a word.

So it should stand:

```rms
create_object STRAGGLER_B {
  number_of_objects 2
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 8
  max_distance_to_players 19
  min_distance_group_placement 1
}
```

I found nothing else wrong in what you sent. I take for granted that `STRAGGLER_A`, `STRAGGLER_B` are defined in a part you did not send.

---

### 178

> **They ask:** I want 3 to 6 of these by lot, and it does not work.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain WOODS
> {
>   base_terrain GROUND
>   land_percent 12
>   number_of_clumps 24
>   set_scale_by_groups
>   set_avoid_player_start_areas
>   spacing_to_other_terrain_types 3
> }
> create_terrain PATCH
> {
>   base_terrain GROUND
>   land_percent 10
>   number_of_clumps 24
>   set_scale_by_groups
> }
> create_terrain MED_WATER
> {
>   base_terrain WATER
>   land_percent 100
>   number_of_clumps 100
>   spacing_to_other_terrain_types 3
> }
> create_terrain DEEP_WATER
> {
>   base_terrain MED_WATER
>   land_percent 100
>   number_of_clumps 100
>   spacing_to_other_terrain_types 5
> }
>
> <CONNECTION_GENERATION>
> create_connect_teams_lands
> {
>   replace_terrain WATER GROUND
>   terrain_size WATER 3 0
>   terrain_cost WATER 2
> }
>
> <OBJECTS_GENERATION>
> create_object TOWN_CENTER
> {
>   set_place_for_every_player
>   min_distance_to_players 0
>   max_distance_to_players 0
> }
> create_object VILLAGER
> {
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 6
> }
> create_object SCOUT
> {
>   set_place_for_every_player
>   min_distance_to_players 7
>   max_distance_to_players 9
> }
> create_object WATCH_TOWER
> {
>   number_of_objects rnd(3, 6)
>   set_place_for_every_player
>   min_distance_to_players 20
>   max_distance_to_players 25
>   temp_min_distance_group_placement 15
> }
> ```

**Vitruvius:** The game splits the script at every space, so `rnd(3, 6)` falls in two. Write it in one piece: `rnd(3,6)`.

Here it is as it should be:

```rms
create_object WATCH_TOWER
{
  number_of_objects rnd(3,6)
  set_place_for_every_player
  min_distance_to_players 20
  max_distance_to_players 25
  temp_min_distance_group_placement 15
}
```

Nothing else here troubles me. Try it in the game. I take for granted that `WOODS`, `GROUND`, `PATCH` are defined in a part you did not send.

---

### 179

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object 牲畜丙 { resource_delta rnd(-130,860) number_of_objects 2 number_of_groups 1 set_gaia_object_only set_loose_grouping set_scaling_to_map_size }
> create_object 牲畜丙 { resource_delta rnd(-130,2360) number_of_objects 2 number_of_groups 1 set_gaia_object_only min_distance_to_players 24 set_loose grouping set_scaling_to_map_size }
> create_object 牲畜丙 { resource_delta rnd(-130,4860) number_of_objects 2 number_of_groups 1 set_gaia_object_only min_distance_to_players 28 set_loose_grouping set_scaling_to_map_size }
>
> // 动物世界
> create_object 野兽甲 { number_of_objects 2 set_gaia_object_only min_distance_to_players 16 set_loose_grouping set_scaling_to_map_size }
> create_object 野兽乙 { number_of_objects 2 number_of_groups 1 set_gaia_object_only min_distance_to_players 20 set_loose_grouping set_scaling_to_map_size }
> create_object 野兽丙 { number_of_objects 2 set_gaia_object_only min_distance_to_players 24 set_loose_grouping set_scaling_to_map_size }
> create_object 野兽丁 { number_of_objects 2 number_of_groups 1 set_gaia_object_only min_distance_to_players 25 set_loose_grouping set_scaling_to_map_size }
>
> /* 小树，但远离森林
> create_object 一号树木 { resource_delta rnd(-99,99) number_of_objects 3 set_place_for_every_player set_gaia_object_only min_distance_to_players 8 max_distance_to_players 4 min_distance_group_placement 1 avoid_forest_zone 0 }
> create_object 一号树木 { resource_delta rnd(-99,1900) number_of_objects 3 set_place_for_every_player set_gaia_object_only min_distance_to_players 6 max_distance_to_players 15 min_distance_group_placement 1 avoid_forest_zone 1 }
> create_object 一号树木 { resource_delta rnd(-99,4900) number_of_objects 3 set_gaia_object_only min_distance_to_players 16 set_scaling_to_map_size min_distance_group_placement 0 avoid_forest_zone 1 }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** `set_loose grouping` must be one word: `set_loose_grouping`. Cut in two, it is no command, and the setting is lost.

```rms
create_object 牲畜丙 { resource_delta rnd(-130,2360) number_of_objects 2 number_of_groups 1 set_gaia_object_only min_distance_to_players 24 set_loose_grouping set_scaling_to_map_size }
```

**2.** That is a remark as C or XS writes it. Here only `/* ... */` is one, with spaces inside the marks.

```rms
/* 动物世界 */
```

**3.** This remark is never closed. To the game everything after `/*` is remark until its own `*/` comes, so the script after it is not read.

```rms
/* 小树，但远离森林 */
```

**4.** `一号树木` must lie at least 8 tiles from the players and at most 4. No tile does both, so none is placed. The two numbers have changed places.

```rms
create_object 一号树木 { resource_delta rnd(-99,99) number_of_objects 3 set_place_for_every_player set_gaia_object_only min_distance_to_players 4 max_distance_to_players 8 min_distance_group_placement 1 avoid_forest_zone 0 }
```

I found nothing else wrong in what you sent.

---

### 180

> **They ask:** Do any of my settings contradict each other?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object GOLD
> {
>   number_of_objects 4
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 18
>   find_closest
>   avoid_actor_area 6017
>   max_distance_to_other_zones 7
>   avoid_forest_zone 1
>   avoid_cliff_zone 3
>   actor_area 61
>   actor_area_radius 5
>     avoid_actor_area 14 /* berries */
>     avoid_actor_area 1400
>     avoid_actor_area 12 /* Primary gold, only use if no ew */
>   avoid_actor_area 1212 /* blank object on the primary gold - further distance than actor area 12 */
>   min_distance_group_placement 3
> }
>
> create_object GOLD
> {
>   number_of_objects 4
>   group_placement_radius 3
>   set_tight_grouping
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 21
>   find_closest
>   avoid_actor_area 6020
>   min_distance_group_placement 3
>   max_distance_to_other_zones 7
>   avoid_forest_zone 1
>   avoid_cliff_zone 3
>   actor_area 62
>   actor_area_radius 5
>     avoid_actor_area 14 /* berries */
>     avoid_actor_area 1400
>     avoid_actor_area 12 /* Primary gold, only use if no ew */
>   avoid_actor_area 61  /* medium gold */
>   avoid_actor_area 1212  /* blank object on the primary gold - further distance than actor area 12 */
>   min_distance_group_placement 3
> }
> ```

**Vitruvius:** `set_tight_grouping` and `set_loose_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_tight_grouping`, which stands first; if you want the other, change the word.

Put this in its place:

```rms
create_object GOLD
{
  number_of_objects 4
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 21
  find_closest
  avoid_actor_area 6020
  min_distance_group_placement 3
  max_distance_to_other_zones 7
  avoid_forest_zone 1
  avoid_cliff_zone 3
  actor_area 62
  actor_area_radius 5
    avoid_actor_area 14 /* berries */
    avoid_actor_area 1400
    avoid_actor_area 12 /* Primary gold, only use if no ew */
  avoid_actor_area 61  /* medium gold */
  avoid_actor_area 1212  /* blank object on the primary gold - further distance than actor area 12 */
  min_distance_group_placement 3
}
```

I found nothing else wrong in what you sent.

---

### 181

> **They ask:** I want 2 to 5 of these by lot, and it does not work.
>
> ```rms
> <OBJECTS_GENERATION>
> if HUGE_MAP
> create_object FORAGE
> {
>   number_of_groups           2
>   number_of_objects          5
>   group_placement_radius     3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players       40
>   max_distance_to_players       120
>   min_distance_group_placement  4
> }
> endif
>
> if GIGANTIC_MAP
> create_object FORAGE
> {
>   number_of_groups           3
>   number_of_objects          5
>   group_placement_radius     3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players       40
>   max_distance_to_players       120
>   min_distance_group_placement  4
> }
> endif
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
>   min_distance_group_placement  4
> }
> endif
>
> if SMALL_MAP
> create_object GOLD
> {
>   number_of_groups           2
>   number_of_objects          3
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players       40
>   min_distance_group_placement  4
> }
> endif
>
> if MEDIUM_MAP
> create_object GOLD
> {
>   number_of_groups           3
>   number_of_objects          rnd(2, 5)
>   group_variance             1
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players       40
>   min_distance_group_placement  4
> }
> endif
>
> if LARGE_MAP
> create_object GOLD
> {
>   number_of_groups           3
>   number_of_objects          3
>   group_variance             1
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players       40
>   min_distance_group_placement  4
> }
> endif
> ```

**Vitruvius:** The game splits the script at every space, so `rnd(2, 5)` falls in two. Write it in one piece: `rnd(2,5)`.

Mended:

```rms
create_object GOLD
{
  number_of_groups           3
  number_of_objects rnd(2,5)
  group_variance             1
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players       40
  min_distance_group_placement  4
}
```

The rest is in order.

---

### 182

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
>   land_percent            8 /* originally 6 */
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
>   else if MEDIUM_MAP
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
> elseif SMALL_MAP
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
>   number_of_objects 5
>   base_terrain                   LAYER_E
>   spacing_to_other_terrain_types 1
>   land_percent                   100
>   number_of_clumps               1000
>   set_flat_terrain_only
>   height_limits 0 0
> }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** The `endif` that belongs to `if PH_FROZEN` is gone. Each `if` needs one, however many `elseif` stand between.

```rms
create_player_lands
{
if PH_FROZEN
  terrain_type                     LAYER_C
else
  terrain_type                     LAYER_A
endif
  land_percent            8 /* originally 6 */
  base_size                          13 /* originally 12 */
  circle_radius          46 0
  border_fuzziness                   15
  zone                               1
  other_zone_avoidance_distance      14
  clumping_factor                    15
}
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

**4.** `number_of_objects 5` has no meaning inside `create_terrain`. It belongs in `create_object`. Here the game passes over it, so I took it out.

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

I have read it, not played it: generate it once and look.

---

### 183

> **They ask:** check this please
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain SNOW_LIGHT { base_terrain SNOW_HEAVY land_percent 100 number_of_clumps 9320 }
>
> create_terrain SNOW_HEAVY { base_terrain ICE land_percent 100 }
> create_terrain SNOW_FOREST { base_terrain SNOW_HEAVY number_of_tiles 200 number_of_clumps 3 set_avoid_player_start_areas 16 }
> create_terrain SNOW_LIGHT { base_terrain SNOW_HEAVY land_percent 100 number_of_clumps 9320 }
> create_terrain SNOW_LIGHT { base_terrain SNOW_HEAVY land_percent 100 number_of_clumps 9320 }
> create_terrain SNOW_LIGHT { base_terrain SNOW_HEAVY land_percent 100 number_of_clumps 9320 }
> create_terrain SNOW_LIGHT { base_terrain SNOW_HEAVY land_percent 100 number_of_clumps 9320 }
> create_terrain SNOW_LIGHT { base_terrain SNOW_HEAVY land_percent 100 number_of_clumps 9320 }
>
> /*clean up */
> create_terrain SNOW { base_terrain SNOW_LIGHT land_percent 100 number_of_clumps 9320 }
> ```

**Vitruvius:** `/*` sticks to the word behind it. The game splits the script at spaces, so it does not see the mark, and reads your remark as commands.

Put this in its place:

```rms
/* clean up */
```

Everything else may stay as it is. Generate the map and see. I take for granted that `SNOW_HEAVY` is defined in a part you did not send.

---

### 184

> **They ask:** My map behaves oddly. Is it this part?
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain MIDDLE_TERRAIN
>     number_of_tiles 24
>     number_of_clumps 24
>     set_scale_by_groups
>     terrain_mask 2
>   }
>
>   create_terrain SNOW_LIGHT
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 2
>     number_of_clumps 24
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain SNOW_LIGHT
>   {
>     base_terrain BASE_FOREST
>     land_percent 1
>     number_of_clumps 64
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
> <CONNECTION_GENERATION>
>   create_connect_all_players_land
>   {
>     replace_terrain WATER_SHALLOW SHALLOWS
>     replace_terrain WATER_MEDIUM SHALLOWS
>     replace_terrain WATER_DEEP SHALLOWS
>
>     terrain_cost BASE_TERRAIN 1
>     terrain_cost WATER_SHALLOW 2
>     terrain_cost WATER_MEDIUM 3
>     terrain_cost WATER_DEEP 4
>
>     terrain_size WATER_SHALLOW 1 0
>     terrain_size WATER_MEDIUM 1 0
>     terrain_size WATER_DEEP 1 0
>   }
> ```

**Vitruvius:** This piece is sound: every one of the 4 blocks is closed, and every command is spelled rightly and stands where it belongs. I take for granted that `BASE_TERRAIN`, `MIDDLE_TERRAIN`, `BASE_FOREST` are defined in a part you did not send. Leave it as it is. If something looks odd in the game, tell me what you see and show me the rest.

---

### 185

> **They ask:** This is out of a real map, and I spoiled it. Find out how.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain LAYER_E
> {
>   base_terrain LAYER_A          /* Terrain type to create new terrain from */
>   land_percent                8    /* Percentage of map covered in LAYER_E */
>   number_of_clumps            256    /* Number of LAYER_E clumps */
>   set_scale_by_groups            /* Scales clumps by map size */
>   clumping_factor        4    /* The extent to which terrain prefers to clump together near existing tiles */
> }
>
> create_terrain LAYER_F
> {
>   base_terrain LAYER_A          // Terrain type to create new terrain from
>   land_percent                4    /* Percentage of map covered in LAYER_F */
>   number_of_clumps            128    /* Number of LAYER_F clumps */
>   set_scale_by_groups            /* Scales clumps by map size */
>   clumping_factor        4    /* The extent to which terrain prefers to clump together near existing tiles */
> }
>
> /* CONNECTION_GENERATION: Draws connections between lands and players */
> <CONNECTION_GENERATION>
> accumulate_connections       /* Allows you to replace terrains created in previous connections with new terrains */
> if FIXED_POSITIONS
> create_connect_teams_lands
> {
>   /* Replace all terrain in path with corresponding CESTA */
>   default_terrain_replacement CESTA
>   /* Terrain cost scale of 1-20 - lower values are more favorable - 0 = impassable  */
>   terrain_cost     LAYER_A     1
>   terrain_cost     LAYER_B     1
>   terrain_cost     LAYER_C     1
>   terrain_cost     LAYER_E     1
>   terrain_cost     LAYER_F     1
>   terrain_cost     WOODIES     10
>   terrain_cost     WOODIES_B     10
>   terrain_cost     WOODIES_C     10
>     terrain_cost        TEMP_TERRAIN    0
> }
> else
> endif
> ```

**Vitruvius:** That is a remark as C or XS writes it. Here only `/* ... */` is one, with spaces inside the marks.

So it should stand:

```rms
/* Terrain type to create new terrain from */
```

I found nothing else wrong in what you sent. I take for granted that `TEMP_TERRAIN` is defined in a part you did not send.

---

### 186

> **They ask:** Please find the mistake.
>
> ```rms
> <TERRAIN_GENERATION>
> /* the ridge */
> create_terrain DLC_ROCK {
>   base_terrain GRAVEL
>   land_percent 100
>   number_of_clumps 9320
>   height_limits 9 17
> }
>
> /*the lake */
> create_terrain WATER {
>   base_terrain DLC_GRAVELBEACH
>   land_percent 100
>   number_of_clumps 9320
>   spacing_to_other_terrain_types 1
> }
>
> /* player starting forests  x1 */
> create_terrain PLACEHOLDER_1 { base_terrain DLC_DESERTGRAVEL number_of_clumps 1 land_percent 100 }
> create_terrain MEDITERRANEAN_FOREST { base_terrain PLACEHOLDER_1 number_of_clumps 4 number_of_tiles 200 spacing_to_other_terrain_types 0 set_avoid_player_start_areas height_limits 0 0 }
> create_terrain PLACEHOLDER_2 { base_terrain PLACEHOLDER_1 land_percent 100 number_of_clumps 9320 }
> create_terrain PLACEHOLDER_2 { base_terrain PLACEHOLDER_1 land_percent 100 number_of_clumps 9320 }
> /* player starting forests  x2 */
> create_terrain PLACEHOLDER_1 { base_terrain DLC_DESERTGRAVEL number_of_clumps 1 land_percent 100 }
> create_terrain MEDITERRANEAN_FOREST { base_terrain PLACEHOLDER_1 number_of_clumps 4 number_of_tiles 200 spacing_to_other_terrain_types 0 set_avoid_player_start_areas height_limits 0 0 }
> create_terrain PLACEHOLDER_2 { base_terrain PLACEHOLDER_1 land_percent 100 number_of_clumps 9320 }
> create_terrain PLACEHOLDER_2 { base_terrain PLACEHOLDER_1 land_percent 100 number_of_clumps 9320 }
> /* player starting forests  x3 */
> create_terrain PLACEHOLDER_1 { base_terrain DLC_DESERTGRAVEL number_of_clumps 1 land_percent 100 }
> create_terrain MEDITERRANEAN_FOREST { base_terrain PLACEHOLDER_1 number_of_clumps 4 number_of_tiles 200 spacing_to_other_terrain_types 0 set_avoid_player_start_areas height_limits 0 0 }
> create_terrain PLACEHOLDER_2 { base_terrain PLACEHOLDER_1 land_percent 100 number_of_clumps 9320 }
> ```

**Vitruvius:** `/*` sticks to the word behind it. The game splits the script at spaces, so it does not see the mark, and reads your remark as commands.

Here it is as it should be:

```rms
/* the lake */
```

Everything else may stay as it is. Generate the map and see. I take for granted that `GRAVEL`, `PLACEHOLDER_1`, `PLACEHOLDER_2` are defined in a part you did not send.

---

### 187

> **They ask:** I made a mess of this. What must I change?
>
> > *[Map of 3,295 characters, whole in the lesson itself.]*

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** `start random` must be one word: `start_random`. Cut in two, no lot begins here.

```rms
start_random
  percent_chance 75  #define SUNNY_WEATHER
  percent_chance 10  #define RAINY_WEATHER
  percent_chance 10  #define THUNDERSTORM_WEATHER
  percent_chance 5  #define SNOWY_WEATHER
end_random
```

**2.** The chances add up to only 90. In the rest of the games none of them is drawn. Together they should make 100, so I raised the first of them.

```rms
start_random
  percent_chance 50  weather_type -3 0 0 -1
  percent_chance 50  weather_type 3 0 0 1
end_random
```

**3.** `start_random` is opened and never closed: `end_random` is missing. Without it the lots do not end where you meant.

```rms
start_random
  percent_chance 50  weather_type 4 0 0 1
  percent_chance 50  weather_type -4 0 0 -1
end_random
```

**4.** `land_id` inside `create_player_lands` is the cause. A land with an id no longer counts as the land of a player, so what is placed with `set_place_for_every_player` is not placed, the Town Centers too. Give ids only to lands made with `create_land`.

```rms
create_player_lands {
  terrain_type DEEP_WATER
  land_percent 20
  base_size 8
  set_zone_randomly
  other_zone_avoidance_distance 2
}
```

The rest of the piece is sound. The game has the last word. I take for granted that `PRIMARY_LAND_TYPE` is defined in a part you did not send.

---

### 188

> **They ask:** Is my random number written correctly?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object GOLD { resource_delta rnd(-799,9200) number_of_objects 4 number_of_groups 1 set_gaia_object_only set_tight_grouping min_distance_group_placement 5 set_scaling_to_map_size temp_min_distance_group_placement 6 min_distance_to_players 18 avoid_forest_zone 1 }
>
> create_object STONE { resource_delta rnd(-349,2150) number_of_objects 6 number_of_groups 1 set_gaia_object_only set_tight_grouping min_distance_group_placement 5 set_scaling_to_map_size temp_min_distance_group_placement 6 min_distance_to_players 18 avoid_forest_zone 1 }
>
> create_object STONE { resource_delta rnd(-349,4650) number_of_objects 5 number_of_groups 1 set_gaia_object_only set_tight_grouping min_distance_group_placement 5 set_scaling_to_map_size temp_min_distance_group_placement 6 min_distance_to_players 18 avoid_forest_zone 1 }
>
> create_object STONE { resource_delta rnd(-349,9650) number_of_objects rnd(3, 6) number_of_groups 1 set_gaia_object_only set_tight_grouping min_distance_group_placement 5 set_scaling_to_map_size temp_min_distance_group_placement 6 min_distance_to_players 18 avoid_forest_zone 1 }
> ```

**Vitruvius:** The game splits the script at every space, so `rnd(3, 6)` falls in two. Write it in one piece: `rnd(3,6)`.

Put this in its place:

```rms
create_object STONE { resource_delta rnd(-349,9650) number_of_objects rnd(3,6) number_of_groups 1 set_gaia_object_only set_tight_grouping min_distance_group_placement 5 set_scaling_to_map_size temp_min_distance_group_placement 6 min_distance_to_players 18 avoid_forest_zone 1 }
```

Everything else may stay as it is. Generate the map and see.

---

### 189

> **They ask:** Only the wrong line and the right one, please.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object JAGUAR
> {
>   number_of_objects               2
>   set_place_for_every_player
>   min_distance_to_players         24
>   max_distance_to_players         28
>   terrain_to_place_on      GRASS2
>   set_gaia_object_only
> }
>
> create_object RELIC
> {
>    number_of_objects              2
>    min_distance_to_players         25
>    temp_min_distance_group_placement   20
>    terrain_to_place_on      GRASS2
> }
>
> create_object FORAGE
> {
>   number_of_groups               2
>   number_of_objects              1
>   group_placement_radius         3
>   set_tight grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players        3
>   max_distance_to_players        4
>   min_distance_group_placement    4
> }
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

### 190

> **They ask:** I write comments the way I know from programming. Is that all right here?
>
> ```rms
> /* =================================================================================================== */
> <LAND_GENERATION>
>
> base_terrain BASE_FOREST
>
> // Fill in center
> create_land {
>   terrain_type GRASS_OTHER
>   land_percent 60
>   base_size 10
>   left_border 18
>   right_border 18
>   top_border 18
>   bottom_border 18
>   land_position 50 50
>   zone 1
>   if USE_RANDOM_PLACEMENT
>     if TINY_MAP  circle_radius 34 0
>     elseif SMALL_MAP circle_radius 35 0
>     elseif MEDIUM_MAP circle_radius 37 0
>     elseif LARGE_MAP circle_radius 39 0
>     elseif HUGE_MAP circle_radius 40 0
>     elseif GIGANTIC_MAP circle_radius 41 0
>     elseif LUDIKRIS_MAP circle_radius 40 0
>     endif
>   endif
> }
>
> if USE_RANDOM_PLACEMENT
>   create_player_lands {
>     number_of_tiles 1
>     if LUDIKRIS_MAP base_size 36
>     else base_size 20
>     endif
>     terrain_type LAND_BASE_TILE
>   }
> endif
> ```

**Vitruvius:** `//` begins no remark in a map script, though it does in many languages. The game reads these words as commands. Remarks stand between `/*` and `*/`.

Here it is as it should be:

```rms
/* Fill in center */
```

Everything else may stay as it is. Generate the map and see. I take for granted that `BASE_FOREST`, `LAND_BASE_TILE` are defined in a part you did not send.

---

### 191

> **They ask:** Give me a full list of what is broken, and the cure for each.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DLC_SAVANNAH
> {
> base_terrain GRASS2
> land_percent 100
> number_of_clumps 100
> }
>
> create_terrain DLC_SAVANNAH
> {
> base_terrain GRASS2
> land_percent 100
> number_of_clumps 100
> }
>
> create_terrain DLC_SAVANNAH
> {
> base_terrain GRASS2
> land_percent 100
> number_of_clumps 100
> }
>
> create_terrain DLC_SAVANNAH
> {
> base_terrain GRASS3
> land_percent 100
> number_of_clumps 100
> }
>
> create_terrain DLC_SAVANNAH
> {
> base_terrain GRASS3
> land_percent 100
> number_of_clumps 100
> }
>
> create_terrain DLC_SAVANNAH
> {
> base_terrain GRASS3
> land_percent 100
> number_of_clumps 100
> }
>
> /* OTHER FOREST */
>
> create_terrain DLC_ACACIAFOREST
> {
> base_terrain DLC_DIRT4
> if TINY_MAP
> land_percent 6
> else
> land_percent 8
> endif
>
> if HUGE_MAP
> number_of_clumps 12
> elseif GIGANTIC_MAP
> number_of_clumps 12
> elseif LUDIKRIS_MAP
> number_of_clumps 12
> elseif LARGE_MAP
> number_of_clumps 15
> else
> number_of_clumps 18
> endif
>
> spacing_to_other_terrain_types 4
> set_scale_by_groups
> set_avoid_player_start_areas
> }
>
> create_terrain DLC_BAOBABFOREST
> {
> base_terrain DLC_DIRT4
> if TINY_MAP
> land_percent 5
> else
> land_percent 7
>
> if HUGE_MAP
> number_of_clumps 8
> elseif GIGANTIC_MAP
> number_of_clumps 8
> elseif LUDIKRIS_MAP
> number_of_clumps 8
> elseif LARGE_MAP
> number_of_clumps 10
> else
> number_of_clumps 12
> endif
>
> spacing_to_other_terrain_types 3
> set_scale_by_groups
> set_avoid_player_start_areas
> }
>
> create_terrain DLC_SAVANNAH
> {
> base_terrain DLC_DIRT4
> land_percent 100
> number_of_clumps 100
> }
>
> create_terrain DLC_SAVANNAH
> {
> base_terrain DLC_DIRT4
> land_percent 100
> number_of_clumps 100
> }
>
> create_terrain DLC_SAVANNAH
> {
> base_terrain DLC_DIRT4
> land_percent 100
> number_of_clumps 100
> }
>
> create_terrain DLC_SAVANNAH
> {
> base_terrain DLC_DIRT4
> land_percent 100
> number_of_clumps 100
> }
>
> /* INITIAL TERRAIN PATCH */
>
> create_terrain DLC_DIRT4
> {
> base_terrain DLC_SAVANNAH
> land_percent 20
> number_of_clumps 80
> }
>
> create_terrain DLC_QUICKSAND
> {
> base_terrain DLC_DIRT4
> land_percent 7
>   number_of_tiles 400
> number_of_clumps 40
> set_avoid_player_start_areas
> terrain_mask 1
> }
>
> /* PH Masking Patch */
>
>    create_terrain DLC_SAVANNAH
> {
>   base_terrain                   DLC_CRACKED
>   number_of_clumps               1000
>   land_percent                   100
> }
>
>    create_terrain DLC_CRACKED
> {
>   base_terrain                   DLC_SAVANNAH
>   number_of_clumps               36
>   spacing_to_other_terrain_types 0
>   land_percent                   rnd(14,28)
>   set_scale_by_size
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `if TINY_MAP` is opened and never closed: `endif` is missing. Without it the condition goes on, and where it is false the game skips far more than you meant.

```rms
create_terrain DLC_BAOBABFOREST
{
base_terrain DLC_DIRT4
if TINY_MAP
land_percent 5
else
land_percent 7
endif

if HUGE_MAP
number_of_clumps 8
elseif GIGANTIC_MAP
number_of_clumps 8
elseif LUDIKRIS_MAP
number_of_clumps 8
elseif LARGE_MAP
number_of_clumps 10
else
number_of_clumps 12
endif

spacing_to_other_terrain_types 3
set_scale_by_groups
set_avoid_player_start_areas
}
```

**2.** `land_percent` and `number_of_tiles` exclude each other, and `create_terrain DLC_QUICKSAND` has both. Keep one. I kept the percentage, for that grows with the size of the map.

```rms
create_terrain DLC_QUICKSAND
{
base_terrain DLC_DIRT4
land_percent 7
number_of_clumps 40
set_avoid_player_start_areas
terrain_mask 1
}
```

I have read it, not played it: generate it once and look. I take for granted that `DLC_BAOBABFOREST` is defined in a part you did not send.

---

[Next page](wounds_v1_07.md)
