# Pieces that work together: guards, islands, prizes, whole maps, page 6 of 8

### 276

> **They ask:** Write the land section for one ring of land shared by all the players, with an island in the middle. The gap between them: 7 tiles.

**Vitruvius:** Under `<LAND_GENERATION>`:

```rms
base_terrain WATER

create_player_lands {
  terrain_type SNOW
  land_percent 40
  base_size 9
  left_border 6
  right_border 6
  top_border 6
  bottom_border 6
  circle_radius 36 0
  clumping_factor 15
  zone 1
  other_zone_avoidance_distance 7
}

create_land {
  terrain_type GRASS2
  land_percent 8
  base_size 5
  land_position 50 50
  zone 2
  land_id 13
  other_zone_avoidance_distance 7
}
```

- `zone 1` is the same for all players, so their lands grow together. The middle has `zone 2` and stays apart.
- `other_zone_avoidance_distance 7` stops the growth 7 tiles before a land of another zone. Every land must have this line, or it does not hold.
- `circle_radius 36 0` sets all players at the same distance from the middle. That, and the same size for all, is what makes it fair.
- `land_id 13` is the name by which you place objects on this island later.

Untested in the game. On a small map with many players, lower the gap or the islands will be thin.

---

### 277

> **They ask:** A whole script, please: green land: relics guarded by watch towers.

**Vitruvius:** Every section is there.

- **The guards:** one watch tower for each relic, bound to it by the area 7300.

> *[Map of 3,931 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: CM_Atoll, SYNC_Fortress, SYNC_Islands and WiC Contest Map Pack v1.0. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 278

> **They ask:** I want a complete map with dry islands: one island for each team, fish in the sea, relics guarded by knights and crossbowmen and some hills.

**Vitruvius:** Here it is, complete.

- **The lands:** `set_zone_by_team` gives allies the same zone, so their lands may touch. Enemies have another zone and stay apart.
- **The guards:** one knight and one crossbowman for each relic, bound to it by the area 3050.

> *[Map of 4,431 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: SLU_Map_Pack_v2, SYNC_Migration and SYNC_Seize_the_Hump. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 279

> **They ask:** Let one watch tower guard the relics of this map. Give me the whole file.
>
> > *[Map of 3,640 characters, whole in the lesson itself.]*

**Vitruvius:** - The relics come first, and each makes an area 1234, 5 tiles on every side.
- After them stand the guards, one watch tower for each relic, bound to that area by `actor_area_to_place_in 1234`.
- `set_gaia_unconvertible` keeps them enemies of everyone. Without it they would join the first player who finds them.

The whole map:

> *[Map of 3,853 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it.

---

### 280

> **They ask:** How do I make a fair water map with an island for each player?

**Vitruvius:** Under `<LAND_GENERATION>`:

```rms
base_terrain WATER

create_player_lands {
  terrain_type GRASS
  land_percent 55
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

- No `zone` is written. That is the secret: each player then has a zone of his own, and lands of different zones keep apart.
- `other_zone_avoidance_distance 7` stops the growth 7 tiles before a land of another zone.
- `circle_radius 38 0` sets all players at the same distance from the middle. That, and the same size for all, is what makes it fair.

Untested in the game. On a small map with many players, lower the gap or the islands will be thin.

---

### 281

> **They ask:** Make 6 neutral stone mines, each with two long swordsmen and one archer around it, so that nobody takes one for free. And tell me why it works.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object STONE {
  number_of_objects 5
  number_of_groups 6
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 35
  temp_min_distance_group_placement 42
  actor_area 5150
  actor_area_radius 4
}

create_object LONG_SWORDSMAN {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 5150
  temp_min_distance_group_placement 25
}

create_object LONG_SWORDSMAN {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 5150
  temp_min_distance_group_placement 25
}

create_object ARCHER {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 5150
  temp_min_distance_group_placement 25
}
```

- **The treasure first.** 6 mines of 5 stone, 42 tiles from each other and at least 35 from the players. Each is the middle of an area with the number 5150, 4 tiles wide on every side.
- **The guards after it.** `actor_area_to_place_in 5150` lets them stand only inside such an area: two long swordsmen and one archer for each treasure. Each block gives one guard to a camp.
- **Why 9320 is not too many.** Guards of one block keep 25 tiles apart. An area is only 8 tiles from side to side, so a second one of the same block finds no room there, and when every camp has its guard, the rest are not placed.
- **`set_gaia_unconvertible`** makes them enemies of everyone. Without it they join whoever finds them first. It must stand after `set_gaia_object_only`.

The order matters: nothing may stand in the file between the treasure and its guards that could take their places. On a small map fewer camps may fit than you ask for. Untested in the game.

---

### 282

> **They ask:** Relics: `temp_min_distance_group_placement 60`, `actor_area_radius 4`. What spacing do I give the guards so that no relic stays bare and none gets two from one block?

**Vitruvius:** More than 8, and at most 52.

- **More than 8:** the area reaches 4 tiles on each side, so it is 8 tiles across. Guards farther apart than that cannot both stand in it. (Measured from corner to corner it is a little more, so do not go close to 8.)
- **At most 52:** two relics are 60 tiles apart or more, and each guard may stand up to 4 tiles to the wrong side. 60 less 4 less 4 is 52. Above that, a guard at one relic can keep the next relic from getting one.

I would take 31. This is reckoning on the rules of the guide, not a measurement in the game.

---

### 283

> **They ask:** How do I put one watch tower beside each neutral gold mine?

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object GOLD {
  number_of_objects 5
  number_of_groups 4
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 40
  temp_min_distance_group_placement 38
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
```

- **The treasure first.** 4 mines of 5 gold, 38 tiles from each other and at least 40 from the players. Each is the middle of an area with the number 4400, 5 tiles wide on every side.
- **The guards after it.** `actor_area_to_place_in 4400` lets them stand only inside such an area: one watch tower for each treasure. Each block gives one guard to a camp.
- **Why 9320 is not too many.** Guards of one block keep 22 tiles apart. An area is only 10 tiles from side to side, so a second one of the same block finds no room there, and when every camp has its guard, the rest are not placed.
- **`set_gaia_unconvertible`** makes them enemies of everyone. Without it they join whoever finds them first. It must stand after `set_gaia_object_only`.

The order matters: nothing may stand in the file between the treasure and its guards that could take their places. On a small map fewer camps may fit than you ask for. Untested in the game.

---

### 284

> **They ask:** A whole script, please: green land: stone mines guarded by watch towers and spearmen and a lumber camp with villagers at the nearest wood for each player.

**Vitruvius:** Every section is there.

- **The guards:** one watch tower and one spearman for each mine, bound to it by the area 7300.
- **The camps:** `place_on_forest_zone` and `find_closest` together put the lumber camp at the nearest wood.

> *[Map of 5,071 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: CM_Atoll, SYNC_Islands, SYNC_Shallow_Web and WiC_Map_Pack_v4. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 285

> **They ask:** A whole script, please: desert islands: one island for each team, fish in the sea and some hills.

**Vitruvius:** Here it is, complete.

- **The lands:** `set_zone_by_team` gives allies the same zone, so their lands may touch. Enemies have another zone and stay apart.

> *[Map of 4,379 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: GigaRandom(Standard), SYNC_Shallow_Web and WiC Contest Map Pack v1.0. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 286

> **They ask:** I want every relic guarded by one knight and one crossbowman. Write it. Explain the numbers.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object RELIC {
  number_of_objects 5
  set_gaia_object_only
  min_distance_to_players 40
  temp_min_distance_group_placement 35
  actor_area 5150
  actor_area_radius 6
}

create_object KNIGHT {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 5150
  temp_min_distance_group_placement 20
}

create_object CROSSBOWMAN {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 5150
  temp_min_distance_group_placement 20
}
```

- **The treasure first.** 5 relics, 35 tiles from each other and at least 40 from the players. Each is the middle of an area with the number 5150, 6 tiles wide on every side.
- **The guards after it.** `actor_area_to_place_in 5150` lets them stand only inside such an area: one knight and one crossbowman for each treasure. Each block gives one guard to a camp.
- **Why 9320 is not too many.** Guards of one block keep 20 tiles apart. An area is only 12 tiles from side to side, so a second one of the same block finds no room there, and when every camp has its guard, the rest are not placed.
- **`set_gaia_unconvertible`** makes them enemies of everyone. Without it they join whoever finds them first. It must stand after `set_gaia_object_only`.

The order matters: nothing may stand in the file between the treasure and its guards that could take their places. On a small map fewer camps may fit than you ask for. Untested in the game.

---

### 287

> **They ask:** Relics: `temp_min_distance_group_placement 30`, `actor_area_radius 5`. What spacing do I give the guards so that no relic stays bare and none gets two from one block?

**Vitruvius:** More than 10, and at most 20.

- **More than 10:** the area reaches 5 tiles on each side, so it is 10 tiles across. Guards farther apart than that cannot both stand in it. (Measured from corner to corner it is a little more, so do not go close to 10.)
- **At most 20:** two relics are 30 tiles apart or more, and each guard may stand up to 5 tiles to the wrong side. 30 less 5 less 5 is 20. Above that, a guard at one relic can keep the next relic from getting one.

I would take 16. This is reckoning on the rules of the guide, not a measurement in the game.

---

### 288

> **They ask:** Check these lands, please.
>
> ```rms
> base_terrain WATER
>
> create_player_lands {
>   terrain_type GRASS3
>   land_percent 35
>   base_size 12
>   left_border 6
>   right_border 6
>   top_border 6
>   bottom_border 6
>   circle_radius 36 0
>   clumping_factor 15
>   land_id 51
>   other_zone_avoidance_distance 7
> }
>
> create_land {
>   terrain_type GRASS
>   land_percent 8
>   base_size 5
>   land_position 50 50
>   zone 2
>   land_id 21
>   other_zone_avoidance_distance 7
> }
> ```

**Vitruvius:** `land_id` in `create_player_lands` takes the lands away from `set_place_for_every_player`. The islands appear, but no Town Center, no villagers and no mines.

Take `land_id` out of the players' lands. It belongs on neutral lands only.

```rms
base_terrain WATER

create_player_lands {
  terrain_type GRASS3
  land_percent 35
  base_size 12
  left_border 6
  right_border 6
  top_border 6
  bottom_border 6
  circle_radius 36 0
  clumping_factor 15
  other_zone_avoidance_distance 7
}

create_land {
  terrain_type GRASS
  land_percent 8
  base_size 5
  land_position 50 50
  zone 2
  land_id 21
  other_zone_avoidance_distance 7
}
```

Everything else was sound, and I left it alone.

---

### 289

> **They ask:** Give me the lands for this: one ring of land shared by all the players, with an island in the middle.

**Vitruvius:** Under `<LAND_GENERATION>`:

```rms
base_terrain WATER

create_player_lands {
  terrain_type DIRT
  land_percent 45
  base_size 10
  left_border 6
  right_border 6
  top_border 6
  bottom_border 6
  circle_radius 34 0
  clumping_factor 15
  zone 1
  other_zone_avoidance_distance 10
}

create_land {
  terrain_type GRASS
  land_percent 6
  base_size 5
  land_position 50 50
  zone 2
  land_id 21
  other_zone_avoidance_distance 10
}
```

- `zone 1` is the same for all players, so their lands grow together. The middle has `zone 2` and stays apart.
- `other_zone_avoidance_distance 10` stops the growth 10 tiles before a land of another zone. Every land must have this line, or it does not hold.
- `circle_radius 34 0` sets all players at the same distance from the middle. That, and the same size for all, is what makes it fair.
- `land_id 21` is the name by which you place objects on this island later.

Untested in the game. On a small map with many players, lower the gap or the islands will be thin.

---

### 290

> **They ask:** Check these lands, please.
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
>   other_zone_avoidance_distance 9
> }
>
> create_land {
>   terrain_type GRASS
>   land_percent 8
>   base_size 5
>   land_position 50 50
>   zone 2
>   land_id 77
> }
> ```

**Vitruvius:** One of the neutral lands has no `other_zone_avoidance_distance`. Both lands must have it, or nothing keeps them apart, and the coasts may touch.

Give it `other_zone_avoidance_distance 9` like the others.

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
  other_zone_avoidance_distance 9
}

create_land {
  terrain_type GRASS
  land_percent 8
  base_size 5
  land_position 50 50
  zone 2
  land_id 77
  other_zone_avoidance_distance 9
}
```

Everything else was sound, and I left it alone.

---

### 291

> **They ask:** Make 5 neutral gold mines, each with two crossbowmen and one spearman around it, so that nobody takes one for free.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object GOLD {
  number_of_objects 7
  number_of_groups 5
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 40
  temp_min_distance_group_placement 40
  actor_area 3050
  actor_area_radius 5
}

create_object CROSSBOWMAN {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 3050
  temp_min_distance_group_placement 22
}

create_object CROSSBOWMAN {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 3050
  temp_min_distance_group_placement 22
}

create_object SPEARMAN {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 3050
  temp_min_distance_group_placement 22
}
```

- **The treasure first.** 5 mines of 7 gold, 40 tiles from each other and at least 40 from the players. Each is the middle of an area with the number 3050, 5 tiles wide on every side.
- **The guards after it.** `actor_area_to_place_in 3050` lets them stand only inside such an area: two crossbowmen and one spearman for each treasure. Each block gives one guard to a camp.
- **Why 9320 is not too many.** Guards of one block keep 22 tiles apart. An area is only 10 tiles from side to side, so a second one of the same block finds no room there, and when every camp has its guard, the rest are not placed.
- **`set_gaia_unconvertible`** makes them enemies of everyone. Without it they join whoever finds them first. It must stand after `set_gaia_object_only`.

The order matters: nothing may stand in the file between the treasure and its guards that could take their places. On a small map fewer camps may fit than you ask for. Untested in the game.

---

### 292

> **They ask:** I want a complete map with snowy land: relics guarded by jaguars and some hills.

**Vitruvius:** Every section is there.

- **The guards:** two jaguars for each relic, bound to it by the area 3050.

> *[Map of 4,668 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: CM_Atoll, GigaRandom(Standard), SYNC_Arena and Water Map Pack. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 293

> **They ask:** Look over this block before I use it.
>
> ```rms
> create_object STONE {
>   number_of_objects 6
>   number_of_groups 5
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 30
>   temp_min_distance_group_placement 40
>   actor_area 4400
>   actor_area_radius 4
> }
>
> create_object LONG_SWORDSMAN {
>   number_of_objects 9320
>   set_gaia_object_only
>   set_gaia_unconvertible
>   actor_area_to_place_in 4400
>   temp_min_distance_group_placement 50
> }
>
> create_object LONG_SWORDSMAN {
>   number_of_objects 9320
>   set_gaia_object_only
>   set_gaia_unconvertible
>   actor_area_to_place_in 4400
>   temp_min_distance_group_placement 50
> }
>
> create_object ARCHER {
>   number_of_objects 9320
>   set_gaia_object_only
>   set_gaia_unconvertible
>   actor_area_to_place_in 4400
>   temp_min_distance_group_placement 50
> }
> ```

**Vitruvius:** The guards of one block keep 50 tiles apart, but the treasures may be only 40 tiles from each other. When one has its guard, its neighbour is too near to get another, and stays bare.

Lower it to 28: more than the 8 tiles across one area, and no more than 40 less 8.

```rms
create_object STONE {
  number_of_objects 6
  number_of_groups 5
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 30
  temp_min_distance_group_placement 40
  actor_area 4400
  actor_area_radius 4
}

create_object LONG_SWORDSMAN {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 4400
  temp_min_distance_group_placement 28
}

create_object LONG_SWORDSMAN {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 4400
  temp_min_distance_group_placement 28
}

create_object ARCHER {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 4400
  temp_min_distance_group_placement 28
}
```

Everything else was sound, and I left it alone.

---

### 294

> **They ask:** I gave my neutral islands no `zone`. Is that a problem?

**Vitruvius:** It can be. Lands made with `create_land` all share one zone, -10, unless you say otherwise. Lands of the same zone may grow into each other, so two islands that start near one another can become one. Give each its own: `zone 2`, `zone 3`, `zone 4`. The lands of `create_player_lands` are different: without a zone, each player has his own.

---

### 295

> **They ask:** I want one ring of land shared by all the players, with an island in the middle. How do I lay out the lands? The gap between them: 9 tiles.

**Vitruvius:** Under `<LAND_GENERATION>`:

```rms
base_terrain WATER

create_player_lands {
  terrain_type GRASS
  land_percent 45
  base_size 9
  left_border 6
  right_border 6
  top_border 6
  bottom_border 6
  circle_radius 34 0
  clumping_factor 15
  zone 1
  other_zone_avoidance_distance 9
}

create_land {
  terrain_type GRASS2
  land_percent 8
  base_size 5
  land_position 50 50
  zone 2
  land_id 21
  other_zone_avoidance_distance 9
}
```

- `zone 1` is the same for all players, so their lands grow together. The middle has `zone 2` and stays apart.
- `other_zone_avoidance_distance 9` stops the growth 9 tiles before a land of another zone. Every land must have this line, or it does not hold.
- `circle_radius 34 0` sets all players at the same distance from the middle. That, and the same size for all, is what makes it fair.
- `land_id 21` is the name by which you place objects on this island later.

Untested in the game. On a small map with many players, lower the gap or the islands will be thin.

---

### 296

> **They ask:** I expected guards at every treasure, and it does not work. Find the fault.
>
> ```rms
> create_object STONE {
>   number_of_objects 6
>   number_of_groups 6
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 40
>   temp_min_distance_group_placement 38
>   actor_area 5150
>   actor_area_radius 6
> }
>
> create_object WOLF {
>   number_of_objects 9320
>   set_gaia_object_only
>   actor_area_to_place_in 5150
>   temp_min_distance_group_placement 48
> }
>
> create_object WOLF {
>   number_of_objects 9320
>   set_gaia_object_only
>   actor_area_to_place_in 5150
>   temp_min_distance_group_placement 48
> }
> ```

**Vitruvius:** The guards of one block keep 48 tiles apart, but the treasures may be only 38 tiles from each other. When one has its guard, its neighbour is too near to get another, and stays bare.

Lower it to 20: more than the 12 tiles across one area, and no more than 38 less 12.

```rms
create_object STONE {
  number_of_objects 6
  number_of_groups 6
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 40
  temp_min_distance_group_placement 38
  actor_area 5150
  actor_area_radius 6
}

create_object WOLF {
  number_of_objects 9320
  set_gaia_object_only
  actor_area_to_place_in 5150
  temp_min_distance_group_placement 20
}

create_object WOLF {
  number_of_objects 9320
  set_gaia_object_only
  actor_area_to_place_in 5150
  temp_min_distance_group_placement 20
}
```

Everything else was sound, and I left it alone.

---

### 297

> **They ask:** Make me a whole map: green islands: one ring of land shared by all the players, with an island in the middle, a prize of gold and relics on the middle one, watched by wolves, fish in the sea and some hills.

**Vitruvius:** Here it is, complete.

- **The lands:** `zone 1` is the same for all players, so their lands grow together. The middle has `zone 2` and stays apart.
- **The prize:** On the island in the middle: 7 gold, one relic and three wolves.

> *[Map of 4,247 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: CM_Atoll, SYNC_Arena and WiC Contest Map Pack v1.0. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 298

> **They ask:** These should be islands, but something is wrong. What?
>
> ```rms
> base_terrain WATER
>
> create_player_lands {
>   terrain_type GRASS
>   land_percent 40
>   base_size 10
>   left_border 7
>   right_border 7
>   top_border 7
>   bottom_border 7
>   circle_radius 36 0
>   clumping_factor 15
>   zone 1
>   other_zone_avoidance_distance 9
> }
>
> create_land {
>   terrain_type DESERT
>   land_percent 1
>   base_size 4
>   zone 2
>   land_id 21
>   other_zone_avoidance_distance 9
> }
>
> create_land {
>   terrain_type DESERT
>   land_percent 1
>   base_size 4
>   zone 3
>   land_id 21
>   other_zone_avoidance_distance 9
> }
>
> create_land {
>   terrain_type DESERT
>   land_percent 1
>   base_size 4
>   zone 4
>   land_id 21
>   other_zone_avoidance_distance 9
> }
> ```

**Vitruvius:** `zone 1` stands on the lands of the players. The same zone for all means that their lands may grow together, so you get one continent and not islands.

Take the line out. With no zone written, each player has his own.

```rms
base_terrain WATER

create_player_lands {
  terrain_type GRASS
  land_percent 40
  base_size 10
  left_border 7
  right_border 7
  top_border 7
  bottom_border 7
  circle_radius 36 0
  clumping_factor 15
  other_zone_avoidance_distance 9
}

create_land {
  terrain_type DESERT
  land_percent 1
  base_size 4
  zone 2
  land_id 21
  other_zone_avoidance_distance 9
}

create_land {
  terrain_type DESERT
  land_percent 1
  base_size 4
  zone 3
  land_id 21
  other_zone_avoidance_distance 9
}

create_land {
  terrain_type DESERT
  land_percent 1
  base_size 4
  zone 4
  land_id 21
  other_zone_avoidance_distance 9
}
```

Everything else was sound, and I left it alone.

---

### 299

> **They ask:** How do I put two wolves beside each neutral stone mine?

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object STONE {
  number_of_objects 6
  number_of_groups 4
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 35
  temp_min_distance_group_placement 40
  actor_area 1201
  actor_area_radius 5
}

create_object WOLF {
  number_of_objects 9320
  set_gaia_object_only
  actor_area_to_place_in 1201
  temp_min_distance_group_placement 28
}

create_object WOLF {
  number_of_objects 9320
  set_gaia_object_only
  actor_area_to_place_in 1201
  temp_min_distance_group_placement 28
}
```

- **The treasure first.** 4 mines of 6 stone, 40 tiles from each other and at least 35 from the players. Each is the middle of an area with the number 1201, 5 tiles wide on every side.
- **The guards after it.** `actor_area_to_place_in 1201` lets them stand only inside such an area: two wolves for each treasure. Each block gives one guard to a camp.
- **Why 9320 is not too many.** Guards of one block keep 28 tiles apart. An area is only 10 tiles from side to side, so a second one of the same block finds no room there, and when every camp has its guard, the rest are not placed.

The order matters: nothing may stand in the file between the treasure and its guards that could take their places. On a small map fewer camps may fit than you ask for. Untested in the game.

---

### 300

> **They ask:** Make me a whole map: desert land: gold mines guarded by watch towers and spearmen and some hills.

**Vitruvius:** Here it is, complete.

- **The guards:** one watch tower and one spearman for each mine, bound to it by the area 3050.

> *[Map of 4,547 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: GigaRandom(Standard), WiC Contest Map Pack v1.0 and ZN@WaterWars. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 301

> **They ask:** A whole script, please: snowy islands: an island for each player, fish in the sea, relics guarded by spearmen and archers and some hills.

**Vitruvius:** Every section is there.

- **The lands:** No `zone` is written. That is the secret: each player then has a zone of his own, and lands of different zones keep apart.
- **The guards:** one spearman and one archer for each relic, bound to it by the area 2100.

> *[Map of 4,798 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: WiC_Map_Pack_v4 and WiC_TreasureIslands_v5. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 302

> **They ask:** I want every neutral stone mine guarded by one spearman and one archer. Write it. Explain the numbers.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object STONE {
  number_of_objects 5
  number_of_groups 6
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 30
  temp_min_distance_group_placement 42
  actor_area 3050
  actor_area_radius 6
}

create_object SPEARMAN {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 3050
  temp_min_distance_group_placement 18
}

create_object ARCHER {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 3050
  temp_min_distance_group_placement 18
}
```

- **The treasure first.** 6 mines of 5 stone, 42 tiles from each other and at least 30 from the players. Each is the middle of an area with the number 3050, 6 tiles wide on every side.
- **The guards after it.** `actor_area_to_place_in 3050` lets them stand only inside such an area: one spearman and one archer for each treasure. Each block gives one guard to a camp.
- **Why 9320 is not too many.** Guards of one block keep 18 tiles apart. An area is only 12 tiles from side to side, so a second one of the same block finds no room there, and when every camp has its guard, the rest are not placed.
- **`set_gaia_unconvertible`** makes them enemies of everyone. Without it they join whoever finds them first. It must stand after `set_gaia_object_only`.

The order matters: nothing may stand in the file between the treasure and its guards that could take their places. On a small map fewer camps may fit than you ask for. Untested in the game.

---

### 303

> **They ask:** I expected guards at every treasure, and it does not work. Find the fault.
>
> ```rms
> create_object STONE {
>   number_of_objects 6
>   number_of_groups 5
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 30
>   temp_min_distance_group_placement 32
>   actor_area 4400
>   actor_area_radius 6
> }
>
> create_object SPEARMAN {
>   number_of_objects 9320
>   set_gaia_unconvertible
>   set_gaia_object_only
>   actor_area_to_place_in 4400
>   temp_min_distance_group_placement 20
> }
>
> create_object ARCHER {
>   number_of_objects 9320
>   set_gaia_unconvertible
>   set_gaia_object_only
>   actor_area_to_place_in 4400
>   temp_min_distance_group_placement 20
> }
> ```

**Vitruvius:** `set_gaia_unconvertible` stands before `set_gaia_object_only`, and the guide says plainly that it must come after it. Placed so, you cannot count on it.

Change the two lines round.

```rms
create_object STONE {
  number_of_objects 6
  number_of_groups 5
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 30
  temp_min_distance_group_placement 32
  actor_area 4400
  actor_area_radius 6
}

create_object SPEARMAN {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 4400
  temp_min_distance_group_placement 20
}

create_object ARCHER {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 4400
  temp_min_distance_group_placement 20
}
```

Everything else was sound, and I left it alone.

---

### 304

> **They ask:** I want every relic guarded by two wolves. Write it. Tell me where it goes.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object RELIC {
  number_of_objects 4
  set_gaia_object_only
  min_distance_to_players 40
  temp_min_distance_group_placement 38
  actor_area 1201
  actor_area_radius 5
}

create_object WOLF {
  number_of_objects 9320
  set_gaia_object_only
  actor_area_to_place_in 1201
  temp_min_distance_group_placement 28
}

create_object WOLF {
  number_of_objects 9320
  set_gaia_object_only
  actor_area_to_place_in 1201
  temp_min_distance_group_placement 28
}
```

- **The treasure first.** 4 relics, 38 tiles from each other and at least 40 from the players. Each is the middle of an area with the number 1201, 5 tiles wide on every side.
- **The guards after it.** `actor_area_to_place_in 1201` lets them stand only inside such an area: two wolves for each treasure. Each block gives one guard to a camp.
- **Why 9320 is not too many.** Guards of one block keep 28 tiles apart. An area is only 10 tiles from side to side, so a second one of the same block finds no room there, and when every camp has its guard, the rest are not placed.

The order matters: nothing may stand in the file between the treasure and its guards that could take their places. On a small map fewer camps may fit than you ask for. Untested in the game.

---

### 305

> **They ask:** Guard each neutral gold mine: two long swordsmen and one archer. There should be 5 of them on the map.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object GOLD {
  number_of_objects 7
  number_of_groups 5
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 40
  temp_min_distance_group_placement 35
  actor_area 1201
  actor_area_radius 5
}

create_object LONG_SWORDSMAN {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 1201
  temp_min_distance_group_placement 18
}

create_object LONG_SWORDSMAN {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 1201
  temp_min_distance_group_placement 18
}

create_object ARCHER {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 1201
  temp_min_distance_group_placement 18
}
```

- **The treasure first.** 5 mines of 7 gold, 35 tiles from each other and at least 40 from the players. Each is the middle of an area with the number 1201, 5 tiles wide on every side.
- **The guards after it.** `actor_area_to_place_in 1201` lets them stand only inside such an area: two long swordsmen and one archer for each treasure. Each block gives one guard to a camp.
- **Why 9320 is not too many.** Guards of one block keep 18 tiles apart. An area is only 10 tiles from side to side, so a second one of the same block finds no room there, and when every camp has its guard, the rest are not placed.
- **`set_gaia_unconvertible`** makes them enemies of everyone. Without it they join whoever finds them first. It must stand after `set_gaia_object_only`.

The order matters: nothing may stand in the file between the treasure and its guards that could take their places. On a small map fewer camps may fit than you ask for. Untested in the game.

---

### 306

> **They ask:** Build this for me, finished and ready to paste: snowy land: relics guarded by watch towers and some hills.

**Vitruvius:** Finished, from the first section to the last line.

- **The guards:** one watch tower for each relic, bound to it by the area 1234.

> *[Map of 4,101 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: SYNC_JDGrossrox, ZN@CircleArena and ZN@Wheel. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 307

> **They ask:** I expected guards at every treasure, and it does not work. Find the fault.
>
> ```rms
> create_object STONE {
>   number_of_objects 5
>   number_of_groups 5
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 30
>   temp_min_distance_group_placement 35
>   actor_area 1234
>   actor_area_radius 5
> }
>
> create_object WOLF {
>   number_of_objects 9320
>   set_gaia_object_only
>   actor_area_to_place_in 1234
>   temp_min_distance_group_placement 45
> }
> ```

**Vitruvius:** The guards of one block keep 45 tiles apart, but the treasures may be only 35 tiles from each other. When one has its guard, its neighbour is too near to get another, and stays bare.

Lower it to 20: more than the 10 tiles across one area, and no more than 35 less 10.

```rms
create_object STONE {
  number_of_objects 5
  number_of_groups 5
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 30
  temp_min_distance_group_placement 35
  actor_area 1234
  actor_area_radius 5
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

### 308

> **They ask:** I want every neutral gold mine guarded by one wolf. Write it.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object GOLD {
  number_of_objects 7
  number_of_groups 7
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 35
  temp_min_distance_group_placement 42
  actor_area 5150
  actor_area_radius 4
}

create_object WOLF {
  number_of_objects 9320
  set_gaia_object_only
  actor_area_to_place_in 5150
  temp_min_distance_group_placement 20
}
```

- **The treasure first.** 7 mines of 7 gold, 42 tiles from each other and at least 35 from the players. Each is the middle of an area with the number 5150, 4 tiles wide on every side.
- **The guards after it.** `actor_area_to_place_in 5150` lets them stand only inside such an area: one wolf for each treasure. Each block gives one guard to a camp.
- **Why 9320 is not too many.** Guards of one block keep 20 tiles apart. An area is only 8 tiles from side to side, so a second one of the same block finds no room there, and when every camp has its guard, the rest are not placed.

The order matters: nothing may stand in the file between the treasure and its guards that could take their places. On a small map fewer camps may fit than you ask for. Untested in the game.

---

### 309

> **They ask:** Check these lands, please.
>
> ```rms
> base_terrain WATER
>
> create_player_lands {
>   terrain_type DIRT
>   land_percent 40
>   base_size 12
>   left_border 6
>   right_border 6
>   top_border 6
>   bottom_border 6
>   circle_radius 36 0
>   clumping_factor 15
>   zone 1
>   other_zone_avoidance_distance 9
> }
>
> create_land {
>   terrain_type DESERT
>   land_percent 4
>   base_size 5
>   land_position 50 50
>   zone 2
>   land_id 77
>   other_zone_avoidance_distance 9
> }
> ```

**Vitruvius:** `zone 1` stands on the lands of the players. The same zone for all means that their lands may grow together, so you get one continent and not islands.

Take the line out. With no zone written, each player has his own.

```rms
base_terrain WATER

create_player_lands {
  terrain_type DIRT
  land_percent 40
  base_size 12
  left_border 6
  right_border 6
  top_border 6
  bottom_border 6
  circle_radius 36 0
  clumping_factor 15
  other_zone_avoidance_distance 9
}

create_land {
  terrain_type DESERT
  land_percent 4
  base_size 5
  land_position 50 50
  zone 2
  land_id 77
  other_zone_avoidance_distance 9
}
```

Everything else was sound, and I left it alone.

---

### 310

> **They ask:** How do I make a fair water map with an island for each player? The gap between them: 10 tiles.

**Vitruvius:** Under `<LAND_GENERATION>`:

```rms
base_terrain WATER

create_player_lands {
  terrain_type GRASS3
  land_percent 50
  base_size 9
  left_border 7
  right_border 7
  top_border 7
  bottom_border 7
  circle_radius 34 0
  clumping_factor 15
  other_zone_avoidance_distance 10
}
```

- No `zone` is written. That is the secret: each player then has a zone of his own, and lands of different zones keep apart.
- `other_zone_avoidance_distance 10` stops the growth 10 tiles before a land of another zone.
- `circle_radius 34 0` sets all players at the same distance from the middle. That, and the same size for all, is what makes it fair.

Untested in the game. On a small map with many players, lower the gap or the islands will be thin.

---

### 311

> **They ask:** My guarded treasures do not come out right. What is wrong?
>
> ```rms
> create_object RELIC {
>   number_of_objects 7
>   set_gaia_object_only
>   min_distance_to_players 30
>   temp_min_distance_group_placement 32
>   actor_area 1234
>   actor_area_radius 6
> }
>
> create_object LONG_SWORDSMAN {
>   number_of_objects 9320
>   set_gaia_object_only
>   actor_area_to_place_in 1234
>   temp_min_distance_group_placement 20
> }
>
> create_object LONG_SWORDSMAN {
>   number_of_objects 9320
>   set_gaia_object_only
>   actor_area_to_place_in 1234
>   temp_min_distance_group_placement 20
> }
>
> create_object ARCHER {
>   number_of_objects 9320
>   set_gaia_object_only
>   actor_area_to_place_in 1234
>   temp_min_distance_group_placement 20
> }
> ```

**Vitruvius:** These guards guard nothing: soldiers of Gaia join the first player who finds them, and he gets the men and the treasure.

Add `set_gaia_unconvertible` after `set_gaia_object_only`.

```rms
create_object RELIC {
  number_of_objects 7
  set_gaia_object_only
  min_distance_to_players 30
  temp_min_distance_group_placement 32
  actor_area 1234
  actor_area_radius 6
}

create_object LONG_SWORDSMAN {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 1234
  temp_min_distance_group_placement 20
}

create_object LONG_SWORDSMAN {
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

Everything else was sound, and I left it alone.

---

### 312

> **They ask:** Guard each neutral gold mine: three wolves. There should be 4 of them on the map.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object GOLD {
  number_of_objects 5
  number_of_groups 4
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 35
  temp_min_distance_group_placement 40
  actor_area 1201
  actor_area_radius 4
}

create_object WOLF {
  number_of_objects 9320
  set_gaia_object_only
  actor_area_to_place_in 1201
  temp_min_distance_group_placement 28
}

create_object WOLF {
  number_of_objects 9320
  set_gaia_object_only
  actor_area_to_place_in 1201
  temp_min_distance_group_placement 28
}

create_object WOLF {
  number_of_objects 9320
  set_gaia_object_only
  actor_area_to_place_in 1201
  temp_min_distance_group_placement 28
}
```

- **The treasure first.** 4 mines of 5 gold, 40 tiles from each other and at least 35 from the players. Each is the middle of an area with the number 1201, 4 tiles wide on every side.
- **The guards after it.** `actor_area_to_place_in 1201` lets them stand only inside such an area: three wolves for each treasure. Each block gives one guard to a camp.
- **Why 9320 is not too many.** Guards of one block keep 28 tiles apart. An area is only 8 tiles from side to side, so a second one of the same block finds no room there, and when every camp has its guard, the rest are not placed.

The order matters: nothing may stand in the file between the treasure and its guards that could take their places. On a small map fewer camps may fit than you ask for. Untested in the game.

---

### 313

> **They ask:** I want a complete map with green islands: an island for each player and small ones between them for treasure, a prize of gold on each small island, fish in the sea and some hills.

**Vitruvius:** Every section is there.

- **The lands:** The players have no `zone` written, so each has his own. The four small lands each have a different `zone`: without it they would all share one and could grow together.
- **The prize:** On each small island: 7 gold. All the small islands have the same `land_id`, so each of them gets all of this.

> *[Map of 5,073 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: CM_Atoll, GigaRandom(Standard) and ZN@PerfectForest. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 314

> **They ask:** A whole script, please: green land: relics guarded by knights and crossbowmen.

**Vitruvius:** Here it is, complete.

- **The guards:** one knight and one crossbowman for each relic, bound to it by the area 4400.

> *[Map of 4,302 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: Forest Michi, GigaRandom(Standard), SLU_Map_Pack_v2 and SYNC_JDGrossrox. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 315

> **They ask:** I want a complete map with desert islands: one ring of land shared by all the players, with an island in the middle, a prize of gold and relics on the middle one, watched by wolves and fish in the sea.

**Vitruvius:** Here it is, complete.

- **The lands:** `zone 1` is the same for all players, so their lands grow together. The middle has `zone 2` and stays apart.
- **The prize:** On the island in the middle: 8 gold, two relics and two wolves.

> *[Map of 4,123 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: Water Map Pack, WiC Contest Map Pack v1.0 and ZN@GlacialSprings. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 316

> **They ask:** Write the land section for an island for each player and small ones between them for treasure. The gap between them: 8 tiles.

**Vitruvius:** Under `<LAND_GENERATION>`:

```rms
base_terrain WATER

create_player_lands {
  terrain_type GRASS
  land_percent 35
  base_size 9
  left_border 6
  right_border 6
  top_border 6
  bottom_border 6
  circle_radius 36 0
  clumping_factor 15
  other_zone_avoidance_distance 8
}

create_land {
  terrain_type DIRT
  land_percent 1
  base_size 4
  zone 2
  land_id 21
  other_zone_avoidance_distance 8
}

create_land {
  terrain_type DIRT
  land_percent 1
  base_size 4
  zone 3
  land_id 21
  other_zone_avoidance_distance 8
}

create_land {
  terrain_type DIRT
  land_percent 1
  base_size 4
  zone 4
  land_id 21
  other_zone_avoidance_distance 8
}
```

- The players have no `zone` written, so each has his own. The three small lands each have a different `zone`: without it they would all share one and could grow together.
- `other_zone_avoidance_distance 8` stops the growth 8 tiles before a land of another zone. Every land must have this line, or it does not hold.
- `circle_radius 36 0` sets all players at the same distance from the middle. That, and the same size for all, is what makes it fair.
- `land_id 21` is the name by which you place objects on these islands later.

Untested in the game. On a small map with many players, lower the gap or the islands will be thin.

---

### 317

> **They ask:** These should be islands, but something is wrong. What?
>
> ```rms
> base_terrain WATER
>
> create_player_lands {
>   terrain_type GRASS
>   land_percent 45
>   base_size 10
>   left_border 6
>   right_border 6
>   top_border 6
>   bottom_border 6
>   circle_radius 38 0
>   clumping_factor 15
>   zone 1
>   other_zone_avoidance_distance 8
> }
>
> create_land {
>   terrain_type DESERT
>   land_percent 1
>   base_size 4
>   zone 2
>   land_id 21
>   other_zone_avoidance_distance 8
> }
>
> create_land {
>   terrain_type DESERT
>   land_percent 1
>   base_size 4
>   zone 3
>   land_id 21
>   other_zone_avoidance_distance 8
> }
>
> create_land {
>   terrain_type DESERT
>   land_percent 1
>   base_size 4
>   zone 4
>   land_id 21
>   other_zone_avoidance_distance 8
> }
>
> create_land {
>   terrain_type DESERT
>   land_percent 1
>   base_size 4
>   zone 5
>   land_id 21
>   other_zone_avoidance_distance 8
> }
>
> create_land {
>   terrain_type DESERT
>   land_percent 1
>   base_size 4
>   zone 6
>   land_id 21
>   other_zone_avoidance_distance 8
> }
> ```

**Vitruvius:** `zone 1` stands on the lands of the players. The same zone for all means that their lands may grow together, so you get one continent and not islands.

Take the line out. With no zone written, each player has his own.

```rms
base_terrain WATER

create_player_lands {
  terrain_type GRASS
  land_percent 45
  base_size 10
  left_border 6
  right_border 6
  top_border 6
  bottom_border 6
  circle_radius 38 0
  clumping_factor 15
  other_zone_avoidance_distance 8
}

create_land {
  terrain_type DESERT
  land_percent 1
  base_size 4
  zone 2
  land_id 21
  other_zone_avoidance_distance 8
}

create_land {
  terrain_type DESERT
  land_percent 1
  base_size 4
  zone 3
  land_id 21
  other_zone_avoidance_distance 8
}

create_land {
  terrain_type DESERT
  land_percent 1
  base_size 4
  zone 4
  land_id 21
  other_zone_avoidance_distance 8
}

create_land {
  terrain_type DESERT
  land_percent 1
  base_size 4
  zone 5
  land_id 21
  other_zone_avoidance_distance 8
}

create_land {
  terrain_type DESERT
  land_percent 1
  base_size 4
  zone 6
  land_id 21
  other_zone_avoidance_distance 8
}
```

Everything else was sound, and I left it alone.

---

### 318

> **They ask:** I expected guards at every treasure, and it does not work. Find the fault.
>
> ```rms
> create_object GOLD {
>   number_of_objects 6
>   number_of_groups 5
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 35
>   temp_min_distance_group_placement 32
>   actor_area 1234
>   actor_area_radius 5
> }
>
> create_object WOLF {
>   number_of_objects 9320
>   set_gaia_object_only
>   actor_area_to_place_in 1234
>   temp_min_distance_group_placement 42
> }
>
> create_object WOLF {
>   number_of_objects 9320
>   set_gaia_object_only
>   actor_area_to_place_in 1234
>   temp_min_distance_group_placement 42
> }
>
> create_object WOLF {
>   number_of_objects 9320
>   set_gaia_object_only
>   actor_area_to_place_in 1234
>   temp_min_distance_group_placement 42
> }
> ```

**Vitruvius:** The guards of one block keep 42 tiles apart, but the treasures may be only 32 tiles from each other. When one has its guard, its neighbour is too near to get another, and stays bare.

Lower it to 20: more than the 10 tiles across one area, and no more than 32 less 10.

```rms
create_object GOLD {
  number_of_objects 6
  number_of_groups 5
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 35
  temp_min_distance_group_placement 32
  actor_area 1234
  actor_area_radius 5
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

### 319

> **They ask:** I do not want relics near the centre. How do I forbid it?

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
if TINY_MAP
  create_actor_area 60 60 900 15
elseif SMALL_MAP
  create_actor_area 72 72 900 18
elseif MEDIUM_MAP
  create_actor_area 84 84 900 21
elseif LARGE_MAP
  create_actor_area 100 100 900 25
elseif HUGE_MAP
  create_actor_area 110 110 900 27
elseif GIGANTIC_MAP
  create_actor_area 120 120 900 30
elseif LUDIKRIS_MAP
  create_actor_area 240 240 900 60
endif

create_object RELIC {
  number_of_objects 8
  set_gaia_object_only
  min_distance_to_players 30
  temp_min_distance_group_placement 20
  avoid_actor_area 900
}
```

- `create_actor_area` counts in tiles, not in percent. So each size of map needs its own line, and the middle is half the side: 60 on a Tiny map of 120, 120 on a Gigantic one of 240.
- The last number is how far the area reaches: here the side divided by 8.
- `avoid_actor_area 900` then keeps relics out of it.

Untested in the game.

---

### 320

> **They ask:** Make me a whole map: dry islands: an island for each player and a neutral one in the middle, a prize of gold and relics on the middle one, fish in the sea and some hills.

**Vitruvius:** Finished, from the first section to the last line.

- **The lands:** The players have no `zone` of theirs written, so each has his own. The middle land has `zone 2`, which no player has.
- **The prize:** On the island in the middle: 8 gold and two relics.

> *[Map of 4,372 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: SYNC_Ghost_Lake, SYNC_Golden_Crater and SYNC_JDGrossrox. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 321

> **They ask:** How do I make a mining camp stand next to the gold?

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object GOLD {
  number_of_objects 4
  set_tight_grouping
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 16
  max_distance_to_players 20
  actor_area 140
  actor_area_radius 7
}

create_object MINING_CAMP {
  set_place_for_every_player
  actor_area_to_place_in 140
  override_actor_radius_if_required
}
```

- Each player gets 4 gold, 16 to 20 tiles from home.
- His mining camp may stand only in the area of that gold. `override_actor_radius_if_required` widens the area if the building does not fit.
- Both blocks have `set_place_for_every_player`, and that is needed: only objects of a player may be put into the area of a player.

Untested in the game.

---

### 322

> **They ask:** Make me a whole map: snowy land: gold mines guarded by watch towers and some hills.

**Vitruvius:** Every section is there.

- **The guards:** one watch tower for each mine, bound to it by the area 7300.

> *[Map of 4,217 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: SLU_Map_Pack_v2, SYNC_Shallow_Web and ZN@Wheel. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 323

> **They ask:** Look over this block before I use it.
>
> ```rms
> create_object GOLD {
>   number_of_objects 7
>   number_of_groups 5
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 40
>   temp_min_distance_group_placement 38
> }
>
> create_object WATCH_TOWER {
>   number_of_objects 9320
>   set_gaia_object_only
>   set_gaia_unconvertible
>   actor_area_to_place_in 7300
>   temp_min_distance_group_placement 18
> }
>
> create_object SPEARMAN {
>   number_of_objects 9320
>   set_gaia_object_only
>   set_gaia_unconvertible
>   actor_area_to_place_in 7300
>   temp_min_distance_group_placement 18
> }
> ```

**Vitruvius:** The guards look for the area 7300, and nobody makes it.

Give the gold mine `actor_area 7300` and a radius.

```rms
create_object GOLD {
  number_of_objects 7
  number_of_groups 5
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 40
  temp_min_distance_group_placement 38
  actor_area 7300
  actor_area_radius 6
}

create_object WATCH_TOWER {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 7300
  temp_min_distance_group_placement 18
}

create_object SPEARMAN {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 7300
  temp_min_distance_group_placement 18
}
```

Everything else was sound, and I left it alone.

---

### 324

> **They ask:** Build this for me, finished and ready to paste: snowy islands: one island for each team and fish in the sea.

**Vitruvius:** Dictum, factum. The whole map:

- **The lands:** `set_zone_by_team` gives allies the same zone, so their lands may touch. Enemies have another zone and stay apart.

> *[Map of 3,216 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: GigaRandom(Standard). The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 325

> **They ask:** How do I make a mining camp stand next to the gold? And tell me why it works.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object GOLD {
  number_of_objects 6
  set_tight_grouping
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 16
  max_distance_to_players 20
  actor_area 8
  actor_area_radius 4
}

create_object MINING_CAMP {
  set_place_for_every_player
  actor_area_to_place_in 8
  override_actor_radius_if_required
}
```

- Each player gets 6 gold, 16 to 20 tiles from home.
- His mining camp may stand only in the area of that gold. `override_actor_radius_if_required` widens the area if the building does not fit.
- Both blocks have `set_place_for_every_player`, and that is needed: only objects of a player may be put into the area of a player.

Untested in the game.

---

### 326

> **They ask:** These should be islands, but something is wrong. What?
>
> ```rms
> base_terrain WATER
>
> create_player_lands {
>   terrain_type GRASS2
>   land_percent 40
>   base_size 9
>   left_border 6
>   right_border 6
>   top_border 6
>   bottom_border 6
>   circle_radius 34 0
>   clumping_factor 15
>   other_zone_avoidance_distance 9
> }
>
> create_land {
>   terrain_type DIRT
>   land_percent 6
>   base_size 5
>   land_position 50 50
>   zone 2
>   land_id 77
> }
> ```

**Vitruvius:** One of the neutral lands has no `other_zone_avoidance_distance`. Both lands must have it, or nothing keeps them apart, and the coasts may touch.

Give it `other_zone_avoidance_distance 9` like the others.

```rms
base_terrain WATER

create_player_lands {
  terrain_type GRASS2
  land_percent 40
  base_size 9
  left_border 6
  right_border 6
  top_border 6
  bottom_border 6
  circle_radius 34 0
  clumping_factor 15
  other_zone_avoidance_distance 9
}

create_land {
  terrain_type DIRT
  land_percent 6
  base_size 5
  land_position 50 50
  zone 2
  land_id 77
  other_zone_avoidance_distance 9
}
```

Everything else was sound, and I left it alone.

---

### 327

> **They ask:** Each player should start with a lumber camp at the nearest wood, and villagers there.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object LUMBER_CAMP {
  set_place_for_every_player
  max_distance_to_players 45
  place_on_forest_zone
  find_closest
  actor_area 8
  actor_area_radius 4
}

create_object VILLAGER {
  set_place_for_every_player
  number_of_objects 4
  actor_area_to_place_in 8
  find_closest
}
```

- `place_on_forest_zone` and `find_closest` together put the lumber camp at the nearest wood.
- Four villagers stand in its area, ready to cut.
- Both blocks have `set_place_for_every_player`, and that is needed: only objects of a player may be put into the area of a player.

Untested in the game.

---

[Next page](joined_v1_07.md)
