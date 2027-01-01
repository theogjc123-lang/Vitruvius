# One map, another game: Nomad, Regicide, duel, teams, page 5 of 9

### 196

> **They ask:** Make a Nomad version of this map. Only what changes.
>
> > *[Map of 21,371 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** `nomad_resources` gives each player the price of a Town Center.

Line 1, under `<PLAYER_SETUP>`, add:

```rms
nomad_resources
```

**2.** The second word after the map type tells the computer players that this is a Nomad map. It must be 1.

Line 3, `ai_info_map_type CUSTOM 0 1 0`, becomes:

```rms
ai_info_map_type CUSTOM 1 1 0
```

**3.** No Town Center: each player builds his own.

Take out, from line 22:

```rms
create_object TOWN_CENTER
{
  set_place_for_every_player
  max_distance_to_players 0
}
```

**4.** The villagers start scattered, 12 tiles or more from each other. No number is written, so each civilization gets its own.

From line 28, this goes out:

```rms
create_object VILLAGER
{
  number_of_objects 3
  set_place_for_every_player
  max_distance_to_players 4
  set_circular_placement
  find_closest
  force_placement
}
```

and this comes in:

```rms
create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 30
  temp_min_distance_group_placement 12
  avoid_forest_zone 2
}
```

- How far the villagers scatter is my choice: change the 30 and the 12 as you like.
- The mines and the food stay where they were, so a player who builds near his first villagers finds them.

I have read it, not played it.

---

### 197

> **They ask:** Two of us want to duel on this map. Make it fairer. Tell me what to change, I do it by hand.
>
> > *[Map of 22,803 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** Both players at 32 percent of the map from the middle, with no play. So neither of them begins nearer to it.

Line 59, inside `create_player_lands`, right after its `{`, add:

```rms
  circle_radius 32 0
```

**2.** The gold could lie 25 to 35 tiles away, so one player could be 10 tiles worse off. Now it is 25 to 31.

Line 312, `max_distance_to_players    35`, becomes:

```rms
max_distance_to_players 31
```

**3.** The gold could lie 25 to 35 tiles away, so one player could be 10 tiles worse off. Now it is 25 to 31.

Line 352, `max_distance_to_players    35`, becomes:

```rms
max_distance_to_players 31
```

**4.** The gold could lie 25 to 35 tiles away, so one player could be 10 tiles worse off. Now it is 25 to 31.

Line 392, `max_distance_to_players    35`, becomes:

```rms
max_distance_to_players 31
```

**5.** The deer could lie 14 to 30 tiles away, so one player could be 16 tiles worse off. Now it is 14 to 20.

Line 556, `max_distance_to_players    30`, becomes:

```rms
max_distance_to_players 20
```

**6.** The deer could lie 14 to 30 tiles away, so one player could be 16 tiles worse off. Now it is 14 to 20.

Line 569, `max_distance_to_players    30`, becomes:

```rms
max_distance_to_players 20
```

**7.** The deer could lie 14 to 30 tiles away, so one player could be 16 tiles worse off. Now it is 14 to 20.

Line 582, `max_distance_to_players    30`, becomes:

```rms
max_distance_to_players 20
```

- The 6 tiles of play are my choice. Less is fairer, but if woods or water fill that ring, a mine may find no place.
- Make ten maps and compare the two sides. That tells you more than any rule.

I have read it, not played it.

---

### 198

> **They ask:** Make this map fit for Regicide. Show me the changes one by one.
>
> > *[Map of 22,386 characters, whole in the lesson itself.]*

**Vitruvius:** It belongs after the block of `RELIC`, and counts only when Regicide is chosen.

```rms
if REGICIDE
create_object VILLAGER
{
  number_of_objects             7
  set_place_for_every_player
  min_distance_to_players       6
  max_distance_to_players       6
}

create_object KING
{
  set_place_for_every_player
  min_distance_to_players       6
  max_distance_to_players       6
}

create_object CASTLE
{
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    10
}
endif
```

- **The king is the one thing you must not forget:** in Regicide a player without a king has lost at once.
- The castle houses the extra villagers.

I have read it, not played it.

---

### 199

> **They ask:** This is a Nomad map. Give me a version with the usual start: Town Center, villagers, scout. Give me the whole file.
>
> > *[Map of 17,860 characters, whole in the lesson itself.]*

**Vitruvius:** - The Town Center is back, on the spot where the player begins.
- The villagers stand near it again, and the scout is there.
- `nomad_resources` is gone: nobody has to pay for a Town Center any more.

The whole map, for the usual start:

> *[Map of 19,429 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it.

---

### 200

> **They ask:** Make a 1v1 version of this map, as fair as you can. Only what changes.
>
> > *[Map of 17,683 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** Both players at 32 percent of the map from the middle, with no play. So neither of them begins nearer to it.

Line 55, inside `create_player_lands`, right after its `{`, add:

```rms
  circle_radius 32 0
```

**2.** The boar could lie 12 to 22 tiles away, so one player could be 10 tiles worse off. Now it is 12 to 18.

Line 269, `max_distance_to_players 22`, becomes:

```rms
max_distance_to_players 18
```

**3.** The deer could lie 10 to 22 tiles away, so one player could be 12 tiles worse off. Now it is 10 to 16.

Line 529, `max_distance_to_players 22`, becomes:

```rms
max_distance_to_players 16
```

**4.** The boar could lie 12 to 22 tiles away, so one player could be 10 tiles worse off. Now it is 12 to 18.

Line 540, `max_distance_to_players 22`, becomes:

```rms
max_distance_to_players 18
```

**5.** The gold could lie 25 to 35 tiles away, so one player could be 10 tiles worse off. Now it is 25 to 31.

Line 588, `max_distance_to_players    35`, becomes:

```rms
max_distance_to_players 31
```

- The 6 tiles of play are my choice. Less is fairer, but if woods or water fill that ring, a mine may find no place.
- Make ten maps and compare the two sides. That tells you more than any rule.

I have read it, not played it.

---

### 201

> **They ask:** I want to play this as Nomad. What has to change? Only what changes.
>
> > *[Map of 17,455 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** `nomad_resources` gives each player the price of a Town Center. `force_nomad_treaty` forbids fighting until all have built one, five minutes at most. `ai_info_map_type CUSTOM 1 0 0` tells the computer players that it is a Nomad map.

Line 7, under `<PLAYER_SETUP>`, add:

```rms
nomad_resources
force_nomad_treaty
ai_info_map_type CUSTOM 1 0 0
```

**2.** No Town Center: each player builds his own.

Take out, from line 211:

```rms
create_object TOWN_CENTER
{
  set_place_for_every_player
  group_placement_radius     18
  min_distance_to_players    0
  max_distance_to_players    0
}
```

**3.** The villagers start scattered, 12 tiles or more from each other. No number is written, so each civilization gets its own.

From line 219, this goes out:

```rms
create_object VILLAGER
{
  set_place_for_every_player
  min_distance_to_players       6
  max_distance_to_players       6
 }
```

and this comes in:

```rms
create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 30
  temp_min_distance_group_placement 12
  avoid_forest_zone 2
}
```

**4.** No scout: it would kill lonely villagers in the first minute.

Take out, from line 226:

```rms
create_object SCOUT
{
  number_of_objects             1
  set_place_for_every_player
  min_distance_to_players       7
  max_distance_to_players       9
 }
```

**5.** In Regicide, a Nomad map may give the king without a castle, and then the extra villagers would have no houses.

Take out, from line 244:

```rms
create_object VILLAGER
{
  number_of_objects             7
  set_place_for_every_player
  min_distance_to_players       6
  max_distance_to_players       6
}
```

**6.** In Regicide, a Nomad map may give the king without a castle. Each player builds his own.

Take out, from line 259:

```rms
create_object CASTLE
{
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    10
}
```

**7.** No jaguars either, for the same reason.

Take out, from line 432:

```rms
create_object JAGUAR
{
  number_of_objects          2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_group_placement 12
  min_distance_to_players    30
  max_distance_to_players    40
}
```

**8.** No wolves either, for the same reason.

Take out, from line 442:

```rms
create_object WOLF
{
  number_of_objects          2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_group_placement 12
  min_distance_to_players    30
  max_distance_to_players    40
}
```

**9.** No jaguars either, for the same reason.

Take out, from line 810:

```rms
create_object JAGUAR
{
  number_of_groups          3
  set_loose_grouping
  start_random
  percent_chance 75
  number_of_objects 1
  percent_chance 25
  number_of_objects 2
  end_random
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 12
  min_distance_to_players    40
  max_distance_to_players    120
}
```

**10.** No wolves either, for the same reason.

Take out, from line 827:

```rms
create_object WOLF
{
  number_of_groups          3
  set_loose_grouping
  start_random
  percent_chance 75
  number_of_objects 1
  percent_chance 25
  number_of_objects 2
  end_random
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 12
  min_distance_to_players    40
  max_distance_to_players    120
}
```

- How far the villagers scatter is my choice: change the 30 and the 12 as you like.
- The mines and the food stay where they were, so a player who builds near his first villagers finds them.

I have read it, not played it.

---

### 202

> **They ask:** Make this map fit for Death Match. Tell me what to change, I do it by hand.
>
> > *[Map of 15,978 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** Around the berries and loose trees: this goes before the first of them.

Line 386, before `create_object FORAGE {`, add:

```rms
if DEATH_MATCH
else
```

**2.** And this after the last.

Line 417, after the block of `DLC_DEADTREE`, add:

```rms
endif
```

**3.** Around the pig and goat: this goes before the first of them.

Line 509, before `create_object DLC_PIG {`, add:

```rms
if DEATH_MATCH
else
```

**4.** And this after the last.

Line 542, after the block of `DLC_GOAT`, add:

```rms
endif
```

**5.** Around the boar: this goes before the first of them.

Line 574, before `create_object BOAR {`, add:

```rms
if DEATH_MATCH
else
```

**6.** And this after the last.

Line 582, after the block of `BOAR`, add:

```rms
endif
```

**7.** Around the wolves and loose trees: this goes before the first of them.

Line 632, before `create_object WOLF {`, add:

```rms
if DEATH_MATCH
else
```

**8.** And this after the last.

Line 679, after the block of `DLC_DEADTREE`, add:

```rms
endif
```

- In Death Match everyone starts with 20,000 food and wood. Nobody has time for berries and sheep, and they stand in the way.
- The empty first half is right: when Death Match is chosen, nothing is placed. In every other game the `else` counts, and all stays as it was.

I have read it, not played it.

---

### 203

> **They ask:** We play Death Match, and the sheep and berries are only in the way. Change that, but only for Death Match. Only what changes.
>
> > *[Map of 8,756 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** Around the jaguars: this goes before the first of them.

Line 147, before `create_object JAGUAR`, add:

```rms
if DEATH_MATCH
else
```

**2.** And this after the last.

Line 155, after the block of `JAGUAR`, add:

```rms
endif
```

**3.** Around the berries and loose trees: this goes before the first of them.

Line 165, before `create_object FORAGE`, add:

```rms
if DEATH_MATCH
else
```

**4.** And this after the last.

Line 222, after the block of `PALMTREE`, add:

```rms
endif
```

**5.** Around the boar and shore fish: this goes before the first of them.

Line 289, before `create_object BOAR`, add:

```rms
if DEATH_MATCH
else
```

**6.** And this after the last.

Line 316, after the block of `SHORE_FISH`, add:

```rms
endif
```

**7.** Around the loose trees and jaguars: this goes before the first of them.

Line 382, before `create_object PALMTREE`, add:

```rms
if DEATH_MATCH
else
```

**8.** And this after the last.

Line 404, after the block of `JAGUAR`, add:

```rms
endif
```

- In Death Match everyone starts with 20,000 food and wood. Nobody has time for berries and sheep, and they stand in the way.
- The empty first half is right: when Death Match is chosen, nothing is placed. In every other game the `else` counts, and all stays as it was.

I have read it, not played it.

---

### 204

> **They ask:** Make a 1v1 version of this map, as fair as you can. Show me the changes one by one.
>
> > *[Map of 22,632 characters, whole in the lesson itself.]*

**Vitruvius:** Both players at 34 percent of the map from the middle, with no play. So neither of them begins nearer to it.

Line 22, inside `create_player_lands`, right after its `{`, add:

```rms
  circle_radius 34 0
```

- The mines at home were close enough already, so I left them.
- Make ten maps and compare the two sides. That tells you more than any rule.

I have read it, not played it.

---

### 205

> **They ask:** Make this map fit for Death Match. The whole script, please.
>
> > *[Map of 5,216 characters, whole in the lesson itself.]*

**Vitruvius:** - Around the loose trees: `if DEATH_MATCH`, `else`, and `endif` after the last.
- Around the sheep, deer and boar: `if DEATH_MATCH`, `else`, and `endif` after the last.
- Around the shore fish: `if DEATH_MATCH`, `else`, and `endif` after the last.
- Around the berries: `if DEATH_MATCH`, `else`, and `endif` after the last.

The whole map, for Death Match:

> *[Map of 5,320 characters, whole in the lesson itself.]*

- In Death Match everyone starts with 20,000 food and wood. Nobody has time for berries and sheep, and they stand in the way.
- The empty first half is right: when Death Match is chosen, nothing is placed. In every other game the `else` counts, and all stays as it was.

The rest I left as it was. I have read it, not played it.

---

### 206

> **They ask:** Turn this map into a Nomad start, with no Town Center. Only what changes.
>
> > *[Map of 23,634 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** `nomad_resources` gives each player the price of a Town Center. `force_nomad_treaty` forbids fighting until all have built one, five minutes at most.

Line 5, under `<PLAYER_SETUP>`, add:

```rms
nomad_resources
force_nomad_treaty
```

**2.** The second word after the map type tells the computer players that this is a Nomad map. It must be 1.

Line 7, `ai_info_map_type TEAM_ISLANDS 0 0 1`, becomes:

```rms
ai_info_map_type TEAM_ISLANDS 1 0 1
```

**3.** No Town Center: each player builds his own.

Take out, from line 327:

```rms
create_object TOWN_CENTER
{
  set_place_for_every_player
  group_placement_radius     18
  min_distance_to_players    0
  max_distance_to_players    0
}
```

**4.** The villagers start scattered, 12 tiles or more from each other. No number is written, so each civilization gets its own.

From line 335, this goes out:

```rms
create_object VILLAGER
{
  set_place_for_every_player
  min_distance_to_players       6
  max_distance_to_players       6
}
```

and this comes in:

```rms
create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 30
  temp_min_distance_group_placement 12
  avoid_forest_zone 2
}
```

**5.** No scout: it would kill lonely villagers in the first minute.

Take out, from line 342:

```rms
create_object SCOUT
{
  number_of_objects             1
  set_place_for_every_player
  min_distance_to_players       7
  max_distance_to_players       9
}
```

**6.** In Regicide, a Nomad map may give the king without a castle, and then the extra villagers would have no houses.

Take out, from line 353:

```rms
create_object VILLAGER
{
  number_of_objects             7
  set_place_for_every_player
  min_distance_to_players       6
  max_distance_to_players       6
}
```

**7.** In Regicide, a Nomad map may give the king without a castle. Each player builds his own.

Take out, from line 368:

```rms
create_object CASTLE
{
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    10
}
```

**8.** No wolves either, for the same reason.

Take out, from line 861:

```rms
create_object WOLF
{
  number_of_objects          2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_group_placement 12
  min_distance_to_players    30
  max_distance_to_players    40
}
```

**9.** No wolves either, for the same reason.

Take out, from line 871:

```rms
create_object WOLF
{
  number_of_groups          2
  set_loose_grouping
  number_of_objects 1
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 12
  min_distance_to_players    40
  max_distance_to_players    120
}
```

- How far the villagers scatter is my choice: change the 30 and the 12 as you like.
- The mines and the food stay where they were, so a player who builds near his first villagers finds them.

I have read it, not played it.

---

### 207

> **They ask:** I want to play this as Nomad. What has to change? Show me the changes one by one.
>
> > *[Map of 13,992 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** `nomad_resources` gives each player the price of a Town Center. `force_nomad_treaty` forbids fighting until all have built one, five minutes at most.

Line 38, under `<PLAYER_SETUP>`, add:

```rms
nomad_resources
force_nomad_treaty
```

**2.** The second word after the map type tells the computer players that this is a Nomad map. It must be 1.

Line 41, `ai_info_map_type ARENA 0 0 0`, becomes:

```rms
ai_info_map_type ARENA 1 0 0
```

**3.** No Town Center: each player builds his own.

Take out, from line 176:

```rms
create_object TOWN_CENTER {
  set_place_for_every_player
  max_distance_to_players 0
}
```

**4.** The villagers start scattered, 12 tiles or more from each other. No number is written, so each civilization gets its own.

From line 194, this goes out:

```rms
create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 5
  max_distance_to_players 7
  set_circular_placement
  min_distance_group_placement 1
}
```

and this comes in:

```rms
create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 30
  temp_min_distance_group_placement 12
  avoid_forest_zone 2
}
```

**5.** No scout: it would kill lonely villagers in the first minute.

Take out, from line 202:

```rms
create_object SCOUT {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
  set_circular_placement
  min_distance_group_placement 1
}
```

**6.** In Regicide, a Nomad map may give the king without a castle, and then the extra villagers would have no houses.

Take out, from line 218:

```rms
create_object VILLAGER {
    number_of_objects 7
    set_place_for_every_player
    min_distance_to_players 6
    max_distance_to_players 8
    set_circular_placement
  }
```

**7.** In Regicide, a Nomad map may give the king without a castle. Each player builds his own.

Take out, from line 225:

```rms
create_object CASTLE {
    set_place_for_every_player
    min_distance_to_players 9
    max_distance_to_players 11
    set_circular_placement
    min_distance_group_placement 2
    find_closest_to_map_center
  }
```

**8.** No wolves either, for the same reason.

Take out, from line 560:

```rms
create_object WOLF {
  number_of_objects 1
  set_scaling_to_player_number
  set_gaia_object_only
  min_distance_group_placement 1
  temp_min_distance_group_placement 12
  avoid_forest_zone 2
  min_distance_to_players 30
}
```

**9.** No wolves either, for the same reason.

Take out, from line 570:

```rms
create_object WOLF {
  number_of_groups 1
  start_random
    percent_chance 75  number_of_objects 1
    percent_chance 25  number_of_objects 2
  end_random
  set_loose_grouping
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 1
  temp_min_distance_group_placement 12
  avoid_forest_zone 2
  min_distance_to_players 40
}
```

- How far the villagers scatter is my choice: change the 30 and the 12 as you like.
- The mines and the food stay where they were, so a player who builds near his first villagers finds them.

I have read it, not played it.

---

### 208

> **They ask:** We are eight, in two teams. Change this map for us. It must stay as it is for other numbers of players. Tell me what to change, I do it by hand.
>
> > *[Map of 5,485 characters, whole in the lesson itself.]*

**Vitruvius:** Allies now stand side by side. They stand about 30 tiles apart, twice your `base_size` of 15.

Line 6, `random_placement`, becomes:

```rms
grouped_by_team
```

- The gold in the field already grow with the map or the players, so I left them.
- `grouped_by_team` works only when "Team Together" is ticked in the lobby. It is ticked unless someone takes it out.

I have read it, not played it.

---

### 209

> **They ask:** Two of us want to duel on this map. Make it fairer. It must stay as it is for other numbers of players. Give me the whole file.
>
> > *[Map of 5,372 characters, whole in the lesson itself.]*

**Vitruvius:** - Both players at 36 percent of the map from the middle, with no play. So neither of them begins nearer to it.

The whole map, for duel:

> *[Map of 5,422 characters, whole in the lesson itself.]*

- For three players and more, everything is as before.
- The mines at home were close enough already, so I left them.
- Make ten maps and compare the two sides. That tells you more than any rule.

The rest I left as it was. I have read it, not played it.

---

### 210

> **They ask:** We play Death Match, and the sheep and berries are only in the way. Change that, but only for Death Match. Give me the whole file.
>
> > *[Map of 6,025 characters, whole in the lesson itself.]*

**Vitruvius:** - Around the berries, sheep, deer and boar: `if DEATH_MATCH`, `else`, and `endif` after the last.
- Around the loose trees: `if DEATH_MATCH`, `else`, and `endif` after the last.

The whole map, for Death Match:

> *[Map of 6,077 characters, whole in the lesson itself.]*

- In Death Match everyone starts with 20,000 food and wood. Nobody has time for berries and sheep, and they stand in the way.
- The empty first half is right: when Death Match is chosen, nothing is placed. In every other game the `else` counts, and all stays as it was.

The rest I left as it was. I have read it, not played it.

---

### 211

> **They ask:** Make this map fit for Death Match. Only what changes.
>
> > *[Map of 6,595 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** Around the berries: this goes before the first of them.

Line 163, before `create_object FORAGE`, add:

```rms
if DEATH_MATCH
else
```

**2.** And this after the last.

Line 173, after the block of `FORAGE`, add:

```rms
endif
```

- In Death Match everyone starts with 20,000 food and wood. Nobody has time for berries and sheep, and they stand in the way.
- The empty first half is right: when Death Match is chosen, nothing is placed. In every other game the `else` counts, and all stays as it was.

I have read it, not played it.

---

### 212

> **They ask:** Make a 4v4 version of this map, with the allies together. Tell me what to change, I do it by hand.
>
> > *[Map of 17,354 characters, whole in the lesson itself.]*

**Vitruvius:** Allies now stand side by side. They stand about 20 tiles apart, twice your `base_size` of 10.

Line 5, `random_placement`, becomes:

```rms
grouped_by_team
```

- The gold and stone in the field already grow with the map or the players, so I left them.
- `grouped_by_team` works only when "Team Together" is ticked in the lobby. It is ticked unless someone takes it out.

I have read it, not played it.

---

### 213

> **They ask:** Make this map fit for Death Match. Give me the whole file.
>
> > *[Map of 5,395 characters, whole in the lesson itself.]*

**Vitruvius:** - Around the loose trees: `if DEATH_MATCH`, `else`, and `endif` after the last.
- Around the sheep, deer, boar and berries: `if DEATH_MATCH`, `else`, and `endif` after the last.
- Around the shore fish: `if DEATH_MATCH`, `else`, and `endif` after the last.

The whole map, for Death Match:

> *[Map of 5,473 characters, whole in the lesson itself.]*

- In Death Match everyone starts with 20,000 food and wood. Nobody has time for berries and sheep, and they stand in the way.
- The empty first half is right: when Death Match is chosen, nothing is placed. In every other game the `else` counts, and all stays as it was.

The rest I left as it was. I have read it, not played it.

---

### 214

> **They ask:** Make this map fit for Death Match. Only what changes.
>
> > *[Map of 23,858 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** Around the berries: this goes before the first of them.

Line 661, before `create_object FORAGE {`, add:

```rms
if DEATH_MATCH
else
```

**2.** And this after the last.

Line 674, after the block of `FORAGE`, add:

```rms
endif
```

**3.** Around the sheep, boar and deer: this goes before the first of them.

Line 765, before `create_object SHEEP {`, add:

```rms
if DEATH_MATCH
else
```

**4.** And this after the last.

Line 814, after the block of `DEER`, add:

```rms
endif
```

**5.** Around the berries: this goes before the first of them.

Line 857, before `create_object FORAGE {`, add:

```rms
if DEATH_MATCH
else
```

**6.** And this after the last.

Line 866, after the block of `FORAGE`, add:

```rms
endif
```

**7.** Around the wolves: this goes before the first of them.

Line 946, before `create_object WOLF {`, add:

```rms
if DEATH_MATCH
else
```

**8.** And this after the last.

Line 969, after the block of `WOLF`, add:

```rms
endif
```

- In Death Match everyone starts with 20,000 food and wood. Nobody has time for berries and sheep, and they stand in the way.
- The empty first half is right: when Death Match is chosen, nothing is placed. In every other game the `else` counts, and all stays as it was.

I have read it, not played it.

---

### 215

> **They ask:** Two of us want to duel on this map. Make it fairer. Give me the whole file.
>
> > *[Map of 6,385 characters, whole in the lesson itself.]*

**Vitruvius:** - Both players at 36 percent of the map from the middle, with no play. So neither of them begins nearer to it.

The whole map, for duel:

> *[Map of 6,406 characters, whole in the lesson itself.]*

- The mines at home were close enough already, so I left them.
- Make ten maps and compare the two sides. That tells you more than any rule.

The rest I left as it was. I have read it, not played it.

---

### 216

> **They ask:** Make this map fit for Death Match. The whole script, please.
>
> > *[Map of 4,711 characters, whole in the lesson itself.]*

**Vitruvius:** - Around the sheep and loose trees: `if DEATH_MATCH`, `else`, and `endif` after the last.
- Around the berries, sheep and shore fish: `if DEATH_MATCH`, `else`, and `endif` after the last.

The whole map, for Death Match:

> *[Map of 4,763 characters, whole in the lesson itself.]*

- In Death Match everyone starts with 20,000 food and wood. Nobody has time for berries and sheep, and they stand in the way.
- The empty first half is right: when Death Match is chosen, nothing is placed. In every other game the `else` counts, and all stays as it was.

The rest I left as it was. I have read it, not played it.

---

### 217

> **They ask:** We want to play Regicide on this map. Change what is needed. Give me the whole file.
>
> > *[Map of 6,272 characters, whole in the lesson itself.]*

**Vitruvius:** - It belongs after the block of `SCOUT`, and counts only when Regicide is chosen.

The whole map, for Regicide:

> *[Map of 6,687 characters, whole in the lesson itself.]*

- **The king is the one thing you must not forget:** in Regicide a player without a king has lost at once.
- The castle houses the extra villagers.

The rest I left as it was. I have read it, not played it.

---

### 218

> **They ask:** Make a 4v4 version of this map, with the allies together. It must stay as it is for other numbers of players. The whole script, please.
>
> > *[Map of 5,188 characters, whole in the lesson itself.]*

**Vitruvius:** - Allies now stand side by side. They stand about 24 tiles apart, twice your `base_size` of 12.

The whole map, for four against four:

> *[Map of 5,187 characters, whole in the lesson itself.]*

- `grouped_by_team` works only when "Team Together" is ticked in the lobby. It is ticked unless someone takes it out.

The rest I left as it was. I have read it, not played it.

---

### 219

> **They ask:** We are eight, in two teams. Change this map for us. Tell me what to change, I do it by hand.
>
> > *[Map of 21,972 characters, whole in the lesson itself.]*

**Vitruvius:** Allies now stand side by side. They stand about 28 tiles apart, twice your `base_size` of 14.

Line 15, `random_placement`, becomes:

```rms
grouped_by_team
```

- `grouped_by_team` works only when "Team Together" is ticked in the lobby. It is ticked unless someone takes it out.

I have read it, not played it.

---

### 220

> **They ask:** Make a Nomad version of this map. Only what changes.
>
> > *[Map of 19,552 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** `nomad_resources` gives each player the price of a Town Center. `force_nomad_treaty` forbids fighting until all have built one, five minutes at most. `ai_info_map_type CUSTOM 1 0 0` tells the computer players that it is a Nomad map.

Line 4, under `<PLAYER_SETUP>`, add:

```rms
nomad_resources
force_nomad_treaty
ai_info_map_type CUSTOM 1 0 0
```

**2.** No Town Center: each player builds his own.

Take out, from line 206:

```rms
create_object TOWN_CENTER
{
  set_place_for_every_player
  group_placement_radius 18
  min_distance_to_players 0
  max_distance_to_players 0
}
```

**3.** The villagers start scattered, 12 tiles or more from each other. No number is written, so each civilization gets its own.

From line 214, this goes out:

```rms
create_object VILLAGER
{
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 6
}
```

and this comes in:

```rms
create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 30
  temp_min_distance_group_placement 12
  avoid_forest_zone 2
}
```

**4.** No scout: it would kill lonely villagers in the first minute.

Take out, from line 221:

```rms
create_object SCOUT
{
  number_of_objects 1
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}
```

**5.** In Regicide, a Nomad map may give the king without a castle, and then the extra villagers would have no houses.

Take out, from line 229:

```rms
create_object VILLAGER
{
  number_of_objects             7
  set_place_for_every_player
  min_distance_to_players       6
  max_distance_to_players       6
}
```

**6.** In Regicide, a Nomad map may give the king without a castle. Each player builds his own.

Take out, from line 244:

```rms
create_object CASTLE
{
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    10
}
```

**7.** No jaguars either, for the same reason.

Take out, from line 450:

```rms
create_object JAGUAR
{
  number_of_objects          2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_group_placement 12
  min_distance_to_players    30
  max_distance_to_players    40
}
```

**8.** No wolves either, for the same reason.

Take out, from line 460:

```rms
create_object WOLF
{
  number_of_objects          2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_group_placement 12
  min_distance_to_players    30
  max_distance_to_players    40
}
```

**9.** No jaguars either, for the same reason.

Take out, from line 810:

```rms
create_object JAGUAR
{
  number_of_groups          3
  set_loose_grouping
start_random
percent_chance 75
  number_of_objects 1
percent_chance 25
  number_of_objects 2
end_random

  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 12
  min_distance_to_players    40
  max_distance_to_players    120
}
```

**10.** No wolves either, for the same reason.

Take out, from line 828:

```rms
create_object WOLF
{
  number_of_groups          3
  set_loose_grouping
start_random
percent_chance 75
  number_of_objects 1
percent_chance 25
  number_of_objects 2
end_random

  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 12
  min_distance_to_players    40
  max_distance_to_players    120
}
```

- How far the villagers scatter is my choice: change the 30 and the 12 as you like.
- The mines and the food stay where they were, so a player who builds near his first villagers finds them.

I have read it, not played it.

---

### 221

> **They ask:** Make a 4v4 version of this map, with the allies together. It must stay as it is for other numbers of players. Show me the changes one by one.
>
> > *[Map of 19,584 characters, whole in the lesson itself.]*

**Vitruvius:** Allies now stand side by side. They stand about 24 tiles apart, twice your `base_size` of 12.

Line 11, `random_placement  /* note this is only currently valid entry */`, becomes:

```rms
grouped_by_team  /* note this is only currently valid entry */
```

- `grouped_by_team` works only when "Team Together" is ticked in the lobby. It is ticked unless someone takes it out.

I have read it, not played it.

---

### 222

> **They ask:** Turn this Nomad map back into an ordinary one. The whole script, please.
>
> > *[Map of 7,158 characters, whole in the lesson itself.]*

**Vitruvius:** - The Town Center is back, on the spot where the player begins.
- The villagers stand near it again, and the scout is there.
- `nomad_resources` is gone: nobody has to pay for a Town Center any more.

The whole map, for the usual start:

> *[Map of 7,912 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it.

---

### 223

> **They ask:** Make this map fit for Death Match. Only what changes.
>
> > *[Map of 5,565 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** Around the loose trees: this goes before the first of them.

Line 45, before `create_object PINETREE`, add:

```rms
if DEATH_MATCH
else
```

**2.** And this after the last.

Line 71, after the block of `PINETREE`, add:

```rms
endif
```

**3.** Around the sheep, deer, boar and berries: this goes before the first of them.

Line 122, before `create_object SHEEP`, add:

```rms
if DEATH_MATCH
else
```

**4.** And this after the last.

Line 186, after the block of `FORAGE`, add:

```rms
endif
```

**5.** Around the wolves: this goes before the first of them.

Line 279, before `create_object WOLF`, add:

```rms
if DEATH_MATCH
else
```

**6.** And this after the last.

Line 298, after the block of `WOLF`, add:

```rms
endif
```

- In Death Match everyone starts with 20,000 food and wood. Nobody has time for berries and sheep, and they stand in the way.
- The empty first half is right: when Death Match is chosen, nothing is placed. In every other game the `else` counts, and all stays as it was.

I have read it, not played it.

---

### 224

> **They ask:** Turn this map into a Nomad start, with no Town Center. Show me the changes one by one.
>
> > *[Map of 16,824 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** `nomad_resources` gives each player the price of a Town Center. `ai_info_map_type CUSTOM 1 0 0` tells the computer players that it is a Nomad map.

Line 4, under `<PLAYER_SETUP>`, add:

```rms
nomad_resources
ai_info_map_type CUSTOM 1 0 0
```

**2.** No Town Center: each player builds his own.

Take out, from line 235:

```rms
create_object TOWN_CENTER
{
  set_place_for_every_player
  group_placement_radius 18
  min_distance_to_players 0
  max_distance_to_players 0
}
```

**3.** The villagers start scattered, 12 tiles or more from each other. No number is written, so each civilization gets its own.

From line 243, this goes out:

```rms
create_object VILLAGER
{
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 6
}
```

and this comes in:

```rms
create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 30
  temp_min_distance_group_placement 12
  avoid_forest_zone 2
}
```

**4.** No scout: it would kill lonely villagers in the first minute.

Take out, from line 250:

```rms
create_object SCOUT
{
  number_of_objects 1
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}
```

**5.** In Regicide, a Nomad map may give the king without a castle, and then the extra villagers would have no houses.

Take out, from line 258:

```rms
create_object VILLAGER
{
  number_of_objects             7
  set_place_for_every_player
  min_distance_to_players       6
  max_distance_to_players       6
}
```

**6.** In Regicide, a Nomad map may give the king without a castle. Each player builds his own.

Take out, from line 273:

```rms
create_object CASTLE
{
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    10
}
```

**7.** No wolves either, for the same reason.

Take out, from line 719:

```rms
create_object WOLF
{
  number_of_objects          2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_group_placement 12
  min_distance_to_players    30
  max_distance_to_players    40
}
```

**8.** No wolves either, for the same reason.

Take out, from line 729:

```rms
create_object WOLF
{
  number_of_groups          2
  set_loose_grouping
  number_of_objects 1
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 12
  min_distance_to_players    40
  max_distance_to_players    120
}
```

- How far the villagers scatter is my choice: change the 30 and the 12 as you like.
- The mines and the food stay where they were, so a player who builds near his first villagers finds them.

I have read it, not played it.

---

### 225

> **They ask:** We are eight, in two teams. Change this map for us. Show me the changes one by one.
>
> > *[Map of 12,945 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** Allies now stand side by side. They stand about 18 tiles apart, twice your `base_size` of 9.

Line 6, `random_placement  /* note this is only currently valid entry */`, becomes:

```rms
grouped_by_team  /* note this is only currently valid entry */
```

**2.** 8 relics for eight players, where there were 5.

Line 98, `number_of_objects            5`, becomes:

```rms
number_of_objects 8
```

- How much more for eight is my choice, not a rule.
- `grouped_by_team` works only when "Team Together" is ticked in the lobby. It is ticked unless someone takes it out.

I have read it, not played it.

---

### 226

> **They ask:** Make a Nomad version of this map. The whole script, please.
>
> > *[Map of 6,666 characters, whole in the lesson itself.]*

**Vitruvius:** - `nomad_resources` gives each player the price of a Town Center. `force_nomad_treaty` forbids fighting until all have built one, five minutes at most. `ai_info_map_type CUSTOM 1 0 0` tells the computer players that it is a Nomad map.
- No Town Center: each player builds his own.
- The villagers start scattered, 12 tiles or more from each other. No number is written, so each civilization gets its own.
- No scout: it would kill lonely villagers in the first minute.
- In Regicide, a Nomad map may give the king without a castle, and then the extra villagers would have no houses.
- In Regicide, a Nomad map may give the king without a castle. Each player builds his own.
- No jaguars either, for the same reason.
- No wolves either, for the same reason.

The whole map, for Nomad:

> *[Map of 5,852 characters, whole in the lesson itself.]*

- How far the villagers scatter is my choice: change the 30 and the 12 as you like.
- The mines and the food stay where they were, so a player who builds near his first villagers finds them.

The rest I left as it was. I have read it, not played it.

---

### 227

> **They ask:** We want to play Regicide on this map. Change what is needed. Show me the changes one by one.
>
> > *[Map of 10,561 characters, whole in the lesson itself.]*

**Vitruvius:** It belongs after the block of `SCOUT`, and counts only when Regicide is chosen.

```rms
if REGICIDE
create_object VILLAGER
{
  number_of_objects             7
  set_place_for_every_player
  min_distance_to_players       6
  max_distance_to_players       6
}

create_object KING
{
  set_place_for_every_player
  min_distance_to_players       6
  max_distance_to_players       6
}

create_object CASTLE
{
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    10
}
endif
```

- **The king is the one thing you must not forget:** in Regicide a player without a king has lost at once.
- The castle houses the extra villagers.

I have read it, not played it.

---

### 228

> **They ask:** We play Death Match, and the sheep and berries are only in the way. Change that, but only for Death Match. Only what changes.
>
> > *[Map of 5,827 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** Around the loose trees: this goes before the first of them.

Line 67, before `create_object PALMTREE`, add:

```rms
if DEATH_MATCH
else
```

**2.** And this after the last.

Line 85, after the block of `PALMTREE`, add:

```rms
endif
```

**3.** Around the sheep, deer and berries: this goes before the first of them.

Line 138, before `create_object SHEEP`, add:

```rms
if DEATH_MATCH
else
```

**4.** And this after the last.

Line 182, after the block of `FORAGE`, add:

```rms
endif
```

**5.** Around the shore fish: this goes before the first of them.

Line 210, before `create_object SHORE_FISH`, add:

```rms
if DEATH_MATCH
else
```

**6.** And this after the last.

Line 217, after the block of `SHORE_FISH`, add:

```rms
endif
```

**7.** Around the sheep and deer: this goes before the first of them.

Line 249, before `create_object SHEEP`, add:

```rms
if DEATH_MATCH
else
```

**8.** And this after the last.

Line 272, after the block of `DEER`, add:

```rms
endif
```

**9.** Around the berries and wolves: this goes before the first of them.

Line 300, before `create_object FORAGE`, add:

```rms
if DEATH_MATCH
else
```

**10.** And this after the last.

Line 322, after the block of `WOLF`, add:

```rms
endif
```

- In Death Match everyone starts with 20,000 food and wood. Nobody has time for berries and sheep, and they stand in the way.
- The empty first half is right: when Death Match is chosen, nothing is placed. In every other game the `else` counts, and all stays as it was.

I have read it, not played it.

---

### 229

> **They ask:** This map has no king. Add what Regicide needs. Only what changes.
>
> > *[Map of 16,978 characters, whole in the lesson itself.]*

**Vitruvius:** It belongs after the block of `SCOUT`, and counts only when Regicide is chosen.

```rms
if REGICIDE
create_object VILLAGER
{
  number_of_objects             7
  set_place_for_every_player
  min_distance_to_players       6
  max_distance_to_players       6
}

create_object KING
{
  set_place_for_every_player
  min_distance_to_players       6
  max_distance_to_players       6
}

create_object CASTLE
{
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    12
}
endif
```

- **The king is the one thing you must not forget:** in Regicide a player without a king has lost at once.
- The castle houses the extra villagers.

I have read it, not played it.

---

### 230

> **They ask:** Turn this Nomad map back into an ordinary one. The whole script, please.
>
> > *[Map of 14,539 characters, whole in the lesson itself.]*

**Vitruvius:** - The Town Center is back, on the spot where the player begins.
- The villagers stand near it again, and the scout is there.
- `nomad_resources` is gone: nobody has to pay for a Town Center any more.

The whole map, for the usual start:

> *[Map of 15,978 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it.

---

### 231

> **They ask:** Make a 4v4 version of this map, with the allies together. Tell me what to change, I do it by hand.
>
> > *[Map of 15,860 characters, whole in the lesson itself.]*

**Vitruvius:** Allies now stand side by side. They stand about 16 tiles apart, twice your `base_size` of 8.

Line 15, `random_placement`, becomes:

```rms
grouped_by_team
```

- `grouped_by_team` works only when "Team Together" is ticked in the lobby. It is ticked unless someone takes it out.

I have read it, not played it.

---

### 232

> **They ask:** This map has no king. Add what Regicide needs. Only what changes.
>
> > *[Map of 8,338 characters, whole in the lesson itself.]*

**Vitruvius:** It belongs after the block of `SCOUT`, and counts only when Regicide is chosen.

```rms
if REGICIDE
create_object VILLAGER
{
  number_of_objects             7
  set_place_for_every_player
  min_distance_to_players       6
  max_distance_to_players       6
}

create_object KING
{
  set_place_for_every_player
  min_distance_to_players       6
  max_distance_to_players       6
}

create_object CASTLE
{
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    10
}

endif
```

- **The king is the one thing you must not forget:** in Regicide a player without a king has lost at once.
- The castle houses the extra villagers.

I have read it, not played it.

---

### 233

> **They ask:** This is a Nomad map. Give me a version with the usual start: Town Center, villagers, scout. Give me the whole file.
>
> > *[Map of 7,160 characters, whole in the lesson itself.]*

**Vitruvius:** - The Town Center is back, on the spot where the player begins.
- The villagers stand near it again, and the scout is there.
- `nomad_resources` is gone: nobody has to pay for a Town Center any more.
- So is `force_nomad_treaty`.

The whole map, for the usual start:

> *[Map of 7,703 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it.

---

### 234

> **They ask:** Make a 1v1 version of this map, as fair as you can. Show me the changes one by one.
>
> > *[Map of 6,025 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** Both players at 36 percent of the map from the middle, with no play. So neither of them begins nearer to it.

Line 23, inside `create_player_lands`, right after its `{`, add:

```rms
  circle_radius 36 0
```

**2.** The gold could lie 16 to 28 tiles away, so one player could be 12 tiles worse off. Now it is 16 to 22.

Line 267, `max_distance_to_players 28`, becomes:

```rms
max_distance_to_players 22
```

- The 6 tiles of play are my choice. Less is fairer, but if woods or water fill that ring, a mine may find no place.
- Make ten maps and compare the two sides. That tells you more than any rule.

I have read it, not played it.

---

### 235

> **They ask:** Make a 1v1 version of this map, as fair as you can. It must stay as it is for other numbers of players. Show me the changes one by one.
>
> > *[Map of 14,625 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** Both players at 32 percent of the map from the middle, with no play. So neither of them begins nearer to it.

Line 15, inside `create_player_lands`, right after its `{`, add:

```rms
  if 2_PLAYER_GAME
    circle_radius 32 0
  endif
```

**2.** The gold could lie 25 to 35 tiles away, so one player could be 10 tiles worse off. Now it is 25 to 31.

Line 234, `max_distance_to_players    35`, becomes:

```rms
if 2_PLAYER_GAME
    max_distance_to_players 31
  else
    max_distance_to_players    35
  endif
```

**3.** The deer could lie 14 to 30 tiles away, so one player could be 16 tiles worse off. Now it is 14 to 20.

Line 302, `max_distance_to_players    30`, becomes:

```rms
if 2_PLAYER_GAME
    max_distance_to_players 20
  else
    max_distance_to_players    30
  endif
```

- For three players and more, everything is as before.
- The 6 tiles of play are my choice. Less is fairer, but if woods or water fill that ring, a mine may find no place.
- Make ten maps and compare the two sides. That tells you more than any rule.

I have read it, not played it.

---

### 236

> **They ask:** Make a Nomad version of this map. Only what changes.
>
> > *[Map of 17,933 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** `nomad_resources` gives each player the price of a Town Center. `ai_info_map_type CUSTOM 1 0 0` tells the computer players that it is a Nomad map.

Line 8, under `<PLAYER_SETUP>`, add:

```rms
nomad_resources
ai_info_map_type CUSTOM 1 0 0
```

**2.** No Town Center: each player builds his own.

Take out, from line 457:

```rms
create_object TOWN_CENTER
{
  set_place_for_every_player
  group_placement_radius      18
  min_distance_to_players      0
  max_distance_to_players      0
}
```

**3.** The villagers start scattered, 12 tiles or more from each other. No number is written, so each civilization gets its own.

From line 465, this goes out:

```rms
create_object VILLAGER
{
  set_place_for_every_player
  min_distance_to_players      6
  max_distance_to_players      6
}
```

and this comes in:

```rms
create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 30
  temp_min_distance_group_placement 12
  avoid_forest_zone 2
}
```

**4.** No scout: it would kill lonely villagers in the first minute.

Take out, from line 472:

```rms
create_object SCOUT
{
  number_of_objects        1
  set_place_for_every_player
  min_distance_to_players      7
  max_distance_to_players      9
}
```

- How far the villagers scatter is my choice: change the 30 and the 12 as you like.
- The mines and the food stay where they were, so a player who builds near his first villagers finds them.

I have read it, not played it.

---

### 237

> **They ask:** Make a Nomad version of this map. Show me the changes one by one.
>
> > *[Map of 15,808 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** `nomad_resources` gives each player the price of a Town Center.

Line 11, under `<PLAYER_SETUP>`, add:

```rms
nomad_resources
```

**2.** The second word after the map type tells the computer players that this is a Nomad map. It must be 1.

Line 14, `ai_info_map_type ARENA 0 0 0`, becomes:

```rms
ai_info_map_type ARENA 1 0 0
```

**3.** No Town Center: each player builds his own.

Take out, from line 180:

```rms
create_object TOWN_CENTER {
  set_place_for_every_player
  max_distance_to_players 0
}
```

**4.** The villagers start scattered, 12 tiles or more from each other. No number is written, so each civilization gets its own.

From line 184, this goes out:

```rms
create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 5
  max_distance_to_players 7
  set_circular_placement
  min_distance_group_placement 1
}
```

and this comes in:

```rms
create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 30
  temp_min_distance_group_placement 12
  avoid_forest_zone 2
}
```

**5.** No scout: it would kill lonely villagers in the first minute.

Take out, from line 262:

```rms
create_object SCOUT {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
  set_circular_placement
  min_distance_group_placement 1
}
```

**6.** In Regicide, a Nomad map may give the king without a castle, and then the extra villagers would have no houses.

Take out, from line 278:

```rms
create_object VILLAGER {
    number_of_objects 7
    set_place_for_every_player
    min_distance_to_players 6
    max_distance_to_players 8
    set_circular_placement
  }
```

**7.** In Regicide, a Nomad map may give the king without a castle. Each player builds his own.

Take out, from line 285:

```rms
create_object CASTLE {
    set_place_for_every_player
    max_distance_to_players 11
    set_circular_placement
    min_distance_group_placement 2
    find_closest_to_map_center
  }
```

**8.** No wolves either, for the same reason.

Take out, from line 612:

```rms
create_object WOLF {
  number_of_objects 1
  set_scaling_to_player_number
  set_gaia_object_only
  min_distance_group_placement 1
  temp_min_distance_group_placement 12
  avoid_forest_zone 2
  min_distance_to_players 35
  set_circular_placement
}
```

**9.** No wolves either, for the same reason.

Take out, from line 623:

```rms
create_object WOLF {
  number_of_groups 1
  start_random
    percent_chance 75  number_of_objects 1
    percent_chance 25  number_of_objects 2
  end_random
  set_loose_grouping
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 1
  temp_min_distance_group_placement 12
  avoid_forest_zone 2
  min_distance_to_players 40
  set_circular_placement
}
```

- How far the villagers scatter is my choice: change the 30 and the 12 as you like.
- The mines and the food stay where they were, so a player who builds near his first villagers finds them.

I have read it, not played it.

---

### 238

> **They ask:** Make a 1v1 version of this map, as fair as you can. Give me the whole file.
>
> > *[Map of 5,395 characters, whole in the lesson itself.]*

**Vitruvius:** - Both players at 34 percent of the map from the middle, with no play. So neither of them begins nearer to it.

The whole map, for duel:

> *[Map of 5,416 characters, whole in the lesson itself.]*

- The mines at home were close enough already, so I left them.
- Make ten maps and compare the two sides. That tells you more than any rule.

The rest I left as it was. I have read it, not played it.

---

### 239

> **They ask:** Make a 1v1 version of this map, as fair as you can. Show me the changes one by one.
>
> > *[Map of 17,247 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** Both players at 36 percent of the map from the middle, with no play. So neither of them begins nearer to it.

Line 35, inside `create_player_lands`, right after its `{`, add:

```rms
  circle_radius 36 0
```

**2.** The deer could lie 14 to 30 tiles away, so one player could be 16 tiles worse off. Now it is 14 to 20.

Line 311, `max_distance_to_players 30`, becomes:

```rms
max_distance_to_players 20
```

**3.** The gold could lie 25 to 35 tiles away, so one player could be 10 tiles worse off. Now it is 25 to 31.

Line 380, `max_distance_to_players       35`, becomes:

```rms
max_distance_to_players 31
```

- The 6 tiles of play are my choice. Less is fairer, but if woods or water fill that ring, a mine may find no place.
- Make ten maps and compare the two sides. That tells you more than any rule.

I have read it, not played it.

---

### 240

> **They ask:** Make a 1v1 version of this map, as fair as you can. It must stay as it is for other numbers of players. Only what changes.
>
> > *[Map of 19,584 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** Both players at 34 percent of the map from the middle, with no play. So neither of them begins nearer to it.

Line 54, inside `create_player_lands`, right after its `{`, add:

```rms
  if 2_PLAYER_GAME
    circle_radius 34 0
  endif
```

**2.** The gold could lie 25 to 35 tiles away, so one player could be 10 tiles worse off. Now it is 25 to 31.

Line 333, `max_distance_to_players    35`, becomes:

```rms
if 2_PLAYER_GAME
    max_distance_to_players 31
  else
    max_distance_to_players    35
  endif
```

**3.** The deer could lie 14 to 30 tiles away, so one player could be 16 tiles worse off. Now it is 14 to 20.

Line 421, `max_distance_to_players    30`, becomes:

```rms
if 2_PLAYER_GAME
    max_distance_to_players 20
  else
    max_distance_to_players    30
  endif
```

- For three players and more, everything is as before.
- The 6 tiles of play are my choice. Less is fairer, but if woods or water fill that ring, a mine may find no place.
- Make ten maps and compare the two sides. That tells you more than any rule.

I have read it, not played it.

---

### 241

> **They ask:** Make this map fit for Death Match. Tell me what to change, I do it by hand.
>
> > *[Map of 5,485 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** Around the loose trees: this goes before the first of them.

Line 257, before `create_object JUNGLETREE`, add:

```rms
if DEATH_MATCH
else
```

**2.** And this after the last.

Line 275, after the block of `OAKTREE`, add:

```rms
endif
```

**3.** Around the sheep, berries, boar and deer: this goes before the first of them.

Line 305, before `create_object SHEEP`, add:

```rms
if DEATH_MATCH
else
```

**4.** And this after the last.

Line 357, after the block of `DEER`, add:

```rms
endif
```

- In Death Match everyone starts with 20,000 food and wood. Nobody has time for berries and sheep, and they stand in the way.
- The empty first half is right: when Death Match is chosen, nothing is placed. In every other game the `else` counts, and all stays as it was.

I have read it, not played it.

---

[Next page](variants_v1_06.md)
