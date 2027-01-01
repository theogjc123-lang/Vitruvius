# Bug and cure: real maps, broken and mended, page 8 of 34

### 215

> **They ask:** Short answer: which line, and what should it be?
>
> ```rms
> <PLAYER_SETUP>
> behavior_version 1
>
> /* the AI will fail anyway because it can't build bases on other islands */
> ai_info_map_type MIGRATION 0 0 0
>
> /* nomad resources to allow players to build up on multiple islands more quickly - will not apply IF you picked regicide in the lobby */
> nomad_resources
> random_placement
>
> /* storms - either rainstorm or snowstorm - requires UP1.5 */
> /* removed terrain shading because it looks bad on non-native resolution */
> if UP_EXTENSION
> start random
> percent_chance 25
>   weather_type -3 0 0 -1
> percent_chance 25
>   weather_type 3 0 0 1
> percent_chance 25
>   weather_type -4 0 0 -1
> percent_chance 25
>   weather_type 4 0 0 1
> end_random
> endif
>
> /* force regicide IF king of the hill is selected and UP1.5 is available or on DE */
> if REGICIDE
>     #define KINGGAME
> elseif UP_EXTENSION
>   if KING_OT_HILL
>     #define KINGGAME
>     #define GUARDSTATE_KING
>   endif
> endif
>
> if GUARDSTATE_KING
>   #const AMOUNT_GOLD 3
>   #const ATTR_SET 0
>   #const GAIA_SET_PLAYER_DATA -10
>   #const DATA_MODE_FLAGS 1
>     guard_state KING AMOUNT_GOLD 0 1  /* don't lose your king */
>   effect_amount GAIA_SET_PLAYER_DATA DATA_MODE_FLAGS ATTR_SET 3  /* treason */
> endif
>
> /* =================================================================================================== */
> <LAND_GENERATION>
> base_terrain PLACEHOLDER
>
> /* these 'lands' are only being created for some cliff magic */
> create_player_lands
> {
>   terrain_type DEEP_WATER
>   land_percent 100
>   base_size 8
>   set_zone_by_team
>   if TINY_MAP
>     other_zone_avoidance_distance 8
>   elseif SMALL_MAP
>     other_zone_avoidance_distance 12
>   elseif MEDIUM_MAP
>     other_zone_avoidance_distance 10
>   else
>     other_zone_avoidance_distance 12
>   endif
> }
>
> /* central mountain/glacier for monument - ice so people can't build there */
> create_land
> {
>   terrain_type ICE
>   land_percent 100   /* higher than it has space for */
>   if TINY_MAP
>     base_size 12
>     top_border 48
>     bottom_border 48
>     left_border  48
>     right_border 48
>     border_fuzziness 2
>   elseif SMALL_MAP
>     base_size 13
>     top_border 48
>     bottom_border 48
>     left_border  48
>     right_border 48
>     border_fuzziness 2
>   elseif MEDIUM_MAP
>     base_size 14
>     top_border 47
>     bottom_border 47
>     left_border  47
>     right_border 47
>     border_fuzziness 1
>   else
>     base_size 15
>     top_border 46
>     bottom_border 46
>     left_border  46
>     right_border 46
>     border_fuzziness 1
>   endif
>   zone 1
>   land_position 50 50
>   land_id 1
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

### 216

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain SNOW_LIGHT { base_terrain SNOW_HEAVY land_percent 100 number_of_clumps 9320 }
>
> create_terrain SNOW_HEAVY { base_terrain ICE land_percent 1000 }
> create_terrain SNOW_FOEST { base_terrain SNOW_HEAVY number_of_tiles 200 number_of_clumps 3 set_avoid_player_start_areas 16 }
> create_terrain SNOW_LIGHT { base_terrain SNOW_HEAVY land_percent 100 number_of_clumps 9320 }
> create_terrain SNOW_LIGHT { base_terrain SNOW_HEAVY land_percent 100 number_of_clumps 9320 }
> create_terrain SNOW_LIGHT { base_terrain SNOW_HEAVY land_percent 100 number_of_clumps 9320 }
> create_terrain SNOW_LIGHT { base_terrain SNOW_HEAVY land_percent 100 number_of_clumps 9320 }
> create_terrain SNOW_LIGHT { base_terrain SNOW_HEAVY land_percent 100 number_of_clumps 9320 }
>
> // clean up
> create_terrain SNOW { base_terrain SNOW_LIGHT land_percent 100 number_of_clumps }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** A percentage cannot pass 100, and here it does. I took the zeros away, which leaves 100. If you meant another share, write that.

```rms
create_terrain SNOW_HEAVY { base_terrain ICE land_percent 100 }
```

**2.** `SNOW_FOEST` is a slip for `SNOW_FOREST`. Names must be right to the last letter, and the game gives no warning.

```rms
create_terrain SNOW_FOREST { base_terrain SNOW_HEAVY number_of_tiles 200 number_of_clumps 3 set_avoid_player_start_areas 16 }
```

**3.** `//` begins no remark in a map script, though it does in many languages. The game reads these words as commands. Remarks stand between `/*` and `*/`.

```rms
/* clean up */
```

**4.** The value after `number_of_clumps` is missing. A word that waits for a number may not stand alone. The number itself is lost, so 9320 is my choice and not my knowledge.

```rms
create_terrain SNOW { base_terrain SNOW_LIGHT land_percent 100 number_of_clumps 9320 }
```

The rest is in order. I take for granted that `SNOW_HEAVY` is defined in a part you did not send.

---

### 217

> **They ask:** The players have no Town Center any more! I only gave their lands a number.
>
> ```rms
> <LAND_GENERATION>
> create_land
> {
>   terrain_type WATER
>   land_percent 100
> bottom_border 83
> left_border 40
> right_border 40
>   border_fuzziness 15
>   clumping_factor 20
> }
>
> create_player_lands
> {
>   land_id 2
>   terrain_type GRASS
>   land_percent 100
> base_size 14
> top_border 10
> bottom_border 10
> left_border 10
> right_border 10
>   border_fuzziness 15
>   clumping_factor 20
> }
>
> <TERRAIN_GENERATION>
>
> create_terrain FOREST
> {
>   base_terrain LEAVES
>   land_percent 100
>   spacing_to_other_terrain_types 2
> }
>
> create_terrain FOREST
> {
>   base_terrain LEAVES
>   land_percent 100
>   spacing_to_other_terrain_types 2
> }
>
> create_terrain FOREST
> {
>   base_terrain LEAVES
>   land_percent 100
>   spacing_to_other_terrain_types 2
> }
>
> create_terrain FOREST
> {
>   base_terrain LEAVES
>   land_percent 100
>   spacing_to_other_terrain_types 2
> }
>
> create_terrain FOREST
> {
>   base_terrain GRASS
>   land_percent 10
> number_of_clumps 25
>   clumping_factor 100
>   spacing_to_other_terrain_types 5
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> <ELEVATION_GENERATION>
>
> create_elevation 3
> {
>   base_terrain GRASS
>   number_of_clumps 15
>   number_of_tiles 3000
>   set_scale_by_groups
>   set_scale_by_size
> } #define STANDARD_RESOURCES
> if TINY_MAP #define TEAM_RANDOM
> elseif SMALL_MAP #define TEAM_RANDOM
> endif
>  #define TEAM_RANDOM
> ```

**Vitruvius:** You gave the lands of the players a `land_id`. That cuts the tie between land and player, and `set_place_for_every_player` finds nobody. Take the line out.

So it should stand:

```rms
create_player_lands
{
  terrain_type GRASS
  land_percent 100
base_size 14
top_border 10
bottom_border 10
left_border 10
right_border 10
  border_fuzziness 15
  clumping_factor 20
}
```

Everything else may stay as it is. Generate the map and see.

---

### 218

> **They ask:** Can you mend this?
>
> ```rms
> <LAND_GENERATION>
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   97  30  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   96  29  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   95  27  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   95  26  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   94  25  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   93  23  clumping_factor 40 }
> create_land {  terrain_type MED_AWTER  base_size 5  number_of_tiles 1  land_position   92  22  clumping_factor 40 }
> ```

**Vitruvius:** `MED_AWTER` is a slip for `MED_WATER`. Names must be right to the last letter, and the game gives no warning.

Here it is as it should be:

```rms
create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   92  22  clumping_factor 40 }
```

Everything else may stay as it is. Generate the map and see.

---

### 219

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <OBJECTS_GENERATION>
> if HUGE_MAP
> create_object GOLD
> {
>   number_of_groups           20
>   number_of_objects          1
>   group_placement_radius     1
>   set_tight_grouping
>   set_loose_grouping
>   set_gaia_object_only
>   min_distance_to_players       10
>   min_distance_group_placement  6
>   terrain_to_place_on GRASS2
> }
> create_object STONE
> {
>   number_of_groups           20
>   number_of_objects          1
>   group_placement_radius     1
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players       10
>   min_distance_group_placement  6
>   terrain_to_place_on GRASS2
> }
> create_object GOLD
> {
>   number_of_groups           22
>   number_of_objects          4
>   group_placement_radius     3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players       32
>   min_distance_group_placement  25
>   terrain_to_place_on GRASS
> }
> create_object STONE
> {
>   number_of_groups           17
>   number_of_objects          3
>   group_placement_radius     2
>   set_tight grouping
>   set_gaia_object_only
>   min_distance_to_players       32
>   min_distance_group_placement  15
>   terrain_to_place_on GRASS
> }
> endif
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `set_tight_grouping` and `set_loose_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_tight_grouping`, which stands first; if you want the other, change the word.

```rms
create_object GOLD
{
  number_of_groups           20
  number_of_objects          1
  group_placement_radius     1
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players       10
  min_distance_group_placement  6
  terrain_to_place_on GRASS2
}
```

**2.** `set_tight grouping` must be one word: `set_tight_grouping`. Cut in two, it is no command, and the setting is lost.

```rms
create_object STONE
{
  number_of_groups           17
  number_of_objects          3
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players       32
  min_distance_group_placement  15
  terrain_to_place_on GRASS
}
```

I have read it, not played it: generate it once and look.

---

### 220

> **They ask:** I get the wrong case on some settings.
>
> ```rms
> <LAND_GENERATION>
> create_land
> {
> terrain_type MAINLAND
> if GIGANTIC_MAP
> number_of_tiles rnd(5000,10000)
> other_zone_avoidance_distance rnd(4,11)
> elseif HUGE_MAP
> number_of_tiles rnd(4000,9000)
> other_zone_avoidance_distance rnd(4,10)
> elseif LARGE_MAP
> number_of_tiles rnd(3500,8500)
> other_zone_avoidance_distance rnd(4,9)
> elseif MEDIUM_MAP
> number_of_tiles rnd(3000,7500)
> other_zone_avoidance_distance rnd(3,8)
> elseif SMALL_MAP
> number_of_tiles rnd(2500,6000)
> other_zone_avoidance_distance rnd(3,7)
> elseif TINY_MAP
> number_of_tiles rnd(2000,5000)
> other_zone_avoidance_distance rnd(3,6)
> endif
> base_size 1
> top_border 2
> left_border 2
> right_border 2
> bottom_border 2
> zone 14
> border_fuzziness rnd(12,30)
> clumping_factor rnd(2,18)
> }
> create_land
> {
> terrain_type MAINLAND
> if GIGANTIC_MAP
> number_of_tiles rnd(2000,8000)
> other_zone_avoidance_distance rnd(4,11)
> elseif HUGE_MAP
> number_of_tiles rnd(1800,7000)
> other_zone_avoidance_distance rnd(4,10)
> elseif LARGE_MAP
> number_of_tiles rnd(1700,6000)
> other_zone_avoidance_distance rnd(4,9)
> elseif MEDIUM_MAP
> number_of_tiles rnd(1500,5000)
> other_zone_avoidance_distance rnd(3,8)
> elseif SMALL_MAP
> number_of_tiles rnd(1000,3500)
> other_zone_avoidance_distance rnd(3,7)
> else if TINY_MAP
> number_of_tiles rnd(800,2000)
> other_zone_avoidance_distance rnd(3,6)
> endif
> base_size 1
> top_border 2
> left_border 2
> right_border 2
> bottom_border 2
> zone 23
> border_fuzziness rnd(12,30)
> clumping_factor rnd(2,18)
> }
> ```

**Vitruvius:** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

So it should stand:

```rms
create_land
{
terrain_type MAINLAND
if GIGANTIC_MAP
number_of_tiles rnd(2000,8000)
other_zone_avoidance_distance rnd(4,11)
elseif HUGE_MAP
number_of_tiles rnd(1800,7000)
other_zone_avoidance_distance rnd(4,10)
elseif LARGE_MAP
number_of_tiles rnd(1700,6000)
other_zone_avoidance_distance rnd(4,9)
elseif MEDIUM_MAP
number_of_tiles rnd(1500,5000)
other_zone_avoidance_distance rnd(3,8)
elseif SMALL_MAP
number_of_tiles rnd(1000,3500)
other_zone_avoidance_distance rnd(3,7)
elseif TINY_MAP
number_of_tiles rnd(800,2000)
other_zone_avoidance_distance rnd(3,6)
endif
base_size 1
top_border 2
left_border 2
right_border 2
bottom_border 2
zone 23
border_fuzziness rnd(12,30)
clumping_factor rnd(2,18)
}
```

The rest is in order. I take for granted that `MAINLAND` is defined in a part you did not send.

---

### 221

> **They ask:** There is no WOLF on my map at all.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object WOLF
> {
>   number_of_objects          2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_group_placement 12
>   min_distance_to_players    30
>   max_distance_to_players    40
> }
>
> create_object WOLF
> {
>   number_of_groups          2
>   set_loose_grouping
>   number_of_objects 1
>   set_scaling_to_map_size
>   set_gaia_object_only
>   min_distance_group_placement 12
>   min_distance_to_players    120
>   max_distance_to_players    40
> }
>
> <ELEVATION_GENERATION>
> create_elevation        7
> {
> base_terrain                GRASS
> number_of_clumps     14
> number_of_tiles     2000
> set_scale_by_groups
> set_scale_by_size
> }
>
> create_elevation        7
> {
> base_terrain                DIRT
> number_of_clumps     14
> number_of_tiles     2000
> set_scale_by_groups
> set_scale_by_size
> }
> ```

**Vitruvius:** `WOLF` must lie at least 120 tiles from the players and at most 40. No tile does both, so none is placed. The two numbers have changed places.

The piece mended:

```rms
create_object WOLF
{
  number_of_groups          2
  set_loose_grouping
  number_of_objects 1
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 12
  min_distance_to_players    40
  max_distance_to_players    120
}
```

I have read it, not played it: generate it once and look.

---

### 222

> **They ask:** There are several mistakes in here. Find them all.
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
> create_object GOLD
> {
>   number_of_clumps 6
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
>   min_distance_to_players
>   max_distance_to_players 41
>   resource_delta 50
> }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** The block of `create_object FORAGE` is opened and never closed: its `}` is missing. What follows is then read as if it still belonged to that block.

```rms
create_object FORAGE
{
  number_of_objects 9320
  set_place_for_every_player
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 38
  max_distance_to_players 38
  resource_delta -25
}
```

**2.** In `create_object GOLD` stands `number_of_clumps 6`, a word for `create_terrain` or `create_elevation`. `create_object` does not know it.

```rms
create_object GOLD
{
  number_of_objects 9320
  set_place_for_every_player
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 39
  max_distance_to_players 39
  resource_delta -700
}
```

**3.** For things that belong to nobody, such as STONE, `set_place_for_every_player` works only together with `set_gaia_object_only`. That line is gone.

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

**4.** The value after `min_distance_to_players` is missing. A word that waits for a number may not stand alone. The number itself is lost, so 41 is my choice and not my knowledge.

```rms
create_object REED_TREE
{
  number_of_objects 9320
  set_place_for_every_player
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 41
  max_distance_to_players 41
  resource_delta 50
}
```

The rest of the piece is sound. The game has the last word. I take for granted that `REED_TREE` is defined in a part you did not send.

---

### 223

> **They ask:** Everything after a certain point is missing on the map, though each block looks right.
>
> > *[Map of 4,610 characters, whole in the lesson itself.]*

**Vitruvius:** `create_elevation 13` has no business in the section before it. Its own heading, `<ELEVATION_GENERATION>`, has been lost.

The piece mended:

```rms
<ELEVATION_GENERATION>
  create_elevation 13
  {
    enable_balanced_elevation
    base_terrain BASE_TERRAIN

    number_of_tiles (800220 * MAPSCALE_AREA)
    number_of_clumps (64 * MAPSCALE_AREA)
  }
```

The rest of the piece is sound. The game has the last word. I take for granted that `BASE_TERRAIN`, `SPAWN_TERRAIN` are defined in a part you did not send.

---

### 224

> **They ask:** I think there is a mistake in this part. Where?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain WATER
> {
> base_terrain GRASS2
> spacing_to_other_terrain_types 12
> land_percent 100
> }
>
> create_terrain WATER
> {
> base_terrain GRASS2
> spacing_to_other_terrain_types 12
> land_percent 100
> }
>
> create_terrain DIRT
> {
> base_terrain WATER
> spacing_to_other_terrain_types 4
> land_percent 100
> }
>
> create_terrain DIRT
> {
> base_terrain WATER
> spacing_to_other_terrain_types 4
> land_percent 100
> }
>
> create_terrain WATER
> {
> base_terrain MED_WATER
> land_percent 1
> number_of_clumps 5
> }
>
> create_terrain FOREST
> {
> base_terrain GRASS
> number_of_clumps 40
> spacing_to_other_terrain_types 3
> land_percent 14
> set_avoid_player_start_areas
> }
>
> create_terrain FOREST
> {
> base_terrain DIRT
> number_of_clumps 20
> spacing_to_other_terrain_types 3
> land_percent 1
> } #define STANDARD_RESOURCES #define TEAM_RANDOM
>
> /* ****************************************************** */
>
> <OBJECTS_GENERATION> #define TCMODE
> ```

**Vitruvius:** Nothing is broken here: every one of the 7 blocks is closed, and every command is spelled rightly and stands where it belongs. Leave it as it is. If something looks odd in the game, tell me what you see and show me the rest.

---

### 225

> **They ask:** Everything below a comment is ignored.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DIRT_MUD {
>   base_terrain DIRT3
>   base_layer LEAVES
>   land_percent 100
>   number_of_clumps 9320
>   terrain_mask 1
>   spacing_to_other_terrain_types 2
> }
>
> /* forests */
>
> create_terrain OAK_BUSH_FOREST {
>   base_terrain GRASS
>   land_percent 14
>   number_of_clumps 46
>   set_scale_by_groups
>   set_avoid_player_start_areas 25
>   spacing_to_other_terrain_types 2
> }
>
> /* cosmetic terrain mixing
>
> create_terrain UNDERBRUSH {
>   base_terrain GRASS
>   land_percent 10
>   number_of_clumps 15
>   set_scale_by_groups
>   terrain_mask 1
> }
> create_terrain LEAVES {
>   base_terrain GRASS
>   land_percent 10
>   number_of_clumps 15
>   set_scale_by_groups
>   terrain_mask 1
> }
> create_terrain GRASS2 {
>   base_terrain GRASS
>   land_percent 10
>   number_of_clumps 15
>   set_scale_by_groups
>   terrain_mask 1
> }
> ```

**Vitruvius:** The `*/` at the end of this remark is missing, and the remark swallows what comes after it. A later `*/` does not save you, for remarks may stand inside one another, and each needs its own end.

So it should stand:

```rms
/* cosmetic terrain mixing */
```

I found nothing else wrong in what you sent. I take for granted that `OAK_BUSH_FOREST` is defined in a part you did not send.

---

### 226

> **They ask:** I get the wrong case on some settings.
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
> else if SMALL_MAP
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
>     terrain_cost MED_WATER 100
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

**Vitruvius:** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

Put this in its place:

```rms
if TINY_MAP
  create_connect_all_players_land {
    replace_terrain WATER SHALLOW
    replace_terrain MED_WATER SHALLOW
    terrain_cost WATER 10
    terrain_cost MED_WATER 100
    terrain_size SHALLOW 4 0
  }
elseif SMALL_MAP
  create_connect_all_players_land {
    replace_terrain WATER SHALLOW
    replace_terrain MED_WATER SHALLOW
    terrain_cost WATER 10
    terrain_cost MED_WATER 100
    terrain_size SHALLOW 2 0
  }
else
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
endif
```

Nothing else here troubles me. Try it in the game.

---

### 227

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>     base_terrain CORNER_TERRAIN
>     land_percent 100
>   number_of_tiles 400
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 2
>   }
>
>   create_terrain CORNER_EDGE
>   {
>     base_terrain CORNER_TERRAIN
>     number_of_tiles (MAPSCALE_SIDE * 256)
>     number_of_clumps (MAPSCALE_SIDE * 128)
>     terrain_mask 2
>   }
>
>   create_terrain CORNER_TERRAIN
>   {
>     base_terrain PLACEHOLDER_TERRAIN_A
>     Land_Percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>     base_terrain CORNER_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 1
>
>   create_terrain CORNER_EDGE
>   {
>     base_terrain CORNER_TERRAIN
>     number_of_tiles (MAPSCALE_SIDE * 64)
>     number_of_clumps (MAPSCALE_SIDE * 32)
> }
> terrain_mask 2
>
>   create_terrain CORNER_TERRAIN
>   {
>     base_terrain PLACEHOLDER_TERRAIN_A
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>     base_terrain CORNER_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 1
>   }
>
>   create_terrain CORNER_EDGE
>   {
>     base_terrain CORNER_TERRAIN
>     number_of_tiles (MAPSCALE_SIDE * 32)
>     number_of_clumps (MAPSCALE_SIDE * 16)
>     terrain_mask 2
>   }
>
>   create_terrain CORNER_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
>   create_terrain CORNER_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
>   create_terrain CORNER_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
>   create_terrain CORNER_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** You give the size of `create_terrain PLACEHOLDER_TERRAIN_A` twice, once in percent and once in tiles. Only one of them may stand there.

```rms
create_terrain PLACEHOLDER_TERRAIN_A
{
  base_terrain CORNER_TERRAIN
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
  spacing_to_other_terrain_types 2
}
```

**2.** `Land_Percent` has capitals, and this language tells large letters from small ones. Commands are written small: `land_percent`.

```rms
create_terrain CORNER_TERRAIN
{
  base_terrain PLACEHOLDER_TERRAIN_A
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
}
```

**3.** The block of `create_terrain PLACEHOLDER_TERRAIN_A` is opened and never closed: its `}` is missing. What follows is then read as if it still belonged to that block.

```rms
create_terrain PLACEHOLDER_TERRAIN_A
{
  base_terrain CORNER_TERRAIN
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
  spacing_to_other_terrain_types 1
}
```

**4.** The block of `create_terrain CORNER_EDGE` is closed one line too early, and `terrain_mask 2` is left outside. A setting counts only between the braces.

```rms
create_terrain CORNER_EDGE
{
  base_terrain CORNER_TERRAIN
  number_of_tiles (MAPSCALE_SIDE * 64)
  number_of_clumps (MAPSCALE_SIDE * 32)
  terrain_mask 2
}
```

Nothing else here troubles me. Try it in the game. I take for granted that `CORNER_TERRAIN`, `CORNER_EDGE` are defined in a part you did not send.

---

### 228

> **They ask:** Read this and tell me what the game will stumble over.
>
> > *[Map of 4,523 characters, whole in the lesson itself.]*

**Vitruvius:** `/*` sticks to the word behind it. The game splits the script at spaces, so it does not see the mark, and reads your remark as commands.

Put this in its place:

```rms
/* PH Masking Patch B+C on A - END */
```

Nothing else here troubles me. Try it in the game. I take for granted that `DLC_BOGLAND` is defined in a part you did not send.

---

### 229

> **They ask:** Just show me the faulty line and its cure.
>
> ```rms
> <OBJECTS_GENERATION>
> if TOP
> elseif BOTTOM
> else
> create_object SHEEP {
>   number_of_objects 3
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 8
>   set_circular_placement
>   actor_area 7
>   actor_area_radius 2
>   terrain_to_place_on DIRT3
> }
> create_object SHEEP {
>   number_of_objects 1
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 9
>   set_circular_placement
>   actor_area_to_place_in 7
>   terrain_to_place_on DIRT3
> }
> endif
>
> if TOP
> elseif MIDDLE
> else
> create_object DLC_COW {
>   number_of_objects rnd(3, 6)
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 8
>   set_circular_placement
>   actor_area 8
>   actor_area_radius 2
>   terrain_to_place_on GRASS2
> }
> create_object DLC_COW {
>   number_of_objects 1
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 9
>   set_circular_placement
>   actor_area_to_place_in 8
>   terrain_to_place_on GRASS2
> }
> endif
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

### 230

> **They ask:** Part of my map is only there sometimes.
>
> ```rms
> <TERRAIN_GENERATION>
> if DESERT_MAP
>    create_terrain DIRT3
> {
>   base_terrain                   DIRT
>   number_of_clumps               24
>   spacing_to_other_terrain_types 1
>   land_percent                   2
>   set_scale_by_size
> }
> elseif ALPINE_MAP
> create_terrain DIRT3
> {
>   base_terrain                   GRASS2
>   number_of_clumps               24
>   spacing_to_other_terrain_types 1
>   land_percent                   2
>   set_scale_by_size
> }
> elseif FROZEN_MAP
> create_terrain DIRT_SNOW
> {
>   base_terrain                   SNOW
>   number_of_clumps               24
>   spacing_to_other_terrain_types 1
>   land_percent                   2
>   set_scale_by_size
> }
> else
> create_terrain GRASS3
> {
>   base_terrain                   GRASS
>   number_of_clumps               24
>   spacing_to_other_terrain_types 1
>   land_percent                   2
>   set_scale_by_size
> }
> ```

**Vitruvius:** `if DESERT_MAP` is opened and never closed: `endif` is missing. Without it the condition goes on, and where it is false the game skips far more than you meant.

Mended:

```rms
if DESERT_MAP
   create_terrain DIRT3
{
  base_terrain                   DIRT
  number_of_clumps               24
  spacing_to_other_terrain_types 1
  land_percent                   2
  set_scale_by_size
}
elseif ALPINE_MAP
create_terrain DIRT3
{
  base_terrain                   GRASS2
  number_of_clumps               24
  spacing_to_other_terrain_types 1
  land_percent                   2
  set_scale_by_size
}
elseif FROZEN_MAP
create_terrain DIRT_SNOW
{
  base_terrain                   SNOW
  number_of_clumps               24
  spacing_to_other_terrain_types 1
  land_percent                   2
  set_scale_by_size
}
else
create_terrain GRASS3
{
  base_terrain                   GRASS
  number_of_clumps               24
  spacing_to_other_terrain_types 1
  land_percent                   2
  set_scale_by_size
}
endif
```

The rest is in order.

---

### 231

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A lad_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps set_scale_by_groups }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
> }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>
>   create_terrain BASE_BLEND_A
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 8
>     number_of_clumps 16
>     set_scale_by_groups
>
>     if NEARCTIC_TUNDRA
>       terrain_mask 2
>     else
>       terrain_mask 1
>   }
>
>   create_terrain BASE_BLEND_B
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 2
>     number_of_clumps 12
>     clumping_factor -10
>     set_scale_by_groups
>
>     if NEARCTIC_TUNDRA
>       terrain_mask 2
>     else
>       terrain_mask 1
>     endif
>   }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** `lad_percent` is no command; the name is `land_percent`. The game says nothing about it: it passes over the word, and the setting is lost.

```rms
create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
```

**2.** The value after `number_of_clumps` is missing. A word that waits for a number may not stand alone. The number itself is lost, so 512 is my choice and not my knowledge.

```rms
create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
```

**3.** After `create_terrain BASE_TERRAIN` stands a second `}` that closes nothing. Take it out.

```rms
create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
```

**4.** `if NEARCTIC_TUNDRA` is opened and never closed: `endif` is missing. Without it the condition goes on, and where it is false the game skips far more than you meant.

```rms
create_terrain BASE_BLEND_A
{
  base_terrain BASE_TERRAIN
  land_percent 8
  number_of_clumps 16
  set_scale_by_groups

  if NEARCTIC_TUNDRA
    terrain_mask 2
  else
    terrain_mask 1
  endif
}
```

I found nothing else wrong in what you sent. I take for granted that `BASE_TERRAIN`, `BASE_BLEND_A`, `BASE_BLEND_B` are defined in a part you did not send.

---

### 232

> **They ask:** Can you mend this?
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain BASE_FOREST_BLEND { base_terrain BASE_FOREST_VARIATION_B land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
>   create_terrain BASE_FOREST_BLEND { base_terrain BASE_FOREST_VARIATION_B land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
>
>   if NEARCTIC_TEMPERATE
>     create_terrain SNOW_LIGHT
>     {
>       base_terrain BASE_TERRAIN
>       land_percent 6
>       number_of_clumps 24
>       clumping_factor -10
>       set_scale_by_groups
> }
> terrain_mask 1
>   endif
> ```

**Vitruvius:** The block of `create_terrain SNOW_LIGHT` is closed one line too early, and `terrain_mask 1` is left outside. A setting counts only between the braces.

Mended:

```rms
create_terrain SNOW_LIGHT
{
  base_terrain BASE_TERRAIN
  land_percent 6
  number_of_clumps 24
  clumping_factor -10
  set_scale_by_groups
  terrain_mask 1
}
```

The rest of the piece is sound. The game has the last word. I take for granted that `BASE_FOREST_BLEND`, `BASE_FOREST_VARIATION_B`, `BASE_TERRAIN` are defined in a part you did not send.

---

### 233

> **They ask:** Is anything wrong here?
>
> ```rms
> <LAND_GENERATION>
> create_land
> {
>   terrain_type                     VODA
> land_percent                  100
> base_size                     2
> right_border                   80
> top_border                    80
> zone 2
> }
>
> create_land
> {
>   terrain_type                     VODA
> land_percent                  100
> base_size                     2
> left_border                   80
> bottom_border                    80
> zone 3
> }
>
> create_land
> {
>   terrain_type                     VODA
> land_percent                  100
> base_size                     2
> right_border                   80
> bottom_border                    80
> zone 4
> }
>
> create_player_lands
> {
>   terrain_type                     LAYER_A
> land_percent                     4
> if LUDIKRIS_MAP
> base_size                        16
> else
> base_size                        13 /* increased from 12 */
> endif
> border_fuzziness                 20
> circle_radius 32 0
> }
>
> /* ****************************************************** */
> <TERRAIN_GENERATION>
>
> #include_drs F_ColorCorrection.inc
>
> create_terrain DLC_ROCK
> {
>   base_terrain                   LAYER_A
>   land_percent                   100
>   number_of_clumps               1
> }
>
> create_terrain DLC_DIRT4
> {
>   base_terrain                   LAYER_A
>   land_percent                   100
>   number_of_clumps               1
> }
>
> create_terrain GRASS3
> {
>   base_terrain                   LAYER_A
>   land_percent                   100
>   number_of_clumps               1
> }
>
> create_terrain DIRT2
> {
>   base_terrain                   LAYER_A
>   land_percent                   100
>   number_of_clumps               1
> }
>
> create_terrain DLC_DESERTGRAVEL
> {
>   base_terrain                   LAYER_A
>   land_percent                   100
>   number_of_clumps               1
> }
> ```

**Vitruvius:** I find no fault in it: every one of the 9 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. Whether it plays well is another question, and that one the game must answer.

---

### 234

> **They ask:** I get the wrong case on some settings.
>
> > *[Map of 3,315 characters, whole in the lesson itself.]*

**Vitruvius:** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

Mended:

```rms
create_land
{
  terrain_type MIDDLE_TERRAIN
  land_percent 100
  base_size 1

  if TINY_MAP
    top_border 32
    left_border 32
    right_border 32
    bottom_border 32
    land_position 35 35
  elseif SMALL_MAP
    top_border 31
    left_border 31
    right_border 31
    bottom_border 31
    land_position 35 35
  elseif MEDIUM_MAP
    top_border 29
    left_border 29
    right_border 29
    bottom_border 29
    land_position 34 34
  elseif LARGE_MAP
    top_border 27
    left_border 27
    right_border 27
    bottom_border 27
    land_position 33 33
  elseif HUGE_MAP
    top_border 25
    left_border 25
    right_border 25
    bottom_border 25
    land_position 32 32
  elseif GIGANTIC_MAP
    top_border 24
    left_border 24
    right_border 24
    bottom_border 24
    land_position 31 31
  elseif LUDIKRIS_MAP
    top_border 18
    left_border 18
    right_border 18
    bottom_border 18
    land_position 28 28
  endif

  top_border 32
  left_border 32
  right_border 32
  bottom_border 32
  land_position 35 35
}
```

I have read it, not played it: generate it once and look. I take for granted that `FIRST_TRANSITION`, `MIDDLE_TERRAIN` are defined in a part you did not send.

---

### 235

> **They ask:** Just show me the faulty line and its cure.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object TURKEY /*secondary */
> {
>      number_of_objects 2
>   number_of_groups 2
>      set_loose_grouping
>      set_gaia_object_only
>      set_place_for_every_player
>   min_distance_to_players    14
>      max_distance_to_players    20
>   terrain_to_place_on GRASS2
> }
>
> /* NEAR FORAGE */
> create_object FORAGE
> {
> if TINY_MAP
>   number_of_objects          4
> else
>   number_of_objects          6
> endif
>
>   group_placement_radius     3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    9
>   max_distance_to_players    11
>   min_distance_group_placement  6
> }
>
> /* HILL FORAGE */
> create_object FORAGE
> {
> if TINY_MAP
>   number_of_objects 6
> else
>   number_of_objects 5
> endif
>
>   number_of_groups 1
>   set_tight_grouping
>   group_placement_radius 4
>   set_gaia_object_only
>   set_place_for_every_player
>   terrain_to_place_on GRASS2
>   min_distance_to_players 10
>   max_distance_to_players 20
>   min_distance_group_placement 3
>   temp_min_distance_group_placement 10
> }
> create_object DEER
> {
>   number_of_objects 4
>   number_of_groups 1
>   set_place_for_every_player
>   set_gaia_object_only
>   set_loose_grouping
>   terrain_to_place_on GRASS2
>   min_distance_group_placement 3
>   min_distance_to_players 10
>   max_distance_to_players 20
>   temp_min_distance_group_placement 15
> }
> ```

**Vitruvius:** Wrong:

```rms
create_object TURKEY /*secondary */
```

Right:

```rms
create_object TURKEY /* secondary */
```

Between `/*` and the first word a space is missing. Without it this is no remark to the game.

---

### 236

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object BOAR
> {
>      number_of_objects          1
>      number_of_groups     1
>      set_loose_grouping
>      set_gaia_object_only
>      set_place_for_every_player
>      min_distance_to_players    14
>      max_distance_to_players    20
> }
>
> create_object GOLD
> {
>      number_of_objects 5
>      number_of_groups 2
>      group_placement_radius 3
>      set_tight_grouping
>      set_gaia_object_only
>      set_place_for_every_player
>      min_distance_to_players 16
>      max_distance_to_players 10
>      min_distance_group_placement 5
>      max_distance_to_other_zones 7
> }
>
> create_object GOLD
> {
>      number_of_objects 4
>      number_of_groups 1
>      group_placement_radius 3
>      set_tight_grouping
>      set_place_for_every_player
>      min_distance_to_players 19
>      max_distance_to_players 25
>      min_distance_group_placement 6
>      max_distance_to_other_zones 7
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** In `create_object GOLD` the least distance, 16, is greater than the greatest, 10. The game finds no such place and lays nothing, without a word.

```rms
create_object GOLD
{
     number_of_objects 5
     number_of_groups 2
     group_placement_radius 3
     set_tight_grouping
     set_gaia_object_only
     set_place_for_every_player
     min_distance_to_players 10
     max_distance_to_players 16
     min_distance_group_placement 5
     max_distance_to_other_zones 7
}
```

**2.** `set_gaia_object_only` is missing. No player can own GOLD, so `set_place_for_every_player` needs it beside it, or nothing is placed.

```rms
create_object GOLD
{
     number_of_objects 4
     number_of_groups 1
     group_placement_radius 3
     set_tight_grouping
     set_gaia_object_only
     set_place_for_every_player
     min_distance_to_players 19
     max_distance_to_players 25
     min_distance_group_placement 6
     max_distance_to_other_zones 7
}
```

I found nothing else wrong in what you sent.

---

### 237

> **They ask:** Everything below a comment is ignored.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain FOREST
> {
>   base_terrain GRASS3
>   number_of_clumps 8
>   spacing_to_other_terrain_types 7
>   land_percent 5
>   set_scale_by_groups
> }
>
> /* cosmetic water mixing
> create_terrain MED_WATER {
>   base_terrain WATER
>   land_percent 100
>   number_of_clumps 9320
>   terrain_mask 1
>   spacing_to_other_terrain_types 2
> }
> create_terrain DEEP_WATER {
>   base_terrain WATER
>   base_layer MED_WATER
>   land_percent 100
>   number_of_clumps 9320
>   spacing_to_other_terrain_types 2
>   terrain_mask 1
> }
> create_terrain DLC_WATER4 {
>   base_terrain WATER
>   base_layer DEEP_WATER
>   land_percent 100
>   number_of_clumps 9320
>   spacing_to_other_terrain_types 2
>   terrain_mask 1
> }
>
> /* cosmetic land mixing */
> create_terrain DLC_JUNGLELEAVES {
>   base_terrain GRASS2
>   land_percent 10
>   number_of_clumps 15
>   set_scale_by_groups
>   terrain_mask 1
> }
> ```

**Vitruvius:** The `*/` at the end of this remark is missing, and the remark swallows what comes after it. A later `*/` does not save you, for remarks may stand inside one another, and each needs its own end.

Mended:

```rms
/* cosmetic water mixing */
```

Everything else may stay as it is. Generate the map and see.

---

### 238

> **They ask:** check this please
>
> ```rms
> <TERRAIN_GENERATION>
> // PRIMARY PATCH
>
> if DESERT_MAP
>    create_terrain GRASS
> {
>   base_terrain                   DIRT
>   number_of_clumps               8
>   spacing_to_other_terrain_types 1
>   land_percent                   4
>   set_scale_by_size
> }
> else
> create_terrain DIRT
> {
>   base_terrain                   GRASS
>   number_of_clumps               8
>   spacing_to_other_terrain_types 1
>   land_percent                   9
>   set_scale_by_size
> }
> endif
> ```

**Vitruvius:** That is a remark as C or XS writes it. Here only `/* ... */` is one, with spaces inside the marks.

Here it is as it should be:

```rms
/* PRIMARY PATCH */
```

The rest of the piece is sound. The game has the last word.

---

### 239

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> > *[Map of 4,557 characters, whole in the lesson itself.]*

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `set_tight_grouping` and `set_loose_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_tight_grouping`, which stands first; if you want the other, change the word.

```rms
create_object GOLD
{
     number_of_groups 1
     number_of_objects 4
     group_variance 1
     group_placement_radius 2
     set_tight_grouping
     set_gaia_object_only
     terrain_to_place_on DIRT
}
```

**2.** `set_tight grouping` must be one word: `set_tight_grouping`. Cut in two, it is no command, and the setting is lost.

```rms
create_object STONE
{
     number_of_groups 1
     number_of_objects 2
     group_variance 1
     group_placement_radius 2
     set_tight_grouping
     set_gaia_object_only
min_distance_group_placement 5
     terrain_to_place_on DIRT3
}
```

I have read it, not played it: generate it once and look.

---

### 240

> **They ask:** Is my random number written correctly?
>
> ```rms
> /* ****************************************************** */
> <OBJECTS_GENERATION>
>
> /* BUILDINGS */
>
> /* four houses, barracks, and a watch tower, regardless of game mode */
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
> elseif EMPIRE_WARS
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
>   number_of_objects            rnd(3, 6)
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
> endif
> ```

**Vitruvius:** The game splits the script at every space, so `rnd(3, 6)` falls in two. Write it in one piece: `rnd(3,6)`.

Mended:

```rms
create_object WATCH_TOWER
{
  number_of_objects rnd(3,6)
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
```

The rest is in order.

---

### 241

> **They ask:** Debug this piece of a random map script.
>
> ```rms
> <TERRAIN_GENERATION>
> #include_drs F_ColorCorrection.inc
>
> /* PRIMARY FOREST */
>
>    create_terrain LAYER_A
> {
>   base_terrain                   LAYER_B
>   number_of_clumps               1000
>   land_percent                   100
> }
>
>    create_terrain LAYER_A
> {
>   base_terrain                   LAYER_B
>   number_of_clumps               1000
>   land_percent                   100
> }
>
>    create_terrain LAYER_A
> {
>   base_terrain                   LAYER_B
>   number_of_clumps               1000
>   land_percent                   100
> }
>
>    create_terrain LAYER_A
> {
>   base_terrain                   LAYER_B
>   number_of_clumps               1000
>   land_percent                   100
> }
>
> /* CENTRAL FOREST */
>
> create_terrain WOODIES_B
> {
>   base_terrain                   LAYER_C
>   spacing_to_other_terrain_types 4
>   land_percent                   5
>   number_of_clumps               24
>   clumping_factor 100
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> create_terrain WOODIES
> {
>   base_terrain                   WOODIES_B
>   land_percent                   2
>   number_of_clumps               140
>   terrain_mask 2
> }
>
>   create_terrain WOODIES_B
> {
>   base_terrain                   LAYER_A
>   spacing_to_other_terrain_types 1
>   land_percent                   4
>   number_of_clumps               54
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> /*
> create_terrain VODA
> {
>   base_terrain                   LAYER_C
>   spacing_to_other_terrain_types 1
>   number_of_tiles    100
>   number_of_clumps               4
>   set_scale_by_groups
> }
>
> #define WMASK_VODA
> #include_drs F_WaterMasking.inc
>
> */
>
> /*VISUAL PATCH 1 */
>
>    create_terrain LAYER_B
> {
>   base_terrain                   LAYER_A
>   number_of_clumps               18
>   spacing_to_other_terrain_types 0
>   land_percent                   8
>   set_scale_by_size
> }
>
>    create_terrain DLC_ROCK
> {
>   base_terrain                   LAYER_B
>   number_of_clumps               1000
>   spacing_to_other_terrain_types 2
>   land_percent                   100
>   set_scale_by_size
> }
>
>    create_terrain LAYER_A
> {
>   base_terrain                   LAYER_B
>   number_of_clumps               1000
>   spacing_to_other_terrain_types 0
>   land_percent                   100
>   set_scale_by_size
> terrain_mask 1
> }
>
>    create_terrain LAYER_B
> {
>   base_terrain                   DLC_ROCK
>   number_of_clumps               1000
>   spacing_to_other_terrain_types 0
>   land_percent                   100
>   set_scale_by_size
> }
> ```

**Vitruvius:** Between `/*` and the first word a space is missing. Without it this is no remark to the game.

Here it is as it should be:

```rms
/* VISUAL PATCH 1 */
```

I have read it, not played it: generate it once and look.

---

### 242

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <PLAYER_SETUP>
> #const LAVA = 15
>
> <LAND_GENERATION>
> base_terrain GRASS
> create_player_lands
> {
>   land_id 5
>   terrain_type DESERT
>   land_percent 3
>   base_size 12
>   other_zone_avoidance_distance 3
> }
> create_land
> {
>   terrain_type WATER
>   land_percent 100
>   top_border 20
>   bottom_border 20
>   right_border 20
>   left_border 20
>   other_zone_avoidance_distance 3
> }
>
> <ELEVATION_GENERATION>
> create_elevation 7
> {
>   base_terrain WATER
>   number_of_tiles 10000
>   number_of_clumps 1000
>   set_scale_by_groups
> if MEDIUM_MAP
>     spacing 2
> elseif LARGE_MAP
>     spacing 2
> elseif HUGE_MAP
>     spacing 3
> elseif GIGANTIC_MAP
>     spacing 3
> endif
>
> }
>
> <TERRAIN_GENERATION>
> create_terrain GRASS
> {
>   base_terrain DESERT
>   land_percent 100
>   number_of_clumps 100
>   set_scale_by_groups
>   spacing_to_other_terrain_types 3
> }
> create_terrain JUNGLE
> {
>   base_terrain GRASS
>   land_percent 15
>   number_of_clumps 32
>   set_scale_by_groups
>   set_avoid_player_start_areas
>   spacing_to_other_terrain_types 3
> }
> create_terrain DESERT
> {
>   base_terrain WATER
>   land_percent 100
>   number_of_clumps 100
> if TINY_MAP
>     spacing_to_other_terrain_types 10
> elseif SMALL_MAP
>     spacing_to_other_terrain_types 14
> elseif MEDIUM_MAP
>     spacing_to_other_terrain_types 18
> elseif LARGE_MAP
>     spacing_to_other_terrain_types 22
> elseif HUGE_MAP
>     spacing_to_other_terrain_types 26
> elseif GIGANTIC_MAP
>     spacing_to_other_terrain_types 30
> endif
>
> }
> create_terrain JUNGLE
> {
>   base_terrain DESERT
>   land_percent 1
>   number_of_clumps 8
>   set_scale_by_groups
>   spacing_to_other_terrain_types 3
> }
> create_terrain GRASS2
> {
>   base_terrain DESERT
>   land_percent 1
>   number_of_clumps 8
>   set_scale_by_groups
> }
> create_terrain GRASS2
> {
>   base_terrain GRASS
>   land_percent 10
>   number_of_clumps 24
>   set_scale_by_groups
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `#const` takes no `=`. Only spaces stand between the name and its number.

```rms
#const LAVA 15
```

**2.** You gave the lands of the players a `land_id`. That cuts the tie between land and player, and `set_place_for_every_player` finds nobody. Take the line out.

```rms
create_player_lands
{
  terrain_type DESERT
  land_percent 3
  base_size 12
  other_zone_avoidance_distance 3
}
```

I have read it, not played it: generate it once and look.

---

### 243

> **They ask:** The lots do not fall as I expect.
>
> ```rms
> <OBJECTS_GENERATION>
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
> /* near gold */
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
>   max_distance_to_other_zones 6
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
>   min_distance_to_players 18
>   max_distance_to_players 22
>   set_circular_placement
>   min_distance_group_placement 4
>   avoid_forest_zone 2
>   avoid_actor_area 2001
>   actor_area 2002
>   actor_area_radius 10
> }
>
> /* far gold */
> create_object GOLD {
>   number_of_objects 4
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   start_random
>     percent_chance 40
>       min_distance_to_players 23
>       max_distance_to_players 28
>     percent_chance 50
>       min_distance_to_players 27
>       max_distance_to_players 32
>   end_random
>   set_circular_placement
>   min_distance_group_placement 4
>   avoid_forest_zone 2
>   ignore_terrain_restrictions
>   avoid_actor_area 2001
>   avoid_actor_area 2002
>   actor_area 2003
>   actor_area_radius 10
> }
> ```

**Vitruvius:** The chances add up to only 90. In the rest of the games none of them is drawn. Together they should make 100, so I raised the first of them.

Here it is as it should be:

```rms
create_object GOLD {
  number_of_objects 4
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  start_random
    percent_chance 50
      min_distance_to_players 23
      max_distance_to_players 28
    percent_chance 50
      min_distance_to_players 27
      max_distance_to_players 32
  end_random
  set_circular_placement
  min_distance_group_placement 4
  avoid_forest_zone 2
  ignore_terrain_restrictions
  avoid_actor_area 2001
  avoid_actor_area 2002
  actor_area 2003
  actor_area_radius 10
}
```

Nothing else here troubles me. Try it in the game.

---

### 244

> **They ask:** Please check this before I share the map.
>
> > *[Map of 3,391 characters, whole in the lesson itself.]*

**Vitruvius:** Nothing is broken here: every one of the 23 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. I take for granted that `BEACH_BUILDABLE`, `GRAVEL` are defined in a part you did not send. If the map still misbehaves, the cause lies in another part: send me that one too.

---

### 245

> **They ask:** Please find the mistake.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object RELIC { number_of_objects 1 set_gaia_object_only set_scaling_to_map_size terrain_to_place_on 小块空地 }
>
> /* 大鸟转转转
> create_object 看看鸟 { number_of_objects 3 set_gaia_object_only set_scaling_to_map_size }
>
> /* 五谷丰登 六畜兴旺 */
> create_object 家禽甲 { resource_delta rnd(-99,99) number_of_objects 4 number_of_groups 1 set_place_for_every_player set_gaia_object_only min_distance_to_players 7 max_distance_to_players 9 set_loose_grouping }
> create_object 家禽甲 { resource_delta rnd(-99,400) number_of_objects 2 number_of_groups 1 set_place_for_every_player set_gaia_object_only min_distance_to_players 12 max_distance_to_players 16 set_loose_grouping }
> create_object 家禽甲 { resource_delta rnd(-99,400) number_of_objects 2 number_of_groups 1 set_place_for_every_player set_gaia_object_only min_distance_to_players 14 max_distance_to_players 18 set_loose_grouping }
> create_object 家禽甲 { resource_delta rnd(-99,900) number_of_objects 2 number_of_groups 1 set_gaia_object_only min_distance_to_players 22 set_scaling_to_player_number set_loose_grouping }
> create_object 家禽甲 { resource_delta rnd(-99,1900) number_of_objects 2 number_of_groups 1 set_gaia_object_only min_distance_to_players 28 set_scaling_to_player_number set_loose_grouping }
> create_object 家禽乙 { resource_delta rnd(-99,900) number_of_objects 2 number_of_groups 1 set_gaia_object_only set_loose_grouping set_scaling_to_map_size }
> create_object 家禽乙 { resource_delta rnd(-99,1900) number_of_objects 2 number_of_groups 1 set_gaia_object_only set_loose_grouping set_scaling_to_map_size }
> create_object 家禽乙 { resource_delta rnd(-99,2400) number_of_objects 2 number_of_groups 1 set_gaia_object_only set_loose_grouping set_scaling_to_map_size }
> ```

**Vitruvius:** The `*/` at the end of this remark is missing, and the remark swallows what comes after it. A later `*/` does not save you, for remarks may stand inside one another, and each needs its own end.

The piece mended:

```rms
/* 大鸟转转转 */
```

Nothing else here troubles me. Try it in the game.

---

[Next page](wounds_v1_09.md)
