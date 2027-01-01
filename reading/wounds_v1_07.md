# Bug and cure: real maps, broken and mended, page 7 of 35

### 192

> **They ask:** Something in here is broken.
>
> ```rms
> <OBJECTS_GENERATION>
> if HIGH_FOOD
> create_object DEER
> {
>    number_of_objects 8
>    group_variance 1
>    set_loose_grouping
>    set_gaia_object_only
>    set_place_for_every_player
>    min_distance_to_players    19
> }
> elseif LOW_FOOD
> create_object DEER
> {
>    number_of_objects 2
>    group_variance 1
>    set_loose_grouping
>    set_gaia_object_only
>    set_place_for_every_player
>    min_distance_to_players    19
> }
> elseif MED_FOOD
> create_object DEER
> {
>    number_of_objects 4
>    group_variance 1
>    set_loose_grouping
>    set_gaia_object_only
>    set_place_for_every_player
>    min_distance_to_players    19
> }
> endif
>
> create_object OAKTREE
> {
>   number_of_objects          15
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players    8
> }
>
> create_object PINETREE
> {
>   number_of_objects          15
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players    8
> }
>
> if HIGH_FOOD
> create_object TUNA
> {
>   number_of_objects                   10
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones         4
> }
> create_object SNAPPER
> {
>   number_of_objects                   10
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones         4
> }
> create_object SHORE_FISH
> {
>   number_of_objects                   25
>   set_scaling_to_map_size
>   min_distance_group_placement         3
>   set_gaia_object_only
> }
> elseif LOW_FOOD
> create_object TUNA
> {
>   number_of_objects                   2
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones         4
> }
> create_object SNAPPER
> {
>   number_of_objects                   2
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones         4
> }
> create_object SHORE_FISH
> {
>   number_of_objects                   4
>   set_scaling_to_map_size
>   min_distance_group_placement         3
>   set_gaia_object_only
> }
> elseif MED_FOOD
> create_object TUNA
> {
>   number_of_objects                   5
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones         4
> }
> create_object SNAPPER
> {
>   number_of_objects                   5
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones         4
> }
> create_object SHORE_FISH
> {
>   number_of_objects                   12
>   set_scaling_to_map_size
>   min_distance_group_placement         3
>   set_gaia_object_only
> }
> endif
>
> /* ****************************************************** */
>
>
> create_elevation        7
> {
>   base_terrain                GRASS
>   number_of_clumps     14
>   number_of_tiles     3000
>   set_scale_by_groups
>   set_scale_by_size
> }
>
> <CLIFF_GENERATION>
>
> min_number_of_cliffs 5
> max_number_of_cliffs 8
> min_length_of_cliff  4
> max_length_of_cliff  10
> cliff_curliness      10
> min_distance_cliffs  3
> ```

**Vitruvius:** The heading `<ELEVATION_GENERATION>` is missing before `create_elevation 7`. Each command belongs to its section, and without the heading this one stands in the section above.

Mended:

```rms
<ELEVATION_GENERATION>

create_elevation        7
{
  base_terrain                GRASS
  number_of_clumps     14
  number_of_tiles     3000
  set_scale_by_groups
  set_scale_by_size
}
```

Everything else may stay as it is. Generate the map and see.

---

### 193

> **They ask:** Please check this before I share the map.
>
> ```rms
> <TERRAIN_GENERATION>
>
>   color_correction  CC_DESERT
>
> create_terrain SNOW
> {
>   base_terrain                   LEAVES
>   if LUDIKRIS_MAP
>   spacing_to_other_terrain_types 27
>   else
>   spacing_to_other_terrain_types 9
>   endif
>   land_percent                   100
>   number_of_clumps               100
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> create_terrain DEEP_WATER
> {
>   base_terrain                   SNOW
>   spacing_to_other_terrain_types 2
>   land_percent                   100
>   number_of_clumps               100
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> #const DRAGONFOREST 48
> ```

**Vitruvius:** Nothing is broken here: every one of the 2 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. If the map still misbehaves, the cause lies in another part: send me that one too.

---

### 194

> **They ask:** One of my settings is ignored, though it is spelled right.
>
> ```rms
> <TERRAIN_GENERATION>
>    create_terrain GRASS
> {
>   base_terrain                   ROAD
>   number_of_clumps               1000
> }
> land_percent                   100
>
>    create_terrain DIRT3
> {
>   base_terrain                   SNOW
>   number_of_clumps               24
>   spacing_to_other_terrain_types 0
>   land_percent                   rnd(2,6)
>   set_scale_by_size
> terrain_mask 1
> }
>
>    create_terrain GRASS3
> {
>   base_terrain                   SNOW
>   number_of_clumps               24
>   spacing_to_other_terrain_types 0
>   land_percent                   rnd(2,6)
>   set_scale_by_size
> terrain_mask 1
> }
>
> color_correction  CC_WINTER
>
> <OBJECTS_GENERATION>
>
> #define GNR_NORMALTC
> #define GNR_STARTVILLS
> #define GNR_CLASSICSCOUT
>
> #define GNR_GIVERELICS
>
> #define GNR_RELICMODERN_MEDIUM
>
> #define GNR_REGICIDECLASSIC
>
> #define GNR_STARTINGGOLD
> #define GNR_STARTINGSTONE
>
> #define GNR_STARTGOLD744CL
> #define GNR_STARTSTONE54CL
> ```

**Vitruvius:** The block of `create_terrain GRASS` is closed one line too early, and `land_percent                   100` is left outside. A setting counts only between the braces.

Mended:

```rms
create_terrain GRASS
{
  base_terrain                   ROAD
  number_of_clumps               1000
  land_percent                   100
}
```

Nothing else here troubles me. Try it in the game.

---

### 195

> **They ask:** Only the wrong line and the right one, please.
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
>   number_of_objects                   rnd(2, 5)
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones         4
> }
> else
> create_object DORADO
> {
>   number_of_objects                   2
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones         4
> }
> create_object TUNA
> {
>   number_of_objects                  3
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
> endif
> ```

**Vitruvius:** Wrong:

```rms
number_of_objects rnd(2, 5)
```

Right:

```rms
number_of_objects rnd(2,5)
```

The game splits the script at every space, so `rnd(2, 5)` falls in two. Write it in one piece: `rnd(2,5)`.

---

### 196

> **They ask:** Give me a full list of what is broken, and the cure for each.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain GRASS2
> {
>   base_terrain                   ROAD
>   land_percent                   100
>   number_of_clumps               100
> }
>
> create_terrain GRASS2
> {
>   base_terrain                   ROAD
>   land_percent                   100
>   number_of_clumps               100
> }
>
> create_terrain JUNGLE
> {
>   base_terrain                   GRASS2
>   spacing_to_other_terrain_types 1
>   land_percent                   3
>   number_of_clumps               7
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> create_terrain DLC_JUNGLEGRASS
> {
>   Base_terrain                   GRASS2
>   land_percent                   6
>   number_of_clumps               19
>   terrain_mask 1
> }
>
> #const 50 ACCACIA_FOREST
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `Base_terrain` has capitals, and this language tells large letters from small ones. Commands are written small: `base_terrain`.

```rms
create_terrain DLC_JUNGLEGRASS
{
  base_terrain                   GRASS2
  land_percent                   6
  number_of_clumps               19
  terrain_mask 1
}
```

**2.** Name and number have changed places. First comes the name: `#const ACCACIA_FOREST 50`.

```rms
#const ACCACIA_FOREST 50
```

The rest is in order.

---

### 197

> **They ask:** Is every line here in its right place?
>
> > *[Map of 3,084 characters, whole in the lesson itself.]*

**Vitruvius:** `number_of_clumps 6` has no meaning inside `create_object`. It belongs in `create_terrain` or `create_elevation`. Here the game passes over it, so I took it out.

Put this in its place:

```rms
create_object GOLD
{
  if EXTRA_LOW_RANDOM_GOLD
     number_of_groups           1
     number_of_objects          4
     group_variance             1
     group_placement_radius     2
  elseif LOW_RANDOM_GOLD
     number_of_groups           2
     number_of_objects          4
     group_variance             1
     group_placement_radius     1
  elseif STANDARD_RANDOM_GOLD
     number_of_groups           3
     number_of_objects          4
     group_variance             1
     group_placement_radius     2
  elseif HIGH_RANDOM_GOLD
     number_of_groups           4
     number_of_objects          4
     group_variance             1
     group_placement_radius     2
  elseif EXTRA_HIGH_RANDOM_GOLD
     number_of_groups           5
     number_of_objects          4
     group_variance             1
     group_placement_radius     2
  endif
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players       40
  min_distance_group_placement  14
}
```

The rest of the piece is sound. The game has the last word.

---

### 198

> **They ask:** Debug this piece of a random map script.
>
> ```rms
> <LAND_GENERATION>
> create_land { number_of_tiles 0 base_size 2 land_position 28 65 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
> create_land { number_of_tiles 0 base_size 2 land_position 27 63 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
> create_land { number_of_tiles 0 base_size 2 land_position 26 62 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
> create_land { number_of_tiles 0 base_size 2 land_position 26 61 terrain_type DLC_RCOK base_elevation 2 land_id 1337 }
> create_land { number_of_tiles 0 base_size 2 land_position 25 59 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
> create_land { number_of_tiles 0 base_size 2 land_position 25 58 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
> create_land { number_of_tiles 0 base_size 2 land_position 25 57 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
> ```

**Vitruvius:** `DLC_RCOK` is a slip for `DLC_ROCK`. Names must be right to the last letter, and the game gives no warning.

Mended:

```rms
create_land { number_of_tiles 0 base_size 2 land_position 26 61 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
```

Everything else may stay as it is. Generate the map and see.

---

### 199

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object STONE
> {
>   number_of_groups 2
>   number_of_objects 4
>   group_variance 1
>   set_tight_grouping
>   set_gaia_object_only
>   place_on_specific_land_id 26
>   min_distance_group_placement 6
>   avoid_forest_zone 1
> }
>
> create_object GOLD
> {
>   number_of_groups 2
>   number_of_objects 5
>   group_variance 1
>   set_tight_grouping
>   set_gaia_object_only
>   place_on_specific_land_id 27
>   min_distance_group_placement 6
>   avoid_forest_zone 1
> }
>
> create_object STONE
> {
>   number_of_groups 2
>   number_of_objects 4
>   group_variance 1
>   set_tight_grouping
>   set_loose_grouping
>   set_gaia_object_only
>   place_on_specific_land_id 27
>   min_distance_group_placement 6
>   avoid_forest_zone 1
> }
>
> /* =================================================================================================== */
> /* scatter resources evenly across the map - with reduced spacing compared to to default DE, because there are forests in the way */
>
> // extra gold
> create_object GOLD
> {
>     number_of_groups 9320
>   if TINY_MAP      number_of_objects 3
>   elseif SMALL_MAP  number_of_objects 3
>   elseif MEDIUM_MAP  number_of_objects 4
>   elseif LARGE_MAP  number_of_objects 4
>   else        number_of_objects 4
>   endif
>     group_placement_radius 2
>     set_tight grouping
>     set_gaia_object_only
>     min_distance_to_players 36
>   set_circular_placement
>   min_distance_group_placement 4
>     temp_min_distance_group_placement 46
>   avoid_forest_zone 1
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `set_tight_grouping` and `set_loose_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_tight_grouping`, which stands first; if you want the other, change the word.

```rms
create_object STONE
{
  number_of_groups 2
  number_of_objects 4
  group_variance 1
  set_tight_grouping
  set_gaia_object_only
  place_on_specific_land_id 27
  min_distance_group_placement 6
  avoid_forest_zone 1
}
```

**2.** That is a remark as C or XS writes it. Here only `/* ... */` is one, with spaces inside the marks.

```rms
/* extra gold */
```

**3.** `set_tight grouping` must be one word: `set_tight_grouping`. Cut in two, it is no command, and the setting is lost.

```rms
create_object GOLD
{
    number_of_groups 9320
  if TINY_MAP      number_of_objects 3
  elseif SMALL_MAP  number_of_objects 3
  elseif MEDIUM_MAP  number_of_objects 4
  elseif LARGE_MAP  number_of_objects 4
  else        number_of_objects 4
  endif
    group_placement_radius 2
    set_tight_grouping
    set_gaia_object_only
    min_distance_to_players 36
  set_circular_placement
  min_distance_group_placement 4
    temp_min_distance_group_placement 46
  avoid_forest_zone 1
}
```

The rest is in order.

---

### 200

> **They ask:** I ask for STONE for every player, and nobody gets any.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object STONE
> {
>   number_of_objects 4
>   group_placement_radius 3
>   set_tight_grouping
>   set_place_for_every_player
>   min_distance_to_players 16
>   find_closest
>   avoid_actor_area 6015
>   min_distance_group_placement 3
>   max_distance_to_other_zones 7
>   avoid_forest_zone 1
>   avoid_cliff_zone 3
>   actor_area 65
>   actor_area_radius 5
>     avoid_actor_area 14 /* berries */
>     avoid_actor_area 1400
>     avoid_actor_area 12 /* Primary gold, only use if no ew */
>     avoid_actor_area 61 /* medium gold */
>     avoid_actor_area 62 /* far gold */
>     avoid_actor_area 63 /* near stone */
> }
>
> /* Animals */
> if DEATH_MATCH
> else
> create_object DLC_PIG
> {
>   number_of_objects 4
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 7
>   set_circular_placement
>   find_closest
>   avoid_forest_zone 2
>   avoid_cliff_zone 3
> }
>
> create_object DLC_GOOSE
> {
>    number_of_objects 2
>    number_of_groups 8
>    set_loose_grouping
>    set_gaia_object_only
>    set_place_for_every_player
>    min_distance_to_players 14
>    max_distance_to_players 30
>    set_circular_placement
>    temp_min_distance_group_placement 8
> }
>
> endif
>
> create_object DLC_STORK
> {
>   number_of_objects 6
>   set_scaling_to_map_size
> }
> ```

**Vitruvius:** For things that belong to nobody, such as STONE, `set_place_for_every_player` works only together with `set_gaia_object_only`. That line is gone.

So it should stand:

```rms
create_object STONE
{
  number_of_objects 4
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 16
  find_closest
  avoid_actor_area 6015
  min_distance_group_placement 3
  max_distance_to_other_zones 7
  avoid_forest_zone 1
  avoid_cliff_zone 3
  actor_area 65
  actor_area_radius 5
    avoid_actor_area 14 /* berries */
    avoid_actor_area 1400
    avoid_actor_area 12 /* Primary gold, only use if no ew */
    avoid_actor_area 61 /* medium gold */
    avoid_actor_area 62 /* far gold */
    avoid_actor_area 63 /* near stone */
}
```

The rest is in order.

---

### 201

> **They ask:** I pasted something and now the script is not read properly.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DEEP_WATER
> {
> base_terrain MED_WATER
> land_percent 100
> number_of_clumps 999
> if GIGANTIC_MAP
> spacing_to_other_terrain_types 3
> elseif HUGE_MAP
> spacing_to_other_terrain_types 3
> elseif LARGE_MAP
> spacing_to_other_terrain_types 3
> elseif MEDIUM_MAP
> spacing_to_other_terrain_types 2
> elseif SMALL_MAP
> spacing_to_other_terrain_types 2
> elseif TINY_MAP
> spacing_to_other_terrain_types 2
> endif
>
> }
> create_terrain DLC_BLACK
> {
> base_terrain DEEP_WATER
> land_percent 100
> number_of_clumps 999
> if GIGANTIC_MAP
> spacing_to_other_terrain_types 3
> elseif HUGE_MAP
> spacing_to_other_terrain_types 3
> elseif LARGE_MAP
> spacing_to_other_terrain_types 3
> elseif MEDIUM_MAP
> spacing_to_other_terrain_types 2
> elseif SMALL_MAP
> spacing_to_other_terrain_types 2
> elseif TINY_MAP
> spacing_to_other_terrain_types 2
> endif
> }
> }
> ```

**Vitruvius:** After `create_terrain DLC_BLACK` stands a second `}` that closes nothing. Take it out.

The piece mended:

```rms
create_terrain DLC_BLACK
{
base_terrain DEEP_WATER
land_percent 100
number_of_clumps 999
if GIGANTIC_MAP
spacing_to_other_terrain_types 3
elseif HUGE_MAP
spacing_to_other_terrain_types 3
elseif LARGE_MAP
spacing_to_other_terrain_types 3
elseif MEDIUM_MAP
spacing_to_other_terrain_types 2
elseif SMALL_MAP
spacing_to_other_terrain_types 2
elseif TINY_MAP
spacing_to_other_terrain_types 2
endif
}
```

I have read it, not played it: generate it once and look.

---

### 202

> **They ask:** Give me a full list of what is broken, and the cure for each.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain LEAVES { base_terrain GRASS land_percent 1 spacing_to_other_terrain_types 4 }
> create_terrain MEDITERRANEAN_FOREST { base_terrain LEAVES land_percent 100 number_of_clumps spacing_to_other_terrain_types 0 }
> create_terrain LEAVES { base_terrain GRASS land_percent 1 spacing_to_other_terrain_types 4 }
> create_terrain MEDITERRANEAN_FOREST { base_terrain LEAVES land_percent 100 number_of_clumps 9320 spacing_to_other_terrain_types 0 }
> create_terrain LEAVES { base_terrain GRASS land_percent 1 spacing_to_other_terrain_types 4 }
> create_terrain MEDITERRANEAN_FOREST { base_terrain LEAVES land_percent 100 number_of_clumps 9320 spacing_to_other_terrain_types 0 }
> create_terrain LEAVES { base_terrain GRASS land_percent 1 spacing_to_other_terrain_types 4 }
> create_terrain MEDITERRANEAN_FOREST { base_terrain LEAVES land_percent 100 number_of_clumps 9320 spaing_to_other_terrain_types 0 }
> create_terrain LEAVES { base_terrain GRASS land_percent 1 spacing_to_other_terrain_types 4 }
> create_terrain MEDITERRANEAN_FOREST { base_terrain LEAVES land_percent 100 Number_Of_Clumps 9320 spacing_to_other_terrain_types 0 }
> create_terrain LEAVS { base_terrain GRASS land_percent 1 spacing_to_other_terrain_types 4 }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** `number_of_clumps` stands there without its number. It needs one. Which you had, I cannot see; I wrote 9320, so change it if you meant another.

```rms
create_terrain MEDITERRANEAN_FOREST { base_terrain LEAVES land_percent 100 number_of_clumps 9320 spacing_to_other_terrain_types 0 }
```

**2.** `spaing_to_other_terrain_types` is no command; the name is `spacing_to_other_terrain_types`. The game says nothing about it: it passes over the word, and the setting is lost.

```rms
create_terrain MEDITERRANEAN_FOREST { base_terrain LEAVES land_percent 100 number_of_clumps 9320 spacing_to_other_terrain_types 0 }
```

**3.** Commands are written in small letters only. `Number_Of_Clumps` is not the same word as `number_of_clumps`, so the game does not know it.

```rms
create_terrain MEDITERRANEAN_FOREST { base_terrain LEAVES land_percent 100 number_of_clumps 9320 spacing_to_other_terrain_types 0 }
```

**4.** `LEAVS` is a slip for `LEAVES`. Names must be right to the last letter, and the game gives no warning.

```rms
create_terrain LEAVES { base_terrain GRASS land_percent 1 spacing_to_other_terrain_types 4 }
```

The rest is in order.

---

### 203

> **They ask:** check this please
>
> ```rms
> <OBJECTS_GENERATION>
> create_object DEER {
>   start random
>     percent_chance 50  number_of_objects 4
>     percent_chance 50  number_of_objects 3
>   end_random
>   number_of_groups 1
>   group_placement_radius 3
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   avoid_forest_zone 2
>   min_distance_to_players 16
>   max_distance_to_players 18
>   min_distance_group_placement 1
>   avoid_actor_area 11 /* forage */
> }
>
> /* personal stragglers */
> create_object STRAGGLER_A {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 4
>   max_distance_to_players 5
>   set_circular_placement
>   min_distance_group_placement 1
> }
> create_object STRAGGLER_B {
>   number_of_objects 3
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 8
>   set_circular_placement
>   min_distance_group_placement 1
> }
> ```

**Vitruvius:** `start random` must be one word: `start_random`. Cut in two, no lot begins here.

So it should stand:

```rms
create_object DEER {
  start_random
    percent_chance 50  number_of_objects 4
    percent_chance 50  number_of_objects 3
  end_random
  number_of_groups 1
  group_placement_radius 3
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  avoid_forest_zone 2
  min_distance_to_players 16
  max_distance_to_players 18
  min_distance_group_placement 1
  avoid_actor_area 11 /* forage */
}
```

The rest is in order. I take for granted that `STRAGGLER_A`, `STRAGGLER_B` are defined in a part you did not send.

---

### 204

> **They ask:** Find the bug in this.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DIRT
> {
>   base_terrain                   DESERT
>   land_percent                   100
>   number_of_clumps               100
>   terrain_mask 1
> }
>
> create_terrain DIRT
> {
>   base_terrain                   DESERT
>   land_percent                   100
>   number_of_clumps               100
>   terrain_mask 1
> }
>
> create_terrain DESERT
> {
>   base_terrain                   ROAD
>   land_percent                   100
>   number_of_clumps               100
> }
>
> create_terrain DESERT
> {
>   base_terrain                   ROAD
>   land_percent                   100
>   number_of_clumps               100
> }
>
> create_terrain ROAD
> {
>   base_terrain                   GRASS2
>   spacing_to_other_terrain_types 3
>   land_percent                   100
>   number_of_clumps               100
> }
> ```

**Vitruvius:** This piece is sound: every one of the 5 blocks is closed, and every command is spelled rightly and stands where it belongs. If the map still misbehaves, the cause lies in another part: send me that one too.

---

### 205

> **They ask:** Can you mend this?
>
> ```rms
> <OBJECTS_GENERATION>
> /* forage - one less than usual because of the fish */
> create_object DLC_ORANGEBUSH {
>   number_of_objects 5
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 9
>   max_distance_to_players 13
>   set_circular_placement
>   min_distance_group_placement 4
>   avoid_forest_zone 2
>   avoid_actor_area 1
> }
>
> /* straggler trees */
> create_object DLC_DRAGONTREE {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 4
>   max_distance_to_players 5
>   set_circular_placement
>   min_distance_group_placement 1
> }
> create_object DLC_DRAGONTREE {
>   number_of_objects 3
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 8
>   set_circular_placement
>   min_distance_group_placement 1
> }
>
> /* near gold */
> create_object GOLD {
>   number_of_objects 7
>   group_placement_radius 3
>   set_tight_grouping
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 16
>   set_circular_placement
>   min_distance_group_placement 4
>   max_distance_to_other_zones 4
>   avoid_forest_zone 3
> }
> ```

**Vitruvius:** For things that belong to nobody, such as GOLD, `set_place_for_every_player` works only together with `set_gaia_object_only`. That line is gone.

Put this in its place:

```rms
create_object GOLD {
  number_of_objects 7
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 16
  set_circular_placement
  min_distance_group_placement 4
  max_distance_to_other_zones 4
  avoid_forest_zone 3
}
```

The rest is in order.

---

### 206

> **They ask:** The RELIC near each town is missing.
>
> ```rms
> <OBJECTS_GENERATION>
> if 2_PLAYER_GAME
>
> #define ATACAMA_PERPLAYERRELIC
>
> else
>
> #define ATACAMA_PERMAPRELIC
>
> endif
>
> #define GNR_REGICIDECLASSIC
> #define GNR_6KER
>
> #define GNR_SPLITSTARTGOLDS
> #define GNR_SPLITSTARTSTONES
> #define GNR_HUNTABLE_AVOID_BERRIES
>
> #define GNR_STARTINGGOLD
> #define GNR_STARTINGSTONE
>
> #define GNR_STARTGOLD744CL
> #define GNR_STARTSTONE54CL
>
> #define GNR_FARGORIG_GIVE
> #define GNR_FARSORIG_GIVE
>
> #define GNR_FARGORIG_TYPE7
> #define GNR_FARSORIG_TYPE7
>
> #define GNR_GIVEHERD_A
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
> /* #define GNR_MAPSTRAGGLE */
>
> #include_drs GeneratingObjects.inc
>
> if ATACAMA_PERPLAYERRELIC
>
> create_object RELIC
> {
>   number_of_objects 1
>   terrain_to_place_on LAYER_C
>   set_gaia_object_only
>   min_distance_group_placement 2
>   min_distance_to_players 32
>   place_on_forest_zone
> }
>
> create_object RELIC
> {
>   number_of_objects 1
>   number_of_groups 2
>   terrain_to_place_on LAYER_B
>   min_distance_group_placement 28
>   temp_min_distance_group_placement 35
>   min_distance_to_players rnd(32,42)
>   find_closest
>   set_place_for_every_player
> }
>
> elseif ATACAMA_PERMAPRELIC
>
> create_object RELIC
> {
>   if TINY_MAP
>    number_of_objects            5
>    temp_min_distance_group_placement 35
>   elseif SMALL_MAP
>    number_of_objects            5
>    temp_min_distance_group_placement 38
>   elseif MEDIUM_MAP
>    number_of_objects            5
>    temp_min_distance_group_placement 38
>   elseif LARGE_MAP
>    number_of_objects            7
>    temp_min_distance_group_placement 48
>   elseif HUGE_MAP
>    number_of_objects            8
>    temp_min_distance_group_placement 52
>   else
>    number_of_objects            999
>    temp_min_distance_group_placement 52
>   endif
>    set_gaia_object_only
>    min_distance_group_placement 6
>    min_distance_to_players     35
> }
>
> endif
>
> <ELEVATION_GENERATION>
>
> #define GNRELEV_HEIGHT02
> #define GNRELEV_INTENSITY_F
> #define GNRELEV_LAY_B
>
> #include_drs GeneratingElevation.inc
> ```

**Vitruvius:** For things that belong to nobody, such as RELIC, `set_place_for_every_player` works only together with `set_gaia_object_only`. That line is gone.

Mended:

```rms
create_object RELIC
{
  number_of_objects 1
  number_of_groups 2
  terrain_to_place_on LAYER_B
  set_gaia_object_only
  min_distance_group_placement 28
  temp_min_distance_group_placement 35
  min_distance_to_players rnd(32,42)
  find_closest
  set_place_for_every_player
}
```

I found nothing else wrong in what you sent.

---

### 207

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> <LAND_GENERATION>
>   base_terrain BASE_FOREST
>
>   if KING_OT_HILL
>     #define MIDDLE_LAND
>   elseif CAPTURE_THE_RELIC
>     #define MIDDLE_LAND
>
>   create_land
>   {
>     terrain_type BASE_FOREST
>     land_percent 0
>     base_size 0
>     land_position 50 50
>     land_id 420
>   }
>
>   create_player_lands
>   {
>   land_id 3
>     terrain_type SPAWN_PLACEHOLDER
>     land_percent 44
>     base_size 14
>     set_circular_base
>     clumping_factor 2
>     other_zone_avoidance_distance 6
>   }
>
> <ELEVATION_GENERATION>
>   create_elevation 3
>   {
>     enable_balanced_elevation
>     base_terrain SPAWN_PLACEHOLDER
>
>     number_of_tiles (32 * MAPSCALE_AREA)
>     number_of_clumps (4 * MAPSCALE_AREA)
>   }
>
>   create_elevation 7
>   {
>     enable_balanced_elevation
>     base_terrain BASE_FOREST
>
>     number_of_tiles (1024 * MAPSCALE_AREA)
>     number_of_clumps (32 * MAPSCALE_AREA)
>   }
>
> <CLIFF_GENERATION>
>   #include_drs includes/cliffs.inc
>   cliff_type CLIFF_TYPE
>
> <TERRAIN_GENERATION>
>   #include_drs includes/colour.inc
>   color_correction COLOUR_MOOD
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `if KING_OT_HILL` is opened and never closed: `endif` is missing. Without it the condition goes on, and where it is false the game skips far more than you meant.

```rms
if KING_OT_HILL
  #define MIDDLE_LAND
elseif CAPTURE_THE_RELIC
  #define MIDDLE_LAND
endif
```

**2.** You gave the lands of the players a `land_id`. That cuts the tie between land and player, and `set_place_for_every_player` finds nobody. Take the line out.

```rms
create_player_lands
{
  terrain_type SPAWN_PLACEHOLDER
  land_percent 44
  base_size 14
  set_circular_base
  clumping_factor 2
  other_zone_avoidance_distance 6
}
```

Nothing else here troubles me. Try it in the game. I take for granted that `BASE_FOREST` is defined in a part you did not send.

---

### 208

> **They ask:** Can you mend this?
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain THAMES_BLEND_B
>   {
>     base_terrain THAMES_BANK
>     number_of_tiles (256 * MAPSCALE_SIDE)
>     number_of_clumps (48 * MAPSCALE_SIDE)
>     terrain_mask 1
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN_C
>   {
>     base_terrain WATER_SHALLOW
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 1
>   }
>
>   create_terrain BEACH_GRAVEL
>   {
>     base_terrain WATER_SHALLOW
>     number_of_tiles (128 * MAPSCALE_SIDE)
>     number_of_clumps (24 * MAPSCALE_SIDE)
>     terrain_mask 1
>   }
>
>   create_terrain WATER_SHALLOW { base_terrain PLACEHOLDER_TERRAIN_C land_percent 1000 number_of_clumps 512 set_scale_by_groups }
>   create_terrain WATER_SHALLOW { base_terrain PLACEHOLDER_TERRAIN_C land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain WATER_SHALLOW { base_terrain PLACEHOLDER_TERRAIN_C land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain WATER_SHALLOW { base_terrain PLACEHOLDER_TERRAIN_C land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain WATER_SHALLOW { base_terrain PLACEHOLDER_TERRAIN_C land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain WATER_SHALLOW { base_terrain PLACEHOLDER_TERRAIN_C land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain WATER_SHALLOW { base_terrain PLACEHOLDER_TERRAIN_C land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain WATER_SHALLOW { base_terrain PLACEHOLDER_TERRAIN_C land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain WATER_SHALLOW { base_terrain PLACEHOLDER_TERRAIN_C land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain WATER_SHALLOW { base_terrain PLACEHOLDER_TERRAIN_C land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain WATER_SHALLOW { base_terrain PLACEHOLDER_TERRAIN_C land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain WATER_SHALLOW { base_terrain PLACEHOLDER_TERRAIN_C land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain WATER_SHALLOW { base_terrain PLACEHOLDER_TERRAIN_C land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain WATER_SHALLOW { base_terrain PLACEHOLDER_TERRAIN_C land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain WATER_SHALLOW { base_terrain PLACEHOLDER_TERRAIN_C land_percent 100 number_of_clumps 512 set_scale_by_groups }
> ```

**Vitruvius:** `land_percent 1000` is more than the whole map. The value goes from 0 to 100. I suppose a zero slipped in, and wrote 100; look whether that is what you wanted.

The piece mended:

```rms
create_terrain WATER_SHALLOW { base_terrain PLACEHOLDER_TERRAIN_C land_percent 100 number_of_clumps 512 set_scale_by_groups }
```

I have read it, not played it: generate it once and look. I take for granted that `THAMES_BLEND_B`, `THAMES_BANK`, `PLACEHOLDER_TERRAIN_C`, `BEACH_GRAVEL` are defined in a part you did not send.

---

### 209

> **They ask:** Short answer: which line, and what should it be?
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain TERRAIN_SHALLOWS
>   {
>     base_terrain MIDDLE_TERRAIN_VARIATION
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain TERRAIN_SHALLOWS
>   {
>     base_terrain MIDDLE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain TERRAIN_SHALLOWS
>   {
>     base_terrain MIDDLE_TERRAIN_VARIATION
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain TERRAIN_SHALLOWS
>   {
>     base_terrain MIDDLE_TERRAIN
>     land_percent 100
>     number_of_clumps
>     set_scale_by_groups
>   }
>
>   create_terrain TERRAIN_SHALLOWS
>   {
>     base_terrain MIDDLE_TERRAIN_VARIATION
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain TERRAIN_SHALLOWS
>   {
>     base_terrain MIDDLE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
> ```

**Vitruvius:** Wrong:

```rms
number_of_clumps
```

Right:

```rms
number_of_clumps 512
```

`number_of_clumps` stands there without its number. It needs one. Which you had, I cannot see; I wrote 512, so change it if you meant another.

---

### 210

> **They ask:** The name I defined is not known further down.
>
> ```rms
> <TERRAIN_GENERATION>
> const SPECIALLEAVES 77
>
> create_terrain DLC_MANGROVESHALLOW
> {
> base_terrain DLC_BEACH4
> number_of_clumps               100
> land_percent 100
> spacing_to_other_terrain_types 3
> }
>
> create_terrain DLC_WATER5
> {
> base_terrain DLC_MANGROVESHALLOW
> number_of_clumps               100
> land_percent 100
> spacing_to_other_terrain_types 1
> }
>
> create_terrain DLC_WATER5
> {
> base_terrain DLC_MANGROVESHALLOW
> number_of_clumps               100
> land_percent 100
> terrain_mask 1
> }
>
> create_terrain GRASS
> {
> base_terrain DLC_BEACH2
> number_of_clumps               100
> land_percent 100
> spacing_to_other_terrain_types 2
> }
>
> create_terrain GRASS
> {
> base_terrain DLC_BEACH2
> number_of_clumps               100
> land_percent 100
> spacing_to_other_terrain_types 2
> }
>
> create_terrain GRASS
> {
> base_terrain DLC_BEACH2
> number_of_clumps               100
> land_percent 100
> spacing_to_other_terrain_types 2
> }
> ```

**Vitruvius:** The `#` is missing. Without it `const` is no word of this language, and the name gets no number.

So it should stand:

```rms
#const SPECIALLEAVES 77
```

I found nothing else wrong in what you sent.

---

### 211

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain WATER_DEEP
>   {
>     base_terrain PLACEHOLDER_TERRAIN_A
>     land_percent 100
>     number_of_clumps 512
>   }
>
>   create_terrain WATER_SHALLOW
>   {
>     base_terrain WATER_DEEP
>     land_percent 2
>     number_of_clumps 16
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain WATER_MEDIUM
>   {
>     base_terrain WATER_DEEP
>     land_percent 2
>     number_of_clumps 16
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain SHALLOWS
>   {
>     base_terrain WATER_SHALLOW
>     land_percent 2
>     number_of_clumps 64
>     set_scale_by_groups
>     clumping_factor -10
>     terrain_mask 1
>
>   create_terrain SHALLOWS
>   {
>     base_terrain WATER_MEDIUM
>     land_percent 2
>   number_of_tiles 900
>     number_of_clumps 64
>     set_scale_by_groups
>     clumping_factor -10
>     terrain_mask 1
>   }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `create_terrain SHALLOWS` has no closing `}`. That one sign keeps the commands apart.

```rms
create_terrain SHALLOWS
{
  base_terrain WATER_SHALLOW
  land_percent 2
  number_of_clumps 64
  set_scale_by_groups
  clumping_factor -10
  terrain_mask 1
}
```

**2.** You give the size of `create_terrain SHALLOWS` twice, once in percent and once in tiles. Only one of them may stand there.

```rms
create_terrain SHALLOWS
{
  base_terrain WATER_MEDIUM
  land_percent 2
  number_of_clumps 64
  set_scale_by_groups
  clumping_factor -10
  terrain_mask 1
}
```

I have read it, not played it: generate it once and look.

---

### 212

> **They ask:** Can you mend this?
>
> ```rms
> <TERRAIN_GENERATION>
> /* PRIMARY PATCH */
>
> if DESERT_MAP
>    create_terrain DESERT
> {
>   base_terrain                   DIRT
>   number_of_clumps               12
>   spacing_to_other_terrain_types 0
>   land_percent                   8
>   set_scale_by_size
> }
> elseif ALPINE_MAP
> create_terrain GRASS3
> {
>   base_terrain                   GRASS2
>   number_of_clumps               8
>   spacing_to_other_terrain_types 0
>   land_percent                   6
>   set_scale_by_size
> }
> else if FROZEN_MAP
> create_terrain GRASS_SNOW
> {
>   base_terrain                   SNOW
>   number_of_clumps               8
>   spacing_to_other_terrain_types 0
>   land_percent                   6
>   set_scale_by_size
> }
> elseif ASIAN_MAP
> create_terrain GRASS3
> {
>   base_terrain                   GRASS2
>   number_of_clumps               8
>   spacing_to_other_terrain_types 0
>   land_percent                   6
>   set_scale_by_size
> }
> else
> create_terrain DIRT
> {
>   base_terrain                   GRASS
>   number_of_clumps               8
>   spacing_to_other_terrain_types 0
>   land_percent                   9
>   set_scale_by_size
> }
> endif
> ```

**Vitruvius:** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

The piece mended:

```rms
if DESERT_MAP
   create_terrain DESERT
{
  base_terrain                   DIRT
  number_of_clumps               12
  spacing_to_other_terrain_types 0
  land_percent                   8
  set_scale_by_size
}
elseif ALPINE_MAP
create_terrain GRASS3
{
  base_terrain                   GRASS2
  number_of_clumps               8
  spacing_to_other_terrain_types 0
  land_percent                   6
  set_scale_by_size
}
elseif FROZEN_MAP
create_terrain GRASS_SNOW
{
  base_terrain                   SNOW
  number_of_clumps               8
  spacing_to_other_terrain_types 0
  land_percent                   6
  set_scale_by_size
}
elseif ASIAN_MAP
create_terrain GRASS3
{
  base_terrain                   GRASS2
  number_of_clumps               8
  spacing_to_other_terrain_types 0
  land_percent                   6
  set_scale_by_size
}
else
create_terrain DIRT
{
  base_terrain                   GRASS
  number_of_clumps               8
  spacing_to_other_terrain_types 0
  land_percent                   9
  set_scale_by_size
}
endif
```

Everything else may stay as it is. Generate the map and see.

---

### 213

> **They ask:** Find the bug in this.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain XIANGNING_TERRAIN { base_terrain XIANGNING_PLACEHOLDER land_percent 100 number_of_clumps 512 }
>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>     base_terrain XIANGNING_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     spacing_to_other_terrain_types 1
>   }
>
>   create_terrain XIANGNING_COAST
>   {
>     base_terrain XIANGNING_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     terrain_mask 1
>   }
>
>   create_terrain XIANGNING_TERRAIN
>   {
>     base_terrain PLACEHOLDER_TERRAIN_A
>     land_percent 100
>     number_of_clumps 512
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>     base_terrain XIANGNING_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     spacing_to_other_terrain_types 3
>   }
>
>   create_terrain XIANGNING_COAST
>   {
>     base_terrain XIANGNING_TERRAIN
>     number_of_tiles 128
>     number_of_clumps 80
>     terrain_mask 1
>   }
>
>   create_terrain XIANGNING_TERRAIN
>   {
>     base_terrain PLACEHOLDER_TERRAIN_A
>     land_percent 100
>     number_of_clumps 512
>   }
>
>   create_terrain XIANGNING_BLEND_A
>   {
>     base_terrain XIANGNING_TERRAIN
>     number_of_tiles 512
>     number_of_clumps 20
>     terrain_mask 1
>   }
>
>   create_terrain XIANGNING_BLEND_B
>   {
>     base_terrain XIANGNING_TERRAIN
>     number_of_tiles 512
>     number_of_clumps 24
>     terrain_mask 2
>   }
> ```

**Vitruvius:** I find no fault in it: every one of the 9 blocks is closed, and every command is spelled rightly and stands where it belongs. I take for granted that `XIANGNING_TERRAIN`, `XIANGNING_PLACEHOLDER`, `XIANGNING_COAST`, `XIANGNING_BLEND_A`, `XIANGNING_BLEND_B` are defined in a part you did not send. If the map still misbehaves, the cause lies in another part: send me that one too.

---

### 214

> **They ask:** Do any of my settings contradict each other?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object OAKTREE
> {
>   number_of_objects      6
>   min_distance_to_players    3
>   max_distance_to_players    9
>   set_place_for_every_player
>   set_gaia_object_only
> }
>
> create_object DEER
> {
>   number_of_groups      2
>   number_of_objects      7
>   min_distance_group_placement    10
>   set_place_for_every_player
>   min_distance_to_players    15
>   max_distance_to_players    18
>   set_gaia_object_only
>   min_distance_group_placement    3
> }
>
> create_object SHEEP
> {
>   number_of_groups      1
>   number_of_objects      4
>   min_distance_to_players    7
>   max_distance_to_players    9
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_group_placement    4
> }
>
> create_object SHEEP
> {
>   number_of_groups      2
>   number_of_objects      2
>   min_distance_to_players    17
>   max_distance_to_players    22
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_group_placement    4
> }
>
> create_object FORAGE
> {
>   number_of_objects      5
>   number_of_groups      1
>   min_distance_to_players    8
>   max_distance_to_players    10
>   set_gaia_object_only
>   set_place_for_every_player
>   set_tight_grouping
>   min_distance_group_placement    4
> }
>
> /* NEAR GOLD */
>
> create_object GOLD
> {
>   number_of_objects          7
>   group_placement_radius     3
>   set_tight_grouping
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    12
>   max_distance_to_players    19
>   min_distance_group_placement  4
>   max_distance_to_other_zones  7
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
>   min_distance_to_players    17
>   max_distance_to_players    27
>   min_distance_group_placement  4
>   max_distance_to_other_zones  7
> }
>
> /* FAR GOLD */
>
> create_object GOLD
> {
>   number_of_groups    2
>   number_of_objects          4
>   group_placement_radius     3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    25
>   max_distance_to_players    35
>   min_distance_group_placement  4
>   max_distance_to_other_zones  7
> }
>
> /* NEAR STONE */
>
> create_object STONE
> {
>   number_of_objects          5
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    13
>   max_distance_to_players    22
>   min_distance_group_placement  4
>   max_distance_to_other_zones  7
> }
> ```

**Vitruvius:** `set_tight_grouping` and `set_loose_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_tight_grouping`, which stands first; if you want the other, change the word.

Mended:

```rms
create_object GOLD
{
  number_of_objects          7
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    12
  max_distance_to_players    19
  min_distance_group_placement  4
  max_distance_to_other_zones  7
}
```

I have read it, not played it: generate it once and look.

---

### 215

> **They ask:** Short answer: which line, and what should it be?
>
> ```rms
> <PLAYER_SETUP>
> random_placement
>
> <LAND_GENERATION>
> base_terrain GRASS
> create_player_lands
> {
>   terrain_type GRASS
>   land_percent 1000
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
>   terrain_type SHALLOW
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
land_percent 1000
```

Right:

```rms
land_percent 10
```

`land_percent 1000` is more than the whole map. The value goes from 0 to 100. I suppose a zero slipped in, and wrote 10; look whether that is what you wanted.

---

### 216

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <ELEVATION_GENERATION>
> create_elevation rnd(1,3)
> {
> base_terrain MAINLAND
> enable_balanced_elevation
> if GIGANTIC_MAP
> number_of_clumps rnd(20,60)
> number_of_tiles rnd(3500,7000)
> elseif HUGE_MAP
> number_of_clumps rnd(15,45)
> number_of_tiles rnd(2500,5000)
> elseif LARGE_MAP
> number_of_clumps rnd(11,33)
> number_of_tiles rnd(2000,4000)
> elseif MEDIUM_MAP
> number_of_clumps rnd(9,27)
> number_of_tiles rnd(1600,3200)
> elseif SMALL_MAP
> number_of_clumps rnd(7,21)
> number_of_tiles rnd(1200,2400)
> elseif TINY_MAP
> number_of_clumps rnd(5,15)
> number_of_tiles rnd(800,1600)
> endif
> }
>
> create_elevation 7
> {
> base_terrain MAINLAND
> enable_balanced_elevation
> if GIGANTIC_MAP
> number_of_clumps rnd(15,30)
> number_of_tiles rnd(1800,3000)
> elseif HUGE_MAP
> number_of_clumps rnd(14,28)
> number_of_tiles rnd(1500,2500)
> elseif LARGE_MAP
> number_of_clumps rnd(12,24)
> number_of_tiles rnd(1000,2000)
> elseif MEDIUM_MAP
> number_of_clumps rnd(10,20)
> number_of_tiles rnd(800,1600)
> elseif SMALL_MAP
> number_of_clumps rnd(8,15)
> number_of_tiles rnd(500,1000)
> elseif TINY_MAP
> number_of_clumps rnd(5,10)
> number_of_tiles rnd(300,600)
> endif
> }
> }
>
> <TERRAIN_GENERATION>
> create_terrain DEEP_WATER
> {
> base_terrain MED_WATER
> land_percent 100
> number_of_clumps 9999
> if GIGANTIC_MAP
> spacing_to_other_terrain_types 3
> elseif HUGE_MAP
> spacing_to_other_terrain_types 3
> elseif LARGE_MAP
> spacing_to_other_terrain_types 3
> elseif MEDIUM_MAP
> spacing_to_other_terrain_types 2
> elseif SMALL_MAP
> spacing_to_other_terrain_types 2
> elseif TINY_MAP
> spacing_to_other_terrain_types 2
> endif
> }
>
> create_terrain DLC_BLACK
> {
>   number_of_objects 5
> base_terrain DEEP_WATER
> land_percent 100
> number_of_clumps 999
> if GIGANTIC_MAP
> spacing_to_other_terrain_types 3
> elseif HUGE_MAP
> spacing_to_other_terrain_types 3
> elseif LARGE_MAP
> spacing_to_other_terrain_types 3
> elseif MEDIUM_MAP
> spacing_to_other_terrain_types 2
> elseif SMALL_MAP
> spacing_to_other_terrain_types 2
> elseif TINY_MAP
> spacing_to_other_terrain_types 2
> endif
> }
>
> /* islands*/
> create_terrain MAINLAND
> {
> base_terrain WATER
> land_percent rnd(1,5)
> if GIGANTIC_MAP
> number_of_clumps rnd(1,10)
> spacing_to_other_terrain_types rnd(5,9)
> elseif HUGE_MAP
> number_of_clumps rnd(1,10)
> spacing_to_other_terrain_types rnd(5,9)
> elseif LARGE_MAP
> number_of_clumps rnd(1,8)
> spacing_to_other_terrain_types rnd(4,8)
> elseif MEDIUM_MAP
> number_of_clumps rnd(1,5)
> spacing_to_other_terrain_types rnd(4,7)
> elseif SMALL_MAP
> number_of_clumps rnd(1,4)
> spacing_to_other_terrain_types rnd(4,7)
> elseif TINY_MAP
> number_of_clumps rnd(1,3)
> spacing_to_other_terrain_types rnd(4,7)
> endif
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** There is one `}` too many: the block of `create_elevation 7` is already closed when it comes.

```rms
create_elevation 7
{
base_terrain MAINLAND
enable_balanced_elevation
if GIGANTIC_MAP
number_of_clumps rnd(15,30)
number_of_tiles rnd(1800,3000)
elseif HUGE_MAP
number_of_clumps rnd(14,28)
number_of_tiles rnd(1500,2500)
elseif LARGE_MAP
number_of_clumps rnd(12,24)
number_of_tiles rnd(1000,2000)
elseif MEDIUM_MAP
number_of_clumps rnd(10,20)
number_of_tiles rnd(800,1600)
elseif SMALL_MAP
number_of_clumps rnd(8,15)
number_of_tiles rnd(500,1000)
elseif TINY_MAP
number_of_clumps rnd(5,10)
number_of_tiles rnd(300,600)
endif
}
```

**2.** In `create_terrain DLC_BLACK` stands `number_of_objects 5`, a word for `create_object`. `create_terrain` does not know it.

```rms
create_terrain DLC_BLACK
{
base_terrain DEEP_WATER
land_percent 100
number_of_clumps 999
if GIGANTIC_MAP
spacing_to_other_terrain_types 3
elseif HUGE_MAP
spacing_to_other_terrain_types 3
elseif LARGE_MAP
spacing_to_other_terrain_types 3
elseif MEDIUM_MAP
spacing_to_other_terrain_types 2
elseif SMALL_MAP
spacing_to_other_terrain_types 2
elseif TINY_MAP
spacing_to_other_terrain_types 2
endif
}
```

**3.** Before `*/` a space is missing. The mark must stand alone, or the remark never ends.

```rms
/* islands */
```

The rest of the piece is sound. The game has the last word. I take for granted that `MAINLAND` is defined in a part you did not send.

---

### 217

> **They ask:** My STONE never appears, and the block looks right to me.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object STONE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 13
>   max_distance_to_players 12
>   set_circular_placement
>   resource_delta -250
> }
> create_object REED_TREE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 13
>   max_distance_to_players 14
>   set_circular_placement
>   resource_delta 50
> }
> create_object FORAGE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 14
>   max_distance_to_players 15
>   set_circular_placement
>   resource_delta -25
> }
> ```

**Vitruvius:** In `create_object STONE` the least distance, 13, is greater than the greatest, 12. The game finds no such place and lays nothing, without a word.

Here it is as it should be:

```rms
create_object STONE
{
  number_of_objects 9320
  set_place_for_every_player
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 12
  max_distance_to_players 13
  set_circular_placement
  resource_delta -250
}
```

I found nothing else wrong in what you sent. I take for granted that `REED_TREE` is defined in a part you did not send.

---

### 218

> **They ask:** I only changed a comment!
>
> ```rms
> <LAND_GENERATION>
> create_land {
>   terrain_type ROCK_KOTH
>   land_percent 0
>   base_size 12
>   land_position 50 50
>   zone 1
>   land_id 10
> }
>
> /* ===================================================================================================
> <ELEVATION_GENERATION>
>
> create_elevation 5 {
>   base_terrain DLC_CRACKED
>   number_of_tiles 9320
>   number_of_clumps 99
>   set_scale_by_size
>   enable_balanced_elevation
> }
>
> create_elevation 7 {
>   base_terrain DLC_SAVANNAH
>   number_of_tiles 9320
>   number_of_clumps 99
>   set_scale_by_size
>   enable_balanced_elevation
> }
>
> /* =================================================================================================== */
> <TERRAIN_GENERATION>
>
> create_terrain DLC_DRAGONFOREST {
>   base_terrain DLC_SAVANNAH
>   land_percent 100
>   number_of_clumps 999
>   height_limits 7 8
> }
>
> create_terrain DLC_QUICKSAND {
>   base_terrain ROCK_KOTH
>   land_percent 100
>   number_of_clumps 999
>   height_limits 2 4
>   terrain_mask 2
> }
>
> create_terrain DESERT {
>   base_terrain DLC_QUICKSAND
>   land_percent 100
>   number_of_clumps 999
>   height_limits 4 5
>   terrain_mask 2
> }
>
> create_terrain DLC_DIRT4 {
>   base_terrain DLC_CRACKED
>   land_percent 10
>   number_of_clumps 5
>   set_scale_by_groups
>   terrain_mask 1
> }
> ```

**Vitruvius:** This remark is never closed. To the game everything after `/*` is remark until its own `*/` comes, so the script after it is not read.

Put this in its place:

```rms
/* =================================================================================================== */
```

Everything else may stay as it is. Generate the map and see. I take for granted that `ROCK_KOTH` is defined in a part you did not send.

---

### 219

> **They ask:** More than one thing is wrong here. Mend them.
>
> > *[Map of 3,275 characters, whole in the lesson itself.]*

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** Before `*/` a space is missing. The mark must stand alone, or the remark never ends.

```rms
/* give every player two towns on Ludicrous */
```

**2.** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

```rms
if TINY_MAP #define TOO_MANY_PLAYERS
elseif SMALL_MAP #define TOO_MANY_PLAYERS
elseif MEDIUM_MAP #define TOO_MANY_PLAYERS
elseif LARGE_MAP #define TOO_MANY_PLAYERS
endif
```

**3.** `start_random` is opened and never closed: `end_random` is missing. Without it the lots do not end where you meant.

```rms
create_player_lands {
terrain_type PLAYER_LAND_TERRAIN
land_percent rnd(19,23)
base_size 12
start_random
  percent_chance 60  base_elevation 1
  percent_chance 25  base_elevation 2
  percent_chance 10  base_elevation 3
  percent_chance 5  base_elevation 4
end_random
base_elevation 1
start_random
  percent_chance 60  clumping_factor 5
  percent_chance 20  clumping_factor 4
  percent_chance 10  clumping_factor 3
  percent_chance 5  clumping_factor 2
  percent_chance 5  clumping_factor 1
end_random
set_zone_randomly
other_zone_avoidance_distance 8
if TOO_MANY_PLAYERS min_placement_distance 12
else min_placement_distance 43 /* was 50 */
endif
}
```

**4.** The chances add up to 130. Only the first 99 count, so what stands last is drawn less often than you wrote, or never. Together they should make 100, so I lowered the first of them.

```rms
create_player_lands {
terrain_type PLAYER_LAND_TERRAIN
land_percent rnd(19,23)
base_size 12
start_random
  percent_chance 60  base_elevation 1
  percent_chance 25  base_elevation 2
  percent_chance 10  base_elevation 3
  percent_chance 5  base_elevation 4
end_random
base_elevation 1
start_random
  percent_chance 60  clumping_factor 5
  percent_chance 20  clumping_factor 4
  percent_chance 10  clumping_factor 3
  percent_chance 5  clumping_factor 2
  percent_chance 5  clumping_factor 1
end_random
set_zone_randomly
other_zone_avoidance_distance 8
min_placement_distance 50
}
```

The rest is in order. I take for granted that `SWAMP_FOREST_UPGRADE`, `MAP_BASE_TERRAIN`, `PLAYER_LAND_TERRAIN`, `NEUTRAL_LAND_TERRAIN` are defined in a part you did not send.

---

### 220

> **They ask:** Why has my `terrain_mask` no effect?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DESERT
> {
>   base_terrain                   DIRT
>   number_of_clumps               6
>   spacing_to_other_terrain_types 0
>   land_percent                   2
>   set_scale_by_size
> }
> terrain_mask 1
>
> create_terrain GRASS3
> {
>   base_terrain                   GRASS
>   number_of_clumps               24
>   spacing_to_other_terrain_types 0
>   land_percent                   3
>   set_scale_by_size
>   terrain_mask 1
> }
>
> create_terrain LEAVES
> {
>   base_terrain                   GRASS
>   number_of_clumps               46
>   spacing_to_other_terrain_types 0
>   land_percent                   4
>   set_scale_by_size
>   terrain_mask 1
> }
>
> create_terrain PINE_FOREST
> {
>   base_terrain                   GRASS2
>   spacing_to_other_terrain_types 2
>   land_percent                   1
>   number_of_clumps               4
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> ```

**Vitruvius:** `terrain_mask 1` stands below the `}` of `create_terrain DESERT`, outside every block, and there it means nothing. It belongs inside.

Put this in its place:

```rms
create_terrain DESERT
{
  base_terrain                   DIRT
  number_of_clumps               6
  spacing_to_other_terrain_types 0
  land_percent                   2
  set_scale_by_size
  terrain_mask 1
}
```

The rest of the piece is sound. The game has the last word.

---

[Next page](wounds_v1_08.md)
