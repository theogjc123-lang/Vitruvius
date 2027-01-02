# Wishes that do not say what they want: decide, or ask one question, page 7 of 9

### 191

> **They ask:** I lost again and I blame the map. Am I right?
>
> > *[Map of 7,912 characters, whole in the lesson itself.]*

**Vitruvius:** The map leaves too much to luck in some places.

**1.** `create_object SHEEP`: the distance is measured as a square, so at 26 tiles a place on the diagonal can be 37 tiles away. `set_circular_placement` makes the ring round.

This goes out:

```rms
create_object SHEEP
{
number_of_objects 2
number_of_groups  2
set_loose_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 14
max_distance_to_players 26
min_distance_group_placement 3
}
```

and this comes in:

```rms
create_object SHEEP
{
number_of_objects 2
number_of_groups  2
set_loose_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 14
max_distance_to_players 26
min_distance_group_placement 3
set_circular_placement
}
```

**2.** `create_object DEER`: the ring is made round here too.

This goes out:

```rms
create_object DEER
{
number_of_objects 4
group_placement_radius 3
set_loose_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 18
max_distance_to_players 23
}
```

and this comes in:

```rms
create_object DEER
{
number_of_objects 4
group_placement_radius 3
set_loose_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 18
max_distance_to_players 23
set_circular_placement
}
```

**3.** `create_object BOAR`: the ring is made round here too.

This goes out:

```rms
create_object BOAR
{
number_of_objects 1
set_loose_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 16
max_distance_to_players 21
min_distance_group_placement 3
}
```

and this comes in:

```rms
create_object BOAR
{
number_of_objects 1
set_loose_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 16
max_distance_to_players 21
min_distance_group_placement 3
set_circular_placement
}
```

Smaller faults against fairness are in `create_object FORAGE`, `create_object GOLD` and `create_object STONE`. Say the word, and I go on.

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

> **They ask:** Do that and give me the whole map.

**Vitruvius:** > *[Map of 7,981 characters, whole in the lesson itself.]*

Changed: `create_object SHEEP`, `create_object DEER` and `create_object BOAR`. Make it ten times and write down how far each player has to his gold. That list will silence your friends, or prove them right.

---

### 192

> **They ask:** give it more life
>
> > *[Map of 10,958 characters, whole in the lesson itself.]*

**Vitruvius:** I take it so: the land is too bare and too open. Two changes:

**1.** `create_elevation 3`: More places to look down from. `number_of_clumps` was 10 and is now 20. `number_of_tiles` stays and is divided among them, so each hill is smaller now. `set_scale_by_groups` raises the number of hills on larger maps, but not the ground they share.

This goes out:

```rms
create_elevation        3
{
  base_terrain       LEAVES
  number_of_clumps     10
  number_of_tiles     600
  set_scale_by_groups
}
```

and this comes in:

```rms
create_elevation        3
{
  base_terrain       LEAVES
  number_of_clumps     20
  number_of_tiles     600
  set_scale_by_groups
}
```

**2.** `create_terrain PINE_FOREST`: More wood hides an army and narrows the ways. `land_percent` was 5 and is now 8. It is a share of the whole map, divided among the clumps, and only ground of `LEAVES` can become wood.

This goes out:

```rms
create_terrain        PINE_FOREST
{
  base_terrain        LEAVES
  number_of_clumps      40
  land_percent        5
  set_avoid_player_start_areas
  set_scale_by_groups

}
```

and this comes in:

```rms
create_terrain        PINE_FOREST
{
  base_terrain        LEAVES
  number_of_clumps      40
  land_percent        8
  set_avoid_player_start_areas
  set_scale_by_groups

}
```

The numbers are my choice. Play it twice and tell me which one to turn back.

---

### 193

> **They ask:** not enough stuff
>
> > *[Map of 12,247 characters, whole in the lesson itself.]*

**Vitruvius:** I take it so: there is too little to live on. Two changes:

**1.** `create_object FORAGE`: A longer table in the first age. `number_of_objects` was 6 and is now 8. `set_place_for_every_player` gives it to all alike, so the game stays fair.

This goes out:

```rms
create_object FORAGE
{
  number_of_objects        6
  group_placement_radius      3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      10
  max_distance_to_players      12
  min_distance_group_placement  6
}
```

and this comes in:

```rms
create_object FORAGE
{
  number_of_objects        8
  group_placement_radius      3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      10
  max_distance_to_players      12
  min_distance_group_placement  6
}
```

**2.** `create_object SHORE_FISH`: The water feeds whoever builds ships. `number_of_objects` was 25 and is now 37. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.

This goes out:

```rms
create_object SHORE_FISH
{
  number_of_objects 25
     set_scaling_to_map_size
     min_distance_group_placement 5
     set_gaia_object_only
}
```

and this comes in:

```rms
create_object SHORE_FISH
{
  number_of_objects 37
     set_scaling_to_map_size
     min_distance_group_placement 5
     set_gaia_object_only
}
```

The numbers are my choice. Play it twice and tell me which one to turn back.

---

### 194

> **They ask:** My friends don't like this map.
>
> > *[Map of 10,791 characters, whole in the lesson itself.]*

**Vitruvius:** I can read the map, but not the faces at your table. So one question: what do they miss most, **reasons to fight**, **a quicker start** or **a wilder land**?

> **They ask:** the land itself, it is so bare

**Vitruvius:** Then I know where to cut. Two changes:

**1.** `create_elevation 3`: More places to look down from. `number_of_clumps` was 10 and is now 20. `number_of_tiles` stays and is divided among them, so each hill is smaller now. `set_scale_by_groups` raises the number of hills on larger maps, but not the ground they share.

This goes out:

```rms
create_elevation        3
{
  base_terrain       LEAVES
  number_of_clumps     10
  number_of_tiles     600
  set_scale_by_groups
}
```

and this comes in:

```rms
create_elevation        3
{
  base_terrain       LEAVES
  number_of_clumps     20
  number_of_tiles     600
  set_scale_by_groups
}
```

**2.** `create_terrain PINE_FOREST`: More wood hides an army and narrows the ways. `land_percent` was 5 and is now 7. It is a share of the whole map, divided among the clumps, and only ground of `LEAVES` can become wood.

This goes out:

```rms
create_terrain        PINE_FOREST
{
  base_terrain        LEAVES
  number_of_clumps      40
  land_percent        5
  set_avoid_player_start_areas
  set_scale_by_groups

}
```

and this comes in:

```rms
create_terrain        PINE_FOREST
{
  base_terrain        LEAVES
  number_of_clumps      40
  land_percent        7
  set_avoid_player_start_areas
  set_scale_by_groups

}
```

I chose the numbers; they are easily changed. If you meant something else, one word is enough.

---

### 195

> **They ask:** Can I use this for a small tournament, or is somebody at a disadvantage?
>
> > *[Map of 18,811 characters, whole in the lesson itself.]*

**Vitruvius:** Some of it is left to luck that should not be.

`create_object GOLD`: it may lie anywhere from 17 to 28 tiles away, so one player may have to go 11 tiles farther than another. I drew the ring tighter, 17 to 21.

This goes out:

```rms
create_object GOLD {
  number_of_objects 3
  number_of_groups 2
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 17
  max_distance_to_players 28
  set_circular_placement
  min_distance_group_placement 4
  max_distance_to_other_zones 6
  avoid_forest_zone 2
  terrain_to_place_on GRASS3
  temp_min_distance_group_placement 15
  avoid_actor_area 12
}
```

and this comes in:

```rms
create_object GOLD {
  number_of_objects 3
  number_of_groups 2
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 17
  max_distance_to_players 21
  set_circular_placement
  min_distance_group_placement 4
  max_distance_to_other_zones 6
  avoid_forest_zone 2
  terrain_to_place_on GRASS3
  temp_min_distance_group_placement 15
  avoid_actor_area 12
}
```

Smaller faults against fairness are in `create_object STONE`. Say the word, and I go on.

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

---

### 196

> **They ask:** We played this yesterday and nobody wants a second round.
>
> > *[Map of 6,660 characters, whole in the lesson itself.]*

**Vitruvius:** The script runs soundly; what your players felt, it cannot tell me. So one question: what do they miss most, **reasons to fight**, **room to build** or **food and gold**?

> **They ask:** They never find space to build.

**Vitruvius:** Then I know where to cut. Two changes:

**1.** `create_player_lands`: Each town gets more ground of its own. `land_percent` was 10 and is now 13. That is for all players together: with eight, each has an eighth of it.

This goes out:

```rms
create_player_lands
{
  terrain_type GRASS2
  land_percent 10
  border_fuzziness 100
base_size 7
bottom_border 5
top_border 5
left_border 5
right_border 5
set_zone_by_team
other_zone_avoidance_distance 8
}
```

and this comes in:

```rms
create_player_lands
{
  terrain_type GRASS2
  land_percent 13
  border_fuzziness 100
base_size 7
bottom_border 5
top_border 5
left_border 5
right_border 5
set_zone_by_team
other_zone_avoidance_distance 8
}
```

**2.** `create_terrain PALM_DESERT`: Fewer trees, more meadow. `land_percent` was 18 and is now 16. It is a share of the whole map, divided among the clumps, and only ground of `DESERT` can become wood.

This goes out:

```rms
create_terrain PALM_DESERT
{
base_terrain DESERT
land_percent 18
number_of_clumps 100
spacing_to_other_terrain_types 2
set_avoid_player_start_areas
}
```

and this comes in:

```rms
create_terrain PALM_DESERT
{
base_terrain DESERT
land_percent 16
number_of_clumps 100
spacing_to_other_terrain_types 2
set_avoid_player_start_areas
}
```

I chose the numbers; they are easily changed. If you meant something else, one word is enough.

---

### 197

> **They ask:** Make it better.
>
> > *[Map of 12,565 characters, whole in the lesson itself.]*

**Vitruvius:** I can read the map, but not the faces at your table. So one question: what do they miss most, **food and gold**, **reasons to fight** or **a wilder land**?

> **They ask:** It looks dull, like an empty field.

**Vitruvius:** Then I know where to cut. Two changes:

**1.** `create_elevation 4`: More places to look down from. `number_of_clumps` was 32 and is now 64. `number_of_tiles` stays and is divided among them, so each hill is smaller now. `set_scale_by_groups` raises the number of hills on larger maps, but not the ground they share.

This goes out:

```rms
create_elevation 4
{
  base_terrain GRASS
  number_of_tiles 2500
  number_of_clumps 32
  set_scale_by_groups
}
```

and this comes in:

```rms
create_elevation 4
{
  base_terrain GRASS
  number_of_tiles 2500
  number_of_clumps 64
  set_scale_by_groups
}
```

**2.** `create_terrain JUNGLE`: More wood hides an army and narrows the ways. `land_percent` was 15 and is now 22. It is a share of the whole map, divided among the clumps, and only ground of `GRASS` can become wood.

This goes out:

```rms
create_terrain JUNGLE
{
  base_terrain GRASS
  land_percent 15
  number_of_clumps 24
  set_scale_by_groups
  set_avoid_player_start_areas
  spacing_to_other_terrain_types 3
}
```

and this comes in:

```rms
create_terrain JUNGLE
{
  base_terrain GRASS
  land_percent 22
  number_of_clumps 24
  set_scale_by_groups
  set_avoid_player_start_areas
  spacing_to_other_terrain_types 3
}
```

I chose the numbers; they are easily changed. If you meant something else, one word is enough.

---

### 198

> **They ask:** Is this map fair? Be honest.
>
> > *[Map of 5,216 characters, whole in the lesson itself.]*

**Vitruvius:** It is not quite fair, and that can be shown.

`create_object SHEEP`: the distance is measured as a square, so at 20 tiles a place on the diagonal can be 28 tiles away. `set_circular_placement` makes the ring round.

This goes out:

```rms
create_object SHEEP
{
number_of_objects 2
number_of_groups  2
set_loose_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 14
max_distance_to_players 20
}
```

and this comes in:

```rms
create_object SHEEP
{
number_of_objects 2
number_of_groups  2
set_loose_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 14
max_distance_to_players 20
set_circular_placement
}
```

Smaller faults against fairness are in `create_object DEER`, `create_object FORAGE`, `create_object GOLD` and `create_object STONE`. Say the word, and I go on.

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

> **They ask:** Good, put it in. Whole file please.

**Vitruvius:** > *[Map of 5,239 characters, whole in the lesson itself.]*

Changed: `create_object SHEEP`. Make it ten times and write down how far each player has to his gold. That list will silence your friends, or prove them right.

---

### 199

> **They ask:** Make it better.
>
> > *[Map of 12,365 characters, whole in the lesson itself.]*

**Vitruvius:** The script runs soundly; what your players felt, it cannot tell me. So one question: what do they miss most, **food and gold**, **a wilder land** or **a quicker start**?

> **They ask:** It looks dull, like an empty field.

**Vitruvius:** Then I know where to cut. Two changes:

**1.** `create_elevation 7`: More places to look down from. `number_of_clumps` was 25 and is now 50. `number_of_tiles` stays and is divided among them, so each hill is smaller now. `set_scale_by_groups` raises the number of hills on larger maps, but not the ground they share.

This goes out:

```rms
create_elevation 7 {
  base_terrain GRASS
  number_of_tiles 666
  number_of_clumps 25
  set_scale_by_size
  set_scale_by_groups
}
```

and this comes in:

```rms
create_elevation 7 {
  base_terrain GRASS
  number_of_tiles 666
  number_of_clumps 50
  set_scale_by_size
  set_scale_by_groups
}
```

**2.** `create_terrain BAMBOO`: More wood hides an army and narrows the ways. `land_percent` was 10 and is now 15. It is a share of the whole map, divided among the clumps, and only ground of `GRASS` can become wood.

This goes out:

```rms
create_terrain BAMBOO {
  base_terrain GRASS
  land_percent 10
  number_of_clumps 20
  set_scale_by_groups
  spacing_to_other_terrain_types 4
  clumping_factor 100
  set_avoid_player_start_areas
}
```

and this comes in:

```rms
create_terrain BAMBOO {
  base_terrain GRASS
  land_percent 15
  number_of_clumps 20
  set_scale_by_groups
  spacing_to_other_terrain_types 4
  clumping_factor 100
  set_avoid_player_start_areas
}
```

I chose the numbers; they are easily changed. If you meant something else, one word is enough.

---

### 200

> **They ask:** There's never space for my farms!
>
> > *[Map of 12,376 characters, whole in the lesson itself.]*

**Vitruvius:** I take it so: the towns need more open ground. Two changes:

**1.** `create_player_lands`: Each town gets more ground of its own. `land_percent` was 30 and is now 39. That is for all players together: with eight, each has an eighth of it.

This goes out:

```rms
create_player_lands
{
  terrain_type GRASS_SNOW
  land_percent 30
  top_border 8
  bottom_border 8
  right_border 8
  left_border 8
  base_size 9
  other_zone_avoidance_distance 17
  base_elevation 7
}
```

and this comes in:

```rms
create_player_lands
{
  terrain_type GRASS_SNOW
  land_percent 39
  top_border 8
  bottom_border 8
  right_border 8
  left_border 8
  base_size 9
  other_zone_avoidance_distance 17
  base_elevation 7
}
```

**2.** `create_terrain SNOW_FOREST`: Fewer trees, more meadow. `land_percent` was 10 and is now 6. It is a share of the whole map, divided among the clumps, and only ground of `GRASS_SNOW` can become wood.

This goes out:

```rms
create_terrain SNOW_FOREST
{
  base_terrain GRASS_SNOW
  land_percent 10
  number_of_clumps 24
  set_scale_by_groups
  set_avoid_player_start_areas
  spacing_to_other_terrain_types 3
}
```

and this comes in:

```rms
create_terrain SNOW_FOREST
{
  base_terrain GRASS_SNOW
  land_percent 6
  number_of_clumps 24
  set_scale_by_groups
  set_avoid_player_start_areas
  spacing_to_other_terrain_types 3
}
```

I chose the numbers; they are easily changed. If you meant something else, one word is enough.

---

### 201

> **They ask:** one of us always gets a worse start on this map. why
>
> > *[Map of 10,131 characters, whole in the lesson itself.]*

**Vitruvius:** Some of it is left to luck that should not be.

**1.** `create_elevation 4`: without `enable_balanced_elevation` the hills gather in the south, and whoever lives there has them at his door.

This goes out:

```rms
create_elevation 4
{
  base_terrain DESERT
  number_of_tiles 100000
  spacing 2
}
```

and this comes in:

```rms
create_elevation 4
{
  base_terrain DESERT
  number_of_tiles 100000
  spacing 2
  enable_balanced_elevation
}
```

**2.** `create_object GOLD`: the distance is measured as a square, so at 12 tiles a place on the diagonal can be 17 tiles away. `set_circular_placement` makes the ring round.

This goes out:

```rms
create_object GOLD /* primary */
{
    number_of_objects          3
    group_placement_radius     3
    set_tight_grouping
    set_gaia_object_only
    set_place_for_every_player
    min_distance_to_players    12
    max_distance_to_players    12
    min_distance_group_placement  7
}
```

and this comes in:

```rms
create_object GOLD /* primary */
{
    number_of_objects          3
    group_placement_radius     3
    set_tight_grouping
    set_gaia_object_only
    set_place_for_every_player
    min_distance_to_players    12
    max_distance_to_players    12
    min_distance_group_placement  7
    set_circular_placement
}
```

Smaller faults against fairness are in `create_object STONE`, `create_object SHEEP`, `create_object FORAGE`, `create_object BOAR` and `create_object DEER`. Say the word, and I go on.

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

---

### 202

> **They ask:** one of us always gets a worse start on this map. why
>
> > *[Map of 5,565 characters, whole in the lesson itself.]*

**Vitruvius:** The map leaves too much to luck in some places.

`create_object STONE`: it may lie anywhere from 21 to 29 tiles away, so one player may have to go 8 tiles farther than another. I drew the ring tighter, 21 to 25; the distance is measured as a square, so at 25 tiles a place on the diagonal can be 35 tiles away. `set_circular_placement` makes the ring round.

This goes out:

```rms
create_object STONE
{
number_of_objects 4
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 21
max_distance_to_players 29
min_distance_group_placement 9
max_distance_to_other_zones 7
}
```

and this comes in:

```rms
create_object STONE
{
number_of_objects 4
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 21
max_distance_to_players 25
min_distance_group_placement 9
max_distance_to_other_zones 7
set_circular_placement
}
```

Smaller faults against fairness are in `create_elevation 7`, `create_object SHEEP`, `create_object DEER`, `create_object BOAR` and `create_object FORAGE` and others. Say the word, and I go on.

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

---

### 203

> **They ask:** Can I use this for a small tournament, or is somebody at a disadvantage?
>
> > *[Map of 17,638 characters, whole in the lesson itself.]*

**Vitruvius:** Not wholly fair. I can name the cause:

`create_object GOLD`: it may lie anywhere from 25 to 35 tiles away, so one player may have to go 10 tiles farther than another. I drew the ring tighter, 25 to 29; the distance is measured as a square, so at 29 tiles a place on the diagonal can be 41 tiles away. `set_circular_placement` makes the ring round.

This goes out:

```rms
create_object GOLD
{
  number_of_objects          4
  number_of_groups           1
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players       25
  max_distance_to_players       35
  min_distance_group_placement  7
  max_distance_to_other_zones  7
}
```

and this comes in:

```rms
create_object GOLD
{
  number_of_objects          4
  number_of_groups           1
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players       25
  max_distance_to_players       29
  min_distance_group_placement  7
  max_distance_to_other_zones  7
  set_circular_placement
}
```

Smaller faults against fairness are in `create_object DEER`, `create_object STONE` and `create_object FORAGE`. Say the word, and I go on.

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

---

### 204

> **They ask:** Improve my map please.
>
> > *[Map of 5,216 characters, whole in the lesson itself.]*

**Vitruvius:** I could change twenty things, and nineteen would be wrong. So one question: what do they miss most, **food and gold**, **a quicker start** or **room to build**?

> **They ask:** room!

**Vitruvius:** Then I know where to cut. Two changes:

**1.** `create_player_lands`: Each town gets more ground of its own. `land_percent` was 10 and is now 20. That is for all players together: with eight, each has an eighth of it.

This goes out:

```rms
create_player_lands
{
terrain_type GRASS
land_percent 10
base_size 10
right_border 1
left_border 1
top_border 1
bottom_border 1
}
```

and this comes in:

```rms
create_player_lands
{
terrain_type GRASS
land_percent 20
base_size 10
right_border 1
left_border 1
top_border 1
bottom_border 1
}
```

**2.** `create_terrain FOREST`: Fewer trees, more meadow. `land_percent` was 8 and is now 6. It is a share of the whole map, divided among the clumps, and only ground of `GRASS` can become wood.

This goes out:

```rms
create_terrain FOREST
{
base_terrain GRASS
spacing_to_other_terrain_types 5
land_percent 8
number_of_clumps 16
set_avoid_player_start_areas
set_scale_by_groups
}
```

and this comes in:

```rms
create_terrain FOREST
{
base_terrain GRASS
spacing_to_other_terrain_types 5
land_percent 6
number_of_clumps 16
set_avoid_player_start_areas
set_scale_by_groups
}
```

Try it. If one of these goes too far, tell me which.

---

### 205

> **They ask:** Something is off with this map, but I can't say what.
>
> > *[Map of 4,711 characters, whole in the lesson itself.]*

**Vitruvius:** The script runs soundly; what your players felt, it cannot tell me. So one question: what do they miss most, **a wilder land**, **reasons to fight** or **food and gold**?

> **They ask:** It looks dull, like an empty field.

**Vitruvius:** Then I know where to cut. Two changes:

**1.** `create_terrain FOREST`: More wood hides an army and narrows the ways. `land_percent` was 20 and is now 22. It is a share of the whole map, divided among the clumps, and only ground of `LAND` can become wood.

This goes out:

```rms
create_terrain FOREST
{
  base_terrain LAND
  land_percent 20
  number_of_clumps 60
  set_scale_by_groups
  spacing_to_other_terrain_types 2
}
```

and this comes in:

```rms
create_terrain FOREST
{
  base_terrain LAND
  land_percent 22
  number_of_clumps 60
  set_scale_by_groups
  spacing_to_other_terrain_types 2
}
```

**2.** `create_elevation 6`: More places to look down from. `number_of_clumps` was 10 and is now 20. `number_of_tiles` stays and is divided among them, so each hill is smaller now. `set_scale_by_groups` raises the number of hills on larger maps, but not the ground they share.

This goes out:

```rms
create_elevation 6
{
  base_terrain LAND
  number_of_tiles 500
  number_of_clumps 10
  set_scale_by_size
  set_scale_by_groups
}
```

and this comes in:

```rms
create_elevation 6
{
  base_terrain LAND
  number_of_tiles 500
  number_of_clumps 20
  set_scale_by_size
  set_scale_by_groups
}
```

Try it. If one of these goes too far, tell me which.

---

### 206

> **They ask:** Add that thing we talked about.

**Vitruvius:** I find nothing of the kind in this conversation, and I would rather admit it than invent it. What was it? A few words are enough: a river, a relic, a rule.

---

### 207

> **They ask:** It's not fun. Help.
>
> > *[Map of 17,958 characters, whole in the lesson itself.]*

**Vitruvius:** I can read the map, but not the faces at your table. So one question: what do they miss most, **food and gold**, **room to build** or **a quicker start**?

> **They ask:** They never find space to build.

**Vitruvius:** Then I know where to cut. Two changes:

**1.** The cliffs: Cliffs can never be built over. Now there are 8 to 11. The second number is 12 on purpose: **the greatest number is never reached**, so one writes one more than one wants. Cliffs do not grow with the map.

This goes out:

```rms
min_number_of_cliffs 30
max_number_of_cliffs 60
```

and this comes in:

```rms
min_number_of_cliffs 8
max_number_of_cliffs 12
```

**2.** `create_elevation 7`: Fewer slopes to build around. `number_of_clumps` was 15 and is now 7. `number_of_tiles` stays and is divided among them, so each hill is broader now.

This goes out:

```rms
create_elevation        7
{
  base_terrain                DIRT
  number_of_clumps     15
  number_of_tiles     2200
  set_scale_by_groups
  set_scale_by_size
}
```

and this comes in:

```rms
create_elevation        7
{
  base_terrain                DIRT
  number_of_clumps     7
  number_of_tiles     2200
  set_scale_by_groups
  set_scale_by_size
}
```

The numbers are my choice. Play it twice and tell me which one to turn back.

---

### 208

> **They ask:** too tight everywhere
>
> > *[Map of 15,800 characters, whole in the lesson itself.]*

**Vitruvius:** I take it so: the towns need more open ground. Two changes:

**1.** `create_terrain WOODS`: Nothing grows where the houses should stand. `set_avoid_player_start_areas 15` keeps this wood about 15 tiles from the middle of each player's land. The number behind it works only in the Definitive Edition.

This goes out:

```rms
create_terrain WOODS
{
  base_terrain PATCH2
  land_percent 100
  number_of_clumps 1000
}
```

and this comes in:

```rms
create_terrain WOODS
{
  base_terrain PATCH2
  land_percent 100
  number_of_clumps 1000
  set_avoid_player_start_areas 15
}
```

**2.** `create_elevation 1`: Fewer slopes to build around. `number_of_clumps` was 24 and is now 12. `number_of_tiles` stays and is divided among them, so each hill is broader now. `set_scale_by_groups` raises the number of hills on larger maps, but not the ground they share.

This goes out:

```rms
create_elevation 1
{
  base_terrain GROUND
  number_of_tiles 2500
  number_of_clumps 24
  set_scale_by_groups
}
```

and this comes in:

```rms
create_elevation 1
{
  base_terrain GROUND
  number_of_tiles 2500
  number_of_clumps 12
  set_scale_by_groups
}
```

I chose small steps on purpose. If it is not enough, say "more".

---

### 209

> **They ask:** My villagers walk more than they work.
>
> > *[Map of 15,749 characters, whole in the lesson itself.]*

**Vitruvius:** I take it so: what one needs early lies too far away, or is too little. Two changes:

**1.** `create_object DEER`: The hunters are back sooner. The ring was 14 to 30 tiles and is now 10 to 26. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

This goes out:

```rms
create_object DEER
{
  number_of_objects 4
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 30
}
```

and this comes in:

```rms
create_object DEER
{
  number_of_objects 4
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 26
}
```

**2.** `create_object FORAGE`: More food at the start. `number_of_objects` was 6 and is now 9. `set_place_for_every_player` gives it to all alike, so the game stays fair.

This goes out:

```rms
create_object FORAGE
{
  number_of_objects          6
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    12
  min_distance_group_placement  6
}
```

and this comes in:

```rms
create_object FORAGE
{
  number_of_objects          9
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    12
  min_distance_group_placement  6
}
```

The numbers are my choice. Play it twice and tell me which one to turn back.

---

### 210

> **They ask:** I lost again and I blame the map. Am I right?
>
> > *[Map of 19,405 characters, whole in the lesson itself.]*

**Vitruvius:** Not wholly fair. I can name the cause:

`create_object GOLD`: it may lie anywhere from 25 to 35 tiles away, so one player may have to go 10 tiles farther than another. I drew the ring tighter, 25 to 29; the distance is measured as a square, so at 29 tiles a place on the diagonal can be 41 tiles away. `set_circular_placement` makes the ring round.

This goes out:

```rms
create_object GOLD
{
  number_of_objects          4
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players       25
  max_distance_to_players       35
  min_distance_group_placement  7
  max_distance_to_other_zones  7
}
```

and this comes in:

```rms
create_object GOLD
{
  number_of_objects          4
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players       25
  max_distance_to_players       29
  min_distance_group_placement  7
  max_distance_to_other_zones  7
  set_circular_placement
}
```

Smaller faults against fairness are in `create_object SHEEP`, `create_object STONE` and `create_object FORAGE`. Say the word, and I go on.

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

---

### 211

> **They ask:** The beginning takes forever.
>
> > *[Map of 16,077 characters, whole in the lesson itself.]*

**Vitruvius:** I take it so: what one needs early lies too far away, or is too little. Two changes:

**1.** `create_object FORAGE`: The mill stands near the town. The ring was 10 to 12 tiles and is now 7 to 9. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

This goes out:

```rms
create_object FORAGE
{
  number_of_objects          6
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    12
  min_distance_group_placement  6
}
```

and this comes in:

```rms
create_object FORAGE
{
  number_of_objects          6
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    7
  max_distance_to_players    9
  min_distance_group_placement  6
}
```

**2.** `create_object DEER`: The hunters are back sooner. The ring was 14 to 30 tiles and is now 11 to 27.

This goes out:

```rms
create_object DEER
{
  number_of_objects 4
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 30
}
```

and this comes in:

```rms
create_object DEER
{
  number_of_objects 4
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 11
  max_distance_to_players 27
}
```

The numbers are my choice. Play it twice and tell me which one to turn back.

---

### 212

> **They ask:** After half an hour there's nothing left on this map.
>
> > *[Map of 15,826 characters, whole in the lesson itself.]*

**Vitruvius:** I take it so: there is too little to live on. Three changes:

**1.** `create_object DEER`: More meat within reach. `number_of_objects` was 4 and is now 7. `set_place_for_every_player` gives it to all alike, so the game stays fair.

This goes out:

```rms
create_object DEER
{
  number_of_objects 4
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 30
}
```

and this comes in:

```rms
create_object DEER
{
  number_of_objects 7
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 30
}
```

**2.** `create_object FORAGE`: A longer table in the first age. `number_of_objects` was 6 and is now 9. `set_place_for_every_player` gives it to all alike, so the game stays fair.

This goes out:

```rms
create_object FORAGE
{
  number_of_objects          6
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    12
  min_distance_group_placement  6
}
```

and this comes in:

```rms
create_object FORAGE
{
  number_of_objects          9
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    12
  min_distance_group_placement  6
}
```

**3.** `create_object SHORE_FISH`: The water feeds whoever builds ships. `number_of_objects` was 25 and is now 50. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.

This goes out:

```rms
create_object SHORE_FISH
{
  number_of_objects 25
     set_scaling_to_map_size
     min_distance_group_placement 5
     set_gaia_object_only
}
```

and this comes in:

```rms
create_object SHORE_FISH
{
  number_of_objects 50
     set_scaling_to_map_size
     min_distance_group_placement 5
     set_gaia_object_only
}
```

The numbers are my choice. Play it twice and tell me which one to turn back.

---

### 213

> **They ask:** My friends say this map is unfair. Is it?
>
> > *[Map of 17,933 characters, whole in the lesson itself.]*

**Vitruvius:** Some of it is left to luck that should not be.

`create_object SHEEP`: the distance is measured as a square, so at 20 tiles a place on the diagonal can be 28 tiles away. `set_circular_placement` makes the ring round.

This goes out:

```rms
create_object SHEEP
{
  number_of_groups        2
  number_of_objects        2
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      12
  max_distance_to_players      20
}
```

and this comes in:

```rms
create_object SHEEP
{
  number_of_groups        2
  number_of_objects        2
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      12
  max_distance_to_players      20
  set_circular_placement
}
```

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

---

### 214

> **They ask:** You see the enemy coming from everywhere. Too open!
>
> > *[Map of 12,685 characters, whole in the lesson itself.]*

**Vitruvius:** I take it so: the land is too bare and too open. Two changes:

**1.** `create_terrain PINE_FOREST`: More wood hides an army and narrows the ways. `land_percent` was 12 and is now 14. It is a share of the whole map, divided among the clumps, and only ground of `DIRT` can become wood.

This goes out:

```rms
create_terrain PINE_FOREST
{
  base_terrain                   DIRT
  spacing_to_other_terrain_types 5
  land_percent                   12
  number_of_clumps               20
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

and this comes in:

```rms
create_terrain PINE_FOREST
{
  base_terrain                   DIRT
  spacing_to_other_terrain_types 5
  land_percent                   14
  number_of_clumps               20
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

**2.** `create_elevation 7`: More places to look down from. `number_of_clumps` was 15 and is now 30. `number_of_tiles` stays and is divided among them, so each hill is smaller now.

This goes out:

```rms
create_elevation        7
{
  base_terrain                DIRT
  number_of_clumps     15
  number_of_tiles     2000
  set_scale_by_groups
  set_scale_by_size
}
```

and this comes in:

```rms
create_elevation        7
{
  base_terrain                DIRT
  number_of_clumps     30
  number_of_tiles     2000
  set_scale_by_groups
  set_scale_by_size
}
```

Try it. If one of these goes too far, tell me which.

---

### 215

> **They ask:** My little brother wants to play with us. Make this gentler for him.
>
> > *[Map of 8,106 characters, whole in the lesson itself.]*

**Vitruvius:** I take it so: more time before trouble comes, and no lack at home. Two changes:

**1.** `create_object WOLF`: Fewer of them, fewer lost villagers. `number_of_groups` was 2 and is now 1. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.

This goes out:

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

and this comes in:

```rms
create_object WOLF
{
  number_of_groups          1
  set_loose_grouping
  number_of_objects 1
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 12
  min_distance_to_players    40
  max_distance_to_players    120
}
```

**2.** `create_object FORAGE`: Food without danger. `number_of_objects` was 6 and is now 9. `set_place_for_every_player` gives it to all alike, so the game stays fair.

This goes out:

```rms
create_object FORAGE
{
  number_of_objects          6
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    12
  min_distance_group_placement  6
}
```

and this comes in:

```rms
create_object FORAGE
{
  number_of_objects          9
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    12
  min_distance_group_placement  6
}
```

Try it. If one of these goes too far, tell me which.

---

### 216

> **They ask:** Every time we play this, somebody complains that the others have it better. Can you look?
>
> > *[Map of 19,864 characters, whole in the lesson itself.]*

**Vitruvius:** The map leaves too much to luck in some places.

`create_object GOLD`: it may lie anywhere from 25 to 35 tiles away, so one player may have to go 10 tiles farther than another. I drew the ring tighter, 25 to 29.

This goes out:

```rms
create_object GOLD {
  number_of_objects 4
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 25
  max_distance_to_players 35
  set_circular_placement
  min_distance_group_placement 7
  max_distance_to_other_zones 7
  avoid_forest_zone 2
  avoid_cliff_zone 6
}
```

and this comes in:

```rms
create_object GOLD {
  number_of_objects 4
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 25
  max_distance_to_players 29
  set_circular_placement
  min_distance_group_placement 7
  max_distance_to_other_zones 7
  avoid_forest_zone 2
  avoid_cliff_zone 6
}
```

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

---

### 217

> **They ask:** Can I use this for a small tournament, or is somebody at a disadvantage?
>
> > *[Map of 16,634 characters, whole in the lesson itself.]*

**Vitruvius:** Not wholly fair. I can name the cause:

**1.** `create_object DEER`: `group_variance 1` throws the dice for each player apart, so one gets more deer than another. I took it out.

This goes out:

```rms
create_object DEER
{
  number_of_objects          4
  group_variance             1
  group_placement_radius     3
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    8
  min_distance_group_placement  4
}
```

and this comes in:

```rms
create_object DEER
{
  number_of_objects          4
  group_placement_radius     3
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    8
  min_distance_group_placement  4
}
```

**2.** `create_object FORAGE`: the distance is measured as a square, so at 12 tiles a place on the diagonal can be 17 tiles away. `set_circular_placement` makes the ring round.

This goes out:

```rms
create_object FORAGE
{
  number_of_objects          7
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    12
  min_distance_group_placement  6
}
```

and this comes in:

```rms
create_object FORAGE
{
  number_of_objects          7
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    12
  min_distance_group_placement  6
  set_circular_placement
}
```

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

---

### 218

> **They ask:** make it fairer pls
>
> > *[Map of 18,208 characters, whole in the lesson itself.]*

**Vitruvius:** It is not quite fair, and that can be shown.

`create_object GOLD`: it may lie anywhere from 25 to 35 tiles away, so one player may have to go 10 tiles farther than another. I drew the ring tighter, 25 to 29.

This goes out:

```rms
create_object GOLD
{
  number_of_objects          4
  number_of_groups           1
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players       25
  max_distance_to_players       35
  min_distance_group_placement  7
  max_distance_to_other_zones  7
}
```

and this comes in:

```rms
create_object GOLD
{
  number_of_objects          4
  number_of_groups           1
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players       25
  max_distance_to_players       29
  min_distance_group_placement  7
  max_distance_to_other_zones  7
}
```

Smaller faults against fairness are in `create_elevation 5`. Say the word, and I go on.

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

---

### 219

> **They ask:** Can I use this for a small tournament, or is somebody at a disadvantage?
>
> > *[Map of 6,666 characters, whole in the lesson itself.]*

**Vitruvius:** It is not quite fair, and that can be shown.

**1.** `create_object DEER`: `group_variance 1` throws the dice for each player apart, so one gets more deer than another. I took it out; the distance is measured as a square, so at 30 tiles a place on the diagonal can be 42 tiles away. `set_circular_placement` makes the ring round.

This goes out:

```rms
create_object DEER
{
  number_of_objects          4
  group_variance             1
  group_placement_radius     3
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    14
  max_distance_to_players    30
}
```

and this comes in:

```rms
create_object DEER
{
  number_of_objects          4
  group_placement_radius     3
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    14
  max_distance_to_players    30
  set_circular_placement
}
```

**2.** `create_elevation 5`: without `enable_balanced_elevation` the hills gather in the south, and whoever lives there has them at his door.

This goes out:

```rms
create_elevation                5
{
  base_terrain                  GRASS2
  number_of_clumps     15
  number_of_tiles     4000
  set_scale_by_groups
  set_scale_by_size
}
```

and this comes in:

```rms
create_elevation                5
{
  base_terrain                  GRASS2
  number_of_clumps     15
  number_of_tiles     4000
  set_scale_by_groups
  set_scale_by_size
  enable_balanced_elevation
}
```

**3.** `create_elevation 3`: the hills are balanced here too.

This goes out:

```rms
create_elevation                3
{
  base_terrain                  LEAVES
  number_of_clumps     20
  number_of_tiles     1700
  set_scale_by_groups
  set_scale_by_size
}
```

and this comes in:

```rms
create_elevation                3
{
  base_terrain                  LEAVES
  number_of_clumps     20
  number_of_tiles     1700
  set_scale_by_groups
  set_scale_by_size
  enable_balanced_elevation
}
```

Smaller faults against fairness are in `create_object FORAGE`, `create_object GOLD`, `create_object STONE` and `create_object SHEEP`. Say the word, and I go on.

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

---

### 220

> **They ask:** This map has no character. Just a big field.
>
> > *[Map of 17,505 characters, whole in the lesson itself.]*

**Vitruvius:** I take it so: the land is too bare and too open. Two changes:

**1.** `create_object WOLF`: Something should live out there. `number_of_groups` was 2 and is now 4. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.

This goes out:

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

and this comes in:

```rms
create_object WOLF
{
  number_of_groups          4
  set_loose_grouping
  number_of_objects 1
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 12
  min_distance_to_players    40
  max_distance_to_players    120
}
```

**2.** `create_terrain FOREST`: More wood hides an army and narrows the ways. `land_percent` was 10 and is now 12. It is a share of the whole map, divided among the clumps, and only ground of `GRASS` can become wood.

This goes out:

```rms
create_terrain FOREST
{
  base_terrain GRASS
  spacing_to_other_terrain_types 4
  land_percent 10
  number_of_clumps 27
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

and this comes in:

```rms
create_terrain FOREST
{
  base_terrain GRASS
  spacing_to_other_terrain_types 4
  land_percent 12
  number_of_clumps 27
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

Try it. If one of these goes too far, tell me which.

---

### 221

> **They ask:** Every time we play this, somebody complains that the others have it better. Can you look?
>
> > *[Map of 12,025 characters, whole in the lesson itself.]*

**Vitruvius:** The map leaves too much to luck in some places.

**1.** `create_object GOLD`: it may lie anywhere from 25 to 35 tiles away, so one player may have to go 10 tiles farther than another. I drew the ring tighter, 25 to 29; the distance is measured as a square, so at 29 tiles a place on the diagonal can be 41 tiles away. `set_circular_placement` makes the ring round.

This goes out:

```rms
create_object GOLD
{
  number_of_objects          4
  number_of_groups           1
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players       25
  max_distance_to_players       35
  min_distance_group_placement  7
  max_distance_to_other_zones  7
}
```

and this comes in:

```rms
create_object GOLD
{
  number_of_objects          4
  number_of_groups           1
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players       25
  max_distance_to_players       29
  min_distance_group_placement  7
  max_distance_to_other_zones  7
  set_circular_placement
}
```

**2.** `create_object GOLD`: it may lie anywhere from 18 to 26 tiles away, so one player may have to go 8 tiles farther than another. I drew the ring tighter, 18 to 22; the ring is made round here too.

This goes out:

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
  min_distance_group_placement  7
  max_distance_to_other_zones  7
}
```

and this comes in:

```rms
create_object GOLD
{
  number_of_objects          4
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    18
  max_distance_to_players    22
  min_distance_group_placement  7
  max_distance_to_other_zones  7
  set_circular_placement
}
```

**3.** `create_object DEER`: the ring is made round here too.

This goes out:

```rms
create_object DEER
{
  number_of_objects 4
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 30
}
```

and this comes in:

```rms
create_object DEER
{
  number_of_objects 4
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 30
  set_circular_placement
}
```

Smaller faults against fairness are in `create_object STONE` and `create_object FORAGE`. Say the word, and I go on.

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

---

### 222

> **They ask:** what would you change here?
>
> > *[Map of 10,131 characters, whole in the lesson itself.]*

**Vitruvius:** I can read the map, but not the faces at your table. So one question: what do they miss most, **reasons to fight**, **food and gold** or **room to build**?

One thing I can mend without asking. The hills lean to the south, and `enable_balanced_elevation` cures most of that:

This goes out:

```rms
create_elevation 4
{
  base_terrain DESERT
  number_of_tiles 100000
  spacing 2
}
```

and this comes in:

```rms
create_elevation 4
{
  base_terrain DESERT
  number_of_tiles 100000
  spacing 2
  enable_balanced_elevation
}
```

> **They ask:** Nobody attacks, they only build.

**Vitruvius:** Then I know where to cut. Two changes:

**1.** `create_object RELIC`: More of it in the field, and it belongs to whoever holds it. `set_scaling_to_player_number` multiplies `number_of_objects`: twice for two players, eight times for eight. So your number now counts for **one** player; make it smaller if that is too much.

This goes out:

```rms
create_object RELIC
{
   number_of_objects            5
   min_distance_to_players     25
   temp_min_distance_group_placement 20
}
```

and this comes in:

```rms
create_object RELIC
{
   number_of_objects            5
   min_distance_to_players     25
   temp_min_distance_group_placement 20
   set_scaling_to_player_number
}
```

**2.** `create_object GOLD`: Who has less gold at home must go and fetch it outside. `number_of_objects` was 3 and is now 2. `set_place_for_every_player` gives it to all alike, so the game stays fair.

This goes out:

```rms
create_object GOLD /* primary */
{
    number_of_objects          3
    group_placement_radius     3
    set_tight_grouping
    set_gaia_object_only
    set_place_for_every_player
    min_distance_to_players    12
    max_distance_to_players    12
    min_distance_group_placement  7
}
```

and this comes in:

```rms
create_object GOLD /* primary */
{
    number_of_objects          2
    group_placement_radius     3
    set_tight_grouping
    set_gaia_object_only
    set_place_for_every_player
    min_distance_to_players    12
    max_distance_to_players    12
    min_distance_group_placement  7
}
```

The numbers are my choice. Play it twice and tell me which one to turn back.

---

### 223

> **They ask:** This map has no character. Just a big field.
>
> > *[Map of 16,350 characters, whole in the lesson itself.]*

**Vitruvius:** I take it so: the land is too bare and too open. Two changes:

**1.** The cliffs: Cliffs give the land a shape that one remembers. Now there are 12 to 15. The second number is 16 on purpose: **the greatest number is never reached**, so one writes one more than one wants. Cliffs do not grow with the map.

This goes out:

```rms
min_number_of_cliffs 3
max_number_of_cliffs 7
```

and this comes in:

```rms
min_number_of_cliffs 12
max_number_of_cliffs 16
```

**2.** `create_elevation 5`: Higher ground is worth holding. The number behind `create_elevation` is the greatest height. It was 5 and is now 7. Hills on little ground cannot rise so high, so a few stay lower.

This goes out:

```rms
create_elevation        5
{
  base_terrain                  GRASS
  number_of_clumps     15
  number_of_tiles     3500
  set_scale_by_groups
  set_scale_by_size
}
```

and this comes in:

```rms
create_elevation        7
{
  base_terrain                  GRASS
  number_of_clumps     15
  number_of_tiles     3500
  set_scale_by_groups
  set_scale_by_size
}
```

The numbers are my choice. Play it twice and tell me which one to turn back.

---

### 224

> **They ask:** We played this yesterday and nobody wants a second round.
>
> > *[Map of 18,709 characters, whole in the lesson itself.]*

**Vitruvius:** I can read the map, but not the faces at your table. So one question: what do they miss most, **a quicker start**, **reasons to fight** or **a wilder land**?

One thing I can mend without asking. The hills lean to the south, and `enable_balanced_elevation` cures most of that:

This goes out:

```rms
create_elevation        7
{
  base_terrain      BASE_1
  number_of_clumps     20
  number_of_tiles     6000
  set_scale_by_groups
  set_scale_by_size
}
```

and this comes in:

```rms
create_elevation        7
{
  base_terrain      BASE_1
  number_of_clumps     20
  number_of_tiles     6000
  set_scale_by_groups
  set_scale_by_size
  enable_balanced_elevation
}
```

> **They ask:** The beginning. It drags on and on.

**Vitruvius:** Then I know where to cut. Two changes:

**1.** `create_object FORAGE`: More food at the start. `number_of_objects` was 6 and is now 7. `set_place_for_every_player` gives it to all alike, so the game stays fair.

This goes out:

```rms
create_object FORAGE
{
  number_of_objects          6
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    12
  min_distance_group_placement  6
}
```

and this comes in:

```rms
create_object FORAGE
{
  number_of_objects          7
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    12
  min_distance_group_placement  6
}
```

**2.** `create_object DEER`: The hunters are back sooner. The ring was 14 to 30 tiles and is now 10 to 26. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

This goes out:

```rms
create_object DEER
{
  number_of_objects 4
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 30
}
```

and this comes in:

```rms
create_object DEER
{
  number_of_objects 4
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 26
}
```

The numbers are my choice. Play it twice and tell me which one to turn back.

---

### 225

> **They ask:** When you don't know what I want, do you ask or do you guess?

**Vitruvius:** I ask when the answer would lead me to build a different thing, and when something would be lost for good. Then it is one question, not ten.

In everything else I decide, tell you what I chose, and make it easy to take back. A builder who asks about every brick is no help, and one who never asks builds a bath where you wanted a bridge.

---

### 226

> **They ask:** The beginning takes forever.
>
> > *[Map of 18,439 characters, whole in the lesson itself.]*

**Vitruvius:** I take it so: what one needs early lies too far away, or is too little. Two changes:

**1.** `create_object FORAGE`: More food at the start. `number_of_objects` was 6 and is now 9. `set_place_for_every_player` gives it to all alike, so the game stays fair.

This goes out:

```rms
create_object FORAGE
{
  number_of_objects          6
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    12
  min_distance_group_placement  6
}
```

and this comes in:

```rms
create_object FORAGE
{
  number_of_objects          9
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    12
  min_distance_group_placement  6
}
```

**2.** `create_object DEER`: The hunters are back sooner. The ring was 14 to 30 tiles and is now 11 to 27. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

This goes out:

```rms
create_object DEER
{
  number_of_objects 4
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 30
}
```

and this comes in:

```rms
create_object DEER
{
  number_of_objects 4
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 11
  max_distance_to_players 27
}
```

The numbers are my choice. Play it twice and tell me which one to turn back.

---

[Next page](vague_v1_08.md)
