# Bug and cure: real maps, broken and mended, page 11 of 34

### 301

> **They ask:** My random part has swallowed what comes after it.
>
> ```rms
> <LAND_GENERATION>
> create_player_lands
> {
>   terrain_type GRASS
>     land_percent 90
>   base_size 11
> if TINY_MAP
>   base_size 10
> elseif HUGE_MAP
>   base_size 10
> endif
>
>     left_border 20
>     right_border 20
> start_random
> percent_chance 50
>   other_zone_avoidance_distance 4
> percent_chance 50
>       other_zone_avoidance_distance 5
> end_random
>
>   set_zone_by_team
>   border_fuzziness 9
> if TINY_MAP
> start_random
> percent_chance 65 /* Removes the river on the main island */
>     zone 1
> percent_chance 35
> end_random
>
> elseif SMALL_MAP
> start_random
> percent_chance 40
>     zone 1
> percent_chance 60
> end_random
>
> elseif MEDIUM_MAP
> start_random
> percent_chance 40
>     zone 1
> percent_chance 60
>
> elseif LARGE_MAP
> start_random
> percent_chance 40
>     zone 1
> percent_chance 60
> end_random
>
> elseif HUGE_MAP
> start_random
> percent_chance 70
>     zone 1
> percent_chance 30
> end_random
>
> endif
>
> if GIGANTIC_MAP
>   zone 0
> endif
>
> }
>
> create_land
> {
>     terrain_type GRASS3
>     land_percent 25
>     right_border 90
>     left_border 0
>     top_border 0
>     bottom_border 0
>     border_fuzziness 15
>     clumping_factor 5
> }
>
> create_land
> {
>     terrain_type GRASS3
>     land_percent 25
>     right_border 0
>     left_border 90
>     top_border 0
>     bottom_border 0
>     border_fuzziness 15
>     clumping_factor 5
> }
> ```

**Vitruvius:** The `end_random` that belongs to `start_random` is gone. Each `start_random` needs one after its last chance.

The piece mended:

```rms
create_player_lands
{
  terrain_type GRASS
    land_percent 90
  base_size 11
if TINY_MAP
  base_size 10
elseif HUGE_MAP
  base_size 10
endif

    left_border 20
    right_border 20
start_random
percent_chance 50
  other_zone_avoidance_distance 4
percent_chance 50
      other_zone_avoidance_distance 5
end_random

  set_zone_by_team
  border_fuzziness 9
if TINY_MAP
start_random
percent_chance 65 /* Removes the river on the main island */
    zone 1
percent_chance 35
end_random

elseif SMALL_MAP
start_random
percent_chance 40
    zone 1
percent_chance 60
end_random

elseif MEDIUM_MAP
start_random
percent_chance 40
    zone 1
percent_chance 60
end_random

elseif LARGE_MAP
start_random
percent_chance 40
    zone 1
percent_chance 60
end_random

elseif HUGE_MAP
start_random
percent_chance 70
    zone 1
percent_chance 30
end_random

endif

if GIGANTIC_MAP
  zone 0
endif

}
```

I have read it, not played it: generate it once and look.

---

### 302

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain VODA
> {
>   base_terrain                   LAYER_C
>   spacing_to_other_terrain_types 1
>   land_percent                   100
>   number_of_clumps               1000
> }
>
> create_terrain VODA
> {
>   base_terrain                   LAYER_C
>   spacing_to_other_terrain_types 1
>   land_percent                   100
>   number_of_clumps               1000
> }
>
> create_terrain VODA
> {
>   base_terrain                   LAYER_C
>   spacing_to_other_terrain_types 1
>   land_percent                   100
>   number_of_clumps               1000
> }
>
> create_terrain VODA
> {
>   base_terrain                   LAYER_C
>   spacing_to_other_terrain_types 1
>   land_percent                   100
>   number_of_clumps               1000
> }
>
> create_terrain VODA
> {
>   base_terrain                   LAYER_C
>   spacing_to_other_terrain_types 1
>   land_percent                   100
>   number_of_clumps               1000
> }
>
> create_terrain LAYER_B
> {
>   base_terrain                   LAYER_C
>   Spacing_To_Other_Terrain_Types 1
>   land_percent                   100
>   number_of_clumps               1000
> }
>
> create_terrain LAYER_B
> {
>   base_terrain                   LAYER_C
>   spacing_to_other_terrain_types 1
>   land_percent                   100
>   number_of_clumps
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** Commands are written in small letters only. `Spacing_To_Other_Terrain_Types` is not the same word as `spacing_to_other_terrain_types`, so the game does not know it.

```rms
create_terrain LAYER_B
{
  base_terrain                   LAYER_C
  spacing_to_other_terrain_types 1
  land_percent                   100
  number_of_clumps               1000
}
```

**2.** `number_of_clumps` stands there without its number. It needs one. Which you had, I cannot see; I wrote 1000, so change it if you meant another.

```rms
create_terrain LAYER_B
{
  base_terrain                   LAYER_C
  spacing_to_other_terrain_types 1
  land_percent                   100
  number_of_clumps               1000
}
```

Nothing else here troubles me. Try it in the game.

---

### 303

> **They ask:** Read this and tell me what the game will stumble over.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain ROAD
> {
>   base_terrain                   DIRT2
>   spacing_to_other_terrain_types 3
>   land_percent                   100
>   number_of_clumps               1000
> }
>
> create_terrain DIRT3
> {
>   base_terrain                   DIRT2
>   land_percent                   100
>   number_of_clumps               1000
> terrain_mask 1
> }
>
> create_terrain DIRT2
> {
>   base_terrain                   ROAD
>   land_percent                   100
>   number_of_clumps               1000
> }
>
> create_terrain DIRT2
> {
>   base_terrain                   ROAD
>   land_percent                   100
>   number_of_clumps               1000
> }
>
> create_terrain DIRT
> {
>   base_terrain                   DIRT3
>   land_percent                   9
>   number_of_clumps               16
> terrain_mask 2
> }
>
> /* ****************************************************** */
>
> <OBJECTS_GENERATION>
>
> #define GNR_NORMALTC
> #define GNR_STARTVILLS
> #define GNR_CLASSICSCOUT
> #define GNR_REGICIDECLASSIC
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
> #const HUNTABLE 65
>
> #define GNR_GIVEHUNT
> #define GNR_HUNT6MODERN
>
> #const LURABLE_A 1301
> #const LURABLE_B 1301
>
> #define GNR_GIVELURES
> #define GNR_CLASSICLURES
>
> #define GNR_STARTINGGOLD
> #define GNR_STARTINGSTONE
> #define GNR_STARTGOLD66M
> #define GNR_STARTSTONE44M
> #define GNR_STARTGS_3WBLOCK
>
> #define GNR_FARGMODERN_GIVE
> #define GNR_FARSMODERN_GIVE
> #define GNR_FARG_AVOID20PL
> #define GNR_FARS_AVOID20PL
> #define GNR_FARS_GENEROUS
> #define GNR_FARG_GENEROUS
>
> const KERICEK 59
> #define GNR_6KER
>
> /* modern predator placement */
> #define GNR_MODERNMAPPRED
> #define GNR_MODERNMP_30LIMIT
> #define GNR_MODERNMP_60TEMP
> #define GNR_MODERNMP_40PLAVOID
>
> #include_drs GeneratingObjects.inc
>
> create_object RELIC
> {
>   number_of_objects 1
>   number_of_groups 150
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 25
>   temp_min_distance_group_placement 79
> }
>
> if EMPIRE_WARS
> else
>
> create_object JUNGLETREE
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
> create_object JUNGLETREE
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
> ```

**Vitruvius:** The `#` is missing. Without it `const` is no word of this language, and the name gets no number.

Put this in its place:

```rms
#const KERICEK 59
```

I found nothing else wrong in what you sent.

---

### 304

> **They ask:** Please check this before I share the map.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object FORAGE
> {
> number_of_objects 6
> group_placement_radius 3
> set_tight_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 12
> max_distance_to_players 17
> min_distance_group_placement 6
> }
>
> create_object FORAGE
> {
> number_of_objects 6
> group_placement_radius 3
> set_tight_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 12
> max_distance_to_players 17
> min_distance_group_placement 6
> }
>
> create_object GOLD
> {
> number_of_objects 7
> group_placement_radius 3
> set_tight_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 13
> max_distance_to_players 16
> min_distance_group_placement 8
> max_distance_to_other_zones 7
> }
>
> create_object GOLD
> {
> number_of_objects 4
> group_placement_radius 3
> set_tight_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 19
> max_distance_to_players 26
> min_distance_group_placement 9
> max_distance_to_other_zones 7
> }
>
> create_object GOLD
> {
> number_of_objects 4
> group_placement_radius 3
> set_tight_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 26
> max_distance_to_players 32
> min_distance_group_placement 9
> max_distance_to_other_zones 7
> }
>
> create_object STONE
> {
> number_of_objects 5
> group_placement_radius 3
> set_tight_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 14
> max_distance_to_players 19
> min_distance_group_placement 8
> max_distance_to_other_zones 7
> }
>
> create_object STONE
> {
> number_of_objects 4
> group_placement_radius 3
> set_tight_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 22
> max_distance_to_players 29
> min_distance_group_placement 9
> max_distance_to_other_zones 7
> }
>
> create_object GOLD
> {
> number_of_objects 3
> number_of_groups 2
> group_placement_radius 2
> set_tight_grouping
> set_gaia_object_only
> min_distance_to_players 40
> set_scaling_to_map_size
> temp_min_distance_group_placement 25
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
> min_distance_to_players 40
> set_scaling_to_map_size
> temp_min_distance_group_placement 25
> min_distance_group_placement 12
> }
>
> create_object JAGUAR
> {
> number_of_objects 2
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 33
> max_distance_to_players 45
> temp_min_distance_group_placement 15
> }
> ```

**Vitruvius:** I find no fault in it: every one of the 10 blocks is closed, and every command is spelled rightly and stands where it belongs. Whether it plays well is another question, and that one the game must answer.

---

### 305

> **They ask:** My random part has swallowed what comes after it.
>
> ```rms
> <PLAYER_SETUP>
> random_placement #define GIGA_PACK4 #define AOFE_BUDAPEST
>
> /* ****************************************************** */
>
> /* Forgotten Empires - Budapest (ver. Jan 23rd 2013) */
>
> #include_drs random_map.def 54000
>
> /* ************************************ */
> <LAND_GENERATION>
>
> base_terrain GRASS
>
> create_player_lands
> {
>      terrain_type GRASS
>      land_percent 10
>      base_size 14
>      border_fuzziness 15
>      clumping_factor 5
>      left_border 11
>      right_border 11
>      top_border 11
>      bottom_border 11
>      zone 8
> }
>
> create_player_lands
> {
>      terrain_type GRASS
>      land_percent 10
>      base_size 14
>      border_fuzziness 15
>      clumping_factor 5
>      left_border 11
>      right_border 11
>      top_border 11
>      bottom_border 11
>      zone 8
> }
>
> create_land
> {
>   terrain_type  WATER
>   land_percent                     100
>   left_border                      85
>   right_border                     0
> start_random
> percent_chance 20
>   top_border                       38
>   bottom_border                    18
> percent_chance 20
>   top_border                       17
>   bottom_border                    38
> percent_chance 20
>   top_border                       22
>   bottom_border                    38
> percent_chance 20
>   top_border                       38
>   bottom_border                    18
> percent_chance 20
>   top_border                       38
>   bottom_border                    18
>
>   base_size                        1
>   border_fuzziness                 15
>   clumping_factor                  15
> }
>
> create_land
> {
>   terrain_type  WATER
>   land_percent                     100
>   left_border                      0
>   right_border                     85
> start_random
> percent_chance 20
>   top_border                       38
>   bottom_border                    22
> percent_chance 20
>   top_border                       19
>   bottom_border                    38
> percent_chance 20
>   top_border                       20
>   bottom_border                    38
> percent_chance 20
>   top_border                       38
>   bottom_border                    18
> percent_chance 20
>   top_border                       38
>   bottom_border                    17
> end_random
>
>   base_size                        1
>   border_fuzziness                 15
>   clumping_factor                  15
> }
>
> create_land
> {
>   terrain_type  WATER
>   land_percent                     100
> start_random
> percent_chance 20
>   left_border         17
>   right_border         38
> percent_chance 20
>   left_border         16
>   right_border         38
> percent_chance 20
>   left_border         18
>   right_border         38
> percent_chance 20
>   left_border         38
>   right_border         18
> percent_chance 20
>   left_border         38
>   right_border         20
> end_random
>
>   top_border                       85
>   bottom_border                    0
>   base_size                        1
>   border_fuzziness                 15
>   clumping_factor                  15
> }
> ```

**Vitruvius:** `start_random` is opened and never closed: `end_random` is missing. Without it the lots do not end where you meant.

The piece mended:

```rms
create_land
{
  terrain_type  WATER
  land_percent                     100
  left_border                      85
  right_border                     0
start_random
percent_chance 20
  top_border                       38
  bottom_border                    18
percent_chance 20
  top_border                       17
  bottom_border                    38
percent_chance 20
  top_border                       22
  bottom_border                    38
percent_chance 20
  top_border                       38
  bottom_border                    18
percent_chance 20
  top_border                       38
  bottom_border                    18
end_random

  base_size                        1
  border_fuzziness                 15
  clumping_factor                  15
}
```

I found nothing else wrong in what you sent.

---

### 306

> **They ask:** The name I defined is not known further down.
>
> ```rms
> <LAND_GENERATION>
> create_land
> {
>   terrain_type                     ROAD
> number_of_tiles      12
> base_size                        1
> if MAPSIZE_TINY
> base_elevation 5
> elseif MAPSIZE_SMALL
> base_elevation 5
> elseif MAPSIZE_MEDIUM
> base_elevation 5
> else
> base_elevation 7
> endif
> land_position 50 50
> zone 4
> }
>
> create_land
> {
>   terrain_type                    DLC_DESERTGRAVEL
>   number_of_tiles 12
>   land_position 50 50
>   base_size                        0
>   zone 4
> if MAPSIZE_TINY
> base_elevation 5
> elseif MAPSIZE_SMALL
> base_elevation 5
> elseif MAPSIZE_MEDIUM
> base_elevation 5
> else
> base_elevation 7
> endif
> }
>
> /* center land */
>
> /* proper landing for bases */
>
> #const TEREN_A 12
> const TEREN_B 25
> #const TEREN_C 12
> #const TEREN_D 25
> #const TEREN_E 5
> ```

**Vitruvius:** The `#` is missing. Without it `const` is no word of this language, and the name gets no number.

Mended:

```rms
#const TEREN_B 25
```

The rest of the piece is sound. The game has the last word.

---

### 307

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <PLAYER_SETUP>
>   #include_drs includes/gaia_civilisation.inc
>
>   #define WATER_DEFAULT
>   #include_drs includes/water_preset.inc
>   water_definition WD_SWAMP
>
>   random_placement
>
>   effect_amount GAIA_UPGRADE_UNIT TREE_AUTUMN TREE_MAPLE_AUTUMN 0
>
>   if CONFINED_SETUP
>     #const CONFINED_INCREASE 1.2
>   else
>     #const CONFINED_INCREASE = 1
>   endif
>
> <LAND_GENERATION>
>   base_terrain BASE_FOREST_TRANSITION_A
>   enable_waves 0
>
>   create_land
>   {
>     terrain_type INNER_TERRAIN
>     land_percent 100
>     top_border 28
>     bottom_border 28
>     left_border 28
>     right_border 28
>     land_position 50 50
>     land_id 420
>   }
>
>   create_player_lands
>   {
>     terrain_type INNER_TERRAIN
>     number_of_tiles 0
>     base_size 0
>     clumping_factor 15
>
>     if MAPSIZE_MINI
>       circle_radius 10
>     else if MAPSIZE_TINY
>       circle_radius 10
>     elseif MAPSIZE_SMALL
>       circle_radius 12
>     elseif MAPSIZE_MEDIUM
>       circle_radius 13
>     elseif MAPSIZE_NORMAL
>       circle_radius 15
>     elseif MAPSIZE_LARGE
>       circle_radius 16
>     elseif MAPSIZE_HUGE
>       circle_radius 17
>     elseif MAPSIZE_GIANT
>       circle_radius 17
>     elseif MAPSIZE_MASSIVE
>       circle_radius 18
>     elseif MAPSIZE_ENORMOUS
>       circle_radius 18
>     elseif MAPSIZE_COLOSSAL
>       circle_radius 18
>     elseif MAPSIZE_INCREDIBLE
>       circle_radius 19
>     elseif MAPSIZE_MONSTROUS
>       circle_radius 19
>     elseif MAPSIZE_LUDICROUS
>       circle_radius 20
>     endif
>   }
>
>   create_land
>   {
>     terrain_type CORNER_EDGE
>     land_percent 100
>     base_size 2
>     top_border -10
>     left_border 80
>     right_border -10
>     bottom_border 80
>     border_fuzziness 3
>     land_position 90 10
>   }
>
>   create_land
>   {
>     terrain_type CORNER_EDGE
>     land_percent 100
>     base_size 2
>     top_border 80
>     left_border -10
>     right_border 80
>     bottom_border -10
>     border_fuzziness 3
>     land_position 10 90
>   }
>
>   create_land
>   {
>     terrain_type CORNER_EDGE
>     land_percent 100
>     base_size 2
>     top_border 80
>     left_border 80
>     right_border -10
>     bottom_border -10
>     border_fuzziness 3
>     land_position 90 90
>   }
>
>   create_land
>   {
>     terrain_type CORNER_EDGE
>     land_percent 100
>     base_size 2
>     top_border -10
>     left_border -10
>     right_border 80
>     bottom_border 80
>     border_fuzziness 3
>     land_position 10 10
>   }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `#const` takes no `=`. Only spaces stand between the name and its number.

```rms
#const CONFINED_INCREASE 1
```

**2.** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

```rms
create_player_lands
{
  terrain_type INNER_TERRAIN
  number_of_tiles 0
  base_size 0
  clumping_factor 15

  if MAPSIZE_MINI
    circle_radius 10
  elseif MAPSIZE_TINY
    circle_radius 10
  elseif MAPSIZE_SMALL
    circle_radius 12
  elseif MAPSIZE_MEDIUM
    circle_radius 13
  elseif MAPSIZE_NORMAL
    circle_radius 15
  elseif MAPSIZE_LARGE
    circle_radius 16
  elseif MAPSIZE_HUGE
    circle_radius 17
  elseif MAPSIZE_GIANT
    circle_radius 17
  elseif MAPSIZE_MASSIVE
    circle_radius 18
  elseif MAPSIZE_ENORMOUS
    circle_radius 18
  elseif MAPSIZE_COLOSSAL
    circle_radius 18
  elseif MAPSIZE_INCREDIBLE
    circle_radius 19
  elseif MAPSIZE_MONSTROUS
    circle_radius 19
  elseif MAPSIZE_LUDICROUS
    circle_radius 20
  endif
}
```

I found nothing else wrong in what you sent. I take for granted that `TREE_AUTUMN`, `BASE_FOREST_TRANSITION_A`, `INNER_TERRAIN`, `CORNER_EDGE` are defined in a part you did not send.

---

### 308

> **They ask:** I want 998 to 1001 of these by lot, and it does not work.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object CROCODILE
> {
>   number_of_groups 30
>   set_loose_grouping
>   number_of_objects 1
>   set_gaia_object_only
>   temp_min_distance_group_placement 60
>   min_distance_to_players 60
>   set_circular_placement
> }
>
> create_object DORADO
> {
>   number_of_objects 999
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>   temp_min_distance_group_placement 8
> }
>
> create_object SHORE_FISH
> {
>   number_of_objects 999
>   set_scaling_to_map_size
>   temp_min_distance_group_placement 15
>   set_gaia_object_only
> }
>
> create_object AFROBOULDER_A
> {
>   number_of_objects 999
>   set_scaling_to_map_size
>   temp_min_distance_group_placement 160
>   set_gaia_object_only
>   min_distance_to_players 25
>   set_circular_placement
>   terrain_to_place_on SAVANNAH
> }
>
> create_object AFROBOULDER_B
> {
>   number_of_objects 999
>   set_scaling_to_map_size
>   temp_min_distance_group_placement 160
>   set_gaia_object_only
>   min_distance_to_players 25
>   set_circular_placement
>   terrain_to_place_on SAVANNAH
> }
>
> create_object AFROBOULDER_C
> {
>   number_of_objects rnd(998, 1001)
>   set_scaling_to_map_size
>   temp_min_distance_group_placement 160
>   set_gaia_object_only
>   min_distance_to_players 25
>   set_circular_placement
>   terrain_to_place_on SAVANNAH
> }
> ```

**Vitruvius:** The game splits the script at every space, so `rnd(998, 1001)` falls in two. Write it in one piece: `rnd(998,1001)`.

Mended:

```rms
create_object AFROBOULDER_C
{
  number_of_objects rnd(998,1001)
  set_scaling_to_map_size
  temp_min_distance_group_placement 160
  set_gaia_object_only
  min_distance_to_players 25
  set_circular_placement
  terrain_to_place_on SAVANNAH
}
```

Everything else may stay as it is. Generate the map and see. I take for granted that `CROCODILE`, `AFROBOULDER_A`, `SAVANNAH`, `AFROBOULDER_B`, `AFROBOULDER_C` are defined in a part you did not send.

---

### 309

> **They ask:** Just show me the faulty line and its cure.
>
> > *[Map of 3,285 characters, whole in the lesson itself.]*

**Vitruvius:** Wrong:

```rms
number_of_itles 0
```

Right:

```rms
number_of_tiles 0
```

In `create_land` the word `number_of_itles` is misspelt. It should be `number_of_tiles`. There is no error message for this, so the line simply does nothing.

---

### 310

> **They ask:** Read this and tell me what the game will stumble over.
>
> ```rms
> <PLAYER_SETUP>
> /* ****************************************************** */
>
> start_random
>   percent_chance 100 #define SY_SAHARA
>
> /* ****************************************************** */
>
>   if SY_SAHARA
>
> /* ****************************************************** */
>
> #const GROUND 6 /* dirt1 */
> #const WOODS 13 /* palm */
> #const MIDTERR 14 /* desert */
> #const PATCH 9 /* more grass less dirt */
>
> ai_info_map_type ARABIA 0 0 0
>
> <LAND_GENERATION>
> base_terrain GROUND
> create_player_lands
> {
>   terrain_type GROUND
>   left_border 1
>   right_border 1
>   top_border 1
>   bottom_border 1
>   land_percent 25
>   base_size 9
>   other_zone_avoidance_distance 35
> }
> create_land /* middle */
> {
>   terrain_type MIDTERR
>   land_percent 50
>   left_border 20
>   right_border 20
>   top_border 20
>   bottom_border 20
>   zone 1
> }
> <ELEVATION_GENERATION>
> create_elevation 1
> {
>   base_terrain MIDTERR
>   number_of_tiles 625
>   number_of_clumps 24
>   set_scale_by_groups
> }
> create_elevation 3
> {
>   base_terrain MIDTERR
>   number_of_tiles 625
>   number_of_clumps 24
>   set_scale_by_groups
> }
> create_elevation 5
> {
>   base_terrain MIDTERR
>   number_of_tiles 625
>   number_of_clumps 24
>   set_scale_by_groups
> }
>
> <TERRAIN_GENERATION>
> create_terrain WOODS
> {
>   set_flat_terrain_only
>   base_terrain MIDTERR
>   land_percent 1
>   number_of_clumps 6
>   set_scale_by_groups
> }
> create_terrain WOODS
> {
>   base_terrain GROUND
>   land_percent 12
>   number_of_clumps 12
>   set_scale_by_groups
>   set_avoid_player_start_areas
> }
> create_terrain PATCH
> {
>   base_terrain GROUND
>   land_percent 8
>   number_of_clumps 16
>   set_scale_by_size
> }
> create_terrain GROUND
> {
>   base_terrain MIDTERR
>   land_percent 8
>   number_of_clumps 24
>   set_scale_by_groups
> }
>
> endif
> ```

**Vitruvius:** `start_random` is opened and never closed: `end_random` is missing. Without it the lots do not end where you meant.

So it should stand:

```rms
start_random
  percent_chance 100 #define SY_SAHARA
end_random
```

The rest is in order.

---

### 311

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <PLAYER_SETUP>
> effect_amount SET_ATTRIBUTE TREE_STUMP ATTR_DEAD_ID 413 /* snow pine tree
>
> <LAND_GENERATION>
> base_terrain GRASS
> create_player_lands
> {
>   land_id 4
>     terrain_type GRASS
>     number_of_tiles 100
>   base_size 22
>   circle_radius 40 0
> }
>
> <TERRAIN_GENERATION>
> create_terrain FOREST
> {
>   base_terrain GRASS
>   land_percent 100
>   number_of_clumps 9320
>   set_avoid_player_start_areas
> }
>
> create_terrain LEAVES
> {
>   base_terrain GRASS
>   land_percent 100
>   number_of_clumps 9320
>   spacing_to_other_terrain_types 4
> }
>
> create_terrain FOREST
> {
>   base_terrain GRASS
>   land_percent 100
>   number_of_tiles 200
>   number_of_clumps 9320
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
>   set_place_for_every_player
>   find_closest
> }
>
> if REGICIDE
> create_object KING
> {
>   set_place_for_every_player
>   find_closest
> }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** The `*/` at the end of this remark is missing, and the remark swallows what comes after it. A later `*/` does not save you, for remarks may stand inside one another, and each needs its own end.

```rms
/* snow pine tree */
```

**2.** `land_id` inside `create_player_lands` is the cause. A land with an id no longer counts as the land of a player, so what is placed with `set_place_for_every_player` is not placed, the Town Centers too. Give ids only to lands made with `create_land`.

```rms
create_player_lands
{
    terrain_type GRASS
    number_of_tiles 100
  base_size 22
  circle_radius 40 0
}
```

**3.** You give the size of `create_terrain FOREST` twice, once in percent and once in tiles. Only one of them may stand there.

```rms
create_terrain FOREST
{
  base_terrain GRASS
  land_percent 100
  number_of_clumps 9320
}
```

**4.** The `endif` that belongs to `if REGICIDE` is gone. Each `if` needs one, however many `elseif` stand between.

```rms
if REGICIDE
create_object KING
{
  set_place_for_every_player
  find_closest
}
endif
```

Everything else may stay as it is. Generate the map and see. I take for granted that `TREE_STUMP` is defined in a part you did not send.

---

### 312

> **They ask:** This is out of a real map, and I spoiled it. Find out how.
>
> ```rms
> <OBJECTS_GENERATION>
> #define GNR_FARG_AVOID20PL
> #define GNR_FARS_AVOID20PL
> #define GNR_FARS_GENEROUS
> #define GNR_FARG_GENEROUS
>
> #const KERICEK 59
>
> #define GNR_6KER
>
> #const STRAGGLER 1146
> #define GNR_HOMESTRAGGLE
>
> #include_drs GeneratingObjects.inc
>
> create_object RELIC
> {
>   number_of_objects 1
>   number_of_groups 150
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 25
>   temp_min_distance_group_placement 79
> }
>
> /* Captain Fin*/
>
> create_object TUNA
> {
>   number_of_objects 999
>      set_scaling_to_map_size
>      temp_min_distance_group_placement 18
>  min_distance_group_placement 8
>    max_distance_to_other_zones 4
>      set_gaia_object_only
> }
>
> create_object SALMON
> {
>   number_of_objects 999
>      set_scaling_to_map_size
>      temp_min_distance_group_placement 14
> min_distance_group_placement 8
>    max_distance_to_other_zones 4
>      set_gaia_object_only
> }
> ```

**Vitruvius:** Before `*/` a space is missing. The mark must stand alone, or the remark never ends.

Put this in its place:

```rms
/* Captain Fin */
```

The rest is in order.

---

### 313

> **They ask:** Please check this before I share the map.
>
> > *[Map of 4,665 characters, whole in the lesson itself.]*

**Vitruvius:** This piece is sound: every one of the 36 blocks is closed, and every command is spelled rightly and stands where it belongs. I take for granted that `MONGOLIA_TRANSITION`, `MONGOLIA_TERRAIN`, `KOREA_TERRAIN`, `KOREA_TRANSITION` are defined in a part you did not send. Whether it plays well is another question, and that one the game must answer.

---

### 314

> **They ask:** What is wrong in this part of my map?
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
> random_placement #define GIGA_PACK12 #define MFO_DOUBLEMEDI
>
> /* ****************************************************** */
>
> <LAND_GENERATION>
> base_terrain GRASS
>
> create_land
> {
>   terrain_type WATER
>   land_percent 80
>   left_border 15
>   right_border 20
>   top_border 15
>   bottom_border 20
>   border_fuzziness 40
>   other_zone_avoidance_distance 2
>   zone 16
> }
>
> create_player_lands
> {
>   terrain_type GRASS
>   land_percent 15
>   base_size 7
>   zone 1
>   other_zone_avoidance_distance 5
>   border_fuzziness 10
> }
> create_player_lands
> {
>   terrain_type GRASS
>   land_percent 15
>   base_size 7
>   zone 1
>   other_zone_avoidance_distance 5
>   border_fuzziness 10
> }
>
> /* ************************************************ */
>
> create_terrain MED_WATER
> {
> base_terrain WATER
> number_of_clumps 3
> spacing_to_other_terrain_types 1
> land_percent 40
> }
> ```

**Vitruvius:** `create_terrain MED_WATER` has no business in the section before it. Its own heading, `<TERRAIN_GENERATION>`, has been lost.

Mended:

```rms
<TERRAIN_GENERATION>

create_terrain MED_WATER
{
base_terrain WATER
number_of_clumps 3
spacing_to_other_terrain_types 1
land_percent 40
}
```

Nothing else here troubles me. Try it in the game.

---

### 315

> **They ask:** Only the wrong line and the right one, please.
>
> ```rms
> <ELEVATION_GENERATION>
>   create_elevation 3
>   {
>     enable_balanced_elevation
>     base_terrain COASTAL_TERRAIN
>
>     number_of_tiles (256 * MAPSCALE_AREA)
>     number_of_clumps (16 * MAPSCALE_AREA)
>   }
>
> <CLIFF_GENERATION>
>   #include_drs includes/cliffs.inc
>   cliff_type CLIFF_TYPE
>
> <TERRAIN_GENERATION>
>   #include_drs includes/colour.inc
>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>     base_terrain WATER_SHALLOW
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 1
>   }
>
>   create_terrain SHALLOWS
>   {
>     base_terrain WATER_SHALLOW
>     number_of_tiles (256 * MAPSCALE_MODIFIER)
>     number_of_clumps (160 * MAPSCALE_MODIFIER)
>     set_scale_by_size
>     set_scale_by_groups
>   }
>
>   create_terrain WATER_SHALLOW
>   {
>     base_terrain PLACEHOLDER_TERRAIN_A
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain WATER_SHALLOW
>   {
>     base_terrain PLACEHOLDER_TERRAIN_A
>     land_percent 1
>     number_of_clumps 256
>     set_scale_by_groups
>   }
>
>   create_terrain WATER_SHALLOW
>   {
>     base_terrain PLACEHOLDER_TERRAIN_A
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain WATER_SHALLOW
>   {
>     base_terrain PLACEHOLDER_TERRAIN_A
>     land_percent 1000
>     number_of_clumps 512
>     set_scale_by_groups
>   }
> ```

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

### 316

> **They ask:** I made a mess of this. What must I change?
>
> > *[Map of 4,548 characters, whole in the lesson itself.]*

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** That is a remark as C or XS writes it. Here only `/* ... */` is one, with spaces inside the marks.

```rms
/* player objects */
```

**2.** `set_gaia_object_only` is missing. No player can own GOLD, so `set_place_for_every_player` needs it beside it, or nothing is placed.

```rms
create_object GOLD {
  number_of_objects 3
  number_of_groups 3
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 11
  max_distance_to_players 17
  set_circular_placement
  min_distance_group_placement 4
  max_distance_to_other_zones 4
  avoid_forest_zone 2
  temp_min_distance_group_placement 13
}
```

**3.** `/*` sticks to the word behind it. The game splits the script at spaces, so it does not see the mark, and reads your remark as commands.

```rms
/* birds */
```

Everything else may stay as it is. Generate the map and see.

---

### 317

> **They ask:** Something in here is broken.
>
> ```rms
> <PLAYER_SETUP>
>   random_placement
>
> /* ****************************************************** */
>
> start random
>   percent_chance 100 #define WIC_TWO_RIVERS
> end_random
>
> /* ****************************************************** */
>
>   if WIC_TWO_RIVERS
>
> /* ****************************************************** */
>
> <LAND_GENERATION>
> base_terrain GRASS
>
> create_player_lands
> {
>   terrain_type GRASS2
>   land_percent 10
>   base_size 8
>   border_fuzziness 10
>   set_zone_by_team
>   other_zone_avoidance_distance 1
> }
>
> create_land
> {
>     terrain_type WATER
>     land_percent 20
>     right_border 28
>     left_border 64
>     top_border 1
>     bottom_border 20
>   border_fuzziness 15
>     clumping_factor 10
> }
>
> create_land
> {
>     terrain_type WATER
>     land_percent 20
>     right_border 64
>     left_border 28
>     top_border 20
>   bottom_border 1
>     border_fuzziness 15
>     clumping_factor 10
> }
> endif
> ```

**Vitruvius:** `start random` must be one word: `start_random`. Cut in two, no lot begins here.

The piece mended:

```rms
start_random
  percent_chance 100 #define WIC_TWO_RIVERS
end_random
```

The rest is in order.

---

### 318

> **They ask:** The players have no Town Center any more! I only gave their lands a number.
>
> ```rms
> <PLAYER_SETUP>
> random_placement #define GIGA_PACK9 #define SEAHAVEN
>
> /* ****************************************************** */
>
> <LAND_GENERATION>
> base_terrain GRASS
>
> create_player_lands
> {
>   land_id 4
>      terrain_type GRASS
>      land_percent 25
>      base_size 15
>      border_fuzziness 20
>      clumping_factor 20
>      set_zone_by_team
>      other_zone_avoidance_distance 0
> }
> create_land
> {
>      terrain_type WATER
>      land_percent 4
>      clumping_factor 15
>      right_border 80
>      top_border 0
>      bottom_border 80
>      left_border 0
>      border_fuzziness 20
>  }
> create_land
> {
>      terrain_type WATER
>      land_percent 4
>      clumping_factor 15
>      right_border 0
>      top_border 80
>      bottom_border 0
>      left_border 80
>      border_fuzziness 20
> }
> create_land
> {
>      terrain_type WATER
>      land_percent 4
>      clumping_factor 15
>      right_border 0
>      top_border 0
>      bottom_border 80
>      left_border 80
>      border_fuzziness 20
> }
> create_land
> {
>      terrain_type WATER
>      land_percent 4
>      clumping_factor 15
>      right_border 80
>      top_border 80
>      bottom_border 0
>      left_border 0
>      border_fuzziness 20
> }
> create_land
> {
>      terrain_type WATER
>      land_percent 6
>      border_fuzziness 10
>      clumping_factor 1
>      land_id 3
>      left_border 71
>      right_border 10
>      top_border 71
>      bottom_border 10
>      other_zone_avoidance_distance 0
> }
> create_land
> {
>      terrain_type WATER
>      land_percent 11
>      border_fuzziness 10
>      clumping_factor 1
>      land_id 3
>      left_border 71
>      right_border 20
>      top_border 71
>      bottom_border 20
>      other_zone_avoidance_distance 0
> }
> ```

**Vitruvius:** You gave the lands of the players a `land_id`. That cuts the tie between land and player, and `set_place_for_every_player` finds nobody. Take the line out.

The piece mended:

```rms
create_player_lands
{
     terrain_type GRASS
     land_percent 25
     base_size 15
     border_fuzziness 20
     clumping_factor 20
     set_zone_by_team
     other_zone_avoidance_distance 0
}
```

Nothing else here troubles me. Try it in the game.

---

### 319

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <LAND_GENERATION>
>   if GENERATE_LAND_6
>     create_land
>     {
>       terrain_type CORNER_FOREST
>       number_of_tiles 0
>       base_size 0
>
>       if ANGLE_A
>         land_position 85 85
>       elseif ANGLE_B
>         land_position 85 15
>       elseif ANGLE_C
>         land_position 15 85
>       elseif ANGLE_D
>         land_position 15 15
>       endif
>
>       if FIXED_POSITIONS
>         if 0_TEAM_GAME
>           assign_to AT_TEAM -10 0 0
>         else
>           if L6_T1
>             assign_to AT_TEAM 1 0 0
>           elseif L6_T2
>             assign_to AT_TEAM 2 0 0
>           elseif L6_T3
>             assign_to AT_TEAM 3 0 0
>           elseif L6_T4
>             assign_to AT_TEAM 4 0 0
>           elseif L6_HERMIT
>             assign_to AT_TEAM 0 0 0
>           endif
>         endif
>       else
>         assign_to AT_TEAM -10 0 0
>       endif
>     }
> }
>   endif
>
>   if GENERATE_LAND_7
>     create_land
>     {
>       terrain_type CORNER_FOREST
>       number_of_tiles 0
>       base_size 0
>
>       if ANGLE_A
>         land_position 15 85
>       elseif ANGLE_B
>         land_position 15 15
>       elseif ANGLE_C
>         land_position 85 85
>       elseif ANGLE_D
>         land_position 85 15
>       endif
>
>       if FIXED_POSITIONS
>         if 0_TEAM_GAME
>           assign_to AT_TEAM -10 0 0
>         else
>           if L7_T1
>             assign_to AT_TEAM 1 0 0
>           elseif L7_T2
>             assign_to AT_TEAM 2 0 0
>           elseif L7_T3
>             assign_to AT_TEAM 3 0 0
>           elseif L7_T4
>             assign_to AT_TEAM 4 0 0
>           elseif L7_HERMIT
>             Assign_To AT_TEAM 0 0 0
>           endif
>         endif
>       else
>         assign_to AT_TEAM -10 0 0
>       endif
>     }
>   endif
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** There is one `}` too many: the block of `create_land` is already closed when it comes.

```rms
create_land
{
  terrain_type CORNER_FOREST
  number_of_tiles 0
  base_size 0

  if ANGLE_A
    land_position 85 85
  elseif ANGLE_B
    land_position 85 15
  elseif ANGLE_C
    land_position 15 85
  elseif ANGLE_D
    land_position 15 15
  endif

  if FIXED_POSITIONS
    if 0_TEAM_GAME
      assign_to AT_TEAM -10 0 0
    else
      if L6_T1
        assign_to AT_TEAM 1 0 0
      elseif L6_T2
        assign_to AT_TEAM 2 0 0
      elseif L6_T3
        assign_to AT_TEAM 3 0 0
      elseif L6_T4
        assign_to AT_TEAM 4 0 0
      elseif L6_HERMIT
        assign_to AT_TEAM 0 0 0
      endif
    endif
  else
    assign_to AT_TEAM -10 0 0
  endif
}
```

**2.** Commands are written in small letters only. `Assign_To` is not the same word as `assign_to`, so the game does not know it.

```rms
create_land
{
  terrain_type CORNER_FOREST
  number_of_tiles 0
  base_size 0

  if ANGLE_A
    land_position 15 85
  elseif ANGLE_B
    land_position 15 15
  elseif ANGLE_C
    land_position 85 85
  elseif ANGLE_D
    land_position 85 15
  endif

  if FIXED_POSITIONS
    if 0_TEAM_GAME
      assign_to AT_TEAM -10 0 0
    else
      if L7_T1
        assign_to AT_TEAM 1 0 0
      elseif L7_T2
        assign_to AT_TEAM 2 0 0
      elseif L7_T3
        assign_to AT_TEAM 3 0 0
      elseif L7_T4
        assign_to AT_TEAM 4 0 0
      elseif L7_HERMIT
        assign_to AT_TEAM 0 0 0
      endif
    endif
  else
    assign_to AT_TEAM -10 0 0
  endif
}
```

I found nothing else wrong in what you sent. I take for granted that `CORNER_FOREST` is defined in a part you did not send.

---

### 320

> **They ask:** This is out of a real map, and I spoiled it. Find out how.
>
> > *[Map of 3,107 characters, whole in the lesson itself.]*

**Vitruvius:** The chances add up to 130. Only the first 99 count, so what stands last is drawn less often than you wrote, or never. Together they should make 100, so I lowered the first of them.

The piece mended:

```rms
create_object GOLD {
  number_of_objects 4
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  start_random
    percent_chance 50
      min_distance_to_players 23
      max_distance_to_players 28
    percent_chance 50
      min_distance_to_players 27
      max_distance_to_players 32
  end_random
  set_circular_placement
  min_distance_group_placement 4
  avoid_forest_zone 2
  terrain_to_place_on GRASS
  ignore_terrain_restrictions
  find_closest_to_map_edge
}
```

The rest of the piece is sound. The game has the last word. I take for granted that `REED_TREE` is defined in a part you did not send.

---

### 321

> **They ask:** There is no FORAGE on my map at all.
>
> ```rms
> <OBJECTS_GENERATION>
> if DESERT_MAP
> create_object PALMTREE
> {
>   number_of_objects          30
>   set_gaia_object_only
>   set_scaling_to_map_size
> }
> elseif FROZEN_MAP
> create_object SNOWPINETREE
> {
>   number_of_objects          30
>   set_gaia_object_only
>   set_scaling_to_map_size
> }
> else
> create_object OAKTREE
> {
>   number_of_objects          30
>   set_gaia_object_only
>   set_scaling_to_map_size
> }
> endif
>
> /* NEAR FORAGE */
>
> create_object FORAGE
> {
>   number_of_objects          6
>   group_placement_radius     3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    12
>   max_distance_to_players    10
>   min_distance_group_placement  3
> }
>
> /* NEAR GOLD */
>
> create_object GOLD
> {
>   number_of_objects          7
>   group_placement_radius     3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    11
>   max_distance_to_players    15
>   min_distance_group_placement  7
> }
>
> /* MEDIUM GOLD */
>
> create_object GOLD
> {
>   number_of_objects          4
>   group_placement_radius     3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    18
>   max_distance_to_players    26
>   min_distance_group_placement  7
> }
> ```

**Vitruvius:** In `create_object FORAGE` the least distance, 12, is greater than the greatest, 10. The game finds no such place and lays nothing, without a word.

The piece mended:

```rms
create_object FORAGE
{
  number_of_objects          6
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    12
  min_distance_group_placement  3
}
```

Nothing else here troubles me. Try it in the game.

---

### 322

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> <LAND_GENERATION>
> if TINY_MAP
>   create_player_lands
>   {
>     terrain_type GRAS
>     land_percent 35
>     left_border 6
>     right_border 6
>     top_border 6
>     bottom_border 6
>     base_size 14
>     border_fuzziness 13
>     clumping_factor 8
>     other_zone_avoidance_distance 14
>     set_zone_by_team
>   }
> elseif MEDIUM_MAP
>   create_player_lands
>   {
>   land_id 8
>     terrain_type GRASS
>     land_percent 35
>     left_border 6
>     right_border 6
>     top_border 6
>     bottom_border 6
>     base_size 14
>     border_fuzziness 13
>     clumping_factor 8
>     other_zone_avoidance_distance 14
>     set_zone_by_team
>   }
> else
>   create_player_lands
>   {
>     terrain_type GRASS
>     land_percent 35
>     left_border 6
>     right_border 6
>     top_border 6
>     bottom_border 6
>     base_size 14
>     border_fuzziness 13
>     clumping_factor 8
>     other_zone_avoidance_distance 14
>     set_zone_by_team
>   }
> endif
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** There is no `GRAS`. The name is `GRASS`. The game does not complain of a name it does not know, so you only see it on the map.

```rms
create_player_lands
{
  terrain_type GRASS
  land_percent 35
  left_border 6
  right_border 6
  top_border 6
  bottom_border 6
  base_size 14
  border_fuzziness 13
  clumping_factor 8
  other_zone_avoidance_distance 14
  set_zone_by_team
}
```

**2.** You gave the lands of the players a `land_id`. That cuts the tie between land and player, and `set_place_for_every_player` finds nobody. Take the line out.

```rms
create_player_lands
{
  terrain_type GRASS
  land_percent 35
  left_border 6
  right_border 6
  top_border 6
  bottom_border 6
  base_size 14
  border_fuzziness 13
  clumping_factor 8
  other_zone_avoidance_distance 14
  set_zone_by_team
}
```

The rest is in order.

---

### 323

> **They ask:** What is wrong in this part of my map?
>
> ```rms
> <TERRAIN_GENERATION>
>   if KING_OT_HILL
>     create_terrain KOTH_TERRAIN
>     {
>       base_terrain MIDDLE_FOREST
>       land_percent 100
>       number_of_clumps 512
>
>       if TINY_MAP
>         spacing_to_other_terrain_types 3
>       elseif SMALL_MAP
>         spacing_to_other_terrain_types 4
>       elseif MEDIUM_MAP
>         spacing_to_other_terrain_types 6
>       elseif LARGE_MAP
>         spacing_to_other_terrain_types 7
>       elseif HUGE_MAP
>         spacing_to_other_terrain_types 8
>       elseif GIGANTIC_MAP
>         spacing_to_other_terrain_types 9
>       elseif LUDIKRIS_MAP
>         spacing_to_other_terrain_types 34
>       endif
>     }
>
>     create_terrain ROCK_TERRAIN
>     {
>       base_terrain KOTH_TERRAIN
>       land_percent 100
>       number_of_clumps 512
>
>       if TINY_MAP
>         spacing_to_other_terrain_types 2
>       elseif SMALL_MAP
>         spacing_to_other_terrain_types 2
>       else
>         spacing_to_other_terrain_types 3
>       endif
>     }
>
>     create_terrain MIDDLE_FOREST
>     {
>       base_terrain KOTH_TERRAIN
>
>       if LUDIKRIS_MAP
>         number_of_tiles 4
>         number_of_clumps 4
>       else
>         number_of_tiles 32
>         number_of_clumps 32
>       endif
>
>       set_scale_by_groups
>     }
>
>     create_terrain KOTH_TERRAIN
>     {
>       base_terrain ROCK_TERRAIN
>       land_percent 100
>       number_of_clumps 512
>       terrain_mask 1
>     }
>   endif
>
>   create_terrain MIDDLE_FOREST_VARIATION_A
>   {
>     base_terrain MIDDLE_FOREST
>
>     if KING_OT_HILL
>       land_percent 4
>       number_of_clumps 128
>     else
>       land_percent 4
>       number_of_clumps 128
>     endif
>
>     set_scale_by_groups
>   }
>
>   create_terrain MIDDLE_FOREST_VARIATION_B
>   {
>     base_terrain MIDDLE_FOREST
>
>     if KING_OT_HILL
>       land_percent 2
>       number_of_clumps 128
>     else
>       land_percent 2
>       number_of_clumps 128
>     endif
>
>     set_scale_by_groups
> ```

**Vitruvius:** The block of `create_terrain MIDDLE_FOREST_VARIATION_B` is opened and never closed: its `}` is missing. What follows is then read as if it still belonged to that block.

Put this in its place:

```rms
create_terrain MIDDLE_FOREST_VARIATION_B
{
  base_terrain MIDDLE_FOREST

  if KING_OT_HILL
    land_percent 2
    number_of_clumps 128
  else
    land_percent 2
    number_of_clumps 128
  endif

  set_scale_by_groups
}
```

Nothing else here troubles me. Try it in the game. I take for granted that `KOTH_TERRAIN`, `MIDDLE_FOREST`, `ROCK_TERRAIN`, `MIDDLE_FOREST_VARIATION_A`, `MIDDLE_FOREST_VARIATION_B` are defined in a part you did not send.

---

### 324

> **They ask:** Is anything wrong here?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object 牲畜乙 { resource_delta rnd(-330,660) number_of_objects 2 number_of_groups 1 set_place_for_every_player set_gaia_object_only min_distance_to_players 12 max_distance_to_players 17 set_loose_grouping }
> create_object 牲畜乙 { resource_delta rnd(-330,2160) number_of_objects 2 number_of_groups 1 set_place_for_every_player set_gaia_object_only min_distance_to_players 13 set_loose_grouping }
> create_object 牲畜乙 { resource_delta rnd(-330,4660) number_of_objects 2 number_of_groups 1 set_gaia_object_only min_distance_to_players 25 set_loose_grouping set_scaling_to_map_size }
> create_object 牲畜乙 { resource_delta rnd(-330,9660) number_of_objects 2 number_of_groups 1 set_gaia_object_only min_distance_to_players 35 set_loose_grouping set_scaling_to_map_size }
> ```

**Vitruvius:** I find no fault in it: every one of the 4 blocks is closed, and every command is spelled rightly and stands where it belongs. Whether it plays well is another question, and that one the game must answer.

---

### 325

> **They ask:** Are my chances right?
>
> ```rms
> <OBJECTS_GENERATION>
> if REGICIDE
>
> create_object KING
> {
>      set_place_for_every_player
>      min_distance_to_players 3
>      max_distance_to_players 5
> }
>
> endif
>
> start_random
> percent_chance 42
> create_object YURT
> percent_chance 12
> create_object YURT2
> percent_chance 12
> create_object YURT3
> percent_chance 12
> create_object YURT4
> percent_chance 13
> create_object YURT5
> percent_chance 13
> create_object YURT6
> percent_chance 13
> create_object YURT7
> percent_chance 13
> create_object YURT8
> end_random
> {
>   number_of_objects 1
>   set_loose_grouping
>   set_place_for_every_player
>   min_distance_to_players 4
>   max_distance_to_players 9
> }
>
> start_random
> percent_chance 12
> create_object YURT
> percent_chance 12
> create_object YURT2
> percent_chance 12
> create_object YURT3
> percent_chance 12
> create_object YURT4
> percent_chance 13
> create_object YURT5
> percent_chance 13
> create_object YURT6
> percent_chance 13
> create_object YURT7
> percent_chance 13
> create_object YURT8
> end_random
> {
>   number_of_objects 1
>   set_loose_grouping
>   set_place_for_every_player
>   min_distance_to_players 4
>   max_distance_to_players 9
> }
> ```

**Vitruvius:** The chances add up to 130. Only the first 99 count, so what stands last is drawn less often than you wrote, or never. Together they should make 100, so I lowered the first of them.

Mended:

```rms
start_random
percent_chance 12
create_object YURT
percent_chance 12
create_object YURT2
percent_chance 12
create_object YURT3
percent_chance 12
create_object YURT4
percent_chance 13
create_object YURT5
percent_chance 13
create_object YURT6
percent_chance 13
create_object YURT7
percent_chance 13
create_object YURT8
end_random
```

The rest is in order.

---

### 326

> **They ask:** What is wrong in this part of my map?
>
> ```rms
> <LAND_GENERATION>
> create_player_lands
> {
>   terrain_type GRASS2
>   land_percent 8
>   base_size 14
> }
>
> create_land
> {
>   terrain_type GRASS
>   land_percent 90
>   left_border 8
>   top_border 8
>   right_border 8
>   bottom_border 8
> }
>
> /* ******************************************************
> <TERRAIN_GENERATION>
>
> create_terrain PALM_DESERT
> {
>   base_terrain GRASS
>   spacing_to_other_terrain_types 5
>   land_percent 5
>   number_of_clumps 15
>   set_scale_by_groups
>   set_avoid_player_start_areas
> }
>
> create_terrain GRASS3
> {
>   base_terrain GRASS
>   spacing_to_other_terrain_types 1
>   land_percent 7
>   number_of_clumps 9
>   set_avoid_player_start_areas
> }
>
> create_terrain LEAVES
> {
>   base_terrain GRASS
>   spacing_to_other_terrain_types 1
>   land_percent 3
>   number_of_clumps 26
> }
>
> create_terrain LEAVES
> {
>   base_terrain GRASS
>   spacing_to_other_terrain_types 1
>   land_percent 1
>   number_of_clumps 40
> } #define STANDARD_RESOURCES #define TEAM_RANDOM
> ```

**Vitruvius:** This remark is never closed. To the game everything after `/*` is remark until its own `*/` comes, so the script after it is not read.

So it should stand:

```rms
/* ****************************************************** */
```

The rest is in order.

---

### 327

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <OBJECTS_GENERATION>
> if DESERT_MAP
> create_object DORADO
> {
>   number_of_objects                   5
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones         4
> }
> create_object SNAPPER
> {
>   number_of_objects                   3
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones         4
> }
> else
> create_object DORADO
> {
>   number_of_objects
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones         4
> }
> create_object TUNA
> {
>   number_of_objects                  3
>   set_scaling_to_map_size
>   set_gaia_object_only
> }
> max_distance_to_other_zones         4
> create_object SNAPPER
> {
>   clumping_factor 20
>   number_of_objects                   3
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones         4
> }
> endif
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `number_of_objects` stands there without its number. It needs one. Which you had, I cannot see; I wrote 2, so change it if you meant another.

```rms
create_object DORADO
{
  number_of_objects                   2
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones         4
}
```

**2.** The block of `create_object TUNA` is closed one line too early, and `max_distance_to_other_zones         4` is left outside. A setting counts only between the braces.

```rms
create_object TUNA
{
  number_of_objects                  3
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones         4
}
```

**3.** `clumping_factor 20` has no meaning inside `create_object`. It belongs in `create_land` or `create_terrain`. Here the game passes over it, so I took it out.

```rms
create_object SNAPPER
{
  number_of_objects                   3
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones         4
}
```

I found nothing else wrong in what you sent.

---

### 328

> **They ask:** The RELIC near each town is missing.
>
> ```rms
> <OBJECTS_GENERATION>
> /* Far gold & stone */
>
> create_object GOLD
> {
> if TINY_MAP
>      number_of_groups           2
>      number_of_objects          4
> elseif SMALL_MAP
>      number_of_groups           3
>      number_of_objects          4
> elseif MEDIUM_MAP
>      number_of_groups           4
>      number_of_objects          4
> elseif LARGE_MAP
>      number_of_groups           5
>      number_of_objects          5
> elseif HUGE_MAP
>      number_of_groups           6
>      number_of_objects          5
> else
>      number_of_groups           7
>      number_of_objects          6
> endif
>      group_placement_radius     2
>      set_tight_grouping
>      set_gaia_object_only
>      min_distance_to_players       26
>      min_distance_group_placement  10
> }
>
> create_object STONE
> {
> if TINY_MAP
>      number_of_groups           2
>      number_of_objects          3
> elseif SMALL_MAP
>      number_of_groups           3
>      number_of_objects          3
> elseif MEDIUM_MAP
>      number_of_groups           4
>      number_of_objects          4
> elseif LARGE_MAP
>      number_of_groups           5
>      number_of_objects          4
> elseif HUGE_MAP
>      number_of_groups           6
>      number_of_objects          4
> else
>      number_of_groups           7
>      number_of_objects          4
> endif
>      group_placement_radius     2
>      set_tight_grouping
>      set_gaia_object_only
>      min_distance_to_players       26
>      min_distance_group_placement  10
> }
>
> create_object RELIC
> {
> number_of_objects 1
> set_place_for_every_player
> min_distance_to_players 2
> max_distance_to_players 4
> }
>
> create_object FORAGE
> {
>   number_of_objects 6
>   number_of_groups 1
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 12
>   min_distance_group_placement 6
> }
>
> create_object OAKTREE
> {
>      number_of_objects             2
>      set_gaia_object_only
>      set_place_for_every_player
>      min_distance_to_players       4
>      max_distance_to_players       9
>      min_distance_group_placement  2
> }
>
> create_object PINETREE
> {
>      number_of_objects             3
>      set_gaia_object_only
>      set_place_for_every_player
>      min_distance_to_players       5
>      max_distance_to_players       11
>      min_distance_group_placement  2
> }
>
> create_object HAWK
> {
>      number_of_objects 4
>      set_scaling_to_map_size
> }
> ```

**Vitruvius:** For things that belong to nobody, such as RELIC, `set_place_for_every_player` works only together with `set_gaia_object_only`. That line is gone.

Mended:

```rms
create_object RELIC
{
number_of_objects 1
set_place_for_every_player
set_gaia_object_only
min_distance_to_players 2
max_distance_to_players 4
}
```

Everything else may stay as it is. Generate the map and see.

---

[Next page](wounds_v1_12.md)
