# Pieces that work together: guards, islands, prizes, whole maps, page 7 of 8

### 328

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

### 329

> **They ask:** Build this for me, finished and ready to paste: green islands: an island for each player and fish in the sea.

**Vitruvius:** Every section is there.

- **The lands:** No `zone` is written. That is the secret: each player then has a zone of his own, and lands of different zones keep apart.

> *[Map of 3,519 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: ES@Graveyards_v2, SYNC_Two_Rivers and SY_Map_Pack_v5. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 330

> **They ask:** Why do my islands touch, although one of them has `other_zone_avoidance_distance 10`?

**Vitruvius:** Because **both** lands need the line. If only one has it, nothing keeps them apart. If both have it with different numbers, the smaller one counts. And if the two lands share a zone, the distance does not hold for their growth at all.

---

### 331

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

### 332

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

### 333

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

### 334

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

### 335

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

### 336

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

### 337

> **They ask:** Relics: `temp_min_distance_group_placement 40`, `actor_area_radius 4`. What spacing do I give the guards so that no relic stays bare and none gets two from one block?

**Vitruvius:** More than 8, and at most 32.

- **More than 8:** the area reaches 4 tiles on each side, so it is 8 tiles across. Guards farther apart than that cannot both stand in it. (Measured from corner to corner it is a little more, so do not go close to 8.)
- **At most 32:** two relics are 40 tiles apart or more, and each guard may stand up to 4 tiles to the wrong side. 40 less 4 less 4 is 32. Above that, a guard at one relic can keep the next relic from getting one.

I would take 21. This is reckoning on the rules of the guide, not a measurement in the game.

---

### 338

> **They ask:** Build this for me, finished and ready to paste: desert land: relics guarded by watch towers and spearmen.

**Vitruvius:** Here it is, complete.

- **The guards:** one watch tower and one spearman for each relic, bound to it by the area 1201.

> *[Map of 3,949 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: CM_Atoll, SYNC_JDGrossrox and WiC_Caribbean_v4. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 339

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

### 340

> **They ask:** Can I place a player's villagers into the actor area of a neutral relic?

**Vitruvius:** Better not. A relic without a player or a land id makes a common area, and only common objects belong there. For things of a player, let an object of that player make the area, with `set_place_for_every_player` on both blocks. An area made by an object placed with `place_on_specific_land_id` accepts both kinds.

---

### 341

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

### 342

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

### 343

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

### 344

> **They ask:** Make me a whole map: green land: gold mines guarded by skirmishers and spearmen and a lumber camp with villagers at the nearest wood for each player.

**Vitruvius:** Finished, from the first section to the last line.

- **The guards:** two skirmishers and one spearman for each mine, bound to it by the area 2100.
- **The camps:** `place_on_forest_zone` and `find_closest` together put the lumber camp at the nearest wood.

> *[Map of 5,144 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: SYNC_Arena, SYNC_Fortress, SYNC_Migration and SYNC_Windmill. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 345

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

### 346

> **They ask:** A whole script, please: green islands: one island for each team and fish in the sea.

**Vitruvius:** Dictum, factum. The whole map:

- **The lands:** `set_zone_by_team` gives allies the same zone, so their lands may touch. Enemies have another zone and stay apart.

> *[Map of 3,679 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: EGC_Desert, GigaRandom(Standard) and SYNC_Two_Rivers. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 347

> **They ask:** Build this for me, finished and ready to paste: green islands: an island for each player, fish in the sea, relics guarded by jaguars and some hills.

**Vitruvius:** Here it is, complete.

- **The lands:** No `zone` is written. That is the secret: each player then has a zone of his own, and lands of different zones keep apart.
- **The guards:** two jaguars for each relic, bound to it by the area 1201.

> *[Map of 4,201 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: BOP_Clearing, SYNC_Hideout and SYNC_JDGrossrox. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 348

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

### 349

> **They ask:** Build this for me, finished and ready to paste: green land: gold mines guarded by spearmen and archers.

**Vitruvius:** Finished, from the first section to the last line.

- **The guards:** one spearman and one archer for each mine, bound to it by the area 1234.

> *[Map of 4,243 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: CM_Atoll, SLU_Map_Pack_v2, WiC Contest Map Pack v1.0 and ZN@WaterWars. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 350

> **They ask:** I want a complete map with dry land: relics guarded by spearmen and archers and a lumber camp with villagers at the nearest wood for each player.

**Vitruvius:** Finished, from the first section to the last line.

- **The guards:** one spearman and one archer for each relic, bound to it by the area 1201.
- **The camps:** `place_on_forest_zone` and `find_closest` together put the lumber camp at the nearest wood.

> *[Map of 4,702 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: 2015 Map Pack, SYNC_Twin_Puddles, WiC Contest Map Pack v1.0 and WiC_Ancient Lake_v4. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 351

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

### 352

> **They ask:** Build this for me, finished and ready to paste: green land: relics guarded by light cavalry and some hills.

**Vitruvius:** Finished, from the first section to the last line.

- **The guards:** two light cavalry for each relic, bound to it by the area 1234.

> *[Map of 4,745 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: BOP_Clearing, ES@Metropolis_v2, SYNC_Yucatan and ZN@PerfectForest. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 353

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

### 354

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

### 355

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

### 356

> **They ask:** A whole script, please: snowy land: gold mines guarded by watch towers.

**Vitruvius:** Finished, from the first section to the last line.

- **The guards:** one watch tower for each mine, bound to it by the area 3050.

> *[Map of 4,229 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: CM_Atoll, SYNC_Black_Forest, SYNC_Hideout and SYNC_Windmill. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 357

> **They ask:** My relics stand 30 tiles apart, each with an actor area of radius 4. How far apart should I keep the guards, if each relic is to get one?

**Vitruvius:** More than 8, and at most 22.

- **More than 8:** the area reaches 4 tiles on each side, so it is 8 tiles across. Guards farther apart than that cannot both stand in it. (Measured from corner to corner it is a little more, so do not go close to 8.)
- **At most 22:** two relics are 30 tiles apart or more, and each guard may stand up to 4 tiles to the wrong side. 30 less 4 less 4 is 22. Above that, a guard at one relic can keep the next relic from getting one.

I would take 16. This is reckoning on the rules of the guide, not a measurement in the game.

---

### 358

> **They ask:** Let one knight guard the relics of this map. Only the part that changes.
>
> > *[Map of 12,670 characters, whole in the lesson itself.]*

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
  actor_area_radius 4
}

create_object KNIGHT {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 1234
  temp_min_distance_group_placement 22
}
```

- The relics come first, and each makes an area 1234, 4 tiles on every side.
- After them stand the guards, one knight for each relic, bound to that area by `actor_area_to_place_in 1234`.
- I set the relics 30 tiles apart, where they had 20, so that the camps do not run into each other.
- `set_gaia_unconvertible` keeps them enemies of everyone. Without it they would join the first player who finds them. I have read it, not played it.

---

### 359

> **They ask:** Build this for me, finished and ready to paste: dry islands: an island for each player, fish in the sea and relics guarded by knights and crossbowmen.

**Vitruvius:** Every section is there.

- **The lands:** No `zone` is written. That is the secret: each player then has a zone of his own, and lands of different zones keep apart.
- **The guards:** one knight and one crossbowman for each relic, bound to it by the area 4400.

> *[Map of 4,047 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: EGC_Desert, WiC_Map_Pack_v4 and ZN@GlacialSprings. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 360

> **They ask:** A whole script, please: green land: relics guarded by spearmen and archers and some hills.

**Vitruvius:** Finished, from the first section to the last line.

- **The guards:** one spearman and one archer for each relic, bound to it by the area 3050.

> *[Map of 4,363 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: CM_Atoll, GigaRandom(Standard), SYNC_Migration and SYNC_Shallow_Web. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 361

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

### 362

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

### 363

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

### 364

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

### 365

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

### 366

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

### 367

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

### 368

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

### 369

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

### 370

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

### 371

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

### 372

> **They ask:** `place_on_specific_land_id 13` with `set_place_for_every_player` in one block: is that allowed?

**Vitruvius:** No, they exclude each other. The first places the object on the lands with the number 13, the second on the land of each player. Write two blocks if you want both.

---

### 373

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

### 374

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

### 375

> **They ask:** Make me a whole map: dry land: relics guarded by wolves, a mill with deer for each player and some hills.

**Vitruvius:** Dictum, factum. The whole map:

- **The guards:** one wolf for each relic, bound to it by the area 7300.
- **The camps:** Each player gets a mill 14 to 19 tiles from home, with the area 61 around it.

> *[Map of 4,866 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: CM_Atoll, Forest River, GigaRandom(Standard) and SYNC_Two_Rivers. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 376

> **They ask:** The relics on this map are too easy to take. Put one spearman and one archer beside each. Only the part that changes.
>
> > *[Map of 12,945 characters, whole in the lesson itself.]*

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

- The relics come first, and each makes an area 1234, 5 tiles on every side.
- After them stand the guards, one spearman and one archer for each relic, bound to that area by `actor_area_to_place_in 1234`.
- I set the relics 30 tiles apart, where they had 20, so that the camps do not run into each other.
- `set_gaia_unconvertible` keeps them enemies of everyone. Without it they would join the first player who finds them. I have read it, not played it.

---

### 377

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

### 378

> **They ask:** Build this for me, finished and ready to paste: dry islands: an island for each player and small ones between them for treasure, a prize of gold on each small island, watched by wolves, fish in the sea and some hills.

**Vitruvius:** Every section is there.

- **The lands:** The players have no `zone` written, so each has his own. The four small lands each have a different `zone`: without it they would all share one and could grow together.
- **The prize:** On each small island: 8 gold and two wolves. All the small islands have the same `land_id`, so each of them gets all of this.

> *[Map of 5,492 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: WiC Contest Map Pack v1.0, WiC_Map_Pack_v4 and ZN@PerfectForest. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 379

> **They ask:** Relics: `temp_min_distance_group_placement 60`, `actor_area_radius 7`. What spacing do I give the guards so that no relic stays bare and none gets two from one block?

**Vitruvius:** More than 14, and at most 46.

- **More than 14:** the area reaches 7 tiles on each side, so it is 14 tiles across. Guards farther apart than that cannot both stand in it. (Measured from corner to corner it is a little more, so do not go close to 14.)
- **At most 46:** two relics are 60 tiles apart or more, and each guard may stand up to 7 tiles to the wrong side. 60 less 7 less 7 is 46. Above that, a guard at one relic can keep the next relic from getting one.

I would take 31. This is reckoning on the rules of the guide, not a measurement in the game.

---

### 380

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

### 381

> **They ask:** I do not want stone near the centre. How do I forbid it?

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

create_object STONE {
  number_of_objects 4
  number_of_groups 5
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 25
  temp_min_distance_group_placement 20
  avoid_actor_area 900
}
```

- `create_actor_area` counts in tiles, not in percent. So each size of map needs its own line, and the middle is half the side: 60 on a Tiny map of 120, 120 on a Gigantic one of 240.
- The last number is how far the area reaches: here the side divided by 8.
- `avoid_actor_area 900` then keeps stone out of it.

Untested in the game.

---

### 382

> **They ask:** Check these lands, please.
>
> ```rms
> base_terrain WATER
>
> create_player_lands {
>   terrain_type GRASS3
>   land_percent 45
>   base_size 12
>   left_border 5
>   right_border 5
>   top_border 5
>   bottom_border 5
>   circle_radius 34 0
>   clumping_factor 15
>   land_id 51
>   zone 1
>   other_zone_avoidance_distance 7
> }
>
> create_land {
>   terrain_type GRASS2
>   land_percent 5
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
  land_percent 45
  base_size 12
  left_border 5
  right_border 5
  top_border 5
  bottom_border 5
  circle_radius 34 0
  clumping_factor 15
  zone 1
  other_zone_avoidance_distance 7
}

create_land {
  terrain_type GRASS2
  land_percent 5
  base_size 5
  land_position 50 50
  zone 2
  land_id 21
  other_zone_avoidance_distance 7
}
```

Everything else was sound, and I left it alone.

---

[Next page](joined_v1_08.md)
