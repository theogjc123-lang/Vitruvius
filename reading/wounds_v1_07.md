# Bug and cure: real maps, broken and mended, page 7 of 34

### 184

> **They ask:** Find the bug in this.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object SHEEP
> {
>    number_of_objects 2
> number_of_groups 1
>    set_loose_grouping
>    set_gaia_object_only
>    set_place_for_every_player
> if LR_HAMBURGER
>    min_distance_to_players 4
>    max_distance_to_players 8
> elseif LR_MEATBALLS
>    min_distance_to_players 4
>    max_distance_to_players 8
> elseif LR_BORDERDISPUTE
>    min_distance_to_players 4
>    max_distance_to_players 8
> else
>    min_distance_to_players 12
>    max_distance_to_players 30
> endif
> }
>
> create_object DEER
> {
> if LR_MEATBALLS
> number_of_objects 8
> number_of_groups 1
> elseif LR_BORDERDISPUTE
> number_of_objects 4
> number_of_groups 1
> else
> number_of_objects 5
> number_of_groups 1
> endif
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
> if LR_HAMBURGER
>   min_distance_to_players 3
>   max_distance_to_players 10
> elseif LR_MEATBALLS
>   min_distance_to_players 6
>   max_distance_to_players 16
> elseif LR_BORDERDISPUTE
>   min_distance_to_players 3
>   max_distance_to_players 10
> else
>   min_distance_to_players 10
>   max_distance_to_players 22
> endif
> }
> ```

**Vitruvius:** Nothing is broken here: every one of the 2 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. If the map still misbehaves, the cause lies in another part: send me that one too.

---

### 185

> **They ask:** Can you mend this?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object 有好果子吃 { resource_delta rnd(-124,375) number_of_objects rnd(5, 8) number_of_groups 1 set_scaling_to_player_number set_gaia_object_only set_tight_grouping min_distance_group_placement 6 temp_min_distance_group_placement 6 min_distance_to_players 18 avoid_forest_zone 1 }
>
> create_object GOLD { resource_delta rnd(-799,1200) number_of_objects 8 group_placement_radius 2 number_of_groups 1 set_scaling_to_player_number set_gaia_object_only set_tight_grouping min_distance_group_placement 6 temp_min_distance_group_placement 6 min_distance_to_players 18 avoid_forest_zone 1 }
>
> create_object STONE { resource_delta rnd(-349,650) number_of_objects 6 number_of_groups 1 set_scaling_to_player_number set_gaia_object_only set_tight_grouping min_distance_group_placement 6 temp_min_distance_group_placement 6 min_distance_to_players 18 avoid_forest_zone 1 }
>
> create_object 有好果子吃 { resource_delta rnd(-124,1875) number_of_objects 4 number_of_groups 1 set_gaia_object_only set_tight_grouping set_scaling_to_map_size min_distance_group_placement 4 temp_min_distance_group_placement 6 min_distance_to_players 18 avoid_forest_zone 1 }
>
> create_object 有好果子吃 { resource_delta rnd(-124,875) number_of_objects 5 number_of_groups 2 set_gaia_object_only set_scaling_to_player_number set_tight_grouping group_variance 1 min_distance_group_placement 4 temp_min_distance_group_placement 6 min_distance_to_players 18 avoid_forest_zone 1 }
>
> create_object GOLD { resource_delta rnd(-799,1700) number_of_objects 6 number_of_groups 1 set_gaia_object_only set_tight_grouping min_distance_group_placement 5 set_scaling_to_map_size temp_min_distance_group_placement 6 min_distance_to_players 18 avoid_forest_zone 1 }
> ```

**Vitruvius:** The game splits the script at every space, so `rnd(5, 8)` falls in two. Write it in one piece: `rnd(5,8)`.

Put this in its place:

```rms
create_object 有好果子吃 { resource_delta rnd(-124,375) number_of_objects rnd(5,8) number_of_groups 1 set_scaling_to_player_number set_gaia_object_only set_tight_grouping min_distance_group_placement 6 temp_min_distance_group_placement 6 min_distance_to_players 18 avoid_forest_zone 1 }
```

The rest is in order.

---

### 186

> **They ask:** Something in here is broken.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain LAYER_C
> {
>   base_terrain LAYER_A
>   land_percent 100
>   number_of_clumps 1000
> }
>
> create_terrain LAYER_C
> {
>   base_terrain LAYER_A
>   land_percent 100
>   number_of_clumps 1000
> }
>
> create_terrain LAYER_A
> {
>   base_terrain LAYER_B
>   land_percent 100
>   number_of_clumps 1000
>   spacing_to_other_terrain_types 2
> }
>
> create_terrain LAYER_A
> {
>   base_terrain LAYER_B
>   land_percent 100
>   number_of_clumps 1000
>   spacing_to_other_terrain_types 2
> }
>
> create_terrain LAYER_C
> {
>   base_terrain LAYER_B
>   land_percent 100
>   number_of_clumps 1000
>   spacing_to_other_terrain_types 0
>   Terrain_Mask 1
> }
>
> create_terrain LAYER_C
> {
>   base_terrain LAYER_B
>   land_percent 100
>   number_of_clumps 1000
>   spacing_to_other_terrain_types 0
>   terrain_mask 1
> }
>
> create_terrain LAYER_B
> {
>   base_terrain LAYER_C
>   land_percent 100
>   number_of_clumps 1000
> }
> ```

**Vitruvius:** `Terrain_Mask` has capitals, and this language tells large letters from small ones. Commands are written small: `terrain_mask`.

So it should stand:

```rms
create_terrain LAYER_C
{
  base_terrain LAYER_B
  land_percent 100
  number_of_clumps 1000
  spacing_to_other_terrain_types 0
  terrain_mask 1
}
```

The rest of the piece is sound. The game has the last word.

---

### 187

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <OBJECTS_GENERATION>
> if DEATH_MATCH
> elseif INFINITE_RESOURCES
> else
>
> create_object DEER
> {
>   number_of_groups 250
>   number_of_objects 3
>   group_placement_radius 2
>   set_tight_grouping
>   set_loose_grouping
>   set_gaia_object_only
>   temp_min_distance_group_placement 18
>   max_distance_to_other_zones 4
>   terrain_to_place_on DLC_JUNGLELEAVES
> }
>
> endif
>
> if EMPIRE_WARS
> elseif DEATH_MATCH
> elseif INFINITE_RESOURCES
> else
>
> create_object DLC_RAINTREE
> {
>   number_of_objects             2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players       5
>   max_distance_to_players       4
>   min_distance_group_placement  2
> }
> create_object DLC_RAINTREE
> {
>   number_of_objects             3
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players       6
>   max_distance_to_players       8
>   min_distance_group_placement  2
> }
>
> endif
>
> create_object MACAW
> {
>    number_of_objects         4
>    set_scaling_to_map_size
> }
>
> create_object DLC_MANGROVE_TREE
> {
>   number_of_objects          26
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players    12
>  terrain_to_place_on DLC_WATER5
>   avoid_forest_zone 2
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `set_tight_grouping` and `set_loose_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_tight_grouping`, which stands first; if you want the other, change the word.

```rms
create_object DEER
{
  number_of_groups 250
  number_of_objects 3
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  temp_min_distance_group_placement 18
  max_distance_to_other_zones 4
  terrain_to_place_on DLC_JUNGLELEAVES
}
```

**2.** In `create_object DLC_RAINTREE` the least distance, 5, is greater than the greatest, 4. The game finds no such place and lays nothing, without a word.

```rms
create_object DLC_RAINTREE
{
  number_of_objects             2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players       4
  max_distance_to_players       5
  min_distance_group_placement  2
}
```

The rest of the piece is sound. The game has the last word.

---

### 188

> **They ask:** Since I changed the lots, other things come and go too.
>
> ```rms
> <LAND_GENERATION>
> create_land
> {
> terrain_type  MED_WATER
> base_size    4
> land_percent 100
> land_position   1  1
> }
> create_land
> {
> terrain_type  MED_WATER
> base_size    4
> land_percent 100
> land_position   1  99
> }
> create_land
> {
> terrain_type  MED_WATER
> base_size    4
> land_percent 100
> land_position   99 99
> }
> create_land
> {
> terrain_type  MED_WATER
> base_size    4
> land_percent 100
> land_position   99  1
> }
>
> create_player_lands
> {
> terrain_type WATER
> if TINY_MAP
> circle_radius 49 0
> else
> circle_radius 50 0
> endif
> number_of_tiles 1
> base_size 1
> }
>
> create_land
> {
> terrain_type MAINLAND
> if GIGANTIC_MAP
> number_of_tiles rnd(5000,10000)
> start_random
> percent_chance 30
> other_zone_avoidance_distance rnd(5,8)
> percent_chance 30
> other_zone_avoidance_distance rnd(3,4)
> percent_chance 40
> other_zone_avoidance_distance 3
> end_random
> elseif HUGE_MAP
> number_of_tiles rnd(4000,9000)
> start_random
> percent_chance 30
> other_zone_avoidance_distance rnd(5,8)
> percent_chance 30
> other_zone_avoidance_distance rnd(3,4)
> percent_chance 40
> other_zone_avoidance_distance 3
> end_random
> elseif LARGE_MAP
> number_of_tiles rnd(3500,8500)
> start_random
> percent_chance 30
> other_zone_avoidance_distance rnd(5,8)
> percent_chance 30
> other_zone_avoidance_distance rnd(3,4)
> percent_chance 40
> other_zone_avoidance_distance 3
> end_random
> elseif MEDIUM_MAP
> number_of_tiles rnd(3000,7500)
> start_random
> percent_chance 30
> other_zone_avoidance_distance rnd(5,8)
> percent_chance 30
> other_zone_avoidance_distance rnd(3,4)
> percent_chance 40
> other_zone_avoidance_distance 3
> end_random
> elseif SMALL_MAP
> number_of_tiles rnd(2500,6000)
> start_random
> percent_chance 30
> other_zone_avoidance_distance rnd(5,7)
> percent_chance 30
> other_zone_avoidance_distance rnd(3,4)
> percent_chance 40
> other_zone_avoidance_distance 3
> end_random
> elseif TINY_MAP
> number_of_tiles rnd(2000,5000)
> start_random
> percent_chance 30
> other_zone_avoidance_distance rnd(4,7)
> percent_chance 30
> other_zone_avoidance_distance rnd(3,4)
> percent_chance 40
> other_zone_avoidance_distance 3
> endif
> base_size 1
> top_border 2
> bottom_border 2
> right_border 2
> left_border 2
> start_random
> percent_chance 70
> zone 11
> percent_chance 30
> zone 1
> end_random
> border_fuzziness rnd(12,30)
> clumping_factor rnd(2,18)
> }
> ```

**Vitruvius:** The `end_random` that belongs to `start_random` is gone. Each `start_random` needs one after its last chance.

The piece mended:

```rms
create_land
{
terrain_type MAINLAND
if GIGANTIC_MAP
number_of_tiles rnd(5000,10000)
start_random
percent_chance 30
other_zone_avoidance_distance rnd(5,8)
percent_chance 30
other_zone_avoidance_distance rnd(3,4)
percent_chance 40
other_zone_avoidance_distance 3
end_random
elseif HUGE_MAP
number_of_tiles rnd(4000,9000)
start_random
percent_chance 30
other_zone_avoidance_distance rnd(5,8)
percent_chance 30
other_zone_avoidance_distance rnd(3,4)
percent_chance 40
other_zone_avoidance_distance 3
end_random
elseif LARGE_MAP
number_of_tiles rnd(3500,8500)
start_random
percent_chance 30
other_zone_avoidance_distance rnd(5,8)
percent_chance 30
other_zone_avoidance_distance rnd(3,4)
percent_chance 40
other_zone_avoidance_distance 3
end_random
elseif MEDIUM_MAP
number_of_tiles rnd(3000,7500)
start_random
percent_chance 30
other_zone_avoidance_distance rnd(5,8)
percent_chance 30
other_zone_avoidance_distance rnd(3,4)
percent_chance 40
other_zone_avoidance_distance 3
end_random
elseif SMALL_MAP
number_of_tiles rnd(2500,6000)
start_random
percent_chance 30
other_zone_avoidance_distance rnd(5,7)
percent_chance 30
other_zone_avoidance_distance rnd(3,4)
percent_chance 40
other_zone_avoidance_distance 3
end_random
elseif TINY_MAP
number_of_tiles rnd(2000,5000)
start_random
percent_chance 30
other_zone_avoidance_distance rnd(4,7)
percent_chance 30
other_zone_avoidance_distance rnd(3,4)
percent_chance 40
other_zone_avoidance_distance 3
end_random
endif
base_size 1
top_border 2
bottom_border 2
right_border 2
left_border 2
start_random
percent_chance 70
zone 11
percent_chance 30
zone 1
end_random
border_fuzziness rnd(12,30)
clumping_factor rnd(2,18)
}
```

The rest of the piece is sound. The game has the last word. I take for granted that `MAINLAND` is defined in a part you did not send.

---

### 189

> **They ask:** Just show me the faulty line and its cure.
>
> ```rms
> <TERRAIN_GENERATION>
> if DESERT_MAP
>   create_terrain PALM_DESERT
> {
>   base_terrain                   DIRT
>   spacing_to_other_terrain_types 5
>   land_percent                   3
>   number_of_clumps               12
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> elseif FROZEN_MAP
>   create_terrain SNOW_FOREST
> {
>   base_terrain                   SNOW
>   spacing_to_other_terrain_types 5
>   land_percent                   3
>   number_of_clumps               12
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> else
> create_terrain FOREST
> {
>   base_terraain                   GRASS
>   spacing_to_other_terrain_types 5
>   land_percent                   3
>   number_of_clumps               12
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> endif
> ```

**Vitruvius:** Wrong:

```rms
base_terraain                   GRASS
```

Right:

```rms
base_terrain                   GRASS
```

In `create_terrain FOREST` the word `base_terraain` is misspelt. It should be `base_terrain`. There is no error message for this, so the line simply does nothing.

---

### 190

> **They ask:** I want 2 to 5 of these by lot, and it does not work.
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
>   number_of_objects 9320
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
> /* birds */
> create_object DLC_STORK {
>   number_of_objects 6
>   set_scaling_to_map_size
> }
>
> /* eye-candy */
> create_object SEA_ROCKS_1 {
>   number_of_groups 9320
>   number_of_objects rnd(2, 5)
>   group_variance 2
>   temp_min_distance_group_placement 25
>   layer_to_place_on DLC_MANGROVESHALLOW
> }
> create_object SEA_ROCKS_2 {
>   number_of_groups 9320
>   number_of_objects 2
>   group_variance 1
>   temp_min_distance_group_placement 20
>   layer_to_place_on DLC_MANGROVESHALLOW
> }
> ```

**Vitruvius:** The game splits the script at every space, so `rnd(2, 5)` falls in two. Write it in one piece: `rnd(2,5)`.

Here it is as it should be:

```rms
create_object SEA_ROCKS_1 {
  number_of_groups 9320
  number_of_objects rnd(2,5)
  group_variance 2
  temp_min_distance_group_placement 25
  layer_to_place_on DLC_MANGROVESHALLOW
}
```

The rest is in order. I take for granted that `DOLPHIN` is defined in a part you did not send.

---

### 191

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <ELEVATION_GENERATION>
> create_elevation rnd(1,3)
> {
> base_terrain MAINLAND
> enable_balanced_elevation
> if GIGANTIC_MAP
> number_of_clumps rnd(30,60)
> number_of_tiles rnd(3000,6000)
> elseif HUGE_MAP
> number_of_clumps rnd(20,40)
> number_of_tiles rnd(2000,4000)
> elseif LARGE_MAP
> number_of_clumps rnd(16,32)
> number_of_tiles rnd(1600,3200)
> elseif MEDIUM_MAP
> number_of_clumps rnd(14,28)
> number_of_tiles rnd(1400,2800)
> elseif SMALL_MAP
> number_of_clumps rnd(11,22)
> number_of_tiles rnd(1100,2200)
> elseif TINY_MAP
> number_of_clumps rnd(7,14)
> number_of_tiles rnd(700,1400)
> }
>
> create_elevation 7
> {
> base_terrain MAINLAND
> enable_balanced_elevation
> if GIGANTIC_MAP
> number_of_clumps rnd(15,30)
> number_of_tiles rnd(1500,2250)
> elseif HUGE_MAP
> number_of_clumps rnd(12,24)
> number_of_tiles rnd(1200,1800)
> elseif LARGE_MAP
> number_of_clumps rnd(10,20)
> number_of_tiles rnd(900,1400)
> else if MEDIUM_MAP
> number_of_clumps rnd(8,16)
> number_of_tiles rnd(600,1000)
> elseif SMALL_MAP
> number_of_clumps rnd(5,10)
> number_of_tiles rnd(350,650)
> elseif TINY_MAP
> number_of_clumps rnd(3,6)
> number_of_tiles rnd(250,400)
> endif
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** The `endif` that belongs to `if GIGANTIC_MAP` is gone. Each `if` needs one, however many `elseif` stand between.

```rms
create_elevation rnd(1,3)
{
base_terrain MAINLAND
enable_balanced_elevation
if GIGANTIC_MAP
number_of_clumps rnd(30,60)
number_of_tiles rnd(3000,6000)
elseif HUGE_MAP
number_of_clumps rnd(20,40)
number_of_tiles rnd(2000,4000)
elseif LARGE_MAP
number_of_clumps rnd(16,32)
number_of_tiles rnd(1600,3200)
elseif MEDIUM_MAP
number_of_clumps rnd(14,28)
number_of_tiles rnd(1400,2800)
elseif SMALL_MAP
number_of_clumps rnd(11,22)
number_of_tiles rnd(1100,2200)
elseif TINY_MAP
number_of_clumps rnd(7,14)
number_of_tiles rnd(700,1400)
endif
}
```

**2.** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

```rms
create_elevation 7
{
base_terrain MAINLAND
enable_balanced_elevation
if GIGANTIC_MAP
number_of_clumps rnd(15,30)
number_of_tiles rnd(1500,2250)
elseif HUGE_MAP
number_of_clumps rnd(12,24)
number_of_tiles rnd(1200,1800)
elseif LARGE_MAP
number_of_clumps rnd(10,20)
number_of_tiles rnd(900,1400)
elseif MEDIUM_MAP
number_of_clumps rnd(8,16)
number_of_tiles rnd(600,1000)
elseif SMALL_MAP
number_of_clumps rnd(5,10)
number_of_tiles rnd(350,650)
elseif TINY_MAP
number_of_clumps rnd(3,6)
number_of_tiles rnd(250,400)
endif
}
```

I found nothing else wrong in what you sent. I take for granted that `MAINLAND` is defined in a part you did not send.

---

### 192

> **They ask:** I pasted something and now the script is not read properly.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain WOODS
> {
>   base_terrain GROUND
>   land_percent 100
>   number_of_clumps 1000
>   set_avoid_player_start_areas
> }
> create_terrain GROUND
> {
>   base_terrain DESERT
>   land_percent 100
> }
> }
> create_terrain WATER
> {
>   base_terrain GROUND
>   land_percent 100
> if TINY_MAP
>     spacing_to_other_terrain_types 30
> elseif SMALL_MAP
>     spacing_to_other_terrain_types 34
> elseif MEDIUM_MAP
>     spacing_to_other_terrain_types 38
> elseif LARGE_MAP
>     spacing_to_other_terrain_types 42
> elseif HUGE_MAP
>     spacing_to_other_terrain_types 46
> elseif GIGANTIC_MAP
>     spacing_to_other_terrain_types 50
> endif
>
>   set_avoid_player_start_areas
> }
> create_terrain MED_WATER
> {
>   base_terrain WATER
>   land_percent 100
>   spacing_to_other_terrain_types 3
> }
> create_terrain DEEP_WATER
> {
>   base_terrain MED_WATER
>   land_percent 100
>   spacing_to_other_terrain_types 5
> }
> ```

**Vitruvius:** After `create_terrain GROUND` stands a second `}` that closes nothing. Take it out.

The piece mended:

```rms
create_terrain GROUND
{
  base_terrain DESERT
  land_percent 100
}
```

Nothing else here troubles me. Try it in the game. I take for granted that `WOODS`, `GROUND` are defined in a part you did not send.

---

### 193

> **They ask:** My map behaves oddly. Is it this part?
>
> ```rms
> <OBJECTS_GENERATION>
> #const MRFRANCISCO 425
> #const MRGONZALO 427
> #const MSYODIT 1066
> #const MRYEKUNO 1064
> #const MRGAJAH 1157
> #const MRJAYAVIRA 1164
>
> #const GUARD_AMAZONWARRIOR 825
> #const GUARD_AMAZONARCHER 850
> #const GUARD_KARAMBIT 1123
> #const GUARD_BATTLEELEPHANT 1132
>
> create_object MRNEVSKI
> {
>    number_of_objects 1
>    set_place_for_every_player
>    find_closest
>    max_distance_to_players 20
>    min_distance_to_map_edge  7
>    min_distance_group_placement 1
> }
>
> create_object MRBOYAR
> {
>    number_of_objects 2
>    set_place_for_every_player
>    find_closest
>    max_distance_to_players 20
>    min_distance_to_map_edge  7
> }
>
> if REGICIDE
>
> create_object KING
> {
>    number_of_objects 1
>    set_place_for_every_player
>    find_closest
>    max_distance_to_players 20
>    min_distance_to_map_edge  7
> }
>
> endif
>
> #const STRANGETRADE 1647
>
> #const NOVASOCHA 1279
>
> #const BROKENCARTIE 858
> #const GOODSIES 1321
> #const NICEPAV_A 624
> #const NICEPAV_B 625
> ```

**Vitruvius:** This piece is sound: every one of the 3 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. I take for granted that `MRNEVSKI`, `MRBOYAR` are defined in a part you did not send. So I change nothing. I will not invent a fault to please you.

---

### 194

> **They ask:** I only changed a comment!
>
> > *[Map of 4,592 characters, whole in the lesson itself.]*

**Vitruvius:** The `*/` at the end of this remark is missing, and the remark swallows what comes after it. A later `*/` does not save you, for remarks may stand inside one another, and each needs its own end.

Put this in its place:

```rms
/* Blending Value */
```

Everything else may stay as it is. Generate the map and see. I take for granted that `CHINA_FOREST_EDGE`, `CHINA_TERRAIN`, `WEI_WONDER_FOREST`, `MOUNTAIN_TERRAIN` are defined in a part you did not send.

---

### 195

> **They ask:** Just show me the faulty line and its cure.
>
> > *[Map of 3,397 characters, whole in the lesson itself.]*

**Vitruvius:** Wrong:

```rms
create_terrain BASE_TERRAIN { bas_eterrain SNOW land_percent 100 number_of_clumps 512 set_scale_by_groups beach_terrain BEACH_TERRAIN }
```

Right:

```rms
create_terrain BASE_TERRAIN { base_terrain SNOW land_percent 100 number_of_clumps 512 set_scale_by_groups beach_terrain BEACH_TERRAIN }
```

`bas_eterrain` is no command; the name is `base_terrain`. The game says nothing about it: it passes over the word, and the setting is lost.

---

### 196

> **They ask:** Give me a full list of what is broken, and the cure for each.
>
> ```rms
> <PLAYER_SETUP>
>   random_placement
>
> /* ****************************************************** */
>
> start random
>   percent_chance 100 #define SY_HIPPOS_BELLY
> end_random
>
> /* ****************************************************** */
>
>   if SY_HIPPOS_BELLY
>
> /* ****************************************************** */
>
> #include_drs random_map.def 54000
>
>   ai_info_map_type ARABIA 0 0 0
>
> /* ****************************************************** */
>
> <LAND_GENERATION>
>
> base_terrain SHALLOW
>
> create_land
> {
>   terrain_type DIRT
>   land_percent 100
>   right_border 18
>   left_border 18
>   top_border 18
>   bottom_border 18
>   border_fuzziness 15
>   other_zone_avoidance_distance 3
>   Clumping_Factor 15
> }
>
> create_land
> {
>   terrain_type DIRT
>   land_percent 100
>   right_border 18
>   left_border 18
>   top_border 18
>   bottom_border 18
>   border_fuzziness 15
>   other_zone_avoidance_distance 3
>   clumping_factor 15
> }
>
> create_land
> {
>   terrain_type DIRT
>   land_percent 100
>   right_border 18
>   left_border 18
>   top_border 18
>   bottom_border 18
>   border_fuzziness 15
>   other_zone_avoidance_distance 3
>   clumping_factor 15
> }
>
> create_land
> {
>   number_of_objects 3
>   terrain_type DIRT
>   land_percent 100
>   right_border 18
>   left_border 18
>   top_border 18
>   bottom_border 18
>   border_fuzziness 15
>   other_zone_avoidance_distance 3
>   clumping_factor 15
> }
>
> create_player_lands
> {
>   land_id 4
>      terrain_type DESERT
>      land_percent 100
>      base_size 14
>      border_fuzziness 20
>      clumping_factor 20
>      other_zone_avoidance_distance 3
> zone 1
> }
>
> <TERRAIN_GENERATION>
>
> create_terrain PALM_DESERT
> {
>      base_terrain DIRT
>      spacing_to_other_terrain_types 4
>      land_percent 8
>      number_of_clumps 30
>      clumping_factor 100
>      set_avoid_player_start_areas
>      set_scale_by_groups
> }
>
> create_terrain SHALLOW
> {
>      base_terrain DESERT
>      spacing_to_other_terrain_types 2
>      land_percent 6
>      number_of_clumps 8
>      clumping_factor 100
>      set_avoid_player_start_areas
>      set_scale_by_groups
> }
>
> create_terrain PALM_DESERT
> {
>      base_terrain DESERT
>      spacing_to_other_terrain_types 5
>      land_percent 4
>      number_of_clumps 20
>      clumping_factor 100
>      set_avoid_player_start_areas
>      set_scale_by_groups
> }
> endif
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** `start random` must be one word: `start_random`. Cut in two, no lot begins here.

```rms
start_random
  percent_chance 100 #define SY_HIPPOS_BELLY
end_random
```

**2.** Commands are written in small letters only. `Clumping_Factor` is not the same word as `clumping_factor`, so the game does not know it.

```rms
create_land
{
  terrain_type DIRT
  land_percent 100
  right_border 18
  left_border 18
  top_border 18
  bottom_border 18
  border_fuzziness 15
  other_zone_avoidance_distance 3
  clumping_factor 15
}
```

**3.** `number_of_objects 3` has no meaning inside `create_land`. It belongs in `create_object`. Here the game passes over it, so I took it out.

```rms
create_land
{
  terrain_type DIRT
  land_percent 100
  right_border 18
  left_border 18
  top_border 18
  bottom_border 18
  border_fuzziness 15
  other_zone_avoidance_distance 3
  clumping_factor 15
}
```

**4.** `land_id` inside `create_player_lands` is the cause. A land with an id no longer counts as the land of a player, so what is placed with `set_place_for_every_player` is not placed, the Town Centers too. Give ids only to lands made with `create_land`.

```rms
create_player_lands
{
     terrain_type DESERT
     land_percent 100
     base_size 14
     border_fuzziness 20
     clumping_factor 20
     other_zone_avoidance_distance 3
zone 1
}
```

The rest of the piece is sound. The game has the last word.

---

### 197

> **They ask:** Read this and tell me what the game will stumble over.
>
> ```rms
> <TERRAIN_GENERATION>
> if ASIAN_MAP
>   create_terrain PINE_FOREST
> {
>   base_terrain                   GRASS2
>   spacing_to_other_terrain_types 5
>   land_percent                   7
>   number_of_clumps               10
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> elseif ALPINE_MAP
> create_terrain PINE_FOREST
> {
>   base_terrain                   GRASS2
>   spacing_to_other_terrain_types 5
>   land_percent                   7
>   number_of_clumps               10
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> else
> create_terrain FOREST
> {
>   base_terrain                   GRASS
>   spacing_to_other_terrain_types 5
>   land_percent                   7
>   number_of_clumps               10
>   set_avoid_player_start_areas
>   set_scale_by_groups
> endif
> ```

**Vitruvius:** The block of `create_terrain FOREST` is opened and never closed: its `}` is missing. What follows is then read as if it still belonged to that block.

Here it is as it should be:

```rms
create_terrain FOREST
{
  base_terrain                   GRASS
  spacing_to_other_terrain_types 5
  land_percent                   7
  number_of_clumps               10
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

The rest of the piece is sound. The game has the last word.

---

### 198

> **They ask:** I removed a line that looked like a title. Was that wrong?
>
> ```rms
> <TERRAIN_GENERATION>
> if DESERT_MAP
>    create_terrain GRASS3
> {
>   base_terrain                   DIRT
>   number_of_clumps               30
>   spacing_to_other_terrain_types 1
>   land_percent                   2
>   set_scale_by_size
> }
> elseif ALPINE_MAP
> create_terrain GRASS
> {
>   base_terrain                   GRASS2
>   number_of_clumps               30
>   spacing_to_other_terrain_types 1
>   land_percent                   2
>   set_scale_by_size
> }
> elseif FROZEN_MAP
> create_terrain GRASS2
> {
>   base_terrain                   GRASS_SNOW
>   number_of_clumps               30
>   spacing_to_other_terrain_types 1
>   land_percent                   2
>   set_scale_by_size
> }
> else
> create_terrain DIRT3
> {
>   base_terrain                   GRASS
>   number_of_clumps               30
>   spacing_to_other_terrain_types 1
>   land_percent                   2
>   set_scale_by_size
> }
> endif
>
> /* ****************************************************** */
>
>
> create_elevation        7
> {
> if DESERT_MAP
>   base_terrain                DIRT
> elseif ALPINE_MAP
>   base_terrain                GRASS2
> elseif FROZEN_MAP
>   base_terrain                SNOW
> else
>   base_terrain                GRASS
> endif
>
>   number_of_clumps     14
>   number_of_tiles     1200
>   set_scale_by_groups
>   set_scale_by_size
> }
>
> <CLIFF_GENERATION>
>
> min_number_of_cliffs 3
> ```

**Vitruvius:** The heading `<ELEVATION_GENERATION>` is missing before `create_elevation 7`. Each command belongs to its section, and without the heading this one stands in the section above.

Here it is as it should be:

```rms
<ELEVATION_GENERATION>

create_elevation        7
{
if DESERT_MAP
  base_terrain                DIRT
elseif ALPINE_MAP
  base_terrain                GRASS2
elseif FROZEN_MAP
  base_terrain                SNOW
else
  base_terrain                GRASS
endif

  number_of_clumps     14
  number_of_tiles     1200
  set_scale_by_groups
  set_scale_by_size
}
```

The rest is in order.

---

### 199

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain WATER_SHALLOW
>   {
>     base_terrain WATER_DEEP
>     land_percent 200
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
>
>   create_terrain WATER_DEEP
>   {
>     base_terrain PLACEHOLDER_TERRAIN_A
>     land_percent 100
>     number_of_clumps 512
>   }
> }
>
>   create_terrain WATER_SHALLOW
>   {
>     base_terrain WATER_DEEP
>     land_percent 2
>   number_of_tiles 900
>     number_of_clumps 16
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain WATER_MEDIUM
>   {
>     base_terrain WATER_DEEP
>     land_percent 2
>     number_of_clumps
>     set_scale_by_groups
>     terrain_mask 1
>   }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** `land_percent 200` is more than the whole map. The value goes from 0 to 100. I suppose a zero slipped in, and wrote 2; look whether that is what you wanted.

```rms
create_terrain WATER_SHALLOW
{
  base_terrain WATER_DEEP
  land_percent 2
  number_of_clumps 16
  set_scale_by_groups
  terrain_mask 1
}
```

**2.** After `create_terrain WATER_DEEP` stands a second `}` that closes nothing. Take it out.

```rms
create_terrain WATER_DEEP
{
  base_terrain PLACEHOLDER_TERRAIN_A
  land_percent 100
  number_of_clumps 512
}
```

**3.** `land_percent` and `number_of_tiles` exclude each other, and `create_terrain WATER_SHALLOW` has both. Keep one. I kept the percentage, for that grows with the size of the map.

```rms
create_terrain WATER_SHALLOW
{
  base_terrain WATER_DEEP
  land_percent 2
  number_of_clumps 16
  set_scale_by_groups
  terrain_mask 1
}
```

**4.** `number_of_clumps` stands there without its number. It needs one. Which you had, I cannot see; I wrote 16, so change it if you meant another.

```rms
create_terrain WATER_MEDIUM
{
  base_terrain WATER_DEEP
  land_percent 2
  number_of_clumps 16
  set_scale_by_groups
  terrain_mask 1
}
```

Nothing else here troubles me. Try it in the game.

---

### 200

> **They ask:** The groups do not lie as I want them.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object SHEEP
> {
> if SPRING
>   number_of_groups  2
>   number_of_objects  2
> elseif SUMMER
>   number_of_groups  2
>   number_of_objects  2
> elseif AUTUMN
>   number_of_groups  0
>   number_of_objects  0
> elseif WINTER
>   number_of_groups  1
>   number_of_objects  2
> endif
> set_loose grouping
> set_place_for_every_player
> min_distance_to_players  18
> max_distance_to_players  24
> set_gaia_object_only
> }
>
> create_object TURKEY
> {
> if SPRING
>   number_of_groups  0
>   number_of_objects  0
> elseif SUMMER
>   number_of_groups  0
>   number_of_objects  0
> elseif AUTUMN
>   number_of_groups  2
>   number_of_objects  3
> elseif WINTER
>   number_of_groups  0
>   number_of_objects  0
> endif
> set_loose_grouping
> set_place_for_every_player
> min_distance_to_players  9
> max_distance_to_players  13
> set_gaia_object_only
> }
>
> create_object TURKEY
> {
> if SPRING
>   number_of_groups  0
>   number_of_objects  0
> elseif SUMMER
>   number_of_groups  0
>   number_of_objects  0
> elseif AUTUMN
>   number_of_groups  2
>   number_of_objects  2
> elseif WINTER
>   number_of_groups  0
>   number_of_objects  0
> endif
> set_loose_grouping
> set_place_for_every_player
> min_distance_to_players  18
> max_distance_to_players  24
> set_gaia_object_only
> }
>
> create_object TURKEY
> {
> if SPRING
>   number_of_groups  0
>   number_of_objects  0
> elseif SUMMER
>   number_of_groups  0
>   number_of_objects  0
> elseif AUTUMN
>   number_of_groups  3
>   number_of_objects  2
> elseif WINTER
>   number_of_groups  0
>   number_of_objects  0
> endif
> set_loose_grouping
> set_place_for_every_player
> min_distance_to_players  28
> max_distance_to_players  36
> set_gaia_object_only
> }
> ```

**Vitruvius:** `set_loose grouping` must be one word: `set_loose_grouping`. Cut in two, it is no command, and the setting is lost.

The piece mended:

```rms
create_object SHEEP
{
if SPRING
  number_of_groups  2
  number_of_objects  2
elseif SUMMER
  number_of_groups  2
  number_of_objects  2
elseif AUTUMN
  number_of_groups  0
  number_of_objects  0
elseif WINTER
  number_of_groups  1
  number_of_objects  2
endif
set_loose_grouping
set_place_for_every_player
min_distance_to_players  18
max_distance_to_players  24
set_gaia_object_only
}
```

The rest is in order.

---

### 201

> **They ask:** I ask for STONE for every player, and nobody gets any.
>
> ```rms
> <OBJECTS_GENERATION>
> /* far gold */
> create_object GOLD {
>   number_of_objects 4
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 25
>   max_distance_to_players 28
>   min_distance_group_placement 4
>   avoid_forest_zone 2
>   avoid_actor_area 2001
>   avoid_actor_area 2002
>   actor_area 2003
>   actor_area_radius 10
> }
>
> /* near stone */
> create_object STONE {
>   number_of_objects 5
>   group_placement_radius 2
>   set_tight_grouping
>   set_place_for_every_player
>   min_distance_to_players 13
>   max_distance_to_players 17
>   set_circular_placement
>   min_distance_group_placement 4
>   avoid_forest_zone 2
>   avoid_actor_area 2001
>   avoid_actor_area 2002
>   avoid_actor_area 2003
>   actor_area 2004
>   actor_area_radius 10
> }
> ```

**Vitruvius:** For things that belong to nobody, such as STONE, `set_place_for_every_player` works only together with `set_gaia_object_only`. That line is gone.

The piece mended:

```rms
create_object STONE {
  number_of_objects 5
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 13
  max_distance_to_players 17
  set_circular_placement
  min_distance_group_placement 4
  avoid_forest_zone 2
  avoid_actor_area 2001
  avoid_actor_area 2002
  avoid_actor_area 2003
  actor_area 2004
  actor_area_radius 10
}
```

I have read it, not played it: generate it once and look.

---

### 202

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <OBJECTS_GENERATION>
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
>   number_of_groups         4
> endif
>
>   group_placement_radius      2
>   set_tight grouping
>   set_gaia_object_only
>   min_distance_group_placement  20
>   terrain_to_place_on LEAVES
> }
>
> create_object STONE
> {
>   number_of_objects        5
> if LARGE_MAP
>   number_of_groups         3
> elseif HUGE_MAP
>   number_of_groups         3
> elseif GIGANTIC_MAP
>   number_of_groups         3
> else
>   number_of_groups         4
>
>   group_placement_radius      2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_group_placement  20
>   terrain_to_place_on LEAVES
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `set_tight grouping` must be one word: `set_tight_grouping`. Cut in two, it is no command, and the setting is lost.

```rms
create_object GOLD
{
  number_of_objects        5
if LARGE_MAP
  number_of_groups         3
elseif HUGE_MAP
  number_of_groups         3
elseif GIGANTIC_MAP
  number_of_groups         3
else
  number_of_groups         4
endif

  group_placement_radius      2
  set_tight_grouping
  set_gaia_object_only
  min_distance_group_placement  20
  terrain_to_place_on LEAVES
}
```

**2.** `if LARGE_MAP` is opened and never closed: `endif` is missing. Without it the condition goes on, and where it is false the game skips far more than you meant.

```rms
create_object STONE
{
  number_of_objects        5
if LARGE_MAP
  number_of_groups         3
elseif HUGE_MAP
  number_of_groups         3
elseif GIGANTIC_MAP
  number_of_groups         3
else
  number_of_groups         4
endif

  group_placement_radius      2
  set_tight_grouping
  set_gaia_object_only
  min_distance_group_placement  20
  terrain_to_place_on LEAVES
}
```

Nothing else here troubles me. Try it in the game.

---

### 203

> **They ask:** Did I define this rightly?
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

Mended:

```rms
#const SPECIALLEAVES 77
```

I found nothing else wrong in what you sent.

---

### 204

> **They ask:** Please check this before I share the map.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
> ```

**Vitruvius:** This piece is sound: every one of the 8 blocks is closed, and every command is spelled rightly and stands where it belongs. I take for granted that `BASE_TERRAIN` is defined in a part you did not send. If the map still misbehaves, the cause lies in another part: send me that one too.

---

### 205

> **They ask:** The GOLD near each town is missing.
>
> ```rms
> <OBJECTS_GENERATION>
> /* NEAR GOLD */
>
> create_object GOLD
> {
>   number_of_objects          7
>   group_placement_radius     3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    11
>   max_distance_to_players    15
>   min_distance_group_placement  7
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
>   min_distance_to_players    18
>   max_distance_to_players    26
>   min_distance_group_placement  7
> }
>
> /* FAR GOLD */
>
> create_object GOLD
> {
>   number_of_objects          4
>   group_placement_radius     3
>   set_tight_grouping
>   set_place_for_every_player
>   min_distance_to_players    25
>   max_distance_to_players    35
>   min_distance_group_placement  7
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
>   min_distance_to_players    11
>   max_distance_to_players    15
>   min_distance_group_placement  7
> }
> ```

**Vitruvius:** `set_gaia_object_only` is missing. No player can own GOLD, so `set_place_for_every_player` needs it beside it, or nothing is placed.

Mended:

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
}
```

I found nothing else wrong in what you sent.

---

### 206

> **They ask:** Tight or loose? I do not see what I get.
>
> ```rms
> <OBJECTS_GENERATION>
> if GIGANTIC_MAP
> create_object GOLD
> {
>   number_of_groups           5
>   number_of_objects          4
>   group_variance             1
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players       40
>   min_distance_group_placement  4
> }
> endif
>
> /* EXTRA STONE */
>
> if TINY_MAP
> create_object STONE
> {
>   number_of_groups           1
>   number_of_objects          4
>   group_variance             1
>   group_placement_radius     2
>   set_tight_grouping
>   set_loose_grouping
>   set_gaia_object_only
>   min_distance_to_players       40
>   min_distance_group_placement  4
> }
> endif
>
> if SMALL_MAP
> create_object STONE
> {
>   number_of_groups           1
>   number_of_objects          4
>   group_variance             1
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players       40
>   min_distance_group_placement  4
> }
> endif
>
> if MEDIUM_MAP
> create_object STONE
> {
>   number_of_groups           2
>   number_of_objects          4
>   group_variance             1
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players       40
>   min_distance_group_placement  4
> }
> endif
> ```

**Vitruvius:** `set_tight_grouping` and `set_loose_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_tight_grouping`, which stands first; if you want the other, change the word.

Mended:

```rms
create_object STONE
{
  number_of_groups           1
  number_of_objects          4
  group_variance             1
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players       40
  min_distance_group_placement  4
}
```

I have read it, not played it: generate it once and look.

---

### 207

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain WATER_MEDIUM { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 Number_of_clumps 512 set_scale_by_groups }
>   create_terrain WATER_MEDIUM { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain WATER_MEDIUM { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
> }
>   create_terrain WATER_MEDIUM { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain WATER_MEDIUM { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain WATER_MEDIUM { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain WATER_MEDIUM { base_etrrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain WATER_MEDIUM { base_terrain PLACEHOLDER_TERRAIN_A land_percent 1000 number_of_clumps 512 set_scale_by_groups }
>   create_terrain WATER_MEDIUM { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** Commands are written in small letters only. `Number_of_clumps` is not the same word as `number_of_clumps`, so the game does not know it.

```rms
create_terrain WATER_MEDIUM { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
```

**2.** After `create_terrain WATER_MEDIUM` stands a second `}` that closes nothing. Take it out.

```rms
create_terrain WATER_MEDIUM { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
```

**3.** `base_etrrain` is no command; the name is `base_terrain`. The game says nothing about it: it passes over the word, and the setting is lost.

```rms
create_terrain WATER_MEDIUM { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
```

**4.** A percentage cannot pass 100, and here it does. I took the zeros away, which leaves 100. If you meant another share, write that.

```rms
create_terrain WATER_MEDIUM { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
```

The rest is in order.

---

### 208

> **They ask:** What is wrong in this part of my map?
>
> ```rms
> <PLAYER_SETUP>
>   random_placement #define SY_PONDARENA
> start_random
> percent_chance 80
>     #define OAK
> percent_chance 50
>     #define PINE
> end_random
>
> if OAK
>   #const GROUND 0
>   #const WOODS 10
>   #const PATCH 6
> elseif PINE
>   #const GROUND 9
>   #const WOODS 19
>   #const PATCH 3
> endif
>
> <LAND_GENERATION>
> base_terrain WOODS
> create_player_lands
> {
>   terrain_type GROUND
>   land_percent 100
>   top_border 5
>   bottom_border 5
>   right_border 5
>   left_border 5
>   base_size 12
> }
>
> <TERRAIN_GENERATION>
> create_terrain DESERT
> {
>   base_terrain GROUND
>   land_percent 100
> if TINY_MAP
>     spacing_to_other_terrain_types 10
> elseif SMALL_MAP
>     spacing_to_other_terrain_types 12
> elseif MEDIUM_MAP
>     spacing_to_other_terrain_types 14
> elseif LARGE_MAP
>     spacing_to_other_terrain_types 16
> elseif HUGE_MAP
>     spacing_to_other_terrain_types 18
> elseif GIGANTIC_MAP
>     spacing_to_other_terrain_types 20
> endif
>
> }
> ```

**Vitruvius:** The chances add up to 130. Only the first 99 count, so what stands last is drawn less often than you wrote, or never. Together they should make 100, so I lowered the first of them.

The piece mended:

```rms
start_random
percent_chance 50
    #define OAK
percent_chance 50
    #define PINE
end_random
```

I found nothing else wrong in what you sent.

---

### 209

> **They ask:** Only the wrong line and the right one, please.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object STONE
> {
> number_of_objects 5
> number_of_groups 2
> group_placement_radius 3
> set_tight_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 14
> max_distance_to_players 18
> min_distance_group_placement 8
> max_distance_to_other_zones 5
> }
>
> create_object GOLD
> {
> number_of_objects rnd(2, 5)
> number_of_groups 2
> group_placement_radius 2
> set_tight_grouping
> set_gaia_object_only
> min_distance_to_players 36
> set_scaling_to_map_size
> temp_min_distance_group_placement 24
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
> min_distance_to_players 36
> set_scaling_to_map_size
> temp_min_distance_group_placement 28
> min_distance_group_placement 12
> }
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

### 210

> **They ask:** Is my comment style correct?
>
> ```rms
> <TERRAIN_GENERATION>
> #include_drs F_WaterMasking.inc
>
> // PRIMARY FOREST
> create_terrain FOREST
> {
>   base_terrain                   GRASS
>   spacing_to_other_terrain_types 3
>   land_percent                   1
>   number_of_clumps               4
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> create_terrain FOREST
> {
>   base_terrain                   DIRT3
>   spacing_to_other_terrain_types 3
>   land_percent                   4
>   number_of_clumps               8
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> create_terrain DIRT3
> {
>   base_terrain                   GRASS
>   number_of_clumps               8
>   spacing_to_other_terrain_types 0
>   land_percent                   1
>   set_scale_by_size
>   terrain_mask 1
> }
>
> create_terrain ROAD
> {
>   base_terrain                   DIRT
>   number_of_clumps               100
>   spacing_to_other_terrain_types 2
>   land_percent                   100
> }
> ```

**Vitruvius:** `//` begins no remark in a map script, though it does in many languages. The game reads these words as commands. Remarks stand between `/*` and `*/`.

So it should stand:

```rms
/* PRIMARY FOREST */
```

Nothing else here troubles me. Try it in the game.

---

### 211

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object DEER {
>   start_random
>     percent_chance 50  number_of_objects 4
>     percent_chance 50  number_of_objects 3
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
>   min_distance_to_players 8
>   max_distance_to_players 6
>   set_circular_placement
>   min_distance_group_placement 1
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** The `end_random` that belongs to `start_random` is gone. Each `start_random` needs one after its last chance.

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

**2.** `STRAGGLER_B` must lie at least 8 tiles from the players and at most 6. No tile does both, so none is placed. The two numbers have changed places.

```rms
create_object STRAGGLER_B {
  number_of_objects 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
  set_circular_placement
  min_distance_group_placement 1
}
```

Everything else may stay as it is. Generate the map and see. I take for granted that `STRAGGLER_A`, `STRAGGLER_B` are defined in a part you did not send.

---

### 212

> **They ask:** Something in here is broken.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 2
>   }
>
>   create_terrain BASE_EDGE
>   {
>     base_terrain BASE_TERRAIN
>     number_of_tiles (MAPSCALE_SIDE * 256)
>     number_of_clumps (MAPSCALE_SIDE * 128)
>     terrain_mask 2
>   }
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain PLACEHOLDER_TERRAIN_A
>     land_percent 100
>     number_of_clumps 512
> }
> set_scale_by_groups
>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 1
>   }
>
>   create_terrain BASE_EDGE
>   {
>     base_terrain BASE_TERRAIN
>     number_of_tiles (MAPSCALE_SIDE * 128)
>     number_of_clumps (MAPSCALE_SIDE * 64)
>     terrain_mask 2
>   }
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain PLACEHOLDER_TERRAIN_A
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 1
>   }
> ```

**Vitruvius:** The block of `create_terrain BASE_TERRAIN` is closed one line too early, and `set_scale_by_groups` is left outside. A setting counts only between the braces.

Here it is as it should be:

```rms
create_terrain BASE_TERRAIN
{
  base_terrain PLACEHOLDER_TERRAIN_A
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
}
```

I have read it, not played it: generate it once and look. I take for granted that `BASE_TERRAIN`, `BASE_EDGE` are defined in a part you did not send.

---

### 213

> **They ask:** I think there is a mistake in this part. Where?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object WOLF
> {
>   number_of_groups          2
>   set_loose_grouping
>   number_of_objects 1
>   set_scaling_to_map_size
>   set_gaia_object_only
>   min_distance_group_placement 12
>   min_distance_to_players    40
>   max_distance_to_players    120
> }
>
> /* ****************************************************** */
>
> create_object WALL
> {
>   number_of_objects             9999
>   set_place_for_every_player
>   min_distance_to_players 20
>   max_distance_to_players 22
> }
> ```

**Vitruvius:** This piece is sound: every one of the 2 blocks is closed, and every command is spelled rightly and stands where it belongs. Whether it plays well is another question, and that one the game must answer.

---

### 214

> **They ask:** There is no FORAGE on my map at all.
>
> ```rms
> <OBJECTS_GENERATION>
> if DEATH_MATCH
> else
> create_object DEER
> {
>   number_of_objects 5
>   number_of_groups 3
>   set_gaia_object_only
>   set_loose_grouping
>   set_scaling_to_map_size
>   temp_min_distance_group_placement 4
>   terrain_to_place_on GRASS2
> }
> create_object SHEEP /* primary */
> {
>      number_of_objects 4
>      set_loose_grouping
>      set_gaia_object_only
>      set_place_for_every_player
>      min_distance_to_players    9
>      max_distance_to_players    11
> }
> create_object SHEEP /* secondary */
> {
>      number_of_objects 2
>   number_of_groups 2
>      set_loose_grouping
>      set_gaia_object_only
>      set_place_for_every_player
>      min_distance_to_players    14
>      max_distance_to_players    30
> }
> create_object FORAGE
> {
>   number_of_objects 6
>   set_tight_grouping
>   group_placement_radius 4
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 10
> }
> create_object OAKTREE /* straggler trees */
> {
>     number_of_objects             2
>     set_gaia_object_only
>     set_place_for_every_player
>     min_distance_to_players       4
>     max_distance_to_players       5
>     min_distance_group_placement  2
> }
> create_object OAKTREE
> {
>     number_of_objects             3
>     set_gaia_object_only
>     set_place_for_every_player
>     min_distance_to_players       6
>    max_distance_to_players       8
>     min_distance_group_placement  2
> }
> endif
>
> create_object BAMBOO_TREE
> {
>   number_of_objects 20
>   temp_min_distance_group_placement 5
>   min_distance_to_players 20
>   set_scaling_to_map_size
> }
> create_object SHORE_FISH
> {
>   number_of_objects 100
>   set_gaia_object_only
>   set_scaling_to_map_size
>   temp_min_distance_group_placement 3
> }
> create_object RELIC
> {
>   number_of_objects 5
>   min_distance_to_players 25
>   set_gaia_object_only
>   temp_min_distance_group_placement 25
> }
> if REGICIDE /* regicide objects */
> create_object VILLAGER
> {
>   number_of_objects             7
>   set_place_for_every_player
>   min_distance_to_players       6
>   max_distance_to_players       6
> }
> create_object KING
> {
>   set_place_for_every_player
>   min_distance_to_players       6
>   max_distance_to_players       6
> }
> create_object CASTLE
> {
>   set_place_for_every_player
>   min_distance_to_players    10
>   max_distance_to_players    10
> }
> endif
> ```

**Vitruvius:** `FORAGE` must lie at least 12 tiles from the players and at most 10. No tile does both, so none is placed. The two numbers have changed places.

Here it is as it should be:

```rms
create_object FORAGE
{
  number_of_objects 6
  set_tight_grouping
  group_placement_radius 4
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 12
}
```

I found nothing else wrong in what you sent.

---

[Next page](wounds_v1_08.md)
