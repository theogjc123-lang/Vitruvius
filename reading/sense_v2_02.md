# Scripts to read with sense, page 2 of 2

### 54

> **They ask:** The Town Centers stand at the edge of the players' land and not in the middle.
>
> ```rms
> <PLAYER_SETUP>
> random_placement
>
> <LAND_GENERATION>
> base_terrain SNOW
> create_player_lands {
>   terrain_type SNOW
>   land_percent 40
>   base_size 9
> }
>
> <TERRAIN_GENERATION>
> create_terrain SNOW_FOREST {
>   base_terrain SNOW
>   land_percent 12
>   number_of_clumps 12
>   set_scale_by_groups
>   spacing_to_other_terrain_types 4
>   set_avoid_player_start_areas 11
> }
>
> <OBJECTS_GENERATION>
> create_object TOWN_CENTER {
>   set_place_for_every_player
>   min_distance_to_players 19
>   max_distance_to_players 25
> }
> create_object VILLAGER {
>   set_place_for_every_player
>   min_distance_to_players 5
>   max_distance_to_players 7
> }
> create_object SCOUT {
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 8
> }
> create_object FORAGE {
>   number_of_objects 6
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 9
>   max_distance_to_players 12
> }
> create_object GOLD {
>   number_of_objects 7
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 11
>   max_distance_to_players 16
> }
> create_object STONE {
>   number_of_objects 5
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 13
>   max_distance_to_players 19
> }
> create_object SHEEP {
>   number_of_objects 4
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 7
>   max_distance_to_players 9
> }
> ```

**Vitruvius:** The Town Center was told to stay at least 19 tiles from the middle of its own land. The town belongs in the middle, so the distance should be `max_distance_to_players 0`, with no least distance.

```rms
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain SNOW
create_player_lands {
  terrain_type SNOW
  land_percent 40
  base_size 9
}

<TERRAIN_GENERATION>
create_terrain SNOW_FOREST {
  base_terrain SNOW
  land_percent 12
  number_of_clumps 12
  set_scale_by_groups
  spacing_to_other_terrain_types 4
  set_avoid_player_start_areas 11
}

<OBJECTS_GENERATION>
create_object TOWN_CENTER {
  set_place_for_every_player
  max_distance_to_players 0
}
create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 5
  max_distance_to_players 7
}
create_object SCOUT {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
}
create_object FORAGE {
  number_of_objects 6
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 12
}
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 11
  max_distance_to_players 16
}
create_object STONE {
  number_of_objects 5
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 13
  max_distance_to_players 19
}
create_object SHEEP {
  number_of_objects 4
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}
```

Nothing else was touched.

---

### 55

> **They ask:** What will this give each player?
>
> ```rms
> create_object SHEEP {
>   number_of_objects 4
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 7
>   max_distance_to_players 9
> }
> create_object GOLD {
>   number_of_objects 7
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 9
>   max_distance_to_players 13
> }
> ```

**Vitruvius:** For each player:

- 4 sheep, between 7 and 9 tiles away, belonging to nobody.
- 7 pieces of gold, close together, between 9 and 13 tiles away, belonging to nobody.

Nothing else: the rest must come from other parts of the script.

---

### 56

> **They ask:** Read this for me in plain words.
>
> ```rms
> create_object GOLD {
>   number_of_objects 7
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 11
>   max_distance_to_players 16
> }
> create_object SCOUT {
>   set_place_for_every_player
>   min_distance_to_players 8
>   max_distance_to_players 9
> }
> create_object BOAR {
>   number_of_objects 2
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 9
>   max_distance_to_players 12
> }
> ```

**Vitruvius:** For each player:

- 7 pieces of gold, close together, between 11 and 16 tiles away, belonging to nobody.
- One scout, between 8 and 9 tiles away.
- 2 boars, between 9 and 12 tiles away, belonging to nobody.

The distances are counted from the middle of the player's land.

---

### 57

> **They ask:** Tell me exactly what this part of my map does.
>
> ```rms
> create_object STONE {
>   number_of_objects 5
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 18
> }
> create_object SCOUT {
>   set_place_for_every_player
>   min_distance_to_players 8
>   max_distance_to_players 9
> }
> ```

**Vitruvius:** For each player:

- 5 pieces of stone, close together, between 14 and 18 tiles away, belonging to nobody.
- One scout, between 8 and 9 tiles away.

Nothing else: the rest must come from other parts of the script.

---

### 58

> **They ask:** Tell me exactly what this part of my map does.
>
> ```rms
> create_object STONE {
>   number_of_objects 5
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 9
>   max_distance_to_players 13
> }
> create_object TOWN_CENTER {
>   set_place_for_every_player
>   max_distance_to_players 0
> }
> create_object SHEEP {
>   number_of_objects 4
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 7
>   max_distance_to_players 9
> }
> create_object GOLD {
>   number_of_objects 7
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 9
>   max_distance_to_players 13
> }
> ```

**Vitruvius:** For each player:

- 5 pieces of stone, close together, between 9 and 13 tiles away, belonging to nobody.
- One Town Center, in the middle of the player's land.
- 4 sheep, between 7 and 9 tiles away, belonging to nobody.
- 7 pieces of gold, close together, between 9 and 13 tiles away, belonging to nobody.

---

### 59

> **They ask:** Read this for me in plain words.
>
> ```rms
> create_object GOLD {
>   number_of_objects 7
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 9
>   max_distance_to_players 13
> }
> create_object SCOUT {
>   set_place_for_every_player
>   min_distance_to_players 8
>   max_distance_to_players 9
> }
> ```

**Vitruvius:** For each player:

- 7 pieces of gold, close together, between 9 and 13 tiles away, belonging to nobody.
- One scout, between 8 and 9 tiles away.

The distances are counted from the middle of the player's land.

---

### 60

> **They ask:** Read this for me in plain words.
>
> ```rms
> create_object SHEEP {
>   number_of_objects 4
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 7
>   max_distance_to_players 9
> }
> create_object GOLD {
>   number_of_objects 7
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 9
>   max_distance_to_players 13
> }
> create_object STONE {
>   number_of_objects 5
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 18
> }
> ```

**Vitruvius:** For each player:

- 4 sheep, between 7 and 9 tiles away, belonging to nobody.
- 7 pieces of gold, close together, between 9 and 13 tiles away, belonging to nobody.
- 5 pieces of stone, close together, between 14 and 18 tiles away, belonging to nobody.

The distances are counted from the middle of the player's land.

---

### 61

> **They ask:** Read this for me in plain words.
>
> ```rms
> create_object GOLD {
>   number_of_objects 7
>   set_tight_grouping
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 11
>   max_distance_to_players 14
> }
> create_object TOWN_CENTER {
>   set_place_for_every_player
>   max_distance_to_players 0
> }
> ```

**Vitruvius:** For each player:

- 7 pieces of gold, close together, between 11 and 14 tiles away, belonging to nobody.
- One Town Center, in the middle of the player's land.

The distances are counted from the middle of the player's land.

---

### 62

> **They ask:** what does this do
>
> ```rms
> create_object FORAGE {
>   number_of_objects 6
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 8
>   max_distance_to_players 11
> }
> create_object SHEEP {
>   number_of_objects 4
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 7
>   max_distance_to_players 9
> }
> ```

**Vitruvius:** For each player:

- 6 berry bushes, close together, between 8 and 11 tiles away, belonging to nobody.
- 4 sheep, between 7 and 9 tiles away, belonging to nobody.

---

### 63

> **They ask:** what does this do
>
> ```rms
> create_object GOLD {
>   number_of_objects 7
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 9
>   max_distance_to_players 13
> }
> create_object SCOUT {
>   set_place_for_every_player
>   min_distance_to_players 7
>   max_distance_to_players 9
> }
> create_object SHEEP {
>   number_of_objects 4
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 7
>   max_distance_to_players 9
> }
> ```

**Vitruvius:** For each player:

- 7 pieces of gold, close together, between 9 and 13 tiles away, belonging to nobody.
- One scout, between 7 and 9 tiles away.
- 4 sheep, between 7 and 9 tiles away, belonging to nobody.

Nothing else: the rest must come from other parts of the script.

---

### 64

> **They ask:** What will this give each player?
>
> ```rms
> create_object FORAGE {
>   number_of_objects 6
>   set_tight_grouping
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 10
>   max_distance_to_players 12
> }
> create_object GOLD {
>   number_of_objects 7
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 16
> }
> create_object STONE {
>   number_of_objects 5
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 13
>   max_distance_to_players 19
> }
> create_object BOAR {
>   number_of_objects 2
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 9
>   max_distance_to_players 12
> }
> ```

**Vitruvius:** For each player:

- 6 berry bushes, close together, between 10 and 12 tiles away, belonging to nobody.
- 7 pieces of gold, close together, between 12 and 16 tiles away, belonging to nobody.
- 5 pieces of stone, close together, between 13 and 19 tiles away, belonging to nobody.
- 2 boars, between 9 and 12 tiles away, belonging to nobody.

---

### 65

> **They ask:** Tell me exactly what this part of my map does.
>
> ```rms
> create_object SHEEP {
>   number_of_objects 4
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 7
>   max_distance_to_players 9
> }
> create_object FORAGE {
>   number_of_objects 6
>   set_tight_grouping
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 10
>   max_distance_to_players 12
> }
> create_object SCOUT {
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 8
> }
> create_object TOWN_CENTER {
>   set_place_for_every_player
>   max_distance_to_players 0
> }
> ```

**Vitruvius:** For each player:

- 4 sheep, between 7 and 9 tiles away, belonging to nobody.
- 6 berry bushes, close together, between 10 and 12 tiles away, belonging to nobody.
- One scout, between 6 and 8 tiles away.
- One Town Center, in the middle of the player's land.

Nothing else: the rest must come from other parts of the script.

---

### 66

> **They ask:** What will this give each player?
>
> ```rms
> create_object SHEEP {
>   number_of_objects 4
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 7
>   max_distance_to_players 9
> }
> create_object SCOUT {
>   set_place_for_every_player
>   min_distance_to_players 7
>   max_distance_to_players 9
> }
> create_object FORAGE {
>   number_of_objects 6
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 8
>   max_distance_to_players 11
> }
> ```

**Vitruvius:** For each player:

- 4 sheep, between 7 and 9 tiles away, belonging to nobody.
- One scout, between 7 and 9 tiles away.
- 6 berry bushes, close together, between 8 and 11 tiles away, belonging to nobody.

Nothing else: the rest must come from other parts of the script.

---

### 67

> **They ask:** What will this give each player?
>
> ```rms
> create_object BOAR {
>   number_of_objects 2
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 9
>   max_distance_to_players 12
> }
> create_object SCOUT {
>   set_place_for_every_player
>   min_distance_to_players 7
>   max_distance_to_players 9
> }
> create_object TOWN_CENTER {
>   set_place_for_every_player
>   max_distance_to_players 0
> }
> create_object FORAGE {
>   number_of_objects 6
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 13
> }
> ```

**Vitruvius:** For each player:

- 2 boars, between 9 and 12 tiles away, belonging to nobody.
- One scout, between 7 and 9 tiles away.
- One Town Center, in the middle of the player's land.
- 6 berry bushes, close together, between 10 and 13 tiles away, belonging to nobody.

---

### 68

> **They ask:** what does this do
>
> ```rms
> create_object SHEEP {
>   number_of_objects 4
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 7
>   max_distance_to_players 9
> }
> create_object TOWN_CENTER {
>   set_place_for_every_player
>   max_distance_to_players 0
> }
> ```

**Vitruvius:** For each player:

- 4 sheep, between 7 and 9 tiles away, belonging to nobody.
- One Town Center, in the middle of the player's land.

The distances are counted from the middle of the player's land.

---

### 69

> **They ask:** Read this for me in plain words.
>
> ```rms
> create_object BOAR {
>   number_of_objects 2
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 9
>   max_distance_to_players 12
> }
> create_object STONE {
>   number_of_objects 5
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 13
>   max_distance_to_players 19
> }
> create_object SCOUT {
>   set_place_for_every_player
>   min_distance_to_players 7
>   max_distance_to_players 9
> }
> ```

**Vitruvius:** For each player:

- 2 boars, between 9 and 12 tiles away, belonging to nobody.
- 5 pieces of stone, close together, between 13 and 19 tiles away, belonging to nobody.
- One scout, between 7 and 9 tiles away.

Nothing else: the rest must come from other parts of the script.

---

### 70

> **They ask:** Tell me exactly what this part of my map does.
>
> ```rms
> create_object GOLD {
>   number_of_objects 7
>   set_tight_grouping
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 11
>   max_distance_to_players 14
> }
> create_object TOWN_CENTER {
>   set_place_for_every_player
>   max_distance_to_players 0
> }
> create_object FORAGE {
>   number_of_objects 6
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 8
>   max_distance_to_players 11
> }
> ```

**Vitruvius:** For each player:

- 7 pieces of gold, close together, between 11 and 14 tiles away, belonging to nobody.
- One Town Center, in the middle of the player's land.
- 6 berry bushes, close together, between 8 and 11 tiles away, belonging to nobody.

Nothing else: the rest must come from other parts of the script.

---

### 71

> **They ask:** Read this for me in plain words.
>
> ```rms
> create_object SCOUT {
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 8
> }
> create_object GOLD {
>   number_of_objects 7
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 16
> }
> ```

**Vitruvius:** For each player:

- One scout, between 6 and 8 tiles away.
- 7 pieces of gold, close together, between 12 and 16 tiles away, belonging to nobody.

---

### 72

> **They ask:** what does this do
>
> ```rms
> create_object GOLD {
>   number_of_objects 7
>   set_tight_grouping
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 11
>   max_distance_to_players 14
> }
> create_object SCOUT {
>   set_place_for_every_player
>   min_distance_to_players 7
>   max_distance_to_players 9
> }
> create_object FORAGE {
>   number_of_objects 6
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 8
>   max_distance_to_players 11
> }
> create_object STONE {
>   number_of_objects 5
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 13
>   max_distance_to_players 19
> }
> ```

**Vitruvius:** For each player:

- 7 pieces of gold, close together, between 11 and 14 tiles away, belonging to nobody.
- One scout, between 7 and 9 tiles away.
- 6 berry bushes, close together, between 8 and 11 tiles away, belonging to nobody.
- 5 pieces of stone, close together, between 13 and 19 tiles away, belonging to nobody.

The distances are counted from the middle of the player's land.

---

### 73

> **They ask:** Tell me exactly what this part of my map does.
>
> ```rms
> create_object STONE {
>   number_of_objects 5
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 13
>   max_distance_to_players 19
> }
> create_object GOLD {
>   number_of_objects 7
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 9
>   max_distance_to_players 13
> }
> create_object TOWN_CENTER {
>   set_place_for_every_player
>   max_distance_to_players 0
> }
> ```

**Vitruvius:** For each player:

- 5 pieces of stone, close together, between 13 and 19 tiles away, belonging to nobody.
- 7 pieces of gold, close together, between 9 and 13 tiles away, belonging to nobody.
- One Town Center, in the middle of the player's land.

The distances are counted from the middle of the player's land.

---

### 74

> **They ask:** Read this for me in plain words.
>
> ```rms
> create_object STONE {
>   number_of_objects 5
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 18
> }
> create_object SHEEP {
>   number_of_objects 4
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 7
>   max_distance_to_players 9
> }
> create_object BOAR {
>   number_of_objects 2
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 9
>   max_distance_to_players 12
> }
> create_object SCOUT {
>   set_place_for_every_player
>   min_distance_to_players 8
>   max_distance_to_players 9
> }
> ```

**Vitruvius:** For each player:

- 5 pieces of stone, close together, between 14 and 18 tiles away, belonging to nobody.
- 4 sheep, between 7 and 9 tiles away, belonging to nobody.
- 2 boars, between 9 and 12 tiles away, belonging to nobody.
- One scout, between 8 and 9 tiles away.

---

### 75

> **They ask:** what does this do
>
> ```rms
> create_object GOLD {
>   number_of_objects 7
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 11
>   max_distance_to_players 16
> }
> create_object TOWN_CENTER {
>   set_place_for_every_player
>   max_distance_to_players 0
> }
> create_object SCOUT {
>   set_place_for_every_player
>   min_distance_to_players 7
>   max_distance_to_players 9
> }
> ```

**Vitruvius:** For each player:

- 7 pieces of gold, close together, between 11 and 16 tiles away, belonging to nobody.
- One Town Center, in the middle of the player's land.
- One scout, between 7 and 9 tiles away.

The distances are counted from the middle of the player's land.

---

### 76

> **They ask:** Tell me exactly what this part of my map does.
>
> ```rms
> create_object SCOUT {
>   set_place_for_every_player
>   min_distance_to_players 8
>   max_distance_to_players 9
> }
> create_object GOLD {
>   number_of_objects 7
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 9
>   max_distance_to_players 13
> }
> ```

**Vitruvius:** For each player:

- One scout, between 8 and 9 tiles away.
- 7 pieces of gold, close together, between 9 and 13 tiles away, belonging to nobody.

The distances are counted from the middle of the player's land.

---

### 77

> **They ask:** What will this give each player?
>
> ```rms
> create_object FORAGE {
>   number_of_objects 6
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 8
>   max_distance_to_players 11
> }
> create_object BOAR {
>   number_of_objects 2
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 9
>   max_distance_to_players 12
> }
> create_object GOLD {
>   number_of_objects 7
>   set_tight_grouping
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 11
>   max_distance_to_players 14
> }
> ```

**Vitruvius:** For each player:

- 6 berry bushes, close together, between 8 and 11 tiles away, belonging to nobody.
- 2 boars, between 9 and 12 tiles away, belonging to nobody.
- 7 pieces of gold, close together, between 11 and 14 tiles away, belonging to nobody.

Nothing else: the rest must come from other parts of the script.

---

### 78

> **They ask:** Tell me exactly what this part of my map does.
>
> ```rms
> create_object STONE {
>   number_of_objects 5
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 18
> }
> create_object FORAGE {
>   number_of_objects 6
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 8
>   max_distance_to_players 11
> }
> create_object BOAR {
>   number_of_objects 2
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 9
>   max_distance_to_players 12
> }
> create_object GOLD {
>   number_of_objects 7
>   set_tight_grouping
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 11
>   max_distance_to_players 14
> }
> ```

**Vitruvius:** For each player:

- 5 pieces of stone, close together, between 14 and 18 tiles away, belonging to nobody.
- 6 berry bushes, close together, between 8 and 11 tiles away, belonging to nobody.
- 2 boars, between 9 and 12 tiles away, belonging to nobody.
- 7 pieces of gold, close together, between 11 and 14 tiles away, belonging to nobody.

The distances are counted from the middle of the player's land.

---

### 79

> **They ask:** Read this for me in plain words.
>
> ```rms
> create_object SCOUT {
>   set_place_for_every_player
>   min_distance_to_players 8
>   max_distance_to_players 9
> }
> create_object SHEEP {
>   number_of_objects 4
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 7
>   max_distance_to_players 9
> }
> create_object BOAR {
>   number_of_objects 2
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 9
>   max_distance_to_players 12
> }
> ```

**Vitruvius:** For each player:

- One scout, between 8 and 9 tiles away.
- 4 sheep, between 7 and 9 tiles away, belonging to nobody.
- 2 boars, between 9 and 12 tiles away, belonging to nobody.

The distances are counted from the middle of the player's land.

---

### 80

> **They ask:** Read this for me in plain words.
>
> ```rms
> create_object GOLD {
>   number_of_objects 7
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 16
> }
> create_object STONE {
>   number_of_objects 5
>   set_tight_grouping
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 13
>   max_distance_to_players 17
> }
> create_object SCOUT {
>   set_place_for_every_player
>   min_distance_to_players 8
>   max_distance_to_players 9
> }
> ```

**Vitruvius:** For each player:

- 7 pieces of gold, close together, between 12 and 16 tiles away, belonging to nobody.
- 5 pieces of stone, close together, between 13 and 17 tiles away, belonging to nobody.
- One scout, between 8 and 9 tiles away.

---

### 81

> **They ask:** What will this give each player?
>
> ```rms
> create_object GOLD {
>   number_of_objects 7
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 9
>   max_distance_to_players 13
> }
> create_object SCOUT {
>   set_place_for_every_player
>   min_distance_to_players 8
>   max_distance_to_players 9
> }
> create_object STONE {
>   number_of_objects 5
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 9
>   max_distance_to_players 13
> }
> ```

**Vitruvius:** For each player:

- 7 pieces of gold, close together, between 9 and 13 tiles away, belonging to nobody.
- One scout, between 8 and 9 tiles away.
- 5 pieces of stone, close together, between 9 and 13 tiles away, belonging to nobody.

Nothing else: the rest must come from other parts of the script.

---

### 82

> **They ask:** What will this give each player?
>
> ```rms
> create_object BOAR {
>   number_of_objects 2
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 9
>   max_distance_to_players 12
> }
> create_object SCOUT {
>   set_place_for_every_player
>   min_distance_to_players 8
>   max_distance_to_players 9
> }
> create_object STONE {
>   number_of_objects 5
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 18
> }
> ```

**Vitruvius:** For each player:

- 2 boars, between 9 and 12 tiles away, belonging to nobody.
- One scout, between 8 and 9 tiles away.
- 5 pieces of stone, close together, between 14 and 18 tiles away, belonging to nobody.

The distances are counted from the middle of the player's land.

---

### 83

> **They ask:** What will this give each player?
>
> ```rms
> create_object FORAGE {
>   number_of_objects 6
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 9
>   max_distance_to_players 12
> }
> create_object BOAR {
>   number_of_objects 2
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 9
>   max_distance_to_players 12
> }
> ```

**Vitruvius:** For each player:

- 6 berry bushes, close together, between 9 and 12 tiles away, belonging to nobody.
- 2 boars, between 9 and 12 tiles away, belonging to nobody.

Nothing else: the rest must come from other parts of the script.

---

### 84

> **They ask:** Tell me exactly what this part of my map does.
>
> ```rms
> create_object TOWN_CENTER {
>   set_place_for_every_player
>   max_distance_to_players 0
> }
> create_object BOAR {
>   number_of_objects 2
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 9
>   max_distance_to_players 12
> }
> create_object FORAGE {
>   number_of_objects 6
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 13
> }
> create_object SHEEP {
>   number_of_objects 4
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 7
>   max_distance_to_players 9
> }
> ```

**Vitruvius:** For each player:

- One Town Center, in the middle of the player's land.
- 2 boars, between 9 and 12 tiles away, belonging to nobody.
- 6 berry bushes, close together, between 10 and 13 tiles away, belonging to nobody.
- 4 sheep, between 7 and 9 tiles away, belonging to nobody.

---

[Back to the list](README.md)
