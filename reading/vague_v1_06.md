# Wishes that do not say what they want: decide, or ask one question, page 6 of 9

### 161

> **They ask:** Make it better.
>
> > *[Map of 13,199 characters, whole in the lesson itself.]*

**Vitruvius:** I could change twenty things, and nineteen would be wrong. So one question: what do they miss most, **reasons to fight**, **food and gold** or **a gentler start**?

One thing I can mend without asking. The hills lean to the south, and `enable_balanced_elevation` cures most of that:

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

> **They ask:** Nobody attacks, they only build.

**Vitruvius:** Then I know where to cut. Two changes:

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

I chose the numbers; they are easily changed. If you meant something else, one word is enough.

---

### 162

> **They ask:** You see the enemy coming from everywhere. Too open!
>
> > *[Map of 10,955 characters, whole in the lesson itself.]*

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

**2.** `create_terrain FOREST`: More wood hides an army and narrows the ways. `land_percent` was 20 and is now 30. It is a share of the whole map, divided among the clumps, and only ground of `DIRT` can become wood.

This goes out:

```rms
create_terrain FOREST
{
     base_terrain DIRT
     spacing_to_other_terrain_types 5
     land_percent 20
     number_of_clumps 10
     clumping_factor 25
     set_avoid_player_start_areas
     set_scale_by_groups
}
```

and this comes in:

```rms
create_terrain FOREST
{
     base_terrain DIRT
     spacing_to_other_terrain_types 5
     land_percent 30
     number_of_clumps 10
     clumping_factor 25
     set_avoid_player_start_areas
     set_scale_by_groups
}
```

Try it. If one of these goes too far, tell me which.

---

### 163

> **They ask:** I want ancient Rome as a map. Make it realistic!

**Vitruvius:** One question decides everything: should the **coast and the rivers be true**, so that one recognises Italy from above, or should it **feel** like Rome, with seven hills, a river and roads?

The first is long work, for each piece of the coast must be set by hand. The second I can write today.

---

### 164

> **They ask:** This map is too cruel for beginners.
>
> > *[Map of 11,384 characters, whole in the lesson itself.]*

**Vitruvius:** I take it so: more time before trouble comes, and no lack at home. Two changes:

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

**2.** `create_object FORAGE`: Food without danger. `number_of_objects` was 6 and is now 9. `set_place_for_every_player` gives it to all alike, so the game stays fair.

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
  max_distance_to_other_zones  10
}
```

and this comes in:

```rms
create_object FORAGE
{
  number_of_objects        9
  group_placement_radius      3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      10
  max_distance_to_players      12
  min_distance_group_placement  6
  max_distance_to_other_zones  10
}
```

The numbers are my choice. Play it twice and tell me which one to turn back.

---

### 165

> **They ask:** one of us always gets a worse start on this map. why
>
> > *[Map of 14,975 characters, whole in the lesson itself.]*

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

**3.** `create_elevation 1`: without `enable_balanced_elevation` the hills gather in the south, and whoever lives there has them at his door.

This goes out:

```rms
create_elevation 1
{
  base_terrain MIDTERR
  number_of_tiles 625
  number_of_clumps 24
  set_scale_by_groups
}
```

and this comes in:

```rms
create_elevation 1
{
  base_terrain MIDTERR
  number_of_tiles 625
  number_of_clumps 24
  set_scale_by_groups
  enable_balanced_elevation
}
```

Smaller faults against fairness are in `create_elevation 3`, `create_elevation 5`, `create_object DEER`, `create_object STONE` and `create_object FORAGE`. Say the word, and I go on.

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

---

### 166

> **They ask:** My little brother wants to play with us. Make this gentler for him.
>
> > *[Map of 14,075 characters, whole in the lesson itself.]*

**Vitruvius:** I take it so: more time before trouble comes, and no lack at home. Two changes:

**1.** `create_object FORAGE`: Food without danger. `number_of_objects` was 2 and is now 3. `set_place_for_every_player` gives it to all alike, so the game stays fair.

This goes out:

```rms
create_object FORAGE
{
  number_of_objects 2
  number_of_groups 1
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 3
  max_distance_to_players 5
  min_distance_group_placement 6
}
```

and this comes in:

```rms
create_object FORAGE
{
  number_of_objects 3
  number_of_groups 1
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 3
  max_distance_to_players 5
  min_distance_group_placement 6
}
```

**2.** `create_object SHEEP`: Food without danger. `number_of_objects` was 3 and is now 6. `set_place_for_every_player` gives it to all alike, so the game stays fair.

This goes out:

```rms
create_object SHEEP
{
   number_of_objects 3
   number_of_groups 1
   set_loose_grouping
   set_gaia_object_only
   set_place_for_every_player
   min_distance_to_players 9
   max_distance_to_players 11
}
```

and this comes in:

```rms
create_object SHEEP
{
   number_of_objects 6
   number_of_groups 1
   set_loose_grouping
   set_gaia_object_only
   set_place_for_every_player
   min_distance_to_players 9
   max_distance_to_players 11
}
```

The numbers are my choice. Play it twice and tell me which one to turn back.

---

### 167

> **They ask:** Improve my map please.
>
> > *[Map of 14,075 characters, whole in the lesson itself.]*

**Vitruvius:** I can read the map, but not the faces at your table. So one question: what do they miss most, **a gentler start**, **a quicker start** or **reasons to fight**?

One thing I can mend without asking. The hills lean to the south, and `enable_balanced_elevation` cures most of that:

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

> **They ask:** the gentler start, we have beginners

**Vitruvius:** Then I know where to cut. Two changes:

**1.** `create_object SHEEP`: Food without danger. `number_of_objects` was 3 and is now 6. `set_place_for_every_player` gives it to all alike, so the game stays fair.

This goes out:

```rms
create_object SHEEP
{
   number_of_objects 3
   number_of_groups 1
   set_loose_grouping
   set_gaia_object_only
   set_place_for_every_player
   min_distance_to_players 9
   max_distance_to_players 11
}
```

and this comes in:

```rms
create_object SHEEP
{
   number_of_objects 6
   number_of_groups 1
   set_loose_grouping
   set_gaia_object_only
   set_place_for_every_player
   min_distance_to_players 9
   max_distance_to_players 11
}
```

**2.** `create_object FORAGE`: Food without danger. `number_of_objects` was 2 and is now 3. `set_place_for_every_player` gives it to all alike, so the game stays fair.

This goes out:

```rms
create_object FORAGE
{
  number_of_objects 2
  number_of_groups 1
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 3
  max_distance_to_players 5
  min_distance_group_placement 6
}
```

and this comes in:

```rms
create_object FORAGE
{
  number_of_objects 3
  number_of_groups 1
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 3
  max_distance_to_players 5
  min_distance_group_placement 6
}
```

The numbers are my choice. Play it twice and tell me which one to turn back.

---

### 168

> **They ask:** My friends don't like this map.
>
> > *[Map of 16,740 characters, whole in the lesson itself.]*

**Vitruvius:** The script runs soundly; what your players felt, it cannot tell me. So one question: what do they miss most, **a wilder land**, **a gentler start** or **reasons to fight**?

> **They ask:** It is too hard at the start, two of us are new.

**Vitruvius:** Then I know where to cut. Two changes:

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

I chose the numbers; they are easily changed. If you meant something else, one word is enough.

---

### 169

> **They ask:** Is this map fair? Be honest.
>
> > *[Map of 13,945 characters, whole in the lesson itself.]*

**Vitruvius:** Some of it is left to luck that should not be.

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

### 170

> **They ask:** My friends say this map is unfair. Is it?
>
> > *[Map of 11,184 characters, whole in the lesson itself.]*

**Vitruvius:** The map leaves too much to luck in some places.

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

Smaller faults against fairness are in `create_object FORAGE`, `create_object SHEEP`, `create_object DEER`, `create_object BOAR` and `create_object STONE`. Say the word, and I go on.

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

> **They ask:** Do that and give me the whole map.

**Vitruvius:** > *[Map of 11,209 characters, whole in the lesson itself.]*

Changed: `create_object GOLD`. Make it ten times and write down how far each player has to his gold. That list will silence your friends, or prove them right.

---

### 171

> **They ask:** Can I use this for a small tournament, or is somebody at a disadvantage?
>
> > *[Map of 19,820 characters, whole in the lesson itself.]*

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

Smaller faults against fairness are in `create_elevation 4`, `create_object DEER`, `create_object STONE` and `create_object FORAGE`. Say the word, and I go on.

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

---

### 172

> **They ask:** Make my map bigger.

**Vitruvius:** One question first, for the two answers have nothing in common: should the **whole map** grow, or only the **open land around each town**?

> **They ask:** the whole map

**Vitruvius:** Then one line before `<LAND_GENERATION>`:

```rms
<PLAYER_SETUP>
override_map_size 240
```

240 tiles to a side is what the lobby calls Huge, and the script `GIGANTIC_MAP`. The number may go from 36 to 480, and the map stays a square. Whatever the players choose in the lobby is then overruled.

---

### 173

> **They ask:** make it fairer pls
>
> > *[Map of 12,565 characters, whole in the lesson itself.]*

**Vitruvius:** The map leaves too much to luck in some places.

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

Smaller faults against fairness are in `create_elevation 4`, `create_object DEER`, `create_object STONE` and `create_object FORAGE`. Say the word, and I go on.

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

---

### 174

> **They ask:** I lost again and I blame the map. Am I right?
>
> > *[Map of 18,709 characters, whole in the lesson itself.]*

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

Smaller faults against fairness are in `create_elevation 7`, `create_object DEER`, `create_object STONE` and `create_object FORAGE`. Say the word, and I go on.

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

---

### 175

> **They ask:** Is this map fair? Be honest.
>
> > *[Map of 8,984 characters, whole in the lesson itself.]*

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

### 176

> **They ask:** I can hardly build anything here.
>
> > *[Map of 5,215 characters, whole in the lesson itself.]*

**Vitruvius:** I take it so: the towns need more open ground. Three changes:

**1.** `create_player_lands`: Each town gets more ground of its own. `land_percent` was 68 and is now 78. That is for all players together: with eight, each has an eighth of it.

This goes out:

```rms
create_player_lands
{
terrain_type GRASS
land_percent 68
base_size 14
left_border 6
right_border 6
top_border 6
bottom_border 6
other_zone_avoidance_distance 12
clumping_factor 15
}
```

and this comes in:

```rms
create_player_lands
{
terrain_type GRASS
land_percent 78
base_size 14
left_border 6
right_border 6
top_border 6
bottom_border 6
other_zone_avoidance_distance 12
clumping_factor 15
}
```

**2.** `create_terrain PALM_DESERT`: Fewer trees, more meadow. `land_percent` was 9 and is now 5. It is a share of the whole map, divided among the clumps, and only ground of `GRASS` can become wood.

This goes out:

```rms
create_terrain PALM_DESERT
{
base_terrain GRASS
land_percent 9
number_of_clumps 20
set_scale_by_groups
set_avoid_player_start_areas
spacing_to_other_terrain_types 2
}
```

and this comes in:

```rms
create_terrain PALM_DESERT
{
base_terrain GRASS
land_percent 5
number_of_clumps 20
set_scale_by_groups
set_avoid_player_start_areas
spacing_to_other_terrain_types 2
}
```

**3.** `create_terrain JUNGLE`: Nothing grows where the houses should stand. `set_avoid_player_start_areas 10` keeps this wood about 10 tiles from the middle of each player's land. The number behind it works only in the Definitive Edition.

This goes out:

```rms
create_terrain JUNGLE
{
base_terrain GRASS2
land_percent 100
number_of_clumps 100
spacing_to_other_terrain_types 3
}
```

and this comes in:

```rms
create_terrain JUNGLE
{
base_terrain GRASS2
land_percent 100
number_of_clumps 100
spacing_to_other_terrain_types 3
set_avoid_player_start_areas 10
}
```

I chose small steps on purpose. If it is not enough, say "more".

---

### 177

> **They ask:** one of us always gets a worse start on this map. why
>
> > *[Map of 15,947 characters, whole in the lesson itself.]*

**Vitruvius:** Some of it is left to luck that should not be.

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

### 178

> **They ask:** make it fairer pls
>
> > *[Map of 15,826 characters, whole in the lesson itself.]*

**Vitruvius:** The map leaves too much to luck in some places.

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

### 179

> **They ask:** Every time we play this, somebody complains that the others have it better. Can you look?
>
> > *[Map of 16,603 characters, whole in the lesson itself.]*

**Vitruvius:** It is not quite fair, and that can be shown.

**1.** `create_object DEER`: `group_variance 1` throws the dice for each player apart, so one gets more deer than another. I took it out; the distance is measured as a square, so at 35 tiles a place on the diagonal can be 49 tiles away. `set_circular_placement` makes the ring round.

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
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      10
  max_distance_to_players     35
  min_distance_group_placement  9
  set_circular_placement
}
```

**2.** `create_object FORAGE`: the ring is made round here too.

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
  number_of_objects        6
  group_placement_radius      3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      10
  max_distance_to_players      12
  min_distance_group_placement  6
  set_circular_placement
}
```

**3.** `create_object BOAR`: the ring is made round here too.

This goes out:

```rms
create_object BOAR
{
  number_of_objects        1
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      14
  max_distance_to_players      20
}
```

and this comes in:

```rms
create_object BOAR
{
  number_of_objects        1
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      14
  max_distance_to_players      20
  set_circular_placement
}
```

Smaller faults against fairness are in `create_object STONE`, `create_object GOLD` and `create_object SHEEP`. Say the word, and I go on.

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

---

### 180

> **They ask:** not enough stuff
>
> > *[Map of 15,030 characters, whole in the lesson itself.]*

**Vitruvius:** I take it so: there is too little to live on. Two changes:

**1.** `create_object SHORE_FISH`: The water feeds whoever builds ships. `number_of_objects` was 25 and is now 37. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.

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

### 181

> **They ask:** Can I use this for a small tournament, or is somebody at a disadvantage?
>
> > *[Map of 14,963 characters, whole in the lesson itself.]*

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

### 182

> **They ask:** My brother refuses to play this map again because he "always gets the bad spot".
>
> > *[Map of 15,638 characters, whole in the lesson itself.]*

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

Smaller faults against fairness are in `create_elevation 7`, `create_object DEER`, `create_object STONE` and `create_object FORAGE`. Say the word, and I go on.

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

---

### 183

> **They ask:** I lost again and I blame the map. Am I right?
>
> > *[Map of 17,247 characters, whole in the lesson itself.]*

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

Smaller faults against fairness are in `create_object SHEEP`, `create_object DEER`, `create_object STONE` and `create_object FORAGE`. Say the word, and I go on.

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

---

### 184

> **They ask:** I lost again and I blame the map. Am I right?
>
> > *[Map of 5,485 characters, whole in the lesson itself.]*

**Vitruvius:** Not wholly fair. I can name the cause:

**1.** `create_elevation 7`: without `enable_balanced_elevation` the hills gather in the south, and whoever lives there has them at his door.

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
number_of_clumps 100
set_scale_by_groups
enable_balanced_elevation
}
```

**2.** `create_object STONE`: the distance is measured as a square, so at 19 tiles a place on the diagonal can be 27 tiles away. `set_circular_placement` makes the ring round.

This goes out:

```rms
create_object STONE
{
number_of_objects 3
number_of_groups 2
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 14
max_distance_to_players 19
min_distance_group_placement 6
temp_min_distance_group_placement 6
min_distance_group_placement 4
}
```

and this comes in:

```rms
create_object STONE
{
number_of_objects 3
number_of_groups 2
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 14
max_distance_to_players 19
min_distance_group_placement 6
temp_min_distance_group_placement 6
min_distance_group_placement 4
set_circular_placement
}
```

Smaller faults against fairness are in `create_object GOLD`, `create_object SHEEP`, `create_object FORAGE`, `create_object BOAR` and `create_object DEER`. Say the word, and I go on.

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

---

### 185

> **They ask:** We just want a quiet evening. Calm it down a little.
>
> > *[Map of 6,666 characters, whole in the lesson itself.]*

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

**2.** `create_object GOLD`: More at home, less need to go out early. `number_of_objects` was 7 and is now 8. `set_place_for_every_player` gives it to all alike, so the game stays fair.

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
  number_of_objects          8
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

I chose small steps on purpose. If it is not enough, say "more".

---

### 186

> **They ask:** My friends say this map is unfair. Is it?
>
> > *[Map of 15,367 characters, whole in the lesson itself.]*

**Vitruvius:** It is not quite fair, and that can be shown.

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

Smaller faults against fairness are in `create_object SHEEP`, `create_object DEER`, `create_object STONE` and `create_object FORAGE`. Say the word, and I go on.

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

---

### 187

> **They ask:** My friends say this map is unfair. Is it?
>
> > *[Map of 15,488 characters, whole in the lesson itself.]*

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

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

---

### 188

> **They ask:** one of us always gets a worse start on this map. why
>
> > *[Map of 17,477 characters, whole in the lesson itself.]*

**Vitruvius:** The map leaves too much to luck in some places.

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

Smaller faults against fairness are in `create_object FORAGE` and `create_object STONE`. Say the word, and I go on.

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

---

### 189

> **They ask:** Can I use this for a small tournament, or is somebody at a disadvantage?
>
> > *[Map of 20,399 characters, whole in the lesson itself.]*

**Vitruvius:** Not wholly fair. I can name the cause:

**1.** `create_object GOLD`: it may lie anywhere from 12 to 28 tiles away, so one player may have to go 16 tiles farther than another. I drew the ring tighter, 12 to 16; the distance is measured as a square, so at 16 tiles a place on the diagonal can be 23 tiles away. `set_circular_placement` makes the ring round.

This goes out:

```rms
create_object GOLD
{
  number_of_groups           2
  number_of_objects          7
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    12
  max_distance_to_players    28
  min_distance_group_placement  7
  max_distance_to_other_zones  7
}
```

and this comes in:

```rms
create_object GOLD
{
  number_of_groups           2
  number_of_objects          7
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    12
  max_distance_to_players    16
  min_distance_group_placement  7
  max_distance_to_other_zones  7
  set_circular_placement
}
```

**2.** `create_object STONE`: it may lie anywhere from 14 to 30 tiles away, so one player may have to go 16 tiles farther than another. I drew the ring tighter, 14 to 18; the ring is made round here too.

This goes out:

```rms
create_object STONE
{
  number_of_groups           2
  number_of_objects          5
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    14
  max_distance_to_players    30
  min_distance_group_placement  7
  max_distance_to_other_zones  4
}
```

and this comes in:

```rms
create_object STONE
{
  number_of_groups           2
  number_of_objects          5
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    14
  max_distance_to_players    18
  min_distance_group_placement  7
  max_distance_to_other_zones  4
  set_circular_placement
}
```

**3.** `create_object DEER`: `group_variance 1` throws the dice for each player apart, so one gets more deer than another. I took it out; the ring is made round here too.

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

Smaller faults against fairness are in `create_object FORAGE`, `create_object SHEEP` and `create_object BOAR`. Say the word, and I go on.

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

---

### 190

> **They ask:** I lost again and I blame the map. Am I right?
>
> > *[Map of 15,528 characters, whole in the lesson itself.]*

**Vitruvius:** The map leaves too much to luck in some places.

**1.** `create_object DEER`: `group_variance 1` throws the dice for each player apart, so one gets more deer than another. I took it out; the distance is measured as a square, so at 30 tiles a place on the diagonal can be 42 tiles away. `set_circular_placement` makes the ring round.

This goes out:

```rms
create_object DEER
{
  number_of_objects          10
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
  number_of_objects          10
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
  min_distance_group_placement  3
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
  min_distance_group_placement  3
  max_distance_to_other_zones  7
  set_circular_placement
}
```

Smaller faults against fairness are in `create_elevation 7`, `create_object FORAGE`, `create_object STONE`, `create_object SHEEP` and `create_object BOAR`. Say the word, and I go on.

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

---

[Next page](vague_v1_07.md)
