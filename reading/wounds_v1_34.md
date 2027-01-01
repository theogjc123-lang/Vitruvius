# Bug and cure: real maps, broken and mended, page 34 of 34

### 980

> **They ask:** I want 24 to 27 of these by lot, and it does not work.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object OAKTREE
> {
>   number_of_objects        12
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players      8
>   min_distance_group_placement  2
> if WHOLEFTTHEFRIDGEOPEN
> terrain_to_place_on  DIRT_SNOW
> else
> terrain_to_place_on  GRASS2
> endif
> }
>
> create_object PINETREE
> {
>   number_of_objects        18
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players      8
> }
>
> /* BIRDIES */
> create_object HAWK
> {
>   number_of_objects        4
>   set_scaling_to_map_size
> }
>
> /* CAPTAIN FIN BOSS */
>
> create_object SNAPPER
> {
>   number_of_objects                   170
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones         4
>   min_distance_group_placement  10
> }
>
> create_object SHORE_FISH
> {
>   number_of_objects                   rnd(24, 27)
>   set_scaling_to_map_size
>   set_gaia_object_only
>  min_distance_group_placement  3
> }
> ```

**Vitruvius:** The game splits the script at every space, so `rnd(24, 27)` falls in two. Write it in one piece: `rnd(24,27)`.

So it should stand:

```rms
create_object SHORE_FISH
{
  number_of_objects rnd(24,27)
  set_scaling_to_map_size
  set_gaia_object_only
 min_distance_group_placement  3
}
```

Everything else may stay as it is. Generate the map and see.

---

### 981

> **They ask:** Debug this piece of a random map script.
>
> ```rms
> <ELEVATION_GENERATION>
>   create_elevation 3
>   {
>     enable_balanced_elevation
>     base_terrain CIRCLE_TERRAIN
>
>     #const FOREST_ELEVATION_TILES 128
>     const FOREST_ELEVATION_CLUMPS 64
>
>     number_of_tiles (FOREST_ELEVATION_TILES * MAPSCALE_AREA)
>     number_of_clumps (FOREST_ELEVATION_CLUMPS * MAPSCALE_AREA)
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
>   create_terrain CIRCLE_TERRAIN
>   {
>     base_terrain CIRCLE_TERRAIN_EDGE
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 2
>   }
>
>   create_terrain CIRCLE_TERRAIN
>   {
>     base_terrain CIRCLE_TERRAIN_EDGE
>     number_of_tiles 160
>     number_of_clumps 64
>     set_scale_by_size
>     set_scale_by_groups
>     spacing_to_other_terrain_types 1
>   }
>
>   create_terrain CIRCLE_TERRAIN
>   {
>     base_terrain CIRCLE_TERRAIN_EDGE
>     number_of_tiles 128
>     number_of_clumps 64
>     set_scale_by_size
>     set_scale_by_groups
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>     base_terrain SPAWN_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 1
>   }
> ```

**Vitruvius:** The `#` is missing. Without it `const` is no word of this language, and the name gets no number.

Mended:

```rms
#const FOREST_ELEVATION_CLUMPS 64
```

The rest of the piece is sound. The game has the last word. I take for granted that `CIRCLE_TERRAIN`, `CIRCLE_TERRAIN_EDGE`, `SPAWN_TERRAIN` are defined in a part you did not send.

---

### 982

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object ACCACIASTUMP
> {
>   number_of_objects             2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players       4
>   max_distance_to_players       5
>   set_circular_placement
>   min_distance_group_placement  2
> }
> }
> create_object ACCACIASTUMP
> {
>   number_of_objects             3
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players       8
>   max_distance_to_players       6
>   set_circular_placement
>   min_distance_group_placement  2
> }
>
> create_object ACCACIASTUMP
> {
>   number_of_clumps 6
>   number_of_objects          60
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players    1
>   max_distance_to_players    20
>   set_circular_placement
>   terrain_to_place_on CRACKEDIRT
> }
>
> create_object ACCACIASTUMP
> {
>   number_of_objects          20
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players    8
> }
> set_circular_placement
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** After `create_object ACCACIASTUMP` stands a second `}` that closes nothing. Take it out.

```rms
create_object ACCACIASTUMP
{
  number_of_objects             2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players       4
  max_distance_to_players       5
  set_circular_placement
  min_distance_group_placement  2
}
```

**2.** In `create_object ACCACIASTUMP` the least distance, 8, is greater than the greatest, 6. The game finds no such place and lays nothing, without a word.

```rms
create_object ACCACIASTUMP
{
  number_of_objects             3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players       6
  max_distance_to_players       8
  set_circular_placement
  min_distance_group_placement  2
}
```

**3.** `number_of_clumps 6` has no meaning inside `create_object`. It belongs in `create_terrain` or `create_elevation`. Here the game passes over it, so I took it out.

```rms
create_object ACCACIASTUMP
{
  number_of_objects          60
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players    1
  max_distance_to_players    20
  set_circular_placement
  terrain_to_place_on CRACKEDIRT
}
```

**4.** `set_circular_placement` stands below the `}` of `create_object ACCACIASTUMP`, outside every block, and there it means nothing. It belongs inside.

```rms
create_object ACCACIASTUMP
{
  number_of_objects          20
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players    8
  set_circular_placement
}
```

I found nothing else wrong in what you sent. I take for granted that `ACCACIASTUMP`, `CRACKEDIRT` are defined in a part you did not send.

---

### 983

> **They ask:** The players have no Town Center any more! I only gave their lands a number.
>
> ```rms
> <PLAYER_SETUP>
> random_placement
>
> /* ****************************************************** */
> <LAND_GENERATION>
> base_terrain DIRT
>
> create_player_lands
> {
>   land_id 3
>   terrain_type  DIRT
>   land_percent                     30
>   base_size                        14
>   border_fuzziness                 15
>   clumping_factor                  15
>   other_zone_avoidance_distance    10
> }
>
> create_land
> {
>   terrain_type                   PALM_DESERT
>   land_percent                   3
>   right_border                   54
>   left_border                    24
>   top_border                     54
>   bottom_border                  24
>   border_fuzziness               15
>   other_zone_avoidance_distance  0
>   clumping_factor                15
> }
>
> create_land
> {
>   terrain_type                   PALM_DESERT
>   land_percent                   3
>   right_border                   54
>   left_border                    24
>   top_border                     24
>   bottom_border                  54
>   border_fuzziness               15
>   other_zone_avoidance_distance  0
>   clumping_factor                15
> }
>
> create_land
> {
>   terrain_type                   PALM_DESERT
>   land_percent                   3
>   right_border                   24
>   left_border                    54
>   top_border                     54
>   bottom_border                  24
>   border_fuzziness               15
>   other_zone_avoidance_distance  0
>   clumping_factor                15
> }
>
> create_land
> {
>   terrain_type                   PALM_DESERT
>   land_percent                   3
>   right_border                   24
>   left_border                    54
>   top_border                     24
>   bottom_border                  54
>   border_fuzziness               15
>   other_zone_avoidance_distance  0
>   clumping_factor                15
> }
>
> /* MIDDLE */
> create_land
> {
>   terrain_type                   DIRT3
>   land_percent                   1
>   right_border                   45
>   left_border                    45
>   top_border                     45
>   bottom_border                  45
>   border_fuzziness               15
>   other_zone_avoidance_distance  0
>   clumping_factor                15
>   land_id                        270
> }
>
> /* ****************************************************** */
> <TERRAIN_GENERATION>
> create_terrain PALM_DESERT
> {
>   base_terrain                   DIRT
>   spacing_to_other_terrain_types 5
>   land_percent                   13
>   number_of_clumps               9
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> ```

**Vitruvius:** You gave the lands of the players a `land_id`. That cuts the tie between land and player, and `set_place_for_every_player` finds nobody. Take the line out.

Mended:

```rms
create_player_lands
{
  terrain_type  DIRT
  land_percent                     30
  base_size                        14
  border_fuzziness                 15
  clumping_factor                  15
  other_zone_avoidance_distance    10
}
```

Nothing else here troubles me. Try it in the game.

---

### 984

> **They ask:** Find the bug in this.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain SPAWN_FADE
>   {
>     base_terrain SPAWN_TERRAIN
>     number_of_tiles (24 * PLAYER_COUNT)
>     number_of_clumps (12 * PLAYER_COUNT)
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
>     spacing_to_other_terrain_types 6
>   }
>
>   create_terrain SPAWN_FADE
>   {
>     base_terrain SPAWN_TERRAIN
>     number_of_tiles (8 * PLAYER_COUNT)
>     number_of_clumps (4 * PLAYER_COUNT)
>     terrain_mask 1
>   }
>
>   create_terrain SPAWN_FADE
>   {
>     base_terrain SPAWN_TERRAIN
>     number_of_tiles (40 * PLAYER_COUNT)
>     number_of_clumps (20 * PLAYER_COUNT)
>     terrain_mask 1
>   }
> ```

**Vitruvius:** I find no fault in it: every one of the 5 blocks is closed, and every command is spelled rightly and stands where it belongs. I take for granted that `SPAWN_FADE`, `SPAWN_TERRAIN` are defined in a part you did not send. If the map still misbehaves, the cause lies in another part: send me that one too.

---

### 985

> **They ask:** My random part has swallowed what comes after it.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object STONE
> {
>   number_of_objects 3
>   number_of_groups 100
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   temp_min_distance_group_placement 20
>   max_distance_to_other_zones  4
>   terrain_to_place_on DIRT3
> }
>
> create_object PINETREE
> {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 4
>   max_distance_to_players 5
>   min_distance_group_placement 2
> }
>
> create_object PINETREE
> {
>   number_of_objects 3
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 8
>   min_distance_group_placement 2
> }
> start_random
> percent_chance 50 #define CAPTAINFINBAD
> percent_chance 50 #define CAPTAINFINOUCH
>
> create_object DORADO
> {
> if CAPTAINFINBAD
>   number_of_objects 6
> elseif CAPTAINFINOUCH
>   number_of_objects 5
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
>   number_of_objects 6
> elseif CAPTAINFINOUCH
>   number_of_objects 5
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
>   number_of_objects 6
> elseif CAPTAINFINOUCH
>   number_of_objects 5
> endif
>
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>      min_distance_group_placement 4
> }
> start_random
> percent_chance 50
> create_object MARLIN1
> {
> if CAPTAINFINBAD
>   number_of_objects 5
> elseif CAPTAINFINOUCH
>   number_of_objects 4
> endif
>
>   set_scaling_to_map_size
>   set_gaia_object_only
>   min_distance_group_placement 10
>   max_distance_to_other_zones 7
> }
> percent_chance 50
> create_object MARLIN2
> {
> if CAPTAINFINBAD
>   number_of_objects 5
> elseif CAPTAINFINOUCH
>   number_of_objects 4
> endif
>
>   set_scaling_to_map_size
>   set_gaia_object_only
>   min_distance_group_placement 10
>   max_distance_to_other_zones 7
> }
> end_random
> ```

**Vitruvius:** `start_random` is opened and never closed: `end_random` is missing. Without it the lots do not end where you meant.

Put this in its place:

```rms
start_random
percent_chance 50 #define CAPTAINFINBAD
percent_chance 50 #define CAPTAINFINOUCH
end_random
```

Everything else may stay as it is. Generate the map and see.

---

### 986

> **They ask:** Do any of my settings contradict each other?
>
> > *[Map of 4,623 characters, whole in the lesson itself.]*

**Vitruvius:** `set_tight_grouping` and `set_loose_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_tight_grouping`, which stands first; if you want the other, change the word.

Mended:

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

Everything else may stay as it is. Generate the map and see. I take for granted that `ICY_SHORE` is defined in a part you did not send.

---

### 987

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object RELIC {
>   avoid_forest_zone 1
>   max_distance_to_other_zones 1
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
>   else if LARGE_MAP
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
> create_object DLC_ELEPHANT {
>     number_of_groups 9320
>   Number_of_objects 1
>     set_gaia_object_only
>   min_distance_group_placement 2
>   temp_min_distance_group_placement 28
>   avoid_forest_zone 1
>   max_distance_to_other_zones 1
>   min_distance_to_players 18
>   set_circular_placement
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

```rms
create_object RELIC {
  avoid_forest_zone 1
  max_distance_to_other_zones 1
  min_distance_group_placement 1
  if TINY_MAP
    number_of_objects 5
    temp_min_distance_group_placement 35
  elseif SMALL_MAP
    number_of_objects 5
    temp_min_distance_group_placement 38
  elseif MEDIUM_MAP
    number_of_objects 5
    temp_min_distance_group_placement 38
  elseif LARGE_MAP
    number_of_objects 7
    temp_min_distance_group_placement 48
  elseif HUGE_MAP
    number_of_objects 8
    temp_min_distance_group_placement 52
  else
    number_of_objects 999
    temp_min_distance_group_placement 52
  endif
}
```

**2.** `Number_of_objects` has capitals, and this language tells large letters from small ones. Commands are written small: `number_of_objects`.

```rms
create_object DLC_ELEPHANT {
    number_of_groups 9320
  number_of_objects 1
    set_gaia_object_only
  min_distance_group_placement 2
  temp_min_distance_group_placement 28
  avoid_forest_zone 1
  max_distance_to_other_zones 1
  min_distance_to_players 18
  set_circular_placement
}
```

The rest is in order.

---

### 988

> **They ask:** Debug this piece of a random map script.
>
> ```rms
> /* =================================================================================================== */
> <OBJECTS_GENERATION>
>
> create_object VILLAGER {
>   set_place_for_every_player
>   terrain_to_place_on GRASS
>   temp_min_distance_group_placement 15
>   min_distance_group_placement 3
>   avoid_forest_zone 2
>   actor_area 1
>   actor_area_radius 7
>   avoid_actor_area 1
> }
>
> if REGICIDE
>   create_object KING {
>     set_place_for_every_player
>     terrain_to_place_on GRASS
>     min_distance_group_placement 3
>     avoid_forest_zone 2
>   }
> endif
>
> /* DE relic balance */
> create_object RELIC {
>   terrain_to_place_on DLC_ROCK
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
> create_object FORAGE {
>   terrain_to_place_on GRASS
>   number_of_objects 5
>   number_of_groups 999
>   set_tight grouping
>   temp_min_distance_group_placement 16
>   min_distance_group_placement 3
>   avoid_forest_zone 2
>   }
>
> create_object DLC_ORANGEBUSH {
>   terrain_to_place_on DESERT
>   number_of_objects 3
>   number_of_groups 999
>   set_tight_grouping
>   temp_min_distance_group_placement 30
>   min_distance_group_placement 3
>   avoid_forest_zone 2
>   }
>
> create_object GOLD {
>   terrain_to_place_on GRASS
>   number_of_objects 3
>   number_of_groups 999
>   set_tight_grouping
>   temp_min_distance_group_placement 24
>   min_distance_group_placement 3
>   avoid_forest_zone 2
>   }
> ```

**Vitruvius:** `set_tight grouping` must be one word: `set_tight_grouping`. Cut in two, it is no command, and the setting is lost.

Mended:

```rms
create_object FORAGE {
  terrain_to_place_on GRASS
  number_of_objects 5
  number_of_groups 999
  set_tight_grouping
  temp_min_distance_group_placement 16
  min_distance_group_placement 3
  avoid_forest_zone 2
  }
```

The rest is in order.

---

### 989

> **They ask:** Only the wrong line and the right one, please.
>
> ```rms
> <PLAYER_SETUP>
> random_placement
>
> <LAND_GENERATION>
> base_terrain SNOW
> create_player_lands
> {
>   terrain_type GRASS_SNOW
>   zone 1
>   land_percent 100
>   base_size 10
>   border_fuzziness 15
> if TINY_MAP
>     other_zone_avoidance_distance 10
> elseif SMALL_MAP
>     other_zone_avoidance_distance 11
> elseif MEDIUM_MAP
>     other_zone_avoidance_distance 12
> elseif LARGE_MAP
>     other_zone_avoidance_distance 13
> elseif HUGE_MAP
>     other_zone_avoidance_distance 14
> elseif GIGANTIC_MAP
>     other_zone_avoidance_distance 15
> endif
>
> }
> create_land /* middle*/
> {
>   terrain_type ICE
>   land_percent 100
>   top_border 37
>   bottom_border 37
>   left_border 37
>   right_border 37
>   clumping_factor 15
> if TINY_MAP
>     other_zone_avoidance_distance 10
> elseif SMALL_MAP
>     other_zone_avoidance_distance 11
> elseif MEDIUM_MAP
>     other_zone_avoidance_distance 12
> elseif LARGE_MAP
>     other_zone_avoidance_distance 13
> elseif HUGE_MAP
>     other_zone_avoidance_distance 14
> elseif GIGANTIC_MAP
>     other_zone_avoidance_distance 15
> endif
>
> }
> ```

**Vitruvius:** Wrong:

```rms
create_land /* middle*/
```

Right:

```rms
create_land /* middle */
```

`*/` sticks to the word before it, so the game does not see where the remark ends, and goes on treating the script as remark.

---

### 990

> **They ask:** How large will this get? I am confused by my own script.
>
> ```rms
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
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain TOWN_PLACEHOLDER
>     land_percent 100
>   number_of_tiles 200
>     number_of_clumps 512
>     set_scale_by_groups
>     height_limits 1 1
>     set_flat_terrain_only
>   }
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain TOWN_PLACEHOLDER
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     height_limits 1 1
>     set_flat_terrain_only
>   }
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain TOWN_PLACEHOLDER
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     height_limits 1 1
>     set_flat_terrain_only
>   }
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain TOWN_PLACEHOLDER
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     height_limits 1 1
>     set_flat_terrain_only
>   }
> ```

**Vitruvius:** `land_percent` and `number_of_tiles` exclude each other, and `create_terrain BASE_TERRAIN` has both. Keep one. I kept the percentage, for that grows with the size of the map.

Mended:

```rms
create_terrain BASE_TERRAIN
{
  base_terrain TOWN_PLACEHOLDER
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
  height_limits 1 1
  set_flat_terrain_only
}
```

I have read it, not played it: generate it once and look. I take for granted that `BASE_TERRAIN`, `TOWN_PLACEHOLDER` are defined in a part you did not send.

---

### 991

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <LAND_GENERATION>
>
> base_terrain VODA
>
> create_player_lands
> {
>   terrain_type                     LAYER_A
> start_random
>  percent_chance 23
>   land_percent                     52
>  percent_chance 33
>   land_percent                     60
>  percent_chance 33
>   land_percent                     65
> end_random
> base_size                          12
> start_random
> percent_chance 25
>     left_border                    6
>     top_border                     8
>     bottom_border                  6
> percent_chance 25
>     left_border                    6
>     top_border                     6
>     right_border                   8
> percent_chance 25
>     right_border                   6
>     left_border                    6
>     bottom_border                  8
> percent_chance 25
>     right_border                   8
>     top_border                     6
>     bottom_border                  6
> end_random
>
> if BATTLE_ROYALE
>   circle_radius 38
>   border_fuzziness                   1
> else
>   border_fuzziness                   15
> endif
>
> zone                             1
> other_zone_avoidance_distance    7
> clumping_factor                 15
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
> /* PRIMARY FOREST */
>
>   create_terrain WOODIES
> {
>   base_terrain                   LAYER_A
>   spacing_to_other_terrain_types 5
>   land_percent                   9
>   number_of_clumps               10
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
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** The chances add up to only 89. In the rest of the games none of them is drawn. Together they should make 100, so I raised the first of them.

```rms
create_player_lands
{
  terrain_type                     LAYER_A
start_random
 percent_chance 33
  land_percent                     52
 percent_chance 33
  land_percent                     60
 percent_chance 33
  land_percent                     65
end_random
base_size                          12
start_random
percent_chance 25
    left_border                    6
    top_border                     8
    bottom_border                  6
percent_chance 25
    left_border                    6
    top_border                     6
    right_border                   8
percent_chance 25
    right_border                   6
    left_border                    6
    bottom_border                  8
percent_chance 25
    right_border                   8
    top_border                     6
    bottom_border                  6
end_random

if BATTLE_ROYALE
  circle_radius 38
  border_fuzziness                   1
else
  border_fuzziness                   15
endif

zone                             1
other_zone_avoidance_distance    7
clumping_factor                 15
}
```

**2.** The `*/` at the end of this remark is missing, and the remark swallows what comes after it. A later `*/` does not save you, for remarks may stand inside one another, and each needs its own end.

```rms
/* ****************************************************** */
```

Nothing else here troubles me. Try it in the game.

---

### 992

> **They ask:** What is wrong in this part of my map?
>
> ```rms
> <OBJECTS_GENERATION>
> #const GUARD_AMAZONWARRIOR 825
> #const GUARD_AMAZONARCHER 850
> #const GUARD_KARAMBIT 1123
> #const GUARD_BATTLEELEPHANT 1132
>
> create_object MRFRANCISCO
> {
>    number_of_objects 1
>    set_place_for_every_player
>    min_distance_to_players 4
>    max_distance_to_players 8
> }
>
> create_object MRGONZALO
> {
>    number_of_objects 1
>    set_place_for_every_player
>    min_distance_to_players 4
>    max_distance_to_players 8
> }
>
> if REGICIDE
>
> create_object KING
> {
>    number_of_objects 1
>    set_place_for_every_player
>    min_distance_to_players 0
>    max_distance_to_players 3
> }
>
> endif
>
> #const STRANGETRADE 1647
>
> #const NOVASOCHA = 1279
>
> #const BROKENCARTIE 858
> #const GOODSIES 1321
> #const NICEPAV_A 624
> #const NICEPAV_B 625
> #const NICEPAV_C 626
>
> #const SOMEBARRELS 1330
> #const PEKNASOCHA 1279
>
> /* objects in the center */
>
> #const BLANKOBJECT 647
>
> create_object BLANKOBJECT
> {
>   number_of_objects 1
>   number_of_groups 1
>   set_gaia_object_only
>   terrain_to_place_on GRASS2
>   actor_area 1795
>   actor_area_radius 1
> }
>
> create_object BLANKOBJECT
> {
>   number_of_objects 1
>   number_of_groups 1
>   set_gaia_object_only
>   actor_area_to_place_in 1795
>   actor_area 1796
>   actor_area_radius 2
> }
>
> /* Large camps */
>
> create_object BLANKOBJECT
> {
>   number_of_objects 999
>   set_gaia_object_only
>   temp_min_distance_group_placement 1
>   actor_area 8008
>   actor_area_radius 20
>   set_place_for_every_player
>   max_distance_to_players 20
>   terrain_to_place_on SHALLOW
> }
>
> create_object STRANGETRADE
> {
>   number_of_objects 999
>   set_gaia_object_only
>   temp_min_distance_group_placement 15
>   actor_area 8139
>   actor_area_radius 2
> }
>
> create_object BLANKOBJECT
> {
>   number_of_objects 999
>   set_gaia_object_only
>   temp_min_distance_group_placement 11
>   actor_area_to_place_in 8139
>   actor_area 8140
>   actor_area_radius 6
> }
>
> create_object BLANKOBJECT
> {
>   number_of_objects 999
>   set_gaia_object_only
>   temp_min_distance_group_placement 11
>   actor_area_to_place_in 8139
>   actor_area 8141
>   actor_area_radius 4
> }
>
> /* blocking eye-candy from appearing on water */
>
> create_object BLANKOBJECT
> {
>   number_of_objects 99999
>   set_gaia_object_only
>   temp_min_distance_group_placement 1
>   actor_area 8349
>   actor_area_radius 1
>   terrain_to_place_on WATER
> }
>
> #const STRANGETORCH 1377
>
> create_object STRANGETORCH
> {
>   number_of_objects 999
>   set_gaia_object_only
>   actor_area_to_place_in 8139
>   avoid_actor_area 8349
>   temp_min_distance_group_placement 11
> }
>
> create_object GOODSIES
> {
>   number_of_objects 999
>   set_gaia_object_only
>   actor_area_to_place_in 8141
>   avoid_actor_area 8349
>   temp_min_distance_group_placement 11
> }
>
> create_object PEKNASOCHA
> {
>   number_of_objects 999
>   set_gaia_object_only
>   actor_area_to_place_in 8141
>   avoid_actor_area 8349
>   temp_min_distance_group_placement 11
> }
>
> create_object GUARD_AMAZONWARRIOR
> {
>   number_of_objects 999
>   set_gaia_object_only
>   temp_min_distance_group_placement 5
>   actor_area_to_place_in 8140
>   set_gaia_unconvertible
> }
> ```

**Vitruvius:** `#const` takes no `=`. Only spaces stand between the name and its number.

Here it is as it should be:

```rms
#const NOVASOCHA 1279
```

I have read it, not played it: generate it once and look. I take for granted that `MRFRANCISCO`, `MRGONZALO` are defined in a part you did not send.

---

### 993

> **They ask:** I think there is a mistake in this part. Where?
>
> > *[Map of 3,077 characters, whole in the lesson itself.]*

**Vitruvius:** I find no fault in it: every one of the 7 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. Leave it as it is. If something looks odd in the game, tell me what you see and show me the rest.

---

### 994

> **They ask:** Can you mend this?
>
> ```rms
> <LAND_GENERATION>
> base_terrain SHALLOW
>
> create_player_lands
> {
>   land_id 3
> terrain_type GRASS
> land_percent 14
> base_size 14
> border_fuzziness 15
> set_zone_by_team
> other_zone_avoidance_distance 6
> }
>
> create_land
> {
>   terrain_type GRASS2
>   land_percent 1
>   border_fuzziness 10
>   other_zone_avoidance_distance 7
>   land_id 20
>   left_border 5
>   right_border 5
>   top_border 5
>   bottom_border 5
> }
>
> create_land
> {
>   terrain_type GRASS3
>   land_percent 1
>   border_fuzziness 10
>   other_zone_avoidance_distance 7
>   land_id 23
>   left_border 5
>   right_border 5
>   top_border 5
>   bottom_border 5
> }
>
> create_land
> {
>   terrain_type GRASS
>   land_percent 1
>   border_fuzziness 10
>   other_zone_avoidance_distance 7
>   land_id 24
>   left_border 5
>   right_border 5
>   top_border 5
>   bottom_border 5
> }
>
> <TERRAIN_GENERATION>
>
> create_terrain GRASS
> {
> base_terrain SHALLOW
> number_of_clumps 80
> land_percent 30
> spacing_to_other_terrain_types 3
> }
>
> create_terrain WATER
> {
> base_terrain SHALLOW
> number_of_clumps 100
> spacing_to_other_terrain_types 1
> land_percent 20
> }
>
> create_terrain FOREST
> {
>   base_terrain GRASS
>   spacing_to_other_terrain_types 3
>   land_percent 4
>   number_of_clumps 15
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> ```

**Vitruvius:** `land_id` inside `create_player_lands` is the cause. A land with an id no longer counts as the land of a player, so what is placed with `set_place_for_every_player` is not placed, the Town Centers too. Give ids only to lands made with `create_land`.

The piece mended:

```rms
create_player_lands
{
terrain_type GRASS
land_percent 14
base_size 14
border_fuzziness 15
set_zone_by_team
other_zone_avoidance_distance 6
}
```

Everything else may stay as it is. Generate the map and see.

---

### 995

> **They ask:** Short answer: which line, and what should it be?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain WOODIES
> {
> base_terrain DLC_DIRT4
> number_of_tiles 40
> number_of_clumps 1
> spacing_to_other_terrain_types 0
> set_avoid_player_start_areas
> }
>
> create_terrain WOODIES
> {
> base_terrain DLC_CRACKED
> number_of_tiles 40
> number_of_clumps 1
> spacing_to_other_terrain_types 0
> set_avoid_player_start_areas
> }
>
> create_terrain WOODIES
> {
> base_terrain ROAD
> number_of_tiles 40
> number_of_clumps 1
> spacing_to_other_terrain_types 0
> set_avoid_player_start_areas
> }
>
> create_terrain LAYER_B
> {
> base_terrain DLC_ROCK
> land_percent 100
> number_of_clumps 1000
> }
>
> create_terrain LAYER_B
> {
> base_terrain DLC_ROCK
> land_percent 100
> number_of_clumps 1000
> }
>
> create_terrain LAYER_B
> {
> base_terrain DLC_ROCK
> land_percent 100
> number_of_clumps 1000
> }
>
> create_terrain LAYER_B
> {
> base_terrain DLC_ROCK
> land_percent 100
> number_of_clumps
> }
>
> create_terrain LAYER_B
> {
> base_terrain ROAD
> land_percent 100
> number_of_clumps 1000
> }
> ```

**Vitruvius:** Wrong:

```rms
number_of_clumps
```

Right:

```rms
number_of_clumps 1000
```

The value after `number_of_clumps` is missing. A word that waits for a number may not stand alone. The number itself is lost, so 1000 is my choice and not my knowledge.

---

### 996

> **They ask:** There are several mistakes in here. Find them all.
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
> }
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
>
>       create_terrain SNOW_LIGHT
>       {
>         base_terrain BASE_TERRAIN
>         land_percent 600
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
>   endif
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
>   create_terrain BASE_TERRAIN { base_terrain BASE_FOREST_VARIATION_A land_perrcent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
>   create_terrain BASE_TERRAIN { base_terrain BASE_FOREST_VARIATION_B land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** After `create_terrain SNOW_LIGHT` stands a second `}` that closes nothing. Take it out.

```rms
create_terrain SNOW_LIGHT
{
  base_terrain BASE_TERRAIN
  land_percent 4
  number_of_clumps 24
  set_scale_by_groups
  terrain_mask 1
}
```

**2.** `create_terrain SNOW_LIGHT` has no closing `}`. That one sign keeps the commands apart.

```rms
create_terrain SNOW_LIGHT
{
  base_terrain BASE_TERRAIN
  land_percent 10
  number_of_clumps 32
  set_scale_by_groups
  terrain_mask 1
}
```

**3.** A percentage cannot pass 100, and here it does. I took the zeros away, which leaves 6. If you meant another share, write that.

```rms
create_terrain SNOW_LIGHT
{
  base_terrain BASE_TERRAIN
  land_percent 6
  number_of_clumps 24
  set_scale_by_groups
  terrain_mask 1
}
```

**4.** `land_perrcent` is no command; the name is `land_percent`. The game says nothing about it: it passes over the word, and the setting is lost.

```rms
create_terrain BASE_TERRAIN { base_terrain BASE_FOREST_VARIATION_A land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
```

Nothing else here troubles me. Try it in the game. I take for granted that `BASE_TERRAIN`, `BASE_FOREST_VARIATION_A`, `BASE_FOREST`, `BASE_FOREST_VARIATION_B` are defined in a part you did not send.

---

### 997

> **They ask:** I want 1 to 3 of these by lot, and it does not work.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object GOLD
> {
> number_of_objects 3
> number_of_groups 2
> group_placement_radius 2
> set_tight_grouping
> set_gaia_object_only
> min_distance_to_players 40
> set_scaling_to_map_size
> temp_min_distance_group_placement 20
> min_distance_group_placement 9
> }
>
> create_object STONE
> {
> number_of_objects 3
> number_of_groups 1
> group_placement_radius 2
> set_tight_grouping
> set_gaia_object_only
> min_distance_to_players 40
> set_scaling_to_map_size
> temp_min_distance_group_placement 20
> min_distance_group_placement 9
> }
>
> create_object JAGUAR
> {
> number_of_objects rnd(1, 3)
> number_of_groups 3
> set_scaling_to_player_number
> set_gaia_object_only
> temp_min_distance_group_placement 15
> min_distance_to_players 35
> }
>
> create_object RELIC
> {
> number_of_objects 5
> min_distance_to_players 20
> set_gaia_object_only
> temp_min_distance_group_placement 40
> terrain_to_place_on SHALLOW
> }
> ```

**Vitruvius:** The game splits the script at every space, so `rnd(1, 3)` falls in two. Write it in one piece: `rnd(1,3)`.

The piece mended:

```rms
create_object JAGUAR
{
number_of_objects rnd(1,3)
number_of_groups 3
set_scaling_to_player_number
set_gaia_object_only
temp_min_distance_group_placement 15
min_distance_to_players 35
}
```

The rest is in order.

---

### 998

> **They ask:** The ground is not as I ordered it.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DLC_ROCK
> {
>   base_terrain                   DESERT
>   land_percent      100
>   number_of_clumps               1000
>   spacing_to_other_terrain_types 2
> }
>
> create_terrain DLC_ROCK
> {
>   base_terrain                   DESERT
>   land_percent      100
>   number_of_clumps               1000
>   spacing_to_other_terrain_types 2
> }
>
> create_terrain DLC_ROCK
> {
>   base_terrain                   DESERT
>   land_percent      100
>   number_of_clumps               1000
>   spacing_to_other_terrain_types 2
> }
>
> create_terrain DLC_SAVANNAH
> {
>   base_terrain                   DESERT
>   land_percent      100
>   number_of_clumps               1000
>   terrain_mask 1
> }
>
> create_terrain DLC_SAVANNAH
> {
>   base_terrain                   DESERT
>   land_percent      100
>   number_of_clumps               1000
>   terrain_mask 1
> }
>
> create_terrain DLC_SAVANNAH
> {
>   base_terrain                   DESERT
>   land_percent      100
>   number_of_clumps               1000
>   terrain_mask 1
> }
>
> create_terrain DLC_SAVANAH
> {
>   base_terrain                   DESERT
>   land_percent      100
>   number_of_clumps               1000
>   terrain_mask 1
> }
>
> create_terrain DESERT
> {
>   base_terrain                   DLC_ROCK
>   land_percent      100
>   number_of_clumps               1000
> }
>
> create_terrain DESERT
> {
>   base_terrain                   DLC_ROCK
>   land_percent      100
>   number_of_clumps               1000
> }
>
> create_terrain DESERT
> {
>   base_terrain                   DLC_ROCK
>   land_percent      100
>   number_of_clumps               1000
> }
>
> create_terrain DESERT
> {
>   base_terrain                   DLC_ROCK
>   land_percent      100
>   number_of_clumps               1000
> }
>
> create_terrain DLC_DIRT4
> {
>   base_terrain                   DLC_SAVANNAH
>   land_percent      14
>   number_of_clumps               48
>   set_scale_by_groups
> }
> ```

**Vitruvius:** There is no `DLC_SAVANAH`. The name is `DLC_SAVANNAH`. The game does not complain of a name it does not know, so you only see it on the map.

The piece mended:

```rms
create_terrain DLC_SAVANNAH
{
  base_terrain                   DESERT
  land_percent      100
  number_of_clumps               1000
  terrain_mask 1
}
```

The rest of the piece is sound. The game has the last word.

---

### 999

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <ELEVATION_GENERATION>
>
> <TERRAIN_GENERATION>
> create_terrain PATCH1
> {
>   number_of_objects 5
>   base_terrain WOODS
>   land_percent 100
>   number_of_clumps 100
>   spacing_to_other_terrain_types 5
> }
> create_terrain WATER
> {
>   base_terrain                   PATCH1
>   spacing_to_other_terrain_types 3
> if TINY_MAP
>   number_of_tiles  800
> else if SMALL_MAP
>   number_of_tiles  1200
> elseif MEDIUM_MAP
>   number_of_tiles  1600
> elseif LARGE_MAP
>   number_of_tiles  2400
> elseif HUGE_MAP
>   number_of_tiles  3200
> else
>   number_of_tiles  3200
> endif
>
> if TINY_MAP
>   number_of_clumps 6
> elseif SMALL_MAP
>   number_of_clumps 9
> elseif MEDIUM_MAP
>   number_of_clumps 12
> elseif LARGE_MAP
>   number_of_clumps 16
> elseif HUGE_MAP
>   number_of_clumps 22
> else
>   number_of_clumps 22
> endif
>
>   clumping_factor 100
>   set_avoid_player_start_areas
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** In `create_terrain PATCH1` stands `number_of_objects 5`, a word for `create_object`. `create_terrain` does not know it.

```rms
create_terrain PATCH1
{
  base_terrain WOODS
  land_percent 100
  number_of_clumps 100
  spacing_to_other_terrain_types 5
}
```

**2.** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

```rms
create_terrain WATER
{
  base_terrain                   PATCH1
  spacing_to_other_terrain_types 3
if TINY_MAP
  number_of_tiles  800
elseif SMALL_MAP
  number_of_tiles  1200
elseif MEDIUM_MAP
  number_of_tiles  1600
elseif LARGE_MAP
  number_of_tiles  2400
elseif HUGE_MAP
  number_of_tiles  3200
else
  number_of_tiles  3200
endif

if TINY_MAP
  number_of_clumps 6
elseif SMALL_MAP
  number_of_clumps 9
elseif MEDIUM_MAP
  number_of_clumps 12
elseif LARGE_MAP
  number_of_clumps 16
elseif HUGE_MAP
  number_of_clumps 22
else
  number_of_clumps 22
endif

  clumping_factor 100
  set_avoid_player_start_areas
}
```

The rest of the piece is sound. The game has the last word. I take for granted that `PATCH1`, `WOODS` are defined in a part you did not send.

---

### 1000

> **They ask:** It works on some settings and not on others.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain MED_WATER
> {
> base_terrain WATER
> number_of_clumps               20
> spacing_to_other_terrain_types 2
> land_percent 15
> }
>
> create_terrain DEEP_WATER
> {
> base_terrain MED_WATER
> number_of_clumps               10
> spacing_to_other_terrain_types 2
> land_percent 5
> }
> if TROPICAL_MAP
> create_terrain JUNGLE
> {
>   base_terrain                   GRASS
>   spacing_to_other_terrain_types 5
>   land_percent                   9
>   number_of_clumps               15
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain JUNGLE
> {
>   base_terrain                   GRASS
>   spacing_to_other_terrain_types 5
>   land_percent                   3
>   number_of_clumps               1
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> else
> create_terrain FOREST
> {
>   base_terrain                   GRASS
>   spacing_to_other_terrain_types 5
>   land_percent                   9
>   number_of_clumps               15
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain FOREST
> {
>   base_terrain                   GRASS
>   spacing_to_other_terrain_types 5
>   land_percent                   3
>   number_of_clumps               1
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> /* SECONDARY FOREST */
>
> create_terrain JUNGLE
> {
>   base_terrain                   GRASS
>   spacing_to_other_terrain_types 3
>   land_percent                   1
>   number_of_clumps               3
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> /* SECONDARY PATCH */
>
> create_terrain DIRT
> {
>   base_terrain                   GRASS
>   number_of_clumps               24
>   spacing_to_other_terrain_types 0
>   land_percent                   2
>   set_scale_by_size
> }
> ```

**Vitruvius:** `if TROPICAL_MAP` is opened and never closed: `endif` is missing. Without it the condition goes on, and where it is false the game skips far more than you meant.

Mended:

```rms
if TROPICAL_MAP
create_terrain JUNGLE
{
  base_terrain                   GRASS
  spacing_to_other_terrain_types 5
  land_percent                   9
  number_of_clumps               15
  set_avoid_player_start_areas
  set_scale_by_groups
}
create_terrain JUNGLE
{
  base_terrain                   GRASS
  spacing_to_other_terrain_types 5
  land_percent                   3
  number_of_clumps               1
  set_avoid_player_start_areas
  set_scale_by_groups
}
else
create_terrain FOREST
{
  base_terrain                   GRASS
  spacing_to_other_terrain_types 5
  land_percent                   9
  number_of_clumps               15
  set_avoid_player_start_areas
  set_scale_by_groups
}
create_terrain FOREST
{
  base_terrain                   GRASS
  spacing_to_other_terrain_types 5
  land_percent                   3
  number_of_clumps               1
  set_avoid_player_start_areas
  set_scale_by_groups
}
endif
```

I found nothing else wrong in what you sent.

---

[Back to the list](README.md)
