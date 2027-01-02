# Wishes that do not say what they want: decide, or ask one question, page 2 of 9

### 35

> **They ask:** I can hardly build anything here.
>
> > *[Map of 15,322 characters, whole in the lesson itself.]*

**Vitruvius:** I take it so: the towns need more open ground. Two changes:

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

I chose the numbers; they are easily changed. If you meant something else, one word is enough.

---

### 36

> **They ask:** I lost again and I blame the map. Am I right?
>
> > *[Map of 15,551 characters, whole in the lesson itself.]*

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

Smaller faults against fairness are in `create_elevation 2`, `create_elevation 3`, `create_object DEER`, `create_object STONE` and `create_object FORAGE`. Say the word, and I go on.

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

---

### 37

> **They ask:** We just want a quiet evening. Calm it down a little.
>
> > *[Map of 5,827 characters, whole in the lesson itself.]*

**Vitruvius:** I take it so: more time before trouble comes, and no lack at home. Two changes:

**1.** `create_object FORAGE`: Food without danger. `number_of_objects` was 6 and is now 9. `set_place_for_every_player` gives it to all alike, so the game stays fair.

This goes out:

```rms
create_object FORAGE
{
number_of_objects 6
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 10
max_distance_to_players 14
min_distance_group_placement 4
max_distance_to_other_zones 3
}
```

and this comes in:

```rms
create_object FORAGE
{
number_of_objects 9
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 10
max_distance_to_players 14
min_distance_group_placement 4
max_distance_to_other_zones 3
}
```

**2.** `create_object GOLD`: More at home, less need to go out early. `number_of_objects` was 7 and is now 10. `set_place_for_every_player` gives it to all alike, so the game stays fair.

This goes out:

```rms
create_object GOLD
{
number_of_objects 7
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 11
max_distance_to_players 15
min_distance_group_placement 4
max_distance_to_other_zones 3
}
```

and this comes in:

```rms
create_object GOLD
{
number_of_objects 10
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 11
max_distance_to_players 15
min_distance_group_placement 4
max_distance_to_other_zones 3
}
```

Try it. If one of these goes too far, tell me which.

---

### 38

> **They ask:** We run out of everything too soon.
>
> > *[Map of 11,362 characters, whole in the lesson itself.]*

**Vitruvius:** I take it so: there is too little to live on. Three changes:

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

**3.** `create_object SHORE_FISH`: The water feeds whoever builds ships. `number_of_objects` was 25 and is now 37. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.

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

Try it. If one of these goes too far, tell me which.

---

### 39

> **They ask:** The start is such a slog. Speed it up.
>
> > *[Map of 7,703 characters, whole in the lesson itself.]*

**Vitruvius:** I take it so: what one needs early lies too far away, or is too little. Two changes:

**1.** `create_object FORAGE`: More food at the start. `number_of_objects` was 6 and is now 7. `set_place_for_every_player` gives it to all alike, so the game stays fair.

This goes out:

```rms
create_object FORAGE
{
  number_of_objects 6
  set_tight_grouping
  group_placement_radius 4
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 10
  max_distance_to_players 12
}
```

and this comes in:

```rms
create_object FORAGE
{
  number_of_objects 7
  set_tight_grouping
  group_placement_radius 4
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 10
  max_distance_to_players 12
}
```

**2.** `create_object DEER`: The hunters are back sooner. The ring was 14 to 30 tiles and is now 11 to 27. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

This goes out:

```rms
create_object DEER
{
  number_of_objects 4
  set_tight_grouping
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 14
  max_distance_to_players 30
}
```

and this comes in:

```rms
create_object DEER
{
  number_of_objects 4
  set_tight_grouping
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 11
  max_distance_to_players 27
}
```

Try it. If one of these goes too far, tell me which.

---

### 40

> **They ask:** We played this yesterday and nobody wants a second round.
>
> > *[Map of 12,047 characters, whole in the lesson itself.]*

**Vitruvius:** I can read the map, but not the faces at your table. So one question: what do they miss most, **reasons to fight**, **food and gold** or **a gentler start**?

One thing I can mend without asking. The hills lean to the south, and `enable_balanced_elevation` cures most of that:

This goes out:

```rms
create_elevation        5
  {
    base_terrain                GRASS
    number_of_clumps     14
    number_of_tiles     2000
    set_scale_by_groups
    set_scale_by_size
  }
```

and this comes in:

```rms
create_elevation        5
  {
    base_terrain                GRASS
    number_of_clumps     14
    number_of_tiles     2000
    set_scale_by_groups
    set_scale_by_size
    enable_balanced_elevation
  }
```

> **They ask:** The fighting. There is none.

**Vitruvius:** Then I know where to cut. Two changes:

**1.** `create_object GOLD`: Who has less gold at home must go and fetch it outside. `number_of_objects` was 7 and is now 5. `set_place_for_every_player` gives it to all alike, so the game stays fair.

This goes out:

```rms
create_object GOLD
{
  number_of_objects          7
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    12
  max_distance_to_players    16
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
  min_distance_to_players    12
  max_distance_to_players    16
  min_distance_group_placement  7
  max_distance_to_other_zones  7
}
```

**2.** `create_object RELIC`: Every relic is a reason to march. `number_of_objects` was 5 and is now 7.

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

Try it. If one of these goes too far, tell me which.

---

### 41

> **They ask:** It's not fun. Help.
>
> > *[Map of 5,827 characters, whole in the lesson itself.]*

**Vitruvius:** The script runs soundly; what your players felt, it cannot tell me. So one question: what do they miss most, **food and gold**, **reasons to fight** or **a gentler start**?

One thing I can mend without asking. The hills lean to the south, and `enable_balanced_elevation` cures most of that:

This goes out:

```rms
create_elevation 5
{
base_terrain GRASS
number_of_clumps 3
number_of_tiles 300
set_scale_by_groups
set_scale_by_size
}
```

and this comes in:

```rms
create_elevation 5
{
base_terrain GRASS
number_of_clumps 3
number_of_tiles 300
set_scale_by_groups
set_scale_by_size
enable_balanced_elevation
}
```

> **They ask:** It is too hard at the start, two of us are new.

**Vitruvius:** Then I know where to cut. Two changes:

**1.** `create_object WOLF`: Fewer of them, fewer lost villagers. `number_of_groups` was 2 and is now 1. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.

This goes out:

```rms
create_object WOLF
{
terrain_to_place_on GRASS
number_of_groups 2
number_of_objects 1
set_loose_grouping
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 10
}
```

and this comes in:

```rms
create_object WOLF
{
terrain_to_place_on GRASS
number_of_groups 1
number_of_objects 1
set_loose_grouping
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 10
}
```

**2.** `create_object GOLD`: More at home, less need to go out early. `number_of_objects` was 7 and is now 10. `set_place_for_every_player` gives it to all alike, so the game stays fair.

This goes out:

```rms
create_object GOLD
{
number_of_objects 7
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 11
max_distance_to_players 15
min_distance_group_placement 4
max_distance_to_other_zones 3
}
```

and this comes in:

```rms
create_object GOLD
{
number_of_objects 10
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 11
max_distance_to_players 15
min_distance_group_placement 4
max_distance_to_other_zones 3
}
```

The numbers are my choice. Play it twice and tell me which one to turn back.

---

### 42

> **They ask:** Is this map fair? Be honest.
>
> > *[Map of 14,531 characters, whole in the lesson itself.]*

**Vitruvius:** The map leaves too much to luck in some places.

**1.** `create_object DEER`: the distance is measured as a square, so at 30 tiles a place on the diagonal can be 42 tiles away. `set_circular_placement` makes the ring round.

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

**2.** `create_object FORAGE`: the ring is made round here too.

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
  min_distance_to_players    10
  max_distance_to_players    12
  min_distance_group_placement  6
  set_circular_placement
}
```

Smaller faults against fairness are in `create_object GOLD` and `create_object STONE`. Say the word, and I go on.

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

---

### 43

> **They ask:** Can I use this for a small tournament, or is somebody at a disadvantage?
>
> > *[Map of 5,188 characters, whole in the lesson itself.]*

**Vitruvius:** It is not quite fair, and that can be shown.

`create_object STONE`: the distance is measured as a square, so at 12 tiles a place on the diagonal can be 17 tiles away. `set_circular_placement` makes the ring round.

This goes out:

```rms
create_object STONE
{
  number_of_objects          4
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    6
  max_distance_to_players    12
  temp_min_distance_group_placement  5
}
```

and this comes in:

```rms
create_object STONE
{
  number_of_objects          4
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    6
  max_distance_to_players    12
  temp_min_distance_group_placement  5
  set_circular_placement
}
```

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

---

### 44

> **They ask:** Can I use this for a small tournament, or is somebody at a disadvantage?
>
> > *[Map of 9,009 characters, whole in the lesson itself.]*

**Vitruvius:** Some of it is left to luck that should not be.

**1.** `create_object GOLD`: it may lie anywhere from 13 to 27 tiles away, so one player may have to go 14 tiles farther than another. I drew the ring tighter, 13 to 17; the distance is measured as a square, so at 17 tiles a place on the diagonal can be 24 tiles away. `set_circular_placement` makes the ring round.

This goes out:

```rms
create_object GOLD /* secondary */
{
    number_of_objects          1
  number_of_groups      5
    group_placement_radius     1
    set_tight_grouping
    set_gaia_object_only
    set_place_for_every_player
    min_distance_to_players    13
    max_distance_to_players    27
    min_distance_group_placement  5
  terrain_to_place_on DIRT3
}
```

and this comes in:

```rms
create_object GOLD /* secondary */
{
    number_of_objects          1
  number_of_groups      5
    group_placement_radius     1
    set_tight_grouping
    set_gaia_object_only
    set_place_for_every_player
    min_distance_to_players    13
    max_distance_to_players    17
    min_distance_group_placement  5
  terrain_to_place_on DIRT3
  set_circular_placement
}
```

**2.** `create_object SHEEP`: the ring is made round here too.

This goes out:

```rms
create_object SHEEP /* secondary */
{
     number_of_objects 1
  number_of_groups 5
     set_loose_grouping
     set_gaia_object_only
     set_place_for_every_player
     min_distance_to_players    12
     max_distance_to_players    18
}
```

and this comes in:

```rms
create_object SHEEP /* secondary */
{
     number_of_objects 1
  number_of_groups 5
     set_loose_grouping
     set_gaia_object_only
     set_place_for_every_player
     min_distance_to_players    12
     max_distance_to_players    18
     set_circular_placement
}
```

**3.** `create_object BOAR`: the ring is made round here too.

This goes out:

```rms
create_object BOAR
{
  number_of_objects          1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    7
  max_distance_to_players    13
}
```

and this comes in:

```rms
create_object BOAR
{
  number_of_objects          1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    7
  max_distance_to_players    13
  set_circular_placement
}
```

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

> **They ask:** Do that and give me the whole map.

**Vitruvius:** > *[Map of 9,087 characters, whole in the lesson itself.]*

Changed: `create_object GOLD`, `create_object SHEEP` and `create_object BOAR`. Make it ten times and write down how far each player has to his gold. That list will silence your friends, or prove them right.

---

### 45

> **They ask:** My friends say this map is unfair. Is it?
>
> > *[Map of 17,782 characters, whole in the lesson itself.]*

**Vitruvius:** The map leaves too much to luck in some places.

`create_object FORAGE`: the distance is measured as a square, so at 12 tiles a place on the diagonal can be 17 tiles away. `set_circular_placement` makes the ring round.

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
  min_distance_to_players    10
  max_distance_to_players    12
  min_distance_group_placement  6
  set_circular_placement
}
```

Smaller faults against fairness are in `create_object SHEEP`, `create_object DEER`, `create_object BOAR`, `create_object GOLD` and `create_object STONE`. Say the word, and I go on.

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

---

### 46

> **They ask:** This needs more action!
>
> > *[Map of 13,199 characters, whole in the lesson itself.]*

**Vitruvius:** I take it so: the players have too little reason to leave their walls. Two changes:

**1.** `create_object GOLD`: Who has less gold at home must go and fetch it outside. `number_of_objects` was 5 and is now 3. `set_place_for_every_player` gives it to all alike, so the game stays fair.

This goes out:

```rms
create_object GOLD
{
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

and this comes in:

```rms
create_object GOLD
{
  number_of_objects 3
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

I chose small steps on purpose. If it is not enough, say "more".

---

### 47

> **They ask:** You see the enemy coming from everywhere. Too open!
>
> > *[Map of 12,440 characters, whole in the lesson itself.]*

**Vitruvius:** I take it so: the land is too bare and too open. Two changes:

**1.** `create_terrain PALM_DESERT`: More wood hides an army and narrows the ways. `land_percent` was 12 and is now 14. It is a share of the whole map, divided among the clumps, and only ground of `DIRT` can become wood.

This goes out:

```rms
create_terrain PALM_DESERT
{
  base_terrain DIRT
  land_percent 12
  number_of_clumps 32
  set_scale_by_groups
  set_avoid_player_start_areas
  spacing_to_other_terrain_types 3
}
```

and this comes in:

```rms
create_terrain PALM_DESERT
{
  base_terrain DIRT
  land_percent 14
  number_of_clumps 32
  set_scale_by_groups
  set_avoid_player_start_areas
  spacing_to_other_terrain_types 3
}
```

**2.** `create_elevation 2`: Higher ground is worth holding. The number behind `create_elevation` is the greatest height. It was 2 and is now 5. Hills on little ground cannot rise so high, so a few stay lower.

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
create_elevation 5
{
  base_terrain DIRT
  number_of_tiles 1250
  number_of_clumps 24
  set_scale_by_groups
}
```

Try it. If one of these goes too far, tell me which.

---

### 48

> **They ask:** Is this map fair? Be honest.
>
> > *[Map of 14,172 characters, whole in the lesson itself.]*

**Vitruvius:** Some of it is left to luck that should not be.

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

**2.** `create_object GOLD`: it may lie anywhere from 18 to 26 tiles away, so one player may have to go 8 tiles farther than another. I drew the ring tighter, 18 to 22; the distance is measured as a square, so at 22 tiles a place on the diagonal can be 31 tiles away. `set_circular_placement` makes the ring round.

This goes out:

```rms
create_object GOLD
{
  number_of_objects        3
  group_placement_radius      3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      18
  max_distance_to_players      26
  min_distance_group_placement  7
}
```

and this comes in:

```rms
create_object GOLD
{
  number_of_objects        3
  group_placement_radius      3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      18
  max_distance_to_players      22
  min_distance_group_placement  7
  set_circular_placement
}
```

Smaller faults against fairness are in `create_object FORAGE`, `create_object BOAR`, `create_object STONE` and `create_object SHEEP`. Say the word, and I go on.

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

---

### 49

> **They ask:** I lost again and I blame the map. Am I right?
>
> > *[Map of 12,247 characters, whole in the lesson itself.]*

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

**2.** `create_object GOLD`: it may lie anywhere from 18 to 26 tiles away, so one player may have to go 8 tiles farther than another. I drew the ring tighter, 18 to 22; the distance is measured as a square, so at 22 tiles a place on the diagonal can be 31 tiles away. `set_circular_placement` makes the ring round.

This goes out:

```rms
create_object GOLD
{
  number_of_objects        4
  group_placement_radius      3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      18
  max_distance_to_players      26
  min_distance_group_placement  3
}
```

and this comes in:

```rms
create_object GOLD
{
  number_of_objects        4
  group_placement_radius      3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      18
  max_distance_to_players      22
  min_distance_group_placement  3
  set_circular_placement
}
```

Smaller faults against fairness are in `create_object FORAGE`, `create_object BOAR`, `create_object STONE` and `create_object SHEEP`. Say the word, and I go on.

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

---

### 50

> **They ask:** It feels cramped.
>
> > *[Map of 15,899 characters, whole in the lesson itself.]*

**Vitruvius:** I take it so: the towns need more open ground. Three changes:

**1.** `create_player_lands`: Each town gets more ground of its own. `land_percent` was 15 and is now 20. That is for all players together: with eight, each has an eighth of it.

This goes out:

```rms
create_player_lands
{
  terrain_type GRASS3
  land_percent 15
  base_size 9
}
```

and this comes in:

```rms
create_player_lands
{
  terrain_type GRASS3
  land_percent 20
  base_size 9
}
```

**2.** `create_terrain BAMBOO`: Nothing grows where the houses should stand. `set_avoid_player_start_areas 15` keeps this wood about 15 tiles from the middle of each player's land. The number behind it works only in the Definitive Edition.

This goes out:

```rms
create_terrain BAMBOO
{
  base_terrain GRASS
  land_percent 100
  number_of_clumps 1000
}
```

and this comes in:

```rms
create_terrain BAMBOO
{
  base_terrain GRASS
  land_percent 100
  number_of_clumps 1000
  set_avoid_player_start_areas 15
}
```

**3.** `create_elevation 2`: Fewer slopes to build around. `number_of_clumps` was 24 and is now 12. `number_of_tiles` stays and is divided among them, so each hill is broader now. `set_scale_by_groups` raises the number of hills on larger maps, but not the ground they share.

This goes out:

```rms
create_elevation 2
{
  base_terrain GRASS3
  number_of_tiles 1250
  number_of_clumps 24
  set_scale_by_groups
}
```

and this comes in:

```rms
create_elevation 2
{
  base_terrain GRASS3
  number_of_tiles 1250
  number_of_clumps 12
  set_scale_by_groups
}
```

I chose the numbers; they are easily changed. If you meant something else, one word is enough.

---

### 51

> **They ask:** The beginning takes forever.
>
> > *[Map of 15,483 characters, whole in the lesson itself.]*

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

Try it. If one of these goes too far, tell me which.

---

### 52

> **They ask:** make it harder

**Vitruvius:** For whom? I can make the **land** harder, with less gold and more wolves, or the **computer opponent**, if he is one of your own, with a `.per` file. The difficulty of the game's own opponent is set in the lobby, not in a map.

> **They ask:** the land

**Vitruvius:** Then these two do most. Wolves that roam in pairs:

```rms
create_object WOLF {
  number_of_objects 2
  number_of_groups 5
  set_scaling_to_map_size
  set_loose_grouping
  set_gaia_object_only
  min_distance_to_players 28
}
```

And less gold at home: in the block `create_object GOLD` that has `set_place_for_every_player`, write `number_of_objects 4`. Leave the food as it is. Hunger at the start is not hard, only slow.

---

### 53

> **They ask:** It looks so empty.
>
> > *[Map of 14,702 characters, whole in the lesson itself.]*

**Vitruvius:** I take it so: the land is too bare and too open. Two changes:

**1.** `create_elevation 1`: More places to look down from. `number_of_clumps` was 32 and is now 64. `number_of_tiles` stays and is divided among them, so each hill is smaller now. `set_scale_by_groups` raises the number of hills on larger maps, but not the ground they share.

This goes out:

```rms
create_elevation 1
{
  base_terrain GRASS
  number_of_tiles 1250
  number_of_clumps 32
  set_scale_by_groups
}
```

and this comes in:

```rms
create_elevation 1
{
  base_terrain GRASS
  number_of_tiles 1250
  number_of_clumps 64
  set_scale_by_groups
}
```

**2.** `create_terrain JUNGLE`: More wood hides an army and narrows the ways. `land_percent` was 15 and is now 17. It is a share of the whole map, divided among the clumps, and only ground of `GRASS` can become wood.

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
  land_percent 17
  number_of_clumps 24
  set_scale_by_groups
  set_avoid_player_start_areas
  spacing_to_other_terrain_types 3
}
```

I chose small steps on purpose. If it is not enough, say "more".

---

### 54

> **They ask:** what would you change here?
>
> > *[Map of 7,912 characters, whole in the lesson itself.]*

**Vitruvius:** I could change twenty things, and nineteen would be wrong. So one question: what do they miss most, **reasons to fight**, **a quicker start** or **a gentler start**?

> **They ask:** The start takes too long.

**Vitruvius:** Then I know where to cut. Two changes:

**1.** `create_object FORAGE`: The mill stands near the town. The ring was 10 to 13 tiles and is now 7 to 10. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

This goes out:

```rms
create_object FORAGE
{
number_of_objects 6
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 10
max_distance_to_players 13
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
min_distance_to_players 7
max_distance_to_players 10
min_distance_group_placement 5
}
```

**2.** `create_object DEER`: The hunters are back sooner. The ring was 18 to 23 tiles and is now 15 to 20.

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
min_distance_to_players 15
max_distance_to_players 20
}
```

The numbers are my choice. Play it twice and tell me which one to turn back.

---

### 55

> **They ask:** one of us always gets a worse start on this map. why
>
> > *[Map of 13,645 characters, whole in the lesson itself.]*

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

**3.** `create_elevation 5`: without `enable_balanced_elevation` the hills gather in the south, and whoever lives there has them at his door.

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

Smaller faults against fairness are in `create_object DEER`, `create_object STONE` and `create_object FORAGE`. Say the word, and I go on.

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

---

### 56

> **They ask:** I lost again and I blame the map. Am I right?
>
> > *[Map of 16,348 characters, whole in the lesson itself.]*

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

### 57

> **They ask:** give it more life
>
> > *[Map of 17,628 characters, whole in the lesson itself.]*

**Vitruvius:** I take it so: the land is too bare and too open. Two changes:

**1.** `create_terrain FOREST`: More wood hides an army and narrows the ways. `land_percent` was 7 and is now 9. It is a share of the whole map, divided among the clumps, and only ground of `GRASS` can become wood.

This goes out:

```rms
create_terrain FOREST
{
  base_terrain GRASS
  spacing_to_other_terrain_types 5
  land_percent 7
  number_of_clumps 9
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
  land_percent 9
  number_of_clumps 9
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

**2.** `create_object WOLF`: Something should live out there. `number_of_groups` was 2 and is now 4. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.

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

I chose small steps on purpose. If it is not enough, say "more".

---

### 58

> **They ask:** I want a map with no trees at all but with big forests to hide in.

**Vitruvius:** Both at once cannot be, so one question: may the forests stand **only in the middle**, with bare towns around them, or do you want **no wood near the towns at the start, but some everywhere else**?

> **They ask:** only in the middle

**Vitruvius:** So be it: a wood in the heart of the map, and open ground around it. The land comes first, and the trees grow only upon it:

```rms
<LAND_GENERATION>
create_land {
  terrain_type GRASS2
  land_position 50 50
  base_size 6
  number_of_tiles 1200
  border_fuzziness 20
  zone 50
}

<TERRAIN_GENERATION>
create_terrain FOREST {
  base_terrain GRASS2
  land_percent 6
  number_of_clumps 6
  spacing_to_other_terrain_types 1
}
```

Remember that everyone needs wood to build. With no tree near the towns the first house is the last, so give each player a few single trees, or a stock of wood at the start. Which would you like?

---

### 59

> **They ask:** make it fairer pls
>
> > *[Map of 15,030 characters, whole in the lesson itself.]*

**Vitruvius:** Some of it is left to luck that should not be.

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
  base_terrain DIRT3
  number_of_tiles 625
  number_of_clumps 24
  set_scale_by_groups
}
```

and this comes in:

```rms
create_elevation 2
{
  base_terrain DIRT3
  number_of_tiles 625
  number_of_clumps 24
  set_scale_by_groups
  enable_balanced_elevation
}
```

Smaller faults against fairness are in `create_elevation 1`, `create_object STONE` and `create_object FORAGE`. Say the word, and I go on.

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

---

### 60

> **They ask:** one of us always gets a worse start on this map. why
>
> > *[Map of 18,386 characters, whole in the lesson itself.]*

**Vitruvius:** The map leaves too much to luck in some places.

**1.** `create_object GOLD`: it may lie anywhere from 25 to 35 tiles away, so one player may have to go 10 tiles farther than another. I drew the ring tighter, 25 to 29.

This goes out:

```rms
create_object GOLD {
  number_of_objects 4
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 25
  max_distance_to_players 35
  set_circular_placement
  min_distance_group_placement 4
  max_distance_to_other_zones 6
  avoid_forest_zone 4
}
```

and this comes in:

```rms
create_object GOLD {
  number_of_objects 4
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 25
  max_distance_to_players 29
  set_circular_placement
  min_distance_group_placement 4
  max_distance_to_other_zones 6
  avoid_forest_zone 4
}
```

**2.** `create_object GOLD`: it may lie anywhere from 18 to 26 tiles away, so one player may have to go 8 tiles farther than another. I drew the ring tighter, 18 to 22.

This goes out:

```rms
create_object GOLD {
  number_of_objects 4
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 18
  max_distance_to_players 26
  set_circular_placement
  min_distance_group_placement 4
  max_distance_to_other_zones 6
  avoid_forest_zone 4
}
```

and this comes in:

```rms
create_object GOLD {
  number_of_objects 4
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 18
  max_distance_to_players 22
  set_circular_placement
  min_distance_group_placement 4
  max_distance_to_other_zones 6
  avoid_forest_zone 4
}
```

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

---

### 61

> **They ask:** Every time we play this, somebody complains that the others have it better. Can you look?
>
> > *[Map of 16,127 characters, whole in the lesson itself.]*

**Vitruvius:** The map leaves too much to luck in some places.

**1.** `create_object GOLD`: it may lie anywhere from 25 to 35 tiles away, so one player may have to go 10 tiles farther than another. I drew the ring tighter, 25 to 29.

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

**2.** `create_object GOLD`: it may lie anywhere from 18 to 26 tiles away, so one player may have to go 8 tiles farther than another. I drew the ring tighter, 18 to 22.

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
}
```

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

---

### 62

> **They ask:** one of us always gets a worse start on this map. why
>
> > *[Map of 19,584 characters, whole in the lesson itself.]*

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
}
```

**2.** `create_object GOLD`: it may lie anywhere from 25 to 35 tiles away, so one player may have to go 10 tiles farther than another. I drew the ring tighter, 25 to 29.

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
}
```

**3.** `create_object GOLD`: it may lie anywhere from 18 to 26 tiles away, so one player may have to go 8 tiles farther than another. I drew the ring tighter, 18 to 22.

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
}
```

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

---

### 63

> **They ask:** They call my map unfair, and I don't see why. Please help.
>
> > *[Map of 12,470 characters, whole in the lesson itself.]*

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

**3.** `create_elevation 1`: without `enable_balanced_elevation` the hills gather in the south, and whoever lives there has them at his door.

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
  number_of_clumps 24
  set_scale_by_groups
  enable_balanced_elevation
}
```

Smaller faults against fairness are in `create_object DEER`, `create_object STONE` and `create_object FORAGE`. Say the word, and I go on.

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

> **They ask:** Good, put it in. Whole file please.

**Vitruvius:** > *[Map of 12,548 characters, whole in the lesson itself.]*

Changed: `create_object GOLD` and `create_elevation 1`. Make it ten times and write down how far each player has to his gold. That list will silence your friends, or prove them right.

---

### 64

> **They ask:** The beginning takes forever.
>
> > *[Map of 15,551 characters, whole in the lesson itself.]*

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

Try it. If one of these goes too far, tell me which.

---

### 65

> **They ask:** It's not fun. Help.
>
> > *[Map of 7,160 characters, whole in the lesson itself.]*

**Vitruvius:** The script runs soundly; what your players felt, it cannot tell me. So one question: what do they miss most, **a quicker start**, **a gentler start** or **food and gold**?

> **They ask:** the gentler start, we have beginners

**Vitruvius:** Then I know where to cut. Two changes:

**1.** `create_object FORAGE`: Food without danger. `number_of_objects` was 6 and is now 8. `set_place_for_every_player` gives it to all alike, so the game stays fair.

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
number_of_objects 8
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 11
max_distance_to_players 12
min_distance_group_placement 5
}
```

**2.** `create_object WOLF`: So they meet soldiers first, not villagers. `min_distance_to_players` was 40 and is now 45. They begin that far away; they may still walk nearer.

This goes out:

```rms
create_object WOLF
{
number_of_groups 2
number_of_objects 1
set_loose_grouping
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 20
min_distance_to_players 40
min_distance_group_placement 12
}
```

and this comes in:

```rms
create_object WOLF
{
number_of_groups 2
number_of_objects 1
set_loose_grouping
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 20
min_distance_to_players 45
min_distance_group_placement 12
}
```

I chose the numbers; they are easily changed. If you meant something else, one word is enough.

---

[Next page](vague_v1_03.md)
