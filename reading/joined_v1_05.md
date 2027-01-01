# Pieces that work together: guards, islands, prizes, whole maps, page 5 of 9

### 221

> **They ask:** Build this for me, finished and ready to paste: dry islands: an island for each player and a neutral one in the middle, a prize of gold on the middle one and fish in the sea.

**Vitruvius:** Every section is there.

- **The lands:** The players have no `zone` of theirs written, so each has his own. The middle land has `zone 2`, which no player has.
- **The prize:** On the island in the middle: 5 gold.

> *[Map of 4,186 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: SYNC_Hideout, SYNC_Migration and ZN@WaterWars. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 222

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

### 223

> **They ask:** The relics on this map are too easy to take. Put two light cavalry beside each. Only the part that changes.
>
> > *[Map of 5,564 characters, whole in the lesson itself.]*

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

### 224

> **They ask:** Make me a whole map: green islands: one ring of land shared by all the players, with an island in the middle, a prize of gold and relics on the middle one, fish in the sea and some hills.

**Vitruvius:** Finished, from the first section to the last line.

- **The lands:** `zone 1` is the same for all players, so their lands grow together. The middle has `zone 2` and stays apart.
- **The prize:** On the island in the middle: 5 gold and one relic.

> *[Map of 4,656 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: LAND_OF_LAKES, SYNC_Team_Acropolis and ZN@WaterWars. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 225

> **They ask:** Build this for me, finished and ready to paste: snowy land: relics guarded by watch towers and some hills.

**Vitruvius:** Finished, from the first section to the last line.

- **The guards:** one watch tower for each relic, bound to it by the area 1234.

> *[Map of 4,473 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: EGC_Steppe, NC_XMAS_TREE, STARDOM and SYNC_Yucatan. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 226

> **They ask:** Make me a whole map: dry land: relics guarded by knights and some hills.

**Vitruvius:** Finished, from the first section to the last line.

- **The guards:** two knights for each relic, bound to it by the area 1234.

> *[Map of 4,407 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: SYNC_Arabia, SYNC_Hideout, SYNC_Two_Rivers and WiC_Ancient Lake_v4. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 227

> **They ask:** A whole script, please: snowy land: relics guarded by skirmishers and spearmen and a lumber camp with villagers at the nearest wood for each player.

**Vitruvius:** Dictum, factum. The whole map:

- **The guards:** two skirmishers and one spearman for each relic, bound to it by the area 1201.
- **The camps:** `place_on_forest_zone` and `find_closest` together put the lumber camp at the nearest wood.

> *[Map of 4,748 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: ES@Graveyards_v2, MRC_Ring Nomad v2.1, SYNC_Ghost_Lake and SYNC_Scandinavia. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 228

> **They ask:** Make me a whole map: desert islands: an island for each player and a neutral one in the middle, a prize of gold on the middle one, watched by wolves and fish in the sea.

**Vitruvius:** Here it is, complete.

- **The lands:** The players have no `zone` of theirs written, so each has his own. The middle land has `zone 2`, which no player has.
- **The prize:** On the island in the middle: 7 gold and three wolves.

> *[Map of 4,296 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: SAND_MAZE, SYNC_Twin_Puddles and TWINPUDDLES. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 229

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

### 230

> **They ask:** Make me a whole map: snowy islands: one ring of land shared by all the players, with an island in the middle, a prize of gold on the middle one and fish in the sea.

**Vitruvius:** Dictum, factum. The whole map:

- **The lands:** `zone 1` is the same for all players, so their lands grow together. The middle has `zone 2` and stays apart.
- **The prize:** On the island in the middle: 8 gold.

> *[Map of 3,914 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: SYNC_Decentring, SYNC_Migration and WSVG_Hamburger. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 231

> **They ask:** Build this for me, finished and ready to paste: desert islands: an island for each player and a neutral one in the middle, a prize of gold on the middle one, fish in the sea and some hills.

**Vitruvius:** Dictum, factum. The whole map:

- **The lands:** The players have no `zone` of theirs written, so each has his own. The middle land has `zone 2`, which no player has.
- **The prize:** On the island in the middle: 5 gold.

> *[Map of 5,014 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: LAND_OF_LAKES, SYNC_Islands and SYNC_Seize_the_Hump. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 232

> **They ask:** A whole script, please: green islands: one island for each team, fish in the sea and gold mines guarded by knights.

**Vitruvius:** Finished, from the first section to the last line.

- **The lands:** `set_zone_by_team` gives allies the same zone, so their lands may touch. Enemies have another zone and stay apart.
- **The guards:** two knights for each mine, bound to it by the area 6060.

> *[Map of 3,819 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: SYNC_JDGrossrox and ZN@WaterWars. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 233

> **They ask:** I want a complete map with green land: stone mines guarded by jaguars and some hills.

**Vitruvius:** Dictum, factum. The whole map:

- **The guards:** two jaguars for each mine, bound to it by the area 1234.

> *[Map of 4,751 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: SYNC_Golden_Crater, SYNC_Twin_Puddles and ZN@PerfectForest. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 234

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

### 235

> **They ask:** Let one spearman and one archer guard the relics of this map. Only the part that changes.
>
> > *[Map of 7,064 characters, whole in the lesson itself.]*

**Vitruvius:** This block goes out:

```rms
create_object RELIC
{
  number_of_objects 1
  number_of_groups 150
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  temp_min_distance_group_placement 50
  avoid_forest_zone 1
}
```

These go in, at the same place:

```rms
create_object RELIC {
  number_of_objects 1
  number_of_groups 150
  group_placement_radius 3
  set_tight_grouping
  avoid_forest_zone 1
  set_gaia_object_only
  temp_min_distance_group_placement 50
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
- `set_gaia_unconvertible` keeps them enemies of everyone. Without it they would join the first player who finds them. I have read it, not played it.

---

### 236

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

### 237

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

### 238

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

### 239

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

### 240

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

### 241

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

### 242

> **They ask:** Build this for me, finished and ready to paste: green islands: an island for each player and a neutral one in the middle, a prize of gold and relics on the middle one, watched by wolves and fish in the sea.

**Vitruvius:** Dictum, factum. The whole map:

- **The lands:** The players have no `zone` of theirs written, so each has his own. The middle land has `zone 2`, which no player has.
- **The prize:** On the island in the middle: 5 gold, one relic and three wolves.

> *[Map of 4,301 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: DROUGHT, LAND_OF_LAKES and POPPYFIELD. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 243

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

### 244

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

### 245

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

### 246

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

### 247

> **They ask:** Relics: `temp_min_distance_group_placement 30`, `actor_area_radius 3`. What spacing do I give the guards so that no relic stays bare and none gets two from one block?

**Vitruvius:** More than 6, and at most 24.

- **More than 6:** the area reaches 3 tiles on each side, so it is 6 tiles across. Guards farther apart than that cannot both stand in it. (Measured from corner to corner it is a little more, so do not go close to 6.)
- **At most 24:** two relics are 30 tiles apart or more, and each guard may stand up to 3 tiles to the wrong side. 30 less 3 less 3 is 24. Above that, a guard at one relic can keep the next relic from getting one.

I would take 16. This is reckoning on the rules of the guide, not a measurement in the game.

---

### 248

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

### 249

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

### 250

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

### 251

> **They ask:** I want a complete map with green islands: an island for each player and a neutral one in the middle, a prize of gold and relics on the middle one, fish in the sea and some hills.

**Vitruvius:** Here it is, complete.

- **The lands:** The players have no `zone` of theirs written, so each has his own. The middle land has `zone 2`, which no player has.
- **The prize:** On the island in the middle: 6 gold and one relic.

> *[Map of 4,573 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: SYNC_Golden_Hill, WiC_TreasureIslands_v5 and ZN@WaterWars. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 252

> **They ask:** My relics stand 50 tiles apart, each with an actor area of radius 5. How far apart should I keep the guards, if each relic is to get one?

**Vitruvius:** More than 10, and at most 40.

- **More than 10:** the area reaches 5 tiles on each side, so it is 10 tiles across. Guards farther apart than that cannot both stand in it. (Measured from corner to corner it is a little more, so do not go close to 10.)
- **At most 40:** two relics are 50 tiles apart or more, and each guard may stand up to 5 tiles to the wrong side. 50 less 5 less 5 is 40. Above that, a guard at one relic can keep the next relic from getting one.

I would take 26. This is reckoning on the rules of the guide, not a measurement in the game.

---

### 253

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

### 254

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

### 255

> **They ask:** Build this for me, finished and ready to paste: desert islands: one ring of land shared by all the players, with an island in the middle, a prize of gold and relics on the middle one and fish in the sea.

**Vitruvius:** Finished, from the first section to the last line.

- **The lands:** `zone 1` is the same for all players, so their lands grow together. The middle has `zone 2` and stays apart.
- **The prize:** On the island in the middle: 6 gold and two relics.

> *[Map of 3,895 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: BOP_Loch_Ness, ES@Graveyards_v2 and SYNC_Arena. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 256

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

### 257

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

### 258

> **They ask:** Let one spearman and one archer guard the relics of this map. Only the part that changes.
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
- `set_gaia_unconvertible` keeps them enemies of everyone. Without it they would join the first player who finds them. I have read it, not played it.

---

### 259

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

### 260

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

### 261

> **They ask:** Relics: `temp_min_distance_group_placement 30`, `actor_area_radius 4`. What spacing do I give the guards so that no relic stays bare and none gets two from one block?

**Vitruvius:** More than 8, and at most 22.

- **More than 8:** the area reaches 4 tiles on each side, so it is 8 tiles across. Guards farther apart than that cannot both stand in it. (Measured from corner to corner it is a little more, so do not go close to 8.)
- **At most 22:** two relics are 30 tiles apart or more, and each guard may stand up to 4 tiles to the wrong side. 30 less 4 less 4 is 22. Above that, a guard at one relic can keep the next relic from getting one.

I would take 16. This is reckoning on the rules of the guide, not a measurement in the game.

---

### 262

> **They ask:** `place_on_specific_land_id 13` with `set_place_for_every_player` in one block: is that allowed?

**Vitruvius:** No, they exclude each other. The first places the object on the lands with the number 13, the second on the land of each player. Write two blocks if you want both.

---

### 263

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

### 264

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

### 265

> **They ask:** Relics: `temp_min_distance_group_placement 50`, `actor_area_radius 7`. What spacing do I give the guards so that no relic stays bare and none gets two from one block?

**Vitruvius:** More than 14, and at most 36.

- **More than 14:** the area reaches 7 tiles on each side, so it is 14 tiles across. Guards farther apart than that cannot both stand in it. (Measured from corner to corner it is a little more, so do not go close to 14.)
- **At most 36:** two relics are 50 tiles apart or more, and each guard may stand up to 7 tiles to the wrong side. 50 less 7 less 7 is 36. Above that, a guard at one relic can keep the next relic from getting one.

I would take 26. This is reckoning on the rules of the guide, not a measurement in the game.

---

### 266

> **They ask:** Build this for me, finished and ready to paste: green islands: an island for each player, fish in the sea and gold mines guarded by knights and crossbowmen.

**Vitruvius:** Finished, from the first section to the last line.

- **The lands:** No `zone` is written. That is the secret: each player then has a zone of his own, and lands of different zones keep apart.
- **The guards:** one knight and one crossbowman for each mine, bound to it by the area 3050.

> *[Map of 4,661 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: NC_XMAS_TREE, SYNC_Golden_Hill and SYNC_Team_Acropolis. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 267

> **They ask:** Why do my `create_actor_area` numbers fit one map size and not the others?

**Vitruvius:** Because they are tiles, not percent. The middle is `60 60` on a Tiny map of 120 tiles, but `100 100` on a Large one of 200. Write one line for each size, inside `if TINY_MAP`, `elseif SMALL_MAP` and so on.

---

### 268

> **They ask:** Relics: `temp_min_distance_group_placement 60`, `actor_area_radius 8`. What spacing do I give the guards so that no relic stays bare and none gets two from one block?

**Vitruvius:** More than 16, and at most 44.

- **More than 16:** the area reaches 8 tiles on each side, so it is 16 tiles across. Guards farther apart than that cannot both stand in it. (Measured from corner to corner it is a little more, so do not go close to 16.)
- **At most 44:** two relics are 60 tiles apart or more, and each guard may stand up to 8 tiles to the wrong side. 60 less 8 less 8 is 44. Above that, a guard at one relic can keep the next relic from getting one.

I would take 31. This is reckoning on the rules of the guide, not a measurement in the game.

---

### 269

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

### 270

> **They ask:** I want a complete map with green islands: an island for each player, fish in the sea and relics guarded by wolves.

**Vitruvius:** Every section is there.

- **The lands:** No `zone` is written. That is the secret: each player then has a zone of his own, and lands of different zones keep apart.
- **The guards:** one wolf for each relic, bound to it by the area 1201.

> *[Map of 4,356 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: EGC_Desert, SYNC_JDGrossrox and ZN@Wheel. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 271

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

### 272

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

### 273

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

### 274

> **They ask:** In what order do I write a guarded treasure?

**Vitruvius:** The treasure first, its guards straight after it. The game places objects from the top of the file to the bottom, so the area must exist before anyone can be told to stand in it. And the fewer blocks stand between the two, the better: something else could take the ground beside the relic.

---

### 275

> **They ask:** The relics on this map are too easy to take. Put one watch tower beside each. Only the part that changes.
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

### 276

> **They ask:** I want a complete map with desert islands: one island for each team and fish in the sea.

**Vitruvius:** Finished, from the first section to the last line.

- **The lands:** `set_zone_by_team` gives allies the same zone, so their lands may touch. Enemies have another zone and stay apart.

> *[Map of 3,988 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: SYNC_Arabia and TWINPUDDLES. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

[Next page](joined_v1_06.md)
