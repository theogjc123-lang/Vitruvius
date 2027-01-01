# Bug and cure: real maps, broken and mended, page 25 of 35

### 713

> **They ask:** Please check this before I share the map.
>
> ```rms
> <LAND_GENERATION>
> if OASIS_6
> create_land  {
>   terrain_type DIRT3
>   land_percent 1
>   base_size 9
>   border_fuzziness 20
>   other_zone_avoidance_distance 10
>   clumping_factor 12
>   zone 6
> }
> endif
>
> if OASIS_7
> create_land  {
>   terrain_type DIRT3
>   land_percent 1
>   base_size 9
>   border_fuzziness 20
>   other_zone_avoidance_distance 10
>   clumping_factor 12
>   zone 7
> }
> endif
>
> if OASIS_8
> create_land  {
>   terrain_type DIRT3
>   land_percent 1
>   base_size 9
>   border_fuzziness 20
>   other_zone_avoidance_distance 10
>   clumping_factor 12
>   zone 8
> }
> endif
>
> /* =================================================================================================== */
> <ELEVATION_GENERATION>
>
> create_elevation 7
> {
>   base_terrain DESERT
>   number_of_clumps 15
>   if TINY_MAP number_of_tiles 2000
>   elseif SMALL_MAP number_of_tiles 3000
>   elseif MEDIUM_MAP number_of_tiles 4000
>   elseif LARGE_MAP number_of_tiles 5712
>   elseif HUGE_MAP number_of_tiles 6854
>   elseif GIGANTIC_MAP number_of_tiles 8282
>   elseif LUDIKRIS_MAP number_of_tiles 32844
>   endif
>   set_scale_by_groups
>   enable_balanced_elevation
> }
>
> /* =================================================================================================== */
> <TERRAIN_GENERATION>
>
> color_correction CC_DESERT
> ```

**Vitruvius:** I find no fault in it: every one of the 4 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. So I change nothing. I will not invent a fault to please you.

---

### 714

> **They ask:** check this please
>
> ```rms
> <OBJECTS_GENERATION>
> if LUDIKRIS_MAP
> create_object RELIC {
>   number_of_objects 250
>   min_distance_to_players 40
>   temp_min_distance_group_placement 110
>   min_distance_group_placement 1
>   terrain_to_place_on CENTER_TERRAIN_TYPE
>   avoid_forest_zone 2
> }
> else
> create_object RELIC {
>   if TINY_MAP number_of_objects 5
>   elseif SMALL_MAP number_of_objects 5
>   elseif MEDIUM_MAP number_of_objects 5
>   elseif LARGE_MAP number_of_objects 7
>   else number_of_objects 8
>   endif
>   min_distance_to_players 23
>   temp_min_distance_group_placement 25
>   min_distance_group_placement 1
>   terrain_to_place_on CENTER_TERRAIN_TYPE
>   avoid_forest_zone 2
> }
> endif
>
> /* near forage */
> create_object FORAGE {
>   number_of_objects 6
>   group_placement_radius 2
>   set_tight_grouping
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 9
>   max_distance_to_players 13
>   set_circular_placement
>   min_distance_group_placement 4
>   avoid_forest_zone 3
>   actor_area 11
>   actor_area_radius 11
> }
> ```

**Vitruvius:** `set_tight_grouping` and `set_loose_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_tight_grouping`, which stands first; if you want the other, change the word.

Here it is as it should be:

```rms
create_object FORAGE {
  number_of_objects 6
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 13
  set_circular_placement
  min_distance_group_placement 4
  avoid_forest_zone 3
  actor_area 11
  actor_area_radius 11
}
```

I have read it, not played it: generate it once and look. I take for granted that `CENTER_TERRAIN_TYPE` is defined in a part you did not send.

---

### 715

> **They ask:** Only the wrong line and the right one, please.
>
> ```rms
> <OBJECTS_GENERATION>
>   create_object PALMTREE
>   {
>     number_of_objects 16
>     number_of_groups 16
>     group_placement_radius 2
>     set_tight_grouping
>     set_gaia_object_only
>     set_scaling_to_map_size
>     min_distance_group_placement 4
>     terrain_to_place_on  DESERT
>   }
>
>   create_object GOLD
>   {
>     number_of_objects 7
>     group_placement_radius 1
>     set_tight_grouping
>     set_gaia_object_only
>     set_place_for_every_player
>     min_distance_to_players 9
>     max_distance_to_players 12
>     min_distance_group_placement 5
>   }
>   create_object GOLD
>   {
>     number_of_objects 4
>     group_placement_radius 1
>     set_tight grouping
>     set_gaia_object_only
>     set_place_for_every_player
>     min_distance_to_players 9
>     max_distance_to_players 12
>     min_distance_group_placement 4
>   }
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

### 716

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <OBJECTS_GENERATION>
> #const HERDABLE_B 1245
> #const KERICEK 59
>
> #define GNR_GIVEHERD_A
> #define GNR_GIVEHERD_B
> #define GNR_HERD4CLASSIC_A
> #define GNR_HERD23_B
> #define GNR_HERDBDIST_CL
> #define GNR_4KER
>
> #define GNR_STARTINGGOLD
> #define GNR_STARTINGSTONE
>
> #define GNR_STARTGOLD444M
> #define GNR_STARTSTONE33M
> #define GNR_SPLITSTARTGOLDS
> #define GNR_SPLITSTARTSTONES
>
> #const 349 STRAGGLER
> #define GNR_HOMESTRAGGLE
>
> #include_drs GeneratingObjects.inc
>
> if BATTLE_ROYALE
> elseif EMPIRE_WARS
> elseif DEATH_MATCH
> elseif INFINITE_RESOURCES
> else
>
> create_object BOAR
> {
>   number_of_objects          1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>    min_distance_to_players    10
>    max_distance_to_players    26
>    find_closest
>    avoid_actor_area 6157
>    min_distance_group_placement 7
>
> if SNOW_ON
> terrain_to_place_on SNOW
> elseif SNOW_OFF
> terrain_to_place_on DLC_DRYGRASS
> endif
>
> create_object BOAR
> {
>   number_of_objects          1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>    min_distance_to_players    10
>    max_distance_to_players    26
>    find_closest
>    avoid_actor_area 6157
>    min_distance_group_placement 7
> if SNOW_ON
> terrain_to_place_on SNOW
> else if SNOW_OFF
> terrain_to_place_on DLC_DRYGRASS
> endif
> }
>
> endif
>
> if BATTLE_ROYALE
> elseif DEATH_MATCH
> elseif INFINITE_RESOURCES
> else
>
> create_object DLC_IBEX
> {
>   number_of_objects          6
>   number_of_groups 1
>   group_placement_radius     4
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
> start_random
> percent_chance 50
>    min_distance_to_players    14
>    max_distance_to_players    30
>    avoid_actor_area 6159
> percent_chance 50
>    min_distance_to_players    18
>    max_distance_to_players    30
>    avoid_actor_area 6161
>   find_closest
>   temp_min_distance_group_placement  6
> if SNOW_ON
> terrain_to_place_on SNOW
> elseif SNOW_OFF
> terrain_to_place_on DLC_DRYGRASS
> endif
> }
>
> endif
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** Name and number have changed places. First comes the name: `#const STRAGGLER 349`.

```rms
#const STRAGGLER 349
```

**2.** `create_object BOAR` has no closing `}`. That one sign keeps the commands apart.

```rms
create_object BOAR
{
  number_of_objects          1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
   min_distance_to_players    10
   max_distance_to_players    26
   find_closest
   avoid_actor_area 6157
   min_distance_group_placement 7

if SNOW_ON
terrain_to_place_on SNOW
elseif SNOW_OFF
terrain_to_place_on DLC_DRYGRASS
endif
}
```

**3.** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

```rms
create_object BOAR
{
  number_of_objects          1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
   min_distance_to_players    10
   max_distance_to_players    26
   find_closest
   avoid_actor_area 6157
   min_distance_group_placement 7
if SNOW_ON
terrain_to_place_on SNOW
elseif SNOW_OFF
terrain_to_place_on DLC_DRYGRASS
endif
}
```

**4.** The `end_random` that belongs to `start_random` is gone. Each `start_random` needs one after its last chance.

```rms
create_object DLC_IBEX
{
  number_of_objects          6
  number_of_groups 1
  group_placement_radius     4
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
start_random
percent_chance 50
   min_distance_to_players    14
   max_distance_to_players    30
   avoid_actor_area 6159
percent_chance 50
   min_distance_to_players    18
   max_distance_to_players    30
   avoid_actor_area 6161
end_random
  find_closest
  temp_min_distance_group_placement  6
if SNOW_ON
terrain_to_place_on SNOW
elseif SNOW_OFF
terrain_to_place_on DLC_DRYGRASS
endif
}
```

Everything else may stay as it is. Generate the map and see.

---

### 717

> **They ask:** Is a comment able to break a map?
>
> ```rms
> <OBJECTS_GENERATION>
> #define GNR_GIVEHERD_B
>
> #define GNR_HERDBDIST_SCL
>
> #define GNR_HERD4CLASSIC_A
> #define GNR_HERD22CLASSIC_B
>
> #const HUNTABLE 65
>
> #define GNR_GIVEHUNT
> #define GNR_HUNT6MODERN
> #define GNR_HUNTDIST_SCL
>
> #const LURABLE_A 1139
> #const LURABLE_B 1139
>
> #const LAYER_D 60
>
> #define GNR_FARLURABLES_20PLACED
> #define GNR_FARLURE_LAYERD
> #define GNR_FARLUREOVER_90PLACED
>
> #define GNR_GIVERELICS
> #define GNR_RELICMODERN_MEDIUM
>
> #const STRAGGLER 1146
> #define GNR_HOMESTRAGGLE
>
> #const BIRDS_A 96
> #define GNR_ABIRDS_ONLY
>
> #const MELKARYBA 1141
> #const FISH_A 455
> #const FISH_B 457
>
> #define GNR_STANDARDFISH
>
> #include_drs GeneratingObjects.inc
>
> /* DISTANT GOLD*/
>
> create_object GOLD
> {
>   number_of_groups 180
>   number_of_objects 4
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   temp_min_distance_group_placement 35
>   max_distance_to_other_zones 1
> terrain_to_place_on DLC_JUNGLEGRASS
> }
>
> create_object GOLD
> {
>   number_of_groups 180
>   number_of_objects 4
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   temp_min_distance_group_placement 35
>   max_distance_to_other_zones 1
> terrain_to_place_on DLC_JUNGLELEAVES
> }
> ```

**Vitruvius:** `*/` sticks to the word before it, so the game does not see where the remark ends, and goes on treating the script as remark.

So it should stand:

```rms
/* DISTANT GOLD */
```

The rest of the piece is sound. The game has the last word.

---

### 718

> **They ask:** Please find the mistake.
>
> > *[Map of 3,272 characters, whole in the lesson itself.]*

**Vitruvius:** The `endif` that belongs to `if PH_AUTUMN` is gone. Each `if` needs one, however many `elseif` stand between.

So it should stand:

```rms
create_land
{
if PH_AUTUMN
     terrain_type DIRT3
elseif PH_MEDISOUTH
     terrain_type DIRT
else
     terrain_type DLC_DRYGRASS
endif
     land_percent 0
if GOLDRUSHLARGE
     land_position 53 43
     base_size 9
else
     land_position 52 45
     base_size 9
endif
     border_fuzziness 100
     land_id 3
}
```

The rest of the piece is sound. The game has the last word.

---

### 719

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <OBJECTS_GENERATION>
> /* Far gold */
> create_object GOLD {
>   number_of_objects 4
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 25
>   max_distance_to_players 35
>   set_circular_placement
>   min_distance_group_placement 7
>   max_distance_to_other_zones 7
>   avoid_forest_zone 2
>   avoid_cliff_zone 6
> }
>
> /* Near stone
> create_object STONE {
>   number_of_objects 5
>   group_placement_radius 2
>   set_tight_grouping
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 18
>   set_circular_placement
>   min_distance_group_placement 7
>   max_distance_to_other_zones 7
>   avoid_forest_zone 2
>   avoid_cliff_zone 6
> }
>
> /* Far stone */
> create_object STONE {
>   number_of_objects 4
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 20
>   max_distance_to_players 26
>   set_circular_placement
>   min_distance_group_placement 7
>   max_distance_to_other_zones 7
>   avoid_forest_zone 2
>   avoid_cliff_zone 6
> }
>
> /* Livestock */
> create_object SHEEP_TYPE {
>   number_of_objects 4
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 12
>   set_circular_placement
>   avoid_forest_zone 2
>   avoid_cliff_zone 6
> }
>
> create_object SHEEP_TYPE {
>   number_of_objects 2
>   number_of_groups 2
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 30
>   max_distance_to_players 14
>   set_circular_placement
>   terrain_to_place_on DIRT
>   avoid_forest_zone 2
>   avoid_cliff_zone 6
> }
>
> /* more sheep because you get no deer */
> create_object SHEEP_TYPE {
>   number_of_objects 2
>   number_of_groups 3
>   set_loose_grouping
>   set_gaia_object_only
>   min_distance_to_players 35
>   set_circular_placement
>   set_scaling_to_map_size
>   avoid_forest_zone 2
>   avoid_cliff_zone 6
> }
>
> /* Pigs */
> create_object BOAR {
>   number_of_objects 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 16
>   max_distance_to_players 22
>   set_circular_placement
>   avoid_forest_zone 2
>   avoid_cliff_zone 6
> }
>
> create_object BOAR {
>   number_of_objects 1
>   set_place_for_every_player
>   min_distance_to_players 16
>   max_distance_to_players 22
>   set_circular_placement
>   avoid_forest_zone 2
>   avoid_cliff_zone 6
> }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** The `*/` at the end of this remark is missing, and the remark swallows what comes after it. A later `*/` does not save you, for remarks may stand inside one another, and each needs its own end.

```rms
/* Near stone */
```

**2.** `set_tight_grouping` and `set_loose_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_tight_grouping`, which stands first; if you want the other, change the word.

```rms
create_object STONE {
  number_of_objects 5
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 18
  set_circular_placement
  min_distance_group_placement 7
  max_distance_to_other_zones 7
  avoid_forest_zone 2
  avoid_cliff_zone 6
}
```

**3.** In `create_object SHEEP_TYPE` the least distance, 30, is greater than the greatest, 14. The game finds no such place and lays nothing, without a word.

```rms
create_object SHEEP_TYPE {
  number_of_objects 2
  number_of_groups 2
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 30
  set_circular_placement
  terrain_to_place_on DIRT
  avoid_forest_zone 2
  avoid_cliff_zone 6
}
```

**4.** `set_gaia_object_only` is missing. No player can own BOAR, so `set_place_for_every_player` needs it beside it, or nothing is placed.

```rms
create_object BOAR {
  number_of_objects 1
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 16
  max_distance_to_players 22
  set_circular_placement
  avoid_forest_zone 2
  avoid_cliff_zone 6
}
```

I found nothing else wrong in what you sent. I take for granted that `SHEEP_TYPE` is defined in a part you did not send.

---

### 720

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
> #const NOVASOCHA 1279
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
>   number_of_objects rnd(998, 1001)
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

**Vitruvius:** The game splits the script at every space, so `rnd(998, 1001)` falls in two. Write it in one piece: `rnd(998,1001)`.

So it should stand:

```rms
create_object STRANGETRADE
{
  number_of_objects rnd(998,1001)
  set_gaia_object_only
  temp_min_distance_group_placement 15
  actor_area 8139
  actor_area_radius 2
}
```

The rest of the piece is sound. The game has the last word. I take for granted that `MRFRANCISCO`, `MRGONZALO` are defined in a part you did not send.

---

### 721

> **They ask:** Can you mend this?
>
> ```rms
> <OBJECTS_GENERATION>
> if EW_DARK
> else
>
> /* starting sheep - start with 1 under your control */
> create_object SHEEP {
>   number_of_objects 3
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 7
>   max_distance_to_players 8
>   set_circular_placement
>   actor_area 6
>   actor_area_radius 1
> }
> create_object SHEEP {
>   number_of_objects 1
>   set_place_for_every_player
>   actor_area_to_place_in 6
> }
>
> create_object BOAR {
>   number_of_groups 2
>   set_gaia_object_only
>   set_place_for_every_player
>   avoid_forest_zone 2
>   avoid_actor_area 1014
>   avoid_actor_area 1234
>   max_distance_to_players 18
>   set_circular_placement
>   min_distance_group_placement 2
> }
>
> /* far sheep */
> create_object SHEEP {
>   number_of_objects 2
>   number_of_groups 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   start random
>     percent_chance 25
>       avoid_actor_area 1014
>       max_distance_to_players 18
>     percent_chance 25
>       avoid_actor_area 1018
>       max_distance_to_players 22
>     percent_chance 25
>       avoid_actor_area 1022
>       max_distance_to_players 26
>     percent_chance 25
>       avoid_actor_area 1026
>       max_distance_to_players 30
>   end_random
>   avoid_forest_zone 2
>   min_distance_group_placement 2
> }
> create_object SHEEP {
>   number_of_objects 2
>   number_of_groups 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   start_random
>     percent_chance 25
>       avoid_actor_area 1014
>       max_distance_to_players 18
>     percent_chance 25
>       avoid_actor_area 1018
>       max_distance_to_players 22
>     percent_chance 25
>       avoid_actor_area 1022
>       max_distance_to_players 26
>     percent_chance 25
>       avoid_actor_area 1026
>       max_distance_to_players 30
>   end_random
>   avoid_forest_zone 2
>   min_distance_group_placement 2
> }
>
> endif
>
> /* near forage */
> create_object FORAGE {
>   number_of_objects 6
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 9
>   max_distance_to_players 13
>   set_circular_placement
>   min_distance_group_placement 4
>   avoid_forest_zone 3
>   actor_area 11
>   actor_area_radius 11
> }
> ```

**Vitruvius:** `start random` must be one word: `start_random`. Cut in two, no lot begins here.

Here it is as it should be:

```rms
create_object SHEEP {
  number_of_objects 2
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  start_random
    percent_chance 25
      avoid_actor_area 1014
      max_distance_to_players 18
    percent_chance 25
      avoid_actor_area 1018
      max_distance_to_players 22
    percent_chance 25
      avoid_actor_area 1022
      max_distance_to_players 26
    percent_chance 25
      avoid_actor_area 1026
      max_distance_to_players 30
  end_random
  avoid_forest_zone 2
  min_distance_group_placement 2
}
```

I found nothing else wrong in what you sent.

---

### 722

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> <ELEVATION_GENERATION>
>   create_elevation 2
>   {
>     enable_balanced_elevation
>     base_terrain BASE_TERRAIN
>     number_of_tiles 400000
> }
> number_of_clumps 4
>
>   create_elevation 2
>   {
>   number_of_groups 4
>     enable_balanced_elevation
>     base_terrain BASE_TERRAIN
>     number_of_tiles 400000
>     number_of_clumps 4
>   }
>
>   create_elevation 2
>   {
>     enable_balanced_elevation
>     base_terrain BASE_TERRAIN
>     number_of_tiles 400000
>     number_of_clumps 4
>   }
>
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
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `number_of_clumps 4` stands below the `}` of `create_elevation 2`, outside every block, and there it means nothing. It belongs inside.

```rms
create_elevation 2
{
  enable_balanced_elevation
  base_terrain BASE_TERRAIN
  number_of_tiles 400000
  number_of_clumps 4
}
```

**2.** In `create_elevation 2` stands `number_of_groups 4`, a word for `create_object`. `create_elevation` does not know it.

```rms
create_elevation 2
{
  enable_balanced_elevation
  base_terrain BASE_TERRAIN
  number_of_tiles 400000
  number_of_clumps 4
}
```

Nothing else here troubles me. Try it in the game. I take for granted that `BASE_TERRAIN` is defined in a part you did not send.

---

### 723

> **They ask:** Do capitals matter in a map script?
>
> ```rms
> /* ****************************************************** */
> <TERRAIN_GENERATION>
>
>   create_terrain LEAVES
> {
>   base_terrain GRASS2
>   land_percent 100
>   Number_of_clumps 1000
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

**Vitruvius:** `Number_of_clumps` has capitals, and this language tells large letters from small ones. Commands are written small: `number_of_clumps`.

Here it is as it should be:

```rms
create_terrain LEAVES
{
  base_terrain GRASS2
  land_percent 100
  number_of_clumps 1000
  height_limits 6 7
if TINY_MAP
  spacing_to_other_terrain_types 1
elseif SMALL_MAP
  spacing_to_other_terrain_types 1
else
  spacing_to_other_terrain_types 3
endif
}
```

Nothing else here troubles me. Try it in the game.

---

### 724

> **They ask:** I think there is a mistake in this part. Where?
>
> ```rms
> <TERRAIN_GENERATION>
> /* SECONDARY PATCH */
>
> if ALPINE_MAP
> create_terrain DIRT3
> {
>   base_terrain                   GRASS2
>   number_of_clumps               24
>   spacing_to_other_terrain_types 0
>   land_percent                   2
>   set_scale_by_size
> }
> else
> create_terrain DIRT_SNOW
> {
>   base_terrain                   SNOW
>   number_of_clumps               24
>   spacing_to_other_terrain_types 0
>   land_percent                   2
>   set_scale_by_size
> }
> endif
>
> /* TERTIARY PATCH */
>
> if ALPINE_MAP
> create_terrain GRASS
> {
>   base_terrain                   GRASS2
>   number_of_clumps               30
>   spacing_to_other_terrain_types 0
>   land_percent                   2
>   set_scale_by_size
> }
> else
> create_terrain GRASS2
> {
>   base_terrain                   GRASS_SNOW
>   number_of_clumps               30
>   spacing_to_other_terrain_types 0
>   land_percent                   2
>   set_scale_by_size
> }
> endif
> ```

**Vitruvius:** Nothing is broken here: every one of the 4 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. If the map still misbehaves, the cause lies in another part: send me that one too.

---

### 725

> **They ask:** What is wrong in this part of my map?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain VODA
> {
>   base_terrain                   LAYER_C
>   spacing_to_other_terrain_types 1
>   land_percent                   100
>   number_of_clumps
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
>   spacing_to_other_terrain_types 1
>   land_percent                   100
>   number_of_clumps               1000
> }
>
> create_terrain LAYER_B
> {
>   base_terrain                   LAYER_C
>   spacing_to_other_terrain_types 1
>   land_percent                   100
>   number_of_clumps               1000
> }
> ```

**Vitruvius:** The value after `number_of_clumps` is missing. A word that waits for a number may not stand alone. The number itself is lost, so 1000 is my choice and not my knowledge.

The piece mended:

```rms
create_terrain VODA
{
  base_terrain                   LAYER_C
  spacing_to_other_terrain_types 1
  land_percent                   100
  number_of_clumps               1000
}
```

The rest is in order.

---

### 726

> **They ask:** Is my comment style correct?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain LEAVES { base_terrain GRASS land_percent 1 spacing_to_other_terrain_types 4 }
> create_terrain MEDITERRANEAN_FOREST { base_terrain LEAVES land_percent 100 number_of_clumps 9320 spacing_to_other_terrain_types 0 }
> create_terrain LEAVES { base_terrain GRASS land_percent 1 spacing_to_other_terrain_types 4 }
> create_terrain MEDITERRANEAN_FOREST { base_terrain LEAVES land_percent 100 number_of_clumps 9320 spacing_to_other_terrain_types 0 }
> create_terrain LEAVES { base_terrain GRASS land_percent 1 spacing_to_other_terrain_types 4 }
> create_terrain MEDITERRANEAN_FOREST { base_terrain LEAVES land_percent 100 number_of_clumps 9320 spacing_to_other_terrain_types 0 }
> create_terrain LEAVES { base_terrain GRASS land_percent 1 spacing_to_other_terrain_types 4 }
> create_terrain MEDITERRANEAN_FOREST { base_terrain LEAVES land_percent 100 number_of_clumps 9320 spacing_to_other_terrain_types 0 }
>
> // player island terrains
> create_terrain DIRT { base_terrain DESERT land_percent 100 number_of_clumps 9320 spacing_to_other_terrain_types 5 terrain_mask 1 }
> create_terrain DLC_DRYGRASS { base_terrain DESERT land_percent 5 number_of_clumps 12 set_scale_by_size terrain_mask 1 }
> ```

**Vitruvius:** `//` begins no remark in a map script, though it does in many languages. The game reads these words as commands. Remarks stand between `/*` and `*/`.

Put this in its place:

```rms
/* player island terrains */
```

I have read it, not played it: generate it once and look.

---

### 727

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <OBJECTS_GENERATION>
> if B1 create_object BARRACKS
> elseif A1 create_object ARCHERY_RANGE
> elseif S1 create_object STABLE
> elseif M1 create_object MONASTERY
> endif
> {
>   set_gaia_object_only
>   place_on_specific_land_id 1
>   min_distance_to_players 5
>   find_closest
>   actor_area 20
>   actor_area_radius 3
> }
>
> if B2 create_object BARRACKS
> elseif A2 create_object ARCHERY_RANGE
> elseif S2 create_object STABLE
> elseif M2 create_object MONASTERY
> endif
> {
>   set_gaia_object_only
>   place_on_specific_land_id 1
>   min_distance_to_players 5
>   find_closest
>   actor_area 21
>   actor_area_radius 3
> }
>
> if B3 create_object BARRACKS
> elseif A3 create_object ARCHERY_RANGE
> elseif S3 create_object STABLE
> else if M3 create_object MONASTERY
> endif
> {
>   set_gaia_object_only
>   place_on_specific_land_id 1
>   min_distance_to_players 5
>   find_closest
>   actor_area 22
>   actor_area_radius 3
> }
>
> if B4 create_object BARRACKS
> elseif A4 create_object ARCHERY_RANGE
> elseif S4 create_object STABLE
> elseif M4 create_object MONASTERY
> endif
> {
>   set_gaia_object_only
>   place_on_specific_land_id 1
>   min_distance_to_players 5
>   find_closest
>   actor_area 23
>   actor_area_radius 3
> }
> /*
> create_object NEW_TRADE_WORKSHOP {
>   set_gaia_object_only
>   place_on_specific_land_id 1
>   min_distance_to_players 5
>   find_closest
>   number_of_objects 4
>   temp_min_distance_group_placement 4
>   avoid_actor_area 20
>   avoid_actor_area 21
>   avoid_actor_area 22
>   avoid_actor_area 23
> }
> */
>
> /*
> create_object NEW_TRADE_WORKSHOP {
>   set_gaia_object_only
>   place_on_specific_land_id 1
>   max_distance_to_players 0
> }
> */
>
> create_object SKIRMISHER {
>   set_gaia_object_only
>   set_gaia_unconvertible
>   place_on_specific_land_id 1
>   min_distance_to_players 3
>   find_closest
>   number_of_objects 8
>   temp_min_distance_group_placement 1
> }
>
> /* center done */
>
> create_object VILLAGER_HUNTER_M {
>   set_place_for_every_player
>   terrain_to_place_on WET_SAND
>   max_distance_to_players 0
>   second_object OUTPOST
> }
> }
> create_object VILLAGER_HUNTER_F  {
>   set_place_for_every_player
>   terrain_to_place_on SNOW
>   max_distance_to_players 0
>   second_object OUTPOST
> }
> /* maybe only include this for AI players */
> create_object SCYTHIAN_SCOUT {
>   set_place_for_every_player
>   max_distance_to_players 1
> }
>
> /* outside towns */
> create_object CASTLE {
>   place_on_specific_land_id 2
>   find_closest
>   max_distance_to_players 8
>   set_gaia_object_only
>   actor_area 1020
>   actor_area_radius 20
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

```rms
elseif M3 create_object MONASTERY
endif
{
  set_gaia_object_only
  place_on_specific_land_id 1
  min_distance_to_players 5
  find_closest
  actor_area 22
  actor_area_radius 3
}
```

**2.** Count the braces at `create_object VILLAGER_HUNTER_M`: one is opened and two are closed.

```rms
create_object VILLAGER_HUNTER_M {
  set_place_for_every_player
  terrain_to_place_on WET_SAND
  max_distance_to_players 0
  second_object OUTPOST
}
```

I have read it, not played it: generate it once and look. I take for granted that `WET_SAND` is defined in a part you did not send.

---

### 728

> **They ask:** Something in here is broken.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain MARKET_PLACEHOLDER
>   {
>     base_terrain MARKET_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     spacing_to_other_terrain_types 2
>   }
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain MARKET_TERRAIN
>     number_of_tiles 128
>     number_of_clumps 128
>     set_scale_by_groups
>   }
>
>   create_terrain MARKET_TERRAIN
>   {
>     base_terrain MARKET_PLACEHOLDER
>     land_percent 100
>     number_of_clumps 512
>   }
>
>   create_terrain BASE_FOREST
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 8
>     number_of_clumps 32
>     set_scale_by_groups
>     set_avoid_playyer_start_areas
>     spacing_to_other_terrain_types 4
>   }
> ```

**Vitruvius:** `set_avoid_playyer_start_areas` is no command; the name is `set_avoid_player_start_areas`. The game says nothing about it: it passes over the word, and the setting is lost.

So it should stand:

```rms
create_terrain BASE_FOREST
{
  base_terrain BASE_TERRAIN
  land_percent 8
  number_of_clumps 32
  set_scale_by_groups
  set_avoid_player_start_areas
  spacing_to_other_terrain_types 4
}
```

The rest of the piece is sound. The game has the last word. I take for granted that `MARKET_PLACEHOLDER`, `MARKET_TERRAIN`, `BASE_TERRAIN`, `BASE_FOREST` are defined in a part you did not send.

---

### 729

> **They ask:** Just show me the faulty line and its cure.
>
> ```rms
> <OBJECTS_GENERATION>
>     create_object TREE_REEDS
>     {
>       number_of_objects 1024
>       min_distance_to_players 16
>       temp_min_distance_group_placement 36
>       terrain_to_place_on BEACH_TERRAIN
>
>       max_distance_to_other_zones 4
>       avoid_forest_zone 2
>       avoid_cliff_zone 2
>       min_distance_to_map_edge 1
>
>       actor_area 420
>       actor_area_radius 2
>     }
>
>     create_object TREE_REEDS
>     {
>       number_of_objects rnd(1023, 1026)
>       min_distance_to_players 16
>       temp_min_distance_group_placement 16
>       terrain_to_place_on BEACH_TERRAIN
>
>       max_distance_to_other_zones 4
>       avoid_forest_zone 2
>       avoid_cliff_zone 2
>       min_distance_to_map_edge 1
>
>       actor_area 421
>       actor_area_radius 2
>
>       avoid_actor_area 420 /* Reeds */
>     }
>
>     #define EXTRA_STUFF
> ```

**Vitruvius:** Wrong:

```rms
number_of_objects rnd(1023, 1026)
```

Right:

```rms
number_of_objects rnd(1023,1026)
```

The game splits the script at every space, so `rnd(1023, 1026)` falls in two. Write it in one piece: `rnd(1023,1026)`.

---

### 730

> **They ask:** Everything after a certain point is missing on the map, though each block looks right.
>
> ```rms
> <LAND_GENERATION>
> base_terrain WATER
> create_land
> {
>   terrain_type GROUND
>   land_percent 100
>   top_border 10
>   bottom_border 10
>   right_border 10
>   left_border 10
>   zone 1
>   land_id 1
>   other_zone_avoidance_distance 10
> }
> create_player_lands
> {
>   terrain_type GROUND
>   land_percent 100
>   top_border 33
>   bottom_border 33
>   right_border 33
>   left_border 33
>   zone 2
>   other_zone_avoidance_distance 10
> }
>
> create_elevation 2
> {
>   base_terrain GROUND
>   number_of_tiles 1250
>   number_of_clumps 24
>   set_scale_by_groups
> }
>
> <TERRAIN_GENERATION>
> create_terrain WOOD
> {
>   base_terrain GROUND
>   land_percent 12
>   number_of_clumps 32
>   set_scale_by_groups
>   spacing_to_other_terrain_types 3
>   set_avoid_player_start_areas
> }
> create_terrain PATCH
> {
>   base_terrain GROUND
>   land_percent 10
>   number_of_clumps 24
>   set_scale_by_groups
>   set_avoid_player_start_areas
> }
> ```

**Vitruvius:** `create_elevation 2` has no business in the section before it. Its own heading, `<ELEVATION_GENERATION>`, has been lost.

Mended:

```rms
<ELEVATION_GENERATION>
create_elevation 2
{
  base_terrain GROUND
  number_of_tiles 1250
  number_of_clumps 24
  set_scale_by_groups
}
```

Everything else may stay as it is. Generate the map and see. I take for granted that `GROUND`, `WOOD`, `PATCH` are defined in a part you did not send.

---

### 731

> **They ask:** I made a mess of this. What must I change?
>
> > *[Map of 3,301 characters, whole in the lesson itself.]*

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `Land_Position` has capitals, and this language tells large letters from small ones. Commands are written small: `land_position`.

```rms
create_land
{
  terrain_type BASE_TERRAIN
  number_of_tiles 0
  base_size 0

  if ANGLE_A
    land_position 40 60
  elseif ANGLE_B
    land_position 40 40
  elseif ANGLE_C
    land_position 60 60
  elseif ANGLE_D
    land_position 60 40
  endif

  if FIXED_POSITIONS
    if 0_TEAM_GAME
      assign_to AT_TEAM -10 0 0
    else
      if L3_T1
        assign_to AT_TEAM 1 0 0
      elseif L3_T2
        assign_to AT_TEAM 2 0 0
      elseif L3_T3
        assign_to AT_TEAM 3 0 0
      elseif L3_T4
        assign_to AT_TEAM 4 0 0
      elseif L3_HERMIT
        assign_to AT_TEAM 0 0 0
      endif
    endif
  else
    assign_to AT_TEAM -10 0 0
  endif
}
```

**2.** In `create_land` stands `number_of_objects 3`, a word for `create_object`. `create_land` does not know it.

```rms
create_land
{
  terrain_type BASE_TERRAIN
  number_of_tiles 0
  base_size 0

  if ANGLE_A
    land_position 60 40
  elseif ANGLE_B
    land_position 60 60
  elseif ANGLE_C
    land_position 40 40
  elseif ANGLE_D
    land_position 40 60
  endif

  if FIXED_POSITIONS
    if 0_TEAM_GAME
      assign_to AT_TEAM -10 0 0
    else
      if L4_T1
        assign_to AT_TEAM 1 0 0
      elseif L4_T2
        assign_to AT_TEAM 2 0 0
      elseif L4_T3
        assign_to AT_TEAM 3 0 0
      elseif L4_T4
        assign_to AT_TEAM 4 0 0
      elseif L4_HERMIT
        assign_to AT_TEAM 0 0 0
      endif
    endif
  else
    assign_to AT_TEAM -10 0 0
  endif
}
```

**3.** `create_land` has no closing `}`. That one sign keeps the commands apart.

```rms
create_land
{
  terrain_type CORNER_FOREST
  number_of_tiles 0
  base_size 0

  if ANGLE_A
    land_position 15 15
  elseif ANGLE_B
    land_position 15 85
  elseif ANGLE_C
    land_position 85 15
  elseif ANGLE_D
    land_position 85 85
  endif

  if FIXED_POSITIONS
    if 0_TEAM_GAME
      assign_to AT_TEAM -10 0 0
    else
      if L5_T1
        assign_to AT_TEAM 1 0 0
      elseif L5_T2
        assign_to AT_TEAM 2 0 0
      elseif L5_T3
        assign_to AT_TEAM 3 0 0
      elseif L5_T4
        assign_to AT_TEAM 4 0 0
      elseif L5_HERMIT
        assign_to AT_TEAM 0 0 0
      endif
    endif
  else
    assign_to AT_TEAM -10 0 0
  endif
}
```

I have read it, not played it: generate it once and look. I take for granted that `BASE_TERRAIN`, `CORNER_FOREST` are defined in a part you did not send.

---

### 732

> **They ask:** One ground covers far too much.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain WATER_SHALLOW { base_terrain PLACEHOLDER_TERRAIN_A land_percent 1000 number_of_clumps 512 }
>   create_terrain WATER_SHALLOW { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
>   create_terrain WATER_SHALLOW { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
>
> /*
> <CONNECTION_GENERATION>
>   create_connect_all_players_land
>   {
>     replace_terrain WATER_SHALLOW BEACH_ICE
>     replace_terrain WATER_MEDIUM BEACH_ICE
>     replace_terrain WATER_DEEP BEACH_ICE
>
>     terrain_cost BASE_TERRAIN 1
>     terrain_cost WATER_SHALLOW 8
>     terrain_cost WATER_MEDIUM 3
>     terrain_cost WATER_DEEP 4
>
>     terrain_size WATER_SHALLOW 2 0
>     terrain_size WATER_MEDIUM 2 0
>     terrain_size WATER_DEEP 2 0
>   }
>  */
> ```

**Vitruvius:** `land_percent 1000` is more than the whole map. The value goes from 0 to 100. I suppose a zero slipped in, and wrote 100; look whether that is what you wanted.

Put this in its place:

```rms
create_terrain WATER_SHALLOW { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
```

The rest is in order.

---

### 733

> **They ask:** Find the bug in this.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain HILL_FOREST
>   {
>     base_terrain HILL_TERRAIN
>
>     if TINY_MAP
>       number_of_tiles 128
>       number_of_clumps 32
>     elseif SMALL_MAP
>       number_of_tiles 125
>       number_of_clumps 31
>     elseif MEDIUM_MAP
>       number_of_tiles 122
>       number_of_clumps 31
>     elseif LARGE_MAP
>       number_of_tiles 120
>       number_of_clumps 30
>     elseif HUGE_MAP
>       number_of_tiles 118
>       number_of_clumps 29
>     elseif GIGANTIC_MAP
>       number_of_tiles 115
>       number_of_clumps 29
>     elseif LUDIKRIS_MAP
>       number_of_tiles 32
>       number_of_clumps 8
>     endif
>
>     set_scale_by_groups
>     height_limits 1 8
>   }
>
>   create_terrain BASE_FOREST
>   {
>     base_terrain HILL_FOREST
>     number_of_tiles 256
>     number_of_clumps 64
>     set_scale_by_groups
>   }
>
>   create_terrain HILL_FOREST
>   {
>     base_terrain BASE_FOREST
>     land_percent 1
>     number_of_clumps 64
>     set_scale_by_groups
>   }
>
>   create_terrain SNOW
>   {
>     base_terrain SNOW
>     land_percent 100
>     number_of_clumps 512
>     height_limits 16 16
>     terrain_mask 1
>   }
>
>   create_terrain HILL_BLEND
>   {
>     base_terrain HILL_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     height_limits 5 16
>     terrain_mask 1
>   }
> ```

**Vitruvius:** I find no fault in it: every one of the 5 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. I take for granted that `HILL_FOREST`, `HILL_TERRAIN`, `BASE_FOREST`, `HILL_BLEND` are defined in a part you did not send. Leave it as it is. If something looks odd in the game, tell me what you see and show me the rest.

---

### 734

> **They ask:** Do any of my settings contradict each other?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object JAVELINA {
>   number_of_groups 2
>   set_gaia_object_only
>   set_place_for_every_player
>   avoid_forest_zone 2
>   min_distance_to_players 14
>   find_closest
>   set_circular_placement
>   min_distance_group_placement 2
>   temp_min_distance_group_placement 6
>   terrain_to_place_on DLC_MANGROVESHALLOW
> }
>
> /* far sheep */
> create_object TURKEY {
>   number_of_objects 2
>   number_of_groups 2
>   temp_min_distance_group_placement 18
>   set_loose_grouping
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 25
>   find_closest
>   set_circular_placement
>   avoid_forest_zone 2
>   min_distance_group_placement 2
>   terrain_to_place_on GRASS
> }
>
> /* personal stragglers */
> create_object PALMTREE {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 4
>   max_distance_to_players 5
>   set_circular_placement
>   min_distance_group_placement 1
> }
> create_object PALMTREE {
>   number_of_objects 3
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 8
>   set_circular_placement
>   min_distance_group_placement 1
> }
>
> /* =================================================================================================== */
> /* scattered map resources */
>
> create_object RELIC {
>   avoid_forest_zone 3
>   min_distance_to_players 28
>   set_circular_placement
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
>   terrain_to_place_on GRASS
> }
> ```

**Vitruvius:** `set_loose_grouping` and `set_tight_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_loose_grouping`, which stands first; if you want the other, change the word.

Put this in its place:

```rms
create_object TURKEY {
  number_of_objects 2
  number_of_groups 2
  temp_min_distance_group_placement 18
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 25
  find_closest
  set_circular_placement
  avoid_forest_zone 2
  min_distance_group_placement 2
  terrain_to_place_on GRASS
}
```

The rest of the piece is sound. The game has the last word.

---

### 735

> **They ask:** Short answer: which line, and what should it be?
>
> ```rms
> <OBJECTS_GENERATION>
> if 独居大象
> create_object DLC_ELEPHANT { resource_delta rnd(-300,700) number_of_objects 1 set_gaia_object_only set_loose_grouping set_scaling_to_map_size }
> create_object DLC_ELEPHANT { resource_delta rnd(-300,4700) number_of_objects 1 min_distance_to_players 24 set_gaia_object_only set_loose_grouping set_scaling_to_map_size }
> create_object DLC_ELEPHANT { resource_delta rnd(-300,9700) number_of_objects 1 min_distance_to_players 24 set_gaia_object_only set_loose_grouping set_scaling_to_player_number }
> endif
>
> if 独居犀牛
> create_object DLC_RHINO { resource_delta rnd(-300,700) number_of_objects 1 set_gaia_object_only set_loose_grouping set_scaling_to_map_size }
> create_object DLC_RHINO { resource_delta rnd(-300,4700) number_of_objects 1 min_distance_to_players 24 set_gaia_object_only set_loose grouping set_scaling_to_map_size }
> create_object DLC_RHINO { resource_delta rnd(-300,9700) number_of_objects 1 min_distance_to_players 24 set_gaia_object_only set_loose_grouping set_scaling_to_player_number }
> endif
>
> if 大楚兴
> create_object RED_FOX { resource_delta rnd(-30,300) number_of_objects 2 number_of_groups 1 set_gaia_object_only set_loose_grouping set_scaling_to_map_size }
> create_object RED_FOX { resource_delta rnd(-30,1000) number_of_objects 2 number_of_groups 1 set_gaia_object_only set_loose_grouping set_scaling_to_map_size }
> create_object RED_FOX { resource_delta rnd(-30,2000) number_of_objects 2 number_of_groups 1 set_gaia_object_only set_loose_grouping set_scaling_to_map_size }
> create_object RED_FOX { resource_delta rnd(-30,5000) number_of_objects 2 number_of_groups 1 set_gaia_object_only set_loose_grouping set_scaling_to_map_size }
> create_object RED_FOX { resource_delta rnd(-30,9000) number_of_objects 2 number_of_groups 1 set_gaia_object_only set_loose_grouping set_scaling_to_map_size }
> endif
> ```

**Vitruvius:** Wrong:

```rms
create_object DLC_RHINO { resource_delta rnd(-300,4700) number_of_objects 1 min_distance_to_players 24 set_gaia_object_only set_loose grouping set_scaling_to_map_size }
```

Right:

```rms
create_object DLC_RHINO { resource_delta rnd(-300,4700) number_of_objects 1 min_distance_to_players 24 set_gaia_object_only set_loose_grouping set_scaling_to_map_size }
```

`set_loose grouping` must be one word: `set_loose_grouping`. Cut in two, it is no command, and the setting is lost.

---

### 736

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <OBJECTS_GENERATION>
> // Map Straggler trees
> if DEATH_MATCH
> else
> create_object SNOW_PINE_TREE
> {
>   if EMPIRE_WARS
>     number_of_objects 15
>     min_distance_to_players 35
>   else
>     number_of_objects 30
>     min_distance_to_players 8
>   endif
>   set_circular_placement
>   set_gaia_object_only
>   set_scaling_to_map_size
>   avoid_actor_area 12
>   avoid_actor_area 14
>   avoid_actor_area 61
>   avoid_actor_area 62
>   avoid_actor_area 63
>   avoid_actro_area 65
>   avoid_actor_area 66
>   avoid_actor_area 67
>   avoid_forest_zone 2
> }
> endif
>
> /*Standard birds */
> create_object HAWK
> {
>   number_of_objects 4
>   set_scaling_to_map_size
> }
> }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** That is a remark as C or XS writes it. Here only `/* ... */` is one, with spaces inside the marks.

```rms
/* Map Straggler trees */
```

**2.** In `create_object SNOW_PINE_TREE` the word `avoid_actro_area` is misspelt. It should be `avoid_actor_area`. There is no error message for this, so the line simply does nothing.

```rms
create_object SNOW_PINE_TREE
{
  if EMPIRE_WARS
    number_of_objects 15
    min_distance_to_players 35
  else
    number_of_objects 30
    min_distance_to_players 8
  endif
  set_circular_placement
  set_gaia_object_only
  set_scaling_to_map_size
  avoid_actor_area 12
  avoid_actor_area 14
  avoid_actor_area 61
  avoid_actor_area 62
  avoid_actor_area 63
  avoid_actor_area 65
  avoid_actor_area 66
  avoid_actor_area 67
  avoid_forest_zone 2
}
```

**3.** `/*` sticks to the word behind it. The game splits the script at spaces, so it does not see the mark, and reads your remark as commands.

```rms
/* Standard birds */
```

**4.** Count the braces at `create_object HAWK`: one is opened and two are closed.

```rms
create_object HAWK
{
  number_of_objects 4
  set_scaling_to_map_size
}
```

Everything else may stay as it is. Generate the map and see.

---

### 737

> **They ask:** Can you mend this?
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain FIRST_TRANSITION
>   {
>     base_terrain PLACEHOLDER_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain SECOND_TRANSITION
>   {
>     base_terrain FIRST_TRANSITION
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 5
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN
>   {
>     base_terrain SECOND_TRANSITION
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 2
>   }
>
>   create_terrain FIRST_TRANSITION
>   {
>     base_terrain SECOND_TRANSITION
>     land_percent 1
>     number_of_clumps 16
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain SECOND_TRANSITION
>   {
>     base_terrain PLACEHOLDER_TERRAIN
>     land_percent 100
>   number_of_tiles 200
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN
>   {
>     base_terrain SECOND_TRANSITION
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 3
>   }
>
>   create_terrain FIRST_TRANSITION
>   {
>     base_terrain SECOND_TRANSITION
>     land_percent 1
>     number_of_clumps 16
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain SECOND_TRANSITION
>   {
>     base_terrain PLACEHOLDER_TERRAIN
>     land_percent 100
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
>     spacing_to_other_terrain_types 5
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN
>   {
>     base_terrain OUTSIDE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 2
>   }
> ```

**Vitruvius:** You give the size of `create_terrain SECOND_TRANSITION` twice, once in percent and once in tiles. Only one of them may stand there.

Mended:

```rms
create_terrain SECOND_TRANSITION
{
  base_terrain PLACEHOLDER_TERRAIN
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
}
```

Nothing else here troubles me. Try it in the game. I take for granted that `FIRST_TRANSITION`, `SECOND_TRANSITION`, `OUTSIDE_TERRAIN` are defined in a part you did not send.

---

### 738

> **They ask:** check this please
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DEEP_WATER {
>   base_terrain MED_WATER
>   number_of_clumps 12
>   spacing_to_other_terrain_types 2
>   land_percent 12
> }
>
> create_terrain MED_WATER {
>   base_terrain WATER
>   number_of_clumps 20
>   spacing_to_other_terrain_types 1
>   land_percent 3
>   terrain_mask 2
> }
>
> create_terrain DEEP_WATER {
>   base_terrain MED_WATER
>   number_of_clumps 15
>   spacing_to_other_terrain_types 2
>   land_percent 1
>   terrain_mask 2
> }
>
> create_terrain MED_WATER {
>   base_terrain DEEP_WATR
>   number_of_clumps 15
>   spacing_to_other_terrain_types 1
>   land_percent 1
>   terrain_mask 2
>   if SINGLE_PLAYER_VERSION set_avoid_player_start_areas endif
> }
>
> create_terrain WATER {
>   base_terrain MED_WATER
>   number_of_clumps 15
>   spacing_to_other_terrain_types 1
>   land_percent 1
>   terrain_mask 2
> }
> /* ---End of water mixing--- */
>
> /* =================================================================================================== */
> <CONNECTION_GENERATION>
>
> #const BEACH_ICY 37
>
> accumulate_connections
> ```

**Vitruvius:** There is no `DEEP_WATR`. The name is `DEEP_WATER`. The game does not complain of a name it does not know, so you only see it on the map.

So it should stand:

```rms
create_terrain MED_WATER {
  base_terrain DEEP_WATER
  number_of_clumps 15
  spacing_to_other_terrain_types 1
  land_percent 1
  terrain_mask 2
  if SINGLE_PLAYER_VERSION set_avoid_player_start_areas endif
}
```

The rest of the piece is sound. The game has the last word.

---

[Next page](wounds_v1_26.md)
