# One map, another game: Nomad, Regicide, duel, teams, page 6 of 9

### 242

> **They ask:** Make a 1v1 version of this map, as fair as you can. Only what changes.
>
> > *[Map of 19,405 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** Both players at 36 percent of the map from the middle, with no play. So neither of them begins nearer to it.

Line 47, inside `create_player_lands`, right after its `{`, add:

```rms
  circle_radius 36 0
```

**2.** The gold could lie 25 to 35 tiles away, so one player could be 10 tiles worse off. Now it is 25 to 31.

Line 611, `max_distance_to_players       35`, becomes:

```rms
max_distance_to_players 31
```

- The 6 tiles of play are my choice. Less is fairer, but if woods or water fill that ring, a mine may find no place.
- Make ten maps and compare the two sides. That tells you more than any rule.

I have read it, not played it.

---

### 243

> **They ask:** This is a Nomad map. Give me a version with the usual start: Town Center, villagers, scout. Give me the whole file.
>
> > *[Map of 14,416 characters, whole in the lesson itself.]*

**Vitruvius:** - The Town Center is back, on the spot where the player begins.
- The villagers stand near it again, and the scout is there.
- `nomad_resources` is gone: nobody has to pay for a Town Center any more.
- So is `force_nomad_treaty`.

The whole map, for the usual start:

> *[Map of 15,367 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it.

---

### 244

> **They ask:** Make a 4v4 version of this map, with the allies together. It must stay as it is for other numbers of players. Show me the changes one by one.
>
> > *[Map of 20,399 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** Allies now stand side by side. They stand about 18 tiles apart, twice your `base_size` of 9.

Line 12, `random_placement  /* note this is only currently valid entry */`, becomes:

```rms
grouped_by_team  /* note this is only currently valid entry */
```

**2.** 8 relics for eight players, where there were 5.

Line 414, `number_of_objects            5`, becomes:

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

### 245

> **They ask:** What does a Nomad map need, besides taking the Town Center away?

**Vitruvius:** Five things:

1. `nomad_resources` in `<PLAYER_SETUP>`. It gives each player the price of a Town Center. Without it, they must first cut the wood for it.
2. `ai_info_map_type CUSTOM 1 0 0`. The first 1 tells the computer players that it is a Nomad map.
3. **No scout and no wolves.** They would kill lonely villagers in the first minutes.
4. Villagers scattered, not in a heap. Leave `number_of_objects` out, so that each civilization gets its right number.
5. If you like, `force_nomad_treaty`: no fighting until all have a Town Center, five minutes at most. Tournaments often leave it out, because its borders betray where the others build.

---

### 246

> **They ask:** My gold in the field should grow with the players. How?

**Vitruvius:** Put `set_scaling_to_player_number` into the block. It multiplies `number_of_groups`: two for two players, eight for eight. So write the number for **one** player. If the block has no groups, it multiplies `number_of_objects`. It excludes `set_scaling_to_map_size`, so use one of them.

---

### 247

> **They ask:** I want to play this as Nomad. What has to change? Tell me what to change, I do it by hand.
>
> > *[Map of 10,977 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** `nomad_resources` gives each player the price of a Town Center. `force_nomad_treaty` forbids fighting until all have built one, five minutes at most. `ai_info_map_type CUSTOM 1 0 0` tells the computer players that it is a Nomad map.

Line 4, under `<PLAYER_SETUP>`, add:

```rms
nomad_resources
force_nomad_treaty
ai_info_map_type CUSTOM 1 0 0
```

**2.** No Town Center: each player builds his own.

Take out, from line 84:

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

From line 92, this goes out:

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

Take out, from line 99:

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

Take out, from line 507:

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

**8.** No jaguars either, for the same reason.

Take out, from line 517:

```rms
create_object JAGUAR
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

### 248

> **They ask:** Turn this map into a Nomad start, with no Town Center. Only what changes.
>
> > *[Map of 10,252 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** `nomad_resources` gives each player the price of a Town Center. `ai_info_map_type CUSTOM 1 0 0` tells the computer players that it is a Nomad map.

Line 7, under `<PLAYER_SETUP>`, add:

```rms
nomad_resources
ai_info_map_type CUSTOM 1 0 0
```

**2.** No Town Center: each player builds his own.

Take out, from line 79:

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

From line 87, this goes out:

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

Take out, from line 94:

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

Take out, from line 103:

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

Take out, from line 118:

```rms
create_object CASTLE
{
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    10
}
```

**7.** No wolves either, for the same reason.

Take out, from line 468:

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

- How far the villagers scatter is my choice: change the 30 and the 12 as you like.
- The mines and the food stay where they were, so a player who builds near his first villagers finds them.

I have read it, not played it.

---

### 249

> **They ask:** I want to play this as Nomad. What has to change? Give me the whole file.
>
> > *[Map of 5,216 characters, whole in the lesson itself.]*

**Vitruvius:** - `nomad_resources` gives each player the price of a Town Center. `ai_info_map_type CUSTOM 1 0 0` tells the computer players that it is a Nomad map.
- No Town Center: each player builds his own.
- The villagers start scattered, 12 tiles or more from each other. No number is written, so each civilization gets its own.
- No scout: it would kill lonely villagers in the first minute.
- In Regicide, a Nomad map may give the king without a castle, and then the extra villagers would have no houses.
- In Regicide, a Nomad map may give the king without a castle. Each player builds his own.

The whole map, for Nomad:

> *[Map of 4,836 characters, whole in the lesson itself.]*

- How far the villagers scatter is my choice: change the 30 and the 12 as you like.
- The mines and the food stay where they were, so a player who builds near his first villagers finds them.

The rest I left as it was. I have read it, not played it.

---

### 250

> **They ask:** Make this map fit for Death Match. Tell me what to change, I do it by hand.
>
> > *[Map of 15,808 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** Around the berries: this goes before the first of them.

Line 318, before `create_object FORAGE {`, add:

```rms
if DEATH_MATCH
else
```

**2.** And this after the last.

Line 330, after the block of `FORAGE`, add:

```rms
endif
```

**3.** Around the sheep, boar, deer, loose trees and berries: this goes before the first of them.

Line 423, before `create_object SHEEP {`, add:

```rms
if DEATH_MATCH
else
```

**4.** And this after the last.

Line 530, after the block of `FORAGE`, add:

```rms
endif
```

**5.** Around the wolves and loose trees: this goes before the first of them.

Line 612, before `create_object WOLF {`, add:

```rms
if DEATH_MATCH
else
```

**6.** And this after the last.

Line 652, after the block of `OAKTREE`, add:

```rms
endif
```

- In Death Match everyone starts with 20,000 food and wood. Nobody has time for berries and sheep, and they stand in the way.
- The empty first half is right: when Death Match is chosen, nothing is placed. In every other game the `else` counts, and all stays as it was.

I have read it, not played it.

---

### 251

> **They ask:** Make this map fit for Regicide. Show me the changes one by one.
>
> > *[Map of 17,037 characters, whole in the lesson itself.]*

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

### 252

> **They ask:** We play Death Match, and the sheep and berries are only in the way. Change that, but only for Death Match. Tell me what to change, I do it by hand.
>
> > *[Map of 7,752 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** Around the sheep, deer and boar: this goes before the first of them.

Line 264, before `create_object SHEEP`, add:

```rms
if DEATH_MATCH
else
```

**2.** And this after the last.

Line 317, after the block of `BOAR`, add:

```rms
endif
```

**3.** Around the loose trees: this goes before the first of them.

Line 343, before `create_object PINETREE`, add:

```rms
if DEATH_MATCH
else
```

**4.** And this after the last.

Line 361, after the block of `PINETREE`, add:

```rms
endif
```

- In Death Match everyone starts with 20,000 food and wood. Nobody has time for berries and sheep, and they stand in the way.
- The empty first half is right: when Death Match is chosen, nothing is placed. In every other game the `else` counts, and all stays as it was.

I have read it, not played it.

---

### 253

> **They ask:** Two of us want to duel on this map. Make it fairer. Only what changes.
>
> > *[Map of 18,936 characters, whole in the lesson itself.]*

**Vitruvius:** Both players at 36 percent of the map from the middle, with no play. So neither of them begins nearer to it.

Line 28, inside `create_player_lands`, right after its `{`, add:

```rms
  circle_radius 36 0
```

- The mines at home were close enough already, so I left them.
- Make ten maps and compare the two sides. That tells you more than any rule.

I have read it, not played it.

---

### 254

> **They ask:** Make a 4v4 version of this map, with the allies together. Only what changes.
>
> > *[Map of 7,234 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** Allies now stand side by side. They stand about 20 tiles apart, twice your `base_size` of 10.

Line 7, `random_placement`, becomes:

```rms
grouped_by_team
```

**2.** 8 relics for eight players, where there were 5.

Line 393, `number_of_objects 5`, becomes:

```rms
number_of_objects 8
```

- The gold and stone in the field already grow with the map or the players, so I left them.
- How much more for eight is my choice, not a rule.
- `grouped_by_team` works only when "Team Together" is ticked in the lobby. It is ticked unless someone takes it out.

I have read it, not played it.

---

### 255

> **They ask:** This map has no king. Add what Regicide needs. Tell me what to change, I do it by hand.
>
> > *[Map of 9,795 characters, whole in the lesson itself.]*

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

### 256

> **They ask:** Make a 1v1 version of this map, as fair as you can. The whole script, please.
>
> > *[Map of 5,216 characters, whole in the lesson itself.]*

**Vitruvius:** - Both players at 36 percent of the map from the middle, with no play. So neither of them begins nearer to it.

The whole map, for duel:

> *[Map of 5,237 characters, whole in the lesson itself.]*

- The mines at home were close enough already, so I left them.
- Make ten maps and compare the two sides. That tells you more than any rule.

The rest I left as it was. I have read it, not played it.

---

### 257

> **They ask:** Make a Nomad version of this map. The whole script, please.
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

### 258

> **They ask:** This map has no king. Add what Regicide needs. Tell me what to change, I do it by hand.
>
> > *[Map of 6,803 characters, whole in the lesson itself.]*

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

### 259

> **They ask:** I want to play this as Nomad. What has to change? Show me the changes one by one.
>
> > *[Map of 21,963 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** `nomad_resources` gives each player the price of a Town Center. `ai_info_map_type CUSTOM 1 0 0` tells the computer players that it is a Nomad map.

Line 7, under `<PLAYER_SETUP>`, add:

```rms
nomad_resources
ai_info_map_type CUSTOM 1 0 0
```

**2.** No Town Center: each player builds his own.

Take out, from line 413:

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

From line 421, this goes out:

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

Take out, from line 428:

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

Take out, from line 446:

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

Take out, from line 461:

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

### 260

> **They ask:** Make this map fit for Death Match. Tell me what to change, I do it by hand.
>
> > *[Map of 21,371 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** Around the loose trees and berries: this goes before the first of them.

Line 50, before `create_object REED_TREE`, add:

```rms
if DEATH_MATCH
else
```

**2.** And this after the last.

Line 71, after the block of `FORAGE`, add:

```rms
endif
```

**3.** Around the loose trees and berries: this goes before the first of them.

Line 94, before `create_object REED_TREE`, add:

```rms
if DEATH_MATCH
else
```

**4.** And this after the last.

Line 115, after the block of `FORAGE`, add:

```rms
endif
```

**5.** Around the loose trees and berries: this goes before the first of them.

Line 138, before `create_object REED_TREE`, add:

```rms
if DEATH_MATCH
else
```

**6.** And this after the last.

Line 159, after the block of `FORAGE`, add:

```rms
endif
```

**7.** Around the loose trees and berries: this goes before the first of them.

Line 182, before `create_object REED_TREE`, add:

```rms
if DEATH_MATCH
else
```

**8.** And this after the last.

Line 203, after the block of `FORAGE`, add:

```rms
endif
```

**9.** Around the loose trees and berries: this goes before the first of them.

Line 226, before `create_object REED_TREE`, add:

```rms
if DEATH_MATCH
else
```

**10.** And this after the last.

Line 247, after the block of `FORAGE`, add:

```rms
endif
```

**11.** Around the loose trees and berries: this goes before the first of them.

Line 270, before `create_object REED_TREE`, add:

```rms
if DEATH_MATCH
else
```

**12.** And this after the last.

Line 291, after the block of `FORAGE`, add:

```rms
endif
```

**13.** Around the loose trees and berries: this goes before the first of them.

Line 314, before `create_object REED_TREE`, add:

```rms
if DEATH_MATCH
else
```

**14.** And this after the last.

Line 335, after the block of `FORAGE`, add:

```rms
endif
```

**15.** Around the loose trees and berries: this goes before the first of them.

Line 358, before `create_object REED_TREE`, add:

```rms
if DEATH_MATCH
else
```

**16.** And this after the last.

Line 379, after the block of `FORAGE`, add:

```rms
endif
```

**17.** Around the loose trees and berries: this goes before the first of them.

Line 402, before `create_object REED_TREE`, add:

```rms
if DEATH_MATCH
else
```

**18.** And this after the last.

Line 423, after the block of `FORAGE`, add:

```rms
endif
```

**19.** Around the loose trees and berries: this goes before the first of them.

Line 446, before `create_object REED_TREE`, add:

```rms
if DEATH_MATCH
else
```

**20.** And this after the last.

Line 467, after the block of `FORAGE`, add:

```rms
endif
```

**21.** Around the loose trees and berries: this goes before the first of them.

Line 490, before `create_object REED_TREE`, add:

```rms
if DEATH_MATCH
else
```

**22.** And this after the last.

Line 511, after the block of `FORAGE`, add:

```rms
endif
```

**23.** Around the loose trees and berries: this goes before the first of them.

Line 534, before `create_object REED_TREE`, add:

```rms
if DEATH_MATCH
else
```

**24.** And this after the last.

Line 555, after the block of `FORAGE`, add:

```rms
endif
```

**25.** Around the loose trees and berries: this goes before the first of them.

Line 578, before `create_object REED_TREE`, add:

```rms
if DEATH_MATCH
else
```

**26.** And this after the last.

Line 599, after the block of `FORAGE`, add:

```rms
endif
```

**27.** Around the loose trees and berries: this goes before the first of them.

Line 622, before `create_object REED_TREE`, add:

```rms
if DEATH_MATCH
else
```

**28.** And this after the last.

Line 643, after the block of `FORAGE`, add:

```rms
endif
```

**29.** Around the loose trees and berries: this goes before the first of them.

Line 666, before `create_object REED_TREE`, add:

```rms
if DEATH_MATCH
else
```

**30.** And this after the last.

Line 687, after the block of `FORAGE`, add:

```rms
endif
```

**31.** Around the loose trees and berries: this goes before the first of them.

Line 710, before `create_object REED_TREE`, add:

```rms
if DEATH_MATCH
else
```

**32.** And this after the last.

Line 731, after the block of `FORAGE`, add:

```rms
endif
```

**33.** Around the loose trees and berries: this goes before the first of them.

Line 754, before `create_object REED_TREE`, add:

```rms
if DEATH_MATCH
else
```

**34.** And this after the last.

Line 775, after the block of `FORAGE`, add:

```rms
endif
```

**35.** Around the loose trees and berries: this goes before the first of them.

Line 798, before `create_object REED_TREE`, add:

```rms
if DEATH_MATCH
else
```

**36.** And this after the last.

Line 819, after the block of `FORAGE`, add:

```rms
endif
```

**37.** Around the loose trees and berries: this goes before the first of them.

Line 842, before `create_object REED_TREE`, add:

```rms
if DEATH_MATCH
else
```

**38.** And this after the last.

Line 863, after the block of `FORAGE`, add:

```rms
endif
```

**39.** Around the loose trees and berries: this goes before the first of them.

Line 886, before `create_object REED_TREE`, add:

```rms
if DEATH_MATCH
else
```

**40.** And this after the last.

Line 907, after the block of `FORAGE`, add:

```rms
endif
```

**41.** Around the loose trees and berries: this goes before the first of them.

Line 930, before `create_object REED_TREE`, add:

```rms
if DEATH_MATCH
else
```

**42.** And this after the last.

Line 951, after the block of `FORAGE`, add:

```rms
endif
```

**43.** Around the loose trees and berries: this goes before the first of them.

Line 974, before `create_object REED_TREE`, add:

```rms
if DEATH_MATCH
else
```

**44.** And this after the last.

Line 995, after the block of `FORAGE`, add:

```rms
endif
```

**45.** Around the loose trees: this goes before the first of them.

Line 1018, before `create_object REED_TREE`, add:

```rms
if DEATH_MATCH
else
```

**46.** And this after the last.

Line 1027, after the block of `REED_TREE`, add:

```rms
endif
```

- In Death Match everyone starts with 20,000 food and wood. Nobody has time for berries and sheep, and they stand in the way.
- The empty first half is right: when Death Match is chosen, nothing is placed. In every other game the `else` counts, and all stays as it was.

I have read it, not played it.

---

### 261

> **They ask:** Make a 1v1 version of this map, as fair as you can. Tell me what to change, I do it by hand.
>
> > *[Map of 20,399 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** Both players at 36 percent of the map from the middle, with no play. So neither of them begins nearer to it.

Line 29, inside `create_player_lands`, right after its `{`, add:

```rms
  circle_radius 36 0
```

**2.** The gold could lie 12 to 28 tiles away, so one player could be 16 tiles worse off. Now it is 12 to 18.

Line 472, `max_distance_to_players    28`, becomes:

```rms
max_distance_to_players 18
```

**3.** The stone could lie 14 to 30 tiles away, so one player could be 16 tiles worse off. Now it is 14 to 20.

Line 488, `max_distance_to_players    30`, becomes:

```rms
max_distance_to_players 20
```

**4.** The deer could lie 14 to 30 tiles away, so one player could be 16 tiles worse off. Now it is 14 to 20.

Line 525, `max_distance_to_players    30`, becomes:

```rms
max_distance_to_players 20
```

- The 6 tiles of play are my choice. Less is fairer, but if woods or water fill that ring, a mine may find no place.
- Make ten maps and compare the two sides. That tells you more than any rule.

I have read it, not played it.

---

### 262

> **They ask:** Turn this map into a Nomad start, with no Town Center. Tell me what to change, I do it by hand.
>
> > *[Map of 15,978 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** `nomad_resources` gives each player the price of a Town Center.

Line 9, under `<PLAYER_SETUP>`, add:

```rms
nomad_resources
```

**2.** The second word after the map type tells the computer players that this is a Nomad map. It must be 1.

Line 11, `ai_info_map_type GOLD_RUSH 0 0 0`, becomes:

```rms
ai_info_map_type GOLD_RUSH 1 0 0
```

**3.** No Town Center: each player builds his own.

Take out, from line 303:

```rms
create_object TOWN_CENTER {
  set_place_for_every_player
  max_distance_to_players 0
}
```

**4.** The villagers start scattered, 12 tiles or more from each other. No number is written, so each civilization gets its own.

From line 317, this goes out:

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

Take out, from line 325:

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

Take out, from line 341:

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

Take out, from line 348:

```rms
create_object CASTLE {
    set_place_for_every_player
    terrain_to_place_on GRASS_CLIFFS
    min_distance_to_players 10
    set_circular_placement
    find_closest
    min_distance_group_placement 2
  }
```

**8.** No wolves either, for the same reason.

Take out, from line 632:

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

Take out, from line 653:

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

### 263

> **They ask:** Make a 4v4 version of this map, with the allies together. Only what changes.
>
> > *[Map of 15,367 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** Allies now stand side by side. They stand about 14 tiles apart, twice your `base_size` of 7.

Line 13, `random_placement  /* note this is only currently valid entry */`, becomes:

```rms
grouped_by_team  /* note this is only currently valid entry */
```

**2.** 8 relics for eight players, where there were 5.

Line 735, `number_of_objects            5`, becomes:

```rms
number_of_objects 8
```

- How much more for eight is my choice, not a rule.
- `grouped_by_team` works only when "Team Together" is ticked in the lobby. It is ticked unless someone takes it out.

I have read it, not played it.

---

### 264

> **They ask:** Two of us want to duel on this map. Make it fairer. It must stay as it is for other numbers of players. Show me the changes one by one.
>
> > *[Map of 16,543 characters, whole in the lesson itself.]*

**Vitruvius:** Both players at 32 percent of the map from the middle, with no play. So neither of them begins nearer to it.

Line 53, inside `create_player_lands`, right after its `{`, add:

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

### 265

> **They ask:** Turn this map into a Nomad start, with no Town Center. Only what changes.
>
> > *[Map of 15,279 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** `nomad_resources` gives each player the price of a Town Center. `force_nomad_treaty` forbids fighting until all have built one, five minutes at most. `ai_info_map_type CUSTOM 1 0 0` tells the computer players that it is a Nomad map.

Line 4, under `<PLAYER_SETUP>`, add:

```rms
nomad_resources
force_nomad_treaty
ai_info_map_type CUSTOM 1 0 0
```

**2.** No Town Center: each player builds his own.

Take out, from line 133:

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

From line 141, this goes out:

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

Take out, from line 148:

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

Take out, from line 156:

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

Take out, from line 171:

```rms
create_object CASTLE
{
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    10
}
```

**7.** No jaguars either, for the same reason.

Take out, from line 364:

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

Take out, from line 605:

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

### 266

> **They ask:** Make a 1v1 version of this map, as fair as you can. Tell me what to change, I do it by hand.
>
> > *[Map of 11,184 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** Both players at 36 percent of the map from the middle, with no play. So neither of them begins nearer to it.

Line 13, inside `create_player_lands`, right after its `{`, add:

```rms
  circle_radius 36 0
```

**2.** The deer could lie 10 to 22 tiles away, so one player could be 12 tiles worse off. Now it is 10 to 16.

Line 201, `max_distance_to_players 22`, becomes:

```rms
max_distance_to_players 16
```

**3.** The boar could lie 12 to 22 tiles away, so one player could be 10 tiles worse off. Now it is 12 to 18.

Line 212, `max_distance_to_players 22`, becomes:

```rms
max_distance_to_players 18
```

**4.** The gold could lie 25 to 35 tiles away, so one player could be 10 tiles worse off. Now it is 25 to 31.

Line 255, `max_distance_to_players    35`, becomes:

```rms
max_distance_to_players 31
```

- The 6 tiles of play are my choice. Less is fairer, but if woods or water fill that ring, a mine may find no place.
- Make ten maps and compare the two sides. That tells you more than any rule.

I have read it, not played it.

---

### 267

> **They ask:** This map has no king. Add what Regicide needs. Tell me what to change, I do it by hand.
>
> > *[Map of 15,110 characters, whole in the lesson itself.]*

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

### 268

> **They ask:** Make a 4v4 version of this map, with the allies together. Give me the whole file.
>
> > *[Map of 4,711 characters, whole in the lesson itself.]*

**Vitruvius:** - Allies now stand side by side. They stand about 8 tiles apart, twice your `base_size` of 4.
- 8 relics for eight players, where there were 5.

The whole map, for four against four:

> *[Map of 4,710 characters, whole in the lesson itself.]*

- The gold and stone in the field already grow with the map or the players, so I left them.
- How much more for eight is my choice, not a rule.
- `grouped_by_team` works only when "Team Together" is ticked in the lobby. It is ticked unless someone takes it out.

The rest I left as it was. I have read it, not played it.

---

### 269

> **They ask:** Two of us want to duel on this map. Make it fairer. Only what changes.
>
> > *[Map of 18,386 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** Both players at 36 percent of the map from the middle, with no play. So neither of them begins nearer to it.

Line 11, inside `create_player_lands`, right after its `{`, add:

```rms
  circle_radius 36 0
```

**2.** The gold could lie 25 to 35 tiles away, so one player could be 10 tiles worse off. Now it is 25 to 31.

Line 363, `max_distance_to_players 35`, becomes:

```rms
max_distance_to_players 31
```

- The 6 tiles of play are my choice. Less is fairer, but if woods or water fill that ring, a mine may find no place.
- Make ten maps and compare the two sides. That tells you more than any rule.

I have read it, not played it.

---

### 270

> **They ask:** This map has no king. Add what Regicide needs. Only what changes.
>
> > *[Map of 15,956 characters, whole in the lesson itself.]*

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

### 271

> **They ask:** Make a Nomad version of this map. Tell me what to change, I do it by hand.
>
> > *[Map of 19,145 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** `nomad_resources` gives each player the price of a Town Center. `force_nomad_treaty` forbids fighting until all have built one, five minutes at most.

Line 1, under `<PLAYER_SETUP>`, add:

```rms
nomad_resources
force_nomad_treaty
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

### 272

> **They ask:** Turn this Nomad map back into an ordinary one. Give me the whole file.
>
> > *[Map of 14,598 characters, whole in the lesson itself.]*

**Vitruvius:** - The Town Center is back, on the spot where the player begins.
- The villagers stand near it again, and the scout is there.
- `nomad_resources` is gone: nobody has to pay for a Town Center any more.

The whole map, for the usual start:

> *[Map of 15,808 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it.

---

### 273

> **They ask:** Make this map fit for Death Match. Tell me what to change, I do it by hand.
>
> > *[Map of 10,211 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** Around the sheep, deer and boar: this goes before the first of them.

Line 167, before `create_object SHEEP`, add:

```rms
if DEATH_MATCH
else
```

**2.** And this after the last.

Line 231, after the block of `BOAR`, add:

```rms
endif
```

**3.** Around the berries: this goes before the first of them.

Line 306, before `create_object FORAGE`, add:

```rms
if DEATH_MATCH
else
```

**4.** And this after the last.

Line 316, after the block of `FORAGE`, add:

```rms
endif
```

**5.** Around the deer and loose trees: this goes before the first of them.

Line 483, before `create_object DEER`, add:

```rms
if DEATH_MATCH
else
```

**6.** And this after the last.

Line 505, after the block of `PALMTREE`, add:

```rms
endif
```

- In Death Match everyone starts with 20,000 food and wood. Nobody has time for berries and sheep, and they stand in the way.
- The empty first half is right: when Death Match is chosen, nothing is placed. In every other game the `else` counts, and all stays as it was.

I have read it, not played it.

---

### 274

> **They ask:** Make a 4v4 version of this map, with the allies together. It must stay as it is for other numbers of players. Show me the changes one by one.
>
> > *[Map of 10,977 characters, whole in the lesson itself.]*

**Vitruvius:** Allies now stand side by side. They stand about 40 tiles apart, twice your `base_size` of 20.

Line 5, `random_placement`, becomes:

```rms
grouped_by_team
```

- `grouped_by_team` works only when "Team Together" is ticked in the lobby. It is ticked unless someone takes it out.

I have read it, not played it.

---

### 275

> **They ask:** Make a Nomad version of this map. Tell me what to change, I do it by hand.
>
> > *[Map of 10,791 characters, whole in the lesson itself.]*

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
  number_of_objects             0
  set_place_for_every_player
  min_distance_to_players       7
  max_distance_to_players       9
 }
```

**4.** In Regicide, a Nomad map may give the king without a castle, and then the extra villagers would have no houses.

Take out, from line 99:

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

Take out, from line 114:

```rms
create_object CASTLE
{
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    10
}
```

**6.** No Town Center: each player builds his own.

Take out, from line 123:

```rms
create_object TOWN_CENTER
{
  set_place_for_every_player
  min_distance_to_players        0
  max_distance_to_players        0
}
```

**7.** No wolves either, for the same reason.

Take out, from line 521:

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

Take out, from line 531:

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

### 276

> **They ask:** Turn this Nomad map back into an ordinary one. The whole script, please.
>
> > *[Map of 4,820 characters, whole in the lesson itself.]*

**Vitruvius:** - The Town Center is back, on the spot where the player begins.
- The villagers stand near it again, and the scout is there.
- `nomad_resources` is gone: nobody has to pay for a Town Center any more.
- So is `force_nomad_treaty`.

The whole map, for the usual start:

> *[Map of 5,372 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it.

---

### 277

> **They ask:** I want to play this as Nomad. What has to change? The whole script, please.
>
> > *[Map of 5,215 characters, whole in the lesson itself.]*

**Vitruvius:** - `nomad_resources` gives each player the price of a Town Center. `ai_info_map_type CUSTOM 1 0 0` tells the computer players that it is a Nomad map.
- No Town Center: each player builds his own.
- The villagers start scattered, 12 tiles or more from each other. No number is written, so each civilization gets its own.
- No scout: it would kill lonely villagers in the first minute.
- In Regicide, a Nomad map may give the king without a castle, and then the extra villagers would have no houses.
- In Regicide, a Nomad map may give the king without a castle. Each player builds his own.

The whole map, for Nomad:

> *[Map of 4,881 characters, whole in the lesson itself.]*

- How far the villagers scatter is my choice: change the 30 and the 12 as you like.
- The mines and the food stay where they were, so a player who builds near his first villagers finds them.

The rest I left as it was. I have read it, not played it.

---

### 278

> **They ask:** We want to play Regicide on this map. Change what is needed. Tell me what to change, I do it by hand.
>
> > *[Map of 11,045 characters, whole in the lesson itself.]*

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
    avoid_forest_zone 4
  }
endif
```

- **The king is the one thing you must not forget:** in Regicide a player without a king has lost at once.
- The castle houses the extra villagers.

I have read it, not played it.

---

### 279

> **They ask:** This map has no king. Add what Regicide needs. Give me the whole file.
>
> > *[Map of 6,028 characters, whole in the lesson itself.]*

**Vitruvius:** - It belongs after the block of `SCOUT`, and counts only when Regicide is chosen.

The whole map, for Regicide:

> *[Map of 6,385 characters, whole in the lesson itself.]*

- **The king is the one thing you must not forget:** in Regicide a player without a king has lost at once.
- The castle houses the extra villagers.

The rest I left as it was. I have read it, not played it.

---

### 280

> **They ask:** I want to play this as Nomad. What has to change? Show me the changes one by one.
>
> > *[Map of 17,328 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** `nomad_resources` gives each player the price of a Town Center. `ai_info_map_type CUSTOM 1 0 0` tells the computer players that it is a Nomad map.

Line 44, under `<PLAYER_SETUP>`, add:

```rms
nomad_resources
ai_info_map_type CUSTOM 1 0 0
```

**2.** No Town Center: each player builds his own.

Take out, from line 129:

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

From line 137, this goes out:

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

Take out, from line 144:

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

Take out, from line 152:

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

Take out, from line 167:

```rms
create_object CASTLE
{
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    12
}
```

**7.** No wolves either, for the same reason.

Take out, from line 830:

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

Take out, from line 840:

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

### 281

> **They ask:** We are eight, in two teams. Change this map for us. It must stay as it is for other numbers of players. Only what changes.
>
> > *[Map of 17,933 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** Allies now stand side by side. They stand about 10 tiles apart, twice your `base_size` of 5.

Line 10, `random_placement`, becomes:

```rms
grouped_by_team
```

**2.** 8 relics for eight players, where there were 5.

Line 507, `number_of_objects        5`, becomes:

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

### 282

> **They ask:** Make a 4v4 version of this map, with the allies together. Only what changes.
>
> > *[Map of 6,595 characters, whole in the lesson itself.]*

**Vitruvius:** The line numbers are those of your file as it is now, so begin at the bottom and go up.

**1.** Allies now stand side by side. They stand about 18 tiles apart, twice your `base_size` of 9.

Line 9, `random_placement`, becomes:

```rms
grouped_by_team
```

**2.** 8 relics for eight players, where there were 5.

Line 145, `number_of_objects        5`, becomes:

```rms
number_of_objects 8
```

- How much more for eight is my choice, not a rule.
- `grouped_by_team` works only when "Team Together" is ticked in the lobby. It is ticked unless someone takes it out.

I have read it, not played it.

---

### 283

> **They ask:** Make a 1v1 version of this map, as fair as you can. It must stay as it is for other numbers of players. Only what changes.
>
> > *[Map of 4,711 characters, whole in the lesson itself.]*

**Vitruvius:** Both players at 36 percent of the map from the middle, with no play. So neither of them begins nearer to it.

Line 31, inside `create_player_lands`, right after its `{`, add:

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

[Next page](variants_v1_07.md)
