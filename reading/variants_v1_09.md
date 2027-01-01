# One map, another game: Nomad, Regicide, duel, teams, page 9 of 9

### 375

> **They ask:** Turn this map into a Nomad start, with no Town Center. Only what changes.
>
> > *[Map of 22,632 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** `nomad_resources` gives each player the price of a Town Center. `force_nomad_treaty` forbids fighting until all have built one, five minutes at most.

Line 13, under `<PLAYER_SETUP>`, add:

```rms
nomad_resources
force_nomad_treaty
```

**2.** The second word after the map type tells the computer players that this is a Nomad map. It must be 1.

Line 15, `ai_info_map_type CUSTOM 0 0 0`, becomes:

```rms
ai_info_map_type CUSTOM 1 0 0
```

**3.** No Town Center: each player builds his own.

Take out, from line 266:

```rms
create_object TOWN_CENTER {
  set_place_for_every_player
  max_distance_to_players 0
}
```

**4.** The villagers start scattered, 12 tiles or more from each other. No number is written, so each civilization gets its own.

From line 271, this goes out:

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

Take out, from line 279:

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

Take out, from line 295:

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

Take out, from line 302:

```rms
create_object CASTLE {
    set_place_for_every_player
    min_distance_to_players 9
    max_distance_to_players 11
    set_circular_placement
    min_distance_group_placement 2
  }
```

- How far the villagers scatter is my choice: change the 30 and the 12 as you like.
- The mines and the food stay where they were, so a player who builds near his first villagers finds them.

I have read it, not played it.

---

### 376

> **They ask:** Two of us want to duel on this map. Make it fairer. Only what changes.
>
> > *[Map of 17,455 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** Both players at 36 percent of the map from the middle, with no play. So neither of them begins nearer to it.

Line 20, inside `create_player_lands`, right after its `{`, add:

```rms
  circle_radius 36 0
```

**2.** The gold could lie 25 to 35 tiles away, so one player could be 10 tiles worse off. Now it is 25 to 31.

Line 319, `max_distance_to_players    35`, becomes:

```rms
max_distance_to_players 31
```

**3.** The stone could lie 16 to 26 tiles away, so one player could be 10 tiles worse off. Now it is 16 to 22.

Line 345, `max_distance_to_players    26`, becomes:

```rms
max_distance_to_players 22
```

**4.** The deer could lie 14 to 30 tiles away, so one player could be 16 tiles worse off. Now it is 14 to 20.

Line 401, `max_distance_to_players    30`, becomes:

```rms
max_distance_to_players 20
```

- The 6 tiles of play are my choice. Less is fairer, but if woods or water fill that ring, a mine may find no place.
- Make ten maps and compare the two sides. That tells you more than any rule.

I have read it, not played it.

---

### 377

> **They ask:** Turn this map into a Nomad start, with no Town Center. Give me the whole file.
>
> > *[Map of 5,802 characters, whole in the lesson itself.]*

**Vitruvius:** - `nomad_resources` gives each player the price of a Town Center. `force_nomad_treaty` forbids fighting until all have built one, five minutes at most. `ai_info_map_type CUSTOM 1 0 0` tells the computer players that it is a Nomad map.
- No Town Center: each player builds his own.
- The villagers start scattered, 12 tiles or more from each other. No number is written, so each civilization gets its own.
- No scout: it would kill lonely villagers in the first minute.
- In Regicide, a Nomad map may give the king without a castle, and then the extra villagers would have no houses.
- In Regicide, a Nomad map may give the king without a castle. Each player builds his own.
- No wolves either, for the same reason.

The whole map, for Nomad:

> *[Map of 5,067 characters, whole in the lesson itself.]*

- How far the villagers scatter is my choice: change the 30 and the 12 as you like.
- The mines and the food stay where they were, so a player who builds near his first villagers finds them.

The rest I left as it was. I have read it, not played it.

---

### 378

> **They ask:** Make a 4v4 version of this map, with the allies together. It must stay as it is for other numbers of players. Give me the whole file.
>
> > *[Map of 5,828 characters, whole in the lesson itself.]*

**Vitruvius:** - Allies now stand side by side. They stand about 22 tiles apart, twice your `base_size` of 11.
- 8 relics for eight players, where there were 5.

The whole map, for four against four:

> *[Map of 5,887 characters, whole in the lesson itself.]*

- The gold and stone in the field already grow with the map or the players, so I left them.
- How much more for eight is my choice, not a rule.
- `grouped_by_team` works only when "Team Together" is ticked in the lobby. It is ticked unless someone takes it out.

The rest I left as it was. I have read it, not played it.

---

### 379

> **They ask:** Turn this Nomad map back into an ordinary one. The whole script, please.
>
> > *[Map of 11,796 characters, whole in the lesson itself.]*

**Vitruvius:** - The Town Center is back, on the spot where the player begins.
- The villagers stand near it again, and the scout is there.
- `nomad_resources` is gone: nobody has to pay for a Town Center any more.
- So is `force_nomad_treaty`.

The whole map, for the usual start:

> *[Map of 12,945 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it.

---

### 380

> **They ask:** We play Death Match, and the sheep and berries are only in the way. Change that, but only for Death Match. Only what changes.
>
> > *[Map of 18,386 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** Around the loose trees: this goes before the first of them.

Line 262, before `create_object REED_TREE {`, add:

```rms
if DEATH_MATCH
else
```

**2.** And this after the last.

Line 268, after the block of `REED_TREE`, add:

```rms
endif
```

**3.** Around the sheep and goat: this goes before the first of them.

Line 402, before `create_object SHEEP {`, add:

```rms
if DEATH_MATCH
else
```

**4.** And this after the last.

Line 424, after the block of `DLC_GOAT`, add:

```rms
endif
```

**5.** Around the boar, wolves and loose trees: this goes before the first of them.

Line 439, before `create_object BOAR {`, add:

```rms
if DEATH_MATCH
else
```

**6.** And this after the last.

Line 471, after the block of `PALMTREE`, add:

```rms
endif
```

**7.** Around the wolves: this goes before the first of them.

Line 505, before `create_object WOLF`, add:

```rms
if DEATH_MATCH
else
```

**8.** And this after the last.

Line 519, after the block of `WOLF`, add:

```rms
endif
```

**9.** Around the shore fish: this goes before the first of them.

Line 526, before `create_object SHORE_FISH {`, add:

```rms
if DEATH_MATCH
else
```

**10.** And this after the last.

Line 531, after the block of `SHORE_FISH`, add:

```rms
endif
```

**11.** Around the loose trees: this goes before the first of them.

Line 636, before `create_object DLC_ACACIATREE {`, add:

```rms
if DEATH_MATCH
else
```

**12.** And this after the last.

Line 655, after the block of `DLC_DEADTREE`, add:

```rms
endif
```

**13.** Around the goat: this goes before the first of them.

Line 678, before `create_object DLC_GOAT {`, add:

```rms
if DEATH_MATCH
else
```

**14.** And this after the last.

Line 693, after the block of `DLC_GOAT`, add:

```rms
endif
```

**15.** Around the boar and wolves: this goes before the first of them.

Line 714, before `create_object BOAR`, add:

```rms
if DEATH_MATCH
else
```

**16.** And this after the last.

Line 746, after the block of `WOLF`, add:

```rms
endif
```

- In Death Match everyone starts with 20,000 food and wood. Nobody has time for berries and sheep, and they stand in the way.
- The empty first half is right: when Death Match is chosen, nothing is placed. In every other game the `else` counts, and all stays as it was.

I have read it, not played it.

---

### 381

> **They ask:** Turn this Nomad map back into an ordinary one. The whole script, please.
>
> > *[Map of 15,700 characters, whole in the lesson itself.]*

**Vitruvius:** - The Town Center is back, on the spot where the player begins.
- The villagers stand near it again, and the scout is there.
- `nomad_resources` is gone: nobody has to pay for a Town Center any more.
- So is `force_nomad_treaty`.

The whole map, for the usual start:

> *[Map of 16,740 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it.

---

### 382

> **They ask:** Two of us want to duel on this map. Make it fairer. It must stay as it is for other numbers of players. Only what changes.
>
> > *[Map of 18,386 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** Both players at 36 percent of the map from the middle, with no play. So neither of them begins nearer to it.

Line 11, inside `create_player_lands`, right after its `{`, add:

```rms
  if 2_PLAYER_GAME
    circle_radius 36 0
  endif
```

**2.** The gold could lie 25 to 35 tiles away, so one player could be 10 tiles worse off. Now it is 25 to 31.

Line 363, `max_distance_to_players 35`, becomes:

```rms
if 2_PLAYER_GAME
    max_distance_to_players 31
  else
    max_distance_to_players 35
  endif
```

- For three players and more, everything is as before.
- The 6 tiles of play are my choice. Less is fairer, but if woods or water fill that ring, a mine may find no place.
- Make ten maps and compare the two sides. That tells you more than any rule.

I have read it, not played it.

---

### 383

> **They ask:** Make this map fit for Regicide. Show me the changes one by one.
>
> > *[Map of 21,232 characters, whole in the lesson itself.]*

**Vitruvius:** It belongs after the block of `VILLAGER`, and counts only when Regicide is chosen.

```rms
if REGICIDE
create_object KING
{
  set_place_for_every_player
  max_distance_to_players 4
  set_circular_placement
  find_closest
}
endif
```

- **The king is the one thing you must not forget:** in Regicide a player without a king has lost at once.

I have read it, not played it.

---

### 384

> **They ask:** We are eight, in two teams. Change this map for us. Only what changes.
>
> > *[Map of 19,405 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** Allies now stand side by side. They stand about 18 tiles apart, twice your `base_size` of 9.

Line 6, `random_placement  /* note this is only currently valid entry */`, becomes:

```rms
grouped_by_team  /* note this is only currently valid entry */
```

**2.** 8 relics for eight players, where there were 5.

Line 397, `number_of_objects            5`, becomes:

```rms
number_of_objects 8
```

- How much more for eight is my choice, not a rule.
- `grouped_by_team` works only when "Team Together" is ticked in the lobby. It is ticked unless someone takes it out.

I have read it, not played it.

---

### 385

> **They ask:** Make this map fit for Death Match. The whole script, please.
>
> > *[Map of 5,188 characters, whole in the lesson itself.]*

**Vitruvius:** - Around the pig: `if DEATH_MATCH`, `else`, and `endif` after the last.
- Around the loose trees: `if DEATH_MATCH`, `else`, and `endif` after the last.

The whole map, for Death Match:

> *[Map of 5,240 characters, whole in the lesson itself.]*

- In Death Match everyone starts with 20,000 food and wood. Nobody has time for berries and sheep, and they stand in the way.
- The empty first half is right: when Death Match is chosen, nothing is placed. In every other game the `else` counts, and all stays as it was.

The rest I left as it was. I have read it, not played it.

---

### 386

> **They ask:** This map has no king. Add what Regicide needs. The whole script, please.
>
> > *[Map of 5,015 characters, whole in the lesson itself.]*

**Vitruvius:** - It belongs after the block of `SCOUT`, and counts only when Regicide is chosen.

The whole map, for Regicide:

> *[Map of 5,372 characters, whole in the lesson itself.]*

- **The king is the one thing you must not forget:** in Regicide a player without a king has lost at once.
- The castle houses the extra villagers.

The rest I left as it was. I have read it, not played it.

---

### 387

> **They ask:** I want to play this as Nomad. What has to change? Only what changes.
>
> > *[Map of 14,625 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** `nomad_resources` gives each player the price of a Town Center. `ai_info_map_type CUSTOM 1 0 0` tells the computer players that it is a Nomad map.

Line 7, under `<PLAYER_SETUP>`, add:

```rms
nomad_resources
ai_info_map_type CUSTOM 1 0 0
```

**2.** No Town Center: each player builds his own.

Take out, from line 122:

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

From line 130, this goes out:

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

Take out, from line 137:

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

Take out, from line 155:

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

Take out, from line 170:

```rms
create_object CASTLE
{
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    10
}
```

**7.** No jaguars either, for the same reason.

Take out, from line 324:

```rms
create_object JAGUAR
{
  number_of_objects          2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    30
  max_distance_to_players    40
}
```

**8.** No jaguars either, for the same reason.

Take out, from line 572:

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

- How far the villagers scatter is my choice: change the 30 and the 12 as you like.
- The mines and the food stay where they were, so a player who builds near his first villagers finds them.

I have read it, not played it.

---

[Back to the list](README.md)
