# Bug and cure: real maps, broken and mended, page 23 of 35

### 654

> **They ask:** My random part has swallowed what comes after it.
>
> ```rms
> <OBJECTS_GENERATION>
>  /* extra scattered animals */
> if DEATH_MATCH
> elseif DEFEND_WONDER
> else
> create_object PREDATOR_TYPE
> {
>   number_of_groups 3
>   set_loose_grouping
>   start_random
>     percent_chance 75  number_of_objects 1
>     percent_chance 25  number_of_objects 2
>   set_scaling_to_map_size
>   set_gaia_object_only
>   min_distance_group_placement 1
>   temp_min_distance_group_placement 15
>   avoid_forest_zone 1
>   min_distance_to_players 40
>   set_circular_placement
> }
>
> create_object DEER_TYPE
> {
>   number_of_objects 4
>   group_variance 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 19
>   set_circular_placement
>   avoid_forest_zone 1
> }
>
> create_object DEER_TYPE
> {
>   number_of_groups 3
>   number_of_objects 4
>   group_variance 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 40
>   set_circular_placement
>   temp_min_distance_group_placement 15
>   avoid_forest_zone 1
> }
>
> create_object SHEEP_TYPE
> {
>   if DE_AVAILABLE else terrain_to_place_on LAND_A  endif
>   number_of_groups 3
>   number_of_objects 2
>   group_variance 0
>   set_loose_grouping
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 40
>   set_circular_placement
>   temp_min_distance_group_placement 15
>   avoid_forest_zone 1
> }
> endif
> ```

**Vitruvius:** `start_random` is opened and never closed: `end_random` is missing. Without it the lots do not end where you meant.

So it should stand:

```rms
create_object PREDATOR_TYPE
{
  number_of_groups 3
  set_loose_grouping
  start_random
    percent_chance 75  number_of_objects 1
    percent_chance 25  number_of_objects 2
  end_random
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 1
  temp_min_distance_group_placement 15
  avoid_forest_zone 1
  min_distance_to_players 40
  set_circular_placement
}
```

I have read it, not played it: generate it once and look. I take for granted that `PREDATOR_TYPE`, `DEER_TYPE`, `SHEEP_TYPE`, `LAND_A` are defined in a part you did not send.

---

### 655

> **They ask:** Only the wrong line and the right one, please.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object WOLF {
>   number_of_groups 8
>   set_loose_grouping
>   start random
>     percent_chance 75  number_of_objects 1
>     percent_chance 25  number_of_objects 2
>   end_random
>   set_scaling_to_map_size
>   set_gaia_object_only
>   min_distance_group_placement 2
>   temp_min_distance_group_placement 10
>   min_distance_to_players 40
>   set_circular_placement
> }
>
> create_object DLC_DEADTREE {
>   number_of_groups 40
>   number_of_objects 7
>   group_variance 2
>   set_loose_grouping
>   min_distance_group_placement 2
>   set_gaia_object_only
>   min_distance_to_players 12
>   set_circular_placement
>   terrain_to_place_on LEAVES
>   set_scaling_to_map_size
> }
>
> create_object DLC_DEADTREE {
>   number_of_groups 40
>   number_of_objects 7
>   group_variance 2
>   set_loose_grouping
>   min_distance_group_placement 2
>   set_gaia_object_only
>   min_distance_to_players 12
>   set_circular_placement
>   terrain_to_place_on LEAVES
>   set_scaling_to_map_size
> }
>
> create_object TREE_G {
>   number_of_groups 40
>   number_of_objects 7
>   group_variance 2
>   set_loose_grouping
>   min_distance_group_placement 2
>   set_gaia_object_only
>   min_distance_to_players 12
>   set_circular_placement
>   terrain_to_place_on LEAVES
>   set_scaling_to_map_size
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

### 656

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
> /* used to create the springs and streams*/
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
>   terrain__cost MED_WATER 5
>   terrain_size MED_WATER 9 0
>
>   replace_terrain DEEP_WATER DLC_WATER4
>   terrain_cost DEEP_WATER 5
>   terrain_size DEEP_WATER 10 0
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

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

**2.** `*/` sticks to the word before it, so the game does not see where the remark ends, and goes on treating the script as remark.

```rms
/* used to create the springs and streams */
```

**3.** In `create_connect_to_nonplayer_land` the word `terrain__cost` is misspelt. It should be `terrain_cost`. There is no error message for this, so the line simply does nothing.

```rms
create_connect_to_nonplayer_land {
  replace_terrain GRASS SHALLOW
  terrain_cost GRASS 5
  terrain_size GRASS 1 0

  replace_terrain DLC_RAINFOREST SHALLOW
  terrain_cost DLC_RAINFOREST 5
  terrain_size DLC_RAINFOREST 1 0

  replace_terrain GRAVEL_DESERT DLC_NEWSHALLOW
  terrain_cost GRAVEL_DESERT 5
  terrain_size GRAVEL_DESERT 2 0

  replace_terrain GRAVEL_DRY DLC_WATER5
  terrain_cost GRAVEL_DRY 5
  terrain_size GRAVEL_DRY 3 0

  replace_terrain GRAVEL_WET DLC_WATER5
  terrain_cost GRAVEL_WET 5
  terrain_size GRAVEL_WET 4 0

  replace_terrain BEACH_WET WATER
  terrain_cost BEACH_WET 5
  terrain_size BEACH_WET 5 0

  replace_terrain BEACH_DRY WATER
  terrain_cost BEACH_DRY 5
  terrain_size BEACH_DRY 6 0

  replace_terrain BEACH WATER
  terrain_cost BEACH 5
  terrain_size BEACH 6 0

  replace_terrain DLC_NEWSHALLOW WATER
  terrain_cost DLC_NEWSHALLOW 5
  terrain_size DLC_NEWSHALLOW 6 0

  replace_terrain DLC_WATER5 MED_WATER
  terrain_cost DLC_WATER5 5
  terrain_size DLC_WATER5 7 0

  replace_terrain WATER DEEP_WATER
  terrain_cost WATER 5
  terrain_size WATER 8 0

  replace_terrain MED_WATER DEEP_WATER
  terrain_cost MED_WATER 5
  terrain_size MED_WATER 9 0

  replace_terrain DEEP_WATER DLC_WATER4
  terrain_cost DEEP_WATER 5
  terrain_size DEEP_WATER 10 0
}
```

The rest is in order. I take for granted that `GRAVEL_DRY`, `GRAVEL_WET`, `BEACH_DRY` are defined in a part you did not send.

---

### 657

> **They ask:** Something in here is broken.
>
> > *[Map of 4,050 characters, whole in the lesson itself.]*

**Vitruvius:** In `create_land` stands `number_of_objects 3`, a word for `create_object`. `create_land` does not know it.

The piece mended:

```rms
create_land
{
  terrain_type ISLAND_TERRAIN

  if SMALL_ISLAND
      number_of_tiles 124
      base_size 4
  elseif MEDIUM_ISLAND
      number_of_tiles 248
      base_size 6
  elseif LARGE_ISLAND
      number_of_tiles 480
      base_size 8
  elseif HUGE_ISLAND
      number_of_tiles 760
      base_size 10
  endif

  clumping_factor 15
  top_border BORDER_CONSTRAINT
  left_border BORDER_CONSTRAINT
  right_border BORDER_CONSTRAINT
  bottom_border BORDER_CONSTRAINT
  other_zone_avoidance_distance RIVER_WIDTH
  zone 55
  land_id 500
}
```

I have read it, not played it: generate it once and look. I take for granted that `ISLAND_TERRAIN`, `BORDER_CONSTRAINT`, `RIVER_WIDTH` are defined in a part you did not send.

---

### 658

> **They ask:** I write comments the way I know from programming. Is that all right here?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object SIEGE_WORKSHOP
> {
>   number_of_objects 9999
>   set_gaia_object_only
>   actor_area_to_place_in 3524
>   avoid_actor_area 3523
>   temp_min_distance_group_placement 40
> }
>
> // island camps
>
> create_object CASTLE
> {
>   number_of_objects 999
>   set_gaia_object_only
>   terrain_to_place_on SUPERMUD
>   temp_min_distance_group_placement 12
>   actor_area 5001
>   actor_area_radius 6
> }
>
> create_object STRANGETRADE
> {
>   number_of_objects 999
>   set_gaia_object_only
>   terrain_to_place_on SUPERMUD
>   temp_min_distance_group_placement 12
>   actor_area_to_place_in 5001
> }
>
> create_object HARBOUR
> {
>   number_of_objects 1
>   number_of_groups 9999
>   set_gaia_object_only
>   temp_min_distance_group_placement 4
>   actor_area_to_place_in 5001
>   avoid_actor_area 3500
> }
>
> create_object CASTLE
> {
>   number_of_objects 999
>   set_gaia_object_only
>   terrain_to_place_on DLC_DESERTGRAVEL
>   temp_min_distance_group_placement 12
>   actor_area 5001
>   actor_area_radius 6
> }
>
> create_object DLC_ELITEBATTLEELEPHANT
> {
>   number_of_objects 9999
>   set_gaia_object_only
>   actor_area_to_place_in 5001
>   temp_min_distance_group_placement 3
>   avoid_forest_zone 2
>   set_gaia_unconvertible
> }
>
> create_object STRANGETRADE
> {
>   number_of_objects 999
>   set_gaia_object_only
>   terrain_to_place_on DLC_DRYGRASS
>   temp_min_distance_group_placement 12
> }
>
> create_object STABLE
> {
>   number_of_objects 9999
>   set_gaia_object_only
>   temp_min_distance_group_placement 12
>   min_distance_group_placement 2
>   actor_area 4180
>   actor_area_radius 4
>   terrain_to_place_on DLC_DRYGRASS
> }
>
> create_object ARCHERY_RANGE
> {
>   number_of_objects 9999
>   set_gaia_object_only
>   temp_min_distance_group_placement 12
>   min_distance_group_placement 2
>   actor_area 4181
>   actor_area_radius 4
>   avoid_actor_area 4180
>   terrain_to_place_on DLC_DRYGRASS
> }
>
> create_object BARRACKS
> {
>   number_of_objects 9999
>   set_gaia_object_only
>   temp_min_distance_group_placement 12
>   min_distance_group_placement 2
>   actor_area 4182
>   actor_area_radius 4
>   avoid_actor_area 4181
>   avoid_actor_area 4180
>   terrain_to_place_on DLC_DRYGRASS
> }
>
> create_object SIEGE_WORKSHOP
> {
>   number_of_objects 9999
>   set_gaia_object_only
>   temp_min_distance_group_placement 12
>   min_distance_group_placement 2
>   actor_area 4183
>   actor_area_radius 4
>   avoid_actor_area 4182
>   avoid_actor_area 4181
>   avoid_actor_area 4180
>   terrain_to_place_on DLC_DRYGRASS
> }
>
> create_object DLC_ELITEKARAMBIT
> {
>   number_of_objects 9999
>   set_gaia_object_only
>   temp_min_distance_group_placement 4
>   set_gaia_unconvertible
>   terrain_to_place_on DLC_DRYGRASS
> }
>
> create_object DLC_ELITEBATTLEELEPHANT
> {
>   number_of_objects 9999
>   set_gaia_object_only
>   temp_min_distance_group_placement 7
>   set_gaia_unconvertible
>   terrain_to_place_on DLC_DRYGRASS
> }
> ```

**Vitruvius:** `//` begins no remark in a map script, though it does in many languages. The game reads these words as commands. Remarks stand between `/*` and `*/`.

Mended:

```rms
/* island camps */
```

I found nothing else wrong in what you sent. I take for granted that `SUPERMUD`, `STRANGETRADE`, `HARBOUR` are defined in a part you did not send.

---

### 659

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <LAND_GENERATION>
> create_player_lands {
>   land_id 3
>   terrain_type GRASS
>   land_percent 20
>   base_size 13
>   other_zone_avoidance_distance 25
>   clumping_factor 100
>   border_fuzziness 100
> }
>
> <ELEVATION_GENERATION>
> create_elevation 3 {
>   clumping_factor 15
>   base_terrain LEAVES
>   number_of_tiles 200
>   number_of_clumps 50
>   set_scale_by_size
>   set_scale_by_groups
> }
>
> <TERRAIN_GENERATION>
> create_terrain MED_WATER {
>   base_terrain WATER
>   land_percent 99
>   number_of_clumps 999
>   spacing_to_other_terrain_types 3
> }
>
> create_terrain DEEP_WATER {
>   base_terrain MED_WATER
>   land_percent 99
>   number_of_clumps 999
>   spacing_to_other_terrain_types 4
> }
>
> create_terrain BAMBOO {
>   base_terrain GRASS
>   land_percent 3
>   number_of_clumps 6
>   set_scale_by_groups
>   clumping_factor 100
>   set_avoid_player_start_areas
>   spacing_to_other_terrain_types 1
> }
>
> create_terrain GRASS2 {
>   base_terrain GRASS
>   land_percent 99
>   number_of_tiles 400
>   number_of_clumps 999
>   spacing_to_other_terrain_types 2
> }
>
> create_terrain BAMBOO {
>   base_terrain LEAVES
>   land_percent 5
>   number_of_clumps 15
>   set_scale_by_groups
>   clumping_factor 100
>   spacing_to_other_terrain_types 2
> }
>
> create_terrain GRASS3 {
>   base_terrain LEAVES
>   land_percent 99
>   number_of_clumps 999
>   spacing_to_other_terrain_types 2
> }
>
> create_terrain GRASS {
>   base_terrain LEAVES
>   land_percent 99
>   number_of_clumps 999
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** You gave the lands of the players a `land_id`. That cuts the tie between land and player, and `set_place_for_every_player` finds nobody. Take the line out.

```rms
create_player_lands {
  terrain_type GRASS
  land_percent 20
  base_size 13
  other_zone_avoidance_distance 25
  clumping_factor 100
  border_fuzziness 100
}
```

**2.** `clumping_factor 15` has no meaning inside `create_elevation`. It belongs in `create_land` or `create_terrain`. Here the game passes over it, so I took it out.

```rms
create_elevation 3 {
  base_terrain LEAVES
  number_of_tiles 200
  number_of_clumps 50
  set_scale_by_size
  set_scale_by_groups
}
```

**3.** `land_percent` and `number_of_tiles` exclude each other, and `create_terrain GRASS2` has both. Keep one. I kept the percentage, for that grows with the size of the map.

```rms
create_terrain GRASS2 {
  base_terrain GRASS
  land_percent 99
  number_of_clumps 999
  spacing_to_other_terrain_types 2
}
```

Nothing else here troubles me. Try it in the game.

---

### 660

> **They ask:** Can you mend this?
>
> ```rms
> <OBJECTS_GENERATION>
> if BATTLE_ROYALE
> elseif INFINITE_RESOURCES
> else
>
> /* DISTANT GOLD AND STONE*/
>
> create_object GOLD
> {
>   number_of_groups 500
>   number_of_objects 2
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   temp_min_distance_group_placement 34
> min_distance_to_players    26
> if SNOW_ON
> terrain_to_place_on SNOW
> elseif SNOW_OFF
> terrain_to_place_on DLC_DRYGRASS
> endif
> avoid_forest_zone 3
> }
>
> create_object STONE
> {
>   number_of_groups 500
>   number_of_objects 3
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   temp_min_distance_group_placement 34
>   max_distance_to_other_zones 2
> min_distance_to_players    28
> if SNOW_ON
> terrain_to_place_on SNOW
> elseif SNOW_OFF
> terrain_to_place_on DLC_DRYGRASS
> endif
> avoid_forest_zone 3
> }
>
> endif
>
> create_object HAWK
> {
>    number_of_objects         4
>    set_scaling_to_map_size
> }
>
> create_object DLC_SNOWLEOPARD
> {
>      number_of_groups 999
>      set_loose_grouping
>         number_of_objects 1
>      set_gaia_object_only
>      temp_min_distance_group_placement 10
> if BATTLE_ROYALE
>      min_distance_to_players 38
> else
>      min_distance_to_players 28
> endif
> if SNOW_ON
> terrain_to_place_on DIRT3
> elseif SNOW_OFF
> terrain_to_place_on LEAVES
> endif
> }
>
> create_object WOLF
> {
>      number_of_groups 999
>      set_loose_grouping
>         number_of_objects 1
>      set_gaia_object_only
>      temp_min_distance_group_placement 10
> if BATTLE_ROYALE
>      min_distance_to_players 38
> else
>      min_distance_to_players 28
> endif
> if SNOW_ON
> terrain_to_place_on DIRT3
> elseif SNOW_OFF
> terrain_to_place_on LEAVES
> endif
> }
>
> /*
>
> create_object MOUNTAIN_2
> {
>   number_of_objects          1
>   number_of_groups 999
>   set_loose_grouping
>   set_gaia_object_only
> if SNOW_ON
> terrain_to_place_on DIRT3
> elseif SNOW_OFF
> terrain_to_place_on LEAVES
> endif
> temp_min_distance_group_placement 40
> }
>
> create_object MOUNTAIN_2
> {
>   number_of_objects          1
>   number_of_groups 999
>   set_loose_grouping
>   set_gaia_object_only
> if SNOW_ON
> terrain_to_place_on DIRT3
> elseif SNOW_OFF
> terrain_to_place_on LEAVES
> endif
> temp_min_distance_group_placement 24
> }
>
> create_object MOUNTAIN_2
> {
>   number_of_objects          1
>   number_of_groups 999
>   set_loose_grouping
>   set_gaia_object_only
> if SNOW_ON
> terrain_to_place_on DIRT3
> elseif SNOW_OFF
> terrain_to_place_on LEAVES
> endif
> min_distance_group_placement 12
> }
>
> */
> ```

**Vitruvius:** Before `*/` a space is missing. The mark must stand alone, or the remark never ends.

So it should stand:

```rms
/* DISTANT GOLD AND STONE */
```

Everything else may stay as it is. Generate the map and see.

---

### 661

> **They ask:** What is wrong in this part of my map?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain WOODIES
> {
>   base_terrain                   DLC_DESERTGRAVEL
>   spacing_to_other_terrain_types 0
>   number_of_tiles     86
>   number_of_clumps               1
>   set_avoid_player_start_areas
> }
>
> create_terrain WOODIES
> {
>   base_terrain                   DLC_JUNGLEGRASS
>   spacing_to_other_terrain_types 0
>   number_of_tiles     86
>   number_of_clumps               1
>   set_avoid_player_start_areas
> }
>
> create_terrain WOODIES
> {
>   base_terrain                   LEAVES
>   spacing_to_other_terrain_types 0
>   number_of_tiles     86
>   number_of_clumps               1
>   set_avoid_player_start_areas
> }
>
> create_terrain WOODIES
> {
>   base_terrain                   LAYER_A
>   spacing_to_other_terrain_types 0
>   number_of_tiles     86
>   number_of_clumps               1
>   set_avoid_player_start_areas
>
> /* CLEANING BASES */
>
> create_terrain LAYER_A
> {
>   base_terrain                   DLC_ROCK
>   land_percent     100
>   number_of_clumps      1000
> }
>
> create_terrain LAYER_A
> {
>   base_terrain                   DLC_DIRT4
>   land_percent     100
>   number_of_clumps      1000
> }
>
> create_terrain LAYER_A
> {
>   base_terrain                   GRASS3
>   land_percent     100
>   number_of_clumps      1000
> }
>
> create_terrain LAYER_A
> {
>   base_terrain                   DIRT2
>   land_percent     100
>   number_of_clumps      1000
> }
>
> create_terrain LAYER_A
> {
>   base_terrain                   DLC_DESERTGRAVEL
>   land_percent     100
>   number_of_clumps      1000
> }
>
> create_terrain LAYER_A
> {
>   base_terrain                   DLC_JUNGLEGRASS
>   land_percent     100
>   number_of_clumps      1000
> }
>
> create_terrain LAYER_A
> {
>   base_terrain                   LEAVES
>   land_percent     100
>   number_of_clumps      1000
> }
>
> create_terrain LAYER_A
> {
>   base_terrain                   DLC_ROCK
>   land_percent     100
>   number_of_clumps      1000
> }
>
> create_terrain LAYER_A
> {
>   base_terrain                   DLC_DIRT4
>   land_percent     100
>   number_of_clumps      1000
> }
>
> create_terrain LAYER_A
> {
>   base_terrain                   GRASS3
>   land_percent     100
>   number_of_clumps      1000
> }
>
> create_terrain LAYER_A
> {
>   base_terrain                   DIRT2
>   land_percent     100
>   number_of_clumps      1000
> }
>
> create_terrain LAYER_A
> {
>   base_terrain                   DLC_DESERTGRAVEL
>   land_percent     100
>   number_of_clumps      1000
> }
>
> create_terrain LAYER_A
> {
>   base_terrain                   DLC_JUNGLEGRASS
>   land_percent     100
>   number_of_clumps      1000
> }
> ```

**Vitruvius:** A `}` has been lost at the end of `create_terrain WOODIES`. Every `{` needs its partner, and here the next command begins while the block is still open.

So it should stand:

```rms
create_terrain WOODIES
{
  base_terrain                   LAYER_A
  spacing_to_other_terrain_types 0
  number_of_tiles     86
  number_of_clumps               1
  set_avoid_player_start_areas
}
```

The rest of the piece is sound. The game has the last word.

---

### 662

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <OBJECTS_GENERATION>
> /* fish */
> create_object SHORE_FISH {
>   number_of_objects 9320
>   set_gaia_object_only
>   temp_min_distance_group_placement 14
>   min_distance_group_placement 2
> }
> create_object DOLPHIN {
>   number_of_objects 9320
>   set_gaia_object_only
>   min_distance_group_placement 5
>   temp_min_distance_group_placement 16
>   max_distance_to_other_zones 7
>   terrain_to_place_on DLC_WATER5
> }
> create_object TUNA {
>   number_of_objects
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>   min_distance_group_placement 4
>   temp_min_distance_group_placement 14
> }
> create_object DORADO {
>   number_of_objects 9320
>   set_gaia_object_only
>   max_distance_to_other_zones 2
>   min_distance_group_placement 4
>   temp_min_distance_group_placement 10
> }
>
> // birds
> create_object DLC_STORK {
>   number_of_objects 6
>   set_scaling_to_map_size
> }
>
> /* eye-candy
> create_object SEA_ROCKS_1 {
>   number_of_groups 9320
>   number_of_objects 3
>   group_variance 2
>   temp_min_distance_group_placement 25
>   layer_to_place_on DLC_MANGROVEHSALLOW
> }
> create_object SEA_ROCKS_2 {
>   number_of_groups 9320
>   number_of_objects 2
>   group_variance 1
>   temp_min_distance_group_placement 20
>   layer_to_place_on DLC_MANGROVESHALLOW
> }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** `number_of_objects` stands there without its number. It needs one. Which you had, I cannot see; I wrote 9320, so change it if you meant another.

```rms
create_object TUNA {
  number_of_objects 9320
  set_gaia_object_only
  max_distance_to_other_zones 5
  min_distance_group_placement 4
  temp_min_distance_group_placement 14
}
```

**2.** `//` begins no remark in a map script, though it does in many languages. The game reads these words as commands. Remarks stand between `/*` and `*/`.

```rms
/* birds */
```

**3.** This remark is never closed. To the game everything after `/*` is remark until its own `*/` comes, so the script after it is not read.

```rms
/* eye-candy */
```

**4.** `DLC_MANGROVEHSALLOW` is a slip for `DLC_MANGROVESHALLOW`. Names must be right to the last letter, and the game gives no warning.

```rms
create_object SEA_ROCKS_1 {
  number_of_groups 9320
  number_of_objects 3
  group_variance 2
  temp_min_distance_group_placement 25
  layer_to_place_on DLC_MANGROVESHALLOW
}
```

The rest is in order. I take for granted that `DOLPHIN` is defined in a part you did not send.

---

### 663

> **They ask:** I get the wrong case on some settings.
>
> ```rms
> <TERRAIN_GENERATION>
> /* PRIMARY PATCH */
>
> if DESERT_MAP
>    create_terrain DESERT
> {
>   base_terrain                   DIRT
>   number_of_clumps               10
>   spacing_to_other_terrain_types 1
>   land_percent                   2
>   set_scale_by_size
> }
> elseif ALPINE_MAP
> create_terrain GRASS3
> {
>   base_terrain                   GRASS2
>   number_of_clumps               16
>   spacing_to_other_terrain_types 1
>   land_percent                   2
>   set_scale_by_size
> }
> else if TROPICAL_MAP
> create_terrain LEAVES
> {
>   base_terrain                   GRASS
>   number_of_clumps               10
>   spacing_to_other_terrain_types 1
>   land_percent                   2
>   set_scale_by_size
> }
> else
> create_terrain DIRT
> {
>   base_terrain                   GRASS
>   number_of_clumps               10
>   spacing_to_other_terrain_types 1
>   land_percent                   2
>   set_scale_by_size
> }
> endif
> ```

**Vitruvius:** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

Mended:

```rms
if DESERT_MAP
   create_terrain DESERT
{
  base_terrain                   DIRT
  number_of_clumps               10
  spacing_to_other_terrain_types 1
  land_percent                   2
  set_scale_by_size
}
elseif ALPINE_MAP
create_terrain GRASS3
{
  base_terrain                   GRASS2
  number_of_clumps               16
  spacing_to_other_terrain_types 1
  land_percent                   2
  set_scale_by_size
}
elseif TROPICAL_MAP
create_terrain LEAVES
{
  base_terrain                   GRASS
  number_of_clumps               10
  spacing_to_other_terrain_types 1
  land_percent                   2
  set_scale_by_size
}
else
create_terrain DIRT
{
  base_terrain                   GRASS
  number_of_clumps               10
  spacing_to_other_terrain_types 1
  land_percent                   2
  set_scale_by_size
}
endif
```

I have read it, not played it: generate it once and look.

---

### 664

> **They ask:** I think there is a mistake in this part. Where?
>
> ```rms
> <TERRAIN_GENERATION>
> /*
>    create_terrain LAYER_F
> {
>   base_terrain                   LAYER_C
>   number_of_clumps               10
>   land_percent                   4
>   set_scale_by_groups
> terrain_mask 1
> }
> */
>
>    create_terrain LAYER_E
> {
> if PH_FROZEN
>   base_terrain         LAYER_A
> else
>   base_terrain         LAYER_C
> endif
>   number_of_clumps               10
>   land_percent                   5
>   set_scale_by_groups
> terrain_mask 1
> }
>
>    create_terrain LAYER_B
> {
> if PH_FROZEN
>   base_terrain         LAYER_A
> else
>   base_terrain         LAYER_C
> endif
>   number_of_clumps               10
> if PH_FROZEN
>   land_percent                   4
> else
>   land_percent                   18
> endif
>   set_scale_by_groups
> terrain_mask 1
> }
> ```

**Vitruvius:** This piece is sound: every one of the 2 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. If the map still misbehaves, the cause lies in another part: send me that one too.

---

### 665

> **They ask:** Since my last change everyone starts with nothing.
>
> ```rms
> <LAND_GENERATION>
> base_terrain GRASS
> create_player_lands
> {
>   land_id 5
>   terrain_type GRASS
>   land_percent 10
>   left_border 5
>   right_border 5
>   top_border 5
>   bottom_border 5
>   base_size 9
>   clumping_factor 10
>   other_zone_avoidance_distance 5
> }
> create_land
> {
>   terrain_type WATER
>   land_percent 25
>   left_border 30
>   right_border 30
>   top_border 30
>   bottom_border 30
>   zone 1
>   other_zone_avoidance_distance 5
> }
> <ELEVATION_GENERATION>
> create_elevation 7
> {
>   base_terrain WATER
>   number_of_tiles 100000
>   spacing 2
> }
> create_elevation 1
> {
>   number_of_tiles 2500
>   number_of_clumps 24
>   set_scale_by_size
>   set_scale_by_groups
> }
>
> <TERRAIN_GENERATION>
> create_terrain GRASS3
> {
>   base_terrain WATER
>   land_percent 100
>   number_of_clumps 1000
> }
> create_terrain FOREST
> {
>   land_percent 15
>   number_of_clumps 24
>   set_scale_by_size
>   set_scale_by_groups
>   set_avoid_player_start_areas
>   spacing_to_other_terrain_types 3
> }
> ```

**Vitruvius:** `land_id` inside `create_player_lands` is the cause. A land with an id no longer counts as the land of a player, so what is placed with `set_place_for_every_player` is not placed, the Town Centers too. Give ids only to lands made with `create_land`.

Mended:

```rms
create_player_lands
{
  terrain_type GRASS
  land_percent 10
  left_border 5
  right_border 5
  top_border 5
  bottom_border 5
  base_size 9
  clumping_factor 10
  other_zone_avoidance_distance 5
}
```

Everything else may stay as it is. Generate the map and see.

---

### 666

> **They ask:** Something in here is broken.
>
> > *[Map of 3,316 characters, whole in the lesson itself.]*

**Vitruvius:** Name and number have changed places. First comes the name: `#const PERCH_FISH 53`.

Mended:

```rms
#const PERCH_FISH 53
```

I have read it, not played it: generate it once and look.

---

### 667

> **They ask:** Give me a full list of what is broken, and the cure for each.
>
> ```rms
> /* ****************************************************** */
> <OBJECTS_GENERATION>
>
> /* BUILDINGS */
>
> /* four houses, barracks, and a watch tower, regardless of game mode*/
>
> if BATTLE_ROYALE
>
> #define GNR_NORMALTC
> #define GNR_STARTVILLS
> #define GNR_CLASSICSCOUT
>
> #define GNR_GIVERELICS
>
> #define GNR_ARENAWALL
> #define GNR_RELICMODERN_MEDIUM
>
> #define GNR_REGICIDECLASSIC
> #define GNR_6KER
>
> #define GNR_STARTINGGOLD
> #define GNR_STARTINGSTONE
>
> #define GNR_STARTGOLD744CL
> #define GNR_STARTSTONE54CL
>
> #define GNR_GIVELURES
> #define GNR_CLASSICLURES
>
> #define GNR_FARGORIG_GIVE
> #define GNR_FARSORIG_GIVE
>
> #define GNR_FARGORIG_TYPE1
> #define GNR_FARSORIG_TYPE1
>
> #define GNR_HOMESTRAGGLE
> #define GNR_NORMALBIRDS
> #define GNR_MAPSTRAGGLE
>
> #include_drs GeneratingObjects.inc
>
> else if EMPIRE_WARS
>
> #define GNR_FORTRESS3EWFARMS
>
> #define GNR_NORMALTC
> #define GNR_STARTVILLS
> #define GNR_CLASSICSCOUT
>
> #define GNR_ARENAWALL
> #define GNR_GS_AVOID_WALLS
> #define GNR_GIVERELICS
> #define GNR_RESCLOSE
>
> #define GNR_RELICMODERN_MEDIUM
>
> #define GNR_REGICIDECLASSIC
> #define GNR_6KER
>
> #define GNR_STARTINGGOLD
> #define GNR_STARTINGSTONE
>
> #define GNR_STARTGOLD744CL
> #define GNR_STARTSTONE54CL
>
> #define GNR_GIVELURES
> #define GNR_CLASSICLURES
>
> #define GNR_FARGORIG_GIVE
> #define GNR_FARSORIG_GIVE
>
> #define GNR_FARGORIG_TYPE1
> #define GNR_FARSORIG_TYPE1
>
> #define GNR_HOMESTRAGGLE
> #define GNR_NORMALBIRDS
> #define GNR_MAPSTRAGGLE
>
> #define GNR_GIVEHERD_A
>
> #include_drs GeneratingObjects.inc
>
> else
>
> #define GNR_GS_AVOID_WALLS
> #define GNR_STARTINGGOLD
> #define GNR_STARTINGSTONE
>
> #define GNR_STARTGOLD744CL
> #define GNR_STARTSTONE54CL
>
> #define GNR_FARGORIG_GIVE
> #define GNR_FARSORIG_GIVE
>
> #define GNR_FARGORIG_TYPE1
> #define GNR_FARSORIG_TYPE1
>
> #define GNR_NORMALBIRDS
> #define GNR_MAPSTRAGGLE
>
> endif
>
> if EMPIRE_WARS
>
> create_object WATCH_TOWER
> {
>   number_of_objects            4
>   set_place_for_every_player
> if LUDIKRIS_MAP
>   min_distance_to_players      33
>   max_distance_to_players      34
> else
>   min_distance_to_players      18
>   max_distance_to_players      19
> endif
>   temp_min_distance_group_placement  18
> }
>
> elseif BATTLE_ROYALE
>
> create_object WATCH_TOWER
> {
>   number_of_objects            4
>   set_place_for_every_player
> if LUDIKRIS_MAP
>   min_distance_to_players      33
>   max_distance_to_players      34
> else
>   min_distance_to_players      18
>   max_distance_to_players      19
> endif
>   temp_min_distance_group_placement  18
> }
>
> else
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `*/` sticks to the word before it, so the game does not see where the remark ends, and goes on treating the script as remark.

```rms
/* four houses, barracks, and a watch tower, regardless of game mode */
```

**2.** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

```rms
if BATTLE_ROYALE

#define GNR_NORMALTC
#define GNR_STARTVILLS
#define GNR_CLASSICSCOUT

#define GNR_GIVERELICS

#define GNR_ARENAWALL
#define GNR_RELICMODERN_MEDIUM

#define GNR_REGICIDECLASSIC
#define GNR_6KER

#define GNR_STARTINGGOLD
#define GNR_STARTINGSTONE

#define GNR_STARTGOLD744CL
#define GNR_STARTSTONE54CL

#define GNR_GIVELURES
#define GNR_CLASSICLURES

#define GNR_FARGORIG_GIVE
#define GNR_FARSORIG_GIVE

#define GNR_FARGORIG_TYPE1
#define GNR_FARSORIG_TYPE1

#define GNR_HOMESTRAGGLE
#define GNR_NORMALBIRDS
#define GNR_MAPSTRAGGLE

#include_drs GeneratingObjects.inc

elseif EMPIRE_WARS

#define GNR_FORTRESS3EWFARMS

#define GNR_NORMALTC
#define GNR_STARTVILLS
#define GNR_CLASSICSCOUT

#define GNR_ARENAWALL
#define GNR_GS_AVOID_WALLS
#define GNR_GIVERELICS
#define GNR_RESCLOSE

#define GNR_RELICMODERN_MEDIUM

#define GNR_REGICIDECLASSIC
#define GNR_6KER

#define GNR_STARTINGGOLD
#define GNR_STARTINGSTONE

#define GNR_STARTGOLD744CL
#define GNR_STARTSTONE54CL

#define GNR_GIVELURES
#define GNR_CLASSICLURES

#define GNR_FARGORIG_GIVE
#define GNR_FARSORIG_GIVE

#define GNR_FARGORIG_TYPE1
#define GNR_FARSORIG_TYPE1

#define GNR_HOMESTRAGGLE
#define GNR_NORMALBIRDS
#define GNR_MAPSTRAGGLE

#define GNR_GIVEHERD_A

#include_drs GeneratingObjects.inc

else

#define GNR_GS_AVOID_WALLS
#define GNR_STARTINGGOLD
#define GNR_STARTINGSTONE

#define GNR_STARTGOLD744CL
#define GNR_STARTSTONE54CL

#define GNR_FARGORIG_GIVE
#define GNR_FARSORIG_GIVE

#define GNR_FARGORIG_TYPE1
#define GNR_FARSORIG_TYPE1

#define GNR_NORMALBIRDS
#define GNR_MAPSTRAGGLE

endif
```

**3.** `if EMPIRE_WARS` is opened and never closed: `endif` is missing. Without it the condition goes on, and where it is false the game skips far more than you meant.

```rms
if EMPIRE_WARS

create_object WATCH_TOWER
{
  number_of_objects            4
  set_place_for_every_player
if LUDIKRIS_MAP
  min_distance_to_players      33
  max_distance_to_players      34
else
  min_distance_to_players      18
  max_distance_to_players      19
endif
  temp_min_distance_group_placement  18
}

elseif BATTLE_ROYALE

create_object WATCH_TOWER
{
  number_of_objects            4
  set_place_for_every_player
if LUDIKRIS_MAP
  min_distance_to_players      33
  max_distance_to_players      34
else
  min_distance_to_players      18
  max_distance_to_players      19
endif
  temp_min_distance_group_placement  18
}

else
endif
```

I found nothing else wrong in what you sent.

---

### 668

> **They ask:** The word is spelled right, I checked it, and still it does nothing.
>
> ```rms
> <CONNECTION_GENERATION>
> if TINY_MAP
>   create_connect_all_players_land {
>     replace_terrain WATER SHALLOW
>     replace_terrain MED_WATER SHALLOW
>     terrain_cost WATER 10
>     terrain_cost MED_WATER 100
>     terrain_size SHALLOW 4 0
>   }
> elseif SMALL_MAP
>   create_connect_all_players_land {
>     replace_terrain WATER SHALLOW
>     replace_terrain MED_WATER SHALLOW
>     terrain_cost WATER 10
>     terrain_cost MED_WATER 100
>     terrain_size SHALLOW 2 0
>   }
> else
>   create_connect_teams_lands {
>     replace_terrain WATER SHALLOW
>     replace_terrain MED_WATER SHALLOW
>     terrain_cost WATER 10
>     Terrain_cost MED_WATER 100
>     if MEDIUM_MAP
>       terrain_size SHALLOW 2 0
>     elseif LARGE_MAP
>       terrain_size SHALLOW 1 0
>     else
>       terrain_size SHALLOW 1 0
>     endif
>   }
> endif
> ```

**Vitruvius:** Commands are written in small letters only. `Terrain_cost` is not the same word as `terrain_cost`, so the game does not know it.

Put this in its place:

```rms
create_connect_teams_lands {
  replace_terrain WATER SHALLOW
  replace_terrain MED_WATER SHALLOW
  terrain_cost WATER 10
  terrain_cost MED_WATER 100
  if MEDIUM_MAP
    terrain_size SHALLOW 2 0
  elseif LARGE_MAP
    terrain_size SHALLOW 1 0
  else
    terrain_size SHALLOW 1 0
  endif
}
```

The rest of the piece is sound. The game has the last word.

---

### 669

> **They ask:** Just show me the faulty line and its cure.
>
> ```rms
> <TERRAIN_GENERATION>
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
>     spacing_to_other_terrain_types 9
>   }
>
>   create_terrain SPAWN_FADE
>   {
>     base_terrain SPAWN_TERRAIN
>     number_of_tiles (40 * PLAYER_COUNT)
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
>   create_terrain MIDDLE_TERRAIN
>   {
>     base_terrain MIDDLE_EDGE
>     land_percent 1000
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 2
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>     base_terrain MIDDLE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 1
>   }
>
>   create_terrain MIDDLE_EDGE
>   {
>     base_terrain MIDDLE_TERRAIN
>     number_of_tiles 64
>     number_of_clumps 32
>     set_scale_by_size
>     set_scale_by_groups
>     terrain_mask 1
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

### 670

> **They ask:** check this please
>
> ```rms
> <LAND_GENERATION>
>   create_land { terrain_type BASE_TERRAIN clumping_factor 20 assign_to_player 7 zone 17 other_zone_avoidance_distance AVOIDANCE_VALUE land_id 500 base_elevation BASE_ELEVATION }
>   create_land { terrain_type BASE_TERRAIN clumping_factor 20 assign_to_player 8 zone 18 other_zone_avoidance_distance AVOIDANCE_VALUE land_id 500 base_elevation BASE_ELEVATION }
>
>   create_elevation 10
>   {
>     enable_balanced_elevation
>     base_terrain CONNECTION_TERRAIN
>
>     number_of_tiles 100000
>     number_of_clumps 64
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
>   create_terrain CONNECTION_FOREST
>   {
>     base_terrain CONNECTION_TERRAIN
>     number_of_tiles (152 * PLAYER_COUNT)
>     number_of_clumps (10 * PLAYER_COUNT)
>     spacing_to_other_terrain_types 4
>     terrain_mask 2
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN_A { base_terrain CONNECTION_TERRAIN land_percent 100 number_of_clumps 512 set_scale_by_groups height_limits 1 10 }
>   create_terrain PLACEHOLDER_TERRAIN_A { base_terrain CONNECTION_TERRAIN land_percent 100 number_of_clumps 512 set_scale_by_groups height_limits 1 10 }
>   create_terrain PLACEHOLDER_TERRAIN_A { base_terrain CONNECTION_TERRAIN land_percent 100 number_of_clumps 512 set_scale_by_groups height_limits 1 10 }
>   create_terrain PLACEHOLDER_TERRAIN_A { base_terrain CONNECTION_TERRAIN land_percent 100 number_of_clumps 512 set_scale_by_groups height_limits 1 10 }
>   create_terrain PLACEHOLDER_TERRAIN_A { base_terrain CONNECTION_TERRAIN land_percent 100 number_of_clumps 512 set_scale_by_groups height_limits 1 10 }
> ```

**Vitruvius:** `create_elevation 10` has no business in the section before it. Its own heading, `<ELEVATION_GENERATION>`, has been lost.

Here it is as it should be:

```rms
<ELEVATION_GENERATION>
  create_elevation 10
  {
    enable_balanced_elevation
    base_terrain CONNECTION_TERRAIN

    number_of_tiles 100000
    number_of_clumps 64
  }
```

Everything else may stay as it is. Generate the map and see. I take for granted that `BASE_TERRAIN`, `AVOIDANCE_VALUE`, `BASE_ELEVATION`, `CONNECTION_TERRAIN`, `CONNECTION_FOREST` are defined in a part you did not send.

---

### 671

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> > *[Map of 4,609 characters, whole in the lesson itself.]*

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** The `endif` that belongs to `if 2_PLAYER_GAME` is gone. Each `if` needs one, however many `elseif` stand between.

```rms
if 2_PLAYER_GAME
  #define TI_2SPLIT_FG
else

  if 0_TEAM_GAME
  #define TI_CLASSIC_FG
  elseif 1_TEAM_GAME
  #define TI_CLASSIC_FG
  elseif 3_TEAM_GAME
  #define TI_CLASSIC_FG
  elseif 4_TEAM_GAME
  #define TI_CLASSIC_FG
  else
    if TEAM0_SIZE0
  #define TI_2SPLIT_FG
    else
  #define TI_CLASSIC_FG
    endif
  endif
endif
```

**2.** You give the size of `create_terrain LAYER_A` twice, once in percent and once in tiles. Only one of them may stand there.

```rms
create_terrain LAYER_A
{
  base_terrain                   LAYER_E
  land_percent                   100
  number_of_clumps     1000
}
```

**3.** After `create_terrain LAYER_A` stands a second `}` that closes nothing. Take it out.

```rms
create_terrain LAYER_A
{
  base_terrain                   LAYER_E
  land_percent                   100
  number_of_clumps     1000
}
```

**4.** `number_of_clumps     1000` stands below the `}` of `create_terrain LAYER_A`, outside every block, and there it means nothing. It belongs inside.

```rms
create_terrain LAYER_A
{
  base_terrain                   LAYER_E
  land_percent                   100
  number_of_clumps     1000
}
```

The rest is in order.

---

### 672

> **They ask:** Did I define this rightly?
>
> ```rms
> <OBJECTS_GENERATION>
> #define GNR_STARTVILLS
> #define GNR_CLASSICSCOUT /* scout added */
>
> #define GNR_REGICIDETOWER /* only tower + king */
>
> /* #define GNR_EMP_W_NOSPACE */
> /* #define GNR_EMP_CLUMPLUMBER */
>
> /* 3 lumbers for EW */
>
> #define GNR_RESSUPERCLOSE
>
> #const HERDABLE_A = 1243
>
> #define GNR_PROVIDE_EWHERD /* herd provided for ew */
>
> #define GNR_GIVEHERD_A
> #define GNR_HERD4CLASSIC_A
>
> #const STRAGGLER 1250
> #define GNR_HOMESTRAGGLE
> #const MELKARYBA 69
> #const FISH_A 456
> #const FISH_B 455
> #define GNR_STANDARDFISH
>
> #const BIRDS_A 96
> #define GNR_ABIRDS_ONLY
>
> #include_drs GeneratingObjects.inc
>
> create_object DLC_IBEX
> {
>    number_of_objects 4
>    number_of_groups 999
>    set_loose_grouping
>    set_gaia_object_only
>    min_distance_to_players 10
> terrain_to_place_on SNOW
>   temp_min_distance_group_placement 14
> }
>
> create_object GOLD
> {
>   number_of_groups 180
>   number_of_objects 1
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   temp_min_distance_group_placement 26
>   max_distance_to_other_zones 3
>   min_distance_to_players 10
> terrain_to_place_on SNOW
> }
>
> create_object GOLD
> {
>   number_of_groups 180
>   number_of_objects 2
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   temp_min_distance_group_placement 26
>   max_distance_to_other_zones 3
>   min_distance_to_players 10
> terrain_to_place_on GRASS
> }
>
> create_object GOLD
> {
>   number_of_groups 180
>   number_of_objects 2
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   temp_min_distance_group_placement 26
>   max_distance_to_other_zones 3
>   min_distance_to_players 10
> terrain_to_place_on GRASS3
> }
> ```

**Vitruvius:** `#const` takes no `=`. Only spaces stand between the name and its number.

The piece mended:

```rms
#const HERDABLE_A 1243
```

The rest of the piece is sound. The game has the last word.

---

### 673

> **They ask:** Find the bug in this.
>
> ```rms
> <OBJECTS_GENERATION>
> /* Herdables Object Grouping */
> create_object_group HERDABLES
> {
>   add_object HERDABLE_A         50    /* Object HERDABLE_A chance 50% */
>   add_object HERDABLE_B         50    /* Object HERDABLE_B chance 50% */
> }
> create_object HERDABLES
> {
>   number_of_objects           2    /* How many HERDABLE_A per group */
>   number_of_groups           2    /* How many groups of HERDABLE_A per player */
>   set_gaia_object_only            /* Required for gaia objects placed per-player */
>   set_place_for_every_player          /* Places HERDABLE_A for each player land */
>   min_distance_to_players       3    /* Minimum distance of HERDABLE_A generation from land origin */
>   max_distance_to_players       9    /* Maximum distance of HERDABLE_A generation from land origin */
>   set_circular_placement            /* Uses circular distance instead of square */
>   require_path 1                /* Requires a path to the HERDABLE_A */
> }
> /* Forage bushes  */
> create_object KERICEK
> {
>     number_of_objects           6    /* How many FORAGE tiles per group */
>   number_of_groups           1    /* How many groups of FORAGE per player */
>     set_tight_grouping              /* Grouping type set to tight for this object */
>   set_gaia_object_only            /* Required for gaia objects placed per-player */
>   set_place_for_every_player          /* Places FORAGE for each player land */
>   min_distance_to_players       6    /* Minimum distance of FORAGE generation from land origin */
>   max_distance_to_players       10    /* Maximum distance of FORAGE generation from land origin */
>   avoid_forest_zone           2    /* Avoid FOREST tile to prevent trapped Resource */
>   require_path 1                /* Requires a path to the FORAGE */
> }
> /* Fish in water features */
> create_object MELKARYBA
> {
>   number_of_objects          6    /* Number of FISH in water */
>   min_distance_group_placement     2     /* Minimum distance between group members */
>   set_scaling_to_map_size            /* Scale number of FISH relative to mapsize */
> }
> create_object FISH_A
> {
>   number_of_objects          3    /* Number of FISH in water */
>   min_distance_group_placement     3     /* Minimum distance between group members */
>   set_scaling_to_map_size            /* Scale number of FISH relative to mapsize */
> }
> ```

**Vitruvius:** This piece is sound: every one of the 5 blocks is closed, and every command is spelled rightly and stands where it belongs. So I change nothing. I will not invent a fault to please you.

---

### 674

> **They ask:** One ground covers far too much.
>
> > *[Map of 3,090 characters, whole in the lesson itself.]*

**Vitruvius:** A percentage cannot pass 100, and here it does. I took the zeros away, which leaves 20. If you meant another share, write that.

So it should stand:

```rms
create_terrain WOODIES
{
  base_terrain           LAYER_A      /* Terrain type to create new terrain from */
  land_percent           20        /* How much WOODIES is present on terrain in percent */
  number_of_clumps         64        /* Number of clumps to be created */
  set_scale_by_groups                /* Scales clumps by map size */
  set_avoid_player_start_areas  20        /* Sets terrain generation to avoid player base area */
  clumping_factor         30        /* How much WOODIES prefer to be together next to other tiles of the same clump. */
}
```

I found nothing else wrong in what you sent.

---

### 675

> **They ask:** Short answer: which line, and what should it be?
>
> ```rms
> <OBJECTS_GENERATION>
> /* medium gold */
> create_object GOLD {
>   number_of_objects 3
>   number_of_groups 2
>   group_placement_radius 2
>   set_tight grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 17
>   max_distance_to_players 28
>   set_circular_placement
>   min_distance_group_placement 4
>   max_distance_to_other_zones 6
>   avoid_forest_zone 2
>   terrain_to_place_on GRASS3
>   temp_min_distance_group_placement 15
>   avoid_actor_area 12
> }
>
> /* near stone x2 */
> create_object STONE {
>   number_of_objects 4
>   number_of_groups 2
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 13
>   max_distance_to_players 24
>   set_circular_placement
>   min_distance_group_placement 4
>   max_distance_to_other_zones 6
>   avoid_forest_zone 2
>   terrain_to_place_on GRASS3
>   temp_min_distance_group_placement 15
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

### 676

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <OBJECTS_GENERATION>
> #define GNR_GIVEHERD_B
>
> #define GNR_HERD4CLASSIC_A
> #define GNR_HERD22CLASSIC_B
>
> #define GNR_GIVEHUNT
> #define GNR_HUNT4MODERN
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
> /* relics in the forest */
>
> create_object RELIC
> {
>     if TINY_MAP
>    number_of_objects            5
>    temp_min_distance_group_placement 20
>     elseif SMALL_MAP
>    number_of_objects            5
>    temp_min_distance_group_placement 23
>     elseif MEDIUM_MAP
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
>    Min_Distance_To_Players     30
>    set_gaia_object_only
>    avoid_forest_zone 1
>    terrain_to_place_on LAYER_C
> }
>
> /* stone per player */
>
> /* gold on special spots
>
> if INFINITE_RESOURCES
> else
>
> create_object GOLD
> {
>      number_of_objects          3
>      number_of_groups           999
>      temp_min_distance_group_placement  12
>      set_tight_grouping
>   set_loose_grouping
>      set_gaia_object_only
>      min_distance_to_players     36
>      avoid_forest_zone 3
>      actor_area 66
>      actor_area_radius 5
>      terrain_to_place_on LAYER_E
> }
>
> endif
>
> <ELEVATION_GENERATION>
>
> #define GNRELEV_HEIGHT02
> #define GNRELEV_INTENSITY_I
> #define GNRELEV_LAY_A
>
> #include_drs GeneratingElevation.inc
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `Min_Distance_To_Players` has capitals, and this language tells large letters from small ones. Commands are written small: `min_distance_to_players`.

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
   terrain_to_place_on LAYER_C
}
```

**2.** The `*/` at the end of this remark is missing, and the remark swallows what comes after it. A later `*/` does not save you, for remarks may stand inside one another, and each needs its own end.

```rms
/* gold on special spots */
```

**3.** `set_tight_grouping` and `set_loose_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_tight_grouping`, which stands first; if you want the other, change the word.

```rms
create_object GOLD
{
     number_of_objects          3
     number_of_groups           999
     temp_min_distance_group_placement  12
     set_tight_grouping
     set_gaia_object_only
     min_distance_to_players     36
     avoid_forest_zone 3
     actor_area 66
     actor_area_radius 5
     terrain_to_place_on LAYER_E
}
```

Nothing else here troubles me. Try it in the game.

---

### 677

> **They ask:** Read this and tell me what the game will stumble over.
>
> ```rms
> <PLAYER_SETUP>
>   ai_info_map_type SCANDANAVIA 0 0 0
>
> #include_drs thebr_setup.inc
>
> <LAND_GENERATION>
>
> #define FROZEN_MAP
>
> start_random
>   percent_chance 40
> #define SCANDIROTATE_LEFT
>   percent_chance 50
> #define SCANDIROTATE_RIGHT
> end_random
>
> base_terrain SNOW
>
> /*
> create_land
> {
>   terrain_type                     SNOW
>   land_percent                       80
>   base_size                          15
>   border_fuzziness                   5 /* 5 */
> if SCANDIROTATE_LEFT
>     left_border                     12
>     right_border                    12
> elseif SCANDIROTATE_RIGHT
>     top_border                      12
>     bottom_border                   12
> endif
> }
> */
>
> create_player_lands
> {
>   terrain_type                     GRASS
>   land_percent                       30 /* 40 originally */
>   base_size                          18
>   border_fuzziness                   5 /* 5 */
>
> if EMPIRE_WARS
> circle_radius 28
> else
> endif
>
> if SCANDIROTATE_LEFT
>     left_border                     12
>     right_border                    12
> elseif SCANDIROTATE_RIGHT
>     top_border                      12
>     bottom_border                   12
> endif
> }
> ```

**Vitruvius:** The chances add up to only 90. In the rest of the games none of them is drawn. Together they should make 100, so I raised the first of them.

Mended:

```rms
start_random
  percent_chance 50
#define SCANDIROTATE_LEFT
  percent_chance 50
#define SCANDIROTATE_RIGHT
end_random
```

I have read it, not played it: generate it once and look.

---

### 678

> **They ask:** check this please
>
> ```rms
> <OBJECTS_GENERATION>
> /* Big gold */
> create_object GOLD {
>   number_of_objects 6
>   number_of_groups 1
>   group_variance 2
>   set_scaling_to_player_number
>   set_gaia_object_only
>   min_distance_group_placement 5
>   temp_min_distance_group_placement 25
>   group_placement_radius 3
>   set_tight_grouping
>   avoid_forest_zone 2
>   actor_area 102
>   actor_area_radius 15
>   min_distance_to_map_edge 4
> }
>
> /* Medium gold */
> create_object GOLD {
>   number_of_objects rnd(3, 6)
>   number_of_groups 1
>   group_variance 1
>   set_scaling_to_player_number
>   set_gaia_object_only
>   min_distance_group_placement 5
>   temp_min_distance_group_placement 25
>   group_placement_radius 3
>   set_tight_grouping
>   avoid_forest_zone 2
>   actor_area 103
>   actor_area_radius 15
>   avoid_actor_area 102
>   min_distance_to_map_edge 4
> }
> ```

**Vitruvius:** The game splits the script at every space, so `rnd(3, 6)` falls in two. Write it in one piece: `rnd(3,6)`.

Put this in its place:

```rms
create_object GOLD {
  number_of_objects rnd(3,6)
  number_of_groups 1
  group_variance 1
  set_scaling_to_player_number
  set_gaia_object_only
  min_distance_group_placement 5
  temp_min_distance_group_placement 25
  group_placement_radius 3
  set_tight_grouping
  avoid_forest_zone 2
  actor_area 103
  actor_area_radius 15
  avoid_actor_area 102
  min_distance_to_map_edge 4
}
```

The rest is in order.

---

### 679

> **They ask:** Give me a full list of what is broken, and the cure for each.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object REED_TREE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 26
>   max_distance_to_players 25
>   set_circular_placement
>   resource_delta 50
> }
> create_object FORAGE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_scaling_to_map_size
>   min_distance_to_players 26
>   max_distance_to_players 27
>   set_circular_placement
>   resource_delta -25
> }
> create_object GOLD
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_objecto_nly
>   set_scaling_to_map_size
>   min_distance_to_players 27
>   max_distance_to_players 28
>   set_circular_placement
>   resource_delta -700
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `REED_TREE` must lie at least 26 tiles from the players and at most 25. No tile does both, so none is placed. The two numbers have changed places.

```rms
create_object REED_TREE
{
  number_of_objects 9320
  set_place_for_every_player
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 25
  max_distance_to_players 26
  set_circular_placement
  resource_delta 50
}
```

**2.** For things that belong to nobody, such as FORAGE, `set_place_for_every_player` works only together with `set_gaia_object_only`. That line is gone.

```rms
create_object FORAGE
{
  number_of_objects 9320
  set_place_for_every_player
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 26
  max_distance_to_players 27
  set_circular_placement
  resource_delta -25
}
```

**3.** `set_gaia_objecto_nly` is no command; the name is `set_gaia_object_only`. The game says nothing about it: it passes over the word, and the setting is lost.

```rms
create_object GOLD
{
  number_of_objects 9320
  set_place_for_every_player
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 27
  max_distance_to_players 28
  set_circular_placement
  resource_delta -700
}
```

The rest of the piece is sound. The game has the last word. I take for granted that `REED_TREE` is defined in a part you did not send.

---

### 680

> **They ask:** I want 15 to 18 of these by lot, and it does not work.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain MED_WATER
> {
> base_terrain WATER
> number_of_clumps 999
> spacing_to_other_terrain_types 2
> land_percent 100
> }
>
> create_terrain FOREST
> {
> base_terrain GRASS
> spacing_to_other_terrain_types 3
> land_percent 7
> number_of_clumps 15
> set_avoid_player_start_areas
> set_scale_by_groups
> clumping_factor 100
> }
>
> <OBJECTS_GENERATION>
>
> create_object SHORE_FISH
> {
> number_of_objects 35
> set_scaling_to_map_size
> set_gaia_object_only
> temp_min_distance_group_placement 4
> min_distance_group_placement 2
> }
>
> create_object TUNA
> {
> number_of_objects 36
> set_scaling_to_map_size
> set_gaia_object_only
> temp_min_distance_group_placement 5
> min_distance_group_placement 2
> terrain_to_place_on MED_WATER
> }
>
> create_object MARLIN1
> {
> number_of_objects rnd(15, 18)
> set_scaling_to_map_size
> set_gaia_object_only
> temp_min_distance_group_placement 6
> min_distance_group_placement 2
> terrain_to_place_on MED_WATER
> }
> ```

**Vitruvius:** The game splits the script at every space, so `rnd(15, 18)` falls in two. Write it in one piece: `rnd(15,18)`.

So it should stand:

```rms
create_object MARLIN1
{
number_of_objects rnd(15,18)
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 6
min_distance_group_placement 2
terrain_to_place_on MED_WATER
}
```

Everything else may stay as it is. Generate the map and see.

---

[Next page](wounds_v1_24.md)
