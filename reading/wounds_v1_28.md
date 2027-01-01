# Bug and cure: real maps, broken and mended, page 28 of 34

### 801

> **They ask:** I ask for BOAR for every player, and nobody gets any.
>
> ```rms
> <OBJECTS_GENERATION>
> /* SPECIAL STUFF FOR REGICIDE */
> if REGICIDE
> create_object KING
> {
>   set_place_for_every_player
>   min_distance_to_players      6
>   max_distance_to_players      6
> }
> endif
>
> /* RESOURCES BY PLAYER */
>
> /* BOARS */
> create_object BOAR
> {
>   number_of_objects        1
>   set_place_for_every_player
>   min_distance_to_players      4
>   max_distance_to_players      4
> }
>
> /* BOARS */
> create_object BOAR
> {
>   number_of_objects        1
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players      5
>   max_distance_to_players      5
> }
>
> /* BAA BAA */
> create_object SHEEP
> {
>   number_of_objects        4
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players      8
>   max_distance_to_players      10
> }
>
> create_object SHEEP
> {
>   number_of_groups        2
>   number_of_objects        2
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players      12
>   max_distance_to_players      20
> }
>
> create_object MARLIN1
> {
>   terrain_to_place_on SHALLOW
>   number_of_objects        1
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players      2
>   max_distance_to_players      2
> }
> ```

**Vitruvius:** For things that belong to nobody, such as BOAR, `set_place_for_every_player` works only together with `set_gaia_object_only`. That line is gone.

So it should stand:

```rms
create_object BOAR
{
  number_of_objects        1
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      4
  max_distance_to_players      4
}
```

Nothing else here troubles me. Try it in the game.

---

### 802

> **They ask:** Give me a full list of what is broken, and the cure for each.
>
> ```rms
> <TERRAIN_GENERATION>
> #const BAOBAB_FOREST 49
>
> create_terrain BAOBAB_FOREST
> {
>   base_terrain                   DIRT4
>   spacing_to_other_terrain_types 4
>   land_percent                   8
>   number_of_clumps               9
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> create_terrain JUNGLE
> {
>   base_terrain                   GRASS
>   spacing_to_other_terrain_types 1
>   land_percent                   3
>   number_of_clumps               6
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> create_terrain FOREST
> {
>   base_terrain                   GRASS3
>   spacing_to_other_terrain_types 3
>   land_percent                   2
>   number_of_clumps               8
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> create_terrain PALM_DESERT
> {
>   min_distance_to_players 12
>   base_terrain                   DIRT
>   spacing_to_other_terrain_types 3
>   land_percent                   1
>   number_of_clumps               3
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> create_terrain FOREST
> {
>   base_terrain                   DIRT3
>   spacing_to_other_terran_types 3
>   land_percent                   1
>   number_of_clumps               6
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> create_terrain PALM_DESERT
> {
>   base_terrain                   DESERT
>   spacing_to_other_terrain_types 3
>   number_of_tiles 10
>   number_of_clumps               6
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> }
>
> create_terrain DIRT3
> {
>   base_terrain                   GRASS
>   spacing_to_other_terrain_types 1
>   land_percent                   2
>   number_of_clumps               6
>   set_scale_by_groups
>   terrain_mask 1
> }
>
> create_terrain DLC_DIRT4
> {
>   base_terrain                   SAVANNAH
>   spacing_to_other_terrain_types 1
>   land_percent                   6
>   number_of_clumps               12
>   set_scale_by_groups
>   terrain_mask 2
> }
>
> create_terrain DESERT
> {
>   base_terrain                   DIRT
>   spacing_to_other_terrain_types 3
>   land_percent                   4
>   number_of_clumps               12
>   set_scale_by_groups
>   terrain_mask 1
> }
>
> color_correction  CC_DESERT
>
> /* ****************************************************** */
>
> <OBJECTS_GENERATION>
>
> start random
> percent_chance 50
> #const HUNTABLE 1019
> percent_chance 50
> #const HUNTABLE 1026
> end_random
>
> #const HERDABLE_A 1060
> #const HERDABLE_B 1060
> #const LURABLE_A 1301
> #const LURABLE_B 1301
>
> #const PREDATOR_A 1031
> #const PREDATOR_B 1029
>
> #define GNR_NORMALTC
> #define GNR_STARTVILLS
> #define GNR_CLASSICSCOUT
>
> #define GNR_REGICIDECLASSIC
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** `min_distance_to_players 12` has no meaning inside `create_terrain`. It belongs in `create_object`. Here the game passes over it, so I took it out.

```rms
create_terrain PALM_DESERT
{
  base_terrain                   DIRT
  spacing_to_other_terrain_types 3
  land_percent                   1
  number_of_clumps               3
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

**2.** In `create_terrain FOREST` the word `spacing_to_other_terran_types` is misspelt. It should be `spacing_to_other_terrain_types`. There is no error message for this, so the line simply does nothing.

```rms
create_terrain FOREST
{
  base_terrain                   DIRT3
  spacing_to_other_terrain_types 3
  land_percent                   1
  number_of_clumps               6
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

**3.** There is one `}` too many: the block of `create_terrain PALM_DESERT` is already closed when it comes.

```rms
create_terrain PALM_DESERT
{
  base_terrain                   DESERT
  spacing_to_other_terrain_types 3
  number_of_tiles 10
  number_of_clumps               6
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

**4.** `start random` must be one word: `start_random`. Cut in two, no lot begins here.

```rms
start_random
percent_chance 50
#const HUNTABLE 1019
percent_chance 50
#const HUNTABLE 1026
end_random
```

I found nothing else wrong in what you sent. I take for granted that `DIRT4`, `SAVANNAH` are defined in a part you did not send.

---

### 803

> **They ask:** I removed a line that looked like a title. Was that wrong?
>
> > *[Map of 3,557 characters, whole in the lesson itself.]*

**Vitruvius:** The heading `<ELEVATION_GENERATION>` is missing before `create_elevation 3`. Each command belongs to its section, and without the heading this one stands in the section above.

So it should stand:

```rms
<ELEVATION_GENERATION>

  create_elevation 3
  {
    enable_balanced_elevation
    base_terrain BASE_TERRAIN

    if TINY_MAP
      number_of_tiles 358
      number_of_clumps 67
    elseif SMALL_MAP
      number_of_tiles 538
      number_of_clumps 101
    elseif MEDIUM_MAP
      number_of_tiles 717
      number_of_clumps 134
    elseif LARGE_MAP
      number_of_tiles 1024
      number_of_clumps 192
    elseif HUGE_MAP
      number_of_tiles 1229
      number_of_clumps 230
    elseif GIGANTIC_MAP
      number_of_tiles 1485
      number_of_clumps 278
    elseif LUDIKRIS_MAP
      number_of_tiles 5888
      number_of_clumps 1104
    endif
  }
```

I have read it, not played it: generate it once and look. I take for granted that `SPAWN_TERRAIN`, `BEACH_TERRAIN`, `BASE_TERRAIN`, `RESTRICTION_TERRAIN` are defined in a part you did not send.

---

### 804

> **They ask:** Does this hold together?
>
> ```rms
> <LAND_GENERATION>
> create_player_lands
> {
>  terrain_type GRASS
> land_percent 100
> base_size 12
> left_border 8
> right_border 8
> top_border 8
> bottom_border 8
> border_fuzziness 15
> }
>
> /* ****************************************************** */
> <TERRAIN_GENERATION>
>
> create_terrain FOREST
> {
>   base_terrain GRASS
>   number_of_clumps 40
>   spacing_to_other_terrain_types 5
>   land_percent 2
>   set_avoid_player_start_areas
>   set_scale_by_size
> }
>
> create_terrain GRASS3
> {
>   base_terrain GRASS2
>   number_of_clumps 8
>   spacing_to_other_terrain_types 0
>   land_percent 6
>   set_scale_by_size
> }
>
> create_terrain GRASS
> {
>   base_terrain GRASS2
>   number_of_clumps 30
>   spacing_to_other_terrain_types 0
>   land_percent 2
>   set_scale_by_size
> } #define STANDARD_RESOURCES #define TEAM_RANDOM
>
> /* ****************************************************** */
>
> <OBJECTS_GENERATION> #define TCMODE
> ```

**Vitruvius:** I find no fault in it: every one of the 4 blocks is closed, and every command is spelled rightly and stands where it belongs. If the map still misbehaves, the cause lies in another part: send me that one too.

---

### 805

> **They ask:** What is wrong with my lots?
>
> ```rms
> <OBJECTS_GENERATION>
> /* near stone */
> create_object STONE {
>   number_of_objects 5
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 18
>   set_circular_placement
>   min_distance_group_placement 4
>   avoid_forest_zone 2
>   avoid_actor_area 2001
>   avoid_actor_area 2002
>   avoid_actor_area 2003
>   actor_area 2004
>   actor_area_radius 10
> }
>
> /* far stone */
> create_object STONE {
>   number_of_objects 4
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   start_random
>     percent_chance 50
>       min_distance_to_players 18
>       max_distance_to_players 24
>     percent_chance 50
>       min_distance_to_players 23
>       max_distance_to_players 27
>   end_random
>   set_circular_placement
>   min_distance_group_placement 4
>   avoid_forest_zone 2
>   ignore_terrain_restrictions
>   avoid_actor_area 2001
>   avoid_actor_area 2002
>   avoid_actor_area 2003
>   avoid_actor_area 2004
>   actor_area 2005
>   actor_area_radius 10
> }
>
> /* starting sheep */
> create_object DLC_WATERBUFFALO {
>   number_of_objects 3
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 6
>   find_closest
>   set_circular_placement
> }
>
> /* far sheep */
> create_object DLC_WATERBUFFALO {
>   number_of_objects 2
>   number_of_groups 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   start random
>     percent_chance 33
>       min_distance_to_players 14
>       max_distance_to_players 18
>     percent_chance 34
>       min_distance_to_players 18
>       max_distance_to_players 22
>     percent_chance 33
>       min_distance_to_players 22
>       max_distance_to_players 26
>   end_random
>   set_circular_placement
>   avoid_forest_zone 2
>   min_distance_group_placement 2
> }
> ```

**Vitruvius:** `start random` must be one word: `start_random`. Cut in two, no lot begins here.

So it should stand:

```rms
create_object DLC_WATERBUFFALO {
  number_of_objects 2
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  start_random
    percent_chance 33
      min_distance_to_players 14
      max_distance_to_players 18
    percent_chance 34
      min_distance_to_players 18
      max_distance_to_players 22
    percent_chance 33
      min_distance_to_players 22
      max_distance_to_players 26
  end_random
  set_circular_placement
  avoid_forest_zone 2
  min_distance_group_placement 2
}
```

I have read it, not played it: generate it once and look.

---

### 806

> **They ask:** There is no STONE on my map at all.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object DEER
> {
> number_of_objects 5
> number_of_groups 1
>   set_loose_grouping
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
>   max_distance_to_players    16
>   min_distance_group_placement  7
>   max_distance_to_other_zones  7
> }
>
> /* FAR GOLD */
> create_object GOLD
> {
>   number_of_objects          4
>   group_placement_radius     3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players       25
>   max_distance_to_players       35
>   min_distance_group_placement  7
>   max_distance_to_other_zones  7
> }
>
> /* NEAR STONE */
> create_object STONE
> {
>   number_of_objects          4
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    18
>   max_distance_to_players    14
>   min_distance_group_placement  7
>   max_distance_to_other_zones  7
> }
>
> /* FAR STONE */
> create_object STONE
> {
>   number_of_objects          4
>   number_of_groups           2
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players       20
>   max_distance_to_players       26
>   min_distance_group_placement  7
>   max_distance_to_other_zones  7
> }
> ```

**Vitruvius:** `STONE` must lie at least 18 tiles from the players and at most 14. No tile does both, so none is placed. The two numbers have changed places.

The piece mended:

```rms
create_object STONE
{
  number_of_objects          4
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

Everything else may stay as it is. Generate the map and see.

---

### 807

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object DORADO
> {
>   number_of_objects                   3
>   set_scaling_to_map_size
>   set_gaia_object_only
>   min_distance_group_placement        5
> }
>
> create_object TUNA
> {
>   number_of_objects                   3
>   set_scaling_to_map_size
>   set_gaia_object_only
>   min_distance_group_placement        5
> }
>
> create_object SNAPPER
> {
>   number_of_objects                   3
>   set_scaling_to_map_size
>   set_gaia_object_only
>   min_distance_group_placement        5
> }
>
> create_object MARLIN1
> {
>   number_of_objects                    3
>   set_scaling_to_map_size
>   set_gaia_object_only
>   min_distance_group_placement        5
> }
>
> create_object MARLIN2
> {
>   number_of_objects                    3
>   set_scaling_to_map_size
>   set_gaia_object_only
>   min_distance_group_placement        5
> }
> create_object RELIC
> {
>    number_of_objects            5
>    min_distance_to_players     25
>    temp_min_distance_group_placement 20
> }
> start_random
> percent_chance 10 #define AMERICANSTYLE
> percent_chance 80 #define EUROPEANSTYLE
> end_random
>
> start_random
> percent_chance 5 #define FOODHUGE
> percent_chance 5 #define FOODBIG
> percent_chance 15 #define FOODCOOL
> percent_chance 25 #define FOODNORMAL
> percent_chance 20 #define FOODBAD
> percent_chance 20 #define FOODTERRIBLE
> percent_chance 10 #define FOODROTTEN
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** The chances add up to only 90. In the rest of the games none of them is drawn. Together they should make 100, so I raised the first of them.

```rms
start_random
percent_chance 20 #define AMERICANSTYLE
percent_chance 80 #define EUROPEANSTYLE
end_random
```

**2.** `start_random` is opened and never closed: `end_random` is missing. Without it the lots do not end where you meant.

```rms
start_random
percent_chance 5 #define FOODHUGE
percent_chance 5 #define FOODBIG
percent_chance 15 #define FOODCOOL
percent_chance 25 #define FOODNORMAL
percent_chance 20 #define FOODBAD
percent_chance 20 #define FOODTERRIBLE
percent_chance 10 #define FOODROTTEN
end_random
```

Everything else may stay as it is. Generate the map and see.

---

### 808

> **They ask:** Do any of my settings contradict each other?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain GRASS3
> {
> base_terrain LEAVES
> number_of_clumps 1000
> land_percent 100
> terrain_mask 2
> }
>
> create_terrain GRASS3
> {
> base_terrain LEAVES
> number_of_clumps 1000
> land_percent 100
> terrain_mask 1
> }
>
> create_terrain GRASS3
> {
> base_terrain LEAVES
> number_of_clumps 1000
> land_percent 100
> terrain_mask 2
> }
>
> create_terrain GRASS3
> {
> base_terrain LEAVES
> number_of_clumps 1000
> land_percent 100
> terrain_mask 2
> }
>
> create_terrain GRASS3
> {
> base_terrain LEAVES
> number_of_clumps 1000
> land_percent 100
> terrain_mask 2
> }
>
> create_terrain GRASS3
> {
> base_terrain LEAVES
> number_of_clumps 1000
> land_percent 100
> terrain_mask 2
> }
>
> create_terrain DLC_DRYGRASS
> {
> base_terrain GRASS2
> number_of_clumps 94
> land_percent 8
> terrain_mask 1
> }
>
> create_terrain DLC_MOORLAND
> {
> base_terrain GRASS
> number_of_clumps 94
> land_percent 4
> terrain_mask 1
> }
>
> create_terrain DLC_MOORLAND
> {
> base_terrain GRASS2
> number_of_clumps 94
> land_percent 4
> terrain_mask 1
> }
>
> create_terrain GRASS
> {
> base_terrain GRASS2
> number_of_clumps 94
> land_percent 4
> terrain_mask 1
> }
>
> create_terrain DIRT3
> {
> base_terrain DIRT2
> number_of_clumps 1000
> land_percent 100
> spacing_to_other_terrain_types 2
> }
>
> create_terrain GRASS3
> {
> base_terrain DIRT2
> number_of_clumps 100
> land_percent 100
> terrain_mask 1
> }
>
> create_terrain GRASS3
> {
> base_terrain DIRT2
> number_of_clumps 100
> land_percent 100
> terrain_mask 1
> }
>
> create_terrain DIRT3
> {
> base_terrain DIRT2
> number_of_clumps 100
> land_percent 100
> terrain_mask 2
> }
>
> create_terrain GRASS3
> {
> base_terrain ROAD2
> number_of_clumps 100
> land_percent 100
> terrain_mask 1
> }
>
> create_terrain GRASS3
> {
> base_terrain ROAD2
> number_of_clumps 100
> land_percent 100
> terrain_mask 1
> }
>
> #define WMASK_NOSEASONS
> #include_drs F_WaterMasking.inc
>
> <OBJECTS_GENERATION>
>
> #const STORK 1028
>
> create_object STORK
> {
>   number_of_groups 999
>   number_of_objects 1
>   group_placement_radius 3
>   set_tight_grouping
>   set_loose_grouping
>   set_gaia_object_only
> min_distance_group_placement 35
>   max_distance_to_other_zones 20
> terrain_to_place_on BLACK
> }
> ```

**Vitruvius:** `set_tight_grouping` and `set_loose_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_tight_grouping`, which stands first; if you want the other, change the word.

Mended:

```rms
create_object STORK
{
  number_of_groups 999
  number_of_objects 1
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
min_distance_group_placement 35
  max_distance_to_other_zones 20
terrain_to_place_on BLACK
}
```

Nothing else here troubles me. Try it in the game. I take for granted that `DLC_MOORLAND` is defined in a part you did not send.

---

### 809

> **They ask:** Short answer: which line, and what should it be?
>
> ```rms
> <OBJECTS_GENERATION>
> if SY_CHAOS_PIT
>
> create_object FISHING_SHIP
> {
>   set_place_for_every_player
>   min_distance_to_players 7
>   Max_distance_to_players 9
> }
> endif
>
> if SY_LAND_NOMAD
>
> create_object VILLAGER
> {
>      set_place_for_every_player
>      min_distance_to_players 8
>      max_distance_to_players 70
> }
>
> if REGICIDE
> create_object KING
> {
>   set_place_for_every_player
>   min_distance_to_players       25
> }
>
> endif
> endif
>
> if SY_NOMAD
>
> create_object VILLAGER
> {
>   set_place_for_every_player
>   min_distance_group_placement  15
> }
>
> if REGICIDE
> create_object KING
> {
>   set_place_for_every_player
>   min_distance_to_players       25
> }
> endif
> endif
> ```

**Vitruvius:** Wrong:

```rms
Max_distance_to_players 9
```

Right:

```rms
max_distance_to_players 9
```

Commands are written in small letters only. `Max_distance_to_players` is not the same word as `max_distance_to_players`, so the game does not know it.

---

### 810

> **They ask:** The ground is not as I ordered it.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain GRASS2
> {
>   base_terrain                   DLC_DRYGRASS
>   land_percent                   6
>   number_of_clumps               1000
> spacing_to_other_terrain_types 3
> terrain_mask 1
> }
>
> create_terrain DIRT
> {
>   base_terrain                   DLC_DRYGRASS
>   land_percent                   6
>   number_of_clumps               1000
> spacing_to_other_terrain_types 2
> terrain_mask 1
> }
>
> create_terrain SNOW
> {
>   base_terrain                   DIRT2
>   land_percent                   2
>   number_of_clumps               20
> }
>
> create_terrain GRASS3
> {
>   base_terrain                   DIRT2
>   land_percent                   100
>   number_of_clumps               1000
> }
>
> create_terrain DLC_DRYGRASS
> {
>   base_terrain                   ROAD
>   land_percent                   100
>   number_of_clumps               1000
> }
>
> create_terrain GRASS3
> {
>   base_terrain                   LEAVES
>   land_percent                   100
>   number_of_clumps               1000
> }
>
> create_terrain DLC_FORSTDEAD
> {
>   base_terrain                   SNOW
>   land_percent                   1
>   number_of_clumps               60
> spacing_to_other_terrain_types 1
> set_avoid_player_start_areas
> }
> ```

**Vitruvius:** There is no `DLC_FORSTDEAD`. The name is `DLC_FORESTDEAD`. The game does not complain of a name it does not know, so you only see it on the map.

Here it is as it should be:

```rms
create_terrain DLC_FORESTDEAD
{
  base_terrain                   SNOW
  land_percent                   1
  number_of_clumps               60
spacing_to_other_terrain_types 1
set_avoid_player_start_areas
}
```

I found nothing else wrong in what you sent.

---

### 811

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain LAYER_B
> {
>   base_terrain                   LAYER_C
>   land_percent                   100
>   number_of_clumps               1000
> }
>
> create_terrain LAYER_B
> {
>   base_terrain                   LAYER_C
>   land_percent                   100
>   number_of_clumps               1000
> }
>
> create_terrain LAYER_C
> {
>   base_terrain                   LEAVES
>   land_percent                   100
>   number_of_clumps               1000
> }
>
> create_terrain LAYER_C
> {
>   base_terrain                   LEAVES
>   land_percent                   100
>   number_of_clumps               1000
>
> create_terrain LAYER_C
> {
>   base_terrain                   LEAVES
>   land_percent                   100
>   number_of_clumps
> }
>
> create_terrain LAYER_C
> {
>   base_terrain                   LEAVES
>   land_percent                   100
>   number_of_clumps               1000
> }
>
> if PH_AFRICAN
>
> create_terrain DLC_CRACKED
> {
>   base_terrain                   LAYER_A
>   land_percent                   4
>   number_of_clumps               20
> spacing_to_other_terrain_types 0
> }
>
> else if PH_AUTUMN
>
> create_terrain DLC_BOGLAND
> {
>   base_terrain                   LAYER_A
>   land_percent                   4
>   number_of_clumps               20
> spacing_to_other_terrain_types 0
> }
>
> else
>
> create_terrain MELCINA
> {
>   base_terrain                   LAYER_A
>   land_percent                   4
>   number_of_clumps               20
> spacing_to_other_terrain_types 0
> }
>
> endif
>
> create_terrain WOODIES
> {
>   base_terrain                   LAYER_C
>   land_percent                   2
>   number_of_tiles 900
>   number_of_clumps               40
> spacing_to_other_terrain_types 2
> set_avoid_player_start_areas
> }
>
> create_terrain LAYER_A
> {
>   base_terrain                   LAYER_B
>   land_percent                   100
>   number_of_clumps               1000
> }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** A `}` has been lost at the end of `create_terrain LAYER_C`. Every `{` needs its partner, and here the next command begins while the block is still open.

```rms
create_terrain LAYER_C
{
  base_terrain                   LEAVES
  land_percent                   100
  number_of_clumps               1000
}
```

**2.** The value after `number_of_clumps` is missing. A word that waits for a number may not stand alone. The number itself is lost, so 1000 is my choice and not my knowledge.

```rms
create_terrain LAYER_C
{
  base_terrain                   LEAVES
  land_percent                   100
  number_of_clumps               1000
}
```

**3.** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

```rms
if PH_AFRICAN

create_terrain DLC_CRACKED
{
  base_terrain                   LAYER_A
  land_percent                   4
  number_of_clumps               20
spacing_to_other_terrain_types 0
}

elseif PH_AUTUMN

create_terrain DLC_BOGLAND
{
  base_terrain                   LAYER_A
  land_percent                   4
  number_of_clumps               20
spacing_to_other_terrain_types 0
}

else

create_terrain MELCINA
{
  base_terrain                   LAYER_A
  land_percent                   4
  number_of_clumps               20
spacing_to_other_terrain_types 0
}

endif
```

**4.** You give the size of `create_terrain WOODIES` twice, once in percent and once in tiles. Only one of them may stand there.

```rms
create_terrain WOODIES
{
  base_terrain                   LAYER_C
  land_percent                   2
  number_of_clumps               40
spacing_to_other_terrain_types 2
set_avoid_player_start_areas
}
```

Everything else may stay as it is. Generate the map and see. I take for granted that `DLC_BOGLAND` is defined in a part you did not send.

---

### 812

> **They ask:** Debug this piece of a random map script.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain COASTAL_TERRAIN
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 2
>     number_of_clumps 128
>     terrain_mask 2
>     beach_terrain BEACH_TERRAIN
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
>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     spacing_to_other_terrain_types 2
>     beach_terrain BEACH_TERRAIN
>   }
>
>   create_terrain COASTAL_TERRAIN
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 1
>     number_of_clumps 64
>     terrain_mask 2
>     beach_terrain BEACH_TERRAIN
>   }
>
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups beach_terrain BEACH_TERRAIN }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups beach_terrain BEACH_TERRAIN }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups beach_terrain BEACH_TERRAIN }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_gorups beach_terrain BEACH_TERRAIN }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups beach_terrain BEACH_TERRAIN }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups beach_terrain BEACH_TERRAIN }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups beach_terrain BEACH_TERRAIN }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups beach_terrain BEACH_TERRAIN }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups beach_terrain BEACH_TERRAIN }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups beach_terrain BEACH_TERRAIN }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups beach_terrain BEACH_TERRAIN }
> ```

**Vitruvius:** In `create_terrain BASE_TERRAIN` the word `set_scale_by_gorups` is misspelt. It should be `set_scale_by_groups`. There is no error message for this, so the line simply does nothing.

The piece mended:

```rms
create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups beach_terrain BEACH_TERRAIN }
```

I found nothing else wrong in what you sent. I take for granted that `COASTAL_TERRAIN`, `BASE_TERRAIN`, `BEACH_TERRAIN` are defined in a part you did not send.

---

### 813

> **They ask:** I think there is a mistake in this part. Where?
>
> ```rms
> /* ****************************************************** */
> <PLAYER_SETUP>
>   random_placement
>   ai_info_map_type FORTRESS 0 0 0
>
> #include_drs thebr_setup.inc
>
> /* ****************************************************** */
> <LAND_GENERATION>
>
> base_terrain LAYER_A
>
> /*
> if PH_SPRING
> base_terrain DIRT2
> elseif PH_ALPINE
> base_terrain DIRT2
> elseif PH_TROPHICALEAST
> base_terrain DIRT2
> elseif PH_ASIAN
> base_terrain DIRT2
> elseif PH_FROZEN
> base_terrain DIRT_SNOW
> else
> base_terrain LAYER_C
> endif
> */
>
> create_land
> {
>   terrain_type LAYER_A
>   land_percent 85
>   border_fuzziness 10
> clumping_factor 15
> }
>
> create_player_lands
> {
>   terrain_type                     LAYER_B
>   land_percent                     0
>   base_size                        23
>   circle_radius        40 0
>   border_fuzziness                 10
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
>   create_terrain WOODIES
> {
>   base_terrain                   LAYER_A
>   spacing_to_other_terrain_types 1
>   land_percent                   7
>   number_of_clumps               10
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
>    create_terrain WOODIES_B
> {
>   base_terrain                   LAYER_B
>   spacing_to_other_terrain_types 0
>   land_percent                   3
> if TINY_MAP
>   number_of_clumps               12
> elseif SMALL_MAP
>   number_of_clumps               18
> elseif MEDIUM_MAP
>   number_of_clumps               24
> elseif LARGE_MAP
>   number_of_clumps               36
> else
>   number_of_clumps               48
> endif
>   set_avoid_player_start_areas
> }
> ```

**Vitruvius:** I find no fault in it: every one of the 4 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. So I change nothing. I will not invent a fault to please you.

---

### 814

> **They ask:** Why has my `spacing_to_other_terrain_types` no effect?
>
> ```rms
> <TERRAIN_GENERATION>
>
> create_terrain LAYER_A
> {
>   base_terrain                   GRASS
>   land_percent                   100
>   number_of_clumps               1000
> set_avoid_player_start_areas
> }
>
> create_terrain LAYER_B
> {
>   base_terrain                   LAYER_A
>   land_percent                   16
>   number_of_clumps               20
> }
> spacing_to_other_terrain_types 2
>
> create_terrain LAYER_C
> {
>   base_terrain                   LAYER_A
>   land_percent                   16
>   number_of_clumps               20
> spacing_to_other_terrain_types 2
> }
>
> create_terrain ROAD
> {
>   base_terrain                   GRASS2
>   land_percent                   16
>   number_of_clumps               20
> spacing_to_other_terrain_types 2
> }
>
> create_terrain ROAD2
> {
>   base_terrain                   GRASS2
>   land_percent                   16
>   number_of_clumps               20
> spacing_to_other_terrain_types 2
> }
> ```

**Vitruvius:** `spacing_to_other_terrain_types 2` stands below the `}` of `create_terrain LAYER_B`, outside every block, and there it means nothing. It belongs inside.

So it should stand:

```rms
create_terrain LAYER_B
{
  base_terrain                   LAYER_A
  land_percent                   16
  number_of_clumps               20
spacing_to_other_terrain_types 2
}
```

I have read it, not played it: generate it once and look.

---

### 815

> **They ask:** Just show me the faulty line and its cure.
>
> ```rms
> <LAND_GENERATION>
> base_terrain  LEAVES
>
> create_player_lands
> {
>   terrain_type        LEAVES
>   land_percent        250
>   zone          1
>   base_size        8
> }
>
> <TERRAIN_GENERATION>
>
> create_terrain WATER
> {
>   base_terrain LEAVES
>   number_of_clumps 5
>   land_percent 3
>   height_limits 0 0
>   set_flat_terrain_only
>   set_avoid_player_start_areas
>   set_scale_by_groups
>   spacing_to_other_terrain_types 1
>
> }
>
> create_terrain        GRASS3
> {
>   base_terrain        LEAVES
>   number_of_clumps      35
>   land_percent        8
>   clumping_factor      6
> }
>
> create_terrain        DIRT2
> {
>   base_terrain        LEAVES
>   number_of_clumps      35
>   land_percent        3
> }
>
> create_terrain        PINE_FOREST
> {
>   base_terrain        LEAVES
>   number_of_clumps      40
>   land_percent        5
>   set_avoid_player_start_areas
>   set_scale_by_groups
>
> }
> ```

**Vitruvius:** Wrong:

```rms
land_percent        250
```

Right:

```rms
land_percent        25
```

A percentage cannot pass 100, and here it does. I took the zeros away, which leaves 25. If you meant another share, write that.

---

### 816

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <PLAYER_SETUP>
>   random_placement #define STARDOM
>
> /* ****************************************************** */
>
> <LAND_GENERATION>
> base_terrain WATER
>
> create_player_lands
> {
>   land_id 9
>   terrain_type GRASS2
>   land_percent 18
>   base_size 16
>   border_fuzziness 15
>   clumping_factor 15
>   other_zone_avoidance_distance 20
> }
>
> create_land
> {
>   terrain_type WATER
>   land_percent 100
>   other_zone_avoidance_distance 2
> bottom_border 48
> top_border 48
> left_border 48
> right_border 48
> }
>
> create_land
> {
>   terrain_type LEAVES
>   land_percent 100
>   other_zone_avoidance_distance 5
> }
>
> /* ****************************************************** */
> <TERRAIN_GENERATION>
> create_terrain FOREST
> {
>   base_terrain GRASS2
>   land_percent 4
>   number_of_clumps 6
>   clumping_factor 25
>   spacing_to_other_terrain_types 3
>   set_avoid_player_start_areas
>   set_scale_by_groups
>
> create_terrain PINE_FOREST
> {
>   base_terrain LEAVS
>   land_percent 11
>   number_of_clumps 8
>   clumping_factor 25
>   spacing_to_other_terrain_types 3
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** You gave the lands of the players a `land_id`. That cuts the tie between land and player, and `set_place_for_every_player` finds nobody. Take the line out.

```rms
create_player_lands
{
  terrain_type GRASS2
  land_percent 18
  base_size 16
  border_fuzziness 15
  clumping_factor 15
  other_zone_avoidance_distance 20
}
```

**2.** The block of `create_terrain FOREST` is opened and never closed: its `}` is missing. What follows is then read as if it still belonged to that block.

```rms
create_terrain FOREST
{
  base_terrain GRASS2
  land_percent 4
  number_of_clumps 6
  clumping_factor 25
  spacing_to_other_terrain_types 3
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

**3.** There is no `LEAVS`. The name is `LEAVES`. The game does not complain of a name it does not know, so you only see it on the map.

```rms
create_terrain PINE_FOREST
{
  base_terrain LEAVES
  land_percent 11
  number_of_clumps 8
  clumping_factor 25
  spacing_to_other_terrain_types 3
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

Nothing else here troubles me. Try it in the game.

---

### 817

> **They ask:** Please find the mistake.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object MAP_REVEALER
> {
>   number_of_objects 1
>   number_of_groups 1
>   set_gaia_object_only
>   actor_area_to_place_in 30
>   actor_area 33
>   actor_area_radius 3
> }
>
> create_object DLC_STELAE_C
> {
>   number_of_objects 1
>   number_of_groups 1
>   set_gaia_object_only
>   actor_area_to_place_in 30
>   actor_area 31
>   actor_area_radius 14
>   min_distance_group_placement 1
> }
>
> create_object MAP_REVEALER
> {
>   number_of_objects 1
>   number_of_groups 1
>   set_gaia_object_only
>   actor_area_to_place_in 32
>   avoid_actor_area 33
>   actor_area 34
>   actor_area_radius 0
> }
>
> create_object MAP_REVEALER
> {
>   number_of_objects 1
>   number_of_groups 1
>   set_gaia_object_only
>   actor_area_to_place_in 34
>   actor_area 37
> if STRANGEROOM
>   if MAPSIZE_TINY
>   actor_area_radius 5
>   elseif MAPSIZE_SMALL
>   actor_area_radius 5
>   else
>   actor_area_radius 4
>   endif
> else
>   actor_area_radius 2
> endif
> }
>
> create_object MAP_REVEALER
> {
>   number_of_objects 1
>   number_of_groups 1
>   set_gaia_object_only
>   actor_area_to_place_in 34
>   actor_area 35
>   actor_area_radius 3
> }
>
> create_object STRANGETRADE
> {
>   number_of_objects rnd(1, 3)
>   number_of_groups 1
>   set_gaia_object_only
>   actor_area_to_place_in 37
>   min_distance_group_placement 4
>   avoid_actor_area 2018
> }
> ```

**Vitruvius:** The game splits the script at every space, so `rnd(1, 3)` falls in two. Write it in one piece: `rnd(1,3)`.

Put this in its place:

```rms
create_object STRANGETRADE
{
  number_of_objects rnd(1,3)
  number_of_groups 1
  set_gaia_object_only
  actor_area_to_place_in 37
  min_distance_group_placement 4
  avoid_actor_area 2018
}
```

Everything else may stay as it is. Generate the map and see. I take for granted that `STRANGETRADE` is defined in a part you did not send.

---

### 818

> **They ask:** I pasted something and now the script is not read properly.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain LAYER_A
> {
> base_terrain LAYER_B
> number_of_clumps 6
> spacing_to_other_terrain_types 0
> land_percent 6
> set_scale_by_groups
> terrain_mask 1
> }
>
> create_terrain LAYER_B
> {
> base_terrain LAYER_A
> number_of_clumps 6
> spacing_to_other_terrain_types 0
> land_percent 4
> set_scale_by_groups
> terrain_mask 1
> }
> }
>
> create_terrain LAYER_E
> {
> base_terrain LAYER_B
> number_of_clumps 6
> spacing_to_other_terrain_types 1
> land_percent 1
> set_scale_by_groups
> terrain_mask 1
> }
>
> create_terrain LAYER_F
> {
> base_terrain LAYER_B
> number_of_clumps 6
> spacing_to_other_terrain_types 1
> land_percent 1
> set_scale_by_groups
> terrain_mask 1
> }
>
> create_terrain LAYER_B
> {
> base_terrain WATER
> number_of_clumps 1
> spacing_to_other_terrain_types 10
> set_avoid_player_start_areas 27
> clumping_factor 25
> land_percent 1
> set_scale_by_groups
> }
> ```

**Vitruvius:** There is one `}` too many: the block of `create_terrain LAYER_B` is already closed when it comes.

Mended:

```rms
create_terrain LAYER_B
{
base_terrain LAYER_A
number_of_clumps 6
spacing_to_other_terrain_types 0
land_percent 4
set_scale_by_groups
terrain_mask 1
}
```

Everything else may stay as it is. Generate the map and see.

---

### 819

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object BOAR
> {
> number_of_objects 1
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 15
> max_distance_to_players 19
> max_distance_to_other_zones 5
> }
>
> create_object BOAR
> {
> number_of_objects 1
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 16
> max_distance_to_players 20
> max_distance_to_other_zones 5
> }
>
> create_object BOAR
> {
> number_of_objects 1
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 16
> max_distance_to_players 20
> max_distance_to_other_zones 5
> }
>
> create_object GOLD
> {
> number_of_objects 7
> group_placement_radius 3
> set_tight_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 12
> max_distance_to_players 15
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
> min_distance_to_players 22
> max_distance_to_players 17
> min_distance_group_placement 9
> max_distance_to_other_zones 6
> }
>
> create_object GOLD
> {
> number_of_objects 4
> group_placement_radius 3
> set_tight_grouping
> set_place_for_every_player
> min_distance_to_players 24
> max_distance_to_players 28
> min_distance_group_placement 9
> max_distance_to_other_zones 6
> }
>
> create_object STONE
> {
> number_of_objects 5
> group_placement_radius 3
> set_tight grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 14
> max_distance_to_players 18
> min_distance_group_placement 9
> max_distance_to_other_zones 6
> }
>
> create_object STONE
> {
> number_of_objects 4
> group_placement_radius 3
> set_tight_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 20
> max_distance_to_players 25
> min_distance_group_placement 9
> max_distance_to_other_zones 6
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
> temp_min_distance_group_placement 20
> min_distance_group_placement 10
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
> min_distance_group_placement 10
> }
>
> create_object WOLF
> {
> number_of_objects 2
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 32
> max_distance_to_players 45
> temp_min_distance_group_placement 10
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `GOLD` must lie at least 22 tiles from the players and at most 17. No tile does both, so none is placed. The two numbers have changed places.

```rms
create_object GOLD
{
number_of_objects 4
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 17
max_distance_to_players 22
min_distance_group_placement 9
max_distance_to_other_zones 6
}
```

**2.** For things that belong to nobody, such as GOLD, `set_place_for_every_player` works only together with `set_gaia_object_only`. That line is gone.

```rms
create_object GOLD
{
number_of_objects 4
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 24
max_distance_to_players 28
min_distance_group_placement 9
max_distance_to_other_zones 6
}
```

**3.** `set_tight grouping` must be one word: `set_tight_grouping`. Cut in two, it is no command, and the setting is lost.

```rms
create_object STONE
{
number_of_objects 5
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 14
max_distance_to_players 18
min_distance_group_placement 9
max_distance_to_other_zones 6
}
```

I have read it, not played it: generate it once and look.

---

### 820

> **They ask:** check this please
>
> ```rms
> <OBJECTS_GENERATION>
> create_object STONE
> {
> number_of_objects 5
> group_placement_radius 3
> set_tight_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 13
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
> min_distance_to_players 20
> max_distance_to_players 27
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
>   set_loose_grouping
> set_gaia_object_only
> min_distance_to_players 45
> set_scaling_to_map_size
> temp_min_distance_group_placement 25
> min_distance_group_placement 12
> }
> ```

**Vitruvius:** `set_tight_grouping` and `set_loose_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_tight_grouping`, which stands first; if you want the other, change the word.

The piece mended:

```rms
create_object GOLD
{
number_of_objects 3
number_of_groups 2
group_placement_radius 2
set_tight_grouping
set_gaia_object_only
min_distance_to_players 45
set_scaling_to_map_size
temp_min_distance_group_placement 25
min_distance_group_placement 12
}
```

Nothing else here troubles me. Try it in the game.

---

### 821

> **They ask:** My random part has swallowed what comes after it.
>
> ```rms
> <OBJECTS_GENERATION>
> if TROPICAL_MAP
> create_object JAGUAR
> {
>   number_of_groups          4
>   set_loose_grouping
>   start_random
>   percent_chance 75
>   number_of_objects 1
>   percent_chance 25
>   number_of_objects 2
>   end_random
>   set_scaling_to_map_size
>   set_gaia_object_only
>   min_distance_group_placement 12
>   min_distance_to_players    40
>   max_distance_to_players    120
> }
> else
> create_object WOLF
> {
>   number_of_groups          4
>   set_loose_grouping
>   start_random
>   percent_chance 75
>   number_of_objects 1
>   percent_chance 25
>   number_of_objects 2
>   set_scaling_to_map_size
>   set_gaia_object_only
>   min_distance_group_placement 12
>   min_distance_to_players    40
>   max_distance_to_players    120
> }
> endif
>
> if TROPICAL_MAP
> create_object TURKEY
> {
>    number_of_objects 4
>    number_of_groups   4
>    set_loose_grouping
>    set_gaia_object_only
>    set_place_for_every_player
>    min_distance_to_players    19
>    }
> else
> create_object SHEEP
> {
>    number_of_objects 4
>    number_of_groups   4
>    set_loose_grouping
>    set_gaia_object_only
>    set_place_for_every_player
>    min_distance_to_players    19
>    }
> endif
>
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
> create_object SKELETON
> {
>   number_of_objects               20
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players          8
>   place_on_specific_land_id        4
> }
>
> create_object FISH
> {
>   number_of_objects                   25
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones         4
> }
> ```

**Vitruvius:** `start_random` is opened and never closed: `end_random` is missing. Without it the lots do not end where you meant.

Mended:

```rms
create_object WOLF
{
  number_of_groups          4
  set_loose_grouping
  start_random
  percent_chance 75
  number_of_objects 1
  percent_chance 25
  number_of_objects 2
  end_random
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 12
  min_distance_to_players    40
  max_distance_to_players    120
}
```

I found nothing else wrong in what you sent.

---

### 822

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> > *[Map of 3,246 characters, whole in the lesson itself.]*

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** `//` begins no remark in a map script, though it does in many languages. The game reads these words as commands. Remarks stand between `/*` and `*/`.

```rms
/* the lakes */
```

**2.** Before `*/` a space is missing. The mark must stand alone, or the remark never ends.

```rms
/* the islands */
```

**3.** `start random` must be one word: `start_random`. Cut in two, no lot begins here.

```rms
start_random
percent_chance 50
create_land { assign_to AT_PLAYER 1 0 1 land_percent 100 base_size 0 land_position 88 12 terrain_type SHALLOW left_border 75 bottom_border 75 right_border -15 top_border -15 }
create_land { assign_to AT_PLAYER 2 0 1 land_percent 100 base_size 0 land_position 12 88 terrain_type SHALLOW left_border -15 bottom_border -15 right_border 75 top_border 75 }
percent_chance 50
create_land { assign_to AT_PLAYER 2 0 1 land_percent 100 base_size 0 land_position 88 12 terrain_type SHALLOW left_border 75 bottom_border 75 right_border -15 top_border -15 }
create_land { assign_to AT_PLAYER 1 0 1 land_percent 100 base_size 0 land_position 12 88 terrain_type SHALLOW left_border -15 bottom_border -15 right_border 75 top_border 75 }
end_random
```

**4.** The `endif` that belongs to `if 4_PLAYER_GAME` is gone. Each `if` needs one, however many `elseif` stand between.

```rms
if 4_PLAYER_GAME
create_terrain DLC_MANGROVESHALLOW {
  base_terrain SHALLOW
  land_percent 100
  number_of_clumps 400
  set_scale_by_groups
  spacing_to_other_terrain_types 2
}
create_terrain DLC_MANGROVEFOREST {
  base_terrain DLC_MANGROVESHALLOW
  land_percent 1
  number_of_clumps 4
  set_scale_by_groups
  set_avoid_player_start_areas
  spacing_to_other_terrain_types 0
}
elseif SINGLE_EYE
else
create_terrain DLC_MANGROVESHALLOW {
  base_terrain SHALLOW
  land_percent 100
  number_of_clumps 400
  set_scale_by_groups
  spacing_to_other_terrain_types 2
}
create_terrain DLC_MANGROVEFOREST {
  base_terrain DLC_MANGROVESHALLOW
  land_percent 1
  number_of_clumps 4
  set_scale_by_groups
  set_avoid_player_start_areas
  spacing_to_other_terrain_types 0
}
endif
```

Nothing else here troubles me. Try it in the game. I take for granted that `MUD` is defined in a part you did not send.

---

### 823

> **They ask:** Did I define this rightly?
>
> ```rms
> <LAND_GENERATION>
>   #const RIVER_WIDTH = 10
>
>   create_land
>   {
>     terrain_type ISLAND_TERRAIN
>
>     if SMALL_ISLAND
>       number_of_tiles 124
>       base_size 4
>     elseif MEDIUM_ISLAND
>       number_of_tiles 248
>       base_size 6
>     elseif LARGE_ISLAND
>       number_of_tiles 480
>       base_size 8
>     elseif HUGE_ISLAND
>       number_of_tiles 760
>       base_size 10
>     endif
>
>     set_circular_base
>     clumping_factor 15
>     top_border BORDER_CONSTRAINT
>     left_border BORDER_CONSTRAINT
>     right_border BORDER_CONSTRAINT
>     bottom_border BORDER_CONSTRAINT
>     other_zone_avoidance_distance RIVER_WIDTH
>     zone 50
>     land_position 50 50
>     land_id 500
>   }
>
>   create_land
>   {
>     terrain_type ISLAND_TERRAIN
>
>     if SMALL_ISLAND
>       number_of_tiles 124
>       base_size 4
>     elseif MEDIUM_ISLAND
>       number_of_tiles 248
>       base_size 6
>     elseif LARGE_ISLAND
>       number_of_tiles 480
>       base_size 8
>     elseif HUGE_ISLAND
>       number_of_tiles 760
>       base_size 10
>     endif
>
>     clumping_factor 15
>     top_border BORDER_CONSTRAINT
>     left_border BORDER_CONSTRAINT
>     right_border BORDER_CONSTRAINT
>     bottom_border BORDER_CONSTRAINT
>     other_zone_avoidance_distance RIVER_WIDTH
>     zone 51
>     land_id 500
>   }
> ```

**Vitruvius:** `#const` takes no `=`. Only spaces stand between the name and its number.

So it should stand:

```rms
#const RIVER_WIDTH 10
```

I found nothing else wrong in what you sent. I take for granted that `ISLAND_TERRAIN`, `BORDER_CONSTRAINT` are defined in a part you did not send.

---

### 824

> **They ask:** Check the braces and the spelling for me.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object FIRE_TOWER
> {
>   number_of_objects 1
>   number_of_groups 3
>   set_gaia_object_only
>   actor_area_to_place_in 943
>   temp_min_distance_group_placement 6
> }
>
> create_object MRLEGGO
> {
>   number_of_objects 6
>   number_of_groups 4
>   set_gaia_object_only
>   actor_area_to_place_in 943
>   temp_min_distance_group_placement 6
>   set_gaia_unconvertible
> }
>
> create_object MRCENTUR
> {
>   number_of_objects 2
>   number_of_groups 3
>   set_gaia_object_only
>   actor_area_to_place_in 943
>   temp_min_distance_group_placement 6
>   set_gaia_unconvertible
> }
>
> create_object HEAVY_SCORPION
> {
>   number_of_objects 1
>   number_of_groups 1
>   set_gaia_object_only
>   actor_area_to_place_in 943
>   temp_min_distance_group_placement 6
>   set_gaia_unconvertible
> }
>
> create_object CASTLE /* originally FLAG_B */
> {
>   number_of_objects 1
>   set_gaia_object_only
>   terrain_to_place_on ROAD
> /*
>   actor_area_to_place_in 10
>   avoid_actor_area 11
> */
>   actor_area 950
>   actor_area_radius 2
>   min_distance_group_placement 1
>   avoid_actor_area 901
>   avoid_actor_area 911
>   avoid_actor_area 921
>   avoid_actor_area 931
>   avoid_actor_area 941
> }
> ```

**Vitruvius:** I find no fault in it: every one of the 5 blocks is closed, and every command is spelled rightly and stands where it belongs. I take for granted that `MRLEGGO`, `MRCENTUR` are defined in a part you did not send. Leave it as it is. If something looks odd in the game, tell me what you see and show me the rest.

---

### 825

> **They ask:** This is out of a real map, and I spoiled it. Find out how.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain SPAWN_BLEND_B
>   {
>   number_of_objects 5
>     base_terrain SPAWN_TERRAIN
>     number_of_tiles (32 * PLAYER_COUNT)
>     number_of_clumps (12 * PLAYER_COUNT)
>     spacing_to_other_terrain_types 2
>     height_limits 2 3
>     terrain_mask 2
>   }
>
>   create_terrain SPAWN_BLEND_C
>   {
>     base_terrain SPAWN_TERRAIN
>     number_of_tiles (224 * PLAYER_COUNT)
>     number_of_clumps (16 * PLAYER_COUNT)
>     height_limits 2 3
>     terrain_mask 1
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 4
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN_B
>   {
>     base_terrain PLACEHOLDER_TERRAIN_A
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     set_avoid_player_start_areas 26
>   }
>
>   create_terrain SPAWN_FOREST
>   {
>     base_terrain PLACEHOLDER_TERRAIN_A
>     number_of_tiles (300 * PLAYER_COUNT)
>     number_of_clumps (24 * PLAYER_COUNT)
>   }
>
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_B land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_B land_percent 100 number_of_clumps 512 set_scale_by_groups }
> ```

**Vitruvius:** `number_of_objects 5` has no meaning inside `create_terrain`. It belongs in `create_object`. Here the game passes over it, so I took it out.

Put this in its place:

```rms
create_terrain SPAWN_BLEND_B
{
  base_terrain SPAWN_TERRAIN
  number_of_tiles (32 * PLAYER_COUNT)
  number_of_clumps (12 * PLAYER_COUNT)
  spacing_to_other_terrain_types 2
  height_limits 2 3
  terrain_mask 2
}
```

I have read it, not played it: generate it once and look. I take for granted that `SPAWN_BLEND_B`, `SPAWN_TERRAIN`, `SPAWN_BLEND_C`, `BASE_TERRAIN`, `SPAWN_FOREST` are defined in a part you did not send.

---

### 826

> **They ask:** Is a comment able to break a map?
>
> ```rms
> <LAND_GENERATION>
> create_land /* middle*/
> {
>   terrain_type ICE
>   land_percent 100
>   top_border 37
>   bottom_border 37
>   left_border 37
>   right_border 37
>   clumping_factor 15
>   if TINY_MAP
>     other_zone_avoidance_distance 10
>   elseif SMALL_MAP
>     other_zone_avoidance_distance 11
>   elseif MEDIUM_MAP
>     other_zone_avoidance_distance 12
>   elseif LARGE_MAP
>     other_zone_avoidance_distance 13
>   elseif HUGE_MAP
>     other_zone_avoidance_distance 14
>   elseif GIGANTIC_MAP
>     other_zone_avoidance_distance 15
>   endif
> }
>
> <ELEVATION_GENERATION>
> if TINY_MAP
>   create_elevation 5
> elseif SMALL_MAP
>   create_elevation 5
> elseif MEDIUM_MAP
>   create_elevation 6
> elseif LARGE_MAP
>   create_elevation 6
> elseif HUGE_MAP
>   create_elevation 7
> elseif GIGANTIC_MAP
>   create_elevation 7
> endif
> {
>   number_of_tiles 10000
>   number_of_clumps 1000
>   base_terrain ICE
>   set_scale_by_groups
> }
> ```

**Vitruvius:** Before `*/` a space is missing. The mark must stand alone, or the remark never ends.

So it should stand:

```rms
/* middle */
```

Nothing else here troubles me. Try it in the game.

---

### 827

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <OBJECTS_GENERATION>
> /* scattered wolves
> create_object DLC_SNOWLEOPARD {
>   number_of_groups 9999
>   set_loose_grouping
>   start_random
>     percent_chance 65  number_of_objects 1
>     percent_chance 25  number_of_objects 2
>   end_random
>   set_gaia_object_only
>   min_distance_group_placement 1
>   temp_min_distance_group_placement 60
>   avoid_forest_zone 2
>   min_distance_to_players 40
>   set_circular_placement
> }
>
> /* scattered stragglers */
> create_object DLC_DEADTREE {
>   number_of_objects 20
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 8
>   set_circular_placement
>   min_distance_group_placement 1
>   temp_min_distance_group_placement 12
>   avoid_forest_zone 1
> }
>
> /* fish */
> create_object SHORE_FISH {
>   number_of_objects 9999
>   min_distance_group_placement 3
>   temp_min_distance_group_placement 7
> }
>
> create_object SALMON {
>   number_of_objects 9999
>   temp_min_distance_group_placement 8
>   max_distance_to_other_zones 3
> }
>
> /* birds */
> create_object DLC_VULTURE {
>   number_of_objects 6
>   set_scaling_to_map_size
> }
> ´
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** This remark is never closed. To the game everything after `/*` is remark until its own `*/` comes, so the script after it is not read.

```rms
/* scattered wolves */
```

**2.** The chances add up to only 90. In the rest of the games none of them is drawn. Together they should make 100, so I raised the first of them.

```rms
create_object DLC_SNOWLEOPARD {
  number_of_groups 9999
  set_loose_grouping
  start_random
    percent_chance 75  number_of_objects 1
    percent_chance 25  number_of_objects 2
  end_random
  set_gaia_object_only
  min_distance_group_placement 1
  temp_min_distance_group_placement 60
  avoid_forest_zone 2
  min_distance_to_players 40
  set_circular_placement
}
```

Nothing else here troubles me. Try it in the game.

---

[Next page](wounds_v1_29.md)
