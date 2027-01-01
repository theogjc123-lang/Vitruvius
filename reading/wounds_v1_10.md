# Bug and cure: real maps, broken and mended, page 10 of 34

### 271

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object STONE
> {
> number_of_objects 4
> group_placement_radius 3
> set_tight_grouping
> set_place_for_every_player
> min_distance_to_players 19
> max_distance_to_players 27
> min_distance_group_placement 7
> max_distance_to_other_zones 7
> }
>
> create_object GOLD
> {
> number_of_objects 3
> number_of_groups 2
> group_placement_radius 2
> set_tight_grouping
>   set_loose_grouping
> set_gaia_object_only
> min_distance_to_players 40
> set_scaling_to_map_size
> temp_min_distance_group_placement 20
> min_distance_group_placement 12
> }
>
> create_object STONE
> {
> number_of_objects 3
> number_of_groups 1
> group_placement_radius 2
> set_tight grouping
> set_gaia_object_only
> min_distance_to_players 40
> set_scaling_to_map_size
> temp_min_distance_group_placement 20
> min_distance_group_placement 12
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `set_gaia_object_only` is missing. No player can own STONE, so `set_place_for_every_player` needs it beside it, or nothing is placed.

```rms
create_object STONE
{
number_of_objects 4
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 19
max_distance_to_players 27
min_distance_group_placement 7
max_distance_to_other_zones 7
}
```

**2.** `set_tight_grouping` and `set_loose_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_tight_grouping`, which stands first; if you want the other, change the word.

```rms
create_object GOLD
{
number_of_objects 3
number_of_groups 2
group_placement_radius 2
set_tight_grouping
set_gaia_object_only
min_distance_to_players 40
set_scaling_to_map_size
temp_min_distance_group_placement 20
min_distance_group_placement 12
}
```

**3.** `set_tight grouping` must be one word: `set_tight_grouping`. Cut in two, it is no command, and the setting is lost.

```rms
create_object STONE
{
number_of_objects 3
number_of_groups 1
group_placement_radius 2
set_tight_grouping
set_gaia_object_only
min_distance_to_players 40
set_scaling_to_map_size
temp_min_distance_group_placement 20
min_distance_group_placement 12
}
```

I have read it, not played it: generate it once and look.

---

### 272

> **They ask:** Do capitals matter in a map script?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DIRT3
> {
>   base_terrain                   DLC_DRYGRASS
>   land_percent                   2
>   Number_of_clumps               16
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
> }
> ```

**Vitruvius:** `Number_of_clumps` has capitals, and this language tells large letters from small ones. Commands are written small: `number_of_clumps`.

Mended:

```rms
create_terrain DIRT3
{
  base_terrain                   DLC_DRYGRASS
  land_percent                   2
  number_of_clumps               16
spacing_to_other_terrain_types 0
/*
terrain_mask 1
*/
}
```

Nothing else here troubles me. Try it in the game. I take for granted that `DLC_BOGLAND` is defined in a part you did not send.

---

### 273

> **They ask:** Check the braces and the spelling for me.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DIRT3 { base_terrain ICE land_percent 100 } create_terrain DIRT3 { base_terrain ICE land_percent 100 number_of_clumps 9320 }
> create_terrain ICE { base_terrain GRAVEL_DEFAULT land_percent 2 spacing_to_other_terrain_types 4 clumping_factor 40 set_avoid_player_start_areas 20 }
> create_terrain DIRT3 { base_terrain ICE land_percent 100 } create_terrain DIRT3 { base_terrain ICE land_percent 100 number_of_clumps 9320 }
> create_terrain ICE { base_terrain GRAVEL_DEFAULT land_percent 2 spacing_to_other_terrain_types 4 clumping_factor 40 set_avoid_player_start_areas 20 }
> create_terrain DIRT3 { base_terrain ICE land_percent 100 } create_terrain DIRT3 { base_terrain ICE land_percent 100 number_of_clumps 9320 }
> create_terrain ICE { base_terrain GRAVEL_DEFAULT land_percent 2 spacing_to_other_terrain_types 4 clumping_factor 40 set_avoid_player_start_areas 20 }
> ```

**Vitruvius:** Nothing is broken here: every one of the 9 blocks is closed, and every command is spelled rightly and stands where it belongs. If the map still misbehaves, the cause lies in another part: send me that one too.

---

### 274

> **They ask:** My random part has swallowed what comes after it.
>
> ```rms
> <OBJECTS_GENERATION>
> if NOEWMODE_STAYNOMADIC
>
> /* SPECIAL STUFF FOR REGICIDE */
>
>   if REGICIDE
>
> create_object KING
> {
>   set_place_for_every_player
>   min_distance_to_players       2
>   max_distance_to_players       12
> }
> create_object VILLAGER
> {
>   set_place_for_every_player
>   number_of_objects 7
>   if LUDIKRIS_MAP
>   temp_min_distance_group_placement  45
>   elseif TINY_MAP
>   temp_min_distance_group_placement  28
>   elseif SMALL_MAP
>   temp_min_distance_group_placement  34
>   else
>   temp_min_distance_group_placement  40
>   endif
>   avoid_forest_zone 2
>   min_distance_group_placement 2
>  }
>   endif
>
> endif
>
> if NOEWMODE_STAYNOMADIC
>
> start_random
> percent_chance 50
> create_object HERDABLE_A
> percent_chance 50
> create_object HERDABLE_B
> end_random
> {
>    number_of_objects 2
>    number_of_groups  999
>    set_loose_grouping
>    set_gaia_object_only
>    temp_min_distance_group_placement  23
>    avoid_forest_zone 3
>    min_distance_group_placement 3
> }
>
> create_object HUNTABLE
> {
>    number_of_objects 3
>    number_of_groups  999
>    set_loose_grouping
>    set_gaia_object_only
>    temp_min_distance_group_placement  24
>    avoid_forest_zone 3
>    min_distance_group_placement 3
> }
>
> start_random
> percent_chance 50
> create_object LURABLE_A
> percent_chance 50
> create_object LURABLE_B
> {
>    number_of_objects 1
>    number_of_groups  999
>    set_loose_grouping
>    set_gaia_object_only
>    temp_min_distance_group_placement  24
>    avoid_forest_zone 3
>    min_distance_group_placement 3
> }
>
> create_object GOLD
> {
>   number_of_groups      999
>   temp_min_distance_group_placement    21 /* from 24 */
>   number_of_objects          4
>   group_placement_radius     3
>   set_tight_grouping
>   set_gaia_object_only
>   actor_area 66
>   actor_area_radius 4
>   avoid_forest_zone 3
> }
>
> create_object STONE
> {
>   number_of_groups      999
>   temp_min_distance_group_placement    24 /* from 27 */
>   number_of_objects          3
>   group_placement_radius     3
>   set_tight_grouping
>   set_gaia_object_only
>   avoid_actor_area 66
>   avoid_forest_zone 3
> }
>
> create_object BIRDS_A
> {
>    number_of_objects         4
>    set_scaling_to_map_size
> }
>
> create_object STRAGGLER
> {
>   number_of_objects          15
>   set_gaia_object_only
>   set_scaling_to_map_size
>   avoid_actor_area 66
>   avoid_actor_area 67
>   avoid_forest_zone 3
> }
>
> endif
>
> <ELEVATION_GENERATION>
>
> #define GNRELEV_HEIGHT02
> #define GNRELEV_INTENSITY_I
> #define GNRELEV_LAY_A
>
> #include_drs GeneratingElevation.inc
> ```

**Vitruvius:** `start_random` is opened and never closed: `end_random` is missing. Without it the lots do not end where you meant.

So it should stand:

```rms
start_random
percent_chance 50
create_object LURABLE_A
percent_chance 50
create_object LURABLE_B
end_random
```

The rest of the piece is sound. The game has the last word.

---

### 275

> **They ask:** Just show me the faulty line and its cure.
>
> ```rms
> <TERRAIN_GENERATION>
> if DESERT_MAP
>    create_terrain DESERT
> {
>   base_terrain                   DIRT
>   number_of_clumps               10
>   spacing_to_other_terrain_types 1
>   lannd_percent                   4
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
> endif
> ```

**Vitruvius:** Wrong:

```rms
lannd_percent                   4
```

Right:

```rms
land_percent                   4
```

`lannd_percent` is no command; the name is `land_percent`. The game says nothing about it: it passes over the word, and the setting is lost.

---

### 276

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object HAWK
> {
>    number_of_objects         6
>    set_scaling_to_map_size
> }
>
> create_object WOLF
> {
>   number_of_groups          3
>   set_loose_grouping
> start random
> percent_chance 75
>   number_of_objects 1
> percent_chance 25
>   number_of_objects 2
> end_random
>
>   set_scaling_to_map_size
>   set_gaia_object_only
>   min_distance_group_placement 12
>   min_distance_to_players    40
>   max_distance_to_players    120
> }
>
> create_object DEER
> {
>    number_of_objects 4
>    group_variance 1
>    set_loose_grouping
>    set_place_for_every_player
>    min_distance_to_players    19
> }
> if DESERT_MAP
> create_object PALMTREE
> {
>   number_of_objects          30
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players    8
> }
> else
> create_object OAKTREE
> {
>   number_of_objects          30
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players    8
> }
> endif
>
> if DESERT_MAP
> create_object SHORE_FISH
> {
>   number_of_objects                    4
>   min_distance_group_placement         5
>   set_gaia_object_only
>   set_scaling_to_map_size
> }
> endif
>
> /* ****************************************************** */
>
>
> create_elevation        7
> {
> if DESERT_MAP
>   base_terrain                     DIRT
> else
>   base_terrain                     GRASS3
> endif
>
>   number_of_clumps     20
>   number_of_tiles     6000
>   set_scale_by_groups
>   set_scale_by_size
> }
>
> /* ****************************************************** */
> <CLIFF_GENERATION>
> min_number_of_cliffs 10
> max_number_of_cliffs 15
> min_length_of_cliff  3
> max_length_of_cliff  10
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `start random` must be one word: `start_random`. Cut in two, no lot begins here.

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
  min_distance_group_placement 12
  min_distance_to_players    40
  max_distance_to_players    120
}
```

**2.** For things that belong to nobody, such as DEER, `set_place_for_every_player` works only together with `set_gaia_object_only`. That line is gone.

```rms
create_object DEER
{
   number_of_objects 4
   group_variance 1
   set_loose_grouping
   set_gaia_object_only
   set_place_for_every_player
   min_distance_to_players    19
}
```

**3.** The heading `<ELEVATION_GENERATION>` is missing before `create_elevation 7`. Each command belongs to its section, and without the heading this one stands in the section above.

```rms
<ELEVATION_GENERATION>

create_elevation        7
{
if DESERT_MAP
  base_terrain                     DIRT
else
  base_terrain                     GRASS3
endif

  number_of_clumps     20
  number_of_tiles     6000
  set_scale_by_groups
  set_scale_by_size
}
```

The rest is in order.

---

### 277

> **They ask:** Did I define this rightly?
>
> ```rms
> <PLAYER_SETUP>
>   if PALAEARCTIC_MIDDLE_EAST_DESERT
>     effect_amount GAIA_UPGRADE_UNIT TREE_DRAGON TREE_DEAD 0
>   elseif PALAEARCTIC_ASIA_TEMPERATE
>     effect_amount GAIA_UPGRADE_UNIT TREE_BIRCH TREE_MAPLE_AUTUMN 0
>   elseif NEARCTIC_TUNDRA
>     effect_amount GAIA_UPGRADE_UNIT TREE_AUTUMN_SNOW BUSH_SNOW 0
>   endif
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
>     land_position 50 30
>     land_id 500
>   }
> ```

**Vitruvius:** Name and number have changed places. First comes the name: `#const CONFINED_INCREASE 1`.

Mended:

```rms
#const CONFINED_INCREASE 1
```

Everything else may stay as it is. Generate the map and see. I take for granted that `BUSH_SNOW`, `BASE_TERRAIN`, `MIDDLE_TERRAIN`, `MIDDLE_FOREST` are defined in a part you did not send.

---

### 278

> **They ask:** The lots do not fall as I expect.
>
> > *[Map of 3,083 characters, whole in the lesson itself.]*

**Vitruvius:** The chances add up to only 90. In the rest of the games none of them is drawn. Together they should make 100, so I raised the first of them.

Here it is as it should be:

```rms
create_object GOLD {
  number_of_objects 4
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  start_random
    percent_chance 50
      min_distance_to_players 17
      max_distance_to_players 22
    percent_chance 50
      min_distance_to_players 20
      max_distance_to_players 25
  end_random
  set_circular_placement
  min_distance_group_placement 4
  max_distance_to_other_zones 4
  avoid_forest_zone 2
}
```

The rest is in order.

---

### 279

> **They ask:** There are several mistakes in here. Find them all.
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
> min_distance_to_players 18
> max_distance_to_players 24
> }
>
> create_object JAVELINA
> {
> number_of_objects 1
> set_loose_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 16
> max_distance_to_players 21
> min_distance_group_placement 3
> }
>
> create_object JAVELINA
> {
> number_of_objects 1
> set_loose_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 21
> max_distance_to_players 16
> min_distance_group_placement 3
> }
>
> create_object JAVELINA
> {
> number_of_objects 1
> set_loose grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 16
> max_distance_to_players 21
> min_distance_group_placement 3
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** In `create_object JAVELINA` the least distance, 21, is greater than the greatest, 16. The game finds no such place and lays nothing, without a word.

```rms
create_object JAVELINA
{
number_of_objects 1
set_loose_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 16
max_distance_to_players 21
min_distance_group_placement 3
}
```

**2.** `set_loose grouping` must be one word: `set_loose_grouping`. Cut in two, it is no command, and the setting is lost.

```rms
create_object JAVELINA
{
number_of_objects 1
set_loose_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 16
max_distance_to_players 21
min_distance_group_placement 3
}
```

I found nothing else wrong in what you sent.

---

### 280

> **They ask:** The players have no Town Center any more! I only gave their lands a number.
>
> ```rms
> <LAND_GENERATION>
> if MODE_1
>
>   base_terrain PINE_FOREST
>
> create_land
> {
>   terrain_type GRASS2
> land_percent 60
>
> /* 50 */
> base_size 10
> left_border 18
> right_border 18
> top_border 18
> bottom_border 18
> zone 1
> }
>
> create_player_lands
> {
>  terrain_type GRASS
> land_percent 20
> base_size 12
> left_border 3
> right_border 3
> top_border 3
> bottom_border 3
> border_fuzziness 1
> other_zone_avoidance_distance 30
> }
> elseif MODE_2
>
>   base_terrain WATER
>
> create_land
> {
>   terrain_type GRASS2
> land_percent 60
>
> /* 50 */
> base_size 10
> left_border 18
> right_border 18
> top_border 18
> bottom_border 18
> zone 1
> }
>
> create_player_lands
> {
>   land_id 1
>  terrain_type GRASS
> land_percent 20
> base_size 12
> left_border 5
> right_border 5
> top_border 5
> bottom_border 5
> border_fuzziness 1
> other_zone_avoidance_distance 30
> }
> endif
> ```

**Vitruvius:** `land_id` inside `create_player_lands` is the cause. A land with an id no longer counts as the land of a player, so what is placed with `set_place_for_every_player` is not placed, the Town Centers too. Give ids only to lands made with `create_land`.

Put this in its place:

```rms
create_player_lands
{
 terrain_type GRASS
land_percent 20
base_size 12
left_border 5
right_border 5
top_border 5
bottom_border 5
border_fuzziness 1
other_zone_avoidance_distance 30
}
```

The rest is in order.

---

### 281

> **They ask:** I mixed up something when I copied lines from another block.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DLC_JUNGLELEAVES
> {
>   base_terrain                   DLC_JUNGLEGRASS
>   spacing_to_other_terrain_types 2
>   land_percent                   100
>   number_of_clumps               100
> }
>
> create_terrain DIRT3
> {
>   base_terrain                   DLC_JUNGLEGRASS
>   land_percent                   100
>   number_of_clumps               100
> terrain_mask 1
> }
>
> create_terrain DIRT3
> {
>   base_terrain                   DLC_JUNGLEGRASS
>   land_percent                   100
>   number_of_clumps               100
> terrain_mask 1
> }
>
> create_terrain DIRT3
> {
>   base_terrain                   DESERT
>   spacing_to_other_terrain_types 0
>   land_percent                   100
>   number_of_clumps               100
> }
>
> create_terrain DIRT3
> {
>   terrain_to_place_on GRASS
>   base_terrain                   DESERT
>   spacing_to_other_terrain_types 0
>   land_percent                   100
>   number_of_clumps               100
> }
> ```

**Vitruvius:** In `create_terrain DIRT3` stands `terrain_to_place_on GRASS`, a word for `create_object`. `create_terrain` does not know it.

Put this in its place:

```rms
create_terrain DIRT3
{
  base_terrain                   DESERT
  spacing_to_other_terrain_types 0
  land_percent                   100
  number_of_clumps               100
}
```

Everything else may stay as it is. Generate the map and see.

---

### 282

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <LAND_GENERATION>
>   base_terrain BASE_PLACEHOLDER
>   enable_waves 1
>
>   create_land
>   {
>     terrain_type ISLAND_TERRAIN
>     land_percent 100
>     base_size 2
>     top_border 44
>     left_border 44
>     right_border 44
>     bottom_border 44
>     base_elevation 1
>     land_position 50 50
> }
> land_id 420
>
>   create_player_lands
>   {
>     terrain_type EDGE_TERRAIN
>     land_percent 100
>     base_size 8
>     clumping_factor 15
>
>     if TINY_MAP
>       top_border 12
>       left_border 12
>       right_border 12
>       bottom_border 12
>     elseif SMALL_MAP
>       top_border 11
>       left_border 11
>       right_border 11
>       bottom_border 11
>     elseif MEDIUM_MAP
>       top_border 10
>       left_border 10
>       right_border 10
>       bottom_border 10
>     elseif LARGE_MAP
>       top_border 9
>       left_border 9
>       right_border 9
>       bottom_border 9
>     else if HUGE_MAP
>       top_border 8
>       left_border 8
>       right_border 8
>       bottom_border 8
>     elseif GIGANTIC_MAP
>       top_border 7
>       left_border 7
>       right_border 7
>       bottom_border 7
>     elseif LUDIKRIS_MAP
>       top_border 4
>       left_border 4
>       right_border 4
>       bottom_border 4
>     endif
>
>     other_zone_avoidance_distance 12
>     base_elevation 1
>
>     if TINY_MAP
>       circle_radius 32 0
>     elseif SMALL_MAP
>       circle_radius 32 0
>     elseif MEDIUM_MAP
>       circle_radius 33 0
>     elseif LARGE_MAP
>       circle_radius 35 0
>     elseif HUGE_MAP
>       circle_radius 36 0
>     elseif GIGANTIC_MAP
>       circle_radius 37 0
>     elseif LUDIKRIS_MAP
>       circle_radius 38 0
>     endif
>   }
>
>   create_elevation 1
>   {
>     enable_balanced_elevation
>     base_terrain EDGE_TERRAIN
>     number_of_tiles 100000
>     number_of_clumps 100000
>   }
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
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** The block of `create_land` is closed one line too early, and `land_id 420` is left outside. A setting counts only between the braces.

```rms
create_land
{
  terrain_type ISLAND_TERRAIN
  land_percent 100
  base_size 2
  top_border 44
  left_border 44
  right_border 44
  bottom_border 44
  base_elevation 1
  land_position 50 50
  land_id 420
}
```

**2.** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

```rms
create_player_lands
{
  terrain_type EDGE_TERRAIN
  land_percent 100
  base_size 8
  clumping_factor 15

  if TINY_MAP
    top_border 12
    left_border 12
    right_border 12
    bottom_border 12
  elseif SMALL_MAP
    top_border 11
    left_border 11
    right_border 11
    bottom_border 11
  elseif MEDIUM_MAP
    top_border 10
    left_border 10
    right_border 10
    bottom_border 10
  elseif LARGE_MAP
    top_border 9
    left_border 9
    right_border 9
    bottom_border 9
  elseif HUGE_MAP
    top_border 8
    left_border 8
    right_border 8
    bottom_border 8
  elseif GIGANTIC_MAP
    top_border 7
    left_border 7
    right_border 7
    bottom_border 7
  elseif LUDIKRIS_MAP
    top_border 4
    left_border 4
    right_border 4
    bottom_border 4
  endif

  other_zone_avoidance_distance 12
  base_elevation 1

  if TINY_MAP
    circle_radius 32 0
  elseif SMALL_MAP
    circle_radius 32 0
  elseif MEDIUM_MAP
    circle_radius 33 0
  elseif LARGE_MAP
    circle_radius 35 0
  elseif HUGE_MAP
    circle_radius 36 0
  elseif GIGANTIC_MAP
    circle_radius 37 0
  elseif LUDIKRIS_MAP
    circle_radius 38 0
  endif
}
```

**3.** `create_elevation 1` has no business in the section before it. Its own heading, `<ELEVATION_GENERATION>`, has been lost.

```rms
<ELEVATION_GENERATION>
  create_elevation 1
  {
    enable_balanced_elevation
    base_terrain EDGE_TERRAIN
    number_of_tiles 100000
    number_of_clumps 100000
  }
```

**4.** The `endif` that belongs to `if THEME_AMERICAN` is gone. Each `if` needs one, however many `elseif` stand between.

```rms
if THEME_AMERICAN
  color_correction CC_JUNGLE
elseif THEME_COLD
  color_correction CC_WINTER
elseif THEME_AFRICAN
  color_correction CC_DESERT
elseif THEME_EASTERN
  color_correction CC_DESERT
elseif THEME_TROPICAL
  color_correction CC_JUNGLE
elseif THEME_MANGROVE
  color_correction CC_JUNGLE
elseif THEME_AUTUMN
  color_correction CC_AUTUMN
elseif THEME_AUTUMN_COLD
  color_correction CC_WINTER
endif
```

The rest is in order. I take for granted that `BASE_PLACEHOLDER`, `ISLAND_TERRAIN`, `EDGE_TERRAIN` are defined in a part you did not send.

---

### 283

> **They ask:** Something in here is broken.
>
> ```rms
> <LAND_GENERATION>
> if OASIS_6
> create_land  {
>   terrain_type DIRT3
>   land_percent 1
>   base_size 9
>   border_fuzziness 20
>   other_zone_avoidance_distance 10
>   clumping_factor 12
>   zone 6
> }
> endif
>
> if OASIS_7
> create_land  {
>   terrain_type DIRT3
>   land_percent 1
>   base_size 9
>   border_fuzziness 20
>   other_zone_avoidance_distance 10
>   clumping_factor 12
>   zone 7
> }
> endif
>
> if OASIS_8
> create_land  {
>   terrain_type DIRT3
>   land_percent 1
>   base_size 9
>   border_fuzziness 20
>   other_zone_avoidance_distance 10
>   clumping_factor 12
>   zone 8
> }
> endif
>
> /* =================================================================================================== */
>
> create_elevation 7
> {
>   base_terrain DESERT
>   number_of_clumps 15
>   if TINY_MAP number_of_tiles 2000
>   elseif SMALL_MAP number_of_tiles 3000
>   elseif MEDIUM_MAP number_of_tiles 4000
>   elseif LARGE_MAP number_of_tiles 5712
>   elseif HUGE_MAP number_of_tiles 6854
>   elseif GIGANTIC_MAP number_of_tiles 8282
>   elseif LUDIKRIS_MAP number_of_tiles 32844
>   endif
>   set_scale_by_groups
>   enable_balanced_elevation
> }
>
> /* =================================================================================================== */
> <TERRAIN_GENERATION>
>
> color_correction CC_DESERT
> ```

**Vitruvius:** The heading `<ELEVATION_GENERATION>` is missing before `create_elevation 7`. Each command belongs to its section, and without the heading this one stands in the section above.

Here it is as it should be:

```rms
<ELEVATION_GENERATION>

create_elevation 7
{
  base_terrain DESERT
  number_of_clumps 15
  if TINY_MAP number_of_tiles 2000
  elseif SMALL_MAP number_of_tiles 3000
  elseif MEDIUM_MAP number_of_tiles 4000
  elseif LARGE_MAP number_of_tiles 5712
  elseif HUGE_MAP number_of_tiles 6854
  elseif GIGANTIC_MAP number_of_tiles 8282
  elseif LUDIKRIS_MAP number_of_tiles 32844
  endif
  set_scale_by_groups
  enable_balanced_elevation
}
```

I found nothing else wrong in what you sent.

---

### 284

> **They ask:** Does this hold together?
>
> > *[Map of 3,296 characters, whole in the lesson itself.]*

**Vitruvius:** This piece is sound: every one of the 16 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. Whether it plays well is another question, and that one the game must answer.

---

### 285

> **They ask:** Can you mend this?
>
> ```rms
> <ELEVATION_GENERATION>
> create_elevation 2
> {
>   base_terrain GRASS
>   number_of_tiles 1250
>   number_of_clumps 24
>   set_scale_by_groups
> }
>
> <TERRAIN_GENERATION>
> create_terrain WATER
> {
>   base_terrain SHALLOW
>   land_percent 100
> if TINY_MAP
>     spacing_to_other_terrain_types 10
> elseif SMALL_MAP
>     spacing_to_other_terrain_types 15
> elseif MEDIUM_MAP
>     spacing_to_other_terrain_types 20
> elseif LARGE_MAP
>     spacing_to_other_terrain_types 25
> elseif HUGE_MAP
>     spacing_to_other_terrain_types 30
> elseif GIGANTIC_MAP
>     spacing_to_other_terrain_types 35
> endif
>
> }
> create_terrain GRASS2
> {
>   base_terrain SHALLOW
>   land_percent 100
>   number_of_clumps 10000
>   set_scale_by_groups
> }
> create_terrain MED_WATER
> {
>   base_terrain WATER
>   land_percent 100
>   spacing_to_other_terrain_types 5
> ```

**Vitruvius:** `create_terrain MED_WATER` has no closing `}`. That one sign keeps the commands apart.

Mended:

```rms
create_terrain MED_WATER
{
  base_terrain WATER
  land_percent 100
  spacing_to_other_terrain_types 5
}
```

I have read it, not played it: generate it once and look.

---

### 286

> **They ask:** Debug this piece of a random map script.
>
> > *[Map of 4,568 characters, whole in the lesson itself.]*

**Vitruvius:** `//` begins no remark in a map script, though it does in many languages. The game reads these words as commands. Remarks stand between `/*` and `*/`.

The piece mended:

```rms
/* resource hotspots */
```

Everything else may stay as it is. Generate the map and see. I take for granted that `SNOW_LEAVES` is defined in a part you did not send.

---

### 287

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object STONE
> {
> number_of_objects 3
> number_of_groups 1
> group_placement_radius 2
> set_tight_grouping
> set_gaia_object_only
> min_distance_to_players 36
> set_scaling_to_map_size
> temp_min_distance_group_placement 26
> min_distance_group_placement 7
> }
> }
>
> create_object RELIC
> {
> number_of_objects 5
> min_distance_to_players
> min_distance_group_placement 5
> temp_min_distance_group_placement 20
> }
>
> create_object SHORE_FISH
> {
> number_of_objects 15
> set_scaling_to_map_size
> set_gaia_object_only
> temp_min_distance_group_placement 5
> }
> min_distance_group_placement 3
>
> create_object SALMON
> {
> number_of_objects 15
> set_scaling_to_map_size
> set_gaia_object_only
> temp_min_distance_group_placement 7
> min_distance_group_placement 3
> terrain_to_place_on MED_WAER
> }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** After `create_object STONE` stands a second `}` that closes nothing. Take it out.

```rms
create_object STONE
{
number_of_objects 3
number_of_groups 1
group_placement_radius 2
set_tight_grouping
set_gaia_object_only
min_distance_to_players 36
set_scaling_to_map_size
temp_min_distance_group_placement 26
min_distance_group_placement 7
}
```

**2.** The value after `min_distance_to_players` is missing. A word that waits for a number may not stand alone. The number itself is lost, so 25 is my choice and not my knowledge.

```rms
create_object RELIC
{
number_of_objects 5
min_distance_to_players 25
min_distance_group_placement 5
temp_min_distance_group_placement 20
}
```

**3.** The block of `create_object SHORE_FISH` is closed one line too early, and `min_distance_group_placement 3` is left outside. A setting counts only between the braces.

```rms
create_object SHORE_FISH
{
number_of_objects 15
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 5
min_distance_group_placement 3
}
```

**4.** There is no `MED_WAER`. The name is `MED_WATER`. The game does not complain of a name it does not know, so you only see it on the map.

```rms
create_object SALMON
{
number_of_objects 15
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 7
min_distance_group_placement 3
terrain_to_place_on MED_WATER
}
```

I found nothing else wrong in what you sent.

---

### 288

> **They ask:** How large will this get? I am confused by my own script.
>
> ```rms
> /* ****************************************************** */
> <TERRAIN_GENERATION>
>
> create_terrain MED_WATER
> {
> base_terrain WATER
> number_of_clumps               10
> spacing_to_other_terrain_types 2
> land_percent 40
> }
>
> create_terrain DEEP_WATER
> {
> base_terrain MED_WATER
> number_of_clumps               6
> spacing_to_other_terrain_types 3
> land_percent 20
> }
> if DESERT_MAP
>   create_terrain PALM_DESERT
> {
>   base_terrain                   DIRT
>   spacing_to_other_terrain_types 4
>   land_percent                   6
>   number_of_tiles 200
>   number_of_clumps               15
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> elseif ALPINE_MAP
> create_terrain PINE_FOREST
> {
>   base_terrain                   GRASS2
>   spacing_to_other_terrain_types 4
>   land_percent                   6
>   number_of_clumps               15
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> elseif TROPICAL_MAP
> create_terrain JUNGLE
> {
>   base_terrain                   GRASS
>   spacing_to_other_terrain_types 4
>   land_percent                   6
>   number_of_clumps               15
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> else
> create_terrain FOREST
> {
>   base_terrain                   GRASS
>   spacing_to_other_terrain_types 4
>   land_percent                   6
>   number_of_clumps               15
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> endif
> ```

**Vitruvius:** `land_percent` and `number_of_tiles` exclude each other, and `create_terrain PALM_DESERT` has both. Keep one. I kept the percentage, for that grows with the size of the map.

The piece mended:

```rms
create_terrain PALM_DESERT
{
  base_terrain                   DIRT
  spacing_to_other_terrain_types 4
  land_percent                   6
  number_of_clumps               15
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

Nothing else here troubles me. Try it in the game.

---

### 289

> **They ask:** Only the wrong line and the right one, please.
>
> ```rms
> <PLAYER_SETUP>
> random_placement #define GIGA_PACK9 #define CONNECTED_ISLANDS
>
> /* ****************************************************** */
>
> <LAND_GENERATION>
> base_terrain WATER
> if TINY_MAP
>   #define TINYCENTRAL
>   create_player_lands
>   {
>     terrain_type  GRASS
>     land_percent                     30
>     base_size                        13
>     border_fuzziness                 15
>     clumping_factor                  15
>     other_zone_avoidance_distance    9
>     left_border                      8
>     right_border                     8
>     top_border                       8
>     bottom_border                    8
>   }
> else
>   create_player_lands
>   {
>     terrain_type  GRASS
>     land_percent                     300
>     base_size                        13
>     border_fuzziness                 15
>     clumping_factor                  15
>     other_zone_avoidance_distance    9
>     left_border                      0
>     right_border                     0
>     top_border                       0
>     bottom_border                    0
>   }
> endif
> ```

**Vitruvius:** Wrong:

```rms
land_percent                     300
```

Right:

```rms
land_percent                     30
```

A percentage cannot pass 100, and here it does. I took the zeros away, which leaves 30. If you meant another share, write that.

---

### 290

> **They ask:** The name I defined is not known further down.
>
> ```rms
> <OBJECTS_GENERATION>
> /* tansport ships instead of scout */
> #const ONGRID_PLACEHOLDER = 278
> if DE_AVAILABLE
>   create_object TRANSPORT_SHIP
>   {
>     number_of_objects 1
>     set_place_for_every_player
>     terrain_to_place_on WATER
>     find_closest
>     min_distance_group_placement 1
>     ignore_terrain_restrictions
>   }
> else
> create_object TRANSPORT_SHIP
> {
>   number_of_objects 1
>   set_place_for_every_player
>   max_distance_to_players 10
>   min_distance_group_placement 1
> }
> endif
>
> /* a bit of wood at home */
> create_object SNOW_PINE_TREE
> {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 4
>   max_distance_to_players 5
>   set_circular_placement
>   min_distance_group_placement 1
>   resource_delta 400
> }
> create_object SNOW_PINE_TREE
> {
>   number_of_objects 3
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 8
>   set_circular_placement
>   min_distance_group_placement 1
>   resource_delta 400
> }
>
> /* A few animals - when those are gone, it is time to fish */
> create_object BOAR
> {
>   number_of_groups 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 6
>   set_circular_placement
> }
> /* the island is crowded and you start with more food in regicide, so no sheep */
> if KINGGAME
> else
> create_object SHEEP
> {
>   number_of_objects 1
>   number_of_groups 6
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 4
>   set_circular_placement
>   terrain_to_place_on DIRT_SNOW
> }
> endif
>
> /* One relic per player - all in the center - evenly spaced */
> create_object RELIC
> {
>   number_of_objects 1
>   set_scaling_to_player_number
>   place_on_specific_land_id 1
>   min_distance_to_players 6
>   if 2_PLAYER_GAME
>     temp_min_distance_group_placement 10
>     max_distance_to_players 6
>   elseif 3_PLAYER_GAME
>     temp_min_distance_group_placement 9
>     max_distance_to_players 6
>   elseif 4_PLAYER_GAME
>     temp_min_distance_group_placement 6
>     max_distance_to_players 6
>   elseif 5_PLAYER_GAME
>     temp_min_distance_group_placement 5
>     max_distance_to_players 6
>   elseif 6_PLAYER_GAME
>     temp_min_distance_group_placement 5
>     max_distance_to_players 6
>   elseif 7_PLAYER_GAME
>     temp_min_distance_group_placement 4
>     max_distance_to_players 6
>   elseif 8_PLAYER_GAME
>     temp_min_distance_group_placement 4
>     max_distance_to_players 8
>   else  /* when not in UP/DE */
>     temp_min_distance_group_placement 4
>     max_distance_to_players 8
>   endif
> }
> ```

**Vitruvius:** `#const` takes no `=`. Only spaces stand between the name and its number.

Mended:

```rms
#const ONGRID_PLACEHOLDER 278
```

The rest is in order.

---

### 291

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <LAND_GENERATION>
>
> base_terrain GRASS
>
> create_player_lands {
>   land_id 7
>   land_percent 18
>   terrain_type DLC_WATER5
>   base_size 14
>   circle_radius 30 0
>   left_border 8
>   right_border 8
>   top_border 8
>   bottom_border 8
>   other_zone_avoidance_distance 5
>   border_fuzziness 0
> }
>
> create_land {
>   land_percent 100
>   terrain_type GRASS2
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
> #const 71 UNDERBRUSH
>
> /* forests */
> create_terrain FOREST {
>   base_terrain GRASS
>   land_percent 7
>   number_of_clumps 14
>   set_scale_by_groups
>   spacing_to_other_terrain_types 2
> }
> create_terrain FOREST {
>   base_terrain GRASS2
>   land_percent 3
>   number_of_clumps 5
>   set_scale_by_groups
>   spacing_to_other_terrain_types 2
> }
>
> /* cosmetic terrain mixing */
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
> create_terrain DLC_DIRT4 {
>   base_terrain GRASS
>   land_percent 8
>   number_of_clumps 30
>   terrain_mask 1
> }
>
> create_terrain DLC_JUNGLEGRASS {
>   base_terrain GRASS2
>   land_percent 8
>   number_of_clumps 30
>   terrain_mask 1
> }
> create_terrain UNDERBRUSH {
>   base_terrain GRASS2
>   land_percent 8
>   number_of_clumps 30
>   terrain_mask 1
> }
> create_terrain LEAVES {
>   base_terrain GRASS2
>   land_percent 8
>   number_of_clumps 30
>   terrain_mask 1
> }
>
> /* water mixing */
> create_terrain WATER {
>   base_terrain DLC_WATER5
>   land_percent 100
>   number_of_clumps 999
>   spacing_to_other_terrain_types 1
>   terrain_mask 1
> }
> create_terrain WATER {
>   base_terrain DLC_WATER5
>   land_percent 100
>   number_of_clumps 999
>   spacing_to_other_terrain_types 2
> }
> create_terrain MED_WATER {
>   base_terrain WATER
>   land_percent 100
>   number_of_clumps 999
>   spacing_to_other_terrain_types 1
>   terrain_mask 1
> }
> create_terrain MED_WATER {
>   base_terrain WATER
>   land_percent 100
>   number_of_clumps 999
>   spacing_to_other_terrain_types 2
> }
> create_terrain DEEP_WATER {
>   base_terrain MED_WATER
>   land_percent 100
>   number_of_clumps 999
>   spacing_to_other_terrain_types 1
>   terrain_mask 1
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** You gave the lands of the players a `land_id`. That cuts the tie between land and player, and `set_place_for_every_player` finds nobody. Take the line out.

```rms
create_player_lands {
  land_percent 18
  terrain_type DLC_WATER5
  base_size 14
  circle_radius 30 0
  left_border 8
  right_border 8
  top_border 8
  bottom_border 8
  other_zone_avoidance_distance 5
  border_fuzziness 0
}
```

**2.** Name and number have changed places. First comes the name: `#const UNDERBRUSH 71`.

```rms
#const UNDERBRUSH 71
```

Nothing else here troubles me. Try it in the game.

---

### 292

> **They ask:** The random part of my map is not random.
>
> ```rms
> <PLAYER_SETUP>
> random_placement #define GIGA_PACK11 #define DIAMONDFIELD
>
> /* ****************************************************** */
>
> <LAND_GENERATION>
> base_terrain WATER
>
> create_player_lands
> {
>   terrain_type GRASS
>   land_percent 100
> base_size 14
> start random
> percent_chance 25
> top_border 10
> bottom_border 10
> percent_chance 25
> left_border 10
> right_border 10
> percent_chance 50
> end_random
>
>   border_fuzziness 15
>   clumping_factor 20
> }
>
> create_land
> {
>   terrain_type GRASS2
>   land_percent 100
>   border_fuzziness 15
>   clumping_factor 20
> top_border 28
> bottom_border 28
> left_border 28
> right_border 28
> other_zone_avoidance_distance 0
> zone 1
> }
>
> <TERRAIN_GENERATION>
>
> create_terrain WATER
> {
>   base_terrain GRASS2
>   land_percent 4
> number_of_clumps 30
>   clumping_factor 100
>   spacing_to_other_terrain_types 3
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> ```

**Vitruvius:** `start random` must be one word: `start_random`. Cut in two, no lot begins here.

Here it is as it should be:

```rms
create_player_lands
{
  terrain_type GRASS
  land_percent 100
base_size 14
start_random
percent_chance 25
top_border 10
bottom_border 10
percent_chance 25
left_border 10
right_border 10
percent_chance 50
end_random

  border_fuzziness 15
  clumping_factor 20
}
```

The rest of the piece is sound. The game has the last word.

---

### 293

> **They ask:** Find the bug in this.
>
> > *[Map of 3,366 characters, whole in the lesson itself.]*

**Vitruvius:** Nothing is broken here: every one of the 21 blocks is closed, and every command is spelled rightly and stands where it belongs. I take for granted that `OFF_GRID`, `TERRAIN_BLOCKER`, `GATE1`, `GATE2` are defined in a part you did not send. Leave it as it is. If something looks odd in the game, tell me what you see and show me the rest.

---

### 294

> **They ask:** What is wrong in this part of my map?
>
> > *[Map of 3,314 characters, whole in the lesson itself.]*

**Vitruvius:** `MED_ATER` is a slip for `MED_WATER`. Names must be right to the last letter, and the game gives no warning.

Mended:

```rms
create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   66  99  }
```

Everything else may stay as it is. Generate the map and see.

---

### 295

> **They ask:** Just show me the faulty line and its cure.
>
> > *[Map of 3,262 characters, whole in the lesson itself.]*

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

### 296

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> <LAND_GENERATION>
>   create_land
>   {
>     terrain_type WATER
>     land_percent 100
>     border_fuzziness 15
>     clumping_factor 15
> bottom_border 40
> top_border 40
> left_border 40
> right_border 40
>     other_zone_avoidance_distance 15
>   }
>
> <TERRAIN_GENERATION>
>
>   create_terrain PINE_FOREST
>   {
>     land_percent 12
>   number_of_tiles 400
>     number_of_clumps 25
>     clumping_factor 15
>     spacing_to_other_terrain_types 4
>     set_avoid_player_start_areas
>     set_scale_by_groups
>   }
>
>   create_terrain FOREST
>   {
>     base_terrain BEACH
>     land_percent 3
>     number_of_clumps 60
>     clumping__factor 25
>     spacing_to_other_terrain_types 2
>     set_avoid_player_start_areas
>     set_scale_by_groups
>   }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** You give the size of `create_terrain PINE_FOREST` twice, once in percent and once in tiles. Only one of them may stand there.

```rms
create_terrain PINE_FOREST
{
  land_percent 12
  number_of_clumps 25
  clumping_factor 15
  spacing_to_other_terrain_types 4
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

**2.** `clumping__factor` is no command; the name is `clumping_factor`. The game says nothing about it: it passes over the word, and the setting is lost.

```rms
create_terrain FOREST
{
  base_terrain BEACH
  land_percent 3
  number_of_clumps 60
  clumping_factor 25
  spacing_to_other_terrain_types 2
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

Nothing else here troubles me. Try it in the game.

---

### 297

> **They ask:** Debug this piece of a random map script.
>
> ```rms
> <ELEVATION_GENERATION>
> create_elevation 2
> {
>   base_terrain DIRT
>   number_of_tiles 1250
>   number_of_clumps 32
>   set_scale_by_groups
> }
>
> <TERRAIN_GENERATION>
> create_terrain PALM_DESERT
> {
>   base_terrain DIRT
>   land_percent 8
>   number_of_clumps 24
>   set_scale_by_groups
>   set_avoid_player_start_areas
>   spacing_to_other_terrain_types 3
> }
> create_terrain DESERT
> {
>   base_terrain DIRT
>   land_percent 8
>   number_of_clumps 24
>   set_scale_by_groups
> }
> create_terrain GRASS3
> {
>   base_terrain DIRT
>   land_percent 6
>   number_of_clumps 18
>   set_scale_by_groups
> }
> create_terrain MED_WATER
> {
>   base_terrain WATER
>   land_percent 100
>   number_of_clumps 1000
>   spacing_to_other_terrain_types 5
> }
> create_terrain DEEP_WATER
> {
>   base_terrain MED_WATER
>   land_percent 100
>   number_of_clumps 1000
>   spacing_to_other_terrain_types 10
> ```

**Vitruvius:** `create_terrain DEEP_WATER` has no closing `}`. That one sign keeps the commands apart.

So it should stand:

```rms
create_terrain DEEP_WATER
{
  base_terrain MED_WATER
  land_percent 100
  number_of_clumps 1000
  spacing_to_other_terrain_types 10
}
```

Nothing else here troubles me. Try it in the game.

---

### 298

> **They ask:** The lots do not fall as I expect.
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
>   end_random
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
>     percent_chance 65  number_of_objects 1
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

**Vitruvius:** The chances add up to only 90. In the rest of the games none of them is drawn. Together they should make 100, so I raised the first of them.

So it should stand:

```rms
create_object WOLF {
  number_of_groups 9999
  set_loose_grouping
  start_random
    percent_chance 75  number_of_objects 1
    percent_chance 25  number_of_objects 2
  end_random
  set_gaia_object_only
  min_distance_group_placement 1
  temp_min_distance_group_placement 60
  avoid_forest_zone 2
  min_distance_to_players 40
  set_circular_placement
}
```

The rest of the piece is sound. The game has the last word.

---

### 299

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object STONE {
>   number_of_groups 1
>   number_of_objects rnd(3,7)
>   group_variance 1
>   group_placement_radius 2
>   set_tight_grouping
>   set_loose_grouping
>   set_gaia_object_only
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
>   number_of_clumps 6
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
>   min_distance_to_players 25
>   max_distance_to_players 15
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
> }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** `set_tight_grouping` and `set_loose_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_tight_grouping`, which stands first; if you want the other, change the word.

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

**2.** In `create_object DLC_PIG` stands `number_of_clumps 6`, a word for `create_terrain` or `create_elevation`. `create_object` does not know it.

```rms
create_object DLC_PIG {
  number_of_objects rnd(4,5)
  group_variance 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 3
  set_circular_placement
  find_closest
  min_distance_group_placement 1
}
```

**3.** In `create_object PLAYER_BOAR` the least distance, 25, is greater than the greatest, 15. The game finds no such place and lays nothing, without a word.

```rms
create_object PLAYER_BOAR {
  number_of_groups rnd(1,3)
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 15
  max_distance_to_players 25
  set_circular_placement
  min_distance_group_placement 1
  terrain_to_place_on PLAYER_LAND_TERRAIN
}
```

**4.** There is one `}` too many: the block of `create_object PLAYER_SHEEP` is already closed when it comes.

```rms
create_object PLAYER_SHEEP {
  number_of_objects rnd(1,3)
  number_of_groups rnd(1,2)
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 15
  max_distance_to_players 25
  set_circular_placement
  min_distance_group_placement 1
  terrain_to_place_on PLAYER_LAND_TERRAIN
}
```

I have read it, not played it: generate it once and look. I take for granted that `PLAYER_LAND_TERRAIN`, `PLAYER_BOAR`, `PLAYER_SHEEP` are defined in a part you did not send.

---

### 300

> **They ask:** Please find the mistake.
>
> ```rms
> <PLAYER_SETUP>
> random_placement
>
> <LAND_GENERATION>
> base_terrain GRASS3
> create_land
> {
>   terrain_type WATER
>   land_percent 100
>   top_border 20
>   bottom_border 20
>   right_border 20
>   left_border 20
> }
> create_player_lands
> {
>   terrain_type GRASS3
>   land_percent 15
>   base_size 9
>   base_elevation 3
> }
>
> <ELEVATION_GENERATION>
> create_elevation 3
> {
>   base_terrain GRASS3
>   number_of_tiles 1000000
>   number_of_clumps 1000
>   set_scale_by_groups
> }
> create_elevation 5
> {
>   base_terrain GRASS3
>   number_of_tiles 1250
>   number_of_clumps 24
>   set_scale_by_groups
> }
>
> <TERRAIN_GENERATION>
> create_terrain GRASS3
> {
>   base_terrain WATER
>   land_percent 100
>   number_of_clumps 1000
>   set_scale_by_groups
>   height_limits 1 5
> }
> create_terrain MED_WATER
> {
>   base_terrain WATER
>   land_percent 100
>   spacing_to_other_terrain_types 2
> }
> create_terrain DEEP_WATER
> {
>   base_terrain MED_WATER
>   land_percent 100
>   spacing_to_other_terrain_types 3
> }
> create_terrain PINE_FOREST
> {
>   base_terrain GRASS3
>   land_percent 17
>   number_of_clumps 95
>   set_scale_by_groups
>   set_avoid_player_start_areas
> }
> create_terrain DIRT3
> {
>   base_terrain GRASS3
>   land_percent 20
>   number_of_clumps 32
>   set_scale_by_groups
> }
>
> create_object TOWN_CENTER
> {
>   set_place_for_every_player
>   min_distance_to_players 0
>   max_distance_to_players 0
> }
> ```

**Vitruvius:** The heading `<OBJECTS_GENERATION>` is missing before `create_object TOWN_CENTER`. Each command belongs to its section, and without the heading this one stands in the section above.

Mended:

```rms
<OBJECTS_GENERATION>
create_object TOWN_CENTER
{
  set_place_for_every_player
  min_distance_to_players 0
  max_distance_to_players 0
}
```

The rest is in order.

---

[Next page](wounds_v1_11.md)
