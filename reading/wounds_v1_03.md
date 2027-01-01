# Bug and cure: real maps, broken and mended, page 3 of 35

### 76

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> <TERRAIN_GENERATION>
>   if SEASON_AUTUMN
>     create_terrain SNOW_LIGHT
>     {
>       base_terrain SPAWN_TERRAIN
>       land_percent 2
>       number_of_clumps 24
>       set_scale_by_groups
>       terrain_mask 1
>     }
>
>   create_terrain SPAWN_TERRAIN
>   {
>     base_terrain SPAWN_FOREST
>     land_percent 8
>     number_of_clumps 128
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain SPAWN_TERRAIN
>   {
>     base_terrain SPAWN_FOREST_VARIATION
>     land_percent 200
>     number_of_clumps 128
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>     base_terrain WATER_SHALLOW
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 2
>   }
>
>   create_terrain BEACH_TERRAIN
>   {
>     base_terrain WATER_SHALLOW
>     land_percent 100
>     number_of_clumps 512
> }
> set_scale_by_groups
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** The `endif` that belongs to `if SEASON_AUTUMN` is gone. Each `if` needs one, however many `elseif` stand between.

```rms
if SEASON_AUTUMN
  create_terrain SNOW_LIGHT
  {
    base_terrain SPAWN_TERRAIN
    land_percent 2
    number_of_clumps 24
    set_scale_by_groups
    terrain_mask 1
  }
endif
```

**2.** `land_percent 200` is more than the whole map. The value goes from 0 to 100. I suppose a zero slipped in, and wrote 2; look whether that is what you wanted.

```rms
create_terrain SPAWN_TERRAIN
{
  base_terrain SPAWN_FOREST_VARIATION
  land_percent 2
  number_of_clumps 128
  set_scale_by_groups
  terrain_mask 1
}
```

**3.** `set_scale_by_groups` stands below the `}` of `create_terrain BEACH_TERRAIN`, outside every block, and there it means nothing. It belongs inside.

```rms
create_terrain BEACH_TERRAIN
{
  base_terrain WATER_SHALLOW
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
}
```

The rest is in order. I take for granted that `SPAWN_TERRAIN`, `SPAWN_FOREST`, `SPAWN_FOREST_VARIATION`, `BEACH_TERRAIN` are defined in a part you did not send.

---

### 77

> **They ask:** Tight or loose? I do not see what I get.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object STONE
> {
>   number_of_groups 180
>   number_of_objects 2
>   group_placement_radius 2
>   set_tight_grouping
>   set_loose_grouping
>   set_gaia_object_only
>   temp_min_distance_group_placement 26
>   max_distance_to_other_zones 3
>   min_distance_to_players 10
> }
>
> create_object DLC_DEADTREE
> {
>   number_of_objects 1
>   number_of_groups 60
>   set_gaia_object_only
>   temp_min_distance_group_placement 20
>   terrain_to_place_on SNOW
>
>   avoid_forest_zone 2
>
> }
>
> create_object RELIC
> {
>   number_of_objects 1
>   number_of_groups 999
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   temp_min_distance_group_placement 6
> terrain_to_place_on DLC_BOGLAND
> }
>
> <ELEVATION_GENERATION>
>
> create_elevation        7
> {
>   base_terrain                DIRT2
>   number_of_clumps     34
>   number_of_tiles     2000
> enable_balanced_elevation
> }
>
> create_elevation        3
> {
>   base_terrain                LEAVES
>   number_of_clumps     24
>   number_of_tiles     2000
> enable_balanced_elevation
> }
> ```

**Vitruvius:** `set_tight_grouping` and `set_loose_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_tight_grouping`, which stands first; if you want the other, change the word.

Here it is as it should be:

```rms
create_object STONE
{
  number_of_groups 180
  number_of_objects 2
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  temp_min_distance_group_placement 26
  max_distance_to_other_zones 3
  min_distance_to_players 10
}
```

I have read it, not played it: generate it once and look. I take for granted that `DLC_BOGLAND` is defined in a part you did not send.

---

### 78

> **They ask:** This is out of a real map, and I spoiled it. Find out how.
>
> ```rms
> <OBJECTS_GENERATION>
> if DESERT_MAP
> create_object PALMTREE
> {
>   number_of_objects          30
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players    8
> }
> elseif ALPINE_MAP
> create_object PINETREE
> {
>   number_of_objects          30
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players    8
> }
> elseif FROZEN_MAP
> create_object SNOWPINETREE
> {
>   number_of_objects          30
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players    8
> }
> elseif ASIAN_MAP
> create_object BAMBOO_TREE
> {
>   number_of_objects          30
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players    8
> }
> elseif TROPICAL_MAP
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
>   number_of_clumps 6
>   number_of_objects          30
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players    8
> }
> endif
> ```

**Vitruvius:** In `create_object OAKTREE` stands `number_of_clumps 6`, a word for `create_terrain` or `create_elevation`. `create_object` does not know it.

Here it is as it should be:

```rms
create_object OAKTREE
{
  number_of_objects          30
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players    8
}
```

Nothing else here troubles me. Try it in the game.

---

### 79

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> /* =================================================================================================== */
> <PLAYER_SETUP>
> random_placement
> ai_info_map_type GOLD_RUSH 0 0 0
> behavior_version 1
>
> /* =================================================================================================== */
> <LAND_GENERATION>
>
> base_terrain DESERT
>
> create_player_lands {
>   land_id 8
>   terrain_type DESERT
>   number_of_tiles 0
>   base_size 14
>   base_elevation 7
>   circle_radius 38 0
>   zone 1
> }
>
> /* center
> create_land {
>   terrain_type DIRT
>   land_percent 100
>   base_size 1
>   top_border 40
>   right_border 40
>   left_border 40
>   bottom_border 40
>   border_fuzziness 100
>   land_position 50 50
>   land_id 2
>
> /* =================================================================================================== */
>
> create_elevation 7 {
>   base_terrain DESERT
>   set_scale_by_size
>   number_of_tiles 99999
>   number_of_clumps 999
>   if TINY_MAP      spacing 4
>   elseif SMALL_MAP  spacing 5
>   elseif MEDIUM_MAP  spacing 6
>   elseif LARGE_MAP  spacing 7
>   elseif HUGE_MAP    spacing 7
>   elseif GIGANTIC_MAP  spacing 7
>   elseif LUDIKRIS_MAP  spacing 13
>   endif
>   enable_balanced_elevation
> }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** You gave the lands of the players a `land_id`. That cuts the tie between land and player, and `set_place_for_every_player` finds nobody. Take the line out.

```rms
create_player_lands {
  terrain_type DESERT
  number_of_tiles 0
  base_size 14
  base_elevation 7
  circle_radius 38 0
  zone 1
}
```

**2.** The `*/` at the end of this remark is missing, and the remark swallows what comes after it. A later `*/` does not save you, for remarks may stand inside one another, and each needs its own end.

```rms
/* center */
```

**3.** `create_land` has no closing `}`. That one sign keeps the commands apart.

```rms
create_land {
  terrain_type DIRT
  land_percent 100
  base_size 1
  top_border 40
  right_border 40
  left_border 40
  bottom_border 40
  border_fuzziness 100
  land_position 50 50
  land_id 2
}
```

**4.** `create_elevation 7` has no business in the section before it. Its own heading, `<ELEVATION_GENERATION>`, has been lost.

```rms
<ELEVATION_GENERATION>

create_elevation 7 {
  base_terrain DESERT
  set_scale_by_size
  number_of_tiles 99999
  number_of_clumps 999
  if TINY_MAP      spacing 4
  elseif SMALL_MAP  spacing 5
  elseif MEDIUM_MAP  spacing 6
  elseif LARGE_MAP  spacing 7
  elseif HUGE_MAP    spacing 7
  elseif GIGANTIC_MAP  spacing 7
  elseif LUDIKRIS_MAP  spacing 13
  endif
  enable_balanced_elevation
}
```

The rest is in order.

---

### 80

> **They ask:** There must be one sign too many somewhere.
>
> > *[Map of 3,358 characters, whole in the lesson itself.]*

**Vitruvius:** After `create_terrain BASE_TERRAIN` stands a second `}` that closes nothing. Take it out.

So it should stand:

```rms
create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
```

I have read it, not played it: generate it once and look. I take for granted that `GLACIS_TERRAIN`, `SPAWN_TERRAIN`, `BASE_TERRAIN`, `GLACIS_BLEND`, `BEACH_TERRAIN` are defined in a part you did not send.

---

### 81

> **They ask:** I deleted a number by mistake, I think. Where?
>
> ```rms
> /* =================================================================================================== */
> <TERRAIN_GENERATION>
>
> /* resource hotspots */
> create_terrain DIRT
> {
>   base_terrain LEAVES
>   land_percent 5
>   number_of_clumps 3
>   set_scale_by_groups
>   spacing_to_other_terrain_types 8
>   set_avoid_player_start_areas
>   clumping_factor 25
> }
> create_terrain DIRT
> {
>   base_terrain SNOW_LEAVES
>   land_percent 1
>   number_of_clumps
>   set_scale_by_groups
>   spacing_to_other_terrain_types 8
>   set_avoid_player_start_areas
>   clumping_factor 25
> }
> create_terrain DIRT
> {
>   base_terrain DESERT
>   land_percent 1
>   number_of_clumps 1
>   set_scale_by_groups
>   spacing_to_other_terrain_types 8
>   set_avoid_player_start_areas
>   clumping_factor 25
> }
>
> /* terrain mixing */
>
> create_terrain GRASS
> {
>   base_terrain LEAVES
>   land_percent 40
>   number_of_clumps 80
>   set_scale_by_size
>   set_scale_by_groups
>   spacing_to_other_terrain_types 0
> }
>
> create_terrain DIRT_SNOW
> {
>   base_terrain SNOW_LEAVES
>   land_percent 5
>   number_of_clumps 10
>   set_scale_by_size
>   set_scale_by_groups
>   spacing_to_other_terrain_types 0
> }
> create_terrain DIRT2
> {
>   base_terrain DESERT
>   land_percent 5
>   number_of_clumps 10
>   set_scale_by_size
>   set_scale_by_groups
>   spacing_to_other_terrain_types 0
> }
>
> /* clearings */
>
> create_terrain GRASS2
> {
>   base_terrain GRASS
>   land_percent 6
>   number_of_clumps 9
>   set_scale_by_groups
>   spacing_to_other_terrain_types 3
>   set_avoid_player_start_areas
>   clumping_factor 25
> }
> create_terrain SNOW
> {
>   base_terrain SNOW_LEAVES
>   land_percent 2
>   number_of_clumps 3
>   set_scale_by_groups
>   spacing_to_other_terrain_types 3
>   set_avoid_player_start_areas
>   clumping_factor 25
>   terrain_mask 2
> }
> ```

**Vitruvius:** `number_of_clumps` stands there without its number. It needs one. Which you had, I cannot see; I wrote 1, so change it if you meant another.

Put this in its place:

```rms
create_terrain DIRT
{
  base_terrain SNOW_LEAVES
  land_percent 1
  number_of_clumps 1
  set_scale_by_groups
  spacing_to_other_terrain_types 8
  set_avoid_player_start_areas
  clumping_factor 25
}
```

The rest of the piece is sound. The game has the last word. I take for granted that `SNOW_LEAVES` is defined in a part you did not send.

---

### 82

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <TERRAIN_GENERATION>
> /* PRIMARY FOREST */
>
> create_terrain FOREST
> {
>   base_terrain                   GRASS
>   spacing_to_other_terrain_types 5
>   land_percent                   11
>   number_of_clumps               10
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> /* PRIMARY PATCH */
>
> create_terrain GRASS3
> {
>   base_terrain                   GRSS
>   number_of_clumps               8
>   spacing_to_other_terrain_types 0
>   land_percent                   9
>   set_scale_by_size
> }
>
> /* SECONDARY FOREST */
>
> create_terrain PINE_FOREST
> {
>   base_terrain                   GRASS3
>   spacing_to_other_terrain_types 3
>   land_percent                   4
>   number_of_clumps               5
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> /* SECONDARY PATCH
>
> create_terrain DIRT3
> {
>   base_terrain                   GRASS
>   number_of_clumps               24
>   spacing_to_other_terrain_types 0
>   land_percent                   2
>   set_scale_by_size
>
> /* TERTIARY PATCH */
>
> create_terrain DIRT
> {
>   base_terrain                   GRASS
>   number_of_clumps               30
>   spacing_to_other_terrain_types 0
>   land_percent                   2
>   set_scale_by_size
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** There is no `GRSS`. The name is `GRASS`. The game does not complain of a name it does not know, so you only see it on the map.

```rms
create_terrain GRASS3
{
  base_terrain                   GRASS
  number_of_clumps               8
  spacing_to_other_terrain_types 0
  land_percent                   9
  set_scale_by_size
}
```

**2.** The `*/` at the end of this remark is missing, and the remark swallows what comes after it. A later `*/` does not save you, for remarks may stand inside one another, and each needs its own end.

```rms
/* SECONDARY PATCH */
```

**3.** A `}` has been lost at the end of `create_terrain DIRT3`. Every `{` needs its partner, and here the next command begins while the block is still open.

```rms
create_terrain DIRT3
{
  base_terrain                   GRASS
  number_of_clumps               24
  spacing_to_other_terrain_types 0
  land_percent                   2
  set_scale_by_size
}
```

Nothing else here troubles me. Try it in the game.

---

### 83

> **They ask:** I deleted a number by mistake, I think. Where?
>
> ```rms
> <TERRAIN_GENERATION>
>   #include_drs includes/colour.inc
>   color_correction COLOUR_MOOD
>
>   if MAPSIZE_ABOVE_MONSTROUS
>     create_terrain PLACEHOLDER_TERRAIN_A { base_terrain SPAWN_TERRAIN land_percent 100 number_of_clumps 512 set_scale_by_groups spacing_to_other_terrain_types 1 }
>     create_terrain OUTSIDE_FOREST { base_terrain SPAWN_TERRAIN number_of_tiles (178 * MAPSCALE_SIDE) number_of_clumps (12 * MAPSCALE_SIDE) set_avoid_player_start_areas 20 }
>     create_terrain SPAWN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>
>     create_terrain PLACEHOLDER_TERRAIN_A { base_terrain SPAWN_TERRAIN land_percent 100 number_of_clumps 512 set_scale_by_groups spacing_to_other_terrain_types 1 }
>     create_terrain OUTSIDE_FOREST { base_terrain SPAWN_TERRAIN number_of_tiles (178 * MAPSCALE_SIDE) number_of_clumps (12 * MAPSCALE_SIDE) set_avoid_player_start_areas 20 }
>     create_terrain SPAWN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>
>     create_terrain PLACEHOLDER_TERRAIN_A { base_terrain SPAWN_TERRAIN land_percent 100 number_of_clumps 512 set_scale_by_groups spacing_to_other_terrain_types 1 }
>     create_terrain OUTSIDE_FOREST { base_terrain SPAWN_TERRAIN number_of_tiles (178 * MAPSCALE_SIDE) number_of_clumps (12 * MAPSCALE_SIDE) set_avoid_player_start_areas 20 }
>     create_terrain SPAWN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>
>     create_terrain PLACEHOLDER_TERRAIN_A { base_terrain SPAWN_TERRAIN land_percent 100 number_of_clumps set_scale_by_groups spacing_to_other_terrain_types 1 }
>     create_terrain OUTSIDE_FOREST { base_terrain SPAWN_TERRAIN number_of_tiles (178 * MAPSCALE_SIDE) number_of_clumps (12 * MAPSCALE_SIDE) set_avoid_player_start_areas 20 }
>     create_terrain SPAWN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>
>     create_terrain PLACEHOLDER_TERRAIN_A { base_terrain SPAWN_TERRAIN land_percent 100 number_of_clumps 512 set_scale_by_groups spacing_to_other_terrain_types 1 }
>     create_terrain OUTSIDE_FOREST { base_terrain SPAWN_TERRAIN number_of_tiles (178 * MAPSCALE_SIDE) number_of_clumps (12 * MAPSCALE_SIDE) set_avoid_player_start_areas 20 }
>     create_terrain SPAWN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   endif
> ```

**Vitruvius:** `number_of_clumps` stands there without its number. It needs one. Which you had, I cannot see; I wrote 512, so change it if you meant another.

Mended:

```rms
create_terrain PLACEHOLDER_TERRAIN_A { base_terrain SPAWN_TERRAIN land_percent 100 number_of_clumps 512 set_scale_by_groups spacing_to_other_terrain_types 1 }
```

Nothing else here troubles me. Try it in the game. I take for granted that `SPAWN_TERRAIN`, `OUTSIDE_FOREST` are defined in a part you did not send.

---

### 84

> **They ask:** Find the bug in this.
>
> ```rms
> <OBJECTS_GENERATION>
>     if DEATH_MATCH
>     else
>       create_object PREDATOR_A
>       {
>         if NOMAD_START
>           number_of_objects 0
>         else
>           number_of_objects 4
>         endif
>
>         if EMPIRE_WARS_MODE
>           min_distance_to_players 40
>         else
>           min_distance_to_players 32
>         endif
>
>         set_scaling_to_map_size
>         temp_min_distance_group_placement 24
>
>         min_distance_group_placement 1
>         max_distance_to_other_zones 4
>         avoid_forest_zone 2
>         avoid_cliff_zone 2
>         min_distance_to_map_edge 2
>
>         actor_area 50
>         actor_area_radius 2
>
>         avoid_actor_area 22 /* Far Herdable */
>         avoid_actor_area 30 /* Lureable */
>         avoid_actor_area 40 /* Near Ungulate */
>         avoid_actor_area 41 /* Far Ungulate */
>         avoid_actor_area 702 /* Minimum Shrubbery Gold Divider */
>         avoid_actor_area 802 /* Minimum Primary Gold Divider */
>         avoid_actor_area 812 /* Minimum Secondary Gold Divider */
>         avoid_actor_area 822 /* Minimum Tertiary Gold Divider */
>         avoid_actor_area 902 /* Minimum Primary Stone Divider */
>         avoid_actor_area 912 /* Minimum Secondary Stone Divider */
>       }
>
>       create_object O_STRAGGLER
>       {
>         number_of_objects 24
>         min_distance_to_players 16
>         set_scaling_to_map_size
>         temp_min_distance_group_placement 2
>         terrain_to_place_on BASE_TERRAIN
>
>         min_distance_group_placement 1
>         max_distance_to_other_zones 4
>         avoid_forest_zone 2
>         avoid_cliff_zone 2
>         min_distance_to_map_edge 2
>
>         actor_area 60
>         actor_area_radius 2
>
>         avoid_actor_area 30 /* Lureable */
>         avoid_actor_area 40 /* Near Ungulate */
>         avoid_actor_area 41 /* Far Ungulate */
>         avoid_actor_area 702 /* Minimum Shrubbery Gold Divider */
>         avoid_actor_area 802 /* Minimum Primary Gold Divider */
>         avoid_actor_area 812 /* Minimum Secondary Gold Divider */
>         avoid_actor_area 822 /* Minimum Tertiary Gold Divider */
>         avoid_actor_area 902 /* Minimum Primary Stone Divider */
>         avoid_actor_area 912 /* Minimum Secondary Stone Divider */
>         avoid_actor_area 5041 /* Resource Clusters */
>       }
>     endif
> ```

**Vitruvius:** This piece is sound: every one of the 2 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. I take for granted that `O_STRAGGLER`, `BASE_TERRAIN` are defined in a part you did not send. If the map still misbehaves, the cause lies in another part: send me that one too.

---

### 85

> **They ask:** check this please
>
> ```rms
> <LAND_GENERATION>
> create_land
> {
>   terrain_type GRASS2
>   land_percent 1
>   base_size 1
>   left_border 0
>   right_border 84
>   top_border 0
>   bottom_border 0
>   border_fuzziness 15
>   clumping_factor 15
>   other_zone_avoidance_distance 9
>   land_id 330
> }
>
> create_land
> {
>   terrain_type GRASS2
>   land_percent 1
>   base_size 1
>   left_border 0
>   right_border 84
>   top_border 0
>   bottom_border 0
>   border_fuzziness 15
>   clumping_factor 15
>   other_zone_avoidance_distance 9
>   land_id 331
> }
>
> create_land
> {
>   terrain_type GRASS2
>   land_percent 1
>   base_size 1
>   left_border 0
>   right_border 84
>   top_border 0
>   bottom_border 0
>   border_fuzziness 15
>   clumping_factor 15
>   other_zone_avoidance_distance 9
>   land_id 331
> }
>
> create_land
> {
>   terrain_type GRASS2
>   land_percent 1
>   base_size 1
>   left_border 84
>   right_border 0
>   top_border 0
>   bottom_border 0
>   border_fuzziness 15
>   clumping_factor 15
>   other_zone_avoidance_distance 9
>   land_id 330
> }
>
> create_land
> {
>   terrain_type GRASS2
>   land_percent 1
>   base_size 1
>   left_border 84
>   right_border 0
>   top_border 0
>   bottom_border 0
>   border_fuzziness 15
>   clumping_factor 15
>   other_zone_avoidance_distance 9
>   land_id 330
> }
>
> create_land
> {
>   terrain_type GRASS2
>   land_percent 1
>   base_size 1
>   left_border 84
>   right_border 0
>   top_border 0
>   bottom_border 0
>   border_fuzziness 15
>   clumping_factor 15
>   other_zone_avoidance_distance 9
>   land_id 331
> }
>
> create_land
> {
>   terrain_type GRASS2
>   land_percent 1
>   base_size 1
>   left_border 84
>   right_border 0
>   top_border 0
>   bottom_border 0
>   border_fuzziness 15
>   clumping_factor 15
>   other_zone_avoidance_distance 9
>   land_id 331
> }
>
> create_terrain FOREST
> {
>   base_terrain GRASS
>   spacing_to_other_terrain_types 5
>   land_percent 7
>   number_of_clumps 9
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> ```

**Vitruvius:** The heading `<TERRAIN_GENERATION>` is missing before `create_terrain FOREST`. Each command belongs to its section, and without the heading this one stands in the section above.

Here it is as it should be:

```rms
<TERRAIN_GENERATION>
create_terrain FOREST
{
  base_terrain GRASS
  spacing_to_other_terrain_types 5
  land_percent 7
  number_of_clumps 9
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

I have read it, not played it: generate it once and look.

---

### 86

> **They ask:** I tidied up my conditions, and now half the map is missing.
>
> ```rms
> <TERRAIN_GENERATION>
>   if SEASON_SUMMER
>   else
>     create_terrain SNOW_LIGHT
>     {
>       base_terrain BASE_TERRAIN
>       land_percent 4
>       number_of_clumps 24
>       set_scale_by_groups
>       terrain_mask 1
>     }
>
>     if SEASON_AUTUMN
>       create_terrain SNOW_LIGHT
>       {
>         base_terrain BASE_TERRAIN
>         land_percent 10
>         number_of_clumps 32
>         set_scale_by_groups
>         terrain_mask 1
>       }
>     endif
>
>     if SEASON_WINTER
>       create_terrain SNOW_LIGHT
>       {
>         base_terrain BASE_TERRAIN
>         land_percent 10
>         number_of_clumps 32
>         set_scale_by_groups
>         terrain_mask 1
>       }
>
>       create_terrain SNOW_LIGHT
>       {
>         base_terrain BASE_TERRAIN
>         land_percent 6
>         number_of_clumps 24
>         set_scale_by_groups
>         terrain_mask 1
>       }
>     endif
>
>     create_terrain SNOW_LIGHT
>     {
>       base_terrain BASE_TERRAIN
>       land_percent 4
>       number_of_clumps 48
>       set_scale_by_groups
>       terrain_mask 1
>     }
>
>   create_terrain BASE_FOREST_VARIATION_A
>   {
>     base_terrain BASE_FOREST
>     land_percent 2
>     number_of_clumps 256
>     set_scale_by_groups
>     terrain_mask 2
>   }
>
>   create_terrain BASE_FOREST_VARIATION_B
>   {
>     base_terrain BASE_FOREST
>     land_percent 2
>     number_of_clumps 256
>     set_scale_by_groups
>     terrain_mask 2
>   }
>
>   create_terrain BASE_TERRAIN { base_terrain BASE_FOREST land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
>   create_terrain BASE_TERRAIN { base_terrain BASE_FOREST_VARIATION_A land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
>   create_terrain BASE_TERRAIN { base_terrain BASE_FOREST_VARIATION_B land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
> ```

**Vitruvius:** `if SEASON_SUMMER` is opened and never closed: `endif` is missing. Without it the condition goes on, and where it is false the game skips far more than you meant.

Here it is as it should be:

```rms
if SEASON_SUMMER
else
  create_terrain SNOW_LIGHT
  {
    base_terrain BASE_TERRAIN
    land_percent 4
    number_of_clumps 24
    set_scale_by_groups
    terrain_mask 1
  }

  if SEASON_AUTUMN
    create_terrain SNOW_LIGHT
    {
      base_terrain BASE_TERRAIN
      land_percent 10
      number_of_clumps 32
      set_scale_by_groups
      terrain_mask 1
    }
  endif

  if SEASON_WINTER
    create_terrain SNOW_LIGHT
    {
      base_terrain BASE_TERRAIN
      land_percent 10
      number_of_clumps 32
      set_scale_by_groups
      terrain_mask 1
    }

    create_terrain SNOW_LIGHT
    {
      base_terrain BASE_TERRAIN
      land_percent 6
      number_of_clumps 24
      set_scale_by_groups
      terrain_mask 1
    }
  endif

  create_terrain SNOW_LIGHT
  {
    base_terrain BASE_TERRAIN
    land_percent 4
    number_of_clumps 48
    set_scale_by_groups
    terrain_mask 1
  }
endif
```

Nothing else here troubles me. Try it in the game. I take for granted that `BASE_TERRAIN`, `BASE_FOREST_VARIATION_A`, `BASE_FOREST`, `BASE_FOREST_VARIATION_B` are defined in a part you did not send.

---

### 87

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <TERRAIN_GENERATION>
> /* PRIMARY PATCH */
> create_terrain GRASS3
> {
>   number_of_clumps               8
>   spacing_to_other_terrain_types 0
>   land_percent                   600
>   set_scale_by_size
> }
>
> /* SECONDARY PATCH */
> create_terrain DIRT3
> {
>   number_of_clumps               24
>   spacing_to_other_terrain_types 0
>   land_percent                   2
>   set_scale_by_size
> }
>
> /* TERTIARY PATCH */
> create_terrain GRASS
> {
>   number_of_clumps               30
>   spacing_to_other_terrain_types 0
>   land_percent                   2
>   set_scale_by_size
> }
>
> /* ****************************************************** */
> <OBJECTS_GENERATION>
>
> /* PLAYER START OBJECTS */
>
> start random
>   percent_chance 99
>     create_object SCOUT
>     {
>       number_of_objects             1
>       set_place_for_every_player
>       min_distance_to_players       7
>       max_distance_to_players       9
>     }
> end_random
>
> /* SPECIAL STUFF FOR REGICIDE*/
> if REGICIDE
> create_object VILLAGER
> {
>   number_of_objects             7
>   set_place_for_every_player
>   min_distance_to_players       6
>   max_distance_to_players       6
> }
>
> create_object KING
> {
>   set_place_for_every_player
>   min_distance_to_players       6
>   max_distance_to_players       6
> }
>
> create_object CASTLE
> {
>   set_place_for_ever_yplayer
>   min_distance_to_players    10
>   max_distance_to_players    10
> }
> endif
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** A percentage cannot pass 100, and here it does. I took the zeros away, which leaves 6. If you meant another share, write that.

```rms
create_terrain GRASS3
{
  number_of_clumps               8
  spacing_to_other_terrain_types 0
  land_percent                   6
  set_scale_by_size
}
```

**2.** `start random` must be one word: `start_random`. Cut in two, no lot begins here.

```rms
start_random
  percent_chance 99
    create_object SCOUT
    {
      number_of_objects             1
      set_place_for_every_player
      min_distance_to_players       7
      max_distance_to_players       9
    }
end_random
```

**3.** `*/` sticks to the word before it, so the game does not see where the remark ends, and goes on treating the script as remark.

```rms
/* SPECIAL STUFF FOR REGICIDE */
```

**4.** In `create_object CASTLE` the word `set_place_for_ever_yplayer` is misspelt. It should be `set_place_for_every_player`. There is no error message for this, so the line simply does nothing.

```rms
create_object CASTLE
{
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    10
}
```

I found nothing else wrong in what you sent.

---

### 88

> **They ask:** Can you mend this?
>
> ```rms
> <LAND_GENERATION>
> create_land {  terrain_type MED_WATER  base_size 2  number_of_tiles 4  land_position   100  52  }
>
> create_land {  terrain_type MED_WATER  base_size 2  number_of_tiles 4  land_position   50  100  }
> create_land {  terrain_type MED_WATER  base_size 2  number_of_tiles 4  land_position   50  0  }
> create_land {  terrain_type MED_WATER  base_size 2  number_of_tiles 4  land_position   0  50  }
> create_land {  terrain_type MED_WATER  base_size 2  number_of_tiles 4  land_position   100  50  }
>
> create_player_lands
> {
> terrain_type WATER
> if TINY_MAP
> circle_radius 49 0
> else
> circle_radius 50 0
> endif
> number_of_tiles 1
> base_size 1
> }
>
> create_land
> {
> terrain_type MAINLAND
> if GIGANTIC_MAP
> number_of_tiles rnd(5000,10000)
> other_zone_avoidance_distance rnd(3,11)
> elseif HUGE_MAP
> number_of_tiles rnd(4000,9000)
> other_zone_avoidance_distance rnd(3,11)
> elseif LARGE_MAP
> number_of_tiles rnd(3500,8500)
> other_zone_avoidance_distance rnd(3,10)
> elseif MEDIUM_MAP
> number_of_tiles rnd(3000,7500)
> other_zone_avoidance_distance rnd(3,8)
> elseif SMALL_MAP
> number_of_tiles rnd(2500,6000)
> other_zone_avoidance_distance rnd(3,7)
> else if TINY_MAP
> number_of_tiles rnd(2000,5000)
> other_zone_avoidance_distance rnd(3,6)
> endif
> base_size 1
>
> zone 11
> border_fuzziness rnd(12,30)
> clumping_factor rnd(2,18)
> }
> ```

**Vitruvius:** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

So it should stand:

```rms
create_land
{
terrain_type MAINLAND
if GIGANTIC_MAP
number_of_tiles rnd(5000,10000)
other_zone_avoidance_distance rnd(3,11)
elseif HUGE_MAP
number_of_tiles rnd(4000,9000)
other_zone_avoidance_distance rnd(3,11)
elseif LARGE_MAP
number_of_tiles rnd(3500,8500)
other_zone_avoidance_distance rnd(3,10)
elseif MEDIUM_MAP
number_of_tiles rnd(3000,7500)
other_zone_avoidance_distance rnd(3,8)
elseif SMALL_MAP
number_of_tiles rnd(2500,6000)
other_zone_avoidance_distance rnd(3,7)
elseif TINY_MAP
number_of_tiles rnd(2000,5000)
other_zone_avoidance_distance rnd(3,6)
endif
base_size 1

zone 11
border_fuzziness rnd(12,30)
clumping_factor rnd(2,18)
}
```

I have read it, not played it: generate it once and look. I take for granted that `MAINLAND` is defined in a part you did not send.

---

### 89

> **They ask:** Just show me the faulty line and its cure.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain XIANGNING_PLACEHOLDER { base_terrain RICE_FARM_EMPTY land_percent 100 Number_of_clumps 512 }
>   create_terrain MONGOLIA_PLACEHOLDER { base_terrain BLACK land_percent 100 number_of_clumps 512 }
>   create_terrain CHINA_PLACEHOLDER { base_terrain RICE_FARM land_percent 100 number_of_clumps 512 }
>   create_terrain XIANGNING_PLACEHOLDER { base_terrain RICE_FARM_EMPTY land_percent 100 number_of_clumps 512 }
>   create_terrain MONGOLIA_PLACEHOLDER { base_terrain BLACK land_percent 100 number_of_clumps 512 }
>   create_terrain CHINA_PLACEHOLDER { base_terrain RICE_FARM land_percent 100 number_of_clumps 512 }
>   create_terrain XIANGNING_PLACEHOLDER { base_terrain RICE_FARM_EMPTY land_percent 100 number_of_clumps 512 }
>   create_terrain MONGOLIA_PLACEHOLDER { base_terrain BLACK land_percent 100 number_of_clumps 512 }
>   create_terrain CHINA_PLACEHOLDER { base_terrain RICE_FARM land_percent 100 number_of_clumps 512 }
>   create_terrain XIANGNING_PLACEHOLDER { base_terrain RICE_FARM_EMPTY land_percent 100 number_of_clumps 512 }
>   create_terrain MONGOLIA_PLACEHOLDER { base_terrain BLACK land_percent 100 number_of_clumps 512 }
>   create_terrain CHINA_PLACEHOLDER { base_terrain RICE_FARM land_percent 100 number_of_clumps 512 }
> ```

**Vitruvius:** Wrong:

```rms
create_terrain XIANGNING_PLACEHOLDER { base_terrain RICE_FARM_EMPTY land_percent 100 Number_of_clumps 512 }
```

Right:

```rms
create_terrain XIANGNING_PLACEHOLDER { base_terrain RICE_FARM_EMPTY land_percent 100 number_of_clumps 512 }
```

Commands are written in small letters only. `Number_of_clumps` is not the same word as `number_of_clumps`, so the game does not know it.

---

### 90

> **They ask:** Something in here is broken.
>
> > *[Map of 3,374 characters, whole in the lesson itself.]*

**Vitruvius:** The game splits the script at every space, so `rnd(1, 4)` falls in two. Write it in one piece: `rnd(1,4)`.

Here it is as it should be:

```rms
create_object GATE2
{
number_of_objects rnd(1,4)
set_place_for_every_player
avoid_actor_area 17
max_distance_to_players 19
find_closest
temp_min_distance_group_placement 10
actor_area 2600
actor_area_radius 3
avoid_actor_area 2600
avoid_forest_zone 5
terrain_to_place_on WATER
ignore_terrain_restrictions
}
```

I found nothing else wrong in what you sent. I take for granted that `OFF_GRID`, `TERRAIN_BLOCKER`, `GATE1`, `GATE2` are defined in a part you did not send.

---

### 91

> **They ask:** Give me a full list of what is broken, and the cure for each.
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
>   set_gaia_object_only
>   temp_min_distance_group_placement 27
>   actor_area_to_place_in 8140
>   min_distance_group_placement 3
> }
>
> create_object CASTLE
> {
>   clumping_factor 20
>   number_of_objects 999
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
> }
> set_gaia_unconvertible
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `if TINY_MAP` is opened and never closed: `endif` is missing. Without it the condition goes on, and where it is false the game skips far more than you meant.

```rms
create_object ARCHERY_RANGE
{
if TINY_MAP
  number_of_objects 5
elseif SMALL_MAP
  number_of_objects 8
elseif MEDIUM_MAP
  number_of_objects 10
elseif LARGE_MAP
  number_of_objects 15
elseif HUGE_MAP
  number_of_objects 20
elseif GIGANTIC_MAP
  number_of_objects 24
elseif LUDIKRIS_MAP
  number_of_objects 80
endif
  set_gaia_object_only
  temp_min_distance_group_placement 27
  actor_area_to_place_in 8140
  min_distance_group_placement 3
}
```

**2.** In `create_object CASTLE` stands `clumping_factor 20`, a word for `create_land` or `create_terrain`. `create_object` does not know it.

```rms
create_object CASTLE
{
  number_of_objects 999
  set_gaia_object_only
  temp_min_distance_group_placement 27
  actor_area_to_place_in 8140
  actor_area 8150
  actor_area_radius 5
  avoid_actor_area 8008
}
```

**3.** The block of `create_object GUARD_AMAZONARCHER` is closed one line too early, and `set_gaia_unconvertible` is left outside. A setting counts only between the braces.

```rms
create_object GUARD_AMAZONARCHER
{
  number_of_objects 999
  set_gaia_object_only
  temp_min_distance_group_placement 1
  actor_area_to_place_in 8150
  set_gaia_unconvertible
}
```

The rest is in order. I take for granted that `GUARD_AMAZONARCHER` is defined in a part you did not send.

---

### 92

> **They ask:** There is no SCOUT on my map at all.
>
> ```rms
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
>   land_percent 15
>   number_of_clumps 45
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
>   min_distance_to_players 9
>   max_distance_to_players 7
> }
> ```

**Vitruvius:** `SCOUT` must lie at least 9 tiles from the players and at most 7. No tile does both, so none is placed. The two numbers have changed places.

Mended:

```rms
create_object SCOUT
{
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}
```

The rest is in order.

---

### 93

> **They ask:** Is anything wrong here?
>
> ```rms
> <OBJECTS_GENERATION>
> /* tansport ships instead of scout */
> #const ONGRID_PLACEHOLDER 278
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

**Vitruvius:** I find no fault in it: every one of the 7 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. Leave it as it is. If something looks odd in the game, tell me what you see and show me the rest.

---

### 94

> **They ask:** The lots do not fall as I expect.
>
> > *[Map of 4,568 characters, whole in the lesson itself.]*

**Vitruvius:** The chances add up to 130. Only the first 99 count, so what stands last is drawn less often than you wrote, or never. Together they should make 100, so I lowered the first of them.

So it should stand:

```rms
start_random
percent_chance 50
#const HUNTABLE 1019
percent_chance 50
#const HUNTABLE 1026
end_random
```

The rest of the piece is sound. The game has the last word. I take for granted that `DIRT4`, `SAVANNAH` are defined in a part you did not send.

---

### 95

> **They ask:** Only the wrong line and the right one, please.
>
> ```rms
> <OBJECTS_GENERATION>
> if DE_AVAILABLE      create_object DLC_DEADTREE
> elseif CLASSIC_STYLE  create_object OAKTREE
> else          create_object PALMTREE
> endif
> {
>   number_of_objects 1
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 9
>   set_circular_placement
>   min_distance_group_placement 2
> }
>
> /* Predators */
> create_object WOLF {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   temp_min_distance_group_placement 12
>   min_distance_group_placement 4
>   min_distance_to_players 30
>   max_distance_to_players 40
>   set_circular_placement
>   avoid_forest_zone 4
>   avoid_cliff_zone 6
> }
>
> /* ---Begin additional resources by map size--- */
> /* HD 2013 defaults */
>
> create_object GOLD
> {
>   if TINY_MAP
>     number_of_groups 2
>     number_of_objects 3
>     min_distance_group_placement 9
>   elseif SMALL_MAP
>     number_of_groups 2
>     number_of_objects 3
>     min_distance_group_placement 9
>   elseif MEDIUM_MAP
>     number_of_groups 3
>     number_of_objects 3
>     group_variance 1
>     min_distance_group_placement 9
>   elseif LARGE_MAP
>     number_of_groups 3
>     number_of_objects 3
>     group_variance 1
>     min_distance_group_placement 9
>   elseif HUGE_MAP
>     number_of_groups 4
>     number_of_objects 4
>     group_variance 1
>     min_distance_group_placement 9
>   elseif GIGANTIC_MAP
>     number_of_groups 5
>     number_of_objects 4
>     group_variance 1
>     min_distance_group_placement 9
>   elseif LUDIKRIS_MAP
>     number_of_groups 250
>     number_of_objects 4
>     group_variance 1
>     temp_min_distance_group_placement  44
>   endif
>   group_placement_radius 2
>   set_tight grouping
>   set_gaia_object_only
>   min_distance_to_players 18
>   set_circular_placement
>   avoid_forest_zone 2
>   avoid_cliff_zone 6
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

### 96

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <TERRAIN_GENERATION>
>   if KING_OT_HILL
>     create_terrain PLACEHOLDER_TERRAIN
>     {
>       base_terrain MIDDLE_TERRAIN
>       land_percent 100
>       number_of_clumps 512
>       spacing_to_other_terrain_types 1
>     }
> }
>
>     create_terrain MIDDLE_BLEND
>     {
>       base_terrain MIDDLE_TERRAIN
>       land_percent 100
>   number_of_tiles 200
>       number_of_clumps 512
>       terrain_mask 1
>     }
>
>     create_terrain MIDDLE_BLEND
>     {
>       base_terrain MIDDLE_TERRAIN
>       land_percent 100
>       number_of_clumps 512
>       terrain_mask 1
>     }
>
>     create_terrain MIDDLE_BLEND
>     {
>       base_terrain MIDDLE_TERRAIN
>       land_percent 100
>       number_of_clumps 512
>       terrain_mask 1
>     }
>
>     create_terrain MIDDLE_BLEND
>     {
>       base_terrain MIDDLE_TERRAIN
>       land_percent 100
>       number_of_clumps 512
>       terrain_mask 1
>     }
>
>     create_terrain MIDDLE_TERRAIN
>     {
>       base_terrain PLACEHOLDER_TERRAIN
>       land_percent 100
>       number_of_clumps 512
>     }
>   endif
>
>   create_terrain MIDDLE_BLEND
>   {
>     base_terrain MIDDLE_TERRAIN
>
>     if KING_OT_HILL
>       number_of_tiles 112
>       number_of_clumps 24
>     else
>       number_of_tiles 128
>       number_of_clumps 12
>     endif
>
>     set_scale_by_groups
>     terrain_mask 1
>   }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** Count the braces at `create_terrain PLACEHOLDER_TERRAIN`: one is opened and two are closed.

```rms
create_terrain PLACEHOLDER_TERRAIN
{
  base_terrain MIDDLE_TERRAIN
  land_percent 100
  number_of_clumps 512
  spacing_to_other_terrain_types 1
}
```

**2.** `land_percent` and `number_of_tiles` exclude each other, and `create_terrain MIDDLE_BLEND` has both. Keep one. I kept the percentage, for that grows with the size of the map.

```rms
create_terrain MIDDLE_BLEND
{
  base_terrain MIDDLE_TERRAIN
  land_percent 100
  number_of_clumps 512
  terrain_mask 1
}
```

Nothing else here troubles me. Try it in the game. I take for granted that `MIDDLE_TERRAIN`, `MIDDLE_BLEND` are defined in a part you did not send.

---

### 97

> **They ask:** I set the size in two ways, to be sure. Is that good?
>
> ```rms
> <ELEVATION_GENERATION>
>   create_elevation 2
>   {
>     enable_balanced_elevation
>     base_terrain BASE_TERRAIN
>
>     number_of_tiles (2048 * MAPSCALE_AREA)
>     number_of_clumps (24 * MAPSCALE_AREA)
>
>     spacing 3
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
>   create_terrain MIDDLE_TERRAIN
>   {
>     base_terrain MIDDLE_FOREST
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 3
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 100
>   number_of_tiles 400
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_specific_terrain SPAWN_TERRAIN 11
>   }
>
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
> ```

**Vitruvius:** `land_percent` and `number_of_tiles` exclude each other, and `create_terrain PLACEHOLDER_TERRAIN_A` has both. Keep one. I kept the percentage, for that grows with the size of the map.

So it should stand:

```rms
create_terrain PLACEHOLDER_TERRAIN_A
{
  base_terrain BASE_TERRAIN
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
  spacing_to_specific_terrain SPAWN_TERRAIN 11
}
```

The rest is in order. I take for granted that `BASE_TERRAIN`, `MIDDLE_TERRAIN`, `MIDDLE_FOREST`, `SPAWN_TERRAIN` are defined in a part you did not send.

---

### 98

> **They ask:** Debug this piece of a random map script.
>
> ```rms
> <OBJECTS_GENERATION>
> /* DISTANT STONE */
>
> create_object STONE
> {
>   number_of_groups 150
>   number_of_objects 4
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   temp_min_distance_group_placement 45
>   max_distance_to_other_zones 1
> terrain_to_place_on DLC_JUNGLEGRASS
> }
>
> create_object STONE
> {
>   number_of_groups 150
>   number_of_objects 4
>   group_placement_radius 2
>   set_tight_grouping
>   set_loose_grouping
>   set_gaia_object_only
>   temp_min_distance_group_placement 45
>   max_distance_to_other_zones 1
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

So it should stand:

```rms
create_object STONE
{
  number_of_groups 150
  number_of_objects 4
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  temp_min_distance_group_placement 45
  max_distance_to_other_zones 1
terrain_to_place_on DLC_JUNGLELEAVES
}
```

Everything else may stay as it is. Generate the map and see.

---

### 99

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object FLOWER_BED
> {
>   number_of_objects 18
>   set_scaling_to_map_size
>   terrain_to_place_on GRASS2
>   temp_min_distance_group_placement 2
> }
>
> create_object GRASS_PATCH
> {
>   number_of_objects 18
>   set_scaling_to_map_size
>   Terrain_To_Place_On DIRT3
>   temp_min_distance_group_placement 2
> }
>
> /* fish
>
> create_object MARLIN1
> {
>   number_of_objects 5
>   set_scaling_to_map_size
>   terrain_to_place_on DEEP_WATER
>   min_distance_group_placement 3
> }
>
> create_object MARLIN2
> {
>   number_of_objects 5
>   set_scaling_to_map_size
>   terrain_to_place_on DEEP_WAER
>   min_distance_group_placement 3
> }
>
> create_object DORADO
> {
>   number_of_objects 5
>   set_scaling_to_map_size
>   temp_min_distance_group_placement 6
> }
>
> create_object SALMON
> {
>   number_of_objects 5
>   set_scaling_to_map_size
>   temp_min_distance_group_placement 6
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `Terrain_To_Place_On` has capitals, and this language tells large letters from small ones. Commands are written small: `terrain_to_place_on`.

```rms
create_object GRASS_PATCH
{
  number_of_objects 18
  set_scaling_to_map_size
  terrain_to_place_on DIRT3
  temp_min_distance_group_placement 2
}
```

**2.** The `*/` at the end of this remark is missing, and the remark swallows what comes after it. A later `*/` does not save you, for remarks may stand inside one another, and each needs its own end.

```rms
/* fish */
```

**3.** `DEEP_WAER` is a slip for `DEEP_WATER`. Names must be right to the last letter, and the game gives no warning.

```rms
create_object MARLIN2
{
  number_of_objects 5
  set_scaling_to_map_size
  terrain_to_place_on DEEP_WATER
  min_distance_group_placement 3
}
```

Everything else may stay as it is. Generate the map and see. I take for granted that `GRASS_PATCH` is defined in a part you did not send.

---

### 100

> **They ask:** Read this and tell me what the game will stumble over.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain EDGE_TERRAIN { base_terrain SPAWN_PLACEHOLDER land_percent 100 number_of_clumps 512 set_scale_by_groups }
>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>     base_terrain EDGE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 1
>   }
>
>   create_terrain SPAWN_TERRAIN
>   {
>     base_terrain EDGE_TERRAIN
>     land_percent 1
>     number_of_clumps 128
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain SPAWN_TERRAIN
>   {
>     base_terrain PLACEHOLDER_TERRAIN_A
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>     base_terrain SPAWN_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 2
>   }
> }
>
>   create_terrain EDGE_TERRAIN
>   {
>     base_terrain SPAWN_TERRAIN
>     number_of_tiles 512
>     number_of_clumps 256
>     set_scale_by_size
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain SPAWN_TERRAIN
>   {
>     base_terrain PLACEHOLDER_TERRAIN_A
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
> ```

**Vitruvius:** There is one `}` too many: the block of `create_terrain PLACEHOLDER_TERRAIN_A` is already closed when it comes.

Mended:

```rms
create_terrain PLACEHOLDER_TERRAIN_A
{
  base_terrain SPAWN_TERRAIN
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
  spacing_to_other_terrain_types 2
}
```

Everything else may stay as it is. Generate the map and see. I take for granted that `EDGE_TERRAIN`, `SPAWN_TERRAIN` are defined in a part you did not send.

---

### 101

> **They ask:** Something is incomplete here.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain EVIL_FOG { base_terrain WATER base_layer DLC_BLACK land_percent 100 number_of_clumps terrain_mask 1 spacing_to_other_terrain_types 1 }
> create_terrain EVIL_FOG { base_terrain WATER base_layer DLC_BLACK land_percent 100 number_of_clumps 9320 terrain_mask 1 spacing_to_other_terrain_types 1 }
> create_terrain DLC_WATER4 { base_terrain WATER land_percent 100 number_of_clumps 1 spacing_to_other_terrain_types 2 }
> create_terrain DLC_WATER4 { base_terrain WATER land_percent 100 number_of_clumps 1 spacing_to_other_terrain_types 2 }
> create_terrain DLC_WATER4 { base_terrain WATER land_percent 100 number_of_clumps 1 spacing_to_other_terrain_types 2 }
> create_terrain DLC_WATER4 { base_terrain WATER land_percent 100 number_of_clumps 1 spacing_to_other_terrain_types 2 }
> create_terrain DLC_WATER4 { base_terrain WATER land_percent 100 number_of_clumps 1 spacing_to_other_terrain_types 2 }
> ```

**Vitruvius:** The value after `number_of_clumps` is missing. A word that waits for a number may not stand alone. The number itself is lost, so 1 is my choice and not my knowledge.

Here it is as it should be:

```rms
create_terrain EVIL_FOG { base_terrain WATER base_layer DLC_BLACK land_percent 100 number_of_clumps 1 terrain_mask 1 spacing_to_other_terrain_types 1 }
```

I have read it, not played it: generate it once and look. I take for granted that `EVIL_FOG` is defined in a part you did not send.

---

### 102

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <LAND_GENERATION>
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   11  84  }
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   12  86  }
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   13  87  }
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   14  88  }
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   16  89  }
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   17  90  }
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   18  91  }
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   19  92  }
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   21  93  }
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   22  94  }
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   24  95  }
> create_land {  terrain_type MEDW_ATER  base_size 3  number_of_tiles 5  land_position   25  96  }
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   26  96  }
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   28  97  }
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   29  98  }
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   31  98  }
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   32  99  }
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   34  99  }
> create_land {  terrain_type MED_WATER  base_size 2  number_of_tiles 5  land_position   35  99  }
> create_land {  terrain_type MED_WATER  base_size 2  number_of_tiles 5  land_position   37  99  }
> create_land {  terrain_type MED_WATER  base_size 2  number_of_tiles 5  land_position   39  99  }
> create_land {  terrain_type MED_WATER  base_size 1  number_of_tiles 5  land_position   40  100  }
> create_land {  terrain_type MED_WATER  base_size 1  number_of_tiles 5  land_position   42  100  }
> /* corner fillers*/
> create_land
> {
> terrain_type  MED_WATER
> base_size    4
> land_percent 100
> land_position   1  1
> }
> create_land
> {
> terrain_type  MED_WATER
> base_size    4
> land_percent 100
> land_position   1  99
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `MEDW_ATER` is a slip for `MED_WATER`. Names must be right to the last letter, and the game gives no warning.

```rms
create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   25  96  }
```

**2.** `*/` sticks to the word before it, so the game does not see where the remark ends, and goes on treating the script as remark.

```rms
/* corner fillers */
```

The rest is in order.

---

[Next page](wounds_v1_04.md)
