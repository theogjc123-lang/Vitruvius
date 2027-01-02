# Wishes that do not say what they want: decide, or ask one question, page 8 of 9

### 227

> **They ask:** I can hardly build anything here.
>
> > *[Map of 17,958 characters, whole in the lesson itself.]*

**Vitruvius:** I take it so: the towns need more open ground. Two changes:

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

I chose the numbers; they are easily changed. If you meant something else, one word is enough.

---

### 228

> **They ask:** My friends say this map is unfair. Is it?
>
> > *[Map of 11,818 characters, whole in the lesson itself.]*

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

**3.** `create_elevation 3`: without `enable_balanced_elevation` the hills gather in the south, and whoever lives there has them at his door.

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
  number_of_clumps 24
  set_scale_by_groups
  enable_balanced_elevation
}
```

Smaller faults against fairness are in `create_object DEER`, `create_object STONE` and `create_object FORAGE`. Say the word, and I go on.

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

> **They ask:** Do that and give me the whole map.

**Vitruvius:** > *[Map of 11,896 characters, whole in the lesson itself.]*

Changed: `create_object GOLD` and `create_elevation 3`. Make it ten times and write down how far each player has to his gold. That list will silence your friends, or prove them right.

---

### 229

> **They ask:** After half an hour there's nothing left on this map.
>
> > *[Map of 17,150 characters, whole in the lesson itself.]*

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
  max_distance_to_players 25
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
  max_distance_to_players 25
}
```

**2.** `create_object TUNA`: The water feeds whoever builds ships. `number_of_objects` was 4 and is now 8. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.

This goes out:

```rms
create_object TUNA
{
  number_of_objects 4
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 4
     min_distance_group_placement 4
}
```

and this comes in:

```rms
create_object TUNA
{
  number_of_objects 8
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 4
     min_distance_group_placement 4
}
```

The numbers are my choice. Play it twice and tell me which one to turn back.

---

### 230

> **They ask:** Improve my map please.
>
> > *[Map of 5,372 characters, whole in the lesson itself.]*

**Vitruvius:** I can read the map, but not the faces at your table. So one question: what do they miss most, **room to build**, **a wilder land** or **a gentler start**?

One thing I can mend without asking. The hills lean to the south, and `enable_balanced_elevation` cures most of that:

This goes out:

```rms
create_elevation 4
{
base_terrain GRASS
number_of_clumps 10
number_of_tiles 1000
set_scale_by_groups
set_scale_by_size
}
```

and this comes in:

```rms
create_elevation 4
{
base_terrain GRASS
number_of_clumps 10
number_of_tiles 1000
set_scale_by_groups
set_scale_by_size
enable_balanced_elevation
}
```

> **They ask:** It is too hard at the start, two of us are new.

**Vitruvius:** Then I know where to cut. Two changes:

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
max_distance_to_players 12
min_distance_group_placement 5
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
max_distance_to_players 12
min_distance_group_placement 5
}
```

**2.** `create_object WOLF`: So they meet soldiers first, not villagers. `min_distance_to_players` was 40 and is now 45. They begin that far away; they may still walk nearer.

This goes out:

```rms
create_object WOLF
{
number_of_groups 3
number_of_objects 1
set_loose_grouping
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 10
min_distance_to_players 40
}
```

and this comes in:

```rms
create_object WOLF
{
number_of_groups 3
number_of_objects 1
set_loose_grouping
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 10
min_distance_to_players 45
}
```

I chose small steps on purpose. If it is not enough, say "more".

---

### 231

> **They ask:** This needs more action!
>
> > *[Map of 12,047 characters, whole in the lesson itself.]*

**Vitruvius:** I take it so: the players have too little reason to leave their walls. Two changes:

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

I chose the numbers; they are easily changed. If you meant something else, one word is enough.

---

### 232

> **They ask:** I lost again and I blame the map. Am I right?
>
> > *[Map of 5,564 characters, whole in the lesson itself.]*

**Vitruvius:** The map leaves too much to luck in some places.

**1.** `create_elevation 3`: without `enable_balanced_elevation` the hills gather in the south, and whoever lives there has them at his door.

This goes out:

```rms
create_elevation 3
{
  base_terrain GRASS
  number_of_clumps 15
  number_of_tiles 3000
  set_scale_by_groups
  set_scale_by_size
}
```

and this comes in:

```rms
create_elevation 3
{
  base_terrain GRASS
  number_of_clumps 15
  number_of_tiles 3000
  set_scale_by_groups
  set_scale_by_size
  enable_balanced_elevation
}
```

**2.** `create_object SHEEP`: the distance is measured as a square, so at 21 tiles a place on the diagonal can be 30 tiles away. `set_circular_placement` makes the ring round.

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
max_distance_to_players 21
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
max_distance_to_players 21
set_circular_placement
}
```

**3.** `create_object DEER`: the ring is made round here too.

This goes out:

```rms
create_object DEER
{
number_of_objects 4
group_placement_radius 3
set_loose_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 16
max_distance_to_players 19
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
min_distance_to_players 16
max_distance_to_players 19
set_circular_placement
}
```

Smaller faults against fairness are in `create_object FORAGE`, `create_object GOLD` and `create_object STONE`. Say the word, and I go on.

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

> **They ask:** Good, put it in. Whole file please.

**Vitruvius:** > *[Map of 5,638 characters, whole in the lesson itself.]*

Changed: `create_elevation 3`, `create_object SHEEP` and `create_object DEER`. Make it ten times and write down how far each player has to his gold. That list will silence your friends, or prove them right.

---

### 233

> **They ask:** It's not fun. Help.
>
> > *[Map of 9,225 characters, whole in the lesson itself.]*

**Vitruvius:** I can read the map, but not the faces at your table. So one question: what do they miss most, **a quicker start**, **a gentler start** or **a wilder land**?

> **They ask:** It looks dull, like an empty field.

**Vitruvius:** Then I know where to cut. Two changes:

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

### 234

> **They ask:** My brother refuses to play this map again because he "always gets the bad spot".
>
> > *[Map of 11,288 characters, whole in the lesson itself.]*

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

**3.** `create_elevation 3`: without `enable_balanced_elevation` the hills gather in the south, and whoever lives there has them at his door.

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
create_elevation 3
{
  base_terrain DESERT
  number_of_tiles 10000
  number_of_clumps 1000
  set_scale_by_groups
  enable_balanced_elevation
}
```

Smaller faults against fairness are in `create_object DEER`, `create_object STONE` and `create_object FORAGE`. Say the word, and I go on.

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

> **They ask:** Do that and give me the whole map.

**Vitruvius:** > *[Map of 11,366 characters, whole in the lesson itself.]*

Changed: `create_object GOLD` and `create_elevation 3`. Make it ten times and write down how far each player has to his gold. That list will silence your friends, or prove them right.

---

### 235

> **They ask:** This map has no character. Just a big field.
>
> > *[Map of 5,485 characters, whole in the lesson itself.]*

**Vitruvius:** I take it so: the land is too bare and too open. Two changes:

**1.** `create_terrain FOREST`: More wood hides an army and narrows the ways. `land_percent` was 9 and is now 14. It is a share of the whole map, divided among the clumps, and only ground of `DIRT` can become wood.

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

**2.** `create_elevation 7`: More places to look down from. `number_of_clumps` was 100 and is now 200. `number_of_tiles` stays and is divided among them, so each hill is smaller now. `set_scale_by_groups` raises the number of hills on larger maps, but not the ground they share.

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

The numbers are my choice. Play it twice and tell me which one to turn back.

---

### 236

> **They ask:** make it fairer pls
>
> > *[Map of 11,362 characters, whole in the lesson itself.]*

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
create_elevation 7 {
  base_terrain DIRT
  number_of_tiles 99999
  number_of_clumps 99999
}
```

and this comes in:

```rms
create_elevation 7 {
  base_terrain DIRT
  number_of_tiles 99999
  number_of_clumps 99999
  enable_balanced_elevation
}
```

Smaller faults against fairness are in `create_object DEER`, `create_object STONE` and `create_object FORAGE`. Say the word, and I go on.

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

---

### 237

> **They ask:** I'm always poor here.
>
> > *[Map of 15,764 characters, whole in the lesson itself.]*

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

Try it. If one of these goes too far, tell me which.

---

### 238

> **They ask:** give it more life
>
> > *[Map of 19,405 characters, whole in the lesson itself.]*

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

**2.** The cliffs: Cliffs give the land a shape that one remembers. Now there are 8 to 10. The second number is 11 on purpose: **the greatest number is never reached**, so one writes one more than one wants. Cliffs do not grow with the map.

This goes out:

```rms
min_number_of_cliffs 5
max_number_of_cliffs 8
```

and this comes in:

```rms
min_number_of_cliffs 8
max_number_of_cliffs 11
```

I chose small steps on purpose. If it is not enough, say "more".

---

### 239

> **They ask:** Every time we play this, somebody complains that the others have it better. Can you look?
>
> > *[Map of 15,906 characters, whole in the lesson itself.]*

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

### 240

> **They ask:** first ten minutes = boring
>
> > *[Map of 12,109 characters, whole in the lesson itself.]*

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

### 241

> **They ask:** We run out of everything too soon.
>
> > *[Map of 15,079 characters, whole in the lesson itself.]*

**Vitruvius:** I take it so: there is too little to live on. Two changes:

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

I chose the numbers; they are easily changed. If you meant something else, one word is enough.

---

### 242

> **They ask:** My friends don't like this map.
>
> > *[Map of 12,376 characters, whole in the lesson itself.]*

**Vitruvius:** I can read the map, but not the faces at your table. So one question: what do they miss most, **reasons to fight**, **a quicker start** or **room to build**?

> **They ask:** They never find space to build.

**Vitruvius:** Then I know where to cut. Two changes:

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

### 243

> **They ask:** first ten minutes = boring
>
> > *[Map of 13,645 characters, whole in the lesson itself.]*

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

### 244

> **They ask:** My friends don't like this map.
>
> > *[Map of 17,216 characters, whole in the lesson itself.]*

**Vitruvius:** I could change twenty things, and nineteen would be wrong. So one question: what do they miss most, **a gentler start**, **a wilder land** or **food and gold**?

> **They ask:** the land itself, it is so bare

**Vitruvius:** Then I know where to cut. Two changes:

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

I chose the numbers; they are easily changed. If you meant something else, one word is enough.

---

### 245

> **They ask:** should my map have wolves?

**Vitruvius:** Yes, a few. They teach the players to keep their villagers together, and give the scout something to fear. Two or three pairs, at least 30 tiles from the towns. Leave them out only if beginners play, or if the woods are so dense that no one sees them coming.

---

### 246

> **They ask:** It's not fun. Help.
>
> > *[Map of 7,234 characters, whole in the lesson itself.]*

**Vitruvius:** The script runs soundly; what your players felt, it cannot tell me. So one question: what do they miss most, **a quicker start**, **a gentler start** or **a wilder land**?

One thing I can mend without asking. The hills lean to the south, and `enable_balanced_elevation` cures most of that:

This goes out:

```rms
create_elevation 5
{
base_terrain GRASS
number_of_clumps 10
number_of_tiles 1500
set_scale_by_groups
set_scale_by_size
}
```

and this comes in:

```rms
create_elevation 5
{
base_terrain GRASS
number_of_clumps 10
number_of_tiles 1500
set_scale_by_groups
set_scale_by_size
enable_balanced_elevation
}
```

> **They ask:** It is too hard at the start, two of us are new.

**Vitruvius:** Then I know where to cut. Two changes:

**1.** `create_object WOLF`: So they meet soldiers first, not villagers. `min_distance_to_players` was 40 and is now 55. They begin that far away; they may still walk nearer.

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
number_of_groups 3
number_of_objects 1
set_loose_grouping
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 15
min_distance_to_players 55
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

I chose the numbers; they are easily changed. If you meant something else, one word is enough.

---

### 247

> **They ask:** My friends say this map is unfair. Is it?
>
> > *[Map of 16,077 characters, whole in the lesson itself.]*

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

**3.** `create_elevation 7`: without `enable_balanced_elevation` the hills gather in the south, and whoever lives there has them at his door.

This goes out:

```rms
create_elevation 7
{
     base_terrain DIRT
     number_of_clumps 30
     number_of_tiles 9500
     set_scale_by_groups
     set_scale_by_size
     spacing 4
}
```

and this comes in:

```rms
create_elevation 7
{
     base_terrain DIRT
     number_of_clumps 30
     number_of_tiles 9500
     set_scale_by_groups
     set_scale_by_size
     spacing 4
     enable_balanced_elevation
}
```

Smaller faults against fairness are in `create_object DEER`, `create_object STONE` and `create_object FORAGE`. Say the word, and I go on.

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

---

### 248

> **They ask:** Can I use this for a small tournament, or is somebody at a disadvantage?
>
> > *[Map of 6,385 characters, whole in the lesson itself.]*

**Vitruvius:** Some of it is left to luck that should not be.

**1.** `create_elevation 4`: without `enable_balanced_elevation` the hills gather in the south, and whoever lives there has them at his door.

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

**2.** `create_elevation 4`: the hills are balanced here too.

This goes out:

```rms
create_elevation 4
{
base_terrain DIRT3
number_of_clumps 5
number_of_tiles 3000
set_scale_by_groups
set_scale_by_size
}
```

and this comes in:

```rms
create_elevation 4
{
base_terrain DIRT3
number_of_clumps 5
number_of_tiles 3000
set_scale_by_groups
set_scale_by_size
enable_balanced_elevation
}
```

Smaller faults against fairness are in `create_object DEER`, `create_object FORAGE`, `create_object GOLD` and `create_object STONE`. Say the word, and I go on.

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

> **They ask:** Agreed. The complete map, then.

**Vitruvius:** > *[Map of 6,437 characters, whole in the lesson itself.]*

Changed: `create_elevation 4`. Make it ten times and write down how far each player has to his gold. That list will silence your friends, or prove them right.

---

### 249

> **They ask:** Every time we play this, somebody complains that the others have it better. Can you look?
>
> > *[Map of 14,656 characters, whole in the lesson itself.]*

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

Smaller faults against fairness are in `create_object DEER`, `create_object STONE` and `create_object FORAGE`. Say the word, and I go on.

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

---

### 250

> **They ask:** Make it better.
>
> > *[Map of 14,963 characters, whole in the lesson itself.]*

**Vitruvius:** I can read the map, but not the faces at your table. So one question: what do they miss most, **room to build**, **a quicker start** or **food and gold**?

> **They ask:** They never find space to build.

**Vitruvius:** Then I know where to cut. Two changes:

**1.** `create_terrain JUNGLE`: Fewer trees, more meadow. `land_percent` was 3 and is now 2. It is a share of the whole map, divided among the clumps, and only ground of `GRASS2` can become wood.

This goes out:

```rms
create_terrain JUNGLE
{
     base_terrain GRASS2
     spacing_to_1ther_terrain_types 0
     land_percent 3
     number_of_clumps 20
}
```

and this comes in:

```rms
create_terrain JUNGLE
{
     base_terrain GRASS2
     spacing_to_1ther_terrain_types 0
     land_percent 2
     number_of_clumps 20
}
```

**2.** `create_player_lands`: Each town gets more ground of its own. `land_percent` was 50 and is now 65. That is for all players together: with eight, each has an eighth of it.

This goes out:

```rms
create_player_lands
{
     terrain_type DESERT
     land_percent 50
     base_size 20
     border_fuzziness 20
     clumping_factor 20
     left_border 5
     right_border 5
     top_border 5
     bottom_border 5
     /* no zone given, each player in seperate zone */
     other_zone_avoidance_distance 0
}
```

and this comes in:

```rms
create_player_lands
{
     terrain_type DESERT
     land_percent 65
     base_size 20
     border_fuzziness 20
     clumping_factor 20
     left_border 5
     right_border 5
     top_border 5
     bottom_border 5
     /* no zone given, each player in seperate zone */
     other_zone_avoidance_distance 0
}
```

I chose the numbers; they are easily changed. If you meant something else, one word is enough.

---

### 251

> **They ask:** Can I use this for a small tournament, or is somebody at a disadvantage?
>
> > *[Map of 14,582 characters, whole in the lesson itself.]*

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

Smaller faults against fairness are in `create_object DEER`, `create_object STONE` and `create_object FORAGE`. Say the word, and I go on.

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

---

### 252

> **They ask:** Is this map fair? Be honest.
>
> > *[Map of 17,628 characters, whole in the lesson itself.]*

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

**2.** `create_object GOLD`: the ring is made round here too.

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
  max_distance_to_other_zones  5
}
```

and this comes in:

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
  max_distance_to_other_zones  5
  set_circular_placement
}
```

**3.** `create_object STONE`: the ring is made round here too.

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
  number_of_objects          5
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    14
  max_distance_to_players    18
  min_distance_group_placement  7
  max_distance_to_other_zones  7
  set_circular_placement
}
```

Smaller faults against fairness are in `create_object DEER` and `create_object FORAGE`. Say the word, and I go on.

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

---

### 253

> **They ask:** My base never fits. Do something.
>
> > *[Map of 6,595 characters, whole in the lesson itself.]*

**Vitruvius:** I take it so: the towns need more open ground. Two changes:

**1.** `create_player_lands`: Each town gets more ground of its own. `land_percent` was 25 and is now 32. That is for all players together: with eight, each has an eighth of it.

This goes out:

```rms
create_player_lands
{
  terrain_type          GRASS
  land_percent          25
  base_size            9
  other_zone_avoidance_distance  7
  border_fuzziness        15
  clumping_factor          15
  set_zone_by_team
}
```

and this comes in:

```rms
create_player_lands
{
  terrain_type          GRASS
  land_percent          32
  base_size            9
  other_zone_avoidance_distance  7
  border_fuzziness        15
  clumping_factor          15
  set_zone_by_team
}
```

**2.** `create_terrain FOREST`: Fewer trees, more meadow. `land_percent` was 14 and is now 8. It is a share of the whole map, divided among the clumps, and only ground of `GRASS` can become wood.

This goes out:

```rms
create_terrain FOREST
{
  base_terrain          GRASS
  spacing_to_other_terrain_types  5
  land_percent          14
  number_of_clumps        13
  clumping_factor          100
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

and this comes in:

```rms
create_terrain FOREST
{
  base_terrain          GRASS
  spacing_to_other_terrain_types  5
  land_percent          8
  number_of_clumps        13
  clumping_factor          100
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

Try it. If one of these goes too far, tell me which.

---

### 254

> **They ask:** This map has no character. Just a big field.
>
> > *[Map of 4,942 characters, whole in the lesson itself.]*

**Vitruvius:** I take it so: the land is too bare and too open. Two changes:

**1.** `create_terrain FOREST`: More wood hides an army and narrows the ways. `land_percent` was 5 and is now 7. It is a share of the whole map, divided among the clumps, and only ground of `DIRT3` can become wood.

This goes out:

```rms
create_terrain FOREST
{
base_terrain DIRT3
land_percent 5
number_of_clumps 12
clumping_factor 25
spacing_to_other_terrain_types 4
set_avoid_player_start_areas
set_scale_by_groups
}
```

and this comes in:

```rms
create_terrain FOREST
{
base_terrain DIRT3
land_percent 7
number_of_clumps 12
clumping_factor 25
spacing_to_other_terrain_types 4
set_avoid_player_start_areas
set_scale_by_groups
}
```

**2.** `create_object WOLF`: Something should live out there. `number_of_groups` was 2 and is now 4. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.

This goes out:

```rms
create_object WOLF
{
terrain_to_place_on DIRT3
number_of_groups 2
number_of_objects 1
set_loose_grouping
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 20
}
```

and this comes in:

```rms
create_object WOLF
{
terrain_to_place_on DIRT3
number_of_groups 4
number_of_objects 1
set_loose_grouping
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 20
}
```

I chose the numbers; they are easily changed. If you meant something else, one word is enough.

---

### 255

> **They ask:** Make me a map. I don't care what, surprise me!

**Vitruvius:** You leave it to me? A rare trust. Then a desert, and in its middle one spring, *fons*, the only water far and wide. The towns stand in a ring around it, and the fish belong to whoever dares to build a dock there.

> *[Map of 3,349 characters, whole in the lesson itself.]*

If you would rather have green land or an island, one word, and I begin anew.

I have read it with care, but not played it. Make it a few times before you invite anyone.

---

### 256

> **They ask:** Can I use this for a small tournament, or is somebody at a disadvantage?
>
> > *[Map of 13,199 characters, whole in the lesson itself.]*

**Vitruvius:** Not wholly fair. I can name the cause:

**1.** `create_object STONE`: it may lie anywhere from 9 to 18 tiles away, so one player may have to go 9 tiles farther than another. I drew the ring tighter, 9 to 13; the distance is measured as a square, so at 13 tiles a place on the diagonal can be 18 tiles away. `set_circular_placement` makes the ring round.

This goes out:

```rms
create_object STONE
{
  number_of_objects 5
  number_of_groups 1
  set_gaia_object_only
  set_place_for_every_player
  set_tight_grouping
  terrain_to_place_on GRASS2
  min_distance_to_players 9
  max_distance_to_players 18
  max_distance_to_other_zones 6
  min_distance_group_placement 7
}
```

and this comes in:

```rms
create_object STONE
{
  number_of_objects 5
  number_of_groups 1
  set_gaia_object_only
  set_place_for_every_player
  set_tight_grouping
  terrain_to_place_on GRASS2
  min_distance_to_players 9
  max_distance_to_players 13
  max_distance_to_other_zones 6
  min_distance_group_placement 7
  set_circular_placement
}
```

**2.** `create_elevation 3`: without `enable_balanced_elevation` the hills gather in the south, and whoever lives there has them at his door.

This goes out:

```rms
create_elevation 3 {
  base_terrain LEAVES
  number_of_tiles 200
  number_of_clumps 50
  set_scale_by_size
  set_scale_by_groups
}
```

and this comes in:

```rms
create_elevation 3 {
  base_terrain LEAVES
  number_of_tiles 200
  number_of_clumps 50
  set_scale_by_size
  set_scale_by_groups
  enable_balanced_elevation
}
```

Smaller faults against fairness are in `create_object FORAGE`, `create_object BOAR`, `create_object SHEEP`, `create_object GOLD` and `create_object DEER`. Say the word, and I go on.

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

---

[Next page](vague_v1_09.md)
