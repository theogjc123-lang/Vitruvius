# Bug and cure: real maps, broken and mended, page 35 of 35

### 995

> **They ask:** Short answer: which line, and what should it be?
>
> ```rms
> <PLAYER_SETUP>
>   #include_drs includes/preliminaries.inc
>   #include_drs includes/gaia_civilisation.inc
>
>   #define WATER_POND
>   #include_drs includes/water_preset.inc
>   water_definition WATER_PRESET
>
>   random_placement
>   ai_info_map_type ARABIA 0 0
>
>   effect_amount GAIA_SET_ATTRIBUTE ROCK_A ATTR_OCCLUSION_MODE 2
>   effect_amount GAIA_SET_ATTRIBUTE ROCK_B ATTR_OCCLUSION_MODE 2
>
>   if CONFINED_SETUP
>     #const CONFINED_INCREASE 1.2
>   else
>     const CONFINED_INCREASE 1
>   endif
>
> <LAND_GENERATION>
>   base_terrain BARRIER_TERRAIN
>
>   create_land
>   {
>     terrain_type BARRIER_TERRAIN
>     number_of_tiles 1024
>     base_size 12
>     set_circular_base
>     land_conformity 50
>     land_position 50 50
>     land_id 420
>   }
>
>   create_player_lands
>   {
>     terrain_type SPAWN_TERRAIN
>     number_of_tiles 0
>     base_size 0
>
>     if MAPSIZE_MINI
>       circle_radius 33 0
>     elseif MAPSIZE_TINY
>       circle_radius 30 0
>     elseif MAPSIZE_SMALL
>       circle_radius 34 1
>     elseif MAPSIZE_MEDIUM
>       circle_radius 35 2
>     elseif MAPSIZE_NORMAL
>       circle_radius 36 3
>     elseif MAPSIZE_LARGE
>       circle_radius 37 4
>     elseif MAPSIZE_HUGE
>       circle_radius 38 5
>     elseif MAPSIZE_GIANT
>       circle_radius 39 6
>     elseif MAPSIZE_MASSIVE
>       circle_radius 39 6
>     elseif MAPSIZE_ENORMOUS
>       circle_radius 39 6
>     elseif MAPSIZE_COLOSSAL
>       circle_radius 39 6
>     elseif MAPSIZE_INCREDIBLE
>       circle_radius 39 6
>     elseif MAPSIZE_MONSTROUS
>       circle_radius 39 6
>     elseif MAPSIZE_LUDICROUS
>       circle_radius 39 6
>     endif
>   }
> ```

**Vitruvius:** Wrong:

```rms
const CONFINED_INCREASE 1
```

Right:

```rms
#const CONFINED_INCREASE 1
```

The `#` is missing. Without it `const` is no word of this language, and the name gets no number.

---

### 996

> **They ask:** There are several mistakes in here. Find them all.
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
>     land_percent 1000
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

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** The `#` is missing. Without it `const` is no word of this language, and the name gets no number.

```rms
#const FOREST_ELEVATION_CLUMPS 64
```

**2.** `land_percent 1000` is more than the whole map. The value goes from 0 to 100. I suppose a zero slipped in, and wrote 100; look whether that is what you wanted.

```rms
create_terrain CIRCLE_TERRAIN
{
  base_terrain CIRCLE_TERRAIN_EDGE
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
  spacing_to_other_terrain_types 2
}
```

Everything else may stay as it is. Generate the map and see. I take for granted that `CIRCLE_TERRAIN`, `CIRCLE_TERRAIN_EDGE`, `SPAWN_TERRAIN` are defined in a part you did not send.

---

### 997

> **They ask:** check this please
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
>  percent_chance 33
>   land_percent                     52
>  percent_chance 33
>   land_percent                     60
>  percent_chance 33
>   land_percent                     65
> end_random
> base_size                          12
> start random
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
> /* ****************************************************** */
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

**Vitruvius:** `start random` must be one word: `start_random`. Cut in two, no lot begins here.

So it should stand:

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

I found nothing else wrong in what you sent.

---

### 998

> **They ask:** Do capitals matter in a map script?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain LAYER_A
> {
>   base_terrain                   GRASS
>   land_percent                   100
>   number_of_clumps               100
> }
>
> create_terrain LAYER_A
> {
>   base_terrain                   GRASS
>   land_percent                   100
>   number_of_clumps               100
> }
>
> create_terrain LAYER_A
> {
>   Base_Terrain                   GRASS
>   land_percent                   100
>   number_of_clumps               100
> }
>
> create_terrain LAYER_A
> {
>   base_terrain                   GRASS
>   land_percent                   100
>   number_of_clumps               100
> }
>
> create_terrain LAYER_C
> {
>   base_terrain                   DIRT
>   land_percent                   100
>   number_of_clumps               100
> }
>
> create_terrain LAYER_C
> {
>   base_terrain                   DIRT
>   land_percent                   100
>   number_of_clumps               100
> }
> ```

**Vitruvius:** `Base_Terrain` has capitals, and this language tells large letters from small ones. Commands are written small: `base_terrain`.

Put this in its place:

```rms
create_terrain LAYER_A
{
  base_terrain                   GRASS
  land_percent                   100
  number_of_clumps               100
}
```

The rest is in order.

---

### 999

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain JUNGLE
> {
>   base_terrain                   GRASS3
>   spacing_to_other_terrain_types 5
>   land_percent                   120
>   number_of_clumps               15
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> /* PRIMARY PATCH */
>
> create_terrain SHALLOW
> {
>   base_terrain                   WATER
>   number_of_clumps               8
>   spacing_to_other_terrain_types 0
>   land_percent                   8
>   set_scale_by_size
> }
> }
>
> create_terrain WATER
> {
>   base_terrain                   GRASS3
>   spacing_to_other_terrain_types 5
>   land_percent                   1
>   number_of_clumps               5
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> /* PRIMARY PATCH
>
> create_terrain DIRT3
> {
>   base_terrain                   GRASS3
>   number_of_clumps               8
>   spacing_to_other_terrain_types 0
>   land_percent                   6
>   set_scale_by_size
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** A percentage cannot pass 100, and here it does. I took the zeros away, which leaves 12. If you meant another share, write that.

```rms
create_terrain JUNGLE
{
  base_terrain                   GRASS3
  spacing_to_other_terrain_types 5
  land_percent                   12
  number_of_clumps               15
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

**2.** Count the braces at `create_terrain SHALLOW`: one is opened and two are closed.

```rms
create_terrain SHALLOW
{
  base_terrain                   WATER
  number_of_clumps               8
  spacing_to_other_terrain_types 0
  land_percent                   8
  set_scale_by_size
}
```

**3.** This remark is never closed. To the game everything after `/*` is remark until its own `*/` comes, so the script after it is not read.

```rms
/* PRIMARY PATCH */
```

I have read it, not played it: generate it once and look.

---

### 1000

> **They ask:** Please find the mistake.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object STUMP_TEMP {
>   number_of_objects 40
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 8
>   max_distance_to_players 25
>   temp_min_distance_group_placement 1
>   terrain_to_place_on LEAVES
> }
> create_object STUMP_TEMP {
>   number_of_objects 10
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 25
>   max_distance_to_players 8
>   temp_min_distance_group_placement 1
>   layer_to_place_on LEAVES
> }
>
> create_object SCOUT {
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
>     max_distance_to_players 11
>     set_circular_placement
>     min_distance_group_placement 2
>     find_closest_to_map_center
>   }
> endif
> ```

**Vitruvius:** In `create_object STUMP_TEMP` the least distance, 25, is greater than the greatest, 8. The game finds no such place and lays nothing, without a word.

So it should stand:

```rms
create_object STUMP_TEMP {
  number_of_objects 10
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 8
  max_distance_to_players 25
  temp_min_distance_group_placement 1
  layer_to_place_on LEAVES
}
```

Nothing else here troubles me. Try it in the game. I take for granted that `STUMP_TEMP` is defined in a part you did not send.

---

[Back to the list](README.md)
