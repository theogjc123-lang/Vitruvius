# One map, another game: Nomad, Regicide, duel, teams, page 4 of 9

### 146

> **They ask:** Make this map fit for Regicide. Tell me what to change, I do it by hand.
>
> > *[Map of 17,267 characters, whole in the lesson itself.]*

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

### 147

> **They ask:** We are eight, in two teams. Change this map for us. Tell me what to change, I do it by hand.
>
> > *[Map of 18,386 characters, whole in the lesson itself.]*

**Vitruvius:** Allies now stand side by side. They stand about 18 tiles apart, twice your `base_size` of 9.

Line 3, `random_placement`, becomes:

```rms
grouped_by_team
```

- The gold and stone in the field already grow with the map or the players, so I left them.
- `grouped_by_team` works only when "Team Together" is ticked in the lobby. It is ticked unless someone takes it out.

I have read it, not played it.

---

### 148

> **They ask:** Two of us want to duel on this map. Make it fairer. Only what changes.
>
> > *[Map of 20,056 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** Both players at 36 percent of the map from the middle, with no play. So neither of them begins nearer to it.

Line 53, inside `create_player_lands`, right after its `{`, add:

```rms
  circle_radius 36 0
```

**2.** The boar could lie 12 to 22 tiles away, so one player could be 10 tiles worse off. Now it is 12 to 18.

Line 339, `max_distance_to_players 22`, becomes:

```rms
max_distance_to_players 18
```

**3.** The deer could lie 14 to 30 tiles away, so one player could be 16 tiles worse off. Now it is 14 to 20.

Line 724, `max_distance_to_players 30`, becomes:

```rms
max_distance_to_players 20
```

- The 6 tiles of play are my choice. Less is fairer, but if woods or water fill that ring, a mine may find no place.
- Make ten maps and compare the two sides. That tells you more than any rule.

I have read it, not played it.

---

### 149

> **They ask:** Make this map fit for Death Match. Show me the changes one by one.
>
> > *[Map of 16,689 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** Around the loose trees: this goes before the first of them.

Line 543, before `create_object OAKTREE {`, add:

```rms
if DEATH_MATCH
else
```

**2.** And this after the last.

Line 552, after the block of `OAKTREE`, add:

```rms
endif
```

**3.** Around the pig: this goes before the first of them.

Line 613, before `create_object DLC_PIG {`, add:

```rms
if DEATH_MATCH
else
```

**4.** And this after the last.

Line 622, after the block of `DLC_PIG`, add:

```rms
endif
```

**5.** Around the loose trees: this goes before the first of them.

Line 651, before `create_object PALMTREE {`, add:

```rms
if DEATH_MATCH
else
```

**6.** And this after the last.

Line 666, after the block of `PALMTREE`, add:

```rms
endif
```

- In Death Match everyone starts with 20,000 food and wood. Nobody has time for berries and sheep, and they stand in the way.
- The empty first half is right: when Death Match is chosen, nothing is placed. In every other game the `else` counts, and all stays as it was.

I have read it, not played it.

---

### 150

> **They ask:** We are eight, in two teams. Change this map for us. The whole script, please.
>
> > *[Map of 6,687 characters, whole in the lesson itself.]*

**Vitruvius:** - Allies now stand side by side. They stand about 14 tiles apart, twice your `base_size` of 7.
- 8 relics for eight players, where there were 5.

The whole map, for four against four:

> *[Map of 6,675 characters, whole in the lesson itself.]*

- How much more for eight is my choice, not a rule.
- `grouped_by_team` works only when "Team Together" is ticked in the lobby. It is ticked unless someone takes it out.

The rest I left as it was. I have read it, not played it.

---

### 151

> **They ask:** Make a Nomad version of this map. Give me the whole file.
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
>
> if REGICIDE
> create_object KING
> {
>   set_place_for_every_player
>   find_closest
> }
> endif
> ```

**Vitruvius:** - The second word after the map type tells the computer players that this is a Nomad map. It must be 1.
- `nomad_resources` gives each player the price of a Town Center. `force_nomad_treaty` forbids fighting until all have built one, five minutes at most.
- No Town Center: each player builds his own.
- The villagers start scattered, 12 tiles or more from each other. No number is written, so each civilization gets its own.

The whole map, for Nomad:

```rms
/* =================================================================================================== */
<PLAYER_SETUP>
nomad_resources
force_nomad_treaty
grouped_by_team
ai_info_map_type CUSTOM 1 1 0
behavior_version 1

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
create_terrain FOREST
{
  base_terrain GRASS
  land_percent 100
  number_of_clumps 9320
}
create_terrain FOREST
{
  base_terrain GRASS
  land_percent 100
  number_of_clumps 9320
}
create_terrain FOREST
{
  base_terrain GRASS
  land_percent 100
  number_of_clumps 9320
}
create_terrain FOREST
{
  base_terrain GRASS
  land_percent 100
  number_of_clumps 9320
}

<OBJECTS_GENERATION>

create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 30
  temp_min_distance_group_placement 12
  avoid_forest_zone 2
}

if REGICIDE
create_object KING
{
  set_place_for_every_player
  find_closest
}
endif
```

- How far the villagers scatter is my choice: change the 30 and the 12 as you like.
- The mines and the food stay where they were, so a player who builds near his first villagers finds them.

The rest I left as it was. I have read it, not played it.

---

### 152

> **They ask:** Two of us want to duel on this map. Make it fairer. Only what changes.
>
> > *[Map of 8,217 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** Both players at 36 percent of the map from the middle, with no play. So neither of them begins nearer to it.

Line 16, inside `create_player_lands`, right after its `{`, add:

```rms
  circle_radius 36 0
```

**2.** The deer could lie 14 to 30 tiles away, so one player could be 16 tiles worse off. Now it is 14 to 20.

Line 239, `max_distance_to_players 30`, becomes:

```rms
max_distance_to_players 20
```

**3.** The gold could lie 25 to 35 tiles away, so one player could be 10 tiles worse off. Now it is 25 to 31.

Line 302, `max_distance_to_players       35`, becomes:

```rms
max_distance_to_players 31
```

- The 6 tiles of play are my choice. Less is fairer, but if woods or water fill that ring, a mine may find no place.
- Make ten maps and compare the two sides. That tells you more than any rule.

I have read it, not played it.

---

### 153

> **They ask:** Turn this map into a Nomad start, with no Town Center. Only what changes.
>
> > *[Map of 16,740 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** `nomad_resources` gives each player the price of a Town Center.

Line 5, under `<PLAYER_SETUP>`, add:

```rms
nomad_resources
```

**2.** The second word after the map type tells the computer players that this is a Nomad map. It must be 1.

Line 7, `ai_info_map_type ARABIA 0 0 1`, becomes:

```rms
ai_info_map_type ARABIA 1 0 1
```

**3.** No Town Center: each player builds his own.

Take out, from line 182:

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

From line 190, this goes out:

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

Take out, from line 197:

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

Take out, from line 206:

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

Take out, from line 221:

```rms
create_object CASTLE
{
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    10
}
```

**8.** No jaguars either, for the same reason.

Take out, from line 402:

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

**9.** No wolves either, for the same reason.

Take out, from line 411:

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

**10.** No wolves either, for the same reason.

Take out, from line 421:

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

### 154

> **They ask:** We want to play Regicide on this map. Change what is needed. Only what changes.
>
> > *[Map of 16,588 characters, whole in the lesson itself.]*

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

### 155

> **They ask:** This map has no king. Add what Regicide needs. Show me the changes one by one.
>
> > *[Map of 12,527 characters, whole in the lesson itself.]*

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

### 156

> **They ask:** Make a 4v4 version of this map, with the allies together. It must stay as it is for other numbers of players. Tell me what to change, I do it by hand.
>
> > *[Map of 19,864 characters, whole in the lesson itself.]*

**Vitruvius:** Allies now stand side by side.

Line 50, `random_placement`, becomes:

```rms
grouped_by_team
```

- `grouped_by_team` works only when "Team Together" is ticked in the lobby. It is ticked unless someone takes it out.

I have read it, not played it.

---

### 157

> **They ask:** This map has no king. Add what Regicide needs. Tell me what to change, I do it by hand.
>
> > *[Map of 14,919 characters, whole in the lesson itself.]*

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
    terrain_to_place_on DLC_ROCK
    find_closest
    ignore_terrain_restrictions
    min_distance_group_placement 2
  }
endif
```

- **The king is the one thing you must not forget:** in Regicide a player without a king has lost at once.
- The castle houses the extra villagers.

I have read it, not played it.

---

### 158

> **They ask:** Two of us want to duel on this map. Make it fairer. It must stay as it is for other numbers of players. Tell me what to change, I do it by hand.
>
> > *[Map of 16,634 characters, whole in the lesson itself.]*

**Vitruvius:** Both players at 34 percent of the map from the middle, with no play. So neither of them begins nearer to it.

Line 22, inside `create_player_lands`, right after its `{`, add:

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

### 159

> **They ask:** Make a 1v1 version of this map, as fair as you can. It must stay as it is for other numbers of players. Only what changes.
>
> > *[Map of 17,933 characters, whole in the lesson itself.]*

**Vitruvius:** Both players at 34 percent of the map from the middle, with no play. So neither of them begins nearer to it.

Line 76, inside `create_player_lands`, right after its `{`, add:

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

### 160

> **They ask:** I want to play this as Nomad. What has to change? Give me the whole file.
>
> > *[Map of 6,025 characters, whole in the lesson itself.]*

**Vitruvius:** - `nomad_resources` gives each player the price of a Town Center. `ai_info_map_type CUSTOM 1 0 0` tells the computer players that it is a Nomad map.
- No Town Center: each player builds his own.
- The villagers start scattered, 12 tiles or more from each other. No number is written, so each civilization gets its own.
- No scout: it would kill lonely villagers in the first minute.

The whole map, for Nomad:

> *[Map of 5,929 characters, whole in the lesson itself.]*

- How far the villagers scatter is my choice: change the 30 and the 12 as you like.
- The mines and the food stay where they were, so a player who builds near his first villagers finds them.

The rest I left as it was. I have read it, not played it.

---

### 161

> **They ask:** Two of us want to duel on this map. Make it fairer. Tell me what to change, I do it by hand.
>
> > *[Map of 10,955 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** Both players at 36 percent of the map from the middle, with no play. So neither of them begins nearer to it.

Line 14, inside `create_player_lands`, right after its `{`, add:

```rms
  circle_radius 36 0
```

**2.** The deer could lie 14 to 30 tiles away, so one player could be 16 tiles worse off. Now it is 14 to 20.

Line 196, `max_distance_to_players 30`, becomes:

```rms
max_distance_to_players 20
```

**3.** The gold could lie 25 to 35 tiles away, so one player could be 10 tiles worse off. Now it is 25 to 31.

Line 259, `max_distance_to_players       35`, becomes:

```rms
max_distance_to_players 31
```

- The 6 tiles of play are my choice. Less is fairer, but if woods or water fill that ring, a mine may find no place.
- Make ten maps and compare the two sides. That tells you more than any rule.

I have read it, not played it.

---

### 162

> **They ask:** Make a 4v4 version of this map, with the allies together. It must stay as it is for other numbers of players. Only what changes.
>
> > *[Map of 17,683 characters, whole in the lesson itself.]*

**Vitruvius:** Allies now stand side by side. They stand about 16 tiles apart, twice your `base_size` of 8.

Line 45, `random_placement #define TWO_RIVERS`, becomes:

```rms
grouped_by_team #define TWO_RIVERS
```

- `grouped_by_team` works only when "Team Together" is ticked in the lobby. It is ticked unless someone takes it out.

I have read it, not played it.

---

### 163

> **They ask:** Make a 1v1 version of this map, as fair as you can. It must stay as it is for other numbers of players. Tell me what to change, I do it by hand.
>
> > *[Map of 5,828 characters, whole in the lesson itself.]*

**Vitruvius:** Both players at 34 percent of the map from the middle, with no play. So neither of them begins nearer to it.

Line 107, inside `create_player_lands`, right after its `{`, add:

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

### 164

> **They ask:** This is a Nomad map. Give me a version with the usual start: Town Center, villagers, scout. The whole script, please.
>
> > *[Map of 5,172 characters, whole in the lesson itself.]*

**Vitruvius:** - The Town Center is back, on the spot where the player begins.
- The villagers stand near it again, and the scout is there.
- `nomad_resources` is gone: nobody has to pay for a Town Center any more.
- So is `force_nomad_treaty`.

The whole map, for the usual start:

> *[Map of 5,485 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it.

---

### 165

> **They ask:** Make a 4v4 version of this map, with the allies together. Give me the whole file.
>
> > *[Map of 5,565 characters, whole in the lesson itself.]*

**Vitruvius:** - Allies now stand side by side. They stand about 18 tiles apart, twice your `base_size` of 9.
- 8 relics for eight players, where there were 5.

The whole map, for four against four:

> *[Map of 5,564 characters, whole in the lesson itself.]*

- The gold and stone in the field already grow with the map or the players, so I left them.
- How much more for eight is my choice, not a rule.
- `grouped_by_team` works only when "Team Together" is ticked in the lobby. It is ticked unless someone takes it out.

The rest I left as it was. I have read it, not played it.

---

### 166

> **They ask:** Turn this map into a Nomad start, with no Town Center. Show me the changes one by one.
>
> > *[Map of 5,828 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** `nomad_resources` gives each player the price of a Town Center. `force_nomad_treaty` forbids fighting until all have built one, five minutes at most. `ai_info_map_type CUSTOM 1 0 0` tells the computer players that it is a Nomad map.

Line 5, under `<PLAYER_SETUP>`, add:

```rms
nomad_resources
force_nomad_treaty
ai_info_map_type CUSTOM 1 0 0
```

**2.** No Town Center: each player builds his own.

Take out, from line 151:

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

From line 159, this goes out:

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

Take out, from line 166:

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

- How far the villagers scatter is my choice: change the 30 and the 12 as you like.
- The mines and the food stay where they were, so a player who builds near his first villagers finds them.

I have read it, not played it.

---

### 167

> **They ask:** Make this map fit for Regicide. Show me the changes one by one.
>
> > *[Map of 14,950 characters, whole in the lesson itself.]*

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

### 168

> **They ask:** Make this map fit for Death Match. Only what changes.
>
> > *[Map of 6,687 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** Around the sheep and deer: this goes before the first of them.

Line 209, before `create_object SHEEP`, add:

```rms
if DEATH_MATCH
else
```

**2.** And this after the last.

Line 240, after the block of `DEER`, add:

```rms
endif
```

**3.** Around the loose trees: this goes before the first of them.

Line 320, before `create_object OAKTREE`, add:

```rms
if DEATH_MATCH
else
```

**4.** And this after the last.

Line 329, after the block of `OAKTREE`, add:

```rms
endif
```

**5.** Around the shore fish: this goes before the first of them.

Line 375, before `create_object SHORE_FISH`, add:

```rms
if DEATH_MATCH
else
```

**6.** And this after the last.

Line 381, after the block of `SHORE_FISH`, add:

```rms
endif
```

- In Death Match everyone starts with 20,000 food and wood. Nobody has time for berries and sheep, and they stand in the way.
- The empty first half is right: when Death Match is chosen, nothing is placed. In every other game the `else` counts, and all stays as it was.

I have read it, not played it.

---

### 169

> **They ask:** This map has no king. Add what Regicide needs. Show me the changes one by one.
>
> > *[Map of 7,555 characters, whole in the lesson itself.]*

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

### 170

> **They ask:** Make a 4v4 version of this map, with the allies together. It must stay as it is for other numbers of players. Only what changes.
>
> > *[Map of 22,803 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** Allies now stand side by side. They stand about 16 tiles apart, twice your `base_size` of 8.

Line 8, `random_placement  /* note this is only currently valid entry */`, becomes:

```rms
grouped_by_team  /* note this is only currently valid entry */
```

**2.** 8 relics for eight players, where there were 5.

Line 207, `number_of_objects            5`, becomes:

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

### 171

> **They ask:** Make a Nomad version of this map. Tell me what to change, I do it by hand.
>
> > *[Map of 14,850 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** `nomad_resources` gives each player the price of a Town Center.

Line 4, under `<PLAYER_SETUP>`, add:

```rms
nomad_resources
```

**2.** The second word after the map type tells the computer players that this is a Nomad map. It must be 1.

Line 6, `ai_info_map_type CUSTOM 0 0 0`, becomes:

```rms
ai_info_map_type CUSTOM 1 0 0
```

**3.** No Town Center: each player builds his own.

Take out, from line 193:

```rms
create_object TOWN_CENTER {
  set_place_for_every_player
  max_distance_to_players 0
}
```

**4.** The villagers start scattered, 12 tiles or more from each other. No number is written, so each civilization gets its own.

From line 198, this goes out:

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

Take out, from line 206:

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

Take out, from line 246:

```rms
create_object VILLAGER {
    number_of_objects 7
    set_place_for_every_player
    min_distance_to_players 6
    max_distance_to_players 7
    set_circular_placement
  }
```

**7.** In Regicide, a Nomad map may give the king without a castle. Each player builds his own.

Take out, from line 253:

```rms
create_object CASTLE {
    set_place_for_every_player
    min_distance_to_players 10
    max_distance_to_players 10
    set_circular_placement
    min_distance_group_placement 2
    avoid_actor_area 1
  }
```

**8.** No wolves either, for the same reason.

Take out, from line 559:

```rms
create_object WOLF {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  start_random
    percent_chance 33
      min_distance_to_players 30
      max_distance_to_players 33
    percent_chance 33
      min_distance_to_players 34
      max_distance_to_players 37
    percent_chance 34
      min_distance_to_players 37
      max_distance_to_players 40
  end_random
  set_circular_placement
  temp_min_distance_group_placement 15
  avoid_forest_zone 2
}
```

**9.** No wolves either, for the same reason.

Take out, from line 580:

```rms
create_object WOLF {
  number_of_groups 9999
  set_loose_grouping
  start_random
    percent_chance 75  number_of_objects 1
    percent_chance 25  number_of_objects 2
  end_random
  set_gaia_object_only
  min_distance_group_placement 1
  temp_min_distance_group_placement 60
  avoid_forest_zone 2
  min_distance_to_players 40
  set_circular_placement
}
```

- How far the villagers scatter is my choice: change the 30 and the 12 as you like.
- The mines and the food stay where they were, so a player who builds near his first villagers finds them.

I have read it, not played it.

---

### 172

> **They ask:** Make this map fit for Death Match. Tell me what to change, I do it by hand.
>
> > *[Map of 9,336 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** Around the berries: this goes before the first of them.

Line 254, before `create_object FORAGE`, add:

```rms
if DEATH_MATCH
else
```

**2.** And this after the last.

Line 265, after the block of `FORAGE`, add:

```rms
endif
```

**3.** Around the sheep, deer, loose trees and berries: this goes before the first of them.

Line 294, before `create_object SHEEP`, add:

```rms
if DEATH_MATCH
else
```

**4.** And this after the last.

Line 399, after the block of `FORAGE`, add:

```rms
endif
```

**5.** Around the shore fish: this goes before the first of them.

Line 458, before `create_object SHORE_FISH`, add:

```rms
if DEATH_MATCH
else
```

**6.** And this after the last.

Line 464, after the block of `SHORE_FISH`, add:

```rms
endif
```

- In Death Match everyone starts with 20,000 food and wood. Nobody has time for berries and sheep, and they stand in the way.
- The empty first half is right: when Death Match is chosen, nothing is placed. In every other game the `else` counts, and all stays as it was.

I have read it, not played it.

---

### 173

> **They ask:** We want to play Regicide on this map. Change what is needed. Tell me what to change, I do it by hand.
>
> > *[Map of 16,147 characters, whole in the lesson itself.]*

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

### 174

> **They ask:** Make a Nomad version of this map. Only what changes.
>
> > *[Map of 16,689 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** `nomad_resources` gives each player the price of a Town Center. `force_nomad_treaty` forbids fighting until all have built one, five minutes at most.

Line 4, under `<PLAYER_SETUP>`, add:

```rms
nomad_resources
force_nomad_treaty
```

**2.** The second word after the map type tells the computer players that this is a Nomad map. It must be 1.

Line 7, `ai_info_map_type CUSTOM 0 0 0`, becomes:

```rms
ai_info_map_type CUSTOM 1 0 0
```

**3.** No Town Center: each player builds his own.

Take out, from line 498:

```rms
create_object TOWN_CENTER {
  set_place_for_every_player
  max_distance_to_players 0
}
```

**4.** The villagers start scattered, 12 tiles or more from each other. No number is written, so each civilization gets its own.

From line 503, this goes out:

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

Take out, from line 511:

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

Take out, from line 527:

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

Take out, from line 534:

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

### 175

> **They ask:** We are eight, in two teams. Change this map for us. Only what changes.
>
> > *[Map of 14,850 characters, whole in the lesson itself.]*

**Vitruvius:** Allies now stand side by side.

Line 5, `random_placement`, becomes:

```rms
grouped_by_team
```

- `grouped_by_team` works only when "Team Together" is ticked in the lobby. It is ticked unless someone takes it out.

I have read it, not played it.

---

### 176

> **They ask:** We want to play Regicide on this map. Change what is needed. Only what changes.
>
> > *[Map of 15,919 characters, whole in the lesson itself.]*

**Vitruvius:** It belongs after the block of `WATER`, and counts only when Regicide is chosen.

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

### 177

> **They ask:** Make a Nomad version of this map. Only what changes.
>
> > *[Map of 19,429 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** `nomad_resources` gives each player the price of a Town Center. `ai_info_map_type CUSTOM 1 0 0` tells the computer players that it is a Nomad map.

Line 7, under `<PLAYER_SETUP>`, add:

```rms
nomad_resources
ai_info_map_type CUSTOM 1 0 0
```

**2.** No Town Center: each player builds his own.

Take out, from line 205:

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

From line 213, this goes out:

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

Take out, from line 220:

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

Take out, from line 251:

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

Take out, from line 266:

```rms
create_object CASTLE
{
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    10
}
```

**7.** No jaguars either, for the same reason.

Take out, from line 448:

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

Take out, from line 458:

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

Take out, from line 814:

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

Take out, from line 831:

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

### 178

> **They ask:** Make a 1v1 version of this map, as fair as you can. It must stay as it is for other numbers of players. Show me the changes one by one.
>
> > *[Map of 18,811 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** The gold could lie 17 to 28 tiles away, so one player could be 11 tiles worse off. Now it is 17 to 23.

Line 366, `max_distance_to_players 28`, becomes:

```rms
if 2_PLAYER_GAME
    max_distance_to_players 23
  else
    max_distance_to_players 28
  endif
```

**2.** The stone could lie 13 to 24 tiles away, so one player could be 11 tiles worse off. Now it is 13 to 19.

Line 385, `max_distance_to_players 24`, becomes:

```rms
if 2_PLAYER_GAME
    max_distance_to_players 19
  else
    max_distance_to_players 24
  endif
```

- For three players and more, everything is as before.
- The 6 tiles of play are my choice. Less is fairer, but if woods or water fill that ring, a mine may find no place.
- Make ten maps and compare the two sides. That tells you more than any rule.

I have read it, not played it.

---

### 179

> **They ask:** In what order do I make several versions of one map?

**Vitruvius:** Keep one file as the mother of all, and change her first.

1. **Modes of the lobby** (Regicide, Death Match, Empire Wars) go into the same file, with `if`.
2. **Numbers of players** too: `if 2_PLAYER_GAME`, `if 8_PLAYER_GAME`.
3. **Nomad** is a file of its own, because nothing in the lobby tells the map of it.

When you mend something, mend it in the mother, and make the Nomad file again from her. Otherwise you have two maps that grow apart.

---

### 180

> **They ask:** Make this map fit for Regicide. Tell me what to change, I do it by hand.
>
> > *[Map of 6,764 characters, whole in the lesson itself.]*

**Vitruvius:** It belongs after the block of `STRAGGLER`, and counts only when Regicide is chosen.

```rms
if REGICIDE
create_object KING
{
  set_place_for_every_player      /* Places King for each player land */
  find_closest                     /* Placed at closest valid location to land origin */
}
endif
```

- **The king is the one thing you must not forget:** in Regicide a player without a king has lost at once.

I have read it, not played it.

---

### 181

> **They ask:** Make a 1v1 version of this map, as fair as you can. Show me the changes one by one.
>
> > *[Map of 14,732 characters, whole in the lesson itself.]*

**Vitruvius:** Both players at 34 percent of the map from the middle, with no play. So neither of them begins nearer to it.

Line 58, inside `create_player_lands`, right after its `{`, add:

```rms
  circle_radius 34 0
```

- The mines at home were close enough already, so I left them.
- Make ten maps and compare the two sides. That tells you more than any rule.

I have read it, not played it.

---

### 182

> **They ask:** Two of us want to duel on this map. Make it fairer. It must stay as it is for other numbers of players. Show me the changes one by one.
>
> > *[Map of 7,703 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** Both players at 34 percent of the map from the middle, with no play. So neither of them begins nearer to it.

Line 16, inside `create_player_lands`, right after its `{`, add:

```rms
  if 2_PLAYER_GAME
    circle_radius 34 0
  endif
```

**2.** The gold could lie 25 to 35 tiles away, so one player could be 10 tiles worse off. Now it is 25 to 31.

Line 231, `max_distance_to_players 35`, becomes:

```rms
if 2_PLAYER_GAME
    max_distance_to_players 31
  else
    max_distance_to_players 35
  endif
```

**3.** The deer could lie 14 to 30 tiles away, so one player could be 16 tiles worse off. Now it is 14 to 20.

Line 294, `max_distance_to_players 30`, becomes:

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

### 183

> **They ask:** Make a 4v4 version of this map, with the allies together. Give me the whole file.
>
> > *[Map of 6,967 characters, whole in the lesson itself.]*

**Vitruvius:** - Allies now stand side by side. They stand about 20 tiles apart, twice your `base_size` of 10.

The whole map, for four against four:

> *[Map of 6,966 characters, whole in the lesson itself.]*

- `grouped_by_team` works only when "Team Together" is ticked in the lobby. It is ticked unless someone takes it out.

The rest I left as it was. I have read it, not played it.

---

### 184

> **They ask:** Make a 1v1 version of this map, as fair as you can. The whole script, please.
>
> > *[Map of 5,188 characters, whole in the lesson itself.]*

**Vitruvius:** - Both players at 36 percent of the map from the middle, with no play. So neither of them begins nearer to it.

The whole map, for duel:

> *[Map of 5,209 characters, whole in the lesson itself.]*

- The mines at home were close enough already, so I left them.
- Make ten maps and compare the two sides. That tells you more than any rule.

The rest I left as it was. I have read it, not played it.

---

### 185

> **They ask:** We want to play Regicide on this map. Change what is needed. The whole script, please.
>
> > *[Map of 5,471 characters, whole in the lesson itself.]*

**Vitruvius:** - It belongs after the block of `PINETREE`, and counts only when Regicide is chosen.

The whole map, for Regicide:

> *[Map of 5,828 characters, whole in the lesson itself.]*

- **The king is the one thing you must not forget:** in Regicide a player without a king has lost at once.
- The castle houses the extra villagers.

The rest I left as it was. I have read it, not played it.

---

### 186

> **They ask:** This is a Nomad map. Give me a version with the usual start: Town Center, villagers, scout. Give me the whole file.
>
> > *[Map of 8,187 characters, whole in the lesson itself.]*

**Vitruvius:** - The Town Center is back, on the spot where the player begins.
- The villagers stand near it again, and the scout is there.
- `nomad_resources` is gone: nobody has to pay for a Town Center any more.

The whole map, for the usual start:

> *[Map of 9,095 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it.

---

### 187

> **They ask:** We are eight, in two teams. Change this map for us. It must stay as it is for other numbers of players. Show me the changes one by one.
>
> > *[Map of 17,455 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** Allies now stand side by side. They stand about 24 tiles apart, twice your `base_size` of 12.

Line 8, `random_placement  /* note this is only currently valid entry */`, becomes:

```rms
grouped_by_team  /* note this is only currently valid entry */
```

**2.** 8 relics for eight players, where there were 5.

Line 236, `number_of_objects            5`, becomes:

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

### 188

> **They ask:** We are eight, in two teams. Change this map for us. It must stay as it is for other numbers of players. Only what changes.
>
> > *[Map of 7,703 characters, whole in the lesson itself.]*

**Vitruvius:** Allies now stand side by side. They stand about 20 tiles apart, twice your `base_size` of 10.

Line 11, `random_placement`, becomes:

```rms
grouped_by_team
```

- `grouped_by_team` works only when "Team Together" is ticked in the lobby. It is ticked unless someone takes it out.

I have read it, not played it.

---

### 189

> **They ask:** Make a 1v1 version of this map, as fair as you can. The whole script, please.
>
> > *[Map of 4,942 characters, whole in the lesson itself.]*

**Vitruvius:** - Both players at 34 percent of the map from the middle, with no play. So neither of them begins nearer to it.

The whole map, for duel:

> *[Map of 4,963 characters, whole in the lesson itself.]*

- The mines at home were close enough already, so I left them.
- Make ten maps and compare the two sides. That tells you more than any rule.

The rest I left as it was. I have read it, not played it.

---

### 190

> **They ask:** Make a 1v1 version of this map, as fair as you can. Show me the changes one by one.
>
> > *[Map of 18,811 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** The gold could lie 17 to 28 tiles away, so one player could be 11 tiles worse off. Now it is 17 to 23.

Line 366, `max_distance_to_players 28`, becomes:

```rms
max_distance_to_players 23
```

**2.** The stone could lie 13 to 24 tiles away, so one player could be 11 tiles worse off. Now it is 13 to 19.

Line 385, `max_distance_to_players 24`, becomes:

```rms
max_distance_to_players 19
```

- The 6 tiles of play are my choice. Less is fairer, but if woods or water fill that ring, a mine may find no place.
- Make ten maps and compare the two sides. That tells you more than any rule.

I have read it, not played it.

---

### 191

> **They ask:** We are eight, in two teams. Change this map for us. Only what changes.
>
> > *[Map of 15,528 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** Allies now stand side by side. They stand about 18 tiles apart, twice your `base_size` of 9.

Line 9, `random_placement  /* note this is only currently valid entry */`, becomes:

```rms
grouped_by_team  /* note this is only currently valid entry */
```

**2.** 8 relics for eight players, where there were 5.

Line 243, `number_of_objects            5`, becomes:

```rms
number_of_objects 8
```

- How much more for eight is my choice, not a rule.
- `grouped_by_team` works only when "Team Together" is ticked in the lobby. It is ticked unless someone takes it out.

I have read it, not played it.

---

### 192

> **They ask:** Make a Nomad version of this map. Tell me what to change, I do it by hand.
>
> > *[Map of 12,685 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** `nomad_resources` gives each player the price of a Town Center. `force_nomad_treaty` forbids fighting until all have built one, five minutes at most. `ai_info_map_type CUSTOM 1 0 0` tells the computer players that it is a Nomad map.

Line 4, under `<PLAYER_SETUP>`, add:

```rms
nomad_resources
force_nomad_treaty
ai_info_map_type CUSTOM 1 0 0
```

**2.** No Town Center: each player builds his own.

Take out, from line 104:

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

From line 112, this goes out:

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

Take out, from line 119:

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

Take out, from line 127:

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

Take out, from line 142:

```rms
create_object CASTLE
{
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    10
}
```

**7.** No wolves either, for the same reason.

Take out, from line 383:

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

- How far the villagers scatter is my choice: change the 30 and the 12 as you like.
- The mines and the food stay where they were, so a player who builds near his first villagers finds them.

I have read it, not played it.

---

### 193

> **They ask:** Make a Nomad version of this map. Show me the changes one by one.
>
> > *[Map of 15,367 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** `nomad_resources` gives each player the price of a Town Center.

Line 12, under `<PLAYER_SETUP>`, add:

```rms
nomad_resources
```

**2.** The second word after the map type tells the computer players that this is a Nomad map. It must be 1.

Line 14, `ai_info_map_type OASIS 0 0 1`, becomes:

```rms
ai_info_map_type OASIS 1 0 1
```

**3.** No Town Center: each player builds his own.

Take out, from line 258:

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

From line 266, this goes out:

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

Take out, from line 273:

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

Take out, from line 284:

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

Take out, from line 299:

```rms
create_object CASTLE
{
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    10
}
```

**8.** No wolves either, for the same reason.

Take out, from line 740:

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

Take out, from line 750:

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

### 194

> **They ask:** Make a 4v4 version of this map, with the allies together. It must stay as it is for other numbers of players. Show me the changes one by one.
>
> > *[Map of 7,160 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** Allies now stand side by side. They stand about 24 tiles apart, twice your `base_size` of 12.

Line 7, `random_placement`, becomes:

```rms
grouped_by_team
```

**2.** 8 relics for eight players, where there were 5.

Line 374, `number_of_objects 5`, becomes:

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

### 195

> **They ask:** Make a 4v4 version of this map, with the allies together. Only what changes.
>
> > *[Map of 16,740 characters, whole in the lesson itself.]*

**Vitruvius:** Allies now stand side by side.

Line 6, `random_placement  /* note this is only currently valid entry */`, becomes:

```rms
grouped_by_team  /* note this is only currently valid entry */
```

- `grouped_by_team` works only when "Team Together" is ticked in the lobby. It is ticked unless someone takes it out.

I have read it, not played it.

---

[Next page](variants_v1_05.md)
