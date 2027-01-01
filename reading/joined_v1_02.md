# Pieces that work together: guards, islands, prizes, whole maps, page 2 of 8

### 56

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

### 57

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

### 58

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

### 59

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

### 60

> **They ask:** The relics on this map are too easy to take. Put one knight beside each. Give me the whole file.
>
> > *[Map of 4,733 characters, whole in the lesson itself.]*

**Vitruvius:** - The relics come first, and each makes an area 1234, 5 tiles on every side.
- After them stand the guards, one knight for each relic, bound to that area by `actor_area_to_place_in 1234`.
- `set_gaia_unconvertible` keeps them enemies of everyone. Without it they would join the first player who finds them.

The whole map:

> *[Map of 4,951 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it.

---

### 61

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

### 62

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

### 63

> **They ask:** Make me a whole map: desert islands: an island for each player, fish in the sea and some hills.

**Vitruvius:** Here it is, complete.

- **The lands:** No `zone` is written. That is the secret: each player then has a zone of his own, and lands of different zones keep apart.

> *[Map of 4,073 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: CM_Atoll, SYNC_Islands and SYNC_Twin_Puddles. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 64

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

### 65

> **They ask:** Build this for me, finished and ready to paste: desert land: relics guarded by skirmishers and spearmen.

**Vitruvius:** Here it is, complete.

- **The guards:** two skirmishers and one spearman for each relic, bound to it by the area 6060.

> *[Map of 3,962 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: GigaRandom(Standard) and SYNC_Golden_Hill. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 66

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

### 67

> **They ask:** Let one long swordsman and one archer guard the relics of this map. Only the part that changes.
>
> > *[Map of 11,384 characters, whole in the lesson itself.]*

**Vitruvius:** This block goes out:

```rms
create_object RELIC
{
  number_of_objects        5
  min_distance_to_players      25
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

- The relics come first, and each makes an area 1234, 4 tiles on every side.
- After them stand the guards, one long swordsman and one archer for each relic, bound to that area by `actor_area_to_place_in 1234`.
- I set the relics 30 tiles apart, where they had 20, so that the camps do not run into each other.
- `set_gaia_unconvertible` keeps them enemies of everyone. Without it they would join the first player who finds them. I have read it, not played it.

---

### 68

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

### 69

> **They ask:** A whole script, please: green land: gold mines guarded by skirmishers and spearmen.

**Vitruvius:** Dictum, factum. The whole map:

- **The guards:** two skirmishers and one spearman for each mine, bound to it by the area 7300.

> *[Map of 4,435 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: MRC_Ring Nomad v2.1, SYNC_Fortress, SYNC_Golden_Crater and SYNC_Islands. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 70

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

### 71

> **They ask:** Let one spearman and one archer guard the relics of this map. Only the part that changes.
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

### 72

> **They ask:** Do wolves need `set_gaia_unconvertible` to guard a relic?

**Vitruvius:** No. Wolves attack by nature and nobody can win them over by finding them. `set_gaia_object_only` is enough. Soldiers and towers of Gaia are the ones that need it.

---

### 73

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

### 74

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

### 75

> **They ask:** Let two light cavalry guard the relics of this map. Only the part that changes.
>
> > *[Map of 5,216 characters, whole in the lesson itself.]*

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
  actor_area_radius 5
}

create_object LIGHT_CAVALRY {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 1234
  temp_min_distance_group_placement 20
}

create_object LIGHT_CAVALRY {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 1234
  temp_min_distance_group_placement 20
}
```

- The relics come first, and each makes an area 1234, 5 tiles on every side.
- After them stand the guards, two light cavalry for each relic, bound to that area by `actor_area_to_place_in 1234`.
- I set the relics 30 tiles apart, where they had 20, so that the camps do not run into each other.
- `set_gaia_unconvertible` keeps them enemies of everyone. Without it they would join the first player who finds them. I have read it, not played it.

---

### 76

> **They ask:** How do I let allies share an island?

**Vitruvius:** Put `set_zone_by_team` into `create_player_lands`. Allies then have the same zone, and their lands may grow together. Enemies have another zone, and `other_zone_avoidance_distance` keeps them apart. Write no `zone` beside it: the two exclude each other.

---

### 77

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

### 78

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

### 79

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

### 80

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

### 81

> **They ask:** I want a complete map with green islands: one ring of land shared by all the players, with an island in the middle, a prize of gold and relics on the middle one, watched by wolves and fish in the sea.

**Vitruvius:** Here it is, complete.

- **The lands:** `zone 1` is the same for all players, so their lands grow together. The middle has `zone 2` and stays apart.
- **The prize:** On the island in the middle: 6 gold, two relics and three wolves.

> *[Map of 4,923 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: SYNC_Arena, WiC_Map_Pack_v4 and ZN@PerfectForest. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 82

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

### 83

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

### 84

> **They ask:** Relics: `temp_min_distance_group_placement 32`, `actor_area_radius 5`. What spacing do I give the guards so that no relic stays bare and none gets two from one block?

**Vitruvius:** More than 10, and at most 22.

- **More than 10:** the area reaches 5 tiles on each side, so it is 10 tiles across. Guards farther apart than that cannot both stand in it. (Measured from corner to corner it is a little more, so do not go close to 10.)
- **At most 22:** two relics are 32 tiles apart or more, and each guard may stand up to 5 tiles to the wrong side. 32 less 5 less 5 is 22. Above that, a guard at one relic can keep the next relic from getting one.

I would take 17. This is reckoning on the rules of the guide, not a measurement in the game.

---

### 85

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

### 86

> **They ask:** The relics on this map are too easy to take. Put one watch tower beside each. Only the part that changes.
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
  actor_area_radius 5
}

create_object WATCH_TOWER {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 1234
  temp_min_distance_group_placement 25
}
```

- The relics come first, and each makes an area 1234, 5 tiles on every side.
- After them stand the guards, one watch tower for each relic, bound to that area by `actor_area_to_place_in 1234`.
- `set_gaia_unconvertible` keeps them enemies of everyone. Without it they would join the first player who finds them. I have read it, not played it.

---

### 87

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

### 88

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

### 89

> **They ask:** I want a complete map with desert islands: one ring of land shared by all the players, with an island in the middle, a prize of gold and relics on the middle one, fish in the sea and some hills.

**Vitruvius:** Every section is there.

- **The lands:** `zone 1` is the same for all players, so their lands grow together. The middle has `zone 2` and stays apart.
- **The prize:** On the island in the middle: 6 gold and two relics.

> *[Map of 4,211 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: CM_Atoll, SYNC_Twin_Puddles and SYNC_Two_Rivers. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 90

> **They ask:** Let one knight guard the relics of this map. Only the part that changes.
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
- `set_gaia_unconvertible` keeps them enemies of everyone. Without it they would join the first player who finds them. I have read it, not played it.

---

### 91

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

### 92

> **They ask:** Let one long swordsman and one archer guard the relics of this map. Only the part that changes.
>
> > *[Map of 4,396 characters, whole in the lesson itself.]*

**Vitruvius:** This block goes out:

```rms
create_object RELIC
{
number_of_objects 5
min_distance_to_players 20
min_distance_group_placement 5
temp_min_distance_group_placement 30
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

- The relics come first, and each makes an area 1234, 5 tiles on every side.
- After them stand the guards, one long swordsman and one archer for each relic, bound to that area by `actor_area_to_place_in 1234`.
- `set_gaia_unconvertible` keeps them enemies of everyone. Without it they would join the first player who finds them. I have read it, not played it.

---

### 93

> **They ask:** I want a complete map with desert islands: an island for each player and a neutral one in the middle, a prize of gold and relics on the middle one and fish in the sea.

**Vitruvius:** Finished, from the first section to the last line.

- **The lands:** The players have no `zone` of theirs written, so each has his own. The middle land has `zone 2`, which no player has.
- **The prize:** On the island in the middle: 8 gold and two relics.

> *[Map of 4,543 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: EGC_Black_Forest, GigaRandom(Standard) and ZN@PerfectForest. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 94

> **They ask:** I left `actor_area_radius` out. How big is the area?

**Vitruvius:** Radius 1, so 3 by 3 tiles. That is enough for a wolf beside a relic, and very little for a tower with soldiers. Write the radius yourself when more than one guard must fit.

---

### 95

> **They ask:** I want a complete map with green islands: an island for each player, fish in the sea, relics guarded by spearmen and archers and some hills.

**Vitruvius:** Dictum, factum. The whole map:

- **The lands:** No `zone` is written. That is the secret: each player then has a zone of his own, and lands of different zones keep apart.
- **The guards:** one spearman and one archer for each relic, bound to it by the area 5150.

> *[Map of 4,649 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: GigaRandom(Standard), SYNC_Ghost_Lake and WiC_Caribbean_v4. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 96

> **They ask:** I have four islands with the same `land_id 21`. Where does one block of 6 gold go?

**Vitruvius:** To all four. When several lands share an id, the block is carried out for each of them, so you get 6 gold on every island, 24 in all. If you want it on one only, give that island its own number, or add `generate_for_first_land_only`.

---

### 97

> **They ask:** Make me a whole map: green land: relics guarded by crossbowmen and spearmen and a lumber camp with villagers at the nearest wood for each player.

**Vitruvius:** Dictum, factum. The whole map:

- **The guards:** two crossbowmen and one spearman for each relic, bound to it by the area 6060.
- **The camps:** `place_on_forest_zone` and `find_closest` together put the lumber camp at the nearest wood.

> *[Map of 4,596 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: SYNC_Arena, SYNC_Ghost_Lake and Water Map Pack. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 98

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

### 99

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

### 100

> **They ask:** What makes an island map fair?

**Vitruvius:** Four things you can write:

1. **Equal distance from the middle:** `circle_radius 36 0`. The 0 means no variance.
2. **Equal size:** one `create_player_lands` with one `land_percent` and one `base_size` for all.
3. **Equal mines at home:** everything with `set_place_for_every_player`, and narrow distances.
4. **The prize in the middle or on many equal islands**, not on one island at the side.

The growth of the coasts stays a matter of luck, so make a few maps and compare them.

---

### 101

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

### 102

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

### 103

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

### 104

> **They ask:** Make me a whole map: green land: relics guarded by jaguars, a mill with deer for each player and some hills.

**Vitruvius:** Every section is there.

- **The guards:** two jaguars for each relic, bound to it by the area 2100.
- **The camps:** Each player gets a mill 15 to 19 tiles from home, with the area 220 around it.

> *[Map of 4,940 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: 2015 Map Pack, CM_Atoll, ES@Metropolis_v2 and SYNC_Ghost_Lake. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 105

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

### 106

> **They ask:** Build this for me, finished and ready to paste: desert islands: an island for each player, fish in the sea, stone mines guarded by skirmishers and spearmen and some hills.

**Vitruvius:** Finished, from the first section to the last line.

- **The lands:** No `zone` is written. That is the secret: each player then has a zone of his own, and lands of different zones keep apart.
- **The guards:** two skirmishers and one spearman for each mine, bound to it by the area 5150.

> *[Map of 4,149 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: CM_Atoll and ES@Graveyards_v2. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

[Next page](joined_v1_03.md)
