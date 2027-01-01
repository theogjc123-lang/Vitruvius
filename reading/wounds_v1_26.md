# Bug and cure: real maps, broken and mended, page 26 of 34

### 734

> **They ask:** I set the size in two ways, to be sure. Is that good?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain SHALLOW
> {
>   base_terrain                   WATER
> land_percent 3
> number_of_clumps 99
>   set_avoid_player_start_areas
> }
>
> create_terrain JUNGLE
> {
>   base_terrain                   GRASS2
>   spacing_to_other_terrain_types 5
>   land_percent                   8
>   number_of_clumps               15
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> create_terrain LEAVES
> {
>   base_terrain                   GRASS2
>   land_percent                   9
>   number_of_tiles 900
>   number_of_clumps               26
>   spacing_to_other_terrain_types 1
>   set_scale_by_size
> }
> ```

**Vitruvius:** You give the size of `create_terrain LEAVES` twice, once in percent and once in tiles. Only one of them may stand there.

So it should stand:

```rms
create_terrain LEAVES
{
  base_terrain                   GRASS2
  land_percent                   9
  number_of_clumps               26
  spacing_to_other_terrain_types 1
  set_scale_by_size
}
```

The rest is in order.

---

### 735

> **They ask:** Short answer: which line, and what should it be?
>
> ```rms
> <PLAYER_SETUP>
>   random_placement
>
> <LAND_GENERATION>
> create_player_lands
> {
> terrain_type    GRASS2
> land_peercent    100
> base_size    15
> }
>
> create_land
> {
> terrain_type    WATER
> land_percent    1
> }
>
> create_land
> {
> terrain_type    WATER
> land_percent    1
> }
>
> create_land
> {
> terrain_type    WATER
> land_percent    1
> }
>
> create_land
> {
> terrain_type    WATER
> land_percent    1
> }
>
> <TERRAIN_GENERATION>
>
> create_terrain LEAVES
> {
>   base_terrain        GRASS2
>   land_percent        35
>   number_of_clumps      12
>   clumping_factor      40
>   set_scale_by_groups
>   set_avoid_player_start_areas
>   spacing_to_other_terrain_types  4
> }
>
> create_terrain FOREST
> {
>   base_terrain        GRASS2
>   land_percent        18
>   number_of_clumps      23
>   set_scale_by_groups
>   set_avoid_player_start_areas
> }
> ```

**Vitruvius:** Wrong:

```rms
land_peercent    100
```

Right:

```rms
land_percent    100
```

In `create_player_lands` the word `land_peercent` is misspelt. It should be `land_percent`. There is no error message for this, so the line simply does nothing.

---

### 736

> **They ask:** Give me a full list of what is broken, and the cure for each.
>
> ```rms
> <LAND_GENERATION>
> base_terrain VODA
>
> create_player_lands
> {
>   terrain_type                     LAYER_A
>   land_percent                     35
>   base_size                        12
> if TINY_MAP
>   zone 8
> else
>   set_zone_randomly
> endif
> if TINY_MAP
>   left_border                      6
>   right_border                     6
>   top_border                       6
>   bottom_border                    6
>   border_fuzziness                 20
> elseif SMALL_MAP
>   left_border                      5
>   right_border                     5
>   top_border                       5
>   bottom_border                    5
>   border_fuzziness                 16
> else
>   left_border                      4
>   right_border                     4
>   top_border                       4
>   bottom_border                    4
>   border_fuzziness                 7
>   other_zone_avoidance_distance    7
> }
>
> /* ************** RESOURCE ISLANDS ************
>
> create_land
> {
>     terrain_type                     LAYER_C
>   land_percent                     1
>   border_fuzziness                 10
>   other_zone_avoidance_distance    7
>   land_id                          20
>   left_border                      25
>   right_border                     25
>   top_border                       25
>   bottom_border                    25
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** The `endif` that belongs to `if TINY_MAP` is gone. Each `if` needs one, however many `elseif` stand between.

```rms
create_player_lands
{
  terrain_type                     LAYER_A
  land_percent                     35
  base_size                        12
if TINY_MAP
  zone 8
else
  set_zone_randomly
endif
if TINY_MAP
  left_border                      6
  right_border                     6
  top_border                       6
  bottom_border                    6
  border_fuzziness                 20
elseif SMALL_MAP
  left_border                      5
  right_border                     5
  top_border                       5
  bottom_border                    5
  border_fuzziness                 16
else
  left_border                      4
  right_border                     4
  top_border                       4
  bottom_border                    4
  border_fuzziness                 7
endif
  other_zone_avoidance_distance    7
}
```

**2.** This remark is never closed. To the game everything after `/*` is remark until its own `*/` comes, so the script after it is not read.

```rms
/* ************** RESOURCE ISLANDS ************ */
```

Everything else may stay as it is. Generate the map and see.

---

### 737

> **They ask:** Please find the mistake.
>
> ```rms
> <LAND_GENERATION>
> base_terrain WATER
>
> create_land
> {
> terrain_type MED_WATER
> land_percent 100
> bottom_border 36
> top_border 36
> right_border 36
> left_border 36
> }
>
> start_random
> percent_chance 80
> #define LEFTRIGHT
> percent_chance 50
> #define TOPBOTTOM
> end_random
>
> if LEFTRIGHT
>
> create_player_lands
> {
> terrain_type GRASS2
> land_percent 100
> other_zone_avoidance_distance 7
> base_size 10
> left_border 8
> right_border 8
> top_border 4
> bottom_border 4
> set_zone_by_team
> clumping_factor 15
> }
>
> elseif TOPBOTTOM
>
> create_player_lands
> {
> terrain_type GRASS2
> land_percent 100
> other_zone_avoidance_distance 7
> base_size 10
> bottom_border 8
> top_border 8
> left_border 4
> right_border 4
> set_zone_by_team
> clumping_factor 15
> }
>
> endif
>
> <TERRAIN_GENERATION>
>
> create_terrain DIRT
> {
> base_terrain MED_WATER
> spacing_to_other_terrain_types 4
> land_percent 100
> }
>
> create_terrain WATER
> {
> base_terrain MED_WATER
> spacing_to_other_terrain_types 0
> land_percent 100
> }
> ```

**Vitruvius:** The chances add up to 130. Only the first 99 count, so what stands last is drawn less often than you wrote, or never. Together they should make 100, so I lowered the first of them.

Mended:

```rms
start_random
percent_chance 50
#define LEFTRIGHT
percent_chance 50
#define TOPBOTTOM
end_random
```

Nothing else here troubles me. Try it in the game.

---

### 738

> **They ask:** My SCOUT never appears, and the block looks right to me.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain WATER
> {
>   base_terrain ICY_BEACH
>   land_percent 100
>   number_of_clumps 1000
>   set_scale_by_groups
>   set_avoid_player_start_areas
>   set_flat_terrain_only
>   height_limits 0 0
>   spacing_to_other_terrain_types 1
> }
> create_terrain SNOW_FOREST /* player primary forest */
> {
>   base_terrain GRASS_SNOW
>   land_percent 15
>   number_of_clumps 16
>   set_avoid_player_start_areas
>   spacing_to_other_terrain_types 3
>   set_scale_by_groups
> }
> create_terrain SNOW
> {
>   base_terrain GRASS_SNOW
>   land_percent 50
>   number_of_clumps 32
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
> create_object SCOUT
> {
>   set_place_for_every_player
>   min_distance_to_players 9
>   max_distance_to_players 7
> }
> ```

**Vitruvius:** In `create_object SCOUT` the least distance, 9, is greater than the greatest, 7. The game finds no such place and lays nothing, without a word.

The piece mended:

```rms
create_object SCOUT
{
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}
```

Everything else may stay as it is. Generate the map and see. I take for granted that `ICY_BEACH` is defined in a part you did not send.

---

### 739

> **They ask:** Give me a full list of what is broken, and the cure for each.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain SECOND_TRANSITION
>   {
>     base_terrain OUTSIDE_TERRAIN
>     land_percent 6
>     number_of_clumps 80
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain OUTSIDE_TERRAIN
>   {
>     base_terrain PLACEHOLDER_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain FIRST_TRANSITION
>     land_percent 2
>     Number_Of_Clumps 32
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain OUTSIDE_TERRAIN
>   {
>     base_terrain SECOND_TRANSITION
>     land_percent 2
>     number_of_clumps 32
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain FORAGE_TERRAIN
>   {
>     base_terrain OUTSIDE_TERRAIN
>     land_percent 6
>     number_of_clumps 32
> }
> set_scale_by_groups
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** The block of `create_terrain OUTSIDE_TERRAIN` is opened and never closed: its `}` is missing. What follows is then read as if it still belonged to that block.

```rms
create_terrain OUTSIDE_TERRAIN
{
  base_terrain PLACEHOLDER_TERRAIN
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
}
```

**2.** `Number_Of_Clumps` has capitals, and this language tells large letters from small ones. Commands are written small: `number_of_clumps`.

```rms
create_terrain BASE_TERRAIN
{
  base_terrain FIRST_TRANSITION
  land_percent 2
  number_of_clumps 32
  set_scale_by_groups
  terrain_mask 1
}
```

**3.** `set_scale_by_groups` stands below the `}` of `create_terrain FORAGE_TERRAIN`, outside every block, and there it means nothing. It belongs inside.

```rms
create_terrain FORAGE_TERRAIN
{
  base_terrain OUTSIDE_TERRAIN
  land_percent 6
  number_of_clumps 32
  set_scale_by_groups
}
```

The rest of the piece is sound. The game has the last word. I take for granted that `SECOND_TRANSITION`, `OUTSIDE_TERRAIN`, `BASE_TERRAIN`, `FIRST_TRANSITION`, `FORAGE_TERRAIN` are defined in a part you did not send.

---

### 740

> **They ask:** Everything after a certain point is missing on the map, though each block looks right.
>
> ```rms
> <LAND_GENERATION>
>   create_player_lands
>   {
>     terrain_type PLACEHOLDER_GROUND
>     land_percent 100
>     base_size 12
>     set_circular_base
>     clumping_factor 15
>     top_border 3
>     left_border 3
>     right_border 4
>     bottom_border 4
>     border_fuzziness 1
>     base_elevation 2
>     other_zone_avoidance_distance RIVER_WIDTH
>     set_zone_by_team
>
>     if MAPSIZE_MINI
>       circle_radius 33 0
>     elseif MAPSIZE_TINY
>       circle_radius 34 1
>     elseif MAPSIZE_SMALL
>       circle_radius 34 1
>     elseif MAPSIZE_MEDIUM
>       circle_radius 35 2
>     elseif MAPSIZE_NORMAL
>       circle_radius 36 3
>     elseif MAPSIZE_LARGE
>       circle_radius 37 4
>     elseif MAPSIZE_HUGE
>       circle_radius 38 5
>     elseif MAPSIZE_GIANT
>       circle_radius 39 6
>     elseif MAPSIZE_MASSIVE
>       circle_radius 39 6
>     elseif MAPSIZE_ENORMOUS
>       circle_radius 39 6
>     elseif MAPSIZE_COLOSSAL
>       circle_radius 39 6
>     elseif MAPSIZE_INCREDIBLE
>       circle_radius 39 6
>     elseif MAPSIZE_MONSTROUS
>       circle_radius 39 6
>     elseif MAPSIZE_LUDICROUS
>       circle_radius 39 6
>     endif
>   }
>
>   create_elevation 5
>   {
>     enable_balanced_elevation
>     base_terrain PLACEHOLDER_GROUND
>
>     number_of_tiles (128 * MAPSCALE_AREA)
>     number_of_clumps (24 * MAPSCALE_AREA)
>   }
> ```

**Vitruvius:** The heading `<ELEVATION_GENERATION>` is missing before `create_elevation 5`. Each command belongs to its section, and without the heading this one stands in the section above.

The piece mended:

```rms
<ELEVATION_GENERATION>
  create_elevation 5
  {
    enable_balanced_elevation
    base_terrain PLACEHOLDER_GROUND

    number_of_tiles (128 * MAPSCALE_AREA)
    number_of_clumps (24 * MAPSCALE_AREA)
  }
```

I have read it, not played it: generate it once and look. I take for granted that `PLACEHOLDER_GROUND`, `RIVER_WIDTH` are defined in a part you did not send.

---

### 741

> **They ask:** This is out of a real map, and I spoiled it. Find out how.
>
> > *[Map of 3,235 characters, whole in the lesson itself.]*

**Vitruvius:** For things that belong to nobody, such as FORAGE, `set_place_for_every_player` works only together with `set_gaia_object_only`. That line is gone.

Put this in its place:

```rms
create_object FORAGE
{
number_of_objects 6
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 11
max_distance_to_players 12
min_distance_group_placement 5
}
```

Nothing else here troubles me. Try it in the game.

---

### 742

> **They ask:** Give me a full list of what is broken, and the cure for each.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object GOLD
> {
> number_of_objects 7
> number_of_groups 2
> group_placement_radius 3
> set_tight_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 24
> max_distance_to_players 13
> min_distance_group_placement 8
> max_distance_to_other_zones 7
> }
>
> create_object STONE
> {
> number_of_objects 5
> number_of_groups 2
> group_placement_radius 3
> set_tight_grouping
> set_place_for_every_player
> min_distance_to_players 15
> max_distance_to_players 25
> min_distance_group_placement 8
> max_distance_to_other_zones 7
> }
>
> create_object GOLD
> {
> number_of_objects 12
> number_of_groups 1
> set_tight_grouping
>   set_loose_grouping
> set_gaia_object_only
> terrain_to_place_on DESERT
> }
>
> <CONNECTION_GENERATION>
> create_connect_all_players_land
> {
> replace_terrain WATER SHALLOW
> replace_terrain MED_WATER SHALLOW
> replace_terrain DEEP_WATER SHALLOW
> terrain_cost WATER 7
> terrain_cost MD_WATER 9
> terrain_cost DEEP_WATER 15
> terrain_cost FOREST 7
> terrain_cost BAMBOO 7
> terrain_cost PALM_DESERT 7
> terrain_cost PINE_FOREST 7
> terrain_cost SHALLOW 3
> terrain_cost DESERT 1
> terrain_cost DIRT2 2
> terrain_cost DIRT3 3
> terrain_cost GRASS 2
> terrain_cost GRASS2 2
> terrain_cost GRASS3 2
> terrain_cost BEACH 7
> terrain_size WATER 4 1
> terrain_size MED_WATER 4 1
> terrain_size DEEP_WATER 4 1
> }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** In `create_object GOLD` the least distance, 24, is greater than the greatest, 13. The game finds no such place and lays nothing, without a word.

```rms
create_object GOLD
{
number_of_objects 7
number_of_groups 2
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 13
max_distance_to_players 24
min_distance_group_placement 8
max_distance_to_other_zones 7
}
```

**2.** `set_gaia_object_only` is missing. No player can own STONE, so `set_place_for_every_player` needs it beside it, or nothing is placed.

```rms
create_object STONE
{
number_of_objects 5
number_of_groups 2
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 15
max_distance_to_players 25
min_distance_group_placement 8
max_distance_to_other_zones 7
}
```

**3.** `set_tight_grouping` and `set_loose_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_tight_grouping`, which stands first; if you want the other, change the word.

```rms
create_object GOLD
{
number_of_objects 12
number_of_groups 1
set_tight_grouping
set_gaia_object_only
terrain_to_place_on DESERT
}
```

**4.** There is no `MD_WATER`. The name is `MED_WATER`. The game does not complain of a name it does not know, so you only see it on the map.

```rms
create_connect_all_players_land
{
replace_terrain WATER SHALLOW
replace_terrain MED_WATER SHALLOW
replace_terrain DEEP_WATER SHALLOW
terrain_cost WATER 7
terrain_cost MED_WATER 9
terrain_cost DEEP_WATER 15
terrain_cost FOREST 7
terrain_cost BAMBOO 7
terrain_cost PALM_DESERT 7
terrain_cost PINE_FOREST 7
terrain_cost SHALLOW 3
terrain_cost DESERT 1
terrain_cost DIRT2 2
terrain_cost DIRT3 3
terrain_cost GRASS 2
terrain_cost GRASS2 2
terrain_cost GRASS3 2
terrain_cost BEACH 7
terrain_size WATER 4 1
terrain_size MED_WATER 4 1
terrain_size DEEP_WATER 4 1
}
```

Nothing else here troubles me. Try it in the game.

---

### 743

> **They ask:** Is my comment style correct?
>
> ```rms
> /* ****************************************************** */
> <PLAYER_SETUP>
> random_placement
>
> /* ****************************************************** */
> <LAND_GENERATION>
> base_terrain DIRT
>
> create_player_lands
> {
>   terrain_type  DIRT
>   land_percent                     60
>   base_size                        15
>   border_fuzziness                 15
>   clumping_factor                  15
> }
>
> /* ****************************************************** */
> <TERRAIN_GENERATION>
>
> // PRIMARY FOREST
> create_terrain PALM_DESERT
> {
>   base_terrain                   DIRT
>   spacing_to_other_terrain_types 5
>   land_percent                   14
>   number_of_clumps               11
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> /* PATCHES */
> create_terrain DESERT
> {
>   base_terrain                   DIRT
>   number_of_clumps               16
>   spacing_to_other_terrain_types 0
>   land_percent                   20
>   set_scale_by_size
> }
>
> create_terrain DIRT3
> {
>   base_terrain                   DIRT
>   number_of_clumps               24
>   spacing_to_other_terrain_types 1
>   land_percent                   2
>   set_scale_by_size
> }
> ```

**Vitruvius:** That is a remark as C or XS writes it. Here only `/* ... */` is one, with spaces inside the marks.

Mended:

```rms
/* PRIMARY FOREST */
```

Everything else may stay as it is. Generate the map and see.

---

### 744

> **They ask:** Find the bug in this.
>
> ```rms
> <PLAYER_SETUP>
> random_placement
> behavior_version 1
>
> effect_amount SET_ATTRIBUTE LAZY_VILLAGER ATTR_DEAD_ID 83
> effect_amount SET_ATTRIBUTE LAZY_VILLAGER ATTR_HITPOINTS 0
>
> if EMPIRE_WARS
>   if DARK_AGE_START
>     #define EW_DARK
>     effect_amount MOD_RESOURCE AMOUNT_STARTING_WOOD ATTR_ADD -30
>     effect_amount MOD_RESOURCE AMOUNT_STARTING_FOOD ATTR_ADD -100
>     effect_amount GAIA_ADD_ATTRIBUTE HERDABLE_A ATTR_STORAGE_VALUE -30
>     effect_amount GAIA_SET_ATTRIBUTE HERDABLE_A ATTR_HITPOINTS 0
>     #const EW_REVEALER 851 /* ES Flag */
>     effect_amount SET_ATTRIBUTE EW_REVEALER ATTR_LINE_OF_SIGHT 18
>     effect_amount SET_ATTRIBUTE EW_REVEALER ATTR_HITPOINTS 0
>   elseif FEUDAL_AGE_START
>     #define EW_FEUDAL
>   elseif CASTLE_AGE_START
>     #define EW_CASTLE
>   elseif IMPERIAL_AGE_START
>     #define EW_IMPERIAL
>   elseif POST_IMPERIAL_AGE_START
>     #define EW_POST
>   else
>     #define EW_DEFAULT
>   endif
> endif
>
> /* =================================================================================================== */
> <LAND_GENERATION>
> base_terrain GRASS2
>
> create_land {
> terrain_type DLC_CRACKED
> land_percent 1
> land_position rnd(45,55) rnd(45,55)
> }
>
> create_player_lands {
> terrain_type GRASS
> number_of_tiles 1436
> base_size 16
> }
>
> create_land {
> terrain_type DLC_CRACKED
> land_percent 1
> min_placement_distance 20
> }
>
> create_land {
> terrain_type DLC_CRACKED
> land_percent 1
> min_placement_distance 20
> }
>
> create_land {
> terrain_type DLC_CRACKED
> land_percent 1
> min_placement_distance 20
> }
>
> /* =================================================================================================== */
> <ELEVATION_GENERATION>
>
> create_elevation 5 {
>   base_terrain GRASS2
>   if TINY_MAP number_of_tiles 3500
>   elseif SMALL_MAP number_of_tiles 5200
>   elseif MEDIUM_MAP number_of_tiles 7000
>   elseif LARGE_MAP number_of_tiles 10000
>   elseif HUGE_MAP number_of_tiles 12000
>   elseif GIGANTIC_MAP number_of_tiles 14500
>   elseif LUDIKRIS_MAP number_of_tiles 57500
>   endif
>   number_of_clumps 15
>   set_scale_by_groups
>   enable_balanced_elevation
> }
>
> /* =================================================================================================== */
> <TERRAIN_GENERATION>
> color_correction CC_AUTUMN
>
> create_terrain LEAVES {
>   base_terrain GRASS2
>   land_percent 32
>   number_of_clumps 12
>   clumping_factor 40
>   set_scale_by_groups
>   set_avoid_player_start_areas 20
>   spacing_to_other_terrain_types 4
> }
>
> create_terrain GRASS2 {
>   base_terrain GRASS
>   land_percent 100
>   number_of_clumps 9320
> }
> ```

**Vitruvius:** I find no fault in it: every one of the 8 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. I take for granted that `LAZY_VILLAGER` is defined in a part you did not send. Leave it as it is. If something looks odd in the game, tell me what you see and show me the rest.

---

### 745

> **They ask:** This is out of a real map, and I spoiled it. Find out how.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain WATER
> {
> base_terrain DLC_CRACKED
> land_percent 2
> number_of_clumps 10
> spacing_to_other_terrain_types 1
> set_avoid_player_start_areas
> }
>
> create_terrain DLC_SAVANNAH
> {
> base_terrain ROAD
> land_percent 100
> number_of_clumps 100
> }
>
> create_terrain DLC_SAVANNAH
> {
> base_terrain ROAD
> land_percent 100
> number_of_clumps 100
> }
>
> create_terrain DLC_SAVANNAH
> {
> base_terrain ROAD
> land_percent 100
> number_of_clumps 100
> }
>
> create_terrain DLC_SAVANNAH
> {
> base_terrain ROAD2
> land_percent 100
> number_of_clumps 100
> }
>
> create_terrain DLC_SAVANNAH
> {
> base_terrain ROAD2
> land_percent 100
> number_of_clumps 100
> }
>
> create_terrain DLC_SAVANNAH
> {
> base_terrain ROAD2
> land_percent 100
> number_of_clumps 100
> }
>
> create_terrain DLC_SAVANNAH
> {
> base_terrain DLC_DESERTGRAVEL
> land_percent 100
> number_of_clumps 100
> }
>
> create_terrain DLC_SAVANNAH
> {
> base_terrain DLC_DESERTGRAVEL
> land_percent 1000
> number_of_clumps 100
> }
> ```

**Vitruvius:** `land_percent 1000` is more than the whole map. The value goes from 0 to 100. I suppose a zero slipped in, and wrote 100; look whether that is what you wanted.

So it should stand:

```rms
create_terrain DLC_SAVANNAH
{
base_terrain DLC_DESERTGRAVEL
land_percent 100
number_of_clumps 100
}
```

The rest is in order.

---

### 746

> **They ask:** Everything after a certain point is missing on the map, though each block looks right.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object GOLD
> {
> number_of_objects 3
> number_of_groups 2
> group_placement_radius 2
> set_tight_grouping
> set_gaia_object_only
> min_distance_to_players 45
> set_scaling_to_map_size
> temp_min_distance_group_placement 20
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
> min_distance_to_players 45
> set_scaling_to_map_size
> temp_min_distance_group_placement 30
> min_distance_group_placement 12
> }
>
> create_object WOLF
> {
> number_of_objects 2
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 32
> max_distance_to_players 45
> temp_min_distance_group_placement 12
> }
>
> create_object WOLF
> {
> number_of_groups 2
> number_of_objects 1
> set_loose_grouping
> set_scaling_to_map_size
> set_gaia_object_only
> temp_min_distance_group_placement 20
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
> create_object SHORE_FISH
> {
> number_of_objects 15
> set_scaling_to_map_size
> set_gaia_object_only
> temp_min_distance_group_placement 5
> min_distance_group_placement 3
> }
>
>
> create_elevation 7
> {
> if DESERT_MAP
> base_terrain DIRT
> else
> base_terrain GRASS3
> endif
> number_of_clumps 20
> number_of_tiles 5500
> set_scale_by_groups
> set_scale_by_size
> }
>
> <CLIFF_GENERATION>
> min_number_of_cliffs 4
> max_number_of_cliffs 10
> min_length_of_cliff 3
> max_length_of_cliff 7
> ```

**Vitruvius:** The heading `<ELEVATION_GENERATION>` is missing before `create_elevation 7`. Each command belongs to its section, and without the heading this one stands in the section above.

The piece mended:

```rms
<ELEVATION_GENERATION>

create_elevation 7
{
if DESERT_MAP
base_terrain DIRT
else
base_terrain GRASS3
endif
number_of_clumps 20
number_of_tiles 5500
set_scale_by_groups
set_scale_by_size
}
```

The rest is in order.

---

### 747

> **They ask:** Give me a full list of what is broken, and the cure for each.
>
> ```rms
> <TERRAIN_GENERATION>
> if AMAZTUN_FFA
>
> #define AMAZTUN_RANDFOREST
>
>
> if AMAZTUN_RANDFOREST
>
>    create_terrain LAYER_F
> {
>    base_terrain LAYER_E
>   land_percent                   100
>   number_of_clumps               1000
> }
>
>    create_terrain LAYER_F
> {
>    base_terrain LAYER_E
>   land_percent                   100
>   number_of_clumps               1000
> }
>
>    create_terrain LAYER_F
> {
>    base_terrain LAYER_E
>   land_percent                   100
>   number_of_clumps               1000
> }
>
>    create_terrain LAYER_F
> {
>    base_terrain LAYER_E
>   land_percent                   100
>   number_of_clumps
> }
>
>    create_terrain WOODIES_B
> {
>   terrain_to_place_on GRASS
>    base_terrain LAYER_F
>   land_percent     3
>   number_of_clumps               6
>   set_avoid_player_start_areas  12
>   set_scale_by_groups
> }
>
> endif
>
>    create_terrain LAYER_C
> {
>    base_terrain LAYER_F
>   land_percent                   100
>   number_of_clumps               1000
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `if AMAZTUN_FFA` is opened and never closed: `endif` is missing. Without it the condition goes on, and where it is false the game skips far more than you meant.

```rms
if AMAZTUN_FFA

#define AMAZTUN_RANDFOREST

endif
```

**2.** `number_of_clumps` stands there without its number. It needs one. Which you had, I cannot see; I wrote 1000, so change it if you meant another.

```rms
create_terrain LAYER_F
{
   base_terrain LAYER_E
  land_percent                   100
  number_of_clumps               1000
}
```

**3.** `terrain_to_place_on GRASS` has no meaning inside `create_terrain`. It belongs in `create_object`. Here the game passes over it, so I took it out.

```rms
create_terrain WOODIES_B
{
   base_terrain LAYER_F
  land_percent     3
  number_of_clumps               6
  set_avoid_player_start_areas  12
  set_scale_by_groups
}
```

The rest of the piece is sound. The game has the last word.

---

### 748

> **They ask:** Do any of my settings contradict each other?
>
> > *[Map of 3,190 characters, whole in the lesson itself.]*

**Vitruvius:** `set_tight_grouping` and `set_loose_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_tight_grouping`, which stands first; if you want the other, change the word.

The piece mended:

```rms
create_object STONE
{
  number_of_objects          5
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

Nothing else here troubles me. Try it in the game.

---

### 749

> **They ask:** Just show me the faulty line and its cure.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain LAYER_B
> {
> base_terrain ROAD
> land_percent 100
> number_of_clumps 1000
> }
>
> create_terrain LAYER_B
> {
> base_terrain ROAD
> land_percent 100
> number_of_clumps 1000
> }
>
> create_terrain LAYER_B
> {
> base_terrain DLC_JUNGLEGRASS
> land_percent 100
> number_of_clumps 1000
> }
>
> create_terrain LAYER_B
> {
> base_terrain DLC_JUNGLEGRASS
> land_percent 100
> number_of_clumps 1000
> }
>
> create_terrain LAYER_B
> {
> base_terrain DLC_JUNGLEGRASS
> land_percent 1000
> number_of_clumps 1000
> }
>
> create_terrain LAYER_B
> {
> base_terrain DLC_JUNGLEGRASS
> land_percent 100
> number_of_clumps 1000
> }
>
> create_terrain LAYER_B
> {
> base_terrain DLC_DIRT4
> land_percent 100
> number_of_clumps 1000
> }
>
> create_terrain LAYER_B
> {
> base_terrain DLC_DIRT4
> land_percent 100
> number_of_clumps 1000
> }
>
> create_terrain LAYER_B
> {
> base_terrain DLC_DIRT4
> land_percent 100
> number_of_clumps 1000
> }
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

### 750

> **They ask:** Since I changed the lots, other things come and go too.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object WOLF
> {
>   number_of_groups          3
>   set_loose_grouping
>   start_random
>   percent_chance 75
>   number_of_objects 1
>   percent_chance 25
>   number_of_objects 2
>   set_scaling_to_map_size
>   set_gaia_object_only
>   min_distance_group_placement 10
>   min_distance_to_players    40
>   max_distance_to_players    120
> }
>
> <ELEVATION_GENERATION>
> create_elevation        3
> {
>   base_terrain       LEAVES
>   number_of_clumps     10
>   number_of_tiles     600
>   set_scale_by_groups
> }
> ```

**Vitruvius:** `start_random` is opened and never closed: `end_random` is missing. Without it the lots do not end where you meant.

Here it is as it should be:

```rms
create_object WOLF
{
  number_of_groups          3
  set_loose_grouping
  start_random
  percent_chance 75
  number_of_objects 1
  percent_chance 25
  number_of_objects 2
  end_random
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 10
  min_distance_to_players    40
  max_distance_to_players    120
}
```

The rest is in order.

---

### 751

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> /* ****************************************************** */
>
> <LAND_GENERATION>
> base_terrain WATER
>
> create_player_lands
> {
>      terrain_type DIRT
>      land_percent 100
>   number_of_tiles 900
>      base_size 14
>      border_fuzziness 20
>      clumping_factor 20
> set_zone_by_team
>      other_zone_avoidance_distance 35
> }
>
> /* **************************************** */
> <TERRAIN_GENERATION>
>
> #const FARMIA = 27
>
> /* FOREST*/
>
> create_terrain JUNGLE
> {
>      base_terrain DIRT
>      spacing_to_other_terrain_types 4
>      land_percent 20
>      number_of_clumps 35
>      set_avoid_player_start_areas
>      set_scale_by_groups
> }
>
> create_terrain FARMIA
> {
>      base_terrain WATER
>      spacing_to_other_terrain_types 3
>      land_percent 100
> }
> }
>
> create_terrain FARMIA
> {
>      base_terrain WATER
>      spacing_to_other_terrain_types 3
>      land_percent 100
> }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** `land_percent` and `number_of_tiles` exclude each other, and `create_player_lands` has both. Keep one. I kept the percentage, for that grows with the size of the map.

```rms
create_player_lands
{
     terrain_type DIRT
     land_percent 100
     base_size 14
     border_fuzziness 20
     clumping_factor 20
set_zone_by_team
     other_zone_avoidance_distance 35
}
```

**2.** `#const` takes no `=`. Only spaces stand between the name and its number.

```rms
#const FARMIA 27
```

**3.** Before `*/` a space is missing. The mark must stand alone, or the remark never ends.

```rms
/* FOREST */
```

**4.** There is one `}` too many: the block of `create_terrain FARMIA` is already closed when it comes.

```rms
create_terrain FARMIA
{
     base_terrain WATER
     spacing_to_other_terrain_types 3
     land_percent 100
}
```

Nothing else here troubles me. Try it in the game.

---

### 752

> **They ask:** Please find the mistake.
>
> > *[Map of 4,697 characters, whole in the lesson itself.]*

**Vitruvius:** The `#` is missing. Without it `const` is no word of this language, and the name gets no number.

Put this in its place:

```rms
#const LURABLE_A 1139
```

The rest of the piece is sound. The game has the last word.

---

### 753

> **They ask:** My map behaves oddly. Is it this part?
>
> ```rms
> <LAND_GENERATION>
> create_land
> {
>   terrain_type GRASS2
>   land_percent 1
>   base_size 1
>   left_border 0
>   right_border 84
>   top_border 0
>   bottom_border 0
>   border_fuzziness 15
>   clumping_factor 15
>   other_zone_avoidance_distance 9
>   land_id 330
> }
>
> create_land
> {
>   terrain_type GRASS2
>   land_percent 1
>   base_size 1
>   left_border 0
>   right_border 84
>   top_border 0
>   bottom_border 0
>   border_fuzziness 15
>   clumping_factor 15
>   other_zone_avoidance_distance 9
>   land_id 331
> }
>
> create_land
> {
>   terrain_type GRASS2
>   land_percent 1
>   base_size 1
>   left_border 0
>   right_border 84
>   top_border 0
>   bottom_border 0
>   border_fuzziness 15
>   clumping_factor 15
>   other_zone_avoidance_distance 9
>   land_id 331
> }
>
> create_land
> {
>   terrain_type GRASS2
>   land_percent 1
>   base_size 1
>   left_border 84
>   right_border 0
>   top_border 0
>   bottom_border 0
>   border_fuzziness 15
>   clumping_factor 15
>   other_zone_avoidance_distance 9
>   land_id 330
> }
>
> create_land
> {
>   terrain_type GRASS2
>   land_percent 1
>   base_size 1
>   left_border 84
>   right_border 0
>   top_border 0
>   bottom_border 0
>   border_fuzziness 15
>   clumping_factor 15
>   other_zone_avoidance_distance 9
>   land_id 330
> }
>
> create_land
> {
>   terrain_type GRASS2
>   land_percent 1
>   base_size 1
>   left_border 84
>   right_border 0
>   top_border 0
>   bottom_border 0
>   border_fuzziness 15
>   clumping_factor 15
>   other_zone_avoidance_distance 9
>   land_id 331
> }
>
> create_land
> {
>   terrain_type GRASS2
>   land_percent 1
>   base_size 1
>   left_border 84
>   right_border 0
>   top_border 0
>   bottom_border 0
>   border_fuzziness 15
>   clumping_factor 15
>   other_zone_avoidance_distance 9
>   land_id 331
> }
>
> <TERRAIN_GENERATION>
> create_terrain FOREST
> {
>   base_terrain GRASS
>   spacing_to_other_terrain_types 5
>   land_percent 7
>   number_of_clumps 9
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> ```

**Vitruvius:** I find no fault in it: every one of the 8 blocks is closed, and every command is spelled rightly and stands where it belongs. Leave it as it is. If something looks odd in the game, tell me what you see and show me the rest.

---

### 754

> **They ask:** My editor marks a bracket in red, but I do not see why.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain BEACH_TERRAIN
>   {
>     base_terrain WATER_A
>     land_percent 1
>     number_of_clumps 32
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain WATER_A
>   {
>     base_terrain PLACEHOLDER_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN
>   {
>     base_terrain WATER_A
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 2
>   }
>
>   create_terrain BEACH_TERRAIN
>   {
>     base_terrain WATER_A
>     land_percent 2
>     number_of_clumps 32
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain WATER_A
>   {
>     base_terrain PLACEHOLDER_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
> }
>
>   create_terrain PLACEHOLDER_TERRAIN
>   {
>     base_terrain WATER_A
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 4
>   }
>
>   create_terrain BEACH_TERRAIN
>   {
>     base_terrain WATER_A
>     land_percent 2
>     number_of_clumps 32
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain WATER_A
>   {
>     base_terrain PLACEHOLDER_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain BEACH_DARK
>   {
>     base_terrain BEACH_TERRAIN
>     land_percent 4
>     number_of_clumps 32
>     set_scale_by_groups
>     terrain_mask 2
>   }
>
>   create_terrain BEACH_DARK
>   {
>     base_terrain BEACH_TERRAIN
>     land_percent 2
>     number_of_clumps 32
>     set_scale_by_groups
>     terrain_mask 2
>   }
>
>   create_terrain WATER_B
>   {
>     base_terrain WATER_A
>     land_percent 100
>     number_of_clumps 512
>     spacing_to_other_terrain_types 4
>   }
>
>   create_terrain WATER_C
>   {
>     base_terrain WATER_B
>     land_percent 100
>     number_of_clumps 512
>     spacing_to_other_terrain_types 4
>   }
>
>   create_terrain WATER_A
>   {
>     base_terrain WATER_B
>     land_percent 4
>     number_of_clumps 32
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain WATER_A
>   {
>     base_terrain WATER_B
>     land_percent 4
>     number_of_clumps 32
>     set_scale_by_groups
>     terrain_mask 2
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN
>   {
>     base_terrain WATER_C
>     land_percent 100
>     number_of_clumps 512
>     spacing_to_other_terrain_types 4
>   }
>
>   create_terrain WATER_A
>   {
>     base_terrain WATER_C
>     land_percent 4
>     number_of_clumps 32
>     set_scale_by_groups
>     terrain_mask 1
>   }
> ```

**Vitruvius:** There is one `}` too many: the block of `create_terrain WATER_A` is already closed when it comes.

So it should stand:

```rms
create_terrain WATER_A
{
  base_terrain PLACEHOLDER_TERRAIN
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
}
```

The rest of the piece is sound. The game has the last word. I take for granted that `BEACH_TERRAIN`, `WATER_A`, `BEACH_DARK`, `WATER_B`, `WATER_C` are defined in a part you did not send.

---

### 755

> **They ask:** Just show me the faulty line and its cure.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object DORADO
> {
>   number_of_objects                   rnd(3, 6)
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones         4
> }
>
> create_object SNAPPER
> {
>   number_of_objects                   3
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones         4
> }
>
> create_object SHORE_FISH
> {
>   number_of_objects                   5
>   set_scaling_to_map_size
>   min_distance_group_placement         5
>   set_gaia_object_only
> }
>
> /* ****************************************************** */
>
> <ELEVATION_GENERATION>
>
> create_elevation        7
> {
> if DESERT_MAP
>   base_terrain                DIRT
> elseif FROZEN_MAP
>   base_terrain                SNOW
> else
>   base_terrain                GRASS
> endif
>   number_of_clumps     14
>   number_of_tiles     2000
>   set_scale_by_groups
>   set_scale_by_size
> }
> ```

**Vitruvius:** Wrong:

```rms
number_of_objects rnd(3, 6)
```

Right:

```rms
number_of_objects rnd(3,6)
```

The game splits the script at every space, so `rnd(3, 6)` falls in two. Write it in one piece: `rnd(3,6)`.

---

### 756

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> <TERRAIN_GENERATION>
> /*SECONDARY FOREST */
>
> if GRASS_TILE
>    create_terrain FOREST
> elseif TROPICAL_TILE
>    create_terrain JUNGLE
> elseif SNOW_TILE
>    create_terrain SNOW_FOREST
> elseif DESERT_TILE
>    create_terrain PALM_DESERT
> endif
> {
>   if GRASS_TILE
>      base_terrain                GRASS
>   elseif TROPICAL_TILE
>      base_terrain                GRASS3
>   elseif SNOW_TILE
>      base_terrain                SNOW
>   else if DESERT_TILE
>      base_terrain                DIRT
>   endif
>
>   spacing_to_other_terrain_types 3
>
> if STANDARD_FOREST
>    land_percent                   4
> elseif HIGH_FOREST
>    land_percent                   5
> elseif EXTRA_HIGH_FOREST
>    land_percent                   6
> elseif LOW_FOREST
>    land_percent                   3
> elseif EXTRA_LOW_FOREST
>    land_percent                   2
> endif
>
> if LOW_FOREST_CLUMPS
>    number_of_clumps               3
> elseif NORMAL_FOREST_CLUMPS
>    number_of_clumps               5
> elseif HIGH_FOREST_CLUMPS
>    number_of_clumps               7
> endif
>
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** Between `/*` and the first word a space is missing. Without it this is no remark to the game.

```rms
/* SECONDARY FOREST */
```

**2.** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

```rms
create_terrain PALM_DESERT
endif
{
  if GRASS_TILE
     base_terrain                GRASS
  elseif TROPICAL_TILE
     base_terrain                GRASS3
  elseif SNOW_TILE
     base_terrain                SNOW
  elseif DESERT_TILE
     base_terrain                DIRT
  endif

  spacing_to_other_terrain_types 3

if STANDARD_FOREST
   land_percent                   4
elseif HIGH_FOREST
   land_percent                   5
elseif EXTRA_HIGH_FOREST
   land_percent                   6
elseif LOW_FOREST
   land_percent                   3
elseif EXTRA_LOW_FOREST
   land_percent                   2
endif

if LOW_FOREST_CLUMPS
   number_of_clumps               3
elseif NORMAL_FOREST_CLUMPS
   number_of_clumps               5
elseif HIGH_FOREST_CLUMPS
   number_of_clumps               7
endif

  set_avoid_player_start_areas
  set_scale_by_groups
}
```

Nothing else here troubles me. Try it in the game.

---

### 757

> **They ask:** Since I changed the lots, other things come and go too.
>
> > *[Map of 4,615 characters, whole in the lesson itself.]*

**Vitruvius:** `start_random` is opened and never closed: `end_random` is missing. Without it the lots do not end where you meant.

Mended:

```rms
create_object DLC_ZEBRA
{
  number_of_objects          5
  number_of_groups        1
  group_placement_radius     3
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
start_random
percent_chance 50
   min_distance_to_players    14
   max_distance_to_players    17
percent_chance 50
   min_distance_to_players    17
   max_distance_to_players    21
end_random

  avoid_forest_zone 1

      if EMPIRE_WARS
avoid_actor_area 12
avoid_actor_area 14
      else
     endif
}
```

I found nothing else wrong in what you sent.

---

### 758

> **They ask:** Can you mend this?
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain LOCH_TERRAIN
>   {
>     base_terrain SPAWN_TERRAIN
>     number_of_tiles (256 * PLAYER_COUNT)
>     number_of_clumps (128 * PLAYER_COUNT)
>     spacing_to_specific_terrain PLACEHOLDER_TERRAIN_A 4
>     terrain_mask 1
>   }
>
>   create_terrain LOCH_TERRAIN
>   {
>     base_terrain SPAWN_TERRAIN
>     number_of_tiles (128 * PLAYER_COUNT)
>     number_of_clumps (64 * PLAYER_COUNT)
>     spacing_to_specific_terrain PLACEHOLDER_TERRAIN_A 2
>     terrain_mask 1
>   }
>
>   create_terrain LOCH_TERRAIN
>   {
>   number_of_objects 5
>     base_terrain SPAWN_TERRAIN
>     number_of_tiles (128 * PLAYER_COUNT)
>     number_of_clumps (64 * PLAYER_COUNT)
>     terrain_mask 1
>   }
>
>   create_terrain LOCH_TERRAIN
>   {
>     base_terrain SPAWN_TERRAIN
>     number_of_tiles (64 * PLAYER_COUNT)
>     number_of_clumps (32 * PLAYER_COUNT)
>     terrain_mask 1
>   }
>
>   create_terrain SPAWN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain SPAWN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain SPAWN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain SPAWN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain SPAWN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain SPAWN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain SPAWN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
> ```

**Vitruvius:** `number_of_objects 5` has no meaning inside `create_terrain`. It belongs in `create_object`. Here the game passes over it, so I took it out.

Here it is as it should be:

```rms
create_terrain LOCH_TERRAIN
{
  base_terrain SPAWN_TERRAIN
  number_of_tiles (128 * PLAYER_COUNT)
  number_of_clumps (64 * PLAYER_COUNT)
  terrain_mask 1
}
```

I have read it, not played it: generate it once and look. I take for granted that `LOCH_TERRAIN`, `SPAWN_TERRAIN` are defined in a part you did not send.

---

### 759

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <LAND_GENERATION>
> create_player_lands {
>   land_id 6
>   terrain_type DIRT2
>   land_percent 22
>   base_size 9
>   border_fuzziness 75
>   other_zone_avoidance_distance 14
>   clumping_factor 15
>   left_border 2
>   right_border 2
>   top_border 2
>   bottom_border 2
>  }
>
> // additional oases; scaled to map size
> create_land {
>   terrain_type DIRT3
>   land_percent 3
>   number_of_tiles 200
>   base_size 9
>   border_fuzziness 20
>   other_zone_avoidance_distance 10
>   clumping_factor 12
>   zone 2
> }
>
> if SMALL_MAP  #define OASIS_3
> elseif MEDIUM_MAP  #define OASIS_3  #define OASIS_4
> elseif LARGE_MAP  #define OASIS_3  #define OASIS_4  #define OASIS_5
> elseif HUGE_MAP  #define OASIS_3  #define OASIS_4  #define OASIS_5  #define OASIS_6
> else if GIGANTIC_MAP  #define OASIS_3  #define OASIS_4 #define OASIS_5  #define OASIS_6  #define OASIS_7
> elseif LUDIKRIS_MAP  #define OASIS_3  #define OASIS_4  #define OASIS_5  #define OASIS_6  #define OASIS_7  #define OASIS_8
> endif
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** `land_id` inside `create_player_lands` is the cause. A land with an id no longer counts as the land of a player, so what is placed with `set_place_for_every_player` is not placed, the Town Centers too. Give ids only to lands made with `create_land`.

```rms
create_player_lands {
  terrain_type DIRT2
  land_percent 22
  base_size 9
  border_fuzziness 75
  other_zone_avoidance_distance 14
  clumping_factor 15
  left_border 2
  right_border 2
  top_border 2
  bottom_border 2
 }
```

**2.** `//` begins no remark in a map script, though it does in many languages. The game reads these words as commands. Remarks stand between `/*` and `*/`.

```rms
/* additional oases; scaled to map size */
```

**3.** You give the size of `create_land` twice, once in percent and once in tiles. Only one of them may stand there.

```rms
create_land {
  terrain_type DIRT3
  land_percent 3
  base_size 9
  border_fuzziness 20
  other_zone_avoidance_distance 10
  clumping_factor 12
  zone 2
}
```

**4.** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

```rms
if SMALL_MAP  #define OASIS_3
elseif MEDIUM_MAP  #define OASIS_3  #define OASIS_4
elseif LARGE_MAP  #define OASIS_3  #define OASIS_4  #define OASIS_5
elseif HUGE_MAP  #define OASIS_3  #define OASIS_4  #define OASIS_5  #define OASIS_6
elseif GIGANTIC_MAP  #define OASIS_3  #define OASIS_4 #define OASIS_5  #define OASIS_6  #define OASIS_7
elseif LUDIKRIS_MAP  #define OASIS_3  #define OASIS_4  #define OASIS_5  #define OASIS_6  #define OASIS_7  #define OASIS_8
endif
```

Nothing else here troubles me. Try it in the game.

---

### 760

> **They ask:** Is my random number written correctly?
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

**Vitruvius:** The game splits the script at every space, so `rnd(1023, 1026)` falls in two. Write it in one piece: `rnd(1023,1026)`.

So it should stand:

```rms
create_object TREE_REEDS
{
  number_of_objects rnd(1023,1026)
  min_distance_to_players 16
  temp_min_distance_group_placement 16
  terrain_to_place_on BEACH_TERRAIN

  max_distance_to_other_zones 4
  avoid_forest_zone 2
  avoid_cliff_zone 2
  min_distance_to_map_edge 1

  actor_area 421
  actor_area_radius 2

  avoid_actor_area 420 /* Reeds */
}
```

The rest of the piece is sound. The game has the last word. I take for granted that `TREE_REEDS`, `BEACH_TERRAIN` are defined in a part you did not send.

---

### 761

> **They ask:** My DLC_DEADTREE never appears, and the block looks right to me.
>
> > *[Map of 3,292 characters, whole in the lesson itself.]*

**Vitruvius:** `DLC_DEADTREE` must lie at least 8 tiles from the players and at most 6. No tile does both, so none is placed. The two numbers have changed places.

Put this in its place:

```rms
create_object DLC_DEADTREE
{
  number_of_objects             3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players       6
  max_distance_to_players       8
  min_distance_group_placement  2
  avoid_actor_area 14
}
```

I have read it, not played it: generate it once and look. I take for granted that `CRATER_LAYER_C` is defined in a part you did not send.

---

### 762

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <PLAYER_SETUP>
> random_placement #define GIGA_PACK2 #define DEVASTATION_AP
>
> /* ****************************************************** */
>
> <LAND_GENERATION>
> base_terrain LEAVES
> create_player_lands
> {
>  terrain_type LEAVES
>  land_percent 100
>  base_size 14
>  clumpingg_factor 10
>  border_fuzziness 15
> }
> /* ******************************************************
> <TERRAIN_GENERATION>
> create_terrain PINE_FOREST
> {
> start_random
> percent_chance 40
>     land_percent 1
> percent_chance 50
>   land_percent 2
> end_random
>
>   base_terrain LEAVES
>     number_of_clumps 100
>     set_avoid_player_start_areas
>     set_scale_by_groups
> }
> /* BIG FOREST */
> create_terrain PINE_FOREST
> {
>     land_percent 13
>   base_terrain LEAVES
>     number_of_clumps 9
>     clumping_factor 25
>     spacing_to_other_terrain_types 3
>     set_avoid_player_start_areas
>     set_scale_by_groups
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** In `create_player_lands` the word `clumpingg_factor` is misspelt. It should be `clumping_factor`. There is no error message for this, so the line simply does nothing.

```rms
create_player_lands
{
 terrain_type LEAVES
 land_percent 100
 base_size 14
 clumping_factor 10
 border_fuzziness 15
}
```

**2.** The `*/` at the end of this remark is missing, and the remark swallows what comes after it. A later `*/` does not save you, for remarks may stand inside one another, and each needs its own end.

```rms
/* ****************************************************** */
```

**3.** The chances add up to only 90. In the rest of the games none of them is drawn. Together they should make 100, so I raised the first of them.

```rms
create_terrain PINE_FOREST
{
start_random
percent_chance 50
    land_percent 1
percent_chance 50
  land_percent 2
end_random

  base_terrain LEAVES
    number_of_clumps 100
    set_avoid_player_start_areas
    set_scale_by_groups
}
```

I found nothing else wrong in what you sent.

---

### 763

> **They ask:** One setting is ignored.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object GOLD {
>   number_of_objects 5
>   number_of_groups 1
>   set_gaia_object_only
>   set_place_for_every_player
>   set_tight grouping
>   terrain_to_place_on GRASS2
>   min_distance_to_players 9
>   max_distance_to_players 15
>   max_distance_to_other_zones 8
>   min_distance_group_placement 7
> }
>
> create_object STONE {
>   number_of_objects 5
>   number_of_groups 1
>   set_gaia_object_only
>   set_place_for_every_player
>   set_tight_grouping
>   terrain_to_place_on GRASS2
>   min_distance_to_players 9
>   max_distance_to_players 18
>   max_distance_to_other_zones 6
>   min_distance_group_placement 7
> }
>
> create_object PALMTREE {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 4
>   max_distance_to_players 5
>   min_distance_group_placement 2
> }
>
> create_object PALMTREE {
>   number_of_objects 3
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 8
>   min_distance_group_placement 2
> }
>
> create_object DEER {
>   number_of_objects 4
>   number_of_groups 1
>   set_gaia_object_only
>   set_place_for_every_player
>   set_tight_grouping
>   min_distance_to_players 18
>   max_distance_to_players 25
> }
>
> create_object RELIC
> {
>   number_of_objects 5
>   min_distance_to_players 25
>   set_gaia_object_only
>   temp_min_distance_group_placement 25
> }
> ```

**Vitruvius:** `set_tight grouping` must be one word: `set_tight_grouping`. Cut in two, it is no command, and the setting is lost.

So it should stand:

```rms
create_object GOLD {
  number_of_objects 5
  number_of_groups 1
  set_gaia_object_only
  set_place_for_every_player
  set_tight_grouping
  terrain_to_place_on GRASS2
  min_distance_to_players 9
  max_distance_to_players 15
  max_distance_to_other_zones 8
  min_distance_group_placement 7
}
```

Everything else may stay as it is. Generate the map and see.

---

### 764

> **They ask:** I think there is a mistake in this part. Where?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object BOAR
> {
>   number_of_objects          2
>   group_placement_radius     3
>   set_loose_grouping
>   set_gaia_object_only
>   min_distance_to_players    25
> place_on_specific_land_id     21
> }
>
> create_object SHEEP
> {
>    number_of_objects 4
>    set_gaia_object_only
>    set_scaling_to_player_number
>    min_distance_to_players    25
> place_on_specific_land_id     21
> }
>
> create_object GOLD
> {
>   number_of_groups           1
>   number_of_objects          6
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   set_scaling_to_player_number
>   min_distance_group_placement  10
>   min_distance_to_players    25
> place_on_specific_land_id     21
> }
> ```

**Vitruvius:** This piece is sound: every one of the 3 blocks is closed, and every command is spelled rightly and stands where it belongs. So I change nothing. I will not invent a fault to please you.

---

### 765

> **They ask:** I deleted a number by mistake, I think. Where?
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
> number_of_clumps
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
> number_of_objects 16
> set_scaling_to_map_size
> set_gaia_object_only
> temp_min_distance_group_placement 6
> min_distance_group_placement 2
> terrain_to_place_on MED_WATER
> }
> ```

**Vitruvius:** The value after `number_of_clumps` is missing. A word that waits for a number may not stand alone. The number itself is lost, so 15 is my choice and not my knowledge.

Here it is as it should be:

```rms
create_terrain FOREST
{
base_terrain GRASS
spacing_to_other_terrain_types 3
land_percent 7
number_of_clumps 15
set_avoid_player_start_areas
set_scale_by_groups
clumping_factor 100
}
```

The rest of the piece is sound. The game has the last word.

---

### 766

> **They ask:** check this please
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain WATER_A
>   {
>     base_terrain WATER_C
>     number_of_tiles 48
>     number_of_clumps 6
>     set_scale_by_size
>     set_scale_by_groups
>     terrain_mask 2
>
>   create_terrain WATER_C
>   {
>     base_terrain PLACEHOLDER_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>   }
>
>   create_terrain WATER_A
>   {
>     base_terrain WATER_C
>     number_of_tiles 48
>     number_of_clumps 6
>     set_scale_by_size
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain WATER_B
>   {
>     base_terrain WATER_C
>     number_of_tiles 48
>     number_of_clumps 6
>     set_scale_by_size
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain TERRAIN_SHALLOWS
>   {
>     base_terrain WATER_A
>     number_of_tiles 24
>     number_of_clumps 4
>     set_scale_by_size
>     set_scale_by_groups
>     terrain_mask 1
>   }
> ```

**Vitruvius:** The block of `create_terrain WATER_A` is opened and never closed: its `}` is missing. What follows is then read as if it still belonged to that block.

Mended:

```rms
create_terrain WATER_A
{
  base_terrain WATER_C
  number_of_tiles 48
  number_of_clumps 6
  set_scale_by_size
  set_scale_by_groups
  terrain_mask 2
}
```

The rest is in order. I take for granted that `WATER_A`, `WATER_C`, `WATER_B`, `TERRAIN_SHALLOWS` are defined in a part you did not send.

---

[Next page](wounds_v1_27.md)
