# Pieces that work together: guards, islands, prizes, whole maps, page 5 of 8

### 219

> **They ask:** Make me a whole map: snowy land: relics guarded by knights and crossbowmen, a mill with deer for each player and some hills.

**Vitruvius:** Here it is, complete.

- **The guards:** one knight and one crossbowman for each relic, bound to it by the area 6060.
- **The camps:** Each player gets a mill 14 to 19 tiles from home, with the area 305 around it.

> *[Map of 5,111 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: SYNC_Golden_Hill, SYNC_Shallow_Web, SYNC_Twin_Puddles and WiC_Ancient Lake_v4. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 220

> **They ask:** Build this for me, finished and ready to paste: dry land: relics guarded by watch towers.

**Vitruvius:** Dictum, factum. The whole map:

- **The guards:** one watch tower for each relic, bound to it by the area 3050.

> *[Map of 4,272 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: EGC_Desert, ES@Graveyards_v2, Forest River and GigaRandom(Standard). The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 221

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

### 222

> **They ask:** Let one spearman and one archer guard the relics of this map. Only the part that changes.
>
> > *[Map of 4,089 characters, whole in the lesson itself.]*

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
- `set_gaia_unconvertible` keeps them enemies of everyone. Without it they would join the first player who finds them. I have read it, not played it.

---

### 223

> **They ask:** Make me a whole map: green islands: an island for each player and a neutral one in the middle, a prize of gold and relics on the middle one and fish in the sea.

**Vitruvius:** Finished, from the first section to the last line.

- **The lands:** The players have no `zone` of theirs written, so each has his own. The middle land has `zone 2`, which no player has.
- **The prize:** On the island in the middle: 8 gold and one relic.

> *[Map of 3,903 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: GigaRandom(Standard), SY_Map_Pack_v5 and WiC_Map_Pack_v4. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 224

> **They ask:** Make me a whole map: green land: stone mines guarded by knights and crossbowmen, a mill with deer for each player and some hills.

**Vitruvius:** Here it is, complete.

- **The guards:** one knight and one crossbowman for each mine, bound to it by the area 2100.
- **The camps:** Each player gets a mill 16 to 21 tiles from home, with the area 8 around it.

> *[Map of 5,131 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: GigaRandom(Standard), SLU_Map_Pack_v2, SYNC_Hideout and SYNC_JDGrossrox. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 225

> **They ask:** Build this for me, finished and ready to paste: green land: relics guarded by long swordsmen and archers and a lumber camp with villagers at the nearest wood for each player.

**Vitruvius:** Finished, from the first section to the last line.

- **The guards:** two long swordsmen and one archer for each relic, bound to it by the area 4400.
- **The camps:** `place_on_forest_zone` and `find_closest` together put the lumber camp at the nearest wood.

> *[Map of 4,970 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: CM_Atoll, Forest River, GigaRandom(Standard) and Water Map Pack. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 226

> **They ask:** Build this for me, finished and ready to paste: dry islands: one island for each team, fish in the sea, stone mines guarded by knights and some hills.

**Vitruvius:** Finished, from the first section to the last line.

- **The lands:** `set_zone_by_team` gives allies the same zone, so their lands may touch. Enemies have another zone and stay apart.
- **The guards:** two knights for each mine, bound to it by the area 6060.

> *[Map of 4,159 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: SYNC_Twin_Puddles and WiC_Caribbean_v4. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 227

> **They ask:** I want a complete map with green land: relics guarded by wolves.

**Vitruvius:** Dictum, factum. The whole map:

- **The guards:** one wolf for each relic, bound to it by the area 3050.

> *[Map of 4,328 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: CM_Atoll, GigaRandom(Standard), SYNC_JDGrossrox and Water Map Pack. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 228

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
>   circle_radius 36 0
>   clumping_factor 15
>   other_zone_avoidance_distance 7
> }
>
> create_land {
>   terrain_type DESERT
>   land_percent 1
>   base_size 4
>   zone 2
>   land_id 77
>   other_zone_avoidance_distance 7
> }
>
> create_land {
>   terrain_type DESERT
>   land_percent 1
>   base_size 4
>   zone 3
>   land_id 77
>   other_zone_avoidance_distance 7
> }
>
> create_land {
>   terrain_type DESERT
>   land_percent 1
>   base_size 4
>   zone 4
>   land_id 77
>   other_zone_avoidance_distance 7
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
  circle_radius 36 0
  clumping_factor 15
  other_zone_avoidance_distance 7
}

create_land {
  terrain_type DESERT
  land_percent 1
  base_size 4
  zone 2
  land_id 77
  other_zone_avoidance_distance 7
}

create_land {
  terrain_type DESERT
  land_percent 1
  base_size 4
  zone 3
  land_id 77
  other_zone_avoidance_distance 7
}

create_land {
  terrain_type DESERT
  land_percent 1
  base_size 4
  zone 4
  land_id 77
  other_zone_avoidance_distance 7
}
```

Everything else was sound, and I left it alone.

---

### 229

> **They ask:** I want a complete map with desert land: relics guarded by wolves and some hills.

**Vitruvius:** Dictum, factum. The whole map:

- **The guards:** two wolves for each relic, bound to it by the area 4400.

> *[Map of 4,768 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: GigaRandom(Standard), SLU_Map_Pack_v2 and Water Map Pack. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 230

> **They ask:** The relics on this map are too easy to take. Put one long swordsman and one archer beside each. Only the part that changes.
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
- I set the relics 30 tiles apart, where they had 20, so that the camps do not run into each other.
- `set_gaia_unconvertible` keeps them enemies of everyone. Without it they would join the first player who finds them. I have read it, not played it.

---

### 231

> **They ask:** A whole script, please: green islands: an island for each player and small ones between them for treasure, a prize of gold and relics on each small island, fish in the sea and some hills.

**Vitruvius:** Here it is, complete.

- **The lands:** The players have no `zone` written, so each has his own. The five small lands each have a different `zone`: without it they would all share one and could grow together.
- **The prize:** On each small island: 8 gold and one relic. All the small islands have the same `land_id`, so each of them gets all of this.

> *[Map of 5,117 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: 2015 Map Pack, ES@Metropolis_v2 and GigaRandom(Standard). The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 232

> **They ask:** Make me a whole map: desert land: stone mines guarded by long swordsmen and archers.

**Vitruvius:** Finished, from the first section to the last line.

- **The guards:** two long swordsmen and one archer for each mine, bound to it by the area 6060.

> *[Map of 5,292 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: BOP_Clearing, GigaRandom(Standard), ZN@KingOfTheHole and ZN@PerfectForest. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 233

> **They ask:** I expected guards at every treasure, and it does not work. Find the fault.
>
> ```rms
> create_object RELIC {
>   number_of_objects 6
>   set_gaia_object_only
>   min_distance_to_players 35
>   min_distance_group_placement 35
>   actor_area 3050
>   actor_area_radius 4
> }
>
> create_object KNIGHT {
>   number_of_objects 9320
>   set_gaia_object_only
>   set_gaia_unconvertible
>   actor_area_to_place_in 3050
>   temp_min_distance_group_placement 25
> }
>
> create_object KNIGHT {
>   number_of_objects 9320
>   set_gaia_object_only
>   set_gaia_unconvertible
>   actor_area_to_place_in 3050
>   temp_min_distance_group_placement 25
> }
> ```

**Vitruvius:** `min_distance_group_placement 35` on the relic holds for every object that comes later too. So the guards must stay 35 tiles away, and the area reaches only 4. No place satisfies both, and no guard appears.

`temp_min_distance_group_placement` keeps the distance for this one block only.

```rms
create_object RELIC {
  number_of_objects 6
  set_gaia_object_only
  min_distance_to_players 35
  temp_min_distance_group_placement 35
  actor_area 3050
  actor_area_radius 4
}

create_object KNIGHT {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 3050
  temp_min_distance_group_placement 25
}

create_object KNIGHT {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 3050
  temp_min_distance_group_placement 25
}
```

Everything else was sound, and I left it alone.

---

### 234

> **They ask:** The relics on this map are too easy to take. Put one knight beside each. Give me the whole file.
>
> > *[Map of 5,565 characters, whole in the lesson itself.]*

**Vitruvius:** - The relics come first, and each makes an area 1234, 4 tiles on every side.
- After them stand the guards, one knight for each relic, bound to that area by `actor_area_to_place_in 1234`.
- Your relics had `min_distance_group_placement 5`. That holds off every later object too, so the guards could never have come near. I made it `temp_min_distance_group_placement 30`, which holds for the relics alone.
- `set_gaia_unconvertible` keeps them enemies of everyone. Without it they would join the first player who finds them.

The whole map:

> *[Map of 5,771 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it.

---

### 235

> **They ask:** I expected guards at every treasure, and it does not work. Find the fault.
>
> ```rms
> create_object RELIC {
>   number_of_objects 6
>   set_gaia_object_only
>   min_distance_to_players 30
>   temp_min_distance_group_placement 42
>   actor_area 2100
>   actor_area_radius 5
> }
>
> create_object WATCH_TOWER {
>   number_of_objects 9320
>   set_gaia_object_only
>   actor_area_to_place_in 2100
>   temp_min_distance_group_placement 22
> }
>
> create_object SPEARMAN {
>   number_of_objects 9320
>   set_gaia_object_only
>   actor_area_to_place_in 2100
>   temp_min_distance_group_placement 22
> }
> ```

**Vitruvius:** These guards guard nothing: soldiers of Gaia join the first player who finds them, and he gets the men and the treasure.

Add `set_gaia_unconvertible` after `set_gaia_object_only`.

```rms
create_object RELIC {
  number_of_objects 6
  set_gaia_object_only
  min_distance_to_players 30
  temp_min_distance_group_placement 42
  actor_area 2100
  actor_area_radius 5
}

create_object WATCH_TOWER {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 2100
  temp_min_distance_group_placement 22
}

create_object SPEARMAN {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 2100
  temp_min_distance_group_placement 22
}
```

Everything else was sound, and I left it alone.

---

### 236

> **They ask:** Give me the lands for this: an island for each player and small ones between them for treasure.

**Vitruvius:** Under `<LAND_GENERATION>`:

```rms
base_terrain WATER

create_player_lands {
  terrain_type SNOW
  land_percent 45
  base_size 10
  left_border 5
  right_border 5
  top_border 5
  bottom_border 5
  circle_radius 38 0
  clumping_factor 15
  other_zone_avoidance_distance 7
}

create_land {
  terrain_type GRASS
  land_percent 1
  base_size 4
  zone 2
  land_id 21
  other_zone_avoidance_distance 7
}

create_land {
  terrain_type GRASS
  land_percent 1
  base_size 4
  zone 3
  land_id 21
  other_zone_avoidance_distance 7
}

create_land {
  terrain_type GRASS
  land_percent 1
  base_size 4
  zone 4
  land_id 21
  other_zone_avoidance_distance 7
}
```

- The players have no `zone` written, so each has his own. The three small lands each have a different `zone`: without it they would all share one and could grow together.
- `other_zone_avoidance_distance 7` stops the growth 7 tiles before a land of another zone. Every land must have this line, or it does not hold.
- `circle_radius 38 0` sets all players at the same distance from the middle. That, and the same size for all, is what makes it fair.
- `land_id 21` is the name by which you place objects on these islands later.

Untested in the game. On a small map with many players, lower the gap or the islands will be thin.

---

### 237

> **They ask:** I expected guards at every treasure, and it does not work. Find the fault.
>
> ```rms
> create_object WOLF {
>   number_of_objects 9320
>   set_gaia_object_only
>   actor_area_to_place_in 6060
>   temp_min_distance_group_placement 22
> }
>
> create_object RELIC {
>   number_of_objects 7
>   set_gaia_object_only
>   min_distance_to_players 35
>   temp_min_distance_group_placement 38
>   actor_area 6060
>   actor_area_radius 5
> }
> ```

**Vitruvius:** The wolves are asked to stand in the area 6060, but no area 6060 exists yet: the block that makes it comes later. The game places objects in the order of the file.

Put the relic first and the guards after it.

```rms
create_object RELIC {
  number_of_objects 7
  set_gaia_object_only
  min_distance_to_players 35
  temp_min_distance_group_placement 38
  actor_area 6060
  actor_area_radius 5
}

create_object WOLF {
  number_of_objects 9320
  set_gaia_object_only
  actor_area_to_place_in 6060
  temp_min_distance_group_placement 22
}
```

Everything else was sound, and I left it alone.

---

### 238

> **They ask:** Each player should start with a lumber camp at the nearest wood, and villagers there. And tell me why it works.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object LUMBER_CAMP {
  set_place_for_every_player
  max_distance_to_players 50
  place_on_forest_zone
  find_closest
  actor_area 140
  actor_area_radius 7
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

### 239

> **They ask:** My guarded treasures do not come out right. What is wrong?
>
> ```rms
> create_object STONE {
>   number_of_objects 5
>   number_of_groups 5
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 35
>   temp_min_distance_group_placement 38
>   actor_area 4400
>   actor_area_radius 4
> }
>
> create_object SKIRMISHER {
>   number_of_objects 9320
>   set_gaia_object_only
>   actor_area_to_place_in 4400
>   temp_min_distance_group_placement 25
> }
>
> create_object SKIRMISHER {
>   number_of_objects 9320
>   set_gaia_object_only
>   actor_area_to_place_in 4400
>   temp_min_distance_group_placement 25
> }
>
> create_object SPEARMAN {
>   number_of_objects 9320
>   set_gaia_object_only
>   actor_area_to_place_in 4400
>   temp_min_distance_group_placement 25
> }
> ```

**Vitruvius:** These guards guard nothing: soldiers of Gaia join the first player who finds them, and he gets the men and the treasure.

Add `set_gaia_unconvertible` after `set_gaia_object_only`.

```rms
create_object STONE {
  number_of_objects 5
  number_of_groups 5
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 35
  temp_min_distance_group_placement 38
  actor_area 4400
  actor_area_radius 4
}

create_object SKIRMISHER {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 4400
  temp_min_distance_group_placement 25
}

create_object SKIRMISHER {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 4400
  temp_min_distance_group_placement 25
}

create_object SPEARMAN {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 4400
  temp_min_distance_group_placement 25
}
```

Everything else was sound, and I left it alone.

---

### 240

> **They ask:** I expected guards at every treasure, and it does not work. Find the fault.
>
> ```rms
> create_object RELIC {
>   number_of_objects 6
>   set_gaia_object_only
>   min_distance_to_players 40
>   temp_min_distance_group_placement 35
> }
>
> create_object LONG_SWORDSMAN {
>   number_of_objects 9320
>   set_gaia_object_only
>   set_gaia_unconvertible
>   actor_area_to_place_in 6060
>   temp_min_distance_group_placement 18
> }
>
> create_object LONG_SWORDSMAN {
>   number_of_objects 9320
>   set_gaia_object_only
>   set_gaia_unconvertible
>   actor_area_to_place_in 6060
>   temp_min_distance_group_placement 18
> }
>
> create_object ARCHER {
>   number_of_objects 9320
>   set_gaia_object_only
>   set_gaia_unconvertible
>   actor_area_to_place_in 6060
>   temp_min_distance_group_placement 18
> }
> ```

**Vitruvius:** The guards look for the area 6060, and nobody makes it.

Give the relic `actor_area 6060` and a radius.

```rms
create_object RELIC {
  number_of_objects 6
  set_gaia_object_only
  min_distance_to_players 40
  temp_min_distance_group_placement 35
  actor_area 6060
  actor_area_radius 4
}

create_object LONG_SWORDSMAN {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 6060
  temp_min_distance_group_placement 18
}

create_object LONG_SWORDSMAN {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 6060
  temp_min_distance_group_placement 18
}

create_object ARCHER {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 6060
  temp_min_distance_group_placement 18
}
```

Everything else was sound, and I left it alone.

---

### 241

> **They ask:** Build this for me, finished and ready to paste: green land: stone mines guarded by knights.

**Vitruvius:** Finished, from the first section to the last line.

- **The guards:** two knights for each mine, bound to it by the area 3050.

> *[Map of 4,285 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: MRC_Bog v1.2, SYNC_Two_Rivers, SYNC_Yucatan and ZN@WaterWars. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 242

> **They ask:** I want every neutral gold mine guarded by two long swordsmen and one archer. Write it.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object GOLD {
  number_of_objects 7
  number_of_groups 5
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 35
  temp_min_distance_group_placement 35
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

- **The treasure first.** 5 mines of 7 gold, 35 tiles from each other and at least 35 from the players. Each is the middle of an area with the number 3050, 6 tiles wide on every side.
- **The guards after it.** `actor_area_to_place_in 3050` lets them stand only inside such an area: two long swordsmen and one archer for each treasure. Each block gives one guard to a camp.
- **Why 9320 is not too many.** Guards of one block keep 20 tiles apart. An area is only 12 tiles from side to side, so a second one of the same block finds no room there, and when every camp has its guard, the rest are not placed.
- **`set_gaia_unconvertible`** makes them enemies of everyone. Without it they join whoever finds them first. It must stand after `set_gaia_object_only`.

The order matters: nothing may stand in the file between the treasure and its guards that could take their places. On a small map fewer camps may fit than you ask for. Untested in the game.

---

### 243

> **They ask:** Guard each neutral stone mine: one knight and one crossbowman. There should be 6 of them on the map.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object STONE {
  number_of_objects 7
  number_of_groups 6
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 30
  temp_min_distance_group_placement 35
  actor_area 1234
  actor_area_radius 6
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

- **The treasure first.** 6 mines of 7 stone, 35 tiles from each other and at least 30 from the players. Each is the middle of an area with the number 1234, 6 tiles wide on every side.
- **The guards after it.** `actor_area_to_place_in 1234` lets them stand only inside such an area: one knight and one crossbowman for each treasure. Each block gives one guard to a camp.
- **Why 9320 is not too many.** Guards of one block keep 20 tiles apart. An area is only 12 tiles from side to side, so a second one of the same block finds no room there, and when every camp has its guard, the rest are not placed.
- **`set_gaia_unconvertible`** makes them enemies of everyone. Without it they join whoever finds them first. It must stand after `set_gaia_object_only`.

The order matters: nothing may stand in the file between the treasure and its guards that could take their places. On a small map fewer camps may fit than you ask for. Untested in the game.

---

### 244

> **They ask:** Give me the lands for this: an island for each player and small ones between them for treasure. The ground should be desert.

**Vitruvius:** Under `<LAND_GENERATION>`:

```rms
base_terrain WATER

create_player_lands {
  terrain_type DESERT
  land_percent 45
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
  terrain_type GRASS2
  land_percent 1
  base_size 4
  zone 2
  land_id 77
  other_zone_avoidance_distance 7
}

create_land {
  terrain_type GRASS2
  land_percent 1
  base_size 4
  zone 3
  land_id 77
  other_zone_avoidance_distance 7
}

create_land {
  terrain_type GRASS2
  land_percent 1
  base_size 4
  zone 4
  land_id 77
  other_zone_avoidance_distance 7
}

create_land {
  terrain_type GRASS2
  land_percent 1
  base_size 4
  zone 5
  land_id 77
  other_zone_avoidance_distance 7
}
```

- The players have no `zone` written, so each has his own. The four small lands each have a different `zone`: without it they would all share one and could grow together.
- `other_zone_avoidance_distance 7` stops the growth 7 tiles before a land of another zone. Every land must have this line, or it does not hold.
- `circle_radius 36 0` sets all players at the same distance from the middle. That, and the same size for all, is what makes it fair.
- `land_id 77` is the name by which you place objects on these islands later.

Untested in the game. On a small map with many players, lower the gap or the islands will be thin.

---

### 245

> **They ask:** I expected guards at every treasure, and it does not work. Find the fault.
>
> ```rms
> create_object STONE {
>   number_of_objects 6
>   number_of_groups 7
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 30
>   temp_min_distance_group_placement 42
>   actor_area 1234
>   actor_area_radius 5
> }
>
> create_object LIGHT_CAVALRY {
>   number_of_objects 9320
>   set_gaia_unconvertible
>   set_gaia_object_only
>   actor_area_to_place_in 1234
>   temp_min_distance_group_placement 22
> }
>
> create_object LIGHT_CAVALRY {
>   number_of_objects 9320
>   set_gaia_unconvertible
>   set_gaia_object_only
>   actor_area_to_place_in 1234
>   temp_min_distance_group_placement 22
> }
> ```

**Vitruvius:** `set_gaia_unconvertible` stands before `set_gaia_object_only`, and the guide says plainly that it must come after it. Placed so, you cannot count on it.

Change the two lines round.

```rms
create_object STONE {
  number_of_objects 6
  number_of_groups 7
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 30
  temp_min_distance_group_placement 42
  actor_area 1234
  actor_area_radius 5
}

create_object LIGHT_CAVALRY {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 1234
  temp_min_distance_group_placement 22
}

create_object LIGHT_CAVALRY {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 1234
  temp_min_distance_group_placement 22
}
```

Everything else was sound, and I left it alone.

---

### 246

> **They ask:** Relics: `temp_min_distance_group_placement 60`, `actor_area_radius 6`. What spacing do I give the guards so that no relic stays bare and none gets two from one block?

**Vitruvius:** More than 12, and at most 48.

- **More than 12:** the area reaches 6 tiles on each side, so it is 12 tiles across. Guards farther apart than that cannot both stand in it. (Measured from corner to corner it is a little more, so do not go close to 12.)
- **At most 48:** two relics are 60 tiles apart or more, and each guard may stand up to 6 tiles to the wrong side. 60 less 6 less 6 is 48. Above that, a guard at one relic can keep the next relic from getting one.

I would take 31. This is reckoning on the rules of the guide, not a measurement in the game.

---

### 247

> **They ask:** I want one island for each team. How do I lay out the lands? And tell me why it works.

**Vitruvius:** Under `<LAND_GENERATION>`:

```rms
base_terrain WATER

create_player_lands {
  terrain_type DESERT
  land_percent 55
  base_size 10
  left_border 5
  right_border 5
  top_border 5
  bottom_border 5
  clumping_factor 15
  set_zone_by_team
  other_zone_avoidance_distance 10
}
```

- `set_zone_by_team` gives allies the same zone, so their lands may touch. Enemies have another zone and stay apart.
- `other_zone_avoidance_distance 10` stops the growth 10 tiles before a land of another zone.

Untested in the game. On a small map with many players, lower the gap or the islands will be thin.

---

### 248

> **They ask:** I expected guards at every treasure, and it does not work. Find the fault.
>
> ```rms
> create_object RELIC {
>   number_of_objects 5
>   set_gaia_object_only
>   min_distance_to_players 30
>   temp_min_distance_group_placement 32
>   actor_area 2100
>   actor_area_radius 6
> }
>
> create_object KNIGHT {
>   number_of_objects 9320
>   set_gaia_object_only
>   actor_area_to_place_in 2100
>   temp_min_distance_group_placement 18
> }
>
> create_object KNIGHT {
>   number_of_objects 9320
>   set_gaia_object_only
>   actor_area_to_place_in 2100
>   temp_min_distance_group_placement 18
> }
> ```

**Vitruvius:** These guards guard nothing: soldiers of Gaia join the first player who finds them, and he gets the men and the treasure.

Add `set_gaia_unconvertible` after `set_gaia_object_only`.

```rms
create_object RELIC {
  number_of_objects 5
  set_gaia_object_only
  min_distance_to_players 30
  temp_min_distance_group_placement 32
  actor_area 2100
  actor_area_radius 6
}

create_object KNIGHT {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 2100
  temp_min_distance_group_placement 18
}

create_object KNIGHT {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 2100
  temp_min_distance_group_placement 18
}
```

Everything else was sound, and I left it alone.

---

### 249

> **They ask:** Give me the lands for this: an island for each player.

**Vitruvius:** Under `<LAND_GENERATION>`:

```rms
base_terrain WATER

create_player_lands {
  terrain_type GRASS2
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
```

- No `zone` is written. That is the secret: each player then has a zone of his own, and lands of different zones keep apart.
- `other_zone_avoidance_distance 7` stops the growth 7 tiles before a land of another zone.
- `circle_radius 38 0` sets all players at the same distance from the middle. That, and the same size for all, is what makes it fair.

Untested in the game. On a small map with many players, lower the gap or the islands will be thin.

---

### 250

> **They ask:** I want a complete map with snowy islands: one island for each team, fish in the sea and relics guarded by watch towers and spearmen.

**Vitruvius:** Every section is there.

- **The lands:** `set_zone_by_team` gives allies the same zone, so their lands may touch. Enemies have another zone and stay apart.
- **The guards:** one watch tower and one spearman for each relic, bound to it by the area 1201.

> *[Map of 4,282 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: ES@Sherwood_Forest_v2, MRC_Bog v1.2 and ZN@Wheel. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 251

> **They ask:** A whole script, please: green islands: an island for each player and a neutral one in the middle, a prize of gold on the middle one, watched by wolves, fish in the sea and some hills.

**Vitruvius:** Every section is there.

- **The lands:** The players have no `zone` of theirs written, so each has his own. The middle land has `zone 2`, which no player has.
- **The prize:** On the island in the middle: 5 gold and three wolves.

> *[Map of 4,296 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: GigaRandom(Standard), WiC Contest Map Pack v1.0 and WiC_Ancient Lake_v4. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 252

> **They ask:** I want deer to stand right beside each player's mill. How? And tell me why it works.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object MILL {
  set_place_for_every_player
  min_distance_to_players 16
  max_distance_to_players 20
  actor_area 140
  actor_area_radius 7
}

create_object DEER {
  number_of_objects 5
  set_place_for_every_player
  set_gaia_object_only
  actor_area_to_place_in 140
}
```

- Each player gets a mill 16 to 20 tiles from home, with the area 140 around it.
- His 5 deer may stand only in that area, 7 tiles on every side of the mill.
- Both blocks have `set_place_for_every_player`, and that is needed: only objects of a player may be put into the area of a player.

Untested in the game.

---

### 253

> **They ask:** I want every neutral gold mine guarded by one knight and one crossbowman. Write it.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object GOLD {
  number_of_objects 5
  number_of_groups 4
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 35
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

create_object CROSSBOWMAN {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 1234
  temp_min_distance_group_placement 18
}
```

- **The treasure first.** 4 mines of 5 gold, 32 tiles from each other and at least 35 from the players. Each is the middle of an area with the number 1234, 6 tiles wide on every side.
- **The guards after it.** `actor_area_to_place_in 1234` lets them stand only inside such an area: one knight and one crossbowman for each treasure. Each block gives one guard to a camp.
- **Why 9320 is not too many.** Guards of one block keep 18 tiles apart. An area is only 12 tiles from side to side, so a second one of the same block finds no room there, and when every camp has its guard, the rest are not placed.
- **`set_gaia_unconvertible`** makes them enemies of everyone. Without it they join whoever finds them first. It must stand after `set_gaia_object_only`.

The order matters: nothing may stand in the file between the treasure and its guards that could take their places. On a small map fewer camps may fit than you ask for. Untested in the game.

---

### 254

> **They ask:** Make me a whole map: snowy land: stone mines guarded by knights and a lumber camp with villagers at the nearest wood for each player.

**Vitruvius:** Here it is, complete.

- **The guards:** two knights for each mine, bound to it by the area 1201.
- **The camps:** `place_on_forest_zone` and `find_closest` together put the lumber camp at the nearest wood.

> *[Map of 5,402 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: 2015 Map Pack, GigaRandom(Standard), SYNC_Oasis and WiC_Map_Pack_v4. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 255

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

### 256

> **They ask:** I want every neutral stone mine guarded by two crossbowmen and one spearman. Write it.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object STONE {
  number_of_objects 5
  number_of_groups 4
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 30
  temp_min_distance_group_placement 45
  actor_area 1234
  actor_area_radius 6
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

- **The treasure first.** 4 mines of 5 stone, 45 tiles from each other and at least 30 from the players. Each is the middle of an area with the number 1234, 6 tiles wide on every side.
- **The guards after it.** `actor_area_to_place_in 1234` lets them stand only inside such an area: two crossbowmen and one spearman for each treasure. Each block gives one guard to a camp.
- **Why 9320 is not too many.** Guards of one block keep 28 tiles apart. An area is only 12 tiles from side to side, so a second one of the same block finds no room there, and when every camp has its guard, the rest are not placed.
- **`set_gaia_unconvertible`** makes them enemies of everyone. Without it they join whoever finds them first. It must stand after `set_gaia_object_only`.

The order matters: nothing may stand in the file between the treasure and its guards that could take their places. On a small map fewer camps may fit than you ask for. Untested in the game.

---

### 257

> **They ask:** Let one knight guard the relics of this map. Give me the whole file.
>
> > *[Map of 5,505 characters, whole in the lesson itself.]*

**Vitruvius:** - The relics come first, and each makes an area 1234, 4 tiles on every side.
- After them stand the guards, one knight for each relic, bound to that area by `actor_area_to_place_in 1234`.
- I set the relics 30 tiles apart, where they had 20, so that the camps do not run into each other.
- `set_gaia_unconvertible` keeps them enemies of everyone. Without it they would join the first player who finds them.

The whole map:

> *[Map of 5,718 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it.

---

### 258

> **They ask:** Make 6 relics, each with three wolves around it, so that nobody takes one for free.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object RELIC {
  number_of_objects 6
  set_gaia_object_only
  min_distance_to_players 30
  temp_min_distance_group_placement 38
  actor_area 1201
  actor_area_radius 4
}

create_object WOLF {
  number_of_objects 9320
  set_gaia_object_only
  actor_area_to_place_in 1201
  temp_min_distance_group_placement 25
}

create_object WOLF {
  number_of_objects 9320
  set_gaia_object_only
  actor_area_to_place_in 1201
  temp_min_distance_group_placement 25
}

create_object WOLF {
  number_of_objects 9320
  set_gaia_object_only
  actor_area_to_place_in 1201
  temp_min_distance_group_placement 25
}
```

- **The treasure first.** 6 relics, 38 tiles from each other and at least 30 from the players. Each is the middle of an area with the number 1201, 4 tiles wide on every side.
- **The guards after it.** `actor_area_to_place_in 1201` lets them stand only inside such an area: three wolves for each treasure. Each block gives one guard to a camp.
- **Why 9320 is not too many.** Guards of one block keep 25 tiles apart. An area is only 8 tiles from side to side, so a second one of the same block finds no room there, and when every camp has its guard, the rest are not placed.

The order matters: nothing may stand in the file between the treasure and its guards that could take their places. On a small map fewer camps may fit than you ask for. Untested in the game.

---

### 259

> **They ask:** Find the fault in my land section.
>
> ```rms
> base_terrain WATER
>
> create_player_lands {
>   terrain_type SNOW
>   land_percent 50
>   base_size 12
>   left_border 7
>   right_border 7
>   top_border 7
>   bottom_border 7
>   circle_radius 38 0
>   clumping_factor 15
>   zone 1
>   other_zone_avoidance_distance 12
> }
> ```

**Vitruvius:** `zone 1` stands on the lands of the players. The same zone for all means that their lands may grow together, so you get one continent and not islands.

Take the line out. With no zone written, each player has his own.

```rms
base_terrain WATER

create_player_lands {
  terrain_type SNOW
  land_percent 50
  base_size 12
  left_border 7
  right_border 7
  top_border 7
  bottom_border 7
  circle_radius 38 0
  clumping_factor 15
  other_zone_avoidance_distance 12
}
```

Everything else was sound, and I left it alone.

---

### 260

> **They ask:** My relics stand 44 tiles apart, each with an actor area of radius 3. How far apart should I keep the guards, if each relic is to get one?

**Vitruvius:** More than 6, and at most 38.

- **More than 6:** the area reaches 3 tiles on each side, so it is 6 tiles across. Guards farther apart than that cannot both stand in it. (Measured from corner to corner it is a little more, so do not go close to 6.)
- **At most 38:** two relics are 44 tiles apart or more, and each guard may stand up to 3 tiles to the wrong side. 44 less 3 less 3 is 38. Above that, a guard at one relic can keep the next relic from getting one.

I would take 23. This is reckoning on the rules of the guide, not a measurement in the game.

---

### 261

> **They ask:** I want a complete map with snowy land: relics guarded by wolves and some hills.

**Vitruvius:** Here it is, complete.

- **The guards:** one wolf for each relic, bound to it by the area 2100.

> *[Map of 4,216 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: CM_Atoll, GigaRandom(Standard), SYNC_Twin_Puddles and WiC_Ancient Lake_v4. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 262

> **They ask:** Look over this block before I use it.
>
> ```rms
> create_object RELIC {
>   number_of_objects 6
>   set_gaia_object_only
>   min_distance_to_players 35
>   temp_min_distance_group_placement 40
>   actor_area 1201
>   actor_area_radius 5
> }
>
> create_object LIGHT_CAVALRY {
>   number_of_objects 9320
>   set_gaia_unconvertible
>   set_gaia_object_only
>   actor_area_to_place_in 1201
>   temp_min_distance_group_placement 25
> }
>
> create_object LIGHT_CAVALRY {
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
create_object RELIC {
  number_of_objects 6
  set_gaia_object_only
  min_distance_to_players 35
  temp_min_distance_group_placement 40
  actor_area 1201
  actor_area_radius 5
}

create_object LIGHT_CAVALRY {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 1201
  temp_min_distance_group_placement 25
}

create_object LIGHT_CAVALRY {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 1201
  temp_min_distance_group_placement 25
}
```

Everything else was sound, and I left it alone.

---

### 263

> **They ask:** How do I put two wolves beside each relic?

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object RELIC {
  number_of_objects 6
  set_gaia_object_only
  min_distance_to_players 30
  temp_min_distance_group_placement 35
  actor_area 4400
  actor_area_radius 6
}

create_object WOLF {
  number_of_objects 9320
  set_gaia_object_only
  actor_area_to_place_in 4400
  temp_min_distance_group_placement 20
}

create_object WOLF {
  number_of_objects 9320
  set_gaia_object_only
  actor_area_to_place_in 4400
  temp_min_distance_group_placement 20
}
```

- **The treasure first.** 6 relics, 35 tiles from each other and at least 30 from the players. Each is the middle of an area with the number 4400, 6 tiles wide on every side.
- **The guards after it.** `actor_area_to_place_in 4400` lets them stand only inside such an area: two wolves for each treasure. Each block gives one guard to a camp.
- **Why 9320 is not too many.** Guards of one block keep 20 tiles apart. An area is only 12 tiles from side to side, so a second one of the same block finds no room there, and when every camp has its guard, the rest are not placed.

The order matters: nothing may stand in the file between the treasure and its guards that could take their places. On a small map fewer camps may fit than you ask for. Untested in the game.

---

### 264

> **They ask:** Relics: `temp_min_distance_group_placement 40`, `actor_area_radius 7`. What spacing do I give the guards so that no relic stays bare and none gets two from one block?

**Vitruvius:** More than 14, and at most 26.

- **More than 14:** the area reaches 7 tiles on each side, so it is 14 tiles across. Guards farther apart than that cannot both stand in it. (Measured from corner to corner it is a little more, so do not go close to 14.)
- **At most 26:** two relics are 40 tiles apart or more, and each guard may stand up to 7 tiles to the wrong side. 40 less 7 less 7 is 26. Above that, a guard at one relic can keep the next relic from getting one.

I would take 21. This is reckoning on the rules of the guide, not a measurement in the game.

---

### 265

> **They ask:** Relics: `temp_min_distance_group_placement 46`, `actor_area_radius 6`. What spacing do I give the guards so that no relic stays bare and none gets two from one block?

**Vitruvius:** More than 12, and at most 34.

- **More than 12:** the area reaches 6 tiles on each side, so it is 12 tiles across. Guards farther apart than that cannot both stand in it. (Measured from corner to corner it is a little more, so do not go close to 12.)
- **At most 34:** two relics are 46 tiles apart or more, and each guard may stand up to 6 tiles to the wrong side. 46 less 6 less 6 is 34. Above that, a guard at one relic can keep the next relic from getting one.

I would take 24. This is reckoning on the rules of the guide, not a measurement in the game.

---

### 266

> **They ask:** Build this for me, finished and ready to paste: dry islands: an island for each player, fish in the sea and some hills.

**Vitruvius:** Every section is there.

- **The lands:** No `zone` is written. That is the secret: each player then has a zone of his own, and lands of different zones keep apart.

> *[Map of 4,694 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: EGC_Steppe, SYNC_Two_Rivers and WiC_Map_Pack_v4. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 267

> **They ask:** My relics stand 32 tiles apart, each with an actor area of radius 6. How far apart should I keep the guards, if each relic is to get one?

**Vitruvius:** More than 12, and at most 20.

- **More than 12:** the area reaches 6 tiles on each side, so it is 12 tiles across. Guards farther apart than that cannot both stand in it. (Measured from corner to corner it is a little more, so do not go close to 12.)
- **At most 20:** two relics are 32 tiles apart or more, and each guard may stand up to 6 tiles to the wrong side. 32 less 6 less 6 is 20. Above that, a guard at one relic can keep the next relic from getting one.

I would take 17. This is reckoning on the rules of the guide, not a measurement in the game.

---

### 268

> **They ask:** I want one ring of land shared by all the players, with an island in the middle. How do I lay out the lands? The gap between them: 10 tiles.

**Vitruvius:** Under `<LAND_GENERATION>`:

```rms
base_terrain WATER

create_player_lands {
  terrain_type GRASS
  land_percent 40
  base_size 12
  left_border 5
  right_border 5
  top_border 5
  bottom_border 5
  circle_radius 34 0
  clumping_factor 15
  zone 1
  other_zone_avoidance_distance 10
}

create_land {
  terrain_type DIRT
  land_percent 6
  base_size 5
  land_position 50 50
  zone 2
  land_id 13
  other_zone_avoidance_distance 10
}
```

- `zone 1` is the same for all players, so their lands grow together. The middle has `zone 2` and stays apart.
- `other_zone_avoidance_distance 10` stops the growth 10 tiles before a land of another zone. Every land must have this line, or it does not hold.
- `circle_radius 34 0` sets all players at the same distance from the middle. That, and the same size for all, is what makes it fair.
- `land_id 13` is the name by which you place objects on this island later.

Untested in the game. On a small map with many players, lower the gap or the islands will be thin.

---

### 269

> **They ask:** Make me a whole map: green land: relics guarded by long swordsmen and archers and a mill with deer for each player.

**Vitruvius:** Every section is there.

- **The guards:** two long swordsmen and one archer for each relic, bound to it by the area 1234.
- **The camps:** Each player gets a mill 14 to 18 tiles from home, with the area 8 around it.

> *[Map of 4,676 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: GigaRandom(Standard) and ZN@KingOfTheHole. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 270

> **They ask:** I expected guards at every treasure, and it does not work. Find the fault.
>
> ```rms
> create_object GOLD {
>   number_of_objects 7
>   number_of_groups 4
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 30
>   temp_min_distance_group_placement 32
>   actor_area 1234
>   actor_area_radius 4
> }
>
> create_object KNIGHT {
>   number_of_objects 9320
>   set_gaia_object_only
>   set_gaia_unconvertible
>   temp_min_distance_group_placement 22
> }
>
> create_object KNIGHT {
>   number_of_objects 9320
>   set_gaia_object_only
>   set_gaia_unconvertible
>   temp_min_distance_group_placement 22
> }
> ```

**Vitruvius:** Nothing ties the guards to the gold mine. With 9320 asked for, they fill the whole map, one every 22 tiles, towns included.

Put `actor_area_to_place_in 1234` back.

```rms
create_object GOLD {
  number_of_objects 7
  number_of_groups 4
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 30
  temp_min_distance_group_placement 32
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

create_object KNIGHT {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 1234
  temp_min_distance_group_placement 22
}
```

Everything else was sound, and I left it alone.

---

### 271

> **They ask:** How do I make a fair water map with an island for each player and a neutral one in the middle? And tell me why it works.

**Vitruvius:** Under `<LAND_GENERATION>`:

```rms
base_terrain WATER

create_player_lands {
  terrain_type DIRT
  land_percent 35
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
  terrain_type GRASS2
  land_percent 6
  base_size 5
  land_position 50 50
  zone 2
  land_id 77
  other_zone_avoidance_distance 8
}
```

- The players have no `zone` of theirs written, so each has his own. The middle land has `zone 2`, which no player has.
- `other_zone_avoidance_distance 8` stops the growth 8 tiles before a land of another zone. Every land must have this line, or it does not hold.
- `circle_radius 38 0` sets all players at the same distance from the middle. That, and the same size for all, is what makes it fair.
- `land_id 77` is the name by which you place objects on this island later.

Untested in the game. On a small map with many players, lower the gap or the islands will be thin.

---

### 272

> **They ask:** Check these lands, please.
>
> ```rms
> base_terrain WATER
>
> create_player_lands {
>   terrain_type DIRT
>   land_percent 40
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
>
> create_land {
>   terrain_type GRASS2
>   land_percent 8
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
  land_percent 40
  base_size 9
  left_border 5
  right_border 5
  top_border 5
  bottom_border 5
  circle_radius 36 0
  clumping_factor 15
  zone 1
  other_zone_avoidance_distance 8
}

create_land {
  terrain_type GRASS2
  land_percent 8
  base_size 5
  land_position 50 50
  zone 2
  land_id 40
  other_zone_avoidance_distance 8
}
```

Everything else was sound, and I left it alone.

---

### 273

> **They ask:** In what order do I write a guarded treasure?

**Vitruvius:** The treasure first, its guards straight after it. The game places objects from the top of the file to the bottom, so the area must exist before anyone can be told to stand in it. And the fewer blocks stand between the two, the better: something else could take the ground beside the relic.

---

### 274

> **They ask:** The relics on this map are too easy to take. Put one spearman and one archer beside each. Give me the whole file.
>
> > *[Map of 5,007 characters, whole in the lesson itself.]*

**Vitruvius:** - The relics come first, and each makes an area 1234, 5 tiles on every side.
- After them stand the guards, one spearman and one archer for each relic, bound to that area by `actor_area_to_place_in 1234`.
- I set the relics 30 tiles apart, where they had 25, so that the camps do not run into each other.
- `set_gaia_unconvertible` keeps them enemies of everyone. Without it they would join the first player who finds them.

The whole map:

> *[Map of 5,385 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it.

---

### 275

> **They ask:** A whole script, please: snowy land: stone mines guarded by wolves and some hills.

**Vitruvius:** Finished, from the first section to the last line.

- **The guards:** two wolves for each mine, bound to it by the area 5150.

> *[Map of 4,269 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: SLU_Map_Pack_v2, SYNC_Oasis, WiC Contest Map Pack v1.0 and ZN@WaterWars. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

[Next page](joined_v1_06.md)
