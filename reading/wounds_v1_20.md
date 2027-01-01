# Bug and cure: real maps, broken and mended, page 20 of 34

### 559

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <OBJECTS_GENERATION>
> if INFINITE_RESOURCES
> else
>   create_object TEMPOBJECT
>   {
>   clumping_factor 20
>   second_object STONE
>   number_of_objects 3
>   number_of_groups 2
>   group_placement_radius 2
>   min_distance_to_players 35
>   temp_min_distance_group_placement 24
>   set_gaia_object_only
>   set_place_for_every_player
>   terrain_to_place_on DLC_ROADGRAVEL
>   set_tight_grouping
>   find_closest
>   avoid_actor_area 82
>   avoid_forest_zone 2
>   actor_area 92
>   actor_area_radius 10
>   avoid_actor_area 5
>   avoid_actor_area 9999
>   avoid_actor_area 700
>   avoid_actor_area 5000
>   avoid_actor_area 660
>   }
>   create_object TEMPOBJECT
>   {
>   second_object GOLD
>   number_of_objects 3
>   number_of_groups 2
>   group_placement_radius 2
>   min_distance_to_players 35
>   temp_min_distance_group_placement 24
>   set_gaia_object_only
>   set_place_for_every_player
>   terrain_to_place_on DLC_ROADGRAVEL
>   set_tight_grouping
>   set_loose_grouping
>   find_closest
>   avoid_actor_area 92
>   avoid_forest_zone 2
>   actor_area 82
>   actor_area_radius 10
>   avoid_actor_area 5
>   avoid_actor_area 9999
>   avoid_actor_area 5000
>   avoid_actor_area 700
>   avoid_actor_area 660
>   }
> endif
>
> create_elevation 1
> {
> base_terrain DLC_ROADGRAVEL
> if TINY_MAP
>   number_of_clumps 10
>   number_of_tiles 60
> elseif MEDIUM_MAP
>   number_of_clumps 15
>   number_of_tiles 80
> else
>   number_of_clumps 25
>   number_of_tiles 140
> endif
> enable_balanced_elevation
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `clumping_factor 20` has no meaning inside `create_object`. It belongs in `create_land` or `create_terrain`. Here the game passes over it, so I took it out.

```rms
create_object TEMPOBJECT
{
second_object STONE
number_of_objects 3
number_of_groups 2
group_placement_radius 2
min_distance_to_players 35
temp_min_distance_group_placement 24
set_gaia_object_only
set_place_for_every_player
terrain_to_place_on DLC_ROADGRAVEL
set_tight_grouping
find_closest
avoid_actor_area 82
avoid_forest_zone 2
actor_area 92
actor_area_radius 10
avoid_actor_area 5
avoid_actor_area 9999
avoid_actor_area 700
avoid_actor_area 5000
avoid_actor_area 660
}
```

**2.** `set_tight_grouping` and `set_loose_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_tight_grouping`, which stands first; if you want the other, change the word.

```rms
create_object TEMPOBJECT
{
second_object GOLD
number_of_objects 3
number_of_groups 2
group_placement_radius 2
min_distance_to_players 35
temp_min_distance_group_placement 24
set_gaia_object_only
set_place_for_every_player
terrain_to_place_on DLC_ROADGRAVEL
set_tight_grouping
find_closest
avoid_actor_area 92
avoid_forest_zone 2
actor_area 82
actor_area_radius 10
avoid_actor_area 5
avoid_actor_area 9999
avoid_actor_area 5000
avoid_actor_area 700
avoid_actor_area 660
}
```

**3.** The heading `<ELEVATION_GENERATION>` is missing before `create_elevation 1`. Each command belongs to its section, and without the heading this one stands in the section above.

```rms
<ELEVATION_GENERATION>
create_elevation 1
{
base_terrain DLC_ROADGRAVEL
if TINY_MAP
  number_of_clumps 10
  number_of_tiles 60
elseif MEDIUM_MAP
  number_of_clumps 15
  number_of_tiles 80
else
  number_of_clumps 25
  number_of_tiles 140
endif
enable_balanced_elevation
}
```

The rest of the piece is sound. The game has the last word. I take for granted that `TEMPOBJECT` is defined in a part you did not send.

---

### 560

> **They ask:** Since my last edit the map is a mess after one point.
>
> ```rms
> <TERRAIN_GENERATION>
>   if SEASON_SUMMER
>     create_terrain CONNECTION_TERRAIN
>     {
>       base_terrain WATER_SHALLOW
>       land_percent 2
>       number_of_clumps 64
>       set_scale_by_groups
>     }
>   endif
>
>   if SEASON_WINTER
>     create_terrain CONNECTION_TERRAIN
>     {
>       base_terrain WATER_SHALLOW
>       land_percent 1
>       number_of_clumps 64
>       set_scale_by_groups
>     }
>   else
>     create_terrain WATER_SHALLOW
>     {
>       base_terrain CONNECTION_TERRAIN
>       land_percent 4
>       number_of_clumps 128
>       set_scale_by_groups
>       terrain_mask 1
>   endif
>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>     base_terrain WATER_SHALLOW
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 2
>   }
> ```

**Vitruvius:** `create_terrain WATER_SHALLOW` has no closing `}`. That one sign keeps the commands apart.

Here it is as it should be:

```rms
create_terrain WATER_SHALLOW
{
  base_terrain CONNECTION_TERRAIN
  land_percent 4
  number_of_clumps 128
  set_scale_by_groups
  terrain_mask 1
}
```

Nothing else here troubles me. Try it in the game. I take for granted that `CONNECTION_TERRAIN` is defined in a part you did not send.

---

### 561

> **They ask:** I set the size in two ways, to be sure. Is that good?
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain SPAWN_BLEND_C
>   {
>     base_terrain SPAWN_TERRAIN
>     land_percent 8
>   number_of_tiles 400
>     number_of_clumps 16
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain BASE_FOREST
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 3
>     number_of_clumps 24
>     set_scale_by_groups
>     spacing_to_other_terrain_types 3
>   }
>
>   create_terrain BASE_FOREST_VARIATION
>   {
>     base_terrain BASE_FOREST
>     land_percent 1
>     number_of_clumps 128
>     set_scale_by_groups
>   }
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain BASE_FOREST_VARIATION
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain BASE_FOREST_VARIATION
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     terrain_mask 1
>   }
> ```

**Vitruvius:** You give the size of `create_terrain SPAWN_BLEND_C` twice, once in percent and once in tiles. Only one of them may stand there.

Mended:

```rms
create_terrain SPAWN_BLEND_C
{
  base_terrain SPAWN_TERRAIN
  land_percent 8
  number_of_clumps 16
  set_scale_by_groups
  terrain_mask 1
}
```

I have read it, not played it: generate it once and look. I take for granted that `SPAWN_BLEND_C`, `SPAWN_TERRAIN`, `BASE_FOREST`, `BASE_TERRAIN`, `BASE_FOREST_VARIATION` are defined in a part you did not send.

---

### 562

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <TERRAIN_GENERATION>
> /* Color correction selection - Based upon Biome selected prior */
> if PH_ALPINE              color_correction  CC_WINTER
> elseif PH_ALPINE_B        color_correction  CC_WINTER
> elseif PH_SPRING          color_correction  CC_SPRING
> elseif PH_SPRING_B        color_correction  CC_SPRING
> elseif PH_SPRING_C        color_correction  CC_SPRING
> elseif PH_MEDISOUTH        color_correction  CC_SUMMER
> elseif PH_TROPHICALSOUTH  color_correction  CC_RAINFOREST
> elseif PH_TROPHICALEAST    color_correction  CC_JUNGLE
> elseif PH_ASIAN           color_correction  CC_SUMMER
> elseif PH_ASIAN_B          color_correction  CC_STEPPES
> elseif PH_AUTUMN          color_correction  CC_AUTUMN
> elseif PH_AUTUMN_B        color_correction  CC_AUTUMN
> elseif PH_FROZEN          color_correction  CC_ARCTIC
> else
> endif
> /* Placing WOODIES_B */
> create_terrain WOODIES_B
> {
>   base_terrain           WOODIES      /* Terrain type to create new terrain from */
>   land_percent             40        /* How much WOODIES_B is present on terrain in percent */
>   number_of_clumps         128        /* Number of clumps to be created */
>   set_scale_by_groups                /* Scales clumps by map size */
>   set_avoid_player_start_areas      /* Sets terrain generation to avoid player base area */
>   clumping_factor         10        /* How much WOODIES_B prefer to be together next to other tiles of the same clump. */
> }
> // Placing WOODIES_C
> create_terrain WOODIES_C
> {
>   base_terrain           WOODIES      /* Terrain type to create new terrain from */
>   land_percent             20        /* How much WOODIES_C is present on terrain in percent */
>   number_of_clumps         64        /* Number of clumps to be created */
>   set_scale_by_groups                /* Scales clumps by map size */
>   set_avoid_player_start_areas      /* Sets terrain generation to avoid player base area */
>   clumping_factor         10        /* How much WOODIES_C prefer to be together next to other tiles of the same clump. */
> }
>
> /* OBJECTS_GENERATION: Places units, buildings, and resources on the map */
> /* Town Center placement - placed at land origin for every player */
> create_object TOWN_CENTER
> {
>   set_place_for_every_player        /* Places TC for each player land */
>   group_placement_radius       1     /* Groups placed within 3-tile radius (default+1) */
>   min_distance_to_players     0      /* Placed at land origin */
>   max_distance_to_players     0     /* Placed at land origin */
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** That is a remark as C or XS writes it. Here only `/* ... */` is one, with spaces inside the marks.

```rms
/* Placing WOODIES_C */
```

**2.** `create_object TOWN_CENTER` has no business in the section before it. Its own heading, `<OBJECTS_GENERATION>`, has been lost.

```rms
<OBJECTS_GENERATION>
/* Town Center placement - placed at land origin for every player */
create_object TOWN_CENTER
{
  set_place_for_every_player        /* Places TC for each player land */
  group_placement_radius       1     /* Groups placed within 3-tile radius (default+1) */
  min_distance_to_players     0      /* Placed at land origin */
  max_distance_to_players     0     /* Placed at land origin */
}
```

Nothing else here troubles me. Try it in the game.

---

### 563

> **They ask:** Debug this piece of a random map script.
>
> ```rms
> <PLAYER_SETUP>
>   random_placement
>
> /* ****************************************************** */
>
> <LAND_GENERATION>
> base_terrain DESERT
>
> create_player_lands
> {
>   land_id 4
>   terrain_type  DIRT
>   land_percent                     0
>   base_size                        20
>   border_fuzziness                 15
>   clumping_factor                  15
> }
>
> /* ****************************************************** */
> <TERRAIN_GENERATION>
>
> /* PRIMARY FOREST */
> create_terrain PALM_DESERT
> {
>   base_terrain                   DESERT
>   spacing_to_other_terrain_types 8
>   land_percent                   7
>   number_of_clumps               9
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> /* PRIMARY FOREST */
> create_terrain PALM_DESERT
> {
>   base_terrain                   DIRT
>   spacing_to_other_terrain_types 1
>   land_percent                   1
>   number_of_clumps               8
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> create_terrain DIRT
> {
>   base_terrain                   DESERT
>   number_of_clumps               1000
>   spacing_to_other_terrain_types 0
>   land_percent                   100
>   set_scale_by_size
> }
>
> create_terrain DIRT3
> {
>   base_terrain                   DIRT
>   number_of_clumps               16
>   spacing_to_other_terrain_types 0
>   land_percent                   5
>   set_scale_by_size
> }
> ```

**Vitruvius:** `land_id` inside `create_player_lands` is the cause. A land with an id no longer counts as the land of a player, so what is placed with `set_place_for_every_player` is not placed, the Town Centers too. Give ids only to lands made with `create_land`.

Here it is as it should be:

```rms
create_player_lands
{
  terrain_type  DIRT
  land_percent                     0
  base_size                        20
  border_fuzziness                 15
  clumping_factor                  15
}
```

Everything else may stay as it is. Generate the map and see.

---

### 564

> **They ask:** Check the braces and the spelling for me.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DIRT2 {
>   base_terrain GRASS
>   land_percent 100
>   number_of_clumps 9320
>   set_scale_by_groups
>   height_limits 1 7
> }
> create_terrain DLC_ROCK {
>   base_terrain DIRT2
>   land_percent 100
>   number_of_clumps 9320
>   set_scale_by_groups
>   height_limits 3 7
> }
> create_terrain DESERT {
>   base_terrain DLC_ROCK
>   land_percent 100
>   number_of_clumps 9320
>   set_scale_by_groups
>   height_limits 6 7
> }
>
> /* forests */
> create_terrain FOREST {
>   base_terrain GRASS
>   land_percent 10
>   number_of_clumps 30
>   set_scale_by_groups
> }
>
> create_terrain PALM_DESERT {
>   base_terrain DESERT
>   land_percent 4
>   number_of_clumps 16
>   set_scale_by_groups
> }
>
> /* terrain mixing */
> create_terrain GRASS2 {
>   base_terrain GRASS
>   land_percent 15
>   number_of_clumps 15
>   set_scale_by_groups
>   terrain_mask 1
> }
> ```

**Vitruvius:** This piece is sound: every one of the 6 blocks is closed, and every command is spelled rightly and stands where it belongs. Leave it as it is. If something looks odd in the game, tell me what you see and show me the rest.

---

### 565

> **They ask:** Can you mend this?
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
>     set_scaleby_groups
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
>     number_of_clumps 24
>     set_scale_by_groups
>     clumping_factor -10
>     terrain_mask 1
>     beach_terrain BEACH_TERRAIN
>   }
> ```

**Vitruvius:** In `create_terrain WATER_AZURE` the word `set_scaleby_groups` is misspelt. It should be `set_scale_by_groups`. There is no error message for this, so the line simply does nothing.

Here it is as it should be:

```rms
create_terrain WATER_AZURE
{
  base_terrain WATER_SHALLOW
  number_of_tiles 24
  number_of_clumps 12
  set_scale_by_groups
  terrain_mask 1
  beach_terrain BEACH_TERRAIN
}
```

The rest is in order. I take for granted that `BEACH_TERRAIN`, `SPAWN_BLEND_A`, `SPAWN_TERRAIN`, `SPAWN_BLEND_B`, `SPAWN_BLEND_C` are defined in a part you did not send.

---

### 566

> **They ask:** Debug this piece of a random map script.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DEEP_WATER
> {
> base_terrain MED_WATER
> number_of_clumps               6
> spacing_to_other_terrain_types 3
> land_percent 9
> }
>
> create_terrain FOREST
> {
>   base_terrain                   GRASS
>   spacing_to_other_terrain_types 5
>   land_percent                   12
>   number_of_clumps               10
>   set_scale_by_groups
> }
>
> <ELEVATION_GENERATION>
> if TINY_MAP
> create_elevation        7
> {
>   base_terrain                     GRASS
>   number_of_clumps     20
>   number_of_tiles     800
>   set_scale_by_groups
>   set_scale_by_size
> }
> endif
>
> if SMALL_MAP
> create_elevation        7
> {
>   base_terrain                     GRASS
>   number_of_clumps     20
>   number_of_tiles     1100
>   set_scale_by_groups
>   set_scale_by_size
> }
> endif
>
> if MEDIUM_MAP
> create_elevation        7
> {
>   base_terrain                     GRASS
>   number_of_clumps     20
>   number_of_tiles     1600
>   set_scale_by_groups
>   set_scale_by_size
> }
> ```

**Vitruvius:** The `endif` that belongs to `if MEDIUM_MAP` is gone. Each `if` needs one, however many `elseif` stand between.

Put this in its place:

```rms
if MEDIUM_MAP
create_elevation        7
{
  base_terrain                     GRASS
  number_of_clumps     20
  number_of_tiles     1600
  set_scale_by_groups
  set_scale_by_size
}
endif
```

The rest of the piece is sound. The game has the last word.

---

### 567

> **They ask:** I made a mess of this. What must I change?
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
>   Base_Terrain                   LEAVES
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
> }
>
> /* CLEANING BASES*/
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
> }
> number_of_clumps      1000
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
>   terrain_to_place_on GRASS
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

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** `Base_Terrain` has capitals, and this language tells large letters from small ones. Commands are written small: `base_terrain`.

```rms
create_terrain WOODIES
{
  base_terrain                   LEAVES
  spacing_to_other_terrain_types 0
  number_of_tiles     86
  number_of_clumps               1
  set_avoid_player_start_areas
}
```

**2.** `*/` sticks to the word before it, so the game does not see where the remark ends, and goes on treating the script as remark.

```rms
/* CLEANING BASES */
```

**3.** The block of `create_terrain LAYER_A` is closed one line too early, and `number_of_clumps      1000` is left outside. A setting counts only between the braces.

```rms
create_terrain LAYER_A
{
  base_terrain                   GRASS3
  land_percent     100
  number_of_clumps      1000
}
```

**4.** In `create_terrain LAYER_A` stands `terrain_to_place_on GRASS`, a word for `create_object`. `create_terrain` does not know it.

```rms
create_terrain LAYER_A
{
  base_terrain                   DIRT2
  land_percent     100
  number_of_clumps      1000
}
```

The rest of the piece is sound. The game has the last word.

---

### 568

> **They ask:** The GOLD near each town is missing.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object GOLD
> {
>   number_of_objects 4
>   group_placement_radius 3
>   set_tight_grouping
>   set_place_for_every_player
>   min_distance_to_players 21
>   find_closest
>   avoid_actor_area 6020
>   min_distance_group_placement 3
>   max_distance_to_other_zones 7
>   avoid_forest_zone 1
>   avoid_cliff_zone 3
>   actor_area 62
>   actor_area_radius 5
>     avoid_actor_area 14 /* berries */
>     avoid_actor_area 1400
>     avoid_actor_area 12 /* Primary gold, only use if no ew */
>   avoid_actor_area 61  /* medium gold */
>   avoid_actor_area 1212  /* blank object on the primary gold - further distance than actor area 12 */
>   min_distance_group_placement 3
> }
>
> create_object STONE
> {
>   number_of_objects 5
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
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
> ```

**Vitruvius:** `set_gaia_object_only` is missing. No player can own GOLD, so `set_place_for_every_player` needs it beside it, or nothing is placed.

Mended:

```rms
create_object GOLD
{
  number_of_objects 4
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 21
  find_closest
  avoid_actor_area 6020
  min_distance_group_placement 3
  max_distance_to_other_zones 7
  avoid_forest_zone 1
  avoid_cliff_zone 3
  actor_area 62
  actor_area_radius 5
    avoid_actor_area 14 /* berries */
    avoid_actor_area 1400
    avoid_actor_area 12 /* Primary gold, only use if no ew */
  avoid_actor_area 61  /* medium gold */
  avoid_actor_area 1212  /* blank object on the primary gold - further distance than actor area 12 */
  min_distance_group_placement 3
}
```

The rest is in order.

---

### 569

> **They ask:** Only the wrong line and the right one, please.
>
> ```rms
> <OBJECTS_GENERATION>
> /* neutral gold */
> create_object GOLD {
>   terrain_to_place_on DLC_DRYGRASS
>   if TINY_MAP
>     number_of_groups 2
>     number_of_objects 3
>     temp_min_distance_group_placement 52
>   elseif SMALL_MAP
>     number_of_groups 3
>     number_of_objects 3
>     temp_min_distance_group_placement 56
>   elseif MEDIUM_MAP
>     number_of_groups 9999
>     number_of_objects 4
>     temp_min_distance_group_placement 56
>   elseif LARGE_MAP
>     number_of_groups 9999
>     number_of_objects 4
>     temp_min_distance_group_placement 56
>   else
>     number_of_groups 9999
>     number_of_objects 4
>     temp_min_distance_group_placement 64
>   endif
>     group_placement_radius 2
>     set_tight grouping
>     set_gaia_object_only
>   min_distance_group_placement 4
>   min_distance_to_players 36
>   set_circular_placement
>   avoid_forest_zone 3
> }
>
> /* neutral stone */
> create_object STONE {
>   terrain_to_place_on DLC_DRYGRASS
>   if TINY_MAP    number_of_objects 2
>   elseif SMALL_MAP  number_of_objects 2
>   elseif MEDIUM_MAP
>     number_of_groups 9999
>     number_of_objects 3
>     temp_min_distance_group_placement 56
>   elseif LARGE_MAP
>     number_of_groups 9999
>     number_of_objects 4
>     temp_min_distance_group_placement 56
>   elseif HUGE_MAP
>     number_of_groups 9999
>     number_of_objects 4
>     temp_min_distance_group_placement 60
>   else
>     number_of_groups 9999
>     number_of_objects 4
>     temp_min_distance_group_placement 64
>   endif
>     group_placement_radius 2
>     set_tight_grouping
>     set_gaia_object_only
>   min_distance_group_placement 4
>   min_distance_to_players 36
>   set_circular_placement
>   avoid_forest_zone 3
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

### 570

> **They ask:** I pasted something and now the script is not read properly.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain SPAWN_TERRAIN { base_terrain SPAWN_FOREST_EDGE land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
>   create_terrain SPAWN_TERRAIN { base_terrain SPAWN_FOREST_VARIATION land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
>   create_terrain SPAWN_TERRAIN { base_terrain SPAWN_FOREST land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
>   create_terrain SPAWN_TERRAIN { base_terrain SPAWN_FOREST_EDGE land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
> }
>   create_terrain SPAWN_TERRAIN { base_terrain SPAWN_FOREST_VARIATION land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
> ```

**Vitruvius:** After `create_terrain SPAWN_TERRAIN` stands a second `}` that closes nothing. Take it out.

Here it is as it should be:

```rms
create_terrain SPAWN_TERRAIN { base_terrain SPAWN_FOREST_EDGE land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
```

The rest of the piece is sound. The game has the last word. I take for granted that `SPAWN_TERRAIN`, `SPAWN_FOREST_EDGE`, `SPAWN_FOREST_VARIATION`, `SPAWN_FOREST` are defined in a part you did not send.

---

### 571

> **They ask:** Give me a full list of what is broken, and the cure for each.
>
> ```rms
> <OBJECTS_GENERATION>
> // extra stone
> create_object STONE {
>     number_of_groups 9320
>   number_of_objects 3
>     group_placement_radius 1
>     set_tight grouping
>     set_gaia_object_only
>   min_distance_to_players 36
>   set_circular_placement
>   min_distance_group_placement 4
>   temp_min_distance_group_placement 54
>   avoid_forest_zone 1
> }
>
> /*extra animals  */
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
>   number_of_objects 3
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
>   set_tight_grouping
>   number_of_objects 1
>   set_gaia_object_only
>   min_distance_group_placement 4
>   temp_min_distance_group_placement 32
>   min_distance_to_players 40
>   set_circular_placement
> }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** That is a remark as C or XS writes it. Here only `/* ... */` is one, with spaces inside the marks.

```rms
/* extra stone */
```

**2.** `set_tight grouping` must be one word: `set_tight_grouping`. Cut in two, it is no command, and the setting is lost.

```rms
create_object STONE {
    number_of_groups 9320
  number_of_objects 3
    group_placement_radius 1
    set_tight_grouping
    set_gaia_object_only
  min_distance_to_players 36
  set_circular_placement
  min_distance_group_placement 4
  temp_min_distance_group_placement 54
  avoid_forest_zone 1
}
```

**3.** `/*` sticks to the word behind it. The game splits the script at spaces, so it does not see the mark, and reads your remark as commands.

```rms
/* extra animals  */
```

**4.** `set_loose_grouping` and `set_tight_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_loose_grouping`, which stands first; if you want the other, change the word.

```rms
create_object WOLF {
  number_of_groups 9320
  set_loose_grouping
  number_of_objects 1
  set_gaia_object_only
  min_distance_group_placement 4
  temp_min_distance_group_placement 32
  min_distance_to_players 40
  set_circular_placement
}
```

Everything else may stay as it is. Generate the map and see.

---

### 572

> **They ask:** I think I mistyped a name somewhere.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain GRASS_SNOW {
>   base_terrain ICE
>   land_percent 99
>   number_of_clumps 999
>   spacing_to_other_terrain_types 1
> }
>
> create_terrain LEAVES {
>   base_terrain BAMBOO
>   land_percent 99
>   number_of_clumps 999
>   spacing_to_other_terrain_types 2
> }
>
> create_terrain ICE {
>   base_terrain BAMBOO
>   land_percent 99
>   number_of_clumps 999
>   spacing_to_other_terrain_types 1
> }
>
> create_terrain BAMBOO {
>   base_terrain LEAVES
>   land_percent 99
>   number_of_clumps 999
> }
>
> create_terrain LEAVES {
>   base_terrain BAMBOO
>   land_percent 99
>   number_of_clumps 999
>   spacing_to_other_terrain_types 2
> }
>
> create_terrain ICE {
>   base_terrain BMBOO
>   land_percent 99
>   number_of_clumps 999
>   spacing_to_other_terrain_types 1
> }
>
> create_terrain BAMBOO {
>   base_terrain LEAVES
>   land_percent 99
>   number_of_clumps 999
> }
> ```

**Vitruvius:** `BMBOO` is a slip for `BAMBOO`. Names must be right to the last letter, and the game gives no warning.

Here it is as it should be:

```rms
create_terrain ICE {
  base_terrain BAMBOO
  land_percent 99
  number_of_clumps 999
  spacing_to_other_terrain_types 1
}
```

The rest is in order.

---

### 573

> **They ask:** Please check this before I share the map.
>
> > *[Map of 3,298 characters, whole in the lesson itself.]*

**Vitruvius:** I find no fault in it: every one of the 13 blocks is closed, each `if` has its `endif` and the lots are closed and make a full hundred, and every command is spelled rightly and stands where it belongs. I take for granted that `PRIMARY_LAND_TYPE` is defined in a part you did not send. So I change nothing. I will not invent a fault to please you.

---

### 574

> **They ask:** How large will this get? I am confused by my own script.
>
> > *[Map of 3,251 characters, whole in the lesson itself.]*

**Vitruvius:** `land_percent` and `number_of_tiles` exclude each other, and `create_terrain BASE_TERRAIN` has both. Keep one. I kept the percentage, for that grows with the size of the map.

Put this in its place:

```rms
create_terrain BASE_TERRAIN
{
  base_terrain RESTRICTION_TERRAIN
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
  terrain_mask 1
}
```

The rest of the piece is sound. The game has the last word. I take for granted that `BASE_BLEND_C`, `BASE_TERRAIN`, `BEACH_FOREST`, `BEACH_TERRAIN`, `RESTRICTION_TERRAIN` are defined in a part you did not send.

---

### 575

> **They ask:** Just show me the faulty line and its cure.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain WATER_SHALLOW
>   {
>     base_terrain PLACEHOLDER_TERRAIN_A
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain WATER_MEDIUM
>   {
>     base_terrain WATER_SHALLOW
>     land_percent 100
>     number_of_clumps 512
>     spacing_to_other_terrain_types 4
>   }
>
>   create_terrain WATER_DEEP
>   {
>     base_terrain WATER_MEDIUM
>     land_percent 100
>     number_of_clumps 512
>     spacing_to_other_terrain_types 4
>   }
>
>   create_terrain WATER_SHALLOW
>   {
>     base_terrain WATER_MEDIUM
>     land_percent 2
>     number_of_clumps
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain WATER_SHALLOW
>   {
>     base_terrain WATER_MEDIUM
>     land_percent 2
>     number_of_clumps 16
>     set_scale_by_groups
>     terrain_mask 2
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>     base_terrain WATER_DEEP
>     land_percent 100
>     number_of_clumps 512
>     spacing_to_other_terrain_types 4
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
>   create_terrain WATER_SHALLOW
>   {
>     base_terrain WATER_DEEP
>     land_percent 2
>     number_of_clumps 16
>     set_scale_by_groups
>     terrain_mask 2
>   }
> ```

**Vitruvius:** Wrong:

```rms
number_of_clumps
```

Right:

```rms
number_of_clumps 16
```

`number_of_clumps` stands there without its number. It needs one. Which you had, I cannot see; I wrote 16, so change it if you meant another.

---

### 576

> **They ask:** Give me a full list of what is broken, and the cure for each.
>
> ```rms
> <PLAYER_SETUP>
> effect_amount GAIA_SET_ATTRIBUTE TURKEY ATTR_HITPOINTS 0
> effect_amount SET_ATTRIBUTE TURKEY ATTR_NAME_ID 5734
> effect_amount SET_ATTRIBUTE TURKEY ATTR_ICON_ID 157
>
> /* prevent relics on ice */
> effect_amount GAIA_SET_ATTRIBUTE RELIC ATTR_TERRAIN_ID 8
>
> /* =================================================================================================== */
> <LAND_GENERATION>
> base_terrain WATER
>
> create_player_lands {
>   land_id 8
>   terrain_type ICE_SHALLOWS
>   base_size 12
>   land_percent 78
>   left_border 16
>   right_border 16
>   top_border 16
>   bottom_border 16
>   border_fuzziness 1
>   zone 1
> }
>
> /* =================================================================================================== */
>
> create_elevation 3 {
>   base_terrain ICE_SHALLOWS
>   if TINY_MAP  number_of_clumps 10
>   elseif SMALL_MAP  number_of_clumps 15
>   elseif MEDIUM_MAP  number_of_clumps 20
>   elseif LARGE_MAP  number_of_clumps 27
>   elseif HUGE_MAP    number_of_clumps 33
>   elseif GIGANTIC_MAP  number_of_clumps 40
>   elseif LUDIKRIS_MAP  number_of_clumps 160
>   endif
>   number_of_tiles 1500
>   set_scale_by_size
>   enable_balanced_elevation
> }
>
> /* ===================================================================================================
> <TERRAIN_GENERATION>
>
> color_correction CC_WINTER
>
> create_terrain DLC_NEWSHALLOW {
>   base_terrain ICE_SHALLOWS
>   land_percent 100
>   number_of_clumps 9320
>   set_scale_by_groups
>   terrain_mask 1
> }
> create_terrain SNOW_LIGHT {
>   base_layer DLC_NEWSHALLOW
>   land_percent 100
>   number_of_clumps 9320
>   set_scale_by_groups
>   spacing_to_other_terrain_types 2
>   terrain_mask 1
> }
> create_terrain SNOW_STRONG {
>   base_layer SNOW_LIGHT
>   land_percent 100
>   number_of_clumps 9320
>   set_scale_by_groups
>   spacing_to_other_terrain_types 1
>   terrain_mask 1
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `land_id` inside `create_player_lands` is the cause. A land with an id no longer counts as the land of a player, so what is placed with `set_place_for_every_player` is not placed, the Town Centers too. Give ids only to lands made with `create_land`.

```rms
create_player_lands {
  terrain_type ICE_SHALLOWS
  base_size 12
  land_percent 78
  left_border 16
  right_border 16
  top_border 16
  bottom_border 16
  border_fuzziness 1
  zone 1
}
```

**2.** `create_elevation 3` has no business in the section before it. Its own heading, `<ELEVATION_GENERATION>`, has been lost.

```rms
<ELEVATION_GENERATION>

create_elevation 3 {
  base_terrain ICE_SHALLOWS
  if TINY_MAP  number_of_clumps 10
  elseif SMALL_MAP  number_of_clumps 15
  elseif MEDIUM_MAP  number_of_clumps 20
  elseif LARGE_MAP  number_of_clumps 27
  elseif HUGE_MAP    number_of_clumps 33
  elseif GIGANTIC_MAP  number_of_clumps 40
  elseif LUDIKRIS_MAP  number_of_clumps 160
  endif
  number_of_tiles 1500
  set_scale_by_size
  enable_balanced_elevation
}
```

**3.** The `*/` at the end of this remark is missing, and the remark swallows what comes after it. A later `*/` does not save you, for remarks may stand inside one another, and each needs its own end.

```rms
/* =================================================================================================== */
```

The rest is in order. I take for granted that `ICE_SHALLOWS` is defined in a part you did not send.

---

### 577

> **They ask:** What is wrong in this part of my map?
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
> }
> beach_terrain BEACH_TERRAIN
>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>     base_terrain WATER_SHALLOW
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

**Vitruvius:** `beach_terrain BEACH_TERRAIN` stands below the `}` of `create_terrain WATER_SHALLOW`, outside every block, and there it means nothing. It belongs inside.

So it should stand:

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

I found nothing else wrong in what you sent. I take for granted that `BEACH_TERRAIN` is defined in a part you did not send.

---

### 578

> **They ask:** There is no VILLAGER on my map at all.
>
> ```rms
> /* =================================================================================================== */
> <OBJECTS_GENERATION>
>
> /* player starting objects */
> create_object TOWN_CENTER {
>   set_place_for_every_player
>   max_distance_to_players 0
> }
> create_object VILLAGER {
>   set_place_for_every_player
>   min_distance_to_players 7
>   max_distance_to_players 5
>   set_circular_placement
>   min_distance_group_placement 1
> }
>
> create_object BLANKOBJECT {
>   number_of_objects 4
>   set_place_for_every_player
>   min_distance_to_players 23
>   max_distance_to_players 23
>   find_closest
>   actor_area 1
>   actor_area_radius 5
> }
>
> create_object BLANKOBJECT {
>   number_of_objects 4
>   set_place_for_every_player
>   min_distance_to_players 23
>   max_distance_to_players 23
>   find_closest
>   actor_area 2
>   actor_area_radius 2
> }
> ```

**Vitruvius:** `VILLAGER` must lie at least 7 tiles from the players and at most 5. No tile does both, so none is placed. The two numbers have changed places.

Here it is as it should be:

```rms
create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 5
  max_distance_to_players 7
  set_circular_placement
  min_distance_group_placement 1
}
```

Nothing else here troubles me. Try it in the game.

---

### 579

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain DESERT_MOUNTAIN_TERRAIN { base_terrain CORNER_TERRAIN land_percent 100 number_of_clumps 512 terrain_mask 1 }
>   create_terrain DESERT_MOUNTAIN_TERRAIN { base_terrain CORNER_TERRAIN land_percent 100 number_of_clumps 512 terrain_mask 1 }
>
>   create_terrain CORNER_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 Number_Of_Clumps 512 }
>   create_terrain CORNER_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
>   create_terrain CORNER_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
>   create_terrain CORNER_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
> }
>   create_terrain CORNER_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
>   create_terrain CORNER_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 1000 number_of_clumps 512 }
>   create_terrain CORNER_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
>   create_terrain CORNER_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
>
>   create_terrain CORNER_BLEND
>   {
>     base_terrain CORNER_TERRAIN
>     number_of_tiles 64
>     number_of_clumps 5
>     clumping_factor 20
>     terrain_mask 1
>   }
>
>   create_terrain SHALLOWS
>   {
>     base_terrain WATER_AZURE
>     number_of_tiles 128
>     number_of_clumps 5
>     clumping_factor 20
>     set_avoid_player_start_areas
>   }
>
>   create_terrain WATER_SHALLOW { base_terrain WATER_AZURE land_percent 100 number_of_clumps 512 }
>   create_terrain WATER_SHALLOW { base_terrain WATER_AZURE land_percent 100 number_of_clumps 512 }
>   create_terrain WATER_SHALLOW { base_terrain WATER_AZURE land_percent 100 number_off_clumps 512 }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** Commands are written in small letters only. `Number_Of_Clumps` is not the same word as `number_of_clumps`, so the game does not know it.

```rms
create_terrain CORNER_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
```

**2.** There is one `}` too many: the block of `create_terrain CORNER_TERRAIN` is already closed when it comes.

```rms
create_terrain CORNER_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
```

**3.** A percentage cannot pass 100, and here it does. I took the zeros away, which leaves 100. If you meant another share, write that.

```rms
create_terrain CORNER_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
```

**4.** In `create_terrain WATER_SHALLOW` the word `number_off_clumps` is misspelt. It should be `number_of_clumps`. There is no error message for this, so the line simply does nothing.

```rms
create_terrain WATER_SHALLOW { base_terrain WATER_AZURE land_percent 100 number_of_clumps 512 }
```

I found nothing else wrong in what you sent. I take for granted that `DESERT_MOUNTAIN_TERRAIN`, `CORNER_TERRAIN`, `CORNER_BLEND` are defined in a part you did not send.

---

### 580

> **They ask:** The name I defined is not known further down.
>
> > *[Map of 3,386 characters, whole in the lesson itself.]*

**Vitruvius:** Name and number have changed places. First comes the name: `#const CONFINED_INCREASE 1`.

So it should stand:

```rms
#const CONFINED_INCREASE 1
```

Everything else may stay as it is. Generate the map and see. I take for granted that `BASE_TERRAIN`, `SPAWN_TERRAIN` are defined in a part you did not send.

---

### 581

> **They ask:** What is wrong in this part of my map?
>
> ```rms
> <LAND_GENERATION>
>   create_player_lands
>   {
>     terrain_type GRASS
>     land_percent 100
>     base_size 14
>     border_fuzziness 15
>     clumping_factor 15
> if TINY_MAP
> set_zone_by_team
> else
> start random
> percent_chance 70
> set_zone_randomly
> percent_chance 30
> set_zone_by_team
> end_random
>
> endif
>
> other_zone_avoidance_distance 22
>   }
>
> <TERRAIN_GENERATION>
>
>   create_terrain WATER
>   {
>   base_terrain BEACH
>     land_percent 100
>     number_of_clumps 25
>     spacing_to_other_terrain_types 6
>   }
>
>   create_terrain PINE_FOREST
>   {
>   base_terrain GRASS
>     land_percent 12
>     number_of_clumps 25
>     clumping_factor 100
>     spacing_to_other_terrain_types 2
>     set_avoid_player_start_areas
>     set_scale_by_groups
>   } #define STANDARD_RESOURCES #define TEAM_RANDOM
>
> /* ****************************************************** */
>
> <OBJECTS_GENERATION> #define TCMODE
> ```

**Vitruvius:** `start random` must be one word: `start_random`. Cut in two, no lot begins here.

Put this in its place:

```rms
create_player_lands
  {
    terrain_type GRASS
    land_percent 100
    base_size 14
    border_fuzziness 15
    clumping_factor 15
if TINY_MAP
set_zone_by_team
else
start_random
percent_chance 70
set_zone_randomly
percent_chance 30
set_zone_by_team
end_random

endif

other_zone_avoidance_distance 22
  }
```

The rest of the piece is sound. The game has the last word.

---

### 582

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain FOREST_PLACEHOLDER
>   {
>   number_of_objects 5
>     base_terrain BASE_TERRAIN
>
>     if RND_GLOBAL_FOREST_SIZE_SMALL
>       land_percent (6 * CONFINED_INCREASE)
>     elseif RND_GLOBAL_FOREST_SIZE_MEDIUM
>       land_percent (8 * CONFINED_INCREASE)
>     elseif RND_GLOBAL_FOREST_SIZE_LARGE
>       land_percent (10 * CONFINED_INCREASE)
>     endif
>
>     if RND_GLOBAL_FOREST_AMOUNT_FEW
>       number_of_clumps (10 * CONFINED_INCREASE)
>     elseif RND_GLOBAL_FOREST_AMOUNT_NORMAL
>       number_of_clumps (12 * CONFINED_INCREASE)
>     elseif RND_GLOBAL_FOREST_AMOUNT_MANY
>       number_of_clumps (14 * CONFINED_INCREASE)
>     endif
>
>     set_scale_by_groups
>     set_avoid_player_start_areas
>     spacing_to_other_terrain_types 6
>   }
>
>   if DEATH_MATCH
>   else
>     if RND_GLOBAL_FOREST_PONDS_NONE
>     else if CONFINED_SETUP
>     else
>       create_terrain WATER_SHALLOW
>       {
>         base_terrain FOREST_PLACEHOLDER
>
>         if RND_GLOBAL_FOREST_PONDS_FEW
>           number_of_tiles 16
>           number_of_clumps 2
>         elseif RND_GLOBAL_FOREST_PONDS_NORMAL
>           number_of_tiles 32
>           number_of_clumps 4
>         elseif RND_GLOBAL_FOREST_PONDS_MANY
>           number_of_tiles 48
>           number_of_clumps 6
>         endif
>
>         set_scale_by_size
>         set_scale_by_groups
>         spacing_to_other_terrain_types 1
>       }
>     endif
>
>     create_terrain STRAGGLER_FOREST
>     {
>       base_terrain BASE_TERRAIN
>       number_of_tiles 64
>       number_of_clumps 3
>       clumping_factor rnd(20,40)
>       set_scale_by_groups
>       set_avoid_player_start_areas
>       spacing_to_other_terrain_types 6
>
>     create_terrain STRAGGLER_FOREST_VARIATION
>     {
>       base_terrain STRAGGLER_FOREST
>       number_of_tiles 24
>       number_of_clumps 24
>       set_scale_by_groups
>     }
>   endif
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `number_of_objects 5` has no meaning inside `create_terrain`. It belongs in `create_object`. Here the game passes over it, so I took it out.

```rms
create_terrain FOREST_PLACEHOLDER
{
  base_terrain BASE_TERRAIN

  if RND_GLOBAL_FOREST_SIZE_SMALL
    land_percent (6 * CONFINED_INCREASE)
  elseif RND_GLOBAL_FOREST_SIZE_MEDIUM
    land_percent (8 * CONFINED_INCREASE)
  elseif RND_GLOBAL_FOREST_SIZE_LARGE
    land_percent (10 * CONFINED_INCREASE)
  endif

  if RND_GLOBAL_FOREST_AMOUNT_FEW
    number_of_clumps (10 * CONFINED_INCREASE)
  elseif RND_GLOBAL_FOREST_AMOUNT_NORMAL
    number_of_clumps (12 * CONFINED_INCREASE)
  elseif RND_GLOBAL_FOREST_AMOUNT_MANY
    number_of_clumps (14 * CONFINED_INCREASE)
  endif

  set_scale_by_groups
  set_avoid_player_start_areas
  spacing_to_other_terrain_types 6
}
```

**2.** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

```rms
if RND_GLOBAL_FOREST_PONDS_NONE
elseif CONFINED_SETUP
else
  create_terrain WATER_SHALLOW
  {
    base_terrain FOREST_PLACEHOLDER

    if RND_GLOBAL_FOREST_PONDS_FEW
      number_of_tiles 16
      number_of_clumps 2
    elseif RND_GLOBAL_FOREST_PONDS_NORMAL
      number_of_tiles 32
      number_of_clumps 4
    elseif RND_GLOBAL_FOREST_PONDS_MANY
      number_of_tiles 48
      number_of_clumps 6
    endif

    set_scale_by_size
    set_scale_by_groups
    spacing_to_other_terrain_types 1
  }
endif
```

**3.** The block of `create_terrain STRAGGLER_FOREST` is opened and never closed: its `}` is missing. What follows is then read as if it still belonged to that block.

```rms
create_terrain STRAGGLER_FOREST
{
  base_terrain BASE_TERRAIN
  number_of_tiles 64
  number_of_clumps 3
  clumping_factor rnd(20,40)
  set_scale_by_groups
  set_avoid_player_start_areas
  spacing_to_other_terrain_types 6
}
```

The rest of the piece is sound. The game has the last word. I take for granted that `FOREST_PLACEHOLDER`, `BASE_TERRAIN`, `STRAGGLER_FOREST`, `STRAGGLER_FOREST_VARIATION` are defined in a part you did not send.

---

### 583

> **They ask:** I think I mistyped a name somewhere.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain SNOW
> {
> base_terrain DIRT_SNOW
>      land_percent 100
>      number_of_clumps 10
> }
> create_terrain SNOW
> {
> base_terrain DIRT_SNOW
>      land_percent 100
>      number_of_clumps 10
> }
> create_terrain SNOW
> {
> base_terrain DIRT_SNOW
>      land_percent 100
>      number_of_clumps 10
> }
> create_terrain SNOW
> {
> base_terrain DIRT_SNOW
>      land_percent 100
>      number_of_clumps 10
> }
> create_terrain SNOW
> {
> base_terrain DIRT_SNOW
>      land_percent 100
>      number_of_clumps 10
> }
> create_terrain SNOW
> {
> base_terrain DIRT_SNOW
>      land_percent 100
>      number_of_clumps 10
> }
> create_terrain SNOW
> {
> base_terrain DIRT_SONW
>      land_percent 100
>      number_of_clumps 10
> }
> create_terrain SNOW
> {
> base_terrain DIRT_SNOW
>      land_percent 100
>      number_of_clumps 10
> }
> create_terrain SNOW
> {
> base_terrain DIRT_SNOW
>      land_percent 100
>      number_of_clumps 10
> }
> create_terrain SNOW_FOREST
> {
> base_terrain SNOW
>      spacing_to_other_terrain_types 5
>      land_percent 10
>      number_of_clumps 14
>      set_avoid_player_start_areas
>      set_scale_by_groups
> }
>
> create_terrain MED_WATER
> {
>      base_terrain WATER
>      number_of_clumps 10
>      spacing_to_other_terrain_types 2
>      land_percent 70
> }
> ```

**Vitruvius:** `DIRT_SONW` is a slip for `DIRT_SNOW`. Names must be right to the last letter, and the game gives no warning.

Here it is as it should be:

```rms
create_terrain SNOW
{
base_terrain DIRT_SNOW
     land_percent 100
     number_of_clumps 10
}
```

The rest is in order.

---

### 584

> **They ask:** I think there is a mistake in this part. Where?
>
> ```rms
> <CONNECTION_GENERATION>
> /* custom beach code */
> create_connect_all_lands {
> replace_terrain BEACH SANDBANK_TERRAIN
> terrain_size PLAYER_LAND_TERRAIN 960 0
> }
>
> /* =================================================================================================== */
> <OBJECTS_GENERATION>
>
> create_object SWAMP_FILLER_TREE {
>   terrain_to_place_on SWAMP_FOREST
>   number_of_objects 9320
>   set_scaling_to_map_size
> }
>
> create_object REED_TREE {
>   terrain_to_place_on SANDBANK_TERRAIN
>   number_of_groups 9320
>   set_scaling_to_map_size
>   number_of_objects 60
>   temp_min_distance_group_placement 8
>   if DESERT_MAP  second_object PALMTREE
>   elseif SAVANNAH_MAP  second_object PALMTREE
>   elseif TROPICAL_MAP  second_object PALMTREE
>   endif
> }
> ```

**Vitruvius:** This piece is sound: every one of the 3 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. I take for granted that `SANDBANK_TERRAIN`, `PLAYER_LAND_TERRAIN`, `SWAMP_FILLER_TREE`, `SWAMP_FOREST`, `REED_TREE` are defined in a part you did not send. If the map still misbehaves, the cause lies in another part: send me that one too.

---

### 585

> **They ask:** Please find the mistake.
>
> ```rms
> <LAND_GENERATION>
> base_terrain WATER
> start_random
> percent_chance 50
>     create_player_lands
>     {
>       terrain_type  GRASS
>       land_percent                     100
>       left_border                      6
>       right_border                     6
>       top_border                       6
>       bottom_border                    6
>       base_size                        13
>       border_fuzziness                 15
>       clumping_factor                  15
>       other_zone_avoidance_distance    5
>       set_zone_by_team
>     }
> percent_chance 80
>     create_player_lands
>     {
>       terrain_type  GRASS
>       land_percent                     100
>       left_border                      0
>       right_border                     0
>       top_border                       0
>       bottom_border                    0
>       base_size                        13
>       border_fuzziness                 15
>       clumping_factor                  15
>       other_zone_avoidance_distance    5
>       set_zone_by_team
>     }
> end_random
> ```

**Vitruvius:** The chances add up to 130. Only the first 99 count, so what stands last is drawn less often than you wrote, or never. Together they should make 100, so I lowered the first of them.

Here it is as it should be:

```rms
start_random
percent_chance 20
    create_player_lands
    {
      terrain_type  GRASS
      land_percent                     100
      left_border                      6
      right_border                     6
      top_border                       6
      bottom_border                    6
      base_size                        13
      border_fuzziness                 15
      clumping_factor                  15
      other_zone_avoidance_distance    5
      set_zone_by_team
    }
percent_chance 80
    create_player_lands
    {
      terrain_type  GRASS
      land_percent                     100
      left_border                      0
      right_border                     0
      top_border                       0
      bottom_border                    0
      base_size                        13
      border_fuzziness                 15
      clumping_factor                  15
      other_zone_avoidance_distance    5
      set_zone_by_team
    }
end_random
```

Nothing else here troubles me. Try it in the game.

---

### 586

> **They ask:** I mixed up something when I copied lines from another block.
>
> ```rms
> <TERRAIN_GENERATION>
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
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain BASE_TERRAIN_VARIATION
>   {
>     base_terrain PLACEHOLDER_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain BASE_TERRAIN_VARIATION
>   {
>     base_terrain PLACEHOLDER_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain BASE_TERRAIN_VARIATION
>   {
>   min_distance_to_players 12
>     base_terrain PLACEHOLDER_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain BASE_TERRAIN_VARIATION
>   {
>     base_terrain PLACEHOLDER_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain BASE_TERRAIN_VARIATION
>   {
>     base_terrain PLACEHOLDER_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain BASE_TERRAIN_VARIATION
>   {
>     base_terrain PLACEHOLDER_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
> ```

**Vitruvius:** `min_distance_to_players 12` has no meaning inside `create_terrain`. It belongs in `create_object`. Here the game passes over it, so I took it out.

Here it is as it should be:

```rms
create_terrain BASE_TERRAIN_VARIATION
{
  base_terrain PLACEHOLDER_TERRAIN
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
}
```

I have read it, not played it: generate it once and look. I take for granted that `BASE_TERRAIN`, `BASE_TERRAIN_VARIATION` are defined in a part you did not send.

---

### 587

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain BASE_BLEND_C
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 8
>     number_of_clumps 12
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain BASE_BLEND_C
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 4
>     number_of_clumps
>     set_scale_by_groups
>     terrain_mask 1
>   }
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
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain BASE_FOREST
>     land_percent 6
>     number_of_clumps 64
>     set_scale_by_groups
>     terrain_mask 1
>
>   if NEARCTIC_TEMPERATE
>     #define COLD_THEME
>   else if PALAEARCTIC_EUROPE_TAIGA
>     #define COLD_THEME
>   endif
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `number_of_clumps` stands there without its number. It needs one. Which you had, I cannot see; I wrote 24, so change it if you meant another.

```rms
create_terrain BASE_BLEND_C
{
  base_terrain BASE_TERRAIN
  land_percent 4
  number_of_clumps 24
  set_scale_by_groups
  terrain_mask 1
}
```

**2.** The block of `create_terrain BASE_TERRAIN` is opened and never closed: its `}` is missing. What follows is then read as if it still belonged to that block.

```rms
create_terrain BASE_TERRAIN
{
  base_terrain BASE_FOREST
  land_percent 6
  number_of_clumps 64
  set_scale_by_groups
  terrain_mask 1
}
```

**3.** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

```rms
if NEARCTIC_TEMPERATE
  #define COLD_THEME
elseif PALAEARCTIC_EUROPE_TAIGA
  #define COLD_THEME
endif
```

The rest is in order. I take for granted that `BASE_BLEND_C`, `BASE_TERRAIN`, `BASE_BLEND_D`, `BASE_FOREST` are defined in a part you did not send.

---

[Next page](wounds_v1_21.md)
