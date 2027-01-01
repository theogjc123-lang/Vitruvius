# Bug and cure: real maps, broken and mended, page 23 of 34

### 643

> **They ask:** Since my last change everyone starts with nothing.
>
> ```rms
> <PLAYER_SETUP>
>   random_placement  /* note this is only currently valid entry */
>
> /* ****************************************************** */
> <LAND_GENERATION>
> base_terrain WATER
>
> create_player_lands
> {
>   land_id 7
>   terrain_type                     GRASS3
>   land_percent                     95
>   set_zone_randomly
>   base_size                        13
>   other_zone_avoidance_distance    6
> }
>
> /* ****************************************************** */
> <TERRAIN_GENERATION>
>
> create_terrain JUNGLE
> {
>   base_terrain                   GRASS3
>   spacing_to_other_terrain_types 5
>   land_percent                   30
>   number_of_clumps               30
>   set_avoid_player_start_areas
> }
>
> create_terrain JUNGLE
> {
>   base_terrain                   GRASS3
>   spacing_to_other_terrain_types 5
>   land_percent                   1
>   number_of_clumps               20
>   set_avoid_player_start_areas
> }
>
> create_terrain GRASS3
> {
>   base_terrain                   JUNGLE
>   spacing_to_other_terrain_types 1
>   land_percent                   7
>   number_of_clumps               19
>   set_avoid_player_start_areas
> }
>
> create_terrain GRASS3
> {
>   base_terrain                   WATER
>   spacing_to_other_terrain_types 1
>   land_percent                   3
>   number_of_clumps               10
>   set_avoid_player_start_areas
> }
>
> create_terrain LEAVES
> {
>   base_terrain                   GRASS3
>   spacing_to_other_terrain_types 1
>   land_percent                   3
>   number_of_clumps               26
> }
>
> create_terrain LEAVES
> {
>   base_terrain                   GRASS3
>   spacing_to_other_terrain_types 1
>   land_percent                   1
>   number_of_clumps               40
> }
>
> create_terrain GRASS
> {
>   base_terrain                   GRASS3
>   number_of_clumps               24
>   spacing_to_other_terrain_types 1
>   land_percent                   2
>   set_scale_by_size
> }
>
> create_terrain MED_WATER
> {
> base_terrain WATER
> number_of_clumps               20
> spacing_to_other_terrain_types 1
> land_percent 15
> }
>
> /* PONDS FOR DA FISHIES */
>
> create_terrain WATER
> {
>   base_terrain                   GRASS3
>   spacing_to_other_terrain_types 1
>   land_percent                   1
>   number_of_clumps               4
>   set_avoid_player_start_areas
>   set_flat_terrain_only
> }
>
> create_terrain MED_WATER
> {
>   base_terrain                   WATER
>   spacing_to_other_terrain_types 1
>   land_percent                   1
>   number_of_clumps               4
>   set_avoid_player_start_areas
>   set_flat_terrain_only
> }
> ```

**Vitruvius:** `land_id` inside `create_player_lands` is the cause. A land with an id no longer counts as the land of a player, so what is placed with `set_place_for_every_player` is not placed, the Town Centers too. Give ids only to lands made with `create_land`.

The piece mended:

```rms
create_player_lands
{
  terrain_type                     GRASS3
  land_percent                     95
  set_zone_randomly
  base_size                        13
  other_zone_avoidance_distance    6
}
```

The rest of the piece is sound. The game has the last word.

---

### 644

> **They ask:** Check the braces and the spelling for me.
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
> random_placement #define GIGA_PACK14 #define ROCKY_POUND
>
> /* ****************************************************** */
>
> #const CLIFF_GRASS 16
>
> <LAND_GENERATION>
> base_terrain DIRT
> create_player_lands
> {
>   terrain_type DIRT
>   land_percent 10
>   base_size 9
> }
> create_land
> {
>   terrain_type WATER
>   land_percent 100
>   top_border 35
>   bottom_border 35
>   right_border 35
>   left_border 35
>   other_zone_avoidance_distance 5
> }
>
> <ELEVATION_GENERATION>
> create_elevation 3
> {
>   base_terrain DIRT
>   number_of_tiles 1250
>   number_of_clumps 24
>   set_scale_by_groups
> }
> ```

**Vitruvius:** I find no fault in it: every one of the 3 blocks is closed, and every command is spelled rightly and stands where it belongs. So I change nothing. I will not invent a fault to please you.

---

### 645

> **They ask:** I want 1 to 3 of these by lot, and it does not work.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object SNAPPER
> {
>   terrain_to_place_on MED_WATER
>   number_of_groups                      16
>   number_of_objects                     1
>   set_scaling_to_map_size
>   set_gaia_object_only
>   min_distance_group_placement          4
>   max_distance_to_other_zones           5
> }
>
> create_object MARLIN1
> {
>   terrain_to_place_on DEEP_WATER
>   number_of_groups                     16
>   number_of_objects                     1
>   set_scaling_to_map_size
>   set_gaia_object_only
>   min_distance_group_placement          4
>   max_distance_to_other_zones           4
> }
>
> create_object DORADO
> {
>   terrain_to_place_on WATER
>   number_of_groups                      16
>   number_of_objects                     rnd(1, 3)
>   set_scaling_to_map_size
>   set_gaia_object_only
>   min_distance_group_placement          4
>   max_distance_to_other_zones           5
> }
>
> /* ****************************************************** */
> <ELEVATION_GENERATION>
>   create_elevation        7
>   {
>     base_terrain                GRASS
>     number_of_clumps     14
>     number_of_tiles     2000
>     set_scale_by_groups
>     set_scale_by_size
>   }
>
>   create_elevation        7
>   {
>     base_terrain                DIRT
>     number_of_clumps     14
>     number_of_tiles     2000
>     set_scale_by_groups
>     set_scale_by_size
>   }
>
> /* ****************************************************** */
> <CLIFF_GENERATION>
>   min_number_of_cliffs 0
>   max_number_of_cliffs 0
> ```

**Vitruvius:** The game splits the script at every space, so `rnd(1, 3)` falls in two. Write it in one piece: `rnd(1,3)`.

Mended:

```rms
create_object DORADO
{
  terrain_to_place_on WATER
  number_of_groups                      16
  number_of_objects rnd(1,3)
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement          4
  max_distance_to_other_zones           5
}
```

The rest of the piece is sound. The game has the last word.

---

### 646

> **They ask:** Something in here is broken.
>
> ```rms
> <OBJECTS_GENERATION>
> /* medium gold */
> create_object GOLD
> {
>   number_of_objects 4
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   start_random
>     percent_chance 50
>       min_distance_to_players    18
>       max_distance_to_players    22
>     percent_chance 50
>       min_distance_to_players    22
>       max_distance_to_players    26
>   end_random
>   set_circular_placement
>   min_distance_group_placement 4
>   avoid_forest_zone 2
> }
>
> /* far gold */
> create_object GOLD
> {
>   number_of_objects 4
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   start_random
>     percent_chance 50
>       min_distance_to_players    25
>       max_distance_to_players    29
>     percent_chance 50
>       min_distance_to_players    30
>       max_distance_to_players    35
>   end_random
>   set_circular_placement
>   min_distance_group_placement 4
>   avoid_forest_zone 2
> }
>
> /* near stone */
> create_object STONE
> {
>   number_of_objects 5
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    10
>   max_distance_to_players    14
>   set_circular_placement
>   min_distance_group_placement 4
>   avoid_forest_zone 1
> }
>
> /* far stone */
> create_object STONE
> {
>   number_of_objects 4
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   start_random
>     percent_chance 50
>       min_distance_to_players    20
>       max_distance_to_players    23
>     percent_chance 50
>       min_distance_to_players    23
>       max_distance_to_players    26
>   set_circular_placement
>   min_distance_group_placement 4
>   avoid_forest_zone 2
> }
> ```

**Vitruvius:** The `end_random` that belongs to `start_random` is gone. Each `start_random` needs one after its last chance.

Put this in its place:

```rms
create_object STONE
{
  number_of_objects 4
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  start_random
    percent_chance 50
      min_distance_to_players    20
      max_distance_to_players    23
    percent_chance 50
      min_distance_to_players    23
      max_distance_to_players    26
  end_random
  set_circular_placement
  min_distance_group_placement 4
  avoid_forest_zone 2
}
```

The rest is in order.

---

### 647

> **They ask:** More than one thing is wrong here. Mend them.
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
>   number_of_tiles 200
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
>     elseif LUDIKRIS_MAP
>       circle_radius 34 0
>     endif
>   }
> }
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

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `land_percent` and `number_of_tiles` exclude each other, and `create_land` has both. Keep one. I kept the percentage, for that grows with the size of the map.

```rms
create_land
{
  terrain_type MIDDLE_SLOPE
  land_percent 100
  top_border 20
  bottom_border 20
  left_border 20
  right_border 20
  land_position 50 50
  base_elevation 0
  land_id 420
}
```

**2.** After `create_player_lands` stands a second `}` that closes nothing. Take it out.

```rms
create_player_lands
{
  terrain_type SPAWN_TERRAIN
  number_of_tiles 1024
  base_size 12
  clumping_factor 15
  top_border 2
  left_border 2
  right_border 2
  bottom_border 2
  border_fuzziness 1
  base_elevation 7

  if TINY_MAP
    circle_radius 34 0
  elseif SMALL_MAP
    circle_radius 34 0
  elseif MEDIUM_MAP
    circle_radius 35 0
  elseif LARGE_MAP
    circle_radius 37 0
  elseif HUGE_MAP
    circle_radius 38 0
  elseif GIGANTIC_MAP
    circle_radius 38 0
  elseif LUDIKRIS_MAP
    circle_radius 34 0
  endif
}
```

Everything else may stay as it is. Generate the map and see. I take for granted that `BASE_TERRAIN`, `MIDDLE_SLOPE`, `SPAWN_TERRAIN` are defined in a part you did not send.

---

### 648

> **They ask:** No error, and yet something is not as I wrote it.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain PRIMARY_LAND_PATCH {
>   base_terrain CENTER_TERRAIN_TYPE
>   number_of_clumps 8
>   land_percent 3
>   set_scale_by_groups
>   terrain_mask 1
> }
>
> create_terrain SECONDARY_LAND_PATCH {
>   base_terrain CENTER_TERRAIN_TYPE
>   number_of_clumps 24
>   land_percent 1
>   set_scale_by_groups
>   terrain_mask 1
> }
>
> create_terrain TERTIARY_LAND_PATCH {
>   base_terrain CENTER_TERRAIN_TYPE
>   number_of_clumps 30
>   land_percent 1
>   set_scale_by_groups
>   terrain_mask 1
> }
>
> create_terrain LEAVES {
>   base_terrain LAND_BASE_TILE
>   land_percent 2
>   number_of_clumps 4
>   set_scale_by_groups
>   terrain_msk 1
> }
>
> create_terrain UNDERBRUSH {
>   base_terrain LAND_BASE_TILE
>   land_percent 2
>   number_of_clumps 4
>   set_scale_by_groups
>   terrain_mask 1
> }
>
> create_terrain PRIMARY_LAND_PATCH {
>   base_terrain LAND_BASE_TILE
>   number_of_clumps 8
>   land_percent 1
>   set_scale_by_groups
>   terrain_mask 1
> }
> ```

**Vitruvius:** In `create_terrain LEAVES` the word `terrain_msk` is misspelt. It should be `terrain_mask`. There is no error message for this, so the line simply does nothing.

Here it is as it should be:

```rms
create_terrain LEAVES {
  base_terrain LAND_BASE_TILE
  land_percent 2
  number_of_clumps 4
  set_scale_by_groups
  terrain_mask 1
}
```

The rest is in order. I take for granted that `PRIMARY_LAND_PATCH`, `CENTER_TERRAIN_TYPE`, `SECONDARY_LAND_PATCH`, `TERTIARY_LAND_PATCH`, `LAND_BASE_TILE` are defined in a part you did not send.

---

### 649

> **They ask:** Just show me the faulty line and its cure.
>
> ```rms
> <TERRAIN_GENERATION>
> /* SECONDARY PATCH */
>
> create_terrain DIRT3
> {
>   base_terrain                   SNOW
>   number_of_clumps               24
>   spacing_to_other_terrain_types 1
>   land_percent                   4
>   set_scale_by_size
>   terrain_mask 1
> }
>
> /* SECONDARY FOREST */
>
> /*
>
> create_terrain PINE_FOREST
> {
>   base_terrain                   GRASS
>   spacing_to_other_terrain_types 3
>   land_percent                   1
>   number_of_clumps               3
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> */
>
> /* TERTIARY PATCH */
>
>   create_terrain GRASS2
> {
>   base_terrain                   SNOW
>   number_of_clumps
>   spacing_to_other_terrain_types 1
>   land_percent                   2
>   set_scale_by_size
>   terrain_mask 1
> }
>
> /* ICE FISHING */
>
>   create_terrain MED_WATER
> {
>   base_terrain                   ICE
>   number_of_clumps               5
>   number_of_tiles   40
>   set_scale_by_size
> if TINY_MAP
>   spacing_to_other_terrain_types 9
> else
>   spacing_to_other_terrain_types 12
> endif
> }
>
> color_correction CC_WINTER
> ```

**Vitruvius:** Wrong:

```rms
number_of_clumps
```

Right:

```rms
number_of_clumps               30
```

The value after `number_of_clumps` is missing. A word that waits for a number may not stand alone. The number itself is lost, so 30 is my choice and not my knowledge.

---

### 650

> **They ask:** What is wrong in this part of my map?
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
>   min_distance_to_players 5
>   max_distance_to_players 4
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
> #const STORKIE 1028
> ```

**Vitruvius:** In `create_object PALMTREE` the least distance, 5, is greater than the greatest, 4. The game finds no such place and lays nothing, without a word.

The piece mended:

```rms
create_object PALMTREE
{
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 5
  min_distance_group_placement 2
  avoid_actor_area 14
}
```

Nothing else here troubles me. Try it in the game.

---

### 651

> **They ask:** Give me a full list of what is broken, and the cure for each.
>
> ```rms
> <OBJECTS_GENERATION>
> // far gold
> create_object GOLD {
>   number_of_objects 4
>   group_placement_radius 2
>   set_tight_grouping
>   set_place_for_every_player
>   min_distance_to_players 28
>   max_distance_to_players 29
>   set_circular_placement
>   min_distance_group_placement 4
>   avoid_forest_zone 2
>   avoid_actor_area 2001
>   avoid_actor_area 2002
>   actor_area 2003
>   actor_area_radius 10
> }
>
> /*near stone */
> create_object STONE {
>   number_of_objects 5
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   Set_Place_For_Every_Player
>   min_distance_to_players 11
>   max_distance_to_players 13
>   set_circular_placement
>   min_distance_group_placement 4
>   avoid_forest_zone 2
>   avoid_actor_area 2001
>   avoid_actor_area 2002
>   avoid_actor_area 2003
>   actor_area 2004
>   actor_area_radius 10
> }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** That is a remark as C or XS writes it. Here only `/* ... */` is one, with spaces inside the marks.

```rms
/* far gold */
```

**2.** For things that belong to nobody, such as GOLD, `set_place_for_every_player` works only together with `set_gaia_object_only`. That line is gone.

```rms
create_object GOLD {
  number_of_objects 4
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 28
  max_distance_to_players 29
  set_circular_placement
  min_distance_group_placement 4
  avoid_forest_zone 2
  avoid_actor_area 2001
  avoid_actor_area 2002
  actor_area 2003
  actor_area_radius 10
}
```

**3.** `/*` sticks to the word behind it. The game splits the script at spaces, so it does not see the mark, and reads your remark as commands.

```rms
/* near stone */
```

**4.** Commands are written in small letters only. `Set_Place_For_Every_Player` is not the same word as `set_place_for_every_player`, so the game does not know it.

```rms
create_object STONE {
  number_of_objects 5
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 11
  max_distance_to_players 13
  set_circular_placement
  min_distance_group_placement 4
  avoid_forest_zone 2
  avoid_actor_area 2001
  avoid_actor_area 2002
  avoid_actor_area 2003
  actor_area 2004
  actor_area_radius 10
}
```

Everything else may stay as it is. Generate the map and see.

---

### 652

> **They ask:** I want 4 to 7 of these by lot, and it does not work.
>
> ```rms
> <OBJECTS_GENERATION>
> if DEATH_MATCH
> else
>
> create_object SHEEP
> {
>    number_of_objects 2
>    number_of_groups 3
>    set_loose_grouping
>    set_scaling_to_player_number
>    min_distance_to_players    30
>    temp_min_distance_group_placement  12
>    terrain_to_place_on ICE
> }
>
> create_object SHORE_FISH
> {
>   number_of_objects                   rnd(4, 7)
>   set_scaling_to_map_size
>   min_distance_group_placement         3
>   set_gaia_object_only
> }
>
> endif
>
> /* ****************************************************** */
>
> <ELEVATION_GENERATION>
>
> #const LAYER_D 32
>
> #define GNRELEV_HEIGHT05
> #define GNRELEV_INTENSITY_G
> #define GNRELEV_LAY_D
>
> #include_drs GeneratingElevation.inc
>
> /*
> <CLIFF_GENERATION>
>
> min_number_of_cliffs 2
> max_number_of_cliffs 4
> min_length_of_cliff  2
> max_length_of_cliff  5
> cliff_curliness      10
> min_distance_cliffs  12
> */
> ```

**Vitruvius:** The game splits the script at every space, so `rnd(4, 7)` falls in two. Write it in one piece: `rnd(4,7)`.

Mended:

```rms
create_object SHORE_FISH
{
  number_of_objects rnd(4,7)
  set_scaling_to_map_size
  min_distance_group_placement         3
  set_gaia_object_only
}
```

I have read it, not played it: generate it once and look.

---

### 653

> **They ask:** Does this hold together?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object SHEEP
> {
> number_of_objects 3
> group_variance 1
> number_of_groups 2
> set_loose_grouping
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
> set_loose_grouping
> set_scaling_to_map_size
> set_gaia_object_only
> temp_min_distance_group_placement 20
> min_distance_to_players 40
> min_distance_group_placement 12
> }
>
> <ELEVATION_GENERATION>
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

**Vitruvius:** I find no fault in it: every one of the 3 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. If the map still misbehaves, the cause lies in another part: send me that one too.

---

### 654

> **They ask:** Read this and tell me what the game will stumble over.
>
> ```rms
> <PLAYER_SETUP>
>   random_placement
>   ai_info_map_type ARABIA 0 0 0
>   set_gaia_civilization 15
>
> #include_drs BR_conditions.inc
>
> <LAND_GENERATION>
>
>   base_terrain WATER
>
> create_player_lands
> {
>   land_id 9
>     terrain_type                     SHALLOW
>   land_percent                     1
>   base_size                        3
>   circle_radius        80 0 /* 46 */
>   other_zone_avoidance_distance    18
>   clumping_factor                  15
>   zone 41
> }
>
> create_land
> {
>   terrain_type                     GRASS2
>   number_of_tiles       6
>   land_id                          108
>   land_position                    50 50
>   zone                             40
> }
> ```

**Vitruvius:** You gave the lands of the players a `land_id`. That cuts the tie between land and player, and `set_place_for_every_player` finds nobody. Take the line out.

The piece mended:

```rms
create_player_lands
{
    terrain_type                     SHALLOW
  land_percent                     1
  base_size                        3
  circle_radius        80 0 /* 46 */
  other_zone_avoidance_distance    18
  clumping_factor                  15
  zone 41
}
```

Nothing else here troubles me. Try it in the game.

---

### 655

> **They ask:** Just show me the faulty line and its cure.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain SPAWN_BLEND_A
>   {
>     Base_Terrain SPAWN_TERRAIN
>     land_percent 4
>     number_of_clumps 6
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain SPAWN_BLEND_B
>   {
>     base_terrain SPAWN_TERRAIN
>     land_percent 2
>     number_of_clumps 8
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain SPAWN_BLEND_C
>   {
>     base_terrain SPAWN_TERRAIN
>     land_percent 6
>     number_of_clumps 8
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain SNOW_LIGHT
>   {
>     base_terrain SPAWN_TERRAIN
>     land_percent 1
>     number_of_clumps 8
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain SNOW_LIGHT
>   {
>     base_terrain SPAWN_TERRAIN
>     land_percent 2
>     number_of_clumps 8
>     set_scale_by_groups
>     terrain_mask 1
>   }
> ```

**Vitruvius:** Wrong:

```rms
Base_Terrain SPAWN_TERRAIN
```

Right:

```rms
base_terrain SPAWN_TERRAIN
```

`Base_Terrain` has capitals, and this language tells large letters from small ones. Commands are written small: `base_terrain`.

---

### 656

> **They ask:** I made a mess of this. What must I change?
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
>     set_tight grouping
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
> }
> terrain_to_place_on GRASS
> create_object BOAR {
>   number_of_groups 9999
>   number_of_objects 1
>   set_gaia_object_only
>   temp_min_distance_group_placement 34
>   avoid_forest_zone 2
>   terrain_to_place_on GRASS
> }
>
> /* fish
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

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** `set_tight_grouping` and `set_loose_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_tight_grouping`, which stands first; if you want the other, change the word.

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

**2.** `set_tight grouping` must be one word: `set_tight_grouping`. Cut in two, it is no command, and the setting is lost.

```rms
create_object STONE {
  number_of_groups 9999
  number_of_objects 4
  temp_min_distance_group_placement 34
    group_placement_radius 2
    set_tight_grouping
    set_gaia_object_only
  min_distance_group_placement 4
  avoid_forest_zone 3
  terrain_to_place_on GRASS
}
```

**3.** `terrain_to_place_on GRASS` stands below the `}` of `create_object DEER`, outside every block, and there it means nothing. It belongs inside.

```rms
create_object DEER {
  number_of_groups 9999
  number_of_objects 3
  set_gaia_object_only
  temp_min_distance_group_placement 31
  avoid_forest_zone 2
  terrain_to_place_on GRASS
}
```

**4.** The `*/` at the end of this remark is missing, and the remark swallows what comes after it. A later `*/` does not save you, for remarks may stand inside one another, and each needs its own end.

```rms
/* fish */
```

Everything else may stay as it is. Generate the map and see.

---

### 657

> **They ask:** I get the wrong case on some settings.
>
> ```rms
> <OBJECTS_GENERATION>
> #define GNR_CLASSICSCOUT
>
> #define GNR_REGICIDECLASSIC
> #define GNR_6KER
>
> #define GNR_STARTINGGOLD
> #define GNR_STARTINGSTONE
>
> #define GNR_STARTGOLD54M
> #define GNR_STARTSTONE43M
>
> #define GNR_SPLITSTARTGOLDS
> #define GNR_STARTGS_1WBLOCK
>
> #define GNR_RESCLOSE
>
> #define GNR_GIVEHERD_A
> #define GNR_GIVEHERD_B
>
> #define GNR_HERD4CLASSIC_A
> #define GNR_HERD22CLASSIC_B
>
> #define GNR_GIVELURES
> #define GNR_CLASSICLURES
>
> #define GNR_CLASSICPRED
>
> #define GNR_HOMESTRAGGLE
> #define GNR_NORMALBIRDS
>
> #define GNR_STANDARDFISH
>
> #include_drs GeneratingObjects.inc
>
> create_object RELIC
> {
>     if TINY_MAP
>    number_of_objects            5
>    temp_min_distance_group_placement 20
>     elseif SMALL_MAP
>    number_of_objects            5
>    temp_min_distance_group_placement 23
>     else if MEDIUM_MAP
>    number_of_objects            5
>    temp_min_distance_group_placement 26
>     elseif LARGE_MAP
>    number_of_objects            7
>    temp_min_distance_group_placement 29
>     elseif HUGE_MAP
>    number_of_objects            8
>    temp_min_distance_group_placement 33
>     else
>    number_of_objects            999
>    temp_min_distance_group_placement 38
>     endif
>
>    min_distance_to_players     30
>    set_gaia_object_only
>    avoid_forest_zone 1
> if PH_FROZEN
>    terrain_to_place_on LAYER_A
> else
>    terrain_to_place_on LAYER_C
> endif
> }
>
> if INFINITE_RESOURCES
> else
>
> create_object GOLD
> {
>    number_of_objects          3
>    number_of_groups           9999
>    temp_min_distance_group_placement  25 /* down from 28 */
>    group_placement_radius     2
>    set_tight_grouping
>    set_gaia_object_only
>    min_distance_to_players     30
>    avoid_forest_zone 3
>    max_distance_to_other_zones 5
>    actor_area 66
>    actor_area_radius 5
>   if PH_FROZEN
>    terrain_to_place_on LAYER_A
>   else
>    terrain_to_place_on LAYER_C
>   endif
>    min_distance_group_placement  3
> }
>
> create_object STONE
> {
>    number_of_objects          3
>    number_of_groups           9999
>    temp_min_distance_group_placement  36 /* down from 40 */
>    group_placement_radius     2
>    set_tight_grouping
>    set_gaia_object_only
>    min_distance_to_players     30
>    avoid_forest_zone 3
>    max_distance_to_other_zones 5
>    actor_area 67
>    actor_area_radius 5
>    avoid_actor_area 66
>   if PH_FROZEN
>    terrain_to_place_on LAYER_A
>   else
>    terrain_to_place_on LAYER_C
>   endif
>    min_distance_group_placement  3
> }
>
> endif
> ```

**Vitruvius:** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

Here it is as it should be:

```rms
create_object RELIC
{
    if TINY_MAP
   number_of_objects            5
   temp_min_distance_group_placement 20
    elseif SMALL_MAP
   number_of_objects            5
   temp_min_distance_group_placement 23
    elseif MEDIUM_MAP
   number_of_objects            5
   temp_min_distance_group_placement 26
    elseif LARGE_MAP
   number_of_objects            7
   temp_min_distance_group_placement 29
    elseif HUGE_MAP
   number_of_objects            8
   temp_min_distance_group_placement 33
    else
   number_of_objects            999
   temp_min_distance_group_placement 38
    endif

   min_distance_to_players     30
   set_gaia_object_only
   avoid_forest_zone 1
if PH_FROZEN
   terrain_to_place_on LAYER_A
else
   terrain_to_place_on LAYER_C
endif
}
```

I found nothing else wrong in what you sent.

---

### 658

> **They ask:** Can you mend this?
>
> ```rms
> <OBJECTS_GENERATION>
> /* RESOURCES FOR MIDDLE */
> create_object JUNGLE_TREE
> {
>   terrain_to_place_on GRASS2
>   number_of_objects          1
>   number_of_groups           5
>   set_gaia_object_only
>   set_scaling_to_map_size
>   place_on_specific_land_id     190
> }
>
> create_object STONE
> {
>   terrain_to_place_on GRASS2
>   number_of_objects          3
>   number_of_groups           1
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_group_placement  18
>   max_distance_to_other_zones   7
>   place_on_specific_land_id     190
> }
>
> create_object GOLD
> {
>   terrain_to_place_on GRASS2
>   number_of_objects          rnd(2, 5)
>   number_of_groups           2
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_group_placement  18
>   max_distance_to_other_zones   7
>   place_on_specific_land_id     190
> }
>
> /* ****************************************************** */
> <CONNECTION_GENERATION>
> create_connect_teams_lands
> {
>   replace_terrain WATER         SHALLOW
>   replace_terrain MED_WATER     SHALLOW
>   replace_terrain DEEP_WATER    SHALLOW
>
>   terrain_cost    WATER         7
>   terrain_cost    MED_WATER     9
>   terrain_cost    DEEP_WATER    15
>   terrain_cost    GRASS         2
>   terrain_cost    FOREST        7
>   terrain_cost    PINE_FOREST   7
>   terrain_cost    BEACH         7
>   terrain_size    WATER         6       1
>   terrain_size    MED_WATER     6       1
>   terrain_size    DEEP_WATER    6       1
>   terrain_size    GRASS         0       0
>   terrain_size    FOREST        0       0
>   terrain_size    PINE_FOREST   0       0
> }
> ```

**Vitruvius:** The game splits the script at every space, so `rnd(2, 5)` falls in two. Write it in one piece: `rnd(2,5)`.

So it should stand:

```rms
create_object GOLD
{
  terrain_to_place_on GRASS2
  number_of_objects rnd(2,5)
  number_of_groups           2
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_group_placement  18
  max_distance_to_other_zones   7
  place_on_specific_land_id     190
}
```

I have read it, not played it: generate it once and look.

---

### 659

> **They ask:** There are several mistakes in here. Find them all.
>
> > *[Map of 3,304 characters, whole in the lesson itself.]*

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** `set_gaia_object_only` is missing. No player can own FORAGE, so `set_place_for_every_player` needs it beside it, or nothing is placed.

```rms
create_object FORAGE
{
  number_of_objects 9320
  set_place_for_every_player
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 54
  max_distance_to_players 54
  resource_delta -25
}
```

**2.** The value after `number_of_objects` is missing. A word that waits for a number may not stand alone. The number itself is lost, so 9320 is my choice and not my knowledge.

```rms
create_object GOLD
{
  number_of_objects 9320
  set_place_for_every_player
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 55
  max_distance_to_players 55
  resource_delta -700
}
```

**3.** `resource_delta -250` stands below the `}` of `create_object STONE`, outside every block, and there it means nothing. It belongs inside.

```rms
create_object STONE
{
  number_of_objects 9320
  set_place_for_every_player
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 60
  max_distance_to_players 60
  resource_delta -250
}
```

**4.** A `}` has been lost at the end of `create_object GOLD`. Every `{` needs its partner, and here the next command begins while the block is still open.

```rms
create_object GOLD
{
  number_of_objects 9320
  set_place_for_every_player
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 63
  max_distance_to_players 63
  resource_delta -700
}
```

I found nothing else wrong in what you sent. I take for granted that `REED_TREE` is defined in a part you did not send.

---

### 660

> **They ask:** Can you mend this?
>
> ```rms
> <PLAYER_SETUP>
> if CLASSIC
>   #const GROUND1 0
>   #const GROUND2 12
>   #const WOOD 10
>   #const PATCH 9
>   #const TREEE 349
> elseif PINE
>   #const GROUND1 9
>   #const GROUND2 0
>   #const WOOD 19
>   #const PATCH 3
>   #const TREEE 350
> elseif HOT
>   #const GROUND1 6
>   #const GROUND2 9
>   #const WOOD 13
>   #const PATCH 14
>   #const TREEE 351
> elseif LUSH
>   #const GROUND1 12
>   #const GROUND2 0
>   #const WOOD 17
>   #const PATCH 6
>   #const TREEE 414
> elseif COLD
>   #const GROUND1 32
>   #const GROUND2 34
>   #const WOOD 21
>   #const PATCH 33
>   #const TREEE 413
> endif
>
> <LAND_GENERATION>
> base_terrain GROUND2
> create_player_lands
> {
>   land_id 2
>   terrain_type GROUND1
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
>   base_terrain GROUND1
>   number_of_tiles 625
>   number_of_clumps 24
>   set_scale_by_groups
> }
> create_elevation 3
> {
>   base_terrain GROUND2
>   number_of_tiles 2500
>   number_of_clumps 32
>   set_scale_by_groups
> }
> ```

**Vitruvius:** You gave the lands of the players a `land_id`. That cuts the tie between land and player, and `set_place_for_every_player` finds nobody. Take the line out.

So it should stand:

```rms
create_player_lands
{
  terrain_type GROUND1
  land_percent 100
  top_border 22
  bottom_border 22
  right_border 22
  left_border 22
}
```

Everything else may stay as it is. Generate the map and see.

---

### 661

> **They ask:** No error, and yet something is not as I wrote it.
>
> ```rms
> <TERRAIN_GENERATION>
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
> create_terrain DIRT_MUD {
>   base_terrain GRASS
>   land_percent 8
>   number_of_clumps 30
>   terrain_mask 1
> }
> create_terrain DLC_JUNGLEGRASS {
>   base_terrain GRASS
>   land_percent 8
>   number_of_clumps 30
>   terrain_mask 1
> }
>
> /* =================================================================================================== */
> <CONNECTION_GENERATION>
>
> accumulate_connections
>
> create_connect_all_players_land {
>   replace_terrain DLC_DRYGRASS LEAVES
>
>   terrain_size DLC_DRYGRASS 12 0
> }
>
> create_connect_all_players_land {
>   replace_terrain GRASS WATER
>   relpace_terrain JUNGLE WATER
>
>   terrain_cost GRASS 2
>   terrain_cost JUNGLE 2
>   terrain_cost DLC_RAINFOREST 0
>   terrain_cost WATER 1
>   terrain_cost BEACH 15
>
>   terrain_size GRASS 8 0
>   terrain_size JUNGLE 8 0
>   terrain_size WATER 0 0
>   terrain_size SHALLOW 0 1
> }
> ```

**Vitruvius:** `relpace_terrain` is no command; the name is `replace_terrain`. The game says nothing about it: it passes over the word, and the setting is lost.

The piece mended:

```rms
create_connect_all_players_land {
  replace_terrain GRASS WATER
  replace_terrain JUNGLE WATER

  terrain_cost GRASS 2
  terrain_cost JUNGLE 2
  terrain_cost DLC_RAINFOREST 0
  terrain_cost WATER 1
  terrain_cost BEACH 15

  terrain_size GRASS 8 0
  terrain_size JUNGLE 8 0
  terrain_size WATER 0 0
  terrain_size SHALLOW 0 1
}
```

Everything else may stay as it is. Generate the map and see.

---

### 662

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DLC_ACACIAFOREST
> {
>   number_of_objects 5
>   base_terrain                   DLC_SAVANNAH
>   land_percent      2
>   number_of_clumps               23
>   spacing_to_other_terrain_types 6
>   set_scale_by_groups
> }
>
> /* cracked used as a visual mask
>
> create_terrain DLC_QUICKSAND
> {
>   base_terrain                   DLC_CRACKED
>   land_percent      100
>   number_of_clumps               1000
>   spacing_to_other_terrain_types 2
> }
>
> create_terrain DLC_QUICKSAND
> {
>   base_terrain                   DLC_CRACKED
>   land_percent      100
>   number_of_clumps               1000
>   spacing_to_other_terrain_types 2
> }
>
> create_terrain DLC_QUICKSAND
> {
>   base_terrain                   DLC_CRACKED
>   land_percent      100
>   number_of_clumps               1000
>   spacing_to_other_terrain_types 2
> }
>
> create_terrain DLC_CRACKED
> {
>   base_terrain                   DLC_QUICKSAND
>   land_percent      100
>   number_of_tiles 400
>   number_of_clumps               1000
>   terrain_mask 1
> }
>
> create_terrain DLC_CRACKED
> {
>   base_terrain                   DLC_QUICKSAND
>   land_percent      100
>   number_of_clumps               1000
>   terrain_mask 1
> }
>
> create_terrain DLC_CRACKED
> {
>   base_terrain                   DLC_QUICKSAND
>   land_percent      100
>   number_of_clumps               1000
>   terrain_mask 1
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `number_of_objects 5` has no meaning inside `create_terrain`. It belongs in `create_object`. Here the game passes over it, so I took it out.

```rms
create_terrain DLC_ACACIAFOREST
{
  base_terrain                   DLC_SAVANNAH
  land_percent      2
  number_of_clumps               23
  spacing_to_other_terrain_types 6
  set_scale_by_groups
}
```

**2.** The `*/` at the end of this remark is missing, and the remark swallows what comes after it. A later `*/` does not save you, for remarks may stand inside one another, and each needs its own end.

```rms
/* cracked used as a visual mask */
```

**3.** `land_percent` and `number_of_tiles` exclude each other, and `create_terrain DLC_CRACKED` has both. Keep one. I kept the percentage, for that grows with the size of the map.

```rms
create_terrain DLC_CRACKED
{
  base_terrain                   DLC_QUICKSAND
  land_percent      100
  number_of_clumps               1000
  terrain_mask 1
}
```

I found nothing else wrong in what you sent.

---

### 663

> **They ask:** My editor marks a bracket in red, but I do not see why.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DIRT
> {
>   base_terrain GRASS2
>   land_percent 100
>   number_of_clumps 100
>   height_limits 0 5
> }
> create_terrain JUNGLE
> {
>   base_terrain GRASS2
>   land_percent 12
>   number_of_clumps 24
>   set_scale_by_groups
>   set_avoid_player_start_areas
> }
> create_terrain GRASS3
> {
>   base_terrain GRASS2
>   land_percent 8
>   number_of_clumps 24
>   set_scale_by_groups
> }
> create_terrain FUNGUS
> {
>   base_terrain DIRT
>   land_percent 8
>   number_of_clumps 32
>   set_scale_by_groups
> }
> create_terrain DESERT
> {
>   base_terrain DIRT
>   land_percent 8
>   number_of_clumps 24
>   set_scale_by_groups
> }
> }
> create_terrain PALM_DESERT
> {
>   base_terrain DIRT
>   land_percent 1
>   number_of_clumps 16
>   set_scale_by_groups
> }
> create_terrain SHALLOW
> {
>   base_terrain DIRT
>   land_percent 1
>   number_of_clumps 16
>   set_scale_by_groups
>   set_flat_terrain_only
>   height_limits 0 0
> } #define STANDARD_RESOURCES
> ```

**Vitruvius:** Count the braces at `create_terrain DESERT`: one is opened and two are closed.

So it should stand:

```rms
create_terrain DESERT
{
  base_terrain DIRT
  land_percent 8
  number_of_clumps 24
  set_scale_by_groups
}
```

The rest is in order. I take for granted that `FUNGUS` is defined in a part you did not send.

---

### 664

> **They ask:** My map behaves oddly. Is it this part?
>
> > *[Map of 3,384 characters, whole in the lesson itself.]*

**Vitruvius:** Nothing is broken here: every one of the 8 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. If the map still misbehaves, the cause lies in another part: send me that one too.

---

### 665

> **They ask:** Tight or loose? I do not see what I get.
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
>   number_of_objects 4
>   set_tight_grouping
>   set_loose_grouping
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

**Vitruvius:** `set_tight_grouping` and `set_loose_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_tight_grouping`, which stands first; if you want the other, change the word.

So it should stand:

```rms
create_object DORADO {
  number_of_groups 2
  number_of_objects 4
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

### 666

> **They ask:** It works on some settings and not on others.
>
> ```rms
> <OBJECTS_GENERATION>
> /* EXTRA GOLD */
>
> create_object GOLD
> {
>   number_of_groups           4
>   number_of_objects          6
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players       40
>   min_distance_group_placement  9
> }
>
> create_object GOLD
> {
>   number_of_groups           4
>   number_of_objects          6
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players       40
>   min_distance_group_placement  9
> }
>
> if TINY_MAP
> create_object GOLD
> {
>   number_of_groups           4
>   number_of_objects          4
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players       40
>   min_distance_group_placement  9
> }
> endif
>
> if TINY_MAP
> create_object GOLD
> {
>   number_of_groups           4
>   number_of_objects          4
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players       40
>   min_distance_group_placement  9
> }
> endif
>
> if SMALL_MAP
> create_object GOLD
> {
>   number_of_groups           4
>   number_of_objects          6
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players       40
>   min_distance_group_placement  9
> }
> endif
>
> if SMALL_MAP
> create_object GOLD
> {
>   number_of_groups           4
>   number_of_objects          6
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players       40
>   min_distance_group_placement  9
> }
>
> if MEDIUM_MAP
> create_object GOLD
> {
>   number_of_groups           4
>   number_of_objects          6
>   group_variance             1
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players       40
>   min_distance_group_placement  9
> }
> endif
>
> if MEDIUM_MAP
> create_object GOLD
> {
>   number_of_groups           4
>   number_of_objects          6
>   group_variance             1
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players       40
>   min_distance_group_placement  9
> }
> endif
>
> if LARGE_MAP
> create_object GOLD
> {
>   number_of_groups           4
>   number_of_objects          6
>   group_variance             1
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players       40
>   min_distance_group_placement  9
> }
> endif
> ```

**Vitruvius:** `if SMALL_MAP` is opened and never closed: `endif` is missing. Without it the condition goes on, and where it is false the game skips far more than you meant.

The piece mended:

```rms
if SMALL_MAP
create_object GOLD
{
  number_of_groups           4
  number_of_objects          6
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players       40
  min_distance_group_placement  9
}
endif
```

Nothing else here troubles me. Try it in the game.

---

### 667

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> /* *************************************** */
> <TERRAIN_GENERATION>
>
> /* PRIMARY FOREST */
>
> create_terrain JUNGLE
> {
>   base_terrain GRASS
>   spacing_to_other_terrain_types 5
>   land_percent 7
>   number_of_clumps 10
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> /* PRIMARY PATCH */
>
> create_terrain DIRT
> {
>   base_terrain GRASS
>   number_of_clumps 8
>   spacing_to_other_terrain_types 0
>   land_percent 9
>   set_scale_by_size
> }
>
> /* SECONDARY FOREST */
>
> create_terrain PALM_DESERT
> {
>   base_terrain DIRT
>   spacing_to_other_terrain_types 3
>   land_percent 1
>   number_of_clumps 3
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> /*SECONDARY PATCH */
>
> create_terrain GRASS3
> {
>   base_terrain GRASS
>   number_of_clumps 24
>   spacing_to_other_terrain_types 0
>   land_percent 2
>   set_scale_by_size
> }
>
> /* MIXING WATER */
>
> create_terrain MED_WATER
> {
> base_terrain WATER
> number_of_clumps 8
> spacing_to_other_terrain_types 3
> land_percent 1000
> }
>
> create_terrain MED_WATER
> {
> base_terrain WATER
> number_of_clumps 20
> spacing_to_other_terrain_types 3
> land_percent 2
> }
>
> create_terrain DEEP_WATER
> {
> base_terrain MED_WATER
> number_of_clumps 8
> spacing_to_other_terrain_types 3
> land_percent 2
> }
>
> create_terrain DEEP_WATER
> {
> base_terrain MED_WATER
> number_of_clumps 20
> spacing_to_other_terrain_types 1
> land_percent 1
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** Between `/*` and the first word a space is missing. Without it this is no remark to the game.

```rms
/* SECONDARY PATCH */
```

**2.** A percentage cannot pass 100, and here it does. I took the zeros away, which leaves 10. If you meant another share, write that.

```rms
create_terrain MED_WATER
{
base_terrain WATER
number_of_clumps 8
spacing_to_other_terrain_types 3
land_percent 10
}
```

The rest is in order.

---

### 668

> **They ask:** I tidied up my conditions, and now half the map is missing.
>
> > *[Map of 4,255 characters, whole in the lesson itself.]*

**Vitruvius:** The `endif` that belongs to `if FIVE_GENERATION` is gone. Each `if` needs one, however many `elseif` stand between.

Mended:

```rms
if FIVE_GENERATION
  create_land
  {
    terrain_type SPAWN_TERRAIN
    number_of_tiles SPAWN_TILES
    base_size SPAWN_BASE
    other_zone_avoidance_distance SPAWN_AVOIDANCE
    clumping_factor 15
    zone 5

    if 5_PLAYER_GAME
      if EAST_GENERATION
        land_position 61 90
      elseif SOUTH_GENERATION
        land_position 10 61
      elseif WEST_GENERATION
        land_position 39 10
      elseif NORTH_GENERATION
        land_position 90 39
      endif
    elseif 6_PLAYER_GAME
      if EAST_GENERATION
        land_position 68 87
      elseif SOUTH_GENERATION
        land_position 13 68
      elseif WEST_GENERATION
        land_position 32 13
      elseif NORTH_GENERATION
        land_position 87 32
      endif
    elseif 7_PLAYER_GAME
      if EAST_GENERATION
        land_position 73 84
      elseif SOUTH_GENERATION
        land_position 16 73
      elseif WEST_GENERATION
        land_position 27 16
      elseif NORTH_GENERATION
        land_position 84 27
      endif
    elseif 8_PLAYER_GAME
      if EAST_GENERATION
        land_position 77 82
      elseif SOUTH_GENERATION
        land_position 18 77
      elseif WEST_GENERATION
        land_position 23 18
      elseif NORTH_GENERATION
        land_position 82 23
      endif
    endif

    assign_to AT_TEAM -10 0 0
  }
endif
```

The rest is in order. I take for granted that `SPAWN_TERRAIN`, `SPAWN_TILES`, `SPAWN_BASE`, `SPAWN_AVOIDANCE` are defined in a part you did not send.

---

### 669

> **They ask:** Just show me the faulty line and its cure.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain SAVANNAH
> {
> base_terrain MED_WATER
> land_percent 5
> number_of_clumps 10
> spacing_to_other_terrain_types 1
> set_avoid_player_start_areas
> }
>
> create_terrain WATER
> {
> base_terrain MEDWATER
> land_percent 100
> number_of_clumps 100
> spacing_to_other_terrain_types 0
> set_avoid_player_start_areas
> }
>
> create_terrain WATER
> {
> base_terrain DEEP_WATER
> land_percent 100
> number_of_clumps 100
> spacing_to_other_terrain_types 0
> set_avoid_player_start_areas
> }
>
> create_terrain ACACIA_FOREST
> {
> base_terrain SAVANNAH
> land_percent 10
> number_of_clumps 20
> spacing_to_other_terrain_types 3
> set_avoid_player_start_areas
> }
>
> create_terrain DIRT4
> {
> base_terrain SAVANNAH
> land_percent 3
> number_of_clumps 36
> spacing_to_other_terrain_types 0
> }
>
> create_terrain MED_WATER
> {
> base_terrain WATER
> number_of_clumps 10
> spacing_to_other_terrain_types 2
> land_percent 40
> }
>
> create_terrain DEEP_WATER
> {
> base_terrain MED_WATER
> number_of_clumps 6
> spacing_to_other_terrain_types 6
> land_percent 20
> }
>
> /* =================================================================================================== */
> <OBJECTS_GENERATION>
>
> create_object VILLAGER
> {
>   set_place_for_every_player
>   min_distance_to_players       1
>   max_distance_to_players       3
>   set_circular_placement
> }
> ```

**Vitruvius:** Wrong:

```rms
base_terrain MEDWATER
```

Right:

```rms
base_terrain MED_WATER
```

There is no `MEDWATER`. The name is `MED_WATER`. The game does not complain of a name it does not know, so you only see it on the map.

---

### 670

> **They ask:** I write comments the way I know from programming. Is that all right here?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain PLACEHOLDER_2 { base_terrain PLACEHOLDER_1 land_percent 100 number_of_clumps 9320 }
> /* player starting forests  x3 */
> create_terrain PLACEHOLDER_1 { base_terrain LAND_B number_of_clumps 1 land_percent 100 }
> create_terrain FOREST_A { base_terrain PLACEHOLDER_1 number_of_clumps 3 number_of_tiles 150 spacing_to_other_terrain_types 2 set_avoid_player_start_areas 15 }
> create_terrain PLACEHOLDER_2 { base_terrain PLACEHOLDER_1 land_percent 100 number_of_clumps 9320 }
> create_terrain PLACEHOLDER_2 { base_terrain PLACEHOLDER_1 land_percent 100 number_of_clumps 9320 }
> /* player starting forests  x4 */
> create_terrain PLACEHOLDER_1 { base_terrain LAND_B number_of_clumps 1 land_percent 100 }
> create_terrain FOREST_A { base_terrain PLACEHOLDER_1 number_of_clumps 3 number_of_tiles 150 spacing_to_other_terrain_types 2 set_avoid_player_start_areas 15 }
> create_terrain PLACEHOLDER_2 { base_terrain PLACEHOLDER_1 land_percent 100 number_of_clumps 9320 }
> create_terrain PLACEHOLDER_2 { base_terrain PLACEHOLDER_1 land_percent 100 number_of_clumps 9320 }
> /* player starting forests  x5 */
> create_terrain PLACEHOLDER_1 { base_terrain LAND_B number_of_clumps 1 land_percent 100 }
> create_terrain FOREST_A { base_terrain PLACEHOLDER_1 number_of_clumps 3 number_of_tiles 150 spacing_to_other_terrain_types 2 set_avoid_player_start_areas 15 }
> create_terrain PLACEHOLDER_2 { base_terrain PLACEHOLDER_1 land_percent 100 number_of_clumps 9320 }
> create_terrain PLACEHOLDER_2 { base_terrain PLACEHOLDER_1 land_percent 100 number_of_clumps 9320 }
> // player starting forests  x6
> create_terrain PLACEHOLDER_1 { base_terrain LAND_B number_of_clumps 1 land_percent 100 }
> ```

**Vitruvius:** That is a remark as C or XS writes it. Here only `/* ... */` is one, with spaces inside the marks.

So it should stand:

```rms
/* player starting forests  x6 */
```

The rest is in order. I take for granted that `PLACEHOLDER_2`, `PLACEHOLDER_1`, `LAND_B`, `FOREST_A` are defined in a part you did not send.

---

### 671

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <PLAYER_SETUP>
> start_random
> percent_chance 80
>     #define OAK
> percent_chance 50
>     #define PINE
> end_random
>
> if OAK
>   #const GROUND2 = 0
>   #const WOODS2 10
>   #const PATCH2 6
> elseif PINE
>   #const GROUND2 9
>   #const WOODS2 19
>   #const PATCH2 3
> endif
>
> <LAND_GENERATION>
> base_terrain WOODS2
> create_player_lands
> {
>   terrain_type GROUND2
>   land_percent 100
>   top_border 5
>   bottom_border 5
>   right_border 5
>   left_border 5
>   base_size 12
> }
>
> create_terrain DESERT
> {
>   base_terrain GROUND2
>   land_percent 100
> if TINY_MAP
>     spacing_to_other_terrain_types 10
> elseif SMALL_MAP
>     spacing_to_other_terrain_types 12
> elseif MEDIUM_MAP
>     spacing_to_other_terrain_types 14
> elseif LARGE_MAP
>     spacing_to_other_terrain_types 16
> elseif HUGE_MAP
>     spacing_to_other_terrain_types 18
> elseif GIGANTIC_MAP
>     spacing_to_other_terrain_types 20
> endif
>
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** The chances add up to 130. Only the first 99 count, so what stands last is drawn less often than you wrote, or never. Together they should make 100, so I lowered the first of them.

```rms
start_random
percent_chance 50
    #define OAK
percent_chance 50
    #define PINE
end_random
```

**2.** `#const` takes no `=`. Only spaces stand between the name and its number.

```rms
#const GROUND2 0
```

**3.** `create_terrain DESERT` has no business in the section before it. Its own heading, `<TERRAIN_GENERATION>`, has been lost.

```rms
<TERRAIN_GENERATION>
create_terrain DESERT
{
  base_terrain GROUND2
  land_percent 100
if TINY_MAP
    spacing_to_other_terrain_types 10
elseif SMALL_MAP
    spacing_to_other_terrain_types 12
elseif MEDIUM_MAP
    spacing_to_other_terrain_types 14
elseif LARGE_MAP
    spacing_to_other_terrain_types 16
elseif HUGE_MAP
    spacing_to_other_terrain_types 18
elseif GIGANTIC_MAP
    spacing_to_other_terrain_types 20
endif

}
```

I have read it, not played it: generate it once and look.

---

[Next page](wounds_v1_24.md)
