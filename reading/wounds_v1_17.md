# Bug and cure: real maps, broken and mended, page 17 of 34

### 472

> **They ask:** check this please
>
> ```rms
> <LAND_GENERATION>
>
> base_terrain GRASS
>
> create_player_lands
> {
>   terrain_type          GRASS
>   land_percent          25
>   base_size            9
>   other_zone_avoidance_distance  7
>   border_fuzziness        15
>   clumping_factor          15
>   set_zone_by_team
> }
>
> /* ****************************************************** */
> <TERRAIN_GENERATION>
>
> /* PRIMARY FOREST */
> create_terrain FOREST
> {
>   base_terrain          GRASS
>   spacing_to_other_terrain_types  5
>   land_percent          14
>   number_of_clumps        13
>   clumping_factor          100
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> /* SECONDARY FOREST*/
> create_terrain PINE_FOREST
> {
>   base_terrain          FOREST
>   spacing_to_other_terrain_types  0
>   land_percent          20
>   number_of_clumps        5
>   clumping_factor          100
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> /* PATCH #1 */
> create_terrain GRASS3
> {
>   base_terrain          GRASS
>   spacing_to_other_terrain_types  0
>   land_percent          3
>   number_of_clumps        40
>   clumping_factor          1
>   set_avoid_player_start_areas
>   set_scale_by_size
> }
>
> /* PATCH #2 */
> create_terrain GRASS2
> {
>   base_terrain          GRASS
>   spacing_to_other_terrain_types  0
>   land_percent          7
>   number_of_clumps        40
>   set_scale_by_size
> }
> ```

**Vitruvius:** `*/` sticks to the word before it, so the game does not see where the remark ends, and goes on treating the script as remark.

So it should stand:

```rms
/* SECONDARY FOREST */
```

I have read it, not played it: generate it once and look.

---

### 473

> **They ask:** Is anything wrong here?
>
> ```rms
> <LAND_GENERATION>
>   create_player_lands
>   {
>     terrain_type BETWEEN_BORDER
>     number_of_tiles 984
>     base_size 13
>     clumping_factor 15
>     land_id 500
>     zone 30
>
>     if TINY_MAP
>       circle_radius 34 1
>     elseif SMALL_MAP
>       circle_radius 34 1
>     elseif MEDIUM_MAP
>       circle_radius 35 2
>     elseif LARGE_MAP
>       circle_radius 37 3
>     elseif HUGE_MAP
>       circle_radius 38 4
>     elseif GIGANTIC_MAP
>       circle_radius 39 5
>     elseif LUDIKRIS_MAP
>       circle_radius 36 6
>     endif
>   }
>
> <ELEVATION_GENERATION>
>
>   create_elevation 0
>   {
>     enable_balanced_elevation
>     base_terrain PLACEHOLDER_TERRAIN
>
>     if 2_PLAYER_GAME
>       number_of_tiles 0
>       number_of_clumps 0
>     elseif 3_PLAYER_GAME
>       number_of_tiles 0
>       number_of_clumps 0
>     elseif 4_PLAYER_GAME
>       number_of_tiles 0
>       number_of_clumps 0
>     elseif 5_PLAYER_GAME
>       number_of_tiles 0
>       number_of_clumps 0
>     elseif 6_PLAYER_GAME
>       number_of_tiles 0
>       number_of_clumps 0
>     elseif 7_PLAYER_GAME
>       number_of_tiles 0
>       number_of_clumps 0
>     elseif 8_PLAYER_GAME
>       number_of_tiles 0
>       number_of_clumps 0
>     endif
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
>   create_terrain WATER_A
>   {
>     base_terrain TERRAIN_SHALLOWS
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 2
>   }
> ```

**Vitruvius:** I find no fault in it: every one of the 3 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. I take for granted that `BETWEEN_BORDER`, `WATER_A`, `TERRAIN_SHALLOWS` are defined in a part you did not send. Leave it as it is. If something looks odd in the game, tell me what you see and show me the rest.

---

### 474

> **They ask:** I ask for STONE for every player, and nobody gets any.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object STONE
> {
>   number_of_objects 5
>   group_placement_radius 3
>   set_tight_grouping
>   set_place_for_every_player
>   min_distance_to_players 12
>   find_closest
>   avoid_actor_area 6011
>   min_distance_group_placement 3
>   max_distance_to_other_zones 7
>   avoid_forest_zone 1
>   avoid_cliff_zone 3
>   actor_area 63
>   actor_area_radius 12
>     avoid_actor_area 14 /* berries */
>     avoid_actor_area 1400
>     avoid_actor_area 12 /* Primary gold, only use if no ew */
>   avoid_actor_area 61  /* medium gold */
>   avoid_actor_area 62  /* far gold */
> }
>
> create_object STONE
> {
>   number_of_objects 4
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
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
> ```

**Vitruvius:** For things that belong to nobody, such as STONE, `set_place_for_every_player` works only together with `set_gaia_object_only`. That line is gone.

Here it is as it should be:

```rms
create_object STONE
{
  number_of_objects 5
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  find_closest
  avoid_actor_area 6011
  min_distance_group_placement 3
  max_distance_to_other_zones 7
  avoid_forest_zone 1
  avoid_cliff_zone 3
  actor_area 63
  actor_area_radius 12
    avoid_actor_area 14 /* berries */
    avoid_actor_area 1400
    avoid_actor_area 12 /* Primary gold, only use if no ew */
  avoid_actor_area 61  /* medium gold */
  avoid_actor_area 62  /* far gold */
}
```

I have read it, not played it: generate it once and look.

---

### 475

> **They ask:** Just show me the faulty line and its cure.
>
> ```rms
> <OBJECTS_GENERATION>
> if LARGE_MAP
> create_object STONE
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
> if HUGE_MAP
> create_object STONE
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
> if HUGE_MAP
> create_object STONE
> {
>   number_of_groups           4
>   number_of_objects          6
>   group_variance             1
>   group_placement_radius     2
>   set_tight grouping
>   set_gaia_object_only
>   min_distance_to_players       40
>   min_distance_group_placement  9
> }
> endif
>
> if GIGANTIC_MAP
> create_object STONE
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
> if GIGANTIC_MAP
> create_object STONE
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
> create_object PALMTREE
> {
>   number_of_objects             2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players       4
>   max_distance_to_players       5
>   min_distance_group_placement  2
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

### 476

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object GOLD
> {
>   land_percent 10
>   number_of_groups 180
>   number_of_objects 3
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   temp_min_distance_group_placement 26
>   max_distance_to_other_zones 3
>   min_distance_to_players 10
> terrain_to_place_on DIRT3
> }
>
> create_object GOLD
> {
>   number_of_groups 180
>   number_of_objects 4
>   group_placement_radius 2
>   set_tight grouping
>   set_gaia_object_only
>   temp_min_distance_group_placement 24
>   max_distance_to_other_zones 3
>   min_distance_to_players 10
> terrain_to_place_on DLC_DRYGRASS
> }
>
> create_object GOLD
> {
>   number_of_groups 180
>   number_of_objects 5
>   group_placement_radius 2
>   set_tight_grouping
>   set_loose_grouping
>   set_gaia_object_only
>   temp_min_distance_group_placement 24
>   max_distance_to_other_zones 3
>   min_distance_to_players 10
> terrain_to_place_on GRASS2
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** In `create_object GOLD` stands `land_percent 10`, a word for `create_land` or `create_terrain`. `create_object` does not know it.

```rms
create_object GOLD
{
  number_of_groups 180
  number_of_objects 3
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  temp_min_distance_group_placement 26
  max_distance_to_other_zones 3
  min_distance_to_players 10
terrain_to_place_on DIRT3
}
```

**2.** `set_tight grouping` must be one word: `set_tight_grouping`. Cut in two, it is no command, and the setting is lost.

```rms
create_object GOLD
{
  number_of_groups 180
  number_of_objects 4
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  temp_min_distance_group_placement 24
  max_distance_to_other_zones 3
  min_distance_to_players 10
terrain_to_place_on DLC_DRYGRASS
}
```

**3.** `set_tight_grouping` and `set_loose_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_tight_grouping`, which stands first; if you want the other, change the word.

```rms
create_object GOLD
{
  number_of_groups 180
  number_of_objects 5
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  temp_min_distance_group_placement 24
  max_distance_to_other_zones 3
  min_distance_to_players 10
terrain_to_place_on GRASS2
}
```

Nothing else here troubles me. Try it in the game.

---

### 477

> **They ask:** Read this and tell me what the game will stumble over.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain GRASS3
> {
>   base_terrain                   SNOW
>   land_percent                   2
>   number_of_clumps               10
> terrain_mask 2
> }
>
> create_terrain SNOW
> {
>   base_terrain                   DESERT
>   land_percent                   100
>   number_of_clumps               1000
> }
>
> create_terrain SNOW
> {
>   base_terrain                   GRASS3
>   land_percent                   4
>   number_of_clumps               40
> terrain_mask 1
> }
>
> create_terrain PINE_FOREST
> {
>   base_terrain                   GRASS3
>   land_percent                   1
>   number_of_clumps               40
> spacing_to_other_terrain_types 2
> set_avoid_player_start_areas
> }
>
> create_terrain DLC_FORESTSNOWAUTUMN
> {
>   base_terrain                   GRASS
>   land_percent                   1
>   number_of_clumps               14
> spacing_to_other_terrain_types 2
> set_avoid_player_start_areas
> }
>
> #define WMASK_NOSEASONS
> #include_drs F_WaterMasking.inc
>
> // no cc
>
> create_terrain LEAVES
> {
>   base_terrain                   GRASS
>   land_percent                   1
>   number_of_clumps               16
> terrain_mask 1
> }
>
> create_terrain SNOW
> {
>   base_terrain                   DIRT2
>   land_percent                   100
>   number_of_clumps               1000
> }
> ```

**Vitruvius:** `//` begins no remark in a map script, though it does in many languages. The game reads these words as commands. Remarks stand between `/*` and `*/`.

Put this in its place:

```rms
/* no cc */
```

Everything else may stay as it is. Generate the map and see. I take for granted that `DLC_FORESTSNOWAUTUMN` is defined in a part you did not send.

---

### 478

> **They ask:** Debug this piece of a random map script.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain BLACK
> {
> base_terrain DEEP_WATER
> number_of_clumps 100
> spacing_to_other_terrain_types 0
> land_percent 100
> }
>
> create_terrain BLACK
> {
> base_terrain DEEP_WATER
> number_of_clumps 100
> spacing_to_other_terrain_types 0
> land_percent 100
> }
>
> create_terrain FOREST
> {
> base_terrain DLC_DIRT4
> number_of_clumps 1000
> land_percent 100
> }
>
> create_terrain FOREST
> {
> base_terrain DLC_DIRT4
> number_of_clumps 1000
> land_percent 100
> }
>
> create_terrain FOREST
> {
> base_terrain DLC_DIRT4
> number_of_clumps 1000
> land_percent 100
> }
>
> #const 29 FOREST_PLACEHOLDER
>
> create_terrain PINE_FOREST
> {
> base_terrain FOREST_PLACEHOLDER
> number_of_clumps 1000
> land_percent 100
> }
>
> create_terrain PINE_FOREST
> {
> base_terrain FOREST_PLACEHOLDER
> number_of_clumps 1000
> land_percent 100
> }
>
> create_terrain PINE_FOREST
> {
> base_terrain FOREST_PLACEHOLDER
> number_of_clumps 1000
> land_percent 100
> }
>
> create_terrain PINE_FOREST
> {
> base_terrain FOREST
> number_of_clumps 40
> land_percent 1
> }
>
> create_terrain SNOW_FOREST
> {
> base_terrain PINE_FOREST
> number_of_clumps 40
> land_percent 60
> spacing_to_other_terrain_types 3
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
> ```

**Vitruvius:** Name and number have changed places. First comes the name: `#const FOREST_PLACEHOLDER 29`.

So it should stand:

```rms
#const FOREST_PLACEHOLDER 29
```

Everything else may stay as it is. Generate the map and see.

---

### 479

> **They ask:** Give me a full list of what is broken, and the cure for each.
>
> ```rms
> <LAND_GENERATION>
> create_player_lands
> {
>   terrain_type                     SNOW
>   land_percent                     12
>   base_size                        10
> if TINY_MAP
>   circle_radius        38 0
> else
>   circle_radius        37 0
> endif
>   border_fuzziness                 10
>   zone 17
>
> create_land
> {
>   terrain_type                     ROAD2
>   land_percent                     100
>   left_border                      22
>   right_border                     22
>   top_border                       22
>   bottom_border                    22
>   border_fuzziness                 40
>   other_zone_avoidance_distance    2
>   zone 17
> }
>
> /* ****************************************************** */
> <TERRAIN_GENERATION>
>
>    create_terrain ICE
> {
>   base_terrain                   ROAD2
>   number_of_clumps               1000
>   land_percent                   100
>   spacing_to_other_terrain_types 4
> }
>
>    create_terrain ICE
> {
>   base_terrain                   ROAD2
>   number_of_clumps               1000
>   land_percent                   100
>   number_of_tiles 200
>   spacing_to_other_terrain_types 4
> }
>
>    create_terrain ICE
> {
>   base_terrain                   ROAD2
>   number_of_clumps               1000
>   land_percent                   100
>   spacing_to_other_terrain_types 4
> }
>
>    create_terrain DLC_DRYGRASS
> {
>   base_terrain                   ROAD2
>   number_of_clumps               1000
>   land_percent                   100
> }
>
>    create_terrain DLC_DRYGRASS
> {
>   base_terrain                   ROAD2
>   number_of_clumps               1000
>   land_percent                   100
> }
>    create_terrain DLC_DRYGRASS
> {
>   base_terrain                   ROAD2
>   number_of_clumps               1000
>   land_percent                   100
> }
>
>    create_terrain DLC_DRYGRASS
> {
>   base_terrain                   ROAD2
>   number_of_clumps               1000
> }
> land_percent                   100
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** The block of `create_player_lands` is opened and never closed: its `}` is missing. What follows is then read as if it still belonged to that block.

```rms
create_player_lands
{
  terrain_type                     SNOW
  land_percent                     12
  base_size                        10
if TINY_MAP
  circle_radius        38 0
else
  circle_radius        37 0
endif
  border_fuzziness                 10
  zone 17
}
```

**2.** You give the size of `create_terrain ICE` twice, once in percent and once in tiles. Only one of them may stand there.

```rms
create_terrain ICE
{
  base_terrain                   ROAD2
  number_of_clumps               1000
  land_percent                   100
  spacing_to_other_terrain_types 4
}
```

**3.** `land_percent                   100` stands below the `}` of `create_terrain DLC_DRYGRASS`, outside every block, and there it means nothing. It belongs inside.

```rms
create_terrain DLC_DRYGRASS
{
  base_terrain                   ROAD2
  number_of_clumps               1000
  land_percent                   100
}
```

The rest of the piece is sound. The game has the last word.

---

### 480

> **They ask:** This is out of a real map, and I spoiled it. Find out how.
>
> ```rms
> /* ****************************************************** */
> <TERRAIN_GENERATION>
>
> #include_drs F_ColorCorrection.inc
>
> create_terrain LAYER_A
> {
>   base_terrain                   SNOW
>   land_percent 100
>   number_of_clumps             1000
> }
>
> create_terrain LAYER_A
> {
>   base_terrain                   SNOW
>   land_percent 100
>   number_of_clumps             1000
> }
>
> create_terrain LAYER_A
> {
>   base_terrain                   SNOW
>   land_percent 100
>   number_of_clumps             1000
> }
> create_terrain LAYER_A
> {
>   base_terrain                   SNOW
>   land_percent 100
>   number_of_clumps             1000
> }
> create_terrain LAYER_A
> {
>   base_terrain                   SNOW
>   land_percent 100
>   number_of_clumps             1000
> }
> create_terrain LAYER_A
> {
>   base_terrain                   SNOW
>   land_percent 100
>   number_of_clumps
> }
>
> create_terrain DLC_DIRT4
> {
>   base_terrain                   LEAVES
>   land_percent 100
>   number_of_clumps             1
> }
>
> create_terrain DIRT2
> {
>   base_terrain                   LEAVES
>   land_percent 100
>   number_of_clumps             1
> }
>
> create_terrain DESERT
> {
>   base_terrain                   LEAVES
>   land_percent 100
>   number_of_clumps             1
> }
>
> create_terrain DLC_CRACKED
> {
>   base_terrain                   LEAVES
>   land_percent 100
>   number_of_clumps             1
> }
>
> create_terrain ROAD
> {
>   base_terrain                   LEAVES
>   land_percent 100
>   number_of_clumps             1
> }
>
> create_terrain GRASS3
> {
>   base_terrain                   LEAVES
>   land_percent 100
>   number_of_clumps             1
> }
>
> create_terrain DLC_JUNGLEGRASS
> {
>   base_terrain                   LEAVES
>   land_percent 100
>   number_of_clumps             1
> }
> ```

**Vitruvius:** `number_of_clumps` stands there without its number. It needs one. Which you had, I cannot see; I wrote 1000, so change it if you meant another.

Mended:

```rms
create_terrain LAYER_A
{
  base_terrain                   SNOW
  land_percent 100
  number_of_clumps             1000
}
```

I found nothing else wrong in what you sent.

---

### 481

> **They ask:** What is wrong with my lots?
>
> ```rms
> <OBJECTS_GENERATION>
> if REGICIDE
> create_object VILLAGER
> {
>   number_of_objects             7
>   set_place_for_every_player
>   min_distance_to_players       6
>   max_distance_to_players       6
> }
>
> create_object KING
> {
>   set_place_for_every_player
>   min_distance_to_players       6
>   max_distance_to_players       6
> }
>
> create_object CASTLE
> {
>   set_place_for_every_player
>   min_distance_to_players    10
>   max_distance_to_players    10
> }
> endif
>
> start random
> percent_chance 30 #define ISLAND_DECENT
> percent_chance 70 #define ISLAND_BAD
> end_random
>
> if ISLAND_DECENT
>
> create_object GOLD
> {
>   number_of_objects        5
> if LARGE_MAP
>   number_of_groups         3
> elseif HUGE_MAP
>   number_of_groups         3
> elseif GIGANTIC_MAP
>   number_of_groups         3
> else
>   number_of_groups         2
> endif
>
>   group_placement_radius      2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_group_placement  20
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
>   number_of_groups         3
> elseif GIGANTIC_MAP
>   number_of_groups         3
> else
>   number_of_groups         2
> endif
>
>   group_placement_radius      2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_group_placement  20
>   terrain_to_place_on GRASS
> }
> endif
>
> create_object PALM_FOREST_TREE /* straggler trees */
> {
>     number_of_objects             2
>     set_gaia_object_only
>     set_place_for_every_player
>     min_distance_to_players       4
>     max_distance_to_players       5
>     min_distance_group_placement  2
> }
> create_object PALM_FOREST_TREE
> {
>     number_of_objects             3
>     set_gaia_object_only
>     set_place_for_every_player
>     min_distance_to_players       6
>    max_distance_to_players       8
>     min_distance_group_placement  2
> }
> ```

**Vitruvius:** `start random` must be one word: `start_random`. Cut in two, no lot begins here.

Here it is as it should be:

```rms
start_random
percent_chance 30 #define ISLAND_DECENT
percent_chance 70 #define ISLAND_BAD
end_random
```

I found nothing else wrong in what you sent.

---

### 482

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <TERRAIN_GENERATION>
> if DESERT_MAP
>    create_terrain DIRT3
> {
>   base_terrain                   DIRT
>   number_of_clumps               24
>   spacing_to_other_terrain_types 1
>   land_percent                   1
>   set_scale_by_size
> }
> elseif ALPINE_MAP
> create_terrain DIRT3
> {
>   base_terrain                   GRASS2
>   number_of_clumps               24
>   spacing_to_other_terrain_types 1
>   land_percent                   1
>   set_scale_by_size
> }
> create_terrain GRASS3
> {
>   base_terrain                   GRASS
>   number_of_clumps               24
>   spacing_to_other_terrain_types 1
>   land_percent                   1
>   set_scale_by_size
> }
> else
> create_terrain GRASS3
> {
>   base_terrain                   GRASS
>   number_of_clumps               24
>   spacing_to_other_terrain_types 1
>   land_percent                   1
>   set_scale_by_size
> }
>  /* endif maps */
>
> /* ****************************************************** */
>
> <OBJECTS_GENERATION>
> start_random
> percent_chance 34 #define AVIAN_SQUAD_ONE
> percent_chance 33 #define AVIAN_SQUAD_TWO
> percent_chance 33 #define AVIAN_SQUAD_THREE
> end_random
>
> if AVIAN_SQUAD_ONE
> create_object HAWK
> {
> start_random
> percent_chance 50
>    number_of_objects 4
> percent_chance 50
>    number_of_objects 6
>
> }
> create_object MACAW
> {
> start_random
> percent_chance 40
>    number_of_objects 4
> percent_chance 50
>    number_of_objects 6
> end_random
>
> }
> elseif AVIAN_SQUAD_TWO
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
> elseif AVIAN_SQUAD_THREE
> create_object MACAW
> {
> start random
> percent_chance 50
>    number_of_objects 4
> percent_chance 50
>    number_of_objects 6
> end_random
>
> }
> endif
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** The `endif` that belongs to `if DESERT_MAP` is gone. Each `if` needs one, however many `elseif` stand between.

```rms
if DESERT_MAP
   create_terrain DIRT3
{
  base_terrain                   DIRT
  number_of_clumps               24
  spacing_to_other_terrain_types 1
  land_percent                   1
  set_scale_by_size
}
elseif ALPINE_MAP
create_terrain DIRT3
{
  base_terrain                   GRASS2
  number_of_clumps               24
  spacing_to_other_terrain_types 1
  land_percent                   1
  set_scale_by_size
}
create_terrain GRASS3
{
  base_terrain                   GRASS
  number_of_clumps               24
  spacing_to_other_terrain_types 1
  land_percent                   1
  set_scale_by_size
}
else
create_terrain GRASS3
{
  base_terrain                   GRASS
  number_of_clumps               24
  spacing_to_other_terrain_types 1
  land_percent                   1
  set_scale_by_size
}
endif
```

**2.** `start_random` is opened and never closed: `end_random` is missing. Without it the lots do not end where you meant.

```rms
create_object HAWK
{
start_random
percent_chance 50
   number_of_objects 4
percent_chance 50
   number_of_objects 6
end_random

}
```

**3.** The chances add up to only 90. In the rest of the games none of them is drawn. Together they should make 100, so I raised the first of them.

```rms
create_object MACAW
{
start_random
percent_chance 50
   number_of_objects 4
percent_chance 50
   number_of_objects 6
end_random

}
```

**4.** `start random` must be one word: `start_random`. Cut in two, no lot begins here.

```rms
create_object MACAW
{
start_random
percent_chance 50
   number_of_objects 4
percent_chance 50
   number_of_objects 6
end_random

}
```

The rest of the piece is sound. The game has the last word.

---

### 483

> **They ask:** Read this and tell me what the game will stumble over.
>
> ```rms
> <OBJECTS_GENERATION>
> if LARGE_MAP
> create_object FORAGE
> {
>   number_of_groups           1
>   number_of_objects          5
>   group_placement_radius     3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players       40
>   max_distance_to_players       120
>   min_distance_group_placement  9
>   max_distance_to_other_zones  7
> }
> endif
>
> if HUGE_MAP
> create_object FORAGE
> {
>   number_of_groups           2
>   number_of_objects          5
>   group_placement_radius     3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players       120
>   max_distance_to_players       40
>   min_distance_group_placement  9
>   max_distance_to_other_zones  7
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
>   min_distance_group_placement  9
>   max_distance_to_other_zones  7
> }
> endif
>
> create_object WOLF
> {
>   number_of_objects          2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_group_placement 12
>   min_distance_to_players    30
>   max_distance_to_players    40
> }
> ```

**Vitruvius:** `FORAGE` must lie at least 120 tiles from the players and at most 40. No tile does both, so none is placed. The two numbers have changed places.

So it should stand:

```rms
create_object FORAGE
{
  number_of_groups           2
  number_of_objects          5
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players       40
  max_distance_to_players       120
  min_distance_group_placement  9
  max_distance_to_other_zones  7
}
```

Nothing else here troubles me. Try it in the game.

---

### 484

> **They ask:** Please check this before I share the map.
>
> ```rms
> <LAND_GENERATION>
>   create_land
>   {
>     terrain_type OUTSIDE_FOREST
>     land_percent 100
>     base_size 0
>     land_position 5 95
>   }
>
>   create_land
>   {
>     terrain_type OUTSIDE_FOREST
>     land_percent 100
>     base_size 0
>     land_position 95 95
>   }
>
>   if MAPSIZE_ABOVE_COLOSSAL
>     #const FOREST_BASE 6
>   elseif MAPSIZE_ABOVE_MASSIVE
>     #const FOREST_BASE 5
>   elseif MAPSIZE_ABOVE_GIANT
>     #const FOREST_BASE 4
>   elseif MAPSIZE_ABOVE_MEDIUM
>     #const FOREST_BASE 3
>   else
>     #const FOREST_BASE 2
>   endif
>
>   #const FOREST_CLUMPING 15
>   #const FOREST_AVOIDANCE 8
>   #const FOREST_ELEVATION 0
>   #const FOREST_IDENTIFICATION 500
>   #const FOREST_ZONE 0
>   #const FOREST_AVOIDANCE 0
> ```

**Vitruvius:** Nothing is broken here: every one of the 2 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. I take for granted that `OUTSIDE_FOREST` is defined in a part you did not send. So I change nothing. I will not invent a fault to please you.

---

### 485

> **They ask:** Look at my numbers, please. Is one impossible?
>
> ```rms
> <TERRAIN_GENERATION>
>   if COLLAPSE
>     create_terrain FIRST_TRANSITION
>     {
>       base_terrain WATER_A
>       land_percent 100
>       number_of_clumps 512
>       set_scale_by_groups
>     }
>
>     create_terrain FIRST_TRANSITION
>     {
>       base_terrain WATER_A
>       land_percent 100
>       number_of_clumps 512
>       set_scale_by_groups
>     }
>
>     create_terrain FIRST_TRANSITION
>     {
>       base_terrain WATER_A
>       land_percent 1000
>       number_of_clumps 512
>       set_scale_by_groups
>     }
>
>     create_terrain FIRST_TRANSITION
>     {
>       base_terrain WATER_A
>       land_percent 100
>       number_of_clumps 512
>       set_scale_by_groups
>     }
>   endif
>
>   create_terrain PLACEHOLDER_TERRAIN
>   {
>     base_terrain FIRST_TRANSITION
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 3
>   }
> ```

**Vitruvius:** A percentage cannot pass 100, and here it does. I took the zeros away, which leaves 100. If you meant another share, write that.

Here it is as it should be:

```rms
create_terrain FIRST_TRANSITION
{
  base_terrain WATER_A
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
}
```

The rest is in order. I take for granted that `FIRST_TRANSITION`, `WATER_A` are defined in a part you did not send.

---

### 486

> **They ask:** This is out of a real map, and I spoiled it. Find out how.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain MELCINA
> {
>   base_terrain                   LAYER_E
>   spacing_to_other_terrain_types 1
>   land_percent                   100
>   number_of_clumps               1000
>   set_flat_terrain_only
>   height_limits 0 0
> }
>
>   create_terrain MELCINA
> {
>   base_terrain                   LAYER_E
>   spacing_to_other_terrain_types 1
>   land_percent                   100
>   number_of_clumps               1000
>   set_flat_terrain_only
>   height_limits 0 0
> }
>
>   create_terrain WOODIES
> {
> if PH_FROZEN
>   base_terrain         LAYER_A
> else
>   base_terrain         LAYER_C
> endif
>
>   if TINY_MAP
>   spacing_to_other_terrain_types 3
>   elseif SMALL_MAP
>   spacing_to_other_terrain_types 3
>   else
>   spacing_to_other_terrain_types 4
>   endif
>
>   if TINY_MAP
>   land_percent                   5
>   elseif SMALL_MAP
>   land_percent                   6
>   elseif MEDIUM_MAP
>   land_percent                   7 /* 8*/
>   else
>   land_percent                   7 /* 9 */
>   endif
>   number_of_clumps               12
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> if 2_TEAM_GAME
>   if TEAM1_SIZE2
>     if TEAM2_SIZE2
>
> #define STM_SPLITFOREST
>
>     else
>
> #define STM_STANDARDFOREST
>
>     endif
>   elseif TEAM1_SIZE3
>     if TEAM2_SIZE3
>
> #define STM_SPLITFOREST
>
>     else
>
> #define STM_STANDARDFOREST
>
>     endif
>
>   elseif TEAM1_SIZE4
>
>     if TEAM2_SIZE4
>
> #define STM_SPLITFOREST
>
>     else
>
> #define STM_STANDARDFOREST
>
>     endif
>   else
>
> #define STM_STANDARDFOREST
>
>   endif
>
> elseif 2_PLAYER_GAME
>
> #define STM_SPLITFOREST
>
> else
>
> #define STM_STANDARDFOREST
>
> endif
> ```

**Vitruvius:** Before `*/` a space is missing. The mark must stand alone, or the remark never ends.

The piece mended:

```rms
/* 8 */
```

I found nothing else wrong in what you sent.

---

### 487

> **They ask:** Give me a full list of what is broken, and the cure for each.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DLC_MANGROVESHALLOW {
>   base_terrain DLC_JUNGLEGRASS
>   set_avoid_player_start_areas 27
>   land_percent 100
>   number_of_clumps 9320
> }
>
> create_terrain DLC_JUNGLEGRASS {
>   base_terrain DLC_MANGROVESHALLOW
>   spacing_to_other_terrain_types 11
>   land_percent 100
>   number_of_clumps 9320
> }
>
> create_terrain BEACH_SAND {
>   base_terrain DLC_JUNGLEGRASS
>   land_percent 100
>   number_of_clumps 9320
>   set_avoid_player_start_areas 25
> }
> create_terrain DESERT {
>   base_terrain BEACH_SAND
>   land_percent 100
>   number_of_clumps 9320
>   terrain_mask 1
> }
> create_terrain PALM_DESERT {
>   base_terrain BEACH_SAND
>   land_percent 1
>   number_of_clumps 12
>   set_scale_by_groups
>   spacing_to_other_terrain_types 3
>   terrain_mask 2
> }
> }
>
> create_terrain DESERT {
>   number_of_objects 5
>   base_terrain DLC_JUNGLEGRASS
>   land_percent 100
>   number_of_clumps 9320
>   set_avoid_player_start_areas 23
> }
> create_terrain DIRT2 {
>   base_terrain DLC_JUNGLEGRASS
>   land_percent 100
>   number_of_clumps 9320
>   set_avoid_player_start_areas 21
> }
> create_terrain DIRT2 {
>   base_terrain DLC_JUNGLEGRASS
>   land_percent 100
>   number_of_clumps 9320
>   set_avoid_player_start_areas 18
>   terrain_mask 1
> }
>
> create_terrain WET_BEACH {
>   base_terrain DLC_MANGROVESHALLOW
>   land_percent 14
>   number_of_clumps
>   set_scale_by_groups
>   terrain_mask 1
> }
>
> create_terrain DLC_MANGROVEFOREST {
>   base_terrain DLC_MANGROVESHALLOW
>   land_percent 8
>   number_of_clumps 46
>   set_scale_by_groups
>   spacing_to_other_terrain_types 3
> }
>
> /* perfect water
> create_terrain WATER {
>   base_terrain DLC_WATER5
>   land_percent 100
>   number_of_clumps 9320
>   terrain_mask 1
>   spacing_to_other_terrain_types 1
> }
> create_terrain WATER {
>   base_terrain DLC_WATER5
>   land_percent 100
>   number_of_clumps 9320
>   spacing_to_other_terrain_types 2
> }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** After `create_terrain PALM_DESERT` stands a second `}` that closes nothing. Take it out.

```rms
create_terrain PALM_DESERT {
  base_terrain BEACH_SAND
  land_percent 1
  number_of_clumps 12
  set_scale_by_groups
  spacing_to_other_terrain_types 3
  terrain_mask 2
}
```

**2.** In `create_terrain DESERT` stands `number_of_objects 5`, a word for `create_object`. `create_terrain` does not know it.

```rms
create_terrain DESERT {
  base_terrain DLC_JUNGLEGRASS
  land_percent 100
  number_of_clumps 9320
  set_avoid_player_start_areas 23
}
```

**3.** `number_of_clumps` stands there without its number. It needs one. Which you had, I cannot see; I wrote 46, so change it if you meant another.

```rms
create_terrain WET_BEACH {
  base_terrain DLC_MANGROVESHALLOW
  land_percent 14
  number_of_clumps 46
  set_scale_by_groups
  terrain_mask 1
}
```

**4.** The `*/` at the end of this remark is missing, and the remark swallows what comes after it. A later `*/` does not save you, for remarks may stand inside one another, and each needs its own end.

```rms
/* perfect water */
```

I found nothing else wrong in what you sent. I take for granted that `BEACH_SAND`, `WET_BEACH` are defined in a part you did not send.

---

### 488

> **They ask:** One of my settings is ignored, though it is spelled right.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain BASE_FOREST_TRANSITION_A
>     land_percent 4
>     number_of_clumps 128
>     set_scale_by_groups
> }
> terrain_mask 1
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain PLACEHOLDER_TERRAIN_A
>     land_percent 100
>     number_of_clumps 512
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     spacing_to_other_terrain_types 3
>   }
>
>   create_terrain BASE_FOREST_TRANSITION_A
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 3
>     number_of_clumps 64
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain BASE_FOREST_TRANSITION_B
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 3
>     number_of_clumps 64
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain PLACEHOLDER_TERRAIN_A
>     land_percent 100
>     number_of_clumps 512
>   }
>
>   create_terrain BASE_FOREST_BLEND
>   {
>     base_terrain BASE_FOREST
>     land_percent 100
>     number_of_clumps 512
>     terrain_mask 1
>   }
>
>   create_terrain BASE_FOREST_BLEND
>   {
>     base_terrain BASE_FOREST
>     land_percent 100
>     number_of_clumps 512
>     terrain_mask 1
>   }
> ```

**Vitruvius:** `terrain_mask 1` stands below the `}` of `create_terrain BASE_TERRAIN`, outside every block, and there it means nothing. It belongs inside.

Mended:

```rms
create_terrain BASE_TERRAIN
{
  base_terrain BASE_FOREST_TRANSITION_A
  land_percent 4
  number_of_clumps 128
  set_scale_by_groups
  terrain_mask 1
}
```

I found nothing else wrong in what you sent. I take for granted that `BASE_TERRAIN`, `BASE_FOREST_TRANSITION_A`, `BASE_FOREST_TRANSITION_B`, `BASE_FOREST_BLEND`, `BASE_FOREST` are defined in a part you did not send.

---

### 489

> **They ask:** Short answer: which line, and what should it be?
>
> ```rms
> <LAND_GENERATION>
> base_terrain PINE_FOREST
> start random
> percent_chance 50 #define FROZENALIGATOR
> percent_chance 50 #define NORMALALIGATOR
> end_random
>
> create_land
> {
> if FROZENALIGATOR
>   terrain_type ICE
> else
>   terrain_type WATER
> endif
>
> land_percent 60
>
> /* 50 */
> base_size 10
> left_border 18
> right_border 18
> top_border 18
> bottom_border 18
> zone 1
> }
>
> create_player_lands
> {
>  terrain_type GRASS
> land_percent 20
> base_size 19
> left_border 3
> right_border 3
> top_border 3
> bottom_border 3
> border_fuzziness 1
> other_zone_avoidance_distance 30
> }
>
> /* ****************************************************** */
> <TERRAIN_GENERATION>
>
> create_terrain PINE_FOREST
> {
> if FROZENALIGATOR
> base_terrain ICE
> else
>   base_terrain WATER
> endif
>
>   spacing_to_other_terrain_types 3
> if FROZENALIGATOR
> land_percent 5
> else
>   land_percent 11
> endif
>
>   number_of_clumps 90
> clumping_factor 1
>   set_avoid_player_start_areas
>   set_scale_by_groups
> } #define STANDARD_RESOURCES
> if TINY_MAP #define TEAM_RANDOM
> elseif SMALL_MAP #define TEAM_RANDOM
> endif
>  #define TEAM_RANDOM
>
> /* ****************************************************** */
>
> <OBJECTS_GENERATION> #define TCMODE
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

### 490

> **They ask:** Everything below a comment is ignored.
>
> ```rms
> <LAND_GENERATION>
> create_land
> {
>   terrain_type        LAYER_A     /* Set the Terrain type for this land */
>   number_of_tiles         1      /* The number of tiles for this land */
>   land_position           99 0      /* Land location X Y */
>   land_id                 12        /* land id set to 12 */
>   zone 12
> }
> create_land
> {
>   terrain_type        LAYER_A     /* Set the Terrain type for this land */
>   number_of_tiles         1      /* The number of tiles for this land */
>   land_position           99 99      /* Land location X Y */
>   land_id                 13        /* land id set to 13 */
>   zone 13
> }
> create_land
> {
>   terrain_type        LAYER_A     /* Set the Terrain type for this land */
>   number_of_tiles         1      /* The number of tiles for this land */
>   land_position           0 99      /* Land location X Y */
>   land_id                 14        /* land id set to 14 */
>   zone 14
> }
> create_land
> {
>   terrain_type        LAYER_A     /* Set the Terrain type for this land */
>   number_of_tiles         1      /* The number of tiles for this land */
>   land_position           0 0        /* Land location X Y */
>   land_id                 15        /* land id set to 15 */
>   zone 15
> }
> create_land
> {
>   terrain_type        LAYER_A     /* Set the Terrain type for this land */
>   number_of_tiles         1      /* The number of tiles for this land */
>   land_position           50 0      /* Land location X Y */
>   land_id                 16        /* land id set to 16 */
>   zone 16
> }
> create_land
> {
>   terrain_type        LAYER_A     /* Set the Terrain type for this land
>   number_of_tiles         1      /* The number of tiles for this land */
>   land_position           0 50      /* Land location X Y */
>   land_id                 17        /* land id set to 17 */
>   zone 17
> }
> ```

**Vitruvius:** The `*/` at the end of this remark is missing, and the remark swallows what comes after it. A later `*/` does not save you, for remarks may stand inside one another, and each needs its own end.

Mended:

```rms
/* Set the Terrain type for this land */
```

I found nothing else wrong in what you sent.

---

### 491

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <OBJECTS_GENERATION>
> if GIGANTIC_MAP
> create_object STONE
> {
>   number_of_groups           5
>   number_of_objects          4
>   group_variance             1
>   group_placement_radius     2
>   set_tight_grouping
>   set_loose_grouping
>   set_gaia_object_only
>   min_distance_to_players       40
>   min_distance_group_placement  9
> }
> endif
>
> create_object DORADO
> {
>   number_of_objects 400
>   set_scaling_to_map_size
>   set_gaia_object_only
>   Max_Distance_To_Other_Zones 5
>      min_distance_group_placement 9
> }
>
> create_object SHORE_FISH
> {
>   number_of_objects                   100
>   set_scaling_to_map_size
>   set_gaia_object_only
>  min_distance_group_placement  7
> }
>
>   create_elevation        4
>   {
>     base_terrain                GRASS
>     number_of_clumps     50
>     number_of_tiles     750
>     set_scale_by_groups
>   }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `set_tight_grouping` and `set_loose_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_tight_grouping`, which stands first; if you want the other, change the word.

```rms
create_object STONE
{
  number_of_groups           5
  number_of_objects          4
  group_variance             1
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players       40
  min_distance_group_placement  9
}
```

**2.** `Max_Distance_To_Other_Zones` has capitals, and this language tells large letters from small ones. Commands are written small: `max_distance_to_other_zones`.

```rms
create_object DORADO
{
  number_of_objects 400
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 5
     min_distance_group_placement 9
}
```

**3.** The heading `<ELEVATION_GENERATION>` is missing before `create_elevation 4`. Each command belongs to its section, and without the heading this one stands in the section above.

```rms
<ELEVATION_GENERATION>
  create_elevation        4
  {
    base_terrain                GRASS
    number_of_clumps     50
    number_of_tiles     750
    set_scale_by_groups
  }
```

The rest of the piece is sound. The game has the last word.

---

### 492

> **They ask:** How large will this get? I am confused by my own script.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain MIDDLE_TERRAIN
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
>     base_terrain MIDDLE_TERRAIN
>     land_percent 100
>   number_of_tiles 200
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 1
>     beach_terrain BEACH_TERRAIN
>   }
>
>   create_terrain MIDDLE_EDGE
>   {
>     base_terrain MIDDLE_TERRAIN
>     number_of_tiles (96 * MAPSCALE_SIDE)
>     number_of_clumps (96 * MAPSCALE_SIDE)
>     beach_terrain BEACH_TERRAIN
>   }
>
>   create_terrain MIDDLE_TERRAIN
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
>     base_terrain MIDDLE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 1
>     beach_terrain BEACH_TERRAIN
>   }
>
>   create_terrain MIDDLE_EDGE
>   {
>     base_terrain MIDDLE_TERRAIN
>     number_of_tiles (80 * MAPSCALE_SIDE)
>     number_of_clumps (80 * MAPSCALE_SIDE)
>     beach_terrain BEACH_TERRAIN
>   }
>
>   create_terrain MIDDLE_TERRAIN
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
>     base_terrain MIDDLE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 1
>     beach_terrain BEACH_TERRAIN
>   }
>
>   create_terrain MIDDLE_EDGE
>   {
>     base_terrain MIDDLE_TERRAIN
>     number_of_tiles (64 * MAPSCALE_SIDE)
>     number_of_clumps (64 * MAPSCALE_SIDE)
>     beach_terrain BEACH_TERRAIN
>   }
> ```

**Vitruvius:** `land_percent` and `number_of_tiles` exclude each other, and `create_terrain PLACEHOLDER_TERRAIN_A` has both. Keep one. I kept the percentage, for that grows with the size of the map.

Mended:

```rms
create_terrain PLACEHOLDER_TERRAIN_A
{
  base_terrain MIDDLE_TERRAIN
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
  spacing_to_other_terrain_types 1
  beach_terrain BEACH_TERRAIN
}
```

Nothing else here troubles me. Try it in the game. I take for granted that `MIDDLE_TERRAIN`, `BEACH_TERRAIN`, `MIDDLE_EDGE` are defined in a part you did not send.

---

### 493

> **They ask:** Please check this before I share the map.
>
> ```rms
> <TERRAIN_GENERATION>
>   if COLLAPSE
>     create_terrain MIDDLE_FOREST
>     {
>       base_terrain BASE_FOREST
>       land_percent 100
>       number_of_clumps 512
>     }
>
>     create_terrain MIDDLE_FOREST
>     {
>       base_terrain BASE_FOREST
>       land_percent 100
>       number_of_clumps 512
>     }
>
>     create_terrain MIDDLE_FOREST
>     {
>       base_terrain BASE_FOREST
>       land_percent 100
>       number_of_clumps 512
>     }
>
>     create_terrain MIDDLE_FOREST
>     {
>       base_terrain BASE_FOREST
>       land_percent 100
>       number_of_clumps 512
>     }
>
>     create_terrain MIDDLE_FOREST
>     {
>       base_terrain BASE_FOREST
>       land_percent 100
>       number_of_clumps 512
>     }
>
>     create_terrain MIDDLE_FOREST
>     {
>       base_terrain BASE_FOREST
>       land_percent 100
>       number_of_clumps 512
>     }
>
>     create_terrain MIDDLE_FOREST
>     {
>       base_terrain BASE_FOREST
>       land_percent 100
>       number_of_clumps 512
>     }
>
>     create_terrain MIDDLE_FOREST
>     {
>       base_terrain BASE_FOREST
>       land_percent 100
>       number_of_clumps 512
>     }
>
>     create_terrain MIDDLE_FOREST
>     {
>       base_terrain BASE_FOREST
>       land_percent 100
>       number_of_clumps 512
>     }
>
>     create_terrain MIDDLE_FOREST
>     {
>       base_terrain BASE_FOREST
>       land_percent 100
>       number_of_clumps 512
>     }
>
>     create_terrain MIDDLE_FOREST
>     {
>       base_terrain BASE_FOREST
>       land_percent 100
>       number_of_clumps 512
>     }
>
>     create_terrain MIDDLE_FOREST
>     {
>       base_terrain BASE_FOREST
>       land_percent 100
>       number_of_clumps 512
>     }
>
>     create_terrain MIDDLE_FOREST
>     {
>       base_terrain BASE_FOREST
>       land_percent 100
>       number_of_clumps 512
>     }
>
>     create_terrain MIDDLE_FOREST
>     {
>       base_terrain BASE_FOREST
>       land_percent 100
>       number_of_clumps 512
>     }
>
>     create_terrain MIDDLE_FOREST
>     {
>       base_terrain BASE_FOREST
>       land_percent 100
>       number_of_clumps 512
>     }
>
>     create_terrain MIDDLE_FOREST
>     {
>       base_terrain BASE_FOREST
>       land_percent 100
>       number_of_clumps 512
>     }
>   endif
> ```

**Vitruvius:** I find no fault in it: every one of the 16 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. I take for granted that `MIDDLE_FOREST`, `BASE_FOREST` are defined in a part you did not send. Whether it plays well is another question, and that one the game must answer.

---

### 494

> **They ask:** Can you mend this?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object DLC_DRAGONTREE {
>   number_of_objects 13
>   terrain_to_place_on GRASS
>   set_scaling_to_map_size
> }
>
> /* plantable relic carts */
> create_object TURKEY {
>   number_of_objects rnd(29, 32)
>   terrain_to_place_on GRASS
>   set_scaling_to_map_size
>   temp_min_distance_group_placement 1
> }
>
> /* harmless monkeys */
> create_object WILD_HORSE {
>   number_of_objects 5
>   group_variance 2
>   group_placement_radius 3
>   terrain_to_place_on GRASS
>   set_scaling_to_map_size
>   temp_min_distance_group_placement 6
> }
>
> /* usless plants as decoration */
>
> create_object PLANT_DEAD {
>   number_of_objects 9320
>   terrain_to_place_on FARM_33%
>   set_scaling_to_map_size
>   temp_min_distance_group_placement 3
> }
> create_object PLANT_DEAD {
>   number_of_objects 9320
>   terrain_to_place_on FARM_67%
>   set_scaling_to_map_size
>   temp_min_distance_group_placement 3
> }
> ```

**Vitruvius:** The game splits the script at every space, so `rnd(29, 32)` falls in two. Write it in one piece: `rnd(29,32)`.

Put this in its place:

```rms
create_object TURKEY {
  number_of_objects rnd(29,32)
  terrain_to_place_on GRASS
  set_scaling_to_map_size
  temp_min_distance_group_placement 1
}
```

I found nothing else wrong in what you sent.

---

### 495

> **They ask:** Just show me the faulty line and its cure.
>
> > *[Map of 3,855 characters, whole in the lesson itself.]*

**Vitruvius:** Wrong:

```rms
else if EXTRA_HIGH_FOREST
```

Right:

```rms
elseif EXTRA_HIGH_FOREST
```

`else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

---

### 496

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> <LAND_GENERATION>
>
> base_terrain GRASS2
>
> start_random
> percent_chance 50
> #define LEFTRIGHT
> percent_chance 50
> #define TOPBOTTOM
>
> if LEFTRIGHT
>
> create_land
> {
> terrain_type JUNGLE
> land_percent 100
> border_fuzziness 15
> clumping_factor 20
> top_border 91
> bottom_border 0
> }
>
> create_land
> {
> terrain_type JUNGLE
> land_percent 100
> border_fuzziness 15
> clumping_factor 20
> top_border 0
> bottom_border 91
> }
>
> create_land
> {
> terrain_type WATER
> land_percent 100
> border_fuzziness 15
> clumping_factor 20
> left_border 0
> right_border 90
> }
>
> create_land
> {
> terrain_type WATER
> land_percent 100
> border_fuzziness 15
> clumping_factor 20
> left_border 90
> right_border 0
> }
>
> elseif TOPBOTTOM
>
> create_land
> {
> terrain_type WATER
> land_percent 100
> border_fuzziness 15
> clumping_factor 20
> top_border 90
> bottom_border 0
> }
>
> create_land
> {
> terrain_type WATER
> land_percent 100
> border_fuzziness 15
> clumping_factor 20
> top_border 0
> bottom_border 90
> }
>
> create_land
> {
> terrain_type JUNGLE
> land_percent 100
> border_fuzziness 15
> clumping_factor 20
> left_border 0
> right_border 91
> }
>
> create_land
> {
> terrain_type JUNGLE
> land_percent 100
> border_fuzziness 15
> clumping_factor 20
> left_border 91
> right_border 0
> }
>
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `start_random` is opened and never closed: `end_random` is missing. Without it the lots do not end where you meant.

```rms
start_random
percent_chance 50
#define LEFTRIGHT
percent_chance 50
#define TOPBOTTOM
end_random
```

**2.** The `endif` that belongs to `if LEFTRIGHT` is gone. Each `if` needs one, however many `elseif` stand between.

```rms
if LEFTRIGHT

create_land
{
terrain_type JUNGLE
land_percent 100
border_fuzziness 15
clumping_factor 20
top_border 91
bottom_border 0
}

create_land
{
terrain_type JUNGLE
land_percent 100
border_fuzziness 15
clumping_factor 20
top_border 0
bottom_border 91
}

create_land
{
terrain_type WATER
land_percent 100
border_fuzziness 15
clumping_factor 20
left_border 0
right_border 90
}

create_land
{
terrain_type WATER
land_percent 100
border_fuzziness 15
clumping_factor 20
left_border 90
right_border 0
}

elseif TOPBOTTOM

create_land
{
terrain_type WATER
land_percent 100
border_fuzziness 15
clumping_factor 20
top_border 90
bottom_border 0
}

create_land
{
terrain_type WATER
land_percent 100
border_fuzziness 15
clumping_factor 20
top_border 0
bottom_border 90
}

create_land
{
terrain_type JUNGLE
land_percent 100
border_fuzziness 15
clumping_factor 20
left_border 0
right_border 91
}

create_land
{
terrain_type JUNGLE
land_percent 100
border_fuzziness 15
clumping_factor 20
left_border 91
right_border 0
}

endif
```

Nothing else here troubles me. Try it in the game.

---

### 497

> **They ask:** The GOLD near each town is missing.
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
> min_distance_to_players 10
> max_distance_to_players 12
> min_distance_group_placement 3
> }
>
> create_object GOLD
> {
> number_of_objects 7
> group_placement_radius 3
> set_tight_grouping
> set_place_for_every_player
> min_distance_to_players 12
> max_distance_to_players 16
> min_distance_group_placement 6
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
> min_distance_to_players 17
> max_distance_to_players 24
> min_distance_group_placement 7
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
> min_distance_to_players 25
> max_distance_to_players 32
> min_distance_group_placement 7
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
> min_distance_to_players 12
> max_distance_to_players 17
> min_distance_group_placement 6
> max_distance_to_other_zones 7
> }
> ```

**Vitruvius:** `set_gaia_object_only` is missing. No player can own GOLD, so `set_place_for_every_player` needs it beside it, or nothing is placed.

Mended:

```rms
create_object GOLD
{
number_of_objects 7
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 12
max_distance_to_players 16
min_distance_group_placement 6
max_distance_to_other_zones 7
}
```

Nothing else here troubles me. Try it in the game.

---

### 498

> **They ask:** Are my chances right?
>
> ```rms
> <LAND_GENERATION>
> start_random
> percent_chance 40
> #define TOPBOTTOM
> percent_chance 50
> #define LEFTRIGHT
> end_random
>
> if TOPBOTTOM
>
> create_land
> {
> terrain_type WATER
> land_percent 100
> top_border 85
> left_border 40
> right_border 40
> border_fuzziness 15
> clumping_factor 20
> }
>
> create_land
> {
> terrain_type WATER
> land_percent 100
> bottom_border 85
> left_border 40
> right_border 40
> border_fuzziness 15
> clumping_factor 20
> }
>
> elseif LEFTRIGHT
>
> create_land
> {
> terrain_type WATER
> land_percent 100
> left_border 85
> top_border 40
> bottom_border 40
> border_fuzziness 15
> clumping_factor 20
> }
>
> create_land
> {
> terrain_type WATER
> land_percent 100
> right_border 85
> top_border 40
> bottom_border 40
> border_fuzziness 15
> clumping_factor 20
> }
>
> endif
>
> create_player_lands
> {
> terrain_type GRASS
> land_percent 100
> base_size 9
> top_border 11
> bottom_border 11
> left_border 11
> right_border 11
> clumping_factor 15
> set_zone_by_team
> }
>
> <TERRAIN_GENERATION>
>
> create_terrain FOREST
> {
> base_terrain LEAVES
> land_percent 100
> spacing_to_other_terrain_types 2
> }
>
> create_terrain FOREST
> {
> base_terrain LEAVES
> land_percent 100
> spacing_to_other_terrain_types 2
> }
>
> create_terrain FOREST
> {
> base_terrain LEAVES
> land_percent 100
> spacing_to_other_terrain_types 2
> }
>
> create_terrain FOREST
> {
> base_terrain LEAVES
> land_percent 100
> spacing_to_other_terrain_types 2
> }
> ```

**Vitruvius:** The chances add up to only 90. In the rest of the games none of them is drawn. Together they should make 100, so I raised the first of them.

The piece mended:

```rms
start_random
percent_chance 50
#define TOPBOTTOM
percent_chance 50
#define LEFTRIGHT
end_random
```

The rest of the piece is sound. The game has the last word.

---

[Next page](wounds_v1_18.md)
