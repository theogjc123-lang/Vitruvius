# Pieces that work together: guards, islands, prizes, whole maps, page 1 of 8

### 1

> **They ask:** Write the land section for an island for each player.

**Vitruvius:** Under `<LAND_GENERATION>`:

```rms
base_terrain WATER

create_player_lands {
  terrain_type GRASS
  land_percent 55
  base_size 10
  left_border 5
  right_border 5
  top_border 5
  bottom_border 5
  circle_radius 34 0
  clumping_factor 15
  other_zone_avoidance_distance 8
}
```

- No `zone` is written. That is the secret: each player then has a zone of his own, and lands of different zones keep apart.
- `other_zone_avoidance_distance 8` stops the growth 8 tiles before a land of another zone.
- `circle_radius 34 0` sets all players at the same distance from the middle. That, and the same size for all, is what makes it fair.

Untested in the game. On a small map with many players, lower the gap or the islands will be thin.

---

### 2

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

### 3

> **They ask:** Two blocks make the same `actor_area 50`, one with radius 4 and one with radius 9. Which counts?

**Vitruvius:** The radius of the first object that was placed. All areas with the same number share it. If you need two sizes, use two numbers.

---

### 4

> **They ask:** A whole script, please: snowy land: relics guarded by wolves.

**Vitruvius:** Dictum, factum. The whole map:

- **The guards:** two wolves for each relic, bound to it by the area 1234.

> *[Map of 3,792 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: Forest Michi, SYNC_Two_Rivers and WiC Contest Map Pack v1.0. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 5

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

### 6

> **They ask:** Relics: `temp_min_distance_group_placement 55`, `actor_area_radius 5`. What spacing do I give the guards so that no relic stays bare and none gets two from one block?

**Vitruvius:** More than 10, and at most 45.

- **More than 10:** the area reaches 5 tiles on each side, so it is 10 tiles across. Guards farther apart than that cannot both stand in it. (Measured from corner to corner it is a little more, so do not go close to 10.)
- **At most 45:** two relics are 55 tiles apart or more, and each guard may stand up to 5 tiles to the wrong side. 55 less 5 less 5 is 45. Above that, a guard at one relic can keep the next relic from getting one.

I would take 28. This is reckoning on the rules of the guide, not a measurement in the game.

---

### 7

> **They ask:** Make me a whole map: dry land: stone mines guarded by spearmen and archers.

**Vitruvius:** Finished, from the first section to the last line.

- **The guards:** one spearman and one archer for each mine, bound to it by the area 1201.

> *[Map of 4,831 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: EGC_Desert, GigaRandom(Standard), SYNC_Decentring and SYNC_Golden_Hill. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 8

> **They ask:** I want an island for each player. How do I lay out the lands?

**Vitruvius:** Under `<LAND_GENERATION>`:

```rms
base_terrain WATER

create_player_lands {
  terrain_type GRASS2
  land_percent 55
  base_size 12
  left_border 5
  right_border 5
  top_border 5
  bottom_border 5
  circle_radius 38 0
  clumping_factor 15
  other_zone_avoidance_distance 12
}
```

- No `zone` is written. That is the secret: each player then has a zone of his own, and lands of different zones keep apart.
- `other_zone_avoidance_distance 12` stops the growth 12 tiles before a land of another zone.
- `circle_radius 38 0` sets all players at the same distance from the middle. That, and the same size for all, is what makes it fair.

Untested in the game. On a small map with many players, lower the gap or the islands will be thin.

---

### 9

> **They ask:** Make 4 relics, each with one watch tower around it, so that nobody takes one for free.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object RELIC {
  number_of_objects 4
  set_gaia_object_only
  min_distance_to_players 35
  temp_min_distance_group_placement 35
  actor_area 2100
  actor_area_radius 4
}

create_object WATCH_TOWER {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 2100
  temp_min_distance_group_placement 20
}
```

- **The treasure first.** 4 relics, 35 tiles from each other and at least 35 from the players. Each is the middle of an area with the number 2100, 4 tiles wide on every side.
- **The guards after it.** `actor_area_to_place_in 2100` lets them stand only inside such an area: one watch tower for each treasure. Each block gives one guard to a camp.
- **Why 9320 is not too many.** Guards of one block keep 20 tiles apart. An area is only 8 tiles from side to side, so a second one of the same block finds no room there, and when every camp has its guard, the rest are not placed.
- **`set_gaia_unconvertible`** makes them enemies of everyone. Without it they join whoever finds them first. It must stand after `set_gaia_object_only`.

The order matters: nothing may stand in the file between the treasure and its guards that could take their places. On a small map fewer camps may fit than you ask for. Untested in the game.

---

### 10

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

### 11

> **They ask:** My guarded treasures do not come out right. What is wrong?
>
> ```rms
> create_object STONE {
>   number_of_objects 7
>   number_of_groups 5
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 40
>   temp_min_distance_group_placement 42
> }
>
> create_object KNIGHT {
>   number_of_objects 9320
>   set_gaia_object_only
>   set_gaia_unconvertible
>   actor_area_to_place_in 6060
>   temp_min_distance_group_placement 25
> }
>
> create_object CROSSBOWMAN {
>   number_of_objects 9320
>   set_gaia_object_only
>   set_gaia_unconvertible
>   actor_area_to_place_in 6060
>   temp_min_distance_group_placement 25
> }
> ```

**Vitruvius:** The guards look for the area 6060, and nobody makes it.

Give the stone mine `actor_area 6060` and a radius.

```rms
create_object STONE {
  number_of_objects 7
  number_of_groups 5
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 40
  temp_min_distance_group_placement 42
  actor_area 6060
  actor_area_radius 5
}

create_object KNIGHT {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 6060
  temp_min_distance_group_placement 25
}

create_object CROSSBOWMAN {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 6060
  temp_min_distance_group_placement 25
}
```

Everything else was sound, and I left it alone.

---

### 12

> **They ask:** Look over this block before I use it.
>
> ```rms
> create_object RELIC {
>   number_of_objects 7
>   set_gaia_object_only
>   min_distance_to_players 35
>   temp_min_distance_group_placement 38
>   actor_area 5150
>   actor_area_radius 5
> }
>
> create_object CROSSBOWMAN {
>   number_of_objects 9320
>   set_gaia_object_only
>   actor_area_to_place_in 5150
>   temp_min_distance_group_placement 18
> }
>
> create_object CROSSBOWMAN {
>   number_of_objects 9320
>   set_gaia_object_only
>   actor_area_to_place_in 5150
>   temp_min_distance_group_placement 18
> }
>
> create_object SPEARMAN {
>   number_of_objects 9320
>   set_gaia_object_only
>   actor_area_to_place_in 5150
>   temp_min_distance_group_placement 18
> }
> ```

**Vitruvius:** These guards guard nothing: soldiers of Gaia join the first player who finds them, and he gets the men and the treasure.

Add `set_gaia_unconvertible` after `set_gaia_object_only`.

```rms
create_object RELIC {
  number_of_objects 7
  set_gaia_object_only
  min_distance_to_players 35
  temp_min_distance_group_placement 38
  actor_area 5150
  actor_area_radius 5
}

create_object CROSSBOWMAN {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 5150
  temp_min_distance_group_placement 18
}

create_object CROSSBOWMAN {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 5150
  temp_min_distance_group_placement 18
}

create_object SPEARMAN {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 5150
  temp_min_distance_group_placement 18
}
```

Everything else was sound, and I left it alone.

---

### 13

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

### 14

> **They ask:** A whole script, please: green land: gold mines guarded by crossbowmen and spearmen and some hills.

**Vitruvius:** Every section is there.

- **The guards:** two crossbowmen and one spearman for each mine, bound to it by the area 4400.

> *[Map of 5,337 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: GigaRandom(Standard), SYNC_Hideout, WiC_TreasureIslands_v5 and ZN@Wheel. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 15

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

### 16

> **They ask:** Write the land section for an island for each player and small ones between them for treasure. The ground should be grass3.

**Vitruvius:** Under `<LAND_GENERATION>`:

```rms
base_terrain WATER

create_player_lands {
  terrain_type GRASS3
  land_percent 40
  base_size 9
  left_border 7
  right_border 7
  top_border 7
  bottom_border 7
  circle_radius 38 0
  clumping_factor 15
  other_zone_avoidance_distance 9
}

create_land {
  terrain_type GRASS
  land_percent 1
  base_size 4
  zone 2
  land_id 77
  other_zone_avoidance_distance 9
}

create_land {
  terrain_type GRASS
  land_percent 1
  base_size 4
  zone 3
  land_id 77
  other_zone_avoidance_distance 9
}

create_land {
  terrain_type GRASS
  land_percent 1
  base_size 4
  zone 4
  land_id 77
  other_zone_avoidance_distance 9
}

create_land {
  terrain_type GRASS
  land_percent 1
  base_size 4
  zone 5
  land_id 77
  other_zone_avoidance_distance 9
}

create_land {
  terrain_type GRASS
  land_percent 1
  base_size 4
  zone 6
  land_id 77
  other_zone_avoidance_distance 9
}
```

- The players have no `zone` written, so each has his own. The five small lands each have a different `zone`: without it they would all share one and could grow together.
- `other_zone_avoidance_distance 9` stops the growth 9 tiles before a land of another zone. Every land must have this line, or it does not hold.
- `circle_radius 38 0` sets all players at the same distance from the middle. That, and the same size for all, is what makes it fair.
- `land_id 77` is the name by which you place objects on these islands later.

Untested in the game. On a small map with many players, lower the gap or the islands will be thin.

---

### 17

> **They ask:** I want a complete map with green islands: one ring of land shared by all the players, with an island in the middle, a prize of gold on the middle one, watched by wolves, fish in the sea and some hills.

**Vitruvius:** Every section is there.

- **The lands:** `zone 1` is the same for all players, so their lands grow together. The middle has `zone 2` and stays apart.
- **The prize:** On the island in the middle: 6 gold and two wolves.

> *[Map of 4,871 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: BOP_Drought, SYNC_Arena and SYNC_Shallow_Web. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 18

> **They ask:** Look over this block before I use it.
>
> ```rms
> create_object GOLD {
>   number_of_objects 7
>   number_of_groups 4
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 30
>   temp_min_distance_group_placement 40
>   actor_area 6060
>   actor_area_radius 6
> }
>
> create_object WATCH_TOWER {
>   number_of_objects 9320
>   set_gaia_object_only
>   actor_area_to_place_in 6060
>   temp_min_distance_group_placement 28
> }
>
> create_object SPEARMAN {
>   number_of_objects 9320
>   set_gaia_object_only
>   actor_area_to_place_in 6060
>   temp_min_distance_group_placement 28
> }
> ```

**Vitruvius:** These guards guard nothing: soldiers of Gaia join the first player who finds them, and he gets the men and the treasure.

Add `set_gaia_unconvertible` after `set_gaia_object_only`.

```rms
create_object GOLD {
  number_of_objects 7
  number_of_groups 4
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 30
  temp_min_distance_group_placement 40
  actor_area 6060
  actor_area_radius 6
}

create_object WATCH_TOWER {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 6060
  temp_min_distance_group_placement 28
}

create_object SPEARMAN {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 6060
  temp_min_distance_group_placement 28
}
```

Everything else was sound, and I left it alone.

---

### 19

> **They ask:** Build this for me, finished and ready to paste: green land: relics guarded by watch towers and spearmen.

**Vitruvius:** Dictum, factum. The whole map:

- **The guards:** one watch tower and one spearman for each relic, bound to it by the area 6060.

> *[Map of 4,806 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: CM_Atoll, ES@Metropolis_v2, SYNC_JDGrossrox and ZN@PerfectForest. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 20

> **They ask:** Make 6 neutral gold mines, each with two knights around it, so that nobody takes one for free.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object GOLD {
  number_of_objects 5
  number_of_groups 6
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 40
  temp_min_distance_group_placement 32
  actor_area 1234
  actor_area_radius 6
}

create_object KNIGHT {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 1234
  temp_min_distance_group_placement 18
}

create_object KNIGHT {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 1234
  temp_min_distance_group_placement 18
}
```

- **The treasure first.** 6 mines of 5 gold, 32 tiles from each other and at least 40 from the players. Each is the middle of an area with the number 1234, 6 tiles wide on every side.
- **The guards after it.** `actor_area_to_place_in 1234` lets them stand only inside such an area: two knights for each treasure. Each block gives one guard to a camp.
- **Why 9320 is not too many.** Guards of one block keep 18 tiles apart. An area is only 12 tiles from side to side, so a second one of the same block finds no room there, and when every camp has its guard, the rest are not placed.
- **`set_gaia_unconvertible`** makes them enemies of everyone. Without it they join whoever finds them first. It must stand after `set_gaia_object_only`.

The order matters: nothing may stand in the file between the treasure and its guards that could take their places. On a small map fewer camps may fit than you ask for. Untested in the game.

---

### 21

> **They ask:** I do not want relics near the centre. How do I forbid it? Tell me where it goes.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
if TINY_MAP
  create_actor_area 60 60 900 24
elseif SMALL_MAP
  create_actor_area 72 72 900 28
elseif MEDIUM_MAP
  create_actor_area 84 84 900 33
elseif LARGE_MAP
  create_actor_area 100 100 900 40
elseif HUGE_MAP
  create_actor_area 110 110 900 44
elseif GIGANTIC_MAP
  create_actor_area 120 120 900 48
elseif LUDIKRIS_MAP
  create_actor_area 240 240 900 96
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
- The last number is how far the area reaches: here the side divided by 5.
- `avoid_actor_area 900` then keeps relics out of it.

Untested in the game.

---

### 22

> **They ask:** How do I place a lumber camp at the nearest forest with villagers beside it?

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
  number_of_objects 3
  actor_area_to_place_in 140
  find_closest
}
```

- `place_on_forest_zone` and `find_closest` together put the lumber camp at the nearest wood.
- Three villagers stand in its area, ready to cut.
- Both blocks have `set_place_for_every_player`, and that is needed: only objects of a player may be put into the area of a player.

Untested in the game.

---

### 23

> **They ask:** Check these lands, please.
>
> ```rms
> base_terrain WATER
>
> create_player_lands {
>   terrain_type GRASS2
>   land_percent 40
>   base_size 10
>   left_border 8
>   right_border 8
>   top_border 8
>   bottom_border 8
>   circle_radius 38 0
>   clumping_factor 15
>   zone 1
>   other_zone_avoidance_distance 9
> }
>
> create_land {
>   terrain_type GRASS
>   land_percent 1
>   base_size 4
>   zone 2
>   land_id 40
>   other_zone_avoidance_distance 9
> }
>
> create_land {
>   terrain_type GRASS
>   land_percent 1
>   base_size 4
>   zone 3
>   land_id 40
>   other_zone_avoidance_distance 9
> }
>
> create_land {
>   terrain_type GRASS
>   land_percent 1
>   base_size 4
>   zone 4
>   land_id 40
>   other_zone_avoidance_distance 9
> }
>
> create_land {
>   terrain_type GRASS
>   land_percent 1
>   base_size 4
>   zone 5
>   land_id 40
>   other_zone_avoidance_distance 9
> }
> ```

**Vitruvius:** `zone 1` stands on the lands of the players. The same zone for all means that their lands may grow together, so you get one continent and not islands.

Take the line out. With no zone written, each player has his own.

```rms
base_terrain WATER

create_player_lands {
  terrain_type GRASS2
  land_percent 40
  base_size 10
  left_border 8
  right_border 8
  top_border 8
  bottom_border 8
  circle_radius 38 0
  clumping_factor 15
  other_zone_avoidance_distance 9
}

create_land {
  terrain_type GRASS
  land_percent 1
  base_size 4
  zone 2
  land_id 40
  other_zone_avoidance_distance 9
}

create_land {
  terrain_type GRASS
  land_percent 1
  base_size 4
  zone 3
  land_id 40
  other_zone_avoidance_distance 9
}

create_land {
  terrain_type GRASS
  land_percent 1
  base_size 4
  zone 4
  land_id 40
  other_zone_avoidance_distance 9
}

create_land {
  terrain_type GRASS
  land_percent 1
  base_size 4
  zone 5
  land_id 40
  other_zone_avoidance_distance 9
}
```

Everything else was sound, and I left it alone.

---

### 24

> **They ask:** Find the fault in my land section.
>
> ```rms
> base_terrain WATER
>
> create_player_lands {
>   terrain_type SNOW
>   land_percent 45
>   base_size 9
>   left_border 7
>   right_border 7
>   top_border 7
>   bottom_border 7
>   circle_radius 36 0
>   clumping_factor 15
>   other_zone_avoidance_distance 9
> }
>
> create_land {
>   terrain_type GRASS2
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
  land_percent 45
  base_size 9
  left_border 7
  right_border 7
  top_border 7
  bottom_border 7
  circle_radius 36 0
  clumping_factor 15
  other_zone_avoidance_distance 9
}

create_land {
  terrain_type GRASS2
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

### 25

> **They ask:** I want a complete map with desert islands: one island for each team, fish in the sea, gold mines guarded by wolves and some hills.

**Vitruvius:** Dictum, factum. The whole map:

- **The lands:** `set_zone_by_team` gives allies the same zone, so their lands may touch. Enemies have another zone and stay apart.
- **The guards:** two wolves for each mine, bound to it by the area 7300.

> *[Map of 4,663 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: EGC_Desert, ES@Graveyards_v2 and GigaRandom(Standard). The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 26

> **They ask:** My guarded treasures do not come out right. What is wrong?
>
> ```rms
> create_object GOLD {
>   number_of_objects 7
>   number_of_groups 4
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 35
>   temp_min_distance_group_placement 45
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
> ```

**Vitruvius:** The gold mine belongs to no player, so its area is a common one. Objects with `set_place_for_every_player` do not belong in a common area: the guide warns against it, and you cannot count on where they will stand.

Take `set_place_for_every_player` out of the guards.

```rms
create_object GOLD {
  number_of_objects 7
  number_of_groups 4
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 35
  temp_min_distance_group_placement 45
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
```

Everything else was sound, and I left it alone.

---

### 27

> **They ask:** My gaia knights left the relic they should guard and joined my enemy. What did I forget?

**Vitruvius:** `set_gaia_unconvertible`, after `set_gaia_object_only`. Without it, units of Gaia join the first player who finds them. With it, they are enemies of everyone and attack what comes near. One warning: it does not work when you test the map from the scenario editor, so start a real game to see it.

---

### 28

> **They ask:** My relics stand 30 tiles apart, each with an actor area of radius 3. How far apart should I keep the guards, if each relic is to get one?

**Vitruvius:** More than 6, and at most 24.

- **More than 6:** the area reaches 3 tiles on each side, so it is 6 tiles across. Guards farther apart than that cannot both stand in it. (Measured from corner to corner it is a little more, so do not go close to 6.)
- **At most 24:** two relics are 30 tiles apart or more, and each guard may stand up to 3 tiles to the wrong side. 30 less 3 less 3 is 24. Above that, a guard at one relic can keep the next relic from getting one.

I would take 16. This is reckoning on the rules of the guide, not a measurement in the game.

---

### 29

> **They ask:** Make me a whole map: green islands: one island for each team, fish in the sea, relics guarded by watch towers and spearmen and some hills.

**Vitruvius:** Here it is, complete.

- **The lands:** `set_zone_by_team` gives allies the same zone, so their lands may touch. Enemies have another zone and stay apart.
- **The guards:** one watch tower and one spearman for each relic, bound to it by the area 4400.

> *[Map of 4,247 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: EGC_Black_Forest, SLU_Map_Pack_v2 and ZN@WaterWars. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 30

> **They ask:** Relics: `temp_min_distance_group_placement 50`, `actor_area_radius 3`. What spacing do I give the guards so that no relic stays bare and none gets two from one block?

**Vitruvius:** More than 6, and at most 44.

- **More than 6:** the area reaches 3 tiles on each side, so it is 6 tiles across. Guards farther apart than that cannot both stand in it. (Measured from corner to corner it is a little more, so do not go close to 6.)
- **At most 44:** two relics are 50 tiles apart or more, and each guard may stand up to 3 tiles to the wrong side. 50 less 3 less 3 is 44. Above that, a guard at one relic can keep the next relic from getting one.

I would take 26. This is reckoning on the rules of the guide, not a measurement in the game.

---

### 31

> **They ask:** Build this for me, finished and ready to paste: green land: relics guarded by crossbowmen and spearmen.

**Vitruvius:** Finished, from the first section to the last line.

- **The guards:** two crossbowmen and one spearman for each relic, bound to it by the area 5150.

> *[Map of 4,300 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: GigaRandom(Standard), WiC_Map_Pack_v4 and ZN@WaterWars. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 32

> **They ask:** I expected guards at every treasure, and it does not work. Find the fault.
>
> ```rms
> create_object GOLD {
>   number_of_objects 6
>   number_of_groups 7
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 30
>   temp_min_distance_group_placement 45
>   actor_area 7300
>   actor_area_radius 6
> }
>
> create_object SKIRMISHER {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_gaia_unconvertible
>   actor_area_to_place_in 7300
>   temp_min_distance_group_placement 20
> }
>
> create_object SKIRMISHER {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_gaia_unconvertible
>   actor_area_to_place_in 7300
>   temp_min_distance_group_placement 20
> }
>
> create_object SPEARMAN {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_gaia_unconvertible
>   actor_area_to_place_in 7300
>   temp_min_distance_group_placement 20
> }
> ```

**Vitruvius:** The gold mine belongs to no player, so its area is a common one. Objects with `set_place_for_every_player` do not belong in a common area: the guide warns against it, and you cannot count on where they will stand.

Take `set_place_for_every_player` out of the guards.

```rms
create_object GOLD {
  number_of_objects 6
  number_of_groups 7
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 30
  temp_min_distance_group_placement 45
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

Everything else was sound, and I left it alone.

---

### 33

> **They ask:** Relics: `temp_min_distance_group_placement 60`, `actor_area_radius 5`. What spacing do I give the guards so that no relic stays bare and none gets two from one block?

**Vitruvius:** More than 10, and at most 50.

- **More than 10:** the area reaches 5 tiles on each side, so it is 10 tiles across. Guards farther apart than that cannot both stand in it. (Measured from corner to corner it is a little more, so do not go close to 10.)
- **At most 50:** two relics are 60 tiles apart or more, and each guard may stand up to 5 tiles to the wrong side. 60 less 5 less 5 is 50. Above that, a guard at one relic can keep the next relic from getting one.

I would take 31. This is reckoning on the rules of the guide, not a measurement in the game.

---

### 34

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

### 35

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

### 36

> **They ask:** I expected guards at every treasure, and it does not work. Find the fault.
>
> ```rms
> create_object RELIC {
>   number_of_objects 5
>   set_gaia_object_only
>   min_distance_to_players 40
>   min_distance_group_placement 35
>   actor_area 1234
>   actor_area_radius 6
> }
>
> create_object WATCH_TOWER {
>   number_of_objects 9320
>   set_gaia_object_only
>   set_gaia_unconvertible
>   actor_area_to_place_in 1234
>   temp_min_distance_group_placement 22
> }
> ```

**Vitruvius:** `min_distance_group_placement 35` on the relic holds for every object that comes later too. So the guards must stay 35 tiles away, and the area reaches only 6. No place satisfies both, and no guard appears.

`temp_min_distance_group_placement` keeps the distance for this one block only.

```rms
create_object RELIC {
  number_of_objects 5
  set_gaia_object_only
  min_distance_to_players 40
  temp_min_distance_group_placement 35
  actor_area 1234
  actor_area_radius 6
}

create_object WATCH_TOWER {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 1234
  temp_min_distance_group_placement 22
}
```

Everything else was sound, and I left it alone.

---

### 37

> **They ask:** I want every relic guarded by one knight and one crossbowman. Write it.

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

create_object KNIGHT {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 5150
  temp_min_distance_group_placement 25
}

create_object CROSSBOWMAN {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 5150
  temp_min_distance_group_placement 25
}
```

- **The treasure first.** 5 relics, 35 tiles from each other and at least 35 from the players. Each is the middle of an area with the number 5150, 4 tiles wide on every side.
- **The guards after it.** `actor_area_to_place_in 5150` lets them stand only inside such an area: one knight and one crossbowman for each treasure. Each block gives one guard to a camp.
- **Why 9320 is not too many.** Guards of one block keep 25 tiles apart. An area is only 8 tiles from side to side, so a second one of the same block finds no room there, and when every camp has its guard, the rest are not placed.
- **`set_gaia_unconvertible`** makes them enemies of everyone. Without it they join whoever finds them first. It must stand after `set_gaia_object_only`.

The order matters: nothing may stand in the file between the treasure and its guards that could take their places. On a small map fewer camps may fit than you ask for. Untested in the game.

---

### 38

> **They ask:** Guard each neutral stone mine: one watch tower. There should be 7 of them on the map.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object STONE {
  number_of_objects 5
  number_of_groups 7
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 40
  temp_min_distance_group_placement 45
  actor_area 7300
  actor_area_radius 5
}

create_object WATCH_TOWER {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 7300
  temp_min_distance_group_placement 20
}
```

- **The treasure first.** 7 mines of 5 stone, 45 tiles from each other and at least 40 from the players. Each is the middle of an area with the number 7300, 5 tiles wide on every side.
- **The guards after it.** `actor_area_to_place_in 7300` lets them stand only inside such an area: one watch tower for each treasure. Each block gives one guard to a camp.
- **Why 9320 is not too many.** Guards of one block keep 20 tiles apart. An area is only 10 tiles from side to side, so a second one of the same block finds no room there, and when every camp has its guard, the rest are not placed.
- **`set_gaia_unconvertible`** makes them enemies of everyone. Without it they join whoever finds them first. It must stand after `set_gaia_object_only`.

The order matters: nothing may stand in the file between the treasure and its guards that could take their places. On a small map fewer camps may fit than you ask for. Untested in the game.

---

### 39

> **They ask:** Look over this block before I use it.
>
> ```rms
> create_object GOLD {
>   number_of_objects 6
>   number_of_groups 5
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 30
>   temp_min_distance_group_placement 42
>   actor_area 5150
>   actor_area_radius 4
> }
>
> create_object WATCH_TOWER {
>   number_of_objects 9320
>   set_gaia_object_only
>   actor_area_to_place_in 5150
>   temp_min_distance_group_placement 18
> }
>
> create_object SPEARMAN {
>   number_of_objects 9320
>   set_gaia_object_only
>   actor_area_to_place_in 5150
>   temp_min_distance_group_placement 18
> }
> ```

**Vitruvius:** These guards guard nothing: soldiers of Gaia join the first player who finds them, and he gets the men and the treasure.

Add `set_gaia_unconvertible` after `set_gaia_object_only`.

```rms
create_object GOLD {
  number_of_objects 6
  number_of_groups 5
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 30
  temp_min_distance_group_placement 42
  actor_area 5150
  actor_area_radius 4
}

create_object WATCH_TOWER {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 5150
  temp_min_distance_group_placement 18
}

create_object SPEARMAN {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 5150
  temp_min_distance_group_placement 18
}
```

Everything else was sound, and I left it alone.

---

### 40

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

### 41

> **They ask:** Make me a whole map: green land: gold mines guarded by watch towers.

**Vitruvius:** Every section is there.

- **The guards:** one watch tower for each mine, bound to it by the area 5150.

> *[Map of 4,336 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: SYNC_JDGrossrox, SYNC_Two_Rivers and ZN@PerfectForest. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 42

> **They ask:** Let one watch tower guard the relics of this map. Only the part that changes.
>
> > *[Map of 8,413 characters, whole in the lesson itself.]*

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

create_object WATCH_TOWER {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 1234
  temp_min_distance_group_placement 18
}
```

- The relics come first, and each makes an area 1234, 4 tiles on every side.
- After them stand the guards, one watch tower for each relic, bound to that area by `actor_area_to_place_in 1234`.
- `set_gaia_unconvertible` keeps them enemies of everyone. Without it they would join the first player who finds them. I have read it, not played it.

---

### 43

> **They ask:** I want a complete map with desert islands: one ring of land shared by all the players, with an island in the middle, a prize of gold and relics on the middle one and fish in the sea.

**Vitruvius:** Finished, from the first section to the last line.

- **The lands:** `zone 1` is the same for all players, so their lands grow together. The middle has `zone 2` and stays apart.
- **The prize:** On the island in the middle: 5 gold and two relics.

> *[Map of 4,680 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: GigaRandom(Standard), SYNC_JDGrossrox and Water Map Pack. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 44

> **They ask:** Look over this block before I use it.
>
> ```rms
> create_object GOLD {
>   number_of_objects 6
>   number_of_groups 4
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 40
>   temp_min_distance_group_placement 32
>   actor_area 2100
>   actor_area_radius 6
> }
>
> create_object WATCH_TOWER {
>   number_of_objects 9320
>   set_gaia_object_only
>   set_gaia_unconvertible
>   temp_min_distance_group_placement 20
> }
>
> create_object SPEARMAN {
>   number_of_objects 9320
>   set_gaia_object_only
>   set_gaia_unconvertible
>   temp_min_distance_group_placement 20
> }
> ```

**Vitruvius:** Nothing ties the guards to the gold mine. With 9320 asked for, they fill the whole map, one every 20 tiles, towns included.

Put `actor_area_to_place_in 2100` back.

```rms
create_object GOLD {
  number_of_objects 6
  number_of_groups 4
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 40
  temp_min_distance_group_placement 32
  actor_area 2100
  actor_area_radius 6
}

create_object WATCH_TOWER {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 2100
  temp_min_distance_group_placement 20
}

create_object SPEARMAN {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 2100
  temp_min_distance_group_placement 20
}
```

Everything else was sound, and I left it alone.

---

### 45

> **They ask:** A whole script, please: snowy islands: an island for each player and a neutral one in the middle, a prize of gold and relics on the middle one, fish in the sea and some hills.

**Vitruvius:** Every section is there.

- **The lands:** The players have no `zone` of theirs written, so each has his own. The middle land has `zone 2`, which no player has.
- **The prize:** On the island in the middle: 8 gold and one relic.

> *[Map of 4,510 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: SYNC_Golden_Hill and WiC Contest Map Pack v1.0. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 46

> **They ask:** Build this for me, finished and ready to paste: dry islands: an island for each player and a neutral one in the middle, a prize of gold and relics on the middle one, watched by wolves, fish in the sea and some hills.

**Vitruvius:** Here it is, complete.

- **The lands:** The players have no `zone` of theirs written, so each has his own. The middle land has `zone 2`, which no player has.
- **The prize:** On the island in the middle: 7 gold, two relics and two wolves.

> *[Map of 4,483 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: GigaRandom(Standard), SYNC_Ghost_Lake and SYNC_Windmill. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 47

> **They ask:** I want one island for each team. How do I lay out the lands? The ground should be grass2.

**Vitruvius:** Under `<LAND_GENERATION>`:

```rms
base_terrain WATER

create_player_lands {
  terrain_type GRASS2
  land_percent 55
  base_size 9
  left_border 6
  right_border 6
  top_border 6
  bottom_border 6
  clumping_factor 15
  set_zone_by_team
  other_zone_avoidance_distance 10
}
```

- `set_zone_by_team` gives allies the same zone, so their lands may touch. Enemies have another zone and stay apart.
- `other_zone_avoidance_distance 10` stops the growth 10 tiles before a land of another zone.

Untested in the game. On a small map with many players, lower the gap or the islands will be thin.

---

### 48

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

### 49

> **They ask:** I want deer to stand right beside each player's mill. How? Tell me where it goes.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object MILL {
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 18
  actor_area 61
  actor_area_radius 6
}

create_object DEER {
  number_of_objects 4
  set_place_for_every_player
  set_gaia_object_only
  actor_area_to_place_in 61
}
```

- Each player gets a mill 14 to 18 tiles from home, with the area 61 around it.
- His 4 deer may stand only in that area, 6 tiles on every side of the mill.
- Both blocks have `set_place_for_every_player`, and that is needed: only objects of a player may be put into the area of a player.

Untested in the game.

---

### 50

> **They ask:** I want a complete map with snowy land: relics guarded by knights.

**Vitruvius:** Every section is there.

- **The guards:** two knights for each relic, bound to it by the area 4400.

> *[Map of 4,499 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: GigaRandom(Standard) and ZN@PerfectForest. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 51

> **They ask:** I want a complete map with green land: relics guarded by watch towers and spearmen, a mill with deer for each player and some hills.

**Vitruvius:** Finished, from the first section to the last line.

- **The guards:** one watch tower and one spearman for each relic, bound to it by the area 2100.
- **The camps:** Each player gets a mill 15 to 19 tiles from home, with the area 140 around it.

> *[Map of 5,052 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: Forest River, GigaRandom(Standard) and ZN@Wheel. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 52

> **They ask:** How do I put one wolf beside each relic?

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object RELIC {
  number_of_objects 5
  set_gaia_object_only
  min_distance_to_players 40
  temp_min_distance_group_placement 45
  actor_area 1234
  actor_area_radius 4
}

create_object WOLF {
  number_of_objects 9320
  set_gaia_object_only
  actor_area_to_place_in 1234
  temp_min_distance_group_placement 18
}
```

- **The treasure first.** 5 relics, 45 tiles from each other and at least 40 from the players. Each is the middle of an area with the number 1234, 4 tiles wide on every side.
- **The guards after it.** `actor_area_to_place_in 1234` lets them stand only inside such an area: one wolf for each treasure. Each block gives one guard to a camp.
- **Why 9320 is not too many.** Guards of one block keep 18 tiles apart. An area is only 8 tiles from side to side, so a second one of the same block finds no room there, and when every camp has its guard, the rest are not placed.

The order matters: nothing may stand in the file between the treasure and its guards that could take their places. On a small map fewer camps may fit than you ask for. Untested in the game.

---

### 53

> **They ask:** I want a big map with islands, guards and a prize in the middle. How do I keep such a long script in order?

**Vitruvius:** Build it from pieces, each finished before the next:

1. **The lands**, with a zone and a `land_id` for every neutral one.
2. **Hills and woods**, by the grounds you have really laid.
3. **The home of each player:** Town Center, villagers, scout, mines, food.
4. **The prize**, on its `land_id`.
5. **The guarded treasures**, each with its guards directly after it, and each with its own area number.
6. **Fish, relics, loose trees.**

Keep a small list of the numbers in a remark at the top: which `land_id` and which `actor_area` belongs to what. In long scripts the faults come mostly from two pieces that use the same number.

---

### 54

> **They ask:** I expected guards at every treasure, and it does not work. Find the fault.
>
> ```rms
> create_object RELIC {
>   number_of_objects 7
>   set_gaia_object_only
>   min_distance_to_players 35
>   temp_min_distance_group_placement 32
>   actor_area 6060
>   actor_area_radius 6
> }
>
> create_object KNIGHT {
>   number_of_objects 9320
>   set_gaia_object_only
>   actor_area_to_place_in 6060
>   temp_min_distance_group_placement 20
> }
>
> create_object KNIGHT {
>   number_of_objects 9320
>   set_gaia_object_only
>   actor_area_to_place_in 6060
>   temp_min_distance_group_placement 20
> }
> ```

**Vitruvius:** These guards guard nothing: soldiers of Gaia join the first player who finds them, and he gets the men and the treasure.

Add `set_gaia_unconvertible` after `set_gaia_object_only`.

```rms
create_object RELIC {
  number_of_objects 7
  set_gaia_object_only
  min_distance_to_players 35
  temp_min_distance_group_placement 32
  actor_area 6060
  actor_area_radius 6
}

create_object KNIGHT {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 6060
  temp_min_distance_group_placement 20
}

create_object KNIGHT {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 6060
  temp_min_distance_group_placement 20
}
```

Everything else was sound, and I left it alone.

---

### 55

> **They ask:** Look over this block before I use it.
>
> ```rms
> create_object RELIC {
>   number_of_objects 6
>   set_gaia_object_only
>   min_distance_to_players 30
>   temp_min_distance_group_placement 45
>   actor_area 6060
>   actor_area_radius 6
> }
>
> create_object SKIRMISHER {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_gaia_unconvertible
>   actor_area_to_place_in 6060
>   temp_min_distance_group_placement 22
> }
>
> create_object SKIRMISHER {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_gaia_unconvertible
>   actor_area_to_place_in 6060
>   temp_min_distance_group_placement 22
> }
>
> create_object SPEARMAN {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_gaia_unconvertible
>   actor_area_to_place_in 6060
>   temp_min_distance_group_placement 22
> }
> ```

**Vitruvius:** The relic belongs to no player, so its area is a common one. Objects with `set_place_for_every_player` do not belong in a common area: the guide warns against it, and you cannot count on where they will stand.

Take `set_place_for_every_player` out of the guards.

```rms
create_object RELIC {
  number_of_objects 6
  set_gaia_object_only
  min_distance_to_players 30
  temp_min_distance_group_placement 45
  actor_area 6060
  actor_area_radius 6
}

create_object SKIRMISHER {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 6060
  temp_min_distance_group_placement 22
}

create_object SKIRMISHER {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 6060
  temp_min_distance_group_placement 22
}

create_object SPEARMAN {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 6060
  temp_min_distance_group_placement 22
}
```

Everything else was sound, and I left it alone.

---

[Next page](joined_v1_02.md)
