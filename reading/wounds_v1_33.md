# Bug and cure: real maps, broken and mended, page 33 of 35

### 938

> **They ask:** Do any of my settings contradict each other?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object OTHER_NEUTRAL_FORAGE {
>   number_of_groups 3
>   set_scaling_to_map_size
>   number_of_objects 1
>   group_variance 2
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_group_placement 1
>   temp_min_distance_group_placement 15
>   terrain_to_place_on NEUTRAL_LAND_TERRAIN
> }
>
> create_object OTHER_NEUTRAL_SHEEP {
>   number_of_groups 2
>   set_scaling_to_map_size
>   number_of_objects 1
>   group_variance 2
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_group_placement 1
>   temp_min_distance_group_placement 15
>   terrain_to_place_on NEUTRAL_LAND_TERRAIN
> }
> create_object OTHER_NEUTRAL_DEER {
>   number_of_groups 2
>   set_scaling_to_map_size
>   number_of_objects 2
>   group_variance 1
>   group_placement_radius 2
>   set_tight_grouping
>   set_loose_grouping
>   set_gaia_object_only
>   min_distance_group_placement 1
>   temp_min_distance_group_placement 15
>   terrain_to_place_on NEUTRAL_LAND_TERRAIN
> }
> create_object OTHER_NEUTRAL_BOAR {
>   number_of_groups 1
>   set_scaling_to_map_size
>   set_gaia_object_only
>   min_distance_group_placement 1
>   temp_min_distance_group_placement 20
>   terrain_to_place_on NEUTRAL_LAND_TERRAIN
> }
> ```

**Vitruvius:** `set_tight_grouping` and `set_loose_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_tight_grouping`, which stands first; if you want the other, change the word.

So it should stand:

```rms
create_object OTHER_NEUTRAL_DEER {
  number_of_groups 2
  set_scaling_to_map_size
  number_of_objects 2
  group_variance 1
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_group_placement 1
  temp_min_distance_group_placement 15
  terrain_to_place_on NEUTRAL_LAND_TERRAIN
}
```

I found nothing else wrong in what you sent. I take for granted that `OTHER_NEUTRAL_FORAGE`, `NEUTRAL_LAND_TERRAIN`, `OTHER_NEUTRAL_SHEEP`, `OTHER_NEUTRAL_DEER`, `OTHER_NEUTRAL_BOAR` are defined in a part you did not send.

---

### 939

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> /* ELEVATION_GENERATION: Create hills */
> <ELEVATION_GENERATION>
> create_elevation 6                 /* Sets max height allowed in create_elevation (0-16) */
> {
>   base_terrain         LAYER_A      /* Terrain type to apply elevation */
>   set_scale_by_size              /* Scales tile count by map size */
>   number_of_tiles       2048      /* Amount of elevated tiles */
>   number_of_clumps       (LENGTH / 4)  /* Amount of hills LENGTH divided by 4 */
>   enable_balanced_elevation          /* To keep elevation balanced across entirety of map */
> }
> }
>
> // TERRAIN_GENERATION: Replace terrains with other terrains
> <TERRAIN_GENERATION>
> /* Color correction selection - Based upon Biome selected prior */
> if PH_ALPINE        color_correction  CC_WINTER
> elseif PH_ALPINE_B      color_correction  CC_WINTER
> elseif PH_SPRING      color_correction  CC_SPRING
> elseif PH_SPRING_B      color_correction  CC_SPRING
> elseif PH_SPRING_C      color_correction  CC_SPRING
> elseif PH_MEDISOUTH      color_correction  CC_SUMMER
> elseif PH_TROPHICALSOUTH  color_correction  CC_RAINFOREST
> elseif PH_TROPHICALSOUTH_B  color_correction  CC_RAINFOREST
> elseif PH_TROPHICALEAST    color_correction  CC_JUNGLE
> elseif PH_ASIAN       color_correction  CC_SUMMER
> elseif PH_ASIAN_B      color_correction  CC_STEPPES
> elseif PH_AUTUMN      color_correction  CC_AUTUMN
> elseif PH_AUTUMN_B      color_correction  CC_AUTUMN
> elseif PH_FROZEN      color_correction  CC_ARCTIC
> else
> endif
> /* Placing WOODIES*/
> create_terrain WOODIES
> {
>   base_terrain           LAYER_A      /* Terrain type to create new terrain from */
>   spacing_to_other_terrain_types   0        /* Distance to other terrain types */
>   land_percent           (LENGTH / 20)  /* How much WOODIES is present on terrain in percent */
>   number_of_clumps         8        /* Number of clumps to be created */
>   set_scale_by_groups                /* Scale clumps by map size */
>   set_avoid_player_start_areas          /* Sets terrain generation to avoid player base area */
>   clumping_factor         rnd(8,10)    /* How much WOODIES prefer to be together next to other tiles of the same clump. */
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** Count the braces at `create_elevation 6`: one is opened and two are closed.

```rms
create_elevation 6                 /* Sets max height allowed in create_elevation (0-16) */
{
  base_terrain         LAYER_A      /* Terrain type to apply elevation */
  set_scale_by_size              /* Scales tile count by map size */
  number_of_tiles       2048      /* Amount of elevated tiles */
  number_of_clumps       (LENGTH / 4)  /* Amount of hills LENGTH divided by 4 */
  enable_balanced_elevation          /* To keep elevation balanced across entirety of map */
}
```

**2.** `//` begins no remark in a map script, though it does in many languages. The game reads these words as commands. Remarks stand between `/*` and `*/`.

```rms
/* TERRAIN_GENERATION: Replace terrains with other terrains */
```

**3.** Before `*/` a space is missing. The mark must stand alone, or the remark never ends.

```rms
/* Placing WOODIES */
```

The rest of the piece is sound. The game has the last word.

---

### 940

> **They ask:** What is wrong with my lots?
>
> ```rms
> <OBJECTS_GENERATION>
> /* scattered wolves */
> create_object DLC_SNOWLEOPARD {
>   number_of_groups 9999
>   set_loose_grouping
>   start random
>     percent_chance 75  number_of_objects 1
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

**Vitruvius:** `start random` must be one word: `start_random`. Cut in two, no lot begins here.

Put this in its place:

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

Everything else may stay as it is. Generate the map and see.

---

### 941

> **They ask:** I think I mistyped a name somewhere.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain VODA
> {
>   base_terrain                   BEACH
>   spacing_to_other_terrain_types 1
>   land_percent                   100
>   number_of_clumps               1000
>   height_limits 0 0
>   set_flat_terrain_only
> }
>
> create_terrain VODA
> {
>   base_terrain                   BECH
>   spacing_to_other_terrain_types 1
>   land_percent                   100
>   number_of_clumps               1000
>   height_limits 0 0
>   set_flat_terrain_only
> }
>
> create_terrain LAYER_C
> {
>   base_terrain                   LAYER_A
>   land_percent                   100
>   number_of_clumps               1000
>   height_limits 4 7
> }
>
> create_terrain LAYER_C
> {
>   base_terrain                   LAYER_A
>   land_percent                   100
>   number_of_clumps               1000
>   height_limits 4 7
> }
> ```

**Vitruvius:** `BECH` is a slip for `BEACH`. Names must be right to the last letter, and the game gives no warning.

Here it is as it should be:

```rms
create_terrain VODA
{
  base_terrain                   BEACH
  spacing_to_other_terrain_types 1
  land_percent                   100
  number_of_clumps               1000
  height_limits 0 0
  set_flat_terrain_only
}
```

Everything else may stay as it is. Generate the map and see.

---

### 942

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> <OBJECTS_GENERATION>
> /* ring around the center*/
> create_object DLC_BAOBABTREE {
>   number_of_objects 9320
>   terrain_to_place_on DESERT
> }
> resource_delta -190
>
> create_object TOWN_CENTER {
>   set_place_for_every_player
>   max_distance_to_players 0
> }
>
> // center
> create_object MAP_REVEALER {
>   set_place_for_every_player
>   number_of_objects 9320
>   terrain_to_place_on ROCK_KOTH
> }
> create_object MONKEY_BOY {
>   land_percent 10
>   place_on_specific_land_id 10
>   terrain_to_place_on ROCK_KOTH
>   number_of_objects 8
>   set_scaling_to_player_number
>   set_gaia_object_only
>   min_distance_to_players 6
>   max_distance_to_players 6
>   temp_min_distance_group_placement 4
> }
> create_object IRON_BOAR {
>   place_on_specific_land_id 10
>   terrain_to_place_on ROCK_KOTH
>   number_of_objects 12
>   set_scaling_to_player_number
>   set_gaia_object_only
>   min_distance_to_players 6
>   temp_min_distance_group_placement 3
> }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** Before `*/` a space is missing. The mark must stand alone, or the remark never ends.

```rms
/* ring around the center */
```

**2.** The block of `create_object DLC_BAOBABTREE` is closed one line too early, and `resource_delta -190` is left outside. A setting counts only between the braces.

```rms
create_object DLC_BAOBABTREE {
  number_of_objects 9320
  terrain_to_place_on DESERT
  resource_delta -190
}
```

**3.** `//` begins no remark in a map script, though it does in many languages. The game reads these words as commands. Remarks stand between `/*` and `*/`.

```rms
/* center */
```

**4.** `land_percent 10` has no meaning inside `create_object`. It belongs in `create_land` or `create_terrain`. Here the game passes over it, so I took it out.

```rms
create_object MONKEY_BOY {
  place_on_specific_land_id 10
  terrain_to_place_on ROCK_KOTH
  number_of_objects 8
  set_scaling_to_player_number
  set_gaia_object_only
  min_distance_to_players 6
  max_distance_to_players 6
  temp_min_distance_group_placement 4
}
```

The rest is in order. I take for granted that `ROCK_KOTH`, `MONKEY_BOY` are defined in a part you did not send.

---

### 943

> **They ask:** I removed a line that looked like a title. Was that wrong?
>
> ```rms
> <LAND_GENERATION>
> create_land
> {
>   terrain_type WATER
>   land_percent 100
>   top_border 75
>   bottom_border 0
>   right_border 0
>   left_border 75
> }
> create_land
> {
>   terrain_type WATER
>   land_percent 100
>   top_border 0
>   bottom_border 75
>   right_border 75
>   left_border 0
> }
> create_land
> {
>   terrain_type WATER
>   land_percent 100
>   top_border 0
>   bottom_border 75
>   right_border 0
>   left_border 75
> }
>
> create_elevation 2
> {
>   base_terrain DIRT
>   number_of_tiles 2500
>   number_of_clumps 32
>   set_scale_by_groups
> }
>
> <TERRAIN_GENERATION>
> create_terrain DESERT
> {
>   base_terrain SHALLOW
>   if TINY_MAP
>     land_percent 10
>   elseif SMALL_MAP
>     land_percent 10
>   elseif MEDIUM_MAP
>     land_percent 11
>   elseif LARGE_MAP
>     land_percent 11
>   elseif HUGE_MAP
>     land_percent 12
>   elseif GIGANTIC_MAP
>     land_percent 12
>   endif
>   number_of_clumps 24
>   set_scale_by_groups
>   spacing_to_other_terrain_types 2
> }
> create_terrain DIRT
> {
>   base_terrain DESERT
>   land_percent 100
>   number_of_clumps 1000
>   set_scale_by_groups
> }
> create_terrain PALM_DESERT
> {
>   base_terrain DIRT
>   land_percent 10
>   number_of_clumps 24
>   set_scale_by_groups
>   set_avoid_player_start_areas
>   spacing_to_other_terrain_types 3
> }
> create_terrain DESERT
> {
>   base_terrain DIRT
>   land_percent 12
>   number_of_clumps 24
>   set_scale_by_groups
> }
> create_terrain GRASS3
> {
>   base_terrain DIRT
>   land_percent 8
>   number_of_clumps 18
>   set_scale_by_groups
> }
> create_terrain MED_WATER
> {
>   base_terrain WATER
>   land_percent 100
>   number_of_clumps 1000
>   spacing_to_other_terrain_types 5
> }
> create_terrain DEEP_WATER
> {
>   base_terrain MED_WATER
>   land_percent 100
>   number_of_clumps 1000
>   spacing_to_other_terrain_types 10
> }
> create_terrain WATER
> {
>   base_terrain SHALLOW
>   land_percent 1
>   number_of_clumps 24
>   set_scale_by_groups
> }
>
> <OBJECTS_GENERATION>
> create_object TOWN_CENTER
> {
>   set_place_for_every_player
>   min_distance_to_players 0
>   max_distance_to_players 0
> }
> create_object VILLAGER
> {
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 6
> }
> create_object SCOUT
> {
>   set_place_for_every_player
>   min_distance_to_players 7
>   max_distance_to_players 9
> }
> create_object GOLD /* primary */
> {
>     number_of_objects          7
>     group_placement_radius     3
>     set_tight_grouping
>     set_gaia_object_only
>     set_place_for_every_player
>     min_distance_to_players    12
>     max_distance_to_players    16
>     min_distance_group_placement  7
>   max_distance_to_other_zones 3
> }
> ```

**Vitruvius:** The heading `<ELEVATION_GENERATION>` is missing before `create_elevation 2`. Each command belongs to its section, and without the heading this one stands in the section above.

The piece mended:

```rms
<ELEVATION_GENERATION>
create_elevation 2
{
  base_terrain DIRT
  number_of_tiles 2500
  number_of_clumps 32
  set_scale_by_groups
}
```

The rest is in order.

---

### 944

> **They ask:** Check the braces and the spelling for me.
>
> ```rms
> <TERRAIN_GENERATION>
> if SAVCA
>   create_terrain SAVANNAH
> elseif POUST
>   create_terrain DIRT4
> endif
> {
>   base_terrain                   LEAVES
>   land_percent                   100
>   number_of_clumps               10000
> }
>
> if SAVCA
>   create_terrain SAVANNAH
> elseif POUST
>   create_terrain DIRT4
> endif
> {
>   base_terrain                   LEAVES
>   land_percent                   100
>   number_of_clumps               10000
> }
>
> if SAVCA
>   create_terrain SAVANNAH
> elseif POUST
>   create_terrain DIRT4
> endif
> {
>   base_terrain                   LEAVES
>   land_percent                   100
>   number_of_clumps               10000
> }
>
> if SAVCA
>   create_terrain SAVANNAH
> elseif POUST
>   create_terrain DIRT4
> endif
> {
>   base_terrain                   LEAVES
>   land_percent                   100
>   number_of_clumps               10000
> }
>
> if SAVCA
>   create_terrain SAVANNAH
> elseif POUST
>   create_terrain DIRT4
> endif
> {
>   base_terrain                   LEAVES
>   land_percent                   100
>   number_of_clumps               10000
> }
>
> if SAVCA
>   create_terrain SAVANNAH
> elseif POUST
>   create_terrain DIRT4
> endif
> {
>   base_terrain                   LEAVES
>   land_percent                   100
>   number_of_clumps               10000
> }
>
> if SAVCA
>   create_terrain SAVANNAH
> elseif POUST
>   create_terrain DIRT4
> endif
> {
>   base_terrain                   LEAVES
>   land_percent                   100
>   number_of_clumps               10000
> }
>
> if SAVCA
>   create_terrain SAVANNAH
> elseif POUST
>   create_terrain DIRT4
> endif
> {
>   base_terrain                   LEAVES
>   land_percent                   100
>   number_of_clumps               10000
> }
>
> if SAVCA
>   create_terrain SAVANNAH
> elseif POUST
>   create_terrain DIRT4
> endif
> {
>   base_terrain                   LEAVES
>   land_percent                   100
>   number_of_clumps               10000
> }
> ```

**Vitruvius:** Nothing is broken here: every one of the 9 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. I take for granted that `SAVANNAH`, `DIRT4` are defined in a part you did not send. If the map still misbehaves, the cause lies in another part: send me that one too.

---

### 945

> **They ask:** Everything after a certain point is missing on the map, though each block looks right.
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
> base_terrain MED_WATER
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
>
> create_object VILLAGER
> {
>   set_place_for_every_player
>   min_distance_to_players       1
>   max_distance_to_players       3
>   set_circular_placement
> }
> ```

**Vitruvius:** `create_object VILLAGER` has no business in the section before it. Its own heading, `<OBJECTS_GENERATION>`, has been lost.

The piece mended:

```rms
<OBJECTS_GENERATION>

create_object VILLAGER
{
  set_place_for_every_player
  min_distance_to_players       1
  max_distance_to_players       3
  set_circular_placement
}
```

I found nothing else wrong in what you sent. I take for granted that `SAVANNAH`, `ACACIA_FOREST`, `DIRT4` are defined in a part you did not send.

---

### 946

> **They ask:** I set the size in two ways, to be sure. Is that good?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DESERT
> {
>   base_terrain                   DIRT
>   land_percent       20
>   number_of_tiles 900
>   number_of_clumps               80
> }
>
> create_terrain ROAD
> {
>   base_terrain                   DESERT
>   land_percent       100
>   number_of_clumps               100
>   spacing_to_other_terrain_types 3
> }
>
> create_terrain DIRT
> {
>   base_terrain                   DESERT
>   land_percent       100
>   number_of_clumps               100
>   terrain_mask 2
> }
>
> create_terrain DESERT
> {
>   base_terrain                   ROAD
>   land_percent       100
>   number_of_clumps               100
> }
>
> create_terrain DESERT
> {
>   base_terrain                   ROAD
>   land_percent       100
>   number_of_clumps               100
> }
>
> create_terrain DIRT
> {
>   base_terrain                   DIRT3
>   land_percent                   100
>   number_of_clumps               100
>   set_scale_by_groups
> }
> ```

**Vitruvius:** You give the size of `create_terrain DESERT` twice, once in percent and once in tiles. Only one of them may stand there.

Here it is as it should be:

```rms
create_terrain DESERT
{
  base_terrain                   DIRT
  land_percent       20
  number_of_clumps               80
}
```

The rest of the piece is sound. The game has the last word.

---

### 947

> **They ask:** Give me a full list of what is broken, and the cure for each.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object PH_NEUTRAL_OFF
> {
>   set_place_for_every_player set_gaia_object_only max_distance_to_players 0
>   actor_area 6022  actor_area_radius 22
> }
>
> /* modernized */
>
> if TINY_MAP  create_actor_area 60 60 1234 30
> elseif SMALL_MAP create_actor_area 72 72 1234 36
> elseif MEDIUM_MAP create_actor_area 84 84 1234 42
> elseif LARGE_MAP create_actor_area 100 100 1234 50
> else if HUGE_MAP create_actor_area 110 110 1234 55
> elseif GIGANTIC_MAP create_actor_area 120 120 1234 60
> elseif LUDIKRIS_MAP create_actor_area 240 240 1234 120
> endif
>
> /*
> create_object DLC_AFRICANBUSH {
>   number_of_groups 9320
>   group_variance 3
>   set_scaling_to_map_size
>   temp_min_distance_group_placement 1
>   place_on_forest_zone
> }
>
> if EW_DARK
>   create_object EW_REVEALER
>   {
>     set_place_for_every_player
>     max_distance_to_players 0
>   }
> endif
>
> create_object TOWN_CENTER {
>   set_place_for_every_player
>   max_distance_to_players 0
>   actor_area 1040
>   actor_area_radius 40
> }
>
> /* more actor areas to avoid */
> create_object ONGRID_PLACEHOLDER_2 {
>   set_place_for_every_player
>   max_distance_to_players 0
>   actor_area 1014
>   actor_area_radius 14
>   set_gaia_object_only
> }
> create_object ONGRID_PLACEHOLDER_2 {
>   set_place_for_every_player
>   max_distance_to_players 0
>   actor_area 1018
>   actor_area_radius 18
>   set_gaia_object_only
> }
> create_object ONGRID_PLACEHOLDER_2 {
>   set_place_for_every_player
>   max_distance_to_players 0
>   actor_area 1020
>   actor_area_radius 20
>   set_gaia_object_only
> }
> create_object ONGRID_PLACEHOLDER_2 {
>   set_place_for_every_player
>   max_distance_to_players 0
>   actor_area 1022
>   actor_area_radius 22
>   set_gaia_object_only
> }
> create_object ONGRID_PLACEHOLDER_2 {
>   set_place_for_every_player
>   max_distance_to_players 0
>   actor_area 1026
>   actor_area_radius 26
>   set_gaia_object_only
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

```rms
if TINY_MAP  create_actor_area 60 60 1234 30
elseif SMALL_MAP create_actor_area 72 72 1234 36
elseif MEDIUM_MAP create_actor_area 84 84 1234 42
elseif LARGE_MAP create_actor_area 100 100 1234 50
elseif HUGE_MAP create_actor_area 110 110 1234 55
elseif GIGANTIC_MAP create_actor_area 120 120 1234 60
elseif LUDIKRIS_MAP create_actor_area 240 240 1234 120
endif
```

**2.** The `*/` at the end of this remark is missing, and the remark swallows what comes after it. A later `*/` does not save you, for remarks may stand inside one another, and each needs its own end.

```rms
/*
create_object DLC_AFRICANBUSH {
  number_of_groups 9320
  group_variance 3
  set_scaling_to_map_size
  temp_min_distance_group_placement 1
  place_on_forest_zone
}
*/
```

I have read it, not played it: generate it once and look. I take for granted that `PH_NEUTRAL_OFF`, `ONGRID_PLACEHOLDER_2` are defined in a part you did not send.

---

### 948

> **They ask:** Debug this piece of a random map script.
>
> ```rms
> <OBJECTS_GENERATION>
> /* near forage */
> create_object DLC_ORANGEBUSH {
>   number_of_objects 4
>   group_placement_radius 1
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 8
>   max_distance_to_players 11
>   set_circular_placement
>   min_distance_group_placement 3
>   avoid_forest_zone 2
>   avoid_actor_area 2009
> }
>
> /* near gold */
> create_object GOLD {
>   number_of_objects 4
>   number_of_groups 2
>   group_placement_radius 1
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 15
>   max_distance_to_players 10
>   set_circular_placement
>   min_distance_group_placement 3
>   max_distance_to_other_zones 4
>   temp_min_distance_group_placement 8
>   avoid_forest_zone 3
>   avoid_actor_area 6730
> }
> ```

**Vitruvius:** `GOLD` must lie at least 15 tiles from the players and at most 10. No tile does both, so none is placed. The two numbers have changed places.

Here it is as it should be:

```rms
create_object GOLD {
  number_of_objects 4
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

Nothing else here troubles me. Try it in the game.

---

### 949

> **They ask:** Only the wrong line and the right one, please.
>
> ```rms
> /* ****************************************************** */
> <TERRAIN_GENERATION>
> create_terrain PINE_FOREST
> {
>   land_percent 9
>   number_of_clumps 7
>   clumping_factor 25
>   spacing_to_other_terrain_types 5
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> /* PATCHES */
> create_terrain DIRT3
> {
>   base_terrain GRASS
>   number_of_clumps 5
>   spacing_to_other_terrain_types 0
>   land_percent 3
>   set_scale_by_groups
> }
>
> create_terrain GRASS3
> {
>   base_terrain GRSS
>   number_of_clumps 8
>   spacing_to_other_terrain_types 0
>   land_percent 8
>   set_scale_by_groups
> }
> ```

**Vitruvius:** Wrong:

```rms
base_terrain GRSS
```

Right:

```rms
base_terrain GRASS
```

`GRSS` is a slip for `GRASS`. Names must be right to the last letter, and the game gives no warning.

---

### 950

> **They ask:** I only changed a comment!
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DLC_FORESTDEAD
> {
> base_terrain ROAD
> number_of_tiles 84
> number_of_clumps 2
> spacing_to_other_terrain_types 1
> set_avoid_player_start_areas
> }
>
> create_terrain LAYER_A
> {
> base_terrain ROAD2
> land_percent 100
> number_of_clumps 100
> }
>
> create_terrain LAYER_A
> {
> base_terrain ROAD2
> land_percent 100
> number_of_clumps 100
> }
>
> create_terrain LAYER_A
> {
> base_terrain ROAD2
> land_percent 100
> number_of_clumps 100
> }
>
> create_terrain LAYER_A
> {
> base_terrain ROAD2
> land_percent 100
> number_of_clumps 100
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
> /* Additional player forests and lakes
>
> create_terrain ICE
> {
> base_terrain SNOW
> land_percent 1
> number_of_clumps 8
> spacing_to_other_terrain_types 4
> set_avoid_player_start_areas
> height_limits 7 7
> }
> ```

**Vitruvius:** This remark is never closed. To the game everything after `/*` is remark until its own `*/` comes, so the script after it is not read.

Here it is as it should be:

```rms
/* Additional player forests and lakes */
```

I found nothing else wrong in what you sent.

---

### 951

> **They ask:** I made a mess of this. What must I change?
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
> }
>
> create_object MAP_REVEALER
> {
>   Number_Of_Objects 1
>   number_of_groups 1
>   set_gaia_object_only
>   actor_area_to_place_in 34
>   actor_area 35
>   actor_area_radius 3
> }
>
> create_object STRANGETRADE
> {
>   number_of_objects 1
>   number_of_groups 1
>   set_gaia_object_only
>   actor_area_to_place_in 37
>   min_distance_group_placement 4
>   avoid_actor_area 2018
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** There is one `}` too many: the block of `create_object MAP_REVEALER` is already closed when it comes.

```rms
create_object MAP_REVEALER
{
  number_of_objects 1
  number_of_groups 1
  set_gaia_object_only
  actor_area_to_place_in 30
  actor_area 33
  actor_area_radius 3
}
```

**2.** `if STRANGEROOM` is opened and never closed: `endif` is missing. Without it the condition goes on, and where it is false the game skips far more than you meant.

```rms
create_object MAP_REVEALER
{
  number_of_objects 1
  number_of_groups 1
  set_gaia_object_only
  actor_area_to_place_in 34
  actor_area 37
if STRANGEROOM
  if MAPSIZE_TINY
  actor_area_radius 5
  elseif MAPSIZE_SMALL
  actor_area_radius 5
  else
  actor_area_radius 4
  endif
else
  actor_area_radius 2
endif
}
```

**3.** Commands are written in small letters only. `Number_Of_Objects` is not the same word as `number_of_objects`, so the game does not know it.

```rms
create_object MAP_REVEALER
{
  number_of_objects 1
  number_of_groups 1
  set_gaia_object_only
  actor_area_to_place_in 34
  actor_area 35
  actor_area_radius 3
}
```

**4.** A `}` has been lost at the end of `create_object STRANGETRADE`. Every `{` needs its partner, and here the next command begins while the block is still open.

```rms
create_object STRANGETRADE
{
  number_of_objects 1
  number_of_groups 1
  set_gaia_object_only
  actor_area_to_place_in 37
  min_distance_group_placement 4
  avoid_actor_area 2018
}
```

Nothing else here troubles me. Try it in the game. I take for granted that `STRANGETRADE` is defined in a part you did not send.

---

### 952

> **They ask:** This is out of a real map, and I spoiled it. Find out how.
>
> ```rms
> <OBJECTS_GENERATION>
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
> min_distance_group_placement 12
> terrain_to_place_on GRASS
> }
>
> create_object WOLF
> {
> number_of_groups 3
> number_of_objects 1
> set_loose_grouping
> set_scaling_to_map_size
> set_gaia_object_only
> temp_min_distance_group_placement 10
> min_distance_to_players 40
> }
>
> create_object RELIC
> {
> number_of_objects 5
> min_distance_to_players 25
> min_distance_group_placement 5
> temp_min_distance_group_placement 20
> }
>
>
> create_elevation 4
> {
> base_terrain GRASS
> number_of_clumps 10
> number_of_tiles 1000
> set_scale_by_groups
> set_scale_by_size
> }
> ```

**Vitruvius:** `create_elevation 4` has no business in the section before it. Its own heading, `<ELEVATION_GENERATION>`, has been lost.

The piece mended:

```rms
<ELEVATION_GENERATION>

create_elevation 4
{
base_terrain GRASS
number_of_clumps 10
number_of_tiles 1000
set_scale_by_groups
set_scale_by_size
}
```

The rest of the piece is sound. The game has the last word.

---

### 953

> **They ask:** Find the bug in this.
>
> ```rms
> <PLAYER_SETUP>
>   random_placement
>
> /* ****************************************************** */
>
> start_random
>   percent_chance 100 #define LR_HAMBURGER
> end_random
>
> if LR_HAMBURGER
>
> <LAND_GENERATION>
>
> base_terrain PALM_DESERT
>
> create_player_lands
> {
>      terrain_type GRASS
>      land_percent 100
>      base_size 9
>      border_fuzziness 100
>      clumping_factor 20
>      set_zone_by_team
> right_border 20
> bottom_border 20
> left_border 20
> top_border 20
>      other_zone_avoidance_distance 4
> }
>
> /* **************************************** */
> <TERRAIN_GENERATION>
>
> create_terrain WATER
> {
> base_terrain PALM_DESERT
> land_percent 100
> }
>
> create_terrain GRASS2
> {
> base_terrain WATER
> number_of_clumps 10
> spacing_to_other_terrain_types 9
> land_percent 60
> }
>
> create_terrain BAMBOO
> {
> base_terrain GRASS2
> number_of_clumps 100
> spacing_to_other_terrain_types 6
> land_percent 8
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
> spacing_to_other_terrain_types 3
> land_percent 20
> }
>
> endif
> ```

**Vitruvius:** I find no fault in it: every one of the 6 blocks is closed, each `if` has its `endif` and the lots are closed and make a full hundred, and every command is spelled rightly and stands where it belongs. So I change nothing. I will not invent a fault to please you.

---

### 954

> **They ask:** The name I defined is not known further down.
>
> ```rms
> <TERRAIN_GENERATION>
>   #const PLAYER_FOREST_AVOIDANCE_EXTERNAL 2
>   #const PLAYER_FOREST_MIN_HEIGHT 0
>   #const PLAYER_FOREST_MAX_HEIGHT 7
>   #const 0 PLAYER_FOREST_SPAWN_AVOIDANCE
>   #const PLAYER_FOREST_TEAM_DEDUCTION 0.68
>   #const PLAYER_FOREST_POND_TILES 8
>   #const PLAYER_FOREST_POND_CLUMPS 1
>
>   #include_drs includes/forest.inc
>
>   create_terrain SPAWN_TERRAIN
>   {
>     base_terrain SPAWN_PLACEHOLDER
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain SPAWN_TERRAIN
>   {
>     base_terrain SPAWN_PLACEHOLDER
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain SPAWN_TERRAIN
>   {
>     base_terrain SPAWN_PLACEHOLDER
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain SPAWN_TERRAIN
>   {
>     base_terrain SPAWN_PLACEHOLDER
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
> ```

**Vitruvius:** Name and number have changed places. First comes the name: `#const PLAYER_FOREST_SPAWN_AVOIDANCE 0`.

So it should stand:

```rms
#const PLAYER_FOREST_SPAWN_AVOIDANCE 0
```

The rest of the piece is sound. The game has the last word. I take for granted that `SPAWN_TERRAIN` is defined in a part you did not send.

---

### 955

> **They ask:** Only the wrong line and the right one, please.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain LAYER_B
> {
>   base_terrain LAYER_C
>   land_percent 100
>   number_of_clumps 1000
> }
>
> create_terrain LAYER_B
> {
>   base_terrain LAYER_C
>   land_percent 100
>   number_of_clumps 1000
> }
>
> create_terrain LAYER_C
> {
>   base_terrain LAYER_A
>   land_percent 18
>   number_of_clumps 34
>   spacing_to_other_terrain_types 0
>   terrain_mask 1
> }
>
> <ELEVATION_GENERATION>
>
> create_elevation 7
> {
>   base_terrain LAYER_C
>   number_of_clumps 999
>   number_of_tiles 99999
>   set_scale_by_groups
>   set_scale_by_size
>   spacing 3
> }
>
> <OBJECTS_GENERATION>
>
> #define GNR_NORMALTC
> #define GNR_STARTVILLS
> #define GNR_CLASSICSCOUT
>
> if TINY_MAP
> #define GNR_RELIC_EXTRAONE
> #const LAYER_D = 102
> #define GNR_RELIC_EXTRA_LAYERD
> else
> #define GNR_GIVERELICS
> #define GNR_RELICMODERN_MEDIUM
> endif
>
> #define GNR_REGICIDETOWER
>
> #define GNR_GIVEHERD_A
> #define GNR_GIVEHERD_B
>
> #define GNR_HERD4CLASSIC_A
> #define GNR_HERD33_B
> #define GNR_HERD_B_TIGHTGROUPING
> ```

**Vitruvius:** Wrong:

```rms
#const LAYER_D = 102
```

Right:

```rms
#const LAYER_D 102
```

`#const` takes no `=`. Only spaces stand between the name and its number.

---

### 956

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain MIDDLE_FOREST
>   {
>     base_terrain MIDDLE_TERRAIN
>     land_percent 1
>     number_of_clumps 6
>     set_scale_by_groups
>     set_avoid_player_start_areas
>     spacing_to_other_terrain_types 2
>     beach_terrain BEACH_TERRAIN
>   }
>
>   create_terrain MIDDLE_FOREST_VARIATION
>   {
>     base_terrain MIDDLE_FOREST
>     number_of_tiles 24
>     number_of_clumps 24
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
> }
> beach_terrain BEACH_TERRAIN
>
>   create_terrain WATER_MEDIUM
>   {
>     base_terrain WATER_SHALLOW
>     land_percent 1000
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 2
>     beach_terrain BEACH_TERRAIN
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>     base_terrain WATER_MEDIUM
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 1
>     beach_terrain BEACH_TERRAIN
>   }
>
>   create_terrain WATER_SHALLOW
>   {
>     base_terrin WATER_MEDIUM
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     beach_terrain BEACH_TERRAIN
>     terrain_mask 1
>   }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** The block of `create_terrain WATER_SHALLOW` is closed one line too early, and `beach_terrain BEACH_TERRAIN` is left outside. A setting counts only between the braces.

```rms
create_terrain WATER_SHALLOW
{
  base_terrain PLACEHOLDER_TERRAIN_A
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
  beach_terrain BEACH_TERRAIN
}
```

**2.** `land_percent 1000` is more than the whole map. The value goes from 0 to 100. I suppose a zero slipped in, and wrote 100; look whether that is what you wanted.

```rms
create_terrain WATER_MEDIUM
{
  base_terrain WATER_SHALLOW
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
  spacing_to_other_terrain_types 2
  beach_terrain BEACH_TERRAIN
}
```

**3.** In `create_terrain WATER_SHALLOW` the word `base_terrin` is misspelt. It should be `base_terrain`. There is no error message for this, so the line simply does nothing.

```rms
create_terrain WATER_SHALLOW
{
  base_terrain WATER_MEDIUM
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
  beach_terrain BEACH_TERRAIN
  terrain_mask 1
}
```

The rest of the piece is sound. The game has the last word. I take for granted that `MIDDLE_FOREST`, `MIDDLE_TERRAIN`, `BEACH_TERRAIN`, `MIDDLE_FOREST_VARIATION` are defined in a part you did not send.

---

### 957

> **They ask:** Tight or loose? I do not see what I get.
>
> ```rms
> <OBJECTS_GENERATION>
> /* extra stone */
> create_object STONE
> {
>     number_of_groups 9320
>   if TINY_MAP      number_of_objects 2
>   elseif SMALL_MAP  number_of_objects 3
>   elseif MEDIUM_MAP  number_of_objects 3
>   elseif LARGE_MAP  number_of_objects 4
>   else        number_of_objects 4
>   endif
>     group_placement_radius 2
>     set_tight_grouping
>     set_gaia_object_only
>     min_distance_to_players 36
>   set_circular_placement
>   min_distance_group_placement 4
>     temp_min_distance_group_placement 56
>   avoid_forest_zone 1
> }
>
> /* extra berries */
> create_object BERRY_TYPE
> {
>     number_of_groups 9320
>     number_of_objects 5
>   group_variance 1
>     group_placement_radius 2
>     set_tight_grouping
>   set_loose_grouping
>     set_gaia_object_only
>   min_distance_to_players 40
>   set_circular_placement
>   min_distance_group_placement 4
>     temp_min_distance_group_placement 70
>   avoid_forest_zone 1
> }
>
> /* scattered stragglers */
> create_object STRAGGLER_A
> {
>   number_of_objects 8
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 8
>   set_circular_placement
>   min_distance_group_placement 1
>   temp_min_distance_group_placement 12
>   avoid_forest_zone 1
> }
> create_object STRAGGLER_B
> {
>   number_of_objects 8
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 8
>   set_circular_placement
>   min_distance_group_placement 1
>   temp_min_distance_group_placement 12
>   avoid_forest_zone 1
> }
> create_object STRAGGLER_C
> {
>   number_of_objects 8
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 8
>   set_circular_placement
>   min_distance_group_placement 1
>   temp_min_distance_group_placement 12
>   avoid_forest_zone 1
> }
> ```

**Vitruvius:** `set_tight_grouping` and `set_loose_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_tight_grouping`, which stands first; if you want the other, change the word.

The piece mended:

```rms
create_object BERRY_TYPE
{
    number_of_groups 9320
    number_of_objects 5
  group_variance 1
    group_placement_radius 2
    set_tight_grouping
    set_gaia_object_only
  min_distance_to_players 40
  set_circular_placement
  min_distance_group_placement 4
    temp_min_distance_group_placement 70
  avoid_forest_zone 1
}
```

I found nothing else wrong in what you sent. I take for granted that `BERRY_TYPE`, `STRAGGLER_A`, `STRAGGLER_B`, `STRAGGLER_C` are defined in a part you did not send.

---

### 958

> **They ask:** Can you mend this?
>
> ```rms
> <TERRAIN_GENERATION>
> /* water */
> create_terrain MED_WATER
> {
>   base_terrain WATER
>   number_of_clumps 9320
>   spacing_to_other_terrain_types 1
>   land_percent 100
>   set_scale_by_groups
>   terrain_mask 2
> }
> create_terrain DEEP_WATER
> {
>   base_terrain MED_WATER
>   number_of_clumps 9320
>   spacing_to_other_terrain_types 2
>   land_percent 100
>   set_scale_by_groups
>   terrain_mask 1
> }
>
> create_terrain LAND_A
> {
>   base_terrain LEAF_TYPE
>   number_of_clumps 9320
>   land_percent 100
>   set_scale_by_groups
>   set_avoid_player_start_areas
> }
> /* this will be used by the connections to widen the clearings*/
> create_terrain PLACEHOLDER_TERRAIN
> {
>   base_terrain LEAF_TYPE
>   number_of_clumps 9320
>   land_percent 100
>   set_scale_by_groups
>   spacing_to_other_terrain_types 5
> }
>
> create_terrain LAND_A
> {
>   base_terrain LEAF_TYPE
>   number_of_clumps 9320
>   land_percent 100
>   set_scale_by_groups
> }
> create_terrain LAND_A
> {
>   base_terrain LEAF_TYPE
>   number_of_clumps 9320
>   land_percent 100
>   set_scale_by_groups
> }
>
> /* generate black-forest-like conditions */
> create_terrain FOREST_A
> {
>   base_terrain LAND_A
>   spacing_to_other_terrain_types 0
>   land_percent 100
>   number_of_clumps 9320
>   set_avoid_player_start_areas 17
>   set_scale_by_groups
> }
> ```

**Vitruvius:** Before `*/` a space is missing. The mark must stand alone, or the remark never ends.

The piece mended:

```rms
/* this will be used by the connections to widen the clearings */
```

Everything else may stay as it is. Generate the map and see. I take for granted that `LAND_A`, `LEAF_TYPE`, `FOREST_A` are defined in a part you did not send.

---

### 959

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DLC_RAINFOREST {
>   base_terrain GRASS
>   land_percent 8
>   number_of_clumps 15
>   set_scale_by_groups
>   set_avoid_player_start_areas
>   spacing_to_other_terrain_types 3
> }
>
> create_terrain DLC_JUNGLEGRASS {
>   base_terrain GRASS
>   land_percent 15
>   number_of_tiles 200
>   number_of_clumps 10
>   set_scale_by_groups
>   terrain_mask 1
> }
> create_terrain LEAVES {
>   base_terrain GRASS
>   land_percent 15
>   number_of_clumps 10
>   set_scale_by_groups
>   terrain_mask 1
> }
> create_terrain DLC_DRYGRASS {
>   base_terrain GRASS
>   land_percent 15
>   number_of_clumps
>   set_scale_by_groups
>   terrain_mask 1
> }
>
> <CONNECTION_GENERATION>
>
> create_connect_all_lands {
>   replace_terrain WATER SHALLOW
>
>   terrain_cost ICE 0
>   terrain_cost SNOW 0
>   terrain_cost WET_SAND 0
>   terrain_size WATER 1 0
> }
>
> create_connect_all_players_land {
>   replace_terrain WATER DLC_MANGROVESHALLOW
>
>   terrain_cost WET_GRAVEL 0
>   terrain_cost WATER 99999
>
>   terrain_size WATER 1 0
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `land_percent` and `number_of_tiles` exclude each other, and `create_terrain DLC_JUNGLEGRASS` has both. Keep one. I kept the percentage, for that grows with the size of the map.

```rms
create_terrain DLC_JUNGLEGRASS {
  base_terrain GRASS
  land_percent 15
  number_of_clumps 10
  set_scale_by_groups
  terrain_mask 1
}
```

**2.** The value after `number_of_clumps` is missing. A word that waits for a number may not stand alone. The number itself is lost, so 10 is my choice and not my knowledge.

```rms
create_terrain DLC_DRYGRASS {
  base_terrain GRASS
  land_percent 15
  number_of_clumps 10
  set_scale_by_groups
  terrain_mask 1
}
```

Everything else may stay as it is. Generate the map and see. I take for granted that `WET_SAND`, `WET_GRAVEL` are defined in a part you did not send.

---

### 960

> **They ask:** Read this and tell me what the game will stumble over.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain BASE_BLEND_C
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 600
>     number_of_clumps 32
>     clumping_factor -20
>     set_scale_by_groups
>     terrain_mask 1
>   }
>   if THEME_MEDI
>   else
>   create_terrain SNOW_LIGHT
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 2
>     number_of_clumps 12
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain SNOW_LIGHT
>   {
>     base_terrain MIDDLE_FOREST
>     land_percent 1
>     number_of_clumps 32
>     set_scale_by_groups
>     terrain_mask 1
>   }
>   endif
> <CONNECTION_GENERATION>
>   create_connect_all_lands
>   {
>     terrain_size BASE_TERRAIN 1000 0
>     terrain_size SPAWN_TERRAIN 1000 0
>
>     replace_terrain BEACH BEACH_TERRAIN
>     terrain_cost BEACH 1
>     terrain_size BEACH 1000 0
>   }
> ```

**Vitruvius:** `land_percent 600` is more than the whole map. The value goes from 0 to 100. I suppose a zero slipped in, and wrote 6; look whether that is what you wanted.

The piece mended:

```rms
create_terrain BASE_BLEND_C
{
  base_terrain BASE_TERRAIN
  land_percent 6
  number_of_clumps 32
  clumping_factor -20
  set_scale_by_groups
  terrain_mask 1
}
```

I found nothing else wrong in what you sent. I take for granted that `BASE_BLEND_C`, `BASE_TERRAIN`, `MIDDLE_FOREST`, `SPAWN_TERRAIN`, `BEACH_TERRAIN` are defined in a part you did not send.

---

### 961

> **They ask:** Everything below a comment is ignored.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DEEP_WATER { base_terrain WATER number_of_tiles 1200 number_of_clumps 3 set_scale_by_groups spacing_to_other_terrain_types 2 clumping_factor 25 }
> create_terrain SNOW { base_terrain DEEP_WATER land_percent 100 number_of_clumps 9320 clumping_factor 25 spacing_to_other_terrain_types 0 }
>
> /* now for a bit of mixing for asthetics
> create_terrain MED_WATER
> {
>   base_terrain WATER
>   land_percent 100
>   number_of_clumps 9320
>   spacing_to_other_terrain_types 1
> }
> create_terrain DEEP_WATER
> {
>   base_terrain MED_WATER
>   land_percent 100
>   number_of_clumps 9320
>   spacing_to_other_terrain_types 1
> }
>
> /* and finally some wood */
> create_terrain GRASS_SNOW
> {
>   base_terrain SNOW
>   land_percent 100
>   number_of_clumps 9320
>   spacing_to_other_terrain_types 3
> }
> create_terrain SNOW_FOREST
> {
>   base_terrain GRASS_SNOW
>   land_percent 100
>   number_of_clumps 9320
>   spacing_to_other_terrain_types 2
> }
> ```

**Vitruvius:** This remark is never closed. To the game everything after `/*` is remark until its own `*/` comes, so the script after it is not read.

Put this in its place:

```rms
/* now for a bit of mixing for asthetics */
```

Everything else may stay as it is. Generate the map and see.

---

### 962

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain SNOW_LIGHT
>   {
>   number_of_objects 5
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
>
>   create_terrain SNOW
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 4
>     number_of_clumps 16
>     set_scale_by_groups
> }
> terrain_mask 1
>
> <CONNECTION_GENERATION>
>   create_connect_all_lands
>   {
>     terrain_size BASE_TERRAIN 1000 0
>     terrain_size SPAWN_TERRAIN 1000 0
>
>     replace_terrain BACH BEACH_TERRAIN
>     terrain_cost BEACH 1
>     terrain_size BEACH 1000 0
>   }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `number_of_objects 5` has no meaning inside `create_terrain`. It belongs in `create_object`. Here the game passes over it, so I took it out.

```rms
create_terrain SNOW_LIGHT
{
  base_terrain SPAWN_TERRAIN
  land_percent 2
  number_of_clumps 32
  clumping_factor -5
  set_scale_by_groups
  terrain_mask 1
}
```

**2.** `terrain_mask 1` stands below the `}` of `create_terrain SNOW`, outside every block, and there it means nothing. It belongs inside.

```rms
create_terrain SNOW
{
  base_terrain BASE_TERRAIN
  land_percent 4
  number_of_clumps 16
  set_scale_by_groups
  terrain_mask 1
}
```

**3.** `BACH` is a slip for `BEACH`. Names must be right to the last letter, and the game gives no warning.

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

Everything else may stay as it is. Generate the map and see. I take for granted that `SPAWN_TERRAIN`, `BASE_TERRAIN`, `BEACH_TERRAIN` are defined in a part you did not send.

---

### 963

> **They ask:** One line here does nothing. Which?
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain BEACH_TERRAIN
>   {
>     base_terrain WATER_SHALLOW
>     land_percent 1
>     number_of_clumps 32
>     set_scale_by_groups
>     beach_terrain BEACH_TERRAIN
>   }
>
>   create_terrain WATER_SHALLOW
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
>     bae_terrain WATER_SHALLOW
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 1
>     beach_terrain BEACH_TERRAIN
>   }
>
>   create_terrain BEACH_TERRAIN
>   {
>     base_terrain WATER_SHALLOW
>     land_percent 1
>     number_of_clumps 32
>     set_scale_by_groups
>     beach_terrain BEACH_TERRAIN
>     terrain_mask 1
>   }
>
>   create_terrain WATER_SHALLOW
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
>     base_terrain WATER_SHALLOW
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 2
>     beach_terrain BEACH_TERRAIN
>   }
> ```

**Vitruvius:** In `create_terrain PLACEHOLDER_TERRAIN_A` the word `bae_terrain` is misspelt. It should be `base_terrain`. There is no error message for this, so the line simply does nothing.

So it should stand:

```rms
create_terrain PLACEHOLDER_TERRAIN_A
{
  base_terrain WATER_SHALLOW
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
  spacing_to_other_terrain_types 1
  beach_terrain BEACH_TERRAIN
}
```

Everything else may stay as it is. Generate the map and see. I take for granted that `BEACH_TERRAIN` is defined in a part you did not send.

---

### 964

> **They ask:** I think there is a mistake in this part. Where?
>
> ```rms
> <TERRAIN_GENERATION>
> /* Seasonal terrain mixing for land Decor */
> create_terrain LAYER_B
> {
>   base_terrain           LAYER_A      /* Terrain type to create new terrain from */
>   land_percent           12        /* How much LAYER_B is present on terrain in percent */
>   number_of_clumps         1024      /* Number of clumps to be created */
>   set_scale_by_groups                /* Scales clumps by map size */
>   terrain_mask           1        /* 1 - new terrain is masked over the base terrain and inherits its properties */
> }
> create_terrain LAYER_C
> {
>   base_terrain           LAYER_A      /* Terrain type to create new terrain from */
>   land_percent           8        /* How much LAYER_C is present on terrain in percent */
>   number_of_clumps         1024      /* Number of clumps to be created */
>   set_scale_by_groups                /* Scales clumps by map size */
>   terrain_mask           1        /* 1 - new terrain is masked over the base terrain and inherits its properties */
> }
> ```

**Vitruvius:** This piece is sound: every one of the 2 blocks is closed, and every command is spelled rightly and stands where it belongs. So I change nothing. I will not invent a fault to please you.

---

### 965

> **They ask:** Read this and tell me what the game will stumble over.
>
> > *[Map of 3,324 characters, whole in the lesson itself.]*

**Vitruvius:** The `end_random` that belongs to `start_random` is gone. Each `start_random` needs one after its last chance.

Mended:

```rms
create_land
{
  terrain_type GRASS3
  base_size 8
  number_of_tiles 600
  other_zone_avoidance_distance 0
  assign_to_player 4
  start_random
    percent_chance 33  zone 1
    percent_chance 33   zone 2
    percent_chance 34   zone 3
  end_random
}
```

Everything else may stay as it is. Generate the map and see.

---

### 966

> **They ask:** Please find the mistake.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object LEVIATHAN_WRECK
> {
> number_of_objects 1
> number_of_groups 1
> min_distance_group_placement 3
> temp_min_distance_group_placement 40
> terrain_to_place_on BEACH
> set_scaling_to_player_number
> min_distance_to_players 20
> set_gaia_object_only
> set_facet rnd(0,8)
> }
>
> create_object GREEK_ARMY_TENT
> {
> number_of_objects rnd(1, 4)
> number_of_groups 1
> temp_min_distance_group_placement 30
> min_distance_group_placement 2
> set_gaia_object_only
> set_gaia_unconvertible
> terrain_to_place_on GRASS
> set_scaling_to_player_number
> avoid_actor_area 85
> avoid_actor_area 95
> avoid_forest_zone 2
> }
>
> <CONNECTION_GENERATION>
>
> create_connect_all_lands
> {
> replace_terrain GRASS SHALLOW
> terrain_size GRASS 2 1
> }
> ```

**Vitruvius:** The game splits the script at every space, so `rnd(1, 4)` falls in two. Write it in one piece: `rnd(1,4)`.

Put this in its place:

```rms
create_object GREEK_ARMY_TENT
{
number_of_objects rnd(1,4)
number_of_groups 1
temp_min_distance_group_placement 30
min_distance_group_placement 2
set_gaia_object_only
set_gaia_unconvertible
terrain_to_place_on GRASS
set_scaling_to_player_number
avoid_actor_area 85
avoid_actor_area 95
avoid_forest_zone 2
}
```

I found nothing else wrong in what you sent. I take for granted that `LEVIATHAN_WRECK`, `GREEK_ARMY_TENT` are defined in a part you did not send.

---

### 967

> **They ask:** I made a mess of this. What must I change?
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
>   else if THEME_AUTUMN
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
>     land_percent 1000
>     number_of_clumps 512
>     set_scale_by_groups
>     height_limits 1 1
>     set_flat_terrain_only
>   }
>
>   create_terrain BASE_TERRAIN
>   {
>   min_distance_to_players 12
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

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

```rms
if THEME_AMERICAN
  color_correction CC_JUNGLE
elseif THEME_COLD
  color_correction CC_WINTER
elseif THEME_AFRICAN
  color_correction CC_DESERT
elseif THEME_EASTERN
  color_correction CC_DESERT
elseif THEME_TROPICAL
  color_correction CC_JUNGLE
elseif THEME_MANGROVE
  color_correction CC_JUNGLE
elseif THEME_AUTUMN
  color_correction CC_AUTUMN
elseif THEME_AUTUMN_COLD
  color_correction CC_WINTER
endif
```

**2.** `land_percent` and `number_of_tiles` exclude each other, and `create_terrain BASE_TERRAIN` has both. Keep one. I kept the percentage, for that grows with the size of the map.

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

**3.** A percentage cannot pass 100, and here it does. I took the zeros away, which leaves 100. If you meant another share, write that.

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

**4.** In `create_terrain BASE_TERRAIN` stands `min_distance_to_players 12`, a word for `create_object`. `create_terrain` does not know it.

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

Everything else may stay as it is. Generate the map and see. I take for granted that `BASE_TERRAIN`, `TOWN_PLACEHOLDER` are defined in a part you did not send.

---

### 968

> **They ask:** The word is spelled right, I checked it, and still it does nothing.
>
> ```rms
> <TERRAIN_GENERATION>
>   #include_drs includes/colour.inc
>   color_correction COLOUR_MOOD
>
>   create_terrain MOUNTAIN_TERRAIN { base_terrain BASE_TERRAIN land_percent 100 number_of_clumps 512 set_scale_by_groups height_limits 5 10 }
>   create_terrain MOUNTAIN_TERRAIN { base_terrain BASE_TERRAIN land_percent 100 number_of_clumps 512 set_scale_by_groups height_limits 5 10 }
>   create_terrain MOUNTAIN_TERRAIN { base_terrain BASE_TERRAIN land_percent 100 number_of_clumps 512 set_scale_by_groups height_limits 5 10 }
>   create_terrain MOUNTAIN_TERRAIN { base_terrain BASE_TERRAIN land_percent 100 number_of_clumps 512 set_scale_by_groups height_limits 5 10 }
>
>   create_terrain SNOW_STRONG
>   {
>     base_terrain MOUNTAIN_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     Height_Limits 7 10
>     terrain_mask 1
>   }
> ```

**Vitruvius:** `Height_Limits` has capitals, and this language tells large letters from small ones. Commands are written small: `height_limits`.

Mended:

```rms
create_terrain SNOW_STRONG
{
  base_terrain MOUNTAIN_TERRAIN
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
  height_limits 7 10
  terrain_mask 1
}
```

The rest of the piece is sound. The game has the last word. I take for granted that `MOUNTAIN_TERRAIN`, `BASE_TERRAIN` are defined in a part you did not send.

---

[Next page](wounds_v1_34.md)
