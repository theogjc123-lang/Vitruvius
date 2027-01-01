# Bug and cure: real maps, broken and mended, page 33 of 34

### 946

> **They ask:** Since my last change everyone starts with nothing.
>
> ```rms
> <LAND_GENERATION>
> base_terrain WATER
>
> #define FROZEN_MAP
> create_player_lands
> {
>   land_id 6
> terrain_type ICE
> land_percent 100
> base_size 18
> border_fuzziness 15
> set_zone_by_team
> other_zone_avoidance_distance 6
> }
>
> create_land
> {
>   terrain_type SNOW
>   land_percent 1
>   border_fuzziness 10
>   other_zone_avoidance_distance 7
>   land_id 20
>   left_border 30
>   right_border 30
>   top_border 30
>   bottom_border 30
> }
>
> create_land
> {
>   terrain_type SNOW
>   land_percent 1
>   border_fuzziness 10
>   other_zone_avoidance_distance 7
>   land_id 23
>   left_border 30
>   right_border 30
>   top_border 30
>   bottom_border 30
> }
>
> create_land
> {
>   terrain_type SNOW
>   land_percent 1
>   border_fuzziness 10
>   other_zone_avoidance_distance 7
>   land_id 24
>   left_border 30
>   right_border 30
>   top_border 30
>   bottom_border 30
> }
> ```

**Vitruvius:** You gave the lands of the players a `land_id`. That cuts the tie between land and player, and `set_place_for_every_player` finds nobody. Take the line out.

Here it is as it should be:

```rms
create_player_lands
{
terrain_type ICE
land_percent 100
base_size 18
border_fuzziness 15
set_zone_by_team
other_zone_avoidance_distance 6
}
```

The rest of the piece is sound. The game has the last word.

---

### 947

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object BOAR
> {
>   number_of_objects          1
>   set_place_for_every_player
>   min_distance_to_players    16
>   max_distance_to_players    22
> }
>
> create_object WOLF
> {
>   number_of_objects          2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    40
>   max_distance_to_players    30
> }
>
> /* create_object RABID_WOLF
> {
>   number_of_objects          2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    40
>   max_distance_to_players    50
> } */
>
> /* *****RESOURCES BY MAP***** */
>
> if LARGE_MAP
> create_object FORAGE
> {
>   number_of_groups           1
>   number_of_objects          5
>   group_placement_radius     3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players       40
>   max_distance_to_players       120
>   min_distance_group_placement  9
> }
> endif
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `set_gaia_object_only` is missing. No player can own BOAR, so `set_place_for_every_player` needs it beside it, or nothing is placed.

```rms
create_object BOAR
{
  number_of_objects          1
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    16
  max_distance_to_players    22
}
```

**2.** `WOLF` must lie at least 40 tiles from the players and at most 30. No tile does both, so none is placed. The two numbers have changed places.

```rms
create_object WOLF
{
  number_of_objects          2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    30
  max_distance_to_players    40
}
```

The rest of the piece is sound. The game has the last word.

---

### 948

> **They ask:** Is my comment style correct?
>
> > *[Map of 3,334 characters, whole in the lesson itself.]*

**Vitruvius:** That is a remark as C or XS writes it. Here only `/* ... */` is one, with spaces inside the marks.

Mended:

```rms
/* PRIMARY PATCH */
```

I have read it, not played it: generate it once and look.

---

### 949

> **They ask:** Short answer: which line, and what should it be?
>
> ```rms
> <LAND_GENERATION>
> base_terrain GRASS
> create_player_lands
> {
>   terrain_type GRASS
>   land_percent 10
>   base_size 12
>   top_border 5
>   bottom_border 5
>   right_border 5
>   left_border 5
>   border_fuzziness 20
>   clumping_factor 20
> }
> create_land
> {
>   terrain_type SHLLOW
>   land_percent 100
>   top_border 22
>   bottom_border 22
>   right_border 22
>   left_border 22
> }
>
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
> create_terrain JUNGLE
> {
>   base_terrain GRASS
>   land_percent 13
>   number_of_clumps 24
>   set_scale_by_groups
>   set_avoid_player_start_areas
>   spacing_to_other_terrain_types 3
> }
> create_terrain WATER
> {
>   base_terrain SHALLOW
>   land_percent 6
>   number_of_clumps 14
>   set_scale_by_groups
> }
> ```

**Vitruvius:** Wrong:

```rms
terrain_type SHLLOW
```

Right:

```rms
terrain_type SHALLOW
```

There is no `SHLLOW`. The name is `SHALLOW`. The game does not complain of a name it does not know, so you only see it on the map.

---

### 950

> **They ask:** Since my last edit the map is a mess after one point.
>
> ```rms
> <LAND_GENERATION>
> create_land
> {
>   terrain_type  GRASS
>   land_percent                     1
>   base_size                        1
>   left_border                      80
>   right_border                     0
>   top_border                       0
>   bottom_border                    0
>   border_fuzziness                 15
>   clumping_factor                  15
>   other_zone_avoidance_distance    9
>   land_id                          330
> }
>
> create_land
> {
>   terrain_type  GRASS
>   land_percent                     1
>   base_size                        1
>   left_border                      80
>   right_border                     0
>   top_border                       0
>   bottom_border                    0
>   border_fuzziness                 15
>   clumping_factor                  15
>   other_zone_avoidance_distance    9
>   land_id                          331
> }
>
> create_land
> {
>   terrain_type  GRASS
>   land_percent                     1
>   base_size                        1
>   left_border                      80
>   right_border                     0
>   top_border                       0
>   bottom_border                    0
>   border_fuzziness                 15
>   clumping_factor                  15
>   other_zone_avoidance_distance    9
>   land_id                          331
> ```

**Vitruvius:** A `}` has been lost at the end of `create_land`. Every `{` needs its partner, and here the next command begins while the block is still open.

Put this in its place:

```rms
create_land
{
  terrain_type  GRASS
  land_percent                     1
  base_size                        1
  left_border                      80
  right_border                     0
  top_border                       0
  bottom_border                    0
  border_fuzziness                 15
  clumping_factor                  15
  other_zone_avoidance_distance    9
  land_id                          331
}
```

I have read it, not played it: generate it once and look.

---

### 951

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain SPECIALJUNGLELEAVES
> {
> base_terrain DIRT
> land_percent 100
> number_of_clumps 1000
> }
>
> create_terrain SPECIALJUNGLELEAVES
> {
> base_terrain DIRT
> land_percent 100
> number_of_clumps 1000
> }
>
> create_terrain SPECIALJUNGLELEAVES
> {
> base_terrain DIRT
> land_percent 100
> number_of_clumps 1000
> }
>
> create_terrain SPECIALJUNGLELEAVES
> {
> base_terrain DIRT
> land_percent 100
>   number_of_tiles 400
> number_of_clumps 1000
> }
>
> create_terrain SPECIALJUNGLELEAVES
> {
> base_terrain DIRT
> land_percent 100
> number_of_clumps 1000
> }
>
> create_terrain SPECIALJUNGLELEAVES
> {
> base_terrain DIRT
> land_percent 100
> number_of_clumps 1000
> }
>
> /*7 */
>
> create_terrain DIRT
> {
>   terrain_to_place_on GRASS
> base_terrain DESERT
> land_percent 100
> number_of_clumps 1
> }
>
> create_terrain DLC_RAINFOREST
> {
> base_terrain DIRT
>
> if PACIFICEXTRASPACE
> number_of_tiles 200
> number_of_clumps 18
> else
> number_of_tiles 80
> number_of_clumps 9
> endif
>
> spacing_to_other_terrain_types 4
> set_avoid_player_start_areas
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `land_percent` and `number_of_tiles` exclude each other, and `create_terrain SPECIALJUNGLELEAVES` has both. Keep one. I kept the percentage, for that grows with the size of the map.

```rms
create_terrain SPECIALJUNGLELEAVES
{
base_terrain DIRT
land_percent 100
number_of_clumps 1000
}
```

**2.** Between `/*` and the first word a space is missing. Without it this is no remark to the game.

```rms
/* 7 */
```

**3.** `terrain_to_place_on GRASS` has no meaning inside `create_terrain`. It belongs in `create_object`. Here the game passes over it, so I took it out.

```rms
create_terrain DIRT
{
base_terrain DESERT
land_percent 100
number_of_clumps 1
}
```

I found nothing else wrong in what you sent. I take for granted that `SPECIALJUNGLELEAVES` is defined in a part you did not send.

---

### 952

> **They ask:** The random part of my map is not random.
>
> > *[Map of 3,166 characters, whole in the lesson itself.]*

**Vitruvius:** `start random` must be one word: `start_random`. Cut in two, no lot begins here.

Mended:

```rms
start_random
```

Everything else may stay as it is. Generate the map and see.

---

### 953

> **They ask:** Please check this before I share the map.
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

**Vitruvius:** This piece is sound: every one of the 3 blocks is closed, and every command is spelled rightly and stands where it belongs. So I change nothing. I will not invent a fault to please you.

---

### 954

> **They ask:** My random part has swallowed what comes after it.
>
> ```rms
> <PLAYER_SETUP>
>
> random_placement
> ai_info_map_type CUSTOM 0 0 0
> behavior_version 1
>
> /* =================================================================================================== */
> <LAND_GENERATION>
>
> base_terrain WET_SAND
>
> create_player_lands {
>   terrain_type DLC_ROCK
>   land_percent 100
>   base_size 12
>   start_random
>     percent_chance 50  left_border 14  right_border 14
>     percent_chance 50  top_border 14  bottom_border 14
>   circle_radius 30 3
>   other_zone_avoidance_distance 3
>
> }
>
> create_land {
>   terrain_type DLC_ROCK
>   land_percent 100
>   base_size 5
>   land_position 50 50
>   left_border 30  right_border 30  top_border 30  bottom_border 30
>   other_zone_avoidance_distance 3
>   land_id 1
> }
> ```

**Vitruvius:** The `end_random` that belongs to `start_random` is gone. Each `start_random` needs one after its last chance.

So it should stand:

```rms
create_player_lands {
  terrain_type DLC_ROCK
  land_percent 100
  base_size 12
  start_random
    percent_chance 50  left_border 14  right_border 14
    percent_chance 50  top_border 14  bottom_border 14
  end_random
  circle_radius 30 3
  other_zone_avoidance_distance 3

}
```

Everything else may stay as it is. Generate the map and see. I take for granted that `WET_SAND` is defined in a part you did not send.

---

### 955

> **They ask:** Just show me the faulty line and its cure.
>
> ```rms
> <TERRAIN_GENERATION>
>    create_terrain LAYER_C
> {
>   base_terrain                   LAYER_A
>   number_of_clumps               24
>   spacing_to_other_terrain_types 0
>   land_percent                   rnd(2,6)
>   set_scale_by_size
> terrain_mask 1
> }
>
> #include_drs F_ColorCorrection.inc
>
> #define WMASK_VODA
> #include_drs F_WaterMasking.inc
>
> <OBJECTS_GENERATION>
> create_object STONE
> {
>   number_of_objects 2048
>   terrain_to_place_on LEAVES
> }
>
> create_object STONE
> {
>   number_of_objects 2048
>   terrain_to_place_on LEAVES
> }
>
> create_object STONE
> {
>   number_of_objects 2048
>   terrain_to_place_on LEAVES
> }
>
> create_object STONE
> {
>   number_of_objects 2048
>   terrain_to_place_on LEAVES
> }
>
> create_object STONE
> {
>   number_of_objects 2048
>   terrain_to_place_on LEAVES
> }
>
> create_object STONE
> {
>   number_of_objects 2048
>   terrain_to_place_on LEAVES
> }
>
> create_object STONE
> {
>   number_of_objects 2048
>   terrain_to_place_on LEAVES
> }
>
> create_object STONE
> {
>   number_of_objects 2048
>   terrain_to_place_on LEAVES
> }
>
> #define GNR_NORMALTC
> #define GNR_STARTVILLS
> #define GNR_CLASSICSCOUT
>
> #define GNR_REGICIDE_SPECIALTOWER /* only tower + king */
>
> #define GNR_RESCLOSE
>
> #define GNR_GIVEHERD_A
> #define GNR_GIVEHERD_B
>
> #define GNR_HERD4CLASSIC_A
> #define GNR_HERD22CLASSIC_B
>
> #define EMP_W_GIVEKERSUB
>
> #define GNR_GIVEHUNT
> #define GNR_HUNT4MODERN
>
> #define GNR_GIVELURES
> #define GNR_CLASSICLURES_THREE
>
> #define GNR_STARTINGGOLD
> #define GNR_STARTGOLD7M
>
> #define GNR_STARTGS_3WBLOCK
>
> #define GNR_GIVERELICS
> #define GNR_RELICMODERN_MEDIUM
>
> #define GNR_HOMESTRAGGLE
> #define GNR_ABIRDS_ONLY
>
> #include_drs GeneratingObjects.inc
>
> /* DISTANT GOLD */
>
> create_object GOLD
> {
>   number_of_groups 180
>   number_of_objects 4
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   temp_min_distance_group_placement 30
>   max_distance_to_other_zones 3
>   min_distance_to_players 20
> terrain_to_place_on DLC_JUNGLEGRASS
> }
>
> if PH_TROPICALSOUTH
>
> create_object DLC_ROCKJUNGLE
> {
>   number_of_objects rnd(998, 1001)
>      set_scaling_to_map_size
>      temp_min_distance_group_placement 80
>      set_gaia_object_only
> terrain_to_place_on LAYER_A
> }
>
> else
> endif
>
> <CONNECTION_GENERATION>
> create_connect_all_lands
> {
>   replace_terrain BEACH ICE
>   terrain_cost    BEACH 1
>   terrain_size    BEACH 0       500
> }
> ```

**Vitruvius:** Wrong:

```rms
number_of_objects rnd(998, 1001)
```

Right:

```rms
number_of_objects rnd(998,1001)
```

The game splits the script at every space, so `rnd(998, 1001)` falls in two. Write it in one piece: `rnd(998,1001)`.

---

### 956

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain LAYER_B
> {
> base_terrain SNOW
> number_of_clumps 9999
> land_percent 100
> set_scale_by_size
> }
> create_terrain LAYER_B
> {
> base_terrain SNOW
> number_of_clumps 9999
> land_percent 100
> set_scale_by_size
> }
> create_terrain LAYER_B
> {
> base_terrain SNOW
> number_of_clumps 9999
> land_percent 100
> set_scale_by_size
> }
> create_terrain LAYER_B
> {
> base_terrain SNOW
> number_of_clumps 9999
> land_percent 100
> set_scale_by_size
> }
> create_terrain LAYER_B
> {
> base_terrain SNOW
> number_of_clumps 9999
> land_percent 100
> set_scale_by_size
> }
> create_terrain LAYER_B
> {
> base_terrain SNOW
> number_of_clumps 9999
> land_percent 100
> set_scale_by_size
> }
>
> create_terrain LAYER_B
> {
> base_terrain DESERT
> number_of_clumps 9999
> land_percent 100
> set_scale_by_size
> }
> create_terrain LAYER_B
> {
> base_terrain DESERT
> number_of_clumps 9999
> land_percent 100
> set_scale_by_size
> }
> create_terrain LAYER_B
> {
> base_terrain DESERT
> number_of_clumps 9999
> land_percent 100
> set_scale_by_size
> }
> }
> create_terrain LAYER_B
> {
> base_terrain DESERT
> number_of_clumps 9999
> land_percent 100
> set_scale_by_size
> }
> create_terrain LAYER_B
> {
>   number_of_objects 5
> base_terrain DESERT
> number_of_clumps 9999
> land_percent 100
> set_scale_by_size
> }
>
> create_terrain LAYER_B
> {
> base_terrain DIRT
> number_of_clumps 9999
> land_percent 100
> set_scale_by_size
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** After `create_terrain LAYER_B` stands a second `}` that closes nothing. Take it out.

```rms
create_terrain LAYER_B
{
base_terrain DESERT
number_of_clumps 9999
land_percent 100
set_scale_by_size
}
```

**2.** `number_of_objects 5` has no meaning inside `create_terrain`. It belongs in `create_object`. Here the game passes over it, so I took it out.

```rms
create_terrain LAYER_B
{
base_terrain DESERT
number_of_clumps 9999
land_percent 100
set_scale_by_size
}
```

The rest is in order.

---

### 957

> **They ask:** My STONE never appears, and the block looks right to me.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object STONE
> {
>      number_of_objects 4
>      number_of_groups 2
>      group_placement_radius 3
>      set_tight_grouping
>      set_gaia_object_only
>      set_place_for_every_player
>      min_distance_to_players 16
>      max_distance_to_players 10
>      min_distance_group_placement 5
>      max_distance_to_other_zones 7
> }
>
> create_object STONE
> {
>      number_of_objects 4
>      number_of_groups 1
>      group_placement_radius 3
>      set_tight_grouping
>      set_gaia_object_only
>      set_place_for_every_player
>      min_distance_to_players 19
>      max_distance_to_players 25
>      min_distance_group_placement 6
>      max_distance_to_other_zones 7
> }
> ```

**Vitruvius:** In `create_object STONE` the least distance, 16, is greater than the greatest, 10. The game finds no such place and lays nothing, without a word.

So it should stand:

```rms
create_object STONE
{
     number_of_objects 4
     number_of_groups 2
     group_placement_radius 3
     set_tight_grouping
     set_gaia_object_only
     set_place_for_every_player
     min_distance_to_players 10
     max_distance_to_players 16
     min_distance_group_placement 5
     max_distance_to_other_zones 7
}
```

Nothing else here troubles me. Try it in the game.

---

### 958

> **They ask:** Everything after a certain point is missing on the map, though each block looks right.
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
>   number_of_clumps 10
>   spacing_to_other_terrain_types 1
>   set_flat_terrain_only
>   terrain_mask 2
> }
> create_terrain DLC_DESERTGRAVEL {
>   base_terrain DLC_DESERTGRAVEL
>   land_percent 100
>   height_limits 0 0
>   number_of_clumps 9320
>   spacing_to_other_terrain_types 1
>   set_flat_terrain_only
> }
>
> /* forests */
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

**Vitruvius:** `create_object ROCK_PILE` has no business in the section before it. Its own heading, `<OBJECTS_GENERATION>`, has been lost.

So it should stand:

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

The rest of the piece is sound. The game has the last word. I take for granted that `EVIL_FOG`, `WET_GRAVEL`, `ROCK_PILE` are defined in a part you did not send.

---

### 959

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object HAWK
> {
>   number_of_groups 999
>   number_of_objects 1
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
> min_distance_group_placement 35
>   max_distance_to_other_zones 20
> terrain_to_place_on BLACK
> }
>
> create_object GOLD
> {
>   number_of_groups 999
>   number_of_objects 4
>   group_placement_radius 3
>   set_tight grouping
>   set_gaia_object_only
> temp_min_distance_group_placement 25
>   max_distance_to_other_zones 3
>   actor_area 66
>   actor_area_radius 3
> }
>
> create_object STONE
> {
>   number_of_groups 999
>   number_of_objects 3
>   group_placement_radius 3
>   set_tight_grouping
>   set_loose_grouping
>   set_gaia_object_only
> temp_min_distance_group_placement 25
>   max_distance_to_other_zones 3
>   actor_area 67
>   actor_area_radius 3
> }
>
> create_object RELIC
> {
>   number_of_objects 1
>   number_of_groups 150
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   temp_min_distance_group_placement 79
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `set_tight grouping` must be one word: `set_tight_grouping`. Cut in two, it is no command, and the setting is lost.

```rms
create_object GOLD
{
  number_of_groups 999
  number_of_objects 4
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
temp_min_distance_group_placement 25
  max_distance_to_other_zones 3
  actor_area 66
  actor_area_radius 3
}
```

**2.** `set_tight_grouping` and `set_loose_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_tight_grouping`, which stands first; if you want the other, change the word.

```rms
create_object STONE
{
  number_of_groups 999
  number_of_objects 3
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
temp_min_distance_group_placement 25
  max_distance_to_other_zones 3
  actor_area 67
  actor_area_radius 3
}
```

I found nothing else wrong in what you sent.

---

### 960

> **They ask:** I removed a line that looked like a title. Was that wrong?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain WATER {
>   base_layer DLC_WATER5
>   land_percent 100
>   number_of_clumps 9320
>   set_scale_by_groups
>   terrain_mask 1
> }
> create_terrain MED_WATER {
>   base_layer WATER
>   land_percent 100
>   number_of_clumps 9320
>   terrain_mask 1
>   spacing_to_other_terrain_types 1
> }
>
> create_terrain DLC_WATER5 {
>   base_terrain DLC_MANGROVESHALLOW
>   land_percent 6
>   number_of_clumps 12
>   set_scale_by_groups
>   terrain_mask 1
>   spacing_to_other_terrain_types 1
> }
> create_terrain WATER {
>   base_layer DLC_WATER5
>   land_percent 100
>   number_of_clumps 9320
>   set_scale_by_groups
>   terrain_mask 1
> }
> create_terrain MED_WATER {
>   base_layer WATER
>   land_percent 100
>   number_of_clumps 9320
>   terrain_mask 1
>   spacing_to_other_terrain_types 1
> }
> create_terrain DLC_WATER5 {
>   base_terrain DLC_MANGROVESHALLOW
>   land_percent 3
>   number_of_clumps 6
>   set_scale_by_groups
>   terrain_mask 1
>   spacing_to_other_terrain_types 1
> }
>
> /* =================================================================================================== */
> <CONNECTION_GENERATION>
>
> /* custom beaches */
> create_connect_all_lands {
>   replace_terrain BEACH DLC_GRAVELBEACH
>   terrain_size BEACH 999 0
> }
>
> /* just in case the forests clump too much */
> create_connect_all_players_land {
>   replace_terrain DLC_REEDSFOREST DLC_MANGROVESHALLOW
>   terrain_cost DLC_REEDSBEACH 9999
>   terrain_cost DLC_REEDSFOREST 9999
>   terrain_size DLC_REEDSBEACH 3 0
>   terrain_size DLC_REEDSFOREST 3 0
> }
>
> /* =================================================================================================== */
>
> create_object TOWN_CENTER {
>   set_place_for_every_player
>   max_distance_to_players 0
>   actor_area 1028
>   actor_area_radius 28
> }
> ```

**Vitruvius:** The heading `<OBJECTS_GENERATION>` is missing before `create_object TOWN_CENTER`. Each command belongs to its section, and without the heading this one stands in the section above.

Here it is as it should be:

```rms
<OBJECTS_GENERATION>

create_object TOWN_CENTER {
  set_place_for_every_player
  max_distance_to_players 0
  actor_area 1028
  actor_area_radius 28
}
```

The rest of the piece is sound. The game has the last word. I take for granted that `DLC_REEDSFOREST` is defined in a part you did not send.

---

### 961

> **They ask:** Part of my map is only there sometimes.
>
> ```rms
> <LAND_GENERATION>
> create_land
> {
>   terrain_type HILLTEX
>   land_percent 5
>   border_fuzziness 100
>   clumping_factor 15
>   zone 7
>   other_zone_avoidance_distance 15
>   base_elevation 7
> }
> create_land
> {
>   terrain_type HILLTEX
>   land_percent 5
>   border_fuzziness 100
>   clumping_factor 15
>   zone 8
>   other_zone_avoidance_distance 15
>   base_elevation 6
> }
>
> create_land
> {
>   terrain_type HILLTEX
>   land_percent 5
>   border_fuzziness 100
>   clumping_factor 15
>   zone 9
>   other_zone_avoidance_distance 15
>   base_elevation 6
> }
>
> create_land
> {
>   terrain_type HILLTEX
>   land_percent 5
>   border_fuzziness 100
>   clumping_factor 15
>   zone 10
>   other_zone_avoidance_distance 15
>   base_elevation 6
> }
> if ADDHS
> create_land
> {
>   terrain_type HILLTEX
>   land_percent 4
>   border_fuzziness 100
>   clumping_factor 15
>   zone 11
>   other_zone_avoidance_distance 15
>   base_elevation 6
> }
> create_land
> {
>   terrain_type HILLTEX
>   land_percent 5
>   border_fuzziness 100
>   clumping_factor 15
>   zone 12
>   other_zone_avoidance_distance 15
>   base_elevation 7
> }
>
> create_land
> {
>   terrain_type HILLTEX
>   land_percent 5
>   border_fuzziness 100
>   clumping_factor 15
>   zone 13
>   other_zone_avoidance_distance 15
>   base_elevation 6
> }
> endif
>
> if ADDHM
> create_land
> {
>   terrain_type HILLTEX
>   land_percent 4
>   border_fuzziness 100
>   clumping_factor 15
>   zone 14
>   other_zone_avoidance_distance 15
>   base_elevation 7
> }
> create_land
> {
>   terrain_type HILLTEX
>   land_percent 4
>   border_fuzziness 100
>   clumping_factor 15
>   zone 15
>   other_zone_avoidance_distance 15
>   base_elevation 6
> }
>
> create_land
> {
>   terrain_type HILLTEX
>   land_percent 5
>   border_fuzziness 100
>   clumping_factor 15
>   zone 16
>   other_zone_avoidance_distance 15
>   base_elevation 7
> }
> ```

**Vitruvius:** The `endif` that belongs to `if ADDHM` is gone. Each `if` needs one, however many `elseif` stand between.

Mended:

```rms
if ADDHM
create_land
{
  terrain_type HILLTEX
  land_percent 4
  border_fuzziness 100
  clumping_factor 15
  zone 14
  other_zone_avoidance_distance 15
  base_elevation 7
}
create_land
{
  terrain_type HILLTEX
  land_percent 4
  border_fuzziness 100
  clumping_factor 15
  zone 15
  other_zone_avoidance_distance 15
  base_elevation 6
}

create_land
{
  terrain_type HILLTEX
  land_percent 5
  border_fuzziness 100
  clumping_factor 15
  zone 16
  other_zone_avoidance_distance 15
  base_elevation 7
}
endif
```

Everything else may stay as it is. Generate the map and see. I take for granted that `HILLTEX` is defined in a part you did not send.

---

### 962

> **They ask:** Give me a full list of what is broken, and the cure for each.
>
> > *[Map of 3,080 characters, whole in the lesson itself.]*

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** The `*/` at the end of this remark is missing, and the remark swallows what comes after it. A later `*/` does not save you, for remarks may stand inside one another, and each needs its own end.

```rms
/* ****************************************************** */
```

**2.** The chances add up to 130. Only the first 99 count, so what stands last is drawn less often than you wrote, or never. Together they should make 100, so I lowered the first of them.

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

**3.** That is a remark as C or XS writes it. Here only `/* ... */` is one, with spaces inside the marks.

```rms
/* MAKE DOCK BUILDING POSSIBLE EVERYWHERE */
```

The rest is in order.

---

### 963

> **They ask:** The word is spelled right, I checked it, and still it does nothing.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain BASE_TERRAIN { base_terrain BASE_FOREST land_percent 100 number_of_clumps 512 terrain_mask 1 }
>   create_terrain BASE_TERRAIN { base_terrain BASE_FOREST land_percent 100 number_of_clumps 512 terrain_mask 1 }
>
>   create_terrain BASE_TERRAIN { base_terrain BASE_FOREST_VARIATION land_percent 100 number_of_clumps 512 terrain_mask 1 }
>   create_terrain BASE_TERRAIN { base_terrain BASE_FOREST_VARIATION land_percent 100 number_of_clumps 512 terrain_mask 1 }
>   create_terrain BASE_TERRAIN { base_terrain BASE_FOREST_VARIATION land_percent 100 number_of_clumps 512 terrain_mask 1 }
>   create_terrain BASE_TERRAIN { base_terrain BASE_FOREST_VARIATION land_percent 100 number_of_clumps 512 terrain_mask 1 }
>   create_terrain BASE_TERRAIN { base_terrain BASE_FOREST_VARIATION land_percent 100 Number_of_clumps 512 terrain_mask 1 }
>   create_terrain BASE_TERRAIN { base_terrain BASE_FOREST_VARIATION land_percent 100 number_of_clumps 512 terrain_mask 1 }
>   create_terrain BASE_TERRAIN { base_terrain BASE_FOREST_VARIATION land_percent 100 number_of_clumps 512 terrain_mask 1 }
>   create_terrain BASE_TERRAIN { base_terrain BASE_FOREST_VARIATION land_percent 100 number_of_clumps 512 terrain_mask 1 }
>   create_terrain BASE_TERRAIN { base_terrain BASE_FOREST_VARIATION land_percent 100 number_of_clumps 512 terrain_mask 1 }
> ```

**Vitruvius:** Commands are written in small letters only. `Number_of_clumps` is not the same word as `number_of_clumps`, so the game does not know it.

Here it is as it should be:

```rms
create_terrain BASE_TERRAIN { base_terrain BASE_FOREST_VARIATION land_percent 100 number_of_clumps 512 terrain_mask 1 }
```

The rest of the piece is sound. The game has the last word. I take for granted that `BASE_TERRAIN`, `BASE_FOREST`, `BASE_FOREST_VARIATION` are defined in a part you did not send.

---

### 964

> **They ask:** Is anything wrong here?
>
> ```rms
> <ELEVATION_GENERATION>
> create_elevation 2
> {
> enable_balanced_elevation
> base_terrain DLC_SAVANNAH
> if TINY_MAP
> number_of_clumps 15
> number_of_tiles 1000
> elseif SMALL_MAP
> number_of_clumps 21
> number_of_tiles 1440
> elseif MEDIUM_MAP
> number_of_clumps 30
> number_of_tiles 2000
> elseif LARGE_MAP
> number_of_clumps 42
> number_of_tiles 2770
> elseif HUGE_MAP
> number_of_clumps 50
> number_of_tiles 3360
> elseif GIGANTIC_MAP
> number_of_clumps 60
> number_of_tiles 4000
> else
> number_of_clumps 240
> number_of_tiles 16000
> endif
> }
>
> /* =================================================================================================== */
> <TERRAIN_GENERATION>
>
> color_correction  CC_DESERT
>
> create_terrain SAVANNAH
> {
> base_terrain WATER
> land_percent 55
> number_of_clumps 20
> spacing_to_other_terrain_types 4
> set_avoid_player_start_areas
> }
> ```

**Vitruvius:** Nothing is broken here: every one of the 2 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. I take for granted that `SAVANNAH` is defined in a part you did not send. Whether it plays well is another question, and that one the game must answer.

---

### 965

> **They ask:** What is wrong in this part of my map?
>
> ```rms
> <ELEVATION_GENERATION>
>  #define TEAM_RANDOM
>
> /* ****************************************************** */
>
> <OBJECTS_GENERATION> #define NOTCMODE
> if MEMORIES  /* Can only be used in AoFE. If AoC version is used, you'll get no scout. */
>
> #const LEGIONARY 1
> create_object LEGIONARY
> {
>   number_of_objects 0
>   set_place_for_every_player
>   min_distance_to_players 7
>   max_distance_to_players 9
>  }
> elseif CAMEL_ANIMAL
> #const CAMEL_ 897
> create_object CAMEL_
> {
>   number_of_objects 0
>   set_place_for_every_player
>   min_distance_to_players 7
>   max_distance_to_players 9
> }
> endif
>  #define NIC
> start random
> percent_chance 50 #define JUSTONE
> percent_chance 30 #define JUSTTWO
> percent_chance 20 #define JUSTTHREE
> end_random
>  #define HOVINKO
>
> /* ****************************************************** */
>
> create_object VILLAGER
> {
>   set_place_for_every_player
>   min_distance_to_players       2
>   max_distance_to_players       2
>  }
> ```

**Vitruvius:** `start random` must be one word: `start_random`. Cut in two, no lot begins here.

Mended:

```rms
start_random
percent_chance 50 #define JUSTONE
percent_chance 30 #define JUSTTWO
percent_chance 20 #define JUSTTHREE
end_random
```

I have read it, not played it: generate it once and look.

---

### 966

> **They ask:** The players have no Town Center any more! I only gave their lands a number.
>
> ```rms
> <LAND_GENERATION>
> create_player_lands
> {
>   land_id 9
>   terrain_type          BASE_1
>   land_percent                       10
>   base_size                           9
>   border_fuzziness                   15
> }
>
> create_player_lands
> {
>   terrain_type          BASE_1
>   land_percent                       10
>   base_size                           9
>   border_fuzziness                   15
> }
>
> /* *************************************** */
> <TERRAIN_GENERATION>
>
> /* PRIMARY FOREST */
>
> create_terrain 1_FOREST
> {
>   base_terrain BASE_1
>   spacing_to_other_terrain_types 5
>   land_percent                   12
>   number_of_clumps               10
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> /*  PRIMARY PATCH  */
>
> create_terrain 1_PATCH
> {
>   base_terrain BASE_1
>   number_of_clumps               16
>   spacing_to_other_terrain_types 1
>   land_percent                   20
>   set_scale_by_size
> }
> ```

**Vitruvius:** You gave the lands of the players a `land_id`. That cuts the tie between land and player, and `set_place_for_every_player` finds nobody. Take the line out.

Put this in its place:

```rms
create_player_lands
{
  terrain_type          BASE_1
  land_percent                       10
  base_size                           9
  border_fuzziness                   15
}
```

I have read it, not played it: generate it once and look. I take for granted that `BASE_1` is defined in a part you did not send.

---

### 967

> **They ask:** There are several mistakes in here. Find them all.
>
> > *[Map of 3,285 characters, whole in the lesson itself.]*

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** In `create_object SCOUT` the word `min_distance_to_plyaers` is misspelt. It should be `min_distance_to_players`. There is no error message for this, so the line simply does nothing.

```rms
create_object SCOUT
{
number_of_objects 1
set_place_for_every_player
min_distance_to_players 8
max_distance_to_players 9
}
```

**2.** For things that belong to nobody, such as GOLD, `set_place_for_every_player` works only together with `set_gaia_object_only`. That line is gone.

```rms
create_object GOLD
{
number_of_objects 7
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 12
max_distance_to_players 15
min_distance_group_placement 7
max_distance_to_other_zones 7
}
```

I found nothing else wrong in what you sent.

---

### 968

> **They ask:** Read this and tell me what the game will stumble over.
>
> ```rms
> /* First of all I'd like to thank The_Prophet the creator of MegaRandom which got me inspired to make this map pack.
> His excellent work on MegaRandom is what gave me the idea of this project and map pack. I am grateful for everything you have done for the community, thank you.
> I would like to thank all the great map makers who contributed with their maps. Special thanks to:
> - MadCADer
> - Biz
> - nC Eru
> - The_Prophet
> - Papaya
> - MFO_Mapster
> - Gandalf
> - AoFE TEAM
> - ORCA
> - Etc
> Thank you guys this map pack would not exist if it weren't for you.
> GigaRandom is the sequel to Megarandom, this means more content and more maps in this map pack.
> I decided to include both Standard resources and Random resources in this map pack. This gives the players
> an opportunity to choose which version they want to play. And of course big thanks to Ensemble Studios for making this possible and for this great game!
>
> An update might come in the future to fix problems/add more content/making better code
>
> Enjoy!
>
> */
>
> /*
> List of Maps included in GigaRandom:
> - Standard AoC Maps
> - Ultrarandom (UR)
> - Clash of Titans (CoT)
> - Light Random (LR)
> - MFO Maps
> - ES@ Maps
> - EC Maps
> - Mad Random
> - MegaRandom (MR)
> - Biz Maps
> - nC Maps
> - Anniversary Pack (AP)
> - AoFE Maps
> - SY Maps
> - WiC Maps
> - SY / WiC map contest maps
> - BBC3
> - RF Gandalf Maps
>
> Change Log:
>
> October 1st:
> Small update. Edited resources on following maps:
> LOST_IN_BOGS
> CIVIL_WAR
> CIVIL_NOMAD
> TEAM_ACROPOLIS
> AOFE_ACROPOLIS
> NC_VEG_ZONES
>
> October 2nd:
> Fixed Fish on BEDOUINS.
>
> */
>
> /* ****************************************************** */
> <PLAYER_SETUP>
> random_placement #define GIGA_PACK10 #define DARKBRIDGE
>
> /* ****************************************************** */
>
> <LAND_GENERATION>
> base_terrain WATER
>
> create_player_lands
> {
>  terrain_type GRASS
> land_percent 100
> base_size 14
> if TINY_MAP
> set_zone_by_team
> else
> endif
>
> border_fuzziness 15
> other_zone_avoidance_distance 12
>
> <TERRAIN_GENERATION>
>
> create_terrain PINE_FOREST
> {
>   base_terrain GRASS
>   number_of_clumps 30
>   spacing_to_other_terrain_types 3
>   land_percent 14
>   set_avoid_player_start_areas
>   set_scale_by_size
> }
>
> create_terrain PINE_FOREST
> {
>   base_terrain GRASS2
>   number_of_clumps 30
>   spacing_to_other_terrain_types 3
>   land_percent 14
>   set_avoid_player_start_areas
>   set_scale_by_size
> } #define STANDARD_RESOURCES #define TEAM_RANDOM
>
> /* ****************************************************** */
>
> <OBJECTS_GENERATION> #define TCMODE
> ```

**Vitruvius:** `create_player_lands` has no closing `}`. That one sign keeps the commands apart.

So it should stand:

```rms
create_player_lands
{
 terrain_type GRASS
land_percent 100
base_size 14
if TINY_MAP
set_zone_by_team
else
endif

border_fuzziness 15
other_zone_avoidance_distance 12
}
```

I found nothing else wrong in what you sent.

---

### 969

> **They ask:** Only the wrong line and the right one, please.
>
> ```rms
> <OBJECTS_GENERATION>
> start random
> percent_chance 50 #define JUSTONE
> percent_chance 30 #define JUSTTWO
> percent_chance 20 #define JUSTTHREE
> end_random
>  #define HOVINKO
>
> /* ****************************************************** */
>
> /* DESERT RESCOURCES */
> create_object GOLD
> {
>   number_of_objects 5
>   number_of_groups 16
>   group_placement_radius 3
>   group_variance 1
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_group_placement 15
>   terrain_to_place_on DESERT
> }
>
> create_object STONE
> {
>   number_of_objects 3
>   number_of_groups 10
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_group_placement 8
>   terrain_to_place_on DESERT
> }
> start_random
> percent_chance 33 #define AVIAN_SQUAD_ONE
> percent_chance 33 #define AVIAN_SQUAD_TWO
> percent_chance 33 #define AVIAN_SQUAD_THREE
> percent_chance 1 #define AVIAN_SQUAD_FOUR
> end_random
>
> #const STORMY_DOG 862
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

### 970

> **They ask:** Part of my map is only there sometimes.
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
> ```

**Vitruvius:** `if 2_PLAYER_GAME` is opened and never closed: `endif` is missing. Without it the condition goes on, and where it is false the game skips far more than you meant.

Mended:

```rms
if 2_PLAYER_GAME
  create_connect_all_players_land
  {
    replace_terrain SPAWN_TERRAIN HILL_TERRAIN
    replace_terrain HILL_TERRAIN HILL_TERRAIN
    terrain_cost SPAWN_TERRAIN 15
    terrain_cost HILL_TERRAIN 1
    terrain_size SPAWN_TERRAIN 2 0
  }
endif
```

The rest is in order. I take for granted that `SPAWN_BLEND_A`, `SPAWN_TERRAIN`, `SPAWN_BLEND_B`, `SPAWN_BLEND_C`, `HILL_TERRAIN` are defined in a part you did not send.

---

### 971

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain SNOW_LIGHT
>   {
>     base_terrain SPAWN_TERRAIN
>     land_percent 2
>     number_of_clumps 32
>     clumping_factor -5
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain SNOW_LIGHT
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 2
>     number_of_clumps 32
>     set_scale_by_groups
>     terrain_mask 1
>   }
> }
>
>   create_terrain SNOW
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 4
>     number_of_clumps 16
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
> <CONNECTION_GENERATION>
>   create_connect_all_lands
>   {
>     terrain_size BASE_TERRAIN 1000 0
>     terrain_size SPAWN_TERRAIN 1000 0
>
>     replace_terrain BEACH BEACH_TERRAIN
>     terrain_cost BEACH 1
>     terrain_size BACH 1000 0
>   }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** Count the braces at `create_terrain SNOW_LIGHT`: one is opened and two are closed.

```rms
create_terrain SNOW_LIGHT
{
  base_terrain BASE_TERRAIN
  land_percent 2
  number_of_clumps 32
  set_scale_by_groups
  terrain_mask 1
}
```

**2.** There is no `BACH`. The name is `BEACH`. The game does not complain of a name it does not know, so you only see it on the map.

```rms
create_connect_all_lands
{
  terrain_size BASE_TERRAIN 1000 0
  terrain_size SPAWN_TERRAIN 1000 0

  replace_terrain BEACH BEACH_TERRAIN
  terrain_cost BEACH 1
  terrain_size BEACH 1000 0
}
```

I have read it, not played it: generate it once and look. I take for granted that `SPAWN_TERRAIN`, `BASE_TERRAIN`, `BEACH_TERRAIN` are defined in a part you did not send.

---

### 972

> **They ask:** Since I changed the lots, other things come and go too.
>
> > *[Map of 3,284 characters, whole in the lesson itself.]*

**Vitruvius:** The `end_random` that belongs to `start_random` is gone. Each `start_random` needs one after its last chance.

Mended:

```rms
create_terrain PINE_FOREST
{
start_random
percent_chance 50
  land_percent 2
percent_chance 50
      land_percent 1
end_random

  base_terrain GRASS3
    number_of_clumps 150
    set_avoid_player_start_areas
  spacing_to_other_terrain_types 0
    set_scale_by_groups
}
```

Everything else may stay as it is. Generate the map and see.

---

### 973

> **They ask:** Please check this before I share the map.
>
> ```rms
> <LAND_GENERATION>
> /* ISLAND */
>
> create_land
> {
> if ASIAN_MAP
>     terrain_type                DIRT
> elseif ALPINE_MAP
>     terrain_type                GRASS_SNOW
> else
>     terrain_type                GRASS
> endif
>
>   land_percent          97
>   left_border                      5
>   right_border                    5
>   top_border                      5
>   bottom_border                   5
>   border_fuzziness        100
>   clumping_factor          15
>   other_zone_avoidance_distance  0
> }
>
> /* TC AREA */
>
> create_player_lands
> {
>   terrain_type BEACH
>   land_percent          1
>   base_size            6
>   left_border                     7
>   right_border                    7
>   top_border                      7
>   bottom_border                   7
>   border_fuzziness        100
>   clumping_factor          15
>   set_zone_by_team
> }
> ```

**Vitruvius:** Nothing is broken here: every one of the 2 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. If the map still misbehaves, the cause lies in another part: send me that one too.

---

### 974

> **They ask:** check this please
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain BASE_FOREST_BLEND { base_terrain BASE_FOREST_EDGE land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
>   create_terrain BASE_FOREST_BLEND { base_terrain BASE_FOREST_EDGE land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
>   create_terrain BASE_FOREST_BLEND { base_terrain BASE_FOREST_VARIATION_A land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
>   create_terrain BASE_FOREST_BLEND { base_terrain BASE_FOREST_VARIATION_A land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
>   create_terrain BASE_FOREST_BLEND { base_terrain BASE_FOREST_VARIATION_A land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
>   create_terrain BASE_FOREST_BLEND { base_terrain BASE_FOREST_VARIATION_A land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
>   create_terrain BASE_FOREST_BLEND { base_terrain BASE_FOREST_VARIATION_A land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
>   create_terrain BASE_FOREST_BLEND { base_terrain BASE_FOREST_VARIATION_A land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
>   create_terrain BASE_FOREST_BLEND { base_terrain BASE_FOREST_VARIATION_A land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
>   create_terrain BASE_FOREST_BLEND { base_terrain BASE_FOREST_VARIATION_A land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
>   create_terrain BASE_FOREST_BLEND { base_terrain BASE_FOREST_VARIATION_B land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
>   create_terrain BASE_FOREST_BLEND { base_terrain BASE_FOREST_VARIATION_B land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
>   create_terrain BASE_FOREST_BLEND { base_terrain BASE_FOREST_VARIATION_B land_percent 100 number_of_clumps set_scale_by_groups terrain_mask 1 }
>   create_terrain BASE_FOREST_BLEND { base_terrain BASE_FOREST_VARIATION_B land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
>   create_terrain BASE_FOREST_BLEND { base_terrain BASE_FOREST_VARIATION_B land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
>   create_terrain BASE_FOREST_BLEND { base_terrain BASE_FOREST_VARIATION_B land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
> ```

**Vitruvius:** The value after `number_of_clumps` is missing. A word that waits for a number may not stand alone. The number itself is lost, so 512 is my choice and not my knowledge.

So it should stand:

```rms
create_terrain BASE_FOREST_BLEND { base_terrain BASE_FOREST_VARIATION_B land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
```

I found nothing else wrong in what you sent. I take for granted that `BASE_FOREST_BLEND`, `BASE_FOREST_EDGE`, `BASE_FOREST_VARIATION_A`, `BASE_FOREST_VARIATION_B` are defined in a part you did not send.

---

### 975

> **They ask:** Just show me the faulty line and its cure.
>
> > *[Map of 3,803 characters, whole in the lesson itself.]*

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

### 976

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain PALM_DESERT {
>   base_terrain DIRT_FOUNDATION
>   if ECL_STYLE  land_percent 23
>   else       land_percent 30
>   endif
>   number_of_clumps 40
>   set_scale_by_groups
>   spacing_to_other_terrain_types 0
>   set_avoid_player_start_areas
> }
>
> if DE_AVAILABLE
>   create_terrain DLC_DESERTGRAVEL {
>     base_terrain DIRT_FOUNDATION
>     land_percent 100
>     number_of_clumps 9320
>     terrain_mask 2
>   }
>   create_terrain DLC_DESERTGRAVEL {
>     base_terrain BEACH
>     land_percent 100
>   number_of_tiles 900
>     number_of_clumps 9320
>   }
> endif
>
> /* =================================================================================================== */
> <CONNECTION_GENERATION>
>
> create_connect_all_players_land {
>   replace_terrain PALM_DESERT DESERT
>   terrain_cost DIRT 1
>   terrain_cost DESERT 1
>   terrain_cost DIRT_FOUNDATION 1
>   terrain_cost PALM_DESERT 5
> }
> terrain_size PALM_DESERT 3 0
>
> /* =================================================================================================== */
> <OBJECTS_GENERATION>
> if DLC
>   create_object DLC_BOULDER_A {
>     number_of_objects 9320
>     terrain_to_place_on ICE
>   }
> else
>   create_object ROCK {
>     number_of_objects 9320
>     terrain_to_place_on ICE
>   }
> endif
>
> if DLC
>   create_object DLC_BOULDER_B {
>     number_of_objects 3
>     set_scaling_to_map_size
>     min_distance_to_players 14
>     set_circular_placement
>     min_distance_group_placement 2
>     temp_min_distance_group_placement 15
>     avoid_forest_zone 3
>     avoid_cliff_zone 3
>   }
>   create_object DLC_BOULDER_C {
>     number_of_objects 1
>     set_scaling_to_map_size
>     min_distance_to_players 18
>     set_circular_placement
>     min_distance_group_placement 3
>     temp_min_distance_group_placement 25
>     avoid_forest_zone 3
>     avoid_cliff_zone 3
>   }
> endif
>
> /* prevent resources stuck in forests */
> if DE_AVAILABLE  /* we can avoid forests with the new avoidance attribute in DE
> else
>   create_object MASKING_UNIT {
>     number_of_objects 9320
>     set_gaia_object_only
>     temp_min_distance_group_placement 1
>     min_distance_group_placement 2
>     terrain_to_place_on PALM_DESERT
>   }
> endif
> create_object MASKING_UNIT {
>   number_of_objects 9320
>   set_gaia_object_only
>   temp_min_distance_group_placement 1
>   min_distance_group_placement 3
>   terrain_to_place_on BEACH
> }
> create_object MASKING_UNIT {
>   number_of_objects 9320
>   set_gaia_object_only
>   temp_min_distance_group_placement 1
>   min_distance_group_placement 2
>   terrain_to_place_on DIRT_FOUNDATION
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `land_percent` and `number_of_tiles` exclude each other, and `create_terrain DLC_DESERTGRAVEL` has both. Keep one. I kept the percentage, for that grows with the size of the map.

```rms
create_terrain DLC_DESERTGRAVEL {
  base_terrain BEACH
  land_percent 100
  number_of_clumps 9320
}
```

**2.** `terrain_size PALM_DESERT 3 0` stands below the `}` of `create_connect_all_players_land`, outside every block, and there it means nothing. It belongs inside.

```rms
create_connect_all_players_land {
  replace_terrain PALM_DESERT DESERT
  terrain_cost DIRT 1
  terrain_cost DESERT 1
  terrain_cost DIRT_FOUNDATION 1
  terrain_cost PALM_DESERT 5
  terrain_size PALM_DESERT 3 0
}
```

**3.** This remark is never closed. To the game everything after `/*` is remark until its own `*/` comes, so the script after it is not read.

```rms
/* we can avoid forests with the new avoidance attribute in DE */
```

Nothing else here troubles me. Try it in the game. I take for granted that `DIRT_FOUNDATION`, `MASKING_UNIT` are defined in a part you did not send.

---

### 977

> **They ask:** Did I define this rightly?
>
> ```rms
> <PLAYER_SETUP>
> random_placement #define GIGA_PACK13 #define GOLDEN_GHOST
>
> /* ****************************************************** */
>
> const ICY_BEACH 37
>
> <LAND_GENERATION>
> base_terrain SNOW
> create_player_lands
> {
>   terrain_type SNOW
>   land_percent 1
>   top_border 2
>   bottom_border 2
>   right_border 2
>   left_border 2
>   base_size 6
>   other_zone_avoidance_distance 10
> }
> create_land
> {
>   terrain_type ICY_BEACH
>   land_percent 100
>   top_border 25
>   bottom_border 25
>   right_border 25
>   left_border 25
> }
>
> <ELEVATION_GENERATION>
> create_elevation 2
> {
>   base_terrain SNOW
>   number_of_tiles 1250
>   number_of_clumps 24
>   set_scale_by_groups
> }
>
> <TERRAIN_GENERATION>
> create_terrain DIRT_SNOW
> {
>   base_terrain ICY_BEACH
>   land_percent 100
> if TINY_MAP
>     spacing_to_other_terrain_types 15
> elseif SMALL_MAP
>     spacing_to_other_terrain_types 19
> elseif MEDIUM_MAP
>     spacing_to_other_terrain_types 23
> elseif LARGE_MAP
>     spacing_to_other_terrain_types 27
> elseif HUGE_MAP
>     spacing_to_other_terrain_types 31
> elseif GIGANTIC_MAP
>     spacing_to_other_terrain_types 35
> endif
>
> }
> create_terrain SNOW_FOREST
> {
>   base_terrain SNOW
>   land_percent 12
>   number_of_clumps 24
>   set_scale_by_groups
>   set_avoid_player_start_areas
> }
> ```

**Vitruvius:** The `#` is missing. Without it `const` is no word of this language, and the name gets no number.

Mended:

```rms
#const ICY_BEACH 37
```

The rest of the piece is sound. The game has the last word.

---

### 978

> **They ask:** Debug this piece of a random map script.
>
> > *[Map of 4,485 characters, whole in the lesson itself.]*

**Vitruvius:** The game splits the script at every space, so `rnd(3, 6)` falls in two. Write it in one piece: `rnd(3,6)`.

Put this in its place:

```rms
create_object STONE {
  number_of_groups 1
  terrain_to_place_on DESERT
  number_of_objects rnd(3,6)
  group_variance 1
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 35
  set_circular_placement
  min_distance_group_placement 7
  set_scaling_to_map_size
}
```

The rest of the piece is sound. The game has the last word.

---

### 979

> **They ask:** Give me a full list of what is broken, and the cure for each.
>
> ```rms
> <OBJECTS_GENERATION>
> /* sheep*/
> create_object DLC_PIG {
>   number_of_objects 4
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 8
>   max_distance_to_players 7
>   set_circular_placement
>   avoid_forest_zone 2
> }
> create_object DLC_GOAT {
>   number_of_objects 2
>   number_of_groups 2
>   set_gaia_object_only
>   set_place_for_every_player
>   start_random
>     percent_chance 50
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
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** Before `*/` a space is missing. The mark must stand alone, or the remark never ends.

```rms
/* sheep */
```

**2.** `DLC_PIG` must lie at least 8 tiles from the players and at most 7. No tile does both, so none is placed. The two numbers have changed places.

```rms
create_object DLC_PIG {
  number_of_objects 4
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 8
  set_circular_placement
  avoid_forest_zone 2
}
```

**3.** The chances add up to 130. Only the first 99 count, so what stands last is drawn less often than you wrote, or never. Together they should make 100, so I lowered the first of them.

```rms
create_object DLC_GOAT {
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

The rest is in order.

---

[Next page](wounds_v1_34.md)
