# Wishes that do not say what they want: decide, or ask one question, page 5 of 9

### 132

> **They ask:** Can I use this for a small tournament, or is somebody at a disadvantage?
>
> > *[Map of 12,685 characters, whole in the lesson itself.]*

**Vitruvius:** Not wholly fair. I can name the cause:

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

Smaller faults against fairness are in `create_elevation 7`, `create_object FORAGE`, `create_object STONE`, `create_object SHEEP` and `create_object BOAR`. Say the word, and I go on.

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

---

### 133

> **They ask:** not enough stuff
>
> > *[Map of 13,945 characters, whole in the lesson itself.]*

**Vitruvius:** I take it so: there is too little to live on. Three changes:

**1.** `create_object STONE`: So that it is enough on larger maps as well. `set_scaling_to_map_size` multiplies `number_of_groups`, and the number you have now counts for a map of 100 by 100 tiles. So every larger map gets more.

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
terrain_to_place_on  GRASS_SNOW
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
terrain_to_place_on  GRASS_SNOW
set_scaling_to_map_size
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

I chose small steps on purpose. If it is not enough, say "more".

---

### 134

> **They ask:** It's not fun. Help.
>
> > *[Map of 15,947 characters, whole in the lesson itself.]*

**Vitruvius:** I can read the map, but not the faces at your table. So one question: what do they miss most, **reasons to fight**, **room to build** or **a quicker start**?

> **They ask:** room!

**Vitruvius:** Then I know where to cut. Two changes:

**1.** `create_elevation 2`: Fewer slopes to build around. `number_of_clumps` was 24 and is now 12. `number_of_tiles` stays and is divided among them, so each hill is broader now. `set_scale_by_groups` raises the number of hills on larger maps, but not the ground they share.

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
  number_of_clumps 12
  set_scale_by_groups
}
```

**2.** `create_terrain WOODS`: Fewer trees, more meadow. `land_percent` was 25 and is now 15. It is a share of the whole map, divided among the clumps, and only ground of `GROUND` can become wood.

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
  land_percent 15
  number_of_clumps 250
  set_scale_by_groups
  set_avoid_player_start_areas
  spacing_to_other_terrain_types 2
}
```

I chose the numbers; they are easily changed. If you meant something else, one word is enough.

---

### 135

> **They ask:** build something cool for me and my friends

**Vitruvius:** Then I build you a quarrel. In the middle rises one high hill, *Collis*, and on it lie three of the five relics. Whoever holds the hill strikes downward at all the others.

> *[Map of 3,213 characters, whole in the lesson itself.]*

It works for two players as for eight. If you want to play in teams, write `grouped_by_team` instead of `random_placement`.

I have read it with care, but not played it. Make it a few times before you invite anyone.

---

### 136

> **They ask:** Every time we play this, somebody complains that the others have it better. Can you look?
>
> > *[Map of 10,791 characters, whole in the lesson itself.]*

**Vitruvius:** The map leaves too much to luck in some places.

**1.** `create_object GOLD`: it may lie anywhere from 17 to 27 tiles away, so one player may have to go 10 tiles farther than another. I drew the ring tighter, 17 to 21; the distance is measured as a square, so at 21 tiles a place on the diagonal can be 30 tiles away. `set_circular_placement` makes the ring round.

This goes out:

```rms
create_object GOLD
{
  number_of_objects          4
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    17
  max_distance_to_players    27
  min_distance_group_placement  4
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
  min_distance_to_players    17
  max_distance_to_players    21
  min_distance_group_placement  4
  max_distance_to_other_zones  7
  set_circular_placement
}
```

**2.** `create_object GOLD`: it may lie anywhere from 25 to 35 tiles away, so one player may have to go 10 tiles farther than another. I drew the ring tighter, 25 to 29; the ring is made round here too.

This goes out:

```rms
create_object GOLD
{
  number_of_groups    2
  number_of_objects          4
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    25
  max_distance_to_players    35
  min_distance_group_placement  4
  max_distance_to_other_zones  7
}
```

and this comes in:

```rms
create_object GOLD
{
  number_of_groups    2
  number_of_objects          4
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    25
  max_distance_to_players    29
  min_distance_group_placement  4
  max_distance_to_other_zones  7
  set_circular_placement
}
```

Smaller faults against fairness are in `create_object STONE`, `create_elevation 3`, `create_object DEER` and `create_object SHEEP`. Say the word, and I go on.

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

> **They ask:** Agreed. The complete map, then.

**Vitruvius:** > *[Map of 10,841 characters, whole in the lesson itself.]*

Changed: `create_object GOLD`. Make it ten times and write down how far each player has to his gold. That list will silence your friends, or prove them right.

---

### 137

> **They ask:** They call my map unfair, and I don't see why. Please help.
>
> > *[Map of 5,828 characters, whole in the lesson itself.]*

**Vitruvius:** Not wholly fair. I can name the cause:

`create_object SHEEP`: the distance is measured as a square, so at 19 tiles a place on the diagonal can be 27 tiles away. `set_circular_placement` makes the ring round.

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
max_distance_to_players 19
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
max_distance_to_players 19
set_circular_placement
}
```

Smaller faults against fairness are in `create_object DEER`, `create_object FORAGE`, `create_object GOLD` and `create_object STONE`. Say the word, and I go on.

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

---

### 138

> **They ask:** The beginning takes forever.
>
> > *[Map of 16,603 characters, whole in the lesson itself.]*

**Vitruvius:** I take it so: what one needs early lies too far away, or is too little. Two changes:

**1.** `create_object DEER`: The hunters are back sooner. The ring was 10 to 35 tiles and is now 7 to 32. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

This goes out:

```rms
create_object DEER
{
  number_of_objects        4
  group_variance          1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      10
  max_distance_to_players     35
  min_distance_group_placement  9
}
```

and this comes in:

```rms
create_object DEER
{
  number_of_objects        4
  group_variance          1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      7
  max_distance_to_players     32
  min_distance_group_placement  9
}
```

**2.** `create_object FORAGE`: More food at the start. `number_of_objects` was 6 and is now 7. `set_place_for_every_player` gives it to all alike, so the game stays fair.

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
  number_of_objects        7
  group_placement_radius      3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      10
  max_distance_to_players      12
  min_distance_group_placement  6
}
```

The numbers are my choice. Play it twice and tell me which one to turn back.

---

### 139

> **They ask:** This map is too cruel for beginners.
>
> > *[Map of 7,234 characters, whole in the lesson itself.]*

**Vitruvius:** I take it so: more time before trouble comes, and no lack at home. Two changes:

**1.** `create_object WOLF`: Fewer of them, fewer lost villagers. `number_of_groups` was 3 and is now 1. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.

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
number_of_groups 1
number_of_objects 1
set_loose_grouping
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 15
min_distance_to_players 40
}
```

**2.** `create_object FORAGE`: Food without danger. `number_of_objects` was 6 and is now 8. `set_place_for_every_player` gives it to all alike, so the game stays fair.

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

I chose small steps on purpose. If it is not enough, say "more".

---

### 140

> **They ask:** It's boring. Everybody builds until someone falls asleep.
>
> > *[Map of 16,634 characters, whole in the lesson itself.]*

**Vitruvius:** I take it so: the players have too little reason to leave their walls. Two changes:

**1.** `create_object GOLD`: Who has less gold at home must go and fetch it outside. `number_of_objects` was 8 and is now 6. `set_place_for_every_player` gives it to all alike, so the game stays fair.

This goes out:

```rms
create_object GOLD
{
  number_of_objects          8
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    7
  max_distance_to_other_zones  5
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
  min_distance_to_players    7
  max_distance_to_other_zones  5
}
```

**2.** `create_object STONE`: Less stone at home means fewer castles to hide in. `number_of_objects` was 6 and is now 4. `set_place_for_every_player` gives it to all alike, so the game stays fair.

This goes out:

```rms
create_object STONE
{
  number_of_objects          6
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    7
  max_distance_to_other_zones  5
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
  min_distance_to_players    7
  max_distance_to_other_zones  5
}
```

I chose the numbers; they are easily changed. If you meant something else, one word is enough.

---

### 141

> **They ask:** My little brother wants to play with us. Make this gentler for him.
>
> > *[Map of 8,984 characters, whole in the lesson itself.]*

**Vitruvius:** I take it so: more time before trouble comes, and no lack at home. Two changes:

**1.** `create_object WOLF`: So they meet soldiers first, not villagers. `min_distance_to_players` was 40 and is now 50. They begin that far away; they may still walk nearer.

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
  min_distance_to_players    50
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

I chose the numbers; they are easily changed. If you meant something else, one word is enough.

---

### 142

> **They ask:** My brother refuses to play this map again because he "always gets the bad spot".
>
> > *[Map of 13,215 characters, whole in the lesson itself.]*

**Vitruvius:** It is not quite fair, and that can be shown.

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

**2.** `create_object STONE`: it may lie anywhere from 18 to 26 tiles away, so one player may have to go 8 tiles farther than another. I drew the ring tighter, 18 to 22; the distance is measured as a square, so at 22 tiles a place on the diagonal can be 31 tiles away. `set_circular_placement` makes the ring round.

This goes out:

```rms
create_object STONE
{
  number_of_objects        3
  group_placement_radius      2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      18
  max_distance_to_players      26
  min_distance_group_placement  4
  max_distance_to_other_zones  7
}
```

and this comes in:

```rms
create_object STONE
{
  number_of_objects        3
  group_placement_radius      2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      18
  max_distance_to_players      22
  min_distance_group_placement  4
  max_distance_to_other_zones  7
  set_circular_placement
}
```

Smaller faults against fairness are in `create_object FORAGE`, `create_object BOAR`, `create_object GOLD` and `create_object SHEEP`. Say the word, and I go on.

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

---

### 143

> **They ask:** My friends say this map is unfair. Is it?
>
> > *[Map of 14,075 characters, whole in the lesson itself.]*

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

**3.** `create_elevation 4`: without `enable_balanced_elevation` the hills gather in the south, and whoever lives there has them at his door.

This goes out:

```rms
create_elevation 4
{
  base_terrain GRASS
  number_of_clumps     20
  number_of_tiles     1500
  set_scale_by_groups
  set_scale_by_size
}
```

and this comes in:

```rms
create_elevation 4
{
  base_terrain GRASS
  number_of_clumps     20
  number_of_tiles     1500
  set_scale_by_groups
  set_scale_by_size
  enable_balanced_elevation
}
```

Smaller faults against fairness are in `create_object STONE`. Say the word, and I go on.

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

---

### 144

> **They ask:** We played this yesterday and nobody wants a second round.
>
> > *[Map of 11,818 characters, whole in the lesson itself.]*

**Vitruvius:** I could change twenty things, and nineteen would be wrong. So one question: what do they miss most, **food and gold**, **a wilder land** or **a quicker start**?

> **They ask:** It looks dull, like an empty field.

**Vitruvius:** Then I know where to cut. Two changes:

**1.** `create_elevation 3`: More places to look down from. `number_of_clumps` was 24 and is now 48. `number_of_tiles` stays and is divided among them, so each hill is smaller now. `set_scale_by_groups` raises the number of hills on larger maps, but not the ground they share.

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
create_elevation 3
{
  base_terrain GRASS3
  number_of_tiles 2500
  number_of_clumps 48
  set_scale_by_groups
}
```

**2.** `create_terrain FOREST`: More wood hides an army and narrows the ways. `land_percent` was 15 and is now 17. It is a share of the whole map, divided among the clumps, and only ground of `GRASS3` can become wood.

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

The numbers are my choice. Play it twice and tell me which one to turn back.

---

### 145

> **They ask:** Make it better.
>
> > *[Map of 11,288 characters, whole in the lesson itself.]*

**Vitruvius:** I could change twenty things, and nineteen would be wrong. So one question: what do they miss most, **food and gold**, **a wilder land** or **a quicker start**?

> **They ask:** the land itself, it is so bare

**Vitruvius:** Then I know where to cut. Two changes:

**1.** `create_elevation 3`: Higher ground is worth holding. The number behind `create_elevation` is the greatest height. It was 3 and is now 7. Hills on little ground cannot rise so high, so a few stay lower.

This goes out:

```rms
create_elevation 3
{
  base_terrain DESERT
  number_of_tiles 10000
  number_of_clumps 1000
  set_scale_by_groups
}
```

and this comes in:

```rms
create_elevation 7
{
  base_terrain DESERT
  number_of_tiles 10000
  number_of_clumps 1000
  set_scale_by_groups
}
```

**2.** `create_terrain PALM_DESERT`: More wood hides an army and narrows the ways. `land_percent` was 22 and is now 24. It is a share of the whole map, divided among the clumps, and only ground of `DESERT` can become wood.

This goes out:

```rms
create_terrain PALM_DESERT
{
  base_terrain DESERT
  land_percent 22
  number_of_clumps 32
  set_scale_by_groups
  set_avoid_player_start_areas
}
```

and this comes in:

```rms
create_terrain PALM_DESERT
{
  base_terrain DESERT
  land_percent 24
  number_of_clumps 32
  set_scale_by_groups
  set_avoid_player_start_areas
}
```

I chose small steps on purpose. If it is not enough, say "more".

---

### 146

> **They ask:** We run out of everything too soon.
>
> > *[Map of 16,212 characters, whole in the lesson itself.]*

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

**2.** `create_object SHORE_FISH`: The water feeds whoever builds ships. `number_of_objects` was 25 and is now 50. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.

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

I chose the numbers; they are easily changed. If you meant something else, one word is enough.

---

### 147

> **They ask:** make it fairer pls
>
> > *[Map of 5,802 characters, whole in the lesson itself.]*

**Vitruvius:** It is not quite fair, and that can be shown.

**1.** `create_object STONE`: it may lie anywhere from 21 to 29 tiles away, so one player may have to go 8 tiles farther than another. I drew the ring tighter, 21 to 25; the distance is measured as a square, so at 25 tiles a place on the diagonal can be 35 tiles away. `set_circular_placement` makes the ring round.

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

**2.** `create_elevation 7`: without `enable_balanced_elevation` the hills gather in the south, and whoever lives there has them at his door.

This goes out:

```rms
create_elevation 7
{
base_terrain SNOW
number_of_clumps 12
number_of_tiles 1200
set_scale_by_groups
set_scale_by_size
}
```

and this comes in:

```rms
create_elevation 7
{
base_terrain SNOW
number_of_clumps 12
number_of_tiles 1200
set_scale_by_groups
set_scale_by_size
enable_balanced_elevation
}
```

**3.** `create_object SHEEP`: the ring is made round here too.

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
max_distance_to_players 27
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
max_distance_to_players 27
min_distance_group_placement 3
set_circular_placement
}
```

Smaller faults against fairness are in `create_object DEER`, `create_object BOAR`, `create_object FORAGE` and `create_object GOLD`. Say the word, and I go on.

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

> **They ask:** Do that and give me the whole map.

**Vitruvius:** > *[Map of 5,874 characters, whole in the lesson itself.]*

Changed: `create_object STONE`, `create_elevation 7` and `create_object SHEEP`. Make it ten times and write down how far each player has to his gold. That list will silence your friends, or prove them right.

---

### 148

> **They ask:** Improve my map please.
>
> > *[Map of 17,247 characters, whole in the lesson itself.]*

**Vitruvius:** The script runs soundly; what your players felt, it cannot tell me. So one question: what do they miss most, **a gentler start**, **a quicker start** or **reasons to fight**?

> **They ask:** the gentler start, we have beginners

**Vitruvius:** Then I know where to cut. Two changes:

**1.** `create_object WOLF`: So they meet soldiers first, not villagers. `min_distance_to_players` was 40 and is now 55. They begin that far away; they may still walk nearer.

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
  min_distance_to_players    55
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

I chose small steps on purpose. If it is not enough, say "more".

---

### 149

> **They ask:** After half an hour there's nothing left on this map.
>
> > *[Map of 16,999 characters, whole in the lesson itself.]*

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

The numbers are my choice. Play it twice and tell me which one to turn back.

---

### 150

> **They ask:** Make it better.
>
> > *[Map of 15,079 characters, whole in the lesson itself.]*

**Vitruvius:** The script runs soundly; what your players felt, it cannot tell me. So one question: what do they miss most, **reasons to fight**, **food and gold** or **a wilder land**?

One thing I can mend without asking. The hills lean to the south, and `enable_balanced_elevation` cures most of that:

This goes out:

```rms
create_elevation 1
{
  base_terrain SNOW
  number_of_tiles 1250
  number_of_clumps 24
  set_scale_by_groups
}
```

and this comes in:

```rms
create_elevation 1
{
  base_terrain SNOW
  number_of_tiles 1250
  number_of_clumps 24
  set_scale_by_groups
  enable_balanced_elevation
}
```

> **They ask:** We always run dry.

**Vitruvius:** Then I know where to cut. Two changes:

**1.** `create_object FORAGE`: A longer table in the first age. `number_of_objects` was 6 and is now 8. `set_place_for_every_player` gives it to all alike, so the game stays fair.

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

**2.** `create_object DEER`: More meat within reach. `number_of_objects` was 4 and is now 6. `set_place_for_every_player` gives it to all alike, so the game stays fair.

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
  number_of_objects 6
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 30
}
```

I chose small steps on purpose. If it is not enough, say "more".

---

### 151

> **They ask:** My friends say this map is unfair. Is it?
>
> > *[Map of 7,703 characters, whole in the lesson itself.]*

**Vitruvius:** The map leaves too much to luck in some places.

**1.** `create_object GOLD`: it may lie anywhere from 25 to 35 tiles away, so one player may have to go 10 tiles farther than another. I drew the ring tighter, 25 to 29; the distance is measured as a square, so at 29 tiles a place on the diagonal can be 41 tiles away. `set_circular_placement` makes the ring round.

This goes out:

```rms
create_object GOLD /* tertiary */
{
  number_of_objects 4
  set_tight_grouping
  group_placement_radius 3
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 25
  max_distance_to_players 35
  min_distance_group_placement 7
  max_distance_to_other_zones 7
}
```

and this comes in:

```rms
create_object GOLD /* tertiary */
{
  number_of_objects 4
  set_tight_grouping
  group_placement_radius 3
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 25
  max_distance_to_players 29
  min_distance_group_placement 7
  max_distance_to_other_zones 7
  set_circular_placement
}
```

**2.** `create_object GOLD`: it may lie anywhere from 18 to 26 tiles away, so one player may have to go 8 tiles farther than another. I drew the ring tighter, 18 to 22; the ring is made round here too.

This goes out:

```rms
create_object GOLD /* secondary */
{
  number_of_objects 4
  set_tight_grouping
  group_placement_radius 3
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 18
  max_distance_to_players 26
  min_distance_group_placement 7
  max_distance_to_other_zones 7
}
```

and this comes in:

```rms
create_object GOLD /* secondary */
{
  number_of_objects 4
  set_tight_grouping
  group_placement_radius 3
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 18
  max_distance_to_players 22
  min_distance_group_placement 7
  max_distance_to_other_zones 7
  set_circular_placement
}
```

Smaller faults against fairness are in `create_elevation 3`, `create_object SHEEP`, `create_object BOAR`, `create_object FORAGE` and `create_object DEER`. Say the word, and I go on.

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

> **They ask:** Agreed. The complete map, then.

**Vitruvius:** > *[Map of 7,753 characters, whole in the lesson itself.]*

Changed: `create_object GOLD`. Make it ten times and write down how far each player has to his gold. That list will silence your friends, or prove them right.

---

### 152

> **They ask:** This map has no character. Just a big field.
>
> > *[Map of 12,565 characters, whole in the lesson itself.]*

**Vitruvius:** I take it so: the land is too bare and too open. Two changes:

**1.** `create_elevation 4`: Higher ground is worth holding. The number behind `create_elevation` is the greatest height. It was 4 and is now 5. Hills on little ground cannot rise so high, so a few stay lower.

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
create_elevation 5
{
  base_terrain GRASS
  number_of_tiles 2500
  number_of_clumps 32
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

### 153

> **They ask:** one of us always gets a worse start on this map. why
>
> > *[Map of 16,212 characters, whole in the lesson itself.]*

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
  base_terrain DIRT3
  number_of_clumps 80
  number_of_tiles 64000
  set_scale_by_groups
  set_scale_by_size
}
```

and this comes in:

```rms
create_elevation 7
{
  base_terrain DIRT3
  number_of_clumps 80
  number_of_tiles 64000
  set_scale_by_groups
  set_scale_by_size
  enable_balanced_elevation
}
```

Smaller faults against fairness are in `create_object DEER`, `create_object STONE` and `create_object FORAGE`. Say the word, and I go on.

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

---

### 154

> **They ask:** Make it better.
>
> > *[Map of 6,666 characters, whole in the lesson itself.]*

**Vitruvius:** I can read the map, but not the faces at your table. So one question: what do they miss most, **a quicker start**, **food and gold** or **a gentler start**?

One thing I can mend without asking. The hills lean to the south, and `enable_balanced_elevation` cures most of that:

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

> **They ask:** It is too hard at the start, two of us are new.

**Vitruvius:** Then I know where to cut. Two changes:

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

**2.** `create_object STONE`: Enough for a castle and some towers. `number_of_objects` was 5 and is now 7. `set_place_for_every_player` gives it to all alike, so the game stays fair.

This goes out:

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

and this comes in:

```rms
create_object STONE
{
  number_of_objects          7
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

The numbers are my choice. Play it twice and tell me which one to turn back.

---

### 155

> **They ask:** This map has no character. Just a big field.
>
> > *[Map of 9,225 characters, whole in the lesson itself.]*

**Vitruvius:** I take it so: the land is too bare and too open. Two changes:

**1.** `create_elevation 5`: Higher ground is worth holding. The number behind `create_elevation` is the greatest height. It was 5 and is now 6. Hills on little ground cannot rise so high, so a few stay lower.

This goes out:

```rms
create_elevation 5
{
 base_terrain GRASS2
  number_of_clumps 35
  number_of_tiles 14000
clumping_factor 1
spacing 8
}
```

and this comes in:

```rms
create_elevation 6
{
 base_terrain GRASS2
  number_of_clumps 35
  number_of_tiles 14000
clumping_factor 1
spacing 8
}
```

**2.** `create_terrain JUNGLE`: More wood hides an army and narrows the ways. `land_percent` was 12 and is now 14. It is a share of the whole map, divided among the clumps, and only ground of `GRASS2` can become wood.

This goes out:

```rms
create_terrain JUNGLE
{
     base_terrain GRASS2
     spacing_to_other_terrain_types 4
     land_percent 12
     number_of_clumps 20
     set_avoid_player_start_areas
     set_scale_by_groups
}
```

and this comes in:

```rms
create_terrain JUNGLE
{
     base_terrain GRASS2
     spacing_to_other_terrain_types 4
     land_percent 14
     number_of_clumps 20
     set_avoid_player_start_areas
     set_scale_by_groups
}
```

Try it. If one of these goes too far, tell me which.

---

### 156

> **They ask:** what would you change here?
>
> > *[Map of 13,215 characters, whole in the lesson itself.]*

**Vitruvius:** The script runs soundly; what your players felt, it cannot tell me. So one question: what do they miss most, **reasons to fight**, **a gentler start** or **food and gold**?

> **They ask:** The fighting. There is none.

**Vitruvius:** Then I know where to cut. Two changes:

**1.** `create_object GOLD`: More of it in the field, and it belongs to whoever holds it. `set_scaling_to_player_number` multiplies `number_of_groups`: twice for two players, eight times for eight. So your number now counts for **one** player; make it smaller if that is too much.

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

I chose small steps on purpose. If it is not enough, say "more".

---

### 157

> **They ask:** This map has no character. Just a big field.
>
> > *[Map of 10,977 characters, whole in the lesson itself.]*

**Vitruvius:** I take it so: the land is too bare and too open. Two changes:

**1.** `create_object JAGUAR`: Something should live out there. `number_of_groups` was 2 and is now 4. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.

This goes out:

```rms
create_object JAGUAR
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
create_object JAGUAR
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

**2.** `create_terrain JUNGLE`: More wood hides an army and narrows the ways. `land_percent` was 3 and is now 4. It is a share of the whole map, divided among the clumps, and only ground of `GRASS2` can become wood.

This goes out:

```rms
create_terrain JUNGLE
{
     base_terrain GRASS2
     spacing_to_other_terrain_types 0
     land_percent 3
     number_of_clumps 20
}
```

and this comes in:

```rms
create_terrain JUNGLE
{
     base_terrain GRASS2
     spacing_to_other_terrain_types 0
     land_percent 4
     number_of_clumps 20
}
```

I chose small steps on purpose. If it is not enough, say "more".

---

### 158

> **They ask:** My brother refuses to play this map again because he "always gets the bad spot".
>
> > *[Map of 8,756 characters, whole in the lesson itself.]*

**Vitruvius:** Not wholly fair. I can name the cause:

**1.** `create_object GOLD`: it may lie anywhere from 25 to 35 tiles away, so one player may have to go 10 tiles farther than another. I drew the ring tighter, 25 to 29; the distance is measured as a square, so at 29 tiles a place on the diagonal can be 41 tiles away. `set_circular_placement` makes the ring round.

This goes out:

```rms
create_object GOLD
{
  number_of_objects              4
  group_placement_radius         3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players        25
  max_distance_to_players        35
  min_distance_group_placement    7
  max_distance_to_other_zones      7
}
```

and this comes in:

```rms
create_object GOLD
{
  number_of_objects              4
  group_placement_radius         3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players        25
  max_distance_to_players        29
  min_distance_group_placement    7
  max_distance_to_other_zones      7
  set_circular_placement
}
```

**2.** `create_object GOLD`: it may lie anywhere from 18 to 26 tiles away, so one player may have to go 8 tiles farther than another. I drew the ring tighter, 18 to 22; the ring is made round here too.

This goes out:

```rms
create_object GOLD
{
  number_of_objects              4
  group_placement_radius         3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players        18
  max_distance_to_players        26
  min_distance_group_placement    7
  max_distance_to_other_zones      7
}
```

and this comes in:

```rms
create_object GOLD
{
  number_of_objects              4
  group_placement_radius         3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players        18
  max_distance_to_players        22
  min_distance_group_placement    7
  max_distance_to_other_zones      7
  set_circular_placement
}
```

**3.** `create_elevation 8`: without `enable_balanced_elevation` the hills gather in the south, and whoever lives there has them at his door.

This goes out:

```rms
create_elevation      8
{
  base_terrain        GRASS3
  number_of_clumps      1
  number_of_tiles      45
  set_scale_by_size
}
```

and this comes in:

```rms
create_elevation      8
{
  base_terrain        GRASS3
  number_of_clumps      1
  number_of_tiles      45
  set_scale_by_size
  enable_balanced_elevation
}
```

Smaller faults against fairness are in `create_elevation 4`, `create_object FORAGE`, `create_object STONE` and `create_object BOAR`. Say the word, and I go on.

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

---

### 159

> **They ask:** make it fairer pls
>
> > *[Map of 17,505 characters, whole in the lesson itself.]*

**Vitruvius:** It is not quite fair, and that can be shown.

**1.** `create_object GOLD`: it may lie anywhere from 25 to 35 tiles away, so one player may have to go 10 tiles farther than another. I drew the ring tighter, 25 to 29; the distance is measured as a square, so at 29 tiles a place on the diagonal can be 41 tiles away. `set_circular_placement` makes the ring round.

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

**3.** `create_object BOAR`: the ring is made round here too.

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

Smaller faults against fairness are in `create_object FORAGE`, `create_object SHEEP`, `create_object DEER` and `create_object STONE`. Say the word, and I go on.

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

---

### 160

> **They ask:** My brother refuses to play this map again because he "always gets the bad spot".
>
> > *[Map of 5,215 characters, whole in the lesson itself.]*

**Vitruvius:** Some of it is left to luck that should not be.

**1.** `create_object GOLD`: it may lie anywhere from 13 to 24 tiles away, so one player may have to go 11 tiles farther than another. I drew the ring tighter, 13 to 17; the distance is measured as a square, so at 17 tiles a place on the diagonal can be 24 tiles away. `set_circular_placement` makes the ring round.

This goes out:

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

and this comes in:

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
max_distance_to_players 17
min_distance_group_placement 8
max_distance_to_other_zones 7
set_circular_placement
}
```

**2.** `create_object STONE`: it may lie anywhere from 15 to 25 tiles away, so one player may have to go 10 tiles farther than another. I drew the ring tighter, 15 to 19; the ring is made round here too.

This goes out:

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

and this comes in:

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
max_distance_to_players 19
min_distance_group_placement 8
max_distance_to_other_zones 7
set_circular_placement
}
```

**3.** `create_object DEER`: the ring is made round here too.

This goes out:

```rms
create_object DEER
{
number_of_objects 4
set_place_for_every_player
set_gaia_object_only
set_loose_grouping
min_distance_to_players 16
max_distance_to_players 20
}
```

and this comes in:

```rms
create_object DEER
{
number_of_objects 4
set_place_for_every_player
set_gaia_object_only
set_loose_grouping
min_distance_to_players 16
max_distance_to_players 20
set_circular_placement
}
```

Smaller faults against fairness are in `create_object FORAGE`. Say the word, and I go on.

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

> **They ask:** Do that and give me the whole map.

**Vitruvius:** > *[Map of 5,284 characters, whole in the lesson itself.]*

Changed: `create_object GOLD`, `create_object STONE` and `create_object DEER`. Make it ten times and write down how far each player has to his gold. That list will silence your friends, or prove them right.

---

[Next page](vague_v1_06.md)
