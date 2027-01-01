# Bug and cure: real maps, broken and mended, page 32 of 34

### 917

> **They ask:** How large will this get? I am confused by my own script.
>
> ```rms
> <LAND_GENERATION>
>   base_terrain EDGE_TERRAIN
>   enable_waves 0
>
>   if GIGANTIC_MAP
>     create_land
>     {
>       terrain_type RELIC_TERRAIN
>       number_of_tiles 0
>       base_size 0
>       land_position 50 50
>       land_id 420
>     }
>   endif
>
>   create_player_lands
>   {
>     terrain_type SLOPE_TERRAIN
>     land_percent 100
>
>     if LUDIKRIS_MAP
>       base_size 32
>     else
>       base_size 12
>     endif
>
>     if TINY_MAP
>       top_border 12
>       left_border 12
>       right_border 13
>       bottom_border 13
>     elseif SMALL_MAP
>       top_border 12
>       left_border 12
>       right_border 13
>       bottom_border 13
>     elseif MEDIUM_MAP
>       top_border 11
>       left_border 11
>       right_border 12
>       bottom_border 12
>     elseif LUDIKRIS_MAP
>       top_border 8
>       left_border 8
>       right_border 9
>       bottom_border 9
>     else
>       top_border 10
>       left_border 10
>       right_border 11
>       bottom_border 11
>     endif
>
>     other_zone_avoidance_distance 12
>
>     if TINY_MAP
>       circle_radius 30
>     elseif SMALL_MAP
>       circle_radius 30
>     elseif MEDIUM_MAP
>       circle_radius 31
>     elseif LARGE_MAP
>       circle_radius 33
>     elseif HUGE_MAP
>       circle_radius 34
>     elseif GIGANTIC_MAP
>       circle_radius 35
>     elseif LUDIKRIS_MAP
>       circle_radius 36
>     endif
>   }
>
> <ELEVATION_GENERATION>
>   create_elevation 3
>   {
>     base_terrain EDGE_TERRAIN
>     number_of_tiles 1000000
>     number_of_clumps 512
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
>
>   create_terrain SLOPE_TERRAIN
>   {
>     base_terrain EDGE_TERRAIN
>     land_percent 100
>   number_of_tiles 200
>     number_of_clumps 512
>     height_limits 0 2
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN
>   {
>     base_terrain SLOPE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     spacing_to_other_terrain_types 3
>   }
>
>   /* #define INDIVIDUAL_FORESTS */
>   #define DYNAMIC_SIZE
>   #define ENABLE_AVOIDANCE
>   #define AVOID_SPAWN
> ```

**Vitruvius:** You give the size of `create_terrain SLOPE_TERRAIN` twice, once in percent and once in tiles. Only one of them may stand there.

So it should stand:

```rms
create_terrain SLOPE_TERRAIN
{
  base_terrain EDGE_TERRAIN
  land_percent 100
  number_of_clumps 512
  height_limits 0 2
}
```

The rest is in order. I take for granted that `EDGE_TERRAIN`, `RELIC_TERRAIN`, `SLOPE_TERRAIN` are defined in a part you did not send.

---

### 918

> **They ask:** Tight or loose? I do not see what I get.
>
> ```rms
> <OBJECTS_GENERATION>
> if HIGH_GOLD
> create_object GOLD
> {
>   number_of_objects          10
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
> create_object GOLD
> {
>   number_of_objects          8
>   group_placement_radius     3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    18
>   max_distance_to_players    26
>   min_distance_group_placement  7
>   max_distance_to_other_zones  7
> }
>
> create_object GOLD
> {
>   number_of_objects          8
>   group_placement_radius     3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    25
>   max_distance_to_players    35
>   min_distance_group_placement  7
>   max_distance_to_other_zones  7
> }
> elseif LOW_GOLD
>
> create_object GOLD
> {
>   number_of_objects          4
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
> create_object GOLD
> {
>   number_of_objects          2
>   group_placement_radius     3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    18
>   max_distance_to_players    26
>   min_distance_group_placement  7
>   max_distance_to_other_zones  7
> }
>
> create_object GOLD
> {
>   number_of_objects          2
>   group_placement_radius     3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    25
>   max_distance_to_players    35
>   min_distance_group_placement  7
>   max_distance_to_other_zones  7
> }
> elseif MED_GOLD
>
> create_object GOLD
> {
>   number_of_objects          7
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
>   max_distance_to_other_zones  7
> }
>
> create_object GOLD
> {
>   number_of_objects          4
>   group_placement_radius     3
>   set_tight_grouping
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    25
>   max_distance_to_players    35
>   min_distance_group_placement  7
>   max_distance_to_other_zones  7
> }
> endif
> ```

**Vitruvius:** `set_tight_grouping` and `set_loose_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_tight_grouping`, which stands first; if you want the other, change the word.

Put this in its place:

```rms
create_object GOLD
{
  number_of_objects          4
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    25
  max_distance_to_players    35
  min_distance_group_placement  7
  max_distance_to_other_zones  7
}
```

I have read it, not played it: generate it once and look.

---

### 919

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <PLAYER_SETUP>
>   random_placement  // note this is only currently valid entry
>
> /* ****************************************************** */
> <LAND_GENERATION>
>
> base_terrain GRASS3
>
>   #define ALPINE_MAP
>
> create_land
> {
>   terrain_type                  WATER
>   land_percent                  100
>   left_border                   18
>   right_border                  18
>   Top_border                    18
>   bottom_border                 18
>  border_fuzziness                15
>  zone             20
> other_zone_avoidance_distance    6
> }
>
> create_player_lands
> {
>   land_id 6
>   terrain_type                   DIRT
> base_size                        8
> land_percent                     100
> left_border                       30
> right_border                      30
> top_border                        30
> bottom_border                     30
> border_fuzziness                 15
> clumping_factor                  15
> other_zone_avoidance_distance    20
> zone                             5
> }
>
>
> create_elevation              7
> {
>   base_terrain                GRASS3
>   number_of_clumps     14
>   number_of_tiles     2000
>   set_scale_by_groups
>   set_scale_by_size
> }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** That is a remark as C or XS writes it. Here only `/* ... */` is one, with spaces inside the marks.

```rms
/* note this is only currently valid entry */
```

**2.** Commands are written in small letters only. `Top_border` is not the same word as `top_border`, so the game does not know it.

```rms
create_land
{
  terrain_type                  WATER
  land_percent                  100
  left_border                   18
  right_border                  18
  top_border                    18
  bottom_border                 18
 border_fuzziness                15
 zone             20
other_zone_avoidance_distance    6
}
```

**3.** You gave the lands of the players a `land_id`. That cuts the tie between land and player, and `set_place_for_every_player` finds nobody. Take the line out.

```rms
create_player_lands
{
  terrain_type                   DIRT
base_size                        8
land_percent                     100
left_border                       30
right_border                      30
top_border                        30
bottom_border                     30
border_fuzziness                 15
clumping_factor                  15
other_zone_avoidance_distance    20
zone                             5
}
```

**4.** `create_elevation 7` has no business in the section before it. Its own heading, `<ELEVATION_GENERATION>`, has been lost.

```rms
<ELEVATION_GENERATION>

create_elevation              7
{
  base_terrain                GRASS3
  number_of_clumps     14
  number_of_tiles     2000
  set_scale_by_groups
  set_scale_by_size
}
```

I found nothing else wrong in what you sent.

---

### 920

> **They ask:** The first part works and the rest does not. Where is the break?
>
> ```rms
> <TERRAIN_GENERATION>
>
> create_terrain WATER
> {
>   base_terrain                   DLC_JUNGLEGRASS
>   land_percent      4
>   number_of_clumps               28
>   spacing_to_other_terrain_types 2
>   set_scale_by_groups
>
> if TINY_MAP
>
> #define BR_TINYMAP
>
> elseif SMALL_MAP
>
> #define BR_SMALLMAP
>
> elseif MEDIUM_MAP
>
> #define BR_MEDIUMMAP
>
> else
>
> #define BR_BIGGERMAP
>
> endif
>
> create_terrain DLC_JUNGLEGRASS
> {
>   base_terrain                   GRASS2
>   land_percent      100
>   number_of_clumps               100
>   terrain_mask 1
> }
>
> create_terrain DLC_RAINFOREST
> {
>   base_terrain                   DLC_JUNGLEGRASS
>   land_percent      7
>   number_of_clumps               14
>   spacing_to_other_terrain_types 2
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> ```

**Vitruvius:** `create_terrain WATER` has no closing `}`. That one sign keeps the commands apart.

Here it is as it should be:

```rms
create_terrain WATER
{
  base_terrain                   DLC_JUNGLEGRASS
  land_percent      4
  number_of_clumps               28
  spacing_to_other_terrain_types 2
  set_scale_by_groups
}
```

The rest of the piece is sound. The game has the last word.

---

### 921

> **They ask:** One of my settings is ignored, though it is spelled right.
>
> ```rms
> <TERRAIN_GENERATION>
> if DEATH_MATCH
> elseif INFINITE_RESOURCES
> else
>
>   if SNOW_ON
> create_terrain DLC_FORESTDEAD
>   elseif SNOW_OFF
> create_terrain DLC_FORESTAUTUMN
>   endif
> {
>   if SNOW_ON
> base_terrain SNOW
>   elseif SNOW_OFF
> base_terrain DLC_DRYGRASS
>   endif
> land_percent 2
> number_of_clumps 32
> spacing_to_other_terrain_types 2
> set_avoid_player_start_areas
> }
>
> endif
>
> if SNOW_ON
> create_terrain GRASS
> elseif SNOW_OFF
> create_terrain GRASS
> endif
> {
> if SNOW_ON
> base_terrain SNOW
> elseif SNOW_OFF
> base_terrain DLC_DRYGRASS
> endif
> land_percent 3
> number_of_clumps 8
> spacing_to_other_terrain_types 0
> set_avoid_player_start_areas
> height_limits 0 0
> terrain_mask 1
> }
>
> /*
>
> if SNOW_ON
> create_terrain ICE
> {
> base_terrain GRASS_SNOW
> land_percent 100
> number_of_clumps 1000
> spacing_to_other_terrain_types 2
> set_avoid_player_start_areas
> }
> endif
>
> if SNOW_ON
> create_terrain ICE
> {
> base_terrain GRASS_SNOW
> land_percent 100
> number_of_clumps 1000
> spacing_to_other_terrain_types 2
> set_avoid_player_start_areas
> }
> endif
>
> if SNOW_ON
> create_terrain ICE
> {
> base_terrain GRASS_SNOW
> land_percent 100
> number_of_clumps 1000
> spacing_to_other_terrain_types 2
> set_avoid_player_start_areas
> }
> endif
>
> */
>
> if SNOW_ON
> create_terrain DLC_FORESTDEAD
> elseif SNOW_OFF
> create_terrain DLC_FORESTAUTUMN
> endif
> {
> if SNOW_ON
> base_terrain DIRT3
> elseif SNOW_OFF
> base_terrain LEAVES
> endif
> land_percent 3
> number_of_clumps 180
> spacing_to_other_terrain_types 3
> set_avoid_player_start_areas
> }
>
> if SNOW_ON
> create_terrain GRASS
> elseif SNOW_OFF
> create_terrain DLC_DESERTGRAVEL
> endif
> {
> if SNOW_ON
> base_terrain SNOW
> elseif SNOW_OFF
> base_terrain DLC_DRYGRASS
> endif
> land_percent 7
> number_of_clumps 40
> spacing_to_other_terrain_types 4
> set_avoid_player_start_areas
> terrain_mask 1
> }
>
> if SNOW_ON
> create_terrain SNOW
> {
> base_terrain DIRT3
> land_percent 100
> number_of_clumps 100
> terrain_mask 1
> }
>
> create_terrain SNOW
> {
> base_terrain DIRT3
> land_percent 100
> number_of_clumps 100
> }
> terrain_mask 1
>
> create_terrain SNOW
> {
> base_terrain DIRT3
> land_percent 100
> number_of_clumps 100
> terrain_mask 1
> }
>
> create_terrain SNOW
> {
> base_terrain DIRT3
> land_percent 100
> number_of_clumps 100
> terrain_mask 1
> }
> endif
>
> if SNOW_ON
> color_correction CC_WINTER
> elseif SNOW_OFF
> color_correction CC_AUTUMN
> endif
>
> if SNOW_ON
> create_terrain ICE
> {
> base_terrain DLC_BOGLAND
> land_percent 100
> number_of_clumps 100
> }
>
> create_terrain ICE
> {
> base_terrain DLC_BOGLAND
> land_percent 100
> number_of_clumps 100
> }
> endif
> ```

**Vitruvius:** The block of `create_terrain SNOW` is closed one line too early, and `terrain_mask 1` is left outside. A setting counts only between the braces.

The piece mended:

```rms
create_terrain SNOW
{
base_terrain DIRT3
land_percent 100
number_of_clumps 100
terrain_mask 1
}
```

The rest is in order. I take for granted that `DLC_BOGLAND` is defined in a part you did not send.

---

### 922

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> /* ****************************************************** */
>
> /* Map by HJ */
>
> <LAND_GENERATION>
> base_terrain GRASS
>
> create_player_lands
> {
>   land_id 5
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
>
> <TERRAIN_GENERATION>
>
> /*BASE FOREST */
> create_terrain PINE_FOREST
> {
>   base_terrain GRASS2
>   land_percent 2
>   number_of_clumps 5
>   spacing_to_other_terrain_types 3
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> create_terrain FOREST
> {
>   base_terrain GRASS
>   spacing_to_other_terrain_types 4
>   land_percent 10
>   number_of_clumps 27
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> /* WATER */
> create_terrain MED_WATER
> {
>     base_terrain WATER
>     land_percent 2
>     number_of_clumps 10
>     spacing_to_other_terrain_types 2
>     set_scale_by_groups
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `land_id` inside `create_player_lands` is the cause. A land with an id no longer counts as the land of a player, so what is placed with `set_place_for_every_player` is not placed, the Town Centers too. Give ids only to lands made with `create_land`.

```rms
create_player_lands
{
  terrain_type GRASS2
  land_percent 10
  base_size 8
  border_fuzziness 10
  set_zone_by_team
  other_zone_avoidance_distance 1
}
```

**2.** Between `/*` and the first word a space is missing. Without it this is no remark to the game.

```rms
/* BASE FOREST */
```

I found nothing else wrong in what you sent.

---

### 923

> **They ask:** My random part has swallowed what comes after it.
>
> ```rms
> <OBJECTS_GENERATION>
> if ISLAND_DECENT
>
> create_object GOLD
> {
>   number_of_objects        5
> if LARGE_MAP
>   number_of_groups         3
> elseif HUGE_MAP
>   number_of_groups         4
> elseif GIGANTIC_MAP
>   number_of_groups         4
> else
>   number_of_groups         2
> endif
>
>   group_placement_radius      3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_group_placement  15
>   terrain_to_place_on GRASS
> }
> elseif ISLAND_BAD
>
> create_object GOLD
> {
>   number_of_objects        3
> if LARGE_MAP
>   number_of_groups         3
> elseif HUGE_MAP
>   number_of_groups         4
> elseif GIGANTIC_MAP
>   number_of_groups         4
> else
>   number_of_groups         2
> endif
>
>   group_placement_radius      3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_group_placement  15
>   terrain_to_place_on GRASS
> }
> endif
>
> start_random
> percent_chance 50 #define BERRY1
> percent_chance 50 #define BERRY2
> ```

**Vitruvius:** `start_random` is opened and never closed: `end_random` is missing. Without it the lots do not end where you meant.

Here it is as it should be:

```rms
start_random
percent_chance 50 #define BERRY1
percent_chance 50 #define BERRY2
end_random
```

Everything else may stay as it is. Generate the map and see.

---

### 924

> **They ask:** Find the bug in this.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object BLANKOBJECT
> {
>   number_of_objects 9999
>   set_gaia_object_only
>   actor_area 3522
>   actor_area_radius 2
>   actor_area_to_place_in 3521
>   temp_min_distance_group_placement 6
> }
>
> create_object BLANKOBJECT
> {
>   number_of_objects 9999
>   set_gaia_object_only
>   actor_area 3523
>   actor_area_radius 3
>   actor_area_to_place_in 3521
>   temp_min_distance_group_placement 6
> }
>
> create_object BLANKOBJECT
> {
>   number_of_objects 9999
>   set_gaia_object_only
>   actor_area 3524
>   actor_area_radius 6
>   actor_area_to_place_in 3521
>   temp_min_distance_group_placement 6
> }
>
> create_object STRANGETRADE
> {
>   number_of_objects 9999
>   set_gaia_object_only
>   actor_area_to_place_in 3522
>   temp_min_distance_group_placement 8
> }
>
> create_object GOODSIES
> {
>   number_of_objects 9999
>   set_gaia_object_only
>   actor_area_to_place_in 3523
>   avoid_actor_area 3522
>   temp_min_distance_group_placement 4
>   set_gaia_unconvertible
> }
>
> create_object DLC_KARAMBIT
> {
>   number_of_objects 9999
>   set_gaia_object_only
>   actor_area_to_place_in 3523
>   avoid_actor_area 3522
>   temp_min_distance_group_placement 3
>   set_gaia_unconvertible
> }
>
> create_object STABLE
> {
>   number_of_objects 9999
>   set_gaia_object_only
>   actor_area_to_place_in 3524
>   avoid_actor_area 3523
>   temp_min_distance_group_placement 20
>   min_distance_group_placement 5
> }
> ```

**Vitruvius:** Nothing is broken here: every one of the 7 blocks is closed, and every command is spelled rightly and stands where it belongs. I take for granted that `STRANGETRADE`, `GOODSIES` are defined in a part you did not send. So I change nothing. I will not invent a fault to please you.

---

### 925

> **They ask:** Do any of my settings contradict each other?
>
> ```rms
> <OBJECTS_GENERATION>
> /* far stone */
> create_object STONE {
>   number_of_objects 4
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 28
>   max_distance_to_players 29
>   set_circular_placement
>   min_distance_group_placement 4
>   avoid_forest_zone 2
>   avoid_actor_area 2001
>   avoid_actor_area 2002
>   avoid_actor_area 2003
>   avoid_actor_area 2004
>   actor_area 2005
>   actor_area_radius 10
> }
>
> /* starting sheep */
> create_object SHEEP {
>   number_of_objects 4
>   set_loose_grouping
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 4
>   max_distance_to_players 6
>   set_circular_placement
> }
>
> /* other sheep */
> create_object SHEEP {
>   number_of_objects 2
>   number_of_groups 2
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 16
>   max_distance_to_players 20
>   set_circular_placement
>   avoid_forest_zone 2
>   min_distance_group_placement 1
> }
>
> create_object BOAR {
>   number_of_groups 2
>   set_gaia_object_only
>   set_place_for_every_player
>   avoid_forest_zone 2
>   min_distance_to_players 16
>   max_distance_to_players 20
>   set_circular_placement
>   min_distance_group_placement 1
>   temp_min_distance_group_placement 6
> }
> ```

**Vitruvius:** `set_loose_grouping` and `set_tight_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_loose_grouping`, which stands first; if you want the other, change the word.

Mended:

```rms
create_object SHEEP {
  number_of_objects 4
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 6
  set_circular_placement
}
```

Everything else may stay as it is. Generate the map and see.

---

### 926

> **They ask:** What is wrong with my lots?
>
> ```rms
> <PLAYER_SETUP>
> /* ****************************************************** */
>
> #const ROCKS 40
> start random
> percent_chance 50
>     #define ALPINE
> percent_chance 50
>     #define DRY
> end_random
>
> if ALPINE
>   #const GROUND 9
>   #const WOODS1 19
>   #const WOODS2 18
>   #const PATCH1 3
>   #const PATCH2 0
> elseif DRY
>   #const GROUND 3
>   #const WOODS1 19
>   #const WOODS2 18
>   #const PATCH1 6
>   #const PATCH2 11
> endif
>
> <LAND_GENERATION>
> base_terrain ROCKS
> create_player_lands
> {
>   terrain_type GROUND
>   top_border 12
>   bottom_border 12
>   right_border 12
>   left_border  12
>   base_size 9
> }
>
> <ELEVATION_GENERATION>
> create_elevation 5
> {
>   base_terrain ROCKS
>   number_of_tiles 100000
>   number_of_clumps 100
> }
> create_elevation 2
> {
>   base_terrain GROUND
>   number_of_tiles 2500
>   number_of_clumps 24
>   set_scale_by_groups
> }
> ```

**Vitruvius:** `start random` must be one word: `start_random`. Cut in two, no lot begins here.

Put this in its place:

```rms
start_random
percent_chance 50
    #define ALPINE
percent_chance 50
    #define DRY
end_random
```

Nothing else here troubles me. Try it in the game.

---

### 927

> **They ask:** Give me a full list of what is broken, and the cure for each.
>
> ```rms
> <TERRAIN_GENERATION>
>
> create_terrain DLC_DESERTGRAVEL
> {
>   base_terrain DLC_MANGROVESHALLOW
>   land_percent 100
>   number_of_clumps 1000
> if TINY_MAP
>   spacing_to_other_terrain_types 12
> else if SMALL_MAP
>   spacing_to_other_terrain_types 17
> else
>   spacing_to_other_terrain_types 21
> endif
> }
>
> create_terrain WOODIES
> {
>   base_terrain LAYER_A
>   land_percent 12
>   number_of_clumps 24
>   set_scale_by_groups
>   spacing_to_other_terrain_types 3
>   set_avoid_player_start_areas
> }
>
> create_terrain VODA
> {
>   base_terrain DLC_MAGNROVESHALLOW
>   land_percent 2
>   number_of_clumps 24
>   spacing_to_other_terrain_types 2
> }
>
> create_terrain DESERT
> {
>   base_terrain DLC_DESERTGRAVEL
>   land_percent 100
>   number_of_clumps 1000
>   spacing_to_other_terrain_types 6
> }
>
> create_terrain DESERT
> {
>   base_terrain DLC_DESERTGRAVEL
>   land_percent 1000
>   number_of_clumps 1000
>   spacing_to_other_terrain_types 4
>   terrain_mask 2
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

```rms
create_terrain DLC_DESERTGRAVEL
{
  base_terrain DLC_MANGROVESHALLOW
  land_percent 100
  number_of_clumps 1000
if TINY_MAP
  spacing_to_other_terrain_types 12
elseif SMALL_MAP
  spacing_to_other_terrain_types 17
else
  spacing_to_other_terrain_types 21
endif
}
```

**2.** There is no `DLC_MAGNROVESHALLOW`. The name is `DLC_MANGROVESHALLOW`. The game does not complain of a name it does not know, so you only see it on the map.

```rms
create_terrain VODA
{
  base_terrain DLC_MANGROVESHALLOW
  land_percent 2
  number_of_clumps 24
  spacing_to_other_terrain_types 2
}
```

**3.** `land_percent 1000` is more than the whole map. The value goes from 0 to 100. I suppose a zero slipped in, and wrote 100; look whether that is what you wanted.

```rms
create_terrain DESERT
{
  base_terrain DLC_DESERTGRAVEL
  land_percent 100
  number_of_clumps 1000
  spacing_to_other_terrain_types 4
  terrain_mask 2
}
```

I have read it, not played it: generate it once and look.

---

### 928

> **They ask:** Are my chances right?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object BOAR
> {
> if PIGNORMAL
>    number_of_objects 2
> number_of_groups 1
> elseif PIGBAD
>    number_of_objects 1
> number_of_groups 1
> endif
>
> set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 22
> }
> if DEATH_MATCH #define APPLESROTTEN
> else
> start_random
> percent_chance 32 #define APPLESHUGE
> percent_chance 4 #define APPLESBIG
> percent_chance 10 #define APPLESCOOL
> percent_chance 34 #define APPLESNORMAL
> percent_chance 25 #define APPLESBAD
> percent_chance 15 #define APPLESTERRIBLE
> percent_chance 10 #define APPLESROTTEN
> end_random
>
> endif
>
> /* NEAR FORAGE */
>
> create_object FORAGE
> {
> if APPLESHUGE
>   number_of_objects 10
>   number_of_groups 1
> elseif APPLESBIG
>   number_of_objects 6
>   number_of_groups 1
> elseif APPLESCOOL
>   number_of_objects 8
>   number_of_groups 1
> elseif APPLESNORMAL
>   number_of_objects 7
>   number_of_groups 1
> elseif APPLESBAD
>   number_of_objects 4
>   number_of_groups 1
> elseif APPLESTERRIBLE
>   number_of_objects 2
>   number_of_groups 1
> elseif APPLESROTTEN
>   number_of_objects 0
>   number_of_groups 0
> endif
>
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 8
>   max_distance_to_players 18
>   min_distance_group_placement 6
>   max_distance_to_other_zones  7
> }
> if DEATH_MATCH #define GOLDLIKESHIT
> else
> start_random
> percent_chance 5 #define GOLDENOUGH
> percent_chance 25 #define GOLDGOOD
> percent_chance 25 #define GOLDNOTSOGOOD
> percent_chance 25 #define GOLDTOOLITTLE
> percent_chance 15 #define GOLDALMOSTGONE
> percent_chance 5 #define RANOUTOFGOLDDAMMIT
> end_random
>
> endif
> ```

**Vitruvius:** The chances add up to 130. Only the first 99 count, so what stands last is drawn less often than you wrote, or never. Together they should make 100, so I lowered the first of them.

Here it is as it should be:

```rms
start_random
percent_chance 2 #define APPLESHUGE
percent_chance 4 #define APPLESBIG
percent_chance 10 #define APPLESCOOL
percent_chance 34 #define APPLESNORMAL
percent_chance 25 #define APPLESBAD
percent_chance 15 #define APPLESTERRIBLE
percent_chance 10 #define APPLESROTTEN
end_random
```

I have read it, not played it: generate it once and look.

---

### 929

> **They ask:** Short answer: which line, and what should it be?
>
> ```rms
> <OBJECTS_GENERATION>
> /* Relics per map - could be placed later as well */
> /* On island style maps, place relics per player instead, to ensure fair distribution */
> create_object RELIC
> {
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
>   min_distance_to_players 25
>   set_circular_placement
>   avoid_forest_zone 2
>   avoid_cliff_zone 3
>   min_distance_group_placement 1
> }
>
> /* Berries */
> if DEATH_MATCH
> elseif EMPIRE_WARS /* in this case we already placed them */
> else
> create_object FORAGE
> {
>   number_of_objects 6
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   find_closest
>   avoid_actor_area 6009
>   actor_area 14
>   actor_area_radius 4
>   min_distance_group_placement 2
>   avoid_forest_zone 4
>   avoid_cliff_zone 3
> }
> endif
>
> /* Primary Gold Mine */
> if INFINITE_RESOURCES
> elseif EMPIRE_WARS /* in this case we already placed it */
> else
> create_object GOLD
> {
>   number_of_objects rnd(6, 9)
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   find_closest
>   avoid_actor_area 6009
>   max_distance_to_other_zones 7
>   avoid_cliff_zone 3
>   actor_area 12
>   avoid_forest_zone 2
>   actor_area 12
>   actor_area_radius 5
>   avoid_actor_area 14
>   min_distance_group_placement 2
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

### 930

> **They ask:** check this please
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
>   percent_chance 50
> #define SCANDIROTATE_LEFT
>   percent_chance 50
> #define SCANDIROTATE_RIGHT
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

**Vitruvius:** The `end_random` that belongs to `start_random` is gone. Each `start_random` needs one after its last chance.

Put this in its place:

```rms
start_random
  percent_chance 50
#define SCANDIROTATE_LEFT
  percent_chance 50
#define SCANDIROTATE_RIGHT
end_random
```

I found nothing else wrong in what you sent.

---

### 931

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <PLAYER_SETUP>
> if HUGE_MAP
>     override_map_size 252
> endif
> if LARGE_MAP
>     override_map_size 220
> endif
> if MEDIUM_MAP
>     override_map_size 200
> endif
>
> <LAND_GENERATION>
>
> base_terrain DIRT2
>
> create_land
> {
> terrain_type DLC_ROADGRAVEL
> land_percent 100
> land_position 50 50
> land_id 1
> clumping_factor 35
> other_zone_avoidance_distance 1
> }
>
> create_player_lands
> {
> terrain_type DIRT2
> circle_radius 43 1
> if TINY_MAP
>   base_size 15
>   land_percent 32
> elseif SMALL_MAP
>   base_size 15
>   land_percent 35
>   circle_radius 43 0
> elseif MEDIUM_MAP
>   base_size 17
>   land_percent 35
>   circle_radius 44 1
> elseif LARGE_MAP
>   base_size 19
>   land_percent 40
>   circle_radius 45 0
> elseif HUGE_MAP
>   base_size 21
>   land_percent 50
>   circle_radius 47 0
> else
>   base_size 21
>   land_percent 45
>   circle_radius 48 0
> endif
>
> base_elevation 1
> clumping_factor 20
> other_zone_avoidance_distance 26
> if FIXED_POSITIONS
>   set_zone_by_team
> else
> border_fuzziness 100
>
> }
> <TERRAIN_GENERATION>
>
> create_terrain DESERT
> {
> base_terrain DLC_ROADGRAVEL
> land_percent 99
> set_avoid_player_start_areas
> }
>
> create_terrain DLC_ROADGRAVEL
> {
> base_terrain DESERT
> land_percent 100
>   number_of_tiles 400
> number_of_clumps 9999
> clumping_factor 5
> set_avoid_player_start_areas
> spacing_to_other_terrain_types 1
> }
>
> if DEATH_MATCH
> elseif INFINITE_RESOURCES
> else
>   create_terrain WOODIES
>   {
>   base_terrain DIRT2
>   number_of_tiles 170
>   number_of_clumps 20
>   set_scale_by_groups
>   set_avoid_player_start_areas
>   spacing_to_other_terrain_types 1
>   }
>   create_terrain WOODIES_B
>   {
>   number_of_objects 5
>   base_terrain DIRT2
>   if TINY_MAP
>     number_of_tiles 50
>   elseif MEDIUM_MAP
>     number_of_tiles 70
>   else
>     number_of_tiles 120
>   endif
>   number_of_clumps 10
>   clumping_factor 20
>   }
> endif
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** The `endif` that belongs to `if FIXED_POSITIONS` is gone. Each `if` needs one, however many `elseif` stand between.

```rms
create_player_lands
{
terrain_type DIRT2
circle_radius 43 1
if TINY_MAP
  base_size 15
  land_percent 32
elseif SMALL_MAP
  base_size 15
  land_percent 35
  circle_radius 43 0
elseif MEDIUM_MAP
  base_size 17
  land_percent 35
  circle_radius 44 1
elseif LARGE_MAP
  base_size 19
  land_percent 40
  circle_radius 45 0
elseif HUGE_MAP
  base_size 21
  land_percent 50
  circle_radius 47 0
else
  base_size 21
  land_percent 45
  circle_radius 48 0
endif

base_elevation 1
clumping_factor 20
other_zone_avoidance_distance 26
if FIXED_POSITIONS
  set_zone_by_team
else
endif
border_fuzziness 100

}
```

**2.** `land_percent` and `number_of_tiles` exclude each other, and `create_terrain DLC_ROADGRAVEL` has both. Keep one. I kept the percentage, for that grows with the size of the map.

```rms
create_terrain DLC_ROADGRAVEL
{
base_terrain DESERT
land_percent 100
number_of_clumps 9999
clumping_factor 5
set_avoid_player_start_areas
spacing_to_other_terrain_types 1
}
```

**3.** In `create_terrain WOODIES_B` stands `number_of_objects 5`, a word for `create_object`. `create_terrain` does not know it.

```rms
create_terrain WOODIES_B
{
base_terrain DIRT2
if TINY_MAP
  number_of_tiles 50
elseif MEDIUM_MAP
  number_of_tiles 70
else
  number_of_tiles 120
endif
number_of_clumps 10
clumping_factor 20
}
```

Nothing else here troubles me. Try it in the game.

---

### 932

> **They ask:** Look at my numbers, please. Is one impossible?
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
>   land_percent                   1000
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

**Vitruvius:** `land_percent 1000` is more than the whole map. The value goes from 0 to 100. I suppose a zero slipped in, and wrote 100; look whether that is what you wanted.

So it should stand:

```rms
create_terrain DIRT4
endif
{
  base_terrain                   LEAVES
  land_percent                   100
  number_of_clumps               10000
}
```

The rest of the piece is sound. The game has the last word. I take for granted that `SAVANNAH`, `DIRT4` are defined in a part you did not send.

---

### 933

> **They ask:** Is anything wrong here?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain LAYER_B
> {
> base_terrain DIRT2
> land_percent 20
> number_of_clumps 100
> terrain_mask 2
> }
> create_terrain DLC_DESERTGRAVEL
> {
> base_terrain DLC_ROADGRAVEL
> land_percent 100
> number_of_clumps 9999
> height_limits 1 1
> }
> create_terrain LAYER_C
> {
> base_terrain DLC_ROADGRAVEL
> land_percent 5
> set_scale_by_groups
> number_of_clumps 50
> set_avoid_player_start_areas 30
> }
> create_terrain DIRT
> {
> base_terrain DLC_ROADGRAVEL
> land_percent 5
> set_scale_by_groups
> number_of_clumps 50
> }
> create_terrain DLC_MOORLAND
> {
> base_terrain DLC_ROADGRAVEL
> land_percent 5
> set_scale_by_groups
> number_of_clumps 50
> }
> create_terrain GRAVEL
> {
> base_terrain DLC_ROADGRAVEL
> land_percent 5
> set_scale_by_groups
> number_of_clumps 50
> }
> <OBJECTS_GENERATION>
>
> create_object FORTIFIED_WALL
> {
> number_of_objects 9999
> terrain_to_place_on DESERT
> set_gaia_object_only
> set_gaia_unconvertible
> actor_area 5
> actor_area_radius 5
> }
>
> #define GNR_NORMALTC
> ```

**Vitruvius:** Nothing is broken here: every one of the 7 blocks is closed, and every command is spelled rightly and stands where it belongs. I take for granted that `DLC_MOORLAND`, `GRAVEL` are defined in a part you did not send. If the map still misbehaves, the cause lies in another part: send me that one too.

---

### 934

> **They ask:** Debug this piece of a random map script.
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
> elseif HUGE_MAP create_actor_area 110 110 1234 55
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
> */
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
> /* more actor areas to avoid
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

**Vitruvius:** This remark is never closed. To the game everything after `/*` is remark until its own `*/` comes, so the script after it is not read.

Mended:

```rms
/* more actor areas to avoid */
```

I have read it, not played it: generate it once and look. I take for granted that `PH_NEUTRAL_OFF`, `ONGRID_PLACEHOLDER_2` are defined in a part you did not send.

---

### 935

> **They ask:** Short answer: which line, and what should it be?
>
> ```rms
> <LAND_GENERATION>
> create_player_lands
> {
>   terrain_type GRASS2
>   land_percent 15
>   Base_Size 8
>   border_fuzziness 20
>   clumping_factor 20
> top_border 2
> bottom_border 2
> left_border 2
> right_border 2
> other_zone_avoidance_distance 6
> }
>
> create_player_lands
> {
>   terrain_type GRASS2
>   land_percent 15
>   base_size 8
>   border_fuzziness 20
>   clumping_factor 20
> top_border 2
> bottom_border 2
> left_border 2
> right_border 2
> other_zone_avoidance_distance 6
> }
>
> /* ****************************************************** */
> <TERRAIN_GENERATION>
>
> create_terrain PINE_FOREST
> {
>   base_terrain GRASS2
>   land_percent 3
>   number_of_clumps 5
>   clumping_factor 15
>   spacing_to_other_terrain_types 0
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> ```

**Vitruvius:** Wrong:

```rms
Base_Size 8
```

Right:

```rms
base_size 8
```

`Base_Size` has capitals, and this language tells large letters from small ones. Commands are written small: `base_size`.

---

### 936

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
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
>   create_terrain OUTSIDE_TERRAIN
>   {
>     base_terrain OUTSIDE_RING
>     land_percent 100
>     number_of_clumps
>     spacing_to_other_terrain_types 1
>   }
>
>   create_terrain OUTSIDE_FOREST
>   {
>     baset_errain OUTSIDE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     spacing_to_other_terrain_types 2
>   }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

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

**2.** `number_of_clumps` stands there without its number. It needs one. Which you had, I cannot see; I wrote 512, so change it if you meant another.

```rms
create_terrain OUTSIDE_TERRAIN
{
  base_terrain OUTSIDE_RING
  land_percent 100
  number_of_clumps 512
  spacing_to_other_terrain_types 1
}
```

**3.** `baset_errain` is no command; the name is `base_terrain`. The game says nothing about it: it passes over the word, and the setting is lost.

```rms
create_terrain OUTSIDE_FOREST
{
  base_terrain OUTSIDE_TERRAIN
  land_percent 100
  number_of_clumps 512
  spacing_to_other_terrain_types 2
}
```

The rest is in order. I take for granted that `OUTSIDE_TERRAIN`, `OUTSIDE_RING`, `OUTSIDE_FOREST` are defined in a part you did not send.

---

### 937

> **They ask:** One of my settings is ignored, though it is spelled right.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain BASE_BLEND_C
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 4
>     number_of_clumps 24
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain BASE_BLEND_D
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 6
>     number_of_clumps 16
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain BASE_BLEND_C
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 2
>     number_of_clumps 32
>     set_scale_by_groups
> }
> terrain_mask 1
>
>   create_terrain BASE_BLEND_D
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 2
>     number_of_clumps 24
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain SPAWN_FOREST
>   {
>     base_terrain SPAWN_TERRAIN
>     number_of_tiles (256 * PLAYER_COUNT)
>     number_of_clumps (12 * PLAYER_COUNT)
>     set_avoid_player_start_areas
>     spacing_to_other_terrain_types 6
>     terrain_mask 2
>   }
> ```

**Vitruvius:** The block of `create_terrain BASE_BLEND_C` is closed one line too early, and `terrain_mask 1` is left outside. A setting counts only between the braces.

Put this in its place:

```rms
create_terrain BASE_BLEND_C
{
  base_terrain BASE_TERRAIN
  land_percent 2
  number_of_clumps 32
  set_scale_by_groups
  terrain_mask 1
}
```

I have read it, not played it: generate it once and look. I take for granted that `BASE_BLEND_C`, `BASE_TERRAIN`, `BASE_BLEND_D`, `SPAWN_FOREST`, `SPAWN_TERRAIN` are defined in a part you did not send.

---

### 938

> **They ask:** Tight or loose? I do not see what I get.
>
> ```rms
> <OBJECTS_GENERATION>
> /* Stuff to hunt. */
>
> create_object WOLF
> {
>   number_of_objects          2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_group_placement 12
>   min_distance_to_players    18
>   max_distance_to_players    40
> }
>
> /* Bad guys.  Leave them off if you want a rushing map. */
>
> /* RESOURCES BY MAP */
>
> if LARGE_MAP
> create_object DEER
> {
>   number_of_groups           1
>   number_of_objects          5
>   group_placement_radius     3
>   set_tight_grouping
>   set_loose_grouping
>   set_gaia_object_only
>   min_distance_to_players       40
>   max_distance_to_players       120
>   min_distance_group_placement  7
> }
> endif
> ```

**Vitruvius:** `set_tight_grouping` and `set_loose_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_tight_grouping`, which stands first; if you want the other, change the word.

Put this in its place:

```rms
create_object DEER
{
  number_of_groups           1
  number_of_objects          5
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players       40
  max_distance_to_players       120
  min_distance_group_placement  7
}
```

I have read it, not played it: generate it once and look.

---

### 939

> **They ask:** There are several mistakes in here. Find them all.
>
> > *[Map of 4,567 characters, whole in the lesson itself.]*

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `start random` must be one word: `start_random`. Cut in two, no lot begins here.

```rms
start_random
percent_chance 50
#const HUNTABLE 1019
percent_chance 50
#const HUNTABLE 1026
end_random
```

**2.** The `#` is missing. Without it `const` is no word of this language, and the name gets no number.

```rms
#const KERICEK 1059
```

I have read it, not played it: generate it once and look. I take for granted that `DIRT4`, `SAVANNAH` are defined in a part you did not send.

---

### 940

> **They ask:** Did I define this rightly?
>
> > *[Map of 4,555 characters, whole in the lesson itself.]*

**Vitruvius:** Name and number have changed places. First comes the name: `#const REED_TREE 1350`.

So it should stand:

```rms
#const REED_TREE 1350
```

Everything else may stay as it is. Generate the map and see.

---

### 941

> **They ask:** Something in here is broken.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object DEER
> {
>    number_of_objects 4
>    number_of_groups 999
>    set_loose_grouping
>    set_gaia_object_only
> temp_min_distance_group_placement 22
>   avoid_forest_zone 1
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
>   avoid_forest_zone 1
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
>   set_gaia_object_only
> temp_min_distance_group_placement 25
>   max_distance_to_other_zones 3
>   avoid_forest_zone 1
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
>   temp_min_distance_group_placement 50
>   avoid_forest_zone 1
> }
>
> create_object FORAGE
> {
>   number_of_groups 999
>   number_of_objects 4
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
> temp_min_distance_group_placement 60
>   max_distance_to_other_zones 3
>   avoid_forest_zone 1
> }
>
> create_object OAKTREE
> {
>    number_of_objects 4
>    number_of_groups 999
>    set_loose_grouping
>    set_gaia_object_only
> temp_min_distance_group_placement 35
>   avoid_actor_area 66
>   avoid_actor_area 67
>   avoid_forest_zone 2
> }
>
> create_object TREE_I
> {
>    number_of_objects 1
>    number_of_groups 6
> terrain_to_place_on DIRT2
> temp_min_distance_group_placement 14
>   avoid_actor_area 66
>   avoid_actor_area 67
>   avoid_forest_zone 2
> }
>
> create_object TREE_F
> {
>    number_of_objects 1
>    number_of_groups 6
> terrain_to_place_on DIRT2
> temp_min_distance_group_placement 14
>   avoid_actor_area 66
>   avoid_actor_area 67
>   avoid_forest_zone 2
> }
> ```

**Vitruvius:** `set_tight grouping` must be one word: `set_tight_grouping`. Cut in two, it is no command, and the setting is lost.

Put this in its place:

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
  avoid_forest_zone 1
  actor_area 66
  actor_area_radius 3
}
```

The rest is in order.

---

### 942

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <OBJECTS_GENERATION>
> /* MEDIUM GOLD */
> create_object GOLD
> {
>   number_of_objects          4
>   group_placement_radius     3
>   set_tight_grouping
>   set_place_for_every_player
>   min_distance_to_players    18
>   max_distance_to_players    26
>   min_distance_group_placement  5
>   max_distance_to_other_zones  7
> }
>
> /*FAR GOLD */
> create_object GOLD
> {
>   number_of_objects          4
>   number_of_groups           1
>   group_placement_radius     3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players       25
>   max_distance_to_players       35
>   min_distance_group_placement  5
>   max_distance_to_other_zones  7
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `set_gaia_object_only` is missing. No player can own GOLD, so `set_place_for_every_player` needs it beside it, or nothing is placed.

```rms
create_object GOLD
{
  number_of_objects          4
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    18
  max_distance_to_players    26
  min_distance_group_placement  5
  max_distance_to_other_zones  7
}
```

**2.** `/*` sticks to the word behind it. The game splits the script at spaces, so it does not see the mark, and reads your remark as commands.

```rms
/* FAR GOLD */
```

I found nothing else wrong in what you sent.

---

### 943

> **They ask:** Since my last change everyone starts with nothing.
>
> > *[Map of 4,607 characters, whole in the lesson itself.]*

**Vitruvius:** You gave the lands of the players a `land_id`. That cuts the tie between land and player, and `set_place_for_every_player` finds nobody. Take the line out.

Here it is as it should be:

```rms
create_player_lands
{
  terrain_type DLC_JUNGLELEAVES
  land_percent 100
  base_size 12
  border_fuzziness                   15
  clumping_factor 15
  left_border 3
  right_border 3
  top_border 3
  bottom_border 3
  set_zone_by_team
  other_zone_avoidance_distance 24
}
```

The rest of the piece is sound. The game has the last word.

---

### 944

> **They ask:** I think there is a mistake in this part. Where?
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
> random_placement #define GIGA_PACK6 #define REVERSE_ARENA
>
> /* ****************************************************** */
>
> <LAND_GENERATION>
> base_terrain GRASS3
>
> create_land {
>   terrain_type BAMBOO
>   land_percent 99
>   left_border 15
>   bottom_border 15
>   top_border 15
>   right_border 15
> }
>
> create_land {
>   terrain_type DESERT
>   land_percent 99
>   left_border 30
>   right_border 30
>   bottom_border 30
>   top_border 30
>   other_zone_avoidance_distance 13
> }
> ```

**Vitruvius:** I find no fault in it: every one of the 2 blocks is closed, and every command is spelled rightly and stands where it belongs. Whether it plays well is another question, and that one the game must answer.

---

### 945

> **They ask:** Is my comment style correct?
>
> ```rms
> <OBJECTS_GENERATION>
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
>     min_distance_to_players 9
>     max_distance_to_players 11
>     set_circular_placement
>     min_distance_group_placement 2
>     find_closest_to_map_center
>   }
> endif
>
> if LUDIKRIS_MAP
> create_object RELIC {
>   number_of_objects 250
>   min_distance_to_players 40
>   temp_min_distance_group_placement 110
>   min_distance_group_placement 1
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
>   temp_min_distance_group_placement 20
>   min_distance_group_placement 1
> }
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
>
> // near gold
> create_object GOLD {
>   number_of_objects 7
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 16
>   set_circular_placement
>   min_distance_group_placement 4
>   avoid_forest_zone 3
>   actor_area 2001
>   actor_area_radius 10
> }
>
> /* medium gold */
> create_object GOLD {
>   number_of_objects 4
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 13
>   max_distance_to_players 17
>   set_circular_placement
>   min_distance_group_placement 4
>   avoid_forest_zone 2
>   avoid_actor_area 2001
>   actor_area 2002
>   actor_area_radius 10
> }
> ```

**Vitruvius:** That is a remark as C or XS writes it. Here only `/* ... */` is one, with spaces inside the marks.

Mended:

```rms
/* near gold */
```

Everything else may stay as it is. Generate the map and see.

---

[Next page](wounds_v1_33.md)
