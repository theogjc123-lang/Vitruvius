# Bug and cure: real maps, broken and mended, page 29 of 35

### 825

> **They ask:** Since I changed the lots, other things come and go too.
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
>   spacing_to_other_terrain_types 3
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
> start_random
> percent_chance 50
> #const HUNTABLE 1019
> percent_chance 50
> #const HUNTABLE 1026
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

**Vitruvius:** `start_random` is opened and never closed: `end_random` is missing. Without it the lots do not end where you meant.

Mended:

```rms
start_random
percent_chance 50
#const HUNTABLE 1019
percent_chance 50
#const HUNTABLE 1026
end_random
```

The rest of the piece is sound. The game has the last word. I take for granted that `DIRT4`, `SAVANNAH` are defined in a part you did not send.

---

### 826

> **They ask:** There must be one sign too many somewhere.
>
> > *[Map of 3,393 characters, whole in the lesson itself.]*

**Vitruvius:** After `create_elevation 7` stands a second `}` that closes nothing. Take it out.

So it should stand:

```rms
create_elevation 7 { base_terrain GRASS number_of_clumps 1 number_of_tiles 230400 }
```

Nothing else here troubles me. Try it in the game. I take for granted that `BEACH_BUILDABLE`, `GRAVEL` are defined in a part you did not send.

---

### 827

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DLC_ROCK
> {
>   base_terrain                   DESERT
>   land_percent      100
>   number_of_clumps               1000
>   spacing_to_other_terrain_types 2
> }
>
> create_terrain DLC_ROCK
> {
>   base_terrain                   DESERT
>   land_percent      100
>   number_of_clumps               1000
>   spacing_to_other_terrain_types 2
> }
>
> create_terrain DLC_ROCK
> {
>   base_terrain                   DESERT
>   land_percent      100
>   number_of_clumps               1000
>   spacing_to_other_terrain_types 2
> }
>
> create_terrain DLC_SAVANNAH
> {
>   base_terrain                   DESERT
>   land_percent      100
>   number_of_clumps               1000
>   Terrain_mask 1
> }
>
> create_terrain DLC_SAVANNAH
> {
>   base_terrain                   DESERT
>   land_percent      100
>   number_of_clumps               1000
>   terrain_mask 1
>
> create_terrain DLC_SAVANNAH
> {
>   base_terrain                   DESERT
>   land_percent      100
>   number_of_clumps               1000
>   terrain_mask 1
> }
>
> create_terrain DLC_SAVANNAH
> {
>   base_terrain                   DESERT
>   land_percent      100
>   number_of_clumps               1000
>   terrain_mask 1
> }
>
> create_terrain DESERT
> {
>   base_terrain                   DLC_ROCK
>   land_percent      100
>   number_of_clumps               1000
> }
>
> create_terrain DESERT
> {
>   base_terrain                   DLC_ROCK
>   land_percent      100
>   number_of_clumps               1000
> }
>
> create_terrain DESERT
> {
>   base_terrain                   DLC_ROCK
>   land_percent      100
>   number_of_clumps               1000
> }
>
> create_terrain DESERT
> {
>   base_terrain                   DLC_ROCK
>   land_percent      100
>   number_of_clumps               1000
> }
>
> create_terrain DLC_DIRT4
> {
>   base_terrain                   DLC_SAVANNAH
>   land_percent      14
>   number_of_clumps               48
>   set_scale_by_groups
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** Commands are written in small letters only. `Terrain_mask` is not the same word as `terrain_mask`, so the game does not know it.

```rms
create_terrain DLC_SAVANNAH
{
  base_terrain                   DESERT
  land_percent      100
  number_of_clumps               1000
  terrain_mask 1
}
```

**2.** The block of `create_terrain DLC_SAVANNAH` is opened and never closed: its `}` is missing. What follows is then read as if it still belonged to that block.

```rms
create_terrain DLC_SAVANNAH
{
  base_terrain                   DESERT
  land_percent      100
  number_of_clumps               1000
  terrain_mask 1
}
```

Nothing else here troubles me. Try it in the game.

---

### 828

> **They ask:** This is out of a real map, and I spoiled it. Find out how.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain NORTHERN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_B land_percent 100 number_of_clumps 512 set_scale_by_groups }
>
>   create_terrain PLACEHOLDER_TERRAIN_B
>   {
>     base_terrain SPAWN_TERRAIN
>     land_percent 100
>   number_of_tiles 900
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 6
>   }
>
>   create_terrain THAMES_BANK
>   {
>     base_terrain SPAWN_TERRAIN
>     number_of_tiles (128 * MAPSCALE_SIDE)
>     number_of_clumps (64 * MAPSCALE_SIDE)
>     spacing_to_specific_terrain PLACEHOLDER_TERRAIN_B 5
>     terrain_mask 1
>   }
>
>   create_terrain THAMES_BANK
>   {
>     base_terrain SPAWN_TERRAIN
>     number_of_tiles (64 * MAPSCALE_SIDE)
>     number_of_clumps (32 * MAPSCALE_SIDE)
>     spacing_to_specific_terrain PLACEHOLDER_TERRAIN_B 2
>     terrain_mask 1
>   }
> ```

**Vitruvius:** `land_percent` and `number_of_tiles` exclude each other, and `create_terrain PLACEHOLDER_TERRAIN_B` has both. Keep one. I kept the percentage, for that grows with the size of the map.

Mended:

```rms
create_terrain PLACEHOLDER_TERRAIN_B
{
  base_terrain SPAWN_TERRAIN
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
  spacing_to_other_terrain_types 6
}
```

I found nothing else wrong in what you sent. I take for granted that `NORTHERN_TERRAIN`, `SPAWN_TERRAIN`, `THAMES_BANK` are defined in a part you did not send.

---

### 829

> **They ask:** Short answer: which line, and what should it be?
>
> ```rms
> <PLAYER_SETUP>
>   random_placement
>   ai_info_map_type ARABIA 0 0
>
>   if CONFINED_SETUP
>     #const CONFINED_INCREASE 1.2
>   else
>     #const CONFINED_INCREASE = 1
>   endif
>
> <LAND_GENERATION>
>   base_terrain BASE_TERRAIN
>
>   if MAPSIZE_ABOVE_NORMAL
>     #const GRAVEYARD_CONSTRAINT 28
>   elseif MAPSIZE_ABOVE_MEDIUM
>     #const GRAVEYARD_CONSTRAINT 25
>   else
>     #const GRAVEYARD_CONSTRAINT 15
>   endif
>
>   #const GRAVEYARD_AVOIDANCE 7
>   #const GRAVEYARD_FUZZINESS 1
>   #const GRAVEYARD_SPACING 32
>
>   create_land
>   {
>     terrain_type GRAVEYARD_TERRAIN
>     number_of_tiles (MAPSCALE_AREA * 254)
>     base_size 4
>     clumping_factor 15
>     top_border GRAVEYARD_CONSTRAINT
>     left_border GRAVEYARD_CONSTRAINT
>     right_border GRAVEYARD_CONSTRAINT
>     bottom_border GRAVEYARD_CONSTRAINT
>     generate_mode 1
>     border_fuzziness GRAVEYARD_FUZZINESS
>     min_placement_distance GRAVEYARD_SPACING
>     other_zone_avoidance_distance GRAVEYARD_AVOIDANCE
>     zone 50
>     land_position 50 50
>     land_id 500
>   }
>
>   create_land
>   {
>     terrain_type GRAVEYARD_TERRAIN
>     number_of_tiles (MAPSCALE_AREA * 254)
>     base_size 4
>     clumping_factor 15
>     top_border GRAVEYARD_CONSTRAINT
>     left_border GRAVEYARD_CONSTRAINT
>     right_border GRAVEYARD_CONSTRAINT
>     bottom_border GRAVEYARD_CONSTRAINT
>     generate_mode 1
>     border_fuzziness GRAVEYARD_FUZZINESS
>     min_placement_distance GRAVEYARD_SPACING
>     other_zone_avoidance_distance GRAVEYARD_AVOIDANCE
>     zone 51
>     land_id 500
>   }
> ```

**Vitruvius:** Wrong:

```rms
#const CONFINED_INCREASE = 1
```

Right:

```rms
#const CONFINED_INCREASE 1
```

`#const` takes no `=`. Only spaces stand between the name and its number.

---

### 830

> **They ask:** Is my random number written correctly?
>
> ```rms
> <OBJECTS_GENERATION>
>     create_object NERITIC_A
>     {
>       number_of_objects rnd(4095, 4098)
>       temp_min_distance_group_placement 26
>
>       actor_area 400
>       actor_area_radius 6
>
>       avoid_actor_area 70 /* Primary Shrubbery */
>       avoid_actor_area 700 /* Default Shrub Spacer */
>     }
>
>     create_object NERITIC_A
>     {
>       number_of_objects 4096
>       temp_min_distance_group_placement 12
>
>       actor_area 401
>       actor_area_radius 2
>
>       avoid_actor_area 70 /* Primary Shrubbery */
>       avoid_actor_area 400 /* Neritic */
>       avoid_actor_area 700 /* Default Shrub Spacer */
>     }
> ```

**Vitruvius:** The game splits the script at every space, so `rnd(4095, 4098)` falls in two. Write it in one piece: `rnd(4095,4098)`.

So it should stand:

```rms
create_object NERITIC_A
{
  number_of_objects rnd(4095,4098)
  temp_min_distance_group_placement 26

  actor_area 400
  actor_area_radius 6

  avoid_actor_area 70 /* Primary Shrubbery */
  avoid_actor_area 700 /* Default Shrub Spacer */
}
```

Nothing else here troubles me. Try it in the game.

---

### 831

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object FORAGE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 46
>   max_distance_to_players 46
>   resource_delta -25
> }
> create_object GOLD
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_scaling_to_map_size
>   min_distance_to_players 47
>   max_distance_to_players 47
>   resource_delta -700
> }
> create_object STONE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 48
>   max_distance_to_players 48
>   resource_delta -250
> }
> create_object REED_TREE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 49
>   max_distance_to_players 49
>   resource_delta 50
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `set_gaia_object_only` is missing. No player can own GOLD, so `set_place_for_every_player` needs it beside it, or nothing is placed.

```rms
create_object GOLD
{
  number_of_objects 9320
  set_place_for_every_player
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 47
  max_distance_to_players 47
  resource_delta -700
}
```

**2.** The block of `create_object REED_TREE` is opened and never closed: its `}` is missing. What follows is then read as if it still belonged to that block.

```rms
create_object REED_TREE
{
  number_of_objects 9320
  set_place_for_every_player
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 49
  max_distance_to_players 49
  resource_delta 50
}
```

The rest of the piece is sound. The game has the last word. I take for granted that `REED_TREE` is defined in a part you did not send.

---

### 832

> **They ask:** This is out of a real map, and I spoiled it. Find out how.
>
> ```rms
> <PLAYER_SETUP>
> #include_drs BR_conditions.inc
>
> <LAND_GENERATION>
>   base_terrain DLC_SAVANNAH
>
>   create_player_lands
> {
>   terrain_type                     DLC_SAVANNAH
>   number_of_tiles               100
>   base_size                        3
>   border_fuzziness                 20
> if MAPSIZE_MINI
>   circle_radius        60
> elseif MAPSIZE_TINY
>   circle_radius        60
> elseif MAPSIZE_SMALL
>   circle_radius        60
> elseif MAPSIZE_MEDIUM
>   circle_radius        60
> elseif MAPSIZE_NORMAL
>   circle_radius        55
> elseif MAPSIZE_HUGE
>   circle_radius        50
> elseif MAPSIZE_GIANT
>   circle_radius        50
> else if MAPSIZE_MASSIVE
>   circle_radius        50
> else
>   circle_radius        50
> endif
>   zone            4
> }
>
> #const SUPERMUD 76
>
> /* middle land */
>
> create_land
> {
>   terrain_type                     DIRT
>   number_of_tiles              500
>
> if MAPSIZE_MINI
>   base_size                        28
> elseif MAPSIZE_TINY
>   base_size                        28
> elseif MAPSIZE_SMALL
>   base_size                        28
> elseif MAPSIZE_MEDIUM
>   base_size                        34
> elseif MAPSIZE_NORMAL
>   base_size                        34
> elseif MAPSIZE_LARGE
>   base_size                        34
> elseif MAPSIZE_HUGE
>   base_size                        34
> elseif MAPSIZE_GIANT
>   base_size                        44
> elseif MAPSIZE_MASSIVE
>   base_size                        44
> else
>   base_size                        54
> endif
>
>   border_fuzziness                 20
>
> if MAPSIZE_TINY
>   base_elevation 4
> elseif MAPSIZE_SMALL
>   base_elevation 4
> elseif MAPSIZE_MEDIUM
>   base_elevation 4
> else
>   base_elevation 4
> endif
>
>   land_position 50 50
>   zone 4
> }
>
> create_land
> {
>   terrain_type                     DIRT
>   number_of_tiles       0
>   base_size                        1
>   base_elevation 7
>   land_position 50 50
>   zone 4
> }
> ```

**Vitruvius:** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

So it should stand:

```rms
create_player_lands
{
  terrain_type                     DLC_SAVANNAH
  number_of_tiles               100
  base_size                        3
  border_fuzziness                 20
if MAPSIZE_MINI
  circle_radius        60
elseif MAPSIZE_TINY
  circle_radius        60
elseif MAPSIZE_SMALL
  circle_radius        60
elseif MAPSIZE_MEDIUM
  circle_radius        60
elseif MAPSIZE_NORMAL
  circle_radius        55
elseif MAPSIZE_HUGE
  circle_radius        50
elseif MAPSIZE_GIANT
  circle_radius        50
elseif MAPSIZE_MASSIVE
  circle_radius        50
else
  circle_radius        50
endif
  zone            4
}
```

Nothing else here troubles me. Try it in the game.

---

### 833

> **They ask:** I think there is a mistake in this part. Where?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object OAKTREE
> {
>   number_of_objects        12
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players      8
>   min_distance_group_placement  2
> if WHOLEFTTHEFRIDGEOPEN
> terrain_to_place_on  DIRT_SNOW
> else
> terrain_to_place_on  GRASS2
> endif
> }
>
> create_object PINETREE
> {
>   number_of_objects        18
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players      8
> }
>
> /* BIRDIES */
> create_object HAWK
> {
>   number_of_objects        4
>   set_scaling_to_map_size
> }
>
> /* CAPTAIN FIN BOSS */
>
> create_object SNAPPER
> {
>   number_of_objects                   170
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones         4
>   min_distance_group_placement  10
> }
>
> create_object SHORE_FISH
> {
>   number_of_objects                   25
>   set_scaling_to_map_size
>   set_gaia_object_only
>  min_distance_group_placement  3
> }
> ```

**Vitruvius:** This piece is sound: every one of the 5 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. So I change nothing. I will not invent a fault to please you.

---

### 834

> **They ask:** Something in here is broken.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>
>   create_terrain BASE_FOREST
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 8
>     number_of_clumps 20
>     set_scale_by_groups
>     spacing_to_other_terrain_types 3
>     terrain_mask 2
>   }
> }
>
>   create_terrain BASE_BLEND_A
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 8
>     number_of_clumps 38
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain BASE_BLEND_B
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 4
>     number_of_clumps 14
>     set_scale_by_groups
>     terrain_mask 1
>   }
> ```

**Vitruvius:** After `create_terrain BASE_FOREST` stands a second `}` that closes nothing. Take it out.

Put this in its place:

```rms
create_terrain BASE_FOREST
{
  base_terrain BASE_TERRAIN
  land_percent 8
  number_of_clumps 20
  set_scale_by_groups
  spacing_to_other_terrain_types 3
  terrain_mask 2
}
```

Nothing else here troubles me. Try it in the game. I take for granted that `BASE_TERRAIN`, `BASE_FOREST`, `BASE_BLEND_A`, `BASE_BLEND_B` are defined in a part you did not send.

---

### 835

> **They ask:** Only the wrong line and the right one, please.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object RELIC {
>   avoid_forest_zone 1
>   max_distance_to_other_zones 1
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
> }
>
> create_object DLC_ELEPHANT {
>     number_of_groups 9320
>   number_of_objects rnd(1, 3)
>     set_gaia_object_only
>   min_distance_group_placement 2
>   temp_min_distance_group_placement 28
>   avoid_forest_zone 1
>   max_distance_to_other_zones 1
>   min_distance_to_players 18
>   set_circular_placement
> }
> ```

**Vitruvius:** Wrong:

```rms
number_of_objects rnd(1, 3)
```

Right:

```rms
number_of_objects rnd(1,3)
```

The game splits the script at every space, so `rnd(1, 3)` falls in two. Write it in one piece: `rnd(1,3)`.

---

### 836

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> <CONNECTION_GENERATION>
>
> create_connect_all_lands
> {
>   replace_terrain WATER SHALLOW
>   terrain_cost WATER 7
>   terrain_size WATER 3 1
>
>   replace_terrain MED_WATER SHALLOW
>   terrain_cost MED_WATER 11
>   terrain_size MED_WATER 2 0
>
>   replace_terrain DEEP_WATER SHALLOW
>   terrain_cost DEEP_WATER 15
>   terrain_size DEEP_WATER 1 0
> }
>
> /* =================================================================================================== */
> <OBJECTS_GENERATION>
>
> // player start objects
>
> create_object TRANSPORT_SHIP
> {
>   land_percent 10
>   number_of_objects 2
>   set_place_for_every_player
>   terrain_to_place_on SHALLOW
>   max_distance_to_players 2
>   set_circular_placement
> }
>
> create_object TOWN_CENTER
> {
>   number_of_objects 2
>   set_place_for_every_player
>   terrain_to_place_on GRASS3
>   max_distance_to_players 0
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** That is a remark as C or XS writes it. Here only `/* ... */` is one, with spaces inside the marks.

```rms
/* player start objects */
```

**2.** In `create_object TRANSPORT_SHIP` stands `land_percent 10`, a word for `create_land` or `create_terrain`. `create_object` does not know it.

```rms
create_object TRANSPORT_SHIP
{
  number_of_objects 2
  set_place_for_every_player
  terrain_to_place_on SHALLOW
  max_distance_to_players 2
  set_circular_placement
}
```

Nothing else here troubles me. Try it in the game.

---

### 837

> **They ask:** Can you mend this?
>
> ```rms
> <OBJECTS_GENERATION>
> /* =================================================================================================== */
> /* scattered map resources */
>
> create_object RELIC {
>   max_distance_to_other_zones 2
>   avoid_forest_zone 2
>   avoid_actor_area 1026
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
> }
>
> create_object SHOREFISH_TYPE {
>   number_of_objects 9320
>   set_gaia_object_only
>   temp_min_distance_group_placement 6
> }
> ```

**Vitruvius:** The `endif` that belongs to `if TINY_MAP` is gone. Each `if` needs one, however many `elseif` stand between.

So it should stand:

```rms
create_object RELIC {
  max_distance_to_other_zones 2
  avoid_forest_zone 2
  avoid_actor_area 1026
  min_distance_group_placement 1
  if TINY_MAP
    number_of_objects 5
    temp_min_distance_group_placement 35
  elseif SMALL_MAP
    number_of_objects 5
    temp_min_distance_group_placement 38
  elseif MEDIUM_MAP
    number_of_objects 5
    temp_min_distance_group_placement 38
  elseif LARGE_MAP
    number_of_objects 7
    temp_min_distance_group_placement 48
  elseif HUGE_MAP
    number_of_objects 8
    temp_min_distance_group_placement 52
  else
    number_of_objects 999
    temp_min_distance_group_placement 52
  endif
}
```

I found nothing else wrong in what you sent. I take for granted that `SHOREFISH_TYPE` is defined in a part you did not send.

---

### 838

> **They ask:** Since my last change everyone starts with nothing.
>
> ```rms
> <PLAYER_SETUP>
> effect_amount DISABLE_TECH DONJON_ENABLER ATTR_DISABLE 775
> effect_amount DISABLE_TECH TRADE_COG_ENABLER ATTR_DISABLE 180
> effect_amount DISABLE_TECH FISH_TRAP_ENABLER ATTR_DISABLE 357
> effect_amount ENABLE_OBJECT FISHING_SHIP ATTR_DISABLE 0
>
> effect_amount MOD_RESOURCE AMOUNT_FOOD_GENERATION ATTR_ADD 15
> effect_amount MOD_RESOURCE AMOUNT_WOOD_GENERATION ATTR_ADD 15
> effect_amount MOD_RESOURCE AMOUNT_GOLD_GENERATION ATTR_ADD 15
> effect_amount MOD_RESOURCE AMOUNT_STARTING_STONE ATTR_ADD -99999
>
> effect_amount SET_ATTRIBUTE BUILDING_CLASS ATTR_TRAIN_LOCATION 0
> effect_amount SET_ATTRIBUTE FARM_CLASS ATTR_TRAIN_LOCATION 0
> effect_amount SET_ATTRIBUTE TOWER_CLASS ATTR_TRAIN_LOCATION 0
>
> <LAND_GENERATION>
>
> base_terrain WATER
>
> create_land {
>   terrain_type WET_GRAVEL
>   land_position 50 50
>   top_border 45 bottom_border 45 left_border 45 right_border 45
>   border_fuzziness 100
>   base_elevation 1
>   land_id 1
>   zone 1
> }
>
> create_player_lands {
>   terrain_type WET_SAND
>   base_size 1
>   number_of_tiles 0
>   circle_radius 10
>   base_elevation 0
>   zone 1
> }
> create_player_lands {
>   land_id 4
>   terrain_type SNOW
>   base_size 1
>   number_of_tiles 0
>   base_elevation 0
>   zone 1
> }
>
> /* outside */
> create_land {
>   terrain_type GRASS
>   base_size 1
>   land_percent 100
>   zone 2
>   land_position 75 75
>   other_zone_avoidance_distance 25
>   land_id 2
> }
> create_land {
>   terrain_type GRASS
>   base_size 1
>   land_percent 100
>   zone 2
>   land_position 25 25
>   other_zone_avoidance_distance 25
>   land_id 2
> }
> create_land {
>   terrain_type GRASS
>   base_size 1
>   land_percent 100
>   zone 2
>   land_position 75 25
>   other_zone_avoidance_distance 25
>   land_id 2
> }
> create_land {
>   terrain_type GRASS
>   base_size 1
>   land_percent 100
>   zone 2
>   land_position 25 75
>   other_zone_avoidance_distance 25
>   land_id 2
> }
> ```

**Vitruvius:** `land_id` inside `create_player_lands` is the cause. A land with an id no longer counts as the land of a player, so what is placed with `set_place_for_every_player` is not placed, the Town Centers too. Give ids only to lands made with `create_land`.

The piece mended:

```rms
create_player_lands {
  terrain_type SNOW
  base_size 1
  number_of_tiles 0
  base_elevation 0
  zone 1
}
```

Nothing else here troubles me. Try it in the game. I take for granted that `DONJON_ENABLER`, `TRADE_COG_ENABLER`, `FISH_TRAP_ENABLER`, `WET_GRAVEL`, `WET_SAND` are defined in a part you did not send.

---

### 839

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> <LAND_GENERATION>
>   base_terrain BASE_TERRAIN
>   enable_waves 0
>
>   create_land
>   {
>     terrain_tyype BASE_TERRAIN
>     number_of_tiles 0
>     base_size 0
>     land_position 50 50
>     land_id 420
>   }
>
>   create_player_lands
>   {
>     terrain_type SPAWN_TERRAIN
>     number_of_tiles 256
>     base_size 4
>     clumping_factor 15
>     other_zone_avoidance_distance 2
>
>     if TINY_MAP
>       circle_radius 34 0
>     elseif SMALL_MAP
>       circle_radius 34 0
>     elseif MEDIUM_MAP
>       circle_radius 35 0
>     elseif LARGE_MAP
>       circle_radius 37 0
>     else if HUGE_MAP
>       circle_radius 38 0
>     elseif GIGANTIC_MAP
>       circle_radius 39 0
>     elseif LUDIKRIS_MAP
>       circle_radius 40 0
>     endif
>   }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** In `create_land` the word `terrain_tyype` is misspelt. It should be `terrain_type`. There is no error message for this, so the line simply does nothing.

```rms
create_land
{
  terrain_type BASE_TERRAIN
  number_of_tiles 0
  base_size 0
  land_position 50 50
  land_id 420
}
```

**2.** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

```rms
create_player_lands
{
  terrain_type SPAWN_TERRAIN
  number_of_tiles 256
  base_size 4
  clumping_factor 15
  other_zone_avoidance_distance 2

  if TINY_MAP
    circle_radius 34 0
  elseif SMALL_MAP
    circle_radius 34 0
  elseif MEDIUM_MAP
    circle_radius 35 0
  elseif LARGE_MAP
    circle_radius 37 0
  elseif HUGE_MAP
    circle_radius 38 0
  elseif GIGANTIC_MAP
    circle_radius 39 0
  elseif LUDIKRIS_MAP
    circle_radius 40 0
  endif
}
```

The rest is in order. I take for granted that `BASE_TERRAIN`, `SPAWN_TERRAIN` are defined in a part you did not send.

---

### 840

> **They ask:** Look at my numbers, please. Is one impossible?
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
> elseif SMALL_MAP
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
>   base_terrain DLC_MANGROVESHALLOW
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

**Vitruvius:** `land_percent 1000` is more than the whole map. The value goes from 0 to 100. I suppose a zero slipped in, and wrote 100; look whether that is what you wanted.

So it should stand:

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

The rest is in order.

---

### 841

> **They ask:** Read this and tell me what the game will stumble over.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object LURABLE_B
> {
>   number_of_objects           1    /* How many LURABLE_B per group */
>   number_of_groups           2    /* How many groups of LURABLE_B per player */
>   set_gaia_object_only            /* Required for gaia objects placed per-player */
>   set_place_for_every_player          /* Places LURABLE_B for each player land */
>   min_distance_to_players       12    /* Minimum distance of LURABLE_B generation from player origin */
>   max_distance_to_players       32    /* Maximum distance of LURABLE_B generation from player origin */
>   min_distance_group_placement     5     /* Minimum distance between group members */
>   require_path             2    /* Requires a path to the LURABLE_B */
> }
> /* Forage bushes  */
> create_object KERICEK
> {
>   number_of_objects           6    /* How many FORAGE tiles per group */
>   number_of_groups           1    /* How many groups of FORAGE per player */
>   set_tight_grouping              /* Grouping type set to tight for this object */
>   set_gaia_object_only            /* Required for gaia objects placed per-player */
>   set_place_for_every_player          /* Places FORAGE for each player land */
>   min_distance_to_players       10    /* Minimum distance of FORAGE generation from land origin */
>   max_distance_to_players       6    /* Maximum distance of FORAGE generation from land origin */
>   avoid_forest_zone           2    /* Avoid FOREST tile to prevent trapped Resource */
>   require_path             1    /* Requires a path to the FORAGE */
> }
> ```

**Vitruvius:** `KERICEK` must lie at least 10 tiles from the players and at most 6. No tile does both, so none is placed. The two numbers have changed places.

Put this in its place:

```rms
create_object KERICEK
{
  number_of_objects           6    /* How many FORAGE tiles per group */
  number_of_groups           1    /* How many groups of FORAGE per player */
  set_tight_grouping              /* Grouping type set to tight for this object */
  set_gaia_object_only            /* Required for gaia objects placed per-player */
  set_place_for_every_player          /* Places FORAGE for each player land */
  min_distance_to_players       6    /* Minimum distance of FORAGE generation from land origin */
  max_distance_to_players       10    /* Maximum distance of FORAGE generation from land origin */
  avoid_forest_zone           2    /* Avoid FOREST tile to prevent trapped Resource */
  require_path             1    /* Requires a path to the FORAGE */
}
```

The rest is in order.

---

### 842

> **They ask:** There are several mistakes in here. Find them all.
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
> }
> number_of_clumps 1000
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
> Number_of_clumps 1000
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
> base_terrain DLC_DIT4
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
> number_of_clumps
> }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** The block of `create_terrain LAYER_B` is closed one line too early, and `number_of_clumps 1000` is left outside. A setting counts only between the braces.

```rms
create_terrain LAYER_B
{
base_terrain DLC_JUNGLEGRASS
land_percent 100
number_of_clumps 1000
}
```

**2.** `Number_of_clumps` has capitals, and this language tells large letters from small ones. Commands are written small: `number_of_clumps`.

```rms
create_terrain LAYER_B
{
base_terrain DLC_JUNGLEGRASS
land_percent 100
number_of_clumps 1000
}
```

**3.** There is no `DLC_DIT4`. The name is `DLC_DIRT4`. The game does not complain of a name it does not know, so you only see it on the map.

```rms
create_terrain LAYER_B
{
base_terrain DLC_DIRT4
land_percent 100
number_of_clumps 1000
}
```

**4.** The value after `number_of_clumps` is missing. A word that waits for a number may not stand alone. The number itself is lost, so 1000 is my choice and not my knowledge.

```rms
create_terrain LAYER_B
{
base_terrain DLC_DIRT4
land_percent 100
number_of_clumps 1000
}
```

Nothing else here troubles me. Try it in the game.

---

### 843

> **They ask:** Did I define this rightly?
>
> ```rms
> <OBJECTS_GENERATION>
> /* eyecandy.  Also to block fish from spawning up there */
> create_object GRAVE
> {
>   number_of_objects 50
>   set_gaia_object_only
>   temp_min_distance_group_placement 4
>   place_on_specific_land_id 1
>   terrain_to_place_on ICE_OTHER
> }
> #const 639 DLC_PENGUIN
> if DE_AVAILABLE  /* agressive gaia penguins */
>   create_object DLC_PENGUIN
>   {
>     number_of_objects 50
>     set_gaia_object_only
>     set_gaia_unconvertible
>     temp_min_distance_group_placement 4
>     place_on_specific_land_id 1
>     max_distance_to_players 25
>     set_circular_placement
>   }
> endif
> create_object SKELETON
> {
>   number_of_objects 50
>   set_gaia_object_only
>   min_distance_group_placement 3
>   place_on_specific_land_id 1
>   terrain_to_place_on ICE_OTHER
> }
> ```

**Vitruvius:** Name and number have changed places. First comes the name: `#const DLC_PENGUIN 639`.

Here it is as it should be:

```rms
#const DLC_PENGUIN 639
```

Nothing else here troubles me. Try it in the game. I take for granted that `ICE_OTHER` is defined in a part you did not send.

---

### 844

> **They ask:** Does this hold together?
>
> ```rms
> <LAND_GENERATION>
> if ISLAND_26
> create_land
> {
>   terrain_type LEAF_TYPE
>   start_random
>     percent_chance 25  land_percent 5
>     percent_chance 50  land_percent 4
>     percent_chance 25  land_percent 3
>   end_random
>   base_size  9
>   zone  26
>   land_id  26
>   other_zone_avoidance_distance  7
> }
> endif
>
> if ISLAND_27
> create_land
> {
>   terrain_type LEAF_TYPE
>   start_random
>     percent_chance 25  land_percent 5
>     percent_chance 50  land_percent 4
>     percent_chance 25  land_percent 3
>   end_random
>   base_size  9
>   zone  27
>   land_id  27
>   other_zone_avoidance_distance  7
> }
> endif
>
> if KING_OT_HILL  #define SPECIAL_CENTER
> elseif CAPTURE_THE_RELIC #define SPECIAL_CENTER
> elseif CAPTURE_RELICS #define SPECIAL_CENTER
> endif
> #const ROAD_KOTH 40
> if SPECIAL_CENTER
>   create_land
>   {
>   terrain_type ROAD_KOTH
>   land_position 50 50
>   land_percent 0
>   land_id 50
>   if LUDIKRIS_MAP    base_size 25
>   elseif GIGANTIC_MAP  base_size 16
>   elseif HUGE_MAP    base_size 14
>   elseif LARGE_MAP  base_size 12
>   else        base_size 10
>   endif
>   }
> endif
>
> /* =================================================================================================== */
> <ELEVATION_GENERATION>
>
> create_elevation 3
> {
>   enable_balanced_elevation
>   base_terrain LEAF_TYPE
>   if TINY_MAP      number_of_clumps 8
>   elseif SMALL_MAP  number_of_clumps 10
>   elseif MEDIUM_MAP  number_of_clumps 12
>   elseif LARGE_MAP  number_of_clumps 16
>   elseif HUGE_MAP    number_of_clumps 20
>   elseif GIGANTIC_MAP number_of_clumps 24
>   elseif LUDIKRIS_MAP  number_of_clumps 36
>   endif
>   start_random
>     percent_chance 10  number_of_tiles 3000
>     percent_chance 20  number_of_tiles 2500
>     percent_chance 50  number_of_tiles 2000
>     percent_chance 20  number_of_tiles 1500
>   end_random
>   if DE_AVAILABLE set_scale_by_size
>   else      set_scale_by_groups
>   endif
>   spacing 5
> }
>
> /* in ctr or koth */
> if SPECIAL_CENTER
>   if LUDIKRIS_MAP    create_elevation 7
>   elseif GIGANTIC_MAP  create_elevation 6
>   elseif HUGE_MAP    create_elevation 5
>   else        create_elevation 4
>   endif
>   {
>     base_terrain ROAD_KOTH
>     number_of_tiles 99999
>     number_of_clumps 9320
>     spacing 2
>   }
> endif
>
> /* =================================================================================================== */
> <TERRAIN_GENERATION>
>
> if SNOWY_BIOME color_correction CC_WINTER
> elseif SAVANNAH_BIOME color_correction CC_DESERT
> elseif JUNGLE_BIOME color_correction CC_JUNGLE
> elseif AUTUMN_BIOME color_correction CC_AUTUMN
> endif
> ```

**Vitruvius:** Nothing is broken here: every one of the 5 blocks is closed, each `if` has its `endif` and the lots are closed and make a full hundred, and every command is spelled rightly and stands where it belongs. I take for granted that `LEAF_TYPE` is defined in a part you did not send. If the map still misbehaves, the cause lies in another part: send me that one too.

---

### 845

> **They ask:** The groups do not lie as I want them.
>
> ```rms
> <OBJECTS_GENERATION>
> /* BAA BAA */
>
> /* STRAGGLER TREES */
>
> /* RESOURCES BY MAP */
>
> /* EXTRA GOLD */
> create_object GOLD
> {
>   if TINY_MAP
>     number_of_groups    2
>     number_of_objects    3
>   elseif SMALL_MAP
>     number_of_groups    2
>     number_of_objects    3
>   elseif MEDIUM_MAP
>     number_of_groups    3
>     number_of_objects    3
>     group_variance      1
>   elseif LARGE_MAP
>     number_of_groups    3
>     number_of_objects    3
>     group_variance      1
>   elseif HUGE_MAP
>     number_of_groups    4
>     number_of_objects    4
>     group_variance      1
>   elseif GIGANTIC_MAP
>     number_of_groups    5
>     number_of_objects    4
>     group_variance      1
>   endif
>   group_placement_radius      2
>   set_tight grouping
>   set_gaia_object_only
>   min_distance_to_players      40
>   min_distance_group_placement  24
> }
>
> /* EXTRA STONE */
> create_object STONE
> {
>   if TINY_MAP
>     number_of_groups    1
>   elseif SMALL_MAP
>     number_of_groups    1
>   elseif MEDIUM_MAP
>     number_of_groups    2
>   elseif LARGE_MAP
>     number_of_groups    3
>   elseif HUGE_MAP
>     number_of_groups    4
>   elseif GIGANTIC_MAP
>     number_of_groups    5
>   endif
>   number_of_objects      4
>   group_variance        1
>   group_placement_radius      2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players      40
>   min_distance_group_placement  24
> }
>
> /* WOLVES */
>
> /* ****************************************************** */
> <ELEVATION_GENERATION>
>
> if TINY_MAP
>   create_elevation        4
>   {
>     base_terrain        GRASS
>     number_of_clumps      10
>     number_of_tiles        2000
>     set_scale_by_groups
>     set_scale_by_size
>   }
> else
>   create_elevation        7
>   {
>     base_terrain        GRASS
>     number_of_clumps      15
>     number_of_tiles        3000
>     set_scale_by_groups
>     set_scale_by_size
>   }
> endif
> ```

**Vitruvius:** `set_tight grouping` must be one word: `set_tight_grouping`. Cut in two, it is no command, and the setting is lost.

Put this in its place:

```rms
create_object GOLD
{
  if TINY_MAP
    number_of_groups    2
    number_of_objects    3
  elseif SMALL_MAP
    number_of_groups    2
    number_of_objects    3
  elseif MEDIUM_MAP
    number_of_groups    3
    number_of_objects    3
    group_variance      1
  elseif LARGE_MAP
    number_of_groups    3
    number_of_objects    3
    group_variance      1
  elseif HUGE_MAP
    number_of_groups    4
    number_of_objects    4
    group_variance      1
  elseif GIGANTIC_MAP
    number_of_groups    5
    number_of_objects    4
    group_variance      1
  endif
  group_placement_radius      2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players      40
  min_distance_group_placement  24
}
```

The rest of the piece is sound. The game has the last word.

---

### 846

> **They ask:** The players have no Town Center any more! I only gave their lands a number.
>
> ```rms
> <LAND_GENERATION>
>   base_terrain BASE_TERRAIN
>   enable_waves 0
>
>   create_land
>   {
>     terrain_type SPAWN_TERRAIN
>     number_of_tiles 1024
>     base_size 12
>     base_elevation 1
>     land_position 50 50
>     other_zone_avoidance_distance 7
>     zone 1
>     land_id 420
>   }
>
>   create_player_lands
>   {
>   land_id 5
>     terrain_type SPAWN_TERRAIN
>     land_percent 100
>     base_size 8
>     clumping_factor 15
>     other_zone_avoidance_distance 7
>     base_elevation 1
>     zone 1
>   }
> ```

**Vitruvius:** You gave the lands of the players a `land_id`. That cuts the tie between land and player, and `set_place_for_every_player` finds nobody. Take the line out.

The piece mended:

```rms
create_player_lands
{
  terrain_type SPAWN_TERRAIN
  land_percent 100
  base_size 8
  clumping_factor 15
  other_zone_avoidance_distance 7
  base_elevation 1
  zone 1
}
```

I found nothing else wrong in what you sent. I take for granted that `BASE_TERRAIN`, `SPAWN_TERRAIN` are defined in a part you did not send.

---

### 847

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> <OBJECTS_GENERATION>
> #const STRAGGLER 413
> #const BIRDS_A 96
> #const BIRDS_B 96
> #const PREDATOR_A 486
> #const PREDATOR_B 486
> #const FISH_A 455
> #const FISH_B 457
> const MELKARYBA 69
>
> #define GNR_GIVEHERD_A
> #define GNR_GIVEHERD_B
>
> #define GNR_HERD4CLASSIC_A
> #define GNR_HERD22CLASSIC_B
>
> #define GNR_GIVEHUNT
>
> #define GNR_HUNT8MODERN
>
> #define GNR_RESCLOSE
>
> #define GNR_GIVELURES
> #define GNR_CLASSICLURES_THREE
>
> #define GNR_FARGORIG_GIVE
> #define GNR_FARSORIG_GIVE
>
> #define GNR_FARGORIG_TYPE4
> #define GNR_FARSORIG_TYPE1
>
> #define GNR_HOMESTRAGGLE
> #define GNR_NORMALBIRDS
>
> #include_drs GeneratingObjects.inc
>
> if EMPIRE_WARS
>
> create_object MILL
> {
>   set_place_for_every_player
>   number_of_objects 1
>   avoid_forest_zone 2
>   actor_area 721
>   actor_area_radius 3
>   actor_area_to_place_in 776
>   min_distance_group_placement 2
>  }
>
> create_object BLANKOBJECT
> {
>   number_of_objects                   99999
>   set_gaia_object_only
>   actor_area 723
>   actor_area_radius 1
>   temp_min_distance_group_placement  1
>   terrain_to_place_on WATER
> }
>
> create_object BLANKOBJECT
> {
>   number_of_objects                   99999
>   set_gaia_object_only
>   actor_area 723
>   actor_area_radius 1
>   temp_min_distance_group_placement  1
>   terrain_to_place_on MED_WATER
> }
>
> create_object UNDERTCVILL
> {
>   set_place_for_every_player
>   number_of_objects 1
>   actor_area_to_place_in 721
>   force_placement
>   actor_area 722
>   actor_area_radius 0
>   avoid_actor_area 722
>   avoid_actor_area 723
>   avoid_forest_zone 1
>   avoid_cliff_zone 1
>  }
>
> create_object UNDERTCVILL
> {
>   set_place_for_every_player
>   number_of_objects 1
>   actor_area_to_place_in 721
>   force_placement
>   actor_area 722
>   actor_area_radius 0
>   avoid_actor_area 722
>   avoid_actor_area 723
>   avoid_forest_zone 1
>   avoid_cliff_zone 1
>  }
>
> create_object UNDERTCVILL
> {
>   set_place_for_every_player
>   number_of_objects 1
>   actor_area_to_place_in 721
>   force_placement
>   actor_area 722
>   actor_area_radius 0
>   avoid_actor_area 722
>   avoid_actor_area 723
>   avoid_forest_zone 1
>   avoid_cliff_zone 1
>  }
>
> create_object UNDERTCVILL
> {
>   set_place_for_every_player
>   number_of_objects 1
>   actor_area_to_place_in 721
>   force_placement
>   actor_area 722
>   actor_area_radius 0
>   avoid_actor_area 722
>   avoid_actor_area 723
>   avoid_forest_zone 1
>   avoid_cliff_zone 1
>  }
>
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** The `#` is missing. Without it `const` is no word of this language, and the name gets no number.

```rms
#const MELKARYBA 69
```

**2.** The `endif` that belongs to `if EMPIRE_WARS` is gone. Each `if` needs one, however many `elseif` stand between.

```rms
if EMPIRE_WARS

create_object MILL
{
  set_place_for_every_player
  number_of_objects 1
  avoid_forest_zone 2
  actor_area 721
  actor_area_radius 3
  actor_area_to_place_in 776
  min_distance_group_placement 2
 }

create_object BLANKOBJECT
{
  number_of_objects                   99999
  set_gaia_object_only
  actor_area 723
  actor_area_radius 1
  temp_min_distance_group_placement  1
  terrain_to_place_on WATER
}

create_object BLANKOBJECT
{
  number_of_objects                   99999
  set_gaia_object_only
  actor_area 723
  actor_area_radius 1
  temp_min_distance_group_placement  1
  terrain_to_place_on MED_WATER
}

create_object UNDERTCVILL
{
  set_place_for_every_player
  number_of_objects 1
  actor_area_to_place_in 721
  force_placement
  actor_area 722
  actor_area_radius 0
  avoid_actor_area 722
  avoid_actor_area 723
  avoid_forest_zone 1
  avoid_cliff_zone 1
 }

create_object UNDERTCVILL
{
  set_place_for_every_player
  number_of_objects 1
  actor_area_to_place_in 721
  force_placement
  actor_area 722
  actor_area_radius 0
  avoid_actor_area 722
  avoid_actor_area 723
  avoid_forest_zone 1
  avoid_cliff_zone 1
 }

create_object UNDERTCVILL
{
  set_place_for_every_player
  number_of_objects 1
  actor_area_to_place_in 721
  force_placement
  actor_area 722
  actor_area_radius 0
  avoid_actor_area 722
  avoid_actor_area 723
  avoid_forest_zone 1
  avoid_cliff_zone 1
 }

create_object UNDERTCVILL
{
  set_place_for_every_player
  number_of_objects 1
  actor_area_to_place_in 721
  force_placement
  actor_area 722
  actor_area_radius 0
  avoid_actor_area 722
  avoid_actor_area 723
  avoid_forest_zone 1
  avoid_cliff_zone 1
 }

endif
```

I found nothing else wrong in what you sent. I take for granted that `UNDERTCVILL` is defined in a part you did not send.

---

### 848

> **They ask:** My random part has swallowed what comes after it.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object RELIC {
>   max_distance_to_other_zones 2
>   avoid_forest_zone 2
>   min_distance_to_players 30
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
> }
>
> create_object DLC_VULTURE {
>   number_of_objects 6
>   set_scaling_to_map_size
> }
>
> create_object WOLF
> {
>   number_of_groups 6
>   set_loose_grouping
>   start_random
>     percent_chance 75  number_of_objects 1
>     percent_chance 25  number_of_objects 2
>   set_scaling_to_map_size
>   set_gaia_object_only
>   min_distance_group_placement 2
>   temp_min_distance_group_placement 16
>   min_distance_to_players 40
>   set_circular_placement
> }
>
> create_object FISH {
>   number_of_objects 7
>   set_scaling_to_map_size
>   set_gaia_object_only
> }
> ```

**Vitruvius:** `start_random` is opened and never closed: `end_random` is missing. Without it the lots do not end where you meant.

So it should stand:

```rms
create_object WOLF
{
  number_of_groups 6
  set_loose_grouping
  start_random
    percent_chance 75  number_of_objects 1
    percent_chance 25  number_of_objects 2
  end_random
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 2
  temp_min_distance_group_placement 16
  min_distance_to_players 40
  set_circular_placement
}
```

The rest is in order.

---

### 849

> **They ask:** Just show me the faulty line and its cure.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain LAYER_E
> {
>   base_terrain           LAYER_A      /* Terrain type to create new terrain from */
>   land_percent           6        /* How much LAYER_E is present on terrain in percent */
>   number_of_clumps         1024      /* Number of clumps to be created */
>   set_scale_by_groups                /* Scales clumps by map size */
>   terrain_mask           1        /* 1 - new terrain is masked over the base terrain and inherits its properties */
> }
> create_terrain MED_VODA
> {
>   base_terrain           VODA      /* Terrain type to create new terrain from */
>   land_percent           32        /* How much MED_VODA is present on terrain in percent*/
>   number_of_clumps         1024      /* Number of clumps to be created */
>   set_scale_by_groups                /* Scales clumps by map size */
>   spacing_to_other_terrain_types   2        /* Spacing to other terrains in tiles */
> }
> ```

**Vitruvius:** Wrong:

```rms
land_percent           32        /* How much MED_VODA is present on terrain in percent*/
```

Right:

```rms
land_percent           32        /* How much MED_VODA is present on terrain in percent */
```

`*/` sticks to the word before it, so the game does not see where the remark ends, and goes on treating the script as remark.

---

### 850

> **They ask:** I set the size in two ways, to be sure. Is that good?
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain SHALLOW
>   {
>     base_terrain WATER_SHALLOW
>     number_of_tiles 88
>     number_of_clumps 42
>     set_scale_by_groups
>     terrain_mask 2
>     beach_terrain BEACH_TERRAIN
>   }
>
>   create_terrain WATER_MEDIUM
>   {
>     base_terrain WATER_SHALLOW
>     number_of_tiles 24
>     number_of_clumps 12
>     set_scale_by_groups
>     terrain_mask 1
>     beach_terrain BEACH_TERRAIN
>   }
>
>   create_terrain WATER_DEEP
>   {
>     base_terrain WATER_SHALLOW
>     number_of_tiles 24
>     number_of_clumps 12
>     set_scale_by_groups
>     spacing_to_other_terrain_types 1
>     terrain_mask 1
>     beach_terrain BEACH_TERRAIN
>   }
>
>   create_terrain SHALLOWS_MANGROVE
>   {
>     base_terrain WATER_SHALLOW
>     number_of_tiles 128
>     number_of_clumps 48
>     set_scale_by_groups
>     terrain_mask 1
>     beach_terrain BEACH_TERRAIN
>   }
>
>   create_terrain WATER_AZURE
>   {
>     base_terrain WATER_SHALLOW
>     number_of_tiles 24
>     number_of_clumps 12
>     set_scale_by_groups
>     terrain_mask 1
>     beach_terrain BEACH_TERRAIN
>   }
>
>   create_terrain SPAWN_BLEND_A
>   {
>     base_terrain SPAWN_TERRAIN
>     land_percent 8
>     number_of_clumps 16
>     set_scale_by_groups
>     terrain_mask 2
>     beach_terrain BEACH_TERRAIN
>   }
>
>   create_terrain SPAWN_BLEND_A
>   {
>     base_terrain SPAWN_TERRAIN
>     land_percent 4
>     number_of_clumps 24
>     set_scale_by_groups
>     terrain_mask 2
>     beach_terrain BEACH_TERRAIN
>   }
>
>   create_terrain SPAWN_BLEND_B
>   {
>     base_terrain SPAWN_TERRAIN
>     land_percent 8
>     number_of_clumps 24
>     clumping_factor -10
>     set_scale_by_groups
>     terrain_mask 1
>     beach_terrain BEACH_TERRAIN
>   }
>
>   create_terrain SPAWN_BLEND_C
>   {
>     base_terrain SPAWN_TERRAIN
>     land_percent 12
>   number_of_tiles 400
>     number_of_clumps 24
>     set_scale_by_groups
>     clumping_factor -10
>     terrain_mask 1
>     beach_terrain BEACH_TERRAIN
>   }
> ```

**Vitruvius:** `land_percent` and `number_of_tiles` exclude each other, and `create_terrain SPAWN_BLEND_C` has both. Keep one. I kept the percentage, for that grows with the size of the map.

Mended:

```rms
create_terrain SPAWN_BLEND_C
{
  base_terrain SPAWN_TERRAIN
  land_percent 12
  number_of_clumps 24
  set_scale_by_groups
  clumping_factor -10
  terrain_mask 1
  beach_terrain BEACH_TERRAIN
}
```

I have read it, not played it: generate it once and look. I take for granted that `BEACH_TERRAIN`, `SPAWN_BLEND_A`, `SPAWN_TERRAIN`, `SPAWN_BLEND_B`, `SPAWN_BLEND_C` are defined in a part you did not send.

---

### 851

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object VILLAGER {
>   ignore_terrain_restrictions
>   number_of_objects 3
>   set_place_for_every_player
>   min_distance_to_players 1
>   find_closest
>   force_placement
> }
>
> if REGICIDE
>   create_object KING {
>     ignore_terrain_restrictions
>     set_place_for_every_player
>     min_distance_to_players 1
>     find_closest
>     force_placement
>   }
> endif
>
> /* DE relic balance */
> create_object RELIC {
>   max_distance_to_other_zones 2
>   avoid_forest_zone 2
>   min_distance_to_players 25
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
> }
>
> /* scatter resources evenly across the map */
>
> /* inner resources */
> create_object FORAGE {
>     number_of_groups 9999
>     group_placement_radius 2
>     set_tight grouping
>     set_gaia_object_only
>   min_distance_group_placement 4
>   number_of_objects 6
>   temp_min_distance_group_placement 26
>   avoid_forest_zone 3
>   terrain_to_place_on GRASS2
> }
> create_object GOLD {
>   number_of_groups 9999
>   number_of_objects 6
>   temp_min_distance_group_placement 24
>     group_placement_radius 2
>     set_tight_grouping
>     set_gaia_object_only
>   min_distance_group_placement 4
>   avoid_forest_zone 3
>   terrain_to_place_on GRASS2
> }
> create_object STONE {
>   number_of_groups 9999
>   number_of_objects 4
>   temp_min_distance_group_placement 24
>     group_placement_radius 2
>     set_tight_grouping
>   set_loose_grouping
>     set_gaia_object_only
>   min_distance_group_placement 4
>   avoid_forest_zone 3
>   terrain_to_place_on GRASS2
> }
> create_object SHEEP {
>   number_of_groups 9999
>   number_of_objects 2
>   set_gaia_object_only
>   temp_min_distance_group_placement 20
>   avoid_forest_zone 2
>   terrain_to_place_on GRASS2
> }
> create_object DEER {
>   number_of_groups 9999
>   number_of_objects 3
>   set_gaia_object_only
>   temp_min_distance_group_placement 21
>   avoid_forest_zone 2
>   terrain_to_place_on GRASS2
> }
> create_object BOAR {
>   number_of_groups 9999
>   number_of_objects 1
>   set_gaia_object_only
>   temp_min_distance_group_placement 24
>   avoid_forest_zone 2
>   terrain_to_place_on GRASS2
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `set_tight grouping` must be one word: `set_tight_grouping`. Cut in two, it is no command, and the setting is lost.

```rms
create_object FORAGE {
    number_of_groups 9999
    group_placement_radius 2
    set_tight_grouping
    set_gaia_object_only
  min_distance_group_placement 4
  number_of_objects 6
  temp_min_distance_group_placement 26
  avoid_forest_zone 3
  terrain_to_place_on GRASS2
}
```

**2.** `set_tight_grouping` and `set_loose_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_tight_grouping`, which stands first; if you want the other, change the word.

```rms
create_object STONE {
  number_of_groups 9999
  number_of_objects 4
  temp_min_distance_group_placement 24
    group_placement_radius 2
    set_tight_grouping
    set_gaia_object_only
  min_distance_group_placement 4
  avoid_forest_zone 3
  terrain_to_place_on GRASS2
}
```

I have read it, not played it: generate it once and look.

---

### 852

> **They ask:** What is wrong in this part of my map?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain SNOW_STRONG {
>   base_terrain GRAVEL
>   land_percent 100
>   number_of_clumps 9320
>   terrain_mask 1
>   height_limits 12 13
> }
> create_terrain SNOW_STRONG {
>   base_terrain WET_GRAVEL
>   land_percent 100
>   number_of_clumps 9320
>   terrain_mask 1
>   height_limits 12 13
> }
> create_terrain SNOW_LIGHT {
>   base_terrain GRAVEL
>   land_percent 100
>   number_of_clumps 9320
>   terrain_mask 1
>   height_limits 10 12
> }
> create_terrain SNOW_LIGHT {
>   base_terrain WET_GRAVEL
>   land_percent 100
>   number_of_clumps 9320
>   terrain_mask 1
>   height_limits 10 12
> }
>
> /* midlands
>
> create_terrain PINE_FOREST {
>   base_terrain DIRT3
>   land_percent 4
>   number_of_clumps 8
>   set_scale_by_groups
>   set_avoid_player_start_areas 15
>   spacing_to_other_terrain_types 5
> }
> ```

**Vitruvius:** The `*/` at the end of this remark is missing, and the remark swallows what comes after it. A later `*/` does not save you, for remarks may stand inside one another, and each needs its own end.

Here it is as it should be:

```rms
/* midlands */
```

The rest of the piece is sound. The game has the last word. I take for granted that `GRAVEL`, `WET_GRAVEL` are defined in a part you did not send.

---

[Next page](wounds_v1_30.md)
