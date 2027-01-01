# Bug and cure: real maps, broken and mended, page 9 of 34

### 246

> **They ask:** I want 2 to 5 of these by lot, and it does not work.
>
> ```rms
> <OBJECTS_GENERATION>
> /* extra berries */
> create_object FORAGE {
>     number_of_groups 9320
>     group_placement_radius 2
>     set_tight_grouping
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
>   number_of_groups 9320
>   number_of_objects rnd(2, 5)
>   set_gaia_object_only
>   temp_min_distance_group_placement 35
>   min_distance_to_players 45
>   set_circular_placement
>   avoid_forest_zone 2
>   terrain_to_place_on GRASS
> }
> ```

**Vitruvius:** The game splits the script at every space, so `rnd(2, 5)` falls in two. Write it in one piece: `rnd(2,5)`.

The piece mended:

```rms
create_object DEER {
  number_of_groups 9320
  number_of_objects rnd(2,5)
  set_gaia_object_only
  temp_min_distance_group_placement 35
  min_distance_to_players 45
  set_circular_placement
  avoid_forest_zone 2
  terrain_to_place_on GRASS
}
```

I have read it, not played it: generate it once and look.

---

### 247

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> /* ****************************************************** */
>
> <LAND_GENERATION>
> base_terrain GRASS
>
> create_player_lands
> {
>   land_id 4
>   terrain_type GRASS
>   left_border 4
>   right_border 4
>   top_border 4
>   bottom_border 4
>   land_percent 30
>   base_size 15
>   border_fuzziness 15
>   clumping_factor 15
> }
>
> create_land
> {
>   terrain_type WATER
>   land_percent 2
>   number_of_tiles 900
>   left_border 70
>   right_border 0
>   top_border 35
>   bottom_border 35
>   base_size 1
>   border_fuzziness 15
>   clumping_factor 15
> }
>
> create_land
> {
>   terrain_type WATER
>   land_percent 2
>   left_border 0
>   right_border 70
>   top_border 35
>   bottom_border 35
>   base_size 1
>   border_fuzziness 15
>   clumping_factor 15
> }
>
> create_land
> {
>   terrain_type WATER
>   land_percent 2
>   left_border 35
>   right_border 35
>   top_border 70
>   bottom_border 0
>   base_size 1
>   border_fuzziness 15
>   clumping_factor 15
> }
>
> create_land
> {
>   terrain_type WATER
>   land_percent 2
>   left_border 35
>   right_border 35
>   top_border 0
>   bottom_border 70
>   base_size 1
>   border_fuzziness 15
>   clumping_factor 15
> }
>
> create_terrain FOREST
> {
>   land_percent 9
>   number_of_clumps 9
>   clumping_factor 25
>   spacing_to_other_terrain_types 5
>   set_avoid_player_start_areas
>   set_scale_by_groups
> } #define STANDARD_RESOURCES #define TEAM_RANDOM
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `land_id` inside `create_player_lands` is the cause. A land with an id no longer counts as the land of a player, so what is placed with `set_place_for_every_player` is not placed, the Town Centers too. Give ids only to lands made with `create_land`.

```rms
create_player_lands
{
  terrain_type GRASS
  left_border 4
  right_border 4
  top_border 4
  bottom_border 4
  land_percent 30
  base_size 15
  border_fuzziness 15
  clumping_factor 15
}
```

**2.** `land_percent` and `number_of_tiles` exclude each other, and `create_land` has both. Keep one. I kept the percentage, for that grows with the size of the map.

```rms
create_land
{
  terrain_type WATER
  land_percent 2
  left_border 70
  right_border 0
  top_border 35
  bottom_border 35
  base_size 1
  border_fuzziness 15
  clumping_factor 15
}
```

**3.** The heading `<TERRAIN_GENERATION>` is missing before `create_terrain FOREST`. Each command belongs to its section, and without the heading this one stands in the section above.

```rms
<TERRAIN_GENERATION>
create_terrain FOREST
{
  land_percent 9
  number_of_clumps 9
  clumping_factor 25
  spacing_to_other_terrain_types 5
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

I have read it, not played it: generate it once and look.

---

### 248

> **They ask:** Can you mend this?
>
> ```rms
> <LAND_GENERATION>
> /* lakes */
> create_land {
> terrain_type LAKE_TERRAIN
> land_percent rnd(1,2)
> base_size 0
> clumping_factor 30
> other_zone_avoidance_distance 8
> min_placement_distance 15
> start_random
>   percent_chance 25 top_border 50 left_border 50
>   percent_chance 25 bottom_border 50 left_border 50
>   percent_chance 25 bottom_border 50 right_border 50
>   percent_chance 25 top_border 50 right_border 50
> end_random
> }
> create_land {
> terrain_type LAKE_TERRAIN
> land_percent rnd(1,2)
> base_size 0
> clumping_factor 30
> other_zone_avoidance_distance 8
> min_placement_distance 15
> start_random
>   percent_chance 55 top_border 50 left_border 50
>   percent_chance 25 bottom_border 50 left_border 50
>   percent_chance 25 bottom_border 50 right_border 50
>   percent_chance 25 top_border 50 right_border 50
> end_random
> }
> create_land {
> terrain_type LAKE_TERRAIN
> land_percent rnd(1,2)
> base_size 0
> clumping_factor 30
> other_zone_avoidance_distance 8
> min_placement_distance 15
> start_random
>   percent_chance 25 top_border 50 left_border 50
>   percent_chance 25 bottom_border 50 left_border 50
>   percent_chance 25 bottom_border 50 right_border 50
>   percent_chance 25 top_border 50 right_border 50
> end_random
> }
> create_land {
> terrain_type LAKE_TERRAIN
> land_percent rnd(1,2)
> base_size 0
> clumping_factor 30
> other_zone_avoidance_distance 8
> min_placement_distance 15
> start_random
>   percent_chance 25 top_border 50 left_border 50
>   percent_chance 25 bottom_border 50 left_border 50
>   percent_chance 25 bottom_border 50 right_border 50
>   percent_chance 25 top_border 50 right_border 50
> end_random
> }
> ```

**Vitruvius:** The chances add up to 130. Only the first 99 count, so what stands last is drawn less often than you wrote, or never. Together they should make 100, so I lowered the first of them.

Mended:

```rms
create_land {
terrain_type LAKE_TERRAIN
land_percent rnd(1,2)
base_size 0
clumping_factor 30
other_zone_avoidance_distance 8
min_placement_distance 15
start_random
  percent_chance 25 top_border 50 left_border 50
  percent_chance 25 bottom_border 50 left_border 50
  percent_chance 25 bottom_border 50 right_border 50
  percent_chance 25 top_border 50 right_border 50
end_random
}
```

Nothing else here troubles me. Try it in the game. I take for granted that `LAKE_TERRAIN` is defined in a part you did not send.

---

### 249

> **They ask:** Short answer: which line, and what should it be?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object PALMTREE
> {
>   number_of_objects        3
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players      6
>   max_distance_to_players      8
>   min_distance_group_placement  2
> }
>
> create_object JUNGLETREE
> {
>   number_of_objects        12
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players      8
>   min_distance_group_placement  2
>   terrain_to_place_on        GRASS2
> }
>
> create_object PALMTREE
> {
>   number_of_objects        18
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players      8
> }
>
> create_object FORAGE
> {
> if TINY_MAP
>     number_of_groups      0
> elseif SMALL_MAP
>     number_of_groups      0
> elseif MEDIUM_MAP
>     number_of_groups      0
> elseif LARGE_MAP
>     number_of_groups      1
> elseif HUGE_MAP
>     number_of_groups      2
> elseif GIGANTIC_MAP
>     number_of_groups      3
> endif
>
>   number_of_objects        5
>   group_placement_radius      3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players      40
>   max_distance_to_players      120
>   min_distance_group_placement  9
> }
>
> create_object GOLD
> {
>     number_of_groups 100
>     number_of_objects 4
>   group_placement_radius      2
>   set_tight_grouping
>   set_gaia_object_only
>   temp_min_distance_group_placement 30
> terrain_to_place_on GRAS2
> max_distance_to_other_zones  7
> }
>
> create_object STONE
> {
>     number_of_groups 100
>     number_of_objects 3
>   group_placement_radius      2
>   set_tight_grouping
>   set_gaia_object_only
>   temp_min_distance_group_placement 30
> terrain_to_place_on GRASS2
> max_distance_to_other_zones  7
> }
>
> create_object SNAPPER
> {
>   number_of_objects 190
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>      temp_min_distance_group_placement 8
> }
> ```

**Vitruvius:** Wrong:

```rms
terrain_to_place_on GRAS2
```

Right:

```rms
terrain_to_place_on GRASS2
```

`GRAS2` is a slip for `GRASS2`. Names must be right to the last letter, and the game gives no warning.

---

### 250

> **They ask:** Is every line here in its right place?
>
> > *[Map of 4,578 characters, whole in the lesson itself.]*

**Vitruvius:** In `create_player_lands` stands `number_of_clumps 4`, a word for `create_terrain` or `create_elevation`. `create_player_lands` does not know it.

Put this in its place:

```rms
create_player_lands
{
if WHOLEFTTHEFRIDGEOPEN
terrain_type DIRT_SNOW
else
terrain_type GRASS2
endif

     land_percent 23
if TINY_MAP
     base_size 14
else
     base_size 10
endif

     border_fuzziness 20
     clumping_factor 20
     other_zone_avoidance_distance 15
}
```

The rest of the piece is sound. The game has the last word.

---

### 251

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain TERRAIN_SHALLOWS
>   {
>     base_terrain MIDDLE_TERRAIN_VARIATION
>     land_percent 100
>     number_of_clumps 512
> }
> set_scale_by_groups
>
>   create_terrain TERRAIN_SHALLOWS
>   {
>     Base_Terrain MIDDLE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain TERRAIN_SHALLOWS
>   {
>   terrain_to_place_on GRASS
>     base_terrain MIDDLE_TERRAIN_VARIATION
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain TERRAIN_SHALLOWS
>   {
>     base_terrain MIDDLE_TERRAIN
>     land_percent 100
>     number_of_clumps
>     set_scale_by_groups
>   }
>
>   create_terrain TERRAIN_SHALLOWS
>   {
>     base_terrain MIDDLE_TERRAIN_VARIATION
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain TERRAIN_SHALLOWS
>   {
>     base_terrain MIDDLE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** The block of `create_terrain TERRAIN_SHALLOWS` is closed one line too early, and `set_scale_by_groups` is left outside. A setting counts only between the braces.

```rms
create_terrain TERRAIN_SHALLOWS
{
  base_terrain MIDDLE_TERRAIN_VARIATION
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
}
```

**2.** `Base_Terrain` has capitals, and this language tells large letters from small ones. Commands are written small: `base_terrain`.

```rms
create_terrain TERRAIN_SHALLOWS
{
  base_terrain MIDDLE_TERRAIN
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
}
```

**3.** In `create_terrain TERRAIN_SHALLOWS` stands `terrain_to_place_on GRASS`, a word for `create_object`. `create_terrain` does not know it.

```rms
create_terrain TERRAIN_SHALLOWS
{
  base_terrain MIDDLE_TERRAIN_VARIATION
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
}
```

**4.** `number_of_clumps` stands there without its number. It needs one. Which you had, I cannot see; I wrote 512, so change it if you meant another.

```rms
create_terrain TERRAIN_SHALLOWS
{
  base_terrain MIDDLE_TERRAIN
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
}
```

Everything else may stay as it is. Generate the map and see. I take for granted that `TERRAIN_SHALLOWS`, `MIDDLE_TERRAIN_VARIATION`, `MIDDLE_TERRAIN` are defined in a part you did not send.

---

### 252

> **They ask:** How large will this get? I am confused by my own script.
>
> ```rms
> <ELEVATION_GENERATION>
>   create_elevation 5
>   {
>     enable_balanced_elevation
>     base_terrain BASE_TERRAIN
>
>     number_of_tiles (1536 * MAPSCALE_AREA)
>     number_of_clumps (24 * MAPSCALE_AREA)
>   }
>
> <CLIFF_GENERATION>
>   #include_drs includes/cliffs.inc
>   cliff_type CLIFF_TYPE
>
> <TERRAIN_GENERATION>
>   #include_drs includes/colour.inc
>   color_correction COLOUR_MOOD
>
>   create_terrain SHALLOWS
>   {
>     base_terrain MIDDLE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 3
>   }
>
>   create_terrain WATER_SHALLOW
>   {
>     base_terrain SHALLOWS
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 1
>   }
>
>   create_terrain SHALLOWS
>   {
>     base_terrain WATER_SHALLOW
>     number_of_tiles 48
>     number_of_clumps 1
>     clumping_factor -80
>     set_scale_by_size
>     set_scale_by_groups
>   }
>
>   create_terrain WATER_SHALLOW
>   {
>     base_terrain SHALLOWS
>     number_of_tiles 24
>     number_of_clumps 16
>     set_scale_by_size
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 1
>   }
>
>   create_terrain MIDDLE_FOREST
>   {
>     base_terrain BASE_TERRAIN
>     number_of_tiles (128 * MAPSCALE_SIDE)
>     number_of_clumps (8 * MAPSCALE_SIDE)
>     set_avoid_player_start_areas
>   }
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain PLACEHOLDER_TERRAIN_A
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 1
>   }
>
>   create_terrain MIDDLE_FOREST
>   {
>     base_terrain BASE_TERRAIN
>     number_of_tiles (128 * MAPSCALE_SIDE)
>     number_of_clumps (8 * MAPSCALE_SIDE)
>     set_avoid_player_start_areas
>   }
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain PLACEHOLDER_TERRAIN_A
>     land_percent 100
>   number_of_tiles 400
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 1
>   }
>
>   create_terrain MIDDLE_FOREST
>   {
>     base_terrain BASE_TERRAIN
>     number_of_tiles (128 * MAPSCALE_SIDE)
>     number_of_clumps (8 * MAPSCALE_SIDE)
>     set_avoid_player_start_areas
>   }
> ```

**Vitruvius:** You give the size of `create_terrain BASE_TERRAIN` twice, once in percent and once in tiles. Only one of them may stand there.

Put this in its place:

```rms
create_terrain BASE_TERRAIN
{
  base_terrain PLACEHOLDER_TERRAIN_A
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
}
```

Everything else may stay as it is. Generate the map and see. I take for granted that `BASE_TERRAIN`, `MIDDLE_TERRAIN`, `MIDDLE_FOREST` are defined in a part you did not send.

---

### 253

> **They ask:** Does this hold together?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object TURKEY
> {
> number_of_objects 4
> set_loose_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 9
> max_distance_to_players 10
> }
>
> create_object TURKEY
> {
> number_of_objects 2
> number_of_groups 2
> set_loose_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 14
> max_distance_to_players 19
> }
>
> create_object JAVELINA
> {
> number_of_objects 1
> set_place_for_every_player
> set_gaia_object_only
> min_distance_to_players 15
> max_distance_to_players 19
> }
>
> create_object JAVELINA
> {
> number_of_objects 1
> set_place_for_every_player
> set_gaia_object_only
> min_distance_to_players 15
> max_distance_to_players 19
> }
>
> create_object DEER
> {
> number_of_objects 4
> set_place_for_every_player
> set_gaia_object_only
> set_loose_grouping
> min_distance_to_players 16
> max_distance_to_players 20
> }
> ```

**Vitruvius:** Nothing is broken here: every one of the 5 blocks is closed, and every command is spelled rightly and stands where it belongs. Whether it plays well is another question, and that one the game must answer.

---

### 254

> **They ask:** I pasted something and now the script is not read properly.
>
> ```rms
> /* ****************************************************** */
> <TERRAIN_GENERATION>
>
>   create_terrain LEAVES
> {
>   base_terrain GRASS2
>   land_percent 100
>   number_of_clumps 1000
>   height_limits 6 7
> if TINY_MAP
>   spacing_to_other_terrain_types 1
> elseif SMALL_MAP
>   spacing_to_other_terrain_types 1
> else
>   spacing_to_other_terrain_types 3
> endif
> }
>
>   create_terrain WOODIES
> {
>   base_terrain LEAVES
>   land_percent 100
>   number_of_clumps 100
>   height_limits 6 7
>   spacing_to_other_terrain_types 1
> }
> }
>
>   create_terrain DLC_ROCK
> {
>   base_terrain DLC_DRYGRASS
>   land_percent 100
>   number_of_clumps 100
>   height_limits 1 5
> }
>
>   create_terrain DLC_ROCK
> {
>   base_terrain DLC_DRYGRASS
>   land_percent 100
>   number_of_clumps 100
>   height_limits 1 5
> }
>
>   create_terrain DLC_ROCK
> {
>   base_terrain DLC_DRYGRASS
>   land_percent 100
>   number_of_clumps 100
>   height_limits 1 5
> }
>
>   create_terrain DLC_ROCK
> {
>   base_terrain DLC_DRYGRASS
>   land_percent 100
>   number_of_clumps 100
>   height_limits 1 5
> }
>
>   create_terrain VODA
> {
>   base_terrain DLC_DRYGRASS
>   land_percent 100
>   number_of_clumps 100
>   height_limits 0 0
> if GIGANTIC_MAP
>   spacing_to_other_terrain_types 18
> elseif LUDIKRIS_MAP
>   spacing_to_other_terrain_types 40
> else
>   spacing_to_other_terrain_types 12
> endif
>   set_avoid_player_start_areas
> }
> ```

**Vitruvius:** There is one `}` too many: the block of `create_terrain WOODIES` is already closed when it comes.

Mended:

```rms
create_terrain WOODIES
{
  base_terrain LEAVES
  land_percent 100
  number_of_clumps 100
  height_limits 6 7
  spacing_to_other_terrain_types 1
}
```

The rest of the piece is sound. The game has the last word.

---

### 255

> **They ask:** Only the wrong line and the right one, please.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain PLACEHOLDER_TERRAIN
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 1
>   }
>
>   create_terrain TRANSITION_TERRAIN
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain PLACEHOLDER_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 2
>   }
>
>   create_terrain TRANSITION_TERRAIN
>   {
>     base_terrain BASE_TERRAIN
>     number_of_tiles 160
>     number_of_clumps 64
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain PLACEHOLDER_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 3
>   }
>
>   create_terrain TRANSITION_TERRAIN
>   {
>     base_terrain BASE_TERRAIN
>     number_of_tiles 80
>     number_of_clumps 64
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain PLACEHOLDER_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set__scale_by_groups
>   }
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain PLACEHOLDER_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 4
>   }
>
>   create_terrain TRANSITION_TERRAIN
>   {
>     base_terrain BASE_TERRAIN
>     number_of_tiles 40
>     number_of_clumps 32
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain PLACEHOLDER_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain TRANSITION_TERRAIN
>     number_of_tiles 128
>     number_of_clumps 24
>     set_scale_by_groups
>     spacing_to_other_terrain_types 1
>     height_limits 1 1
>     set_flat_terrain_only
>     terrain_mask 2
>   }
> ```

**Vitruvius:** Wrong:

```rms
set__scale_by_groups
```

Right:

```rms
set_scale_by_groups
```

`set__scale_by_groups` is no command; the name is `set_scale_by_groups`. The game says nothing about it: it passes over the word, and the setting is lost.

---

### 256

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <TERRAIN_GENERATION>
> // primary clearings
> create_terrain LAND_A
> {
>   base_terrain FOREST_A
>   spacing_to_other_terrain_types 0
>   start_random
>     percent_chance 20  land_percent 25
>     percent_chance 20  land_percent 27
>     percent_chance 20  land_percent 29
>     percent_chance 20  land_percent 31
>     percent_chance 20  land_percent 33
>   number_of_clumps 11
>   set_scale_by_groups
> }
>
> /* re-fill some forest*/
> create_terrain FOREST_A
> {
>   base_terrain LAND_A
>   spacing_to_other_terrain_types 3
>   land_percent 10
>   start random
>     percent_chance 5  number_of_clumps 8
>     percent_chance 15  number_of_clumps 10
>     percent_chance 30  number_of_clumps 12
>     percent_chance 30  number_of_clumps 14
>     percent_chance 15  number_of_clumps 16
>     percent_chance 5  number_of_clumps 18
>   end_random
>   set_avoid_player_start_areas 17
>   set_scale_by_groups
> }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** That is a remark as C or XS writes it. Here only `/* ... */` is one, with spaces inside the marks.

```rms
/* primary clearings */
```

**2.** The `end_random` that belongs to `start_random` is gone. Each `start_random` needs one after its last chance.

```rms
create_terrain LAND_A
{
  base_terrain FOREST_A
  spacing_to_other_terrain_types 0
  start_random
    percent_chance 20  land_percent 25
    percent_chance 20  land_percent 27
    percent_chance 20  land_percent 29
    percent_chance 20  land_percent 31
    percent_chance 20  land_percent 33
  end_random
  number_of_clumps 11
  set_scale_by_groups
}
```

**3.** `*/` sticks to the word before it, so the game does not see where the remark ends, and goes on treating the script as remark.

```rms
/* re-fill some forest */
```

**4.** `start random` must be one word: `start_random`. Cut in two, no lot begins here.

```rms
create_terrain FOREST_A
{
  base_terrain LAND_A
  spacing_to_other_terrain_types 3
  land_percent 10
  start_random
    percent_chance 5  number_of_clumps 8
    percent_chance 15  number_of_clumps 10
    percent_chance 30  number_of_clumps 12
    percent_chance 30  number_of_clumps 14
    percent_chance 15  number_of_clumps 16
    percent_chance 5  number_of_clumps 18
  end_random
  set_avoid_player_start_areas 17
  set_scale_by_groups
}
```

Everything else may stay as it is. Generate the map and see. I take for granted that `LAND_A`, `FOREST_A` are defined in a part you did not send.

---

### 257

> **They ask:** Can you mend this?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object 一号树木 { resource_delta rnd(-99,9900) number_of_objects 2 set_gaia_object_only min_distance_to_players 24 set_scaling_to_player_number min_distance_group_placement 0 avoid_forest_zone 1 }
> create_object 二号树木 { resource_delta rnd(-99,2400) number_of_objects 4 set_gaia_object_only min_distance_to_players 6 set_scaling_to_map_size min_distance_group_placement 0 avoid_forest_zone 1 }
> create_object 二号树木 { resource_delta rnd(-99,7400) number_of_objects 3 set_gaia_object_only min_distance_to_players 18 set_scaling_to_map_size min_distance_group_placement 0 avoid_forest_zone 1 }
> create_object 二号树木 { resource_delta rnd(-99,9900) number_of_objects 2 set_gaia_object_only min_distance_to_players 24 set_scaling_to_map_size min_distance_group_placement 0 avoid_forest_zone 1 }
> create_object 三号树木 { resource_delta rnd(-99,9900) number_of_objects 5 set_gaia_object_only min_distance_to_players 24 set_scaling_to_map_size min_distance_group_placement 0 avoid_forest_zone 1 }
> create_object 三号树木 { resource_delta rnd(-99,65536) number_of_objects rnd(1, 3) set_gaia_object_only min_distance_to_players 36 set_scaling_to_player_number min_distance_group_placement 0 avoid_forest_zone 1 }
> ```

**Vitruvius:** The game splits the script at every space, so `rnd(1, 3)` falls in two. Write it in one piece: `rnd(1,3)`.

The piece mended:

```rms
create_object 三号树木 { resource_delta rnd(-99,65536) number_of_objects rnd(1,3) set_gaia_object_only min_distance_to_players 36 set_scaling_to_player_number min_distance_group_placement 0 avoid_forest_zone 1 }
```

Everything else may stay as it is. Generate the map and see.

---

### 258

> **They ask:** I ask for FORAGE for every player, and nobody gets any.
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
> min_distance_to_players 16
> max_distance_to_players 19
> }
>
> create_object BOAR
> {
> number_of_objects 1
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 14
> max_distance_to_players 17
> }
>
> create_object BOAR
> {
> number_of_objects 1
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 14
> max_distance_to_players 17
> }
>
> create_object RELIC
> {
> number_of_objects 5
> min_distance_to_players 25
> min_distance_group_placement 5
> temp_min_distance_group_placement 20
> }
>
> create_object SHORE_FISH
> {
> number_of_objects 25
> set_scaling_to_map_size
> set_gaia_object_only
> temp_min_distance_group_placement 4
> min_distance_group_placement 3
> }
>
> create_object SALMON
> {
> number_of_objects 20
> set_scaling_to_map_size
> set_gaia_object_only
> temp_min_distance_group_placement 5
> min_distance_group_placement 3
> terrain_to_place_on MED_WATER
> }
>
> create_object FORAGE
> {
> number_of_objects 5
> number_of_groups 1
> group_placement_radius 3
> set_tight_grouping
> set_place_for_every_player
> min_distance_to_players 10
> max_distance_to_players 12
> min_distance_group_placement 6
> }
> ```

**Vitruvius:** `set_gaia_object_only` is missing. No player can own FORAGE, so `set_place_for_every_player` needs it beside it, or nothing is placed.

So it should stand:

```rms
create_object FORAGE
{
number_of_objects 5
number_of_groups 1
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 10
max_distance_to_players 12
min_distance_group_placement 6
}
```

Nothing else here troubles me. Try it in the game.

---

### 259

> **They ask:** Part of my map is only there sometimes.
>
> ```rms
> <OBJECTS_GENERATION>
> if DESERT_MAP
> create_object PALMTREE
> {
>   number_of_objects          20
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players    8
> }
> elseif ALPINE_MAP
> create_object PINETREE
> {
>   number_of_objects          20
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players    8
> }
> elseif FROZEN_MAP
> create_object SNOWPINETREE
> {
>   number_of_objects          20
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players    8
> }
> else
> create_object OAKTREE
> {
>   number_of_objects          20
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players    8
> }
> ```

**Vitruvius:** The `endif` that belongs to `if DESERT_MAP` is gone. Each `if` needs one, however many `elseif` stand between.

Mended:

```rms
if DESERT_MAP
create_object PALMTREE
{
  number_of_objects          20
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players    8
}
elseif ALPINE_MAP
create_object PINETREE
{
  number_of_objects          20
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players    8
}
elseif FROZEN_MAP
create_object SNOWPINETREE
{
  number_of_objects          20
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players    8
}
else
create_object OAKTREE
{
  number_of_objects          20
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players    8
}
endif
```

Nothing else here troubles me. Try it in the game.

---

### 260

> **They ask:** This is out of a real map, and I spoiled it. Find out how.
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

The piece mended:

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

I have read it, not played it: generate it once and look. I take for granted that `DEAD_FARM` is defined in a part you did not send.

---

### 261

> **They ask:** Something in here is broken.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DLC_DESERTGRAVEL
> {
> base_terrain DLC_MOORLAND
> land_percent 100
> number_of_clumps 100
> }
>
> create_terrain DLC_DESERTGRAVEL
> {
> base_terrain DIRT2
> land_percent 100
> spacing_to_other_terrain_types 6
> number_of_clumps 100
> }
>
> create_terrain DLC_DESERTGRAVEL
> {
> base_terrain DIRT2
> land_percent 100
> spacing_to_other_terrain_types 6
> number_of_clumps 100
> }
>
> create_terrain VODA
> {
> base_terrain DIRT2
> number_of_tiles 42
> number_of_clumps 1
> spacing_to_other_terrain_types 1
> set_avoid_player_start_areas
> }
>
> create_terrain DLC_FORESTDEAD
> {
> base_terrain DIRT2
> number_of_tiles 84
> number_of_clumps 2
> spacing_to_other_terrain_types 1
> set_avoid_player_start_areas
> }
>
> create_terrain DLC_ROADGRAVEL
> {
> base_terrain DLC_DESERTGRAVEL
> land_percent 100
> number_of_clumps 100
> }
>
> create_terrain DLC_ROADGRAVEL
> {
> base_terrain DLC_DESERTGRAVEL
> land_percent 100
> number_of_clumps 100
> }
>
> create_terrain DLC_ROADGRAVEL
> {
> base_terrain DIRT3
> land_percent 100
> spacing_to_other_terrain_types 6
> number_of_clumps 100
> }
>
> create_terrain DLC_ROADGRAVEL
> {
> base_terrain DIRT3
> land_percent 100
> spacing_to_other_terrain_types 6
> number_of_clumps 100
> }
>
> create_terrain VODA
> {
> base_terrain DIRT3
> number_of_tiles 42
> number_of_clumps 1
> spacing_to_other_terrain_types 1
> set_avoid_player_start_areas
> }
>
> create_terrain DLC_FORESTDEAD
> {
> base_terrain DIRT3
> number_of_tiles 84
> number_of_clumps 2
> spacing_to_other_terrain_types 1
> set_avoid_player_start_areas
> }
>
> create_terrain DLC_JUNGLEGRASS
> {
> base_terrain DLC_ROADGRAVEL
> land_percent 100
> number_of_clumps 100
> }
>
> create_terrain DLC_UNGLEGRASS
> {
> base_terrain DLC_ROADGRAVEL
> land_percent 100
> number_of_clumps 100
> }
>
> create_terrain DLC_JUNGLEGRASS
> {
> base_terrain LEAVES
> land_percent 100
> spacing_to_other_terrain_types 6
> number_of_clumps 100
> }
> ```

**Vitruvius:** `DLC_UNGLEGRASS` is a slip for `DLC_JUNGLEGRASS`. Names must be right to the last letter, and the game gives no warning.

Here it is as it should be:

```rms
create_terrain DLC_JUNGLEGRASS
{
base_terrain DLC_ROADGRAVEL
land_percent 100
number_of_clumps 100
}
```

The rest is in order. I take for granted that `DLC_MOORLAND` is defined in a part you did not send.

---

### 262

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> <PLAYER_SETUP>
> direct_placement
> ai_info_map_type CUSTOM 0 0 0
> behavior_version 1
>
> /* allow salmon on the shallows */
> effect_amount SET_ATTRIBUTE SALMON ATTR_TERRAIN_ID 17
>
> /* =================================================================================================== */
> <LAND_GENERATION>
>
> base_terrain GRASS
>
> /* top */
> create_land {
>   terrain_type SNOW_LIGHT
>   land_percent 100
>   base_size 6
>   land_position 95 5
>   bottom_border 60
>   left_border 60
>   top_border -10
>   right_border -10
>   border_fuzziness 90
>   base_elevation 14
> }
>
> /* randomise sides */
> start_random
>   percent_chance 80 #define T1_LEFT
>   percent_chance 50 #define T1_RIGHT
> end_random
>
> if 1_PLAYER_GAME
>   #define ASSIGN_LAND_1
> elseif 2_PLAYER_GAME
>   if 1_TC_START
>     start_random
>       percent_chance 33  #define TOP
>       percent_chance 33  #define MIDDLE
>       percent_chance 34  #define BOTTOM
>   endif
> elseif 3_PLAYER_GAME
>   #define ASSIGN_LAND_1
>   #define ASSIGN_LAND_3
>   #define ASSIGN_LAND_5
> elseif 4_PLAYER_GAME
>   if 2V2_HORIZONTAL
>   elseif 2V2_VERTICAL
>   else
>     #define ASSIGN_LAND_1
>     #define ASSIGN_LAND_2
>     #define ASSIGN_LAND_5
>     #define ASSIGN_LAND_6
>   endif
> elseif 5_PLAYER_GAME
>   #define ASSIGN_LAND_1
>   #define ASSIGN_LAND_2
>   #define ASSIGN_LAND_3
>   #define ASSIGN_LAND_5
>   #define ASSIGN_LAND_6
> elseif 6_PLAYER_GAME
>   #define ASSIGN_LAND_1
>   #define ASSIGN_LAND_2
>   #define ASSIGN_LAND_3
>   #define ASSIGN_LAND_4
>   #define ASSIGN_LAND_5
>   #define ASSIGN_LAND_6
> elseif 7_PLAYER_GAME
>   #define ASSIGN_LAND_1
>   #define ASSIGN_LAND_2
>   #define ASSIGN_LAND_3
>   #define ASSIGN_LAND_4
>   #define ASSIGN_LAND_5
>   #define ASSIGN_LAND_6
>   #define ASSIGN_LAND_7
> elseif 8_PLAYER_GAME
>   #define ASSIGN_LAND_1
>   #define ASSIGN_LAND_2
>   #define ASSIGN_LAND_3
>   #define ASSIGN_LAND_4
>   #define ASSIGN_LAND_5
>   #define ASSIGN_LAND_6
>   #define ASSIGN_LAND_7
>   #define ASSIGN_LAND_8
> endif
>
> create_land {
>   terrain_type GRAVEL
>   land_percent 100
>   if TINY_MAP base_size 12
>   else base_size 14
>   endif
>   land_position 61 15
>   bottom_border 70
>   right_border 12
>   left_border 33
>   top_border -10
>   border_fuzziness 10
>   clumping_factor 5
>   zone 1
>   other_zone_avoidance_distance 2
>   base_elevation 12
>   if 2_PLAYER_GAME
>     if T1_LEFT assign_to_player 1
>     elseif T1_RIGHT assign_to_player 2
>     endif
>   elseif 2V2_VERTICAL
>     if T1_LEFT assign_to AT_TEAM 1 0 0
>     elseif T1_RIGHT assign_to AT_TEAM 2 0 0
>     endif
>   elseif 3V3
>     if T1_LEFT assign_to AT_TEAM 1 0 0
>     elseif T1_RIGHT assign_to AT_TEAM 2 0 0
>     endif
>   elseif 4V4
>     if T1_LEFT assign_to AT_TEAM 1 0 0
>     elseif T1_RIGHT assign_to AT_TEAM 2 0 0
>     endif
>   elseif ASSIGN_LAND_1 assign_to AT_TEAM -10 0 0
>   else land_id 12
>   endif
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** The chances add up to 130. Only the first 99 count, so what stands last is drawn less often than you wrote, or never. Together they should make 100, so I lowered the first of them.

```rms
start_random
  percent_chance 50 #define T1_LEFT
  percent_chance 50 #define T1_RIGHT
end_random
```

**2.** `start_random` is opened and never closed: `end_random` is missing. Without it the lots do not end where you meant.

```rms
start_random
  percent_chance 33  #define TOP
  percent_chance 33  #define MIDDLE
  percent_chance 34  #define BOTTOM
end_random
```

**3.** The block of `create_land` is opened and never closed: its `}` is missing. What follows is then read as if it still belonged to that block.

```rms
create_land {
  terrain_type GRAVEL
  land_percent 100
  if TINY_MAP base_size 12
  else base_size 14
  endif
  land_position 61 15
  bottom_border 70
  right_border 12
  left_border 33
  top_border -10
  border_fuzziness 10
  clumping_factor 5
  zone 1
  other_zone_avoidance_distance 2
  base_elevation 12
  if 2_PLAYER_GAME
    if T1_LEFT assign_to_player 1
    elseif T1_RIGHT assign_to_player 2
    endif
  elseif 2V2_VERTICAL
    if T1_LEFT assign_to AT_TEAM 1 0 0
    elseif T1_RIGHT assign_to AT_TEAM 2 0 0
    endif
  elseif 3V3
    if T1_LEFT assign_to AT_TEAM 1 0 0
    elseif T1_RIGHT assign_to AT_TEAM 2 0 0
    endif
  elseif 4V4
    if T1_LEFT assign_to AT_TEAM 1 0 0
    elseif T1_RIGHT assign_to AT_TEAM 2 0 0
    endif
  elseif ASSIGN_LAND_1 assign_to AT_TEAM -10 0 0
  else land_id 12
  endif
}
```

I have read it, not played it: generate it once and look. I take for granted that `GRAVEL` is defined in a part you did not send.

---

### 263

> **They ask:** Is my comment style correct?
>
> ```rms
> // triple
> /*
> create_player_lands
> {
>   terrain_type WATER
>   land_percent 100
>   border_fuzziness 20
>   clumping_factor 20
>   if TINY_MAP
>     bottom_border 37
>     top_border 37
>     left_border  37
>     right_border 37
>   else
>     bottom_border rnd(31,37)
>     top_border rnd(31,37)
>     left_border rnd(31,37)
>     right_border rnd(31,37)
>   endif
>   zone 1
> }
> */
>
> /* =================================================================================================== */
> <ELEVATION_GENERATION>
>
> create_elevation 2
> {
>   base_terrain DIRT
>   number_of_clumps 8
>   if TINY_MAP number_of_tiles 1400
>   elseif SMALL_MAP number_of_tiles 2100
>   elseif MEDIUM_MAP number_of_tiles 2800
>   elseif LARGE_MAP number_of_tiles 4000
>   elseif HUGE_MAP number_of_tiles 4800
>   elseif GIGANTIC_MAP number_of_tiles 5800
>   elseif LUDIKRIS_MAP number_of_tiles 23000
>   endif
>   set_scale_by_groups
>   enable_balanced_elevation
> }
> ```

**Vitruvius:** `//` begins no remark in a map script, though it does in many languages. The game reads these words as commands. Remarks stand between `/*` and `*/`.

Mended:

```rms
/* triple */
```

The rest of the piece is sound. The game has the last word.

---

### 264

> **They ask:** My map behaves oddly. Is it this part?
>
> ```rms
> <LAND_GENERATION>
>   create_player_lands
>   {
>     terrain_type GRASS
>     land_percent 27
>     base_size 14
>     border_fuzziness 15
>     clumping_factor 15
>     other_zone_avoidance_distance 9
>     left_border 8
>     right_border 8
>     top_border 8
>     bottom_border 8
>   }
>
> /* ****************************************************** */
> <TERRAIN_GENERATION>
>
>   create_terrain PINE_FOREST
>   {
>     land_percent 6
>     number_of_clumps 12
>     clumping_factor 25
>     spacing_to_other_terrain_types 5
>     set_avoid_player_start_areas
>     set_scale_by_groups
>   }
>
> create_terrain SHALLOW
> {
> base_terrain WATER
> number_of_clumps 30
> spacing_to_other_terrain_types 0
> land_percent 70
> }
>
> create_terrain BEACH
> {
> base_terrain SHALLOW
> number_of_clumps 35
> spacing_to_other_terrain_types 3
> land_percent 20
> }
>
> create_terrain BEACH
> {
> base_terrain WATER
> number_of_clumps 45
> spacing_to_other_terrain_types 0
> land_percent 20
> }
>
> create_terrain DESERT
> {
> base_terrain SHALLOW
> number_of_clumps 20
> spacing_to_other_terrain_types 2
> land_percent 20
> }
>
> create_terrain PALM_DESERT
> {
> base_terrain DESERT
> number_of_clumps 35
> spacing_to_other_terrain_types 3
> land_percent 6
> }
>
> create_terrain WATER
> {
> base_terrain BEACH
> number_of_clumps 15
> spacing_to_other_terrain_types 0
> land_percent 5
> } #define STANDARD_RESOURCES #define TEAM_RANDOM
> ```

**Vitruvius:** Nothing is broken here: every one of the 8 blocks is closed, and every command is spelled rightly and stands where it belongs. Whether it plays well is another question, and that one the game must answer.

---

### 265

> **They ask:** Read this and tell me what the game will stumble over.
>
> ```rms
> <OBJECTS_GENERATION>
> /* Livestock */
> create_object SHEEP_TYPE {
>   number_of_objects 4
>   number_of_groups 1
>   group_variance 1
>   set_scaling_to_player_number
>   set_gaia_object_only
>   min_distance_group_placement 2
>   temp_min_distance_group_placement 20
>   set_loose_grouping
>   min_distance_to_players 10
>   set_circular_placement
> }
>
> create_object SHEEP_TYPE {
>   number_of_objects 2
>   number_of_groups 3
>   group_variance 1
>   set_scaling_to_player_number
>   set_gaia_object_only
>   min_distance_group_placement 2
>   temp_min_distance_group_placement 12
>   set_loose_grouping
>   min_distance_to_players 10
>   set_circular_placement
> }
>
> /* Game to hunt */
> create_object DEER_TYPE {
>   number_of_objects 4
>   number_of_groups 2
>   group_variance 2
>   set_scaling_to_player_number
>   set_gaia_object_only
>   temp_min_distance_group_placement 12
>   group_placement_radius 3
>   set_loose_grouping
>   set_tight_grouping
>   min_distance_to_players 10
>   set_circular_placement
> }
>
> create_object BOAR_TYPE {
>   number_of_objects 1
>   number_of_groups 3
>   set_scaling_to_player_number
>   temp_min_distance_group_placement 12
>   set_gaia_object_only
>   min_distance_to_players 10
>   set_circular_placement
>   min_distance_to_map_edge 4
> }
> ```

**Vitruvius:** `set_loose_grouping` and `set_tight_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_loose_grouping`, which stands first; if you want the other, change the word.

So it should stand:

```rms
create_object DEER_TYPE {
  number_of_objects 4
  number_of_groups 2
  group_variance 2
  set_scaling_to_player_number
  set_gaia_object_only
  temp_min_distance_group_placement 12
  group_placement_radius 3
  set_loose_grouping
  min_distance_to_players 10
  set_circular_placement
}
```

Everything else may stay as it is. Generate the map and see. I take for granted that `SHEEP_TYPE`, `DEER_TYPE`, `BOAR_TYPE` are defined in a part you did not send.

---

### 266

> **They ask:** This is out of a real map, and I spoiled it. Find out how.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain MIDDLE_TERRAIN
>   {
>     base_terrain PLACEHOLDER_TERRAIN_A
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN_B
>   {
>     base_terrain MIDDLE_EDGE
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>   create_terrain PLACEHOLDER_TERRAIN_B
>   {
>     base_terrain MIDDLE_EDGE
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>   create_terrain PLACEHOLDER_TERRAIN_B
>   {
>     base_terrain MIDDLE_EDGE
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>   create_terrain PLACEHOLDER_TERRAIN_B
>   {
>     base_terrain MIDDLE_EDGE
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain BASE_EDGE
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain BASE_EDGE
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 1
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 1
>   }
>
>   create_terrain BASE_EDGE
>   {
>     base_terrain BASE_TERRAIN
>     number_of_tiles 128
>     number_of_clumps 64
>     set_scale_by_size
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain PLACEHOLDER_TERRAIN_A
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 1000
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 2
>   }
>
>   create_terrain BASE_EDGE
>   {
>     base_terrain BASE_TERRAIN
>     number_of_tiles 128
>     number_of_clumps 64
>     set_scale_by_size
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain PLACEHOLDER_TERRAIN_A
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 4
>   }
>
>   create_terrain BASE_EDGE
>   {
>     base_terrain BASE_TERRAIN
>     number_of_tiles 128
>     number_of_clumps 64
>     set_scale_by_size
>     set_scale_by_groups
>     terrain_mask 1
>   }
> ```

**Vitruvius:** `land_percent 1000` is more than the whole map. The value goes from 0 to 100. I suppose a zero slipped in, and wrote 100; look whether that is what you wanted.

Here it is as it should be:

```rms
create_terrain PLACEHOLDER_TERRAIN_A
{
  base_terrain BASE_TERRAIN
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
  spacing_to_other_terrain_types 2
}
```

I have read it, not played it: generate it once and look. I take for granted that `MIDDLE_TERRAIN`, `MIDDLE_EDGE`, `BASE_EDGE`, `BASE_TERRAIN` are defined in a part you did not send.

---

### 267

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain SECOND_TRANSITION
>   {
>     base_terrain PLACEHOLDER_TERRAIN
>     land_percent 1000
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain OUTSIDE_TERRAIN
>   {
>     base_terrain SECOND_TRANSITION
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>
>     if TINY_MAP
>       spacing_to_other_terrain_types 7
>     else if SMALL_MAP
>       spacing_to_other_terrain_types 8
>     elseif MEDIUM_MAP
>       spacing_to_other_terrain_types 9
>     elseif LARGE_MAP
>       spacing_to_other_terrain_types 10
>     elseif HUGE_MAP
>       spacing_to_other_terrain_types 11
>     elseif GIGANTIC_MAP
>       spacing_to_other_terrain_types 12
>     elseif LUDIKRIS_MAP
>       spacing_to_other_terrain_types 16
>     endif
>   }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** A percentage cannot pass 100, and here it does. I took the zeros away, which leaves 100. If you meant another share, write that.

```rms
create_terrain SECOND_TRANSITION
{
  base_terrain PLACEHOLDER_TERRAIN
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
}
```

**2.** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

```rms
create_terrain OUTSIDE_TERRAIN
{
  base_terrain SECOND_TRANSITION
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups

  if TINY_MAP
    spacing_to_other_terrain_types 7
  elseif SMALL_MAP
    spacing_to_other_terrain_types 8
  elseif MEDIUM_MAP
    spacing_to_other_terrain_types 9
  elseif LARGE_MAP
    spacing_to_other_terrain_types 10
  elseif HUGE_MAP
    spacing_to_other_terrain_types 11
  elseif GIGANTIC_MAP
    spacing_to_other_terrain_types 12
  elseif LUDIKRIS_MAP
    spacing_to_other_terrain_types 16
  endif
}
```

The rest is in order. I take for granted that `SECOND_TRANSITION`, `OUTSIDE_TERRAIN` are defined in a part you did not send.

---

### 268

> **They ask:** I only changed a comment!
>
> ```rms
> <PLAYER_SETUP>
>   effect_amount ADD_ATTRIBUTE SEA_TOWER ATTR_HITPOINTS 750 /* Adds another 500 hitpoints */
>   effect_amount SET_ATTRIBUTE SEA_TOWER ATTR_GARRISON_ARROWS 4 /* Sets the total number of arrows shot to four
>   effect_amount SET_ATTRIBUTE SEA_TOWER ATTR_MAX_DUP_MISSILES 4 /* Sets the maximum number of arrows to four */
>   effect_amount SET_ATTRIBUTE SEA_TOWER ATTR_PROJECTILE_INTELLIGENCE 2 /* Missed shots do full damage */
>   effect_amount SET_ATTRIBUTE SEA_TOWER ATTR_MIN_RANGE 0 /* Removes the minimum range to avoid camping under it */
>   effect_amount SET_ATTRIBUTE SEA_TOWER ATTR_ACCURACY_PERCENT 75 /* Sets accuracy to slightly below maximum */
>   effect_percent ADD_ATTRIBUTE SEA_TOWER ATTR_ATTACK_DISPERSION 25 /* Allows missed shots to diverse more */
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

**Vitruvius:** The `*/` at the end of this remark is missing, and the remark swallows what comes after it. A later `*/` does not save you, for remarks may stand inside one another, and each needs its own end.

Mended:

```rms
/* Sets the total number of arrows shot to four */
```

I have read it, not played it: generate it once and look. I take for granted that `BASE_TERRAIN`, `TERRAIN_SHALLOWS`, `SPAWN_TERRAIN` are defined in a part you did not send.

---

### 269

> **They ask:** Just show me the faulty line and its cure.
>
> ```rms
> <PLAYER_SETUP>
> random_placement #define GIGA_PACK6 #define BULTROMAP
>
> /* ****************************************************** */
>
> <LAND_GENERATION>
> base_terrain GRASS
>
> create_land
> {
> terrain_type WATER
> land_percent 25
> top_border 15
> bottom_border 15
> left_border 40
> right_border 10
> zone 1
> }
>
> create_land
> {
> terrain_type WATER
> land_percent 25
> top_border 15
> bottom_border 15
> left_border 10
> right_border 40
> zone 1
> }
>
> create_land
> {
> terrain_type WATER
> land_percent 5
> top_border 25
> bottom_border 25
> left_border 75
> zone 1
> }
>
> create_land
> {
> terrain_type WATER
> land_percent 5
> top_border 25
> bottom_border 25
> right_border 75
> zone 1
> }
>
> create_player_lands
> {
> terrain_type GRASS
> land_percent 25
> base_size 14
> set_zone_by_team
> }
>
> create_land
> {
> terrain_type DESERT
> land_percent 5
> top_border 75
> zone 2
> }
>
> create_land
> {
> terrain_type DESERT
> land_percent 5
> top_border 75
> zone 3
> }
>
> create_land
> {
> terrain_type SNOW
> land_percent 5
> bottom_border 75
> zone 4
> }
>
> create_land
> {
> terrain_type SNOW
> land_percent 5
> bottom_border 75
> zone 5
> }
>
> /* ****************************************************** */
>
> <ELEVATION_GENERATION>
>
> create_elevation 7
> {
> base_terrain GRASS
> number_of_tiles 1000
> number_of_clumps 4
> set_scale_by_groups
> set_scale_by_size
> }
>
> create_elevation 7
> {
> base_terrain DESERT
> number_of_tiles 350
> number_of_clumps 4
> set_scale_by_groups
> set_scale_by_size
> }
>
> create_elevation 7
> {
> base_terrain SNOW
> number_of_tiles 350
> number_of_clumps 4
> set_scale_by_groups
> set_scale_by_size
> }
>
> /* ************************************************************ */
>
> <TERRAIN_GENERATION>
>
> /* isole */
>
> create_terrain GRASS
> {
> base_terrain WATER
> start random
> percent_chance 30
>   land_percent 2
> percent_chance 40
>   land_percent 3
> percent_chance 30
>   land_percent 4
> end_random
>
> start_random
> percent_chance 30
>   number_of_clumps 1
> percent_chance 40
>   number_of_clumps 2
> percent_chance 30
>   number_of_clumps 3
> end_random
>
> spacing_to_other_terrain_types 5
> set_scale_by_groups
> set_scale_by_size
> }
>
> create_terrain DESERT
> {
> base_terrain WATER
> start_random
> percent_chance 30
>   land_percent 2
> percent_chance 40
>   land_percent 3
> percent_chance 30
>   land_percent 4
> end_random
>
> start_random
> percent_chance 30
>   number_of_clumps 1
> percent_chance 40
>   number_of_clumps 2
> percent_chance 30
>   number_of_clumps 3
> end_random
>
> spacing_to_other_terrain_types 5
> set_scale_by_groups
> set_scale_by_size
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

### 270

> **They ask:** My CASTLE never appears, and the block looks right to me.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object HORSE_B {
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 8
>   set_circular_placement
>   min_distance_group_placement 1
> }
>
> if REGICIDE
>   create_object KING {
>     set_place_for_every_player
>     min_distance_to_players 6
>     set_circular_placement
>     find_closest
>     min_distance_group_placement 1
>   }
>   create_object VILLAGER {
>     number_of_objects 7
>     set_place_for_every_player
>     min_distance_to_players 6
>     max_distance_to_players 8
>     set_circular_placement
>   }
>   create_object CASTLE {
>     set_place_for_every_player
>     min_distance_to_players 11
>     max_distance_to_players 9
>     set_circular_placement
>     min_distance_group_placement 2
>   }
> endif
>
> if EMPIRE_WARS
> /* please contact Zetnus to implement empire wars :p */
> endif
>
> if INFINITE_RESOURCES
> else
> create_object BLANKOBJECT
> {
>   number_of_objects rnd(220,320)
>   set_gaia_object_only
>   set_place_for_every_player
>   find_closest
>   min_distance_to_players 9
>   actor_area 6009
>   actor_area_radius 0
> }
> create_object BLANKOBJECT
> {
>   number_of_objects rnd(240,320)
>   set_gaia_object_only
>   set_place_for_every_player
>   find_closest
>   min_distance_to_players 11
>   actor_area 6011
>   actor_area_radius 0
> }
> create_object BLANKOBJECT
> {
>   number_of_objects rnd(290,440)
>   set_gaia_object_only
>   set_place_for_every_player
>   find_closest
>   min_distance_to_players 13
>   actor_area 6013
>   actor_area_radius 0
> }
> create_object BLANKOBJECT
> {
>   number_of_objects rnd(290,440)
>   set_gaia_object_only
>   set_place_for_every_player
>   find_closest
>   min_distance_to_players 15
>   actor_area 6015
>   actor_area_radius 0
> }
> create_object BLANKOBJECT
> {
>   number_of_objects rnd(400,500)
>   set_gaia_object_only
>   set_place_for_every_player
>   find_closest
>   min_distance_to_players 17
>   actor_area 6017
>   actor_area_radius 0
> }
> create_object BLANKOBJECT
> {
>   number_of_objects rnd(500,600)
>   set_gaia_object_only
>   set_place_for_every_player
>   find_closest
>   min_distance_to_players 20
>   actor_area 6020
>   actor_area_radius 0
> }
>
> create_object BLANKOBJECT
> {
>   number_of_objects rnd(600,700)
>   set_gaia_object_only
>   set_place_for_every_player
>   find_closest
>   min_distance_to_players 23
>   actor_area 6023
>   actor_area_radius 0
> }
> endif
> ```

**Vitruvius:** In `create_object CASTLE` the least distance, 11, is greater than the greatest, 9. The game finds no such place and lays nothing, without a word.

Mended:

```rms
create_object CASTLE {
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 11
  set_circular_placement
  min_distance_group_placement 2
}
```

I found nothing else wrong in what you sent.

---

[Next page](wounds_v1_10.md)
