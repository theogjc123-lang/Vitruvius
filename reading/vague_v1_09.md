# Wishes that do not say what they want: decide, or ask one question, page 9 of 9

### 257

> **They ask:** My friends say this map is unfair. Is it?
>
> > *[Map of 15,947 characters, whole in the lesson itself.]*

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

**3.** `create_elevation 2`: without `enable_balanced_elevation` the hills gather in the south, and whoever lives there has them at his door.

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
  number_of_clumps 24
  set_scale_by_groups
  enable_balanced_elevation
}
```

Smaller faults against fairness are in `create_object DEER`, `create_object STONE` and `create_object FORAGE`. Say the word, and I go on.

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

---

### 258

> **They ask:** We played this yesterday and nobody wants a second round.
>
> > *[Map of 5,485 characters, whole in the lesson itself.]*

**Vitruvius:** I could change twenty things, and nineteen would be wrong. So one question: what do they miss most, **food and gold**, **a wilder land** or **a quicker start**?

> **They ask:** the land itself, it is so bare

**Vitruvius:** Then I know where to cut. Two changes:

**1.** `create_elevation 7`: More places to look down from. `number_of_clumps` was 100 and is now 200. `number_of_tiles` stays and is divided among them, so each hill is smaller now. `set_scale_by_groups` raises the number of hills on larger maps, but not the ground they share.

This goes out:

```rms
create_elevation 7
{
base_terrain DIRT
number_of_tiles 2500
number_of_clumps 100
set_scale_by_groups
}
```

and this comes in:

```rms
create_elevation 7
{
base_terrain DIRT
number_of_tiles 2500
number_of_clumps 200
set_scale_by_groups
}
```

**2.** `create_terrain FOREST`: More wood hides an army and narrows the ways. `land_percent` was 9 and is now 14. It is a share of the whole map, divided among the clumps, and only ground of `DIRT` can become wood.

This goes out:

```rms
create_terrain FOREST
{
base_terrain DIRT
land_percent 9
number_of_clumps 11
set_scale_by_groups
set_avoid_player_start_areas
spacing_to_other_terrain_types 3
}
```

and this comes in:

```rms
create_terrain FOREST
{
base_terrain DIRT
land_percent 14
number_of_clumps 11
set_scale_by_groups
set_avoid_player_start_areas
spacing_to_other_terrain_types 3
}
```

I chose small steps on purpose. If it is not enough, say "more".

---

### 259

> **They ask:** Can I use this for a small tournament, or is somebody at a disadvantage?
>
> > *[Map of 12,376 characters, whole in the lesson itself.]*

**Vitruvius:** Not wholly fair. I can name the cause:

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

Smaller faults against fairness are in `create_object DEER`, `create_object STONE` and `create_object FORAGE`. Say the word, and I go on.

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

---

### 260

> **They ask:** We just want a quiet evening. Calm it down a little.
>
> > *[Map of 16,740 characters, whole in the lesson itself.]*

**Vitruvius:** I take it so: more time before trouble comes, and no lack at home. Two changes:

**1.** `create_object FORAGE`: Food without danger. `number_of_objects` was 6 and is now 7. `set_place_for_every_player` gives it to all alike, so the game stays fair.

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

**2.** `create_object WOLF`: Fewer of them, fewer lost villagers. `number_of_groups` was 2 and is now 1. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.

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

Try it. If one of these goes too far, tell me which.

---

### 261

> **They ask:** The beginning takes forever.
>
> > *[Map of 5,395 characters, whole in the lesson itself.]*

**Vitruvius:** I take it so: what one needs early lies too far away, or is too little. Two changes:

**1.** `create_object STONE`: A shorter way here too. The ring was 14 to 19 tiles and is now 11 to 16. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

This goes out:

```rms
create_object STONE
{
number_of_objects 5
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 14
max_distance_to_players 19
min_distance_group_placement 9
max_distance_to_other_zones 7
}
```

and this comes in:

```rms
create_object STONE
{
number_of_objects 5
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 11
max_distance_to_players 16
min_distance_group_placement 9
max_distance_to_other_zones 7
}
```

**2.** `create_object FORAGE`: The mill stands near the town. The ring was 11 to 12 tiles and is now 8 to 9.

This goes out:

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

and this comes in:

```rms
create_object FORAGE
{
number_of_objects 6
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 8
max_distance_to_players 9
min_distance_group_placement 5
}
```

Try it. If one of these goes too far, tell me which.

---

### 262

> **They ask:** It feels cramped.
>
> > *[Map of 12,670 characters, whole in the lesson itself.]*

**Vitruvius:** I take it so: the towns need more open ground. Two changes:

**1.** `create_elevation 7`: Fewer slopes to build around. `number_of_clumps` was 14 and is now 7. `number_of_tiles` stays and is divided among them, so each hill is broader now.

This goes out:

```rms
create_elevation        7
{
  base_terrain                MED_WATER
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
  base_terrain                MED_WATER
  number_of_clumps     7
  number_of_tiles     1200
  set_scale_by_groups
  set_scale_by_size
}
```

**2.** `create_player_lands`: Each town gets more ground of its own. `land_percent` was 15 and is now 20. That is for all players together: with eight, each has an eighth of it.

This goes out:

```rms
create_player_lands
{
terrain_type                     GRASS
land_percent                     15
base_size                        12
other_zone_avoidance_distance    16
}
```

and this comes in:

```rms
create_player_lands
{
terrain_type                     GRASS
land_percent                     20
base_size                        12
other_zone_avoidance_distance    16
}
```

Try it. If one of these goes too far, tell me which.

---

### 263

> **They ask:** My friends don't like this map.
>
> > *[Map of 16,350 characters, whole in the lesson itself.]*

**Vitruvius:** I can read the map, but not the faces at your table. So one question: what do they miss most, **a wilder land**, **food and gold** or **reasons to fight**?

> **They ask:** It looks dull, like an empty field.

**Vitruvius:** Then I know where to cut. Two changes:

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

I chose the numbers; they are easily changed. If you meant something else, one word is enough.

---

### 264

> **They ask:** Can I use this for a small tournament, or is somebody at a disadvantage?
>
> > *[Map of 18,936 characters, whole in the lesson itself.]*

**Vitruvius:** Not wholly fair. I can name the cause:

**1.** `create_object DEER`: `group_variance 1` throws the dice for each player apart, so one gets more deer than another. I took it out.

This goes out:

```rms
create_object DEER
{
   number_of_objects 4
   group_variance 1
   set_loose_grouping
   set_gaia_object_only
   set_place_for_every_player
   min_distance_to_players    19
}
```

and this comes in:

```rms
create_object DEER
{
   number_of_objects 4
   set_loose_grouping
   set_gaia_object_only
   set_place_for_every_player
   min_distance_to_players    19
}
```

**2.** `create_elevation 7`: without `enable_balanced_elevation` the hills gather in the south, and whoever lives there has them at his door.

This goes out:

```rms
create_elevation              7
{
  base_terrain                GRASS3
  number_of_clumps     14
  number_of_tiles     2000
  set_scale_by_groups
  set_scale_by_size
}
```

and this comes in:

```rms
create_elevation              7
{
  base_terrain                GRASS3
  number_of_clumps     14
  number_of_tiles     2000
  set_scale_by_groups
  set_scale_by_size
  enable_balanced_elevation
}
```

Smaller faults against fairness are in `create_object SHEEP`. Say the word, and I go on.

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

---

### 265

> **They ask:** Nobody ever fights on this map. We all just sit at home.
>
> > *[Map of 10,131 characters, whole in the lesson itself.]*

**Vitruvius:** I take it so: the players have too little reason to leave their walls. Two changes:

**1.** `create_object GOLD`: Who has less gold at home must go and fetch it outside. `number_of_objects` was 3 and is now 2. `set_place_for_every_player` gives it to all alike, so the game stays fair.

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

**2.** `create_object RELIC`: More of it in the field, and it belongs to whoever holds it. `set_scaling_to_player_number` multiplies `number_of_objects`: twice for two players, eight times for eight. So your number now counts for **one** player; make it smaller if that is too much.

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

Try it. If one of these goes too far, tell me which.

---

### 266

> **They ask:** We run out of everything too soon.
>
> > *[Map of 16,127 characters, whole in the lesson itself.]*

**Vitruvius:** I take it so: there is too little to live on. Two changes:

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

**2.** `create_object SALMON`: The water feeds whoever builds ships. `number_of_objects` was 20 and is now 30. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.

This goes out:

```rms
create_object SALMON
{
  number_of_objects 20
  set_scaling_to_map_size
  temp_min_distance_group_placement 7
}
```

and this comes in:

```rms
create_object SALMON
{
  number_of_objects 30
  set_scaling_to_map_size
  temp_min_distance_group_placement 7
}
```

I chose small steps on purpose. If it is not enough, say "more".

---

### 267

> **They ask:** My brother refuses to play this map again because he "always gets the bad spot".
>
> > *[Map of 17,455 characters, whole in the lesson itself.]*

**Vitruvius:** Some of it is left to luck that should not be.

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

**2.** `create_object GOLD`: it may lie anywhere from 25 to 35 tiles away, so one player may have to go 10 tiles farther than another. I drew the ring tighter, 25 to 29; the ring is made round here too.

This goes out:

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
  min_distance_to_players    25
  max_distance_to_players    29
  set_circular_placement
}
```

**3.** `create_object STONE`: it may lie anywhere from 16 to 26 tiles away, so one player may have to go 10 tiles farther than another. I drew the ring tighter, 16 to 20; the ring is made round here too.

This goes out:

```rms
create_object STONE
{
  number_of_objects          4
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    16
  max_distance_to_players    26
}
```

and this comes in:

```rms
create_object STONE
{
  number_of_objects          4
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    16
  max_distance_to_players    20
  set_circular_placement
}
```

Smaller faults against fairness are in `create_object FORAGE`. Say the word, and I go on.

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

---

### 268

> **They ask:** My friends don't like this map.
>
> > *[Map of 17,505 characters, whole in the lesson itself.]*

**Vitruvius:** I could change twenty things, and nineteen would be wrong. So one question: what do they miss most, **room to build**, **food and gold** or **a wilder land**?

> **They ask:** not enough gold and food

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

**2.** `create_object DEER`: More meat within reach. `number_of_objects` was 5 and is now 7. `set_place_for_every_player` gives it to all alike, so the game stays fair.

This goes out:

```rms
create_object DEER
{
number_of_objects 5
number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 22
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
  min_distance_to_players 10
  max_distance_to_players 22
}
```

I chose the numbers; they are easily changed. If you meant something else, one word is enough.

---

### 269

> **They ask:** How many relics do I need?

**Vitruvius:** Five. That is what most of the maps in my library have, and an odd number leaves no tie between two sides. Keep them apart, and away from the towns:

```rms
create_object RELIC {
  number_of_objects 5
  set_gaia_object_only
  min_distance_to_players 25
  temp_min_distance_group_placement 20
}
```

---

### 270

> **They ask:** We run out of everything too soon.
>
> > *[Map of 15,488 characters, whole in the lesson itself.]*

**Vitruvius:** I take it so: there is too little to live on. Two changes:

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

**2.** `create_object DEER`: More meat within reach. `number_of_objects` was 4 and is now 7. `set_place_for_every_player` gives it to all alike, so the game stays fair.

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

I chose the numbers; they are easily changed. If you meant something else, one word is enough.

---

### 271

> **They ask:** My little brother wants to play with us. Make this gentler for him.
>
> > *[Map of 18,936 characters, whole in the lesson itself.]*

**Vitruvius:** I take it so: more time before trouble comes, and no lack at home. Two changes:

**1.** `create_object FORAGE`: Food without danger. `number_of_objects` was 6 and is now 8. `set_place_for_every_player` gives it to all alike, so the game stays fair.

This goes out:

```rms
create_object FORAGE
{
  number_of_objects          6
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    8
  max_distance_to_players    10
  min_distance_group_placement  6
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
  min_distance_to_players    8
  max_distance_to_players    10
  min_distance_group_placement  6
}
```

**2.** `create_object GOLD`: More at home, less need to go out early. `number_of_objects` was 5 and is now 6. `set_place_for_every_player` gives it to all alike, so the game stays fair.

This goes out:

```rms
create_object GOLD
{
  number_of_objects          5
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    8
  max_distance_to_players    11
  min_distance_group_placement  7
  max_distance_to_other_zones  7
}
```

and this comes in:

```rms
create_object GOLD
{
  number_of_objects          6
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    8
  max_distance_to_players    11
  min_distance_group_placement  7
  max_distance_to_other_zones  7
}
```

The numbers are my choice. Play it twice and tell me which one to turn back.

---

### 272

> **They ask:** My villagers walk more than they work.
>
> > *[Map of 15,257 characters, whole in the lesson itself.]*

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

**2.** `create_object DEER`: The hunters are back sooner. The ring was 14 to 30 tiles and is now 10 to 26.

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

I chose small steps on purpose. If it is not enough, say "more".

---

### 273

> **They ask:** not enough stuff
>
> > *[Map of 15,947 characters, whole in the lesson itself.]*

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
}
```

Try it. If one of these goes too far, tell me which.

---

### 274

> **They ask:** The start is such a slog. Speed it up.
>
> > *[Map of 14,656 characters, whole in the lesson itself.]*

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

Try it. If one of these goes too far, tell me which.

---

### 275

> **They ask:** Is this map fair? Be honest.
>
> > *[Map of 10,448 characters, whole in the lesson itself.]*

**Vitruvius:** Not wholly fair. I can name the cause:

`create_object DEER`: `group_variance 1` throws the dice for each player apart, so one gets more deer than another. I took it out.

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
  min_distance_group_placement  2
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
  min_distance_group_placement  2
}
```

Smaller faults against fairness are in `create_elevation 2`. Say the word, and I go on.

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

---

### 276

> **They ask:** It feels cramped.
>
> > *[Map of 15,623 characters, whole in the lesson itself.]*

**Vitruvius:** I take it so: the towns need more open ground. Two changes:

**1.** `create_terrain FOREST`: Nothing grows where the houses should stand. `set_avoid_player_start_areas 15` keeps this wood about 15 tiles from the middle of each player's land. The number behind it works only in the Definitive Edition.

This goes out:

```rms
create_terrain FOREST
{
base_terrain GRASS3
land_percent 12
number_of_clumps 35
distance_to_other_terrain_types 2
}
```

and this comes in:

```rms
create_terrain FOREST
{
base_terrain GRASS3
land_percent 12
number_of_clumps 35
distance_to_other_terrain_types 2
set_avoid_player_start_areas 15
}
```

**2.** `create_player_lands`: Each town gets more ground of its own. `land_percent` was 10 and is now 13. That is for all players together: with eight, each has an eighth of it.

This goes out:

```rms
  create_player_lands
{
  terrain_type GRASS2
  land_percent 10
  top_border 8
  bottom_border 8
  left_border 8
  right_border 8
  base_size 12
}
```

and this comes in:

```rms
  create_player_lands
{
  terrain_type GRASS2
  land_percent 13
  top_border 8
  bottom_border 8
  left_border 8
  right_border 8
  base_size 12
}
```

The numbers are my choice. Play it twice and tell me which one to turn back.

---

### 277

> **They ask:** one of us always gets a worse start on this map. why
>
> > *[Map of 17,150 characters, whole in the lesson itself.]*

**Vitruvius:** Not wholly fair. I can name the cause:

**1.** `create_object BOAR`: the distance is measured as a square, so at 22 tiles a place on the diagonal can be 31 tiles away. `set_circular_placement` makes the ring round.

This goes out:

```rms
create_object BOAR
{
set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 22
}
```

and this comes in:

```rms
create_object BOAR
{
set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 22
  set_circular_placement
}
```

**2.** `create_object DEER`: the ring is made round here too.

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
  max_distance_to_players 25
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
  max_distance_to_players 25
  set_circular_placement
}
```

Smaller faults against fairness are in `create_object GOLD`, `create_object STONE` and `create_object FORAGE`. Say the word, and I go on.

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

---

### 278

> **They ask:** After half an hour there's nothing left on this map.
>
> > *[Map of 19,820 characters, whole in the lesson itself.]*

**Vitruvius:** I take it so: there is too little to live on. Two changes:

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

Try it. If one of these goes too far, tell me which.

---

### 279

> **They ask:** Make this map more exciting.
>
> > *[Map of 14,732 characters, whole in the lesson itself.]*

**Vitruvius:** I take it so: the players have too little reason to leave their walls. Two changes:

**1.** `create_object GOLD`: Who has less gold at home must go and fetch it outside. `number_of_objects` was 10 and is now 9. `set_place_for_every_player` gives it to all alike, so the game stays fair.

This goes out:

```rms
create_object GOLD
{
  number_of_objects 10
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 7
  set_circular_placement
  min_distance_group_placement 4
}
```

and this comes in:

```rms
create_object GOLD
{
  number_of_objects 9
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 7
  set_circular_placement
  min_distance_group_placement 4
}
```

**2.** `create_object STONE`: Less stone at home means fewer castles to hide in. `number_of_objects` was 10 and is now 9. `set_place_for_every_player` gives it to all alike, so the game stays fair.

This goes out:

```rms
create_object STONE
{
  number_of_objects 10
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 7
  set_circular_placement
  min_distance_group_placement 4
}
```

and this comes in:

```rms
create_object STONE
{
  number_of_objects 9
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 7
  set_circular_placement
  min_distance_group_placement 4
}
```

I chose the numbers; they are easily changed. If you meant something else, one word is enough.

---

### 280

> **They ask:** I lost again and I blame the map. Am I right?
>
> > *[Map of 14,719 characters, whole in the lesson itself.]*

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

**3.** `create_elevation 7`: without `enable_balanced_elevation` the hills gather in the south, and whoever lives there has them at his door.

This goes out:

```rms
create_elevation 7
{
  base_terrain ICE
  number_of_tiles 9999
}
```

and this comes in:

```rms
create_elevation 7
{
  base_terrain ICE
  number_of_tiles 9999
  enable_balanced_elevation
}
```

Smaller faults against fairness are in `create_object DEER`, `create_object STONE` and `create_object FORAGE`. Say the word, and I go on.

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

---

### 281

> **They ask:** make it fairer pls
>
> > *[Map of 15,279 characters, whole in the lesson itself.]*

**Vitruvius:** It is not quite fair, and that can be shown.

**1.** `create_object DEER`: `group_variance 1` throws the dice for each player apart, so one gets more deer than another. I took it out; the distance is measured as a square, so at 30 tiles a place on the diagonal can be 42 tiles away. `set_circular_placement` makes the ring round.

This goes out:

```rms
create_object DEER
{
  number_of_objects          8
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
  number_of_objects          8
  group_placement_radius     3
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    14
  max_distance_to_players    30
  set_circular_placement
}
```

**2.** `create_object GOLD`: it may lie anywhere from 25 to 35 tiles away, so one player may have to go 10 tiles farther than another. I drew the ring tighter, 25 to 29; the ring is made round here too.

This goes out:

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
  min_distance_to_players    25
  max_distance_to_players    29
  min_distance_group_placement  7
  max_distance_to_other_zones  7
  set_circular_placement
}
```

Smaller faults against fairness are in `create_elevation 4`, `create_elevation 7`, `create_object FORAGE` and `create_object STONE`. Say the word, and I go on.

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

---

### 282

> **They ask:** make it fairer pls
>
> > *[Map of 7,641 characters, whole in the lesson itself.]*

**Vitruvius:** Not wholly fair. I can name the cause:

**1.** `create_elevation 5`: without `enable_balanced_elevation` the hills gather in the south, and whoever lives there has them at his door.

This goes out:

```rms
create_elevation        5
  {
    base_terrain                DIRT3
    number_of_clumps     20
    number_of_tiles     8000
    set_scale_by_groups
    set_scale_by_size
  }
```

and this comes in:

```rms
create_elevation        5
  {
    base_terrain                DIRT3
    number_of_clumps     20
    number_of_tiles     8000
    set_scale_by_groups
    set_scale_by_size
    enable_balanced_elevation
  }
```

**2.** `create_elevation 7`: the hills are balanced here too.

This goes out:

```rms
create_elevation        7
  {
    base_terrain                DIRT3
    number_of_clumps     6
    number_of_tiles     3000
    set_scale_by_groups
    set_scale_by_size
  }
```

and this comes in:

```rms
create_elevation        7
  {
    base_terrain                DIRT3
    number_of_clumps     6
    number_of_tiles     3000
    set_scale_by_groups
    set_scale_by_size
    enable_balanced_elevation
  }
```

**3.** `create_object SHEEP`: the distance is measured as a square, so at 12 tiles a place on the diagonal can be 17 tiles away. `set_circular_placement` makes the ring round.

This goes out:

```rms
create_object SHEEP
{
   number_of_objects 4
number_of_groups 1
   set_loose_grouping
   set_gaia_object_only
   set_place_for_every_player
   min_distance_to_players 9
   max_distance_to_players 12
}
```

and this comes in:

```rms
create_object SHEEP
{
   number_of_objects 4
number_of_groups 1
   set_loose_grouping
   set_gaia_object_only
   set_place_for_every_player
   min_distance_to_players 9
   max_distance_to_players 12
   set_circular_placement
}
```

Smaller faults against fairness are in `create_object DEER` and `create_object BOAR`. Say the word, and I go on.

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

> **They ask:** Agreed. The complete map, then.

**Vitruvius:** > *[Map of 7,727 characters, whole in the lesson itself.]*

Changed: `create_elevation 5`, `create_elevation 7` and `create_object SHEEP`. Make it ten times and write down how far each player has to his gold. That list will silence your friends, or prove them right.

---

### 283

> **They ask:** I lost again and I blame the map. Am I right?
>
> > *[Map of 15,322 characters, whole in the lesson itself.]*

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

Smaller faults against fairness are in `create_object DEER`, `create_object STONE` and `create_object FORAGE`. Say the word, and I go on.

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

---

### 284

> **They ask:** I lost again and I blame the map. Am I right?
>
> > *[Map of 12,676 characters, whole in the lesson itself.]*

**Vitruvius:** It is not quite fair, and that can be shown.

`create_object FORAGE`: it may lie anywhere from 8 to 18 tiles away, so one player may have to go 10 tiles farther than another. I drew the ring tighter, 8 to 12; the distance is measured as a square, so at 12 tiles a place on the diagonal can be 17 tiles away. `set_circular_placement` makes the ring round.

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
  min_distance_to_players 8
  max_distance_to_players 18
  min_distance_group_placement 4
}
```

and this comes in:

```rms
create_object FORAGE
{
  number_of_objects 6
  number_of_groups 1
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 8
  max_distance_to_players 12
  min_distance_group_placement 4
  set_circular_placement
}
```

Smaller faults against fairness are in `create_elevation 2`, `create_elevation 3`, `create_object SHEEP`, `create_object DEER` and `create_object GOLD` and others. Say the word, and I go on.

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

---

### 285

> **They ask:** It's not fun. Help.
>
> > *[Map of 13,645 characters, whole in the lesson itself.]*

**Vitruvius:** I could change twenty things, and nineteen would be wrong. So one question: what do they miss most, **a quicker start**, **reasons to fight** or **a wilder land**?

One thing I can mend without asking. The hills lean to the south, and `enable_balanced_elevation` cures most of that:

This goes out:

```rms
create_elevation 5 {
  base_terrain GRASS
  number_of_tiles 500
  number_of_clumps 15
  set_scale_by_size
  set_scale_by_groups
}
```

and this comes in:

```rms
create_elevation 5 {
  base_terrain GRASS
  number_of_tiles 500
  number_of_clumps 15
  set_scale_by_size
  set_scale_by_groups
  enable_balanced_elevation
}
```

> **They ask:** The beginning. It drags on and on.

**Vitruvius:** Then I know where to cut. Two changes:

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

**2.** `create_object DEER`: The hunters are back sooner. The ring was 14 to 30 tiles and is now 10 to 26.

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

Try it. If one of these goes too far, tell me which.

---

### 286

> **They ask:** too stressful for my dad, can you soften it
>
> > *[Map of 6,660 characters, whole in the lesson itself.]*

**Vitruvius:** I take it so: more time before trouble comes, and no lack at home. Two changes:

**1.** `create_object STONE`: Enough for a castle and some towers. `number_of_objects` was 2 and is now 3. `set_place_for_every_player` gives it to all alike, so the game stays fair.

This goes out:

```rms
create_object STONE
{
  number_of_groups 1
  number_of_objects 2
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
  min_distance_group_placement 1
max_distance_to_other_zones 1
}
```

and this comes in:

```rms
create_object STONE
{
  number_of_groups 1
  number_of_objects 3
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
  min_distance_group_placement 1
max_distance_to_other_zones 1
}
```

**2.** `create_object GOLD`: More at home, less need to go out early. `number_of_objects` was 2 and is now 5. `set_place_for_every_player` gives it to all alike, so the game stays fair.

This goes out:

```rms
create_object GOLD
{
  number_of_groups 1
  number_of_objects 2
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
  min_distance_group_placement 1
max_distance_to_other_zones 1
}
```

and this comes in:

```rms
create_object GOLD
{
  number_of_groups 1
  number_of_objects 5
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
  min_distance_group_placement 1
max_distance_to_other_zones 1
}
```

Try it. If one of these goes too far, tell me which.

---

### 287

> **They ask:** Improve my map please.
>
> > *[Map of 14,732 characters, whole in the lesson itself.]*

**Vitruvius:** The script runs soundly; what your players felt, it cannot tell me. So one question: what do they miss most, **food and gold**, **reasons to fight** or **a gentler start**?

One thing I can mend without asking. The hills lean to the south, and `enable_balanced_elevation` cures most of that:

This goes out:

```rms
create_elevation  7
{
  base_terrain ICE
  number_of_tiles 30000
  number_of_clumps 300
  set_scale_by_size
}
```

and this comes in:

```rms
create_elevation  7
{
  base_terrain ICE
  number_of_tiles 30000
  number_of_clumps 300
  set_scale_by_size
  enable_balanced_elevation
}
```

> **They ask:** Nobody attacks, they only build.

**Vitruvius:** Then I know where to cut. Two changes:

**1.** `create_object GOLD`: Who has less gold at home must go and fetch it outside. `number_of_objects` was 10 and is now 9. `set_place_for_every_player` gives it to all alike, so the game stays fair.

This goes out:

```rms
create_object GOLD
{
  number_of_objects 10
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 7
  set_circular_placement
  min_distance_group_placement 4
}
```

and this comes in:

```rms
create_object GOLD
{
  number_of_objects 9
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 7
  set_circular_placement
  min_distance_group_placement 4
}
```

**2.** `create_object STONE`: Less stone at home means fewer castles to hide in. `number_of_objects` was 10 and is now 9. `set_place_for_every_player` gives it to all alike, so the game stays fair.

This goes out:

```rms
create_object STONE
{
  number_of_objects 10
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 7
  set_circular_placement
  min_distance_group_placement 4
}
```

and this comes in:

```rms
create_object STONE
{
  number_of_objects 9
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 7
  set_circular_placement
  min_distance_group_placement 4
}
```

The numbers are my choice. Play it twice and tell me which one to turn back.

---

[Back to the list](README.md)
