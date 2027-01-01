# Bug and cure: real maps, broken and mended, page 24 of 35

### 681

> **They ask:** Do any of my settings contradict each other?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object LOWLAND_DEER {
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
>   terrain_to_place_on LOW_MAP_BASE_TERRAIN
> }
> create_object LOWLAND_BOAR {
>   number_of_groups 1
>   set_scaling_to_map_size
>   set_gaia_object_only
>   min_distance_group_placement 1
>   temp_min_distance_group_placement 20
>   terrain_to_place_on LOW_MAP_BASE_TERRAIN
> }
> if NOMAD_VERSION
> else
> create_object LOWLAND_PREDATOR {
>   number_of_groups 2
>   set_scaling_to_map_size
>   number_of_objects 1
>   group_variance 2
>   set_loose_grouping
>   set_gaia_object_only
>   temp_min_distance_group_placement 15
>   min_distance_group_placement 1
>   terrain_to_place_on LOW_MAP_BASE_TERRAIN
> }
> endif
> ```

**Vitruvius:** `set_tight_grouping` and `set_loose_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_tight_grouping`, which stands first; if you want the other, change the word.

Put this in its place:

```rms
create_object LOWLAND_DEER {
  number_of_groups 2
  set_scaling_to_map_size
  number_of_objects 2
  group_variance 1
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_group_placement 1
  temp_min_distance_group_placement 15
  terrain_to_place_on LOW_MAP_BASE_TERRAIN
}
```

The rest of the piece is sound. The game has the last word. I take for granted that `LOWLAND_DEER`, `LOW_MAP_BASE_TERRAIN`, `LOWLAND_BOAR`, `LOWLAND_PREDATOR` are defined in a part you did not send.

---

### 682

> **They ask:** Give me a full list of what is broken, and the cure for each.
>
> > *[Map of 3,230 characters, whole in the lesson itself.]*

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** `set_gaia_object_only` is missing. No player can own RELIC, so `set_place_for_every_player` needs it beside it, or nothing is placed.

```rms
create_object RELIC {
  set_place_for_every_player
  number_of_objects 2
  set_gaia_object_only
  min_distance_to_players 4
  max_distance_to_players 6
  set_circular_placement
}
```

**2.** `GOLD` must lie at least 12 tiles from the players and at most 7. No tile does both, so none is placed. The two numbers have changed places.

```rms
create_object GOLD {
  number_of_objects 5
  number_of_groups 2
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 12
  set_circular_placement
  min_distance_group_placement 2
  temp_min_distance_group_placement 6
}
```

**3.** `set_tight_grouping` and `set_loose_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_tight_grouping`, which stands first; if you want the other, change the word.

```rms
create_object STONE {
  number_of_objects 4
  number_of_groups 2
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 12
  set_circular_placement
  min_distance_group_placement 2
  temp_min_distance_group_placement 6
}
```

**4.** `set_tight grouping` must be one word: `set_tight_grouping`. Cut in two, it is no command, and the setting is lost.

```rms
create_object GOLD {
  number_of_objects 4
  number_of_groups 2
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_scaling_to_player_number
  min_distance_to_players 20
  set_circular_placement
  min_distance_group_placement 2
  temp_min_distance_group_placement 20
}
```

I found nothing else wrong in what you sent. I take for granted that `ROCK_KOTH` is defined in a part you did not send.

---

### 683

> **They ask:** The name I defined is not known further down.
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
>   const FOREST_AVOIDANCE 8
>   #const FOREST_ELEVATION 0
>   #const FOREST_IDENTIFICATION 500
>   #const FOREST_ZONE 0
>   #const FOREST_AVOIDANCE 0
> ```

**Vitruvius:** The `#` is missing. Without it `const` is no word of this language, and the name gets no number.

Here it is as it should be:

```rms
#const FOREST_AVOIDANCE 8
```

The rest of the piece is sound. The game has the last word. I take for granted that `OUTSIDE_FOREST` is defined in a part you did not send.

---

### 684

> **They ask:** My map behaves oddly. Is it this part?
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain BASE_FOREST_TRANSITION_A
>     land_percent 4
>     number_of_clumps 128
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

**Vitruvius:** I find no fault in it: every one of the 8 blocks is closed, and every command is spelled rightly and stands where it belongs. I take for granted that `BASE_TERRAIN`, `BASE_FOREST_TRANSITION_A`, `BASE_FOREST_TRANSITION_B`, `BASE_FOREST_BLEND`, `BASE_FOREST` are defined in a part you did not send. Leave it as it is. If something looks odd in the game, tell me what you see and show me the rest.

---

### 685

> **They ask:** My random part has swallowed what comes after it.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object DESERT_TREE_A
> {
>   number_of_objects 1000
>   set_scaling_to_map_size
>   set_gaia_object_only
>   terrain_to_place_on DESERT
>   temp_min_distance_group_placement 1
> }
>
> create_object DESERT_TREE_B
> {
>   number_of_objects 1000
>   set_scaling_to_map_size
>   set_gaia_object_only
>   terrain_to_place_on DIRT2
>   temp_min_distance_group_placement 1
> }
>
> create_object SNOW_PINE_TREE
> {
>   number_of_objects 1000
>   set_scaling_to_map_size
>   set_gaia_object_only
>   terrain_to_place_on SNOW_LEAVES
>   temp_min_distance_group_placement 1
> }
>
> create_object SNOW_TREE_A
> {
>   number_of_objects 1000
>   set_scaling_to_map_size
>   set_gaia_object_only
>   terrain_to_place_on DIRT_SNOW
>   temp_min_distance_group_placement 1
> }
>
> /* stuff in the forest */
>
> create_object RELIC
> {
>   start_random
>     percent_chance   10
>        number_of_objects 5
>     percent_chance   10
>        number_of_objects 6
>     percent_chance   20
>        number_of_objects 7
>     percent_chance   30
>        number_of_objects 8
>     percent_chance   20
>        number_of_objects 9
>     percent_chance   10
>        number_of_objects 10
>   min_distance_to_players 30
>    set_circular_placement
>   temp_min_distance_group_placement 25
> }
> ```

**Vitruvius:** The `end_random` that belongs to `start_random` is gone. Each `start_random` needs one after its last chance.

Here it is as it should be:

```rms
create_object RELIC
{
  start_random
    percent_chance   10
       number_of_objects 5
    percent_chance   10
       number_of_objects 6
    percent_chance   20
       number_of_objects 7
    percent_chance   30
       number_of_objects 8
    percent_chance   20
       number_of_objects 9
    percent_chance   10
       number_of_objects 10
  end_random
  min_distance_to_players 30
   set_circular_placement
  temp_min_distance_group_placement 25
}
```

Nothing else here troubles me. Try it in the game. I take for granted that `DESERT_TREE_A`, `DESERT_TREE_B`, `SNOW_LEAVES`, `SNOW_TREE_A` are defined in a part you did not send.

---

### 686

> **They ask:** Since my last change everyone starts with nothing.
>
> ```rms
> <PLAYER_SETUP>
> random_placement
> ai_info_map_type CUSTOM 0 0 0
> behavior_version 1
>
> /* masking unit line of sight: set to 0 to avoid boar lure interference. */
> if UP_EXTENSION
>   effect_amount SET_ATTRIBUTE MASKING_UNIT ATTR_LINE_OF_SIGHT 0
> endif
>
> if DE_AVAILABLE
>   effect_amount GAIA_SET_ATTRIBUTE DLC_BOULDER_A ATTR_OCCLUSION_MODE 2
>   effect_amount GAIA_SET_ATTRIBUTE DLC_BOULDER_B ATTR_OCCLUSION_MODE 2
>   effect_amount GAIA_SET_ATTRIBUTE DLC_BOULDER_C ATTR_OCCLUSION_MODE 2
> endif
>
> /* =================================================================================================== */
> <LAND_GENERATION>
>
> base_terrain DIRT_FOUNDATION
>
> if ECL_STYLE
>   create_land {
>     terrain_type ICE
>     land_percent 100
>     zone 1
>     land_position 50 50
>     left_border 18
>     top_border 18
>     right_border 18
>     bottom_border 18
>     clumping_factor 1
>   }
>   create_player_lands {
>   land_id 7
>     terrain_type  ICE
>     base_size  16
>     land_percent  34
>     zone   1
>     left_border  5
>     top_border  5
>     right_border  5
>     bottom_border  5
>     clumping_factor  1
>   }
> else
>   create_player_lands {
>   terrain_type  ICE
>   base_size  16
>   land_percent  56
>   zone  1
>   left_border  5
>   top_border  5
>   right_border  5
>   bottom_border  5
>   clumping_factor  1
>   }
> endif
> ```

**Vitruvius:** `land_id` inside `create_player_lands` is the cause. A land with an id no longer counts as the land of a player, so what is placed with `set_place_for_every_player` is not placed, the Town Centers too. Give ids only to lands made with `create_land`.

Mended:

```rms
create_player_lands {
  terrain_type  ICE
  base_size  16
  land_percent  34
  zone   1
  left_border  5
  top_border  5
  right_border  5
  bottom_border  5
  clumping_factor  1
}
```

Everything else may stay as it is. Generate the map and see. I take for granted that `MASKING_UNIT`, `DIRT_FOUNDATION` are defined in a part you did not send.

---

### 687

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> /* ****************************************************** */
> <TERRAIN_GENERATION>
>
> #include_drs F_ColorCorrection.inc
>
>    create_terrain WOODIES
> {
>   min_distance_to_players 12
>    base_terrain DESERT
>   land_percent                   100
>   number_of_clumps               100
>   if AMAZTUN_TINYPFOR2
>   spacing_to_other_terrain_types 8 /* originally 8 */
>   set_avoid_player_start_areas 30
>   else
>   spacing_to_other_terrain_types 11 /* originally 8 */
>   set_avoid_player_start_areas 36
>   endif
> }
>
>    create_terrain WOODIES
> {
>    base_terrain DESERT
>   land_percent                   100
>   number_of_clumps               100
>   if AMAZTUN_TINYPFOR2
>   spacing_to_other_terrain_types 8 /* originally 8 */
>   set_avoid_player_start_areas 30
>   else
>   spacing_to_other_terrain_types 11 // originally 8
>   set_avoid_player_start_areas 36
>   endif
> }
>
>    create_terrain WOODIES
> {
>    base_terrain DESERT
>   land_percent                   100
>   number_of_clumps               100
>   if AMAZTUN_TINYPFOR2
>   spacing_to_other_terrain_types 8 /* originally 8 */
>   set_avoid_player_start_areas 30
>   else
>   spacing_to_other_terrain_types 11 /* originally 8 */
>   set_avoid_player_start_areas 36
>   endif
> }
>
>    create_terrain WOODIES
> {
>    base_terrain DESERT
>   land_percent                   100
>   number_of_clumps               100
>   if AMAZTUN_TINYPFOR2
>   spacing_to_other_terrain_types 8 /* originally 8 */
>   set_avoid_player_start_areas 30
>   else
>   spacing_to_other_terrain_types 11 /* originally 8 */
>   set_avoid_player_start_areas 36
>   endif
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** In `create_terrain WOODIES` stands `min_distance_to_players 12`, a word for `create_object`. `create_terrain` does not know it.

```rms
create_terrain WOODIES
{
   base_terrain DESERT
  land_percent                   100
  number_of_clumps               100
  if AMAZTUN_TINYPFOR2
  spacing_to_other_terrain_types 8 /* originally 8 */
  set_avoid_player_start_areas 30
  else
  spacing_to_other_terrain_types 11 /* originally 8 */
  set_avoid_player_start_areas 36
  endif
}
```

**2.** `//` begins no remark in a map script, though it does in many languages. The game reads these words as commands. Remarks stand between `/*` and `*/`.

```rms
/* originally 8 */
```

Nothing else here troubles me. Try it in the game.

---

### 688

> **They ask:** Something in here is broken.
>
> > *[Map of 3,349 characters, whole in the lesson itself.]*

**Vitruvius:** `#const` takes no `=`. Only spaces stand between the name and its number.

The piece mended:

```rms
#const KERICEK 59
```

I found nothing else wrong in what you sent.

---

### 689

> **They ask:** Only the wrong line and the right one, please.
>
> > *[Map of 3,252 characters, whole in the lesson itself.]*

**Vitruvius:** Wrong:

```rms
set_gaia_object_only          /*Required for gaia objects placed per-player */
```

Right:

```rms
set_gaia_object_only          /* Required for gaia objects placed per-player */
```

`/*` sticks to the word behind it. The game splits the script at spaces, so it does not see the mark, and reads your remark as commands.

---

### 690

> **They ask:** My random part has swallowed what comes after it.
>
> > *[Map of 4,600 characters, whole in the lesson itself.]*

**Vitruvius:** `start_random` is opened and never closed: `end_random` is missing. Without it the lots do not end where you meant.

So it should stand:

```rms
start_random
  percent_chance 25 #define WATER_GENERATION_A
  percent_chance 25 #define WATER_GENERATION_B
  percent_chance 25 #define WATER_GENERATION_C
  percent_chance 25 #define WATER_GENERATION_D
end_random
```

The rest of the piece is sound. The game has the last word. I take for granted that `BASE_TERRAIN`, `COASTAL_TERRAIN`, `BEACH_TERRAIN` are defined in a part you did not send.

---

### 691

> **They ask:** I made a mess of this. What must I change?
>
> > *[Map of 3,213 characters, whole in the lesson itself.]*

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** A `}` has been lost at the end of `create_terrain DLC_NEWSHALLOW`. Every `{` needs its partner, and here the next command begins while the block is still open.

```rms
create_terrain DLC_NEWSHALLOW {
  base_terrain DLC_BEACH4
  land_percent 100
  number_of_clumps 9320
  spacing_to_other_terrain_types 3
}
```

**2.** The block of `create_terrain DLC_WATER4` is closed one line too early, and `terrain_mask 1` is left outside. A setting counts only between the braces.

```rms
create_terrain DLC_WATER4 {
  base_terrain DEEP_WATER
  land_percent 100
  number_of_clumps 9320
  spacing_to_other_terrain_types 1
  terrain_mask 1
}
```

The rest is in order. I take for granted that `WET_SAND`, `OAK_BUSH_FOREST`, `UNDERBURSH_JUNGLE` are defined in a part you did not send.

---

### 692

> **They ask:** Is my random number written correctly?
>
> ```rms
> <OBJECTS_GENERATION>
> /* extra stone */
> create_object STONE {
>     number_of_groups 9320
>   number_of_objects 3
>     group_placement_radius 1
>     set_tight_grouping
>     set_gaia_object_only
>   min_distance_to_players 36
>   set_circular_placement
>   min_distance_group_placement 4
>   temp_min_distance_group_placement 54
>   avoid_forest_zone 1
> }
>
> /* extra animals  */
> create_object SHEEP {
>   number_of_groups 9320
>   set_gaia_object_only
>   min_distance_group_placement 4
>   temp_min_distance_group_placement 32
>   min_distance_to_players 40
>   set_circular_placement
> }
> create_object DEER {
>   number_of_groups 9320
>   number_of_objects rnd(2, 5)
>   group_variance 2
>   set_gaia_object_only
>   min_distance_group_placement 4
>   temp_min_distance_group_placement 25
>   min_distance_to_players 31
>   set_circular_placement
> }
> create_object BOAR {
>   number_of_groups 9320
>   set_gaia_object_only
>   min_distance_group_placement 4
>   temp_min_distance_group_placement 49
>   min_distance_to_players 40
>   set_circular_placement
> }
>
> create_object WOLF {
>   number_of_groups 9320
>   set_loose_grouping
>   number_of_objects 1
>   set_gaia_object_only
>   min_distance_group_placement 4
>   temp_min_distance_group_placement 32
>   min_distance_to_players 40
>   set_circular_placement
> }
> ```

**Vitruvius:** The game splits the script at every space, so `rnd(2, 5)` falls in two. Write it in one piece: `rnd(2,5)`.

So it should stand:

```rms
create_object DEER {
  number_of_groups 9320
  number_of_objects rnd(2,5)
  group_variance 2
  set_gaia_object_only
  min_distance_group_placement 4
  temp_min_distance_group_placement 25
  min_distance_to_players 31
  set_circular_placement
}
```

The rest is in order.

---

### 693

> **They ask:** Find the bug in this.
>
> ```rms
> <LAND_GENERATION>
> create_player_lands
> {
>   terrain_type                     DIRT
>
> /* The amount of land used is random. */
> start_random
>  percent_chance 25
>   land_percent                     85
>  percent_chance 25
>   land_percent                     88
>  percent_chance 25
>   land_percent                     91
>  percent_chance 25
>   land_percent         94
> end_random
>
> base_size                         8
> border_fuzziness                 15
> zone                             1
> other_zone_avoidance_distance    7
> clumping_factor                 15
> }
>
> /* ****************************************************** */
> <TERRAIN_GENERATION>
>
> /* PRIMARY FOREST */
>
> create_terrain PALM_DESERT
> {
>   base_terrain                   DIRT
>   spacing_to_other_terrain_types 5
>   land_percent                   8
>   number_of_clumps               10
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> ```

**Vitruvius:** This piece is sound: every one of the 2 blocks is closed and the lots are closed and make a full hundred, and every command is spelled rightly and stands where it belongs. If the map still misbehaves, the cause lies in another part: send me that one too.

---

### 694

> **They ask:** Something in here is broken.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object MRJAYAVIRA
> {
>    number_of_objects 1
>    set_place_for_every_player
>    min_distance_to_players 0
>    max_distance_to_players 3
>
>   if MAJAPAHIT_ST_DISTANCE
>    min_distance_group_placement 20
>   elseif MAJAPAHIT_CL_DISTANCE
>    min_distance_group_placement 10
>   endif
>
> }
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
> /* castle in the center */
>
> #const BLANKOBJECT 647
>
> create_object BLANKOBJECT
> {
>   number_of_objects 1
>   number_of_groups 9999
>   set_gaia_object_only
>   terrain_to_place_on DLC_DESRTGRAVEL
>   actor_area 1795
>   actor_area_radius 6
>   temp_min_distance_group_placement 2
> }
> ```

**Vitruvius:** `DLC_DESRTGRAVEL` is a slip for `DLC_DESERTGRAVEL`. Names must be right to the last letter, and the game gives no warning.

The piece mended:

```rms
create_object BLANKOBJECT
{
  number_of_objects 1
  number_of_groups 9999
  set_gaia_object_only
  terrain_to_place_on DLC_DESERTGRAVEL
  actor_area 1795
  actor_area_radius 6
  temp_min_distance_group_placement 2
}
```

Everything else may stay as it is. Generate the map and see. I take for granted that `MRJAYAVIRA` is defined in a part you did not send.

---

### 695

> **They ask:** Just show me the faulty line and its cure.
>
> > *[Map of 3,797 characters, whole in the lesson itself.]*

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

### 696

> **They ask:** Give me a full list of what is broken, and the cure for each.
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
>     #const EW_REVEALER = 851 /* ES Flag */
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
>   land_id 5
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
>   number_of_tiles 400
> min_placement_distance 20
> }
>
> /* =================================================================================================== */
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

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** `#const` takes no `=`. Only spaces stand between the name and its number.

```rms
#const EW_REVEALER 851 /* ES Flag */
```

**2.** You gave the lands of the players a `land_id`. That cuts the tie between land and player, and `set_place_for_every_player` finds nobody. Take the line out.

```rms
create_player_lands {
terrain_type GRASS
number_of_tiles 1436
base_size 16
}
```

**3.** `land_percent` and `number_of_tiles` exclude each other, and `create_land` has both. Keep one. I kept the percentage, for that grows with the size of the map.

```rms
create_land {
terrain_type DLC_CRACKED
land_percent 1
min_placement_distance 20
}
```

**4.** The heading `<ELEVATION_GENERATION>` is missing before `create_elevation 5`. Each command belongs to its section, and without the heading this one stands in the section above.

```rms
<ELEVATION_GENERATION>

create_elevation 5 {
  base_terrain GRASS2
  if TINY_MAP number_of_tiles 3500
  elseif SMALL_MAP number_of_tiles 5200
  elseif MEDIUM_MAP number_of_tiles 7000
  elseif LARGE_MAP number_of_tiles 10000
  elseif HUGE_MAP number_of_tiles 12000
  elseif GIGANTIC_MAP number_of_tiles 14500
  elseif LUDIKRIS_MAP number_of_tiles 57500
  endif
  number_of_clumps 15
  set_scale_by_groups
  enable_balanced_elevation
}
```

I found nothing else wrong in what you sent. I take for granted that `LAZY_VILLAGER` is defined in a part you did not send.

---

### 697

> **They ask:** Read this and tell me what the game will stumble over.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object FORAGE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 38
>   max_distance_to_players 38
>   resource_delta -25
> }
> create_object GOLD
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 39
>   max_distance_to_players 39
>   resource_delta -700
> }
> create_object STONE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_scaling_to_map_size
>   min_distance_to_players 40
>   max_distance_to_players 40
>   resource_delta -250
> }
> create_object REED_TREE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 41
>   max_distance_to_players 41
>   resource_delta 50
> }
> ```

**Vitruvius:** For things that belong to nobody, such as STONE, `set_place_for_every_player` works only together with `set_gaia_object_only`. That line is gone.

Here it is as it should be:

```rms
create_object STONE
{
  number_of_objects 9320
  set_place_for_every_player
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 40
  max_distance_to_players 40
  resource_delta -250
}
```

The rest of the piece is sound. The game has the last word. I take for granted that `REED_TREE` is defined in a part you did not send.

---

### 698

> **They ask:** check this please
>
> ```rms
> <OBJECTS_GENERATION>
> create_object FORAGE
> {
>   number_of_objects 4
>   group_variance 3
>   number_of_groups 250
>   set_scaling_to_map_size
>   terrain_to_place_on LEAVES
>   temp_min_distance_group_placement 14
> }
> create_object FORAGE
> {
>   number_of_objects 4
>   group_variance 3
>   number_of_groups 250
>   set_scaling_to_map_size
>   terrain_to_place_on SNOW_LEAVES
>   temp_min_distance_group_placement 14
> }
> create_object ORANGE_BUSH
> {
>   number_of_objects 4
>   group_variance 3
>   number_of_groups 250
>   set_scaling_to_map_size
>   terrain_to_place_on DESERT
>   temp_min_distance_group_placement 14
> }
>
> create_object GOLD
> {
>   number_of_objects 1
>   number_of_groups 250
>   set_scaling_to_map_size
>   temp_min_distance_group_placement 15
> }
>
> create_object STONE
> {
>   number_of_objects 1
>   number_of_groups 250
>   set_scaling_to_map_size
>   temp_min_distance_group_placement 19
> }
>
> create_object SHEEP
> {
>   number_of_objects 3
>   number_of_groups 6
>   group_variance 1
>   set_scaling_to_map_size
>   set_gaia_object_only
>   terrain_to_place_on GRASS
>   temp_min_distance_group_placement 15
>   set_loose_grouping
> }
>
> create_object TURKEY
> {
>   number_of_objects 3
>   number_of_groups 6
>   group_variance 1
>   set_scaling_to_map_size
>   set_gaia_object_only
>   terrain_to_place_on GRASS
>   temp_min_distance_group_placement 15
>   set_loose_grouping
> }
> create_object COW
> {
>   number_of_objects 3
>   number_of_groups 5
>   group_variance 1
>   set_scaling_to_map_size
>   set_gaia_object_only
>   terrain_to_place_on DIRT_SNOW
>   temp_min_distance_group_placement 15
>   set_loose_grouping
> }
> create_object GOAT
> {
>   number_of_objects 3
>   number_of_groups 6
>   group_variance 1
>   set_scaling_to_map_size
>   set_gaia_object_only
>   terrain_to_place_on DIRT2
>   temp_min_distance_group_placement 15
>   set_loose_grouping
> }
>
> create_object SEA_ROCKS_1
> {
>   number_of_objects 25
>   set_scaling_to_map_size
>   terrain_to_place_on SHALLOW
>   temp_min_distance_group_placement 0
> }
>
> create_object SEA_ROCKS_2
> {
>   number_of_objects 10
>   set_scaling_to_map_size
>   terrain_to_place_on SHALLOW
>   temp_min_distance_group_placement 7
> }
>
> create_object SHIPWRECK
> {
>   number_of_objects 5
>   set_scaling_to_map_size
>   terrain_to_place_on SHALLOW
>   min_distance_to_players 6
>    set_circular_placement
>   temp_min_distance_group_placement 20
> }
> }
>
> create_object SHIPWRECK2
> {
>   number_of_objects 5
>   set_scaling_to_map_size
>   terrain_to_place_on SHALLOW
>   min_distance_to_players 6
>    set_circular_placement
>   temp_min_distance_group_placement 20
> }
> ```

**Vitruvius:** There is one `}` too many: the block of `create_object SHIPWRECK` is already closed when it comes.

So it should stand:

```rms
create_object SHIPWRECK
{
  number_of_objects 5
  set_scaling_to_map_size
  terrain_to_place_on SHALLOW
  min_distance_to_players 6
   set_circular_placement
  temp_min_distance_group_placement 20
}
```

The rest of the piece is sound. The game has the last word. I take for granted that `SNOW_LEAVES`, `ORANGE_BUSH`, `COW`, `GOAT` are defined in a part you did not send.

---

### 699

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <TERRAIN_GENERATION>
> /* generate black-forest-like conditions */
> create_terrain FOREST_A
> {
>   base_terrain LAND_A
>   spacing_to_other_terrain_types 0
>   land_percent 100
>   number_of_clumps
>   set_avoid_player_start_areas 17
>   set_scale_by_groups
> }
>
> /* primary clearings */
> create_terrain LAND_A
> {
>   base_terrain FOREST_A
>   spacing_to_other_terrain_types 0
>   start_random
>     percent_chance 20  land_percent 25
>     percent_chance 20  land_percent 27
>     percent_chance 20  land_percent 29
>     percent_chance 20  land_percent 31
>     percent_chance 20  land_percent 33
>   number_of_clumps 11
>   set_scale_by_groups
> }
>
> /* re-fill some forest */
> create_terrain FOREST_A
> {
>   base_terrain LAND_A
>   spacing_to_other_terrain_types 3
>   land_percent 10
>   start_random
>     percent_chance 35  number_of_clumps 8
>     percent_chance 15  number_of_clumps 10
>     percent_chance 30  number_of_clumps 12
>     percent_chance 30  number_of_clumps 14
>     percent_chance 15  number_of_clumps 16
>     percent_chance 5  number_of_clumps 18
>   end_random
>   set_avoid_player_start_areas 17
>   set_scale_by_groups
> }
>
> /* more clearings */
> create_terrain LAND_A
> {
>   base_terrain FOREST_A
>   spacing_to_other_terrain_types 0
>   land_percent 110
>   number_of_clumps 11
>   set_scale_by_groups
> }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** `number_of_clumps` stands there without its number. It needs one. Which you had, I cannot see; I wrote 9320, so change it if you meant another.

```rms
create_terrain FOREST_A
{
  base_terrain LAND_A
  spacing_to_other_terrain_types 0
  land_percent 100
  number_of_clumps 9320
  set_avoid_player_start_areas 17
  set_scale_by_groups
}
```

**2.** The `end_random` that belongs to `start_random` is gone. Each `start_random` needs one after its last chance.

```rms
create_terrain LAND_A
{
  base_terrain FOREST_A
  spacing_to_other_terrain_types 0
  start_random
    percent_chance 20  land_percent 25
    percent_chance 20  land_percent 27
    percent_chance 20  land_percent 29
    percent_chance 20  land_percent 31
    percent_chance 20  land_percent 33
  end_random
  number_of_clumps 11
  set_scale_by_groups
}
```

**3.** The chances add up to 130. Only the first 99 count, so what stands last is drawn less often than you wrote, or never. Together they should make 100, so I lowered the first of them.

```rms
create_terrain FOREST_A
{
  base_terrain LAND_A
  spacing_to_other_terrain_types 3
  land_percent 10
  start_random
    percent_chance 5  number_of_clumps 8
    percent_chance 15  number_of_clumps 10
    percent_chance 30  number_of_clumps 12
    percent_chance 30  number_of_clumps 14
    percent_chance 15  number_of_clumps 16
    percent_chance 5  number_of_clumps 18
  end_random
  set_avoid_player_start_areas 17
  set_scale_by_groups
}
```

**4.** `land_percent 110` is more than the whole map. The value goes from 0 to 100. I suppose a zero slipped in, and wrote 11; look whether that is what you wanted.

```rms
create_terrain LAND_A
{
  base_terrain FOREST_A
  spacing_to_other_terrain_types 0
  land_percent 11
  number_of_clumps 11
  set_scale_by_groups
}
```

The rest of the piece is sound. The game has the last word. I take for granted that `FOREST_A`, `LAND_A` are defined in a part you did not send.

---

### 700

> **They ask:** Read this and tell me what the game will stumble over.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object SIEGE_WORKSHOP
> {
>   number_of_objects 1
>   set_gaia_object_only
>   actor_area_to_place_in 952
>   min_distance_group_placement 2
> }
>
> create_object FLOWERS_1
> {
>   number_of_objects 1
>   number_of_groups 1
>   set_gaia_object_only
>   actor_area_to_place_in 952
> }
>
> create_object FLOWERS_2
> {
>   number_of_objects 1
>   number_of_groups 1
>   set_gaia_object_only
>   actor_area_to_place_in 952
> }
>
> create_object FLOWERS_3
> {
>   land_percent 10
>   number_of_objects 1
>   number_of_groups 2
>   set_gaia_object_only
>   actor_area_to_place_in 952
> }
>
> create_object FIRE_TOWER
> {
>   number_of_objects 1
>   number_of_groups 3
>   set_gaia_object_only
>   actor_area_to_place_in 953
>   temp_min_distance_group_placement 6
> }
>
> create_object STRANGETRADE
> {
>   number_of_objects 1
>   number_of_groups 1
>   set_gaia_object_only
>   actor_area_to_place_in 953
> }
>
> create_object MRLEGGO
> {
>   number_of_objects 6
>   number_of_groups 4
>   set_gaia_object_only
>   actor_area_to_place_in 953
>   temp_min_distance_group_placement 6
>   set_gaia_unconvertible
> }
>
> create_object MRCENTUR
> {
>   number_of_objects 2
>   number_of_groups 3
>   set_gaia_object_only
>   actor_area_to_place_in 953
>   temp_min_distance_group_placement 6
>   set_gaia_unconvertible
> }
> ```

**Vitruvius:** `land_percent 10` has no meaning inside `create_object`. It belongs in `create_land` or `create_terrain`. Here the game passes over it, so I took it out.

The piece mended:

```rms
create_object FLOWERS_3
{
  number_of_objects 1
  number_of_groups 2
  set_gaia_object_only
  actor_area_to_place_in 952
}
```

I have read it, not played it: generate it once and look. I take for granted that `STRANGETRADE`, `MRLEGGO`, `MRCENTUR` are defined in a part you did not send.

---

### 701

> **They ask:** It works on some settings and not on others.
>
> > *[Map of 3,378 characters, whole in the lesson itself.]*

**Vitruvius:** The `endif` that belongs to `if TINY_MAP` is gone. Each `if` needs one, however many `elseif` stand between.

Mended:

```rms
create_terrain SAVANNAH
endif
{
if SAVCA
  base_terrain SAVANNAH
elseif POUST
  base_terrain DIRT4
endif
  land_percent                   100
  number_of_clumps               1000
if TINY_MAP
  spacing_to_other_terrain_types 14
elseif SMALL_MAP
  spacing_to_other_terrain_types 14
elseif MEDIUM_MAP
  spacing_to_other_terrain_types 24
else
  spacing_to_other_terrain_types 24
endif
  set_avoid_player_start_areas
}
```

I have read it, not played it: generate it once and look. I take for granted that `DIRT4`, `SAVANNAH`, `DRAGONFOREST` are defined in a part you did not send.

---

### 702

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> <CLIFF_GENERATION>
> min_distance_cliffs 0
> min_terrain_distance 0
> cliff_type CT_DESERT
>
> /* =================================================================================================== */
> <TERRAIN_GENERATION>
>
> /* Covers the ice lands with desert terrain. */
> create_terrain DESERT {
>   base_terrain ICE
>   land_percent 100
>   number_of_clumps 99999
> }
>
> if ECL_STYLE
> /* Extra Forests */
> create_terrain LEAVES {
>   base_terrain DESERT
>   number_of_tiles 200
>   number_of_clumps 2
>   spacing_to_other_terrain_types 10
>   clumping_factor 25
>   set_avoid_player_start_areas 15
> }
>
> create_terrain PALM_DESERT {
>   base_terrain LEAVES
>   land_percent 100
>   number_of_clumps
>   spacing_to_other_terrain_types 0
> }
>
> create_terrain LEAVES {
>   base_terrain DSERT
>   number_of_tiles 200
>   number_of_clumps 2
>   set_scale_by_groups
>   spacing_to_other_terrain_types 10
>   clumping_factor 25
>   set_avoid_player_start_areas 15
> }
>
> create_terrain PALM_DESERT {
>   base_terrain LEAVES
>   land_percent 100
>   number_of_clumps 99999
>   spacing_to_other_terrain_types 0
> }
>
> create_terrain LEAVES {
>   base_terrain DESERT
>   number_of_tiles 200
>   number_of_clumps 2
>   set_scale_by_groups
>   spacing_to_other_terrain_types 10
>   clumping_factor 25
>   set_avoid_player_start_areas 15
> }
>
> create_terrain PALM_DESERT {
>   base_terrain LEAVES
>   land_percent 100
>   number_of_clumps 99999
>   spacing_to_other_terrain_types 0
> }
>
> create_terrain PALM_DESERT {
>   base_terrain LEAVES
>   land_percent 100
>   Number_of_clumps 99999
>   spacing_to_other_terrain_types 0
> }
>
> /* Adds wood on player lands. */
> create_terrain PALM_DESERT {
>   base_terrain DESERT
>   land_percent 2
>   number_of_clumps 4
>   clumping_factor 25
>   set_scale_by_groups
>   spacing_to_other_terrain_types 3
>   set_avoid_player_start_areas 15
>
> /* end extra forests */
> endif
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** `number_of_clumps` stands there without its number. It needs one. Which you had, I cannot see; I wrote 99999, so change it if you meant another.

```rms
create_terrain PALM_DESERT {
  base_terrain LEAVES
  land_percent 100
  number_of_clumps 99999
  spacing_to_other_terrain_types 0
}
```

**2.** `DSERT` is a slip for `DESERT`. Names must be right to the last letter, and the game gives no warning.

```rms
create_terrain LEAVES {
  base_terrain DESERT
  number_of_tiles 200
  number_of_clumps 2
  set_scale_by_groups
  spacing_to_other_terrain_types 10
  clumping_factor 25
  set_avoid_player_start_areas 15
}
```

**3.** `Number_of_clumps` has capitals, and this language tells large letters from small ones. Commands are written small: `number_of_clumps`.

```rms
create_terrain PALM_DESERT {
  base_terrain LEAVES
  land_percent 100
  number_of_clumps 99999
  spacing_to_other_terrain_types 0
}
```

**4.** The block of `create_terrain PALM_DESERT` is opened and never closed: its `}` is missing. What follows is then read as if it still belonged to that block.

```rms
create_terrain PALM_DESERT {
  base_terrain DESERT
  land_percent 2
  number_of_clumps 4
  clumping_factor 25
  set_scale_by_groups
  spacing_to_other_terrain_types 3
  set_avoid_player_start_areas 15
}
```

I have read it, not played it: generate it once and look.

---

### 703

> **They ask:** Can you mend this?
>
> ```rms
> <TERRAIN_GENERATION>
>    create_terrain LAYER_C
> {
>    base_terrain LAYER_F
>   land_percent                   100
>   number_of_clumps               1000
> }
>
>    create_terrain LAYER_C
> {
>    base_terrain LAYER_F
>   land_percent                   100
>   number_of_clumps               1000
> }
>
>    create_terrain LAYER_C
> {
>    base_terrain LAYER_F
>   land_percent                   100
>   number_of_clumps               1000
> }
>
>    create_terrain LAYER_C
> {
>    base_terrain LAYER_B
>   land_percent                   100
>   number_of_clumps               1000
> }
>
> create_terrain LAYER_B
> {
>    base_terrain       LAYER_C
>   spacing_to_other_terrain_types 1
>   land_percent                   3
>   number_of_tiles 900
>   number_of_clumps               26
>   terrain_mask 2
> }
>
> create_terrain LAYER_B
> {
>    base_terrain       LAYER_C
>   spacing_to_other_terrain_types 1
>   land_percent                   2
>   number_of_clumps               40
>   terrain_mask 2
> }
> ```

**Vitruvius:** `land_percent` and `number_of_tiles` exclude each other, and `create_terrain LAYER_B` has both. Keep one. I kept the percentage, for that grows with the size of the map.

Put this in its place:

```rms
create_terrain LAYER_B
{
   base_terrain       LAYER_C
  spacing_to_other_terrain_types 1
  land_percent                   3
  number_of_clumps               26
  terrain_mask 2
}
```

The rest is in order.

---

### 704

> **They ask:** Does this hold together?
>
> ```rms
> <OBJECTS_GENERATION>
> if REGICIDE
>
> create_object VILLAGER
> {
> number_of_objects 7
> set_place_for_every_player
> min_distance_to_players 6
> max_distance_to_players 7
> }
>
> create_object KING
> {
> set_place_for_every_player
> min_distance_to_players 6
> max_distance_to_players 7
> }
>
> create_object CASTLE
> {
> set_place_for_every_player
> min_distance_to_players 10
> max_distance_to_players 11
> }
>
> endif
>
> create_object TURKEY
> {
> number_of_objects 4
> set_loose_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players    9
> max_distance_to_players    11
> }
>
> create_object TURKEY
> {
> number_of_objects 2
> number_of_groups 2
> set_loose_grouping
> set_gaia_object_only
> set_place_for_every_player
> temp_min_distance_group_placement 8
> min_distance_to_players    14
> max_distance_to_players    23
> }
>
> create_object JAVELINA
> {
> number_of_objects 1
> set_place_for_every_player
> set_gaia_object_only
> min_distance_to_players 16
> max_distance_to_players 20
> }
> ```

**Vitruvius:** I find no fault in it: every one of the 6 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. Whether it plays well is another question, and that one the game must answer.

---

### 705

> **They ask:** Debug this piece of a random map script.
>
> ```rms
> <ELEVATION_GENERATION>
> create_elevation 7                 /* Sets max height allowed in create_elevation (0-16) */
> {
>   base_terrain         CLIFF_TILE    /* Terrain type to apply elevation */
>   set_scale_by_size              /* Scales tile count by map size */
>   number_of_tiles       2048      /* Amount of elevated tiles */
>   number_of_clumps       (LENGTH / 2 )  /* Amount of hills LENGTH divided by 2 */
>   enable_balanced_elevation          /* To keep elevation balanced across entirety of map */
> }
>
> /* CLIFF_GENERATION: Create cliffs */
> <CLIFF_GENERATION>
> min_number_of_cliffs    (LENGTH / 10)
> max_number_of_cliffs     (LENGTH / 8)
> min_length_of_cliff       3        /* Minimum length of a cliff */
> max_length_of_cliff       24        /* Maximum length of a cliff */
> cliff_curliness         40        /* Curliness of cliffs (0-100) */
> min_distance_cliffs       2        /* Minimum distance between cliffs */
> min_terrain_distance       1        /* Minimum distance between cliffs and water */
>
> /* TERRAIN_GENERATION: Replace terrains with other terrains */
> <TERRAIN_GENERATION>
> /* Color correction selection - Based upon Biome selected prior */
> if PH_ALPINE        color_correction  CC_WINTER
> elseif PH_ALPINE_B      color_correction  CC_WINTER
> elseif PH_SPRING      color_correction  CC_SPRING
> elseif PH_SPRING_B      color_correction  CC_SPRING
> else if PH_SPRING_C      color_correction  CC_SPRING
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
> /* Covering CLIFF_TILE terrain with seasonal base terrain */
> create_terrain LAYER_A
> {
> base_terrain             CLIFF_TILE    /* Terrain type to create new terrain from */
> land_percent             100        /* How much LAYER_A is present on terrain in percent */
> number_of_clumps           9001      /* Number of clumps to be created */
> set_scale_by_groups                  /* Scale clumps by map size */
> }
> ```

**Vitruvius:** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

Put this in its place:

```rms
if PH_ALPINE        color_correction  CC_WINTER
elseif PH_ALPINE_B      color_correction  CC_WINTER
elseif PH_SPRING      color_correction  CC_SPRING
elseif PH_SPRING_B      color_correction  CC_SPRING
elseif PH_SPRING_C      color_correction  CC_SPRING
elseif PH_MEDISOUTH      color_correction  CC_SUMMER
elseif PH_TROPHICALSOUTH  color_correction  CC_RAINFOREST
elseif PH_TROPHICALSOUTH_B  color_correction  CC_RAINFOREST
elseif PH_TROPHICALEAST    color_correction  CC_JUNGLE
elseif PH_ASIAN       color_correction  CC_SUMMER
elseif PH_ASIAN_B      color_correction  CC_STEPPES
elseif PH_AUTUMN      color_correction  CC_AUTUMN
elseif PH_AUTUMN_B      color_correction  CC_AUTUMN
elseif PH_FROZEN      color_correction  CC_ARCTIC
else
endif
```

Nothing else here troubles me. Try it in the game. I take for granted that `CLIFF_TILE` is defined in a part you did not send.

---

### 706

> **They ask:** My WOLF never appears, and the block looks right to me.
>
> ```rms
> <OBJECTS_GENERATION>
>   create_object BOAR
>   {
>     number_of_objects 2
>     set_gaia_object_only
>     set_place_for_every_player
>     min_distance_to_players 12
>     max_distance_to_players 16
>     min_distance_group_placement 8
>   }
>   create_object BOAR
>   {
>     number_of_objects 1
>     set_gaia_object_only
>     set_place_for_every_player
>     min_distance_to_players 16
>     max_distance_to_players 20
>     min_distance_group_placement 8
>   }
>
>   create_object WOLF
>   {
>     number_of_objects 1
>     set_gaia_object_only
>     set_place_for_every_player
>     min_distance_to_players 32
>     max_distance_to_players 24
>   }
>
>   create_object SHORE_FISH
>   {
>     number_of_objects 100
>     set_gaia_object_only
>     set_scaling_to_map_size
>     min_distance_group_placement 3
>     terrain_to_place_on  MED_WATER
>   }
>   create_object SHORE_FISH
>   {
>     number_of_objects 100
>     set_gaia_object_only
>     set_scaling_to_map_size
>     min_distance_group_placement 3
>     terrain_to_place_on  DEEP_WATER
>   }
>
>   create_object HAWK
>   {
>     number_of_objects 4
>     set_gaia_object_only
>     set_scaling_to_map_size
>   }
>
>   create_object RELIC
>   {
>     number_of_objects 1
>     set_gaia_object_only
>     set_place_for_every_player
>     min_distance_to_players 16
>     max_distance_to_players 18
>   }
>
>   create_object SCOUT
>   {
>     number_of_objects 1
>     set_place_for_every_player
>     min_distance_to_players 7
>     max_distance_to_players 9
>   }
>
> <CONNECTION_GENERATION>
>   create_connect_all_players_land
>   {
>     replace_terrain BEACH DESERT
>     replace_terrain MED_WATER DESERT
>     replace_terrain DEEP_WATER DESERT
>     terrain_cost MED_WATER 1
>     terrain_cost DEEP_WATER 10
>
>     if TINY_MAP
>       terrain_size MED_WATER 6 1
>       terrain_size DEEP_WATER 6 1
>     elseif SMALL_MAP
>       terrain_size MED_WATER 6 1
>       terrain_size DEEP_WATER 6 1
>     elseif MEDIUM_MAP
>       terrain_size MED_WATER 6 1
>       terrain_size DEEP_WATER 6 1
>     else
>       terrain_size MED_WATER 6 1
>       terrain_size DEEP_WATER 6 1
>     endif
>   }
> ```

**Vitruvius:** In `create_object WOLF` the least distance, 32, is greater than the greatest, 24. The game finds no such place and lays nothing, without a word.

Here it is as it should be:

```rms
create_object WOLF
{
  number_of_objects 1
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 24
  max_distance_to_players 32
}
```

The rest is in order.

---

### 707

> **They ask:** Give me a full list of what is broken, and the cure for each.
>
> ```rms
> <OBJECTS_GENERATION>
> #const FLAME2 1334
> #const FLAME3 1335
> const FLAME4 1336
>
> create_object METEOR {
>   number_of_objects 5
>   place_on_specific_land_id 2
>   find_closest
> }
>
> create_object SEA_ROCKS_1 {
>   number_of_objects 50
>   set_scaling_to_map_size
>   terrain_to_place_on DLC_BLACK
> }
> create_object SEA_ROCKS_1 {
>   number_of_objects 50
>   set_scaling_to_map_size
>   terrain_to_place_on DLC_BLACK
> }
> create_object SEA_ROCKS_2 {
>   number_of_objects 15
>   set_scaling_to_map_size
>   terrain_to_place_on DLC_BLACK
> }
>
> create_object SMOKE {
>   number_of_objects 8
>   set_scaling_to_map_size
>   terrain_to_place_on DLC_BLACK
>   place_on_specific_land_id 2
>   if TINY_MAP      max_distance_to_players 10
>   elseif SMALL_MAP  max_distance_to_players 12
>   elseif MEDIUM_MAP  max_distance_to_players 15
>   elseif LARGE_MAP  max_distance_to_players 18
>   elseif HUGE_MAP    max_distance_to_players 19
>   elseif GIGANTIC_MAP  max_distance_to_players 20
>   elseif LUDIKRIS_MAP  max_distance_to_players 30
>   endif
>   set_circular_placement
>   actor_area 666
>   actor_area_radius 1
> }
>
> create_object FLAME4 {
>   number_of_objects 10
>   set_scaling_to_map_size
>   terrain_to_place_on DLC_BLACK
>   avoid_actor_area 666
> }
> create_object FLAME3 {
>   number_of_objects 10
>   set_scaling_to_map_size
>   terrain_to_place_on DLC_BLACK
>   avoid_actor_area 666
> }
> create_object FLAME2 {
>   number_of_objects 10
>   set_scaling_to_map_size
>   terrain_to_place_on DLC_BLACK
>   avoid_actor_area 666
> }
> create_object FLAME1 {
>   number_of_objects 10
>   set_scaling_to_map_size
>   terrain_to_place_on DLC_BLACK
>   avoid_actor_area 666
> }
>
> // starting objects
>
> create_object TOWN_CENTER {
>   set_place_for_every_player
>   max_distance_to_players 0
> }
>
> /* not using a wall for now */
> /*
> create_object PALISADE_WALL {
>   set_place_for_every_player
>   min_distance_to_players 15
>   max_distance_to_players 15
> }
> */
>
> create_object VILLAGER {
>   set_place_for_every_player
>   min_distance_to_players 7
>   max_distance_to_players 5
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

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** The `#` is missing. Without it `const` is no word of this language, and the name gets no number.

```rms
#const FLAME4 1336
```

**2.** That is a remark as C or XS writes it. Here only `/* ... */` is one, with spaces inside the marks.

```rms
/* starting objects */
```

**3.** `VILLAGER` must lie at least 7 tiles from the players and at most 5. No tile does both, so none is placed. The two numbers have changed places.

```rms
create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 5
  max_distance_to_players 7
  set_circular_placement
  min_distance_group_placement 1
}
```

I found nothing else wrong in what you sent. I take for granted that `METEOR`, `SMOKE`, `FLAME1` are defined in a part you did not send.

---

### 708

> **They ask:** Something in here is broken.
>
> > *[Map of 3,233 characters, whole in the lesson itself.]*

**Vitruvius:** The chances add up to only 90. In the rest of the games none of them is drawn. Together they should make 100, so I raised the first of them.

Here it is as it should be:

```rms
start_random
  percent_chance 50 #define T1_UP
  percent_chance 50 #define T1_DOWN
end_random
```

Nothing else here troubles me. Try it in the game.

---

### 709

> **They ask:** Only the wrong line and the right one, please.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain PLACEHOLDER_TERRAIN
>   {
>     base_terrain BASE_TERRAIN_VARIATION
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 1
>   }
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain BASE_TERRAIN_VARIATION
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain BASE_TERRAIN_VARIATION
>   {
>     base_terrain PLACEHOLDER_TERRAIN
>     land_percent 100
>     numbr_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain BASE_BLEND_A
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 6
>     number_of_clumps 16
>     clumping_factor 20
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain BASE_BLEND_B
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 4
>     number_of_clumps 6
>     set_scale_by_groups
>     terrain_mask 1
>   }
> ```

**Vitruvius:** Wrong:

```rms
numbr_of_clumps 512
```

Right:

```rms
number_of_clumps 512
```

In `create_terrain BASE_TERRAIN_VARIATION` the word `numbr_of_clumps` is misspelt. It should be `number_of_clumps`. There is no error message for this, so the line simply does nothing.

---

### 710

> **They ask:** One setting is ignored.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object RELIC
> {
>    number_of_objects            999
>    min_distance_to_players     25
>    set_circular_placement
>    temp_min_distance_group_placement 52
> }
>
> if REGICIDE
>   create_object KING
>   {
>     set_place_for_every_player
>     min_distance_to_players       1
>     max_distance_to_players       3
>     set_circular_placement
>   }
> endif
>
> create_object GOATEE
> {
>    number_of_objects 4
>    set_loose_grouping
>    set_gaia_object_only
>    set_place_for_every_player
>    min_distance_to_players    1
>    max_distance_to_players    3
>    set_circular_placement
> }
>
> create_object OSTRICH
> {
>   number_of_groups 180
>   number_of_objects 3
>   group_placement_radius 3
>   set_loose grouping
>   set_gaia_object_only
>   temp_min_distance_group_placement 26
>   terrain_to_place_on SAVANNAH
> }
>
> create_object GOATEE
> {
>   number_of_groups 180
>   number_of_objects 2
>   group_placement_radius 3
>   set_loose_grouping
>   set_gaia_object_only
>   terrain_to_place_on SAVANNAH
>   temp_min_distance_group_placement 26
> }
>
> create_object ELEPHANT
> {
>   number_of_groups 180
>   number_of_objects 1
>   group_placement_radius 3
>   set_loose_grouping
>   set_gaia_object_only
>   terrain_to_place_on SAVANNAH
>   temp_min_distance_group_placement 26
> }
> ```

**Vitruvius:** `set_loose grouping` must be one word: `set_loose_grouping`. Cut in two, it is no command, and the setting is lost.

So it should stand:

```rms
create_object OSTRICH
{
  number_of_groups 180
  number_of_objects 3
  group_placement_radius 3
  set_loose_grouping
  set_gaia_object_only
  temp_min_distance_group_placement 26
  terrain_to_place_on SAVANNAH
}
```

I have read it, not played it: generate it once and look. I take for granted that `GOATEE`, `OSTRICH`, `SAVANNAH`, `ELEPHANT` are defined in a part you did not send.

---

### 711

> **They ask:** Give me a full list of what is broken, and the cure for each.
>
> ```rms
> <TERRAIN_GENERATION>
> if SPRING
> create_terrain    FOREST
> {
>   base_terrain    GRASS_SNOW
>   land_percent    100
>   number_of_clumps  200
>   clumping_factor  40
>   set_scale_by_groups
>   set_avoid_player_start_areas
> }
> spacing_to_other_terrain_types  1
> endif
>
> if AUTUMN
> create_terrain    LEAVES
> {
>   base_terrain    GRASS2
>   land_percent    25
>   number_of_clumps  40
>   clumping_factor  40
>   set_scale_by_groups
>   set_avoid_player_start_areas
>   spacing_to_other_terrain_types  1
> }
> endif
>
> if AUTUMN
> create_terrain    FOREST
> {
>   base_terrain    LEAVES
>   land_percent    100
>   number_of_clumps  200
>   clumping_factor  40
>   set_scale_by_groups
>   set_avoid_player_start_areas
>   spacing_to_other_terrain_types  1
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** The block of `create_terrain FOREST` is closed one line too early, and `spacing_to_other_terrain_types  1` is left outside. A setting counts only between the braces.

```rms
create_terrain    FOREST
{
  base_terrain    GRASS_SNOW
  land_percent    100
  number_of_clumps  200
  clumping_factor  40
  set_scale_by_groups
  set_avoid_player_start_areas
  spacing_to_other_terrain_types  1
}
```

**2.** `if AUTUMN` is opened and never closed: `endif` is missing. Without it the condition goes on, and where it is false the game skips far more than you meant.

```rms
if AUTUMN
create_terrain    FOREST
{
  base_terrain    LEAVES
  land_percent    100
  number_of_clumps  200
  clumping_factor  40
  set_scale_by_groups
  set_avoid_player_start_areas
  spacing_to_other_terrain_types  1
}
endif
```

Everything else may stay as it is. Generate the map and see.

---

### 712

> **They ask:** My editor marks a bracket in red, but I do not see why.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain PRIMARY_LAND_PATCH {
>   base_terrain CENTER_TERRAIN_TYPE
>   number_of_clumps 8
>   land_percent 3
>   set_scale_by_groups
>   terrain_mask 1
> }
>
> create_terrain SECONDARY_LAND_PATCH {
>   base_terrain CENTER_TERRAIN_TYPE
>   number_of_clumps 24
>   land_percent 1
>   set_scale_by_groups
>   terrain_mask 1
> }
>
> create_terrain TERTIARY_LAND_PATCH {
>   base_terrain CENTER_TERRAIN_TYPE
>   number_of_clumps 30
>   land_percent 1
>   set_scale_by_groups
>   terrain_mask 1
> }
> }
>
> create_terrain LEAVES {
>   base_terrain LAND_BASE_TILE
>   land_percent 2
>   number_of_clumps 4
>   set_scale_by_groups
>   terrain_mask 1
> }
>
> create_terrain UNDERBRUSH {
>   base_terrain LAND_BASE_TILE
>   land_percent 2
>   number_of_clumps 4
>   set_scale_by_groups
>   terrain_mask 1
> }
>
> create_terrain PRIMARY_LAND_PATCH {
>   base_terrain LAND_BASE_TILE
>   number_of_clumps 8
>   land_percent 1
>   set_scale_by_groups
>   terrain_mask 1
> }
> ```

**Vitruvius:** Count the braces at `create_terrain TERTIARY_LAND_PATCH`: one is opened and two are closed.

Put this in its place:

```rms
create_terrain TERTIARY_LAND_PATCH {
  base_terrain CENTER_TERRAIN_TYPE
  number_of_clumps 30
  land_percent 1
  set_scale_by_groups
  terrain_mask 1
}
```

Everything else may stay as it is. Generate the map and see. I take for granted that `PRIMARY_LAND_PATCH`, `CENTER_TERRAIN_TYPE`, `SECONDARY_LAND_PATCH`, `TERTIARY_LAND_PATCH`, `LAND_BASE_TILE` are defined in a part you did not send.

---

[Next page](wounds_v1_25.md)
