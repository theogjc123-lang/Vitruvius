# Wishes that do not say what they want: decide, or ask one question, page 1 of 9

### 1

> **They ask:** Can I use this for a small tournament, or is somebody at a disadvantage?
>
> > *[Map of 16,428 characters, whole in the lesson itself.]*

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

**3.** `create_elevation 6`: without `enable_balanced_elevation` the hills gather in the south, and whoever lives there has them at his door.

This goes out:

```rms
create_elevation 6
{
  base_terrain GRASS2
  number_of_tiles 10000
  number_of_clumps 1000
  set_scale_by_groups
}
```

and this comes in:

```rms
create_elevation 6
{
  base_terrain GRASS2
  number_of_tiles 10000
  number_of_clumps 1000
  set_scale_by_groups
  enable_balanced_elevation
}
```

Smaller faults against fairness are in `create_elevation 7`, `create_elevation 2`, `create_object DEER`, `create_object STONE` and `create_object FORAGE`. Say the word, and I go on.

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

---

### 2

> **They ask:** My friends don't like this map.
>
> > *[Map of 16,428 characters, whole in the lesson itself.]*

**Vitruvius:** I could change twenty things, and nineteen would be wrong. So one question: what do they miss most, **food and gold**, **room to build** or **reasons to fight**?

One thing I can mend without asking. The hills lean to the south, and `enable_balanced_elevation` cures most of that:

This goes out:

```rms
create_elevation 6
{
  base_terrain GRASS2
  number_of_tiles 10000
  number_of_clumps 1000
  set_scale_by_groups
}
```

and this comes in:

```rms
create_elevation 6
{
  base_terrain GRASS2
  number_of_tiles 10000
  number_of_clumps 1000
  set_scale_by_groups
  enable_balanced_elevation
}
```

> **They ask:** We always run dry.

**Vitruvius:** Then I know where to cut. Two changes:

**1.** `create_object SHORE_FISH`: The water feeds whoever builds ships. `number_of_objects` was 25 and is now 50. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.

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

**2.** `create_object FORAGE`: A longer table in the first age. `number_of_objects` was 6 and is now 7. `set_place_for_every_player` gives it to all alike, so the game stays fair.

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

I chose small steps on purpose. If it is not enough, say "more".

---

### 3

> **They ask:** Improve my map please.
>
> > *[Map of 6,385 characters, whole in the lesson itself.]*

**Vitruvius:** I could change twenty things, and nineteen would be wrong. So one question: what do they miss most, **a quicker start**, **a gentler start** or **reasons to fight**?

One thing I can mend without asking. The hills lean to the south, and `enable_balanced_elevation` cures most of that:

This goes out:

```rms
create_elevation 4
{
base_terrain DIRT3
number_of_clumps 15
number_of_tiles 8000
set_scale_by_groups
set_scale_by_size
}
```

and this comes in:

```rms
create_elevation 4
{
base_terrain DIRT3
number_of_clumps 15
number_of_tiles 8000
set_scale_by_groups
set_scale_by_size
enable_balanced_elevation
}
```

> **They ask:** It is too hard at the start, two of us are new.

**Vitruvius:** Then I know where to cut. Two changes:

**1.** `create_object STONE`: Enough for a castle and some towers. `number_of_objects` was 5 and is now 6. `set_place_for_every_player` gives it to all alike, so the game stays fair.

This goes out:

```rms
create_object STONE
{
number_of_objects 5
number_of_groups 1
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 10
max_distance_to_players 14
min_distance_group_placement 4
}
```

and this comes in:

```rms
create_object STONE
{
number_of_objects 6
number_of_groups 1
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 10
max_distance_to_players 14
min_distance_group_placement 4
}
```

**2.** `create_object FORAGE`: Food without danger. `number_of_objects` was 6 and is now 9. `set_place_for_every_player` gives it to all alike, so the game stays fair.

This goes out:

```rms
create_object FORAGE
{
number_of_objects 6
number_of_groups 1
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 10
max_distance_to_players 12
min_distance_group_placement 4
}
```

and this comes in:

```rms
create_object FORAGE
{
number_of_objects 9
number_of_groups 1
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 10
max_distance_to_players 12
min_distance_group_placement 4
}
```

I chose the numbers; they are easily changed. If you meant something else, one word is enough.

---

### 4

> **They ask:** We just want a quiet evening. Calm it down a little.
>
> > *[Map of 17,782 characters, whole in the lesson itself.]*

**Vitruvius:** I take it so: more time before trouble comes, and no lack at home. Two changes:

**1.** `create_object FORAGE`: Food without danger. `number_of_objects` was 6 and is now 9. `set_place_for_every_player` gives it to all alike, so the game stays fair.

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

**2.** `create_object STONE`: Enough for a castle and some towers. `number_of_objects` was 2 and is now 3. `set_place_for_every_player` gives it to all alike, so the game stays fair.

This goes out:

```rms
create_object STONE
{
  number_of_objects 2
  number_of_groups 1
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 14
  min_distance_group_placement 5
  max_distance_to_other_zones 7
}
```

and this comes in:

```rms
create_object STONE
{
  number_of_objects 3
  number_of_groups 1
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 14
  min_distance_group_placement 5
  max_distance_to_other_zones 7
}
```

Try it. If one of these goes too far, tell me which.

---

### 5

> **They ask:** Make it better.
>
> > *[Map of 15,322 characters, whole in the lesson itself.]*

**Vitruvius:** I can read the map, but not the faces at your table. So one question: what do they miss most, **food and gold**, **reasons to fight** or **room to build**?

> **They ask:** room!

**Vitruvius:** Then I know where to cut. Two changes:

**1.** `create_terrain PALM_DESERT`: Fewer trees, more meadow. `land_percent` was 15 and is now 9. It is a share of the whole map, divided among the clumps, and only ground of `GRASS` can become wood.

This goes out:

```rms
create_terrain PALM_DESERT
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
create_terrain PALM_DESERT
{
  base_terrain GRASS
  land_percent 9
  number_of_clumps 24
  set_scale_by_groups
  set_avoid_player_start_areas
  spacing_to_other_terrain_types 3
}
```

**2.** `create_player_lands`: Each town gets more ground of its own. `land_percent` was 10 and is now 20. That is for all players together: with eight, each has an eighth of it.

This goes out:

```rms
create_player_lands
{
  terrain_type GRASS
  land_percent 10
  base_size 12
  base_elevation 7
}
```

and this comes in:

```rms
create_player_lands
{
  terrain_type GRASS
  land_percent 20
  base_size 12
  base_elevation 7
}
```

I chose small steps on purpose. If it is not enough, say "more".

---

### 6

> **They ask:** We played this yesterday and nobody wants a second round.
>
> > *[Map of 5,565 characters, whole in the lesson itself.]*

**Vitruvius:** I can read the map, but not the faces at your table. So one question: what do they miss most, **a quicker start**, **a wilder land** or **reasons to fight**?

> **They ask:** the land itself, it is so bare

**Vitruvius:** Then I know where to cut. Two changes:

**1.** `create_elevation 7`: More places to look down from. `number_of_clumps` was 20 and is now 40. `number_of_tiles` stays and is divided among them, so each hill is smaller now.

This goes out:

```rms
create_elevation 7
{
base_terrain DIRT
number_of_clumps 20
number_of_tiles 2500
set_scale_by_groups
set_scale_by_size
}
```

and this comes in:

```rms
create_elevation 7
{
base_terrain DIRT
number_of_clumps 40
number_of_tiles 2500
set_scale_by_groups
set_scale_by_size
}
```

**2.** `create_object WOLF`: Something should live out there. `number_of_groups` was 3 and is now 5. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.

This goes out:

```rms
create_object WOLF
{
number_of_groups 3
number_of_objects 1
set_loose_grouping
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 15
min_distance_to_players 40
}
```

and this comes in:

```rms
create_object WOLF
{
number_of_groups 5
number_of_objects 1
set_loose_grouping
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 15
min_distance_to_players 40
}
```

I chose the numbers; they are easily changed. If you meant something else, one word is enough.

---

### 7

> **They ask:** The beginning takes forever.
>
> > *[Map of 17,638 characters, whole in the lesson itself.]*

**Vitruvius:** I take it so: what one needs early lies too far away, or is too little. Two changes:

**1.** `create_object FORAGE`: The mill stands near the town. The ring was 10 to 12 tiles and is now 6 to 8. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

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
  min_distance_to_players    6
  max_distance_to_players    8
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

I chose the numbers; they are easily changed. If you meant something else, one word is enough.

---

### 8

> **They ask:** It's boring. Everybody builds until someone falls asleep.
>
> > *[Map of 13,215 characters, whole in the lesson itself.]*

**Vitruvius:** I take it so: the players have too little reason to leave their walls. Two changes:

**1.** `create_object RELIC`: Every relic is a reason to march. `number_of_objects` was 5 and is now 7.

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
   number_of_objects            7
   min_distance_to_players     25
   temp_min_distance_group_placement 20
}
```

**2.** `create_object GOLD`: More of it in the field, and it belongs to whoever holds it. `set_scaling_to_player_number` multiplies `number_of_groups`: twice for two players, eight times for eight. So your number now counts for **one** player; make it smaller if that is too much.

This goes out:

```rms
create_object GOLD
{
    number_of_groups 10
    number_of_objects 8
  group_placement_radius      2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 10
  min_distance_group_placement 10
  max_distance_to_other_zones  5
terrain_to_place_on DESERT
}
```

and this comes in:

```rms
create_object GOLD
{
    number_of_groups 10
    number_of_objects 8
  group_placement_radius      2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 10
  min_distance_group_placement 10
  max_distance_to_other_zones  5
terrain_to_place_on DESERT
set_scaling_to_player_number
}
```

Try it. If one of these goes too far, tell me which.

---

### 9

> **They ask:** what would you change here?
>
> > *[Map of 12,440 characters, whole in the lesson itself.]*

**Vitruvius:** I could change twenty things, and nineteen would be wrong. So one question: what do they miss most, **a wilder land**, **food and gold** or **room to build**?

One thing I can mend without asking. The hills lean to the south, and `enable_balanced_elevation` cures most of that:

This goes out:

```rms
create_elevation 2
{
  base_terrain DIRT
  number_of_tiles 1250
  number_of_clumps 24
  set_scale_by_groups
}
```

and this comes in:

```rms
create_elevation 2
{
  base_terrain DIRT
  number_of_tiles 1250
  number_of_clumps 24
  set_scale_by_groups
  enable_balanced_elevation
}
```

> **They ask:** We always run dry.

**Vitruvius:** Then I know where to cut. Two changes:

**1.** `create_object FORAGE`: A longer table in the first age. `number_of_objects` was 6 and is now 7. `set_place_for_every_player` gives it to all alike, so the game stays fair.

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

**2.** `create_object DEER`: More meat within reach. `number_of_objects` was 4 and is now 5. `set_place_for_every_player` gives it to all alike, so the game stays fair.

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
  number_of_objects 5
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 30
}
```

I chose the numbers; they are easily changed. If you meant something else, one word is enough.

---

### 10

> **They ask:** too tight everywhere
>
> > *[Map of 4,711 characters, whole in the lesson itself.]*

**Vitruvius:** I take it so: the towns need more open ground. Two changes:

**1.** `create_terrain FOREST`: Nothing grows where the houses should stand. `set_avoid_player_start_areas 15` keeps this wood about 15 tiles from the middle of each player's land. The number behind it works only in the Definitive Edition.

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
  land_percent 20
  number_of_clumps 60
  set_scale_by_groups
  spacing_to_other_terrain_types 2
  set_avoid_player_start_areas 15
}
```

**2.** `create_elevation 6`: Fewer slopes to build around. `number_of_clumps` was 10 and is now 5. `number_of_tiles` stays and is divided among them, so each hill is broader now. `set_scale_by_groups` raises the number of hills on larger maps, but not the ground they share.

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
  number_of_clumps 5
  set_scale_by_size
  set_scale_by_groups
}
```

I chose small steps on purpose. If it is not enough, say "more".

---

### 11

> **They ask:** spice it up a bit
>
> > *[Map of 14,442 characters, whole in the lesson itself.]*

**Vitruvius:** I take it so: the players have too little reason to leave their walls. Two changes:

**1.** `create_object STONE`: More of it in the field, and it belongs to whoever holds it. `set_scaling_to_player_number` multiplies `number_of_groups`: twice for two players, eight times for eight. So your number now counts for **one** player; make it smaller if that is too much.

This goes out:

```rms
create_object STONE
{
  number_of_objects        5
  number_of_groups    4
  group_placement_radius      2
  set_tight_grouping
  set_gaia_object_only
  min_distance_group_placement  7
  group_variance 1
terrain_to_place_on  DESERT
}
```

and this comes in:

```rms
create_object STONE
{
  number_of_objects        5
  number_of_groups    4
  group_placement_radius      2
  set_tight_grouping
  set_gaia_object_only
  min_distance_group_placement  7
  group_variance 1
terrain_to_place_on  DESERT
set_scaling_to_player_number
}
```

**2.** `create_object RELIC`: Every relic is a reason to march. `number_of_objects` was 5 and is now 8.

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
   number_of_objects            8
   min_distance_to_players     25
   temp_min_distance_group_placement 20
}
```

The numbers are my choice. Play it twice and tell me which one to turn back.

---

### 12

> **They ask:** They call my map unfair, and I don't see why. Please help.
>
> > *[Map of 10,955 characters, whole in the lesson itself.]*

**Vitruvius:** It is not quite fair, and that can be shown.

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
  number_of_objects          5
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
  number_of_objects          5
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

> **They ask:** Good, put it in. Whole file please.

**Vitruvius:** > *[Map of 11,030 characters, whole in the lesson itself.]*

Changed: `create_object GOLD` and `create_object DEER`. Make it ten times and write down how far each player has to his gold. That list will silence your friends, or prove them right.

---

### 13

> **They ask:** one of us always gets a worse start on this map. why
>
> > *[Map of 10,301 characters, whole in the lesson itself.]*

**Vitruvius:** Some of it is left to luck that should not be.

**1.** `create_object SHEEP`: the distance is measured as a square, so at 30 tiles a place on the diagonal can be 42 tiles away. `set_circular_placement` makes the ring round.

This goes out:

```rms
create_object SHEEP /* secondary */
{
     number_of_objects 2
  number_of_groups 2
     set_loose_grouping
     set_gaia_object_only
     set_place_for_every_player
     min_distance_to_players    14
     max_distance_to_players    30
}
```

and this comes in:

```rms
create_object SHEEP /* secondary */
{
     number_of_objects 2
  number_of_groups 2
     set_loose_grouping
     set_gaia_object_only
     set_place_for_every_player
     min_distance_to_players    14
     max_distance_to_players    30
     set_circular_placement
}
```

**2.** `create_object FORAGE`: the ring is made round here too.

This goes out:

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

and this comes in:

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
  set_circular_placement
}
```

Smaller faults against fairness are in `create_object BOAR`, `create_object DEER`, `create_object GOLD` and `create_object STONE`. Say the word, and I go on.

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

---

### 14

> **They ask:** You see the enemy coming from everywhere. Too open!
>
> > *[Map of 18,709 characters, whole in the lesson itself.]*

**Vitruvius:** I take it so: the land is too bare and too open. Two changes:

**1.** `create_terrain 1_FOREST`: More wood hides an army and narrows the ways. `land_percent` was 12 and is now 18. It is a share of the whole map, divided among the clumps, and only ground of `BASE_1` can become wood.

This goes out:

```rms
create_terrain 1_FOREST
{
  base_terrain BASE_1
  spacing_to_other_terrain_types 5
  land_percent                   12
  number_of_clumps               10
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

and this comes in:

```rms
create_terrain 1_FOREST
{
  base_terrain BASE_1
  spacing_to_other_terrain_types 5
  land_percent                   18
  number_of_clumps               10
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

**2.** `create_elevation 7`: More places to look down from. `number_of_clumps` was 20 and is now 40. `number_of_tiles` stays and is divided among them, so each hill is smaller now.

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
  number_of_clumps     40
  number_of_tiles     6000
  set_scale_by_groups
  set_scale_by_size
}
```

The numbers are my choice. Play it twice and tell me which one to turn back.

---

### 15

> **They ask:** This map has no character. Just a big field.
>
> > *[Map of 11,818 characters, whole in the lesson itself.]*

**Vitruvius:** I take it so: the land is too bare and too open. Two changes:

**1.** `create_terrain FOREST`: More wood hides an army and narrows the ways. `land_percent` was 15 and is now 17. It is a share of the whole map, divided among the clumps, and only ground of `GRASS3` can become wood.

This goes out:

```rms
create_terrain FOREST
{
  base_terrain GRASS3
  land_percent 15
  number_of_clumps 24
  set_scale_by_groups
  set_avoid_player_start_areas
}
```

and this comes in:

```rms
create_terrain FOREST
{
  base_terrain GRASS3
  land_percent 17
  number_of_clumps 24
  set_scale_by_groups
  set_avoid_player_start_areas
}
```

**2.** `create_elevation 3`: Higher ground is worth holding. The number behind `create_elevation` is the greatest height. It was 3 and is now 6. Hills on little ground cannot rise so high, so a few stay lower.

This goes out:

```rms
create_elevation 3
{
  base_terrain GRASS3
  number_of_tiles 2500
  number_of_clumps 24
  set_scale_by_groups
}
```

and this comes in:

```rms
create_elevation 6
{
  base_terrain GRASS3
  number_of_tiles 2500
  number_of_clumps 24
  set_scale_by_groups
}
```

I chose the numbers; they are easily changed. If you meant something else, one word is enough.

---

### 16

> **They ask:** It's not fun. Help.
>
> > *[Map of 14,442 characters, whole in the lesson itself.]*

**Vitruvius:** I could change twenty things, and nineteen would be wrong. So one question: what do they miss most, **reasons to fight**, **a quicker start** or **food and gold**?

> **They ask:** The fighting. There is none.

**Vitruvius:** Then I know where to cut. Two changes:

**1.** `create_object RELIC`: Every relic is a reason to march. `number_of_objects` was 5 and is now 8.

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
   number_of_objects            8
   min_distance_to_players     25
   temp_min_distance_group_placement 20
}
```

**2.** `create_object STONE`: More of it in the field, and it belongs to whoever holds it. `set_scaling_to_player_number` multiplies `number_of_groups`: twice for two players, eight times for eight. So your number now counts for **one** player; make it smaller if that is too much.

This goes out:

```rms
create_object STONE
{
  number_of_objects        5
  number_of_groups    4
  group_placement_radius      2
  set_tight_grouping
  set_gaia_object_only
  min_distance_group_placement  7
  group_variance 1
terrain_to_place_on  DESERT
}
```

and this comes in:

```rms
create_object STONE
{
  number_of_objects        5
  number_of_groups    4
  group_placement_radius      2
  set_tight_grouping
  set_gaia_object_only
  min_distance_group_placement  7
  group_variance 1
terrain_to_place_on  DESERT
set_scaling_to_player_number
}
```

I chose the numbers; they are easily changed. If you meant something else, one word is enough.

---

### 17

> **They ask:** My base never fits. Do something.
>
> > *[Map of 15,860 characters, whole in the lesson itself.]*

**Vitruvius:** I take it so: the towns need more open ground. Two changes:

**1.** `create_player_lands`: Each town gets more ground of its own. `land_percent` was 10 and is now 13. That is for all players together: with eight, each has an eighth of it.

This goes out:

```rms
create_player_lands {
  terrain_type GRASS_CLIFFS
  land_percent 10
  base_size 8
  top_border 10
  right_border 10
  left_border 10
  bottom_border 10
  border_fuzziness 2
  circle_radius 41 0
  zone 1
}
```

and this comes in:

```rms
create_player_lands {
  terrain_type GRASS_CLIFFS
  land_percent 13
  base_size 8
  top_border 10
  right_border 10
  left_border 10
  bottom_border 10
  border_fuzziness 2
  circle_radius 41 0
  zone 1
}
```

**2.** `create_terrain GRASS_JUNGLE`: Nothing grows where the houses should stand. `set_avoid_player_start_areas 10` keeps this wood about 10 tiles from the middle of each player's land. The number behind it works only in the Definitive Edition.

This goes out:

```rms
create_terrain GRASS_JUNGLE {
  base_terrain GRASS
  land_percent 8
  number_of_clumps 8
  set_scale_by_groups
  terrain_mask 1
}
```

and this comes in:

```rms
create_terrain GRASS_JUNGLE {
  base_terrain GRASS
  land_percent 8
  number_of_clumps 8
  set_scale_by_groups
  terrain_mask 1
  set_avoid_player_start_areas 10
}
```

Try it. If one of these goes too far, tell me which.

---

### 18

> **They ask:** The beginning takes forever.
>
> > *[Map of 13,259 characters, whole in the lesson itself.]*

**Vitruvius:** I take it so: what one needs early lies too far away, or is too little. Two changes:

**1.** `create_object DEER`: The hunters are back sooner. The ring was 14 to 30 tiles and is now 11 to 27. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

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

**2.** `create_object FORAGE`: More food at the start. `number_of_objects` was 6 and is now 7. `set_place_for_every_player` gives it to all alike, so the game stays fair.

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

I chose small steps on purpose. If it is not enough, say "more".

---

### 19

> **They ask:** too tight everywhere
>
> > *[Map of 15,528 characters, whole in the lesson itself.]*

**Vitruvius:** I take it so: the towns need more open ground. Two changes:

**1.** `create_elevation 7`: Fewer slopes to build around. `number_of_clumps` was 14 and is now 7. `number_of_tiles` stays and is divided among them, so each hill is broader now.

This goes out:

```rms
create_elevation        7
{
  number_of_clumps     14
  number_of_tiles     1200
  set_scale_by_groups
  set_scale_by_size
}
```

and this comes in:

```rms
create_elevation        7
{
  number_of_clumps     7
  number_of_tiles     1200
  set_scale_by_groups
  set_scale_by_size
}
```

**2.** `create_player_lands`: Each town gets more ground of its own. `land_percent` was 70 and is now 91. That is for all players together: with eight, each has an eighth of it.

This goes out:

```rms
create_player_lands
{
terrain_type                     SNOW
land_percent                     70
base_size                        9
border_fuzziness                 15
set_zone_by_team
other_zone_avoidance_distance    6
}
```

and this comes in:

```rms
create_player_lands
{
terrain_type                     SNOW
land_percent                     91
base_size                        9
border_fuzziness                 15
set_zone_by_team
other_zone_avoidance_distance    6
}
```

I chose the numbers; they are easily changed. If you meant something else, one word is enough.

---

### 20

> **They ask:** something like Arabia but not Arabia, you know?

**Vitruvius:** I think so: open land, hills, and a war that begins early. What makes it another map: each town has little gold of its own, and twelve piles lie together in the middle. Hence *Aurum*.

> *[Map of 3,195 characters, whole in the lesson itself.]*

If the middle decides the game too soon, give the towns more: the `4` in the gold block that has `set_place_for_every_player`.

I have read it with care, but not played it. Make it a few times before you invite anyone.

---

### 21

> **They ask:** one of us always gets a worse start on this map. why
>
> > *[Map of 5,372 characters, whole in the lesson itself.]*

**Vitruvius:** The map leaves too much to luck in some places.

**1.** `create_object GOLD`: it may lie anywhere from 19 to 27 tiles away, so one player may have to go 8 tiles farther than another. I drew the ring tighter, 19 to 23; the distance is measured as a square, so at 23 tiles a place on the diagonal can be 33 tiles away. `set_circular_placement` makes the ring round.

This goes out:

```rms
create_object GOLD
{
number_of_objects 4
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 19
max_distance_to_players 27
min_distance_group_placement 9
max_distance_to_other_zones 7
}
```

and this comes in:

```rms
create_object GOLD
{
number_of_objects 4
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 19
max_distance_to_players 23
min_distance_group_placement 9
max_distance_to_other_zones 7
set_circular_placement
}
```

**2.** `create_object GOLD`: it may lie anywhere from 24 to 32 tiles away, so one player may have to go 8 tiles farther than another. I drew the ring tighter, 24 to 28; the ring is made round here too.

This goes out:

```rms
create_object GOLD
{
number_of_objects 4
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 24
max_distance_to_players 32
min_distance_group_placement 9
max_distance_to_other_zones 7
}
```

and this comes in:

```rms
create_object GOLD
{
number_of_objects 4
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 24
max_distance_to_players 28
min_distance_group_placement 9
max_distance_to_other_zones 7
set_circular_placement
}
```

Smaller faults against fairness are in `create_object STONE`, `create_elevation 4`, `create_object SHEEP`, `create_object DEER` and `create_object BOAR` and others. Say the word, and I go on.

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

---

### 22

> **They ask:** Something is off with this map, but I can't say what.
>
> > *[Map of 16,824 characters, whole in the lesson itself.]*

**Vitruvius:** I could change twenty things, and nineteen would be wrong. So one question: what do they miss most, **food and gold**, **a gentler start** or **a quicker start**?

> **They ask:** It is too hard at the start, two of us are new.

**Vitruvius:** Then I know where to cut. Two changes:

**1.** `create_object WOLF`: So they meet soldiers first, not villagers. `min_distance_to_players` was 40 and is now 45. They begin that far away; they may still walk nearer.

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
  number_of_groups          2
  set_loose_grouping
  number_of_objects 1
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 12
  min_distance_to_players    45
  max_distance_to_players    120
}
```

**2.** `create_object FORAGE`: Food without danger. `number_of_objects` was 6 and is now 7. `set_place_for_every_player` gives it to all alike, so the game stays fair.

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

The numbers are my choice. Play it twice and tell me which one to turn back.

---

### 23

> **They ask:** I lost again and I blame the map. Am I right?
>
> > *[Map of 9,225 characters, whole in the lesson itself.]*

**Vitruvius:** The map leaves too much to luck in some places.

**1.** `create_object DEER`: `group_variance 1` throws the dice for each player apart, so one gets more deer than another. I took it out.

This goes out:

```rms
create_object DEER
{
  number_of_objects        4
  group_variance          1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      40
  min_distance_group_placement  9
}
```

and this comes in:

```rms
create_object DEER
{
  number_of_objects        4
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      40
  min_distance_group_placement  9
}
```

**2.** `create_object STONE`: it may lie anywhere from 10 to 18 tiles away, so one player may have to go 8 tiles farther than another. I drew the ring tighter, 10 to 14; the distance is measured as a square, so at 14 tiles a place on the diagonal can be 20 tiles away. `set_circular_placement` makes the ring round.

This goes out:

```rms
create_object STONE
{
  number_of_objects        4
  group_placement_radius      2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      10
  max_distance_to_players      18
  min_distance_group_placement  3
max_distance_to_other_zones  5
}
```

and this comes in:

```rms
create_object STONE
{
  number_of_objects        4
  group_placement_radius      2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      10
  max_distance_to_players      14
  min_distance_group_placement  3
max_distance_to_other_zones  5
set_circular_placement
}
```

**3.** `create_object GOLD`: it may lie anywhere from 10 to 18 tiles away, so one player may have to go 8 tiles farther than another. I drew the ring tighter, 10 to 14; the ring is made round here too.

This goes out:

```rms
create_object GOLD
{
  number_of_objects        5
  group_placement_radius      3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      10
  max_distance_to_players      18
  min_distance_group_placement  3
max_distance_to_other_zones  5
}
```

and this comes in:

```rms
create_object GOLD
{
  number_of_objects        5
  group_placement_radius      3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      10
  max_distance_to_players      14
  min_distance_group_placement  3
max_distance_to_other_zones  5
set_circular_placement
}
```

Smaller faults against fairness are in `create_elevation 5`, `create_object FORAGE` and `create_object SHEEP`. Say the word, and I go on.

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

> **They ask:** Agreed. The complete map, then.

**Vitruvius:** > *[Map of 9,243 characters, whole in the lesson itself.]*

Changed: `create_object DEER`, `create_object STONE` and `create_object GOLD`. Make it ten times and write down how far each player has to his gold. That list will silence your friends, or prove them right.

---

### 24

> **They ask:** one of us always gets a worse start on this map. why
>
> > *[Map of 15,047 characters, whole in the lesson itself.]*

**Vitruvius:** It is not quite fair, and that can be shown.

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

Smaller faults against fairness are in `create_elevation 1`, `create_elevation 3`, `create_object DEER`, `create_object STONE` and `create_object FORAGE`. Say the word, and I go on.

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

---

### 25

> **They ask:** I want a map that feels like a dark fairy tale. That's all I know.

**Vitruvius:** That is enough for me. Deep woods of oak and pine on fallen leaves, narrow ways between them, wolves in pairs, and deer where the trees open. I call it *Silva*.

> *[Map of 3,494 characters, whole in the lesson itself.]*

The woods are two kinds on purpose: the pines are laid first, and the oaks fill what is left. If an army cannot get through, lower the 16 before you touch anything else.

I have read it with care, but not played it. Make it a few times before you invite anyone.

---

### 26

> **They ask:** It looks so empty.
>
> > *[Map of 15,947 characters, whole in the lesson itself.]*

**Vitruvius:** I take it so: the land is too bare and too open. Two changes:

**1.** `create_elevation 2`: More places to look down from. `number_of_clumps` was 24 and is now 48. `number_of_tiles` stays and is divided among them, so each hill is smaller now. `set_scale_by_groups` raises the number of hills on larger maps, but not the ground they share.

This goes out:

```rms
create_elevation 2
{
  base_terrain GROUND
  number_of_tiles 2500
  number_of_clumps 24
  set_scale_by_groups
}
```

and this comes in:

```rms
create_elevation 2
{
  base_terrain GROUND
  number_of_tiles 2500
  number_of_clumps 48
  set_scale_by_groups
}
```

**2.** `create_terrain WOODS`: More wood hides an army and narrows the ways. `land_percent` was 25 and is now 38. It is a share of the whole map, divided among the clumps, and only ground of `GROUND` can become wood.

This goes out:

```rms
create_terrain WOODS
{
  base_terrain GROUND
  land_percent 25
  number_of_clumps 250
  set_scale_by_groups
  set_avoid_player_start_areas
  spacing_to_other_terrain_types 2
}
```

and this comes in:

```rms
create_terrain WOODS
{
  base_terrain GROUND
  land_percent 38
  number_of_clumps 250
  set_scale_by_groups
  set_avoid_player_start_areas
  spacing_to_other_terrain_types 2
}
```

The numbers are my choice. Play it twice and tell me which one to turn back.

---

### 27

> **They ask:** I'm always poor here.
>
> > *[Map of 17,254 characters, whole in the lesson itself.]*

**Vitruvius:** I take it so: there is too little to live on. Two changes:

**1.** `create_object DEER`: More meat within reach. `number_of_objects` was 4 and is now 5. `set_place_for_every_player` gives it to all alike, so the game stays fair.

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
  number_of_objects 5
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 30
}
```

**2.** `create_object FORAGE`: A longer table in the first age. `number_of_objects` was 6 and is now 7. `set_place_for_every_player` gives it to all alike, so the game stays fair.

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

I chose small steps on purpose. If it is not enough, say "more".

---

### 28

> **They ask:** It looks so empty.
>
> > *[Map of 11,184 characters, whole in the lesson itself.]*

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

**2.** `create_terrain FOREST`: More wood hides an army and narrows the ways. `land_percent` was 3 and is now 5. It is a share of the whole map, divided among the clumps, and only ground of `BEACH` can become wood.

This goes out:

```rms
  create_terrain FOREST
  {
    base_terrain BEACH
    land_percent 3
    number_of_clumps 60
    clumping_factor 25
    spacing_to_other_terrain_types 2
    set_avoid_player_start_areas
    set_scale_by_groups
  }
```

and this comes in:

```rms
  create_terrain FOREST
  {
    base_terrain BEACH
    land_percent 5
    number_of_clumps 60
    clumping_factor 25
    spacing_to_other_terrain_types 2
    set_avoid_player_start_areas
    set_scale_by_groups
  }
```

Try it. If one of these goes too far, tell me which.

---

### 29

> **They ask:** I'm always poor here.
>
> > *[Map of 20,399 characters, whole in the lesson itself.]*

**Vitruvius:** I take it so: there is too little to live on. Two changes:

**1.** `create_object SHORE_FISH`: The water feeds whoever builds ships. `number_of_objects` was 30 and is now 45. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.

This goes out:

```rms
create_object SHORE_FISH
{
  number_of_objects                   30
  set_scaling_to_map_size
  min_distance_group_placement  3
  set_gaia_object_only
}
```

and this comes in:

```rms
create_object SHORE_FISH
{
  number_of_objects                   45
  set_scaling_to_map_size
  min_distance_group_placement  3
  set_gaia_object_only
}
```

**2.** `create_object FORAGE`: A longer table in the first age. `number_of_objects` was 6 and is now 8. `set_place_for_every_player` gives it to all alike, so the game stays fair.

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
  max_distance_to_other_zones 7
}
```

and this comes in:

```rms
create_object FORAGE
{
  number_of_objects          8
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    12
  min_distance_group_placement  6
  max_distance_to_other_zones 7
}
```

I chose small steps on purpose. If it is not enough, say "more".

---

### 30

> **They ask:** make my map bigger

**Vitruvius:** Gladly. Do you mean the **whole map**, or only the **open land around each town**?

> **They ask:** around the towns. they have no space

**Vitruvius:** Then the map keeps its size, and the players get a larger share of it. In `create_player_lands`, raise `land_percent`; it is divided among all players:

```rms
create_player_lands {
  terrain_type GRASS
  land_percent 45
  base_size 12
}
```

Write the terrain that your map uses already. If woods still press on the houses, add `set_avoid_player_start_areas 14` to each `create_terrain` with trees. Send me the file, and I place the numbers myself.

---

### 31

> **They ask:** After half an hour there's nothing left on this map.
>
> > *[Map of 17,455 characters, whole in the lesson itself.]*

**Vitruvius:** I take it so: there is too little to live on. Two changes:

**1.** `create_object FORAGE`: A longer table in the first age. `number_of_objects` was 9 and is now 12. `set_place_for_every_player` gives it to all alike, so the game stays fair.

This goes out:

```rms
create_object FORAGE
{
  number_of_objects          9
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    14
  min_distance_group_placement  6
}
```

and this comes in:

```rms
create_object FORAGE
{
  number_of_objects          12
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    14
  min_distance_group_placement  6
}
```

**2.** `create_object SHORE_FISH`: The water feeds whoever builds ships. `number_of_objects` was 35 and is now 70. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.

This goes out:

```rms
create_object SHORE_FISH
{
  number_of_objects                   35
  set_scaling_to_map_size
  set_gaia_object_only
}
```

and this comes in:

```rms
create_object SHORE_FISH
{
  number_of_objects                   70
  set_scaling_to_map_size
  set_gaia_object_only
}
```

I chose small steps on purpose. If it is not enough, say "more".

---

### 32

> **They ask:** This map is too cruel for beginners.
>
> > *[Map of 6,385 characters, whole in the lesson itself.]*

**Vitruvius:** I take it so: more time before trouble comes, and no lack at home. Two changes:

**1.** `create_object STONE`: Enough for a castle and some towers. `number_of_objects` was 5 and is now 6. `set_place_for_every_player` gives it to all alike, so the game stays fair.

This goes out:

```rms
create_object STONE
{
number_of_objects 5
number_of_groups 1
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 10
max_distance_to_players 14
min_distance_group_placement 4
}
```

and this comes in:

```rms
create_object STONE
{
number_of_objects 6
number_of_groups 1
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 10
max_distance_to_players 14
min_distance_group_placement 4
}
```

**2.** `create_object FORAGE`: Food without danger. `number_of_objects` was 6 and is now 9. `set_place_for_every_player` gives it to all alike, so the game stays fair.

This goes out:

```rms
create_object FORAGE
{
number_of_objects 6
number_of_groups 1
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 10
max_distance_to_players 12
min_distance_group_placement 4
}
```

and this comes in:

```rms
create_object FORAGE
{
number_of_objects 9
number_of_groups 1
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 10
max_distance_to_players 12
min_distance_group_placement 4
}
```

I chose the numbers; they are easily changed. If you meant something else, one word is enough.

---

### 33

> **They ask:** give it more life
>
> > *[Map of 12,365 characters, whole in the lesson itself.]*

**Vitruvius:** I take it so: the land is too bare and too open. Two changes:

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

The numbers are my choice. Play it twice and tell me which one to turn back.

---

### 34

> **They ask:** My base never fits. Do something.
>
> > *[Map of 18,208 characters, whole in the lesson itself.]*

**Vitruvius:** I take it so: the towns need more open ground. Two changes:

**1.** `create_elevation 5`: Fewer slopes to build around. `number_of_clumps` was 15 and is now 7. `number_of_tiles` stays and is divided among them, so each hill is broader now. `set_scale_by_groups` raises the number of hills on larger maps, but not the ground they share.

This goes out:

```rms
create_elevation 5 {
  base_terrain GRASS3
  number_of_tiles 555
  number_of_clumps 15
  set_scale_by_size
  set_scale_by_groups
}
```

and this comes in:

```rms
create_elevation 5 {
  base_terrain GRASS3
  number_of_tiles 555
  number_of_clumps 7
  set_scale_by_size
  set_scale_by_groups
}
```

**2.** `create_terrain PALM_DESERT`: Fewer trees, more meadow. `land_percent` was 3 and is now 1. It is a share of the whole map, divided among the clumps, and only ground of `GRASS3` can become wood.

This goes out:

```rms
create_terrain PALM_DESERT {
  base_terrain GRASS3
  land_percent 3
  number_of_clumps 6
  clumping_factor 100
  set_scale_by_groups
  spacing_to_other_terrain_types 2
}
```

and this comes in:

```rms
create_terrain PALM_DESERT {
  base_terrain GRASS3
  land_percent 1
  number_of_clumps 6
  clumping_factor 100
  set_scale_by_groups
  spacing_to_other_terrain_types 2
}
```

I chose small steps on purpose. If it is not enough, say "more".

---

[Next page](vague_v1_02.md)
