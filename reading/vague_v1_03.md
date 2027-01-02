# Wishes that do not say what they want: decide, or ask one question, page 3 of 9

### 66

> **They ask:** The start is such a slog. Speed it up.
>
> > *[Map of 19,429 characters, whole in the lesson itself.]*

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
  group_variance             1
  group_placement_radius     3
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    26
}
```

I chose the numbers; they are easily changed. If you meant something else, one word is enough.

---

### 67

> **They ask:** My little brother wants to play with us. Make this gentler for him.
>
> > *[Map of 17,247 characters, whole in the lesson itself.]*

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

**2.** `create_object WOLF`: So they meet soldiers first, not villagers. `min_distance_to_players` was 40 and is now 55. They begin that far away; they may still walk nearer.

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

The numbers are my choice. Play it twice and tell me which one to turn back.

---

### 68

> **They ask:** I can hardly build anything here.
>
> > *[Map of 16,348 characters, whole in the lesson itself.]*

**Vitruvius:** I take it so: the towns need more open ground. Two changes:

**1.** `create_terrain PALM_DESERT`: Fewer trees, more meadow. `land_percent` was 13 and is now 8. It is a share of the whole map, divided among the clumps, and only ground of `DIRT` can become wood.

This goes out:

```rms
create_terrain PALM_DESERT
{
  base_terrain                   DIRT
  spacing_to_other_terrain_types 5
  land_percent                   13
  number_of_clumps               9
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

and this comes in:

```rms
create_terrain PALM_DESERT
{
  base_terrain                   DIRT
  spacing_to_other_terrain_types 5
  land_percent                   8
  number_of_clumps               9
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

**2.** `create_player_lands`: Each town gets more ground of its own. `land_percent` was 30 and is now 39. That is for all players together: with eight, each has an eighth of it.

This goes out:

```rms
create_player_lands
{
  terrain_type  DIRT
  land_percent                     30
  base_size                        14
  border_fuzziness                 15
  clumping_factor                  15
  other_zone_avoidance_distance    10
}
```

and this comes in:

```rms
create_player_lands
{
  terrain_type  DIRT
  land_percent                     39
  base_size                        14
  border_fuzziness                 15
  clumping_factor                  15
  other_zone_avoidance_distance    10
}
```

I chose small steps on purpose. If it is not enough, say "more".

---

### 69

> **They ask:** give my map a good name. its a river with woods on both sides

**Vitruvius:** *Inter Silvas*, "between the woods". Short enough for the list in the lobby, and true to the land. If Latin is too solemn for your friends: *Two Banks*.

---

### 70

> **They ask:** The water looks boring.

**Vitruvius:** Then give it depth. A darker middle makes any lake look like more:

```rms
create_terrain MED_WATER {
  base_terrain WATER
  land_percent 40
  number_of_clumps 10
  spacing_to_other_terrain_types 2
}
```

It belongs in `<TERRAIN_GENERATION>`, and it keeps two tiles from the shore. If your lake is large, do the same once more with `DEEP_WATER` upon `MED_WATER`. If it is still dull, put fish into it: something that moves is worth more than any colour.

---

### 71

> **They ask:** Every time we play this, somebody complains that the others have it better. Can you look?
>
> > *[Map of 12,440 characters, whole in the lesson itself.]*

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

Smaller faults against fairness are in `create_elevation 2`, `create_object DEER`, `create_object STONE` and `create_object FORAGE`. Say the word, and I go on.

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

---

### 72

> **They ask:** It's not fun. Help.
>
> > *[Map of 8,106 characters, whole in the lesson itself.]*

**Vitruvius:** I could change twenty things, and nineteen would be wrong. So one question: what do they miss most, **a gentler start**, **a quicker start** or **food and gold**?

> **They ask:** the gentler start, we have beginners

**Vitruvius:** Then I know where to cut. Two changes:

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

I chose small steps on purpose. If it is not enough, say "more".

---

### 73

> **They ask:** Can I use this for a small tournament, or is somebody at a disadvantage?
>
> > *[Map of 6,595 characters, whole in the lesson itself.]*

**Vitruvius:** Not wholly fair. I can name the cause:

**1.** `create_object GOLD`: it may lie anywhere from 25 to 35 tiles away, so one player may have to go 10 tiles farther than another. I drew the ring tighter, 25 to 29; the distance is measured as a square, so at 29 tiles a place on the diagonal can be 41 tiles away. `set_circular_placement` makes the ring round.

This goes out:

```rms
create_object GOLD
{
  number_of_objects        4
  group_placement_radius      3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      25
  max_distance_to_players      35
  min_distance_group_placement  7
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
  min_distance_to_players      25
  max_distance_to_players      29
  min_distance_group_placement  7
  set_circular_placement
}
```

**2.** `create_object GOLD`: it may lie anywhere from 18 to 26 tiles away, so one player may have to go 8 tiles farther than another. I drew the ring tighter, 18 to 22; the ring is made round here too.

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
  min_distance_group_placement  7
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
  min_distance_group_placement  7
  set_circular_placement
}
```

**3.** `create_object FORAGE`: the ring is made round here too.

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

Smaller faults against fairness are in `create_object STONE`. Say the word, and I go on.

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

---

### 74

> **They ask:** They call my map unfair, and I don't see why. Please help.
>
> > *[Map of 10,211 characters, whole in the lesson itself.]*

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

> **They ask:** Agreed. The complete map, then.

**Vitruvius:** > *[Map of 10,286 characters, whole in the lesson itself.]*

Changed: `create_object GOLD` and `create_object DEER`. Make it ten times and write down how far each player has to his gold. That list will silence your friends, or prove them right.

---

### 75

> **They ask:** Is my map any good?

**Vitruvius:** I cannot see it yet. Paste the whole script, and I shall tell you three things: whether it is sound, whether every player has the same chances, and what I would change first. Flattery is not among them.

---

### 76

> **They ask:** what would you change here?
>
> > *[Map of 12,470 characters, whole in the lesson itself.]*

**Vitruvius:** I could change twenty things, and nineteen would be wrong. So one question: what do they miss most, **a quicker start**, **reasons to fight** or **room to build**?

> **They ask:** room!

**Vitruvius:** Then I know where to cut. Two changes:

**1.** `create_elevation 1`: Fewer slopes to build around. `number_of_clumps` was 24 and is now 12. `number_of_tiles` stays and is divided among them, so each hill is broader now. `set_scale_by_groups` raises the number of hills on larger maps, but not the ground they share.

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

**2.** `create_terrain WOODS`: Nothing grows where the houses should stand. `set_avoid_player_start_areas 12` keeps this wood about 12 tiles from the middle of each player's land. The number behind it works only in the Definitive Edition.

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
  set_avoid_player_start_areas 12
}
```

Try it. If one of these goes too far, tell me which.

---

### 77

> **They ask:** Do whatever you think is best.

**Vitruvius:** Dangerous words to say to a Roman! I accept, with one condition: I need something to be best *for*. Send me the map, or tell me in one sentence who will play and what they enjoy. The rest I decide.

---

### 78

> **They ask:** I'm always poor here.
>
> > *[Map of 18,386 characters, whole in the lesson itself.]*

**Vitruvius:** I take it so: there is too little to live on. Two changes:

**1.** `create_object SHEEP`: More meat at the door. `number_of_objects` was 4 and is now 6. `set_place_for_every_player` gives it to all alike, so the game stays fair.

This goes out:

```rms
create_object SHEEP {
  number_of_objects 4
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 6
  set_circular_placement
  find_closest
  avoid_actor_area 777
}
```

and this comes in:

```rms
create_object SHEEP {
  number_of_objects 6
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 6
  set_circular_placement
  find_closest
  avoid_actor_area 777
}
```

**2.** `create_object SHORE_FISH`: The water feeds whoever builds ships. `number_of_objects` was 19 and is now 28. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.

This goes out:

```rms
create_object SHORE_FISH {
  number_of_objects 19
  temp_min_distance_group_placement 3
  set_gaia_object_only
  set_scaling_to_map_size
}
```

and this comes in:

```rms
create_object SHORE_FISH {
  number_of_objects 28
  temp_min_distance_group_placement 3
  set_gaia_object_only
  set_scaling_to_map_size
}
```

The numbers are my choice. Play it twice and tell me which one to turn back.

---

### 79

> **They ask:** first ten minutes = boring
>
> > *[Map of 11,288 characters, whole in the lesson itself.]*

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

### 80

> **They ask:** Can I use this for a small tournament, or is somebody at a disadvantage?
>
> > *[Map of 12,945 characters, whole in the lesson itself.]*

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

**3.** `create_object BOAR`: the dice are taken out here too.

This goes out:

```rms
create_object BOAR
{
   number_of_objects 3
   group_variance    1
   set_loose_grouping
   set_gaia_object_only
   set_place_for_every_player
   min_distance_to_players    35
   min_distance_group_placement  5
}
```

and this comes in:

```rms
create_object BOAR
{
   number_of_objects 3
   set_loose_grouping
   set_gaia_object_only
   set_place_for_every_player
   min_distance_to_players    35
   min_distance_group_placement  5
}
```

Smaller faults against fairness are in `create_object FORAGE` and `create_object STONE`. Say the word, and I go on.

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

---

### 81

> **They ask:** My friends don't like this map.
>
> > *[Map of 10,301 characters, whole in the lesson itself.]*

**Vitruvius:** I could change twenty things, and nineteen would be wrong. So one question: what do they miss most, **a quicker start**, **reasons to fight** or **food and gold**?

> **They ask:** Nobody attacks, they only build.

**Vitruvius:** Then I know where to cut. Three changes:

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

**3.** `create_object STONE`: Less stone at home means fewer castles to hide in. `number_of_objects` was 5 and is now 4. `set_place_for_every_player` gives it to all alike, so the game stays fair.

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
  number_of_objects          4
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

Try it. If one of these goes too far, tell me which.

---

### 82

> **They ask:** Make it better.
>
> > *[Map of 16,348 characters, whole in the lesson itself.]*

**Vitruvius:** The script runs soundly; what your players felt, it cannot tell me. So one question: what do they miss most, **reasons to fight**, **room to build** or **a quicker start**?

> **They ask:** room!

**Vitruvius:** Then I know where to cut. Two changes:

**1.** `create_terrain PALM_DESERT`: Fewer trees, more meadow. `land_percent` was 13 and is now 8. It is a share of the whole map, divided among the clumps, and only ground of `DIRT` can become wood.

This goes out:

```rms
create_terrain PALM_DESERT
{
  base_terrain                   DIRT
  spacing_to_other_terrain_types 5
  land_percent                   13
  number_of_clumps               9
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

and this comes in:

```rms
create_terrain PALM_DESERT
{
  base_terrain                   DIRT
  spacing_to_other_terrain_types 5
  land_percent                   8
  number_of_clumps               9
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

**2.** `create_player_lands`: Each town gets more ground of its own. `land_percent` was 30 and is now 39. That is for all players together: with eight, each has an eighth of it.

This goes out:

```rms
create_player_lands
{
  terrain_type  DIRT
  land_percent                     30
  base_size                        14
  border_fuzziness                 15
  clumping_factor                  15
  other_zone_avoidance_distance    10
}
```

and this comes in:

```rms
create_player_lands
{
  terrain_type  DIRT
  land_percent                     39
  base_size                        14
  border_fuzziness                 15
  clumping_factor                  15
  other_zone_avoidance_distance    10
}
```

The numbers are my choice. Play it twice and tell me which one to turn back.

---

### 83

> **They ask:** I lost again and I blame the map. Am I right?
>
> > *[Map of 5,395 characters, whole in the lesson itself.]*

**Vitruvius:** It is not quite fair, and that can be shown.

`create_elevation 7`: without `enable_balanced_elevation` the hills gather in the south, and whoever lives there has them at his door.

This goes out:

```rms
create_elevation 7
{
base_terrain GRASS3
number_of_tiles 9999
number_of_clumps 9999
}
```

and this comes in:

```rms
create_elevation 7
{
base_terrain GRASS3
number_of_tiles 9999
number_of_clumps 9999
enable_balanced_elevation
}
```

Smaller faults against fairness are in `create_object SHEEP`, `create_object DEER`, `create_object BOAR`, `create_object FORAGE` and `create_object GOLD` and others. Say the word, and I go on.

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

> **They ask:** Agreed. The complete map, then.

**Vitruvius:** > *[Map of 5,421 characters, whole in the lesson itself.]*

Changed: `create_elevation 7`. Make it ten times and write down how far each player has to his gold. That list will silence your friends, or prove them right.

---

### 84

> **They ask:** We run out of everything too soon.
>
> > *[Map of 5,564 characters, whole in the lesson itself.]*

**Vitruvius:** I take it so: there is too little to live on. Two changes:

**1.** `create_object SHORE_FISH`: The water feeds whoever builds ships. `number_of_objects` was 25 and is now 37. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.

This goes out:

```rms
create_object SHORE_FISH
{
number_of_objects 25
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 4
min_distance_group_placement 3
}
```

and this comes in:

```rms
create_object SHORE_FISH
{
number_of_objects 37
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 4
min_distance_group_placement 3
}
```

**2.** `create_object STONE`: The same piles last longer. `resource_delta 200` changes what each pile holds; the number of piles stays. Look at it in a real game, for a test from the scenario editor does not show it.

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
min_distance_to_players 14
max_distance_to_players 18
min_distance_group_placement 8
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
min_distance_to_players 14
max_distance_to_players 18
min_distance_group_placement 8
resource_delta 200
}
```

Try it. If one of these goes too far, tell me which.

---

### 85

> **They ask:** make it fairer pls
>
> > *[Map of 16,999 characters, whole in the lesson itself.]*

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

Smaller faults against fairness are in `create_object DEER`, `create_object STONE` and `create_object FORAGE`. Say the word, and I go on.

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

---

### 86

> **They ask:** My little brother wants to play with us. Make this gentler for him.
>
> > *[Map of 9,009 characters, whole in the lesson itself.]*

**Vitruvius:** I take it so: more time before trouble comes, and no lack at home. Two changes:

**1.** `create_object FORAGE`: Food without danger. `number_of_objects` was 7 and is now 9. `set_place_for_every_player` gives it to all alike, so the game stays fair.

This goes out:

```rms
create_object FORAGE
{
  number_of_objects 7
  set_tight_grouping
  group_placement_radius 4
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}
```

and this comes in:

```rms
create_object FORAGE
{
  number_of_objects 9
  set_tight_grouping
  group_placement_radius 4
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}
```

**2.** `create_object STONE`: Enough for a castle and some towers. `number_of_objects` was 3 and is now 5. `set_place_for_every_player` gives it to all alike, so the game stays fair.

This goes out:

```rms
create_object STONE /* primary */
{
    number_of_objects          3
    group_placement_radius     3
    set_tight_grouping
    set_gaia_object_only
    set_place_for_every_player
    min_distance_to_players    8
    max_distance_to_players    11
    min_distance_group_placement  7
}
```

and this comes in:

```rms
create_object STONE /* primary */
{
    number_of_objects          5
    group_placement_radius     3
    set_tight_grouping
    set_gaia_object_only
    set_place_for_every_player
    min_distance_to_players    8
    max_distance_to_players    11
    min_distance_group_placement  7
}
```

I chose small steps on purpose. If it is not enough, say "more".

---

### 87

> **They ask:** too stressful for my dad, can you soften it
>
> > *[Map of 5,372 characters, whole in the lesson itself.]*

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

The numbers are my choice. Play it twice and tell me which one to turn back.

---

### 88

> **They ask:** Is this map fair? Be honest.
>
> > *[Map of 4,711 characters, whole in the lesson itself.]*

**Vitruvius:** It is not quite fair, and that can be shown.

`create_elevation 6`: without `enable_balanced_elevation` the hills gather in the south, and whoever lives there has them at his door.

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
  number_of_clumps 10
  set_scale_by_size
  set_scale_by_groups
  enable_balanced_elevation
}
```

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

---

### 89

> **They ask:** They call my map unfair, and I don't see why. Please help.
>
> > *[Map of 13,493 characters, whole in the lesson itself.]*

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

### 90

> **They ask:** what would you change here?
>
> > *[Map of 16,543 characters, whole in the lesson itself.]*

**Vitruvius:** The script runs soundly; what your players felt, it cannot tell me. So one question: what do they miss most, **food and gold**, **room to build** or **a gentler start**?

> **They ask:** It is too hard at the start, two of us are new.

**Vitruvius:** Then I know where to cut. Two changes:

**1.** `create_object GOLD`: More at home, less need to go out early. `number_of_objects` was 6 and is now 8. `set_place_for_every_player` gives it to all alike, so the game stays fair.

This goes out:

```rms
create_object GOLD {
  number_of_objects 6
  group_placement_radius 2
  set_tight_grouping
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 8
  find_closest
  min_distance_group_placement 2
  avoid_forest_zone 3
  actor_area 904
  actor_area_radius 7
  avoid_actor_area 901
  avoid_actor_area 902
  avoid_actor_area 903
}
```

and this comes in:

```rms
create_object GOLD {
  number_of_objects 8
  group_placement_radius 2
  set_tight_grouping
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 8
  find_closest
  min_distance_group_placement 2
  avoid_forest_zone 3
  actor_area 904
  actor_area_radius 7
  avoid_actor_area 901
  avoid_actor_area 902
  avoid_actor_area 903
}
```

**2.** `create_object STONE`: Enough for a castle and some towers. `number_of_objects` was 6 and is now 7. `set_place_for_every_player` gives it to all alike, so the game stays fair.

This goes out:

```rms
create_object STONE {
  number_of_objects 6
  group_placement_radius 2
  set_tight_grouping
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 8
  find_closest
  min_distance_group_placement 2
  avoid_forest_zone 3
  actor_area 903
  actor_area_radius 7
  avoid_actor_area 901
  avoid_actor_area 902
}
```

and this comes in:

```rms
create_object STONE {
  number_of_objects 7
  group_placement_radius 2
  set_tight_grouping
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 8
  find_closest
  min_distance_group_placement 2
  avoid_forest_zone 3
  actor_area 903
  actor_area_radius 7
  avoid_actor_area 901
  avoid_actor_area 902
}
```

I chose small steps on purpose. If it is not enough, say "more".

---

### 91

> **They ask:** Delete everything useless from my map.

**Vitruvius:** Send it to me, and I shall make a list first. I cut only after you have seen it.

In a map script the quietest line can carry the most: without `accumulate_connections` a river may vanish, and a `#const` that looks idle may be needed a thousand lines below. What nothing uses, I can find. What you no longer want, only you know.

---

### 92

> **They ask:** what would you change here?
>
> > *[Map of 10,955 characters, whole in the lesson itself.]*

**Vitruvius:** The script runs soundly; what your players felt, it cannot tell me. So one question: what do they miss most, **a wilder land**, **a gentler start** or **a quicker start**?

> **They ask:** It looks dull, like an empty field.

**Vitruvius:** Then I know where to cut. Two changes:

**1.** `create_terrain FOREST`: More wood hides an army and narrows the ways. `land_percent` was 20 and is now 30. It is a share of the whole map, divided among the clumps, and only ground of `DIRT` can become wood.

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

The numbers are my choice. Play it twice and tell me which one to turn back.

---

### 93

> **They ask:** My villagers walk more than they work.
>
> > *[Map of 12,676 characters, whole in the lesson itself.]*

**Vitruvius:** I take it so: what one needs early lies too far away, or is too little. Two changes:

**1.** `create_object FORAGE`: More food at the start. `number_of_objects` was 6 and is now 8. `set_place_for_every_player` gives it to all alike, so the game stays fair.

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
  number_of_objects 8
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

**2.** `create_object DEER`: The hunters are back sooner. The ring was 20 to 24 tiles and is now 17 to 21. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

This goes out:

```rms
create_object DEER
{
  number_of_objects 4
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 20
  max_distance_to_players 24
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
  min_distance_to_players 17
  max_distance_to_players 21
}
```

I chose the numbers; they are easily changed. If you meant something else, one word is enough.

---

### 94

> **They ask:** My friends say this map is unfair. Is it?
>
> > *[Map of 16,350 characters, whole in the lesson itself.]*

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

**3.** `create_elevation 5`: without `enable_balanced_elevation` the hills gather in the south, and whoever lives there has them at his door.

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
create_elevation        5
{
  base_terrain                  GRASS
  number_of_clumps     15
  number_of_tiles     3500
  set_scale_by_groups
  set_scale_by_size
  enable_balanced_elevation
}
```

Smaller faults against fairness are in `create_object DEER`, `create_object STONE` and `create_object FORAGE`. Say the word, and I go on.

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

---

### 95

> **They ask:** Improve my map please.
>
> > *[Map of 14,702 characters, whole in the lesson itself.]*

**Vitruvius:** I can read the map, but not the faces at your table. So one question: what do they miss most, **food and gold**, **a wilder land** or **reasons to fight**?

One thing I can mend without asking. The hills lean to the south, and `enable_balanced_elevation` cures most of that:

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
  number_of_clumps 32
  set_scale_by_groups
  enable_balanced_elevation
}
```

> **They ask:** We always run dry.

**Vitruvius:** Then I know where to cut. Two changes:

**1.** `create_object FORAGE`: A longer table in the first age. `number_of_objects` was 6 and is now 9. `set_place_for_every_player` gives it to all alike, so the game stays fair.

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

I chose small steps on purpose. If it is not enough, say "more".

---

### 96

> **They ask:** spice it up a bit
>
> > *[Map of 10,635 characters, whole in the lesson itself.]*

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

**2.** `create_object STONE`: Less stone at home means fewer castles to hide in. `number_of_objects` was 5 and is now 4. `set_place_for_every_player` gives it to all alike, so the game stays fair.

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
  number_of_objects          4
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

Try it. If one of these goes too far, tell me which.

---

### 97

> **They ask:** Is this map fair? Be honest.
>
> > *[Map of 12,109 characters, whole in the lesson itself.]*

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

Smaller faults against fairness are in `create_object DEER`, `create_object STONE` and `create_object FORAGE`. Say the word, and I go on.

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

> **They ask:** Agreed. The complete map, then.

**Vitruvius:** > *[Map of 12,159 characters, whole in the lesson itself.]*

Changed: `create_object GOLD`. Make it ten times and write down how far each player has to his gold. That list will silence your friends, or prove them right.

---

### 98

> **They ask:** Make it better.
>
> > *[Map of 17,782 characters, whole in the lesson itself.]*

**Vitruvius:** I can read the map, but not the faces at your table. So one question: what do they miss most, **a quicker start**, **reasons to fight** or **a gentler start**?

> **They ask:** The start takes too long.

**Vitruvius:** Then I know where to cut. Two changes:

**1.** `create_object DEER`: The hunters are back sooner. The ring was 14 to 30 tiles and is now 11 to 27. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

This goes out:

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

and this comes in:

```rms
create_object DEER
{
  number_of_objects          4
  group_placement_radius     3
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    11
  max_distance_to_players    27
}
```

**2.** `create_object FORAGE`: The mill stands near the town. The ring was 10 to 12 tiles and is now 6 to 8.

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

I chose the numbers; they are easily changed. If you meant something else, one word is enough.

---

### 99

> **They ask:** It feels cramped.
>
> > *[Map of 5,216 characters, whole in the lesson itself.]*

**Vitruvius:** I take it so: the towns need more open ground. Two changes:

**1.** `create_terrain FOREST`: Fewer trees, more meadow. `land_percent` was 8 and is now 6. It is a share of the whole map, divided among the clumps, and only ground of `GRASS` can become wood.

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

**2.** `create_player_lands`: Each town gets more ground of its own. `land_percent` was 10 and is now 20. That is for all players together: with eight, each has an eighth of it.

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

The numbers are my choice. Play it twice and tell me which one to turn back.

---

### 100

> **They ask:** Is this map fair? Be honest.
>
> > *[Map of 14,732 characters, whole in the lesson itself.]*

**Vitruvius:** It is not quite fair, and that can be shown.

`create_elevation 7`: without `enable_balanced_elevation` the hills gather in the south, and whoever lives there has them at his door.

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

This is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.

---

[Next page](vague_v1_04.md)
