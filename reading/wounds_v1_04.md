# Bug and cure: real maps, broken and mended, page 4 of 34

### 100

> **They ask:** This is out of a real map, and I spoiled it. Find out how.
>
> ```rms
> <LAND_GENERATION>
> create_land
> {
>   number_of_objects 3
>   terrain_type        WATER
>   land_percent                      18
>   left_border                     37
>   right_border                    37
>   top_border                      37
>   bottom_border                     37
>
> }
>
> <TERRAIN_GENERATION>
>
> create_terrain PINE_FOREST
> {
>   base_terrain                   GRASS
>   spacing_to_other_terrain_types 5
>   land_percent                   5
>   number_of_clumps               15
>   set_scale_by_groups
>   set_avoid_player_start_areas
> }
>
> create_terrain GRASS3
> {
>   base_terrain          GRASS
>   spacing_to_other_terrain_types 1
>   land_percent                   7
>   number_of_clumps               9
>   set_avoid_player_start_areas
> }
>
> create_terrain LEAVES
> {
>   base_terrain                   GRASS
>   spacing_to_other_terrain_types 1
>   land_percent                   3
>   number_of_clumps               26
> }
>
> create_terrain LEAVES
> {
>   base_terrain                   GRASS
>   spacing_to_other_terrain_types 1
>   land_percent                   1
>   number_of_clumps               40
> }
>
> <ELEVATION_GENERATION>
> create_elevation      6
> {
>   base_terrain        GRASS
>   number_of_clumps      50
>   number_of_tiles      100
>   set_scale_by_size
> } #define STANDARD_RESOURCES
> if TINY_MAP #define TEAM_RANDOM
> elseif SMALL_MAP #define TEAM_RANDOM
> endif
> ```

**Vitruvius:** `number_of_objects 3` has no meaning inside `create_land`. It belongs in `create_object`. Here the game passes over it, so I took it out.

The piece mended:

```rms
create_land
{
  terrain_type        WATER
  land_percent                      18
  left_border                     37
  right_border                    37
  top_border                      37
  bottom_border                     37

}
```

Everything else may stay as it is. Generate the map and see.

---

### 101

> **They ask:** Read this and tell me what the game will stumble over.
>
> ```rms
> <LAND_GENERATION>
> /* ======================== GIGANTIC */
> if GIGANTIC_MAP
> create_land
> {
>   if DESERT_MAP
>     terrain_type                     DIRT
>   elseif ALPINE_MAP
>     terrain_type                     GRASS2
>   else
>     terrain_type                     GRASS
>   endif
>   land_percent                     1
>   border_fuzziness                 10
>   other_zone_avoidance_distance    7
>   land_id                          21
>   left_border                      5
>   right_border                     5
>   top_border                       5
>   bottom_border                    5
> }
>
> create_land
> {
>   if DESERT_MAP
>     terrain_type                     DIRT
>   elseif ALPINE_MAP
>     terrain_type                     GRASS2
>   else
>     terrain_type                     GRASS
>   endif
>   land_percent                     1
>   border_fuzziness                 10
>   other_zone_avoidance_distance    7
>   land_id                          22
>   left_border                      5
>   right_border                     5
>   top_border                       5
>   bottom_border                    5
> }
>
> create_land
> {
>   if DESERT_MAP
>     terrain_type                     DIRT
>   elseif ALPINE_MAP
>     terrain_type                     GRASS2
>   else
>     terrain_type                     GRASS
>   endif
>   land_percent                     1
>   border_fuzziness                 10
>   other_zone_avoidance_distance    7
>   land_id                          24
>   left_border                      5
>   right_border                     5
>   top_border                       5
>   bottom_border                    5
> }
> endif
>
> /* ****************************************************** */
>
> create_terrain MED_WATER
> {
> base_terrain WATER
> number_of_clumps               10
> spacing_to_other_terrain_types 2
> land_percent 40
> }
> ```

**Vitruvius:** `create_terrain MED_WATER` has no business in the section before it. Its own heading, `<TERRAIN_GENERATION>`, has been lost.

Here it is as it should be:

```rms
<TERRAIN_GENERATION>

create_terrain MED_WATER
{
base_terrain WATER
number_of_clumps               10
spacing_to_other_terrain_types 2
land_percent 40
}
```

I have read it, not played it: generate it once and look.

---

### 102

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <LAND_GENERATION>
>   base_terrain BASE_TERRAIN
>   enable_waves 0
>
>   create_land
>   {
>     terrain_type WATER_A
>     land_percent 100
>     base_size 4
>     top_border 24
>     left_border 24
>     right_border 24
>     bottom_border 24
>     land_position 50 50
> }
> land_id 420
>
>   create_player_lands
>   {
>     terrain_type PLACEHOLDER_TERRAIN
>     number_of_tiles 1200
>     base_size 12
>     clumping_factor 15
>     other_zone_avoidance_distance 2
>
>     if TINY_MAP
>       circle_radius 22 1
>     elseif SMALL_MAP
>       circle_radius 22 1
>     elseif MEDIUM_MAP
>       circle_radius 23 2
>     elseif LARGE_MAP
>       circle_radius 24 3
>     elseif HUGE_MAP
>       circle_radius 25 4
>     elseif GIGANTIC_MAP
>       circle_radius 26 5
>     elseif LUDIKRIS_MAP
>       circle_radius 28 6
>     endif
>   }
>
>
>   create_elevation 1
>   {
>     enable_balanced_elevation
>     base_terrain PLACEHOLDER_TERRAIN
>
>     if 2_PLAYER_GAME
>       number_of_tiles 128
>       number_of_clumps 64
>     elseif 3_PLAYER_GAME
>       number_of_tiles 192
>       number_of_clumps 96
>     elseif 4_PLAYER_GAME
>       number_of_tiles 256
>       number_of_clumps 128
>     elseif 5_PLAYER_GAME
>       number_of_tiles 320
>       number_of_clumps 160
>     elseif 6_PLAYER_GAME
>       number_of_tiles 384
>       number_of_clumps 192
>     elseif 7_PLAYER_GAME
>       number_of_tiles 448
>       number_of_clumps 224
>     elseif 8_PLAYER_GAME
>       number_of_tiles 512
>       number_of_clumps 256
>     endif
>   }
>
> <CLIFF_GENERATION>
>   if THEME_AFRICAN
>     cliff_type CT_DESERT
>   elseif THEME_EASTERN
>     cliff_type CT_DESERT
>   endif
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `land_id 420` stands below the `}` of `create_land`, outside every block, and there it means nothing. It belongs inside.

```rms
create_land
{
  terrain_type WATER_A
  land_percent 100
  base_size 4
  top_border 24
  left_border 24
  right_border 24
  bottom_border 24
  land_position 50 50
  land_id 420
}
```

**2.** `create_elevation 1` has no business in the section before it. Its own heading, `<ELEVATION_GENERATION>`, has been lost.

```rms
<ELEVATION_GENERATION>

  create_elevation 1
  {
    enable_balanced_elevation
    base_terrain PLACEHOLDER_TERRAIN

    if 2_PLAYER_GAME
      number_of_tiles 128
      number_of_clumps 64
    elseif 3_PLAYER_GAME
      number_of_tiles 192
      number_of_clumps 96
    elseif 4_PLAYER_GAME
      number_of_tiles 256
      number_of_clumps 128
    elseif 5_PLAYER_GAME
      number_of_tiles 320
      number_of_clumps 160
    elseif 6_PLAYER_GAME
      number_of_tiles 384
      number_of_clumps 192
    elseif 7_PLAYER_GAME
      number_of_tiles 448
      number_of_clumps 224
    elseif 8_PLAYER_GAME
      number_of_tiles 512
      number_of_clumps 256
    endif
  }
```

The rest is in order. I take for granted that `BASE_TERRAIN`, `WATER_A` are defined in a part you did not send.

---

### 103

> **They ask:** I ask for DEER for every player, and nobody gets any.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object DEER
> {
> number_of_objects 4
> group_placement_radius 3
> set_loose_grouping
> set_place_for_every_player
> min_distance_to_players 18
> max_distance_to_players 23
> }
>
> create_object BOAR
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
> create_object BOAR
> {
> number_of_objects 1
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 16
> max_distance_to_players 21
> min_distance_group_placement 3
> }
>
> create_object FORAGE
> {
> number_of_objects 6
> group_placement_radius 3
> set_tight_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 11
> max_distance_to_players 12
> min_distance_group_placement 5
> }
> ```

**Vitruvius:** `set_gaia_object_only` is missing. No player can own DEER, so `set_place_for_every_player` needs it beside it, or nothing is placed.

Here it is as it should be:

```rms
create_object DEER
{
number_of_objects 4
group_placement_radius 3
set_loose_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 18
max_distance_to_players 23
}
```

I have read it, not played it: generate it once and look.

---

### 104

> **They ask:** I think there is a mistake in this part. Where?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object WOLF
>   {
>     number_of_objects          2
>     set_gaia_object_only
>     set_place_for_every_player
>     min_distance_group_placement 12
>     min_distance_to_players    30
>     max_distance_to_players    40
>   }
>
> create_object WOLF
> {
>   number_of_groups          2
>   set_loose_grouping
>   number_of_objects 1
>   set_scaling_to_map_size
>   set_gaia_object_only
>   min_distance_group_placement 12
>   min_distance_to_players    40
>   max_distance_to_players    120
> }
>
> create_object PALMTREE
>   {
>     number_of_objects             3
>     set_gaia_object_only
>     set_place_for_every_player
>     min_distance_to_players       4
>     max_distance_to_players       6
>     min_distance_group_placement  4
>   }
>
> create_object PALMTREE
> {
>   terrain_to_place_on        DIRT
>   number_of_objects          20
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players    10
> }
> ```

**Vitruvius:** Nothing is broken here: every one of the 4 blocks is closed, and every command is spelled rightly and stands where it belongs. Whether it plays well is another question, and that one the game must answer.

---

### 105

> **They ask:** Please find the mistake.
>
> ```rms
> <OBJECTS_GENERATION>
> /* NEAR GOLD */
>
> create_object GOLD
> {
> if GOLDENOUGH
>      number_of_objects 7
> elseif GOLDGOOD
>      number_of_objects 6
> elseif GOLDNOTSOGOOD
>      number_of_objects 5
> elseif GOLDTOOLITTLE
>      number_of_objects 4
> elseif GOLDALMOSTGONE
>      number_of_objects 4
> elseif RANOUTOFGOLDDAMMIT
>      number_of_objects 3
> endif
>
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
> if GOLDENOUGH
>      number_of_objects rnd(6, 9)
> elseif GOLDGOOD
>      number_of_objects 6
> elseif GOLDNOTSOGOOD
>      number_of_objects 5
> elseif GOLDTOOLITTLE
>      number_of_objects 4
> elseif GOLDALMOSTGONE
>      number_of_objects 4
> elseif RANOUTOFGOLDDAMMIT
>      number_of_objects 3
> endif
>
>      group_placement_radius     3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    18
>   max_distance_to_players    26
>   min_distance_group_placement  7
>   max_distance_to_other_zones  7
> }
> ```

**Vitruvius:** The game splits the script at every space, so `rnd(6, 9)` falls in two. Write it in one piece: `rnd(6,9)`.

Mended:

```rms
create_object GOLD
{
if GOLDENOUGH
     number_of_objects rnd(6,9)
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

I have read it, not played it: generate it once and look.

---

### 106

> **They ask:** There must be one sign too many somewhere.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object FLAG_D
> {
>   number_of_objects 1
>   set_gaia_object_only
>   actor_area_to_place_in 900
>   avoid_actor_area 11
>   actor_area 902
>   actor_area_radius 4
> }
>
> create_object ARCHERY_RANGE
> {
>   number_of_objects 1
>   set_gaia_object_only
>   actor_area_to_place_in 902
>   min_distance_group_placement 2
> }
>
> create_object MONASTERY
> {
>   number_of_objects 1
>   set_gaia_object_only
>   actor_area_to_place_in 902
>   min_distance_group_placement 2
> }
> }
>
> create_object FLOWERS_1
> {
>   number_of_objects 1
>   number_of_groups 1
>   set_gaia_object_only
>   actor_area_to_place_in 902
> }
>
> create_object FLOWERS_2
> {
>   number_of_objects 1
>   number_of_groups 1
>   set_gaia_object_only
>   actor_area_to_place_in 902
> }
>
> create_object FLOWERS_3
> {
>   number_of_objects 1
>   number_of_groups 2
>   set_gaia_object_only
>   actor_area_to_place_in 902
> }
>
> create_object STRANGETRADE
> {
>   number_of_objects 1
>   number_of_groups 1
>   set_gaia_object_only
>   actor_area_to_place_in 903
> }
>
> create_object FIRE_TOWER
> {
>   number_of_objects 1
>   number_of_groups 3
>   set_gaia_object_only
>   actor_area_to_place_in 903
>   temp_min_distance_group_placement 6
> }
>
> create_object MRLEGGO
> {
>   number_of_objects 6
>   number_of_groups 4
>   set_gaia_object_only
>   actor_area_to_place_in 903
>   temp_min_distance_group_placement 6
>   set_gaia_unconvertible
> }
> ```

**Vitruvius:** After `create_object MONASTERY` stands a second `}` that closes nothing. Take it out.

The piece mended:

```rms
create_object MONASTERY
{
  number_of_objects 1
  set_gaia_object_only
  actor_area_to_place_in 902
  min_distance_group_placement 2
}
```

Nothing else here troubles me. Try it in the game. I take for granted that `STRANGETRADE`, `MRLEGGO` are defined in a part you did not send.

---

### 107

> **They ask:** There are several mistakes in here. Find them all.
>
> > *[Map of 4,649 characters, whole in the lesson itself.]*

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** The `#` is missing. Without it `const` is no word of this language, and the name gets no number.

```rms
#const ELEPHANT 1301
```

**2.** `land_percent 800` is more than the whole map. The value goes from 0 to 100. I suppose a zero slipped in, and wrote 8; look whether that is what you wanted.

```rms
create_terrain BAOBAB
{
  base_terrain                   DIRT4
  spacing_to_other_terrain_types 1
  land_percent                   8
  number_of_clumps               75
     clumping_factor 100
}
```

**3.** You give the size of `create_terrain DIRT3` twice, once in percent and once in tiles. Only one of them may stand there.

```rms
create_terrain DIRT3
{
  base_terrain                   GRASS
land_percent 2
  number_of_clumps               24
terrain_mask 1
}
```

**4.** `VILLAGER` must lie at least 6 tiles from the players and at most 2. No tile does both, so none is placed. The two numbers have changed places.

```rms
create_object VILLAGER
{
  set_place_for_every_player
  min_distance_to_players       2
  max_distance_to_players       6
 }
```

The rest of the piece is sound. The game has the last word. I take for granted that `DLC_MOORLAND` is defined in a part you did not send.

---

### 108

> **They ask:** This is out of a real map, and I spoiled it. Find out how.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object STONE
> {
>   number_of_groups 180
>   number_of_objects 4
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   temp_min_distance_group_placement 29
>   max_distance_to_other_zones 1
>   min_distance_to_players 28
> terrain_to_place_on DLC_JUNGLLEAVES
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

**Vitruvius:** `DLC_JUNGLLEAVES` is a slip for `DLC_JUNGLELEAVES`. Names must be right to the last letter, and the game gives no warning.

Here it is as it should be:

```rms
create_object STONE
{
  number_of_groups 180
  number_of_objects 4
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  temp_min_distance_group_placement 29
  max_distance_to_other_zones 1
  min_distance_to_players 28
terrain_to_place_on DLC_JUNGLELEAVES
}
```

The rest is in order.

---

### 109

> **They ask:** Short answer: which line, and what should it be?
>
> ```rms
> <PLAYER_SETUP>
>   random_placement  /* note this is only currently valid entry */
>
> /* ****************************************************** */
> <LAND_GENERATION>
> base_terrain MED_WATER
>
> create_player_lands
> {
> terrain_type                     GRASS
> land_percent                     15
> base_size                        12
> other_zone_avoidance_distance    16
> }
>
> /* ****************************************************** */
> <TERRAIN_GENERATION>
>
> create_terrain GRASS2
> {
> base_terrain                   MED_WATER
> number_of_clumps               8
> spacing_to_other_terrain_types 1
> land_percent 100
> }
>
> /* PRIMARY FOREST */
>
> create_terrain FOREST
> {
>   base_terrain                   GRASS2
>   spacing_to_other_terrain_types 5
>   land_percent                   16
>   number_of_clumps               10
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> // PRIMARY PATCH
>
> create_terrain GRASS3
> {
>   base_terrain                   GRASS
>   number_of_clumps               16
>   spacing_to_other_terrain_types 1
>   land_percent                   4
>   set_scale_by_size
> }
>
> /* SECONDARY FOREST */
>
> create_terrain FOREST
> {
>   base_terrain                   GRASS2
>   spacing_to_other_terrain_types 3
>   land_percent                   1
>   number_of_clumps               3
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> ```

**Vitruvius:** Wrong:

```rms
// PRIMARY PATCH
```

Right:

```rms
/* PRIMARY PATCH */
```

That is a remark as C or XS writes it. Here only `/* ... */` is one, with spaces inside the marks.

---

### 110

> **They ask:** check this please
>
> ```rms
> <OBJECTS_GENERATION>
> create_object DEER
> {
> number_of_objects 5
> number_of_groups 1
>   set_loosee_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 22
> }
>
> create_object BOAR
> {
>    number_of_objects 1
> number_of_groups 2
> set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 22
> }
>
> /* NEAR GOLD */
> create_object GOLD
> {
>   number_of_objects          6
>   number_of_groups 2
>   group_placement_radius     3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    12
>   max_distance_to_players    18
>   min_distance_group_placement  4
>   max_distance_to_other_zones  7
> }
> ```

**Vitruvius:** In `create_object DEER` the word `set_loosee_grouping` is misspelt. It should be `set_loose_grouping`. There is no error message for this, so the line simply does nothing.

Here it is as it should be:

```rms
create_object DEER
{
number_of_objects 5
number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 22
}
```

Nothing else here troubles me. Try it in the game.

---

### 111

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <OBJECTS_GENERATION>
> if EL_DORADO
> else
>
> /* NEAR STONE */
>
> create_object STONE
> {
>      if STONEENOUGH
>      number_of_objects 7
>      elseif STONEGOOD
>      number_of_objects 6
>      elseif STONENOTSOGOOD
>      number_of_objects 5
>      elseif STONETOOLITTLE
>      number_of_objects 4
>      elseif STONEALMOSTGONE
>      number_of_objects 4
>      elseif RANOUTOFSTONEDAMMIT
>      number_of_objects 3
>      endif
>      group_placement_radius     2
>   set_tight grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    14
>   max_distance_to_players    18
>   min_distance_group_placement  7
>   max_distance_to_other_zones  7
> }
>
> /*FAR STONE */
>
> create_object STONE
> {
>      if STONEENOUGH
>      number_of_objects 7
>      elseif STONEGOOD
>      number_of_objects 6
>      elseif STONENOTSOGOOD
>      number_of_objects 5
>      elseif STONETOOLITTLE
>      number_of_objects 4
>      else if STONEALMOSTGONE
>      number_of_objects 4
>      elseif RANOUTOFSTONEDAMMIT
>      number_of_objects 3
>      endif
>      group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players       20
>   max_distance_to_players       26
>   min_distance_group_placement  7
>   max_distance_to_other_zones  7
> }
> endif
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `set_tight grouping` must be one word: `set_tight_grouping`. Cut in two, it is no command, and the setting is lost.

```rms
create_object STONE
{
     if STONEENOUGH
     number_of_objects 7
     elseif STONEGOOD
     number_of_objects 6
     elseif STONENOTSOGOOD
     number_of_objects 5
     elseif STONETOOLITTLE
     number_of_objects 4
     elseif STONEALMOSTGONE
     number_of_objects 4
     elseif RANOUTOFSTONEDAMMIT
     number_of_objects 3
     endif
     group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    14
  max_distance_to_players    18
  min_distance_group_placement  7
  max_distance_to_other_zones  7
}
```

**2.** `/*` sticks to the word behind it. The game splits the script at spaces, so it does not see the mark, and reads your remark as commands.

```rms
/* FAR STONE */
```

**3.** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

```rms
create_object STONE
{
     if STONEENOUGH
     number_of_objects 7
     elseif STONEGOOD
     number_of_objects 6
     elseif STONENOTSOGOOD
     number_of_objects 5
     elseif STONETOOLITTLE
     number_of_objects 4
     elseif STONEALMOSTGONE
     number_of_objects 4
     elseif RANOUTOFSTONEDAMMIT
     number_of_objects 3
     endif
     group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players       20
  max_distance_to_players       26
  min_distance_group_placement  7
  max_distance_to_other_zones  7
}
```

Everything else may stay as it is. Generate the map and see.

---

### 112

> **They ask:** Since I changed the lots, other things come and go too.
>
> ```rms
> <PLAYER_SETUP>
> /* ****************************************************** */
>
>   if SY_CARIBBEAN
>
> /* ****************************************************** */
>
> <LAND_GENERATION>
> base_terrain WATER
>
> create_player_lands
> {
> terrain_type DESERT
> land_percent 35
> if TINY_MAP
> land_percent 30
> endif
> base_size 14
> bottom_border 3
> top_border 3
> left_border 3
> right_border 3
> border_fuzziness 10
> other_zone_avoidance_distance 15
> if TINY_MAP
> base_size 14
> top_border 4
> left_border 4
> right_border 4
> bottom_border 4
> border_fuzziness 7
> other_zone_avoidance_distance 9
> endif
> }
>
> create_land
> {
>   terrain_type GRASS
> if LARGE_MAP
>      number_of_tiles 520
> elseif HUGE_MAP
>      number_of_tiles 640
> elseif GIGANTIC_MAP
>      number_of_tiles 720
> else
>      number_of_tiles 400
> endif
>   border_fuzziness 7
>   right_border 30
>   top_border 30
>   bottom_border 30
>   left_border 30
>   other_zone_avoidance_distance 9
> }
>
> create_land
> {
>   terrain_type GRASS
> if LARGE_MAP
>      number_of_tiles 520
> elseif HUGE_MAP
>      number_of_tiles 640
> elseif GIGANTIC_MAP
>      number_of_tiles 720
> else
>      number_of_tiles 400
> endif
>   border_fuzziness 7
>   right_border 30
>   top_border 30
>   bottom_border 30
>   left_border 30
>   other_zone_avoidance_distance 9
> }
>
> start_random
> percent_chance 50
> create_land
> {
>   terrain_type BEACH
>   land_percent 100
>   border_fuzziness 10
>   right_border 40
>   top_border 40
>   bottom_border 40
>   left_border 40
>   other_zone_avoidance_distance 5
> }
> percent_chance 50
>
> /* ****************************************************** */
> <TERRAIN_GENERATION>
>
> create_terrain PALM_DESERT
> {
>     base_terrain DESERT
>     land_percent 7
>     number_of_clumps 14
>     clumping_factor 25
>     spacing_to_other_terrain_types 3
>     set_avoid_player_start_areas
>     set_scale_by_groups
> }
>
> create_terrain MED_WATER
> {
> base_terrain WATER
> number_of_clumps 10
> spacing_to_other_terrain_types 3
> land_percent 35
> }
>
> create_terrain DEEP_WATER
> {
> base_terrain MED_WATER
> number_of_clumps 6
> spacing_to_other_terrain_types 5
> land_percent 8
> }
>
> create_terrain JUNGLE
> {
>   base_terrain GRASS
>   land_percent 3
>   number_of_clumps 6
>   spacing_to_other_terrain_types 5
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> create_terrain PALM_DESERT
> {
>     base_terrain BEACH
>     land_percent 1
>     set_scale_by_groups
> }
>
> create_terrain GRASS2
> {
>     base_terrain BEACH
>     land_percent 1
>     number_of_clumps 3
>     set_scale_by_groups
> }
> endif
> ```

**Vitruvius:** The `end_random` that belongs to `start_random` is gone. Each `start_random` needs one after its last chance.

Put this in its place:

```rms
start_random
percent_chance 50
create_land
{
  terrain_type BEACH
  land_percent 100
  border_fuzziness 10
  right_border 40
  top_border 40
  bottom_border 40
  left_border 40
  other_zone_avoidance_distance 5
}
percent_chance 50
end_random
```

The rest is in order.

---

### 113

> **They ask:** I think there is a mistake in this part. Where?
>
> ```rms
> <PLAYER_SETUP>
> random_placement
>   ai_info_map_type ARABIA 0 0 0
>
> #include_drs thebr_setup.inc
>
> <LAND_GENERATION>
>
> base_terrain LAYER_A
> enable_waves 0
>
> create_player_lands
> {
> terrain_type SNOW
>   land_percent 20
>   base_size 14
>   border_fuzziness 20
> clumping_factor 6
> left_border 12
> right_border 12
> top_border 12
> bottom_border 12
> other_zone_avoidance_distance 14
> base_elevation 7
> /* set_zone_by_team */
> circle_radius 32
> }
>
> /* *********************************** */
> <TERRAIN_GENERATION>
>
> create_terrain SNOW
> {
> base_terrain LAYER_A
> land_percent 100
> number_of_clumps 100
> height_limits 6 7
> }
>
> create_terrain SNOW
> {
> base_terrain LAYER_A
> land_percent 100
> number_of_clumps 100
> height_limits 6 7
> }
>
> create_terrain SNOW
> {
> base_terrain LAYER_A
> land_percent 100
> number_of_clumps 100
> height_limits 6 7
> }
>
> create_terrain SNOW
> {
> base_terrain LAYER_A
> land_percent 100
> number_of_clumps 100
> height_limits 6 7
> }
> ```

**Vitruvius:** Nothing is broken here: every one of the 5 blocks is closed, and every command is spelled rightly and stands where it belongs. Leave it as it is. If something looks odd in the game, tell me what you see and show me the rest.

---

### 114

> **They ask:** check this please
>
> ```rms
> <CLIFF_GENERATION>
>   cliff_type CLIFF_TYPE
>
> <TERRAIN_GENERATION>
>   #include_drs includes/colour.inc
>   color_correction COLOUR_MOOD
>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>     base_terrain SPAWN_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     spacing_to_other_terrain_types 2
>   }
>
>   create_terrain COASTAL_TERRAIN
>   {
>     base_terrain SPAWN_TERRAIN
>     land_percent 2
>     number_of_clumps 82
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
>     spacing_to_other_terrain_types 4
>   }
>
>   create_terrain COASTAL_TERRAIN
>   {
>     base_terrain SPAWN_TERRAIN
>     land_percent 1
>     number_of_clumps 128
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain SPAWN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain SPAWN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps set_scale_by_groups }
>   create_terrain SPAWN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain SPAWN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain SPAWN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain SPAWN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain SPAWN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
> ```

**Vitruvius:** The value after `number_of_clumps` is missing. A word that waits for a number may not stand alone. The number itself is lost, so 512 is my choice and not my knowledge.

Here it is as it should be:

```rms
create_terrain SPAWN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
```

The rest is in order. I take for granted that `SPAWN_TERRAIN`, `COASTAL_TERRAIN` are defined in a part you did not send.

---

### 115

> **They ask:** Only the wrong line and the right one, please.
>
> ```rms
> <PLAYER_SETUP>
> /* ****************************************************** */
>
>   if SY_CHAOS_PIT
>
> /* ****************************************************** */
>
> <LAND_GENERATION>
> base_terrain GRASS2
> create_player_lands
> {
>   terrain_type GRASS
>   land_percent 100
>   top_border 30
>   bottom_border 30
>   right_border 30
>   left_border 30
>   base_size 3
>   base_elevation 0
> }
>
> <ELEVATION_GENERATION>
> create_elevation 7
> {
>      base_terrain GRASS2
>      number_of_clumps 30
>      number_of_tiles 100000
>      set_scale_by_groups
>      set_scale_by_size
>      spacing 3
> }
>
> <TERRAIN_GENERATION>
> create_terrain JUNGLE
> {
>   base_terrain GRASS2
>   land_percent 100
>   height_limits 6 6
> }
> create_terrain DIRT
> {
>   base_terrain GRASS2
>   land_percent 100
>   height_limits 7 7
> }
> create_terrain LEAVES
> {
>   base_terrain GRASS2
>   land_percent 4
>   number_of_clumps 16
>   set_scale_by_groups
>   spacing_to_other_terrain_types 3
> }
> create_terrain JUNGLE
> {
>   base_terrain LEAVES
>   land_percent 100
>   number_of_clumps 1000
>   set_scale_by_groups
> }
> create_terrain PALM_DESERT
> {
>   base_terrain DIRT
>   land_percent 10
>   numberof_clumps 24
>   set_scale_by_groups
>   spacing_to_other_terrain_types 5
> }
>
> endif
> ```

**Vitruvius:** Wrong:

```rms
numberof_clumps 24
```

Right:

```rms
number_of_clumps 24
```

In `create_terrain PALM_DESERT` the word `numberof_clumps` is misspelt. It should be `number_of_clumps`. There is no error message for this, so the line simply does nothing.

---

### 116

> **They ask:** There are several mistakes in here. Find them all.
>
> > *[Map of 3,295 characters, whole in the lesson itself.]*

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** `number_of_clumps               1000` stands below the `}` of `create_terrain GRASS3`, outside every block, and there it means nothing. It belongs inside.

```rms
create_terrain GRASS3
{
  base_terrain                   GRASS
  land_percent                   100
  number_of_clumps               1000
}
```

**2.** Commands are written in small letters only. `Number_of_clumps` is not the same word as `number_of_clumps`, so the game does not know it.

```rms
create_terrain GRASS
{
  base_terrain                   GRASS2
  land_percent                   100
  number_of_clumps               1000
}
```

**3.** After `create_terrain DIRT3` stands a second `}` that closes nothing. Take it out.

```rms
create_terrain DIRT3
{
  base_terrain                   DIRT2
  land_percent                   100
  number_of_clumps               1000
}
```

**4.** `land_percent` and `number_of_tiles` exclude each other, and `create_terrain DIRT3` has both. Keep one. I kept the percentage, for that grows with the size of the map.

```rms
create_terrain DIRT3
{
  base_terrain                   DIRT2
  land_percent                   100
  number_of_clumps               1000
}
```

I found nothing else wrong in what you sent.

---

### 117

> **They ask:** Is my random number written correctly?
>
> ```rms
> <OBJECTS_GENERATION>
> if HUGE_MAP
> create_object FORAGE
> {
>   number_of_groups           2
>   number_of_objects          5
>   group_placement_radius     3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players       40
>   max_distance_to_players       120
>   min_distance_group_placement  4
> }
> endif
>
> if GIGANTIC_MAP
> create_object FORAGE
> {
>   number_of_groups           3
>   number_of_objects          5
>   group_placement_radius     3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players       40
>   max_distance_to_players       120
>   min_distance_group_placement  4
> }
> endif
>
> /* EXTRA GOLD */
>
> if TINY_MAP
> create_object GOLD
> {
>   number_of_groups           2
>   number_of_objects          3
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players       40
>   min_distance_group_placement  4
> }
> endif
>
> if SMALL_MAP
> create_object GOLD
> {
>   number_of_groups           2
>   number_of_objects          3
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players       40
>   min_distance_group_placement  4
> }
> endif
>
> if MEDIUM_MAP
> create_object GOLD
> {
>   number_of_groups           3
>   number_of_objects          rnd(2, 5)
>   group_variance             1
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players       40
>   min_distance_group_placement  4
> }
> endif
>
> if LARGE_MAP
> create_object GOLD
> {
>   number_of_groups           3
>   number_of_objects          3
>   group_variance             1
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players       40
>   min_distance_group_placement  4
> }
> endif
> ```

**Vitruvius:** The game splits the script at every space, so `rnd(2, 5)` falls in two. Write it in one piece: `rnd(2,5)`.

Here it is as it should be:

```rms
create_object GOLD
{
  number_of_groups           3
  number_of_objects rnd(2,5)
  group_variance             1
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players       40
  min_distance_group_placement  4
}
```

The rest of the piece is sound. The game has the last word.

---

### 118

> **They ask:** Read this and tell me what the game will stumble over.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object FISH_A {
>   number_of_objects 9320
>   set_gaia_object_only
>   max_distance_to_other_zones 4
>   min_distance_group_placement 4
>   temp_min_distance_group_placement 12
> }
> create_object FISH_B {
>   number_of_objects 9320
>   set_gaia_object_only
>   max_distance_to_other_zones 4
>   min_distance_group_placement 4
>   temp_min_distance_group_placement 8
> }
>
> /* birds
> create_object BIRD_TYPE {
>   number_of_objects 6
>   set_scaling_to_map_size
> }
> ```

**Vitruvius:** This remark is never closed. To the game everything after `/*` is remark until its own `*/` comes, so the script after it is not read.

Here it is as it should be:

```rms
/* birds */
```

I found nothing else wrong in what you sent. I take for granted that `BIRD_TYPE` is defined in a part you did not send.

---

### 119

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> /* OBJECTS_GENERATION: Places units, buildings, and resources on the map */
> <OBJECTS_GENERATION>
> /* Town Center placement - placed at land origin for every player */
> create_object TOWN_CENTER
> {
>   set_place_for_every_player            /* Places TC for each player land */
>   find_closest                /* Place at closest valid location to land origin */
> }
> /* Villager placement - automatic count based on civilization */
> create_object VILLAGER
> {
>   set_place_for_every_player            /* Places VILLAGER for each player land */
>   min_distance_to_players       3    /* Minimum distance of VILLAGER generation from player origin */
>   max_distance_to_players       5    /* Maximum distance of VILLAGER generation from player origin */
> }
> /* Scout placement */
> create_object SCOUT
> {
>   set_place_for_every_player          /* Places SCOUT for each player land */
>   min_distance_to_players       6    /* Minimum distance of SCOUT generation from player origin */
>   max_distance_to_players       4    /* Maximum distance of SCOUT generation from player origin */
> }
> /* Near Stone */
> create_object STONE
> {
>   number_of_objects           4    /* How many STONE tiles per group */
>   number_of_groups           2    /* How many groups of STONE per player */
>   set_tight_grouping              /* Grouping type set to tight for this STONE */
>   set_gaia_object_only            /* Required for gaia objects placed per-player */
>   set_place_for_every_player          /* Places STONE for each player land */
>   min_distance_to_players       8    /* Minimum distance of STONE generation from player origin */
>   max_distance_to_players       16    /* Maximum distance of STONE generation from player origin */
>   avoid_forest_zone           2    /* Avoid FOREST tile to prevent trapped Resource
>   enable_tile_shuffling            /* Increases randomness of object positions */
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `SCOUT` must lie at least 6 tiles from the players and at most 4. No tile does both, so none is placed. The two numbers have changed places.

```rms
create_object SCOUT
{
  set_place_for_every_player          /* Places SCOUT for each player land */
  min_distance_to_players       4    /* Minimum distance of SCOUT generation from player origin */
  max_distance_to_players       6    /* Maximum distance of SCOUT generation from player origin */
}
```

**2.** This remark is never closed. To the game everything after `/*` is remark until its own `*/` comes, so the script after it is not read.

```rms
/* Avoid FOREST tile to prevent trapped Resource */
```

I have read it, not played it: generate it once and look.

---

### 120

> **They ask:** It works on some settings and not on others.
>
> > *[Map of 3,310 characters, whole in the lesson itself.]*

**Vitruvius:** The `endif` that belongs to `if DESERT_MAP` is gone. Each `if` needs one, however many `elseif` stand between.

Put this in its place:

```rms
if DESERT_MAP
   create_terrain GRASS3
{
  base_terrain                   DIRT
  number_of_clumps               30
  spacing_to_other_terrain_types 0
  land_percent                   2
  set_scale_by_size
}
elseif ALPINE_MAP
create_terrain GRASS
{
  base_terrain                   GRASS2
  number_of_clumps               30
  spacing_to_other_terrain_types 0
  land_percent                   2
  set_scale_by_size
}
else
create_terrain DIRT3
{
  base_terrain                   GRASS
  number_of_clumps               30
  spacing_to_other_terrain_types 0
  land_percent                   2
  set_scale_by_size
}
endif
```

I found nothing else wrong in what you sent.

---

### 121

> **They ask:** One ground covers far too much.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain THAMES_BANK { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain THAMES_BANK { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain THAMES_BANK { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain THAMES_BANK { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain THAMES_BANK { base_terrain PLACEHOLDER_TERRAIN_A land_percent 1000 number_of_clumps 512 set_scale_by_groups }
>   create_terrain THAMES_BANK { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain THAMES_BANK { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain THAMES_BANK { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>
>   create_terrain PLACEHOLDER_TERRAIN_B
>   {
>     base_terrain NORTHERN_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 6
>   }
>
>   create_terrain THAMES_BANK
>   {
>     base_terrain NORTHERN_TERRAIN
>     number_of_tiles (128 * MAPSCALE_SIDE)
>     number_of_clumps (64 * MAPSCALE_SIDE)
>     spacing_to_specific_terrain PLACEHOLDER_TERRAIN_B 5
>     terrain_mask 1
>   }
>
>   create_terrain THAMES_BANK
>   {
>     base_terrain NORTHERN_TERRAIN
>     number_of_tiles (128 * MAPSCALE_SIDE)
>     number_of_clumps (64 * MAPSCALE_SIDE)
>     spacing_to_specific_terrain PLACEHOLDER_TERRAIN_B 2
>     terrain_mask 1
>   }
> ```

**Vitruvius:** A percentage cannot pass 100, and here it does. I took the zeros away, which leaves 100. If you meant another share, write that.

The piece mended:

```rms
create_terrain THAMES_BANK { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
```

I found nothing else wrong in what you sent. I take for granted that `THAMES_BANK`, `NORTHERN_TERRAIN` are defined in a part you did not send.

---

### 122

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DIRT2 { base_terrain GRASS2 spacing_to_other_terrain_types 1 number_of_clumps 9320 land_percent 100 }
> create_terrain DLC_DESERTGRAVEL { base_terrain DIRT2 spacing_to_other_terrain_types 1 number_of_clumps 9320 land_percent 100 }
> create_terrain REED_FOREST { base_terrain DLC_DESERTGRAVEL spacing_to_other_terrain_types 1 number_of_clumps 9320 land_percent 100 }
>
> create_terrain REED_FOREST { base_terrain GRASS set_avoid_player_start_areas 13 number_of_clumps 9320 land_percent 100 }
> create_terrain GRASS2 { base_terrain REED_FOREST spacing_to_other_terrain_types 1 number_of_clumps 9320 land_percent 100 }
> create_terrain DIRT2 { base_terrain GRASS2 spacing_to_other_terrain_types 1 number_of_clumps 9320 land_percent 100 }
> create_terrain DLC_DESERTGRAVEL { base_terrain DIRT2 spacing_to_other_terrain_types 1 number_of_clumps 9320 land_percent 100 }
> create_terrain REED_FOREST { base_terrain DLC_DESERTGRAVEL spacing_to_other_terrain_types 1 number_of_clumps 9320 land_percent 100 }
>
> create_terrain REED_FOREST { base_terrain GRASS set_avoid_player_start_areas 13 number_of_clumps 9320 land_percent 100 }
> create_terrain GRAS2 { base_terrain REED_FOREST spacing_to_other_terrain_types 1 number_of_clumps 9320 land_percent 100 }
> create_terrain DIRT2 { base_terrain GRASS2 spacing_to_other_terrain_types 1 number_of_clumps 9320 land_percent 100 }
> create_terrain DLC_DESERTGRAVEL { base_terrain DIRT2 spacing_to_other_terrain_types 1 number_of_clumps 9320 land_percent 100 }
> create_terrain REED_FOREST { base_terrain DLC_DESERTGRAVEL spacing_to_other_terrain_types 1 number_of_clumps 9320 land_percent 100 }
>
> create_terrain REED_FOREST { base_terrain GRASS set_avoid_player_start_areas 13 number_of_clumps 9320 land_percent 100 }
> create_terrain GRASS2 { base_terrain REED_FOREST spacing_to_other_terrain_types 1 number_of_clumps 9320 land_percent 100 }
> create_terrain DIRT2 { base_terrain GRASS2 spacing_to_other_terrain_types 1 number_of_clumps 9320 land_percent 100 }
> }
> create_terrain DLC_DESERTGRAVEL { base_terrain DIRT2 spacing_to_other_terrain_types 1 number_of_clumps land_percent 100 }
> create_terrain REED_FOREST { base_terrain DLC_DESERTGRAVEL spacing_to_other_terrain_types 1 number_of_clumps 9320 land_percent 1000 }
>
> create_terrain REED_FOREST { base_terrain GRASS set_avoid_player_start_areas 13 number_of_clumps 9320 land_percent 100 }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** There is no `GRAS2`. The name is `GRASS2`. The game does not complain of a name it does not know, so you only see it on the map.

```rms
create_terrain GRASS2 { base_terrain REED_FOREST spacing_to_other_terrain_types 1 number_of_clumps 9320 land_percent 100 }
```

**2.** After `create_terrain DIRT2` stands a second `}` that closes nothing. Take it out.

```rms
create_terrain DIRT2 { base_terrain GRASS2 spacing_to_other_terrain_types 1 number_of_clumps 9320 land_percent 100 }
```

**3.** `number_of_clumps` stands there without its number. It needs one. Which you had, I cannot see; I wrote 9320, so change it if you meant another.

```rms
create_terrain DLC_DESERTGRAVEL { base_terrain DIRT2 spacing_to_other_terrain_types 1 number_of_clumps 9320 land_percent 100 }
```

**4.** `land_percent 1000` is more than the whole map. The value goes from 0 to 100. I suppose a zero slipped in, and wrote 100; look whether that is what you wanted.

```rms
create_terrain REED_FOREST { base_terrain DLC_DESERTGRAVEL spacing_to_other_terrain_types 1 number_of_clumps 9320 land_percent 100 }
```

I have read it, not played it: generate it once and look. I take for granted that `REED_FOREST` is defined in a part you did not send.

---

### 123

> **They ask:** I ask for STONE for every player, and nobody gets any.
>
> ```rms
> <OBJECTS_GENERATION>
> /* near stone */
> create_object STONE {
>   number_of_objects 3
>   number_of_groups 2
>   group_placement_radius 1
>   set_tight_grouping
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 15
>   set_circular_placement
>   min_distance_group_placement 3
>   max_distance_to_other_zones 4
>   temp_min_distance_group_placement 8
>   avoid_forest_zone 3
>   avoid_actor_area 6730
> }
>
> /* relics */
> create_object RELIC {
>   terrain_to_place_on DIRT3
>   min_distance_group_placement 1
>   if TINY_MAP
>     number_of_objects 5
>     temp_min_distance_group_placement 11
>   elseif SMALL_MAP
>     number_of_objects 5
>     temp_min_distance_group_placement 12
>   elseif MEDIUM_MAP
>     number_of_objects 5
>     temp_min_distance_group_placement 13
>   elseif LARGE_MAP
>     number_of_objects 7
>     temp_min_distance_group_placement 14
>   elseif HUGE_MAP
>     number_of_objects 8
>     temp_min_distance_group_placement 15
>   else
>     number_of_objects 999
>     temp_min_distance_group_placement 35
>   endif
> }
> ```

**Vitruvius:** For things that belong to nobody, such as STONE, `set_place_for_every_player` works only together with `set_gaia_object_only`. That line is gone.

Put this in its place:

```rms
create_object STONE {
  number_of_objects 3
  number_of_groups 2
  group_placement_radius 1
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 15
  set_circular_placement
  min_distance_group_placement 3
  max_distance_to_other_zones 4
  temp_min_distance_group_placement 8
  avoid_forest_zone 3
  avoid_actor_area 6730
}
```

Everything else may stay as it is. Generate the map and see.

---

### 124

> **They ask:** Is anything wrong here?
>
> ```rms
> <ELEVATION_GENERATION>
> create_elevation 7
> {
>      base_terrain DIRT
>      number_of_clumps 30
>      number_of_tiles 9500
>      set_scale_by_groups
>      set_scale_by_size
>      spacing 4
> }
>
> <CONNECTION_GENERATION>
> create_connect_all_players_land
> {
>   replace_terrain WATER GRASS2
>   replace_terrain BEACH GRASS2
>   terrain_cost WATER 40
>   terrain_cost FOREST 1
>   terrain_cost PINE_FOREST 1
>   terrain_cost SHALLOW 1
>   terrain_cost GRASS 3
>   terrain_cost GRASS2 1
>   terrain_cost GRASS3 3
>   terrain_cost BEACH 40
>   terrain_size WATER 15 0
>   terrain_size BEACH 7 0
>   terrain_size GRASS 0 0
>   terrain_size GRASS2 0 0
>   terrain_size GRASS3 0 0
>   terrain_size FOREST 0 0
>   terrain_size PINE_FOREST 0 0
> }
> ```

**Vitruvius:** This piece is sound: every one of the 2 blocks is closed, and every command is spelled rightly and stands where it belongs. Whether it plays well is another question, and that one the game must answer.

---

### 125

> **They ask:** Is a comment able to break a map?
>
> > *[Map of 3,298 characters, whole in the lesson itself.]*

**Vitruvius:** `/*` sticks to the word behind it. The game splits the script at spaces, so it does not see the mark, and reads your remark as commands.

So it should stand:

```rms
/* near gold */
```

Everything else may stay as it is. Generate the map and see.

---

### 126

> **They ask:** Part of my map is only there sometimes.
>
> ```rms
> <TERRAIN_GENERATION>
>   if MAPSIZE_ABOVE_SMALL
>     create_terrain PLACEHOLDER_TERRAIN_A { base_terrain SPAWN_TERRAIN land_percent 100 number_of_clumps 512 set_scale_by_groups spacing_to_other_terrain_types 1 }
>     create_terrain OUTSIDE_FOREST { base_terrain SPAWN_TERRAIN number_of_tiles (178 * MAPSCALE_SIDE) number_of_clumps (12 * MAPSCALE_SIDE) set_avoid_player_start_areas 20 }
>     create_terrain SPAWN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>
>     create_terrain PLACEHOLDER_TERRAIN_A { base_terrain SPAWN_TERRAIN land_percent 100 number_of_clumps 512 set_scale_by_groups spacing_to_other_terrain_types 1 }
>     create_terrain OUTSIDE_FOREST { base_terrain SPAWN_TERRAIN number_of_tiles (178 * MAPSCALE_SIDE) number_of_clumps (12 * MAPSCALE_SIDE) set_avoid_player_start_areas 20 }
>     create_terrain SPAWN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>
>   if MAPSIZE_ABOVE_TINY
>     create_terrain PLACEHOLDER_TERRAIN_A { base_terrain SPAWN_TERRAIN land_percent 100 number_of_clumps 512 set_scale_by_groups spacing_to_other_terrain_types 1 }
>     create_terrain OUTSIDE_FOREST { base_terrain SPAWN_TERRAIN number_of_tiles (178 * MAPSCALE_SIDE) number_of_clumps (12 * MAPSCALE_SIDE) set_avoid_player_start_areas 20 }
>     create_terrain SPAWN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   endif
> ```

**Vitruvius:** `if MAPSIZE_ABOVE_SMALL` is opened and never closed: `endif` is missing. Without it the condition goes on, and where it is false the game skips far more than you meant.

Mended:

```rms
if MAPSIZE_ABOVE_SMALL
  create_terrain PLACEHOLDER_TERRAIN_A { base_terrain SPAWN_TERRAIN land_percent 100 number_of_clumps 512 set_scale_by_groups spacing_to_other_terrain_types 1 }
  create_terrain OUTSIDE_FOREST { base_terrain SPAWN_TERRAIN number_of_tiles (178 * MAPSCALE_SIDE) number_of_clumps (12 * MAPSCALE_SIDE) set_avoid_player_start_areas 20 }
  create_terrain SPAWN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }

  create_terrain PLACEHOLDER_TERRAIN_A { base_terrain SPAWN_TERRAIN land_percent 100 number_of_clumps 512 set_scale_by_groups spacing_to_other_terrain_types 1 }
  create_terrain OUTSIDE_FOREST { base_terrain SPAWN_TERRAIN number_of_tiles (178 * MAPSCALE_SIDE) number_of_clumps (12 * MAPSCALE_SIDE) set_avoid_player_start_areas 20 }
  create_terrain SPAWN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
endif
```

Everything else may stay as it is. Generate the map and see. I take for granted that `SPAWN_TERRAIN`, `OUTSIDE_FOREST` are defined in a part you did not send.

---

### 127

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain LEAVES {
>   base_terrain GRASS
>   land_percent 8
>   number_of_clumps 8
>   set_scale_by_groups
>   terrain_mask 1
>
> /* =================================================================================================== */
> <CONNECTION_GENERATION>
>
> // used to create the springs and streams
> create_connect_to_nonplayer_land {
>   replace_terrain GRASS SHALLOW
>   terrain_cost GRASS 5
>   terrain_size GRASS 1 0
>
>   replace_terrain DLC_RAINFOREST SHALLOW
>   terrain_cost DLC_RAINFOREST 5
>   terrain_size DLC_RAINFOREST 1 0
>
>   replace_terrain GRAVEL_DESERT DLC_NEWSHALLOW
>   terrain_cost GRAVEL_DESERT 5
>   terrain_size GRAVEL_DESERT 2 0
>
>   replace_terrain GRAVEL_DRY DLC_WATER5
>   terrain_cost GRAVEL_DRY 5
>   terrain_size GRAVEL_DRY 3 0
>
>   replace_terrain GRAVEL_WET DLC_WATER5
>   terrain_cost GRAVEL_WET 5
>   terrain_size GRAVEL_WET 4 0
>
>   replace_terrain BEACH_WET WATER
>   terrain_cost BEACH_WET 5
>   terrain_size BEACH_WET 5 0
>
>   replace_terrain BEACH_DRY WATER
>   terrain_cost BEACH_DRY 5
>   terrain_size BEACH_DRY 6 0
>
>   replace_terrain BEACH WATER
>   terrain_cost BEACH 5
>   terrain_size BEACH 6 0
>
>   replace_terrain DLC_NEWSHALLOW WATER
>   terrain_cost DLC_NEWSHALLOW 5
>   terrain_size DLC_NEWSHALLOW 6 0
>
>   replace_terrain DLC_WATER5 MED_WATER
>   terrain_cost DLC_WATER5 5
>   terrain_size DLC_WATER5 7 0
>
>   replace_terrain WATER DEEP_WATER
>   terrain_cost WATER 5
>   terrain_size WATER 8 0
>
>   replace_terrain MED_WATER DEEP_WATER
>   terrain_cost MED_WATER 5
>   terrain_size MED_WATER 9 0
>
>   replace_terrain DEEP_WATER DLC_WATER4
>   terrain_cost DEEP_WATER 5
>   terrain_size DEEP_WATER 10 0
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** The block of `create_terrain LEAVES` is opened and never closed: its `}` is missing. What follows is then read as if it still belonged to that block.

```rms
create_terrain LEAVES {
  base_terrain GRASS
  land_percent 8
  number_of_clumps 8
  set_scale_by_groups
  terrain_mask 1
}
```

**2.** That is a remark as C or XS writes it. Here only `/* ... */` is one, with spaces inside the marks.

```rms
/* used to create the springs and streams */
```

Everything else may stay as it is. Generate the map and see. I take for granted that `GRAVEL_DRY`, `GRAVEL_WET`, `BEACH_DRY` are defined in a part you did not send.

---

### 128

> **They ask:** Can you mend this?
>
> > *[Map of 4,602 characters, whole in the lesson itself.]*

**Vitruvius:** `set_tight grouping` must be one word: `set_tight_grouping`. Cut in two, it is no command, and the setting is lost.

The piece mended:

```rms
create_object GOLD {
  number_of_groups 1
  number_of_objects rnd(4,8)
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

I found nothing else wrong in what you sent. I take for granted that `REED_TREE`, `SANDBANK_TERRAIN`, `PLAYER_LAND_TERRAIN`, `COMMON_FORAGE` are defined in a part you did not send.

---

### 129

> **They ask:** Just show me the faulty line and its cure.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object DESERT_TREE_A
> {
>   number_of_objects 1000
>   set_scaling_to_map_size
>   set_gaia_object_only
>   terrain_to_place_on DESERT
>   temp_min_distance_group_placement 1
> }
>
> create_object DESERT_TREE_B
> {
>   number_of_objects 1000
>   set_scaling_to_map_size
>   set_gaia_object_only
>   terrain_to_place_on DIRT2
>   temp_min_distance_group_placement 1
> }
>
> create_object SNOW_PINE_TREE
> {
>   number_of_objects 1000
>   set_scaling_to_map_size
>   set_gaia_object_only
>   terrain_to_place_on SNOW_LEAVES
>   temp_min_distance_group_placement 1
> }
>
> create_object SNOW_TREE_A
> {
>   number_of_objects 1000
>   set_scaling_to_map_size
>   set_gaia_object_only
>   terrain_to_place_on DIRT_SNOW
>   temp_min_distance_group_placement 1
> }
>
> /* stuff in the forest */
>
> create_object RELIC
> {
>   start random
>     percent_chance   10
>        number_of_objects 5
>     percent_chance   10
>        number_of_objects 6
>     percent_chance   20
>        number_of_objects 7
>     percent_chance   30
>        number_of_objects 8
>     percent_chance   20
>        number_of_objects 9
>     percent_chance   10
>        number_of_objects 10
>   end_random
>   min_distance_to_players 30
>    set_circular_placement
>   temp_min_distance_group_placement 25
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

### 130

> **They ask:** check this please
>
> > *[Map of 3,381 characters, whole in the lesson itself.]*

**Vitruvius:** `Land_position` has capitals, and this language tells large letters from small ones. Commands are written small: `land_position`.

The piece mended:

```rms
create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   95  74  clumping_factor 40 }
```

I found nothing else wrong in what you sent.

---

[Next page](wounds_v1_05.md)
