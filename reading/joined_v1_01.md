# Pieces that work together: guards, islands, prizes, whole maps, page 1 of 9

### 1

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

### 2

> **They ask:** I want a complete map with desert islands: an island for each player and a neutral one in the middle, a prize of gold on the middle one, watched by wolves, fish in the sea and some hills.

**Vitruvius:** Every section is there.

- **The lands:** The players have no `zone` of theirs written, so each has his own. The middle land has `zone 2`, which no player has.
- **The prize:** On the island in the middle: 8 gold and two wolves.

> *[Map of 4,265 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: Anatolia_v4 and SYNC_JDGrossrox. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 3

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

### 4

> **They ask:** Build this for me, finished and ready to paste: green islands: one ring of land shared by all the players, with an island in the middle, a prize of gold and relics on the middle one, watched by wolves, fish in the sea and some hills.

**Vitruvius:** Dictum, factum. The whole map:

- **The lands:** `zone 1` is the same for all players, so their lands grow together. The middle has `zone 2` and stays apart.
- **The prize:** On the island in the middle: 8 gold, two relics and two wolves.

> *[Map of 4,442 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: BOP_Loch_Ness, SYNC_Twin_Puddles and ZN@Wheel. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 5

> **They ask:** A whole script, please: green islands: an island for each player, fish in the sea and relics guarded by jaguars.

**Vitruvius:** Dictum, factum. The whole map:

- **The lands:** No `zone` is written. That is the secret: each player then has a zone of his own, and lands of different zones keep apart.
- **The guards:** two jaguars for each relic, bound to it by the area 3050.

> *[Map of 4,018 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: EGC_Black_Forest, SYNC_Windmill and SY_Atoll_v2. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 6

> **They ask:** Two blocks make the same `actor_area 50`, one with radius 4 and one with radius 9. Which counts?

**Vitruvius:** The radius of the first object that was placed. All areas with the same number share it. If you need two sizes, use two numbers.

---

### 7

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

### 8

> **They ask:** The relics on this map are too easy to take. Put two light cavalry beside each. Only the part that changes.
>
> > *[Map of 10,958 characters, whole in the lesson itself.]*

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

create_object LIGHT_CAVALRY {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 1234
  temp_min_distance_group_placement 18
}

create_object LIGHT_CAVALRY {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 1234
  temp_min_distance_group_placement 18
}
```

- The relics come first, and each makes an area 1234, 5 tiles on every side.
- After them stand the guards, two light cavalry for each relic, bound to that area by `actor_area_to_place_in 1234`.
- I set the relics 30 tiles apart, where they had 20, so that the camps do not run into each other.
- `set_gaia_unconvertible` keeps them enemies of everyone. Without it they would join the first player who finds them. I have read it, not played it.

---

### 9

> **They ask:** Write the land section for an island for each player. And tell me why it works.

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
  circle_radius 36 0
  clumping_factor 15
  other_zone_avoidance_distance 12
}
```

- No `zone` is written. That is the secret: each player then has a zone of his own, and lands of different zones keep apart.
- `other_zone_avoidance_distance 12` stops the growth 12 tiles before a land of another zone.
- `circle_radius 36 0` sets all players at the same distance from the middle. That, and the same size for all, is what makes it fair.

Untested in the game. On a small map with many players, lower the gap or the islands will be thin.

---

### 10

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

### 11

> **They ask:** Build this for me, finished and ready to paste: green land: gold mines guarded by wolves.

**Vitruvius:** Finished, from the first section to the last line.

- **The guards:** two wolves for each mine, bound to it by the area 1201.

> *[Map of 4,424 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: HAMBURGER, SY_Hippo's_Belly, TWINPUDDLES and WiC_Team Migration_v2. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 12

> **They ask:** Keep the stone out of the middle of the map, on every map size. And tell me why it works.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
if TINY_MAP
  create_actor_area 60 60 1500 24
elseif SMALL_MAP
  create_actor_area 72 72 1500 28
elseif MEDIUM_MAP
  create_actor_area 84 84 1500 33
elseif LARGE_MAP
  create_actor_area 100 100 1500 40
elseif HUGE_MAP
  create_actor_area 110 110 1500 44
elseif GIGANTIC_MAP
  create_actor_area 120 120 1500 48
elseif LUDIKRIS_MAP
  create_actor_area 240 240 1500 96
endif

create_object STONE {
  number_of_objects 4
  number_of_groups 8
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 30
  temp_min_distance_group_placement 20
  avoid_actor_area 1500
}
```

- `create_actor_area` counts in tiles, not in percent. So each size of map needs its own line, and the middle is half the side: 60 on a Tiny map of 120, 120 on a Gigantic one of 240.
- The last number is how far the area reaches: here the side divided by 5.
- `avoid_actor_area 1500` then keeps stone out of it.

Untested in the game.

---

### 13

> **They ask:** My relics stand 44 tiles apart, each with an actor area of radius 4. How far apart should I keep the guards, if each relic is to get one?

**Vitruvius:** More than 8, and at most 36.

- **More than 8:** the area reaches 4 tiles on each side, so it is 8 tiles across. Guards farther apart than that cannot both stand in it. (Measured from corner to corner it is a little more, so do not go close to 8.)
- **At most 36:** two relics are 44 tiles apart or more, and each guard may stand up to 4 tiles to the wrong side. 44 less 4 less 4 is 36. Above that, a guard at one relic can keep the next relic from getting one.

I would take 23. This is reckoning on the rules of the guide, not a measurement in the game.

---

### 14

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

### 15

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

> **They ask:** How do I put two long swordsmen and one archer beside each relic?

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object RELIC {
  number_of_objects 5
  set_gaia_object_only
  min_distance_to_players 40
  temp_min_distance_group_placement 38
  actor_area 1201
  actor_area_radius 6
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

- **The treasure first.** 5 relics, 38 tiles from each other and at least 40 from the players. Each is the middle of an area with the number 1201, 6 tiles wide on every side.
- **The guards after it.** `actor_area_to_place_in 1201` lets them stand only inside such an area: two long swordsmen and one archer for each treasure. Each block gives one guard to a camp.
- **Why 9320 is not too many.** Guards of one block keep 18 tiles apart. An area is only 12 tiles from side to side, so a second one of the same block finds no room there, and when every camp has its guard, the rest are not placed.
- **`set_gaia_unconvertible`** makes them enemies of everyone. Without it they join whoever finds them first. It must stand after `set_gaia_object_only`.

The order matters: nothing may stand in the file between the treasure and its guards that could take their places. On a small map fewer camps may fit than you ask for. Untested in the game.

---

### 18

> **They ask:** I want a complete map with green islands: an island for each player and small ones between them for treasure, a prize of gold and relics on each small island, watched by wolves, fish in the sea and some hills.

**Vitruvius:** Finished, from the first section to the last line.

- **The lands:** The players have no `zone` written, so each has his own. The four small lands each have a different `zone`: without it they would all share one and could grow together.
- **The prize:** On each small island: 7 gold, one relic and three wolves. All the small islands have the same `land_id`, so each of them gets all of this.

> *[Map of 5,501 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: STARDOM, SYNC_Scandinavia and SYNC_Seize_the_Hump. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 19

> **They ask:** Build this for me, finished and ready to paste: dry islands: an island for each player, fish in the sea and some hills.

**Vitruvius:** Finished, from the first section to the last line.

- **The lands:** No `zone` is written. That is the secret: each player then has a zone of his own, and lands of different zones keep apart.

> *[Map of 3,348 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: BOP_Steppe and ES@Graveyards_v2. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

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

> **They ask:** Make me a whole map: desert islands: an island for each player and fish in the sea.

**Vitruvius:** Every section is there.

- **The lands:** No `zone` is written. That is the secret: each player then has a zone of his own, and lands of different zones keep apart.

> *[Map of 3,810 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: DUNES_, SYNC_Hideout and ZN@CircleArena. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 22

> **They ask:** Make me a whole map: dry islands: one island for each team and fish in the sea.

**Vitruvius:** Dictum, factum. The whole map:

- **The lands:** `set_zone_by_team` gives allies the same zone, so their lands may touch. Enemies have another zone and stay apart.

> *[Map of 4,342 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: ES@Sherwood_Forest_v2, SY_Wet Web and TWINPUDDLES. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 23

> **They ask:** Make me a whole map: green islands: an island for each player and small ones between them for treasure, a prize of gold and relics on each small island, fish in the sea and some hills.

**Vitruvius:** Dictum, factum. The whole map:

- **The lands:** The players have no `zone` written, so each has his own. The four small lands each have a different `zone`: without it they would all share one and could grow together.
- **The prize:** On each small island: 6 gold and one relic. All the small islands have the same `land_id`, so each of them gets all of this.

> *[Map of 5,104 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: RIVER_PIRATES, SYNC_Islands and ZN@AnyWallArena. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 24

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

### 25

> **They ask:** Build this for me, finished and ready to paste: green islands: an island for each player, fish in the sea, gold mines guarded by knights and some hills.

**Vitruvius:** Dictum, factum. The whole map:

- **The lands:** No `zone` is written. That is the secret: each player then has a zone of his own, and lands of different zones keep apart.
- **The guards:** two knights for each mine, bound to it by the area 3050.

> *[Map of 5,119 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: BIGFOOT, EGC_Black_Forest and EGC_Desert. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 26

> **They ask:** Make me a whole map: desert islands: one island for each team, fish in the sea and some hills.

**Vitruvius:** Finished, from the first section to the last line.

- **The lands:** `set_zone_by_team` gives allies the same zone, so their lands may touch. Enemies have another zone and stay apart.

> *[Map of 4,005 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: TWINPUDDLES, WSVG_Meatballs_v2 and WiC_Team Migration_v2. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 27

> **They ask:** Look over this block before I use it.
>
> ```rms
> create_object STONE {
>   number_of_objects 6
>   number_of_groups 6
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 35
>   min_distance_group_placement 40
>   actor_area 4400
>   actor_area_radius 5
> }
>
> create_object WOLF {
>   number_of_objects 9320
>   set_gaia_object_only
>   actor_area_to_place_in 4400
>   temp_min_distance_group_placement 28
> }
>
> create_object WOLF {
>   number_of_objects 9320
>   set_gaia_object_only
>   actor_area_to_place_in 4400
>   temp_min_distance_group_placement 28
> }
>
> create_object WOLF {
>   number_of_objects 9320
>   set_gaia_object_only
>   actor_area_to_place_in 4400
>   temp_min_distance_group_placement 28
> }
> ```

**Vitruvius:** `min_distance_group_placement 40` on the stone mine holds for every object that comes later too. So the guards must stay 40 tiles away, and the area reaches only 5. No place satisfies both, and no guard appears.

`temp_min_distance_group_placement` keeps the distance for this one block only.

```rms
create_object STONE {
  number_of_objects 6
  number_of_groups 6
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 35
  temp_min_distance_group_placement 40
  actor_area 4400
  actor_area_radius 5
}

create_object WOLF {
  number_of_objects 9320
  set_gaia_object_only
  actor_area_to_place_in 4400
  temp_min_distance_group_placement 28
}

create_object WOLF {
  number_of_objects 9320
  set_gaia_object_only
  actor_area_to_place_in 4400
  temp_min_distance_group_placement 28
}

create_object WOLF {
  number_of_objects 9320
  set_gaia_object_only
  actor_area_to_place_in 4400
  temp_min_distance_group_placement 28
}
```

Everything else was sound, and I left it alone.

---

### 28

> **They ask:** Write the land section for an island for each player and small ones between them for treasure. The gap between them: 10 tiles.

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
  circle_radius 34 0
  clumping_factor 15
  other_zone_avoidance_distance 10
}

create_land {
  terrain_type GRASS2
  land_percent 1
  base_size 4
  zone 2
  land_id 21
  other_zone_avoidance_distance 10
}

create_land {
  terrain_type GRASS2
  land_percent 1
  base_size 4
  zone 3
  land_id 21
  other_zone_avoidance_distance 10
}

create_land {
  terrain_type GRASS2
  land_percent 1
  base_size 4
  zone 4
  land_id 21
  other_zone_avoidance_distance 10
}

create_land {
  terrain_type GRASS2
  land_percent 1
  base_size 4
  zone 5
  land_id 21
  other_zone_avoidance_distance 10
}

create_land {
  terrain_type GRASS2
  land_percent 1
  base_size 4
  zone 6
  land_id 21
  other_zone_avoidance_distance 10
}
```

- The players have no `zone` written, so each has his own. The five small lands each have a different `zone`: without it they would all share one and could grow together.
- `other_zone_avoidance_distance 10` stops the growth 10 tiles before a land of another zone. Every land must have this line, or it does not hold.
- `circle_radius 34 0` sets all players at the same distance from the middle. That, and the same size for all, is what makes it fair.
- `land_id 21` is the name by which you place objects on these islands later.

Untested in the game. On a small map with many players, lower the gap or the islands will be thin.

---

### 29

> **They ask:** Guard each relic: one knight and one crossbowman. There should be 4 of them on the map.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object RELIC {
  number_of_objects 4
  set_gaia_object_only
  min_distance_to_players 30
  temp_min_distance_group_placement 38
  actor_area 1234
  actor_area_radius 5
}

create_object KNIGHT {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 1234
  temp_min_distance_group_placement 20
}

create_object CROSSBOWMAN {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 1234
  temp_min_distance_group_placement 20
}
```

- **The treasure first.** 4 relics, 38 tiles from each other and at least 30 from the players. Each is the middle of an area with the number 1234, 5 tiles wide on every side.
- **The guards after it.** `actor_area_to_place_in 1234` lets them stand only inside such an area: one knight and one crossbowman for each treasure. Each block gives one guard to a camp.
- **Why 9320 is not too many.** Guards of one block keep 20 tiles apart. An area is only 10 tiles from side to side, so a second one of the same block finds no room there, and when every camp has its guard, the rest are not placed.
- **`set_gaia_unconvertible`** makes them enemies of everyone. Without it they join whoever finds them first. It must stand after `set_gaia_object_only`.

The order matters: nothing may stand in the file between the treasure and its guards that could take their places. On a small map fewer camps may fit than you ask for. Untested in the game.

---

### 30

> **They ask:** My relics stand 32 tiles apart, each with an actor area of radius 3. How far apart should I keep the guards, if each relic is to get one?

**Vitruvius:** More than 6, and at most 26.

- **More than 6:** the area reaches 3 tiles on each side, so it is 6 tiles across. Guards farther apart than that cannot both stand in it. (Measured from corner to corner it is a little more, so do not go close to 6.)
- **At most 26:** two relics are 32 tiles apart or more, and each guard may stand up to 3 tiles to the wrong side. 32 less 3 less 3 is 26. Above that, a guard at one relic can keep the next relic from getting one.

I would take 17. This is reckoning on the rules of the guide, not a measurement in the game.

---

### 31

> **They ask:** A whole script, please: desert land: gold mines guarded by wolves and a lumber camp with villagers at the nearest wood for each player.

**Vitruvius:** Dictum, factum. The whole map:

- **The guards:** three wolves for each mine, bound to it by the area 7300.
- **The camps:** `place_on_forest_zone` and `find_closest` together put the lumber camp at the nearest wood.

> *[Map of 5,864 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: BOP_Steppe, SYNC_Seize_the_Hump, SYNC_Yucatan and TWINPUDDLES. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 32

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

### 33

> **They ask:** How do I let allies share an island?

**Vitruvius:** Put `set_zone_by_team` into `create_player_lands`. Allies then have the same zone, and their lands may grow together. Enemies have another zone, and `other_zone_avoidance_distance` keeps them apart. Write no `zone` beside it: the two exclude each other.

---

### 34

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

### 35

> **They ask:** A whole script, please: dry islands: an island for each player, fish in the sea, stone mines guarded by wolves and some hills.

**Vitruvius:** Here it is, complete.

- **The lands:** No `zone` is written. That is the secret: each player then has a zone of his own, and lands of different zones keep apart.
- **The guards:** one wolf for each mine, bound to it by the area 3050.

> *[Map of 5,015 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: SYNC_Scandinavia, SYNC_Team_Acropolis and ZN@Wheel. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 36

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

> **They ask:** Guard each relic: three wolves. There should be 7 of them on the map.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object RELIC {
  number_of_objects 7
  set_gaia_object_only
  min_distance_to_players 30
  temp_min_distance_group_placement 45
  actor_area 1201
  actor_area_radius 6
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

- **The treasure first.** 7 relics, 45 tiles from each other and at least 30 from the players. Each is the middle of an area with the number 1201, 6 tiles wide on every side.
- **The guards after it.** `actor_area_to_place_in 1201` lets them stand only inside such an area: three wolves for each treasure. Each block gives one guard to a camp.
- **Why 9320 is not too many.** Guards of one block keep 28 tiles apart. An area is only 12 tiles from side to side, so a second one of the same block finds no room there, and when every camp has its guard, the rest are not placed.

The order matters: nothing may stand in the file between the treasure and its guards that could take their places. On a small map fewer camps may fit than you ask for. Untested in the game.

---

### 39

> **They ask:** Find the fault in my land section.
>
> ```rms
> base_terrain WATER
>
> create_player_lands {
>   terrain_type SNOW
>   land_percent 45
>   base_size 9
>   left_border 5
>   right_border 5
>   top_border 5
>   bottom_border 5
>   circle_radius 36 0
>   clumping_factor 15
>   zone 1
>   other_zone_avoidance_distance 8
> }
> ```

**Vitruvius:** `zone 1` stands on the lands of the players. The same zone for all means that their lands may grow together, so you get one continent and not islands.

Take the line out. With no zone written, each player has his own.

```rms
base_terrain WATER

create_player_lands {
  terrain_type SNOW
  land_percent 45
  base_size 9
  left_border 5
  right_border 5
  top_border 5
  bottom_border 5
  circle_radius 36 0
  clumping_factor 15
  other_zone_avoidance_distance 8
}
```

Everything else was sound, and I left it alone.

---

### 40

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

### 41

> **They ask:** Look over this block before I use it.
>
> ```rms
> create_object STONE {
>   number_of_objects 7
>   number_of_groups 6
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 40
>   temp_min_distance_group_placement 40
>   actor_area 6060
>   actor_area_radius 4
> }
>
> create_object CROSSBOWMAN {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_gaia_unconvertible
>   actor_area_to_place_in 6060
>   temp_min_distance_group_placement 22
> }
>
> create_object CROSSBOWMAN {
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

**Vitruvius:** The stone mine belongs to no player, so its area is a common one. Objects with `set_place_for_every_player` do not belong in a common area: the guide warns against it, and you cannot count on where they will stand.

Take `set_place_for_every_player` out of the guards.

```rms
create_object STONE {
  number_of_objects 7
  number_of_groups 6
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 40
  temp_min_distance_group_placement 40
  actor_area 6060
  actor_area_radius 4
}

create_object CROSSBOWMAN {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 6060
  temp_min_distance_group_placement 22
}

create_object CROSSBOWMAN {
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

### 42

> **They ask:** A whole script, please: desert islands: an island for each player, fish in the sea, relics guarded by skirmishers and spearmen and some hills.

**Vitruvius:** Dictum, factum. The whole map:

- **The lands:** No `zone` is written. That is the secret: each player then has a zone of his own, and lands of different zones keep apart.
- **The guards:** two skirmishers and one spearman for each relic, bound to it by the area 4400.

> *[Map of 4,926 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: LAND_OF_LAKES, SEIZE_THE_HUMP and WSVG_nC@Decentring. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 43

> **They ask:** Look over this block before I use it.
>
> ```rms
> create_object RELIC {
>   number_of_objects 6
>   set_gaia_object_only
>   min_distance_to_players 30
>   temp_min_distance_group_placement 45
>   actor_area 2100
>   actor_area_radius 5
> }
>
> create_object SKIRMISHER {
>   number_of_objects 9320
>   set_gaia_unconvertible
>   set_gaia_object_only
>   actor_area_to_place_in 2100
>   temp_min_distance_group_placement 18
> }
>
> create_object SKIRMISHER {
>   number_of_objects 9320
>   set_gaia_unconvertible
>   set_gaia_object_only
>   actor_area_to_place_in 2100
>   temp_min_distance_group_placement 18
> }
>
> create_object SPEARMAN {
>   number_of_objects 9320
>   set_gaia_unconvertible
>   set_gaia_object_only
>   actor_area_to_place_in 2100
>   temp_min_distance_group_placement 18
> }
> ```

**Vitruvius:** `set_gaia_unconvertible` stands before `set_gaia_object_only`, and the guide says plainly that it must come after it. Placed so, you cannot count on it.

Change the two lines round.

```rms
create_object RELIC {
  number_of_objects 6
  set_gaia_object_only
  min_distance_to_players 30
  temp_min_distance_group_placement 45
  actor_area 2100
  actor_area_radius 5
}

create_object SKIRMISHER {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 2100
  temp_min_distance_group_placement 18
}

create_object SKIRMISHER {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 2100
  temp_min_distance_group_placement 18
}

create_object SPEARMAN {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 2100
  temp_min_distance_group_placement 18
}
```

Everything else was sound, and I left it alone.

---

### 44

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

### 45

> **They ask:** I want a complete map with desert islands: an island for each player, fish in the sea and some hills.

**Vitruvius:** Every section is there.

- **The lands:** No `zone` is written. That is the secret: each player then has a zone of his own, and lands of different zones keep apart.

> *[Map of 4,202 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: RIVER_PIRATES, SEIZE_THE_HUMP and WSVG_Sand_Maze. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 46

> **They ask:** Make me a whole map: desert islands: an island for each player and small ones between them for treasure, a prize of gold and relics on each small island, watched by wolves and fish in the sea.

**Vitruvius:** Dictum, factum. The whole map:

- **The lands:** The players have no `zone` written, so each has his own. The three small lands each have a different `zone`: without it they would all share one and could grow together.
- **The prize:** On each small island: 8 gold, one relic and three wolves. All the small islands have the same `land_id`, so each of them gets all of this.

> *[Map of 4,068 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: SYNC_Twin_Puddles and WiC_Ancient Lake_v4. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 47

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

### 48

> **They ask:** Relics: `temp_min_distance_group_placement 44`, `actor_area_radius 3`. What spacing do I give the guards so that no relic stays bare and none gets two from one block?

**Vitruvius:** More than 6, and at most 38.

- **More than 6:** the area reaches 3 tiles on each side, so it is 6 tiles across. Guards farther apart than that cannot both stand in it. (Measured from corner to corner it is a little more, so do not go close to 6.)
- **At most 38:** two relics are 44 tiles apart or more, and each guard may stand up to 3 tiles to the wrong side. 44 less 3 less 3 is 38. Above that, a guard at one relic can keep the next relic from getting one.

I would take 23. This is reckoning on the rules of the guide, not a measurement in the game.

---

### 49

> **They ask:** My relics stand 32 tiles apart, each with an actor area of radius 6. How far apart should I keep the guards, if each relic is to get one?

**Vitruvius:** More than 12, and at most 20.

- **More than 12:** the area reaches 6 tiles on each side, so it is 12 tiles across. Guards farther apart than that cannot both stand in it. (Measured from corner to corner it is a little more, so do not go close to 12.)
- **At most 20:** two relics are 32 tiles apart or more, and each guard may stand up to 6 tiles to the wrong side. 32 less 6 less 6 is 20. Above that, a guard at one relic can keep the next relic from getting one.

I would take 17. This is reckoning on the rules of the guide, not a measurement in the game.

---

### 50

> **They ask:** I put `land_id 5` into `create_player_lands` and now nobody has a Town Center. Why?

**Vitruvius:** `land_id` there disables `set_place_for_every_player`. The lands stand, but the game no longer takes them for the lands of players, and everything that should be placed for each player is lost. Take the line out. Use `land_id` only on neutral lands from `create_land`.

---

### 51

> **They ask:** Look over this block before I use it.
>
> ```rms
> create_object GOLD {
>   number_of_objects 6
>   number_of_groups 7
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 35
>   temp_min_distance_group_placement 38
>   actor_area 1234
>   actor_area_radius 5
> }
>
> create_object JAGUAR {
>   number_of_objects 9320
>   set_gaia_object_only
>   temp_min_distance_group_placement 18
> }
>
> create_object JAGUAR {
>   number_of_objects 9320
>   set_gaia_object_only
>   temp_min_distance_group_placement 18
> }
> ```

**Vitruvius:** Nothing ties the guards to the gold mine. With 9320 asked for, they fill the whole map, one every 18 tiles, towns included.

Put `actor_area_to_place_in 1234` back.

```rms
create_object GOLD {
  number_of_objects 6
  number_of_groups 7
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 35
  temp_min_distance_group_placement 38
  actor_area 1234
  actor_area_radius 5
}

create_object JAGUAR {
  number_of_objects 9320
  set_gaia_object_only
  actor_area_to_place_in 1234
  temp_min_distance_group_placement 18
}

create_object JAGUAR {
  number_of_objects 9320
  set_gaia_object_only
  actor_area_to_place_in 1234
  temp_min_distance_group_placement 18
}
```

Everything else was sound, and I left it alone.

---

### 52

> **They ask:** Look over this block before I use it.
>
> ```rms
> create_object GOLD {
>   number_of_objects 6
>   number_of_groups 5
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 30
>   temp_min_distance_group_placement 40
>   actor_area 1201
>   actor_area_radius 6
> }
>
> create_object CROSSBOWMAN {
>   number_of_objects 9320
>   set_gaia_unconvertible
>   set_gaia_object_only
>   actor_area_to_place_in 1201
>   temp_min_distance_group_placement 25
> }
>
> create_object CROSSBOWMAN {
>   number_of_objects 9320
>   set_gaia_unconvertible
>   set_gaia_object_only
>   actor_area_to_place_in 1201
>   temp_min_distance_group_placement 25
> }
>
> create_object SPEARMAN {
>   number_of_objects 9320
>   set_gaia_unconvertible
>   set_gaia_object_only
>   actor_area_to_place_in 1201
>   temp_min_distance_group_placement 25
> }
> ```

**Vitruvius:** `set_gaia_unconvertible` stands before `set_gaia_object_only`, and the guide says plainly that it must come after it. Placed so, you cannot count on it.

Change the two lines round.

```rms
create_object GOLD {
  number_of_objects 6
  number_of_groups 5
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 30
  temp_min_distance_group_placement 40
  actor_area 1201
  actor_area_radius 6
}

create_object CROSSBOWMAN {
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

create_object SPEARMAN {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 1201
  temp_min_distance_group_placement 25
}
```

Everything else was sound, and I left it alone.

---

### 53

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

### 54

> **They ask:** Find the fault in my land section.
>
> ```rms
> base_terrain WATER
>
> create_player_lands {
>   terrain_type DIRT
>   land_percent 35
>   base_size 10
>   left_border 8
>   right_border 8
>   top_border 8
>   bottom_border 8
>   circle_radius 38 0
>   clumping_factor 15
>   land_id 107
>   other_zone_avoidance_distance 10
> }
>
> create_land {
>   terrain_type DESERT
>   land_percent 1
>   base_size 4
>   zone 2
>   land_id 77
>   other_zone_avoidance_distance 10
> }
>
> create_land {
>   terrain_type DESERT
>   land_percent 1
>   base_size 4
>   zone 3
>   land_id 77
>   other_zone_avoidance_distance 10
> }
>
> create_land {
>   terrain_type DESERT
>   land_percent 1
>   base_size 4
>   zone 4
>   land_id 77
>   other_zone_avoidance_distance 10
> }
>
> create_land {
>   terrain_type DESERT
>   land_percent 1
>   base_size 4
>   zone 5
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
  land_percent 35
  base_size 10
  left_border 8
  right_border 8
  top_border 8
  bottom_border 8
  circle_radius 38 0
  clumping_factor 15
  other_zone_avoidance_distance 10
}

create_land {
  terrain_type DESERT
  land_percent 1
  base_size 4
  zone 2
  land_id 77
  other_zone_avoidance_distance 10
}

create_land {
  terrain_type DESERT
  land_percent 1
  base_size 4
  zone 3
  land_id 77
  other_zone_avoidance_distance 10
}

create_land {
  terrain_type DESERT
  land_percent 1
  base_size 4
  zone 4
  land_id 77
  other_zone_avoidance_distance 10
}

create_land {
  terrain_type DESERT
  land_percent 1
  base_size 4
  zone 5
  land_id 77
  other_zone_avoidance_distance 10
}
```

Everything else was sound, and I left it alone.

---

### 55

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

### 56

> **They ask:** My gaia knights left the relic they should guard and joined my enemy. What did I forget?

**Vitruvius:** `set_gaia_unconvertible`, after `set_gaia_object_only`. Without it, units of Gaia join the first player who finds them. With it, they are enemies of everyone and attack what comes near. One warning: it does not work when you test the map from the scenario editor, so start a real game to see it.

---

[Next page](joined_v1_02.md)
