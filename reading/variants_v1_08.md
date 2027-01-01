# One map, another game: Nomad, Regicide, duel, teams, page 8 of 9

### 326

> **They ask:** I want to play this as Nomad. What has to change? Tell me what to change, I do it by hand.
>
> > *[Map of 5,827 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** `nomad_resources` gives each player the price of a Town Center. `force_nomad_treaty` forbids fighting until all have built one, five minutes at most. `ai_info_map_type CUSTOM 1 0 0` tells the computer players that it is a Nomad map.

Line 5, under `<PLAYER_SETUP>`, add:

```rms
nomad_resources
force_nomad_treaty
ai_info_map_type CUSTOM 1 0 0
```

**2.** No Town Center: each player builds his own.

Take out, from line 87:

```rms
create_object TOWN_CENTER
{
set_place_for_every_player
group_placement_radius 18
min_distance_to_players 0
max_distance_to_players 0
min_distance_group_placement 2
}
```

**3.** The villagers start scattered, 12 tiles or more from each other. No number is written, so each civilization gets its own.

From line 96, this goes out:

```rms
create_object VILLAGER
{
set_place_for_every_player
min_distance_to_players 6
max_distance_to_players 7
min_distance_group_placement 2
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

Take out, from line 104:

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

Take out, from line 114:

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

Take out, from line 129:

```rms
create_object CASTLE
{
set_place_for_every_player
min_distance_to_players 10
max_distance_to_players 11
}
```

**7.** No wolves either, for the same reason.

Take out, from line 313:

```rms
create_object WOLF
{
terrain_to_place_on GRASS
number_of_groups 2
number_of_objects 1
set_loose_grouping
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 10
}
```

- How far the villagers scatter is my choice: change the 30 and the 12 as you like.
- The mines and the food stay where they were, so a player who builds near his first villagers finds them.

I have read it, not played it.

---

### 327

> **They ask:** Turn this Nomad map back into an ordinary one. The whole script, please.
>
> > *[Map of 13,431 characters, whole in the lesson itself.]*

**Vitruvius:** - The Town Center is back, on the spot where the player begins.
- The villagers stand near it again, and the scout is there.
- `nomad_resources` is gone: nobody has to pay for a Town Center any more.
- So is `force_nomad_treaty`.

The whole map, for the usual start:

> *[Map of 14,850 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it.

---

### 328

> **They ask:** Make this map fit for Regicide. Tell me what to change, I do it by hand.
>
> > *[Map of 17,797 characters, whole in the lesson itself.]*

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

### 329

> **They ask:** Turn this map into a Nomad start, with no Town Center. Show me the changes one by one.
>
> > *[Map of 17,477 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** `nomad_resources` gives each player the price of a Town Center. `force_nomad_treaty` forbids fighting until all have built one, five minutes at most. `ai_info_map_type CUSTOM 1 0 0` tells the computer players that it is a Nomad map.

Line 2, under `<PLAYER_SETUP>`, add:

```rms
nomad_resources
force_nomad_treaty
ai_info_map_type CUSTOM 1 0 0
```

**2.** No Town Center: each player builds his own.

Take out, from line 180:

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

From line 188, this goes out:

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

Take out, from line 195:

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

Take out, from line 214:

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

Take out, from line 229:

```rms
create_object CASTLE
{
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    10
}
```

**7.** No jaguars either, for the same reason.

Take out, from line 411:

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

Take out, from line 420:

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

**9.** No jaguars either, for the same reason.

Take out, from line 775:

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

Take out, from line 792:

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

### 330

> **They ask:** We want to play Regicide on this map. Change what is needed. Show me the changes one by one.
>
> > *[Map of 14,207 characters, whole in the lesson itself.]*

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

### 331

> **They ask:** I want to play this as Nomad. What has to change? Show me the changes one by one.
>
> > *[Map of 23,858 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** `nomad_resources` gives each player the price of a Town Center.

Line 113, under `<PLAYER_SETUP>`, add:

```rms
nomad_resources
```

**2.** The second word after the map type tells the computer players that this is a Nomad map. It must be 1.

Line 121, `ai_info_map_type ARENA 0 0 0`, becomes:

```rms
ai_info_map_type ARENA 1 0 0
```

**3.** No Town Center: each player builds his own.

Take out, from line 582:

```rms
create_object TOWN_CENTER {
  set_place_for_every_player
  max_distance_to_players 0
}
```

**4.** The villagers start scattered, 12 tiles or more from each other. No number is written, so each civilization gets its own.

From line 598, this goes out:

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

Take out, from line 606:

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

Take out, from line 622:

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

Take out, from line 629:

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

Take out, from line 946:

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

Take out, from line 956:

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

### 332

> **They ask:** Two of us want to duel on this map. Make it fairer. It must stay as it is for other numbers of players. Tell me what to change, I do it by hand.
>
> > *[Map of 7,234 characters, whole in the lesson itself.]*

**Vitruvius:** Both players at 34 percent of the map from the middle, with no play. So neither of them begins nearer to it.

Line 33, inside `create_player_lands`, right after its `{`, add:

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

### 333

> **They ask:** Make this map fit for Regicide. Tell me what to change, I do it by hand.
>
> > *[Map of 10,539 characters, whole in the lesson itself.]*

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

### 334

> **They ask:** Make a Nomad version of this map. Show me the changes one by one.
>
> > *[Map of 9,336 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** `nomad_resources` gives each player the price of a Town Center.

Line 6, under `<PLAYER_SETUP>`, add:

```rms
nomad_resources
```

**2.** The second word after the map type tells the computer players that this is a Nomad map. It must be 1.

Line 13, `ai_info_map_type MIGRATION 0 0 0`, becomes:

```rms
ai_info_map_type MIGRATION 1 0 0
```

**3.** No Town Center: each player builds his own.

Take out, from line 110:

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

From line 118, this goes out:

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

Take out, from line 125:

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

Take out, from line 133:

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

Take out, from line 148:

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

### 335

> **They ask:** We are eight, in two teams. Change this map for us. It must stay as it is for other numbers of players. Show me the changes one by one.
>
> > *[Map of 15,808 characters, whole in the lesson itself.]*

**Vitruvius:** Allies now stand side by side. They stand about 16 tiles apart, twice your `base_size` of 8.

Line 13, `random_placement`, becomes:

```rms
grouped_by_team
```

- `grouped_by_team` works only when "Team Together" is ticked in the lobby. It is ticked unless someone takes it out.

I have read it, not played it.

---

### 336

> **They ask:** Make a 1v1 version of this map, as fair as you can. It must stay as it is for other numbers of players. Only what changes.
>
> > *[Map of 5,827 characters, whole in the lesson itself.]*

**Vitruvius:** Both players at 32 percent of the map from the middle, with no play. So neither of them begins nearer to it.

Line 14, inside `create_player_lands`, right after its `{`, add:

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

### 337

> **They ask:** We want to play Regicide on this map. Change what is needed. The whole script, please.
>
> > *[Map of 4,585 characters, whole in the lesson itself.]*

**Vitruvius:** - It belongs after the block of `SCOUT`, and counts only when Regicide is chosen.

The whole map, for Regicide:

> *[Map of 4,942 characters, whole in the lesson itself.]*

- **The king is the one thing you must not forget:** in Regicide a player without a king has lost at once.
- The castle houses the extra villagers.

The rest I left as it was. I have read it, not played it.

---

### 338

> **They ask:** Make a 1v1 version of this map, as fair as you can. It must stay as it is for other numbers of players. Tell me what to change, I do it by hand.
>
> > *[Map of 23,634 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** Both players at 34 percent of the map from the middle, with no play. So neither of them begins nearer to it.

Line 27, inside `create_player_lands`, right after its `{`, add:

```rms
  if 2_PLAYER_GAME
    circle_radius 34 0
  endif
```

**2.** The gold could lie 25 to 35 tiles away, so one player could be 10 tiles worse off. Now it is 25 to 31.

Line 594, `max_distance_to_players       35`, becomes:

```rms
if 2_PLAYER_GAME
    max_distance_to_players 31
  else
    max_distance_to_players       35
  endif
```

- For three players and more, everything is as before.
- The 6 tiles of play are my choice. Less is fairer, but if woods or water fill that ring, a mine may find no place.
- Make ten maps and compare the two sides. That tells you more than any rule.

I have read it, not played it.

---

### 339

> **They ask:** We want to play Regicide on this map. Change what is needed. Show me the changes one by one.
>
> > *[Map of 5,207 characters, whole in the lesson itself.]*

**Vitruvius:** It belongs after the block of `PINETREE`, and counts only when Regicide is chosen.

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

### 340

> **They ask:** Two of us want to duel on this map. Make it fairer. The whole script, please.
>
> > *[Map of 5,564 characters, whole in the lesson itself.]*

**Vitruvius:** - Both players at 34 percent of the map from the middle, with no play. So neither of them begins nearer to it.

The whole map, for duel:

> *[Map of 5,585 characters, whole in the lesson itself.]*

- The mines at home were close enough already, so I left them.
- Make ten maps and compare the two sides. That tells you more than any rule.

The rest I left as it was. I have read it, not played it.

---

### 341

> **They ask:** We want to play Regicide on this map. Change what is needed. Only what changes.
>
> > *[Map of 5,445 characters, whole in the lesson itself.]*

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

### 342

> **They ask:** We are eight, in two teams. Change this map for us. Tell me what to change, I do it by hand.
>
> > *[Map of 18,811 characters, whole in the lesson itself.]*

**Vitruvius:** Allies now stand side by side. They stand about 20 tiles apart, twice your `base_size` of 10.

Line 16, `random_placement`, becomes:

```rms
grouped_by_team
```

- `grouped_by_team` works only when "Team Together" is ticked in the lobby. It is ticked unless someone takes it out.

I have read it, not played it.

---

### 343

> **They ask:** Make this map fit for Death Match. Tell me what to change, I do it by hand.
>
> > *[Map of 19,145 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** Around the loose trees and berries: this goes before the first of them.

Line 50, before `create_object REED_TREE`, add:

```rms
if DEATH_MATCH
else
```

**2.** And this after the last.

Line 69, after the block of `FORAGE`, add:

```rms
endif
```

**3.** Around the loose trees and berries: this goes before the first of them.

Line 90, before `create_object REED_TREE`, add:

```rms
if DEATH_MATCH
else
```

**4.** And this after the last.

Line 109, after the block of `FORAGE`, add:

```rms
endif
```

**5.** Around the loose trees and berries: this goes before the first of them.

Line 130, before `create_object REED_TREE`, add:

```rms
if DEATH_MATCH
else
```

**6.** And this after the last.

Line 149, after the block of `FORAGE`, add:

```rms
endif
```

**7.** Around the loose trees and berries: this goes before the first of them.

Line 170, before `create_object REED_TREE`, add:

```rms
if DEATH_MATCH
else
```

**8.** And this after the last.

Line 189, after the block of `FORAGE`, add:

```rms
endif
```

**9.** Around the loose trees and berries: this goes before the first of them.

Line 210, before `create_object REED_TREE`, add:

```rms
if DEATH_MATCH
else
```

**10.** And this after the last.

Line 229, after the block of `FORAGE`, add:

```rms
endif
```

**11.** Around the loose trees and berries: this goes before the first of them.

Line 250, before `create_object REED_TREE`, add:

```rms
if DEATH_MATCH
else
```

**12.** And this after the last.

Line 269, after the block of `FORAGE`, add:

```rms
endif
```

**13.** Around the loose trees and berries: this goes before the first of them.

Line 290, before `create_object REED_TREE`, add:

```rms
if DEATH_MATCH
else
```

**14.** And this after the last.

Line 309, after the block of `FORAGE`, add:

```rms
endif
```

**15.** Around the loose trees and berries: this goes before the first of them.

Line 330, before `create_object REED_TREE`, add:

```rms
if DEATH_MATCH
else
```

**16.** And this after the last.

Line 349, after the block of `FORAGE`, add:

```rms
endif
```

**17.** Around the loose trees and berries: this goes before the first of them.

Line 370, before `create_object REED_TREE`, add:

```rms
if DEATH_MATCH
else
```

**18.** And this after the last.

Line 389, after the block of `FORAGE`, add:

```rms
endif
```

**19.** Around the loose trees and berries: this goes before the first of them.

Line 410, before `create_object REED_TREE`, add:

```rms
if DEATH_MATCH
else
```

**20.** And this after the last.

Line 429, after the block of `FORAGE`, add:

```rms
endif
```

**21.** Around the loose trees and berries: this goes before the first of them.

Line 450, before `create_object REED_TREE`, add:

```rms
if DEATH_MATCH
else
```

**22.** And this after the last.

Line 469, after the block of `FORAGE`, add:

```rms
endif
```

**23.** Around the loose trees and berries: this goes before the first of them.

Line 490, before `create_object REED_TREE`, add:

```rms
if DEATH_MATCH
else
```

**24.** And this after the last.

Line 509, after the block of `FORAGE`, add:

```rms
endif
```

**25.** Around the loose trees and berries: this goes before the first of them.

Line 530, before `create_object REED_TREE`, add:

```rms
if DEATH_MATCH
else
```

**26.** And this after the last.

Line 549, after the block of `FORAGE`, add:

```rms
endif
```

**27.** Around the loose trees and berries: this goes before the first of them.

Line 570, before `create_object REED_TREE`, add:

```rms
if DEATH_MATCH
else
```

**28.** And this after the last.

Line 589, after the block of `FORAGE`, add:

```rms
endif
```

**29.** Around the loose trees and berries: this goes before the first of them.

Line 610, before `create_object REED_TREE`, add:

```rms
if DEATH_MATCH
else
```

**30.** And this after the last.

Line 629, after the block of `FORAGE`, add:

```rms
endif
```

**31.** Around the loose trees and berries: this goes before the first of them.

Line 650, before `create_object REED_TREE`, add:

```rms
if DEATH_MATCH
else
```

**32.** And this after the last.

Line 669, after the block of `FORAGE`, add:

```rms
endif
```

**33.** Around the loose trees and berries: this goes before the first of them.

Line 690, before `create_object REED_TREE`, add:

```rms
if DEATH_MATCH
else
```

**34.** And this after the last.

Line 709, after the block of `FORAGE`, add:

```rms
endif
```

**35.** Around the loose trees and berries: this goes before the first of them.

Line 730, before `create_object REED_TREE`, add:

```rms
if DEATH_MATCH
else
```

**36.** And this after the last.

Line 749, after the block of `FORAGE`, add:

```rms
endif
```

**37.** Around the loose trees and berries: this goes before the first of them.

Line 770, before `create_object REED_TREE`, add:

```rms
if DEATH_MATCH
else
```

**38.** And this after the last.

Line 789, after the block of `FORAGE`, add:

```rms
endif
```

**39.** Around the loose trees and berries: this goes before the first of them.

Line 810, before `create_object REED_TREE`, add:

```rms
if DEATH_MATCH
else
```

**40.** And this after the last.

Line 829, after the block of `FORAGE`, add:

```rms
endif
```

**41.** Around the loose trees and berries: this goes before the first of them.

Line 850, before `create_object REED_TREE`, add:

```rms
if DEATH_MATCH
else
```

**42.** And this after the last.

Line 869, after the block of `FORAGE`, add:

```rms
endif
```

**43.** Around the loose trees and berries: this goes before the first of them.

Line 890, before `create_object REED_TREE`, add:

```rms
if DEATH_MATCH
else
```

**44.** And this after the last.

Line 909, after the block of `FORAGE`, add:

```rms
endif
```

**45.** Around the loose trees: this goes before the first of them.

Line 930, before `create_object REED_TREE`, add:

```rms
if DEATH_MATCH
else
```

**46.** And this after the last.

Line 938, after the block of `REED_TREE`, add:

```rms
endif
```

- In Death Match everyone starts with 20,000 food and wood. Nobody has time for berries and sheep, and they stand in the way.
- The empty first half is right: when Death Match is chosen, nothing is placed. In every other game the `else` counts, and all stays as it was.

I have read it, not played it.

---

### 344

> **They ask:** Make a Nomad version of this map. Show me the changes one by one.
>
> > *[Map of 20,399 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** `nomad_resources` gives each player the price of a Town Center.

Line 11, under `<PLAYER_SETUP>`, add:

```rms
nomad_resources
```

**2.** The second word after the map type tells the computer players that this is a Nomad map. It must be 1.

Line 13, `ai_info_map_type ISLANDS 0 0 1`, becomes:

```rms
ai_info_map_type ISLANDS 1 0 1
```

**3.** No Town Center: each player builds his own.

Take out, from line 389:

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

From line 397, this goes out:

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

Take out, from line 404:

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

Take out, from line 422:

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

Take out, from line 437:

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

### 345

> **They ask:** Make a 1v1 version of this map, as fair as you can. It must stay as it is for other numbers of players. Tell me what to change, I do it by hand.
>
> > *[Map of 16,498 characters, whole in the lesson itself.]*

**Vitruvius:** Both players at 32 percent of the map from the middle, with no play. So neither of them begins nearer to it.

Line 20, inside `create_player_lands`, right after its `{`, add:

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

### 346

> **They ask:** Turn this map into a Nomad start, with no Town Center. Show me the changes one by one.
>
> > *[Map of 17,809 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** `nomad_resources` gives each player the price of a Town Center. `force_nomad_treaty` forbids fighting until all have built one, five minutes at most. `ai_info_map_type CUSTOM 1 0 0` tells the computer players that it is a Nomad map.

Line 5, under `<PLAYER_SETUP>`, add:

```rms
nomad_resources
force_nomad_treaty
ai_info_map_type CUSTOM 1 0 0
```

**2.** No Town Center: each player builds his own.

Take out, from line 425:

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

From line 433, this goes out:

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

Take out, from line 440:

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

Take out, from line 448:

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

Take out, from line 462:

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

### 347

> **They ask:** This map has no king. Add what Regicide needs. Tell me what to change, I do it by hand.
>
> > *[Map of 19,322 characters, whole in the lesson itself.]*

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

### 348

> **They ask:** We want to play Regicide on this map. Change what is needed. Tell me what to change, I do it by hand.
>
> > *[Map of 17,059 characters, whole in the lesson itself.]*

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

### 349

> **They ask:** Two of us want to duel on this map. Make it fairer. It must stay as it is for other numbers of players. The whole script, please.
>
> > *[Map of 5,565 characters, whole in the lesson itself.]*

**Vitruvius:** - Both players at 32 percent of the map from the middle, with no play. So neither of them begins nearer to it.

The whole map, for duel:

> *[Map of 5,615 characters, whole in the lesson itself.]*

- For three players and more, everything is as before.
- The mines at home were close enough already, so I left them.
- Make ten maps and compare the two sides. That tells you more than any rule.

The rest I left as it was. I have read it, not played it.

---

### 350

> **They ask:** We want to play Regicide on this map. Change what is needed. Show me the changes one by one.
>
> > *[Map of 19,166 characters, whole in the lesson itself.]*

**Vitruvius:** It belongs after the block of `WALL`, and counts only when Regicide is chosen.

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

### 351

> **They ask:** Make a 1v1 version of this map, as fair as you can. Show me the changes one by one.
>
> > *[Map of 21,972 characters, whole in the lesson itself.]*

**Vitruvius:** Both players at 32 percent of the map from the middle, with no play. So neither of them begins nearer to it.

Line 100, inside `create_player_lands`, right after its `{`, add:

```rms
  circle_radius 32 0
```

- The mines at home were close enough already, so I left them.
- Make ten maps and compare the two sides. That tells you more than any rule.

I have read it, not played it.

---

### 352

> **They ask:** We want to play Regicide on this map. Change what is needed. Tell me what to change, I do it by hand.
>
> > *[Map of 8,920 characters, whole in the lesson itself.]*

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

### 353

> **They ask:** Two of us want to duel on this map. Make it fairer. It must stay as it is for other numbers of players. The whole script, please.
>
> > *[Map of 6,687 characters, whole in the lesson itself.]*

**Vitruvius:** - Both players at 32 percent of the map from the middle, with no play. So neither of them begins nearer to it.
- The deer could lie 6 to 16 tiles away, so one player could be 10 tiles worse off. Now it is 6 to 12.

The whole map, for duel:

> *[Map of 6,804 characters, whole in the lesson itself.]*

- For three players and more, everything is as before.
- The 6 tiles of play are my choice. Less is fairer, but if woods or water fill that ring, a mine may find no place.
- Make ten maps and compare the two sides. That tells you more than any rule.

The rest I left as it was. I have read it, not played it.

---

### 354

> **They ask:** We play Death Match, and the sheep and berries are only in the way. Change that, but only for Death Match. Show me the changes one by one.
>
> > *[Map of 15,860 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** Around the loose trees: this goes before the first of them.

Line 396, before `create_object DLC_RAINTREE {`, add:

```rms
if DEATH_MATCH
else
```

**2.** And this after the last.

Line 413, after the block of `DLC_RAINTREE`, add:

```rms
endif
```

**3.** Around the turkeys: this goes before the first of them.

Line 509, before `create_object TURKEY {`, add:

```rms
if DEATH_MATCH
else
```

**4.** And this after the last.

Line 517, after the block of `TURKEY`, add:

```rms
endif
```

**5.** Around the deer: this goes before the first of them.

Line 544, before `create_object DEER {`, add:

```rms
if DEATH_MATCH
else
```

**6.** And this after the last.

Line 572, after the block of `DEER`, add:

```rms
endif
```

**7.** Around the loose trees: this goes before the first of them.

Line 683, before `create_object DLC_RAINTREE {`, add:

```rms
if DEATH_MATCH
else
```

**8.** And this after the last.

Line 693, after the block of `DLC_RAINTREE`, add:

```rms
endif
```

- In Death Match everyone starts with 20,000 food and wood. Nobody has time for berries and sheep, and they stand in the way.
- The empty first half is right: when Death Match is chosen, nothing is placed. In every other game the `else` counts, and all stays as it was.

I have read it, not played it.

---

### 355

> **They ask:** This map has no king. Add what Regicide needs. Only what changes.
>
> > *[Map of 17,240 characters, whole in the lesson itself.]*

**Vitruvius:** It belongs after the block of `VILLAGER`, and counts only when Regicide is chosen.

```rms
if REGICIDE
create_object KING
{
  set_place_for_every_player
  max_distance_to_players 4
  find_closest
}
endif
```

- **The king is the one thing you must not forget:** in Regicide a player without a king has lost at once.

I have read it, not played it.

---

### 356

> **They ask:** Two of us want to duel on this map. Make it fairer. It must stay as it is for other numbers of players. Show me the changes one by one.
>
> > *[Map of 10,252 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** Both players at 32 percent of the map from the middle, with no play. So neither of them begins nearer to it.

Line 15, inside `create_player_lands`, right after its `{`, add:

```rms
  if 2_PLAYER_GAME
    circle_radius 32 0
  endif
```

**2.** The deer could lie 14 to 30 tiles away, so one player could be 16 tiles worse off. Now it is 14 to 20.

Line 168, `max_distance_to_players 30`, becomes:

```rms
if 2_PLAYER_GAME
    max_distance_to_players 20
  else
    max_distance_to_players 30
  endif
```

**3.** The gold could lie 25 to 35 tiles away, so one player could be 10 tiles worse off. Now it is 25 to 31.

Line 231, `max_distance_to_players       35`, becomes:

```rms
if 2_PLAYER_GAME
    max_distance_to_players 31
  else
    max_distance_to_players       35
  endif
```

**4.** The deer could lie 40 to 50 tiles away, so one player could be 10 tiles worse off. Now it is 40 to 46.

Line 510, `max_distance_to_players       50`, becomes:

```rms
if 2_PLAYER_GAME
    max_distance_to_players 46
  else
    max_distance_to_players       50
  endif
```

- For three players and more, everything is as before.
- The 6 tiles of play are my choice. Less is fairer, but if woods or water fill that ring, a mine may find no place.
- Make ten maps and compare the two sides. That tells you more than any rule.

I have read it, not played it.

---

### 357

> **They ask:** Make a 4v4 version of this map, with the allies together. It must stay as it is for other numbers of players. Tell me what to change, I do it by hand.
>
> > *[Map of 11,611 characters, whole in the lesson itself.]*

**Vitruvius:** Allies now stand side by side.

Line 17, `random_placement`, becomes:

```rms
grouped_by_team
```

- `grouped_by_team` works only when "Team Together" is ticked in the lobby. It is ticked unless someone takes it out.

I have read it, not played it.

---

### 358

> **They ask:** Make a Nomad version of this map. Give me the whole file.
>
> > *[Map of 4,711 characters, whole in the lesson itself.]*

**Vitruvius:** - `nomad_resources` gives each player the price of a Town Center. `force_nomad_treaty` forbids fighting until all have built one, five minutes at most. `ai_info_map_type CUSTOM 1 0 0` tells the computer players that it is a Nomad map.
- No Town Center: each player builds his own.
- The villagers start scattered, 12 tiles or more from each other. No number is written, so each civilization gets its own.
- No scout: it would kill lonely villagers in the first minute.

The whole map, for Nomad:

> *[Map of 4,590 characters, whole in the lesson itself.]*

- How far the villagers scatter is my choice: change the 30 and the 12 as you like.
- The mines and the food stay where they were, so a player who builds near his first villagers finds them.

The rest I left as it was. I have read it, not played it.

---

### 359

> **They ask:** Make this map fit for Regicide. Only what changes.
>
> > *[Map of 17,394 characters, whole in the lesson itself.]*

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

### 360

> **They ask:** Turn this Nomad map back into an ordinary one. Give me the whole file.
>
> > *[Map of 6,224 characters, whole in the lesson itself.]*

**Vitruvius:** - The Town Center is back, on the spot where the player begins.
- The villagers stand near it again, and the scout is there.
- `nomad_resources` is gone: nobody has to pay for a Town Center any more.

The whole map, for the usual start:

> *[Map of 6,687 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it.

---

### 361

> **They ask:** Turn this Nomad map back into an ordinary one. Give me the whole file.
>
> > *[Map of 16,791 characters, whole in the lesson itself.]*

**Vitruvius:** - The Town Center is back, on the spot where the player begins.
- The villagers stand near it again, and the scout is there.
- `nomad_resources` is gone: nobody has to pay for a Town Center any more.

The whole map, for the usual start:

> *[Map of 17,683 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it.

---

### 362

> **They ask:** We want to play Regicide on this map. Change what is needed. Show me the changes one by one.
>
> > *[Map of 16,346 characters, whole in the lesson itself.]*

**Vitruvius:** It belongs after the block of `OAKTREE`, and counts only when Regicide is chosen.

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

### 363

> **They ask:** Make a 4v4 version of this map, with the allies together. It must stay as it is for other numbers of players. Give me the whole file.
>
> > *[Map of 6,666 characters, whole in the lesson itself.]*

**Vitruvius:** - Allies now stand side by side. They stand about 30 tiles apart, twice your `base_size` of 15.

The whole map, for four against four:

> *[Map of 6,665 characters, whole in the lesson itself.]*

- `grouped_by_team` works only when "Team Together" is ticked in the lobby. It is ticked unless someone takes it out.

The rest I left as it was. I have read it, not played it.

---

### 364

> **They ask:** We want to play Regicide on this map. Change what is needed. The whole script, please.
>
> > *[Map of 5,470 characters, whole in the lesson itself.]*

**Vitruvius:** - It belongs after the block of `SCOUT`, and counts only when Regicide is chosen.

The whole map, for Regicide:

> *[Map of 5,827 characters, whole in the lesson itself.]*

- **The king is the one thing you must not forget:** in Regicide a player without a king has lost at once.
- The castle houses the extra villagers.

The rest I left as it was. I have read it, not played it.

---

### 365

> **They ask:** We want to play Regicide on this map. Change what is needed. Only what changes.
>
> > *[Map of 10,768 characters, whole in the lesson itself.]*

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

### 366

> **They ask:** This is a Nomad map. Give me a version with the usual start: Town Center, villagers, scout. The whole script, please.
>
> > *[Map of 16,277 characters, whole in the lesson itself.]*

**Vitruvius:** - The Town Center is back, on the spot where the player begins.
- The villagers stand near it again, and the scout is there.
- `nomad_resources` is gone: nobody has to pay for a Town Center any more.

The whole map, for the usual start:

> *[Map of 17,247 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it.

---

### 367

> **They ask:** Make this map fit for Death Match. Give me the whole file.
>
> > *[Map of 5,802 characters, whole in the lesson itself.]*

**Vitruvius:** - Around the loose trees: `if DEATH_MATCH`, `else`, and `endif` after the last.
- Around the sheep, deer, boar and berries: `if DEATH_MATCH`, `else`, and `endif` after the last.
- Around the sheep: `if DEATH_MATCH`, `else`, and `endif` after the last.
- Around the wolves: `if DEATH_MATCH`, `else`, and `endif` after the last.

The whole map, for Death Match:

> *[Map of 5,906 characters, whole in the lesson itself.]*

- In Death Match everyone starts with 20,000 food and wood. Nobody has time for berries and sheep, and they stand in the way.
- The empty first half is right: when Death Match is chosen, nothing is placed. In every other game the `else` counts, and all stays as it was.

The rest I left as it was. I have read it, not played it.

---

### 368

> **They ask:** Make a Nomad version of this map. Tell me what to change, I do it by hand.
>
> > *[Map of 18,936 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** `nomad_resources` gives each player the price of a Town Center. `force_nomad_treaty` forbids fighting until all have built one, five minutes at most. `ai_info_map_type CUSTOM 1 0 0` tells the computer players that it is a Nomad map.

Line 4, under `<PLAYER_SETUP>`, add:

```rms
nomad_resources
force_nomad_treaty
ai_info_map_type CUSTOM 1 0 0
```

**2.** No Town Center: each player builds his own.

Take out, from line 113:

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

From line 121, this goes out:

```rms
create_object VILLAGER
{
  set_place_for_every_player
  min_distance_to_players       5
  max_distance_to_players       5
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

Take out, from line 128:

```rms
create_object SCOUT
{
  number_of_objects             1
  set_place_for_every_player
  min_distance_to_players       6
  max_distance_to_players       8
 }
```

**5.** In Regicide, a Nomad map may give the king without a castle, and then the extra villagers would have no houses.

Take out, from line 166:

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

Take out, from line 181:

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

### 369

> **They ask:** I want to play this as Nomad. What has to change? Only what changes.
>
> > *[Map of 19,405 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** `nomad_resources` gives each player the price of a Town Center.

Line 5, under `<PLAYER_SETUP>`, add:

```rms
nomad_resources
```

**2.** The second word after the map type tells the computer players that this is a Nomad map. It must be 1.

Line 7, `ai_info_map_type CONTINENTAL 0 0 1`, becomes:

```rms
ai_info_map_type CONTINENTAL 1 0 1
```

**3.** No Town Center: each player builds his own.

Take out, from line 336:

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

From line 344, this goes out:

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

Take out, from line 351:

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

Take out, from line 362:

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

Take out, from line 377:

```rms
create_object CASTLE
{
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    10
}
```

**8.** No wolves either, for the same reason.

Take out, from line 871:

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

Take out, from line 881:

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

### 370

> **They ask:** We want to play Regicide on this map. Change what is needed. Tell me what to change, I do it by hand.
>
> > *[Map of 15,265 characters, whole in the lesson itself.]*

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

### 371

> **They ask:** Make a 4v4 version of this map, with the allies together. Only what changes.
>
> > *[Map of 16,498 characters, whole in the lesson itself.]*

**Vitruvius:** Allies now stand side by side. They stand about 12 tiles apart, twice your `base_size` of 6.

Line 11, `random_placement`, becomes:

```rms
grouped_by_team
```

- `grouped_by_team` works only when "Team Together" is ticked in the lobby. It is ticked unless someone takes it out.

I have read it, not played it.

---

### 372

> **They ask:** Make a 4v4 version of this map, with the allies together. Tell me what to change, I do it by hand.
>
> > *[Map of 11,611 characters, whole in the lesson itself.]*

**Vitruvius:** Allies now stand side by side.

Line 17, `random_placement`, becomes:

```rms
grouped_by_team
```

- `grouped_by_team` works only when "Team Together" is ticked in the lobby. It is ticked unless someone takes it out.

I have read it, not played it.

---

### 373

> **They ask:** Turn this Nomad map back into an ordinary one. The whole script, please.
>
> > *[Map of 10,065 characters, whole in the lesson itself.]*

**Vitruvius:** - The Town Center is back, on the spot where the player begins.
- The villagers stand near it again, and the scout is there.
- `nomad_resources` is gone: nobody has to pay for a Town Center any more.
- So is `force_nomad_treaty`.

The whole map, for the usual start:

> *[Map of 10,955 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it.

---

### 374

> **They ask:** This is a Nomad map. Give me a version with the usual start: Town Center, villagers, scout. Give me the whole file.
>
> > *[Map of 9,801 characters, whole in the lesson itself.]*

**Vitruvius:** - The Town Center is back, on the spot where the player begins.
- The villagers stand near it again, and the scout is there.
- `nomad_resources` is gone: nobody has to pay for a Town Center any more.
- So is `force_nomad_treaty`.

The whole map, for the usual start:

> *[Map of 10,791 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it.

---

[Next page](variants_v1_09.md)
