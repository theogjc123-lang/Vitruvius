# Pieces that work together: guards, islands, prizes, whole maps, page 3 of 8

### 107

> **They ask:** What is the difference between `min_distance_group_placement` and `temp_min_distance_group_placement`, and why does it matter for guarded relics?

**Vitruvius:** The first holds for this block **and for every object that comes later**. The second holds for this block only.

Suppose your relics have `min_distance_group_placement 30`. Then the wolves that come after them must also stay 30 tiles away, and a relic can never have a guard beside it. With `temp_min_distance_group_placement 30` the relics are spread in the same way, and the guards are free to come near.

---

### 108

> **They ask:** A whole script, please: green islands: an island for each player and small ones between them for treasure, a prize of gold on each small island and fish in the sea.

**Vitruvius:** Finished, from the first section to the last line.

- **The lands:** The players have no `zone` written, so each has his own. The five small lands each have a different `zone`: without it they would all share one and could grow together.
- **The prize:** On each small island: 6 gold. All the small islands have the same `land_id`, so each of them gets all of this.

> *[Map of 4,483 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: GigaRandom(Standard) and ZN@PerfectForest. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 109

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

### 110

> **They ask:** I want a complete map with green land: relics guarded by spearmen and archers and a lumber camp with villagers at the nearest wood for each player.

**Vitruvius:** Every section is there.

- **The guards:** one spearman and one archer for each relic, bound to it by the area 5150.
- **The camps:** `place_on_forest_zone` and `find_closest` together put the lumber camp at the nearest wood.

> *[Map of 4,799 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: GigaRandom(Standard), MRC_Bog v1.2, SYNC_Hideout and SYNC_Islands. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 111

> **They ask:** A whole script, please: green islands: an island for each player, fish in the sea and relics guarded by wolves.

**Vitruvius:** Dictum, factum. The whole map:

- **The lands:** No `zone` is written. That is the secret: each player then has a zone of his own, and lands of different zones keep apart.
- **The guards:** one wolf for each relic, bound to it by the area 1201.

> *[Map of 3,184 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: ES@Graveyards_v2 and ZN@WaterWars. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 112

> **They ask:** Make me a whole map: green islands: one ring of land shared by all the players, with an island in the middle, a prize of gold and relics on the middle one, fish in the sea and some hills.

**Vitruvius:** Finished, from the first section to the last line.

- **The lands:** `zone 1` is the same for all players, so their lands grow together. The middle has `zone 2` and stays apart.
- **The prize:** On the island in the middle: 5 gold and one relic.

> *[Map of 3,971 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: GigaRandom(Standard), MRC_Bog v1.2 and SYNC_Windmill. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 113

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

### 114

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

### 115

> **They ask:** I want every relic guarded by one watch tower and one spearman. Write it. Explain the numbers.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object RELIC {
  number_of_objects 7
  set_gaia_object_only
  min_distance_to_players 40
  temp_min_distance_group_placement 45
  actor_area 7300
  actor_area_radius 6
}

create_object WATCH_TOWER {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 7300
  temp_min_distance_group_placement 25
}

create_object SPEARMAN {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 7300
  temp_min_distance_group_placement 25
}
```

- **The treasure first.** 7 relics, 45 tiles from each other and at least 40 from the players. Each is the middle of an area with the number 7300, 6 tiles wide on every side.
- **The guards after it.** `actor_area_to_place_in 7300` lets them stand only inside such an area: one watch tower and one spearman for each treasure. Each block gives one guard to a camp.
- **Why 9320 is not too many.** Guards of one block keep 25 tiles apart. An area is only 12 tiles from side to side, so a second one of the same block finds no room there, and when every camp has its guard, the rest are not placed.
- **`set_gaia_unconvertible`** makes them enemies of everyone. Without it they join whoever finds them first. It must stand after `set_gaia_object_only`.

The order matters: nothing may stand in the file between the treasure and its guards that could take their places. On a small map fewer camps may fit than you ask for. Untested in the game.

---

### 116

> **They ask:** The relics on this map are too easy to take. Put one spearman and one archer beside each. Only the part that changes.
>
> > *[Map of 14,625 characters, whole in the lesson itself.]*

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

- The relics come first, and each makes an area 1234, 4 tiles on every side.
- After them stand the guards, one spearman and one archer for each relic, bound to that area by `actor_area_to_place_in 1234`.
- I set the relics 30 tiles apart, where they had 20, so that the camps do not run into each other.
- `set_gaia_unconvertible` keeps them enemies of everyone. Without it they would join the first player who finds them. I have read it, not played it.

---

### 117

> **They ask:** Make 7 relics, each with two crossbowmen and one spearman around it, so that nobody takes one for free.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object RELIC {
  number_of_objects 7
  set_gaia_object_only
  min_distance_to_players 40
  temp_min_distance_group_placement 38
  actor_area 1234
  actor_area_radius 5
}

create_object CROSSBOWMAN {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 1234
  temp_min_distance_group_placement 28
}

create_object CROSSBOWMAN {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 1234
  temp_min_distance_group_placement 28
}

create_object SPEARMAN {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 1234
  temp_min_distance_group_placement 28
}
```

- **The treasure first.** 7 relics, 38 tiles from each other and at least 40 from the players. Each is the middle of an area with the number 1234, 5 tiles wide on every side.
- **The guards after it.** `actor_area_to_place_in 1234` lets them stand only inside such an area: two crossbowmen and one spearman for each treasure. Each block gives one guard to a camp.
- **Why 9320 is not too many.** Guards of one block keep 28 tiles apart. An area is only 10 tiles from side to side, so a second one of the same block finds no room there, and when every camp has its guard, the rest are not placed.
- **`set_gaia_unconvertible`** makes them enemies of everyone. Without it they join whoever finds them first. It must stand after `set_gaia_object_only`.

The order matters: nothing may stand in the file between the treasure and its guards that could take their places. On a small map fewer camps may fit than you ask for. Untested in the game.

---

### 118

> **They ask:** Build this for me, finished and ready to paste: green islands: an island for each player, fish in the sea, relics guarded by skirmishers and spearmen and some hills.

**Vitruvius:** Dictum, factum. The whole map:

- **The lands:** No `zone` is written. That is the secret: each player then has a zone of his own, and lands of different zones keep apart.
- **The guards:** two skirmishers and one spearman for each relic, bound to it by the area 3050.

> *[Map of 4,574 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: SLU_Map_Pack_v2, WiC_Ancient Lake_v4 and ZN@Wheel. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 119

> **They ask:** Make 7 neutral gold mines, each with two crossbowmen and one spearman around it, so that nobody takes one for free.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object GOLD {
  number_of_objects 6
  number_of_groups 7
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 35
  temp_min_distance_group_placement 38
  actor_area 2100
  actor_area_radius 6
}

create_object CROSSBOWMAN {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 2100
  temp_min_distance_group_placement 25
}

create_object CROSSBOWMAN {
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

- **The treasure first.** 7 mines of 6 gold, 38 tiles from each other and at least 35 from the players. Each is the middle of an area with the number 2100, 6 tiles wide on every side.
- **The guards after it.** `actor_area_to_place_in 2100` lets them stand only inside such an area: two crossbowmen and one spearman for each treasure. Each block gives one guard to a camp.
- **Why 9320 is not too many.** Guards of one block keep 25 tiles apart. An area is only 12 tiles from side to side, so a second one of the same block finds no room there, and when every camp has its guard, the rest are not placed.
- **`set_gaia_unconvertible`** makes them enemies of everyone. Without it they join whoever finds them first. It must stand after `set_gaia_object_only`.

The order matters: nothing may stand in the file between the treasure and its guards that could take their places. On a small map fewer camps may fit than you ask for. Untested in the game.

---

### 120

> **They ask:** Build this for me, finished and ready to paste: desert islands: an island for each player and small ones between them for treasure, a prize of gold and relics on each small island and fish in the sea.

**Vitruvius:** Here it is, complete.

- **The lands:** The players have no `zone` written, so each has his own. The five small lands each have a different `zone`: without it they would all share one and could grow together.
- **The prize:** On each small island: 6 gold and one relic. All the small islands have the same `land_id`, so each of them gets all of this.

> *[Map of 4,779 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: GigaRandom(Standard), SYNC_Two_Rivers and ZN@PerfectForest. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 121

> **They ask:** Build this for me, finished and ready to paste: green land: relics guarded by watch towers and spearmen, a lumber camp with villagers at the nearest wood for each player and some hills.

**Vitruvius:** Dictum, factum. The whole map:

- **The guards:** one watch tower and one spearman for each relic, bound to it by the area 1234.
- **The camps:** `place_on_forest_zone` and `find_closest` together put the lumber camp at the nearest wood.

> *[Map of 4,877 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: CM_Atoll, GigaRandom(Standard) and ZN@Wheel. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 122

> **They ask:** Check these lands, please.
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
>   clumping_factor 15
>   land_id 70
>   set_zone_by_team
>   other_zone_avoidance_distance 8
> }
> ```

**Vitruvius:** `land_id` in `create_player_lands` takes the lands away from `set_place_for_every_player`. The islands appear, but no Town Center, no villagers and no mines.

Take `land_id` out of the players' lands. It belongs on neutral lands only.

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
  clumping_factor 15
  set_zone_by_team
  other_zone_avoidance_distance 8
}
```

Everything else was sound, and I left it alone.

---

### 123

> **They ask:** I put `land_id 5` into `create_player_lands` and now nobody has a Town Center. Why?

**Vitruvius:** `land_id` there disables `set_place_for_every_player`. The lands stand, but the game no longer takes them for the lands of players, and everything that should be placed for each player is lost. Take the line out. Use `land_id` only on neutral lands from `create_land`.

---

### 124

> **They ask:** A whole script, please: green islands: an island for each player, fish in the sea and some hills.

**Vitruvius:** Dictum, factum. The whole map:

- **The lands:** No `zone` is written. That is the secret: each player then has a zone of his own, and lands of different zones keep apart.

> *[Map of 4,004 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: SYNC_JDGrossrox, SYNC_Windmill and WiC_Map_Pack_v4. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 125

> **They ask:** I want a complete map with dry land: relics guarded by watch towers and some hills.

**Vitruvius:** Finished, from the first section to the last line.

- **The guards:** one watch tower for each relic, bound to it by the area 1234.

> *[Map of 4,630 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: GigaRandom(Standard), SYNC_Golden_Hill and SYNC_Twin_Puddles. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 126

> **They ask:** A whole script, please: dry islands: one island for each team, fish in the sea, relics guarded by skirmishers and spearmen and some hills.

**Vitruvius:** Dictum, factum. The whole map:

- **The lands:** `set_zone_by_team` gives allies the same zone, so their lands may touch. Enemies have another zone and stay apart.
- **The guards:** two skirmishers and one spearman for each relic, bound to it by the area 6060.

> *[Map of 5,179 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: CM_Atoll, GigaRandom(Standard) and WiC_Map_Pack_v4. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 127

> **They ask:** I want a complete map with snowy islands: an island for each player and small ones between them for treasure, a prize of gold on each small island, watched by wolves and fish in the sea.

**Vitruvius:** Dictum, factum. The whole map:

- **The lands:** The players have no `zone` written, so each has his own. The three small lands each have a different `zone`: without it they would all share one and could grow together.
- **The prize:** On each small island: 6 gold and two wolves. All the small islands have the same `land_id`, so each of them gets all of this.

> *[Map of 5,086 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: GigaRandom(Standard), WiC Contest Map Pack v1.0 and WiC_Map_Pack_v4. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 128

> **They ask:** Make 6 neutral gold mines, each with one wolf around it, so that nobody takes one for free.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object GOLD {
  number_of_objects 5
  number_of_groups 6
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 40
  temp_min_distance_group_placement 42
  actor_area 3050
  actor_area_radius 5
}

create_object WOLF {
  number_of_objects 9320
  set_gaia_object_only
  actor_area_to_place_in 3050
  temp_min_distance_group_placement 25
}
```

- **The treasure first.** 6 mines of 5 gold, 42 tiles from each other and at least 40 from the players. Each is the middle of an area with the number 3050, 5 tiles wide on every side.
- **The guards after it.** `actor_area_to_place_in 3050` lets them stand only inside such an area: one wolf for each treasure. Each block gives one guard to a camp.
- **Why 9320 is not too many.** Guards of one block keep 25 tiles apart. An area is only 10 tiles from side to side, so a second one of the same block finds no room there, and when every camp has its guard, the rest are not placed.

The order matters: nothing may stand in the file between the treasure and its guards that could take their places. On a small map fewer camps may fit than you ask for. Untested in the game.

---

### 129

> **They ask:** Write the land section for an island for each player. The gap between them: 7 tiles.

**Vitruvius:** Under `<LAND_GENERATION>`:

```rms
base_terrain WATER

create_player_lands {
  terrain_type DESERT
  land_percent 50
  base_size 9
  left_border 6
  right_border 6
  top_border 6
  bottom_border 6
  circle_radius 34 0
  clumping_factor 15
  other_zone_avoidance_distance 7
}
```

- No `zone` is written. That is the secret: each player then has a zone of his own, and lands of different zones keep apart.
- `other_zone_avoidance_distance 7` stops the growth 7 tiles before a land of another zone.
- `circle_radius 34 0` sets all players at the same distance from the middle. That, and the same size for all, is what makes it fair.

Untested in the game. On a small map with many players, lower the gap or the islands will be thin.

---

### 130

> **They ask:** A whole script, please: dry islands: an island for each player, fish in the sea and relics guarded by skirmishers and spearmen.

**Vitruvius:** Here it is, complete.

- **The lands:** No `zone` is written. That is the secret: each player then has a zone of his own, and lands of different zones keep apart.
- **The guards:** two skirmishers and one spearman for each relic, bound to it by the area 4400.

> *[Map of 4,435 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: GigaRandom(Standard) and SYNC_Golden_Hill. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 131

> **They ask:** Make me a whole map: snowy islands: one ring of land shared by all the players, with an island in the middle, a prize of gold on the middle one, watched by wolves, fish in the sea and some hills.

**Vitruvius:** Finished, from the first section to the last line.

- **The lands:** `zone 1` is the same for all players, so their lands grow together. The middle has `zone 2` and stays apart.
- **The prize:** On the island in the middle: 6 gold and two wolves.

> *[Map of 4,074 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: GigaRandom(Standard). The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 132

> **They ask:** Make 7 relics, each with three wolves around it, so that nobody takes one for free.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object RELIC {
  number_of_objects 7
  set_gaia_object_only
  min_distance_to_players 35
  temp_min_distance_group_placement 38
  actor_area 6060
  actor_area_radius 4
}

create_object WOLF {
  number_of_objects 9320
  set_gaia_object_only
  actor_area_to_place_in 6060
  temp_min_distance_group_placement 28
}

create_object WOLF {
  number_of_objects 9320
  set_gaia_object_only
  actor_area_to_place_in 6060
  temp_min_distance_group_placement 28
}

create_object WOLF {
  number_of_objects 9320
  set_gaia_object_only
  actor_area_to_place_in 6060
  temp_min_distance_group_placement 28
}
```

- **The treasure first.** 7 relics, 38 tiles from each other and at least 35 from the players. Each is the middle of an area with the number 6060, 4 tiles wide on every side.
- **The guards after it.** `actor_area_to_place_in 6060` lets them stand only inside such an area: three wolves for each treasure. Each block gives one guard to a camp.
- **Why 9320 is not too many.** Guards of one block keep 28 tiles apart. An area is only 8 tiles from side to side, so a second one of the same block finds no room there, and when every camp has its guard, the rest are not placed.

The order matters: nothing may stand in the file between the treasure and its guards that could take their places. On a small map fewer camps may fit than you ask for. Untested in the game.

---

### 133

> **They ask:** Build this for me, finished and ready to paste: snowy land: relics guarded by watch towers and spearmen and a mill with deer for each player.

**Vitruvius:** Here it is, complete.

- **The guards:** one watch tower and one spearman for each relic, bound to it by the area 1201.
- **The camps:** Each player gets a mill 17 to 22 tiles from home, with the area 140 around it.

> *[Map of 4,826 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: GigaRandom(Standard), WiC Contest Map Pack v1.0 and ZN@Wheel. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 134

> **They ask:** I do not want gold near the centre. How do I forbid it? Explain the numbers.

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

create_object GOLD {
  number_of_objects 4
  number_of_groups 6
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 25
  temp_min_distance_group_placement 20
  avoid_actor_area 1500
}
```

- `create_actor_area` counts in tiles, not in percent. So each size of map needs its own line, and the middle is half the side: 60 on a Tiny map of 120, 120 on a Gigantic one of 240.
- The last number is how far the area reaches: here the side divided by 5.
- `avoid_actor_area 1500` then keeps gold out of it.

Untested in the game.

---

### 135

> **They ask:** My guarded treasures do not come out right. What is wrong?
>
> ```rms
> create_object RELIC {
>   number_of_objects 5
>   set_gaia_object_only
>   min_distance_to_players 35
>   temp_min_distance_group_placement 32
>   actor_area 5150
>   actor_area_radius 4
> }
>
> create_object LIGHT_CAVALRY {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_gaia_unconvertible
>   actor_area_to_place_in 5150
>   temp_min_distance_group_placement 22
> }
>
> create_object LIGHT_CAVALRY {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_gaia_unconvertible
>   actor_area_to_place_in 5150
>   temp_min_distance_group_placement 22
> }
> ```

**Vitruvius:** The relic belongs to no player, so its area is a common one. Objects with `set_place_for_every_player` do not belong in a common area: the guide warns against it, and you cannot count on where they will stand.

Take `set_place_for_every_player` out of the guards.

```rms
create_object RELIC {
  number_of_objects 5
  set_gaia_object_only
  min_distance_to_players 35
  temp_min_distance_group_placement 32
  actor_area 5150
  actor_area_radius 4
}

create_object LIGHT_CAVALRY {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 5150
  temp_min_distance_group_placement 22
}

create_object LIGHT_CAVALRY {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 5150
  temp_min_distance_group_placement 22
}
```

Everything else was sound, and I left it alone.

---

### 136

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

### 137

> **They ask:** Make me a whole map: green islands: an island for each player and a neutral one in the middle, a prize of gold and relics on the middle one, fish in the sea and some hills.

**Vitruvius:** Finished, from the first section to the last line.

- **The lands:** The players have no `zone` of theirs written, so each has his own. The middle land has `zone 2`, which no player has.
- **The prize:** On the island in the middle: 6 gold and one relic.

> *[Map of 3,700 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: SYNC_Migration and WiC Contest Map Pack v1.0. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 138

> **They ask:** Build this for me, finished and ready to paste: green islands: one island for each team, fish in the sea and relics guarded by knights.

**Vitruvius:** Every section is there.

- **The lands:** `set_zone_by_team` gives allies the same zone, so their lands may touch. Enemies have another zone and stay apart.
- **The guards:** two knights for each relic, bound to it by the area 6060.

> *[Map of 4,071 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: 2015 Map Pack, Water Map Pack and WiC Contest Map Pack v1.0. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 139

> **They ask:** My guarded treasures do not come out right. What is wrong?
>
> ```rms
> create_object STONE {
>   number_of_objects 7
>   number_of_groups 4
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 35
>   min_distance_group_placement 32
>   actor_area 2100
>   actor_area_radius 6
> }
>
> create_object WATCH_TOWER {
>   number_of_objects 9320
>   set_gaia_object_only
>   set_gaia_unconvertible
>   actor_area_to_place_in 2100
>   temp_min_distance_group_placement 18
> }
> ```

**Vitruvius:** `min_distance_group_placement 32` on the stone mine holds for every object that comes later too. So the guards must stay 32 tiles away, and the area reaches only 6. No place satisfies both, and no guard appears.

`temp_min_distance_group_placement` keeps the distance for this one block only.

```rms
create_object STONE {
  number_of_objects 7
  number_of_groups 4
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 35
  temp_min_distance_group_placement 32
  actor_area 2100
  actor_area_radius 6
}

create_object WATCH_TOWER {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 2100
  temp_min_distance_group_placement 18
}
```

Everything else was sound, and I left it alone.

---

### 140

> **They ask:** Make 5 relics, each with two jaguars around it, so that nobody takes one for free.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object RELIC {
  number_of_objects 5
  set_gaia_object_only
  min_distance_to_players 35
  temp_min_distance_group_placement 45
  actor_area 1234
  actor_area_radius 4
}

create_object JAGUAR {
  number_of_objects 9320
  set_gaia_object_only
  actor_area_to_place_in 1234
  temp_min_distance_group_placement 25
}

create_object JAGUAR {
  number_of_objects 9320
  set_gaia_object_only
  actor_area_to_place_in 1234
  temp_min_distance_group_placement 25
}
```

- **The treasure first.** 5 relics, 45 tiles from each other and at least 35 from the players. Each is the middle of an area with the number 1234, 4 tiles wide on every side.
- **The guards after it.** `actor_area_to_place_in 1234` lets them stand only inside such an area: two jaguars for each treasure. Each block gives one guard to a camp.
- **Why 9320 is not too many.** Guards of one block keep 25 tiles apart. An area is only 8 tiles from side to side, so a second one of the same block finds no room there, and when every camp has its guard, the rest are not placed.

The order matters: nothing may stand in the file between the treasure and its guards that could take their places. On a small map fewer camps may fit than you ask for. Untested in the game.

---

### 141

> **They ask:** Make me a whole map: dry islands: an island for each player and fish in the sea.

**Vitruvius:** Finished, from the first section to the last line.

- **The lands:** No `zone` is written. That is the secret: each player then has a zone of his own, and lands of different zones keep apart.

> *[Map of 3,881 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: SYNC_Hideout, WiC_Map_Pack_v4 and ZN@AnyWallArena. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 142

> **They ask:** I want a complete map with green land: relics guarded by wolves and a mill with deer for each player.

**Vitruvius:** Every section is there.

- **The guards:** one wolf for each relic, bound to it by the area 1234.
- **The camps:** Each player gets a mill 14 to 19 tiles from home, with the area 305 around it.

> *[Map of 4,528 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: GigaRandom(Standard), SYNC_Black_Forest, SYNC_Shallow_Web and WiC_Map_Pack_v4. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 143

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

### 144

> **They ask:** Make me a whole map: dry islands: an island for each player, fish in the sea, relics guarded by knights and some hills.

**Vitruvius:** Finished, from the first section to the last line.

- **The lands:** No `zone` is written. That is the secret: each player then has a zone of his own, and lands of different zones keep apart.
- **The guards:** two knights for each relic, bound to it by the area 1234.

> *[Map of 4,131 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: Water Map Pack and ZN@WaterWars. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 145

> **They ask:** A whole script, please: green islands: an island for each player and small ones between them for treasure, a prize of gold on each small island, watched by wolves, fish in the sea and some hills.

**Vitruvius:** Here it is, complete.

- **The lands:** The players have no `zone` written, so each has his own. The four small lands each have a different `zone`: without it they would all share one and could grow together.
- **The prize:** On each small island: 8 gold and three wolves. All the small islands have the same `land_id`, so each of them gets all of this.

> *[Map of 4,776 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: SYNC_Two_Rivers, WSVG_Sand_Maze and WiC Contest Map Pack v1.0. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 146

> **They ask:** Write the land section for an island for each player and a neutral one in the middle.

**Vitruvius:** Under `<LAND_GENERATION>`:

```rms
base_terrain WATER

create_player_lands {
  terrain_type GRASS3
  land_percent 35
  base_size 9
  left_border 6
  right_border 6
  top_border 6
  bottom_border 6
  circle_radius 34 0
  clumping_factor 15
  other_zone_avoidance_distance 10
}

create_land {
  terrain_type GRASS
  land_percent 4
  base_size 5
  land_position 50 50
  zone 2
  land_id 77
  other_zone_avoidance_distance 10
}
```

- The players have no `zone` of theirs written, so each has his own. The middle land has `zone 2`, which no player has.
- `other_zone_avoidance_distance 10` stops the growth 10 tiles before a land of another zone. Every land must have this line, or it does not hold.
- `circle_radius 34 0` sets all players at the same distance from the middle. That, and the same size for all, is what makes it fair.
- `land_id 77` is the name by which you place objects on this island later.

Untested in the game. On a small map with many players, lower the gap or the islands will be thin.

---

### 147

> **They ask:** A whole script, please: desert land: gold mines guarded by light cavalry.

**Vitruvius:** Every section is there.

- **The guards:** two light cavalry for each mine, bound to it by the area 4400.

> *[Map of 3,881 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: MRC_Ring Nomad v2.1, SYNC_Islands and SYNC_Twin_Puddles. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 148

> **They ask:** My guarded treasures do not come out right. What is wrong?
>
> ```rms
> create_object RELIC {
>   number_of_objects 6
>   set_gaia_object_only
>   min_distance_to_players 35
>   temp_min_distance_group_placement 40
>   actor_area 7300
>   actor_area_radius 6
> }
>
> create_object WOLF {
>   number_of_objects 9320
>   set_gaia_object_only
>   actor_area_to_place_in 7300
>   temp_min_distance_group_placement 50
> }
>
> create_object WOLF {
>   number_of_objects 9320
>   set_gaia_object_only
>   actor_area_to_place_in 7300
>   temp_min_distance_group_placement 50
> }
>
> create_object WOLF {
>   number_of_objects 9320
>   set_gaia_object_only
>   actor_area_to_place_in 7300
>   temp_min_distance_group_placement 50
> }
> ```

**Vitruvius:** The guards of one block keep 50 tiles apart, but the treasures may be only 40 tiles from each other. When one has its guard, its neighbour is too near to get another, and stays bare.

Lower it to 22: more than the 12 tiles across one area, and no more than 40 less 12.

```rms
create_object RELIC {
  number_of_objects 6
  set_gaia_object_only
  min_distance_to_players 35
  temp_min_distance_group_placement 40
  actor_area 7300
  actor_area_radius 6
}

create_object WOLF {
  number_of_objects 9320
  set_gaia_object_only
  actor_area_to_place_in 7300
  temp_min_distance_group_placement 22
}

create_object WOLF {
  number_of_objects 9320
  set_gaia_object_only
  actor_area_to_place_in 7300
  temp_min_distance_group_placement 22
}

create_object WOLF {
  number_of_objects 9320
  set_gaia_object_only
  actor_area_to_place_in 7300
  temp_min_distance_group_placement 22
}
```

Everything else was sound, and I left it alone.

---

### 149

> **They ask:** Put a mining camp beside the main gold of each player. And tell me why it works.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 14
  max_distance_to_players 19
  actor_area 220
  actor_area_radius 4
}

create_object MINING_CAMP {
  set_place_for_every_player
  actor_area_to_place_in 220
  override_actor_radius_if_required
}
```

- Each player gets 7 gold, 14 to 19 tiles from home.
- His mining camp may stand only in the area of that gold. `override_actor_radius_if_required` widens the area if the building does not fit.
- Both blocks have `set_place_for_every_player`, and that is needed: only objects of a player may be put into the area of a player.

Untested in the game.

---

### 150

> **They ask:** Build this for me, finished and ready to paste: green islands: an island for each player, fish in the sea, relics guarded by wolves and some hills.

**Vitruvius:** Every section is there.

- **The lands:** No `zone` is written. That is the secret: each player then has a zone of his own, and lands of different zones keep apart.
- **The guards:** one wolf for each relic, bound to it by the area 1201.

> *[Map of 4,759 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: BOP_Steppe, SYNC_JDGrossrox and SYNC_Shallow_Web. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 151

> **They ask:** Give me the lands for this: an island for each player and a neutral one in the middle.

**Vitruvius:** Under `<LAND_GENERATION>`:

```rms
base_terrain WATER

create_player_lands {
  terrain_type GRASS2
  land_percent 45
  base_size 9
  left_border 6
  right_border 6
  top_border 6
  bottom_border 6
  circle_radius 34 0
  clumping_factor 15
  other_zone_avoidance_distance 7
}

create_land {
  terrain_type GRASS
  land_percent 4
  base_size 5
  land_position 50 50
  zone 2
  land_id 13
  other_zone_avoidance_distance 7
}
```

- The players have no `zone` of theirs written, so each has his own. The middle land has `zone 2`, which no player has.
- `other_zone_avoidance_distance 7` stops the growth 7 tiles before a land of another zone. Every land must have this line, or it does not hold.
- `circle_radius 34 0` sets all players at the same distance from the middle. That, and the same size for all, is what makes it fair.
- `land_id 13` is the name by which you place objects on this island later.

Untested in the game. On a small map with many players, lower the gap or the islands will be thin.

---

### 152

> **They ask:** These should be islands, but something is wrong. What?
>
> ```rms
> base_terrain GRASS2
>
> create_player_lands {
>   terrain_type GRASS2
>   land_percent 40
>   base_size 10
>   left_border 5
>   right_border 5
>   top_border 5
>   bottom_border 5
>   circle_radius 38 0
>   clumping_factor 15
>   other_zone_avoidance_distance 8
> }
>
> create_land {
>   terrain_type DESERT
>   land_percent 5
>   base_size 5
>   land_position 50 50
>   zone 2
>   land_id 40
>   other_zone_avoidance_distance 8
> }
> ```

**Vitruvius:** `base_terrain GRASS2` fills the map with the same ground as the lands. The gaps are there, but there is no water in them.

The ground between islands must be water: `base_terrain WATER`.

```rms
base_terrain WATER

create_player_lands {
  terrain_type GRASS2
  land_percent 40
  base_size 10
  left_border 5
  right_border 5
  top_border 5
  bottom_border 5
  circle_radius 38 0
  clumping_factor 15
  other_zone_avoidance_distance 8
}

create_land {
  terrain_type DESERT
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

### 153

> **They ask:** My relics stand 32 tiles apart, each with an actor area of radius 3. How far apart should I keep the guards, if each relic is to get one?

**Vitruvius:** More than 6, and at most 26.

- **More than 6:** the area reaches 3 tiles on each side, so it is 6 tiles across. Guards farther apart than that cannot both stand in it. (Measured from corner to corner it is a little more, so do not go close to 6.)
- **At most 26:** two relics are 32 tiles apart or more, and each guard may stand up to 3 tiles to the wrong side. 32 less 3 less 3 is 26. Above that, a guard at one relic can keep the next relic from getting one.

I would take 17. This is reckoning on the rules of the guide, not a measurement in the game.

---

### 154

> **They ask:** Make 5 relics, each with two light cavalry around it, so that nobody takes one for free.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object RELIC {
  number_of_objects 5
  set_gaia_object_only
  min_distance_to_players 35
  temp_min_distance_group_placement 45
  actor_area 1201
  actor_area_radius 4
}

create_object LIGHT_CAVALRY {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 1201
  temp_min_distance_group_placement 20
}

create_object LIGHT_CAVALRY {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 1201
  temp_min_distance_group_placement 20
}
```

- **The treasure first.** 5 relics, 45 tiles from each other and at least 35 from the players. Each is the middle of an area with the number 1201, 4 tiles wide on every side.
- **The guards after it.** `actor_area_to_place_in 1201` lets them stand only inside such an area: two light cavalry for each treasure. Each block gives one guard to a camp.
- **Why 9320 is not too many.** Guards of one block keep 20 tiles apart. An area is only 8 tiles from side to side, so a second one of the same block finds no room there, and when every camp has its guard, the rest are not placed.
- **`set_gaia_unconvertible`** makes them enemies of everyone. Without it they join whoever finds them first. It must stand after `set_gaia_object_only`.

The order matters: nothing may stand in the file between the treasure and its guards that could take their places. On a small map fewer camps may fit than you ask for. Untested in the game.

---

### 155

> **They ask:** Relics: `temp_min_distance_group_placement 60`, `actor_area_radius 3`. What spacing do I give the guards so that no relic stays bare and none gets two from one block?

**Vitruvius:** More than 6, and at most 54.

- **More than 6:** the area reaches 3 tiles on each side, so it is 6 tiles across. Guards farther apart than that cannot both stand in it. (Measured from corner to corner it is a little more, so do not go close to 6.)
- **At most 54:** two relics are 60 tiles apart or more, and each guard may stand up to 3 tiles to the wrong side. 60 less 3 less 3 is 54. Above that, a guard at one relic can keep the next relic from getting one.

I would take 31. This is reckoning on the rules of the guide, not a measurement in the game.

---

### 156

> **They ask:** My guarded treasures do not come out right. What is wrong?
>
> ```rms
> create_object SPEARMAN {
>   number_of_objects 9320
>   set_gaia_object_only
>   set_gaia_unconvertible
>   actor_area_to_place_in 1234
>   temp_min_distance_group_placement 20
> }
>
> create_object ARCHER {
>   number_of_objects 9320
>   set_gaia_object_only
>   set_gaia_unconvertible
>   actor_area_to_place_in 1234
>   temp_min_distance_group_placement 20
> }
>
> create_object GOLD {
>   number_of_objects 5
>   number_of_groups 5
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 40
>   temp_min_distance_group_placement 40
>   actor_area 1234
>   actor_area_radius 6
> }
> ```

**Vitruvius:** The spearmen are asked to stand in the area 1234, but no area 1234 exists yet: the block that makes it comes later. The game places objects in the order of the file.

Put the gold mine first and the guards after it.

```rms
create_object GOLD {
  number_of_objects 5
  number_of_groups 5
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 40
  temp_min_distance_group_placement 40
  actor_area 1234
  actor_area_radius 6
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

Everything else was sound, and I left it alone.

---

### 157

> **They ask:** The relics on this map are too easy to take. Put one wolf beside each. Only the part that changes.
>
> > *[Map of 5,828 characters, whole in the lesson itself.]*

**Vitruvius:** This block goes out:

```rms
create_object RELIC
{
number_of_objects 5
min_distance_to_players 25
min_distance_group_placement 5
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

create_object WOLF {
  number_of_objects 9320
  set_gaia_object_only
  actor_area_to_place_in 1234
  temp_min_distance_group_placement 20
}
```

- The relics come first, and each makes an area 1234, 4 tiles on every side.
- After them stand the guards, one wolf for each relic, bound to that area by `actor_area_to_place_in 1234`.
- Your relics had `min_distance_group_placement 5`. That holds off every later object too, so the guards could never have come near. I made it `temp_min_distance_group_placement 30`, which holds for the relics alone. I have read it, not played it.

---

### 158

> **They ask:** Relics: `temp_min_distance_group_placement 44`, `actor_area_radius 4`. What spacing do I give the guards so that no relic stays bare and none gets two from one block?

**Vitruvius:** More than 8, and at most 36.

- **More than 8:** the area reaches 4 tiles on each side, so it is 8 tiles across. Guards farther apart than that cannot both stand in it. (Measured from corner to corner it is a little more, so do not go close to 8.)
- **At most 36:** two relics are 44 tiles apart or more, and each guard may stand up to 4 tiles to the wrong side. 44 less 4 less 4 is 36. Above that, a guard at one relic can keep the next relic from getting one.

I would take 23. This is reckoning on the rules of the guide, not a measurement in the game.

---

### 159

> **They ask:** I want deer to stand right beside each player's mill. How?

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object MILL {
  set_place_for_every_player
  min_distance_to_players 17
  max_distance_to_players 20
  actor_area 140
  actor_area_radius 6
}

create_object DEER {
  number_of_objects 7
  set_place_for_every_player
  set_gaia_object_only
  actor_area_to_place_in 140
}
```

- Each player gets a mill 17 to 20 tiles from home, with the area 140 around it.
- His 7 deer may stand only in that area, 6 tiles on every side of the mill.
- Both blocks have `set_place_for_every_player`, and that is needed: only objects of a player may be put into the area of a player.

Untested in the game.

---

### 160

> **They ask:** Let one watch tower guard the relics of this map. Only the part that changes.
>
> > *[Map of 15,528 characters, whole in the lesson itself.]*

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

create_object WATCH_TOWER {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 1234
  temp_min_distance_group_placement 20
}
```

- The relics come first, and each makes an area 1234, 4 tiles on every side.
- After them stand the guards, one watch tower for each relic, bound to that area by `actor_area_to_place_in 1234`.
- I set the relics 30 tiles apart, where they had 20, so that the camps do not run into each other.
- `set_gaia_unconvertible` keeps them enemies of everyone. Without it they would join the first player who finds them. I have read it, not played it.

---

### 161

> **They ask:** My guarded treasures do not come out right. What is wrong?
>
> ```rms
> create_object STONE {
>   number_of_objects 5
>   number_of_groups 4
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 35
>   temp_min_distance_group_placement 40
>   actor_area 1234
>   actor_area_radius 6
> }
>
> create_object SPEARMAN {
>   number_of_objects 9320
>   set_gaia_object_only
>   actor_area_to_place_in 1234
>   temp_min_distance_group_placement 22
> }
>
> create_object ARCHER {
>   number_of_objects 9320
>   set_gaia_object_only
>   actor_area_to_place_in 1234
>   temp_min_distance_group_placement 22
> }
> ```

**Vitruvius:** These guards guard nothing: soldiers of Gaia join the first player who finds them, and he gets the men and the treasure.

Add `set_gaia_unconvertible` after `set_gaia_object_only`.

```rms
create_object STONE {
  number_of_objects 5
  number_of_groups 4
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 35
  temp_min_distance_group_placement 40
  actor_area 1234
  actor_area_radius 6
}

create_object SPEARMAN {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 1234
  temp_min_distance_group_placement 22
}

create_object ARCHER {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 1234
  temp_min_distance_group_placement 22
}
```

Everything else was sound, and I left it alone.

---

### 162

> **They ask:** I want a complete map with dry land: relics guarded by light cavalry and a mill with deer for each player.

**Vitruvius:** Finished, from the first section to the last line.

- **The guards:** two light cavalry for each relic, bound to it by the area 1201.
- **The camps:** Each player gets a mill 15 to 18 tiles from home, with the area 305 around it.

> *[Map of 4,866 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: GigaRandom(Standard) and SY_Atoll_v2. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 163

> **They ask:** A whole script, please: green land: relics guarded by wolves and some hills.

**Vitruvius:** Finished, from the first section to the last line.

- **The guards:** three wolves for each relic, bound to it by the area 4400.

> *[Map of 4,543 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: 2015 Map Pack, CM_Atoll and SYNC_Golden_Hill. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 164

> **They ask:** A whole script, please: green land: relics guarded by skirmishers and spearmen and some hills.

**Vitruvius:** Every section is there.

- **The guards:** two skirmishers and one spearman for each relic, bound to it by the area 2100.

> *[Map of 4,827 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: CM_Atoll and GigaRandom(Standard). The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 165

> **They ask:** A whole script, please: green islands: an island for each player and small ones between them for treasure, a prize of gold and relics on each small island, watched by wolves and fish in the sea.

**Vitruvius:** Dictum, factum. The whole map:

- **The lands:** The players have no `zone` written, so each has his own. The three small lands each have a different `zone`: without it they would all share one and could grow together.
- **The prize:** On each small island: 5 gold, one relic and two wolves. All the small islands have the same `land_id`, so each of them gets all of this.

> *[Map of 4,739 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: GigaRandom(Standard), SYNC_Arena and SYNC_JDGrossrox. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

[Next page](joined_v1_04.md)
