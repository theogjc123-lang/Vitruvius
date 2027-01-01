# Bug and cure: real maps, broken and mended, page 21 of 35

### 591

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object DEER {
>   number_of_objects 3
>   number_of_groups 2
>   set_scaling_to_player_number
>   group_placement_radius 3
>   set_loose_grouping
>   set_gaia_object_only
>   min_distance_group_placement 1
>   avoid_forest_zone 1
>   max_distance_to_other_zones 2
>   temp_min_distance_group_placement 7
>   terrain_to_place_on GRASS2
>   place_on_specific_land_id 56
> }
>
> create_object DLC_ORANGEBUSH {
>   number_of_objects 5
>   number_of_groups 4
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 9
>   max_distance_to_players 12
>   set_circular_placement
>   min_distance_group_placement 4
>   avoid_forest_zone 2
>   max_distance_to_other_zones 3
>   temp_min_distance_group_placement 7
>   terrain_to_place_on GRASS2
> }
> create_object DEER {
>   number_of_objects 3
>   number_of_groups 3
>   group_placement_radius 3
>   set_loose_grouping
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 13
>   set_circular_placement
>   min_distance_group_placement 1
>   avoid_forest_zone 1
>   max_distance_to_other_zones 2
>   temp_min_distance_group_placement 6
>   terrain_to_place_on GRASS2
> }
>
> /* mid forage */
> create_object FORAGE {
>   number_of_objects 4
>   group_placement_radius 2
>   set_tight grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 13
>   set_circular_placement
>   min_distance_group_placement 4
>   avoid_forest_zone 2
>   max_distance_to_other_zones 3
>   terrain_to_place_on DIRT3
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** For things that belong to nobody, such as DEER, `set_place_for_every_player` works only together with `set_gaia_object_only`. That line is gone.

```rms
create_object DEER {
  number_of_objects 3
  number_of_groups 3
  group_placement_radius 3
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 13
  set_circular_placement
  min_distance_group_placement 1
  avoid_forest_zone 1
  max_distance_to_other_zones 2
  temp_min_distance_group_placement 6
  terrain_to_place_on GRASS2
}
```

**2.** `set_tight grouping` must be one word: `set_tight_grouping`. Cut in two, it is no command, and the setting is lost.

```rms
create_object FORAGE {
  number_of_objects 4
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 13
  set_circular_placement
  min_distance_group_placement 4
  avoid_forest_zone 2
  max_distance_to_other_zones 3
  terrain_to_place_on DIRT3
}
```

I have read it, not played it: generate it once and look.

---

### 592

> **They ask:** The players have no Town Center any more! I only gave their lands a number.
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
> #const UNDERBRUSH 71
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

**Vitruvius:** You gave the lands of the players a `land_id`. That cuts the tie between land and player, and `set_place_for_every_player` finds nobody. Take the line out.

Put this in its place:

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

Nothing else here troubles me. Try it in the game.

---

### 593

> **They ask:** Check the braces and the spelling for me.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain GRAVEL_WET {
>   base_terrain GRAVEL_DRY
>   land_percent 100
>   number_of_clumps 999
>   if TINY_MAP      spacing_to_other_terrain_types 1
>   elseif SMALL_MAP  spacing_to_other_terrain_types 1
>   elseif MEDIUM_MAP  spacing_to_other_terrain_types 1
>   elseif LARGE_MAP  spacing_to_other_terrain_types 1
>   elseif LUDIKRIS_MAP  spacing_to_other_terrain_types 4
>   else        spacing_to_other_terrain_types 2
>   endif
> }
> create_terrain DLC_BLACK {
>   base_terrain GRAVEL_WET
>   land_percent 100
>   number_of_clumps 999
>   if TINY_MAP      spacing_to_other_terrain_types 1
>   elseif SMALL_MAP  spacing_to_other_terrain_types 1
>   elseif MEDIUM_MAP  spacing_to_other_terrain_types 1
>   elseif LUDIKRIS_MAP  spacing_to_other_terrain_types 4
>   else        spacing_to_other_terrain_types 2
>   endif
> }
> create_terrain DLC_BLACK {
>   base_terrain GRAVEL_DRY
>   land_percent 100
>   number_of_clumps 999
>   terrain_mask 2
> }
> create_terrain DLC_BLACK {
>   base_terrain GRAVEL_WET
>   land_percent 100
>   number_of_clumps 999
>   terrain_mask 2
> }
> create_terrain ROCK_WET {
>   base_terrain DLC_BLACK
>   land_percent 100
>   number_of_clumps 999
>   terrain_mask 1
> }
> ```

**Vitruvius:** I find no fault in it: every one of the 5 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. I take for granted that `GRAVEL_WET`, `GRAVEL_DRY`, `ROCK_WET` are defined in a part you did not send. Leave it as it is. If something looks odd in the game, tell me what you see and show me the rest.

---

### 594

> **They ask:** I removed a line that looked like a title. Was that wrong?
>
> ```rms
> <PLAYER_SETUP>
>   random_placement  /* note this is only currently valid entry */
>
> /* ****************************************************** */
> <LAND_GENERATION>
>
> base_terrain GRASS3
>
>   #define ALPINE_MAP
>
> create_land
> {
>   terrain_type                  WATER
>   land_percent                  100
>   left_border                   18
>   right_border                  18
>   top_border                    18
>   bottom_border                 18
>  border_fuzziness                15
>  zone             20
> other_zone_avoidance_distance    6
> }
>
> create_player_lands
> {
>   terrain_type                   DIRT
> base_size                        8
> land_percent                     100
> left_border                       30
> right_border                      30
> top_border                        30
> bottom_border                     30
> border_fuzziness                 15
> clumping_factor                  15
> other_zone_avoidance_distance    20
> zone                             5
> }
>
>
> create_elevation              7
> {
>   base_terrain                GRASS3
>   number_of_clumps     14
>   number_of_tiles     2000
>   set_scale_by_groups
>   set_scale_by_size
> }
> ```

**Vitruvius:** `create_elevation 7` has no business in the section before it. Its own heading, `<ELEVATION_GENERATION>`, has been lost.

Put this in its place:

```rms
<ELEVATION_GENERATION>

create_elevation              7
{
  base_terrain                GRASS3
  number_of_clumps     14
  number_of_tiles     2000
  set_scale_by_groups
  set_scale_by_size
}
```

Everything else may stay as it is. Generate the map and see.

---

### 595

> **They ask:** Short answer: which line, and what should it be?
>
> ```rms
> <OBJECTS_GENERATION>
> // near gold
> create_object GOLD {
>   number_of_objects 7
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 16
>   set_circular_placement
>   min_distance_group_placement 4
>   max_distance_to_other_zones 6
>   avoid_forest_zone 3
>   actor_area 2001
>   actor_area_radius 10
> }
>
> /* medium gold */
> create_object GOLD {
>   number_of_objects 4
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 13
>   max_distance_to_players 17
>   set_circular_placement
>   min_distance_group_placement 4
>   avoid_forest_zone 2
>   avoid_actor_area 2001
>   actor_area 2002
>   actor_area_radius 10
> }
> ```

**Vitruvius:** Wrong:

```rms
// near gold
```

Right:

```rms
/* near gold */
```

That is a remark as C or XS writes it. Here only `/* ... */` is one, with spaces inside the marks.

---

### 596

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object SKELETON {
>   number_of_groups 90
>   number_of_objects 6
>   set_loose grouping
>   set_gaia_object_only
>   terrain_to_place_on LEAVES
>   set_scaling_to_map_size
> }
>
> create_object RUINS {
>   number_of_objects 4
>   set_gaia_object_only
>   terrain_to_place_on LEAVES
>   set_scaling_to_map_size
>   temp_min_distance_group_placement 14
> }
>
> create_object RUINED_TEMPLE {
>   number_of_objects 4
>   set_gaia_object_only
>   terrain_to_place_on LEAVES
>   set_scaling_to_map_size
>   temp_min_distance_group_placement 14
> }
>
> create_object DLC_DEADTREE {
>   number_of_objects 140
>   set_gaia_object_only
>   terrain_to_place_on LEAVES
>   set_scaling_to_map_size
> }
>
> create_object RELIC {
>   number_of_objects 8
>   set_gaia_object_only
>   terrain_to_place_on LEAVES
>   set_scaling_to_map_size
>   min_distance_group_placement 3
>   temp_min_distance_group_placement 15
> }
>
> create_object GOLD {
>   number_of_groups 9
>   number_of_objects 3
>   set_loose_grouping
>   set_tight_grouping
>   set_gaia_object_only
>   terrain_to_place_on LEAVES
>   set_scaling_to_map_size
>   min_distance_group_placement 4
>   temp_min_distance_group_placement 8
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `set_loose grouping` must be one word: `set_loose_grouping`. Cut in two, it is no command, and the setting is lost.

```rms
create_object SKELETON {
  number_of_groups 90
  number_of_objects 6
  set_loose_grouping
  set_gaia_object_only
  terrain_to_place_on LEAVES
  set_scaling_to_map_size
}
```

**2.** `set_loose_grouping` and `set_tight_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_loose_grouping`, which stands first; if you want the other, change the word.

```rms
create_object GOLD {
  number_of_groups 9
  number_of_objects 3
  set_loose_grouping
  set_gaia_object_only
  terrain_to_place_on LEAVES
  set_scaling_to_map_size
  min_distance_group_placement 4
  temp_min_distance_group_placement 8
}
```

Nothing else here troubles me. Try it in the game. I take for granted that `RUINED_TEMPLE` is defined in a part you did not send.

---

### 597

> **They ask:** Do any of my settings contradict each other?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object GOLD {
>   number_of_groups 9999
>   number_of_objects 6
>   temp_min_distance_group_placement 34
>     group_placement_radius 2
>     set_tight_grouping
>   set_loose_grouping
>     set_gaia_object_only
>   min_distance_group_placement 4
>   avoid_forest_zone 3
>   terrain_to_place_on GRASS
> }
> create_object STONE {
>   number_of_groups 9999
>   number_of_objects 4
>   temp_min_distance_group_placement 34
>     group_placement_radius 2
>     set_tight_grouping
>     set_gaia_object_only
>   min_distance_group_placement 4
>   avoid_forest_zone 3
>   terrain_to_place_on GRASS
> }
> create_object SHEEP {
>   number_of_groups 9999
>   number_of_objects 2
>   set_gaia_object_only
>   temp_min_distance_group_placement 30
>   avoid_forest_zone 2
>   terrain_to_place_on GRASS
> }
> create_object DEER {
>   number_of_groups 9999
>   number_of_objects 3
>   set_gaia_object_only
>   temp_min_distance_group_placement 31
>   avoid_forest_zone 2
>   terrain_to_place_on GRASS
> }
> create_object BOAR {
>   number_of_groups 9999
>   number_of_objects 1
>   set_gaia_object_only
>   temp_min_distance_group_placement 34
>   avoid_forest_zone 2
>   terrain_to_place_on GRASS
> }
>
> /* fish */
> create_object SHORE_FISH {
>   number_of_objects 9999
>   set_gaia_object_only
>   min_distance_group_placement  3
>   temp_min_distance_group_placement 7
> }
> create_object MARLIN2 {
>   number_of_objects 9999
>   terrain_to_place_on DLC_WATER4
>   set_gaia_object_only
>   min_distance_group_placement 4
>   temp_min_distance_group_placement 12
>   max_distance_to_other_zones 7
> }
> create_object SALMON {
>   number_of_objects 9999
>   set_gaia_object_only
>   max_distance_to_other_zones 4
>   min_distance_group_placement 4
>   temp_min_distance_group_placement 12
> }
> create_object DORADO {
>   number_of_objects 9999
>   set_gaia_object_only
>   max_distance_to_other_zones 4
>   min_distance_group_placement 4
>   temp_min_distance_group_placement 8
> }
>
> /* birds */
> create_object HAWK {
>   number_of_objects 6
>   set_scaling_to_map_size
> }
> ```

**Vitruvius:** `set_tight_grouping` and `set_loose_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_tight_grouping`, which stands first; if you want the other, change the word.

The piece mended:

```rms
create_object GOLD {
  number_of_groups 9999
  number_of_objects 6
  temp_min_distance_group_placement 34
    group_placement_radius 2
    set_tight_grouping
    set_gaia_object_only
  min_distance_group_placement 4
  avoid_forest_zone 3
  terrain_to_place_on GRASS
}
```

Everything else may stay as it is. Generate the map and see.

---

### 598

> **They ask:** Look at my numbers, please. Is one impossible?
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain WATER_MEDIUM { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain WATER_MEDIUM { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain WATER_MEDIUM { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain WATER_MEDIUM { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain WATER_MEDIUM { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain WATER_MEDIUM { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain WATER_MEDIUM { base_terrain PLACEHOLDER_TERRAIN_A land_percent 1000 number_of_clumps 512 set_scale_by_groups }
>   create_terrain WATER_MEDIUM { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain WATER_MEDIUM { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
> ```

**Vitruvius:** A percentage cannot pass 100, and here it does. I took the zeros away, which leaves 100. If you meant another share, write that.

The piece mended:

```rms
create_terrain WATER_MEDIUM { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
```

The rest is in order.

---

### 599

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain MIDDLE_TERRAIN
>   {
>     base_terrain PLACEHOLDER_TERRAIN_A
>     land_percent 100
>     number_of_clumps
>     set_scale_by_groups
>     beach_terrain BEACH_TERRAIN
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>     base_terrain MIDDLE_TERRAIN
>     land_percent 100
>   number_of_tiles 200
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 1
>     beach_terrain BEACH_TERRAIN
>   }
>
>   create_terrain MIDDLE_EDGE
>   {
>     base_terrain MIDDLE_TERRAIN
>     number_of_tiles (96 * MAPSCALE_SIDE)
>     number_of_clumps (96 * MAPSCALE_SIDE)
>     beach_terrain BEACH_TERRAIN
>   }
>
>   create_terrain MIDDLE_TERRAIN
>   {
>     Base_terrain PLACEHOLDER_TERRAIN_A
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     beach_terrain BEACH_TERRAIN
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>     base_terrain MIDDLE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 1
>     beach_terrain BEACH_TERRAIN
>   }
>
>   create_terrain MIDDLE_EDGE
>   {
>   min_distance_to_players 12
>     base_terrain MIDDLE_TERRAIN
>     number_of_tiles (80 * MAPSCALE_SIDE)
>     number_of_clumps (80 * MAPSCALE_SIDE)
>     beach_terrain BEACH_TERRAIN
>   }
>
>   create_terrain MIDDLE_TERRAIN
>   {
>     base_terrain PLACEHOLDER_TERRAIN_A
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     beach_terrain BEACH_TERRAIN
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>     base_terrain MIDDLE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 1
>     beach_terrain BEACH_TERRAIN
>   }
>
>   create_terrain MIDDLE_EDGE
>   {
>     base_terrain MIDDLE_TERRAIN
>     number_of_tiles (64 * MAPSCALE_SIDE)
>     number_of_clumps (64 * MAPSCALE_SIDE)
>     beach_terrain BEACH_TERRAIN
>   }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** `number_of_clumps` stands there without its number. It needs one. Which you had, I cannot see; I wrote 512, so change it if you meant another.

```rms
create_terrain MIDDLE_TERRAIN
{
  base_terrain PLACEHOLDER_TERRAIN_A
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
  beach_terrain BEACH_TERRAIN
}
```

**2.** `land_percent` and `number_of_tiles` exclude each other, and `create_terrain PLACEHOLDER_TERRAIN_A` has both. Keep one. I kept the percentage, for that grows with the size of the map.

```rms
create_terrain PLACEHOLDER_TERRAIN_A
{
  base_terrain MIDDLE_TERRAIN
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
  spacing_to_other_terrain_types 1
  beach_terrain BEACH_TERRAIN
}
```

**3.** Commands are written in small letters only. `Base_terrain` is not the same word as `base_terrain`, so the game does not know it.

```rms
create_terrain MIDDLE_TERRAIN
{
  base_terrain PLACEHOLDER_TERRAIN_A
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
  beach_terrain BEACH_TERRAIN
}
```

**4.** In `create_terrain MIDDLE_EDGE` stands `min_distance_to_players 12`, a word for `create_object`. `create_terrain` does not know it.

```rms
create_terrain MIDDLE_EDGE
{
  base_terrain MIDDLE_TERRAIN
  number_of_tiles (80 * MAPSCALE_SIDE)
  number_of_clumps (80 * MAPSCALE_SIDE)
  beach_terrain BEACH_TERRAIN
}
```

Nothing else here troubles me. Try it in the game. I take for granted that `MIDDLE_TERRAIN`, `BEACH_TERRAIN`, `MIDDLE_EDGE` are defined in a part you did not send.

---

### 600

> **They ask:** Since my last change everyone starts with nothing.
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

**Vitruvius:** You gave the lands of the players a `land_id`. That cuts the tie between land and player, and `set_place_for_every_player` finds nobody. Take the line out.

Mended:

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

The rest is in order.

---

### 601

> **They ask:** Something in here is broken.
>
> > *[Map of 4,603 characters, whole in the lesson itself.]*

**Vitruvius:** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

Mended:

```rms
create_object RELIC {
  min_distance_group_placement 1
  temp_min_distance_group_placement 25
  min_distance_to_players 25
  set_circular_placement
  if TINY_MAP
    number_of_objects rnd(5,7)
  elseif SMALL_MAP
    number_of_objects rnd(6,8)
  elseif MEDIUM_MAP
    number_of_objects rnd(7,9)
  elseif LARGE_MAP
    number_of_objects rnd(8,10)
  elseif HUGE_MAP
    number_of_objects rnd(9,11)
  elseif GIGANTIC_MAP
    number_of_objects rnd(10,14)
  elseif LUDIKRIS_MAP
    number_of_objects rnd(20,30)
    temp_min_distance_group_placement 49
  endif
}
```

I found nothing else wrong in what you sent. I take for granted that `REED_TREE`, `SANDBANK_TERRAIN`, `PLAYER_LAND_TERRAIN`, `COMMON_FORAGE` are defined in a part you did not send.

---

### 602

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DIRT3
> {
>   base_terrain                   GRASS2
>   land_percent                   100
>   number_of_clumps               100
> terrain_mask 1
> }
>
> create_terrain DIRT3
> {
>   base_terrain                   GRASS2
>   land_percent                   100
>   number_of_clumps               100
> terrain_mask 1
> }
>
> /* ******************************************************
> <OBJECTS_GENERATION>
>
> #define GNR_NORMALTC
> #define GNR_STARTVILLS
> #define GNR_CLASSICSCOUT
>
> #define GNR_REGICIDE_SPECIALTOWER
>
> #const HERDABLE_A 594
> #const HERDABLE_B 594
>
> #define GNR_GIVEHERD_A
> #define GNR_GIVEHERD_B
>
> #define GNR_HERD4CLASSIC_A
> #define GNR_HERD22CLASSIC_B
> #define GNR_HERDBDIST_CL
>
> #const 65 HUNTABLE
>
> #define GNR_GIVEHUNT
> #define GNR_HUNT6MODERN
>
> #const LURABLE_A 48
> #const LURABLE_B 48
>
> #define GNR_GIVELURES
> #define GNR_CLASSICLURES
>
> #define GNR_STARTINGGOLD
> #define GNR_STARTINGSTONE
> #define GNR_EMP_CLUMPLUMBER
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** This remark is never closed. To the game everything after `/*` is remark until its own `*/` comes, so the script after it is not read.

```rms
/* ****************************************************** */
```

**2.** Name and number have changed places. First comes the name: `#const HUNTABLE 65`.

```rms
#const HUNTABLE 65
```

Everything else may stay as it is. Generate the map and see.

---

### 603

> **They ask:** The first part works and the rest does not. Where is the break?
>
> ```rms
> <TERRAIN_GENERATION>
>
> create_terrain DLC_JUNGLEGRASS
> {
>   base_terrain                   GRASS2
>   spacing_to_other_terrain_types 0
>   land_percent                   100
>   number_of_clumps               100
>
> create_terrain DLC_JUNGLEGRASS
> {
>   base_terrain                   GRASS2
>   spacing_to_other_terrain_types 0
>   land_percent                   100
>   number_of_clumps               100
> }
>
> create_terrain DLC_BEACH2
> {
>   base_terrain                   WATER
>   spacing_to_other_terrain_types 0
>   land_percent                   100
>   number_of_clumps               100
> }
>
> create_terrain DLC_NEWSHALLOW
> {
>   base_terrain                   DLC_BEACH2
>   spacing_to_other_terrain_types 1
>   land_percent                   100
>   number_of_clumps               100
> }
>
> create_terrain WATER
> {
>   base_terrain                   DLC_NEWSHALLOW
>   spacing_to_other_terrain_types 16
>   land_percent                   30
>   number_of_clumps               120
> }
>
> create_terrain DLC_MANGROVESHALLOW
> {
>   base_terrain                   DLC_NEWSHALLOW
>   spacing_to_other_terrain_types 1
>   land_percent                   22
>   number_of_clumps               90
> }
> ```

**Vitruvius:** A `}` has been lost at the end of `create_terrain DLC_JUNGLEGRASS`. Every `{` needs its partner, and here the next command begins while the block is still open.

The piece mended:

```rms
create_terrain DLC_JUNGLEGRASS
{
  base_terrain                   GRASS2
  spacing_to_other_terrain_types 0
  land_percent                   100
  number_of_clumps               100
}
```

The rest is in order.

---

### 604

> **They ask:** Please check this before I share the map.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain SPAWN_BLEND_A
>   {
>     base_terrain SPAWN_TERRAIN
>     number_of_tiles (256 * PLAYER_COUNT)
>     number_of_clumps (8 * PLAYER_COUNT)
>     terrain_mask 1
>   }
>
>   create_terrain SPAWN_BLEND_B
>   {
>     base_terrain SPAWN_TERRAIN
>     number_of_tiles (180 * PLAYER_COUNT)
>     number_of_clumps (6 * PLAYER_COUNT)
>     terrain_mask 1
>   }
>
>   create_terrain SPAWN_BLEND_C
>   {
>     base_terrain SPAWN_TERRAIN
>     number_of_tiles (148 * PLAYER_COUNT)
>     number_of_clumps (10 * PLAYER_COUNT)
>     terrain_mask 1
>   }
>
>   create_terrain WATER_MEDIUM
>   {
>     base_terrain WATER_SHALLOW
>     number_of_tiles (80 * MAPSCALE_AREA)
>     number_of_clumps (40 * MAPSCALE_AREA)
>     spacing_to_other_terrain_types 3
>     terrain_mask 2
>   }
>
>   create_terrain WATER_SHALLOW
>   {
>     base_terrain SHALLOWS
>     number_of_tiles (100 * MAPSCALE_AREA)
>     number_of_clumps (40 * MAPSCALE_AREA)
>     terrain_mask 1
>   }
>
> <CONNECTION_GENERATION>
>   if 2_PLAYER_GAME
>     create_connect_all_players_land
>     {
>       replace_terrain SPAWN_TERRAIN HILL_TERRAIN
>       replace_terrain HILL_TERRAIN HILL_TERRAIN
>       terrain_cost SPAWN_TERRAIN 15
>       terrain_cost HILL_TERRAIN 1
>       terrain_size SPAWN_TERRAIN 2 0
>     }
>   endif
> ```

**Vitruvius:** This piece is sound: every one of the 6 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. I take for granted that `SPAWN_BLEND_A`, `SPAWN_TERRAIN`, `SPAWN_BLEND_B`, `SPAWN_BLEND_C`, `HILL_TERRAIN` are defined in a part you did not send. Whether it plays well is another question, and that one the game must answer.

---

### 605

> **They ask:** Read this and tell me what the game will stumble over.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain MEDIFOREST
> {
>   base_terrain                   GRASS
>   spacing_to_other_terrain_types 5
>   land_percent                   5
>   number_of_clumps               10
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> create_terrain LEAVES
> {
>   base_terrain                   DIRT
>   spacing_to_other_terrain_types 3
>   land_percent                   8
>   number_of_clumps               14
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> create_terrain PINE_FOREST
> {
>   base_terrain                   LEAVES
>   land_percent                   100
>   number_of_clumps               1000
> spacing_to_other_terrain_types 2
> }
>
> create_terrain PINE_FOREST
> {
>   base_terrain                   LEAVES
>   land_percent                   100
>   number_of_clumps               1000
> spacing_to_other_terrain_types 2
> }
>
> create_terrain DIRT
> {
>   base_terrain                   LEAVES
>   land_percent                   100
>   number_of_clumps               1000
> terrain_mask 2
> }
>
> create_terrain DIRT
> {
>   base_terrain                   LEAVES
>   land_percent                   1000
>   number_of_clumps               1000
> terrain_mask 2
> }
>
> create_terrain PALM_DESERT
> {
>   base_terrain                   DIRT
>   spacing_to_other_terrain_types 4
>   land_percent                   1
>   number_of_clumps               4
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> create_terrain DLC_DRYGRASS
> {
>   base_terrain                   DIRT3
>   number_of_clumps               18
>   spacing_to_other_terrain_types 0
>   land_percent                   5
>   set_scale_by_size
> terrain_mask 1
> }
>
> create_terrain DLC_DRYGRASS
> {
>   base_terrain                   GRASS
>   number_of_clumps               39
>   spacing_to_other_terrain_types 0
>   land_percent                   8
>   set_scale_by_size
> terrain_mask 1
> }
>
> create_terrain DESERT
> {
>   base_terrain                   DIRT
>   number_of_clumps               8
>   spacing_to_other_terrain_types 0
>   land_percent                   2
>   set_scale_by_size
> terrain_mask 1
> }
>
> create_terrain GRASS3
> {
>   base_terrain                   DIRT3
>   number_of_clumps               8
>   spacing_to_other_terrain_types 0
>   land_percent                   4
>   set_scale_by_size
> terrain_mask 1
> }
>
> #define WMASK_NOSEASONS
> #include_drs F_WaterMasking.inc
>
> /* ****************************************************** */
> <OBJECTS_GENERATION>
>
> #define GNR_NORMALTC
> #define GNR_STARTVILLS
> #define GNR_CLASSICSCOUT
>
> #define GNR_GIVERELICS
> #define GNR_RELICMODERN_MEDIUM
> ```

**Vitruvius:** A percentage cannot pass 100, and here it does. I took the zeros away, which leaves 100. If you meant another share, write that.

Here it is as it should be:

```rms
create_terrain DIRT
{
  base_terrain                   LEAVES
  land_percent                   100
  number_of_clumps               1000
terrain_mask 2
}
```

Nothing else here troubles me. Try it in the game. I take for granted that `MEDIFOREST` is defined in a part you did not send.

---

### 606

> **They ask:** I think I mistyped a name somewhere.
>
> ```rms
> <LAND_GENERATION>
> create_land {  terrain_type MED_WATER  base_size 4  number_of_tiles 1  land_position   49  99  clumping_factor 40 }
>
> create_land {  terrain_type ME_WATER  base_size 3  number_of_tiles 1  land_position   36  0  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 1  land_position   37  0  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 1  land_position   38  0  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 1  land_position   39  0  clumping_factor 40 }
>
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 1  land_position   61  0  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 1  land_position   62  0  clumping_factor 40 }
> ```

**Vitruvius:** There is no `ME_WATER`. The name is `MED_WATER`. The game does not complain of a name it does not know, so you only see it on the map.

Put this in its place:

```rms
create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 1  land_position   36  0  clumping_factor 40 }
```

I found nothing else wrong in what you sent.

---

### 607

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain PANDA_TERRAIN { base_terrain PANDA_PLACEHOLDER land_percent 100 number_of_clumps 512 }
>   create_terrain PANDA_TERRAIN { base_terrain PANDA_PLACEHOLDER land_percent 100 number_of_clumps 512 }
>   create_terrain PANDA_TERRAIN { base_terrain PANDA_PLACEHOLDER land_percent 100 number_of_clumps 512 }
>
>   create_terrain WALL_BLEND { base_terrain WALL_TERRAIN land_percent 100 number_of_clumps 512 terrain_mask 1 }
>   create_terrain WALL_BLEND { base_terrain WALL_TERRAIN land_percent 100 number_of_clumps 512 terrain_mask 1 }
>   create_terrain WALL_BLEND { base_terrain WALL_TERRAIN land_percent 100 Number_of_clumps 512 terrain_mask 1 }
>   create_terrain WALL_BLEND { base_terrain WALL_TERRAIN land_percent 100 number_of_clumps 512 terrain_mask 1 }
> }
>   create_terrain WALL_BLEND { base_terrain WALL_TERRAIN land_percent 100 number_of_clumps 512 terrain_mask 1 }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** Commands are written in small letters only. `Number_of_clumps` is not the same word as `number_of_clumps`, so the game does not know it.

```rms
create_terrain WALL_BLEND { base_terrain WALL_TERRAIN land_percent 100 number_of_clumps 512 terrain_mask 1 }
```

**2.** There is one `}` too many: the block of `create_terrain WALL_BLEND` is already closed when it comes.

```rms
create_terrain WALL_BLEND { base_terrain WALL_TERRAIN land_percent 100 number_of_clumps 512 terrain_mask 1 }
```

The rest of the piece is sound. The game has the last word. I take for granted that `PANDA_TERRAIN`, `PANDA_PLACEHOLDER`, `WALL_BLEND`, `WALL_TERRAIN` are defined in a part you did not send.

---

### 608

> **They ask:** Something in here is broken.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object SHORE_FISH {
>   number_of_objects 9320
>   set_gaia_object_only
>   temp_min_distance_group_placement 5
>   min_distance_to_players 27
>   set_circular_placement
> }
>
> create_object DORADO {
>   number_of_groups 2
>   number_of_objects rnd(3, 6)
>   set_tight_grouping
>   group_placement_radius 2
>   temp_min_distance_group_placement 20
>   set_gaia_object_only
>   set_place_for_every_player
>   max_distance_to_other_zones 4
>   terrain_to_place_on WATER
>   find_closest
>   ignore_terrain_restrictions
>   avoid_actor_area 998
>   avoid_actor_area 999
> }
>
> create_object DORADO {
>   number_of_groups 9320
>   terrain_to_place_on WATER
>   max_distance_to_other_zones 4
>   temp_min_distance_group_placement 7
>   avoid_actor_area 998
>   avoid_actor_area 999
>   min_distance_to_players 40
>   set_circular_placement
> }
>
> create_object PALMTREE {
>   number_of_objects 15
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 9
>   set_circular_placement
>   min_distance_group_placement 1
>   temp_min_distance_group_placement 12
>   avoid_forest_zone 1
>   terrain_to_place_on GRASS
> }
> ```

**Vitruvius:** The game splits the script at every space, so `rnd(3, 6)` falls in two. Write it in one piece: `rnd(3,6)`.

The piece mended:

```rms
create_object DORADO {
  number_of_groups 2
  number_of_objects rnd(3,6)
  set_tight_grouping
  group_placement_radius 2
  temp_min_distance_group_placement 20
  set_gaia_object_only
  set_place_for_every_player
  max_distance_to_other_zones 4
  terrain_to_place_on WATER
  find_closest
  ignore_terrain_restrictions
  avoid_actor_area 998
  avoid_actor_area 999
}
```

Everything else may stay as it is. Generate the map and see.

---

### 609

> **They ask:** Just show me the faulty line and its cure.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain SPAWN_BLEND_C
>   {
>     base_terrain SPAWN_TERRAIN
>     land_percent 8
>     number_of_clumps 16
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain BASE_FOREST
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 3
>     number_of_clumps 24
>     set_scale_by_groups
>     spacing_to_other_terrain_types 3
>   }
>
>   create_terrain BASE_FOREST_VARIATION
>   {
>     base_terrain BASE_FOREST
>     land_percent 1
>     number_of_clumps 128
>     set_scale_by_groups
>   }
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain BASE_FOREST_VARIATION
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terain BASE_FOREST_VARIATION
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     terrain_mask 1
>   }
> ```

**Vitruvius:** Wrong:

```rms
base_terain BASE_FOREST_VARIATION
```

Right:

```rms
base_terrain BASE_FOREST_VARIATION
```

`base_terain` is no command; the name is `base_terrain`. The game says nothing about it: it passes over the word, and the setting is lost.

---

### 610

> **They ask:** Is my comment style correct?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DLC_CRACKED { base_terrain DLC_QUICKSAND number_of_tiles 300 terrain_mask 1 spacing_to_other_terrain_types 1 set_flat_terrain_only }
> create_terrain DLC_NEWSHALLOW { base_layer DLC_CRACKED land_percent 100 terrain_mask 1 }
> create_terrain SHALLOW { base_layer DLC_NEWSHALLOW land_percent 100 terrain_mask 1 spacing_to_other_terrain_types 1 }
> create_terrain WATER_GREEN { base_layer SHALLOW land_percent 100 terrain_mask 1 spacing_to_other_terrain_types 2 }
>
> create_terrain DLC_CRACKED { base_terrain DLC_QUICKSAND number_of_tiles 300 terrain_mask 1 spacing_to_other_terrain_types 1 set_flat_terrain_only }
> create_terrain DLC_NEWSHALLOW { base_layer DLC_CRACKED land_percent 100 terrain_mask 1 }
> create_terrain SHALLOW { base_layer DLC_NEWSHALLOW land_percent 100 terrain_mask 1 spacing_to_other_terrain_types 1 }
> create_terrain WATER_GREEN { base_layer SHALLOW land_percent 100 terrain_mask 1 spacing_to_other_terrain_types 2 }
>
> // remove anything not in the depression
> create_terrain DESERT { base_terrain DLC_QUICKSAND land_percent 100 number_of_clumps 9320 height_limits 1 1 }
>
> /* terrain mixing on the player lands and on the outside */
> create_terrain DLC_SAVANNAH { base_terrain DESERT land_percent 10 number_of_clumps 9320 terrain_mask 2 }
>
> create_terrain DLC_CRACKED { base_terrain DIRT land_percent 100 number_of_clumps 9320 terrain_mask 1 spacing_to_other_terrain_types 1 set_flat_terrain_only }
>
> create_terrain DLC_BEACH4 { base_terrain DESERT land_percent 10 number_of_clumps 9320 terrain_mask 1 }
>
> create_terrain DLC_DESERTGRAVEL { base_terrain DESERT land_percent 10 number_of_clumps 9320 terrain_mask 2 }
>
> create_terrain MUD { base_terrain DESERT land_percent 10 number_of_clumps 9320 terrain_mask 2 }
> ```

**Vitruvius:** That is a remark as C or XS writes it. Here only `/* ... */` is one, with spaces inside the marks.

Put this in its place:

```rms
/* remove anything not in the depression */
```

The rest is in order. I take for granted that `MUD` is defined in a part you did not send.

---

### 611

> **They ask:** Give me a full list of what is broken, and the cure for each.
>
> ```rms
> <TERRAIN_GENERATION>
> /* PRIMARY FOREST*/
> create_terrain FOREST
> {
>   base_terrain                   GRASS
>   spacing_to_other_terrain_types 3
>   land_percent                   4
>   number_of_clumps               10
>   set_avoid_player_start_areas
> }
> set_scale_by_groups
>
> create_terrain DIRT3
> {
>   base_terrain                   GRASS
>   number_of_clumps               19
>   spacing_to_other_terrain_types 0
>   land_percent                   4
>   set_scale_by_size
> terrain_mask 2
> }
>
> create_terrain GRASS3
> {
>   base_terrain                   GRASS
>   number_of_clumps               24
>   spacing_to_other_terrain_types 0
>   land_percent                   3
>   set_scale_by_size
> terrain_mask 1
> }
>
> create_terrain SNOW
> {
>   base_terrain                   GRASS2
>   number_of_clumps               6
>   spacing_to_other_terrain_types 0
>   land_percent                   2
>   set_scale_by_size
> }
>
> create_terrain SNOW_FOREST
> {
>   base_terrain                   SNOW
>   spacing_to_other_terrain_types 3
>   land_percent                   1
>   number_of_clumps               3
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> create_terrain GRASS2
> {
>   base_terrain                   SNOW
>   number_of_clumps               1000
>   land_percent                   100
> terrain_mask 2
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `*/` sticks to the word before it, so the game does not see where the remark ends, and goes on treating the script as remark.

```rms
/* PRIMARY FOREST */
```

**2.** The block of `create_terrain FOREST` is closed one line too early, and `set_scale_by_groups` is left outside. A setting counts only between the braces.

```rms
create_terrain FOREST
{
  base_terrain                   GRASS
  spacing_to_other_terrain_types 3
  land_percent                   4
  number_of_clumps               10
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

Everything else may stay as it is. Generate the map and see.

---

### 612

> **They ask:** I ask for BOAR for every player, and nobody gets any.
>
> ```rms
> <OBJECTS_GENERATION>
> /* FAR STONE */
>
> create_object STONE
> {
>   number_of_objects          4
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    20
>   max_distance_to_players    26
>   min_distance_group_placement  7
> }
>
> create_object BOAR
> {
>   number_of_objects          2
>   set_loose_grouping
>   set_place_for_every_player
>   min_distance_to_players    30
>   max_distance_to_players    35
>   min_distance_group_placement  3
> }
>
> create_object WOLF
> {
>   number_of_objects          2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_group_placement 12
>   min_distance_to_players    35
>   max_distance_to_players    40
> }
>
> create_object HAWK
> {
>    number_of_objects         6
>    set_scaling_to_map_size
> }
> ```

**Vitruvius:** `set_gaia_object_only` is missing. No player can own BOAR, so `set_place_for_every_player` needs it beside it, or nothing is placed.

Put this in its place:

```rms
create_object BOAR
{
  number_of_objects          2
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    30
  max_distance_to_players    35
  min_distance_group_placement  3
}
```

Nothing else here troubles me. Try it in the game.

---

### 613

> **They ask:** Please check this before I share the map.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain LAYER_A
> {
>   base_terrain                   SAVANNAH
>   spacing_to_other_terrain_types 0
>   land_percent                   100
>   number_of_clumps               1000
> }
>
> create_terrain WOODIES
> {
>   base_terrain                   LAYER_A
>   spacing_to_other_terrain_types 5
>   land_percent                   12
>   number_of_clumps               40
> set_avoid_player_start_areas
> }
>
> if PH_TROPHICALSOUTH
> #const CRACKEDIT 40
> elseif PH_TROPHICALEAST
> #const CRACKEDIT 40
> elseif PH_ASIAN
> #const CRACKEDIT 40
> elseif PH_SPRING
> #const CRACKEDIT 40
> elseif PH_FROZEN
> #const CRACKEDIT 40
> elseif PH_AUTUMN
> #const CRACKEDIT 40
> else
> #const CRACKEDIT 45
> endif
>
> create_terrain CRACKEDIT
> {
>   base_terrain                   LAYER_A
>   spacing_to_other_terrain_types 3
> land_percent 10
>   number_of_clumps               40
> set_avoid_player_start_areas
> }
>
> create_terrain VODA
> {
>   base_terrain                   CRACKEDIT
>   spacing_to_other_terrain_types 2
>   land_percent                   100
>   number_of_clumps               1000
> set_avoid_player_start_areas
> height_limits 0 0
> }
>
> #define WMASK_VODA
> #include_drs F_WaterMasking.inc
>
>    create_terrain LAYER_A
> {
>   base_terrain                   LAYER_B
>   number_of_clumps               1000
>   land_percent                   100
> }
>
>    create_terrain LAYER_B
> {
>   base_terrain                   LAYER_A
>   number_of_clumps               36
>   spacing_to_other_terrain_types 0
>   land_percent                   rnd(14,28)
>   set_scale_by_size
> }
>
>    create_terrain ROAD
> {
>   base_terrain                   LAYER_B
>   number_of_clumps               1000
>   spacing_to_other_terrain_types 2
>   land_percent                   100
> }
>    create_terrain LAYER_A
> {
>   base_terrain                   LAYER_B
>   number_of_clumps               1000
>   land_percent                   100
> terrain_mask 2
> }
> ```

**Vitruvius:** Nothing is broken here: every one of the 8 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. I take for granted that `SAVANNAH` is defined in a part you did not send. Leave it as it is. If something looks odd in the game, tell me what you see and show me the rest.

---

### 614

> **They ask:** Debug this piece of a random map script.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain CONNECTION_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain CONNECTION_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain CONNECTION_TERRAIN
>     number_of_tiles (256 * PLAYER_COUNT)
>     number_of_clumps (128 * PLAYER_COUNT)
>     height_limits 1 1
>     terrain_mask 1
>   }
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain CONNECTION_TERRAIN
>     number_of_tiles (128 * PLAYER_COUNT)
>     number_of_clumps (64 * PLAYER_COUNT)
>     height_limits 2 2
>     terrain_mask 1
>
>   create_terrain BASE_FOREST
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 8
>     number_of_clumps 40
>     set_scale_by_groups
>     spacing_to_other_terrain_types 2
>   }
>
>   create_terrain BASE_FOREST
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 4
>     number_of_clumps 40
>     set_scale_by_groups
>     spacing_to_other_terrain_types 16
>   }
>
>   create_terrain OUTSIDE_TERRAIN
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_specific_terrain CONNECTION_TERRAIN 20
>   }
> ```

**Vitruvius:** `create_terrain BASE_TERRAIN` has no closing `}`. That one sign keeps the commands apart.

So it should stand:

```rms
create_terrain BASE_TERRAIN
{
  base_terrain CONNECTION_TERRAIN
  number_of_tiles (128 * PLAYER_COUNT)
  number_of_clumps (64 * PLAYER_COUNT)
  height_limits 2 2
  terrain_mask 1
}
```

The rest is in order. I take for granted that `CONNECTION_TERRAIN`, `BASE_TERRAIN`, `BASE_FOREST`, `OUTSIDE_TERRAIN` are defined in a part you did not send.

---

### 615

> **They ask:** Short answer: which line, and what should it be?
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain NEUTRAL_TRANSITION
>   {
>     base_terrain NEUTRAL_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain NEUTRAL_TRANSITION
>   {
>     base_terrain NEUTRAL_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain NEUTRAL_TRANSITION
>   {
>     base_terrain NEUTRAL_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain NEUTRAL_TRANSITION
>   {
>     base_terrain NEUTRAL_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_grroups
>     terrain_mask 1
>   }
>
>   create_terrain NEUTRAL_TERRAIN
>   {
>     base_terrain PLACEHOLDER_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN
>   {
>     base_terrain SPAWN_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 1
>   }
>
>   create_terrain SPAWN_TRANSITION
>   {
>     base_terrain SPAWN_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     terrain_mask 1
>   }
> ```

**Vitruvius:** Wrong:

```rms
set_scale_by_grroups
```

Right:

```rms
set_scale_by_groups
```

In `create_terrain NEUTRAL_TRANSITION` the word `set_scale_by_grroups` is misspelt. It should be `set_scale_by_groups`. There is no error message for this, so the line simply does nothing.

---

### 616

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> /* ****************************************************** */
> <OBJECTS_GENERATION>
>
> /* PLAYER START OBJECTS
>
> create_object TOWN_CENTER
> {
>   set_place_for_every_player
>   group_placement_radius     18
>   min_distance_to_players    0
>   max_distance_to_players    0
> }
>
> create_object VILLAGER
> {
>   set_place_for_every_player
>   min_distance_to_players       5
>   max_distance_to_players       5
>  }
>
> create_object SCOUT
> {
>   number_of_objects             1
>   set_place_for_every_player
>   min_distance_to_players       8
>   max_distance_to_players       6
>  }
>
> create_object SHIPWRECK
> {
>   number_of_objects             1
>   set_place_for_every_player
>   min_distance_to_players       7
>   max_distance_to_players       15
>   terrain_to_place_on             BEACH
>  }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** The `*/` at the end of this remark is missing, and the remark swallows what comes after it. A later `*/` does not save you, for remarks may stand inside one another, and each needs its own end.

```rms
/* PLAYER START OBJECTS */
```

**2.** In `create_object SCOUT` the least distance, 8, is greater than the greatest, 6. The game finds no such place and lays nothing, without a word.

```rms
create_object SCOUT
{
  number_of_objects             1
  set_place_for_every_player
  min_distance_to_players       6
  max_distance_to_players       8
 }
```

Everything else may stay as it is. Generate the map and see.

---

### 617

> **They ask:** This is out of a real map, and I spoiled it. Find out how.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object BLANKOBJECT
> {
>   number_of_objects 9999
>   set_gaia_object_only
>   actor_area 3522
>   actor_area_radius 2
>   actor_area_to_place_in 3521
>   temp_min_distance_group_placement 6
> }
>
> create_object BLANKOBJECT
> {
>   number_of_objects rnd(9998, 10001)
>   set_gaia_object_only
>   actor_area 3523
>   actor_area_radius 3
>   actor_area_to_place_in 3521
>   temp_min_distance_group_placement 6
> }
>
> create_object BLANKOBJECT
> {
>   number_of_objects 9999
>   set_gaia_object_only
>   actor_area 3524
>   actor_area_radius 6
>   actor_area_to_place_in 3521
>   temp_min_distance_group_placement 6
> }
>
> create_object STRANGETRADE
> {
>   number_of_objects 9999
>   set_gaia_object_only
>   actor_area_to_place_in 3522
>   temp_min_distance_group_placement 8
> }
>
> create_object GOODSIES
> {
>   number_of_objects 9999
>   set_gaia_object_only
>   actor_area_to_place_in 3523
>   avoid_actor_area 3522
>   temp_min_distance_group_placement 4
>   set_gaia_unconvertible
> }
>
> create_object DLC_KARAMBIT
> {
>   number_of_objects 9999
>   set_gaia_object_only
>   actor_area_to_place_in 3523
>   avoid_actor_area 3522
>   temp_min_distance_group_placement 3
>   set_gaia_unconvertible
> }
>
> create_object STABLE
> {
>   number_of_objects 9999
>   set_gaia_object_only
>   actor_area_to_place_in 3524
>   avoid_actor_area 3523
>   temp_min_distance_group_placement 20
>   min_distance_group_placement 5
> }
> ```

**Vitruvius:** The game splits the script at every space, so `rnd(9998, 10001)` falls in two. Write it in one piece: `rnd(9998,10001)`.

So it should stand:

```rms
create_object BLANKOBJECT
{
  number_of_objects rnd(9998,10001)
  set_gaia_object_only
  actor_area 3523
  actor_area_radius 3
  actor_area_to_place_in 3521
  temp_min_distance_group_placement 6
}
```

Nothing else here troubles me. Try it in the game. I take for granted that `STRANGETRADE`, `GOODSIES` are defined in a part you did not send.

---

### 618

> **They ask:** Did I define this rightly?
>
> ```rms
> <OBJECTS_GENERATION>
> if EMPIRE_WARS
> else
>
> create_object PALMTREE
> {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 4
>   max_distance_to_players 5
>   min_distance_group_placement 2
>   avoid_actor_area 14
> }
>
> create_object PALMTREE
> {
>   number_of_objects 3
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 8
>   min_distance_group_placement 2
>   avoid_actor_area 14
> }
>
> endif
>
> /* Captain Fin */
>
> create_object DORADO
> {
>   number_of_objects 999
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>      temp_min_distance_group_placement 10
> }
>
> create_object SHORE_FISH
> {
>   number_of_objects 999
>      set_scaling_to_map_size
>      temp_min_distance_group_placement 5
>      set_gaia_object_only
> }
>
> /* Captain Fin end */
>
> #const 1028 STORKIE
> ```

**Vitruvius:** Name and number have changed places. First comes the name: `#const STORKIE 1028`.

Put this in its place:

```rms
#const STORKIE 1028
```

I have read it, not played it: generate it once and look.

---

### 619

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object SHEEP
> {
> number_of_objects 3
> group_variance 1
> number_of_groups 2
> set_loose_grouping
>   set_tight_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players    35
> min_distance_group_placement  12
> }
>
> create_object WOLF
> {
> number_of_groups 2
> number_of_objects 1
> set_loose grouping
> set_scaling_to_map_size
> set_gaia_object_only
> temp_min_distance_group_placement 20
> min_distance_to_players 40
> min_distance_group_placement 12
> }
>
>
> create_elevation 7
> {
> if DESERT_MAP
> base_terrain DIRT
> else
> base_terrain GRASS
> endif
> number_of_clumps 15
> number_of_tiles 2000
> set_scale_by_groups
> set_scale_by_size
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `set_loose_grouping` and `set_tight_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_loose_grouping`, which stands first; if you want the other, change the word.

```rms
create_object SHEEP
{
number_of_objects 3
group_variance 1
number_of_groups 2
set_loose_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players    35
min_distance_group_placement  12
}
```

**2.** `set_loose grouping` must be one word: `set_loose_grouping`. Cut in two, it is no command, and the setting is lost.

```rms
create_object WOLF
{
number_of_groups 2
number_of_objects 1
set_loose_grouping
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 20
min_distance_to_players 40
min_distance_group_placement 12
}
```

**3.** `create_elevation 7` has no business in the section before it. Its own heading, `<ELEVATION_GENERATION>`, has been lost.

```rms
<ELEVATION_GENERATION>

create_elevation 7
{
if DESERT_MAP
base_terrain DIRT
else
base_terrain GRASS
endif
number_of_clumps 15
number_of_tiles 2000
set_scale_by_groups
set_scale_by_size
}
```

Nothing else here troubles me. Try it in the game.

---

### 620

> **They ask:** This is out of a real map, and I spoiled it. Find out how.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object TENT_D {
>   number_of_objects 8
>   set_gaia_object_only
>   set_gaia_unconvertible
>   actor_area_to_place_in 6666
>   temp_min_distance_group_placement 30
>   min_distance_group_placement 1
>   avoid_actor_area 606
> }
> create_object TENT_E {
>   number_of_objects 8
>   set_gaia_object_only
>   set_gaia_unconvertible
>   actor_area_to_place_in 6666
>   temp_min_distance_group_placement 30
>   min_distance_group_placement 1
>   avoid_actor_area 606
> }
>
> create_object LIGHT_CAVALRY {
>   number_of_groups 8
>   set_gaia_object_only
>   set_gaia_unconvertible
>   actor_area_to_place_in 6667
>   temp_min_distance_group_placement 25
>   min_distance_group_placement 1
>   avoid_actor_area 606
> }
> create_object LIGHT_CAVALRY {
>   number_of_groups 8
>   set_gaia_object_only
>   set_gaia_unconvertible
>   actor_area_to_place_in 6667
>   temp_min_distance_group_placement 25
>   min_distance_group_placement 1
>   avoid_actor_area 606
> }
> create_object CAVALRY_ARCHER {
>   land_percent 10
>   number_of_groups 8
>   set_gaia_object_only
>   set_gaia_unconvertible
>   actor_area_to_place_in 6666
>   temp_min_distance_group_placement 25
>   min_distance_group_placement 1
>   avoid_actor_area 606
> }
> ```

**Vitruvius:** In `create_object CAVALRY_ARCHER` stands `land_percent 10`, a word for `create_land` or `create_terrain`. `create_object` does not know it.

Mended:

```rms
create_object CAVALRY_ARCHER {
  number_of_groups 8
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 6666
  temp_min_distance_group_placement 25
  min_distance_group_placement 1
  avoid_actor_area 606
}
```

I have read it, not played it: generate it once and look. I take for granted that `TENT_D`, `TENT_E` are defined in a part you did not send.

---

[Next page](wounds_v1_22.md)
