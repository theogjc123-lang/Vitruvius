# One map, another game: Nomad, Regicide, duel, teams, page 7 of 9

### 284

> **They ask:** Two of us want to duel on this map. Make it fairer. It must stay as it is for other numbers of players. Only what changes.
>
> > *[Map of 5,802 characters, whole in the lesson itself.]*

**Vitruvius:** Both players at 36 percent of the map from the middle, with no play. So neither of them begins nearer to it.

Line 14, inside `create_player_lands`, right after its `{`, add:

```rms
  if 2_PLAYER_GAME
    circle_radius 36 0
  endif
```

- For three players and more, everything is as before.
- The mines at home were close enough already, so I left them.
- Make ten maps and compare the two sides. That tells you more than any rule.

I have read it, not played it.

---

### 285

> **They ask:** I want to play this as Nomad. What has to change? The whole script, please.
>
> > *[Map of 6,595 characters, whole in the lesson itself.]*

**Vitruvius:** - `nomad_resources` gives each player the price of a Town Center. `ai_info_map_type CUSTOM 1 0 0` tells the computer players that it is a Nomad map.
- No Town Center: each player builds his own.
- The villagers start scattered, 12 tiles or more from each other. No number is written, so each civilization gets its own.
- No scout: it would kill lonely villagers in the first minute.

The whole map, for Nomad:

> *[Map of 6,385 characters, whole in the lesson itself.]*

- How far the villagers scatter is my choice: change the 30 and the 12 as you like.
- The mines and the food stay where they were, so a player who builds near his first villagers finds them.

The rest I left as it was. I have read it, not played it.

---

### 286

> **They ask:** This map has no king. Add what Regicide needs. Only what changes.
>
> > *[Map of 23,217 characters, whole in the lesson itself.]*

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

### 287

> **They ask:** Make this map fit for Death Match. Tell me what to change, I do it by hand.
>
> > *[Map of 15,455 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** Around the loose trees: this goes before the first of them.

Line 224, before `create_object REED_TREE {`, add:

```rms
if DEATH_MATCH
else
```

**2.** And this after the last.

Line 230, after the block of `REED_TREE`, add:

```rms
endif
```

**3.** Around the berries: this goes before the first of them.

Line 295, before `create_object FORAGE {`, add:

```rms
if DEATH_MATCH
else
```

**4.** And this after the last.

Line 307, after the block of `FORAGE`, add:

```rms
endif
```

**5.** Around the turkeys: this goes before the first of them.

Line 382, before `create_object TURKEY {`, add:

```rms
if DEATH_MATCH
else
```

**6.** And this after the last.

Line 390, after the block of `TURKEY`, add:

```rms
endif
```

**7.** Around the turkeys and loose trees: this goes before the first of them.

Line 406, before `create_object TURKEY {`, add:

```rms
if DEATH_MATCH
else
```

**8.** And this after the last.

Line 439, after the block of `PALMTREE`, add:

```rms
endif
```

**9.** Around the berries and deer: this goes before the first of them.

Line 544, before `create_object FORAGE {`, add:

```rms
if DEATH_MATCH
else
```

**10.** And this after the last.

Line 569, after the block of `DEER`, add:

```rms
endif
```

**11.** Around the shore fish: this goes before the first of them.

Line 587, before `create_object SHORE_FISH {`, add:

```rms
if DEATH_MATCH
else
```

**12.** And this after the last.

Line 593, after the block of `SHORE_FISH`, add:

```rms
endif
```

**13.** Around the loose trees: this goes before the first of them.

Line 622, before `create_object PALMTREE {`, add:

```rms
if DEATH_MATCH
else
```

**14.** And this after the last.

Line 654, after the block of `DLC_MANGROVE_TREE`, add:

```rms
endif
```

- In Death Match everyone starts with 20,000 food and wood. Nobody has time for berries and sheep, and they stand in the way.
- The empty first half is right: when Death Match is chosen, nothing is placed. In every other game the `else` counts, and all stays as it was.

I have read it, not played it.

---

### 288

> **They ask:** Two of us want to duel on this map. Make it fairer. Show me the changes one by one.
>
> > *[Map of 16,543 characters, whole in the lesson itself.]*

**Vitruvius:** Both players at 32 percent of the map from the middle, with no play. So neither of them begins nearer to it.

Line 53, inside `create_player_lands`, right after its `{`, add:

```rms
  circle_radius 32 0
```

- The mines at home were close enough already, so I left them.
- Make ten maps and compare the two sides. That tells you more than any rule.

I have read it, not played it.

---

### 289

> **They ask:** Make a 4v4 version of this map, with the allies together. Only what changes.
>
> > *[Map of 6,025 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** Allies now stand side by side. They stand about 18 tiles apart, twice your `base_size` of 9.

Line 6, `random_placement`, becomes:

```rms
grouped_by_team
```

**2.** 8 relics for eight players, where there were 5.

Line 305, `number_of_objects 5`, becomes:

```rms
number_of_objects 8
```

- How much more for eight is my choice, not a rule.
- `grouped_by_team` works only when "Team Together" is ticked in the lobby. It is ticked unless someone takes it out.

I have read it, not played it.

---

### 290

> **They ask:** We are eight, in two teams. Change this map for us. Only what changes.
>
> > *[Map of 5,395 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** Allies now stand side by side. They stand about 26 tiles apart, twice your `base_size` of 13.

Line 7, `random_placement`, becomes:

```rms
grouped_by_team
```

**2.** 4 relics for eight players, where there were 1.

Line 240, `number_of_objects 1`, becomes:

```rms
number_of_objects 4
```

- The gold and stone in the field already grow with the map or the players, so I left them.
- How much more for eight is my choice, not a rule.
- `grouped_by_team` works only when "Team Together" is ticked in the lobby. It is ticked unless someone takes it out.

I have read it, not played it.

---

### 291

> **They ask:** I want to play this as Nomad. What has to change? Only what changes.
>
> > *[Map of 10,211 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** `nomad_resources` gives each player the price of a Town Center. `force_nomad_treaty` forbids fighting until all have built one, five minutes at most. `ai_info_map_type CUSTOM 1 0 0` tells the computer players that it is a Nomad map.

Line 4, under `<PLAYER_SETUP>`, add:

```rms
nomad_resources
force_nomad_treaty
ai_info_map_type CUSTOM 1 0 0
```

**2.** No Town Center: each player builds his own.

Take out, from line 81:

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

From line 89, this goes out:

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

Take out, from line 96:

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

Take out, from line 104:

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

Take out, from line 119:

```rms
create_object CASTLE
{
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    10
}
```

- How far the villagers scatter is my choice: change the 30 and the 12 as you like.
- The mines and the food stay where they were, so a player who builds near his first villagers finds them.

I have read it, not played it.

---

### 292

> **They ask:** We are eight, in two teams. Change this map for us. Tell me what to change, I do it by hand.
>
> > *[Map of 16,689 characters, whole in the lesson itself.]*

**Vitruvius:** Allies now stand side by side. They stand about 24 tiles apart, twice your `base_size` of 12.

Line 6, `random_placement`, becomes:

```rms
grouped_by_team
```

- `grouped_by_team` works only when "Team Together" is ticked in the lobby. It is ticked unless someone takes it out.

I have read it, not played it.

---

### 293

> **They ask:** Make this map fit for Regicide. Show me the changes one by one.
>
> > *[Map of 18,269 characters, whole in the lesson itself.]*

**Vitruvius:** It belongs after the block of `SCOUT`, and counts only when Regicide is chosen.

```rms
if REGICIDE
  create_object KING {
    set_place_for_every_player
    min_distance_to_players 6
    set_circular_placement
    find_closest
    min_distance_group_placement 1
  }
  create_object VILLAGER {
    number_of_objects 7
    set_place_for_every_player
    min_distance_to_players 6
    max_distance_to_players 8
    set_circular_placement
  }
  create_object CASTLE {
    set_place_for_every_player
    min_distance_to_players 9
    max_distance_to_players 11
    set_circular_placement
    min_distance_group_placement 2
  }
endif
```

- **The king is the one thing you must not forget:** in Regicide a player without a king has lost at once.
- The castle houses the extra villagers.

I have read it, not played it.

---

### 294

> **They ask:** Turn this map into a Nomad start, with no Town Center. Tell me what to change, I do it by hand.
>
> > *[Map of 6,385 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** `nomad_resources` gives each player the price of a Town Center. `ai_info_map_type CUSTOM 1 0 0` tells the computer players that it is a Nomad map.

Line 8, under `<PLAYER_SETUP>`, add:

```rms
nomad_resources
ai_info_map_type CUSTOM 1 0 0
```

**2.** No Town Center: each player builds his own.

Take out, from line 140:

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

From line 148, this goes out:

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

Take out, from line 155:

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

Take out, from line 165:

```rms
create_object VILLAGER
{
number_of_objects 7
set_place_for_every_player
min_distance_to_players 6
max_distance_to_players 7
}
```

**6.** In Regicide, a Nomad map may give the king without a castle. Each player builds his own.

Take out, from line 180:

```rms
create_object CASTLE
{
set_place_for_every_player
min_distance_to_players 10
max_distance_to_players 11
}
```

- How far the villagers scatter is my choice: change the 30 and the 12 as you like.
- The mines and the food stay where they were, so a player who builds near his first villagers finds them.

I have read it, not played it.

---

### 295

> **They ask:** Make this map fit for Death Match. The whole script, please.
>
> > *[Map of 5,828 characters, whole in the lesson itself.]*

**Vitruvius:** - Around the loose trees: `if DEATH_MATCH`, `else`, and `endif` after the last.
- Around the sheep, deer, boar, shore fish and berries: `if DEATH_MATCH`, `else`, and `endif` after the last.
- Around the shore fish: `if DEATH_MATCH`, `else`, and `endif` after the last.

The whole map, for Death Match:

> *[Map of 5,906 characters, whole in the lesson itself.]*

- In Death Match everyone starts with 20,000 food and wood. Nobody has time for berries and sheep, and they stand in the way.
- The empty first half is right: when Death Match is chosen, nothing is placed. In every other game the `else` counts, and all stays as it was.

The rest I left as it was. I have read it, not played it.

---

### 296

> **They ask:** Make this map fit for Regicide. Only what changes.
>
> > *[Map of 12,269 characters, whole in the lesson itself.]*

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

### 297

> **They ask:** Make this map fit for Regicide. Tell me what to change, I do it by hand.
>
> > *[Map of 19,006 characters, whole in the lesson itself.]*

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

### 298

> **They ask:** Turn this map into a Nomad start, with no Town Center. Tell me what to change, I do it by hand.
>
> > *[Map of 12,945 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** `nomad_resources` gives each player the price of a Town Center. `ai_info_map_type CUSTOM 1 0 0` tells the computer players that it is a Nomad map.

Line 5, under `<PLAYER_SETUP>`, add:

```rms
nomad_resources
ai_info_map_type CUSTOM 1 0 0
```

**2.** No Town Center: each player builds his own.

Take out, from line 73:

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

From line 81, this goes out:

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

Take out, from line 88:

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

Take out, from line 107:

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

Take out, from line 122:

```rms
create_object CASTLE
{
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    10
}
```

**7.** No jaguars either, for the same reason.

Take out, from line 260:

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

**8.** No wolves either, for the same reason.

Take out, from line 269:

```rms
create_object WOLF
{
  number_of_objects          2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    30
  max_distance_to_players    40
}
```

**9.** No wolves either, for the same reason.

Take out, from line 518:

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

### 299

> **They ask:** We play Death Match, and the sheep and berries are only in the way. Change that, but only for Death Match. Show me the changes one by one.
>
> > *[Map of 14,850 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** Around the loose trees: this goes before the first of them.

Line 184, before `create_object REED_TREE {`, add:

```rms
if DEATH_MATCH
else
```

**2.** And this after the last.

Line 190, after the block of `REED_TREE`, add:

```rms
endif
```

**3.** Around the loose trees: this goes before the first of them.

Line 307, before `create_object DLC_DRAGONTREE {`, add:

```rms
if DEATH_MATCH
else
```

**4.** And this after the last.

Line 324, after the block of `DLC_DRAGONTREE`, add:

```rms
endif
```

**5.** Around the pig and sheep: this goes before the first of them.

Line 420, before `create_object DLC_PIG {`, add:

```rms
if DEATH_MATCH
else
```

**6.** And this after the last.

Line 453, after the block of `SHEEP`, add:

```rms
endif
```

**7.** Around the boar: this goes before the first of them.

Line 485, before `create_object BOAR {`, add:

```rms
if DEATH_MATCH
else
```

**8.** And this after the last.

Line 493, after the block of `BOAR`, add:

```rms
endif
```

**9.** Around the wolves and loose trees: this goes before the first of them.

Line 559, before `create_object WOLF {`, add:

```rms
if DEATH_MATCH
else
```

**10.** And this after the last.

Line 605, after the block of `DLC_DRAGONTREE`, add:

```rms
endif
```

- In Death Match everyone starts with 20,000 food and wood. Nobody has time for berries and sheep, and they stand in the way.
- The empty first half is right: when Death Match is chosen, nothing is placed. In every other game the `else` counts, and all stays as it was.

I have read it, not played it.

---

### 300

> **They ask:** Make this map fit for Death Match. Show me the changes one by one.
>
> > *[Map of 5,564 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** Around the loose trees: this goes before the first of them.

Line 157, before `create_object PINETREE`, add:

```rms
if DEATH_MATCH
else
```

**2.** And this after the last.

Line 175, after the block of `PINETREE`, add:

```rms
endif
```

**3.** Around the sheep, deer and boar: this goes before the first of them.

Line 203, before `create_object SHEEP`, add:

```rms
if DEATH_MATCH
else
```

**4.** And this after the last.

Line 251, after the block of `BOAR`, add:

```rms
endif
```

**5.** Around the shore fish: this goes before the first of them.

Line 261, before `create_object SHORE_FISH`, add:

```rms
if DEATH_MATCH
else
```

**6.** And this after the last.

Line 268, after the block of `SHORE_FISH`, add:

```rms
endif
```

**7.** Around the berries: this goes before the first of them.

Line 280, before `create_object FORAGE`, add:

```rms
if DEATH_MATCH
else
```

**8.** And this after the last.

Line 291, after the block of `FORAGE`, add:

```rms
endif
```

- In Death Match everyone starts with 20,000 food and wood. Nobody has time for berries and sheep, and they stand in the way.
- The empty first half is right: when Death Match is chosen, nothing is placed. In every other game the `else` counts, and all stays as it was.

I have read it, not played it.

---

### 301

> **They ask:** Turn this map into a Nomad start, with no Town Center. Show me the changes one by one.
>
> > *[Map of 7,912 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** `nomad_resources` gives each player the price of a Town Center. `force_nomad_treaty` forbids fighting until all have built one, five minutes at most. `ai_info_map_type CUSTOM 1 0 0` tells the computer players that it is a Nomad map.

Line 5, under `<PLAYER_SETUP>`, add:

```rms
nomad_resources
force_nomad_treaty
ai_info_map_type CUSTOM 1 0 0
```

**2.** No Town Center: each player builds his own.

Take out, from line 241:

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

From line 249, this goes out:

```rms
create_object VILLAGER
{
set_place_for_every_player
min_distance_to_players 6
max_distance_to_players 7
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

Take out, from line 256:

```rms
create_object SCOUT
{
number_of_objects 1
set_place_for_every_player
min_distance_to_players 8
max_distance_to_players 9
}
```

**5.** In Regicide, a Nomad map may give the king without a castle, and then the extra villagers would have no houses.

Take out, from line 266:

```rms
create_object VILLAGER
{
number_of_objects 7
set_place_for_every_player
min_distance_to_players 6
max_distance_to_players 7
}
```

**6.** In Regicide, a Nomad map may give the king without a castle. Each player builds his own.

Take out, from line 281:

```rms
create_object CASTLE
{
set_place_for_every_player
min_distance_to_players 10
max_distance_to_players 11
}
```

**7.** No wolves either, for the same reason.

Take out, from line 447:

```rms
create_object WOLF
{
number_of_objects 2
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 32
max_distance_to_players 45
temp_min_distance_group_placement 12
}
```

**8.** No wolves either, for the same reason.

Take out, from line 457:

```rms
create_object WOLF
{
number_of_groups 2
number_of_objects 1
set_loose_grouping
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 20
min_distance_to_players 40
}
```

- How far the villagers scatter is my choice: change the 30 and the 12 as you like.
- The mines and the food stay where they were, so a player who builds near his first villagers finds them.

I have read it, not played it.

---

### 302

> **They ask:** This is a Nomad map. Give me a version with the usual start: Town Center, villagers, scout. Give me the whole file.
>
> > *[Map of 6,682 characters, whole in the lesson itself.]*

**Vitruvius:** - The Town Center is back, on the spot where the player begins.
- The villagers stand near it again, and the scout is there.
- `nomad_resources` is gone: nobody has to pay for a Town Center any more.
- So is `force_nomad_treaty`.

The whole map, for the usual start:

> *[Map of 7,234 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it.

---

### 303

> **They ask:** Two of us want to duel on this map. Make it fairer. Tell me what to change, I do it by hand.
>
> > *[Map of 15,528 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** Both players at 34 percent of the map from the middle, with no play. So neither of them begins nearer to it.

Line 18, inside `create_player_lands`, right after its `{`, add:

```rms
  circle_radius 34 0
```

**2.** The gold could lie 25 to 35 tiles away, so one player could be 10 tiles worse off. Now it is 25 to 31.

Line 329, `max_distance_to_players    35`, becomes:

```rms
max_distance_to_players 31
```

**3.** The deer could lie 14 to 30 tiles away, so one player could be 16 tiles worse off. Now it is 14 to 20.

Line 395, `max_distance_to_players    30`, becomes:

```rms
max_distance_to_players 20
```

- The 6 tiles of play are my choice. Less is fairer, but if woods or water fill that ring, a mine may find no place.
- Make ten maps and compare the two sides. That tells you more than any rule.

I have read it, not played it.

---

### 304

> **They ask:** I want to play this as Nomad. What has to change? Show me the changes one by one.
>
> > *[Map of 6,687 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** `nomad_resources` gives each player the price of a Town Center. `ai_info_map_type CUSTOM 1 0 0` tells the computer players that it is a Nomad map.

Line 5, under `<PLAYER_SETUP>`, add:

```rms
nomad_resources
ai_info_map_type CUSTOM 1 0 0
```

**2.** No Town Center: each player builds his own.

Take out, from line 112:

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

From line 120, this goes out:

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

Take out, from line 127:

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

Take out, from line 135:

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

Take out, from line 149:

```rms
create_object CASTLE
{
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    10
}
```

- How far the villagers scatter is my choice: change the 30 and the 12 as you like.
- The mines and the food stay where they were, so a player who builds near his first villagers finds them.

I have read it, not played it.

---

### 305

> **They ask:** Make a 4v4 version of this map, with the allies together. It must stay as it is for other numbers of players. Show me the changes one by one.
>
> > *[Map of 17,806 characters, whole in the lesson itself.]*

**Vitruvius:** Allies now stand side by side. They stand about 26 tiles apart, twice your `base_size` of 13.

Line 45, `random_placement #define TREASUREISLANDS`, becomes:

```rms
grouped_by_team #define TREASUREISLANDS
```

- `grouped_by_team` works only when "Team Together" is ticked in the lobby. It is ticked unless someone takes it out.

I have read it, not played it.

---

### 306

> **They ask:** We want to play Regicide on this map. Change what is needed. Tell me what to change, I do it by hand.
>
> > *[Map of 18,988 characters, whole in the lesson itself.]*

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

### 307

> **They ask:** This map has no king. Add what Regicide needs. Only what changes.
>
> > *[Map of 12,252 characters, whole in the lesson itself.]*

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

### 308

> **They ask:** I want to play this as Nomad. What has to change? Only what changes.
>
> > *[Map of 22,803 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** `nomad_resources` gives each player the price of a Town Center. `ai_info_map_type CUSTOM 1 0 0` tells the computer players that it is a Nomad map.

Line 7, under `<PLAYER_SETUP>`, add:

```rms
nomad_resources
ai_info_map_type CUSTOM 1 0 0
```

**2.** No Town Center: each player builds his own.

Take out, from line 182:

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

From line 190, this goes out:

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

Take out, from line 197:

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

Take out, from line 215:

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

Take out, from line 230:

```rms
create_object CASTLE
{
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    10
}
```

**7.** No wolves either, for the same reason.

Take out, from line 606:

```rms
create_object WOLF
{
  number_of_objects          4
  set_gaia_object_only
  set_place_for_every_player
  min_distance_group_placement 12
  min_distance_to_players    30
  max_distance_to_players    40
}
```

**8.** No wolves either, for the same reason.

Take out, from line 647:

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

Take out, from line 939:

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

### 309

> **They ask:** Make a 4v4 version of this map, with the allies together. It must stay as it is for other numbers of players. Show me the changes one by one.
>
> > *[Map of 14,625 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** Allies now stand side by side. They stand about 26 tiles apart, twice your `base_size` of 13.

Line 8, `random_placement  /* note this is only currently valid entry */`, becomes:

```rms
grouped_by_team  /* note this is only currently valid entry */
```

**2.** 8 relics for eight players, where there were 5.

Line 147, `number_of_objects            5`, becomes:

```rms
if 8_PLAYER_GAME
    number_of_objects 8
  else
    number_of_objects 5
  endif
```

- How much more for eight is my choice, not a rule.
- `grouped_by_team` works only when "Team Together" is ticked in the lobby. It is ticked unless someone takes it out.

I have read it, not played it.

---

### 310

> **They ask:** This map has no king. Add what Regicide needs. Give me the whole file.
>
> ```rms
> /* =================================================================================================== */
> <PLAYER_SETUP>
> grouped_by_team
> ai_info_map_type CUSTOM 0 1 0
> behavior_version 1
>
> #const TREE_STUMP 415
> effect_amount SET_ATTRIBUTE TREE_STUMP ATTR_DEAD_ID 413 /* snow pine tree */
>
> <LAND_GENERATION>
> base_terrain GRASS
> create_player_lands
> {
>     terrain_type GRASS
>     number_of_tiles 100
>   base_size 22
>   circle_radius 40 0
> }
>
> <TERRAIN_GENERATION>
> create_terrain FOREST
> {
>   base_terrain GRASS
>   land_percent 100
>   number_of_clumps 9320
>   set_avoid_player_start_areas
> }
>
> create_terrain LEAVES
> {
>   base_terrain GRASS
>   land_percent 100
>   number_of_clumps 9320
>   spacing_to_other_terrain_types 4
> }
>
> create_terrain FOREST
> {
>   base_terrain GRASS
>   land_percent 100
>   number_of_clumps 9320
> }
>
> <OBJECTS_GENERATION>
>
> create_object TOWN_CENTER
> {
>   set_place_for_every_player
>   max_distance_to_players 0
> }
>
> create_object VILLAGER
> {
>   set_place_for_every_player
>   find_closest
> }
> ```

**Vitruvius:** - It belongs after the block of `VILLAGER`, and counts only when Regicide is chosen.

The whole map, for Regicide:

```rms
/* =================================================================================================== */
<PLAYER_SETUP>
grouped_by_team
ai_info_map_type CUSTOM 0 1 0
behavior_version 1

#const TREE_STUMP 415
effect_amount SET_ATTRIBUTE TREE_STUMP ATTR_DEAD_ID 413 /* snow pine tree */

<LAND_GENERATION>
base_terrain GRASS
create_player_lands
{
    terrain_type GRASS
    number_of_tiles 100
  base_size 22
  circle_radius 40 0
}

<TERRAIN_GENERATION>
create_terrain FOREST
{
  base_terrain GRASS
  land_percent 100
  number_of_clumps 9320
  set_avoid_player_start_areas
}

create_terrain LEAVES
{
  base_terrain GRASS
  land_percent 100
  number_of_clumps 9320
  spacing_to_other_terrain_types 4
}

create_terrain FOREST
{
  base_terrain GRASS
  land_percent 100
  number_of_clumps 9320
}

<OBJECTS_GENERATION>

create_object TOWN_CENTER
{
  set_place_for_every_player
  max_distance_to_players 0
}

create_object VILLAGER
{
  set_place_for_every_player
  find_closest
}

if REGICIDE
create_object KING
{
  set_place_for_every_player
  find_closest
}
endif
```

- **The king is the one thing you must not forget:** in Regicide a player without a king has lost at once.

The rest I left as it was. I have read it, not played it.

---

### 311

> **They ask:** Make this map fit for Regicide. Show me the changes one by one.
>
> > *[Map of 7,801 characters, whole in the lesson itself.]*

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

### 312

> **They ask:** Make a 1v1 version of this map, as fair as you can. Show me the changes one by one.
>
> > *[Map of 13,724 characters, whole in the lesson itself.]*

**Vitruvius:** Your players stood on a circle with a play of 3. With 0, both are equally far from the middle.

Line 33, `circle_radius 30 3`, becomes:

```rms
circle_radius 30 0
```

- The mines at home were close enough already, so I left them.
- Make ten maps and compare the two sides. That tells you more than any rule.

I have read it, not played it.

---

### 313

> **They ask:** I started my map in Regicide and lost at once. Why?

**Vitruvius:** Your map gives no king. In Regicide a player without a king has lost, at the first moment of the game. Every map should have this, even if you never play Regicide yourself:

```rms
if REGICIDE
create_object KING {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 6
}
endif
```

Seven more villagers and a castle are the custom too, but only the king is needed.

---

### 314

> **They ask:** Make this map fit for Regicide. Tell me what to change, I do it by hand.
>
> ```rms
> /* =================================================================================================== */
> <PLAYER_SETUP>
> grouped_by_team
> ai_info_map_type CUSTOM 0 1 0
> behavior_version 1
>
> <LAND_GENERATION>
> base_terrain GRASS
> create_player_lands
> {
>     terrain_type GRASS
>     number_of_tiles 100
>   base_size 22
>   circle_radius 40 0
> }
>
> <TERRAIN_GENERATION>
> create_terrain FOREST
> {
>   base_terrain GRASS
>   land_percent 100
>   number_of_clumps 9320
>   set_avoid_player_start_areas
> }
>
> create_terrain LEAVES
> {
>   base_terrain GRASS
>   land_percent 100
>   number_of_clumps 9320
>   spacing_to_other_terrain_types 4
> }
>
> create_terrain FOREST
> {
>   base_terrain GRASS
>   land_percent 100
>   number_of_clumps 9320
> }
> create_terrain FOREST
> {
>   base_terrain GRASS
>   land_percent 100
>   number_of_clumps 9320
> }
> create_terrain FOREST
> {
>   base_terrain GRASS
>   land_percent 100
>   number_of_clumps 9320
> }
> create_terrain FOREST
> {
>   base_terrain GRASS
>   land_percent 100
>   number_of_clumps 9320
> }
> create_terrain FOREST
> {
>   base_terrain GRASS
>   land_percent 100
>   number_of_clumps 9320
> }
>
> <OBJECTS_GENERATION>
>
> create_object TOWN_CENTER
> {
>   set_place_for_every_player
>   max_distance_to_players 0
> }
>
> create_object VILLAGER
> {
>   set_place_for_every_player
>   find_closest
> }
> ```

**Vitruvius:** It belongs after the block of `VILLAGER`, and counts only when Regicide is chosen.

```rms
if REGICIDE
create_object KING
{
  set_place_for_every_player
  find_closest
}
endif
```

- **The king is the one thing you must not forget:** in Regicide a player without a king has lost at once.

I have read it, not played it.

---

### 315

> **They ask:** Make a Nomad version of this map. Show me the changes one by one.
>
> > *[Map of 16,763 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** `nomad_resources` gives each player the price of a Town Center. `force_nomad_treaty` forbids fighting until all have built one, five minutes at most.

Line 10, under `<PLAYER_SETUP>`, add:

```rms
nomad_resources
force_nomad_treaty
```

**2.** The second word after the map type tells the computer players that this is a Nomad map. It must be 1.

Line 12, `ai_info_map_type MIGRATION 0 0 1`, becomes:

```rms
ai_info_map_type MIGRATION 1 0 1
```

**3.** No Town Center: each player builds his own.

Take out, from line 259:

```rms
create_object TOWN_CENTER
{
  set_place_for_every_player
  group_placement_radius     14
  min_distance_to_players    0
  max_distance_to_players    0
}
```

**4.** The villagers start scattered, 12 tiles or more from each other. No number is written, so each civilization gets its own.

From line 267, this goes out:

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

Take out, from line 274:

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

Take out, from line 363:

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

Take out, from line 378:

```rms
create_object CASTLE
{
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    10
}
```

**8.** No wolves either, for the same reason.

Take out, from line 643:

```rms
create_object WOLF
{
  number_of_objects          2
  set_gaia_object_only
  set_scaling_to_player_number
  min_distance_group_placement  6
  min_distance_to_players    25
place_on_specific_land_id     21
}
```

- How far the villagers scatter is my choice: change the 30 and the 12 as you like.
- The mines and the food stay where they were, so a player who builds near his first villagers finds them.

I have read it, not played it.

---

### 316

> **They ask:** Make a Nomad version of this map. Only what changes.
>
> > *[Map of 9,095 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** `nomad_resources` gives each player the price of a Town Center. `force_nomad_treaty` forbids fighting until all have built one, five minutes at most. `ai_info_map_type CUSTOM 1 0 0` tells the computer players that it is a Nomad map.

Line 6, under `<PLAYER_SETUP>`, add:

```rms
nomad_resources
force_nomad_treaty
ai_info_map_type CUSTOM 1 0 0
```

**2.** No Town Center: each player builds his own.

Take out, from line 37:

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

From line 45, this goes out:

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

Take out, from line 52:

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

Take out, from line 60:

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

Take out, from line 75:

```rms
create_object CASTLE
{
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    10
}
```

**7.** No wolves either, for the same reason.

Take out, from line 315:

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

Take out, from line 325:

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

### 317

> **They ask:** Make a 1v1 version of this map, as fair as you can. It must stay as it is for other numbers of players. Show me the changes one by one.
>
> > *[Map of 13,724 characters, whole in the lesson itself.]*

**Vitruvius:** Your players stood on a circle with a play of 3. With 0, both are equally far from the middle.

Line 33, `circle_radius 30 3`, becomes:

```rms
if 2_PLAYER_GAME
    circle_radius 30 0
  else
    circle_radius 30 3
  endif
```

- For three players and more, everything is as before.
- The mines at home were close enough already, so I left them.
- Make ten maps and compare the two sides. That tells you more than any rule.

I have read it, not played it.

---

### 318

> **They ask:** Make a 1v1 version of this map, as fair as you can. Only what changes.
>
> > *[Map of 10,977 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** Both players at 32 percent of the map from the middle, with no play. So neither of them begins nearer to it.

Line 16, inside `create_player_lands`, right after its `{`, add:

```rms
  circle_radius 32 0
```

**2.** The deer could lie 10 to 22 tiles away, so one player could be 12 tiles worse off. Now it is 10 to 16.

Line 213, `max_distance_to_players 22`, becomes:

```rms
max_distance_to_players 16
```

**3.** The boar could lie 12 to 22 tiles away, so one player could be 10 tiles worse off. Now it is 12 to 18.

Line 224, `max_distance_to_players 22`, becomes:

```rms
max_distance_to_players 18
```

**4.** The gold could lie 25 to 35 tiles away, so one player could be 10 tiles worse off. Now it is 25 to 31.

Line 265, `max_distance_to_players       35`, becomes:

```rms
max_distance_to_players 31
```

- The 6 tiles of play are my choice. Less is fairer, but if woods or water fill that ring, a mine may find no place.
- Make ten maps and compare the two sides. That tells you more than any rule.

I have read it, not played it.

---

### 319

> **They ask:** Make a 1v1 version of this map, as fair as you can. It must stay as it is for other numbers of players. Show me the changes one by one.
>
> > *[Map of 6,025 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** Both players at 36 percent of the map from the middle, with no play. So neither of them begins nearer to it.

Line 23, inside `create_player_lands`, right after its `{`, add:

```rms
  if 2_PLAYER_GAME
    circle_radius 36 0
  endif
```

**2.** The gold could lie 16 to 28 tiles away, so one player could be 12 tiles worse off. Now it is 16 to 22.

Line 267, `max_distance_to_players 28`, becomes:

```rms
if 2_PLAYER_GAME
    max_distance_to_players 22
  else
    max_distance_to_players 28
  endif
```

- For three players and more, everything is as before.
- The 6 tiles of play are my choice. Less is fairer, but if woods or water fill that ring, a mine may find no place.
- Make ten maps and compare the two sides. That tells you more than any rule.

I have read it, not played it.

---

### 320

> **They ask:** We are eight, in two teams. Change this map for us. Tell me what to change, I do it by hand.
>
> > *[Map of 16,763 characters, whole in the lesson itself.]*

**Vitruvius:** Allies now stand side by side. They stand about 18 tiles apart, twice your `base_size` of 9.

Line 11, `random_placement  /* note this is only currently valid entry */`, becomes:

```rms
grouped_by_team  /* note this is only currently valid entry */
```

- `grouped_by_team` works only when "Team Together" is ticked in the lobby. It is ticked unless someone takes it out.

I have read it, not played it.

---

### 321

> **They ask:** I want to play this as Nomad. What has to change? Tell me what to change, I do it by hand.
>
> > *[Map of 14,802 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** `nomad_resources` gives each player the price of a Town Center.

Line 44, under `<PLAYER_SETUP>`, add:

```rms
nomad_resources
```

**2.** The second word after the map type tells the computer players that this is a Nomad map. It must be 1.

Line 56, `ai_info_map_type MIGRATION 0 0 0`, becomes:

```rms
ai_info_map_type MIGRATION 1 0 0
```

**3.** No Town Center: each player builds his own.

Take out, from line 158:

```rms
create_object TOWN_CENTER
{
  set_place_for_every_player
  group_placement_radius 18
  min_distance_to_players 0
  max_distance_to_players 0
}
```

**4.** The villagers start scattered, 12 tiles or more from each other. No number is written, so each civilization gets its own.

From line 166, this goes out:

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

**5.** No scout: it would kill lonely villagers in the first minute.

Take out, from line 173:

```rms
create_object SCOUT
{
  number_of_objects 1
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}
```

**6.** In Regicide, a Nomad map may give the king without a castle, and then the extra villagers would have no houses.

Take out, from line 181:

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

Take out, from line 196:

```rms
create_object CASTLE
{
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    12
}
```

- How far the villagers scatter is my choice: change the 30 and the 12 as you like.
- The mines and the food stay where they were, so a player who builds near his first villagers finds them.

I have read it, not played it.

---

### 322

> **They ask:** Turn this map into a Nomad start, with no Town Center. Tell me what to change, I do it by hand.
>
> > *[Map of 8,756 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** `nomad_resources` gives each player the price of a Town Center. `ai_info_map_type CUSTOM 1 0 0` tells the computer players that it is a Nomad map.

Line 1, under `<PLAYER_SETUP>`, add:

```rms
nomad_resources
ai_info_map_type CUSTOM 1 0 0
```

**2.** No Town Center: each player builds his own.

Take out, from line 97:

```rms
create_object TOWN_CENTER
{
  set_place_for_every_player
  group_placement_radius         18
  min_distance_to_players        0
  max_distance_to_players        0
}
```

**3.** The villagers start scattered, 12 tiles or more from each other. No number is written, so each civilization gets its own.

From line 105, this goes out:

```rms
create_object VILLAGER
{
  set_place_for_every_player
  min_distance_to_players         5
  max_distance_to_players         5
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

Take out, from line 112:

```rms
create_object SCOUT
{
  number_of_objects               1
  set_place_for_every_player
  min_distance_to_players         7
  max_distance_to_players         9
}
```

**5.** In Regicide, a Nomad map may give the king without a castle, and then the extra villagers would have no houses.

Take out, from line 123:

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

Take out, from line 138:

```rms
create_object CASTLE
{
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    10
}
```

**7.** No jaguars either, for the same reason.

Take out, from line 147:

```rms
create_object JAGUAR
{
  number_of_objects               2
  set_place_for_every_player
  min_distance_to_players         24
  max_distance_to_players         28
  terrain_to_place_on      GRASS2
  set_gaia_object_only
}
```

**8.** No jaguars either, for the same reason.

Take out, from line 398:

```rms
create_object JAGUAR
{
  number_of_objects               2
  set_scaling_to_map_size
  terrain_to_place_on      GRASS3
  set_gaia_object_only
}
```

- How far the villagers scatter is my choice: change the 30 and the 12 as you like.
- The mines and the food stay where they were, so a player who builds near his first villagers finds them.

I have read it, not played it.

---

### 323

> **They ask:** Make this map fit for Death Match. Show me the changes one by one.
>
> > *[Map of 17,354 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** Around the berries: this goes before the first of them.

Line 210, before `create_object FORAGE`, add:

```rms
if DEATH_MATCH
else
```

**2.** And this after the last.

Line 216, after the block of `FORAGE`, add:

```rms
endif
```

- In Death Match everyone starts with 20,000 food and wood. Nobody has time for berries and sheep, and they stand in the way.
- The empty first half is right: when Death Match is chosen, nothing is placed. In every other game the `else` counts, and all stays as it was.

I have read it, not played it.

---

### 324

> **They ask:** Turn this Nomad map back into an ordinary one. The whole script, please.
>
> > *[Map of 8,864 characters, whole in the lesson itself.]*

**Vitruvius:** - The Town Center is back, on the spot where the player begins.
- The villagers stand near it again, and the scout is there.
- `nomad_resources` is gone: nobody has to pay for a Town Center any more.

The whole map, for the usual start:

> *[Map of 9,336 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it.

---

### 325

> **They ask:** I want to play this as Nomad. What has to change? Show me the changes one by one.
>
> > *[Map of 17,354 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** `nomad_resources` gives each player the price of a Town Center. `force_nomad_treaty` forbids fighting until all have built one, five minutes at most.

Line 4, under `<PLAYER_SETUP>`, add:

```rms
nomad_resources
force_nomad_treaty
```

**2.** The second word after the map type tells the computer players that this is a Nomad map. It must be 1.

Line 6, `ai_info_map_type CUSTOM 0 1 0`, becomes:

```rms
ai_info_map_type CUSTOM 1 1 0
```

**3.** No Town Center: each player builds his own.

Take out, from line 186:

```rms
create_object TOWN_CENTER
{
  set_place_for_every_player
  max_distance_to_players 0
}
```

**4.** The villagers start scattered, 12 tiles or more from each other. No number is written, so each civilization gets its own.

From line 192, this goes out:

```rms
create_object VILLAGER
{
  number_of_objects 3
  set_place_for_every_player
  max_distance_to_players 4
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

[Next page](variants_v1_08.md)
