# One map, another game: Nomad, Regicide, duel, teams, page 1 of 9

### 1

> **They ask:** Turn this map into a Nomad start, with no Town Center. Tell me what to change, I do it by hand.
>
> > *[Map of 8,217 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** `nomad_resources` gives each player the price of a Town Center. `ai_info_map_type CUSTOM 1 0 0` tells the computer players that it is a Nomad map.

Line 6, under `<PLAYER_SETUP>`, add:

```rms
nomad_resources
ai_info_map_type CUSTOM 1 0 0
```

**2.** No Town Center: each player builds his own.

Take out, from line 54:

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

From line 62, this goes out:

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

Take out, from line 69:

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

Take out, from line 77:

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

Take out, from line 92:

```rms
create_object CASTLE
{
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    10
}
```

**7.** No wolves either, for the same reason.

Take out, from line 390:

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

Take out, from line 400:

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

### 2

> **They ask:** Make a Nomad version of this map. Show me the changes one by one.
>
> > *[Map of 7,752 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** `nomad_resources` gives each player the price of a Town Center. `force_nomad_treaty` forbids fighting until all have built one, five minutes at most. `ai_info_map_type CUSTOM 1 0 0` tells the computer players that it is a Nomad map.

Line 6, under `<PLAYER_SETUP>`, add:

```rms
nomad_resources
force_nomad_treaty
ai_info_map_type CUSTOM 1 0 0
```

**2.** No Town Center: each player builds his own.

Take out, from line 120:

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

From line 128, this goes out:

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

Take out, from line 135:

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

Take out, from line 143:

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

Take out, from line 158:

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

### 3

> **They ask:** I want to play this as Nomad. What has to change? Tell me what to change, I do it by hand.
>
> > *[Map of 10,958 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** `nomad_resources` gives each player the price of a Town Center. `ai_info_map_type CUSTOM 1 0 0` tells the computer players that it is a Nomad map.

Line 8, under `<PLAYER_SETUP>`, add:

```rms
nomad_resources
ai_info_map_type CUSTOM 1 0 0
```

**2.** The villagers start scattered, 12 tiles or more from each other. No number is written, so each civilization gets its own.

From line 65, this goes out:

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

**3.** No scout: it would kill lonely villagers in the first minute.

Take out, from line 72:

```rms
create_object SCOUT
{
  number_of_objects             1
  set_place_for_every_player
  min_distance_to_players       7
  max_distance_to_players       9
}
```

**4.** In Regicide, a Nomad map may give the king without a castle, and then the extra villagers would have no houses.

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

**5.** In Regicide, a Nomad map may give the king without a castle. Each player builds his own.

Take out, from line 122:

```rms
create_object CASTLE
{
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    10
}
```

**6.** No Town Center: each player builds his own.

Take out, from line 131:

```rms
create_object TOWN_CENTER
{
  set_place_for_every_player
  min_distance_to_players        0
  max_distance_to_players        0
}
```

**7.** No wolves either, for the same reason.

Take out, from line 529:

```rms
create_object WOLF
{
  number_of_objects          4
  set_gaia_object_only
  set_place_for_every_player
  min_distance_group_placement 10
  min_distance_to_players    30
  max_distance_to_players    40
}
```

**8.** No wolves either, for the same reason.

Take out, from line 539:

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
  min_distance_group_placement 10
  min_distance_to_players    40
  max_distance_to_players    120
}
```

- How far the villagers scatter is my choice: change the 30 and the 12 as you like.
- The mines and the food stay where they were, so a player who builds near his first villagers finds them.

I have read it, not played it.

---

### 4

> **They ask:** Make this map fit for Regicide. The whole script, please.
>
> > *[Map of 4,858 characters, whole in the lesson itself.]*

**Vitruvius:** - It belongs after the block of `SCOUT`, and counts only when Regicide is chosen.

The whole map, for Regicide:

> *[Map of 5,215 characters, whole in the lesson itself.]*

- **The king is the one thing you must not forget:** in Regicide a player without a king has lost at once.
- The castle houses the extra villagers.

The rest I left as it was. I have read it, not played it.

---

### 5

> **They ask:** Make a 1v1 version of this map, as fair as you can. Only what changes.
>
> > *[Map of 6,595 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** Both players at 34 percent of the map from the middle, with no play. So neither of them begins nearer to it.

Line 17, inside `create_player_lands`, right after its `{`, add:

```rms
  circle_radius 34 0
```

**2.** The gold could lie 25 to 35 tiles away, so one player could be 10 tiles worse off. Now it is 25 to 31.

Line 235, `max_distance_to_players      35`, becomes:

```rms
max_distance_to_players 31
```

- The 6 tiles of play are my choice. Less is fairer, but if woods or water fill that ring, a mine may find no place.
- Make ten maps and compare the two sides. That tells you more than any rule.

I have read it, not played it.

---

### 6

> **They ask:** Make this map fit for Regicide. Tell me what to change, I do it by hand.
>
> > *[Map of 4,562 characters, whole in the lesson itself.]*

**Vitruvius:** It belongs after the block of `OAKTREE`, and counts only when Regicide is chosen.

```rms
if REGICIDE
create_object KING
{
  number_of_objects 1
  set_place_for_every_player
  min_distance_to_players 3
  max_distance_to_players 5
}
endif
```

- **The king is the one thing you must not forget:** in Regicide a player without a king has lost at once.

I have read it, not played it.

---

### 7

> **They ask:** We want to play Regicide on this map. Change what is needed. Show me the changes one by one.
>
> > *[Map of 7,266 characters, whole in the lesson itself.]*

**Vitruvius:** It belongs after the block of `SHORE_FISH`, and counts only when Regicide is chosen.

```rms
if REGICIDE /* regicide objects */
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

### 8

> **They ask:** We are eight, in two teams. Change this map for us. The whole script, please.
>
> > *[Map of 5,216 characters, whole in the lesson itself.]*

**Vitruvius:** - Allies now stand side by side. They stand about 20 tiles apart, twice your `base_size` of 10.
- 8 relics for eight players, where there were 5.

The whole map, for four against four:

> *[Map of 5,215 characters, whole in the lesson itself.]*

- The gold and stone in the field already grow with the map or the players, so I left them.
- How much more for eight is my choice, not a rule.
- `grouped_by_team` works only when "Team Together" is ticked in the lobby. It is ticked unless someone takes it out.

The rest I left as it was. I have read it, not played it.

---

### 9

> **They ask:** We are eight, in two teams. Change this map for us. Show me the changes one by one.
>
> > *[Map of 17,004 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** Allies now stand side by side.

Line 45, `random_placement #define TEAM_CONTINENTS`, becomes:

```rms
grouped_by_team #define TEAM_CONTINENTS
```

**2.** 20 gold mines in the field for eight players, where there were 10.

Line 667, `number_of_groups 10`, becomes:

```rms
number_of_groups 20
```

**3.** 16 stone mines in the field for eight players, where there were 8.

Line 680, `number_of_groups 8`, becomes:

```rms
number_of_groups 16
```

- How much more for eight is my choice, not a rule.
- `grouped_by_team` works only when "Team Together" is ticked in the lobby. It is ticked unless someone takes it out.

I have read it, not played it.

---

### 10

> **They ask:** Make a 4v4 version of this map, with the allies together. It must stay as it is for other numbers of players. Show me the changes one by one.
>
> > *[Map of 18,936 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** Allies now stand side by side. They stand about 16 tiles apart, twice your `base_size` of 8.

Line 5, `random_placement  /* note this is only currently valid entry */`, becomes:

```rms
grouped_by_team  /* note this is only currently valid entry */
```

**2.** 8 relics for eight players, where there were 5.

Line 157, `number_of_objects            5`, becomes:

```rms
if 8_PLAYER_GAME
    number_of_objects 8
  else
    number_of_objects 5
  endif
```

**3.** 8 gold mines in the field for eight players, where there were 4.

Line 349, `number_of_groups           4`, becomes:

```rms
if 8_PLAYER_GAME
    number_of_groups 8
  else
    number_of_groups 4
  endif
```

**4.** 8 gold mines in the field for eight players, where there were 4.

Line 360, `number_of_groups           4`, becomes:

```rms
if 8_PLAYER_GAME
    number_of_groups 8
  else
    number_of_groups 4
  endif
```

**5.** 8 stone mines in the field for eight players, where there were 4.

Line 537, `number_of_groups           4`, becomes:

```rms
if 8_PLAYER_GAME
    number_of_groups 8
  else
    number_of_groups 4
  endif
```

**6.** 8 stone mines in the field for eight players, where there were 4.

Line 549, `number_of_groups           4`, becomes:

```rms
if 8_PLAYER_GAME
    number_of_groups 8
  else
    number_of_groups 4
  endif
```

- How much more for eight is my choice, not a rule.
- `grouped_by_team` works only when "Team Together" is ticked in the lobby. It is ticked unless someone takes it out.

I have read it, not played it.

---

### 11

> **They ask:** Two of us want to duel on this map. Make it fairer. Tell me what to change, I do it by hand.
>
> > *[Map of 8,756 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** Both players at 36 percent of the map from the middle, with no play. So neither of them begins nearer to it.

Line 10, inside `create_player_lands`, right after its `{`, add:

```rms
  circle_radius 36 0
```

**2.** The gold could lie 25 to 35 tiles away, so one player could be 10 tiles worse off. Now it is 25 to 31.

Line 258, `max_distance_to_players        35`, becomes:

```rms
max_distance_to_players 31
```

- The 6 tiles of play are my choice. Less is fairer, but if woods or water fill that ring, a mine may find no place.
- Make ten maps and compare the two sides. That tells you more than any rule.

I have read it, not played it.

---

### 12

> **They ask:** Make a 1v1 version of this map, as fair as you can. The whole script, please.
>
> > *[Map of 6,666 characters, whole in the lesson itself.]*

**Vitruvius:** - Both players at 36 percent of the map from the middle, with no play. So neither of them begins nearer to it.
- The deer could lie 14 to 30 tiles away, so one player could be 16 tiles worse off. Now it is 14 to 20.

The whole map, for duel:

> *[Map of 6,684 characters, whole in the lesson itself.]*

- The 6 tiles of play are my choice. Less is fairer, but if woods or water fill that ring, a mine may find no place.
- Make ten maps and compare the two sides. That tells you more than any rule.

The rest I left as it was. I have read it, not played it.

---

### 13

> **They ask:** Two of us want to duel on this map. Make it fairer. Show me the changes one by one.
>
> > *[Map of 7,912 characters, whole in the lesson itself.]*

**Vitruvius:** Both players at 36 percent of the map from the middle, with no play. So neither of them begins nearer to it.

Line 22, inside `create_player_lands`, right after its `{`, add:

```rms
  circle_radius 36 0
```

- The mines at home were close enough already, so I left them.
- Make ten maps and compare the two sides. That tells you more than any rule.

I have read it, not played it.

---

### 14

> **They ask:** Turn this Nomad map back into an ordinary one. The whole script, please.
>
> > *[Map of 11,656 characters, whole in the lesson itself.]*

**Vitruvius:** - The Town Center is back, on the spot where the player begins.
- The villagers stand near it again, and the scout is there.
- `nomad_resources` is gone: nobody has to pay for a Town Center any more.
- So is `force_nomad_treaty`.

The whole map, for the usual start:

> *[Map of 12,670 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it.

---

### 15

> **They ask:** We are eight, in two teams. Change this map for us. Tell me what to change, I do it by hand.
>
> > *[Map of 10,955 characters, whole in the lesson itself.]*

**Vitruvius:** Allies now stand side by side. They stand about 30 tiles apart, twice your `base_size` of 15.

Line 5, `random_placement`, becomes:

```rms
grouped_by_team
```

- `grouped_by_team` works only when "Team Together" is ticked in the lobby. It is ticked unless someone takes it out.

I have read it, not played it.

---

### 16

> **They ask:** Make a 1v1 version of this map, as fair as you can. It must stay as it is for other numbers of players. Show me the changes one by one.
>
> > *[Map of 14,732 characters, whole in the lesson itself.]*

**Vitruvius:** Both players at 34 percent of the map from the middle, with no play. So neither of them begins nearer to it.

Line 58, inside `create_player_lands`, right after its `{`, add:

```rms
  if 2_PLAYER_GAME
    circle_radius 34 0
  endif
```

- For three players and more, everything is as before.
- The mines at home were close enough already, so I left them.
- Make ten maps and compare the two sides. That tells you more than any rule.

I have read it, not played it.

---

### 17

> **They ask:** Turn this map into a Nomad start, with no Town Center. Tell me what to change, I do it by hand.
>
> > *[Map of 21,297 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** `nomad_resources` gives each player the price of a Town Center. `ai_info_map_type CUSTOM 1 0 0` tells the computer players that it is a Nomad map.

Line 5, under `<PLAYER_SETUP>`, add:

```rms
nomad_resources
ai_info_map_type CUSTOM 1 0 0
```

**2.** No Town Center: each player builds his own.

Take out, from line 289:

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

From line 297, this goes out:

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

**4.** In Regicide, a Nomad map may give the king without a castle, and then the extra villagers would have no houses.

Take out, from line 315:

```rms
create_object VILLAGER
{
  number_of_objects             7
  set_place_for_every_player
  min_distance_to_players       6
  max_distance_to_players       6
}
```

**5.** In Regicide, a Nomad map may give the king without a castle. Each player builds his own.

Take out, from line 330:

```rms
create_object CASTLE
{
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    10
}
```

**6.** No jaguars: they would eat lonely villagers.

Take out, from line 459:

```rms
create_object JAGUAR
{
  number_of_objects          3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    30
  max_distance_to_players    40
}
```

**7.** No wolves: they would eat lonely villagers.

Take out, from line 468:

```rms
create_object WOLF
{
  number_of_objects          3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    30
  max_distance_to_players    40
}
```

**8.** No jaguars: they would eat lonely villagers.

Take out, from line 781:

```rms
create_object JAGUAR
{
  number_of_groups          4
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

**9.** No wolves: they would eat lonely villagers.

Take out, from line 798:

```rms
create_object WOLF
{
  number_of_groups          4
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

### 18

> **They ask:** We are eight, in two teams. Change this map for us. Only what changes.
>
> > *[Map of 16,543 characters, whole in the lesson itself.]*

**Vitruvius:** Allies now stand side by side. They stand about 36 tiles apart, twice your `base_size` of 18.

Line 15, `random_placement`, becomes:

```rms
grouped_by_team
```

- `grouped_by_team` works only when "Team Together" is ticked in the lobby. It is ticked unless someone takes it out.

I have read it, not played it.

---

### 19

> **They ask:** This is a Nomad map. Give me a version with the usual start: Town Center, villagers, scout. The whole script, please.
>
> > *[Map of 12,072 characters, whole in the lesson itself.]*

**Vitruvius:** - The Town Center is back, on the spot where the player begins.
- The villagers stand near it again, and the scout is there.
- `nomad_resources` is gone: nobody has to pay for a Town Center any more.

The whole map, for the usual start:

> *[Map of 12,685 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it.

---

### 20

> **They ask:** Make this map fit for Death Match. Tell me what to change, I do it by hand.
>
> > *[Map of 5,372 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** Around the loose trees: this goes before the first of them.

Line 52, before `create_object PINETREE`, add:

```rms
if DEATH_MATCH
else
```

**2.** And this after the last.

Line 78, after the block of `PINETREE`, add:

```rms
endif
```

**3.** Around the sheep, deer, boar and berries: this goes before the first of them.

Line 129, before `create_object SHEEP`, add:

```rms
if DEATH_MATCH
else
```

**4.** And this after the last.

Line 193, after the block of `FORAGE`, add:

```rms
endif
```

**5.** Around the wolves: this goes before the first of them.

Line 288, before `create_object WOLF`, add:

```rms
if DEATH_MATCH
else
```

**6.** And this after the last.

Line 297, after the block of `WOLF`, add:

```rms
endif
```

- In Death Match everyone starts with 20,000 food and wood. Nobody has time for berries and sheep, and they stand in the way.
- The empty first half is right: when Death Match is chosen, nothing is placed. In every other game the `else` counts, and all stays as it was.

I have read it, not played it.

---

### 21

> **They ask:** Turn this Nomad map back into an ordinary one. Give me the whole file.
>
> > *[Map of 5,015 characters, whole in the lesson itself.]*

**Vitruvius:** - The Town Center is back, on the spot where the player begins.
- The villagers stand near it again, and the scout is there.
- `nomad_resources` is gone: nobody has to pay for a Town Center any more.

The whole map, for the usual start:

> *[Map of 5,395 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it.

---

### 22

> **They ask:** Make a 4v4 version of this map, with the allies together. Tell me what to change, I do it by hand.
>
> > *[Map of 14,351 characters, whole in the lesson itself.]*

**Vitruvius:** Allies now stand side by side. They stand about 46 tiles apart, twice your `base_size` of 23.

Line 35, `random_placement`, becomes:

```rms
grouped_by_team
```

- `grouped_by_team` works only when "Team Together" is ticked in the lobby. It is ticked unless someone takes it out.

I have read it, not played it.

---

### 23

> **They ask:** We are eight, in two teams. Change this map for us. Only what changes.
>
> > *[Map of 10,958 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** Allies now stand side by side. They stand about 16 tiles apart, twice your `base_size` of 8.

Line 9, `random_placement`, becomes:

```rms
grouped_by_team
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

### 24

> **They ask:** We play Death Match, and the sheep and berries are only in the way. Change that, but only for Death Match. Tell me what to change, I do it by hand.
>
> > *[Map of 4,942 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** Around the sheep, deer and boar: this goes before the first of them.

Line 131, before `create_object SHEEP`, add:

```rms
if DEATH_MATCH
else
```

**2.** And this after the last.

Line 207, after the block of `DEER`, add:

```rms
endif
```

**3.** Around the berries, wolves and loose trees: this goes before the first of them.

Line 235, before `create_object FORAGE`, add:

```rms
if DEATH_MATCH
else
```

**4.** And this after the last.

Line 277, after the block of `PINETREE`, add:

```rms
endif
```

- In Death Match everyone starts with 20,000 food and wood. Nobody has time for berries and sheep, and they stand in the way.
- The empty first half is right: when Death Match is chosen, nothing is placed. In every other game the `else` counts, and all stays as it was.

I have read it, not played it.

---

### 25

> **They ask:** We are eight, in two teams. Change this map for us. It must stay as it is for other numbers of players. Only what changes.
>
> > *[Map of 23,634 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** Allies now stand side by side. They stand about 24 tiles apart, twice your `base_size` of 12.

Line 6, `random_placement  /* note this is only currently valid entry */`, becomes:

```rms
grouped_by_team  /* note this is only currently valid entry */
```

**2.** 8 relics for eight players, where there were 5.

Line 801, `number_of_objects            5`, becomes:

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

### 26

> **They ask:** Make a Nomad version of this map. Only what changes.
>
> > *[Map of 20,056 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** `nomad_resources` gives each player the price of a Town Center. `force_nomad_treaty` forbids fighting until all have built one, five minutes at most. `ai_info_map_type CUSTOM 1 0 0` tells the computer players that it is a Nomad map.

Line 44, under `<PLAYER_SETUP>`, add:

```rms
nomad_resources
force_nomad_treaty
ai_info_map_type CUSTOM 1 0 0
```

**2.** No Town Center: each player builds his own.

Take out, from line 192:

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

From line 200, this goes out:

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

Take out, from line 207:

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
  max_distance_to_players    12
}
```

**7.** In Regicide, a Nomad map may give the king without a castle, and then the extra villagers would have no houses.

Take out, from line 931:

```rms
create_object VILLAGER
{
  number_of_objects             7
  set_place_for_every_player
  min_distance_to_players       6
  max_distance_to_players       6
}
```

**8.** In Regicide, a Nomad map may give the king without a castle. Each player builds his own.

Take out, from line 944:

```rms
create_object CASTLE
{
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    10
  max_distance_to_other_zones 7
}
```

- How far the villagers scatter is my choice: change the 30 and the 12 as you like.
- The mines and the food stay where they were, so a player who builds near his first villagers finds them.

I have read it, not played it.

---

### 27

> **They ask:** We want to play Regicide on this map. Change what is needed. Show me the changes one by one.
>
> > *[Map of 16,830 characters, whole in the lesson itself.]*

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

### 28

> **They ask:** This is a Nomad map. Give me a version with the usual start: Town Center, villagers, scout. The whole script, please.
>
> > *[Map of 12,819 characters, whole in the lesson itself.]*

**Vitruvius:** - The Town Center is back, on the spot where the player begins.
- The villagers stand near it again, and the scout is there.
- `nomad_resources` is gone: nobody has to pay for a Town Center any more.
- So is `force_nomad_treaty`.

The whole map, for the usual start:

> *[Map of 13,992 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it.

---

### 29

> **They ask:** We are eight, in two teams. Change this map for us. It must stay as it is for other numbers of players. Only what changes.
>
> > *[Map of 9,095 characters, whole in the lesson itself.]*

**Vitruvius:** Allies now stand side by side. They stand about 28 tiles apart, twice your `base_size` of 14.

Line 7, `random_placement #define GHOST_FOREST`, becomes:

```rms
grouped_by_team #define GHOST_FOREST
```

- `grouped_by_team` works only when "Team Together" is ticked in the lobby. It is ticked unless someone takes it out.

I have read it, not played it.

---

### 30

> **They ask:** I want to play this as Nomad. What has to change? Only what changes.
>
> > *[Map of 17,683 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** `nomad_resources` gives each player the price of a Town Center. `ai_info_map_type CUSTOM 1 0 0` tells the computer players that it is a Nomad map.

Line 44, under `<PLAYER_SETUP>`, add:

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
  group_placement_radius 18
  min_distance_to_players 0
  max_distance_to_players 0
}
```

**3.** The villagers start scattered, 12 tiles or more from each other. No number is written, so each civilization gets its own.

From line 130, this goes out:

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

Take out, from line 137:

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

Take out, from line 145:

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

Take out, from line 160:

```rms
create_object CASTLE
{
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    12
}
```

**7.** No wolves either, for the same reason.

Take out, from line 808:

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

Take out, from line 818:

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

### 31

> **They ask:** Turn this map into a Nomad start, with no Town Center. Show me the changes one by one.
>
> > *[Map of 11,184 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** `nomad_resources` gives each player the price of a Town Center. `ai_info_map_type CUSTOM 1 0 0` tells the computer players that it is a Nomad map.

Line 4, under `<PLAYER_SETUP>`, add:

```rms
nomad_resources
ai_info_map_type CUSTOM 1 0 0
```

**2.** No Town Center: each player builds his own.

Take out, from line 72:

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

From line 80, this goes out:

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

Take out, from line 87:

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

Take out, from line 95:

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

Take out, from line 110:

```rms
create_object CASTLE
{
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    10
}
```

**7.** No wolves either, for the same reason.

Take out, from line 498:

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

Take out, from line 508:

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

### 32

> **They ask:** Make this map fit for Regicide. Only what changes.
>
> > *[Map of 20,879 characters, whole in the lesson itself.]*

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

### 33

> **They ask:** Two of us want to duel on this map. Make it fairer. It must stay as it is for other numbers of players. Show me the changes one by one.
>
> > *[Map of 17,806 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** Both players at 32 percent of the map from the middle, with no play. So neither of them begins nearer to it.

Line 53, inside `create_player_lands`, right after its `{`, add:

```rms
  if 2_PLAYER_GAME
    circle_radius 32 0
  endif
```

**2.** The boar could lie 12 to 22 tiles away, so one player could be 10 tiles worse off. Now it is 12 to 18.

Line 451, `max_distance_to_players 22`, becomes:

```rms
if 2_PLAYER_GAME
    max_distance_to_players 18
  else
    max_distance_to_players 22
  endif
```

**3.** The deer could lie 14 to 30 tiles away, so one player could be 16 tiles worse off. Now it is 14 to 20.

Line 838, `max_distance_to_players 30`, becomes:

```rms
if 2_PLAYER_GAME
    max_distance_to_players 20
  else
    max_distance_to_players 30
  endif
```

- For three players and more, everything is as before.
- The 6 tiles of play are my choice. Less is fairer, but if woods or water fill that ring, a mine may find no place.
- Make ten maps and compare the two sides. That tells you more than any rule.

I have read it, not played it.

---

### 34

> **They ask:** Turn this map into a Nomad start, with no Town Center. Show me the changes one by one.
>
> > *[Map of 7,160 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** `nomad_resources` gives each player the price of a Town Center. `ai_info_map_type CUSTOM 1 0 0` tells the computer players that it is a Nomad map.

Line 5, under `<PLAYER_SETUP>`, add:

```rms
nomad_resources
ai_info_map_type CUSTOM 1 0 0
```

**2.** No Town Center: each player builds his own.

Take out, from line 168:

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

From line 176, this goes out:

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

Take out, from line 183:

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

Take out, from line 193:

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

Take out, from line 208:

```rms
create_object CASTLE
{
set_place_for_every_player
min_distance_to_players 10
max_distance_to_players 11
}
```

**7.** No wolves either, for the same reason.

Take out, from line 380:

```rms
create_object WOLF
{
number_of_objects 2
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 32
max_distance_to_players 45
temp_min_distance_group_placement 10
}
```

**8.** No wolves either, for the same reason.

Take out, from line 419:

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
min_distance_group_placement 12
}
```

- How far the villagers scatter is my choice: change the 30 and the 12 as you like.
- The mines and the food stay where they were, so a player who builds near his first villagers finds them.

I have read it, not played it.

---

### 35

> **They ask:** Make this map fit for Regicide. Only what changes.
>
> > *[Map of 22,090 characters, whole in the lesson itself.]*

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

### 36

> **They ask:** We want to play Regicide on this map. Change what is needed. Show me the changes one by one.
>
> > *[Map of 23,285 characters, whole in the lesson itself.]*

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
    find_closest_to_map_center
  }
endif
```

- **The king is the one thing you must not forget:** in Regicide a player without a king has lost at once.
- The castle houses the extra villagers.

I have read it, not played it.

---

### 37

> **They ask:** Two of us want to duel on this map. Make it fairer. It must stay as it is for other numbers of players. Tell me what to change, I do it by hand.
>
> > *[Map of 7,752 characters, whole in the lesson itself.]*

**Vitruvius:** Both players at 34 percent of the map from the middle, with no play. So neither of them begins nearer to it.

Line 19, inside `create_player_lands`, right after its `{`, add:

```rms
  if 2_PLAYER_GAME
    circle_radius 34 0
  endif
```

- For three players and more, everything is as before.
- The mines at home were close enough already, so I left them.
- Make ten maps and compare the two sides. That tells you more than any rule.

I have read it, not played it.

---

### 38

> **They ask:** This is a Nomad map. Give me a version with the usual start: Town Center, villagers, scout. The whole script, please.
>
> > *[Map of 5,833 characters, whole in the lesson itself.]*

**Vitruvius:** - The Town Center is back, on the spot where the player begins.
- The villagers stand near it again, and the scout is there.
- `nomad_resources` is gone: nobody has to pay for a Town Center any more.

The whole map, for the usual start:

> *[Map of 6,666 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it.

---

### 39

> **They ask:** I want to play this as Nomad. What has to change? Show me the changes one by one.
>
> > *[Map of 7,234 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** `nomad_resources` gives each player the price of a Town Center. `ai_info_map_type CUSTOM 1 0 0` tells the computer players that it is a Nomad map.

Line 5, under `<PLAYER_SETUP>`, add:

```rms
nomad_resources
ai_info_map_type CUSTOM 1 0 0
```

**2.** No Town Center: each player builds his own.

Take out, from line 171:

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

From line 179, this goes out:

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

Take out, from line 186:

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

Take out, from line 196:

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

Take out, from line 211:

```rms
create_object CASTLE
{
set_place_for_every_player
min_distance_to_players 10
max_distance_to_players 11
}
```

**7.** No wolves either, for the same reason.

Take out, from line 380:

```rms
create_object WOLF
{
number_of_groups 3
number_of_objects 1
set_loose_grouping
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 15
min_distance_to_players 40
}
```

- How far the villagers scatter is my choice: change the 30 and the 12 as you like.
- The mines and the food stay where they were, so a player who builds near his first villagers finds them.

I have read it, not played it.

---

### 40

> **They ask:** Make this map fit for Regicide. Only what changes.
>
> > *[Map of 19,981 characters, whole in the lesson itself.]*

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

### 41

> **They ask:** I wrote `if 2_PLAYER_GAME` for my duel. Does it also work with `if 2_TEAM_GAME`?

**Vitruvius:** They ask two different things. `2_PLAYER_GAME` is true when two players are in the game. `2_TEAM_GAME` is true when there are two teams, and a team counts only if it has at least two players. So a duel is `2_PLAYER_GAME` and `0_TEAM_GAME`. Four against four is `8_PLAYER_GAME` and `2_TEAM_GAME`.

---

### 42

> **They ask:** This map has no king. Add what Regicide needs. Tell me what to change, I do it by hand.
>
> > *[Map of 5,038 characters, whole in the lesson itself.]*

**Vitruvius:** It belongs after the block of `SCOUT`, and counts only when Regicide is chosen.

```rms
if REGICIDE

create_object VILLAGER
{
number_of_objects 7
set_place_for_every_player
min_distance_to_players 6
max_distance_to_players 7
}

create_object KING
{
set_place_for_every_player
min_distance_to_players 6
max_distance_to_players 7
}

create_object CASTLE
{
set_place_for_every_player
min_distance_to_players 10
max_distance_to_players 11
}

endif
```

- **The king is the one thing you must not forget:** in Regicide a player without a king has lost at once.
- The castle houses the extra villagers.

I have read it, not played it.

---

### 43

> **They ask:** We want to play Regicide on this map. Change what is needed. Tell me what to change, I do it by hand.
>
> > *[Map of 13,182 characters, whole in the lesson itself.]*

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

### 44

> **They ask:** Make this map fit for Regicide. Only what changes.
>
> > *[Map of 17,390 characters, whole in the lesson itself.]*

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

### 45

> **They ask:** Make this map fit for Regicide. Tell me what to change, I do it by hand.
>
> > *[Map of 15,412 characters, whole in the lesson itself.]*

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
    terrain_to_place_on GRASS_CLIFFS
    min_distance_to_players 10
    set_circular_placement
    find_closest
    min_distance_group_placement 2
  }
endif
```

- **The king is the one thing you must not forget:** in Regicide a player without a king has lost at once.
- The castle houses the extra villagers.

I have read it, not played it.

---

### 46

> **They ask:** Two of us want to duel on this map. Make it fairer. It must stay as it is for other numbers of players. Only what changes.
>
> > *[Map of 12,685 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** Both players at 32 percent of the map from the middle, with no play. So neither of them begins nearer to it.

Line 24, inside `create_player_lands`, right after its `{`, add:

```rms
  if 2_PLAYER_GAME
    circle_radius 32 0
  endif
```

**2.** The gold could lie 25 to 35 tiles away, so one player could be 10 tiles worse off. Now it is 25 to 31.

Line 294, `max_distance_to_players    35`, becomes:

```rms
if 2_PLAYER_GAME
    max_distance_to_players 31
  else
    max_distance_to_players    35
  endif
```

**3.** The deer could lie 14 to 30 tiles away, so one player could be 16 tiles worse off. Now it is 14 to 20.

Line 361, `max_distance_to_players    30`, becomes:

```rms
if 2_PLAYER_GAME
    max_distance_to_players 20
  else
    max_distance_to_players    30
  endif
```

**4.** The deer could lie 14 to 30 tiles away, so one player could be 16 tiles worse off. Now it is 14 to 20.

Line 607, `max_distance_to_players    30`, becomes:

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

### 47

> **They ask:** Turn this map into a Nomad start, with no Town Center. The whole script, please.
>
> > *[Map of 5,188 characters, whole in the lesson itself.]*

**Vitruvius:** - The second word after the map type tells the computer players that this is a Nomad map. It must be 1.
- `nomad_resources` gives each player the price of a Town Center.
- No Town Center: each player builds his own.
- The villagers start scattered, 12 tiles or more from each other. No number is written, so each civilization gets its own.
- No scout: it would kill lonely villagers in the first minute.

The whole map, for Nomad:

> *[Map of 4,895 characters, whole in the lesson itself.]*

- How far the villagers scatter is my choice: change the 30 and the 12 as you like.
- The mines and the food stay where they were, so a player who builds near his first villagers finds them.

The rest I left as it was. I have read it, not played it.

---

### 48

> **They ask:** This is a Nomad map. Give me a version with the usual start: Town Center, villagers, scout. Give me the whole file.
>
> > *[Map of 15,886 characters, whole in the lesson itself.]*

**Vitruvius:** - The Town Center is back, on the spot where the player begins.
- The villagers stand near it again, and the scout is there.
- `nomad_resources` is gone: nobody has to pay for a Town Center any more.

The whole map, for the usual start:

> *[Map of 17,455 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it.

---

[Next page](variants_v1_02.md)
