# Pieces that work together: guards, islands, prizes, whole maps, page 4 of 9

### 166

> **They ask:** I want a complete map with snowy land: gold mines guarded by light cavalry, a lumber camp with villagers at the nearest wood for each player and some hills.

**Vitruvius:** Every section is there.

- **The guards:** two light cavalry for each mine, bound to it by the area 1201.
- **The camps:** `place_on_forest_zone` and `find_closest` together put the lumber camp at the nearest wood.

> *[Map of 4,591 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: SYNC_Arabia, SYNC_Cross and SYNC_Migration. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 167

> **They ask:** I want a complete map with green islands: an island for each player and small ones between them for treasure, a prize of gold and relics on each small island, watched by wolves and fish in the sea.

**Vitruvius:** Finished, from the first section to the last line.

- **The lands:** The players have no `zone` written, so each has his own. The four small lands each have a different `zone`: without it they would all share one and could grow together.
- **The prize:** On each small island: 6 gold, one relic and three wolves. All the small islands have the same `land_id`, so each of them gets all of this.

> *[Map of 4,649 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: ES@Graveyards_v2, SYNC_Black_Forest and SYNC_Golden_Hill. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 168

> **They ask:** Build this for me, finished and ready to paste: dry islands: an island for each player and small ones between them for treasure, a prize of gold and relics on each small island, watched by wolves and fish in the sea.

**Vitruvius:** Here it is, complete.

- **The lands:** The players have no `zone` written, so each has his own. The four small lands each have a different `zone`: without it they would all share one and could grow together.
- **The prize:** On each small island: 5 gold, one relic and three wolves. All the small islands have the same `land_id`, so each of them gets all of this.

> *[Map of 4,535 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: DUNES_, SYNC_JDGrossrox and TWINPUDDLES. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 169

> **They ask:** Make me a whole map: green islands: an island for each player and a neutral one in the middle, a prize of gold and relics on the middle one, watched by wolves, fish in the sea and some hills.

**Vitruvius:** Every section is there.

- **The lands:** The players have no `zone` of theirs written, so each has his own. The middle land has `zone 2`, which no player has.
- **The prize:** On the island in the middle: 7 gold, two relics and two wolves.

> *[Map of 4,607 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: SYNC_JDGrossrox, SYNC_Seize_the_Hump and WiC_Team Migration_v2. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 170

> **They ask:** Find the fault in my land section.
>
> ```rms
> base_terrain GRASS
>
> create_player_lands {
>   terrain_type GRASS
>   land_percent 45
>   base_size 12
>   left_border 8
>   right_border 8
>   top_border 8
>   bottom_border 8
>   circle_radius 38 0
>   clumping_factor 15
>   zone 1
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
>   other_zone_avoidance_distance 7
> }
> ```

**Vitruvius:** `base_terrain GRASS` fills the map with the same ground as the lands. The gaps are there, but there is no water in them.

The ground between islands must be water: `base_terrain WATER`.

```rms
base_terrain WATER

create_player_lands {
  terrain_type GRASS
  land_percent 45
  base_size 12
  left_border 8
  right_border 8
  top_border 8
  bottom_border 8
  circle_radius 38 0
  clumping_factor 15
  zone 1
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

### 171

> **They ask:** I want an island for each player and small ones between them for treasure. How do I lay out the lands? The gap between them: 12 tiles.

**Vitruvius:** Under `<LAND_GENERATION>`:

```rms
base_terrain WATER

create_player_lands {
  terrain_type SNOW
  land_percent 45
  base_size 10
  left_border 8
  right_border 8
  top_border 8
  bottom_border 8
  circle_radius 38 0
  clumping_factor 15
  other_zone_avoidance_distance 12
}

create_land {
  terrain_type GRASS2
  land_percent 1
  base_size 4
  zone 2
  land_id 77
  other_zone_avoidance_distance 12
}

create_land {
  terrain_type GRASS2
  land_percent 1
  base_size 4
  zone 3
  land_id 77
  other_zone_avoidance_distance 12
}

create_land {
  terrain_type GRASS2
  land_percent 1
  base_size 4
  zone 4
  land_id 77
  other_zone_avoidance_distance 12
}

create_land {
  terrain_type GRASS2
  land_percent 1
  base_size 4
  zone 5
  land_id 77
  other_zone_avoidance_distance 12
}
```

- The players have no `zone` written, so each has his own. The four small lands each have a different `zone`: without it they would all share one and could grow together.
- `other_zone_avoidance_distance 12` stops the growth 12 tiles before a land of another zone. Every land must have this line, or it does not hold.
- `circle_radius 38 0` sets all players at the same distance from the middle. That, and the same size for all, is what makes it fair.
- `land_id 77` is the name by which you place objects on these islands later.

Untested in the game. On a small map with many players, lower the gap or the islands will be thin.

---

### 172

> **They ask:** Write the land section for one island for each team.

**Vitruvius:** Under `<LAND_GENERATION>`:

```rms
base_terrain WATER

create_player_lands {
  terrain_type DESERT
  land_percent 50
  base_size 10
  left_border 8
  right_border 8
  top_border 8
  bottom_border 8
  clumping_factor 15
  set_zone_by_team
  other_zone_avoidance_distance 9
}
```

- `set_zone_by_team` gives allies the same zone, so their lands may touch. Enemies have another zone and stay apart.
- `other_zone_avoidance_distance 9` stops the growth 9 tiles before a land of another zone.

Untested in the game. On a small map with many players, lower the gap or the islands will be thin.

---

### 173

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

### 174

> **They ask:** Make me a whole map: green land: stone mines guarded by knights and a lumber camp with villagers at the nearest wood for each player.

**Vitruvius:** Here it is, complete.

- **The guards:** two knights for each mine, bound to it by the area 3050.
- **The camps:** `place_on_forest_zone` and `find_closest` together put the lumber camp at the nearest wood.

> *[Map of 5,006 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: SYNC_Arabia, SYNC_Golden_Crater and SYNC_Shallow_Web. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 175

> **They ask:** The relics on this map are too easy to take. Put three wolves beside each. Only the part that changes.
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

create_object WOLF {
  number_of_objects 9320
  set_gaia_object_only
  actor_area_to_place_in 1234
  temp_min_distance_group_placement 25
}

create_object WOLF {
  number_of_objects 9320
  set_gaia_object_only
  actor_area_to_place_in 1234
  temp_min_distance_group_placement 25
}

create_object WOLF {
  number_of_objects 9320
  set_gaia_object_only
  actor_area_to_place_in 1234
  temp_min_distance_group_placement 25
}
```

- The relics come first, and each makes an area 1234, 4 tiles on every side.
- After them stand the guards, three wolves for each relic, bound to that area by `actor_area_to_place_in 1234`. I have read it, not played it.

---

### 176

> **They ask:** A whole script, please: green islands: an island for each player, fish in the sea, relics guarded by crossbowmen and spearmen and some hills.

**Vitruvius:** Every section is there.

- **The lands:** No `zone` is written. That is the secret: each player then has a zone of his own, and lands of different zones keep apart.
- **The guards:** two crossbowmen and one spearman for each relic, bound to it by the area 6060.

> *[Map of 4,663 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: SYNC_Baltic, SYNC_Hideout and SYNC_Windmill. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 177

> **They ask:** Build this for me, finished and ready to paste: green land: stone mines guarded by jaguars, a lumber camp with villagers at the nearest wood for each player and some hills.

**Vitruvius:** Every section is there.

- **The guards:** two jaguars for each mine, bound to it by the area 3050.
- **The camps:** `place_on_forest_zone` and `find_closest` together put the lumber camp at the nearest wood.

> *[Map of 5,176 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: BLACK_GOLDRUSH, SYNC_Cross, SYNC_Ghost_Lake and VITAL_RIVER. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 178

> **They ask:** I do not want stone near the centre. How do I forbid it? Tell me where it goes.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
if TINY_MAP
  create_actor_area 60 60 1500 20
elseif SMALL_MAP
  create_actor_area 72 72 1500 24
elseif MEDIUM_MAP
  create_actor_area 84 84 1500 28
elseif LARGE_MAP
  create_actor_area 100 100 1500 33
elseif HUGE_MAP
  create_actor_area 110 110 1500 36
elseif GIGANTIC_MAP
  create_actor_area 120 120 1500 40
elseif LUDIKRIS_MAP
  create_actor_area 240 240 1500 80
endif

create_object STONE {
  number_of_objects 4
  number_of_groups 5
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 25
  temp_min_distance_group_placement 20
  avoid_actor_area 1500
}
```

- `create_actor_area` counts in tiles, not in percent. So each size of map needs its own line, and the middle is half the side: 60 on a Tiny map of 120, 120 on a Gigantic one of 240.
- The last number is how far the area reaches: here the side divided by 6.
- `avoid_actor_area 1500` then keeps stone out of it.

Untested in the game.

---

### 179

> **They ask:** Build this for me, finished and ready to paste: green land: stone mines guarded by knights and crossbowmen and some hills.

**Vitruvius:** Here it is, complete.

- **The guards:** one knight and one crossbowman for each mine, bound to it by the area 1201.

> *[Map of 4,613 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: EYE_OF_SAURON, SYNC_Cross, SYNC_Seize_the_Hump and SYNC_Windmill. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 180

> **They ask:** I want every relic guarded by two jaguars. Write it.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object RELIC {
  number_of_objects 6
  set_gaia_object_only
  min_distance_to_players 35
  temp_min_distance_group_placement 35
  actor_area 3050
  actor_area_radius 4
}

create_object JAGUAR {
  number_of_objects 9320
  set_gaia_object_only
  actor_area_to_place_in 3050
  temp_min_distance_group_placement 18
}

create_object JAGUAR {
  number_of_objects 9320
  set_gaia_object_only
  actor_area_to_place_in 3050
  temp_min_distance_group_placement 18
}
```

- **The treasure first.** 6 relics, 35 tiles from each other and at least 35 from the players. Each is the middle of an area with the number 3050, 4 tiles wide on every side.
- **The guards after it.** `actor_area_to_place_in 3050` lets them stand only inside such an area: two jaguars for each treasure. Each block gives one guard to a camp.
- **Why 9320 is not too many.** Guards of one block keep 18 tiles apart. An area is only 8 tiles from side to side, so a second one of the same block finds no room there, and when every camp has its guard, the rest are not placed.

The order matters: nothing may stand in the file between the treasure and its guards that could take their places. On a small map fewer camps may fit than you ask for. Untested in the game.

---

### 181

> **They ask:** A whole script, please: green land: gold mines guarded by wolves and some hills.

**Vitruvius:** Every section is there.

- **The guards:** three wolves for each mine, bound to it by the area 6060.

> *[Map of 4,831 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: ARTIFICIAL, SYNC_Scandinavia and SYNC_Team_Acropolis. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 182

> **They ask:** The relics on this map are too easy to take. Put three wolves beside each. Give me the whole file.
>
> > *[Map of 5,007 characters, whole in the lesson itself.]*

**Vitruvius:** - The relics come first, and each makes an area 1234, 5 tiles on every side.
- After them stand the guards, three wolves for each relic, bound to that area by `actor_area_to_place_in 1234`.
- I set the relics 30 tiles apart, where they had 25, so that the camps do not run into each other.

The whole map:

> *[Map of 5,470 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it.

---

### 183

> **They ask:** I expected guards at every treasure, and it does not work. Find the fault.
>
> ```rms
> create_object RELIC {
>   number_of_objects 7
>   set_gaia_object_only
>   min_distance_to_players 30
>   temp_min_distance_group_placement 35
>   actor_area 6060
>   actor_area_radius 4
> }
>
> create_object CROSSBOWMAN {
>   number_of_objects 9320
>   set_gaia_unconvertible
>   set_gaia_object_only
>   actor_area_to_place_in 6060
>   temp_min_distance_group_placement 25
> }
>
> create_object CROSSBOWMAN {
>   number_of_objects 9320
>   set_gaia_unconvertible
>   set_gaia_object_only
>   actor_area_to_place_in 6060
>   temp_min_distance_group_placement 25
> }
>
> create_object SPEARMAN {
>   number_of_objects 9320
>   set_gaia_unconvertible
>   set_gaia_object_only
>   actor_area_to_place_in 6060
>   temp_min_distance_group_placement 25
> }
> ```

**Vitruvius:** `set_gaia_unconvertible` stands before `set_gaia_object_only`, and the guide says plainly that it must come after it. Placed so, you cannot count on it.

Change the two lines round.

```rms
create_object RELIC {
  number_of_objects 7
  set_gaia_object_only
  min_distance_to_players 30
  temp_min_distance_group_placement 35
  actor_area 6060
  actor_area_radius 4
}

create_object CROSSBOWMAN {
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

create_object SPEARMAN {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 6060
  temp_min_distance_group_placement 25
}
```

Everything else was sound, and I left it alone.

---

### 184

> **They ask:** The relics on this map are too easy to take. Put one spearman and one archer beside each. Only the part that changes.
>
> > *[Map of 5,372 characters, whole in the lesson itself.]*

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
- I set the relics 30 tiles apart, where they had 20, so that the camps do not run into each other.
- `set_gaia_unconvertible` keeps them enemies of everyone. Without it they would join the first player who finds them. I have read it, not played it.

---

### 185

> **They ask:** A whole script, please: green land: relics guarded by wolves and a lumber camp with villagers at the nearest wood for each player.

**Vitruvius:** Every section is there.

- **The guards:** two wolves for each relic, bound to it by the area 5150.
- **The camps:** `place_on_forest_zone` and `find_closest` together put the lumber camp at the nearest wood.

> *[Map of 4,751 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: MRC_Kingless Hill v1.3, SYNC_Islands, SYNC_JDGrossrox and WiC_Caribbean_v4. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 186

> **They ask:** I want one ring of land shared by all the players, with an island in the middle. How do I lay out the lands? And tell me why it works.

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
  circle_radius 38 0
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
  land_id 40
  other_zone_avoidance_distance 9
}
```

- `zone 1` is the same for all players, so their lands grow together. The middle has `zone 2` and stays apart.
- `other_zone_avoidance_distance 9` stops the growth 9 tiles before a land of another zone. Every land must have this line, or it does not hold.
- `circle_radius 38 0` sets all players at the same distance from the middle. That, and the same size for all, is what makes it fair.
- `land_id 40` is the name by which you place objects on this island later.

Untested in the game. On a small map with many players, lower the gap or the islands will be thin.

---

### 187

> **They ask:** Check these lands, please.
>
> ```rms
> base_terrain WATER
>
> create_player_lands {
>   terrain_type GRASS
>   land_percent 45
>   base_size 12
>   left_border 6
>   right_border 6
>   top_border 6
>   bottom_border 6
>   circle_radius 38 0
>   clumping_factor 15
>   other_zone_avoidance_distance 10
> }
>
> create_land {
>   terrain_type GRASS2
>   land_percent 5
>   base_size 5
>   land_position 50 50
>   zone 2
>   land_id 13
> }
> ```

**Vitruvius:** One of the neutral lands has no `other_zone_avoidance_distance`. Both lands must have it, or nothing keeps them apart, and the coasts may touch.

Give it `other_zone_avoidance_distance 10` like the others.

```rms
base_terrain WATER

create_player_lands {
  terrain_type GRASS
  land_percent 45
  base_size 12
  left_border 6
  right_border 6
  top_border 6
  bottom_border 6
  circle_radius 38 0
  clumping_factor 15
  other_zone_avoidance_distance 10
}

create_land {
  terrain_type GRASS2
  land_percent 5
  base_size 5
  land_position 50 50
  zone 2
  land_id 13
  other_zone_avoidance_distance 10
}
```

Everything else was sound, and I left it alone.

---

### 188

> **They ask:** I expected guards at every treasure, and it does not work. Find the fault.
>
> ```rms
> create_object RELIC {
>   number_of_objects 7
>   set_gaia_object_only
>   min_distance_to_players 35
>   temp_min_distance_group_placement 40
> }
>
> create_object JAGUAR {
>   number_of_objects 9320
>   set_gaia_object_only
>   actor_area_to_place_in 3050
>   temp_min_distance_group_placement 25
> }
>
> create_object JAGUAR {
>   number_of_objects 9320
>   set_gaia_object_only
>   actor_area_to_place_in 3050
>   temp_min_distance_group_placement 25
> }
> ```

**Vitruvius:** The guards look for the area 3050, and nobody makes it.

Give the relic `actor_area 3050` and a radius.

```rms
create_object RELIC {
  number_of_objects 7
  set_gaia_object_only
  min_distance_to_players 35
  temp_min_distance_group_placement 40
  actor_area 3050
  actor_area_radius 6
}

create_object JAGUAR {
  number_of_objects 9320
  set_gaia_object_only
  actor_area_to_place_in 3050
  temp_min_distance_group_placement 25
}

create_object JAGUAR {
  number_of_objects 9320
  set_gaia_object_only
  actor_area_to_place_in 3050
  temp_min_distance_group_placement 25
}
```

Everything else was sound, and I left it alone.

---

### 189

> **They ask:** I want a complete map with snowy land: relics guarded by watch towers and spearmen.

**Vitruvius:** Finished, from the first section to the last line.

- **The guards:** one watch tower and one spearman for each relic, bound to it by the area 3050.

> *[Map of 4,008 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: ES@Graveyards_v2, LR_ATACAMA, SYNC_Ghost_Lake and ZN@GlacialSprings. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 190

> **They ask:** I want one ring of land shared by all the players, with an island in the middle. How do I lay out the lands?

**Vitruvius:** Under `<LAND_GENERATION>`:

```rms
base_terrain WATER

create_player_lands {
  terrain_type DESERT
  land_percent 35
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
  terrain_type GRASS
  land_percent 6
  base_size 5
  land_position 50 50
  zone 2
  land_id 13
  other_zone_avoidance_distance 9
}
```

- `zone 1` is the same for all players, so their lands grow together. The middle has `zone 2` and stays apart.
- `other_zone_avoidance_distance 9` stops the growth 9 tiles before a land of another zone. Every land must have this line, or it does not hold.
- `circle_radius 38 0` sets all players at the same distance from the middle. That, and the same size for all, is what makes it fair.
- `land_id 13` is the name by which you place objects on this island later.

Untested in the game. On a small map with many players, lower the gap or the islands will be thin.

---

### 191

> **They ask:** Look over this block before I use it.
>
> ```rms
> create_object RELIC {
>   number_of_objects 7
>   set_gaia_object_only
>   min_distance_to_players 35
>   temp_min_distance_group_placement 40
>   actor_area 6060
>   actor_area_radius 6
> }
>
> create_object WOLF {
>   number_of_objects 9320
>   set_gaia_object_only
>   actor_area_to_place_in 6060
>   temp_min_distance_group_placement 50
> }
>
> create_object WOLF {
>   number_of_objects 9320
>   set_gaia_object_only
>   actor_area_to_place_in 6060
>   temp_min_distance_group_placement 50
> }
> ```

**Vitruvius:** The guards of one block keep 50 tiles apart, but the treasures may be only 40 tiles from each other. When one has its guard, its neighbour is too near to get another, and stays bare.

Lower it to 20: more than the 12 tiles across one area, and no more than 40 less 12.

```rms
create_object RELIC {
  number_of_objects 7
  set_gaia_object_only
  min_distance_to_players 35
  temp_min_distance_group_placement 40
  actor_area 6060
  actor_area_radius 6
}

create_object WOLF {
  number_of_objects 9320
  set_gaia_object_only
  actor_area_to_place_in 6060
  temp_min_distance_group_placement 20
}

create_object WOLF {
  number_of_objects 9320
  set_gaia_object_only
  actor_area_to_place_in 6060
  temp_min_distance_group_placement 20
}
```

Everything else was sound, and I left it alone.

---

### 192

> **They ask:** My guarded treasures do not come out right. What is wrong?
>
> ```rms
> create_object GOLD {
>   number_of_objects 5
>   number_of_groups 7
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 40
>   temp_min_distance_group_placement 32
>   actor_area 4400
>   actor_area_radius 4
> }
>
> create_object CROSSBOWMAN {
>   number_of_objects 9320
>   set_gaia_object_only
>   set_gaia_unconvertible
>   actor_area_to_place_in 4400
>   temp_min_distance_group_placement 42
> }
>
> create_object CROSSBOWMAN {
>   number_of_objects 9320
>   set_gaia_object_only
>   set_gaia_unconvertible
>   actor_area_to_place_in 4400
>   temp_min_distance_group_placement 42
> }
>
> create_object SPEARMAN {
>   number_of_objects 9320
>   set_gaia_object_only
>   set_gaia_unconvertible
>   actor_area_to_place_in 4400
>   temp_min_distance_group_placement 42
> }
> ```

**Vitruvius:** The guards of one block keep 42 tiles apart, but the treasures may be only 32 tiles from each other. When one has its guard, its neighbour is too near to get another, and stays bare.

Lower it to 22: more than the 8 tiles across one area, and no more than 32 less 8.

```rms
create_object GOLD {
  number_of_objects 5
  number_of_groups 7
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 40
  temp_min_distance_group_placement 32
  actor_area 4400
  actor_area_radius 4
}

create_object CROSSBOWMAN {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 4400
  temp_min_distance_group_placement 22
}

create_object CROSSBOWMAN {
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

Everything else was sound, and I left it alone.

---

### 193

> **They ask:** How do I put two crossbowmen and one spearman beside each neutral stone mine?

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object STONE {
  number_of_objects 7
  number_of_groups 6
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 30
  temp_min_distance_group_placement 38
  actor_area 1234
  actor_area_radius 4
}

create_object CROSSBOWMAN {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 1234
  temp_min_distance_group_placement 22
}

create_object CROSSBOWMAN {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 1234
  temp_min_distance_group_placement 22
}

create_object SPEARMAN {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 1234
  temp_min_distance_group_placement 22
}
```

- **The treasure first.** 6 mines of 7 stone, 38 tiles from each other and at least 30 from the players. Each is the middle of an area with the number 1234, 4 tiles wide on every side.
- **The guards after it.** `actor_area_to_place_in 1234` lets them stand only inside such an area: two crossbowmen and one spearman for each treasure. Each block gives one guard to a camp.
- **Why 9320 is not too many.** Guards of one block keep 22 tiles apart. An area is only 8 tiles from side to side, so a second one of the same block finds no room there, and when every camp has its guard, the rest are not placed.
- **`set_gaia_unconvertible`** makes them enemies of everyone. Without it they join whoever finds them first. It must stand after `set_gaia_object_only`.

The order matters: nothing may stand in the file between the treasure and its guards that could take their places. On a small map fewer camps may fit than you ask for. Untested in the game.

---

### 194

> **They ask:** I want a complete map with desert islands: one island for each team, fish in the sea and relics guarded by light cavalry.

**Vitruvius:** Dictum, factum. The whole map:

- **The lands:** `set_zone_by_team` gives allies the same zone, so their lands may touch. Enemies have another zone and stay apart.
- **The guards:** two light cavalry for each relic, bound to it by the area 6060.

> *[Map of 4,184 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: SYNC_Golden_Hill, SYNC_JDGrossrox and SYNC_Migration. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 195

> **They ask:** A whole script, please: green land: stone mines guarded by wolves.

**Vitruvius:** Dictum, factum. The whole map:

- **The guards:** one wolf for each mine, bound to it by the area 1234.

> *[Map of 4,000 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: MRC_Kingless Hill v1.3, SYNC_JDGrossrox and VITAL_RIVER. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 196

> **They ask:** Write the land section for one ring of land shared by all the players, with an island in the middle.

**Vitruvius:** Under `<LAND_GENERATION>`:

```rms
base_terrain WATER

create_player_lands {
  terrain_type DESERT
  land_percent 40
  base_size 12
  left_border 7
  right_border 7
  top_border 7
  bottom_border 7
  circle_radius 36 0
  clumping_factor 15
  zone 1
  other_zone_avoidance_distance 9
}

create_land {
  terrain_type GRASS
  land_percent 5
  base_size 5
  land_position 50 50
  zone 2
  land_id 77
  other_zone_avoidance_distance 9
}
```

- `zone 1` is the same for all players, so their lands grow together. The middle has `zone 2` and stays apart.
- `other_zone_avoidance_distance 9` stops the growth 9 tiles before a land of another zone. Every land must have this line, or it does not hold.
- `circle_radius 36 0` sets all players at the same distance from the middle. That, and the same size for all, is what makes it fair.
- `land_id 77` is the name by which you place objects on this island later.

Untested in the game. On a small map with many players, lower the gap or the islands will be thin.

---

### 197

> **They ask:** Write the land section for one ring of land shared by all the players, with an island in the middle. The gap between them: 12 tiles.

**Vitruvius:** Under `<LAND_GENERATION>`:

```rms
base_terrain WATER

create_player_lands {
  terrain_type DIRT
  land_percent 35
  base_size 12
  left_border 6
  right_border 6
  top_border 6
  bottom_border 6
  circle_radius 38 0
  clumping_factor 15
  zone 1
  other_zone_avoidance_distance 12
}

create_land {
  terrain_type GRASS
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
- `circle_radius 38 0` sets all players at the same distance from the middle. That, and the same size for all, is what makes it fair.
- `land_id 21` is the name by which you place objects on this island later.

Untested in the game. On a small map with many players, lower the gap or the islands will be thin.

---

### 198

> **They ask:** My guarded treasures do not come out right. What is wrong?
>
> ```rms
> create_object STONE {
>   number_of_objects 7
>   number_of_groups 4
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 30
>   min_distance_group_placement 35
>   actor_area 3050
>   actor_area_radius 4
> }
>
> create_object WATCH_TOWER {
>   number_of_objects 9320
>   set_gaia_object_only
>   set_gaia_unconvertible
>   actor_area_to_place_in 3050
>   temp_min_distance_group_placement 22
> }
>
> create_object SPEARMAN {
>   number_of_objects 9320
>   set_gaia_object_only
>   set_gaia_unconvertible
>   actor_area_to_place_in 3050
>   temp_min_distance_group_placement 22
> }
> ```

**Vitruvius:** `min_distance_group_placement 35` on the stone mine holds for every object that comes later too. So the guards must stay 35 tiles away, and the area reaches only 4. No place satisfies both, and no guard appears.

`temp_min_distance_group_placement` keeps the distance for this one block only.

```rms
create_object STONE {
  number_of_objects 7
  number_of_groups 4
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 30
  temp_min_distance_group_placement 35
  actor_area 3050
  actor_area_radius 4
}

create_object WATCH_TOWER {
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

Everything else was sound, and I left it alone.

---

### 199

> **They ask:** Check these lands, please.
>
> ```rms
> base_terrain WATER
>
> create_player_lands {
>   terrain_type DESERT
>   land_percent 45
>   base_size 12
>   left_border 8
>   right_border 8
>   top_border 8
>   bottom_border 8
>   circle_radius 34 0
>   clumping_factor 15
>   zone 1
>   other_zone_avoidance_distance 7
> }
>
> create_land {
>   terrain_type GRASS2
>   land_percent 8
>   base_size 5
>   land_position 50 50
>   zone 2
>   land_id 40
>   other_zone_avoidance_distance 7
> }
> ```

**Vitruvius:** `zone 1` stands on the lands of the players. The same zone for all means that their lands may grow together, so you get one continent and not islands.

Take the line out. With no zone written, each player has his own.

```rms
base_terrain WATER

create_player_lands {
  terrain_type DESERT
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

create_land {
  terrain_type GRASS2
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

### 200

> **They ask:** Make 5 relics, each with one knight and one crossbowman around it, so that nobody takes one for free.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object RELIC {
  number_of_objects 5
  set_gaia_object_only
  min_distance_to_players 30
  temp_min_distance_group_placement 40
  actor_area 4400
  actor_area_radius 4
}

create_object KNIGHT {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 4400
  temp_min_distance_group_placement 22
}

create_object CROSSBOWMAN {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 4400
  temp_min_distance_group_placement 22
}
```

- **The treasure first.** 5 relics, 40 tiles from each other and at least 30 from the players. Each is the middle of an area with the number 4400, 4 tiles wide on every side.
- **The guards after it.** `actor_area_to_place_in 4400` lets them stand only inside such an area: one knight and one crossbowman for each treasure. Each block gives one guard to a camp.
- **Why 9320 is not too many.** Guards of one block keep 22 tiles apart. An area is only 8 tiles from side to side, so a second one of the same block finds no room there, and when every camp has its guard, the rest are not placed.
- **`set_gaia_unconvertible`** makes them enemies of everyone. Without it they join whoever finds them first. It must stand after `set_gaia_object_only`.

The order matters: nothing may stand in the file between the treasure and its guards that could take their places. On a small map fewer camps may fit than you ask for. Untested in the game.

---

### 201

> **They ask:** How do I put two crossbowmen and one spearman beside each neutral gold mine?

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object GOLD {
  number_of_objects 7
  number_of_groups 6
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 40
  temp_min_distance_group_placement 32
  actor_area 4400
  actor_area_radius 4
}

create_object CROSSBOWMAN {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 4400
  temp_min_distance_group_placement 22
}

create_object CROSSBOWMAN {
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

- **The treasure first.** 6 mines of 7 gold, 32 tiles from each other and at least 40 from the players. Each is the middle of an area with the number 4400, 4 tiles wide on every side.
- **The guards after it.** `actor_area_to_place_in 4400` lets them stand only inside such an area: two crossbowmen and one spearman for each treasure. Each block gives one guard to a camp.
- **Why 9320 is not too many.** Guards of one block keep 22 tiles apart. An area is only 8 tiles from side to side, so a second one of the same block finds no room there, and when every camp has its guard, the rest are not placed.
- **`set_gaia_unconvertible`** makes them enemies of everyone. Without it they join whoever finds them first. It must stand after `set_gaia_object_only`.

The order matters: nothing may stand in the file between the treasure and its guards that could take their places. On a small map fewer camps may fit than you ask for. Untested in the game.

---

### 202

> **They ask:** Make me a whole map: desert islands: an island for each player and a neutral one in the middle, a prize of gold on the middle one and fish in the sea.

**Vitruvius:** Dictum, factum. The whole map:

- **The lands:** The players have no `zone` of theirs written, so each has his own. The middle land has `zone 2`, which no player has.
- **The prize:** On the island in the middle: 6 gold.

> *[Map of 3,947 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: NC_XMAS_TREE, SYNC_Migration and WiC_El_Dorado_v4. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 203

> **They ask:** A whole script, please: dry land: relics guarded by wolves and some hills.

**Vitruvius:** Here it is, complete.

- **The guards:** one wolf for each relic, bound to it by the area 1201.

> *[Map of 5,066 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: SYNC_Ghost_Lake, SYNC_Team_Acropolis and ZN@PerfectForest. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 204

> **They ask:** My guarded treasures do not come out right. What is wrong?
>
> ```rms
> create_object RELIC {
>   number_of_objects 6
>   set_gaia_object_only
>   min_distance_to_players 35
>   temp_min_distance_group_placement 45
>   actor_area 7300
>   actor_area_radius 5
> }
>
> create_object KNIGHT {
>   number_of_objects 9320
>   set_gaia_object_only
>   set_gaia_unconvertible
>   temp_min_distance_group_placement 22
> }
>
> create_object CROSSBOWMAN {
>   number_of_objects 9320
>   set_gaia_object_only
>   set_gaia_unconvertible
>   temp_min_distance_group_placement 22
> }
> ```

**Vitruvius:** Nothing ties the guards to the relic. With 9320 asked for, they fill the whole map, one every 22 tiles, towns included.

Put `actor_area_to_place_in 7300` back.

```rms
create_object RELIC {
  number_of_objects 6
  set_gaia_object_only
  min_distance_to_players 35
  temp_min_distance_group_placement 45
  actor_area 7300
  actor_area_radius 5
}

create_object KNIGHT {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 7300
  temp_min_distance_group_placement 22
}

create_object CROSSBOWMAN {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 7300
  temp_min_distance_group_placement 22
}
```

Everything else was sound, and I left it alone.

---

### 205

> **They ask:** Give me the lands for this: one island for each team.

**Vitruvius:** Under `<LAND_GENERATION>`:

```rms
base_terrain WATER

create_player_lands {
  terrain_type GRASS3
  land_percent 45
  base_size 9
  left_border 6
  right_border 6
  top_border 6
  bottom_border 6
  clumping_factor 15
  set_zone_by_team
  other_zone_avoidance_distance 7
}
```

- `set_zone_by_team` gives allies the same zone, so their lands may touch. Enemies have another zone and stay apart.
- `other_zone_avoidance_distance 7` stops the growth 7 tiles before a land of another zone.

Untested in the game. On a small map with many players, lower the gap or the islands will be thin.

---

### 206

> **They ask:** A whole script, please: green islands: an island for each player and a neutral one in the middle, a prize of gold and relics on the middle one and fish in the sea.

**Vitruvius:** Finished, from the first section to the last line.

- **The lands:** The players have no `zone` of theirs written, so each has his own. The middle land has `zone 2`, which no player has.
- **The prize:** On the island in the middle: 6 gold and two relics.

> *[Map of 4,356 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: SYNC_Hideout, SYNC_Team_Acropolis and WiC_El_Dorado_v4. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 207

> **They ask:** Build this for me, finished and ready to paste: desert islands: an island for each player and small ones between them for treasure, a prize of gold on each small island, fish in the sea and some hills.

**Vitruvius:** Dictum, factum. The whole map:

- **The lands:** The players have no `zone` written, so each has his own. The three small lands each have a different `zone`: without it they would all share one and could grow together.
- **The prize:** On each small island: 6 gold. All the small islands have the same `land_id`, so each of them gets all of this.

> *[Map of 4,703 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: LAND_OF_LAKES and WiC_TreasureIslands_v5. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 208

> **They ask:** Make me a whole map: dry islands: an island for each player and a neutral one in the middle, a prize of gold on the middle one, fish in the sea and some hills.

**Vitruvius:** Dictum, factum. The whole map:

- **The lands:** The players have no `zone` of theirs written, so each has his own. The middle land has `zone 2`, which no player has.
- **The prize:** On the island in the middle: 5 gold.

> *[Map of 4,797 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: EGC_Migration_Plus, TWINPUDDLES and ZN@PerfectForest. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 209

> **They ask:** I want an island for each player and small ones between them for treasure. How do I lay out the lands? The ground should be dirt.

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
  circle_radius 34 0
  clumping_factor 15
  other_zone_avoidance_distance 12
}

create_land {
  terrain_type GRASS
  land_percent 1
  base_size 4
  zone 2
  land_id 40
  other_zone_avoidance_distance 12
}

create_land {
  terrain_type GRASS
  land_percent 1
  base_size 4
  zone 3
  land_id 40
  other_zone_avoidance_distance 12
}

create_land {
  terrain_type GRASS
  land_percent 1
  base_size 4
  zone 4
  land_id 40
  other_zone_avoidance_distance 12
}

create_land {
  terrain_type GRASS
  land_percent 1
  base_size 4
  zone 5
  land_id 40
  other_zone_avoidance_distance 12
}
```

- The players have no `zone` written, so each has his own. The four small lands each have a different `zone`: without it they would all share one and could grow together.
- `other_zone_avoidance_distance 12` stops the growth 12 tiles before a land of another zone. Every land must have this line, or it does not hold.
- `circle_radius 34 0` sets all players at the same distance from the middle. That, and the same size for all, is what makes it fair.
- `land_id 40` is the name by which you place objects on these islands later.

Untested in the game. On a small map with many players, lower the gap or the islands will be thin.

---

### 210

> **They ask:** Check these lands, please.
>
> ```rms
> base_terrain WATER
>
> create_player_lands {
>   terrain_type DIRT
>   land_percent 35
>   base_size 12
>   left_border 5
>   right_border 5
>   top_border 5
>   bottom_border 5
>   circle_radius 34 0
>   clumping_factor 15
>   land_id 43
>   zone 1
>   other_zone_avoidance_distance 9
> }
>
> create_land {
>   terrain_type GRASS
>   land_percent 5
>   base_size 5
>   land_position 50 50
>   zone 2
>   land_id 13
>   other_zone_avoidance_distance 9
> }
> ```

**Vitruvius:** `land_id` in `create_player_lands` takes the lands away from `set_place_for_every_player`. The islands appear, but no Town Center, no villagers and no mines.

Take `land_id` out of the players' lands. It belongs on neutral lands only.

```rms
base_terrain WATER

create_player_lands {
  terrain_type DIRT
  land_percent 35
  base_size 12
  left_border 5
  right_border 5
  top_border 5
  bottom_border 5
  circle_radius 34 0
  clumping_factor 15
  zone 1
  other_zone_avoidance_distance 9
}

create_land {
  terrain_type GRASS
  land_percent 5
  base_size 5
  land_position 50 50
  zone 2
  land_id 13
  other_zone_avoidance_distance 9
}
```

Everything else was sound, and I left it alone.

---

### 211

> **They ask:** Make 5 relics, each with three wolves around it, so that nobody takes one for free.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object RELIC {
  number_of_objects 5
  set_gaia_object_only
  min_distance_to_players 30
  temp_min_distance_group_placement 40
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

- **The treasure first.** 5 relics, 40 tiles from each other and at least 30 from the players. Each is the middle of an area with the number 1234, 4 tiles wide on every side.
- **The guards after it.** `actor_area_to_place_in 1234` lets them stand only inside such an area: three wolves for each treasure. Each block gives one guard to a camp.
- **Why 9320 is not too many.** Guards of one block keep 20 tiles apart. An area is only 8 tiles from side to side, so a second one of the same block finds no room there, and when every camp has its guard, the rest are not placed.

The order matters: nothing may stand in the file between the treasure and its guards that could take their places. On a small map fewer camps may fit than you ask for. Untested in the game.

---

### 212

> **They ask:** My guarded treasures do not come out right. What is wrong?
>
> ```rms
> create_object GOLD {
>   number_of_objects 6
>   number_of_groups 7
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 35
>   min_distance_group_placement 40
>   actor_area 4400
>   actor_area_radius 6
> }
>
> create_object SKIRMISHER {
>   number_of_objects 9320
>   set_gaia_object_only
>   set_gaia_unconvertible
>   actor_area_to_place_in 4400
>   temp_min_distance_group_placement 22
> }
>
> create_object SKIRMISHER {
>   number_of_objects 9320
>   set_gaia_object_only
>   set_gaia_unconvertible
>   actor_area_to_place_in 4400
>   temp_min_distance_group_placement 22
> }
>
> create_object SPEARMAN {
>   number_of_objects 9320
>   set_gaia_object_only
>   set_gaia_unconvertible
>   actor_area_to_place_in 4400
>   temp_min_distance_group_placement 22
> }
> ```

**Vitruvius:** `min_distance_group_placement 40` on the gold mine holds for every object that comes later too. So the guards must stay 40 tiles away, and the area reaches only 6. No place satisfies both, and no guard appears.

`temp_min_distance_group_placement` keeps the distance for this one block only.

```rms
create_object GOLD {
  number_of_objects 6
  number_of_groups 7
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 35
  temp_min_distance_group_placement 40
  actor_area 4400
  actor_area_radius 6
}

create_object SKIRMISHER {
  number_of_objects 9320
  set_gaia_object_only
  set_gaia_unconvertible
  actor_area_to_place_in 4400
  temp_min_distance_group_placement 22
}

create_object SKIRMISHER {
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

Everything else was sound, and I left it alone.

---

### 213

> **They ask:** Find the fault in my land section.
>
> ```rms
> base_terrain WATER
>
> create_player_lands {
>   terrain_type DESERT
>   land_percent 40
>   base_size 9
>   left_border 7
>   right_border 7
>   top_border 7
>   bottom_border 7
>   circle_radius 38 0
>   clumping_factor 15
>   zone 1
>   other_zone_avoidance_distance 10
> }
>
> create_land {
>   terrain_type GRASS
>   land_percent 6
>   base_size 5
>   land_position 50 50
>   zone 2
>   land_id 21
>   other_zone_avoidance_distance 10
> }
> ```

**Vitruvius:** `zone 1` stands on the lands of the players. The same zone for all means that their lands may grow together, so you get one continent and not islands.

Take the line out. With no zone written, each player has his own.

```rms
base_terrain WATER

create_player_lands {
  terrain_type DESERT
  land_percent 40
  base_size 9
  left_border 7
  right_border 7
  top_border 7
  bottom_border 7
  circle_radius 38 0
  clumping_factor 15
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

Everything else was sound, and I left it alone.

---

### 214

> **They ask:** Relics: `temp_min_distance_group_placement 32`, `actor_area_radius 8`. What spacing do I give the guards so that no relic stays bare and none gets two from one block?

**Vitruvius:** More than 16, and at most 16.

- **More than 16:** the area reaches 8 tiles on each side, so it is 16 tiles across. Guards farther apart than that cannot both stand in it. (Measured from corner to corner it is a little more, so do not go close to 16.)
- **At most 16:** two relics are 32 tiles apart or more, and each guard may stand up to 8 tiles to the wrong side. 32 less 8 less 8 is 16. Above that, a guard at one relic can keep the next relic from getting one.

I would take 18. This is reckoning on the rules of the guide, not a measurement in the game.

---

### 215

> **They ask:** I expected guards at every treasure, and it does not work. Find the fault.
>
> ```rms
> create_object RELIC {
>   number_of_objects 4
>   set_gaia_object_only
>   min_distance_to_players 40
>   temp_min_distance_group_placement 38
>   actor_area 4400
>   actor_area_radius 4
> }
>
> create_object LONG_SWORDSMAN {
>   number_of_objects 9320
>   set_gaia_object_only
>   set_gaia_unconvertible
>   temp_min_distance_group_placement 28
> }
>
> create_object LONG_SWORDSMAN {
>   number_of_objects 9320
>   set_gaia_object_only
>   set_gaia_unconvertible
>   temp_min_distance_group_placement 28
> }
>
> create_object ARCHER {
>   number_of_objects 9320
>   set_gaia_object_only
>   set_gaia_unconvertible
>   temp_min_distance_group_placement 28
> }
> ```

**Vitruvius:** Nothing ties the guards to the relic. With 9320 asked for, they fill the whole map, one every 28 tiles, towns included.

Put `actor_area_to_place_in 4400` back.

```rms
create_object RELIC {
  number_of_objects 4
  set_gaia_object_only
  min_distance_to_players 40
  temp_min_distance_group_placement 38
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

### 216

> **They ask:** A whole script, please: green land: relics guarded by crossbowmen and spearmen.

**Vitruvius:** Here it is, complete.

- **The guards:** two crossbowmen and one spearman for each relic, bound to it by the area 2100.

> *[Map of 4,828 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: RIVER_PIRATES, SYNC_Arabia, SYNC_Two_Rivers and WSVG_Atacama. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

### 217

> **They ask:** Find the fault in my land section.
>
> ```rms
> base_terrain WATER
>
> create_player_lands {
>   terrain_type DESERT
>   land_percent 45
>   base_size 9
>   left_border 5
>   right_border 5
>   top_border 5
>   bottom_border 5
>   clumping_factor 15
>   land_id 70
>   set_zone_by_team
>   other_zone_avoidance_distance 12
> }
> ```

**Vitruvius:** `land_id` in `create_player_lands` takes the lands away from `set_place_for_every_player`. The islands appear, but no Town Center, no villagers and no mines.

Take `land_id` out of the players' lands. It belongs on neutral lands only.

```rms
base_terrain WATER

create_player_lands {
  terrain_type DESERT
  land_percent 45
  base_size 9
  left_border 5
  right_border 5
  top_border 5
  bottom_border 5
  clumping_factor 15
  set_zone_by_team
  other_zone_avoidance_distance 12
}
```

Everything else was sound, and I left it alone.

---

### 218

> **They ask:** Give me the lands for this: one island for each team. The ground should be desert.

**Vitruvius:** Under `<LAND_GENERATION>`:

```rms
base_terrain WATER

create_player_lands {
  terrain_type DESERT
  land_percent 55
  base_size 10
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

### 219

> **They ask:** My relics stand 30 tiles apart, each with an actor area of radius 8. How far apart should I keep the guards, if each relic is to get one?

**Vitruvius:** More than 16, and at most 14.

- **More than 16:** the area reaches 8 tiles on each side, so it is 16 tiles across. Guards farther apart than that cannot both stand in it. (Measured from corner to corner it is a little more, so do not go close to 16.)
- **At most 14:** two relics are 30 tiles apart or more, and each guard may stand up to 8 tiles to the wrong side. 30 less 8 less 8 is 14. Above that, a guard at one relic can keep the next relic from getting one.

I would take 18. This is reckoning on the rules of the guide, not a measurement in the game.

---

### 220

> **They ask:** Make me a whole map: dry land: relics guarded by wolves, a mill with deer for each player and some hills.

**Vitruvius:** Every section is there.

- **The guards:** one wolf for each relic, bound to it by the area 7300.
- **The camps:** Each player gets a mill 14 to 19 tiles from home, with the area 61 around it.

> *[Map of 4,488 characters, whole in the lesson itself.]*

The home mines and herds come from real maps: HAMBURGER, SYNC_Two_Rivers, WSVG_Sand_Maze and WiC_Ancient Lake_v4. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.

---

[Next page](joined_v1_05.md)
