# Bug and cure: real maps, broken and mended, page 5 of 34

### 131

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <PLAYER_SETUP>
>   random_placement
>   ai_info_map_type ISLANDS 0 0 0
> #include_drs thebr_setup.inc
>
> <LAND_GENERATION>
> base_terrain LAYER_F
>
> create_player_lands
> {
>   terrain_type                     LAYER_B
>   land_percent                     35
>   base_size                        15 /* raised from 14 */
> if TINY_MAP
>   left_border                      7
>   right_border                     7
>   top_border                       7
>   bottom_border                    7
> elseif SMALL_MAP
>   left_border                      7
>   right_border                     7
>   top_border                       7
>   bottom_border                    7
> elseif MEDIUM_MAP
>   left_border                      7
>   right_border                     7
>   top_border                       7
>   bottom_border                    7
> else
>   left_border                      6
>   right_border                     6
>   top_border                       6
>   bottom_border                    6
> endif
>   border_fuzziness                 11
> if HUGE_MAP
>   circle_radius        37 0
> else if GIGANTIC_MAP
>   circle_radius        37 0
> elseif LUDIKRIS_MAP
>   circle_radius        37 0
> else
>   circle_radius        34 0
> endif
>
> if TINY_MAP
>   other_zone_avoidance_distance    11
> elseif SMALL_MAP
>   other_zone_avoidance_distance    11
> elseif MEDIUM_MAP
>   other_zone_avoidance_distance    11
> else
>   other_zone_avoidance_distance    11 /* 10 */
> endif
>
> clumping_factor 22
> }
>
> /* ************** RESOURCE ISLANDS ************
>
> create_land
> {
>   spacing_to_other_terrain_types 3
>     terrain_type                     LAYER_E
>   land_percent                     1
>   border_fuzziness                 10
>   other_zone_avoidance_distance    7
>   land_id                          20
>   left_border                      30
>   right_border                     30
>   top_border                       30
>   bottom_border                    30
> zone 56
> }
>
> create_land
> {
>     terrain_type                     LAYER_E
>   land_percent                     1
>   border_fuzziness                 10
>   other_zone_avoidance_distance    7
>   land_id                          23
>   left_border                      30
>   right_border                     30
>   top_border                       30
>   bottom_border                    30
> }
> zone 57
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

```rms
create_player_lands
{
  terrain_type                     LAYER_B
  land_percent                     35
  base_size                        15 /* raised from 14 */
if TINY_MAP
  left_border                      7
  right_border                     7
  top_border                       7
  bottom_border                    7
elseif SMALL_MAP
  left_border                      7
  right_border                     7
  top_border                       7
  bottom_border                    7
elseif MEDIUM_MAP
  left_border                      7
  right_border                     7
  top_border                       7
  bottom_border                    7
else
  left_border                      6
  right_border                     6
  top_border                       6
  bottom_border                    6
endif
  border_fuzziness                 11
if HUGE_MAP
  circle_radius        37 0
elseif GIGANTIC_MAP
  circle_radius        37 0
elseif LUDIKRIS_MAP
  circle_radius        37 0
else
  circle_radius        34 0
endif

if TINY_MAP
  other_zone_avoidance_distance    11
elseif SMALL_MAP
  other_zone_avoidance_distance    11
elseif MEDIUM_MAP
  other_zone_avoidance_distance    11
else
  other_zone_avoidance_distance    11 /* 10 */
endif

clumping_factor 22
}
```

**2.** The `*/` at the end of this remark is missing, and the remark swallows what comes after it. A later `*/` does not save you, for remarks may stand inside one another, and each needs its own end.

```rms
/* ************** RESOURCE ISLANDS ************ */
```

**3.** In `create_land` stands `spacing_to_other_terrain_types 3`, a word for `create_terrain`. `create_land` does not know it.

```rms
create_land
{
    terrain_type                     LAYER_E
  land_percent                     1
  border_fuzziness                 10
  other_zone_avoidance_distance    7
  land_id                          20
  left_border                      30
  right_border                     30
  top_border                       30
  bottom_border                    30
zone 56
}
```

**4.** `zone 57` stands below the `}` of `create_land`, outside every block, and there it means nothing. It belongs inside.

```rms
create_land
{
    terrain_type                     LAYER_E
  land_percent                     1
  border_fuzziness                 10
  other_zone_avoidance_distance    7
  land_id                          23
  left_border                      30
  right_border                     30
  top_border                       30
  bottom_border                    30
zone 57
}
```

The rest of the piece is sound. The game has the last word.

---

### 132

> **They ask:** The first part works and the rest does not. Where is the break?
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

**Vitruvius:** The block of `create_terrain MIDDLE_BLEND` is opened and never closed: its `}` is missing. What follows is then read as if it still belonged to that block.

Mended:

```rms
create_terrain MIDDLE_BLEND
{
  base_terrain MIDDLE_TERRAIN
  land_percent 100
  number_of_clumps 512
  terrain_mask 1
}
```

The rest is in order. I take for granted that `MIDDLE_TERRAIN`, `MIDDLE_BLEND` are defined in a part you did not send.

---

### 133

> **They ask:** Check the braces and the spelling for me.
>
> ```rms
> <OBJECTS_GENERATION>
> if SY_PILGRIMS
>
> /* ****************************************************** */
> <ELEVATION_GENERATION>
> elseif SY_SEIZE_THE_HUMP
>
> <ELEVATION_GENERATION>
>   create_elevation        5
>   {
>     base_terrain                DIRT3
>     number_of_clumps     20
>     number_of_tiles     8000
>     set_scale_by_groups
>     set_scale_by_size
>   }
>
>   create_elevation        7
>   {
>     base_terrain                DIRT3
>     number_of_clumps     6
>     number_of_tiles     3000
>     set_scale_by_groups
>     set_scale_by_size
>   }
> endif
> ```

**Vitruvius:** I find no fault in it: every one of the 2 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. If the map still misbehaves, the cause lies in another part: send me that one too.

---

### 134

> **They ask:** I added one line and nothing changes.
>
> ```rms
> <OBJECTS_GENERATION>
> /* circle walls */
> /*
> create_object BLANKOBJECT {
> number_of_objects 4
> set_place_for_every_player
> min_distance_to_players 18
> max_distance_to_players 18
> find_closest
> actor_area 1
> actor_area_radius 5
> }
>
> create_object BLANKOBJECT {
> number_of_objects 4
> set_place_for_every_player
> min_distance_to_players 18
> max_distance_to_players 18
> find_closest
> actor_area 2
> actor_area_radius 2
> }
>
> create_object ONGRID_PLACEHOLDER {
>   number_of_objects 250
>   second_object PALISADE_WALL
>   set_place_for_every_player
>   min_distance_to_players 18
>   max_distance_to_players 19
>   set_circular_placement
>   avoid_actor_area 2
>   terrain_to_place_on GRASS2
>   actor_area 6730
>   actor_area_radius 4
>
> }
> create_object ONGRID_PLACEHOLDER {
>   number_of_objects 10
>   second_object PALISADE_WALL
>   set_place_for_every_player
>   min_distance_to_players 18
>   max_distance_to_players 19
>   set_circular_placement
>   avoid_actor_area 2
>   terrain_to_place_on BEACH
>   actor_area 6730
>   actor_area_radius 4
> }
>
> create_object TERRAIN_BLOCKER {
>   number_of_objects 9320
>   set_scaling_to_map_size
>   set_place_for_every_player
>   avoid_actor_area 6017
>   max_distance_to_players 19
>   set_gaia_object_only
>   avoid_actor_area 2
>   actor_area 3
>   actor_area_radius 1
>   second_object FLAG_A
> }
>
> create_object PALISADE_WALL {
>   set_place_for_every_player
>   min_distance_to_players 18
>   max_distance_to_players 19
>   actor_area_to_place_in 2
>   terrain_to_place_on GRASS2
>   avoid_actor_area 3
> }
>
> */
>
> /* legacy square walls */
>
> create_object PALISADE_WALL {
>   number_of_clumps 6
>   set_place_for_every_player
>   min_distance_to_players 17
>   max_distance_to_players 17
>   actor_area 6730
>   actor_area_radius 4
> }
>
> create_object VILLAGER {
>   set_place_for_every_player
>   min_distance_to_players 5
>   max_distance_to_players 7
>   set_circular_placement
>   min_distance_group_placement 1
> }
>
> create_object SCOUT {
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 8
>   set_circular_placement
>   min_distance_group_placement 1
> }
> ```

**Vitruvius:** In `create_object PALISADE_WALL` stands `number_of_clumps 6`, a word for `create_terrain` or `create_elevation`. `create_object` does not know it.

So it should stand:

```rms
create_object PALISADE_WALL {
  set_place_for_every_player
  min_distance_to_players 17
  max_distance_to_players 17
  actor_area 6730
  actor_area_radius 4
}
```

The rest is in order.

---

### 135

> **They ask:** Only the wrong line and the right one, please.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object RELIC
> {
>   number_of_objects 5
>   min_distance_to_players 25
>   set_gaia_object_only
>   temp_min_distance_group_placement 25
> }
> if REGICIDE /* regicide objects */
> create_object VILLAGER
> {
>   number_of_objects             rnd(6, 9)
>   set_place_for_every_player
>   min_distance_to_players       6
>   max_distance_to_players       6
> }
> create_object KING
> {
>   set_place_for_every_player
>   min_distance_to_players       6
>   max_distance_to_players       6
> }
> create_object CASTLE
> {
>   set_place_for_every_player
>   min_distance_to_players    10
>   max_distance_to_players    10
> }
> endif
> ```

**Vitruvius:** Wrong:

```rms
number_of_objects rnd(6, 9)
```

Right:

```rms
number_of_objects rnd(6,9)
```

The game splits the script at every space, so `rnd(6, 9)` falls in two. Write it in one piece: `rnd(6,9)`.

---

### 136

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain VODA
> {
> base_terrain MED_WATER
> number_of_clumps               1000
> spacing_to_other_terrain_types 0
> land_percnt 100
> terrain_mask 2
> }
>
> create_terrain MED_WATER
> {
> base_terrain DLC_WATER4
> number_of_clumps               1000
> spacing_to_other_terrain_types 0
> land_percent 100
> }
>
> create_terrain MED_WATER
> {
> base_terrain DLC_WATER4
> number_of_clumps               1000
> spacing_to_other_terrain_types 0
> land_percent 100
> }
>
> create_terrain DEEP_WATER
> {
> base_terrain MED_WATER
> number_of_clumps               12
> spacing_to_other_terrain_types 3
> land_percent 20
> }
>
> create_terrain DLC_WATER4
> {
> base_terrain DEEP_WATER
> number_of_clumps               6
> spacing_to_other_terrain_types 9
> land_percent 2
> }
>
> create_terrain MED_WATER
> {
> base_terrain DEEP_WATER
> number_of_clumps               1000
> spacing_to_other_terrain_types 0
> land_percent 100
> terrain_mask 2
> }
>
> create_terrain MED_WATER
> {
> base_terrain DLC_WATER4
> number_of_clumps               1000
> spacing_to_other_terrain_types 0
> land_percent 100
> terrain_mask 2
> }
>
> /* PH WATER MASKING END */
>
> /* COLOR CORRECTION CHUNK */
>
> if PH_DESERT
>   color_correction  CC_DESERT
> elseif PH_AFRICAN
>   color_correction  CC_DESERT
> elseif PH_TROPHICALSOUTH
>   color_correction  CC_JUNGLE
> elseif PH_TROPHICALEAST
>   color_correction  CC_JUNGLE
> elseif PH_AUTUMN
>   color_correction  CC_AUTUMN
> elseif PH_FROZEN
>   color_correction  CC_WINTER
> else
>
> <OBJECTS_GENERATION>
>
> #define GNR_NORMALTC
> #define GNR_STARTVILLS
> #define GNR_CLASSICSCOUT
>
> #define GNR_REGICIDE_SPECIALTOWER /* only tower + king*/
>
> #define GNR_RESSUPERCLOSE
>
> #define GNR_GIVEHERD_A
> #define GNR_GIVEHERD_B
>
> #define GNR_HERD4CLASSIC_A
> #define GNR_HERD22CLASSIC_B
>
> #define GNR_GIVEHUNT
> #define GNR_HUNT4MODERN
> #define GNR_HUNTGROUPS_2
>
> #define GNR_GIVELURES
> #define GNR_CLASSICLURES_ONE
>
> #define GNR_STARTINGGOLD
> #define GNR_STARTINGSTONE
> #define GNR_STARTGOLD4M
> #define GNR_STARTSTONE3M
>
> #define GNR_FARGMODERN_GIVE
> #define GNR_FARSMODERN_GIVE
>
> #define GNR_FARG_GENEROUSPLUS
> #define GNR_FARS_GENEROUSPLUS
>
> #define GNR_FARG_AVOID20PL
> #define GNR_FARS_AVOID20PL
>
> #define GNR_GIVERELICS
> #define GNR_RELICMODERN_MEDIUM
>
> #define GNR_6KER
>
> #define GNR_HOMESTRAGGLE
>
> #define GNR_STANDARDFISH
> #define GNR_ABIRDS_ONLY
>
> #include_drs GeneratingObjects.inc
>
> <ELEVATION_GENERATION>
>
> create_elevation        3
> {
>   base_terrain                DIRT
>   number_of_clumps     14
>   number_of_tiles     2000
> enable_balanced_elevation
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `land_percnt` is no command; the name is `land_percent`. The game says nothing about it: it passes over the word, and the setting is lost.

```rms
create_terrain VODA
{
base_terrain MED_WATER
number_of_clumps               1000
spacing_to_other_terrain_types 0
land_percent 100
terrain_mask 2
}
```

**2.** `if PH_DESERT` is opened and never closed: `endif` is missing. Without it the condition goes on, and where it is false the game skips far more than you meant.

```rms
if PH_DESERT
  color_correction  CC_DESERT
elseif PH_AFRICAN
  color_correction  CC_DESERT
elseif PH_TROPHICALSOUTH
  color_correction  CC_JUNGLE
elseif PH_TROPHICALEAST
  color_correction  CC_JUNGLE
elseif PH_AUTUMN
  color_correction  CC_AUTUMN
elseif PH_FROZEN
  color_correction  CC_WINTER
else
endif
```

**3.** Before `*/` a space is missing. The mark must stand alone, or the remark never ends.

```rms
/* only tower + king */
```

I found nothing else wrong in what you sent.

---

### 137

> **They ask:** Is my comment style correct?
>
> ```rms
> <TERRAIN_GENERATION>
> // SECONDARY PATCH
>
> if PH_FROZEN
>   create_terrain   LAYER_A
> else
>   create_terrain   LAYER_C
> endif
> {
> if PH_FROZEN
>   base_terrain         LAYER_C
> else
>   base_terrain         LAYER_A
> endif
>   number_of_clumps               24
>   spacing_to_other_terrain_types 0
>   land_percent                   2
>   set_scale_by_size
> terrain_mask 1
> }
>
> /* LAYER E+F Patch */
>
>    create_terrain LAYER_E
> {
> if PH_FROZEN
>   base_terrain         LAYER_C
> else
>   base_terrain         LAYER_A
> endif
>   number_of_clumps               20
>   spacing_to_other_terrain_types 0
>   land_percent                   2
>   set_scale_by_size
> terrain_mask 1
> }
>
>    create_terrain LAYER_F
> {
> if PH_FROZEN
>   base_terrain         LAYER_C
> else
>   base_terrain         LAYER_A
> endif
>   number_of_clumps               14
>   spacing_to_other_terrain_types 0
>   land_percent                   1
>   set_scale_by_size
> terrain_mask 1
> }
> ```

**Vitruvius:** That is a remark as C or XS writes it. Here only `/* ... */` is one, with spaces inside the marks.

So it should stand:

```rms
/* SECONDARY PATCH */
```

Nothing else here troubles me. Try it in the game.

---

### 138

> **They ask:** I get the wrong case on some settings.
>
> ```rms
> <LAND_GENERATION>
>   base_terrain WATER_SHALLOW
>
>   create_land
>   {
>     terrain_type SHALLOWS
>     land_percent 100
>     base_size 2
>     clumping_factor 15
>     top_border 44
>     left_border 44
>     right_border 44
>     bottom_border 44
>     land_position 50 50
>     land_id 420
>   }
>
>   create_player_lands
>   {
>     terrain_type COASTAL_TERRAIN
>     land_percent 100
>     base_size 4
>     clumping_factor 15
>     top_border 12
>     left_border 12
>     right_border 12
>     bottom_border 12
>     border_fuzziness 6
>
>     if MAPSIZE_MINI
>       circle_radius 27 0
>     elseif MAPSIZE_TINY
>       circle_radius 28 0
>     elseif MAPSIZE_SMALL
>       circle_radius 28 0
>     elseif MAPSIZE_MEDIUM
>       circle_radius 29 0
>     elseif MAPSIZE_NORMAL
>       circle_radius 30 0
>     elseif MAPSIZE_LARGE
>       circle_radius 31 0
>     elseif MAPSIZE_HUGE
>       circle_radius 32 0
>     elseif MAPSIZE_GIANT
>       circle_radius 33 0
>     elseif MAPSIZE_MASSIVE
>       circle_radius 33 0
>     elseif MAPSIZE_ENORMOUS
>       circle_radius 33 0
>     elseif MAPSIZE_COLOSSAL
>       circle_radius 33 0
>     elseif MAPSIZE_INCREDIBLE
>       circle_radius 33 0
>     else if MAPSIZE_MONSTROUS
>       circle_radius 33 0
>     elseif MAPSIZE_LUDICROUS
>       circle_radius 33 0
>     endif
>   }
> ```

**Vitruvius:** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

Here it is as it should be:

```rms
create_player_lands
{
  terrain_type COASTAL_TERRAIN
  land_percent 100
  base_size 4
  clumping_factor 15
  top_border 12
  left_border 12
  right_border 12
  bottom_border 12
  border_fuzziness 6

  if MAPSIZE_MINI
    circle_radius 27 0
  elseif MAPSIZE_TINY
    circle_radius 28 0
  elseif MAPSIZE_SMALL
    circle_radius 28 0
  elseif MAPSIZE_MEDIUM
    circle_radius 29 0
  elseif MAPSIZE_NORMAL
    circle_radius 30 0
  elseif MAPSIZE_LARGE
    circle_radius 31 0
  elseif MAPSIZE_HUGE
    circle_radius 32 0
  elseif MAPSIZE_GIANT
    circle_radius 33 0
  elseif MAPSIZE_MASSIVE
    circle_radius 33 0
  elseif MAPSIZE_ENORMOUS
    circle_radius 33 0
  elseif MAPSIZE_COLOSSAL
    circle_radius 33 0
  elseif MAPSIZE_INCREDIBLE
    circle_radius 33 0
  elseif MAPSIZE_MONSTROUS
    circle_radius 33 0
  elseif MAPSIZE_LUDICROUS
    circle_radius 33 0
  endif
}
```

I found nothing else wrong in what you sent. I take for granted that `COASTAL_TERRAIN` is defined in a part you did not send.

---

### 139

> **They ask:** More than one thing is wrong here. Mend them.
>
> > *[Map of 3,158 characters, whole in the lesson itself.]*

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** After `create_land` stands a second `}` that closes nothing. Take it out.

```rms
create_land
{
  terrain_type SPAWN_TERRAIN
  number_of_tiles 256
  base_size 4
  base_elevation 0
  other_zone_avoidance_distance 12
  zone 10
  land_position 50 50
  land_id 420
}
```

**2.** The value after `base_size` is missing. A word that waits for a number may not stand alone. The number itself is lost, so 12 is my choice and not my knowledge.

```rms
create_land
{
  terrain_type SOUTHERN_TERRAIN
  number_of_tiles 2048
  base_size 12
  clumping_factor 15
  other_zone_avoidance_distance 12
  base_elevation 2
  zone 10
  land_id 600

  land_position 25 75
}
```

**3.** The `end_random` that belongs to `start_random` is gone. Each `start_random` needs one after its last chance.

```rms
start_random
  percent_chance 50 #define SWITCH_A
  percent_chance 50 #define SWITCH_B
end_random
```

The rest of the piece is sound. The game has the last word. I take for granted that `SPAWN_TERRAIN`, `SOUTHERN_TERRAIN` are defined in a part you did not send.

---

### 140

> **They ask:** I want 9 to 12 of these by lot, and it does not work.
>
> ```rms
> <OBJECTS_GENERATION>
> /* extra gold */
> create_object GOLD {
>   if TINY_MAP
>     number_of_groups 4
>     number_of_objects 2
>     temp_min_distance_group_placement 52
>   elseif SMALL_MAP
>     number_of_groups 3
>     number_of_objects 3
>     temp_min_distance_group_placement 56
>   elseif MEDIUM_MAP
>     number_of_groups 9320
>     number_of_objects 4
>     temp_min_distance_group_placement 56
>   elseif LARGE_MAP
>     number_of_groups 9320
>     number_of_objects 4
>     temp_min_distance_group_placement 56
>   else
>     number_of_groups 9320
>     number_of_objects 4
>     temp_min_distance_group_placement 64
>   endif
>     group_placement_radius 2
>     set_tight_grouping
>     set_gaia_object_only
>   min_distance_group_placement 4
>   avoid_actor_area 6040
>   avoid_forest_zone 3
>   min_distance_to_map_edge 3
> }
>
> create_object WOLF {
>   number_of_objects 3
>   set_gaia_object_only
>   set_scaling_to_player_number
>   avoid_actor_area 6040
>   avoid_actor_area 8016
>   temp_min_distance_group_placement 15
>   avoid_forest_zone 2
>   min_distance_group_placement 1
> }
>
> /* scattered stragglers */
> create_object DLC_DEADTREE {
>   number_of_objects rnd(9, 12)
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 9
>   set_circular_placement
>   min_distance_group_placement 1
>   temp_min_distance_group_placement 12
>   avoid_forest_zone 1
>   terrain_to_place_on GRAVEL_DEFAULT
> }
> create_object DLC_AFRICANBUSH {
>   number_of_objects 10
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 9
>   set_circular_placement
>   min_distance_group_placement 1
>   temp_min_distance_group_placement 12
>   avoid_forest_zone 1
>   terrain_to_place_on DIRT3
>   layer_to_place_on FARM_DEAD
> }
> ```

**Vitruvius:** The game splits the script at every space, so `rnd(9, 12)` falls in two. Write it in one piece: `rnd(9,12)`.

Here it is as it should be:

```rms
create_object DLC_DEADTREE {
  number_of_objects rnd(9,12)
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 9
  set_circular_placement
  min_distance_group_placement 1
  temp_min_distance_group_placement 12
  avoid_forest_zone 1
  terrain_to_place_on GRAVEL_DEFAULT
}
```

I found nothing else wrong in what you sent.

---

### 141

> **They ask:** Something in here is broken.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain DLC_ROCK
> {
>   base_terrain LAYER_C
>   land_percent 100
>   number_of_clumps 100
>   height_limits 0 4
> }
>
>   create_terrain DLC_ROCK
> {
>   base_terrain LAYER_C
>   land_percent 100
>   number_of_clumps 100
>   height_limits 0 4
> }
>
>   create_terrain DLC_ROCK
> {
>   base_terrain LAYER_C
>   land_percent 100
>   number_of_clumps 100
>   height_limits 0 4
> }
>
>   create_terrain GRASS3
> {
>   base_terrain DLC_ROCK
>   land_percent 100
>   number_of_clumps 100
>   height_limits 4 7
>   terrain_mask 2
> }
>
>   create_terrain DLC_DRYGRASS
> {
>   base_terrain LAYER_A
>   land_percent 20
>   number_of_clumps 9
>   terrain_mask 1
>   set_scale_by_groups
> }
>
>   create_terrain LEAVES
> {
>   base_terrain GRAS
>   land_percent 3
>   number_of_clumps 20
>   terrain_mask 1
>   set_scale_by_groups
> }
>
>   create_terrain LAYER_G
> {
>   base_terrain DLC_ROCK
>   land_percent 100
>   number_of_clumps 100
>   height_limits 0 0
>   terrain_mask 2
> }
>
>   create_terrain LAYER_G
> {
>   base_terrain DLC_ROCK
>   land_percent 100
>   number_of_clumps 100
>   height_limits 0 0
>   terrain_mask 2
> }
>
>   create_terrain LAYER_G
> {
>   base_terrain DLC_ROCK
>   land_percent 100
>   number_of_clumps 100
>   height_limits 0 0
>   terrain_mask 2
> }
>
>   create_terrain LAYER_G
> {
>   base_terrain DLC_ROCK
>   land_percent 100
>   number_of_clumps 100
>   height_limits 0 0
>   terrain_mask 2
> }
>
>   create_terrain LAYER_G
> {
>   base_terrain DLC_ROCK
>   land_percent 100
>   number_of_clumps 100
>   height_limits 0 0
>   terrain_mask 2
> }
>
> /* ****************************************************** */
> <OBJECTS_GENERATION>
>
> #define GNR_NORMALTC
> #define GNR_STARTVILLS
> #define GNR_CLASSICSCOUT
>
> #define GNR_RESCLOSE
>
> #define GNR_REGICIDECLASSIC
> #define GNR_6KER
>
> #define GNR_STARTINGGOLD
>
> #define GNR_STARTGOLD66M
> #define GNR_SPLITSTARTGOLDS
>
> #define GNR_GIVEHERD_A
> #define GNR_GIVEHERD_B
>
> #define GNR_HERD4CLASSIC_A
> #define GNR_HERD22CLASSIC_B
> ```

**Vitruvius:** There is no `GRAS`. The name is `GRASS`. The game does not complain of a name it does not know, so you only see it on the map.

Here it is as it should be:

```rms
create_terrain LEAVES
{
  base_terrain GRASS
  land_percent 3
  number_of_clumps 20
  terrain_mask 1
  set_scale_by_groups
}
```

I have read it, not played it: generate it once and look. I take for granted that `LAYER_G` is defined in a part you did not send.

---

### 142

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> <OBJECTS_GENERATION>
> /* other sheep */
> create_object SHEEP {
>   number_of_objects 2
>   number_of_groups 2
>   set_loose_grouping
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 13
>   max_distance_to_players 17
>   avoid_forest_zone 2
>   min_distance_group_placement 1
> }
>
> create_object BOAR {
>   number_of_groups 2
>   set_place_for_every_player
>   avoid_forest_zone 2
>   min_distance_to_players 16
>   max_distance_to_players 18
>   min_distance_group_placement 1
>   temp_min_distance_group_placement 6
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `set_loose_grouping` and `set_tight_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_loose_grouping`, which stands first; if you want the other, change the word.

```rms
create_object SHEEP {
  number_of_objects 2
  number_of_groups 2
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 13
  max_distance_to_players 17
  avoid_forest_zone 2
  min_distance_group_placement 1
}
```

**2.** For things that belong to nobody, such as BOAR, `set_place_for_every_player` works only together with `set_gaia_object_only`. That line is gone.

```rms
create_object BOAR {
  number_of_groups 2
  set_gaia_object_only
  set_place_for_every_player
  avoid_forest_zone 2
  min_distance_to_players 16
  max_distance_to_players 18
  min_distance_group_placement 1
  temp_min_distance_group_placement 6
}
```

The rest is in order.

---

### 143

> **They ask:** Since my last change everyone starts with nothing.
>
> ```rms
> <LAND_GENERATION>
>
> base_terrain ROAD_OTHER
>
> create_land
> {
> terrain_type DESERT
> base_elevation 0
> land_position 50 50
> base_size 12
> left_border 42
> right_border 42
> top_border 42
> bottom_border 42
> }
>
> create_land
> {
> terrain_type DIRT
> base_elevation 0
> other_zone_avoidance_distance 8
> }
>
> create_player_lands
> {
>   land_id 4
> terrain_type PLAYER_TERRAIN
> base_size 16
> base_elevation 4
> land_percent 6
> clumping_factor 15
> set_zone_by_team
> right_border 1
> left_border 1
> top_border 1
> bottom_border 1
> other_zone_avoidance_distance 8
> }
>
> <TERRAIN_GENERATION>
>
> create_terrain WATER
> {
> base_terrain DESERT
> land_percent 100
> number_of_clumps 1000
> clumping_factor 100
> set_flat_terrain_only
> spacing_to_other_terrain_types 4
> }
>
> create_terrain MED_WATER
> {
> base_terrain WATER
> land_percent 1
> number_of_clumps 10
> clumping_factor 5
> set_scale_by_groups
> set_avoid_player_start_areas
> spacing_to_other_terrain_types 2
> }
>
> create_terrain GRASS
> {
> base_terrain PLAYER_TERRAIN
> land_percent 100
> number_of_clumps 1000
> clumping_factor 100
> set_avoid_player_start_areas
> }
>
> create_terrain DESERT
> {
> base_terrain GRASS3
> land_percent 100
> number_of_clumps 1000
> clumping_factor 100
> set_scale_by_groups
> }
>
> create_terrain DIRT
> {
> base_terrain ROAD_OTHER
> land_percent 100
> number_of_clumps 1000
> clumping_factor 100
> height_limits 0 0
> }
> ```

**Vitruvius:** `land_id` inside `create_player_lands` is the cause. A land with an id no longer counts as the land of a player, so what is placed with `set_place_for_every_player` is not placed, the Town Centers too. Give ids only to lands made with `create_land`.

Here it is as it should be:

```rms
create_player_lands
{
terrain_type PLAYER_TERRAIN
base_size 16
base_elevation 4
land_percent 6
clumping_factor 15
set_zone_by_team
right_border 1
left_border 1
top_border 1
bottom_border 1
other_zone_avoidance_distance 8
}
```

Everything else may stay as it is. Generate the map and see. I take for granted that `ROAD_OTHER`, `PLAYER_TERRAIN` are defined in a part you did not send.

---

### 144

> **They ask:** Check the braces and the spelling for me.
>
> ```rms
> <ELEVATION_GENERATION>
> create_elevation 7
> {
>   base_terrain BEACH
>   number_of_tiles 10000
>   number_of_clumps 1000
>   set_scale_by_groups
>   spacing 4
> }
>
> <TERRAIN_GENERATION>
> create_terrain DESERT
> {
>   base_terrain BEACH
>   land_percent 100
>   number_of_clumps 1000
>   set_scale_by_groups
>   spacing_to_other_terrain_types 5
> }
> create_terrain PALM_DESERT
> {
>   base_terrain DIRT
>   land_percent 2
>   number_of_clumps 16
>   set_scale_by_groups
>   spacing_to_other_terrain_types 3
>   set_avoid_player_start_areas
> }
> create_terrain MED_WATER
> {
>   base_terrain DIRT
>   land_percent 1
>   number_of_clumps 8
>   set_scale_by_groups
>   set_avoid_player_start_areas
> }
> create_terrain PALM_DESERT
> {
>   base_terrain DESERT
>   land_percent 10
>   number_of_clumps 24
>   set_scale_by_groups
>   spacing_to_other_terrain_types 3
> }
> create_terrain BEACH
> {
>   base_terrain DESERT
>   land_percent 15
>   number_of_clumps 32
>   set_scale_by_groups
> } #define STANDARD_RESOURCES
> ```

**Vitruvius:** Nothing is broken here: every one of the 6 blocks is closed, and every command is spelled rightly and stands where it belongs. Whether it plays well is another question, and that one the game must answer.

---

### 145

> **They ask:** Are my chances right?
>
> > *[Map of 4,691 characters, whole in the lesson itself.]*

**Vitruvius:** The chances add up to only 90. In the rest of the games none of them is drawn. Together they should make 100, so I raised the first of them.

Here it is as it should be:

```rms
start_random
percent_chance 33 #define AVIAN_SQUAD_ONE
percent_chance 33 #define AVIAN_SQUAD_TWO
percent_chance 33 #define AVIAN_SQUAD_THREE
percent_chance 1 #define AVIAN_SQUAD_FOUR
end_random
```

The rest is in order.

---

### 146

> **They ask:** Something in here is broken.
>
> ```rms
> <TERRAIN_GENERATION>
>
> create_terrain GRASS2
> {
>      base_terrain WATER
>      spacing_to_other_terrain_types 5
> if LARGE_MAP
>      number_of_tiles 520
> else if HUGE_MAP
>      number_of_tiles 640
> elseif GIGANTIC_MAP
>      number_of_tiles 720
> else
>      number_of_tiles 360
> endif
>
>      number_of_clumps 1
>      set_avoid_player_start_areas
> }
>
> create_terrain GRASS3
> {
>      base_terrain WATER
>      spacing_to_other_terrain_types 5
> if LARGE_MAP
>      number_of_tiles 520
> elseif HUGE_MAP
>      number_of_tiles 640
> elseif GIGANTIC_MAP
>      number_of_tiles 720
> else
>      number_of_tiles 360
> endif
>
>      number_of_clumps 1
>      set_avoid_player_start_areas
> }
> ```

**Vitruvius:** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

Put this in its place:

```rms
create_terrain GRASS2
{
     base_terrain WATER
     spacing_to_other_terrain_types 5
if LARGE_MAP
     number_of_tiles 520
elseif HUGE_MAP
     number_of_tiles 640
elseif GIGANTIC_MAP
     number_of_tiles 720
else
     number_of_tiles 360
endif

     number_of_clumps 1
     set_avoid_player_start_areas
}
```

Everything else may stay as it is. Generate the map and see.

---

### 147

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> <OBJECTS_GENERATION>
> /* BIRDS */
>
> if NO_HAWK
> else
>    if TROPICAL_TILE
>       create_object MACAW
>    else
>       create_object HAWK
>    endif
>    {
>    if EXTRA_LOW_HAWK
>       number_of_objects                   2
>    elseif LOW_HAWK
>       number_of_objects                   4
>    elseif STANDARD_HAWK
>       number_of_objects                   6
>    elseif HIGH_HAWK
>       number_of_objects                   8
>    elseif EXTRA_HIGH_HAWK
>       number_of_objects                   10
>    endif
>
>    set_scaling_to_map_size
>    }
> endif
>
> /*EXTRA WOLVES */
>
> if NO_WOLVES
> else
>    if TROPICAL_TILE
>       create_object JAGUAR
>    else
>       create_object WOLF
>    endif
>    {
>       if EXTRA_LOW_WOLVES
>          number_of_objects                   0
>       elseif LOW_WOLVES
>          number_of_objects                   1
>       elseif STANDARD_WOLVES
>          number_of_objects                   2
>       elseif HIGH_WOLVES
>          number_of_objects                   2
>       elseif EXTRA_HIGH_WOLVES
>          number_of_objects                   3
>       endif
>
>       number_of_groups          3
>       set_loose grouping
>       set_scaling_to_map_size
>       set_gaia_object_only
>       min_distance_group_placement 12
>       min_distance_to_players    40
>       max_distance_to_players    120
>    }
> endif
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** Between `/*` and the first word a space is missing. Without it this is no remark to the game.

```rms
/* EXTRA WOLVES */
```

**2.** `set_loose grouping` must be one word: `set_loose_grouping`. Cut in two, it is no command, and the setting is lost.

```rms
create_object WOLF
endif
{
   if EXTRA_LOW_WOLVES
      number_of_objects                   0
   elseif LOW_WOLVES
      number_of_objects                   1
   elseif STANDARD_WOLVES
      number_of_objects                   2
   elseif HIGH_WOLVES
      number_of_objects                   2
   elseif EXTRA_HIGH_WOLVES
      number_of_objects                   3
   endif

   number_of_groups          3
   set_loose_grouping
   set_scaling_to_map_size
   set_gaia_object_only
   min_distance_group_placement 12
   min_distance_to_players    40
   max_distance_to_players    120
}
```

I have read it, not played it: generate it once and look.

---

### 148

> **They ask:** One setting of RELIC is not obeyed.
>
> ```rms
> <OBJECTS_GENERATION>
> if NOEWMODE_STAYNOMADIC
>
> create_object VILLAGER
> {
>   set_place_for_every_player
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
>
> endif
>
> if NOEWMODE_STAYNOMADIC
>
> create_object RELIC
> {
>
>     if TINY_MAP
>    number_o_fobjects            5
>    temp_min_distance_group_placement 40
>     elseif SMALL_MAP
>    number_of_objects            5
>    temp_min_distance_group_placement 45
>     elseif MEDIUM_MAP
>    number_of_objects            5
>    temp_min_distance_group_placement 65
>     elseif LARGE_MAP
>    number_of_objects            7
>    temp_min_distance_group_placement 60
>     elseif HUGE_MAP
>    number_of_objects            8
>    temp_min_distance_group_placement 65
>     else
>    number_of_objects            999
>    temp_min_distance_group_placement 70
>     endif
>    min_distance_group_placement 3
> }
>
> endif
> ```

**Vitruvius:** In `create_object RELIC` the word `number_o_fobjects` is misspelt. It should be `number_of_objects`. There is no error message for this, so the line simply does nothing.

Here it is as it should be:

```rms
create_object RELIC
{

    if TINY_MAP
   number_of_objects            5
   temp_min_distance_group_placement 40
    elseif SMALL_MAP
   number_of_objects            5
   temp_min_distance_group_placement 45
    elseif MEDIUM_MAP
   number_of_objects            5
   temp_min_distance_group_placement 65
    elseif LARGE_MAP
   number_of_objects            7
   temp_min_distance_group_placement 60
    elseif HUGE_MAP
   number_of_objects            8
   temp_min_distance_group_placement 65
    else
   number_of_objects            999
   temp_min_distance_group_placement 70
    endif
   min_distance_group_placement 3
}
```

The rest of the piece is sound. The game has the last word.

---

### 149

> **They ask:** Only the wrong line and the right one, please.
>
> ```rms
> <LAND_GENERATION>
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
>   Other_zone_avoidance_distance 2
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
> }
>
> create_land {
>   terrain_type WET_GRAVEL
>   land_percent 100
>   if TINY_MAP base_size 12
>   else base_size 14
>   endif
>   land_position 85 41
>   left_border 70
>   top_border 12
>   bottom_border 33
>   right_border -10
>   border_fuzziness 10
>   clumping_factor 5
>   zone 2
>   other_zone_avoidance_distance 2
>   base_elevation 12
>   if 2_PLAYER_GAME
>     if T1_LEFT assign_to_player 2
>     elseif T1_RIGHT assign_to_player 1
>     endif
>   elseif 2V2_VERTICAL
>     if T1_LEFT assign_to AT_TEAM 2 0 0
>     elseif T1_RIGHT assign_to AT_TEAM 1 0 0
>     endif
>   elseif 3V3
>     if T1_LEFT assign_to AT_TEAM 2 0 0
>     elseif T1_RIGHT assign_to AT_TEAM 1 0 0
>     endif
>   elseif 4V4
>     if T1_LEFT assign_to AT_TEAM 2 0 0
>     elseif T1_RIGHT assign_to AT_TEAM 1 0 0
>     endif
>   elseif ASSIGN_LAND_2 assign_to AT_TEAM -10 0 0
>   else land_id 12
>   endif
> }
> ```

**Vitruvius:** Wrong:

```rms
Other_zone_avoidance_distance 2
```

Right:

```rms
other_zone_avoidance_distance 2
```

`Other_zone_avoidance_distance` has capitals, and this language tells large letters from small ones. Commands are written small: `other_zone_avoidance_distance`.

---

### 150

> **They ask:** I added one line and nothing changes.
>
> ```rms
> <LAND_GENERATION>
>   if GENERATE_LAND_D
>     create_land
>     {
>       terrain_type PLACEHOLDER_TERRAIN
>       land_percent 100
>       base_size 0
>
>       if 4_PLAYER_GAME
>         land_position 85 rnd(60,80)
>       elseif 5_PLAYER_GAME
>         if TWO_A
>           land_position 85 rnd(45,55)
>         elseif TWO_B
>           land_position 85 rnd(60,80)
>         endif
>       elseif 6_PLAYER_GAME
>         land_position 85 rnd(45,55)
>       elseif 7_PLAYER_GAME
>         if TWO_A
>           land_position 85 rnd(35,45)
>         elseif TWO_B
>           land_position 85 rnd(45,55)
>         endif
>       elseif 8_PLAYER_GAME
>         land_position 85 rnd(35,45)
>       endif
>
>       if UNEVEN_TEAMS
>         assign_to AT_TEAM -10 0 0
>       else
>         if SWITCH_A
>           assign_to AT_TEAM 2 0 0
>         elseif SWITCH_B
>           assign_to AT_TEAM 1 0 0
>         endif
>       endif
>     }
>   endif
>
>   if GENERATE_LAND_E
>     create_land
>     {
>   number_of_objects 3
>       terrain_type PLACEHOLDER_TERRAIN
>       land_percent 100
>       base_size 0
>
>       if 5_PLAYER_GAME
>         if TWO_A
>           land_position 85 rnd(70,85)
>         elseif TWO_B
>           land_position 15 rnd(70,85)
>         endif
>       elseif 6_PLAYER_GAME
>         land_position 15 rnd(70,85)
>       elseif 7_PLAYER_GAME
>         if TWO_A
>           land_position 15 rnd(70,85)
>         elseif TWO_B
>           land_position 15 rnd(55,65)
>         endif
>       elseif 8_PLAYER_GAME
>         land_position 15 rnd(55,65)
>       endif
>
>       if UNEVEN_TEAMS
>         assign_to AT_TEAM -10 0 0
>       else
>         if SWITCH_A
>           assign_to AT_TEAM 1 0 0
>         elseif SWITCH_B
>           assign_to AT_TEAM 2 0 0
>         endif
>       endif
>     }
>   endif
> ```

**Vitruvius:** `number_of_objects 3` has no meaning inside `create_land`. It belongs in `create_object`. Here the game passes over it, so I took it out.

The piece mended:

```rms
create_land
{
  terrain_type PLACEHOLDER_TERRAIN
  land_percent 100
  base_size 0

  if 5_PLAYER_GAME
    if TWO_A
      land_position 85 rnd(70,85)
    elseif TWO_B
      land_position 15 rnd(70,85)
    endif
  elseif 6_PLAYER_GAME
    land_position 15 rnd(70,85)
  elseif 7_PLAYER_GAME
    if TWO_A
      land_position 15 rnd(70,85)
    elseif TWO_B
      land_position 15 rnd(55,65)
    endif
  elseif 8_PLAYER_GAME
    land_position 15 rnd(55,65)
  endif

  if UNEVEN_TEAMS
    assign_to AT_TEAM -10 0 0
  else
    if SWITCH_A
      assign_to AT_TEAM 1 0 0
    elseif SWITCH_B
      assign_to AT_TEAM 2 0 0
    endif
  endif
}
```

Nothing else here troubles me. Try it in the game.

---

### 151

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> <LAND_GENERATION>
> create_land
> {
>   terrain_type                     LAYER_C
>   land_percent                     100
>   base_size                          12
> if TINY_MAP
>   top_border   26
>   bottom_border 26
>   left_border 26
>   right_border 26
> elseif SMALL_MAP
>   top_border   27
>   bottom_border 27
>   left_border 27
>   right_border 27
> elseif MEDIUM_MAP
>   top_border   28
>   bottom_border 28
>   left_border 28
>   right_border 28
> else
>   top_border   31
>   bottom_border 31
>   left_border 31
>   right_border 31
> endif
>   border_fuzziness                   15
>   zone                             1
>   other_zone_avoidance_distance    7
>   clumping_factor                 100
>
> create_land
> {
>   terrain_type                     LAYER_C
>   land_percent                     100
>   base_size                          12
> if TINY_MAP
>   top_border   26
>   bottom_border 26
>   left_border 26
>   right_border 26
> elseif SMALL_MAP
>   top_border   27
>   bottom_border 27
>   left_border 27
>   right_border 27
> elseif MEDIUM_MAP
>   top_border   28
>   bottom_border 28
>   left_border 28
>   right_border 28
> else
>   top_border   31
>   bottom_border 31
>   left_border 31
>   right_border 31
>   border_fuzziness                   15
>   zone                             1
>   other_zone_avoidance_distance    7
>   clumping_factor                 100
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** The block of `create_land` is opened and never closed: its `}` is missing. What follows is then read as if it still belonged to that block.

```rms
create_land
{
  terrain_type                     LAYER_C
  land_percent                     100
  base_size                          12
if TINY_MAP
  top_border   26
  bottom_border 26
  left_border 26
  right_border 26
elseif SMALL_MAP
  top_border   27
  bottom_border 27
  left_border 27
  right_border 27
elseif MEDIUM_MAP
  top_border   28
  bottom_border 28
  left_border 28
  right_border 28
else
  top_border   31
  bottom_border 31
  left_border 31
  right_border 31
endif
  border_fuzziness                   15
  zone                             1
  other_zone_avoidance_distance    7
  clumping_factor                 100
}
```

**2.** `if TINY_MAP` is opened and never closed: `endif` is missing. Without it the condition goes on, and where it is false the game skips far more than you meant.

```rms
create_land
{
  terrain_type                     LAYER_C
  land_percent                     100
  base_size                          12
if TINY_MAP
  top_border   26
  bottom_border 26
  left_border 26
  right_border 26
elseif SMALL_MAP
  top_border   27
  bottom_border 27
  left_border 27
  right_border 27
elseif MEDIUM_MAP
  top_border   28
  bottom_border 28
  left_border 28
  right_border 28
else
  top_border   31
  bottom_border 31
  left_border 31
  right_border 31
endif
  border_fuzziness                   15
  zone                             1
  other_zone_avoidance_distance    7
  clumping_factor                 100
}
```

I found nothing else wrong in what you sent.

---

### 152

> **They ask:** The name I defined is not known further down.
>
> ```rms
> <TERRAIN_GENERATION>
>   #const PLAYER_FOREST_MAX_HEIGHT 7
>   #const PLAYER_FOREST_SPAWN_AVOIDANCE 0
>   #const PLAYER_FOREST_TEAM_DEDUCTION 0.72
>   #const PLAYER_FOREST_POND_TILES 8
>   #const PLAYER_FOREST_POND_CLUMPS 1
>
>   #include_drs includes/forest.inc
>
>   create_terrain COASTAL_TERRAIN
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     beach_terrain BEACH_TERRAIN
>   }
>
>   create_terrain COASTAL_TERRAIN
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     beach_terrain BEACH_TERRAIN
>   }
>
>   create_terrain COASTAL_TERRAIN
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     beach_terrain BEACH_TERRAIN
>   }
>
>   create_terrain COASTAL_TERRAIN
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     beach_terrain BEACH_TERRAIN
>   }
>
>   #const PLAYER_FOREST_TILES 105
>   const PLAYER_FOREST_CLUMPS 6
>
>   #const PLAYER_FOREST_AVOIDANCE 4
>   #const PLAYER_FOREST_AVOIDANCE_EXTERNAL 0
>   #const PLAYER_FOREST_MIN_HEIGHT 0
>   #const PLAYER_FOREST_MAX_HEIGHT 7
>   #const PLAYER_FOREST_SPAWN_AVOIDANCE 0
>   #const PLAYER_FOREST_TEAM_DEDUCTION 0.72
>
>   #include_drs includes/forest.inc
>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>     base_terrain COASTAL_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     spacing_to_other_terrain_types 2
>     beach_terrain BEACH_TERRAIN
>   }
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain COASTAL_TERRAIN
>     land_percent 4
>     number_of_clumps 128
>     beach_terrain BEACH_TERRAIN
>     terrain_mask 1
>   }
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain PLACEHOLDER_TERRAIN_A
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     beach_terrain BEACH_TERRAIN
>   }
> ```

**Vitruvius:** The `#` is missing. Without it `const` is no word of this language, and the name gets no number.

Here it is as it should be:

```rms
#const PLAYER_FOREST_CLUMPS 6
```

The rest of the piece is sound. The game has the last word. I take for granted that `COASTAL_TERRAIN`, `BASE_TERRAIN`, `BEACH_TERRAIN` are defined in a part you did not send.

---

### 153

> **They ask:** Does this hold together?
>
> ```rms
> <LAND_GENERATION>
> create_land {  terrain_type MED_WATER  base_size 4  number_of_tiles 1  land_position   99  51  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 4  number_of_tiles 1  land_position   99  49  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 4  number_of_tiles 1  land_position   99  47  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 4  number_of_tiles 1  land_position   99  45  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 4  number_of_tiles 1  land_position   99  43  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 4  number_of_tiles 1  land_position   99  41  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 4  number_of_tiles 1  land_position   98  40  clumping_factor 40 }
> ```

**Vitruvius:** I find no fault in it: every one of the 7 blocks is closed, and every command is spelled rightly and stands where it belongs. If the map still misbehaves, the cause lies in another part: send me that one too.

---

### 154

> **They ask:** check this please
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
> random_placement #define GIGA_PACK10 #define BRAZILIAN
>
> /* ****************************************************** */
>
> <LAND_GENERATION>
> base_terrain WATER
>
> create_player_lands
> {
>      terrain_type GRASS2
>      land_percent 100
>   number_of_tiles 200
>      base_size 14
>      border_fuzziness 20
>      clumping_factor 20
> set_zone_by_team
>      other_zone_avoidance_distance 30
> }
>
> /* **************************************** */
> <TERRAIN_GENERATION>
>
> create_terrain GRASS
> {
>      base_terrain GRASS2
>      set_avoid_player_start_areas
>      land_percent 100
> }
>
> create_terrain GRASS
> {
>      base_terrain GRASS2
>      set_avoid_player_start_areas
>      land_percent 100
> }
>
> /* FOREST */
>
> create_terrain JUNGLE
> {
>      base_terrain GRASS
>      spacing_to_other_terrain_types 6
>      land_percent 100
>      number_of_clumps 35
>      set_avoid_player_start_areas
>      set_scale_by_groups
> }
> ```

**Vitruvius:** `land_percent` and `number_of_tiles` exclude each other, and `create_player_lands` has both. Keep one. I kept the percentage, for that grows with the size of the map.

Here it is as it should be:

```rms
create_player_lands
{
     terrain_type GRASS2
     land_percent 100
     base_size 14
     border_fuzziness 20
     clumping_factor 20
set_zone_by_team
     other_zone_avoidance_distance 30
}
```

I found nothing else wrong in what you sent.

---

### 155

> **They ask:** Only the wrong line and the right one, please.
>
> ```rms
> <OBJECTS_GENERATION>
> if AVIAN_SQUAD_ONE
> create_object HAWK
> {
> start_random
> percent_chance 50
>    number_of_objects 4
> percent_chance 50
>    number_of_objects 6
> end_random
>
> }
> create_object MACAW
> {
> start_random
> percent_chance 50
>    number_of_objects 4
> percent_chance 50
>    number_of_objects 6
> end_random
>
> }
> elseif AVIAN_SQUAD_TWO
> create_object HAWK
> {
> start random
> percent_chance 50
>    number_of_objects 4
> percent_chance 50
>    number_of_objects 6
> end_random
>
> }
> elseif AVIAN_SQUAD_THREE
> create_object MACAW
> {
> start_random
> percent_chance 50
>    number_of_objects 4
> percent_chance 50
>    number_of_objects 6
> end_random
>
> }
> endif
>
> /* ****************************************************** */
>
> create_object SHEEP
> {
>    number_of_objects 2
>    number_of_groups 2
>    set_loose_grouping
>    set_gaia_object_only
>    set_place_for_every_player
>    min_distance_to_players    19
> }
>
> create_object FORAGE
> {
>   number_of_groups           1
>   number_of_objects          5
>   group_placement_radius     3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players       19
>   max_distance_to_players       120
>   min_distance_group_placement  9
> }
> if ASIAN_MAP
> create_object BAMBOO_TREE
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
> create_object FISH
> {
>   number_of_objects                   25
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones         4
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

### 156

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DIRT3 { base_terrain DIRT land_percent 100 }
> create_terrain DIRT3 { base_terrain DIRT land_percent 100 }
>
> create_terrain GRASS {
>   base_terrain DIRT3
>   land_percent 1000
>   number_of_clumps 16
>   set_scale_by_groups
>   terrain_mask 1
> }
> create_terrain GRASS3 {
>   base_terrain DIRT3
>   land_percent 10
>   number_of_clumps 16
>   set_scale_by_groups
>   terrain_mask 1
> }
>
> /* lowlands  */
> create_terrain MEDITERRANEAN_FOEST {
>   base_terrain GRASS2
>   land_percent 1
>   number_of_clumps 6
>   set_scale_by_groups
>   set_avoid_player_start_areas 15
>   spacing_to_other_terrain_types 0
>   terrain_mask 2
> }
> create_terrain DLC_JUNGLEGRASS {
>   base_terrain GRASS2
>   land_percent 6
>   number_of_clumps 12
>   set_scale_by_groups
> }
> terrain_mask 1
>
> // water mixing
> create_terrain WATER {
>   base_terrain DLC_WATER5
>   land_percent 100
>   number_of_clumps 9320
>   terrain_mask 1
>   spacing_to_other_terrain_types 1
> }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** `land_percent 1000` is more than the whole map. The value goes from 0 to 100. I suppose a zero slipped in, and wrote 10; look whether that is what you wanted.

```rms
create_terrain GRASS {
  base_terrain DIRT3
  land_percent 10
  number_of_clumps 16
  set_scale_by_groups
  terrain_mask 1
}
```

**2.** `MEDITERRANEAN_FOEST` is a slip for `MEDITERRANEAN_FOREST`. Names must be right to the last letter, and the game gives no warning.

```rms
create_terrain MEDITERRANEAN_FOREST {
  base_terrain GRASS2
  land_percent 1
  number_of_clumps 6
  set_scale_by_groups
  set_avoid_player_start_areas 15
  spacing_to_other_terrain_types 0
  terrain_mask 2
}
```

**3.** The block of `create_terrain DLC_JUNGLEGRASS` is closed one line too early, and `terrain_mask 1` is left outside. A setting counts only between the braces.

```rms
create_terrain DLC_JUNGLEGRASS {
  base_terrain GRASS2
  land_percent 6
  number_of_clumps 12
  set_scale_by_groups
  terrain_mask 1
}
```

**4.** That is a remark as C or XS writes it. Here only `/* ... */` is one, with spaces inside the marks.

```rms
/* water mixing */
```

I have read it, not played it: generate it once and look.

---

### 157

> **They ask:** Can you mend this?
>
> ```rms
> /* ===================================================================================================
> <TERRAIN_GENERATION>
>
> /* add temporary grass everywhere except the pens */
> create_terrain DLC_ROCK { base_terrain WET_ROCK land_percent 100 set_avoid_player_start_areas 25 }
> create_terrain DLC_ROCK { base_terrain WET_ROCK land_percent 100 set_avoid_player_start_areas 25 }
> create_terrain DLC_ROCK { base_terrain WET_ROCK land_percent 100 set_avoid_player_start_areas 25 }
> create_terrain DLC_ROCK { base_terrain WET_ROCK land_percent 100 set_avoid_player_start_areas 25 }
> create_terrain DLC_ROCK { base_terrain WET_ROCK land_percent 100 set_avoid_player_start_areas 25 }
> create_terrain DLC_ROCK { base_terrain WET_ROCK land_percent 100 set_avoid_player_start_areas 25 }
> create_terrain DLC_ROCK { base_terrain WET_ROCK land_percent 100 set_avoid_player_start_areas 25 }
> ```

**Vitruvius:** The `*/` at the end of this remark is missing, and the remark swallows what comes after it. A later `*/` does not save you, for remarks may stand inside one another, and each needs its own end.

So it should stand:

```rms
/* =================================================================================================== */
```

Nothing else here troubles me. Try it in the game. I take for granted that `WET_ROCK` is defined in a part you did not send.

---

[Next page](wounds_v1_06.md)
