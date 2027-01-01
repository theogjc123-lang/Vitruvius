# Bug and cure: real maps, broken and mended, page 20 of 35

### 562

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <PLAYER_SETUP>
>   random_placement
>   ai_info_map_type ISLANDS 0 0 0
> #include_drs thebr_setup.inc
>
> <LAND_GENERATION>
> base_terrain LAYER_F
>
> create_player_lands
> {
>   terrain_type                     LAYER_B
>   land_percent                     35
>   base_size                        15 /* raised from 14 */
> if TINY_MAP
>   left_border                      7
>   right_border                     7
>   top_border                       7
>   bottom_border                    7
> elseif SMALL_MAP
>   left_border                      7
>   right_border                     7
>   top_border                       7
>   bottom_border                    7
> elseif MEDIUM_MAP
>   left_border                      7
>   right_border                     7
>   top_border                       7
>   bottom_border                    7
> else
>   left_border                      6
>   right_border                     6
>   top_border                       6
>   bottom_border                    6
> endif
>   border_fuzziness                 11
> if HUGE_MAP
>   circle_radius        37 0
> else if GIGANTIC_MAP
>   circle_radius        37 0
> elseif LUDIKRIS_MAP
>   circle_radius        37 0
> else
>   circle_radius        34 0
> endif
>
> if TINY_MAP
>   other_zone_avoidance_distance    11
> elseif SMALL_MAP
>   other_zone_avoidance_distance    11
> elseif MEDIUM_MAP
>   other_zone_avoidance_distance    11
> else
>   other_zone_avoidance_distance    11 /* 10 */
> endif
>
> clumping_factor 22
> }
>
> /* ************** RESOURCE ISLANDS ************
>
> create_land
> {
>     terrain_type                     LAYER_E
>   land_percent                     1
>   border_fuzziness                 10
>   other_zone_avoidance_distance    7
>   land_id                          20
>   left_border                      30
>   right_border                     30
>   top_border                       30
>   bottom_border                    30
> zone 56
> }
> }
>
> create_land
> {
>     terrain_type                     LAYER_E
>   land_percent                     1
>   number_of_tiles 900
>   border_fuzziness                 10
>   other_zone_avoidance_distance    7
>   land_id                          23
>   left_border                      30
>   right_border                     30
>   top_border                       30
>   bottom_border                    30
> zone 57
> }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

```rms
create_player_lands
{
  terrain_type                     LAYER_B
  land_percent                     35
  base_size                        15 /* raised from 14 */
if TINY_MAP
  left_border                      7
  right_border                     7
  top_border                       7
  bottom_border                    7
elseif SMALL_MAP
  left_border                      7
  right_border                     7
  top_border                       7
  bottom_border                    7
elseif MEDIUM_MAP
  left_border                      7
  right_border                     7
  top_border                       7
  bottom_border                    7
else
  left_border                      6
  right_border                     6
  top_border                       6
  bottom_border                    6
endif
  border_fuzziness                 11
if HUGE_MAP
  circle_radius        37 0
elseif GIGANTIC_MAP
  circle_radius        37 0
elseif LUDIKRIS_MAP
  circle_radius        37 0
else
  circle_radius        34 0
endif

if TINY_MAP
  other_zone_avoidance_distance    11
elseif SMALL_MAP
  other_zone_avoidance_distance    11
elseif MEDIUM_MAP
  other_zone_avoidance_distance    11
else
  other_zone_avoidance_distance    11 /* 10 */
endif

clumping_factor 22
}
```

**2.** The `*/` at the end of this remark is missing, and the remark swallows what comes after it. A later `*/` does not save you, for remarks may stand inside one another, and each needs its own end.

```rms
/* ************** RESOURCE ISLANDS ************ */
```

**3.** There is one `}` too many: the block of `create_land` is already closed when it comes.

```rms
create_land
{
    terrain_type                     LAYER_E
  land_percent                     1
  border_fuzziness                 10
  other_zone_avoidance_distance    7
  land_id                          20
  left_border                      30
  right_border                     30
  top_border                       30
  bottom_border                    30
zone 56
}
```

**4.** `land_percent` and `number_of_tiles` exclude each other, and `create_land` has both. Keep one. I kept the percentage, for that grows with the size of the map.

```rms
create_land
{
    terrain_type                     LAYER_E
  land_percent                     1
  border_fuzziness                 10
  other_zone_avoidance_distance    7
  land_id                          23
  left_border                      30
  right_border                     30
  top_border                       30
  bottom_border                    30
zone 57
}
```

The rest of the piece is sound. The game has the last word.

---

### 563

> **They ask:** I deleted a number by mistake, I think. Where?
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain BEACH_TERRAIN
>   {
>     base_terrain WATER_A
>     land_percent 1
>     number_of_clumps
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain WATER_A
>   {
>     base_terrain PLACEHOLDER_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN
>   {
>     base_terrain WATER_A
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 2
>   }
>
>   create_terrain BEACH_TERRAIN
>   {
>     base_terrain WATER_A
>     land_percent 2
>     number_of_clumps 32
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain WATER_A
>   {
>     base_terrain PLACEHOLDER_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN
>   {
>     base_terrain WATER_A
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 4
>   }
>
>   create_terrain BEACH_TERRAIN
>   {
>     base_terrain WATER_A
>     land_percent 2
>     number_of_clumps 32
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain WATER_A
>   {
>     base_terrain PLACEHOLDER_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain BEACH_DARK
>   {
>     base_terrain BEACH_TERRAIN
>     land_percent 4
>     number_of_clumps 32
>     set_scale_by_groups
>     terrain_mask 2
>   }
>
>   create_terrain BEACH_DARK
>   {
>     base_terrain BEACH_TERRAIN
>     land_percent 2
>     number_of_clumps 32
>     set_scale_by_groups
>     terrain_mask 2
>   }
>
>   create_terrain WATER_B
>   {
>     base_terrain WATER_A
>     land_percent 100
>     number_of_clumps 512
>     spacing_to_other_terrain_types 4
>   }
>
>   create_terrain WATER_C
>   {
>     base_terrain WATER_B
>     land_percent 100
>     number_of_clumps 512
>     spacing_to_other_terrain_types 4
>   }
>
>   create_terrain WATER_A
>   {
>     base_terrain WATER_B
>     land_percent 4
>     number_of_clumps 32
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain WATER_A
>   {
>     base_terrain WATER_B
>     land_percent 4
>     number_of_clumps 32
>     set_scale_by_groups
>     terrain_mask 2
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN
>   {
>     base_terrain WATER_C
>     land_percent 100
>     number_of_clumps 512
>     spacing_to_other_terrain_types 4
>   }
>
>   create_terrain WATER_A
>   {
>     base_terrain WATER_C
>     land_percent 4
>     number_of_clumps 32
>     set_scale_by_groups
>     terrain_mask 1
>   }
> ```

**Vitruvius:** `number_of_clumps` stands there without its number. It needs one. Which you had, I cannot see; I wrote 32, so change it if you meant another.

So it should stand:

```rms
create_terrain BEACH_TERRAIN
{
  base_terrain WATER_A
  land_percent 1
  number_of_clumps 32
  set_scale_by_groups
  terrain_mask 1
}
```

Everything else may stay as it is. Generate the map and see. I take for granted that `BEACH_TERRAIN`, `WATER_A`, `BEACH_DARK`, `WATER_B`, `WATER_C` are defined in a part you did not send.

---

### 564

> **They ask:** My map behaves oddly. Is it this part?
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain OUTSIDE_TERRAIN_BLEND
>   {
>     base_terrain OUTSIDE_TERRAIN
>     land_percent 4
>     number_of_clumps 24
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain MIDDLE_TERRAIN
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 2
>     number_of_clumps 16
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain FIRST_TRANSITION
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 2
>     number_of_clumps 16
>     set_scale_by_groups
>     terrain_mask 1
>   }
> ```

**Vitruvius:** Nothing is broken here: every one of the 3 blocks is closed, and every command is spelled rightly and stands where it belongs. I take for granted that `OUTSIDE_TERRAIN_BLEND`, `OUTSIDE_TERRAIN`, `MIDDLE_TERRAIN`, `BASE_TERRAIN`, `FIRST_TRANSITION` are defined in a part you did not send. If the map still misbehaves, the cause lies in another part: send me that one too.

---

### 565

> **They ask:** Tight or loose? I do not see what I get.
>
> > *[Map of 4,623 characters, whole in the lesson itself.]*

**Vitruvius:** `set_tight_grouping` and `set_loose_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_tight_grouping`, which stands first; if you want the other, change the word.

Here it is as it should be:

```rms
create_object STONE
{
   number_of_objects          3
   number_of_groups           9999
   temp_min_distance_group_placement  40
   group_placement_radius     2
   set_tight_grouping
   set_gaia_object_only
   avoid_forest_zone 3
   max_distance_to_other_zones 3
   actor_area 67
   actor_area_radius 5
   avoid_actor_area 66
   terrain_to_place_on LAYER_C
   min_distance_group_placement  3
}
```

I found nothing else wrong in what you sent. I take for granted that `ICY_SHORE` is defined in a part you did not send.

---

### 566

> **They ask:** My random part has swallowed what comes after it.
>
> > *[Map of 3,159 characters, whole in the lesson itself.]*

**Vitruvius:** The `end_random` that belongs to `start_random` is gone. Each `start_random` needs one after its last chance.

The piece mended:

```rms
start_random
  percent_chance 50 #define SWITCH_A
  percent_chance 50 #define SWITCH_B
end_random
```

Nothing else here troubles me. Try it in the game. I take for granted that `SPAWN_TERRAIN`, `SOUTHERN_TERRAIN` are defined in a part you did not send.

---

### 567

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object STONE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 64
>   max_distance_to_players 65
>   set_circular_placement
>   resource_delta -250
> }
> create_object REED_TREE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 65
>   max_distance_to_players 66
>   set_circular_placement
>   resource_delta 50
> }
> create_object FORAGE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 66
>   max_distance_to_players 67
>   set_circular_placement
>   resource_delta -25
> }
> create_object GOLD
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_scaling_to_map_size
>   min_distance_to_players 67
>   max_distance_to_players 68
>   set_circular_placement
>   resource_delta -700
> }
> create_object STONE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 69
>   max_distance_to_players 68
>   set_circular_placement
>   resource_delta -250
> }
> create_object REED_TREE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 69
>   max_distance_to_players 70
>   set_circular_placement
>   resource_delta 50
> }
> create_object FORAGE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 70
>   max_distance_to_players 71
>   set_circular_placement
>   resource_delta -25
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** For things that belong to nobody, such as GOLD, `set_place_for_every_player` works only together with `set_gaia_object_only`. That line is gone.

```rms
create_object GOLD
{
  number_of_objects 9320
  set_place_for_every_player
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 67
  max_distance_to_players 68
  set_circular_placement
  resource_delta -700
}
```

**2.** In `create_object STONE` the least distance, 69, is greater than the greatest, 68. The game finds no such place and lays nothing, without a word.

```rms
create_object STONE
{
  number_of_objects 9320
  set_place_for_every_player
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 68
  max_distance_to_players 69
  set_circular_placement
  resource_delta -250
}
```

I have read it, not played it: generate it once and look. I take for granted that `REED_TREE` is defined in a part you did not send.

---

### 568

> **They ask:** Please find the mistake.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object STONE
> {
> number_of_objects 5
> number_of_groups 2
> group_placement_radius 3
> set_tight_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 14
> max_distance_to_players 18
> min_distance_group_placement 8
> max_distance_to_other_zones 5
> }
>
> create_object GOLD
> {
> number_of_objects rnd(2, 5)
> number_of_groups 2
> group_placement_radius 2
> set_tight_grouping
> set_gaia_object_only
> min_distance_to_players 36
> set_scaling_to_map_size
> temp_min_distance_group_placement 24
> min_distance_group_placement 12
> }
>
> create_object STONE
> {
> number_of_objects 3
> number_of_groups 1
> group_placement_radius 2
> set_tight_grouping
> set_gaia_object_only
> min_distance_to_players 36
> set_scaling_to_map_size
> temp_min_distance_group_placement 28
> min_distance_group_placement 12
> }
> ```

**Vitruvius:** The game splits the script at every space, so `rnd(2, 5)` falls in two. Write it in one piece: `rnd(2,5)`.

The piece mended:

```rms
create_object GOLD
{
number_of_objects rnd(2,5)
number_of_groups 2
group_placement_radius 2
set_tight_grouping
set_gaia_object_only
min_distance_to_players 36
set_scaling_to_map_size
temp_min_distance_group_placement 24
min_distance_group_placement 12
}
```

The rest is in order.

---

### 569

> **They ask:** Just show me the faulty line and its cure.
>
> ```rms
> <OBJECTS_GENERATION>
> if NOMAD_VERSION
> else
> create_object LOWLAND_PREDATOR {
>   number_of_groups 2
>   set_scaling_to_map_size
>   number_of_objects 1
>   group_variance 2
>   set_loose grouping
>   set_gaia_object_only
>   temp_min_distance_group_placement 15
>   min_distance_group_placement 1
>   terrain_to_place_on LOW_MAP_BASE_TERRAIN
> }
> endif
>
> create_object LOWLAND_STRAGGELR_A {
>   number_of_objects 3
>   set_gaia_object_only
>   set_scaling_to_map_size
>   terrain_to_place_on LOW_MAP_BASE_TERRAIN
> }
> create_object LOWLAND_STRAGGELR_B {
>   number_of_objects 3
>   set_gaia_object_only
>   set_scaling_to_map_size
>   terrain_to_place_on LOW_MAP_BASE_TERRAIN
> }
> create_object LOWLAND_STRAGGELR_C {
>   number_of_objects 2
>   set_gaia_object_only
>   set_scaling_to_map_size
>   terrain_to_place_on LOW_MAP_BASE_TERRAIN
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

### 570

> **They ask:** Something in here is broken.
>
> ```rms
> <LAND_GENERATION>
>   create_land
>   {
>     terrain_type GRAVEYARD_TERRAIN
>     number_of_tiles (MAPSCALE_AREA * 254)
>     base_size 4
>     clumping_factor 15
>     top_border GRAVEYARD_CONSTRAINT
>     left_border GRAVEYARD_CONSTRAINT
>     right_border GRAVEYARD_CONSTRAINT
>     bottom_border GRAVEYARD_CONSTRAINT
>     generate_mode 1
>     border_fuzziness GRAVEYARD_FUZZINESS
>     min_placement_distance GRAVEYARD_SPACING
>     other_zone_avoidance_distance GRAVEYARD_AVOIDANCE
>     zone 54
>     land_id 500
>   }
>
>   if MAPSIZE_ABOVE_MEDIUM
>     create_land
>     {
>       terrain_type GRAVEYARD_TERRAIN
>       number_of_tiles (MAPSCALE_AREA * 254)
>       base_size 4
>       clumping_factor 15
>       top_border GRAVEYARD_CONSTRAINT
>       left_border GRAVEYARD_CONSTRAINT
>       right_border GRAVEYARD_CONSTRAINT
>       bottom__border GRAVEYARD_CONSTRAINT
>       generate_mode 1
>       border_fuzziness GRAVEYARD_FUZZINESS
>       min_placement_distance GRAVEYARD_SPACING
>       other_zone_avoidance_distance GRAVEYARD_AVOIDANCE
>       zone 55
>       land_id 500
>     }
>   endif
>
>   if MAPSIZE_ABOVE_HUGE
>     create_land
>     {
>       terrain_type GRAVEYARD_TERRAIN
>       number_of_tiles (MAPSCALE_AREA * 254)
>       base_size 4
>       clumping_factor 15
>       top_border GRAVEYARD_CONSTRAINT
>       left_border GRAVEYARD_CONSTRAINT
>       right_border GRAVEYARD_CONSTRAINT
>       bottom_border GRAVEYARD_CONSTRAINT
>       generate_mode 1
>       border_fuzziness GRAVEYARD_FUZZINESS
>       min_placement_distance GRAVEYARD_SPACING
>       other_zone_avoidance_distance GRAVEYARD_AVOIDANCE
>       zone 56
>       land_id 500
>     }
>   endif
> ```

**Vitruvius:** `bottom__border` is no command; the name is `bottom_border`. The game says nothing about it: it passes over the word, and the setting is lost.

The piece mended:

```rms
create_land
{
  terrain_type GRAVEYARD_TERRAIN
  number_of_tiles (MAPSCALE_AREA * 254)
  base_size 4
  clumping_factor 15
  top_border GRAVEYARD_CONSTRAINT
  left_border GRAVEYARD_CONSTRAINT
  right_border GRAVEYARD_CONSTRAINT
  bottom_border GRAVEYARD_CONSTRAINT
  generate_mode 1
  border_fuzziness GRAVEYARD_FUZZINESS
  min_placement_distance GRAVEYARD_SPACING
  other_zone_avoidance_distance GRAVEYARD_AVOIDANCE
  zone 55
  land_id 500
}
```

Nothing else here troubles me. Try it in the game. I take for granted that `GRAVEYARD_TERRAIN`, `GRAVEYARD_CONSTRAINT`, `GRAVEYARD_FUZZINESS`, `GRAVEYARD_SPACING`, `GRAVEYARD_AVOIDANCE` are defined in a part you did not send.

---

### 571

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DLC_ROCK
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
> Set_Avoid_Player_Start_Areas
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
> land_percent 1000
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
> }
> number_of_clumps 100
>
> create_terrain DLC_DIRT4
> {
>   min_distance_to_players 12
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

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** `Set_Avoid_Player_Start_Areas` has capitals, and this language tells large letters from small ones. Commands are written small: `set_avoid_player_start_areas`.

```rms
create_terrain DLC_FORESTDEAD
{
base_terrain GRASS
number_of_tiles 84
number_of_clumps 2
spacing_to_other_terrain_types 1
set_avoid_player_start_areas
}
```

**2.** `land_percent 1000` is more than the whole map. The value goes from 0 to 100. I suppose a zero slipped in, and wrote 100; look whether that is what you wanted.

```rms
create_terrain DLC_SAVANNAH
{
base_terrain DESERT
land_percent 100
spacing_to_other_terrain_types 6
number_of_clumps 100
}
```

**3.** The block of `create_terrain DLC_DIRT4` is closed one line too early, and `number_of_clumps 100` is left outside. A setting counts only between the braces.

```rms
create_terrain DLC_DIRT4
{
base_terrain DLC_SAVANNAH
land_percent 100
number_of_clumps 100
}
```

**4.** In `create_terrain DLC_DIRT4` stands `min_distance_to_players 12`, a word for `create_object`. `create_terrain` does not know it.

```rms
create_terrain DLC_DIRT4
{
base_terrain DLC_SAVANNAH
land_percent 100
number_of_clumps 100
}
```

Nothing else here troubles me. Try it in the game. I take for granted that `DLC_MOORLAND` is defined in a part you did not send.

---

### 572

> **They ask:** Is my comment style correct?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain GRASS
> {
>   base_terrain                   DLC_DRYGRASS
>   land_percent                   9
>   number_of_clumps               94
> terrain_mask 1
> }
>
> create_terrain LEAVES
> {
>   base_terrain                   DLC_DRYGRASS
>   land_percent                   4
>   number_of_clumps               94
> terrain_mask 1
> }
>
> create_terrain DIRT3
> {
>   base_terrain                   DLC_DRYGRASS
>   land_percent                   12
>   number_of_clumps               94
> terrain_mask 1
> }
>
> // PH WATER MASKING
>
> create_terrain MED_WATER
> {
> base_terrain WATER
> number_of_clumps               10
> spacing_to_other_terrain_types 2
> land_percent 40
> }
>
> create_terrain MED_WATER
> {
> base_terrain WATER
> number_of_clumps               10
> spacing_to_other_terrain_types 2
> land_percent 40
> }
>
> create_terrain DLC_WATER4
> {
> base_terrain MED_WATER
> number_of_clumps               1000
> spacing_to_other_terrain_types 3
> land_percent 100
> }
> ```

**Vitruvius:** That is a remark as C or XS writes it. Here only `/* ... */` is one, with spaces inside the marks.

Mended:

```rms
/* PH WATER MASKING */
```

The rest of the piece is sound. The game has the last word.

---

### 573

> **They ask:** My map behaves oddly. Is it this part?
>
> ```rms
> <ELEVATION_GENERATION>
>   create_elevation 5
>   {
>     enable_balanced_elevation
>     base_terrain WATER_A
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
>
>   create_elevation 0
>   {
>     enable_balanced_elevation
>     base_terrain PLACEHOLDER_TERRAIN
>
>     if 2_PLAYER_GAME
>       number_of_tiles 0
>       number_of_clumps 0
>     elseif 3_PLAYER_GAME
>       number_of_tiles 0
>       number_of_clumps 0
>     elseif 4_PLAYER_GAME
>       number_of_tiles 0
>       number_of_clumps 0
>     elseif 5_PLAYER_GAME
>       number_of_tiles 0
>       number_of_clumps 0
>     elseif 6_PLAYER_GAME
>       number_of_tiles 0
>       number_of_clumps 0
>     elseif 7_PLAYER_GAME
>       number_of_tiles 0
>       number_of_clumps 0
>     elseif 8_PLAYER_GAME
>       number_of_tiles 0
>       number_of_clumps 0
>     endif
>   }
> ```

**Vitruvius:** I find no fault in it: every one of the 2 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. I take for granted that `WATER_A` is defined in a part you did not send. Whether it plays well is another question, and that one the game must answer.

---

### 574

> **They ask:** Something is incomplete here.
>
> > *[Map of 4,594 characters, whole in the lesson itself.]*

**Vitruvius:** The value after `number_of_clumps` is missing. A word that waits for a number may not stand alone. The number itself is lost, so 512 is my choice and not my knowledge.

So it should stand:

```rms
create_terrain MIDDLE_EDGE
{
  base_terrain PLACEHOLDER_TERRAIN_B
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
}
```

The rest is in order. I take for granted that `BASE_TERRAIN`, `BASE_EDGE`, `MIDDLE_EDGE` are defined in a part you did not send.

---

### 575

> **They ask:** Just show me the faulty line and its cure.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain MELCINA
> {
>   base_terrain                   LAYER_E
>   spacing_to_other_terrain_types 1
>   land_percent                   100
>   number_of_clumps               1000
>   set_flat_terrain_only
>   height_limits 0 0
> }
>
>   create_terrain MELCINA
> {
>   base_terrain                   LAYER_E
>   spacing_to_other_terrain_types 1
>   land_percent                   100
>   number_of_clumps               1000
>   set_flat_terrain_only
>   height_limits 0 0
> }
>
>   create_terrain WOODIES
> {
> if PH_FROZEN
>   base_terrain         LAYER_A
> else
>   base_terrain         LAYER_C
> endif
>
>   if TINY_MAP
>   spacing_to_other_terrain_types 3
>   elseif SMALL_MAP
>   spacing_to_other_terrain_types 3
>   else
>   spacing_to_other_terrain_types 4
>   endif
>
>   if TINY_MAP
>   land_percent                   5
>   elseif SMALL_MAP
>   land_percent                   6
>   elseif MEDIUM_MAP
>   land_percent                   7 /* 8 */
>   else
>   land_percent                   7 /*9 */
>   endif
>   number_of_clumps               12
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> if 2_TEAM_GAME
>   if TEAM1_SIZE2
>     if TEAM2_SIZE2
>
> #define STM_SPLITFOREST
>
>     else
>
> #define STM_STANDARDFOREST
>
>     endif
>   elseif TEAM1_SIZE3
>     if TEAM2_SIZE3
>
> #define STM_SPLITFOREST
>
>     else
>
> #define STM_STANDARDFOREST
>
>     endif
>
>   elseif TEAM1_SIZE4
>
>     if TEAM2_SIZE4
>
> #define STM_SPLITFOREST
>
>     else
>
> #define STM_STANDARDFOREST
>
>     endif
>   else
>
> #define STM_STANDARDFOREST
>
>   endif
>
> elseif 2_PLAYER_GAME
>
> #define STM_SPLITFOREST
>
> else
>
> #define STM_STANDARDFOREST
>
> endif
> ```

**Vitruvius:** Wrong:

```rms
land_percent                   7 /*9 */
```

Right:

```rms
land_percent                   7 /* 9 */
```

Between `/*` and the first word a space is missing. Without it this is no remark to the game.

---

### 576

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> /* TERRAIN_GENERATION: Replace terrains with other terrains */
> <TERRAIN_GENERATION>
> /* Color correction selection - Based upon Biome selected prior */
> if PH_ALPINE        color_correction  CC_WINTER
> elseif PH_SPRING      color_correction  CC_SPRING
> elseif PH_SPRING_C      color_correction  CC_SPRING
> elseif PH_MEDISOUTH      color_correction  CC_SUMMER
> elseif PH_TROPHICALSOUTH  color_correction  CC_RAINFOREST
> elseif PH_TROPHICALSOUTH_B  color_correction  CC_RAINFOREST
> elseif PH_TROPHICALEAST    color_correction  CC_JUNGLE
> elseif PH_DESERT      color_correction  CC_DESERT
> elseif PH_AFRICAN      color_correction  CC_SAVANNAH
> elseif PH_ASIAN       color_correction  CC_SUMMER
> elseif PH_ASIAN_B      color_correction  CC_STEPPES
> elseif PH_AUTUMN      color_correction  CC_AUTUMN
> elseif PH_AUTUMN_B      color_correction  CC_AUTUMN
> elseif PH_FROZEN      color_correction  CC_ARCTIC
> else
>
> create_terrain TEMP_TERRAIN
> {
>   base_terrain DLC_ROADGRAVEL          /* Terrain type to create new terrain from */
>   land_percent                100    /* 100% of map area covered in TEMP_TERRAIN */
> }
> set_avoid_player_start_areas      /* Avoids placing TEMP_TERRAIN in player starting areas */
>
> create_terrain DLC_ROADRGAVEL
> {
>   base_terrain TEMP_TERRAIN      /* Terrain type to create new terrain from */
>   land_percent                100    /* 100% coverage of DLC_ROADGRAVEL */
>   number_of_clumps            9001  /* Maximum clumps for extensive road network */
>   spacing_to_other_terrain_types 1  /* 1-tile distance to other terrain types */
> }
>
> create_terrain WOODIES
> {
>   base_terrain LAYER_A          /* Terrain type to create new terrain from */
>   land_percent                800      /* Percentage of map covered in WOODIES */
>   number_of_clumps            32    /* Number of WOODIES clumps */
>   set_scale_by_groups              /* Scales clumps by map size */
>   set_avoid_player_start_areas      /* Avoids placing WOODIES in player starting areas */
>   spacing_to_other_terrain_types 1  /* 1-tile distance to other terrain types */
> }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** The `endif` that belongs to `if PH_ALPINE` is gone. Each `if` needs one, however many `elseif` stand between.

```rms
if PH_ALPINE        color_correction  CC_WINTER
elseif PH_SPRING      color_correction  CC_SPRING
elseif PH_SPRING_C      color_correction  CC_SPRING
elseif PH_MEDISOUTH      color_correction  CC_SUMMER
elseif PH_TROPHICALSOUTH  color_correction  CC_RAINFOREST
elseif PH_TROPHICALSOUTH_B  color_correction  CC_RAINFOREST
elseif PH_TROPHICALEAST    color_correction  CC_JUNGLE
elseif PH_DESERT      color_correction  CC_DESERT
elseif PH_AFRICAN      color_correction  CC_SAVANNAH
elseif PH_ASIAN       color_correction  CC_SUMMER
elseif PH_ASIAN_B      color_correction  CC_STEPPES
elseif PH_AUTUMN      color_correction  CC_AUTUMN
elseif PH_AUTUMN_B      color_correction  CC_AUTUMN
elseif PH_FROZEN      color_correction  CC_ARCTIC
else
endif
```

**2.** The block of `create_terrain TEMP_TERRAIN` is closed one line too early, and `set_avoid_player_start_areas      /* Avoids placing TEMP_TERRAIN in player starting areas */` is left outside. A setting counts only between the braces.

```rms
create_terrain TEMP_TERRAIN
{
  base_terrain DLC_ROADGRAVEL          /* Terrain type to create new terrain from */
  land_percent                100    /* 100% of map area covered in TEMP_TERRAIN */
  set_avoid_player_start_areas      /* Avoids placing TEMP_TERRAIN in player starting areas */
}
```

**3.** There is no `DLC_ROADRGAVEL`. The name is `DLC_ROADGRAVEL`. The game does not complain of a name it does not know, so you only see it on the map.

```rms
create_terrain DLC_ROADGRAVEL
{
  base_terrain TEMP_TERRAIN      /* Terrain type to create new terrain from */
  land_percent                100    /* 100% coverage of DLC_ROADGRAVEL */
  number_of_clumps            9001  /* Maximum clumps for extensive road network */
  spacing_to_other_terrain_types 1  /* 1-tile distance to other terrain types */
}
```

**4.** A percentage cannot pass 100, and here it does. I took the zeros away, which leaves 8. If you meant another share, write that.

```rms
create_terrain WOODIES
{
  base_terrain LAYER_A          /* Terrain type to create new terrain from */
  land_percent                8      /* Percentage of map covered in WOODIES */
  number_of_clumps            32    /* Number of WOODIES clumps */
  set_scale_by_groups              /* Scales clumps by map size */
  set_avoid_player_start_areas      /* Avoids placing WOODIES in player starting areas */
  spacing_to_other_terrain_types 1  /* 1-tile distance to other terrain types */
}
```

The rest is in order. I take for granted that `TEMP_TERRAIN` is defined in a part you did not send.

---

### 577

> **They ask:** check this please
>
> ```rms
> <OBJECTS_GENERATION>
> if EL_DORADO
> else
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
>   max_distance_to_other_zones  7
> }
>
> /* FAR GOLD */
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
>   if MFORUMBLE
>   min_distance_to_players    12
>   max_distance_to_players    18
>   else
>   min_distance_to_players    18
>   max_distance_to_players    26
>   endif
>   min_distance_group_placement  7
>   max_distance_to_other_zones  7
> }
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
>   set_tight grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    18
>   max_distance_to_players    26
>   min_distance_group_placement  7
>   max_distance_to_other_zones  7
> }
>
> endif
> ```

**Vitruvius:** `set_tight grouping` must be one word: `set_tight_grouping`. Cut in two, it is no command, and the setting is lost.

Here it is as it should be:

```rms
create_object GOLD
{
     if GOLDENOUGH
     number_of_objects 7
     elseif GOLDGOOD
     number_of_objects 6
     elseif GOLDNOTSOGOOD
     number_of_objects 5
     elseif GOLDTOOLITTLE
     number_of_objects 4
     elseif GOLDALMOSTGONE
     number_of_objects 4
     elseif RANOUTOFGOLDDAMMIT
     number_of_objects 3
     endif
     group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    18
  max_distance_to_players    26
  min_distance_group_placement  7
  max_distance_to_other_zones  7
}
```

The rest is in order.

---

### 578

> **They ask:** Debug this piece of a random map script.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain LAYER_A
> {
> base_terrain LAYER_B
> number_of_clumps 6
> spacing_to_other_terrain_types 0
> land_percent 6
> set_scale_by_groups
> terrain_mask 1
> }
>
> create_terrain LAYER_B
> {
> base_terrain LAYER_A
> number_of_clumps 6
> spacing_to_other_terrain_types 0
> land_percent 4
> set_scale_by_groups
> terrain_mask 1
> }
> }
>
> create_terrain LAYER_E
> {
> base_terrain LAYER_B
> number_of_clumps 6
> spacing_to_other_terrain_types 1
> land_percent 1
> set_scale_by_groups
> terrain_mask 1
> }
>
> create_terrain LAYER_F
> {
> base_terrain LAYER_B
> number_of_clumps 6
> spacing_to_other_terrain_types 1
> land_percent 1
> set_scale_by_groups
> terrain_mask 1
> }
>
> create_terrain LAYER_B
> {
> base_terrain WATER
> number_of_clumps 1
> spacing_to_other_terrain_types 10
> set_avoid_player_start_areas 27
> clumping_factor 25
> land_percent 1
> set_scale_by_groups
> }
> ```

**Vitruvius:** There is one `}` too many: the block of `create_terrain LAYER_B` is already closed when it comes.

Put this in its place:

```rms
create_terrain LAYER_B
{
base_terrain LAYER_A
number_of_clumps 6
spacing_to_other_terrain_types 0
land_percent 4
set_scale_by_groups
terrain_mask 1
}
```

The rest of the piece is sound. The game has the last word.

---

### 579

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object BOAR
> {
> number_of_objects 1
> number_of_groups 1
> set_loose_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 16
> max_distance_to_players 11
> }
>
> create_object DEER
> {
> terrain_to_place_on DIRT3
> number_of_objects 3
> number_of_groups 3
> set_loose_grouping
>   set_tight_grouping
> set_gaia_object_only
> set_scaling_to_map_size
> temp_min_distance_group_placement 25
> min_distance_group_placement 6
> }
>
> create_object GOLD
> {
> terrain_to_place_on DIRT3
> number_of_objects 5
> number_of_groups 6
> group_placement_radius 2
> set_tight_grouping
> set_gaia_object_only
> set_scaling_to_map_size
> temp_min_distance_group_placement 16
> min_distance_group_placement 7
> }
>
> create_object STONE
> {
> terrain_to_place_on DIRT3
> number_of_objects 3
> number_of_groups 5
> group_placement_radius 2
> set_tight_grouping
> set_gaia_object_only
> set_scaling_to_map_size
> temp_min_distance_group_placement 18
> min_distance_group_placement 7
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** In `create_object BOAR` the least distance, 16, is greater than the greatest, 11. The game finds no such place and lays nothing, without a word.

```rms
create_object BOAR
{
number_of_objects 1
number_of_groups 1
set_loose_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 11
max_distance_to_players 16
}
```

**2.** `set_loose_grouping` and `set_tight_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_loose_grouping`, which stands first; if you want the other, change the word.

```rms
create_object DEER
{
terrain_to_place_on DIRT3
number_of_objects 3
number_of_groups 3
set_loose_grouping
set_gaia_object_only
set_scaling_to_map_size
temp_min_distance_group_placement 25
min_distance_group_placement 6
}
```

I found nothing else wrong in what you sent.

---

### 580

> **They ask:** The lots do not fall as I expect.
>
> ```rms
> <PLAYER_SETUP>
> /* ****************************************************** */
>
> start_random
>   percent_chance 100 #define SY_PONDARENA
> end_random
>
> /* ****************************************************** */
>
>   if SY_PONDARENA
>
> /* ****************************************************** */
>
> /* Pondarena (3-28-14) */
>
> start_random
>   percent_chance 80
>     #define OAK
>   percent_chance 50
>     #define PINE
> end_random
>
> if OAK
>   #const GROUND 0
>   #const WOODS 10
>   #const PATCH 6
> elseif PINE
>   #const GROUND 9
>   #const WOODS 19
>   #const PATCH 3
> endif
>
> <LAND_GENERATION>
> base_terrain WOODS
> create_player_lands
> {
>   terrain_type GROUND
>   land_percent 100
>   top_border 5
>   bottom_border 5
>   right_border 5
>   left_border 5
>   base_size 12
> }
>
> <ELEVATION_GENERATION>
>
> <TERRAIN_GENERATION>
> create_terrain DESERT
> {
>   base_terrain GROUND
>   land_percent 100
>   if TINY_MAP
>     spacing_to_other_terrain_types 10
>   elseif SMALL_MAP
>     spacing_to_other_terrain_types 12
>   elseif MEDIUM_MAP
>     spacing_to_other_terrain_types 14
>   elseif LARGE_MAP
>     spacing_to_other_terrain_types 16
>   elseif HUGE_MAP
>     spacing_to_other_terrain_types 18
>   elseif GIGANTIC_MAP
>     spacing_to_other_terrain_types 20
>   endif
> }
> create_terrain WOODS
> {
>   base_terrain GROUND
>   land_percent 100
>   number_of_clumps 1000
>   set_avoid_player_start_areas
> }
> create_terrain GROUND
> {
>   base_terrain DESERT
>   land_percent 100
> }
> create_terrain WATER
> {
>   base_terrain GROUND
>   land_percent 100
>   if TINY_MAP
>     spacing_to_other_terrain_types 30
>   elseif SMALL_MAP
>     spacing_to_other_terrain_types 34
>   elseif MEDIUM_MAP
>     spacing_to_other_terrain_types 38
>   elseif LARGE_MAP
>     spacing_to_other_terrain_types 42
>   elseif HUGE_MAP
>     spacing_to_other_terrain_types 46
>   elseif GIGANTIC_MAP
>     spacing_to_other_terrain_types 50
>   endif
>   set_avoid_player_start_areas
> }
> create_terrain MED_WATER
> {
>   base_terrain WATER
>   land_percent 100
>   spacing_to_other_terrain_types 3
> }
> create_terrain DEEP_WATER
> {
>   base_terrain MED_WATER
>   land_percent 100
>   spacing_to_other_terrain_types 5
> }
> create_terrain WOODS
> {
>   base_terrain GROUND
>   land_percent 5
>   number_of_clumps 12
>   set_scale_by_groups
>   set_avoid_player_start_areas
> }
> create_terrain PATCH
> {
>   base_terrain GROUND
>   land_percent 15
>   number_of_clumps 24
>   set_scale_by_groups
> }
>
> endif
> ```

**Vitruvius:** The chances add up to 130. Only the first 99 count, so what stands last is drawn less often than you wrote, or never. Together they should make 100, so I lowered the first of them.

The piece mended:

```rms
start_random
  percent_chance 50
    #define OAK
  percent_chance 50
    #define PINE
end_random
```

I found nothing else wrong in what you sent.

---

### 581

> **They ask:** What is wrong in this part of my map?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object MAP_REVEALER
> {
>   number_of_objects 1
>   number_of_groups 1
>   set_gaia_object_only
>   actor_area_to_place_in 20
>   actor_area 23
>   actor_area_radius 3
> }
>
> create_object DLC_STELAE_C
> {
>   number_of_objects rnd(1, 3)
>   number_of_groups 1
>   set_gaia_object_only
>   actor_area_to_place_in 20
>   actor_area 21
>   actor_area_radius 14
>   min_distance_group_placement 1
> }
>
> create_object MAP_REVEALER
> {
>   number_of_objects 1
>   number_of_groups 1
>   set_gaia_object_only
>   actor_area_to_place_in 22
>   avoid_actor_area 23
>   actor_area 24
>   actor_area_radius 0
> }
>
> create_object MAP_REVEALER
> {
>   number_of_objects 1
>   number_of_groups 1
>   set_gaia_object_only
>   actor_area_to_place_in 24
>   actor_area 27
> if STRANGEROOM
>   if MAPSIZE_TINY
>   actor_area_radius 5
>   elseif MAPSIZE_SMALL
>   actor_area_radius 5
>   else
>   actor_area_radius 4
>   endif
> else
>   actor_area_radius 2
> endif
> }
> ```

**Vitruvius:** The game splits the script at every space, so `rnd(1, 3)` falls in two. Write it in one piece: `rnd(1,3)`.

The piece mended:

```rms
create_object DLC_STELAE_C
{
  number_of_objects rnd(1,3)
  number_of_groups 1
  set_gaia_object_only
  actor_area_to_place_in 20
  actor_area 21
  actor_area_radius 14
  min_distance_group_placement 1
}
```

I found nothing else wrong in what you sent.

---

### 582

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <TERRAIN_GENERATION>
> /* PRIMARY PATCH*/
>
>    create_terrain LAYER_B
> {
> if PH_FROZEN
>   base_terrain         LAYER_C
> else
>   base_terrain         LAYER_A
> endif
>   number_of_clupms               16
>   spacing_to_other_terrain_types 0
>   land_percent                   2
>   set_scale_by_size
> }
>
>    create_terrain DLC_ROCK
> {
>   base_terrain                   LAYER_B
>   number_of_clumps               1000
>   spacing_to_other_terrain_types 2
>   land_percent                   100
>   set_scale_by_size
> }
>
> if PH_FROZEN
>   create_terrain   LAYER_C
> else
>   create_terrain   LAYER_A
> endif
> {
>   base_terrain                   LAYER_B
>   number_of_clumps               1000
>   spacing_to_other_terrain_types 0
>   land_percent                   100
>   set_scale_by_size
> terrain_mask 1
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `*/` sticks to the word before it, so the game does not see where the remark ends, and goes on treating the script as remark.

```rms
/* PRIMARY PATCH */
```

**2.** In `create_terrain LAYER_B` the word `number_of_clupms` is misspelt. It should be `number_of_clumps`. There is no error message for this, so the line simply does nothing.

```rms
create_terrain LAYER_B
{
if PH_FROZEN
  base_terrain         LAYER_C
else
  base_terrain         LAYER_A
endif
  number_of_clumps               16
  spacing_to_other_terrain_types 0
  land_percent                   2
  set_scale_by_size
}
```

I found nothing else wrong in what you sent.

---

### 583

> **They ask:** I deleted something by accident, and I do not know what.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain MIDDLE_TERRAIN
>   {
>     base_terrain PLACEHOLDER_TERRAIN_A
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>     base_terrain MIDDLE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 2
>   }
>
>   create_terrain MIDDLE_EDGE
>   {
>     base_terrain MIDDLE_TERRAIN
>     number_of_tiles 64
>     number_of_clumps 32
>     set_scale_by_size
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain MIDDLE_TERRAIN_BLEND_C
>   {
>     base_terrain MIDDLE_TERRAIN
>     number_of_tiles 64
>     number_of_clumps 32
>     set_scale_by_size
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain MIDDLE_TERRAIN
>   {
>     base_terrain PLACEHOLDER_TERRAIN_A
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
> ```

**Vitruvius:** `create_terrain MIDDLE_TERRAIN` has no closing `}`. That one sign keeps the commands apart.

The piece mended:

```rms
create_terrain MIDDLE_TERRAIN
{
  base_terrain PLACEHOLDER_TERRAIN_A
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
}
```

Everything else may stay as it is. Generate the map and see. I take for granted that `MIDDLE_TERRAIN`, `MIDDLE_EDGE`, `MIDDLE_TERRAIN_BLEND_C` are defined in a part you did not send.

---

### 584

> **They ask:** Does this hold together?
>
> > *[Map of 3,241 characters, whole in the lesson itself.]*

**Vitruvius:** This piece is sound: every one of the 27 blocks is closed, and every command is spelled rightly and stands where it belongs. I take for granted that `PLACEHOLDER_1`, `SAND` are defined in a part you did not send. Whether it plays well is another question, and that one the game must answer.

---

### 585

> **They ask:** I set the size in two ways, to be sure. Is that good?
>
> ```rms
> <TERRAIN_GENERATION>
> #define WMASK_NOSEASONS
> #include_drs F_WaterMasking.inc
>
> create_terrain JUNGLE
> {
>   base_terrain                   GRASS2
>   spacing_to_other_terrain_types 4
>   land_percent                   3
>   number_of_tiles 400
>   number_of_clumps               7
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> create_terrain JUNGLE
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
>   base_terrain                   GRASS3
>   spacing_to_other_terrain_types 3
>   land_percent                   4
>   number_of_clumps               8
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> create_terrain FOREST
> {
>   base_terrain                   DIRT3
>   spacing_to_other_terrain_types 3
>   land_percent                   4
>   number_of_clumps               6
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> create_terrain PINE_FOREST
> {
>   base_terrain                   DIRT2
>   spacing_to_other_terrain_types 3
>   land_percent       2
>   number_of_clumps               6
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> ```

**Vitruvius:** You give the size of `create_terrain JUNGLE` twice, once in percent and once in tiles. Only one of them may stand there.

Here it is as it should be:

```rms
create_terrain JUNGLE
{
  base_terrain                   GRASS2
  spacing_to_other_terrain_types 4
  land_percent                   3
  number_of_clumps               7
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

I found nothing else wrong in what you sent.

---

### 586

> **They ask:** Can you mend this?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DIRT3 { base_terrain DIRT land_percent 100 }
> create_terrain DIRT3 { base_terrain DIRT land_percent 100 }
>
> create_terrain GRASS {
>   base_terrain DIRT3
>   land_percent 10
>   number_of_clumps 16
>   set_scale_by_groups
>   terrain_mask 1
> }
> create_terrain GRASS3 {
>   base_terrain DIRT3
>   land_percent 10
>   number_of_clumps 16
>   set_scale_by_groups
>   terrain_mask 1
> }
>
> /* lowlands
> create_terrain MEDITERRANEAN_FOREST {
>   base_terrain GRASS2
>   land_percent 1
>   number_of_clumps 6
>   set_scale_by_groups
>   set_avoid_player_start_areas 15
>   spacing_to_other_terrain_types 0
>   terrain_mask 2
> }
> create_terrain DLC_JUNGLEGRASS {
>   base_terrain GRASS2
>   land_percent 6
>   number_of_clumps 12
>   set_scale_by_groups
>   terrain_mask 1
> }
>
> /* water mixing */
> create_terrain WATER {
>   base_terrain DLC_WATER5
>   land_percent 100
>   number_of_clumps 9320
>   terrain_mask 1
>   spacing_to_other_terrain_types 1
> }
> ```

**Vitruvius:** The `*/` at the end of this remark is missing, and the remark swallows what comes after it. A later `*/` does not save you, for remarks may stand inside one another, and each needs its own end.

Mended:

```rms
/* lowlands  */
```

I found nothing else wrong in what you sent.

---

### 587

> **They ask:** More than one thing is wrong here. Mend them.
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
>   botttom_border    28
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
>   terrain_type                     LAYER_C
>   land_percent                     100
>   bottom_border    28
>   left_border    25
>   top_border    11
>   right_border    11
>   base_elevation 4
> }
> zone 81
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `botttom_border` is no command; the name is `bottom_border`. The game says nothing about it: it passes over the word, and the setting is lost.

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

**2.** The block of `create_land` is closed one line too early, and `zone 81` is left outside. A setting counts only between the braces.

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

Nothing else here troubles me. Try it in the game.

---

### 588

> **They ask:** I pasted something and now the script is not read properly.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_specific_terrain OUTSIDE_TERRAIN 5
>   }
>
>   create_terrain OUTSIDE_TERRAIN
>   {
>     base_terrain BASE_TERRAIN
>     number_of_tiles 256
>     number_of_clumps 128
>     set_scale_by_size
>     set_scale_by_groups
>     spacing_to_specific_terrain PLACEHOLDER_TERRAIN_A 4
>     terrain_mask 1
>   }
>
>   create_terrain OUTSIDE_TERRAIN
>   {
>     base_terrain BASE_TERRAIN
>     number_of_tiles 128
>     number_of_clumps 64
>     set_scale_by_size
>     set_scale_by_groups
>     spacing_to_specific_terrain PLACEHOLDER_TERRAIN_A 3
>     terrain_mask 1
>   }
>
>   create_terrain OUTSIDE_TERRAIN
>   {
>     base_terrain BASE_TERRAIN
>     number_of_tiles 64
>     number_of_clumps 32
>     set_scale_by_size
>     set_scale_by_groups
>     spacing_to_specific_terrain PLACEHOLDER_TERRAIN_A 2
>     terrain_mask 1
>   }
>
>   create_terrain OUTSIDE_TERRAIN
>   {
>     base_terrain BASE_TERRAIN
>     number_of_tiles 64
>     number_of_clumps 32
>     set_scale_by_size
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
> }
> ```

**Vitruvius:** There is one `}` too many: the block of `create_terrain BASE_TERRAIN` is already closed when it comes.

So it should stand:

```rms
create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
```

The rest is in order. I take for granted that `BASE_TERRAIN`, `OUTSIDE_TERRAIN` are defined in a part you did not send.

---

### 589

> **They ask:** Just show me the faulty line and its cure.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain SNOW_FOREST {
>   base_terrain WET_GRAVEL
>   land_percent 1
>   number_of_clumps 3
>   set_scale_by_groups
>   set_avoid_player_start_areas 18
>   spacing_to_other_terrain_types 2
>   set_flat_terrain_only
>   terrain_mask 2
> }
>
> create_terrain GRAVEL { base_terrain WET_GRAVEL land_percent 100 }
> create_terrain GRAVEL { base_terrain WET_GRAVEL land_percent 100 }
> create_terrain GRAVEL { base_terrain WET_GRAVEL land_percent 100 }
> create_terrain GRAVEL { base_terrain WET_GRAVEL land_percent 100 }
> create_terrain GRAVEL { base_terrain WET_GRAVEL land_percent 100 }
>
> create_terrain WET_GRAVEL {
>   base_terrain GRAVEL
>   land_percent 10
>   number_of_clumps
>   set_scale_by_groups
> }
>
> create_terrain SNOW_STRONG {
>   base_terrain GRAVEL
>   land_percent 100
>   number_of_clumps 9320
>   terrain_mask 1
>   height_limits 12 13
> }
> ```

**Vitruvius:** Wrong:

```rms
number_of_clumps
```

Right:

```rms
number_of_clumps 10
```

The value after `number_of_clumps` is missing. A word that waits for a number may not stand alone. The number itself is lost, so 10 is my choice and not my knowledge.

---

### 590

> **They ask:** check this please
>
> ```rms
> <OBJECTS_GENERATION>
> if REGICIDE
> create_object KING
> {
>   set_place_for_every_player
>   min_distance_to_players 0
>   max_distance_to_players 4
>   set_circular_placement
>   find_closest
> }
> endif
>
> create_object LUMBER_CAMP
> {
>   number_of_objects 1
>   set_place_for_every_player
>   terrain_to_place_on GRASS3
>   min_distance_to_players 6
>   max_distance_to_players 8
>    set_circular_placement
> }
>
> create_object OAK_FOREST_TREE
> {
>   number_of_objects rnd(11, 14)
>   number_of_groups 5
>   set_place_for_every_player
>   set_gaia_object_only
>   terrain_to_place_on GRASS3
>   min_distance_to_players 6
>   max_distance_to_players 12
>    set_circular_placement
>   temp_min_distance_group_placement 2
> }
>
> create_object MILL
> {
>   number_of_objects 1
>   set_place_for_every_player
>   terrain_to_place_on GRASS3
>   min_distance_to_players 6
>   max_distance_to_players 8
>    set_circular_placement
> }
>
> create_object YURT3
> {
>   number_of_objects 1
>   set_place_for_every_player
>   terrain_to_place_on GRASS3
>   min_distance_to_players 6
>   max_distance_to_players 8
>    set_circular_placement
> }
>
> create_object SCOUT
> {
>   number_of_objects 1
>   set_place_for_every_player
>   terrain_to_place_on GRASS3
>   min_distance_to_players 2
>   max_distance_to_players 4
>    set_circular_placement
> }
> ```

**Vitruvius:** The game splits the script at every space, so `rnd(11, 14)` falls in two. Write it in one piece: `rnd(11,14)`.

So it should stand:

```rms
create_object OAK_FOREST_TREE
{
  number_of_objects rnd(11,14)
  number_of_groups 5
  set_place_for_every_player
  set_gaia_object_only
  terrain_to_place_on GRASS3
  min_distance_to_players 6
  max_distance_to_players 12
   set_circular_placement
  temp_min_distance_group_placement 2
}
```

I have read it, not played it: generate it once and look.

---

[Next page](wounds_v1_21.md)
