# One map, another game: Nomad, Regicide, duel, teams, page 3 of 9

### 101

> **They ask:** Turn this map into a Nomad start, with no Town Center. Show me the changes one by one.
>
> > *[Map of 12,670 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** `nomad_resources` gives each player the price of a Town Center. `force_nomad_treaty` forbids fighting until all have built one, five minutes at most. `ai_info_map_type CUSTOM 1 0 0` tells the computer players that it is a Nomad map.

Line 8, under `<PLAYER_SETUP>`, add:

```rms
nomad_resources
force_nomad_treaty
ai_info_map_type CUSTOM 1 0 0
```

**2.** No Town Center: each player builds his own.

Take out, from line 114:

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

From line 122, this goes out:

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

Take out, from line 129:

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

Take out, from line 147:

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

Take out, from line 162:

```rms
create_object CASTLE
{
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    10
}
```

**7.** No wolves either, for the same reason.

Take out, from line 313:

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

Take out, from line 562:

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

### 102

> **They ask:** Turn this map into a Nomad start, with no Town Center. Give me the whole file.
>
> > *[Map of 5,565 characters, whole in the lesson itself.]*

**Vitruvius:** - `nomad_resources` gives each player the price of a Town Center. `force_nomad_treaty` forbids fighting until all have built one, five minutes at most. `ai_info_map_type CUSTOM 1 0 0` tells the computer players that it is a Nomad map.
- No Town Center: each player builds his own.
- The villagers start scattered, 12 tiles or more from each other. No number is written, so each civilization gets its own.
- No scout: it would kill lonely villagers in the first minute.
- In Regicide, a Nomad map may give the king without a castle, and then the extra villagers would have no houses.
- In Regicide, a Nomad map may give the king without a castle. Each player builds his own.
- No wolves either, for the same reason.

The whole map, for Nomad:

> *[Map of 4,830 characters, whole in the lesson itself.]*

- How far the villagers scatter is my choice: change the 30 and the 12 as you like.
- The mines and the food stay where they were, so a player who builds near his first villagers finds them.

The rest I left as it was. I have read it, not played it.

---

### 103

> **They ask:** Two of us want to duel on this map. Make it fairer. It must stay as it is for other numbers of players. Only what changes.
>
> > *[Map of 20,056 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** Both players at 36 percent of the map from the middle, with no play. So neither of them begins nearer to it.

Line 53, inside `create_player_lands`, right after its `{`, add:

```rms
  if 2_PLAYER_GAME
    circle_radius 36 0
  endif
```

**2.** The boar could lie 12 to 22 tiles away, so one player could be 10 tiles worse off. Now it is 12 to 18.

Line 339, `max_distance_to_players 22`, becomes:

```rms
if 2_PLAYER_GAME
    max_distance_to_players 18
  else
    max_distance_to_players 22
  endif
```

**3.** The deer could lie 14 to 30 tiles away, so one player could be 16 tiles worse off. Now it is 14 to 20.

Line 724, `max_distance_to_players 30`, becomes:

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

### 104

> **They ask:** We want to play Regicide on this map. Change what is needed. Tell me what to change, I do it by hand.
>
> > *[Map of 5,128 characters, whole in the lesson itself.]*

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

### 105

> **They ask:** Make a 1v1 version of this map, as fair as you can. It must stay as it is for other numbers of players. Tell me what to change, I do it by hand.
>
> > *[Map of 9,336 characters, whole in the lesson itself.]*

**Vitruvius:** Both players at 32 percent of the map from the middle, with no play. So neither of them begins nearer to it.

Line 21, inside `create_player_lands`, right after its `{`, add:

```rms
  if 2_PLAYER_GAME
    circle_radius 32 0
  endif
```

- For three players and more, everything is as before.
- The mines at home were close enough already, so I left them.
- Make ten maps and compare the two sides. That tells you more than any rule.

I have read it, not played it.

---

### 106

> **They ask:** What should be different on my map in Death Match?

**Vitruvius:** Take away what nobody has time for: berries, sheep, deer, boar, wolves, loose trees and shore fish. Everyone starts with 20,000 food and wood, 10,000 gold and 5,000 stone. Put those blocks between `if DEATH_MATCH`, `else` and `endif`, with nothing in the first half. Other games keep them all.

---

### 107

> **They ask:** We are eight, in two teams. Change this map for us. It must stay as it is for other numbers of players. Tell me what to change, I do it by hand.
>
> > *[Map of 12,670 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** Allies now stand side by side. They stand about 24 tiles apart, twice your `base_size` of 12.

Line 9, `random_placement  /* note this is only currently valid entry */`, becomes:

```rms
grouped_by_team  /* note this is only currently valid entry */
```

**2.** 8 relics for eight players, where there were 5.

Line 139, `number_of_objects            5`, becomes:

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

### 108

> **They ask:** Two of us want to duel on this map. Make it fairer. It must stay as it is for other numbers of players. Show me the changes one by one.
>
> > *[Map of 12,670 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** Both players at 34 percent of the map from the middle, with no play. So neither of them begins nearer to it.

Line 16, inside `create_player_lands`, right after its `{`, add:

```rms
  if 2_PLAYER_GAME
    circle_radius 34 0
  endif
```

**2.** The gold could lie 25 to 35 tiles away, so one player could be 10 tiles worse off. Now it is 25 to 31.

Line 225, `max_distance_to_players    35`, becomes:

```rms
if 2_PLAYER_GAME
    max_distance_to_players 31
  else
    max_distance_to_players    35
  endif
```

**3.** The deer could lie 14 to 30 tiles away, so one player could be 16 tiles worse off. Now it is 14 to 20.

Line 291, `max_distance_to_players    30`, becomes:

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

### 109

> **They ask:** We are eight, in two teams. Change this map for us. It must stay as it is for other numbers of players. Only what changes.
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

### 110

> **They ask:** Make a 4v4 version of this map, with the allies together. It must stay as it is for other numbers of players. Only what changes.
>
> > *[Map of 7,912 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** Allies now stand side by side. They stand about 18 tiles apart, twice your `base_size` of 9.

Line 7, `random_placement`, becomes:

```rms
grouped_by_team
```

**2.** 8 relics for eight players, where there were 5.

Line 470, `number_of_objects 5`, becomes:

```rms
if 8_PLAYER_GAME
    number_of_objects 8
  else
    number_of_objects 5
  endif
```

- The gold and stone in the field already grow with the map or the players, so I left them.
- How much more for eight is my choice, not a rule.
- `grouped_by_team` works only when "Team Together" is ticked in the lobby. It is ticked unless someone takes it out.

I have read it, not played it.

---

### 111

> **They ask:** Make a Nomad version of this map. Only what changes.
>
> > *[Map of 10,955 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** `nomad_resources` gives each player the price of a Town Center. `force_nomad_treaty` forbids fighting until all have built one, five minutes at most. `ai_info_map_type CUSTOM 1 0 0` tells the computer players that it is a Nomad map.

Line 4, under `<PLAYER_SETUP>`, add:

```rms
nomad_resources
force_nomad_treaty
ai_info_map_type CUSTOM 1 0 0
```

**2.** No Town Center: each player builds his own.

Take out, from line 69:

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

From line 77, this goes out:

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

Take out, from line 84:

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

Take out, from line 92:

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

Take out, from line 107:

```rms
create_object CASTLE
{
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    10
}
```

**7.** No wolves either, for the same reason.

Take out, from line 513:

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

Take out, from line 523:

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

### 112

> **They ask:** We play Death Match, and the sheep and berries are only in the way. Change that, but only for Death Match. Tell me what to change, I do it by hand.
>
> > *[Map of 5,215 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** Around the turkeys: this goes before the first of them.

Line 154, before `create_object TURKEY`, add:

```rms
if DEATH_MATCH
else
```

**2.** And this after the last.

Line 173, after the block of `TURKEY`, add:

```rms
endif
```

**3.** Around the deer, loose trees and shore fish: this goes before the first of them.

Line 193, before `create_object DEER`, add:

```rms
if DEATH_MATCH
else
```

**4.** And this after the last.

Line 229, after the block of `SHORE_FISH`, add:

```rms
endif
```

**5.** Around the berries: this goes before the first of them.

Line 249, before `create_object FORAGE`, add:

```rms
if DEATH_MATCH
else
```

**6.** And this after the last.

Line 260, after the block of `FORAGE`, add:

```rms
endif
```

- In Death Match everyone starts with 20,000 food and wood. Nobody has time for berries and sheep, and they stand in the way.
- The empty first half is right: when Death Match is chosen, nothing is placed. In every other game the `else` counts, and all stays as it was.

I have read it, not played it.

---

### 113

> **They ask:** We are eight, in two teams. Change this map for us. Tell me what to change, I do it by hand.
>
> > *[Map of 13,724 characters, whole in the lesson itself.]*

**Vitruvius:** Allies now stand side by side. They stand about 24 tiles apart, twice your `base_size` of 12.

Line 16, `random_placement`, becomes:

```rms
grouped_by_team
```

- `grouped_by_team` works only when "Team Together" is ticked in the lobby. It is ticked unless someone takes it out.

I have read it, not played it.

---

### 114

> **They ask:** Make this map fit for Regicide. Show me the changes one by one.
>
> > *[Map of 15,318 characters, whole in the lesson itself.]*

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

### 115

> **They ask:** Make a 4v4 version of this map, with the allies together. Show me the changes one by one.
>
> > *[Map of 22,632 characters, whole in the lesson itself.]*

**Vitruvius:** Allies now stand side by side. They stand about 24 tiles apart, twice your `base_size` of 12.

Line 14, `random_placement`, becomes:

```rms
grouped_by_team
```

- `grouped_by_team` works only when "Team Together" is ticked in the lobby. It is ticked unless someone takes it out.

I have read it, not played it.

---

### 116

> **They ask:** Make a 4v4 version of this map, with the allies together. It must stay as it is for other numbers of players. Only what changes.
>
> > *[Map of 19,145 characters, whole in the lesson itself.]*

**Vitruvius:** Allies now stand side by side. They stand about 20 tiles apart, twice your `base_size` of 10.

Line 2, `random_placement`, becomes:

```rms
grouped_by_team
```

- `grouped_by_team` works only when "Team Together" is ticked in the lobby. It is ticked unless someone takes it out.

I have read it, not played it.

---

### 117

> **They ask:** We are eight, in two teams. Change this map for us. It must stay as it is for other numbers of players. Show me the changes one by one.
>
> > *[Map of 15,978 characters, whole in the lesson itself.]*

**Vitruvius:** Allies now stand side by side. They stand about 28 tiles apart, twice your `base_size` of 14.

Line 10, `random_placement`, becomes:

```rms
grouped_by_team
```

- `grouped_by_team` works only when "Team Together" is ticked in the lobby. It is ticked unless someone takes it out.

I have read it, not played it.

---

### 118

> **They ask:** Make a 4v4 version of this map, with the allies together. Show me the changes one by one.
>
> > *[Map of 21,371 characters, whole in the lesson itself.]*

**Vitruvius:** Allies now stand side by side. They stand about 20 tiles apart, twice your `base_size` of 10.

Line 2, `random_placement`, becomes:

```rms
grouped_by_team
```

- `grouped_by_team` works only when "Team Together" is ticked in the lobby. It is ticked unless someone takes it out.

I have read it, not played it.

---

### 119

> **They ask:** Make a 1v1 version of this map, as fair as you can. It must stay as it is for other numbers of players. Show me the changes one by one.
>
> > *[Map of 21,972 characters, whole in the lesson itself.]*

**Vitruvius:** Both players at 32 percent of the map from the middle, with no play. So neither of them begins nearer to it.

Line 100, inside `create_player_lands`, right after its `{`, add:

```rms
  if 2_PLAYER_GAME
    circle_radius 32 0
  endif
```

- For three players and more, everything is as before.
- The mines at home were close enough already, so I left them.
- Make ten maps and compare the two sides. That tells you more than any rule.

I have read it, not played it.

---

### 120

> **They ask:** Make this map fit for Regicide. Give me the whole file.
>
> > *[Map of 4,859 characters, whole in the lesson itself.]*

**Vitruvius:** - It belongs after the block of `PINETREE`, and counts only when Regicide is chosen.

The whole map, for Regicide:

> *[Map of 5,216 characters, whole in the lesson itself.]*

- **The king is the one thing you must not forget:** in Regicide a player without a king has lost at once.
- The castle houses the extra villagers.

The rest I left as it was. I have read it, not played it.

---

### 121

> **They ask:** We want to play Regicide on this map. Change what is needed. Only what changes.
>
> > *[Map of 11,248 characters, whole in the lesson itself.]*

**Vitruvius:** It belongs after the block of `RELIC`, and counts only when Regicide is chosen.

```rms
if REGICIDE
create_object KING
{
  set_place_for_every_player
  min_distance_to_players      6
  max_distance_to_players      6
}
endif
```

- **The king is the one thing you must not forget:** in Regicide a player without a king has lost at once.

I have read it, not played it.

---

### 122

> **They ask:** Do I have to do anything for Empire Wars?

**Vitruvius:** Yes, or it plays like an ordinary game: the mode places almost nothing by itself. The usual start is a Town Center, a scout, 28 villagers already at work, two farms, a mill at the berries, a mining camp at the gold, three lumber camps, a blacksmith, a barracks and six houses, all inside `if EMPIRE_WARS`. That is a large piece of work. Ask me for it one camp at a time.

---

### 123

> **They ask:** This map has no king. Add what Regicide needs. Show me the changes one by one.
>
> > *[Map of 6,248 characters, whole in the lesson itself.]*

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

### 124

> **They ask:** Make a 1v1 version of this map, as fair as you can. It must stay as it is for other numbers of players. Show me the changes one by one.
>
> > *[Map of 12,945 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** Both players at 32 percent of the map from the middle, with no play. So neither of them begins nearer to it.

Line 14, inside `create_player_lands`, right after its `{`, add:

```rms
  if 2_PLAYER_GAME
    circle_radius 32 0
  endif
```

**2.** The gold could lie 25 to 35 tiles away, so one player could be 10 tiles worse off. Now it is 25 to 31.

Line 185, `max_distance_to_players    35`, becomes:

```rms
if 2_PLAYER_GAME
    max_distance_to_players 31
  else
    max_distance_to_players    35
  endif
```

**3.** The deer could lie 14 to 30 tiles away, so one player could be 16 tiles worse off. Now it is 14 to 20.

Line 229, `max_distance_to_players    30`, becomes:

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

### 125

> **They ask:** Make a Nomad version of this map. Only what changes.
>
> > *[Map of 15,860 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** `nomad_resources` gives each player the price of a Town Center. `force_nomad_treaty` forbids fighting until all have built one, five minutes at most.

Line 14, under `<PLAYER_SETUP>`, add:

```rms
nomad_resources
force_nomad_treaty
```

**2.** The second word after the map type tells the computer players that this is a Nomad map. It must be 1.

Line 16, `ai_info_map_type MEDITERRANEAN 0 0 0`, becomes:

```rms
ai_info_map_type MEDITERRANEAN 1 0 0
```

**3.** No Town Center: each player builds his own.

Take out, from line 274:

```rms
create_object TOWN_CENTER {
  set_place_for_every_player
  max_distance_to_players 0
}
```

**4.** The villagers start scattered, 12 tiles or more from each other. No number is written, so each civilization gets its own.

From line 279, this goes out:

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

Take out, from line 287:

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

Take out, from line 303:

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

Take out, from line 310:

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

### 126

> **They ask:** Is Nomad a game mode? Can I write `if NOMAD`?

**Vitruvius:** No. Nomad is not a mode that is chosen in the lobby, it is a kind of map: one where nobody starts with a Town Center. So there is nothing to ask for with `if`. Make a Nomad version as a file of its own.

---

### 127

> **They ask:** This is a Nomad map. Give me a version with the usual start: Town Center, villagers, scout. Give me the whole file.
>
> > *[Map of 4,914 characters, whole in the lesson itself.]*

**Vitruvius:** - The Town Center is back, on the spot where the player begins.
- The villagers stand near it again, and the scout is there.
- `nomad_resources` is gone: nobody has to pay for a Town Center any more.
- So is `force_nomad_treaty`.

The whole map, for the usual start:

> *[Map of 5,188 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it.

---

### 128

> **They ask:** Make a Nomad version of this map. Only what changes.
>
> > *[Map of 11,384 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** `nomad_resources` gives each player the price of a Town Center.

Line 9, under `<PLAYER_SETUP>`, add:

```rms
nomad_resources
```

**2.** The second word after the map type tells the computer players that this is a Nomad map. It must be 1.

Line 12, `ai_info_map_type MEDITERRANEAN 0 0 0`, becomes:

```rms
ai_info_map_type MEDITERRANEAN 1 0 0
```

**3.** No Town Center: each player builds his own.

Take out, from line 341:

```rms
create_object TOWN_CENTER
{
  set_place_for_every_player
  group_placement_radius      18
  min_distance_to_players      0
  max_distance_to_players      0
}
```

**4.** The villagers start scattered, 12 tiles or more from each other. No number is written, so each civilization gets its own.

From line 349, this goes out:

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

**5.** No scout: it would kill lonely villagers in the first minute.

Take out, from line 356:

```rms
create_object SCOUT
{
  number_of_objects        1
  set_place_for_every_player
  min_distance_to_players      7
  max_distance_to_players      9
}
```

**6.** No wolves either, for the same reason.

Take out, from line 535:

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

**7.** No wolves either, for the same reason.

Take out, from line 545:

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

### 129

> **They ask:** Turn this map into a Nomad start, with no Town Center. Show me the changes one by one.
>
> > *[Map of 17,247 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** `nomad_resources` gives each player the price of a Town Center.

Line 12, under `<PLAYER_SETUP>`, add:

```rms
nomad_resources
```

**2.** The second word after the map type tells the computer players that this is a Nomad map. It must be 1.

Line 14, `ai_info_map_type BLACK_FOREST 0 0 1`, becomes:

```rms
ai_info_map_type BLACK_FOREST 1 0 1
```

**3.** No Town Center: each player builds his own.

Take out, from line 195:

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

From line 203, this goes out:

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

Take out, from line 210:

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

Take out, from line 221:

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

Take out, from line 236:

```rms
create_object CASTLE
{
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    10
}
```

**8.** No wolves either, for the same reason.

Take out, from line 639:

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

Take out, from line 649:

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

### 130

> **They ask:** Two of us want to duel on this map. Make it fairer. It must stay as it is for other numbers of players. Only what changes.
>
> > *[Map of 5,215 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** Both players at 36 percent of the map from the middle, with no play. So neither of them begins nearer to it.

Line 14, inside `create_player_lands`, right after its `{`, add:

```rms
  if 2_PLAYER_GAME
    circle_radius 36 0
  endif
```

**2.** The gold could lie 13 to 24 tiles away, so one player could be 11 tiles worse off. Now it is 13 to 19.

Line 271, `max_distance_to_players 24`, becomes:

```rms
if 2_PLAYER_GAME
    max_distance_to_players 19
  else
    max_distance_to_players 24
  endif
```

**3.** The stone could lie 15 to 25 tiles away, so one player could be 10 tiles worse off. Now it is 15 to 21.

Line 285, `max_distance_to_players 25`, becomes:

```rms
if 2_PLAYER_GAME
    max_distance_to_players 21
  else
    max_distance_to_players 25
  endif
```

- For three players and more, everything is as before.
- The 6 tiles of play are my choice. Less is fairer, but if woods or water fill that ring, a mine may find no place.
- Make ten maps and compare the two sides. That tells you more than any rule.

I have read it, not played it.

---

### 131

> **They ask:** We want to play Regicide on this map. Change what is needed. Show me the changes one by one.
>
> > *[Map of 8,679 characters, whole in the lesson itself.]*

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

### 132

> **They ask:** We are eight, in two teams. Change this map for us. It must stay as it is for other numbers of players. Only what changes.
>
> > *[Map of 8,756 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** Allies now stand side by side.

Line 3, `random_placement`, becomes:

```rms
grouped_by_team
```

**2.** 5 relics for eight players, where there were 2.

Line 159, `number_of_objects              2`, becomes:

```rms
if 8_PLAYER_GAME
    number_of_objects 5
  else
    number_of_objects 2
  endif
```

**3.** 6 relics for eight players, where there were 3.

Line 408, `number_of_objects               3`, becomes:

```rms
if 8_PLAYER_GAME
    number_of_objects 6
  else
    number_of_objects 3
  endif
```

- How much more for eight is my choice, not a rule.
- `grouped_by_team` works only when "Team Together" is ticked in the lobby. It is ticked unless someone takes it out.

I have read it, not played it.

---

### 133

> **They ask:** Two of us want to duel on this map. Make it fairer. It must stay as it is for other numbers of players. Give me the whole file.
>
> > *[Map of 6,385 characters, whole in the lesson itself.]*

**Vitruvius:** - Both players at 36 percent of the map from the middle, with no play. So neither of them begins nearer to it.

The whole map, for duel:

> *[Map of 6,435 characters, whole in the lesson itself.]*

- For three players and more, everything is as before.
- The mines at home were close enough already, so I left them.
- Make ten maps and compare the two sides. That tells you more than any rule.

The rest I left as it was. I have read it, not played it.

---

### 134

> **They ask:** Make a Nomad version of this map. Give me the whole file.
>
> > *[Map of 4,942 characters, whole in the lesson itself.]*

**Vitruvius:** - `nomad_resources` gives each player the price of a Town Center. `force_nomad_treaty` forbids fighting until all have built one, five minutes at most. `ai_info_map_type CUSTOM 1 0 0` tells the computer players that it is a Nomad map.
- No Town Center: each player builds his own.
- The villagers start scattered, 12 tiles or more from each other. No number is written, so each civilization gets its own.
- No scout: it would kill lonely villagers in the first minute.
- In Regicide, a Nomad map may give the king without a castle, and then the extra villagers would have no houses.
- In Regicide, a Nomad map may give the king without a castle. Each player builds his own.
- No wolves either, for the same reason.

The whole map, for Nomad:

> *[Map of 4,391 characters, whole in the lesson itself.]*

- How far the villagers scatter is my choice: change the 30 and the 12 as you like.
- The mines and the food stay where they were, so a player who builds near his first villagers finds them.

The rest I left as it was. I have read it, not played it.

---

### 135

> **They ask:** This map has no king. Add what Regicide needs. Only what changes.
>
> > *[Map of 9,834 characters, whole in the lesson itself.]*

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

### 136

> **They ask:** Turn this map into a Nomad start, with no Town Center. Only what changes.
>
> > *[Map of 5,372 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** `nomad_resources` gives each player the price of a Town Center. `ai_info_map_type CUSTOM 1 0 0` tells the computer players that it is a Nomad map.

Line 5, under `<PLAYER_SETUP>`, add:

```rms
nomad_resources
ai_info_map_type CUSTOM 1 0 0
```

**2.** No Town Center: each player builds his own.

Take out, from line 80:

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

From line 88, this goes out:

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

Take out, from line 95:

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

Take out, from line 105:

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

Take out, from line 120:

```rms
create_object CASTLE
{
set_place_for_every_player
min_distance_to_players 10
max_distance_to_players 11
}
```

**7.** No wolves either, for the same reason.

Take out, from line 288:

```rms
create_object WOLF
{
number_of_groups 3
number_of_objects 1
set_loose_grouping
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 10
min_distance_to_players 40
}
```

- How far the villagers scatter is my choice: change the 30 and the 12 as you like.
- The mines and the food stay where they were, so a player who builds near his first villagers finds them.

I have read it, not played it.

---

### 137

> **They ask:** Turn this map into a Nomad start, with no Town Center. Show me the changes one by one.
>
> > *[Map of 5,485 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** `nomad_resources` gives each player the price of a Town Center. `force_nomad_treaty` forbids fighting until all have built one, five minutes at most. `ai_info_map_type CUSTOM 1 0 0` tells the computer players that it is a Nomad map.

Line 5, under `<PLAYER_SETUP>`, add:

```rms
nomad_resources
force_nomad_treaty
ai_info_map_type CUSTOM 1 0 0
```

**2.** No Town Center: each player builds his own.

Take out, from line 212:

```rms
create_object TOWN_CENTER
{
set_place_for_every_player
min_distance_to_players 0
max_distance_to_players 0
}
```

**3.** The villagers start scattered, 12 tiles or more from each other. No number is written, so each civilization gets its own.

From line 218, this goes out:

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

Take out, from line 224:

```rms
create_object SCOUT
{
set_place_for_every_player
min_distance_to_players 7
max_distance_to_players 9
}
```

**5.** In Regicide, a Nomad map may give the king without a castle, and then the extra villagers would have no houses.

Take out, from line 233:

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

Take out, from line 248:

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

### 138

> **They ask:** Make a 4v4 version of this map, with the allies together. It must stay as it is for other numbers of players. Show me the changes one by one.
>
> > *[Map of 17,247 characters, whole in the lesson itself.]*

**Vitruvius:** Allies now stand side by side. They stand about 26 tiles apart, twice your `base_size` of 13.

Line 13, `random_placement  /* note this is only currently valid entry */`, becomes:

```rms
grouped_by_team  /* note this is only currently valid entry */
```

- `grouped_by_team` works only when "Team Together" is ticked in the lobby. It is ticked unless someone takes it out.

I have read it, not played it.

---

### 139

> **They ask:** Make a 4v4 version of this map, with the allies together. Tell me what to change, I do it by hand.
>
> > *[Map of 5,215 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** Allies now stand side by side. They stand about 28 tiles apart, twice your `base_size` of 14.

Line 7, `random_placement`, becomes:

```rms
grouped_by_team
```

**2.** 2 gold mines in the field for eight players, where there were 1.

Line 293, `number_of_groups 1`, becomes:

```rms
number_of_groups 2
```

- How much more for eight is my choice, not a rule.
- `grouped_by_team` works only when "Team Together" is ticked in the lobby. It is ticked unless someone takes it out.

I have read it, not played it.

---

### 140

> **They ask:** Turn this map into a Nomad start, with no Town Center. Tell me what to change, I do it by hand.
>
> > *[Map of 14,716 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** `nomad_resources` gives each player the price of a Town Center. `force_nomad_treaty` forbids fighting until all have built one, five minutes at most.

Line 39, under `<PLAYER_SETUP>`, add:

```rms
nomad_resources
force_nomad_treaty
```

**2.** The second word after the map type tells the computer players that this is a Nomad map. It must be 1.

Line 42, `ai_info_map_type ARENA 0 0 0`, becomes:

```rms
ai_info_map_type ARENA 1 0 0
```

**3.** No Town Center: each player builds his own.

Take out, from line 177:

```rms
create_object TOWN_CENTER {
  set_place_for_every_player
  max_distance_to_players 0
}
```

**4.** The villagers start scattered, 12 tiles or more from each other. No number is written, so each civilization gets its own.

From line 204, this goes out:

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

Take out, from line 212:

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

Take out, from line 228:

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

Take out, from line 235:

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

Take out, from line 565:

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

Take out, from line 575:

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

### 141

> **They ask:** Turn this map into a Nomad start, with no Town Center. Only what changes.
>
> > *[Map of 5,564 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** `nomad_resources` gives each player the price of a Town Center. `force_nomad_treaty` forbids fighting until all have built one, five minutes at most. `ai_info_map_type CUSTOM 1 0 0` tells the computer players that it is a Nomad map.

Line 5, under `<PLAYER_SETUP>`, add:

```rms
nomad_resources
force_nomad_treaty
ai_info_map_type CUSTOM 1 0 0
```

**2.** No Town Center: each player builds his own.

Take out, from line 134:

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

From line 142, this goes out:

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

Take out, from line 149:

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

Take out, from line 179:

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

Take out, from line 194:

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

### 142

> **They ask:** Make this map fit for Regicide. Show me the changes one by one.
>
> > *[Map of 18,518 characters, whole in the lesson itself.]*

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

### 143

> **They ask:** Turn this map into a Nomad start, with no Town Center. Only what changes.
>
> > *[Map of 18,641 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** `nomad_resources` gives each player the price of a Town Center. `force_nomad_treaty` forbids fighting until all have built one, five minutes at most.

Line 44, under `<PLAYER_SETUP>`, add:

```rms
nomad_resources
force_nomad_treaty
```

**2.** The second word after the map type tells the computer players that this is a Nomad map. It must be 1.

Line 55, `ai_info_map_type MEDITERRANEAN 0 0 0`, becomes:

```rms
ai_info_map_type MEDITERRANEAN 1 0 0
```

**3.** No Town Center: each player builds his own.

Take out, from line 392:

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

From line 400, this goes out:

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

Take out, from line 407:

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

Take out, from line 415:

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

Take out, from line 430:

```rms
create_object CASTLE
{
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    12
}
```

**8.** No wolves either, for the same reason.

Take out, from line 755:

```rms
create_object WOLF
{
number_of_objects 2
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 30
max_distance_to_players 40
min_distance_group_placement 20
}
```

**9.** No wolves either, for the same reason.

Take out, from line 765:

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

**10.** No wolves either, for the same reason.

Take out, from line 933:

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

**11.** No wolves either, for the same reason.

Take out, from line 943:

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

### 144

> **They ask:** This map has no king. Add what Regicide needs. Only what changes.
>
> > *[Map of 21,430 characters, whole in the lesson itself.]*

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

### 145

> **They ask:** Make a Nomad version of this map. Only what changes.
>
> > *[Map of 7,703 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** `nomad_resources` gives each player the price of a Town Center. `ai_info_map_type CUSTOM 1 0 0` tells the computer players that it is a Nomad map.

Line 10, under `<PLAYER_SETUP>`, add:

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
  min_distance_to_players 0
  max_distance_to_players 0
}
```

**3.** No scout: it would kill lonely villagers in the first minute.

Take out, from line 188:

```rms
create_object SCOUT
{
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}
```

**4.** The villagers start scattered, 12 tiles or more from each other. No number is written, so each civilization gets its own.

From line 194, this goes out:

```rms
create_object VILLAGER /* default is 3 */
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

**5.** No wolves either, for the same reason.

Take out, from line 296:

```rms
create_object WOLF
{
  number_of_objects 4
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 30
  max_distance_to_players 40
}
```

**6.** In Regicide, a Nomad map may give the king without a castle, and then the extra villagers would have no houses.

Take out, from line 338:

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

Take out, from line 351:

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

[Next page](variants_v1_04.md)
