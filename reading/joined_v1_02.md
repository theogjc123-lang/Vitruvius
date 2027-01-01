# Pieces that work together: guards, islands, prizes, whole maps, page 2 of 9

### 57

> **They ask:** How do I make a fair water map with one ring of land shared by all the players, with an island in the middle?

**Vitruvius:** Under `<LAND_GENERATION>`:

```rms
base_terrain WATER

create_player_lands {
  terrain_type GRASS3
  land_percent 45
  base_size 9
  left_border 8
  right_border 8
  top_border 8
  bottom_border 8
  circle_radius 36 0
  clumping_factor 15
  zone 1
  other_zone_avoidance_distance 12
}

create_land {
  terrain_type GRASS2
  land_percent 6
  base_size 5
  land_position 50 50
  zone 2
  land_id 21
  other_zone_avoidance_distance 12
}
```

- `zone 1` is the same for all players, so their lands grow together. The middle has `zone 2` and stays apart.
- `other_zone_avoidance_distance 12` stops the growth 12 tiles before a land of another zone. Every land must have this line, or it does not hold.
- `circle_radius 36 0` sets all players at the same distance from the middle. That, and the same size for all, is what makes it fair.
- `land_id 21` is the name by which you place objects on this island later.

Untested in the game. On a small map with many players, lower the gap or the islands will be thin.

---

### 58

> **They ask:** Check these lands, please.
>
> ```rms
> base_terrain WATER
>
> create_player_lands {
>   terrain_type SNOW
>   land_percent 55
>   base_size 10
>   left_border 5
>   right_border 5
>   top_border 5
>   bottom_border 5
>   circle_radius 36 0
>   clumping_factor 15
>   zone 1
>   other_zone_avoidance_distance 9
> }
> ```

**Vitruvius:** `zone 1` stands on the lands of the players. The same zone for all means that their lands may grow together, so you get one continent and not islands.

Take the line out. With no zone written, each player has his own.

```rms
base_terrain WATER

create_player_lands {
  terrain_type SNOW
  land_percent 55
  base_size 10
  left_border 5
  right_border 5
  top_border 5
  bottom_border 5
  circle_radius 36 0
  clumping_factor 15
  other_zone_avoidance_distance 9
}
```

Everything else was sound, and I left it alone.

---

### 59

> **They ask:** I want a complete map with green land: stone mines guarded by wolves and a lumber camp with villagers at the nearest wood for each player.

**Vitruvius:** Here it is, complete.

- **The guards:** one wolf for each mine, bound to it by the area 1201.
- **The camps:** `place_on_forest_zone` and `find_closest` together put the lumber camp at the nearest wood.

> *[Map of 4,763 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: CM_Atoll, STARDOM, SYNC_Oasis and WiC_Team Migration_v2. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 60

> **They ask:** Look over this block before I use it.
>
> ```rms
> create_object RELIC {
>   number_of_objects 6
>   set_gaia_object_only
>   min_distance_to_players 35
>   temp_min_distance_group_placement 32
>   actor_area 1201
>   actor_area_radius 5
> }
>
> create_object KNIGHT {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_gaia_unconvertible
>   actor_area_to_place_in 1201
>   temp_min_distance_group_placement 20
> }
>
> create_object CROSSBOWMAN {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_gaia_unconvertible
>   actor_area_to_place_in 1201
>   temp_min_distance_group_placement 20
> }
> ```

**Vitruvius:** The relic belongs to no player, so its area is a common one. Objects with `set_place_for_every_player` do not belong in a common area: the guide warns against it, and you cannot count on where they will stand.

Take `set_place_for_every_player` out of the guards.

```rms
create_object RELIC {
  number_of_objects 6
  set_gaia_object_only
  min_distance_to_players 35
  temp_min_distance_group_placement 32
  actor_area 1201
  actor_area_radius 5
}

create_object KNIGHT {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 1201
  temp_min_distance_group_placement 20
}

create_object CROSSBOWMAN {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 1201
  temp_min_distance_group_placement 20
}
```

Everything else was sound, and I left it alone.

---

### 61

> **They ask:** I want a complete map with green land: stone mines guarded by long swordsmen and archers.

**Vitruvius:** Here it is, complete.

- **The guards:** two long swordsmen and one archer for each mine, bound to it by the area 4400.

> *[Map of 5,239 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: EGC_Migration_Plus, SYNC_Two_Rivers, WSVG_nC@Decentring and ZN@PerfectForest. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 62

> **They ask:** Make 7 neutral stone mines, each with one knight and one crossbowman around it, so that nobody takes one for free.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object STONE {
  number_of_objects 5
  number_of_groups 7
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 30
  temp_min_distance_group_placement 45
  actor_area 1201
  actor_area_radius 5
}

create_object KNIGHT {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 1201
  temp_min_distance_group_placement 20
}

create_object CROSSBOWMAN {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 1201
  temp_min_distance_group_placement 20
}
```

- **The treasure first.** 7 mines of 5 stone, 45 tiles from each other and at least 30 from the players. Each is the middle of an area with the number 1201, 5 tiles wide on every side.
- **The guards after it.** `actor_area_to_place_in 1201` lets them stand only inside such an area: one knight and one crossbowman for each treasure. Each block gives one guard to a camp.
- **Why 9320 is not too many.** Guards of one block keep 20 tiles apart. An area is only 10 tiles from side to side, so a second one of the same block finds no room there, and when every camp has its guard, the rest are not placed.
- **`set_gaia_unconvertible`** makes them enemies of everyone. Without it they join whoever finds them first. It must stand after `set_gaia_object_only`.

The order matters: nothing may stand in the file between the treasure and its guards that could take their places. On a small map fewer camps may fit than you ask for. Untested in the game.

---

### 63

> **They ask:** I want an island for each player and a neutral one in the middle. How do I lay out the lands?

**Vitruvius:** Under `<LAND_GENERATION>`:

```rms
base_terrain WATER

create_player_lands {
  terrain_type SNOW
  land_percent 40
  base_size 12
  left_border 7
  right_border 7
  top_border 7
  bottom_border 7
  circle_radius 34 0
  clumping_factor 15
  other_zone_avoidance_distance 9
}

create_land {
  terrain_type DIRT
  land_percent 5
  base_size 5
  land_position 50 50
  zone 2
  land_id 77
  other_zone_avoidance_distance 9
}
```

- The players have no `zone` of theirs written, so each has his own. The middle land has `zone 2`, which no player has.
- `other_zone_avoidance_distance 9` stops the growth 9 tiles before a land of another zone. Every land must have this line, or it does not hold.
- `circle_radius 34 0` sets all players at the same distance from the middle. That, and the same size for all, is what makes it fair.
- `land_id 77` is the name by which you place objects on this island later.

Untested in the game. On a small map with many players, lower the gap or the islands will be thin.

---

### 64

> **They ask:** Guard each relic: one watch tower and one spearman. There should be 7 of them on the map.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object RELIC {
  number_of_objects 7
  set_gaia_object_only
  min_distance_to_players 30
  temp_min_distance_group_placement 32
  actor_area 4400
  actor_area_radius 5
}

create_object WATCH_TOWER {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 4400
  temp_min_distance_group_placement 22
}

create_object SPEARMAN {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 4400
  temp_min_distance_group_placement 22
}
```

- **The treasure first.** 7 relics, 32 tiles from each other and at least 30 from the players. Each is the middle of an area with the number 4400, 5 tiles wide on every side.
- **The guards after it.** `actor_area_to_place_in 4400` lets them stand only inside such an area: one watch tower and one spearman for each treasure. Each block gives one guard to a camp.
- **Why 9320 is not too many.** Guards of one block keep 22 tiles apart. An area is only 10 tiles from side to side, so a second one of the same block finds no room there, and when every camp has its guard, the rest are not placed.
- **`set_gaia_unconvertible`** makes them enemies of everyone. Without it they join whoever finds them first. It must stand after `set_gaia_object_only`.

The order matters: nothing may stand in the file between the treasure and its guards that could take their places. On a small map fewer camps may fit than you ask for. Untested in the game.

---

### 65

> **They ask:** Relics: `temp_min_distance_group_placement 44`, `actor_area_radius 7`. What spacing do I give the guards so that no relic stays bare and none gets two from one block?

**Vitruvius:** More than 14, and at most 30.

- **More than 14:** the area reaches 7 tiles on each side, so it is 14 tiles across. Guards farther apart than that cannot both stand in it. (Measured from corner to corner it is a little more, so do not go close to 14.)
- **At most 30:** two relics are 44 tiles apart or more, and each guard may stand up to 7 tiles to the wrong side. 44 less 7 less 7 is 30. Above that, a guard at one relic can keep the next relic from getting one.

I would take 23. This is reckoning on the rules of the guide, not a measurement in the game.

---

### 66

> **They ask:** A whole script, please: green islands: an island for each player, fish in the sea, relics guarded by knights and crossbowmen and some hills.

**Vitruvius:** Finished, from the first section to the last line.

- **The lands:** No `zone` is written. That is the secret: each player then has a zone of his own, and lands of different zones keep apart.
- **The guards:** one knight and one crossbowman for each relic, bound to it by the area 1234.

> *[Map of 4,391 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: EMIGRATION, SYNC_Baltic and SYNC_Migration. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 67

> **They ask:** Look over this block before I use it.
>
> ```rms
> create_object RELIC {
>   number_of_objects 5
>   set_gaia_object_only
>   min_distance_to_players 35
>   temp_min_distance_group_placement 45
>   actor_area 1234
>   actor_area_radius 4
> }
>
> create_object WOLF {
>   number_of_objects 9320
>   set_gaia_object_only
>   actor_area_to_place_in 1234
>   temp_min_distance_group_placement 55
> }
>
> create_object WOLF {
>   number_of_objects 9320
>   set_gaia_object_only
>   actor_area_to_place_in 1234
>   temp_min_distance_group_placement 55
> }
>
> create_object WOLF {
>   number_of_objects 9320
>   set_gaia_object_only
>   actor_area_to_place_in 1234
>   temp_min_distance_group_placement 55
> }
> ```

**Vitruvius:** The guards of one block keep 55 tiles apart, but the treasures may be only 45 tiles from each other. When one has its guard, its neighbour is too near to get another, and stays bare.

Lower it to 20: more than the 8 tiles across one area, and no more than 45 less 8.

```rms
create_object RELIC {
  number_of_objects 5
  set_gaia_object_only
  min_distance_to_players 35
  temp_min_distance_group_placement 45
  actor_area 1234
  actor_area_radius 4
}

create_object WOLF {
  number_of_objects 9320
  set_gaia_object_only
  actor_area_to_place_in 1234
  temp_min_distance_group_placement 20
}

create_object WOLF {
  number_of_objects 9320
  set_gaia_object_only
  actor_area_to_place_in 1234
  temp_min_distance_group_placement 20
}

create_object WOLF {
  number_of_objects 9320
  set_gaia_object_only
  actor_area_to_place_in 1234
  temp_min_distance_group_placement 20
}
```

Everything else was sound, and I left it alone.

---

### 68

> **They ask:** The relics on this map are too easy to take. Put one wolf beside each. Give me the whole file.
>
> > *[Map of 5,002 characters, whole in the lesson itself.]*

**Vitruvius:** - The relics come first, and each makes an area 1234, 5 tiles on every side.
- After them stand the guards, one wolf for each relic, bound to that area by `actor_area_to_place_in 1234`.
- I set the relics 30 tiles apart, where they had 25, so that the camps do not run into each other.

The whole map:

> *[Map of 5,183 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it.

---

### 69

> **They ask:** How do I put one knight and one crossbowman beside each neutral gold mine?

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object GOLD {
  number_of_objects 5
  number_of_groups 6
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 40
  temp_min_distance_group_placement 40
  actor_area 1201
  actor_area_radius 5
}

create_object KNIGHT {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 1201
  temp_min_distance_group_placement 22
}

create_object CROSSBOWMAN {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 1201
  temp_min_distance_group_placement 22
}
```

- **The treasure first.** 6 mines of 5 gold, 40 tiles from each other and at least 40 from the players. Each is the middle of an area with the number 1201, 5 tiles wide on every side.
- **The guards after it.** `actor_area_to_place_in 1201` lets them stand only inside such an area: one knight and one crossbowman for each treasure. Each block gives one guard to a camp.
- **Why 9320 is not too many.** Guards of one block keep 22 tiles apart. An area is only 10 tiles from side to side, so a second one of the same block finds no room there, and when every camp has its guard, the rest are not placed.
- **`set_gaia_unconvertible`** makes them enemies of everyone. Without it they join whoever finds them first. It must stand after `set_gaia_object_only`.

The order matters: nothing may stand in the file between the treasure and its guards that could take their places. On a small map fewer camps may fit than you ask for. Untested in the game.

---

### 70

> **They ask:** How do I make a fair water map with one island for each team?

**Vitruvius:** Under `<LAND_GENERATION>`:

```rms
base_terrain WATER

create_player_lands {
  terrain_type DIRT
  land_percent 45
  base_size 10
  left_border 5
  right_border 5
  top_border 5
  bottom_border 5
  clumping_factor 15
  set_zone_by_team
  other_zone_avoidance_distance 7
}
```

- `set_zone_by_team` gives allies the same zone, so their lands may touch. Enemies have another zone and stay apart.
- `other_zone_avoidance_distance 7` stops the growth 7 tiles before a land of another zone.

Untested in the game. On a small map with many players, lower the gap or the islands will be thin.

---

### 71

> **They ask:** The relics on this map are too easy to take. Put three wolves beside each. Only the part that changes.
>
> > *[Map of 6,385 characters, whole in the lesson itself.]*

**Vitruvius:** This block goes out:

```rms
create_object RELIC
{
number_of_objects 5
temp_min_distance_group_placement 25
min_distance_to_players 20
min_distance_group_placement 8
}
```

These go in, at the same place:

```rms
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 20
  set_gaia_object_only
  temp_min_distance_group_placement 30
  actor_area 1234
  actor_area_radius 5
}

create_object WOLF {
  number_of_objects 9320
  set_gaia_object_only
  actor_area_to_place_in 1234
  temp_min_distance_group_placement 16
}

create_object WOLF {
  number_of_objects 9320
  set_gaia_object_only
  actor_area_to_place_in 1234
  temp_min_distance_group_placement 16
}

create_object WOLF {
  number_of_objects 9320
  set_gaia_object_only
  actor_area_to_place_in 1234
  temp_min_distance_group_placement 16
}
```

- The relics come first, and each makes an area 1234, 5 tiles on every side.
- After them stand the guards, three wolves for each relic, bound to that area by `actor_area_to_place_in 1234`.
- Your relics had `min_distance_group_placement 8`. That holds off every later object too, so the guards could never have come near. I made it `temp_min_distance_group_placement 30`, which holds for the relics alone. I have read it, not played it.

---

### 72

> **They ask:** The relics on this map are too easy to take. Put three wolves beside each. Give me the whole file.
>
> > *[Map of 5,828 characters, whole in the lesson itself.]*

**Vitruvius:** - The relics come first, and each makes an area 1234, 4 tiles on every side.
- After them stand the guards, three wolves for each relic, bound to that area by `actor_area_to_place_in 1234`.
- Your relics had `min_distance_group_placement 5`. That holds off every later object too, so the guards could never have come near. I made it `temp_min_distance_group_placement 30`, which holds for the relics alone.

The whole map:

> *[Map of 6,289 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it.

---

### 73

> **They ask:** I want a complete map with green islands: one island for each team, fish in the sea, gold mines guarded by knights and crossbowmen and some hills.

**Vitruvius:** Here it is, complete.

- **The lands:** `set_zone_by_team` gives allies the same zone, so their lands may touch. Enemies have another zone and stay apart.
- **The guards:** one knight and one crossbowman for each mine, bound to it by the area 5150.

> *[Map of 4,791 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: EGC_Steppe, RIVER_PIRATES and SYNC_Golden_Crater. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 74

> **They ask:** Give me the lands for this: an island for each player. And tell me why it works.

**Vitruvius:** Under `<LAND_GENERATION>`:

```rms
base_terrain WATER

create_player_lands {
  terrain_type DESERT
  land_percent 50
  base_size 10
  left_border 7
  right_border 7
  top_border 7
  bottom_border 7
  circle_radius 36 0
  clumping_factor 15
  other_zone_avoidance_distance 8
}
```

- No `zone` is written. That is the secret: each player then has a zone of his own, and lands of different zones keep apart.
- `other_zone_avoidance_distance 8` stops the growth 8 tiles before a land of another zone.
- `circle_radius 36 0` sets all players at the same distance from the middle. That, and the same size for all, is what makes it fair.

Untested in the game. On a small map with many players, lower the gap or the islands will be thin.

---

### 75

> **They ask:** The relics on this map are too easy to take. Put one spearman and one archer beside each. Only the part that changes.
>
> > *[Map of 6,687 characters, whole in the lesson itself.]*

**Vitruvius:** This block goes out:

```rms
create_object RELIC
{
   number_of_objects            5
   min_distance_to_players     25
   temp_min_distance_group_placement 20
}
```

These go in, at the same place:

```rms
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 25
  set_gaia_object_only
  temp_min_distance_group_placement 30
  actor_area 1234
  actor_area_radius 5
}

create_object SPEARMAN {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 1234
  temp_min_distance_group_placement 20
}

create_object ARCHER {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 1234
  temp_min_distance_group_placement 20
}
```

- The relics come first, and each makes an area 1234, 5 tiles on every side.
- After them stand the guards, one spearman and one archer for each relic, bound to that area by `actor_area_to_place_in 1234`.
- I set the relics 30 tiles apart, where they had 20, so that the camps do not run into each other.
- `set_gaia_unconvertible` keeps them enemies of everyone. Without it they would join the first player who finds them. I have read it, not played it.

---

### 76

> **They ask:** I want a complete map with green land: relics guarded by watch towers and spearmen and some hills.

**Vitruvius:** Every section is there.

- **The guards:** one watch tower and one spearman for each relic, bound to it by the area 3050.

> *[Map of 4,407 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: Anatolia_v4, SYNC_Golden_Hill, SYNC_Migration and SYNC_Yucatan. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 77

> **They ask:** My guarded treasures do not come out right. What is wrong?
>
> ```rms
> create_object GOLD {
>   number_of_objects 7
>   number_of_groups 6
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 30
>   temp_min_distance_group_placement 35
>   actor_area 6060
>   actor_area_radius 5
> }
>
> create_object CROSSBOWMAN {
>   number_of_objects 9320
>   set_gaia_object_only
>   actor_area_to_place_in 6060
>   temp_min_distance_group_placement 20
> }
>
> create_object CROSSBOWMAN {
>   number_of_objects 9320
>   set_gaia_object_only
>   actor_area_to_place_in 6060
>   temp_min_distance_group_placement 20
> }
>
> create_object SPEARMAN {
>   number_of_objects 9320
>   set_gaia_object_only
>   actor_area_to_place_in 6060
>   temp_min_distance_group_placement 20
> }
> ```

**Vitruvius:** These guards guard nothing: soldiers of Gaia join the first player who finds them, and he gets the men and the treasure.

Add `set_gaia_unconvertible` after `set_gaia_object_only`.

```rms
create_object GOLD {
  number_of_objects 7
  number_of_groups 6
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 30
  temp_min_distance_group_placement 35
  actor_area 6060
  actor_area_radius 5
}

create_object CROSSBOWMAN {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 6060
  temp_min_distance_group_placement 20
}

create_object CROSSBOWMAN {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 6060
  temp_min_distance_group_placement 20
}

create_object SPEARMAN {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 6060
  temp_min_distance_group_placement 20
}
```

Everything else was sound, and I left it alone.

---

### 78

> **They ask:** Build this for me, finished and ready to paste: green islands: an island for each player, fish in the sea and some hills.

**Vitruvius:** Here it is, complete.

- **The lands:** No `zone` is written. That is the secret: each player then has a zone of his own, and lands of different zones keep apart.

> *[Map of 3,788 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: SYNC_Two_Rivers, SY_Hippo's_Belly and SY_Wet Web. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 79

> **They ask:** The relics on this map are too easy to take. Put one knight beside each. Only the part that changes.
>
> > *[Map of 4,733 characters, whole in the lesson itself.]*

**Vitruvius:** This block goes out:

```rms
create_object RELIC
{
   number_of_objects            5
   temp_min_distance_group_placement 35
}
```

These go in, at the same place:

```rms
create_object RELIC {
  number_of_objects 5
  set_gaia_object_only
  temp_min_distance_group_placement 35
  actor_area 1234
  actor_area_radius 5
}

create_object KNIGHT {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 1234
  temp_min_distance_group_placement 22
}
```

- The relics come first, and each makes an area 1234, 5 tiles on every side.
- After them stand the guards, one knight for each relic, bound to that area by `actor_area_to_place_in 1234`.
- `set_gaia_unconvertible` keeps them enemies of everyone. Without it they would join the first player who finds them. I have read it, not played it.

---

### 80

> **They ask:** A whole script, please: green land: relics guarded by jaguars.

**Vitruvius:** Every section is there.

- **The guards:** two jaguars for each relic, bound to it by the area 3050.

> *[Map of 4,375 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: SYNC_Fortress, SYNC_Ghost_Lake, WiC_El_Dorado_v4 and ZN@WaterWars. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 81

> **They ask:** These should be islands, but something is wrong. What?
>
> ```rms
> base_terrain WATER
>
> create_player_lands {
>   terrain_type SNOW
>   land_percent 35
>   base_size 10
>   left_border 8
>   right_border 8
>   top_border 8
>   bottom_border 8
>   circle_radius 36 0
>   clumping_factor 15
>   zone 1
>   other_zone_avoidance_distance 9
> }
>
> create_land {
>   terrain_type GRASS
>   land_percent 6
>   base_size 5
>   land_position 50 50
>   zone 2
>   land_id 21
> }
> ```

**Vitruvius:** One of the neutral lands has no `other_zone_avoidance_distance`. Both lands must have it, or nothing keeps them apart, and the coasts may touch.

Give it `other_zone_avoidance_distance 9` like the others.

```rms
base_terrain WATER

create_player_lands {
  terrain_type SNOW
  land_percent 35
  base_size 10
  left_border 8
  right_border 8
  top_border 8
  bottom_border 8
  circle_radius 36 0
  clumping_factor 15
  zone 1
  other_zone_avoidance_distance 9
}

create_land {
  terrain_type GRASS
  land_percent 6
  base_size 5
  land_position 50 50
  zone 2
  land_id 21
  other_zone_avoidance_distance 9
}
```

Everything else was sound, and I left it alone.

---

### 82

> **They ask:** I want a complete map with dry land: relics guarded by watch towers and some hills.

**Vitruvius:** Every section is there.

- **The guards:** one watch tower for each relic, bound to it by the area 1234.

> *[Map of 4,223 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: SYNC_Windmill, WSVG_nC@Decentring, WiC_Ancient Lake_v4 and ZN@Canberra. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 83

> **They ask:** Write the land section for one ring of land shared by all the players, with an island in the middle. The gap between them: 10 tiles.

**Vitruvius:** Under `<LAND_GENERATION>`:

```rms
base_terrain WATER

create_player_lands {
  terrain_type GRASS3
  land_percent 40
  base_size 9
  left_border 8
  right_border 8
  top_border 8
  bottom_border 8
  circle_radius 36 0
  clumping_factor 15
  zone 1
  other_zone_avoidance_distance 10
}

create_land {
  terrain_type GRASS
  land_percent 5
  base_size 5
  land_position 50 50
  zone 2
  land_id 13
  other_zone_avoidance_distance 10
}
```

- `zone 1` is the same for all players, so their lands grow together. The middle has `zone 2` and stays apart.
- `other_zone_avoidance_distance 10` stops the growth 10 tiles before a land of another zone. Every land must have this line, or it does not hold.
- `circle_radius 36 0` sets all players at the same distance from the middle. That, and the same size for all, is what makes it fair.
- `land_id 13` is the name by which you place objects on this island later.

Untested in the game. On a small map with many players, lower the gap or the islands will be thin.

---

### 84

> **They ask:** Find the fault in my land section.
>
> ```rms
> base_terrain WATER
>
> create_player_lands {
>   terrain_type DIRT
>   land_percent 45
>   base_size 9
>   left_border 7
>   right_border 7
>   top_border 7
>   bottom_border 7
>   circle_radius 34 0
>   clumping_factor 15
>   zone 1
>   other_zone_avoidance_distance 8
> }
>
> create_land {
>   terrain_type GRASS
>   land_percent 5
>   base_size 5
>   land_position 50 50
>   zone 2
>   land_id 40
> }
> ```

**Vitruvius:** One of the neutral lands has no `other_zone_avoidance_distance`. Both lands must have it, or nothing keeps them apart, and the coasts may touch.

Give it `other_zone_avoidance_distance 8` like the others.

```rms
base_terrain WATER

create_player_lands {
  terrain_type DIRT
  land_percent 45
  base_size 9
  left_border 7
  right_border 7
  top_border 7
  bottom_border 7
  circle_radius 34 0
  clumping_factor 15
  zone 1
  other_zone_avoidance_distance 8
}

create_land {
  terrain_type GRASS
  land_percent 5
  base_size 5
  land_position 50 50
  zone 2
  land_id 40
  other_zone_avoidance_distance 8
}
```

Everything else was sound, and I left it alone.

---

### 85

> **They ask:** I want a complete map with dry islands: an island for each player, fish in the sea, relics guarded by watch towers and some hills.

**Vitruvius:** Finished, from the first section to the last line.

- **The lands:** No `zone` is written. That is the secret: each player then has a zone of his own, and lands of different zones keep apart.
- **The guards:** one watch tower for each relic, bound to it by the area 5150.

> *[Map of 4,525 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: BIGFOOT, POPPYFIELD and SYNC_Arena. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 86

> **They ask:** Make me a whole map: snowy islands: one island for each team, fish in the sea and relics guarded by watch towers.

**Vitruvius:** Dictum, factum. The whole map:

- **The lands:** `set_zone_by_team` gives allies the same zone, so their lands may touch. Enemies have another zone and stay apart.
- **The guards:** one watch tower for each relic, bound to it by the area 7300.

> *[Map of 4,919 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: SYNC_Baltic, WiC_TreasureIslands_v5 and ZN@PerfectForest. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 87

> **They ask:** Let one long swordsman and one archer guard the relics of this map. Give me the whole file.
>
> > *[Map of 5,565 characters, whole in the lesson itself.]*

**Vitruvius:** - The relics come first, and each makes an area 1234, 5 tiles on every side.
- After them stand the guards, one long swordsman and one archer for each relic, bound to that area by `actor_area_to_place_in 1234`.
- I set the relics 30 tiles apart, where they had 20, so that the camps do not run into each other.
- `set_gaia_unconvertible` keeps them enemies of everyone. Without it they would join the first player who finds them.

The whole map:

> *[Map of 5,947 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it.

---

### 88

> **They ask:** Make 5 neutral stone mines, each with one wolf around it, so that nobody takes one for free.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object STONE {
  number_of_objects 7
  number_of_groups 5
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 30
  temp_min_distance_group_placement 42
  actor_area 2100
  actor_area_radius 6
}

create_object WOLF {
  number_of_objects 9320
  set_gaia_object_only
  actor_area_to_place_in 2100
  temp_min_distance_group_placement 20
}
```

- **The treasure first.** 5 mines of 7 stone, 42 tiles from each other and at least 30 from the players. Each is the middle of an area with the number 2100, 6 tiles wide on every side.
- **The guards after it.** `actor_area_to_place_in 2100` lets them stand only inside such an area: one wolf for each treasure. Each block gives one guard to a camp.
- **Why 9320 is not too many.** Guards of one block keep 20 tiles apart. An area is only 12 tiles from side to side, so a second one of the same block finds no room there, and when every camp has its guard, the rest are not placed.

The order matters: nothing may stand in the file between the treasure and its guards that could take their places. On a small map fewer camps may fit than you ask for. Untested in the game.

---

### 89

> **They ask:** How do I make a fair water map with an island for each player and small ones between them for treasure?

**Vitruvius:** Under `<LAND_GENERATION>`:

```rms
base_terrain WATER

create_player_lands {
  terrain_type DIRT
  land_percent 45
  base_size 9
  left_border 6
  right_border 6
  top_border 6
  bottom_border 6
  circle_radius 38 0
  clumping_factor 15
  other_zone_avoidance_distance 10
}

create_land {
  terrain_type GRASS
  land_percent 1
  base_size 4
  zone 2
  land_id 77
  other_zone_avoidance_distance 10
}

create_land {
  terrain_type GRASS
  land_percent 1
  base_size 4
  zone 3
  land_id 77
  other_zone_avoidance_distance 10
}

create_land {
  terrain_type GRASS
  land_percent 1
  base_size 4
  zone 4
  land_id 77
  other_zone_avoidance_distance 10
}
```

- The players have no `zone` written, so each has his own. The three small lands each have a different `zone`: without it they would all share one and could grow together.
- `other_zone_avoidance_distance 10` stops the growth 10 tiles before a land of another zone. Every land must have this line, or it does not hold.
- `circle_radius 38 0` sets all players at the same distance from the middle. That, and the same size for all, is what makes it fair.
- `land_id 77` is the name by which you place objects on these islands later.

Untested in the game. On a small map with many players, lower the gap or the islands will be thin.

---

### 90

> **They ask:** Build this for me, finished and ready to paste: green islands: one island for each team, fish in the sea and gold mines guarded by spearmen and archers.

**Vitruvius:** Dictum, factum. The whole map:

- **The lands:** `set_zone_by_team` gives allies the same zone, so their lands may touch. Enemies have another zone and stay apart.
- **The guards:** one spearman and one archer for each mine, bound to it by the area 4400.

> *[Map of 3,853 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: EGC_Black_Forest and SYNC_JDGrossrox. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 91

> **They ask:** A whole script, please: snowy land: gold mines guarded by wolves.

**Vitruvius:** Here it is, complete.

- **The guards:** three wolves for each mine, bound to it by the area 4400.

> *[Map of 3,950 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: ES@Graveyards_v2, ES@Shipwreck_v2 and SYNC_Oasis. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 92

> **They ask:** Make 6 neutral stone mines, each with two long swordsmen and one archer around it, so that nobody takes one for free.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object STONE {
  number_of_objects 7
  number_of_groups 6
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 40
  temp_min_distance_group_placement 35
  actor_area 7300
  actor_area_radius 5
}

create_object LONG_SWORDSMAN {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 7300
  temp_min_distance_group_placement 22
}

create_object LONG_SWORDSMAN {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 7300
  temp_min_distance_group_placement 22
}

create_object ARCHER {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 7300
  temp_min_distance_group_placement 22
}
```

- **The treasure first.** 6 mines of 7 stone, 35 tiles from each other and at least 40 from the players. Each is the middle of an area with the number 7300, 5 tiles wide on every side.
- **The guards after it.** `actor_area_to_place_in 7300` lets them stand only inside such an area: two long swordsmen and one archer for each treasure. Each block gives one guard to a camp.
- **Why 9320 is not too many.** Guards of one block keep 22 tiles apart. An area is only 10 tiles from side to side, so a second one of the same block finds no room there, and when every camp has its guard, the rest are not placed.
- **`set_gaia_unconvertible`** makes them enemies of everyone. Without it they join whoever finds them first. It must stand after `set_gaia_object_only`.

The order matters: nothing may stand in the file between the treasure and its guards that could take their places. On a small map fewer camps may fit than you ask for. Untested in the game.

---

### 93

> **They ask:** Find the fault in my land section.
>
> ```rms
> base_terrain WATER
>
> create_player_lands {
>   terrain_type GRASS2
>   land_percent 40
>   base_size 9
>   left_border 7
>   right_border 7
>   top_border 7
>   bottom_border 7
>   circle_radius 38 0
>   clumping_factor 15
>   other_zone_avoidance_distance 7
> }
>
> create_land {
>   terrain_type DESERT
>   land_percent 8
>   base_size 5
>   land_position 50 50
>   zone 2
>   land_id 40
> }
> ```

**Vitruvius:** One of the neutral lands has no `other_zone_avoidance_distance`. Both lands must have it, or nothing keeps them apart, and the coasts may touch.

Give it `other_zone_avoidance_distance 7` like the others.

```rms
base_terrain WATER

create_player_lands {
  terrain_type GRASS2
  land_percent 40
  base_size 9
  left_border 7
  right_border 7
  top_border 7
  bottom_border 7
  circle_radius 38 0
  clumping_factor 15
  other_zone_avoidance_distance 7
}

create_land {
  terrain_type DESERT
  land_percent 8
  base_size 5
  land_position 50 50
  zone 2
  land_id 40
  other_zone_avoidance_distance 7
}
```

Everything else was sound, and I left it alone.

---

### 94

> **They ask:** Make me a whole map: green land: relics guarded by light cavalry and some hills.

**Vitruvius:** Dictum, factum. The whole map:

- **The guards:** two light cavalry for each relic, bound to it by the area 3050.

> *[Map of 4,855 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: EMIGRATION, LAND_OF_LAKES, NC_XMAS_TREE and SYNC_Yucatan. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 95

> **They ask:** I left `actor_area_radius` out. How big is the area?

**Vitruvius:** Radius 1, so 3 by 3 tiles. That is enough for a wolf beside a relic, and very little for a tower with soldiers. Write the radius yourself when more than one guard must fit.

---

### 96

> **They ask:** Make me a whole map: green land: stone mines guarded by light cavalry and a mill with deer for each player.

**Vitruvius:** Dictum, factum. The whole map:

- **The guards:** two light cavalry for each mine, bound to it by the area 6060.
- **The camps:** Each player gets a mill 15 to 20 tiles from home, with the area 61 around it.

> *[Map of 5,449 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: POPPYFIELD, SYNC_Two_Rivers, TWINPUDDLES and WSVG_Hamburger. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 97

> **They ask:** These should be islands, but something is wrong. What?
>
> ```rms
> base_terrain WATER
>
> create_player_lands {
>   terrain_type SNOW
>   land_percent 45
>   base_size 9
>   left_border 8
>   right_border 8
>   top_border 8
>   bottom_border 8
>   circle_radius 34 0
>   clumping_factor 15
>   other_zone_avoidance_distance 12
> }
>
> create_land {
>   terrain_type DIRT
>   land_percent 4
>   base_size 5
>   land_position 50 50
>   zone 2
>   land_id 77
> }
> ```

**Vitruvius:** One of the neutral lands has no `other_zone_avoidance_distance`. Both lands must have it, or nothing keeps them apart, and the coasts may touch.

Give it `other_zone_avoidance_distance 12` like the others.

```rms
base_terrain WATER

create_player_lands {
  terrain_type SNOW
  land_percent 45
  base_size 9
  left_border 8
  right_border 8
  top_border 8
  bottom_border 8
  circle_radius 34 0
  clumping_factor 15
  other_zone_avoidance_distance 12
}

create_land {
  terrain_type DIRT
  land_percent 4
  base_size 5
  land_position 50 50
  zone 2
  land_id 77
  other_zone_avoidance_distance 12
}
```

Everything else was sound, and I left it alone.

---

### 98

> **They ask:** Find the fault in my land section.
>
> ```rms
> base_terrain WATER
>
> create_player_lands {
>   terrain_type DIRT
>   land_percent 45
>   base_size 9
>   left_border 7
>   right_border 7
>   top_border 7
>   bottom_border 7
>   circle_radius 36 0
>   clumping_factor 15
>   land_id 107
>   zone 1
>   other_zone_avoidance_distance 10
> }
>
> create_land {
>   terrain_type GRASS
>   land_percent 5
>   base_size 5
>   land_position 50 50
>   zone 2
>   land_id 77
>   other_zone_avoidance_distance 10
> }
> ```

**Vitruvius:** `land_id` in `create_player_lands` takes the lands away from `set_place_for_every_player`. The islands appear, but no Town Center, no villagers and no mines.

Take `land_id` out of the players' lands. It belongs on neutral lands only.

```rms
base_terrain WATER

create_player_lands {
  terrain_type DIRT
  land_percent 45
  base_size 9
  left_border 7
  right_border 7
  top_border 7
  bottom_border 7
  circle_radius 36 0
  clumping_factor 15
  zone 1
  other_zone_avoidance_distance 10
}

create_land {
  terrain_type GRASS
  land_percent 5
  base_size 5
  land_position 50 50
  zone 2
  land_id 77
  other_zone_avoidance_distance 10
}
```

Everything else was sound, and I left it alone.

---

### 99

> **They ask:** Look over this block before I use it.
>
> ```rms
> create_object RELIC {
>   number_of_objects 4
>   set_gaia_object_only
>   min_distance_to_players 30
>   temp_min_distance_group_placement 42
>   actor_area 5150
>   actor_area_radius 5
> }
>
> create_object CROSSBOWMAN {
>   number_of_objects 9320
>   set_gaia_object_only
>   actor_area_to_place_in 5150
>   temp_min_distance_group_placement 22
> }
>
> create_object CROSSBOWMAN {
>   number_of_objects 9320
>   set_gaia_object_only
>   actor_area_to_place_in 5150
>   temp_min_distance_group_placement 22
> }
>
> create_object SPEARMAN {
>   number_of_objects 9320
>   set_gaia_object_only
>   actor_area_to_place_in 5150
>   temp_min_distance_group_placement 22
> }
> ```

**Vitruvius:** These guards guard nothing: soldiers of Gaia join the first player who finds them, and he gets the men and the treasure.

Add `set_gaia_unconvertible` after `set_gaia_object_only`.

```rms
create_object RELIC {
  number_of_objects 4
  set_gaia_object_only
  min_distance_to_players 30
  temp_min_distance_group_placement 42
  actor_area 5150
  actor_area_radius 5
}

create_object CROSSBOWMAN {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 5150
  temp_min_distance_group_placement 22
}

create_object CROSSBOWMAN {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 5150
  temp_min_distance_group_placement 22
}

create_object SPEARMAN {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 5150
  temp_min_distance_group_placement 22
}
```

Everything else was sound, and I left it alone.

---

### 100

> **They ask:** My guarded treasures do not come out right. What is wrong?
>
> ```rms
> create_object STONE {
>   number_of_objects 7
>   number_of_groups 7
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 35
>   temp_min_distance_group_placement 42
>   actor_area 7300
>   actor_area_radius 6
> }
>
> create_object WOLF {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   actor_area_to_place_in 7300
>   temp_min_distance_group_placement 20
> }
>
> create_object WOLF {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   actor_area_to_place_in 7300
>   temp_min_distance_group_placement 20
> }
>
> create_object WOLF {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   actor_area_to_place_in 7300
>   temp_min_distance_group_placement 20
> }
> ```

**Vitruvius:** The stone mine belongs to no player, so its area is a common one. Objects with `set_place_for_every_player` do not belong in a common area: the guide warns against it, and you cannot count on where they will stand.

Take `set_place_for_every_player` out of the guards.

```rms
create_object STONE {
  number_of_objects 7
  number_of_groups 7
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 35
  temp_min_distance_group_placement 42
  actor_area 7300
  actor_area_radius 6
}

create_object WOLF {
  number_of_objects 9320
  set_gaia_object_only
  actor_area_to_place_in 7300
  temp_min_distance_group_placement 20
}

create_object WOLF {
  number_of_objects 9320
  set_gaia_object_only
  actor_area_to_place_in 7300
  temp_min_distance_group_placement 20
}

create_object WOLF {
  number_of_objects 9320
  set_gaia_object_only
  actor_area_to_place_in 7300
  temp_min_distance_group_placement 20
}
```

Everything else was sound, and I left it alone.

---

### 101

> **They ask:** What makes an island map fair?

**Vitruvius:** Four things you can write:

1. **Equal distance from the middle:** `circle_radius 36 0`. The 0 means no variance.
2. **Equal size:** one `create_player_lands` with one `land_percent` and one `base_size` for all.
3. **Equal mines at home:** everything with `set_place_for_every_player`, and narrow distances.
4. **The prize in the middle or on many equal islands**, not on one island at the side.

The growth of the coasts stays a matter of luck, so make a few maps and compare them.

---

### 102

> **They ask:** Write the land section for an island for each player and small ones between them for treasure. The ground should be snow.

**Vitruvius:** Under `<LAND_GENERATION>`:

```rms
base_terrain WATER

create_player_lands {
  terrain_type SNOW
  land_percent 40
  base_size 9
  left_border 8
  right_border 8
  top_border 8
  bottom_border 8
  circle_radius 34 0
  clumping_factor 15
  other_zone_avoidance_distance 10
}

create_land {
  terrain_type GRASS2
  land_percent 1
  base_size 4
  zone 2
  land_id 77
  other_zone_avoidance_distance 10
}

create_land {
  terrain_type GRASS2
  land_percent 1
  base_size 4
  zone 3
  land_id 77
  other_zone_avoidance_distance 10
}

create_land {
  terrain_type GRASS2
  land_percent 1
  base_size 4
  zone 4
  land_id 77
  other_zone_avoidance_distance 10
}

create_land {
  terrain_type GRASS2
  land_percent 1
  base_size 4
  zone 5
  land_id 77
  other_zone_avoidance_distance 10
}

create_land {
  terrain_type GRASS2
  land_percent 1
  base_size 4
  zone 6
  land_id 77
  other_zone_avoidance_distance 10
}
```

- The players have no `zone` written, so each has his own. The five small lands each have a different `zone`: without it they would all share one and could grow together.
- `other_zone_avoidance_distance 10` stops the growth 10 tiles before a land of another zone. Every land must have this line, or it does not hold.
- `circle_radius 34 0` sets all players at the same distance from the middle. That, and the same size for all, is what makes it fair.
- `land_id 77` is the name by which you place objects on these islands later.

Untested in the game. On a small map with many players, lower the gap or the islands will be thin.

---

### 103

> **They ask:** Make 6 neutral gold mines, each with three wolves around it, so that nobody takes one for free.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object GOLD {
  number_of_objects 7
  number_of_groups 6
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 35
  temp_min_distance_group_placement 38
  actor_area 3050
  actor_area_radius 4
}

create_object WOLF {
  number_of_objects 9320
  set_gaia_object_only
  actor_area_to_place_in 3050
  temp_min_distance_group_placement 18
}

create_object WOLF {
  number_of_objects 9320
  set_gaia_object_only
  actor_area_to_place_in 3050
  temp_min_distance_group_placement 18
}

create_object WOLF {
  number_of_objects 9320
  set_gaia_object_only
  actor_area_to_place_in 3050
  temp_min_distance_group_placement 18
}
```

- **The treasure first.** 6 mines of 7 gold, 38 tiles from each other and at least 35 from the players. Each is the middle of an area with the number 3050, 4 tiles wide on every side.
- **The guards after it.** `actor_area_to_place_in 3050` lets them stand only inside such an area: three wolves for each treasure. Each block gives one guard to a camp.
- **Why 9320 is not too many.** Guards of one block keep 18 tiles apart. An area is only 8 tiles from side to side, so a second one of the same block finds no room there, and when every camp has its guard, the rest are not placed.

The order matters: nothing may stand in the file between the treasure and its guards that could take their places. On a small map fewer camps may fit than you ask for. Untested in the game.

---

### 104

> **They ask:** Give me the lands for this: an island for each player. The ground should be dirt.

**Vitruvius:** Under `<LAND_GENERATION>`:

```rms
base_terrain WATER

create_player_lands {
  terrain_type DIRT
  land_percent 45
  base_size 9
  left_border 8
  right_border 8
  top_border 8
  bottom_border 8
  circle_radius 38 0
  clumping_factor 15
  other_zone_avoidance_distance 9
}
```

- No `zone` is written. That is the secret: each player then has a zone of his own, and lands of different zones keep apart.
- `other_zone_avoidance_distance 9` stops the growth 9 tiles before a land of another zone.
- `circle_radius 38 0` sets all players at the same distance from the middle. That, and the same size for all, is what makes it fair.

Untested in the game. On a small map with many players, lower the gap or the islands will be thin.

---

### 105

> **They ask:** Check these lands, please.
>
> ```rms
> base_terrain GRASS3
>
> create_player_lands {
>   terrain_type GRASS3
>   land_percent 45
>   base_size 12
>   left_border 8
>   right_border 8
>   top_border 8
>   bottom_border 8
>   circle_radius 38 0
>   clumping_factor 15
>   other_zone_avoidance_distance 7
> }
> ```

**Vitruvius:** `base_terrain GRASS3` fills the map with the same ground as the lands. The gaps are there, but there is no water in them.

The ground between islands must be water: `base_terrain WATER`.

```rms
base_terrain WATER

create_player_lands {
  terrain_type GRASS3
  land_percent 45
  base_size 12
  left_border 8
  right_border 8
  top_border 8
  bottom_border 8
  circle_radius 38 0
  clumping_factor 15
  other_zone_avoidance_distance 7
}
```

Everything else was sound, and I left it alone.

---

### 106

> **They ask:** I expected guards at every treasure, and it does not work. Find the fault.
>
> ```rms
> create_object STONE {
>   number_of_objects 6
>   number_of_groups 4
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 30
>   temp_min_distance_group_placement 42
>   actor_area 1201
>   actor_area_radius 5
> }
>
> create_object KNIGHT {
>   number_of_objects 9320
>   set_gaia_object_only
>   set_gaia_unconvertible
>   actor_area_to_place_in 1202
>   temp_min_distance_group_placement 25
> }
>
> create_object CROSSBOWMAN {
>   number_of_objects 9320
>   set_gaia_object_only
>   set_gaia_unconvertible
>   actor_area_to_place_in 1202
>   temp_min_distance_group_placement 25
> }
> ```

**Vitruvius:** The stone mine makes the area 1201, but the guards look for 1202. Two numbers, so two strangers.

Write the same number in both.

```rms
create_object STONE {
  number_of_objects 6
  number_of_groups 4
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 30
  temp_min_distance_group_placement 42
  actor_area 1201
  actor_area_radius 5
}

create_object KNIGHT {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 1201
  temp_min_distance_group_placement 25
}

create_object CROSSBOWMAN {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 1201
  temp_min_distance_group_placement 25
}
```

Everything else was sound, and I left it alone.

---

### 107

> **They ask:** I want a complete map with desert islands: one island for each team, fish in the sea and relics guarded by knights.

**Vitruvius:** Finished, from the first section to the last line.

- **The lands:** `set_zone_by_team` gives allies the same zone, so their lands may touch. Enemies have another zone and stay apart.
- **The guards:** two knights for each relic, bound to it by the area 4400.

> *[Map of 4,270 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: HAMBURGER, SYNC_Scandinavia and ZN@WaterWars. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 108

> **They ask:** What is the difference between `min_distance_group_placement` and `temp_min_distance_group_placement`, and why does it matter for guarded relics?

**Vitruvius:** The first holds for this block **and for every object that comes later**. The second holds for this block only.

Suppose your relics have `min_distance_group_placement 30`. Then the wolves that come after them must also stay 30 tiles away, and a relic can never have a guard beside it. With `temp_min_distance_group_placement 30` the relics are spread in the same way, and the guards are free to come near.

---

### 109

> **They ask:** Relics: `temp_min_distance_group_placement 50`, `actor_area_radius 6`. What spacing do I give the guards so that no relic stays bare and none gets two from one block?

**Vitruvius:** More than 12, and at most 38.

- **More than 12:** the area reaches 6 tiles on each side, so it is 12 tiles across. Guards farther apart than that cannot both stand in it. (Measured from corner to corner it is a little more, so do not go close to 12.)
- **At most 38:** two relics are 50 tiles apart or more, and each guard may stand up to 6 tiles to the wrong side. 50 less 6 less 6 is 38. Above that, a guard at one relic can keep the next relic from getting one.

I would take 26. This is reckoning on the rules of the guide, not a measurement in the game.

---

### 110

> **They ask:** I want an island for each player and small ones between them for treasure. How do I lay out the lands?

**Vitruvius:** Under `<LAND_GENERATION>`:

```rms
base_terrain WATER

create_player_lands {
  terrain_type GRASS
  land_percent 40
  base_size 9
  left_border 6
  right_border 6
  top_border 6
  bottom_border 6
  circle_radius 34 0
  clumping_factor 15
  other_zone_avoidance_distance 8
}

create_land {
  terrain_type GRASS2
  land_percent 1
  base_size 4
  zone 2
  land_id 13
  other_zone_avoidance_distance 8
}

create_land {
  terrain_type GRASS2
  land_percent 1
  base_size 4
  zone 3
  land_id 13
  other_zone_avoidance_distance 8
}

create_land {
  terrain_type GRASS2
  land_percent 1
  base_size 4
  zone 4
  land_id 13
  other_zone_avoidance_distance 8
}
```

- The players have no `zone` written, so each has his own. The three small lands each have a different `zone`: without it they would all share one and could grow together.
- `other_zone_avoidance_distance 8` stops the growth 8 tiles before a land of another zone. Every land must have this line, or it does not hold.
- `circle_radius 34 0` sets all players at the same distance from the middle. That, and the same size for all, is what makes it fair.
- `land_id 13` is the name by which you place objects on these islands later.

Untested in the game. On a small map with many players, lower the gap or the islands will be thin.

---

### 111

> **They ask:** Build this for me, finished and ready to paste: desert islands: one ring of land shared by all the players, with an island in the middle, a prize of gold and relics on the middle one, watched by wolves, fish in the sea and some hills.

**Vitruvius:** Finished, from the first section to the last line.

- **The lands:** `zone 1` is the same for all players, so their lands grow together. The middle has `zone 2` and stays apart.
- **The prize:** On the island in the middle: 8 gold, two relics and two wolves.

> *[Map of 4,447 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: SYNC_Twin_Puddles, SY_ATOLL and ZN@Wheel. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 112

> **They ask:** Look over this block before I use it.
>
> ```rms
> create_object RELIC {
>   number_of_objects 7
>   set_gaia_object_only
>   min_distance_to_players 30
>   temp_min_distance_group_placement 35
>   actor_area 6060
>   actor_area_radius 5
> }
>
> create_object KNIGHT {
>   number_of_objects 9320
>   set_gaia_object_only
>   set_gaia_unconvertible
>   actor_area_to_place_in 6061
>   temp_min_distance_group_placement 22
> }
>
> create_object KNIGHT {
>   number_of_objects 9320
>   set_gaia_object_only
>   set_gaia_unconvertible
>   actor_area_to_place_in 6061
>   temp_min_distance_group_placement 22
> }
> ```

**Vitruvius:** The relic makes the area 6060, but the guards look for 6061. Two numbers, so two strangers.

Write the same number in both.

```rms
create_object RELIC {
  number_of_objects 7
  set_gaia_object_only
  min_distance_to_players 30
  temp_min_distance_group_placement 35
  actor_area 6060
  actor_area_radius 5
}

create_object KNIGHT {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 6060
  temp_min_distance_group_placement 22
}

create_object KNIGHT {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 6060
  temp_min_distance_group_placement 22
}
```

Everything else was sound, and I left it alone.

---

### 113

> **They ask:** A whole script, please: desert land: relics guarded by wolves.

**Vitruvius:** Dictum, factum. The whole map:

- **The guards:** three wolves for each relic, bound to it by the area 2100.

> *[Map of 4,517 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: SYNC_Arena, SYNC_Twin_Puddles, SYNC_Two_Rivers and ZN@CircleArena. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

[Next page](joined_v1_03.md)
