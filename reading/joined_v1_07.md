# Pieces that work together: guards, islands, prizes, whole maps, page 7 of 9

### 329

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

### 330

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

### 331

> **They ask:** I want every relic guarded by two long swordsmen and one archer. Write it.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object RELIC {
  number_of_objects 6
  set_gaia_object_only
  min_distance_to_players 30
  temp_min_distance_group_placement 35
  actor_area 4400
  actor_area_radius 5
}

create_object LONG_SWORDSMAN {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 4400
  temp_min_distance_group_placement 18
}

create_object LONG_SWORDSMAN {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 4400
  temp_min_distance_group_placement 18
}

create_object ARCHER {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 4400
  temp_min_distance_group_placement 18
}
```

- **The treasure first.** 6 relics, 35 tiles from each other and at least 30 from the players. Each is the middle of an area with the number 4400, 5 tiles wide on every side.
- **The guards after it.** `actor_area_to_place_in 4400` lets them stand only inside such an area: two long swordsmen and one archer for each treasure. Each block gives one guard to a camp.
- **Why 9320 is not too many.** Guards of one block keep 18 tiles apart. An area is only 10 tiles from side to side, so a second one of the same block finds no room there, and when every camp has its guard, the rest are not placed.
- **`set_gaia_unconvertible`** makes them enemies of everyone. Without it they join whoever finds them first. It must stand after `set_gaia_object_only`.

The order matters: nothing may stand in the file between the treasure and its guards that could take their places. On a small map fewer camps may fit than you ask for. Untested in the game.

---

### 332

> **They ask:** A whole script, please: green islands: an island for each player and a neutral one in the middle, a prize of gold on the middle one, watched by wolves and fish in the sea.

**Vitruvius:** Every section is there.

- **The lands:** The players have no `zone` of theirs written, so each has his own. The middle land has `zone 2`, which no player has.
- **The prize:** On the island in the middle: 5 gold and three wolves.

> *[Map of 3,803 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: SYNC_Islands and SYNC_Scandinavia. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 333

> **They ask:** Relics: `temp_min_distance_group_placement 60`, `actor_area_radius 7`. What spacing do I give the guards so that no relic stays bare and none gets two from one block?

**Vitruvius:** More than 14, and at most 46.

- **More than 14:** the area reaches 7 tiles on each side, so it is 14 tiles across. Guards farther apart than that cannot both stand in it. (Measured from corner to corner it is a little more, so do not go close to 14.)
- **At most 46:** two relics are 60 tiles apart or more, and each guard may stand up to 7 tiles to the wrong side. 60 less 7 less 7 is 46. Above that, a guard at one relic can keep the next relic from getting one.

I would take 31. This is reckoning on the rules of the guide, not a measurement in the game.

---

### 334

> **They ask:** My guarded treasures do not come out right. What is wrong?
>
> ```rms
> create_object STONE {
>   number_of_objects 7
>   number_of_groups 5
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 30
>   temp_min_distance_group_placement 42
>   actor_area 2100
>   actor_area_radius 6
> }
>
> create_object WOLF {
>   number_of_objects 9320
>   set_gaia_object_only
>   temp_min_distance_group_placement 25
> }
> ```

**Vitruvius:** Nothing ties the guards to the stone mine. With 9320 asked for, they fill the whole map, one every 25 tiles, towns included.

Put `actor_area_to_place_in 2100` back.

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
  temp_min_distance_group_placement 25
}
```

Everything else was sound, and I left it alone.

---

### 335

> **They ask:** I want every relic guarded by two wolves. Write it. Explain the numbers.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object RELIC {
  number_of_objects 5
  set_gaia_object_only
  min_distance_to_players 35
  temp_min_distance_group_placement 35
  actor_area 5150
  actor_area_radius 4
}

create_object WOLF {
  number_of_objects 9320
  set_gaia_object_only
  actor_area_to_place_in 5150
  temp_min_distance_group_placement 18
}

create_object WOLF {
  number_of_objects 9320
  set_gaia_object_only
  actor_area_to_place_in 5150
  temp_min_distance_group_placement 18
}
```

- **The treasure first.** 5 relics, 35 tiles from each other and at least 35 from the players. Each is the middle of an area with the number 5150, 4 tiles wide on every side.
- **The guards after it.** `actor_area_to_place_in 5150` lets them stand only inside such an area: two wolves for each treasure. Each block gives one guard to a camp.
- **Why 9320 is not too many.** Guards of one block keep 18 tiles apart. An area is only 8 tiles from side to side, so a second one of the same block finds no room there, and when every camp has its guard, the rest are not placed.

The order matters: nothing may stand in the file between the treasure and its guards that could take their places. On a small map fewer camps may fit than you ask for. Untested in the game.

---

### 336

> **They ask:** How do I put two skirmishers and one spearman beside each neutral gold mine?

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
  actor_area_radius 4
}

create_object SKIRMISHER {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 1201
  temp_min_distance_group_placement 22
}

create_object SKIRMISHER {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 1201
  temp_min_distance_group_placement 22
}

create_object SPEARMAN {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 1201
  temp_min_distance_group_placement 22
}
```

- **The treasure first.** 5 mines of 7 gold, 35 tiles from each other and at least 40 from the players. Each is the middle of an area with the number 1201, 4 tiles wide on every side.
- **The guards after it.** `actor_area_to_place_in 1201` lets them stand only inside such an area: two skirmishers and one spearman for each treasure. Each block gives one guard to a camp.
- **Why 9320 is not too many.** Guards of one block keep 22 tiles apart. An area is only 8 tiles from side to side, so a second one of the same block finds no room there, and when every camp has its guard, the rest are not placed.
- **`set_gaia_unconvertible`** makes them enemies of everyone. Without it they join whoever finds them first. It must stand after `set_gaia_object_only`.

The order matters: nothing may stand in the file between the treasure and its guards that could take their places. On a small map fewer camps may fit than you ask for. Untested in the game.

---

### 337

> **They ask:** How do I put two skirmishers and one spearman beside each relic?

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object RELIC {
  number_of_objects 6
  set_gaia_object_only
  min_distance_to_players 30
  temp_min_distance_group_placement 32
  actor_area 7300
  actor_area_radius 6
}

create_object SKIRMISHER {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 7300
  temp_min_distance_group_placement 20
}

create_object SKIRMISHER {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 7300
  temp_min_distance_group_placement 20
}

create_object SPEARMAN {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 7300
  temp_min_distance_group_placement 20
}
```

- **The treasure first.** 6 relics, 32 tiles from each other and at least 30 from the players. Each is the middle of an area with the number 7300, 6 tiles wide on every side.
- **The guards after it.** `actor_area_to_place_in 7300` lets them stand only inside such an area: two skirmishers and one spearman for each treasure. Each block gives one guard to a camp.
- **Why 9320 is not too many.** Guards of one block keep 20 tiles apart. An area is only 12 tiles from side to side, so a second one of the same block finds no room there, and when every camp has its guard, the rest are not placed.
- **`set_gaia_unconvertible`** makes them enemies of everyone. Without it they join whoever finds them first. It must stand after `set_gaia_object_only`.

The order matters: nothing may stand in the file between the treasure and its guards that could take their places. On a small map fewer camps may fit than you ask for. Untested in the game.

---

### 338

> **They ask:** I expected guards at every treasure, and it does not work. Find the fault.
>
> ```rms
> create_object RELIC {
>   number_of_objects 4
>   set_gaia_object_only
>   min_distance_to_players 35
>   temp_min_distance_group_placement 38
>   actor_area 2100
>   actor_area_radius 5
> }
>
> create_object SKIRMISHER {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_gaia_unconvertible
>   actor_area_to_place_in 2100
>   temp_min_distance_group_placement 25
> }
>
> create_object SKIRMISHER {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_gaia_unconvertible
>   actor_area_to_place_in 2100
>   temp_min_distance_group_placement 25
> }
>
> create_object SPEARMAN {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_gaia_unconvertible
>   actor_area_to_place_in 2100
>   temp_min_distance_group_placement 25
> }
> ```

**Vitruvius:** The relic belongs to no player, so its area is a common one. Objects with `set_place_for_every_player` do not belong in a common area: the guide warns against it, and you cannot count on where they will stand.

Take `set_place_for_every_player` out of the guards.

```rms
create_object RELIC {
  number_of_objects 4
  set_gaia_object_only
  min_distance_to_players 35
  temp_min_distance_group_placement 38
  actor_area 2100
  actor_area_radius 5
}

create_object SKIRMISHER {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 2100
  temp_min_distance_group_placement 25
}

create_object SKIRMISHER {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 2100
  temp_min_distance_group_placement 25
}

create_object SPEARMAN {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 2100
  temp_min_distance_group_placement 25
}
```

Everything else was sound, and I left it alone.

---

### 339

> **They ask:** I want every relic guarded by two wolves. Write it.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object RELIC {
  number_of_objects 4
  set_gaia_object_only
  min_distance_to_players 40
  temp_min_distance_group_placement 42
  actor_area 5150
  actor_area_radius 6
}

create_object WOLF {
  number_of_objects 9320
  set_gaia_object_only
  actor_area_to_place_in 5150
  temp_min_distance_group_placement 18
}

create_object WOLF {
  number_of_objects 9320
  set_gaia_object_only
  actor_area_to_place_in 5150
  temp_min_distance_group_placement 18
}
```

- **The treasure first.** 4 relics, 42 tiles from each other and at least 40 from the players. Each is the middle of an area with the number 5150, 6 tiles wide on every side.
- **The guards after it.** `actor_area_to_place_in 5150` lets them stand only inside such an area: two wolves for each treasure. Each block gives one guard to a camp.
- **Why 9320 is not too many.** Guards of one block keep 18 tiles apart. An area is only 12 tiles from side to side, so a second one of the same block finds no room there, and when every camp has its guard, the rest are not placed.

The order matters: nothing may stand in the file between the treasure and its guards that could take their places. On a small map fewer camps may fit than you ask for. Untested in the game.

---

### 340

> **They ask:** My relics stand 55 tiles apart, each with an actor area of radius 7. How far apart should I keep the guards, if each relic is to get one?

**Vitruvius:** More than 14, and at most 41.

- **More than 14:** the area reaches 7 tiles on each side, so it is 14 tiles across. Guards farther apart than that cannot both stand in it. (Measured from corner to corner it is a little more, so do not go close to 14.)
- **At most 41:** two relics are 55 tiles apart or more, and each guard may stand up to 7 tiles to the wrong side. 55 less 7 less 7 is 41. Above that, a guard at one relic can keep the next relic from getting one.

I would take 28. This is reckoning on the rules of the guide, not a measurement in the game.

---

### 341

> **They ask:** Build this for me, finished and ready to paste: dry land: relics guarded by wolves and a mill with deer for each player.

**Vitruvius:** Every section is there.

- **The guards:** one wolf for each relic, bound to it by the area 3050.
- **The camps:** Each player gets a mill 17 to 20 tiles from home, with the area 220 around it.

> *[Map of 3,952 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: BLACK_GOLDRUSH, EYE_OF_SAURON and SYNC_Fortress. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 342

> **They ask:** Look over this block before I use it.
>
> ```rms
> create_object RELIC {
>   number_of_objects 7
>   set_gaia_object_only
>   min_distance_to_players 35
>   temp_min_distance_group_placement 38
>   actor_area 1201
>   actor_area_radius 5
> }
>
> create_object WATCH_TOWER {
>   number_of_objects 9320
>   set_gaia_unconvertible
>   set_gaia_object_only
>   actor_area_to_place_in 1201
>   temp_min_distance_group_placement 28
> }
>
> create_object SPEARMAN {
>   number_of_objects 9320
>   set_gaia_unconvertible
>   set_gaia_object_only
>   actor_area_to_place_in 1201
>   temp_min_distance_group_placement 28
> }
> ```

**Vitruvius:** `set_gaia_unconvertible` stands before `set_gaia_object_only`, and the guide says plainly that it must come after it. Placed so, you cannot count on it.

Change the two lines round.

```rms
create_object RELIC {
  number_of_objects 7
  set_gaia_object_only
  min_distance_to_players 35
  temp_min_distance_group_placement 38
  actor_area 1201
  actor_area_radius 5
}

create_object WATCH_TOWER {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 1201
  temp_min_distance_group_placement 28
}

create_object SPEARMAN {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 1201
  temp_min_distance_group_placement 28
}
```

Everything else was sound, and I left it alone.

---

### 343

> **They ask:** Why do my islands touch, although one of them has `other_zone_avoidance_distance 10`?

**Vitruvius:** Because **both** lands need the line. If only one has it, nothing keeps them apart. If both have it with different numbers, the smaller one counts. And if the two lands share a zone, the distance does not hold for their growth at all.

---

### 344

> **They ask:** These should be islands, but something is wrong. What?
>
> ```rms
> base_terrain GRASS
>
> create_player_lands {
>   terrain_type GRASS
>   land_percent 45
>   base_size 9
>   left_border 7
>   right_border 7
>   top_border 7
>   bottom_border 7
>   clumping_factor 15
>   set_zone_by_team
>   other_zone_avoidance_distance 12
> }
> ```

**Vitruvius:** `base_terrain GRASS` fills the map with the same ground as the lands. The gaps are there, but there is no water in them.

The ground between islands must be water: `base_terrain WATER`.

```rms
base_terrain WATER

create_player_lands {
  terrain_type GRASS
  land_percent 45
  base_size 9
  left_border 7
  right_border 7
  top_border 7
  bottom_border 7
  clumping_factor 15
  set_zone_by_team
  other_zone_avoidance_distance 12
}
```

Everything else was sound, and I left it alone.

---

### 345

> **They ask:** These should be islands, but something is wrong. What?
>
> ```rms
> base_terrain WATER
>
> create_player_lands {
>   terrain_type DESERT
>   land_percent 45
>   base_size 10
>   left_border 5
>   right_border 5
>   top_border 5
>   bottom_border 5
>   circle_radius 36 0
>   clumping_factor 15
>   zone 1
>   other_zone_avoidance_distance 8
> }
>
> create_land {
>   terrain_type GRASS2
>   land_percent 8
>   base_size 5
>   land_position 50 50
>   zone 2
>   land_id 13
>   other_zone_avoidance_distance 8
> }
> ```

**Vitruvius:** `zone 1` stands on the lands of the players. The same zone for all means that their lands may grow together, so you get one continent and not islands.

Take the line out. With no zone written, each player has his own.

```rms
base_terrain WATER

create_player_lands {
  terrain_type DESERT
  land_percent 45
  base_size 10
  left_border 5
  right_border 5
  top_border 5
  bottom_border 5
  circle_radius 36 0
  clumping_factor 15
  other_zone_avoidance_distance 8
}

create_land {
  terrain_type GRASS2
  land_percent 8
  base_size 5
  land_position 50 50
  zone 2
  land_id 13
  other_zone_avoidance_distance 8
}
```

Everything else was sound, and I left it alone.

---

### 346

> **They ask:** I want every relic guarded by two jaguars. Write it. And tell me why it works.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object RELIC {
  number_of_objects 7
  set_gaia_object_only
  min_distance_to_players 40
  temp_min_distance_group_placement 40
  actor_area 1201
  actor_area_radius 5
}

create_object JAGUAR {
  number_of_objects 9320
  set_gaia_object_only
  actor_area_to_place_in 1201
  temp_min_distance_group_placement 25
}

create_object JAGUAR {
  number_of_objects 9320
  set_gaia_object_only
  actor_area_to_place_in 1201
  temp_min_distance_group_placement 25
}
```

- **The treasure first.** 7 relics, 40 tiles from each other and at least 40 from the players. Each is the middle of an area with the number 1201, 5 tiles wide on every side.
- **The guards after it.** `actor_area_to_place_in 1201` lets them stand only inside such an area: two jaguars for each treasure. Each block gives one guard to a camp.
- **Why 9320 is not too many.** Guards of one block keep 25 tiles apart. An area is only 10 tiles from side to side, so a second one of the same block finds no room there, and when every camp has its guard, the rest are not placed.

The order matters: nothing may stand in the file between the treasure and its guards that could take their places. On a small map fewer camps may fit than you ask for. Untested in the game.

---

### 347

> **They ask:** Build this for me, finished and ready to paste: snowy land: relics guarded by jaguars.

**Vitruvius:** Dictum, factum. The whole map:

- **The guards:** two jaguars for each relic, bound to it by the area 6060.

> *[Map of 4,133 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: BOP_Drought, SYNC_Black_Forest, SYNC_Golden_Hill and ZN@WaterWars. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 348

> **They ask:** These should be islands, but something is wrong. What?
>
> ```rms
> base_terrain WATER
>
> create_player_lands {
>   terrain_type GRASS3
>   land_percent 55
>   base_size 10
>   left_border 8
>   right_border 8
>   top_border 8
>   bottom_border 8
>   circle_radius 34 0
>   clumping_factor 15
>   land_id 51
>   other_zone_avoidance_distance 10
> }
> ```

**Vitruvius:** `land_id` in `create_player_lands` takes the lands away from `set_place_for_every_player`. The islands appear, but no Town Center, no villagers and no mines.

Take `land_id` out of the players' lands. It belongs on neutral lands only.

```rms
base_terrain WATER

create_player_lands {
  terrain_type GRASS3
  land_percent 55
  base_size 10
  left_border 8
  right_border 8
  top_border 8
  bottom_border 8
  circle_radius 34 0
  clumping_factor 15
  other_zone_avoidance_distance 10
}
```

Everything else was sound, and I left it alone.

---

### 349

> **They ask:** Make me a whole map: green land: gold mines guarded by jaguars and some hills.

**Vitruvius:** Finished, from the first section to the last line.

- **The guards:** two jaguars for each mine, bound to it by the area 7300.

> *[Map of 4,872 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: SYNC_Baltic, SYNC_Twin_Puddles and TWINPUDDLES. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 350

> **They ask:** A whole script, please: dry islands: an island for each player and a neutral one in the middle, a prize of gold and relics on the middle one, fish in the sea and some hills.

**Vitruvius:** Here it is, complete.

- **The lands:** The players have no `zone` of theirs written, so each has his own. The middle land has `zone 2`, which no player has.
- **The prize:** On the island in the middle: 5 gold and one relic.

> *[Map of 4,369 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: EGC_Desert, NC_XMAS_TREE and SYNC_Two_Rivers. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 351

> **They ask:** Each player should start with a lumber camp at the nearest wood, and villagers there. Explain the numbers.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object LUMBER_CAMP {
  set_place_for_every_player
  max_distance_to_players 50
  place_on_forest_zone
  find_closest
  actor_area 140
  actor_area_radius 6
}

create_object VILLAGER {
  set_place_for_every_player
  number_of_objects 4
  actor_area_to_place_in 140
  find_closest
}
```

- `place_on_forest_zone` and `find_closest` together put the lumber camp at the nearest wood.
- Four villagers stand in its area, ready to cut.
- Both blocks have `set_place_for_every_player`, and that is needed: only objects of a player may be put into the area of a player.

Untested in the game.

---

### 352

> **They ask:** Make me a whole map: dry land: gold mines guarded by watch towers and spearmen and some hills.

**Vitruvius:** Here it is, complete.

- **The guards:** one watch tower and one spearman for each mine, bound to it by the area 3050.

> *[Map of 5,169 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: EGC_Desert, STARDOM, SYNC_Cross and SYNC_JDGrossrox. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 353

> **They ask:** I want a complete map with green land: gold mines guarded by watch towers and a lumber camp with villagers at the nearest wood for each player.

**Vitruvius:** Here it is, complete.

- **The guards:** one watch tower for each mine, bound to it by the area 7300.
- **The camps:** `place_on_forest_zone` and `find_closest` together put the lumber camp at the nearest wood.

> *[Map of 4,886 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: NC_XMAS_TREE, SYNC_Black_Forest, ZN@PerfectForest and ZN@Wheel. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 354

> **They ask:** Guard each relic: one spearman and one archer. There should be 6 of them on the map.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object RELIC {
  number_of_objects 6
  set_gaia_object_only
  min_distance_to_players 35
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

- **The treasure first.** 6 relics, 32 tiles from each other and at least 35 from the players. Each is the middle of an area with the number 4400, 6 tiles wide on every side.
- **The guards after it.** `actor_area_to_place_in 4400` lets them stand only inside such an area: one spearman and one archer for each treasure. Each block gives one guard to a camp.
- **Why 9320 is not too many.** Guards of one block keep 20 tiles apart. An area is only 12 tiles from side to side, so a second one of the same block finds no room there, and when every camp has its guard, the rest are not placed.
- **`set_gaia_unconvertible`** makes them enemies of everyone. Without it they join whoever finds them first. It must stand after `set_gaia_object_only`.

The order matters: nothing may stand in the file between the treasure and its guards that could take their places. On a small map fewer camps may fit than you ask for. Untested in the game.

---

### 355

> **They ask:** Make me a whole map: green land: relics guarded by watch towers and spearmen.

**Vitruvius:** Dictum, factum. The whole map:

- **The guards:** one watch tower and one spearman for each relic, bound to it by the area 7300.

> *[Map of 4,904 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: ES@Shipwreck_v2, SYNC_Scandinavia, WSVG_nC@Decentring and ZN@Wheel. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 356

> **They ask:** Guard each relic: one knight and one crossbowman. There should be 6 of them on the map.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object RELIC {
  number_of_objects 6
  set_gaia_object_only
  min_distance_to_players 40
  temp_min_distance_group_placement 40
  actor_area 1201
  actor_area_radius 4
}

create_object KNIGHT {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 1201
  temp_min_distance_group_placement 28
}

create_object CROSSBOWMAN {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 1201
  temp_min_distance_group_placement 28
}
```

- **The treasure first.** 6 relics, 40 tiles from each other and at least 40 from the players. Each is the middle of an area with the number 1201, 4 tiles wide on every side.
- **The guards after it.** `actor_area_to_place_in 1201` lets them stand only inside such an area: one knight and one crossbowman for each treasure. Each block gives one guard to a camp.
- **Why 9320 is not too many.** Guards of one block keep 28 tiles apart. An area is only 8 tiles from side to side, so a second one of the same block finds no room there, and when every camp has its guard, the rest are not placed.
- **`set_gaia_unconvertible`** makes them enemies of everyone. Without it they join whoever finds them first. It must stand after `set_gaia_object_only`.

The order matters: nothing may stand in the file between the treasure and its guards that could take their places. On a small map fewer camps may fit than you ask for. Untested in the game.

---

### 357

> **They ask:** Find the fault in my land section.
>
> ```rms
> base_terrain WATER
>
> create_player_lands {
>   terrain_type SNOW
>   land_percent 45
>   base_size 10
>   left_border 7
>   right_border 7
>   top_border 7
>   bottom_border 7
>   circle_radius 38 0
>   clumping_factor 15
>   zone 1
>   other_zone_avoidance_distance 9
> }
>
> create_land {
>   terrain_type DIRT
>   land_percent 4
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
  land_percent 45
  base_size 10
  left_border 7
  right_border 7
  top_border 7
  bottom_border 7
  circle_radius 38 0
  clumping_factor 15
  zone 1
  other_zone_avoidance_distance 9
}

create_land {
  terrain_type DIRT
  land_percent 4
  base_size 5
  land_position 50 50
  zone 2
  land_id 21
  other_zone_avoidance_distance 9
}
```

Everything else was sound, and I left it alone.

---

### 358

> **They ask:** I expected guards at every treasure, and it does not work. Find the fault.
>
> ```rms
> create_object RELIC {
>   number_of_objects 4
>   set_gaia_object_only
>   min_distance_to_players 40
>   temp_min_distance_group_placement 35
>   actor_area 2100
>   actor_area_radius 5
> }
>
> create_object WATCH_TOWER {
>   number_of_objects 9320
>   set_gaia_object_only
>   set_gaia_unconvertible
>   actor_area_to_place_in 2101
>   temp_min_distance_group_placement 25
> }
>
> create_object SPEARMAN {
>   number_of_objects 9320
>   set_gaia_object_only
>   set_gaia_unconvertible
>   actor_area_to_place_in 2101
>   temp_min_distance_group_placement 25
> }
> ```

**Vitruvius:** The relic makes the area 2100, but the guards look for 2101. Two numbers, so two strangers.

Write the same number in both.

```rms
create_object RELIC {
  number_of_objects 4
  set_gaia_object_only
  min_distance_to_players 40
  temp_min_distance_group_placement 35
  actor_area 2100
  actor_area_radius 5
}

create_object WATCH_TOWER {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 2100
  temp_min_distance_group_placement 25
}

create_object SPEARMAN {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 2100
  temp_min_distance_group_placement 25
}
```

Everything else was sound, and I left it alone.

---

### 359

> **They ask:** A whole script, please: snowy islands: one ring of land shared by all the players, with an island in the middle, a prize of gold and relics on the middle one and fish in the sea.

**Vitruvius:** Every section is there.

- **The lands:** `zone 1` is the same for all players, so their lands grow together. The middle has `zone 2` and stays apart.
- **The prize:** On the island in the middle: 5 gold and two relics.

> *[Map of 3,538 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: Anatolia_v4 and ZN@Wheel. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 360

> **They ask:** The relics on this map are too easy to take. Put one long swordsman and one archer beside each. Give me the whole file.
>
> > *[Map of 5,505 characters, whole in the lesson itself.]*

**Vitruvius:** - The relics come first, and each makes an area 1234, 4 tiles on every side.
- After them stand the guards, one long swordsman and one archer for each relic, bound to that area by `actor_area_to_place_in 1234`.
- I set the relics 30 tiles apart, where they had 20, so that the camps do not run into each other.
- `set_gaia_unconvertible` keeps them enemies of everyone. Without it they would join the first player who finds them.

The whole map:

> *[Map of 5,894 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it.

---

### 361

> **They ask:** The relics on this map are too easy to take. Put one spearman and one archer beside each. Give me the whole file.
>
> > *[Map of 5,216 characters, whole in the lesson itself.]*

**Vitruvius:** - The relics come first, and each makes an area 1234, 5 tiles on every side.
- After them stand the guards, one spearman and one archer for each relic, bound to that area by `actor_area_to_place_in 1234`.
- I set the relics 30 tiles apart, where they had 20, so that the camps do not run into each other.
- `set_gaia_unconvertible` keeps them enemies of everyone. Without it they would join the first player who finds them.

The whole map:

> *[Map of 5,592 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it.

---

### 362

> **They ask:** Make me a whole map: green islands: an island for each player, fish in the sea, relics guarded by knights and some hills.

**Vitruvius:** Finished, from the first section to the last line.

- **The lands:** No `zone` is written. That is the secret: each player then has a zone of his own, and lands of different zones keep apart.
- **The guards:** two knights for each relic, bound to it by the area 2100.

> *[Map of 4,624 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: SYNC_Black_Forest, SYNC_Migration and SYNC_Seize_the_Hump. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 363

> **They ask:** Make me a whole map: green islands: one island for each team, fish in the sea and some hills.

**Vitruvius:** Dictum, factum. The whole map:

- **The lands:** `set_zone_by_team` gives allies the same zone, so their lands may touch. Enemies have another zone and stay apart.

> *[Map of 4,245 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: SYNC_Black_Forest, SYNC_Golden_Hill and WSVG_Sand_Maze. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 364

> **They ask:** Look over this block before I use it.
>
> ```rms
> create_object RELIC {
>   number_of_objects 4
>   set_gaia_object_only
>   min_distance_to_players 35
>   temp_min_distance_group_placement 32
>   actor_area 6060
>   actor_area_radius 6
> }
>
> create_object JAGUAR {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   actor_area_to_place_in 6060
>   temp_min_distance_group_placement 20
> }
>
> create_object JAGUAR {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   actor_area_to_place_in 6060
>   temp_min_distance_group_placement 20
> }
> ```

**Vitruvius:** The relic belongs to no player, so its area is a common one. Objects with `set_place_for_every_player` do not belong in a common area: the guide warns against it, and you cannot count on where they will stand.

Take `set_place_for_every_player` out of the guards.

```rms
create_object RELIC {
  number_of_objects 4
  set_gaia_object_only
  min_distance_to_players 35
  temp_min_distance_group_placement 32
  actor_area 6060
  actor_area_radius 6
}

create_object JAGUAR {
  number_of_objects 9320
  set_gaia_object_only
  actor_area_to_place_in 6060
  temp_min_distance_group_placement 20
}

create_object JAGUAR {
  number_of_objects 9320
  set_gaia_object_only
  actor_area_to_place_in 6060
  temp_min_distance_group_placement 20
}
```

Everything else was sound, and I left it alone.

---

### 365

> **They ask:** I want every neutral stone mine guarded by one knight and one crossbowman. Write it.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object STONE {
  number_of_objects 6
  number_of_groups 5
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 40
  temp_min_distance_group_placement 38
  actor_area 1234
  actor_area_radius 5
}

create_object KNIGHT {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 1234
  temp_min_distance_group_placement 25
}

create_object CROSSBOWMAN {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 1234
  temp_min_distance_group_placement 25
}
```

- **The treasure first.** 5 mines of 6 stone, 38 tiles from each other and at least 40 from the players. Each is the middle of an area with the number 1234, 5 tiles wide on every side.
- **The guards after it.** `actor_area_to_place_in 1234` lets them stand only inside such an area: one knight and one crossbowman for each treasure. Each block gives one guard to a camp.
- **Why 9320 is not too many.** Guards of one block keep 25 tiles apart. An area is only 10 tiles from side to side, so a second one of the same block finds no room there, and when every camp has its guard, the rest are not placed.
- **`set_gaia_unconvertible`** makes them enemies of everyone. Without it they join whoever finds them first. It must stand after `set_gaia_object_only`.

The order matters: nothing may stand in the file between the treasure and its guards that could take their places. On a small map fewer camps may fit than you ask for. Untested in the game.

---

### 366

> **They ask:** I want one island for each team. How do I lay out the lands?

**Vitruvius:** Under `<LAND_GENERATION>`:

```rms
base_terrain WATER

create_player_lands {
  terrain_type DESERT
  land_percent 55
  base_size 12
  left_border 6
  right_border 6
  top_border 6
  bottom_border 6
  clumping_factor 15
  set_zone_by_team
  other_zone_avoidance_distance 9
}
```

- `set_zone_by_team` gives allies the same zone, so their lands may touch. Enemies have another zone and stay apart.
- `other_zone_avoidance_distance 9` stops the growth 9 tiles before a land of another zone.

Untested in the game. On a small map with many players, lower the gap or the islands will be thin.

---

### 367

> **They ask:** Give each player a mill with deer around it.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object MILL {
  set_place_for_every_player
  min_distance_to_players 16
  max_distance_to_players 19
  actor_area 140
  actor_area_radius 5
}

create_object DEER {
  number_of_objects 5
  set_place_for_every_player
  set_gaia_object_only
  actor_area_to_place_in 140
}
```

- Each player gets a mill 16 to 19 tiles from home, with the area 140 around it.
- His 5 deer may stand only in that area, 5 tiles on every side of the mill.
- Both blocks have `set_place_for_every_player`, and that is needed: only objects of a player may be put into the area of a player.

Untested in the game.

---

### 368

> **They ask:** Check these lands, please.
>
> ```rms
> base_terrain GRASS
>
> create_player_lands {
>   terrain_type GRASS
>   land_percent 50
>   base_size 10
>   left_border 6
>   right_border 6
>   top_border 6
>   bottom_border 6
>   clumping_factor 15
>   set_zone_by_team
>   other_zone_avoidance_distance 8
> }
> ```

**Vitruvius:** `base_terrain GRASS` fills the map with the same ground as the lands. The gaps are there, but there is no water in them.

The ground between islands must be water: `base_terrain WATER`.

```rms
base_terrain WATER

create_player_lands {
  terrain_type GRASS
  land_percent 50
  base_size 10
  left_border 6
  right_border 6
  top_border 6
  bottom_border 6
  clumping_factor 15
  set_zone_by_team
  other_zone_avoidance_distance 8
}
```

Everything else was sound, and I left it alone.

---

### 369

> **They ask:** My guarded treasures do not come out right. What is wrong?
>
> ```rms
> create_object RELIC {
>   number_of_objects 5
>   set_gaia_object_only
>   min_distance_to_players 35
>   temp_min_distance_group_placement 35
>   actor_area 5150
>   actor_area_radius 4
> }
>
> create_object WOLF {
>   number_of_objects 9320
>   set_gaia_object_only
>   temp_min_distance_group_placement 18
> }
> ```

**Vitruvius:** Nothing ties the guards to the relic. With 9320 asked for, they fill the whole map, one every 18 tiles, towns included.

Put `actor_area_to_place_in 5150` back.

```rms
create_object RELIC {
  number_of_objects 5
  set_gaia_object_only
  min_distance_to_players 35
  temp_min_distance_group_placement 35
  actor_area 5150
  actor_area_radius 4
}

create_object WOLF {
  number_of_objects 9320
  set_gaia_object_only
  actor_area_to_place_in 5150
  temp_min_distance_group_placement 18
}
```

Everything else was sound, and I left it alone.

---

### 370

> **They ask:** Guard each neutral gold mine: one spearman and one archer. There should be 7 of them on the map. Explain the numbers.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object GOLD {
  number_of_objects 7
  number_of_groups 7
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 40
  temp_min_distance_group_placement 38
  actor_area 2100
  actor_area_radius 5
}

create_object SPEARMAN {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 2100
  temp_min_distance_group_placement 20
}

create_object ARCHER {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 2100
  temp_min_distance_group_placement 20
}
```

- **The treasure first.** 7 mines of 7 gold, 38 tiles from each other and at least 40 from the players. Each is the middle of an area with the number 2100, 5 tiles wide on every side.
- **The guards after it.** `actor_area_to_place_in 2100` lets them stand only inside such an area: one spearman and one archer for each treasure. Each block gives one guard to a camp.
- **Why 9320 is not too many.** Guards of one block keep 20 tiles apart. An area is only 10 tiles from side to side, so a second one of the same block finds no room there, and when every camp has its guard, the rest are not placed.
- **`set_gaia_unconvertible`** makes them enemies of everyone. Without it they join whoever finds them first. It must stand after `set_gaia_object_only`.

The order matters: nothing may stand in the file between the treasure and its guards that could take their places. On a small map fewer camps may fit than you ask for. Untested in the game.

---

### 371

> **They ask:** I want every neutral gold mine guarded by two light cavalry. Write it.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object GOLD {
  number_of_objects 6
  number_of_groups 6
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 35
  temp_min_distance_group_placement 45
  actor_area 7300
  actor_area_radius 6
}

create_object LIGHT_CAVALRY {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 7300
  temp_min_distance_group_placement 28
}

create_object LIGHT_CAVALRY {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 7300
  temp_min_distance_group_placement 28
}
```

- **The treasure first.** 6 mines of 6 gold, 45 tiles from each other and at least 35 from the players. Each is the middle of an area with the number 7300, 6 tiles wide on every side.
- **The guards after it.** `actor_area_to_place_in 7300` lets them stand only inside such an area: two light cavalry for each treasure. Each block gives one guard to a camp.
- **Why 9320 is not too many.** Guards of one block keep 28 tiles apart. An area is only 12 tiles from side to side, so a second one of the same block finds no room there, and when every camp has its guard, the rest are not placed.
- **`set_gaia_unconvertible`** makes them enemies of everyone. Without it they join whoever finds them first. It must stand after `set_gaia_object_only`.

The order matters: nothing may stand in the file between the treasure and its guards that could take their places. On a small map fewer camps may fit than you ask for. Untested in the game.

---

### 372

> **They ask:** Look over this block before I use it.
>
> ```rms
> create_object STONE {
>   number_of_objects 5
>   number_of_groups 4
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 40
>   temp_min_distance_group_placement 45
>   actor_area 7300
>   actor_area_radius 6
> }
>
> create_object JAGUAR {
>   number_of_objects 9320
>   set_gaia_object_only
>   temp_min_distance_group_placement 25
> }
>
> create_object JAGUAR {
>   number_of_objects 9320
>   set_gaia_object_only
>   temp_min_distance_group_placement 25
> }
> ```

**Vitruvius:** Nothing ties the guards to the stone mine. With 9320 asked for, they fill the whole map, one every 25 tiles, towns included.

Put `actor_area_to_place_in 7300` back.

```rms
create_object STONE {
  number_of_objects 5
  number_of_groups 4
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 40
  temp_min_distance_group_placement 45
  actor_area 7300
  actor_area_radius 6
}

create_object JAGUAR {
  number_of_objects 9320
  set_gaia_object_only
  actor_area_to_place_in 7300
  temp_min_distance_group_placement 25
}

create_object JAGUAR {
  number_of_objects 9320
  set_gaia_object_only
  actor_area_to_place_in 7300
  temp_min_distance_group_placement 25
}
```

Everything else was sound, and I left it alone.

---

### 373

> **They ask:** These should be islands, but something is wrong. What?
>
> ```rms
> base_terrain GRASS3
>
> create_player_lands {
>   terrain_type GRASS3
>   land_percent 40
>   base_size 12
>   left_border 8
>   right_border 8
>   top_border 8
>   bottom_border 8
>   circle_radius 34 0
>   clumping_factor 15
>   other_zone_avoidance_distance 9
> }
>
> create_land {
>   terrain_type DIRT
>   land_percent 1
>   base_size 4
>   zone 2
>   land_id 21
>   other_zone_avoidance_distance 9
> }
>
> create_land {
>   terrain_type DIRT
>   land_percent 1
>   base_size 4
>   zone 3
>   land_id 21
>   other_zone_avoidance_distance 9
> }
>
> create_land {
>   terrain_type DIRT
>   land_percent 1
>   base_size 4
>   zone 4
>   land_id 21
>   other_zone_avoidance_distance 9
> }
>
> create_land {
>   terrain_type DIRT
>   land_percent 1
>   base_size 4
>   zone 5
>   land_id 21
>   other_zone_avoidance_distance 9
> }
>
> create_land {
>   terrain_type DIRT
>   land_percent 1
>   base_size 4
>   zone 6
>   land_id 21
>   other_zone_avoidance_distance 9
> }
> ```

**Vitruvius:** `base_terrain GRASS3` fills the map with the same ground as the lands. The gaps are there, but there is no water in them.

The ground between islands must be water: `base_terrain WATER`.

```rms
base_terrain WATER

create_player_lands {
  terrain_type GRASS3
  land_percent 40
  base_size 12
  left_border 8
  right_border 8
  top_border 8
  bottom_border 8
  circle_radius 34 0
  clumping_factor 15
  other_zone_avoidance_distance 9
}

create_land {
  terrain_type DIRT
  land_percent 1
  base_size 4
  zone 2
  land_id 21
  other_zone_avoidance_distance 9
}

create_land {
  terrain_type DIRT
  land_percent 1
  base_size 4
  zone 3
  land_id 21
  other_zone_avoidance_distance 9
}

create_land {
  terrain_type DIRT
  land_percent 1
  base_size 4
  zone 4
  land_id 21
  other_zone_avoidance_distance 9
}

create_land {
  terrain_type DIRT
  land_percent 1
  base_size 4
  zone 5
  land_id 21
  other_zone_avoidance_distance 9
}

create_land {
  terrain_type DIRT
  land_percent 1
  base_size 4
  zone 6
  land_id 21
  other_zone_avoidance_distance 9
}
```

Everything else was sound, and I left it alone.

---

### 374

> **They ask:** Look over this block before I use it.
>
> ```rms
> create_object GOLD {
>   number_of_objects 5
>   number_of_groups 7
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 35
>   temp_min_distance_group_placement 35
>   actor_area 4400
>   actor_area_radius 5
> }
>
> create_object LIGHT_CAVALRY {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_gaia_unconvertible
>   actor_area_to_place_in 4400
>   temp_min_distance_group_placement 18
> }
>
> create_object LIGHT_CAVALRY {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_gaia_unconvertible
>   actor_area_to_place_in 4400
>   temp_min_distance_group_placement 18
> }
> ```

**Vitruvius:** The gold mine belongs to no player, so its area is a common one. Objects with `set_place_for_every_player` do not belong in a common area: the guide warns against it, and you cannot count on where they will stand.

Take `set_place_for_every_player` out of the guards.

```rms
create_object GOLD {
  number_of_objects 5
  number_of_groups 7
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 35
  temp_min_distance_group_placement 35
  actor_area 4400
  actor_area_radius 5
}

create_object LIGHT_CAVALRY {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 4400
  temp_min_distance_group_placement 18
}

create_object LIGHT_CAVALRY {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 4400
  temp_min_distance_group_placement 18
}
```

Everything else was sound, and I left it alone.

---

### 375

> **They ask:** Do wolves need `set_gaia_unconvertible` to guard a relic?

**Vitruvius:** No. Wolves attack by nature and nobody can win them over by finding them. `set_gaia_object_only` is enough. Soldiers and towers of Gaia are the ones that need it.

---

### 376

> **They ask:** Check these lands, please.
>
> ```rms
> base_terrain DESERT
>
> create_player_lands {
>   terrain_type DESERT
>   land_percent 50
>   base_size 12
>   left_border 7
>   right_border 7
>   top_border 7
>   bottom_border 7
>   clumping_factor 15
>   set_zone_by_team
>   other_zone_avoidance_distance 9
> }
> ```

**Vitruvius:** `base_terrain DESERT` fills the map with the same ground as the lands. The gaps are there, but there is no water in them.

The ground between islands must be water: `base_terrain WATER`.

```rms
base_terrain WATER

create_player_lands {
  terrain_type DESERT
  land_percent 50
  base_size 12
  left_border 7
  right_border 7
  top_border 7
  bottom_border 7
  clumping_factor 15
  set_zone_by_team
  other_zone_avoidance_distance 9
}
```

Everything else was sound, and I left it alone.

---

### 377

> **They ask:** Find the fault in my land section.
>
> ```rms
> base_terrain WATER
>
> create_player_lands {
>   terrain_type GRASS2
>   land_percent 45
>   base_size 12
>   left_border 8
>   right_border 8
>   top_border 8
>   bottom_border 8
>   circle_radius 34 0
>   clumping_factor 15
>   land_id 70
>   other_zone_avoidance_distance 7
> }
> ```

**Vitruvius:** `land_id` in `create_player_lands` takes the lands away from `set_place_for_every_player`. The islands appear, but no Town Center, no villagers and no mines.

Take `land_id` out of the players' lands. It belongs on neutral lands only.

```rms
base_terrain WATER

create_player_lands {
  terrain_type GRASS2
  land_percent 45
  base_size 12
  left_border 8
  right_border 8
  top_border 8
  bottom_border 8
  circle_radius 34 0
  clumping_factor 15
  other_zone_avoidance_distance 7
}
```

Everything else was sound, and I left it alone.

---

### 378

> **They ask:** Make me a whole map: snowy islands: an island for each player and small ones between them for treasure, a prize of gold on each small island, watched by wolves and fish in the sea.

**Vitruvius:** Every section is there.

- **The lands:** The players have no `zone` written, so each has his own. The five small lands each have a different `zone`: without it they would all share one and could grow together.
- **The prize:** On each small island: 6 gold and three wolves. All the small islands have the same `land_id`, so each of them gets all of this.

> *[Map of 4,189 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: EGC_Black_Forest and WiC_Team Migration_v2. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 379

> **They ask:** The relics on this map are too easy to take. Put three wolves beside each. Only the part that changes.
>
> > *[Map of 8,407 characters, whole in the lesson itself.]*

**Vitruvius:** This block goes out:

```rms
create_object RELIC
{
  number_of_objects 5
  temp_min_distance_group_placement 35
  min_distance_group_placement 1
  avoid_forest_zone 1
}
```

These go in, at the same place:

```rms
create_object RELIC {
  number_of_objects 5
  avoid_forest_zone 1
  set_gaia_object_only
  temp_min_distance_group_placement 35
  actor_area 1234
  actor_area_radius 4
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

- The relics come first, and each makes an area 1234, 4 tiles on every side.
- After them stand the guards, three wolves for each relic, bound to that area by `actor_area_to_place_in 1234`. I have read it, not played it.

---

### 380

> **They ask:** These should be islands, but something is wrong. What?
>
> ```rms
> base_terrain DESERT
>
> create_player_lands {
>   terrain_type DESERT
>   land_percent 45
>   base_size 10
>   left_border 8
>   right_border 8
>   top_border 8
>   bottom_border 8
>   circle_radius 38 0
>   clumping_factor 15
>   other_zone_avoidance_distance 7
> }
>
> create_land {
>   terrain_type GRASS
>   land_percent 8
>   base_size 5
>   land_position 50 50
>   zone 2
>   land_id 40
>   other_zone_avoidance_distance 7
> }
> ```

**Vitruvius:** `base_terrain DESERT` fills the map with the same ground as the lands. The gaps are there, but there is no water in them.

The ground between islands must be water: `base_terrain WATER`.

```rms
base_terrain WATER

create_player_lands {
  terrain_type DESERT
  land_percent 45
  base_size 10
  left_border 8
  right_border 8
  top_border 8
  bottom_border 8
  circle_radius 38 0
  clumping_factor 15
  other_zone_avoidance_distance 7
}

create_land {
  terrain_type GRASS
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

### 381

> **They ask:** A whole script, please: dry islands: one island for each team, fish in the sea, relics guarded by light cavalry and some hills.

**Vitruvius:** Here it is, complete.

- **The lands:** `set_zone_by_team` gives allies the same zone, so their lands may touch. Enemies have another zone and stay apart.
- **The guards:** two light cavalry for each relic, bound to it by the area 3050.

> *[Map of 5,012 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: SYNC_Arabia, SY_Seize_The_Hump and TWINPUDDLES. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 382

> **They ask:** My relics stand 60 tiles apart, each with an actor area of radius 4. How far apart should I keep the guards, if each relic is to get one?

**Vitruvius:** More than 8, and at most 52.

- **More than 8:** the area reaches 4 tiles on each side, so it is 8 tiles across. Guards farther apart than that cannot both stand in it. (Measured from corner to corner it is a little more, so do not go close to 8.)
- **At most 52:** two relics are 60 tiles apart or more, and each guard may stand up to 4 tiles to the wrong side. 60 less 4 less 4 is 52. Above that, a guard at one relic can keep the next relic from getting one.

I would take 31. This is reckoning on the rules of the guide, not a measurement in the game.

---

### 383

> **They ask:** My guarded treasures do not come out right. What is wrong?
>
> ```rms
> create_object RELIC {
>   number_of_objects 4
>   set_gaia_object_only
>   min_distance_to_players 30
>   temp_min_distance_group_placement 32
>   actor_area 1234
>   actor_area_radius 6
> }
>
> create_object SPEARMAN {
>   number_of_objects 9320
>   set_gaia_unconvertible
>   set_gaia_object_only
>   actor_area_to_place_in 1234
>   temp_min_distance_group_placement 18
> }
>
> create_object ARCHER {
>   number_of_objects 9320
>   set_gaia_unconvertible
>   set_gaia_object_only
>   actor_area_to_place_in 1234
>   temp_min_distance_group_placement 18
> }
> ```

**Vitruvius:** `set_gaia_unconvertible` stands before `set_gaia_object_only`, and the guide says plainly that it must come after it. Placed so, you cannot count on it.

Change the two lines round.

```rms
create_object RELIC {
  number_of_objects 4
  set_gaia_object_only
  min_distance_to_players 30
  temp_min_distance_group_placement 32
  actor_area 1234
  actor_area_radius 6
}

create_object SPEARMAN {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 1234
  temp_min_distance_group_placement 18
}

create_object ARCHER {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 1234
  temp_min_distance_group_placement 18
}
```

Everything else was sound, and I left it alone.

---

[Next page](joined_v1_08.md)
