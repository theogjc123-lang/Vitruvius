# Pieces that work together: guards, islands, prizes, whole maps, page 3 of 9

### 114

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

### 115

> **They ask:** My guarded treasures do not come out right. What is wrong?
>
> ```rms
> create_object RELIC {
>   number_of_objects 5
>   set_gaia_object_only
>   min_distance_to_players 35
>   temp_min_distance_group_placement 35
>   actor_area 6060
>   actor_area_radius 5
> }
>
> create_object LIGHT_CAVALRY {
>   number_of_objects 9320
>   set_gaia_unconvertible
>   set_gaia_object_only
>   actor_area_to_place_in 6060
>   temp_min_distance_group_placement 22
> }
>
> create_object LIGHT_CAVALRY {
>   number_of_objects 9320
>   set_gaia_unconvertible
>   set_gaia_object_only
>   actor_area_to_place_in 6060
>   temp_min_distance_group_placement 22
> }
> ```

**Vitruvius:** `set_gaia_unconvertible` stands before `set_gaia_object_only`, and the guide says plainly that it must come after it. Placed so, you cannot count on it.

Change the two lines round.

```rms
create_object RELIC {
  number_of_objects 5
  set_gaia_object_only
  min_distance_to_players 35
  temp_min_distance_group_placement 35
  actor_area 6060
  actor_area_radius 5
}

create_object LIGHT_CAVALRY {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 6060
  temp_min_distance_group_placement 22
}

create_object LIGHT_CAVALRY {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 6060
  temp_min_distance_group_placement 22
}
```

Everything else was sound, and I left it alone.

---

### 116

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

### 117

> **They ask:** A whole script, please: green land: relics guarded by wolves.

**Vitruvius:** Dictum, factum. The whole map:

- **The guards:** three wolves for each relic, bound to it by the area 3050.

> *[Map of 4,654 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: BOP_Drought, SYNC_Decentring, SYNC_Oasis and SYNC_Shallow_Web. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 118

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

### 119

> **They ask:** Can I place a player's villagers into the actor area of a neutral relic?

**Vitruvius:** Better not. A relic without a player or a land id makes a common area, and only common objects belong there. For things of a player, let an object of that player make the area, with `set_place_for_every_player` on both blocks. An area made by an object placed with `place_on_specific_land_id` accepts both kinds.

---

### 120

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

### 121

> **They ask:** A whole script, please: green land: relics guarded by watch towers and a mill with deer for each player.

**Vitruvius:** Finished, from the first section to the last line.

- **The guards:** one watch tower for each relic, bound to it by the area 2100.
- **The camps:** Each player gets a mill 17 to 22 tiles from home, with the area 61 around it.

> *[Map of 4,589 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: EGC_Black_Forest, SYNC_JDGrossrox, SYNC_Yucatan and WiC_Merry_Go_Round. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 122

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

### 123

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

### 124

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

### 125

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

### 126

> **They ask:** I want a complete map with desert islands: an island for each player and small ones between them for treasure, a prize of gold on each small island, watched by wolves and fish in the sea.

**Vitruvius:** Dictum, factum. The whole map:

- **The lands:** The players have no `zone` written, so each has his own. The three small lands each have a different `zone`: without it they would all share one and could grow together.
- **The prize:** On each small island: 7 gold and three wolves. All the small islands have the same `land_id`, so each of them gets all of this.

> *[Map of 4,170 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: WSVG_Hamburger, WiC_Team Migration_v2 and ZN@WaterWars. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 127

> **They ask:** I want a complete map with green land: relics guarded by long swordsmen and archers, a lumber camp with villagers at the nearest wood for each player and some hills.

**Vitruvius:** Finished, from the first section to the last line.

- **The guards:** two long swordsmen and one archer for each relic, bound to it by the area 6060.
- **The camps:** `place_on_forest_zone` and `find_closest` together put the lumber camp at the nearest wood.

> *[Map of 4,728 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: SYNC_Baltic, SYNC_Twin_Puddles and WiC_TreasureIslands_v5. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 128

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

### 129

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

### 130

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

### 131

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

### 132

> **They ask:** A whole script, please: green islands: one ring of land shared by all the players, with an island in the middle, a prize of gold on the middle one, watched by wolves, fish in the sea and some hills.

**Vitruvius:** Every section is there.

- **The lands:** `zone 1` is the same for all players, so their lands grow together. The middle has `zone 2` and stays apart.
- **The prize:** On the island in the middle: 8 gold and two wolves.

> *[Map of 3,942 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: HAMBURGER and SYNC_Cross. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 133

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

### 134

> **They ask:** Let two wolves guard the relics of this map. Only the part that changes.
>
> > *[Map of 10,791 characters, whole in the lesson itself.]*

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

- The relics come first, and each makes an area 1234, 4 tiles on every side.
- After them stand the guards, two wolves for each relic, bound to that area by `actor_area_to_place_in 1234`.
- I set the relics 30 tiles apart, where they had 20, so that the camps do not run into each other. I have read it, not played it.

---

### 135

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

### 136

> **They ask:** Look over this block before I use it.
>
> ```rms
> create_object RELIC {
>   number_of_objects 6
>   set_gaia_object_only
>   min_distance_to_players 35
>   min_distance_group_placement 42
>   actor_area 1234
>   actor_area_radius 6
> }
>
> create_object SKIRMISHER {
>   number_of_objects 9320
>   set_gaia_object_only
>   set_gaia_unconvertible
>   actor_area_to_place_in 1234
>   temp_min_distance_group_placement 20
> }
>
> create_object SKIRMISHER {
>   number_of_objects 9320
>   set_gaia_object_only
>   set_gaia_unconvertible
>   actor_area_to_place_in 1234
>   temp_min_distance_group_placement 20
> }
>
> create_object SPEARMAN {
>   number_of_objects 9320
>   set_gaia_object_only
>   set_gaia_unconvertible
>   actor_area_to_place_in 1234
>   temp_min_distance_group_placement 20
> }
> ```

**Vitruvius:** `min_distance_group_placement 42` on the relic holds for every object that comes later too. So the guards must stay 42 tiles away, and the area reaches only 6. No place satisfies both, and no guard appears.

`temp_min_distance_group_placement` keeps the distance for this one block only.

```rms
create_object RELIC {
  number_of_objects 6
  set_gaia_object_only
  min_distance_to_players 35
  temp_min_distance_group_placement 42
  actor_area 1234
  actor_area_radius 6
}

create_object SKIRMISHER {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 1234
  temp_min_distance_group_placement 20
}

create_object SKIRMISHER {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 1234
  temp_min_distance_group_placement 20
}

create_object SPEARMAN {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 1234
  temp_min_distance_group_placement 20
}
```

Everything else was sound, and I left it alone.

---

### 137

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

### 138

> **They ask:** Build this for me, finished and ready to paste: dry land: gold mines guarded by wolves and a lumber camp with villagers at the nearest wood for each player.

**Vitruvius:** Dictum, factum. The whole map:

- **The guards:** three wolves for each mine, bound to it by the area 3050.
- **The camps:** `place_on_forest_zone` and `find_closest` together put the lumber camp at the nearest wood.

> *[Map of 4,756 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: EYE_OF_SAURON, SYNC_Oasis and SYNC_Shallow_Web. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 139

> **They ask:** Make me a whole map: green land: stone mines guarded by watch towers and spearmen and some hills.

**Vitruvius:** Here it is, complete.

- **The guards:** one watch tower and one spearman for each mine, bound to it by the area 6060.

> *[Map of 4,643 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: SAND_MAZE, SEIZE_THE_HUMP, SYNC_Ghost_Lake and SYNC_JDGrossrox. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 140

> **They ask:** Check these lands, please.
>
> ```rms
> base_terrain WATER
>
> create_player_lands {
>   terrain_type SNOW
>   land_percent 50
>   base_size 9
>   left_border 6
>   right_border 6
>   top_border 6
>   bottom_border 6
>   clumping_factor 15
>   land_id 51
>   set_zone_by_team
>   other_zone_avoidance_distance 10
> }
> ```

**Vitruvius:** `land_id` in `create_player_lands` takes the lands away from `set_place_for_every_player`. The islands appear, but no Town Center, no villagers and no mines.

Take `land_id` out of the players' lands. It belongs on neutral lands only.

```rms
base_terrain WATER

create_player_lands {
  terrain_type SNOW
  land_percent 50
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

Everything else was sound, and I left it alone.

---

### 141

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

### 142

> **They ask:** Build this for me, finished and ready to paste: snowy land: relics guarded by knights.

**Vitruvius:** Every section is there.

- **The guards:** two knights for each relic, bound to it by the area 3050.

> *[Map of 4,154 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: NC_XMAS_TREE, SYNC_Cross, SYNC_Two_Rivers and SY_Hippo's_Belly. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 143

> **They ask:** Make me a whole map: green islands: an island for each player and small ones between them for treasure, a prize of gold on each small island, watched by wolves, fish in the sea and some hills.

**Vitruvius:** Every section is there.

- **The lands:** The players have no `zone` written, so each has his own. The three small lands each have a different `zone`: without it they would all share one and could grow together.
- **The prize:** On each small island: 6 gold and two wolves. All the small islands have the same `land_id`, so each of them gets all of this.

> *[Map of 4,569 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: POPPYFIELD, SYNC_Golden_Hill and WSVG_Hamburger. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 144

> **They ask:** Look over this block before I use it.
>
> ```rms
> create_object STONE {
>   number_of_objects 7
>   number_of_groups 4
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 40
>   temp_min_distance_group_placement 40
>   actor_area 3050
>   actor_area_radius 6
> }
>
> create_object LONG_SWORDSMAN {
>   number_of_objects 9320
>   set_gaia_object_only
>   set_gaia_unconvertible
>   actor_area_to_place_in 3050
>   temp_min_distance_group_placement 50
> }
>
> create_object LONG_SWORDSMAN {
>   number_of_objects 9320
>   set_gaia_object_only
>   set_gaia_unconvertible
>   actor_area_to_place_in 3050
>   temp_min_distance_group_placement 50
> }
>
> create_object ARCHER {
>   number_of_objects 9320
>   set_gaia_object_only
>   set_gaia_unconvertible
>   actor_area_to_place_in 3050
>   temp_min_distance_group_placement 50
> }
> ```

**Vitruvius:** The guards of one block keep 50 tiles apart, but the treasures may be only 40 tiles from each other. When one has its guard, its neighbour is too near to get another, and stays bare.

Lower it to 20: more than the 12 tiles across one area, and no more than 40 less 12.

```rms
create_object STONE {
  number_of_objects 7
  number_of_groups 4
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 40
  temp_min_distance_group_placement 40
  actor_area 3050
  actor_area_radius 6
}

create_object LONG_SWORDSMAN {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 3050
  temp_min_distance_group_placement 20
}

create_object LONG_SWORDSMAN {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 3050
  temp_min_distance_group_placement 20
}

create_object ARCHER {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 3050
  temp_min_distance_group_placement 20
}
```

Everything else was sound, and I left it alone.

---

### 145

> **They ask:** Build this for me, finished and ready to paste: dry land: gold mines guarded by skirmishers and spearmen.

**Vitruvius:** Dictum, factum. The whole map:

- **The guards:** two skirmishers and one spearman for each mine, bound to it by the area 6060.

> *[Map of 4,670 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: EMIGRATION, SYNC_Arabia, SYNC_Oasis and WSVG_Sand_Maze. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 146

> **They ask:** Relics: `temp_min_distance_group_placement 46`, `actor_area_radius 8`. What spacing do I give the guards so that no relic stays bare and none gets two from one block?

**Vitruvius:** More than 16, and at most 30.

- **More than 16:** the area reaches 8 tiles on each side, so it is 16 tiles across. Guards farther apart than that cannot both stand in it. (Measured from corner to corner it is a little more, so do not go close to 16.)
- **At most 30:** two relics are 46 tiles apart or more, and each guard may stand up to 8 tiles to the wrong side. 46 less 8 less 8 is 30. Above that, a guard at one relic can keep the next relic from getting one.

I would take 24. This is reckoning on the rules of the guide, not a measurement in the game.

---

### 147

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

### 148

> **They ask:** Make me a whole map: dry land: gold mines guarded by knights and a mill with deer for each player.

**Vitruvius:** Dictum, factum. The whole map:

- **The guards:** two knights for each mine, bound to it by the area 1201.
- **The camps:** Each player gets a mill 14 to 18 tiles from home, with the area 220 around it.

> *[Map of 5,357 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: EGC_Desert, STARDOM, SYNC_Scandinavia and WiC_Ancient Lake_v4. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 149

> **They ask:** These should be islands, but something is wrong. What?
>
> ```rms
> base_terrain DIRT
>
> create_player_lands {
>   terrain_type DIRT
>   land_percent 35
>   base_size 9
>   left_border 6
>   right_border 6
>   top_border 6
>   bottom_border 6
>   circle_radius 38 0
>   clumping_factor 15
>   other_zone_avoidance_distance 12
> }
>
> create_land {
>   terrain_type GRASS2
>   land_percent 8
>   base_size 5
>   land_position 50 50
>   zone 2
>   land_id 21
>   other_zone_avoidance_distance 12
> }
> ```

**Vitruvius:** `base_terrain DIRT` fills the map with the same ground as the lands. The gaps are there, but there is no water in them.

The ground between islands must be water: `base_terrain WATER`.

```rms
base_terrain WATER

create_player_lands {
  terrain_type DIRT
  land_percent 35
  base_size 9
  left_border 6
  right_border 6
  top_border 6
  bottom_border 6
  circle_radius 38 0
  clumping_factor 15
  other_zone_avoidance_distance 12
}

create_land {
  terrain_type GRASS2
  land_percent 8
  base_size 5
  land_position 50 50
  zone 2
  land_id 21
  other_zone_avoidance_distance 12
}
```

Everything else was sound, and I left it alone.

---

### 150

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

### 151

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

### 152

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

### 153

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

### 154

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

### 155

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

### 156

> **They ask:** My relics stand 46 tiles apart, each with an actor area of radius 7. How far apart should I keep the guards, if each relic is to get one?

**Vitruvius:** More than 14, and at most 32.

- **More than 14:** the area reaches 7 tiles on each side, so it is 14 tiles across. Guards farther apart than that cannot both stand in it. (Measured from corner to corner it is a little more, so do not go close to 14.)
- **At most 32:** two relics are 46 tiles apart or more, and each guard may stand up to 7 tiles to the wrong side. 46 less 7 less 7 is 32. Above that, a guard at one relic can keep the next relic from getting one.

I would take 24. This is reckoning on the rules of the guide, not a measurement in the game.

---

### 157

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

### 158

> **They ask:** Write the land section for an island for each player and small ones between them for treasure.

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
  circle_radius 36 0
  clumping_factor 15
  other_zone_avoidance_distance 7
}

create_land {
  terrain_type GRASS2
  land_percent 1
  base_size 4
  zone 2
  land_id 13
  other_zone_avoidance_distance 7
}

create_land {
  terrain_type GRASS2
  land_percent 1
  base_size 4
  zone 3
  land_id 13
  other_zone_avoidance_distance 7
}

create_land {
  terrain_type GRASS2
  land_percent 1
  base_size 4
  zone 4
  land_id 13
  other_zone_avoidance_distance 7
}
```

- The players have no `zone` written, so each has his own. The three small lands each have a different `zone`: without it they would all share one and could grow together.
- `other_zone_avoidance_distance 7` stops the growth 7 tiles before a land of another zone. Every land must have this line, or it does not hold.
- `circle_radius 36 0` sets all players at the same distance from the middle. That, and the same size for all, is what makes it fair.
- `land_id 13` is the name by which you place objects on these islands later.

Untested in the game. On a small map with many players, lower the gap or the islands will be thin.

---

### 159

> **They ask:** I want a complete map with green land: relics guarded by jaguars, a lumber camp with villagers at the nearest wood for each player and some hills.

**Vitruvius:** Finished, from the first section to the last line.

- **The guards:** two jaguars for each relic, bound to it by the area 3050.
- **The camps:** `place_on_forest_zone` and `find_closest` together put the lumber camp at the nearest wood.

> *[Map of 4,929 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: SYNC_Baltic, SYNC_Golden_Hill and SYNC_Migration. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 160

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

### 161

> **They ask:** Let one long swordsman and one archer guard the relics of this map. Only the part that changes.
>
> > *[Map of 6,789 characters, whole in the lesson itself.]*

**Vitruvius:** This block goes out:

```rms
create_object RELIC
{
  number_of_objects 1
  number_of_groups 150
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 15
  temp_min_distance_group_placement 49
}
```

These go in, at the same place:

```rms
create_object RELIC {
  number_of_objects 1
  number_of_groups 150
  group_placement_radius 3
  set_tight_grouping
  min_distance_to_players 15
  set_gaia_object_only
  temp_min_distance_group_placement 49
  actor_area 1234
  actor_area_radius 5
}

create_object LONG_SWORDSMAN {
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
- After them stand the guards, one long swordsman and one archer for each relic, bound to that area by `actor_area_to_place_in 1234`.
- `set_gaia_unconvertible` keeps them enemies of everyone. Without it they would join the first player who finds them. I have read it, not played it.

---

### 162

> **They ask:** Let one knight guard the relics of this map. Give me the whole file.
>
> > *[Map of 4,089 characters, whole in the lesson itself.]*

**Vitruvius:** - The relics come first, and each makes an area 1234, 4 tiles on every side.
- After them stand the guards, one knight for each relic, bound to that area by `actor_area_to_place_in 1234`.
- `set_gaia_unconvertible` keeps them enemies of everyone. Without it they would join the first player who finds them.

The whole map:

> *[Map of 4,297 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it.

---

### 163

> **They ask:** My guarded treasures do not come out right. What is wrong?
>
> ```rms
> create_object RELIC {
>   number_of_objects 5
>   set_gaia_object_only
>   min_distance_to_players 35
>   temp_min_distance_group_placement 35
>   actor_area 2100
>   actor_area_radius 5
> }
>
> create_object WATCH_TOWER {
>   number_of_objects 9320
>   set_gaia_object_only
>   set_gaia_unconvertible
>   temp_min_distance_group_placement 18
> }
>
> create_object SPEARMAN {
>   number_of_objects 9320
>   set_gaia_object_only
>   set_gaia_unconvertible
>   temp_min_distance_group_placement 18
> }
> ```

**Vitruvius:** Nothing ties the guards to the relic. With 9320 asked for, they fill the whole map, one every 18 tiles, towns included.

Put `actor_area_to_place_in 2100` back.

```rms
create_object RELIC {
  number_of_objects 5
  set_gaia_object_only
  min_distance_to_players 35
  temp_min_distance_group_placement 35
  actor_area 2100
  actor_area_radius 5
}

create_object WATCH_TOWER {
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

### 164

> **They ask:** Build this for me, finished and ready to paste: snowy islands: an island for each player and small ones between them for treasure, a prize of gold on each small island, watched by wolves, fish in the sea and some hills.

**Vitruvius:** Finished, from the first section to the last line.

- **The lands:** The players have no `zone` written, so each has his own. The four small lands each have a different `zone`: without it they would all share one and could grow together.
- **The prize:** On each small island: 8 gold and three wolves. All the small islands have the same `land_id`, so each of them gets all of this.

> *[Map of 4,217 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: ES@Graveyards_v2 and NC_XMAS_TREE. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 165

> **They ask:** A whole script, please: snowy islands: an island for each player, fish in the sea and some hills.

**Vitruvius:** Finished, from the first section to the last line.

- **The lands:** No `zone` is written. That is the secret: each player then has a zone of his own, and lands of different zones keep apart.

> *[Map of 3,516 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: EMIGRATION, POPPYFIELD and WiC_Ancient Lake_v4. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

[Next page](joined_v1_04.md)
