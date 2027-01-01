# The map doctor: mended, explained, counted, and given a new look, page 12 of 19

### 256

> **They ask:** Nobody has a Town Center any more! I only gave the lands a number.
>
> ```rms
> <LAND_GENERATION>
> base_terrain DIRT
> create_player_lands {
>   terrain_type DESERT
>   land_percent 5
>   base_size 15
>   border_fuzziness 20
>   clumping_factor 25
>   other_zone_avoidance_distance 5
>   land_id 1
> }
>
> <TERRAIN_GENERATION>
> create_terrain DIRT3 {
>   base_terrain DIRT
>   spacing_to_other_terrain_types 3
>   land_percent 10
>   number_of_clumps 5
>   clumping_factor 25
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> <OBJECTS_GENERATION>
> create_object SHEEP {
>   number_of_objects 2
>   number_of_groups 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 30
> }
> create_object DEER {
>   number_of_objects 4
>   number_of_groups 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 30
> }
> create_object BOAR {
>   number_of_objects 1
>   number_of_groups 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 16
>   max_distance_to_players 22
> }
> create_object GOLD {
>   number_of_objects 7
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 16
>   min_distance_group_placement 7
>   max_distance_to_other_zones 7
> }
> create_object STONE {
>   number_of_objects 5
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 18
>   min_distance_group_placement 7
>   max_distance_to_other_zones 7
> }
> create_object FORAGE {
>   number_of_objects 6
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 12
>   min_distance_group_placement 6
> }
> create_object GOLD {
>   number_of_objects 4
>   number_of_groups 1
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 25
>   max_distance_to_players 35
>   min_distance_group_placement 7
>   max_distance_to_other_zones 7
> }
> create_object GOLD {
>   number_of_groups 3
>   number_of_objects 3
>   group_variance 1
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 40
>   min_distance_group_placement 9
> }
> create_object STONE {
>   number_of_groups 2
>   number_of_objects 4
>   group_variance 1
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 40
>   min_distance_group_placement 9
> }
> create_object RELIC {
>   number_of_objects 1
>   number_of_groups 2
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 25
>   min_distance_group_placement 20
> }
> ```

**Vitruvius:** The line `land_id 1` inside `create_player_lands` is the cause. A land with an id no longer counts as the land of a player for `set_place_for_every_player`, and every object placed in that way is lost. Use `land_id` only in `create_land`.

Put this in its place:

```rms
create_player_lands {
  terrain_type DESERT
  land_percent 5
  base_size 15
  border_fuzziness 20
  clumping_factor 25
  other_zone_avoidance_distance 5
}
```

Fiat lux. Generate it and see.

---

### 257

> **They ask:** Write a short briefing for the players from this script.
>
> > *[Map of 4,013 characters, whole in the lesson itself.]*

**Vitruvius:** A short briefing, taken from the script alone.

- **Hills:** 14 hills of up to 7 steps on grass 3, more on larger maps
- **Woods:** jungle of 1 percent in 6 clumps on dirt, jungle of 12 percent in 15 clumps on grass 3
- **In the town:** one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 6 to 10 tiles from the town
- **Near home:** 6 berries for each player, 10 to 12 tiles from the town; 6 berries for each player, 8 to 10 tiles from the town; 5 gold for each player, 8 to 11 tiles from the town; 2 groups of 2 turkeys for each player, at least 35 tiles from the towns; 4 deer for each player, at least 19 tiles from the towns
- **Out in the field:** 5 relics, at least 25 tiles from the towns; 4 groups of 6 gold, at least 40 tiles from the towns; another 4 groups of 6 gold, at least 40 tiles from the towns; 4 stone in each of 4 groups, at least 40 tiles from the towns; 5 stone in each of 4 groups, at least 40 tiles from the towns
- **Beasts and the rest:** 1 shipwreck for each player on beach, 7 to 15 tiles from the town; 6 skeleton for each player on dirt, 6 to 16 tiles from the town; 10 flowers 2 on grass 3, more on larger maps, at least 8 tiles from the towns; 10 flowers 1 on grass 3, more on larger maps, at least 8 tiles from the towns; 3 hawks; 1 dorado, more on larger maps

There is gold beyond the home mines, so whoever holds the open ground may outlast the other. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 11 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

How it plays, I cannot read here. Generate it a few times and walk round it.

---

### 258

> **They ask:** Explain this script to me like I have never seen one.
>
> > *[Map of 4,418 characters, whole in the lesson itself.]*

**Vitruvius:** Here is what the script lays down.

- **The land:** dirt everywhere; one dirt land of 30 percent for each player; a water land of 10 percent; a palm desert land of 7 percent; another palm desert land of 7 percent
- **In the town:** one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
- **Near home:** 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
- **Out in the field:** 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
- **Beasts and the rest:** 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin, more on larger maps; 25 shore fish, more on larger maps; 4 dorado, more on larger maps

There is gold beyond the home mines, so whoever holds the open ground may outlast the other. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 18 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

How it plays, I cannot read here. Generate it a few times and walk round it.

---

### 259

> **They ask:** Is every line here in its right place?
>
> ```rms
> <CONNECTION_GENERATION>
> create_connect_all_lands {
>   replace_terrain WATER SHALLOW
>   replace_terrain MED_WATER SHALLOW
>   replace_terrain DEEP_WATER SHALLOW
>   replace_terrain BEACH SHALLOW
>   terrain_cost WATER 4
>   terrain_cost MED_WATER 7
>   terrain_cost DEEP_WATER 12
>   terrain_cost FOREST 7
>   terrain_cost PINE_FOREST 7
>   terrain_cost BEACH 4
>   terrain_size WATER 3 1
>   terrain_size MED_WATER 3 1
>   terrain_size DEEP_WATER 3 1
>   terrain_size BEACH 3 1
>   terrain_size GRASS 0 0
>   terrain_size FOREST 0 0
>   terrain_size PINE_FOREST 0 0
> }
>
> <OBJECTS_GENERATION>
> create_object RELIC {
>   land_percent 10
>   number_of_objects 1
>   number_of_groups 3
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 25
>   min_distance_group_placement 20
> }
> create_object GOLD {
>   number_of_objects 4
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 25
>   max_distance_to_players 35
>   min_distance_group_placement 7
>   max_distance_to_other_zones 7
> }
> create_object GOLD {
>   number_of_groups 3
>   number_of_objects 3
>   group_variance 1
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 40
>   min_distance_group_placement 9
> }
> create_object STONE {
>   number_of_groups 2
>   number_of_objects 4
>   group_variance 1
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 40
>   min_distance_group_placement 9
> }
> create_object HAWK {
>   number_of_objects 6
> }
> create_object WOLF {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_group_placement 12
>   min_distance_to_players 30
>   max_distance_to_players 40
> }
> create_object WOLF {
>   number_of_groups 2
>   set_loose_grouping
>   number_of_objects 1
>   set_scaling_to_map_size
>   set_gaia_object_only
>   min_distance_group_placement 12
>   min_distance_to_players 40
>   max_distance_to_players 120
> }
> create_object OAKTREE {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 4
>   max_distance_to_players 5
>   min_distance_group_placement 2
> }
> create_object OAKTREE {
>   number_of_objects 3
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 8
>   min_distance_group_placement 2
> }
> create_object SHORE_FISH {
>   number_of_objects 25
>   set_scaling_to_map_size
>   min_distance_group_placement 5
>   set_gaia_object_only
> }
> ```

**Vitruvius:** Line 24, `land_percent 10`, stands inside `create_object`, where it has no meaning. That word belongs inside `create_land`, `create_player_lands` or `create_terrain`. I took it out.

So it should stand:

```rms
create_object RELIC {
  number_of_objects 1
  number_of_groups 3
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 25
  min_distance_group_placement 20
}
```

Fiat lux. Generate it and see.

---

### 260

> **They ask:** My random number is not random.
>
> ```rms
> <LAND_GENERATION>
> base_terrain DIRT
> create_player_lands {
>   terrain_type DIRT
>   land_percent 25
>   base_size 9
>   border_fuzziness 15
> }
>
> <OBJECTS_GENERATION>
> create_object PALMTREE {
>   number_of_objects 30
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 8
> }
> create_object SHORE_FISH {
>   number_of_objects rnd(3, 6)
>   min_distance_group_placement 5
>   set_gaia_object_only
>   set_scaling_to_map_size
> }
> ```

**Vitruvius:** In `create_object SHORE_FISH` there is a space inside `rnd(3, 6)`. The game splits words at every space, so it must be written in one piece: `rnd(3,6)`.

This piece mended, and the rest can stay as it is:

```rms
create_object SHORE_FISH {
  number_of_objects rnd(3,6)
  min_distance_group_placement 5
  set_gaia_object_only
  set_scaling_to_map_size
}
```

Only the game can confirm it, so generate the map two or three times.

---

### 261

> **They ask:** Write a short briefing for the players from this script.
>
> > *[Map of 3,834 characters, whole in the lesson itself.]*

**Vitruvius:** So stands the land, as the script orders it.

- **The land:** dirt everywhere; one dirt land of 25 percent for each player
- **Hills:** 20 hills of up to 7 steps on dirt, more on larger maps
- **Woods:** palm desert of 12 percent in 10 clumps on dirt, forest of 1 percent in 3 clumps on dirt
- **Near home:** 6 berries for each player, 10 to 12 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 2 groups of 2 sheep for each player, 14 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town
- **Out in the field:** 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
- **Beasts and the rest:** 2 wolves for each player, 30 to 40 tiles from the town; 2 palm trees for each player, 4 to 5 tiles from the town; 3 palm trees for each player, 6 to 8 tiles from the town; 6 hawks, more on larger maps; 3 groups of 2 wolves, more on larger maps, 40 to 120 tiles from the town; 30 palm trees, more on larger maps, at least 8 tiles from the towns

There is gold beyond the home mines, so whoever holds the open ground may outlast the other. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 18 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

How it plays, I cannot read here. Generate it a few times and walk round it.

---

### 262

> **They ask:** The game gives no error, but something is not obeyed.
>
> > *[Map of 3,016 characters, whole in the lesson itself.]*

**Vitruvius:** On line 32 stands `set_place_for_eveery_player`, which is no command. The name is `set_place_for_every_player`. The game gives no warning: it passes over words that it does not know, and the setting is lost.

The mended piece:

```rms
create_object SHEEP {
  number_of_objects 2
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 30
}
```

Only the game can confirm it, so generate the map two or three times.

---

### 263

> **They ask:** My map is suddenly empty after one point.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object DORADO {
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>   min_distance_group_placement 4
> }
> create_object TUNA {
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 4
>   min_distance_group_placement 4
> }
> create_object SNAPPER {
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>   min_distance_group_placement 4
> }
> create_object MARLIN2 {
>   set_scaling_to_map_size
>   set_gaia_object_only
>   min_distance_group_placement 10
>   max_distance_to_other_zones 7
> }
> /* tournament version
> create_object SHORE_FISH {
>   number_of_objects 25
>   set_scaling_to_map_size
>   min_distance_group_placement 5
>   set_gaia_object_only
> }
> create_object DORADO {
>   number_of_objects 19
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>   min_distance_group_placement 4
> }
> ```

**Vitruvius:** The remark that begins on line 26 is never closed. Everything after `/*` is remark for the game until it meets `*/`, so the rest of your script is not read.

This piece mended, and the rest can stay as it is:

```rms
/* tournament version */
create_object SHORE_FISH {
  number_of_objects 25
  set_scaling_to_map_size
  min_distance_group_placement 5
  set_gaia_object_only
}
```

Try it in the game before you trust it; I can only read.

---

### 264

> **They ask:** The players get no deer near home. Why not?
>
> > *[Map of 3,678 characters, whole in the lesson itself.]*

**Vitruvius:** In `create_object DEER` the line `set_gaia_object_only` is missing. No player can own deer, so `set_place_for_every_player` alone is not enough: the two lines go together.

The mended piece:

```rms
create_object DEER {
  number_of_objects 4
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 30
}
```

The checker is content with it now. Let the game have the last word.

---

### 265

> **They ask:** I am casting a game on this map. Give me the facts.
>
> > *[Map of 4,037 characters, whole in the lesson itself.]*

**Vitruvius:** A short briefing, taken from the script alone.

- **The land:** water everywhere; one grass land of 35 percent for each player; a desert land of 12 percent as land 360
- **Woods:** pine forest of 5 percent in 6 clumps, palm desert of 1 percent in 2 clumps on desert
- **Ways between the lands:** a way that joins all lands; on it water becomes shallow, med water becomes shallow, deep water becomes shallow
- **In the town:** one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
- **Near home:** 6 berries for each player, 10 to 12 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; another 1 boar for each player, 16 to 22 tiles from the town; 4 stone for each player, 14 to 18 tiles from the town; 4 gold for each player, 12 to 16 tiles from the town; 2 groups of 2 sheep for each player, 14 to 24 tiles from the town
- **Out in the field:** 5 relics, at least 25 tiles from the towns
- **Beasts and the rest:** 3 hawks; 3 macaw; 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin, more on larger maps

This script lays no second gold in the field, so guard the home mine well. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 18 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

The shapes of woods and lands are left to chance, so for chokepoints and walls you must look at the map itself.

---

### 266

> **They ask:** Count the berry bushes for me, we are 2.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object BOAR {
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 22
> }
> create_object FORAGE {
>   number_of_objects 8
>   number_of_groups 1
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 8
>   max_distance_to_players 18
>   min_distance_group_placement 6
>   max_distance_to_other_zones 7
> }
> create_object GOLD {
>   number_of_objects 3
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 16
>   min_distance_group_placement 7
>   max_distance_to_other_zones 7
> }
> create_object STONE {
>   number_of_objects 6
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 18
>   min_distance_group_placement 7
>   max_distance_to_other_zones 7
> }
> create_object FORAGE {
>   number_of_objects 6
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 12
>   min_distance_group_placement 6
>   max_distance_to_other_zones 10
> }
> create_object BOAR {
>   number_of_objects 1
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 16
>   max_distance_to_players 22
> }
> ```

**Vitruvius:** **28 berry bushes** with 2 players, if the game finds room for all of them.

- 8, for each of 2 players: 8 × 2 = 16
- 6, for each of 2 players: 6 × 2 = 12

Together: 28.

---

### 267

> **They ask:** Give this an autumn look, please.
>
> ```rms
> <LAND_GENERATION>
> base_terrain GRASS
> create_player_lands {
>   terrain_type GRASS
>   left_border 4
>   right_border 4
>   top_border 4
>   bottom_border 4
>   land_percent 30
>   base_size 15
>   border_fuzziness 15
>   clumping_factor 15
> }
>
> create_land {
>   terrain_type WATER
>   land_percent 2
>   left_border 70
>   right_border 0
>   top_border 35
>   bottom_border 35
>   base_size 1
>   border_fuzziness 15
>   clumping_factor 15
> }
>
> create_land {
>   terrain_type WATER
>   land_percent 2
>   left_border 0
>   right_border 70
>   top_border 35
>   bottom_border 35
>   base_size 1
>   border_fuzziness 15
>   clumping_factor 15
> }
>
> create_land {
>   terrain_type WATER
>   land_percent 2
>   left_border 35
>   right_border 35
>   top_border 70
>   bottom_border 0
>   base_size 1
>   border_fuzziness 15
>   clumping_factor 15
> }
>
> <TERRAIN_GENERATION>
> create_terrain FOREST {
>   land_percent 9
>   number_of_clumps 9
>   clumping_factor 25
>   spacing_to_other_terrain_types 5
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> <OBJECTS_GENERATION>
> create_object RELIC {
>   number_of_objects 5
>   min_distance_to_players 25
>   temp_min_distance_group_placement 20
> }
> create_object GOLD {
>   number_of_objects 4
>   number_of_groups 1
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 25
>   max_distance_to_players 35
>   min_distance_group_placement 7
>   max_distance_to_other_zones 7
> }
> create_object GOLD {
>   number_of_groups 3
>   number_of_objects 3
>   group_variance 1
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 40
>   min_distance_group_placement 9
> }
> create_object STONE {
>   number_of_groups 2
>   number_of_objects 4
>   group_variance 1
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 40
>   min_distance_group_placement 9
> }
> ```

**Vitruvius:** The leaves have turned. Only names have changed; every number stands as it stood.

```rms
<LAND_GENERATION>
base_terrain LEAVES
create_player_lands {
  terrain_type LEAVES
  left_border 4
  right_border 4
  top_border 4
  bottom_border 4
  land_percent 30
  base_size 15
  border_fuzziness 15
  clumping_factor 15
}

create_land {
  terrain_type WATER
  land_percent 2
  left_border 70
  right_border 0
  top_border 35
  bottom_border 35
  base_size 1
  border_fuzziness 15
  clumping_factor 15
}

create_land {
  terrain_type WATER
  land_percent 2
  left_border 0
  right_border 70
  top_border 35
  bottom_border 35
  base_size 1
  border_fuzziness 15
  clumping_factor 15
}

create_land {
  terrain_type WATER
  land_percent 2
  left_border 35
  right_border 35
  top_border 70
  bottom_border 0
  base_size 1
  border_fuzziness 15
  clumping_factor 15
}

<TERRAIN_GENERATION>
color_correction CC_AUTUMN
create_terrain DLC_FORESTAUTUMN {
  land_percent 9
  number_of_clumps 9
  clumping_factor 25
  spacing_to_other_terrain_types 5
  set_avoid_player_start_areas
  set_scale_by_groups
}

<OBJECTS_GENERATION>
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 25
  temp_min_distance_group_placement 20
}
create_object GOLD {
  number_of_objects 4
  number_of_groups 1
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 25
  max_distance_to_players 35
  min_distance_group_placement 7
  max_distance_to_other_zones 7
}
create_object GOLD {
  number_of_groups 3
  number_of_objects 3
  group_variance 1
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 40
  min_distance_group_placement 9
}
create_object STONE {
  number_of_groups 2
  number_of_objects 4
  group_variance 1
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 40
  min_distance_group_placement 9
}
```

What I changed:
- `GRASS` to `LEAVES`
- `FOREST` to `DLC_FORESTAUTUMN`
- the light, with `color_correction CC_AUTUMN` (Definitive Edition only)

I left `WATER` alone. I also left the animals, for another beast may carry another amount of food. Generate it once and see whether the new colours please you.

---

### 268

> **They ask:** It works on one map size and is broken on the others.
>
> ```rms
> <LAND_GENERATION>
> base_terrain GRASS3
> if GIGANTIC_MAP
> create_land {
>   terrain_type DESERT
>   land_percent 2
>   left_border 41
>   right_border 41
>   top_border 41
>   bottom_border 41
>   clumping_factor 10
>   border_fuzziness 10
> }
>
> create_land {
>   terrain_type DIRT
>   land_percent 97
>   left_border 5
>   right_border 5
>   top_border 5
>   bottom_border 5
>   border_fuzziness 100
>   clumping_factor 15
>   other_zone_avoidance_distance 0
> }
>
> create_player_lands {
>   terrain_type BEACH
>   land_percent 1
>   base_size 6
>   left_border 7
>   right_border 7
>   top_border 7
>   bottom_border 7
>   border_fuzziness 100
>   clumping_factor 15
>   set_zone_by_team
> }
>
> <TERRAIN_GENERATION>
> create_terrain DIRT2 {
>   base_terrain DIRT3
>   land_percent 10
>   number_of_clumps 20
>   clumping_factor 25
>   spacing_to_other_terrain_types 2
>   set_avoid_player_start_areas
>   set_scale_by_groups
>   set_scale_by_size
> }
> ```

**Vitruvius:** Line 3 opens `if GIGANTIC_MAP`, and no `endif` closes it. On every other size the game skips all that follows.

So it should stand:

```rms
if GIGANTIC_MAP
create_land {
  terrain_type DESERT
  land_percent 2
  left_border 41
  right_border 41
  top_border 41
  bottom_border 41
  clumping_factor 10
  border_fuzziness 10
}
endif
```

Only the game can confirm it, so generate the map two or three times.

---

### 269

> **They ask:** I think I mixed something up when I copied pieces together.
>
> ```rms
> <ELEVATION_GENERATION>
> create_elevation 7 {
>   number_of_groups 4
>   base_terrain DIRT
>   number_of_clumps 14
>   number_of_tiles 1200
>   set_scale_by_groups
>   set_scale_by_size
> }
>
> <TERRAIN_GENERATION>
> create_terrain MED_WATER {
>   base_terrain WATER
>   number_of_clumps 10
>   spacing_to_other_terrain_types 2
>   land_percent 40
> }
> create_terrain MED_WATER {
>   base_terrain WATER
>   number_of_clumps 30
>   spacing_to_other_terrain_types 1
>   land_percent 1
> }
> create_terrain DEEP_WATER {
>   base_terrain MED_WATER
>   number_of_clumps 8
>   spacing_to_other_terrain_types 3
>   land_percent 20
> }
> create_terrain DEEP_WATER {
>   base_terrain MED_WATER
>   number_of_clumps 30
>   spacing_to_other_terrain_types 1
>   land_percent 1
> }
> create_terrain MED_WATER {
>   base_terrain DEEP_WATER
>   number_of_clumps 30
>   spacing_to_other_terrain_types 1
>   land_percent 1
> }
>
> <OBJECTS_GENERATION>
> create_object DORADO {
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>   min_distance_group_placement 4
> }
> create_object TUNA {
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 4
>   min_distance_group_placement 4
> }
> create_object SNAPPER {
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>   min_distance_group_placement 4
> }
> create_object MARLIN1 {
>   set_scaling_to_map_size
>   set_gaia_object_only
>   min_distance_group_placement 10
>   max_distance_to_other_zones 7
> }
> create_object SHORE_FISH {
>   number_of_objects 25
>   set_scaling_to_map_size
>   min_distance_group_placement 5
>   set_gaia_object_only
> }
> ```

**Vitruvius:** Line 3, `number_of_groups 4`, stands inside `create_elevation`, where it has no meaning. That word belongs inside `create_object`. I took it out.

So it should stand:

```rms
create_elevation 7 {
  base_terrain DIRT
  number_of_clumps 14
  number_of_tiles 1200
  set_scale_by_groups
  set_scale_by_size
}
```

I have read it, not played it: generate it once and look.

---

### 270

> **They ask:** I see no sheep on my map, and nobody tells me why.
>
> > *[Map of 3,109 characters, whole in the lesson itself.]*

**Vitruvius:** Look at `create_object SHEEP`: `min_distance_to_players 30` is larger than `max_distance_to_players 12`. No tile lies both beyond 30 and within 12, so nothing is placed. The two numbers have changed places.

The mended piece:

```rms
create_object SHEEP {
  number_of_objects 2
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 30
}
```

I have read it, not played it: generate it once and look.

---

### 271

> **They ask:** I am casting a game on this map. Give me the facts.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain PINE_FOREST {
>   base_terrain DIRT2
>   land_percent 5
>   number_of_clumps 12
>   set_scale_by_groups
>   set_avoid_player_start_areas
> }
> create_terrain FOREST {
>   base_terrain GRASS
>   land_percent 10
>   number_of_clumps 32
>   set_scale_by_groups
> }
>
> <OBJECTS_GENERATION>
> create_object TOWN_CENTER {
>   set_place_for_every_player
>   group_placement_radius 18
>   min_distance_to_players 0
>   max_distance_to_players 0
> }
> create_object VILLAGER {
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 6
> }
> create_object SCOUT {
>   set_place_for_every_player
>   min_distance_to_players 7
>   max_distance_to_players 9
> }
> create_object SHEEP {
>   number_of_objects 4
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 9
>   max_distance_to_players 11
> }
> create_object SHEEP {
>   number_of_objects 2
>   number_of_groups 2
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 30
> }
> create_object FORAGE {
>   number_of_objects 6
>   set_tight_grouping
>   group_placement_radius 4
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 12
> }
> create_object BOAR {
>   number_of_objects 2
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 16
>   max_distance_to_players 22
> }
> create_object DEER {
>   number_of_objects 4
>   set_place_for_every_player
>   set_gaia_object_only
>   set_loose_grouping
>   min_distance_to_players 18
>   max_distance_to_players 24
> }
> create_object GOLD {
>   number_of_objects 7
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 16
>   min_distance_group_placement 7
>   max_distance_to_other_zones 7
> }
> create_object STONE {
>   number_of_objects 5
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 18
>   min_distance_group_placement 7
>   max_distance_to_other_zones 7
> }
> create_object RELIC {
>   number_of_objects 5
>   min_distance_to_players 25
>   temp_min_distance_group_placement 20
> }
> create_object TRANSPORT_SHIP {
>   set_place_for_every_player
>   min_distance_group_placement 2
> }
> create_object HAWK {
>   number_of_objects 3
> }
> create_object MACAW {
>   number_of_objects 3
> }
> create_object DORADO {
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>   min_distance_group_placement 4
> }
> create_object TUNA {
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 4
>   min_distance_group_placement 4
> }
> create_object SNAPPER {
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>   min_distance_group_placement 4
> }
> ```

**Vitruvius:** Here is what the script lays down.

- **Woods:** pine forest of 5 percent in 12 clumps on dirt 2, forest of 10 percent in 32 clumps on grass
- **In the town:** one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
- **Near home:** 2 groups of 2 sheep for each player, 14 to 30 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 2 boars for each player, 16 to 22 tiles from the town; 4 deer for each player, 18 to 24 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town
- **Out in the field:** 5 relics, at least 25 tiles from the towns
- **Beasts and the rest:** 1 transport ship for each player; 3 hawks; 3 macaw; 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps

This script lays no second gold in the field, so guard the home mine well. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 18 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

What the script cannot tell: whether you can wall easily, or how far the first trees really stand. The game grows those anew each time.

---

### 272

> **They ask:** The ground is not what I asked for.
>
> ```rms
> <CONNECTION_GENERATION>
> create_connect_all_players_land {
>   replace_terrain WATER GRAS2
>   replace_terrain BEACH GRASS2
>   terrain_cost WATER 40
>   terrain_cost FOREST 1
>   terrain_cost PINE_FOREST 1
>   terrain_cost SHALLOW 1
>   terrain_cost GRASS 3
>   terrain_cost GRASS2 1
>   terrain_cost GRASS3 3
>   terrain_cost BEACH 40
>   terrain_size WATER 15 0
>   terrain_size BEACH 7 0
>   terrain_size GRASS 0 0
>   terrain_size GRASS2 0 0
>   terrain_size GRASS3 0 0
>   terrain_size FOREST 0 0
>   terrain_size PINE_FOREST 0 0
> }
>
> <OBJECTS_GENERATION>
> create_object GOLD {
>   number_of_objects 4
>   number_of_groups 1
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 25
>   max_distance_to_players 35
>   min_distance_group_placement 7
>   max_distance_to_other_zones 7
> }
> create_object GOLD {
>   number_of_groups 3
>   number_of_objects 3
>   group_variance 1
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 40
>   min_distance_group_placement 9
> }
> create_object STONE {
>   number_of_groups 2
>   number_of_objects 4
>   group_variance 1
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 40
>   min_distance_group_placement 9
> }
> create_object RELIC {
>   number_of_objects 5
>   min_distance_to_players 25
>   temp_min_distance_group_placement 20
> }
> create_object DORADO {
>   number_of_objects 13
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>   min_distance_group_placement 4
> }
> create_object TUNA {
>   number_of_objects 13
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 4
>   min_distance_group_placement 4
> }
> create_object SNAPPER {
>   number_of_objects 13
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>   min_distance_group_placement 4
> }
> create_object MARLIN2 {
>   number_of_objects 5
>   set_scaling_to_map_size
>   set_gaia_object_only
>   min_distance_group_placement 10
>   max_distance_to_other_zones 7
> }
> create_object SHORE_FISH {
>   number_of_objects 25
>   set_scaling_to_map_size
>   min_distance_group_placement 5
>   set_gaia_object_only
> }
> create_object PINETREE {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 4
>   max_distance_to_players 5
>   min_distance_group_placement 2
> }
> ```

**Vitruvius:** On line 3 the ground is called `GRAS2`. There is no such terrain; the name is `GRASS2`. The game does not complain about a name it does not know. It passes over it, or uses the last name that it did know, so the map looks wrong without an error.

Put this in its place:

```rms
create_connect_all_players_land {
  replace_terrain WATER GRASS2
  replace_terrain BEACH GRASS2
  terrain_cost WATER 40
  terrain_cost FOREST 1
  terrain_cost PINE_FOREST 1
  terrain_cost SHALLOW 1
  terrain_cost GRASS 3
  terrain_cost GRASS2 1
  terrain_cost GRASS3 3
  terrain_cost BEACH 40
  terrain_size WATER 15 0
  terrain_size BEACH 7 0
  terrain_size GRASS 0 0
  terrain_size GRASS2 0 0
  terrain_size GRASS3 0 0
  terrain_size FOREST 0 0
  terrain_size PINE_FOREST 0 0
}
```

I have read it, not played it: generate it once and look.

---

### 273

> **They ask:** Turn this into a winter map, but do not touch the resources.
>
> ```rms
> <LAND_GENERATION>
> base_terrain WATER
> create_land {
>   terrain_type GRASS2
>   land_percent 60
>   base_size 10
>   left_border 18
>   right_border 18
>   top_border 18
>   bottom_border 18
>   zone 1
> }
>
> create_player_lands {
>   terrain_type GRASS
>   land_percent 20
>   base_size 12
>   left_border 5
>   right_border 5
>   top_border 5
>   bottom_border 5
>   border_fuzziness 1
>   other_zone_avoidance_distance 30
> }
>
> <TERRAIN_GENERATION>
> create_terrain PINE_FOREST {
>   base_terrain GRASS2
>   spacing_to_other_terrain_types 5
>   land_percent 1
>   number_of_clumps 3
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> <OBJECTS_GENERATION>
> create_object RELIC {
>   number_of_objects 5
>   min_distance_to_players 25
>   temp_min_distance_group_placement 20
> }
> create_object GOLD {
>   number_of_objects 4
>   number_of_groups 1
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 25
>   max_distance_to_players 35
>   min_distance_group_placement 7
>   max_distance_to_other_zones 7
> }
> create_object GOLD {
>   number_of_groups 3
>   number_of_objects 3
>   group_variance 1
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 40
>   min_distance_group_placement 9
> }
> create_object STONE {
>   number_of_groups 2
>   number_of_objects 4
>   group_variance 1
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 40
>   min_distance_group_placement 9
> }
> ```

**Vitruvius:** Hiems venit: winter has come. Only names have changed; every number stands as it stood.

```rms
<LAND_GENERATION>
base_terrain WATER
create_land {
  terrain_type SNOW
  land_percent 60
  base_size 10
  left_border 18
  right_border 18
  top_border 18
  bottom_border 18
  zone 1
}

create_player_lands {
  terrain_type GRASS_SNOW
  land_percent 20
  base_size 12
  left_border 5
  right_border 5
  top_border 5
  bottom_border 5
  border_fuzziness 1
  other_zone_avoidance_distance 30
}

<TERRAIN_GENERATION>
color_correction CC_WINTER
create_terrain SNOW_FOREST {
  base_terrain SNOW
  spacing_to_other_terrain_types 5
  land_percent 1
  number_of_clumps 3
  set_avoid_player_start_areas
  set_scale_by_groups
}

<OBJECTS_GENERATION>
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 25
  temp_min_distance_group_placement 20
}
create_object GOLD {
  number_of_objects 4
  number_of_groups 1
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 25
  max_distance_to_players 35
  min_distance_group_placement 7
  max_distance_to_other_zones 7
}
create_object GOLD {
  number_of_groups 3
  number_of_objects 3
  group_variance 1
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 40
  min_distance_group_placement 9
}
create_object STONE {
  number_of_groups 2
  number_of_objects 4
  group_variance 1
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 40
  min_distance_group_placement 9
}
```

What I changed:
- `GRASS2` to `SNOW`
- `GRASS` to `GRASS_SNOW`
- `PINE_FOREST` to `SNOW_FOREST`
- the light, with `color_correction CC_WINTER` (Definitive Edition only)

I left `WATER` alone. Generate it once and see whether the new colours please you.

---

### 274

> **They ask:** Write a short briefing for the players from this script.
>
> ```rms
> <LAND_GENERATION>
> base_terrain DESERT
> create_player_lands {
>   terrain_type GRASS
>   land_percent 8
>   base_size 8
>   border_fuzziness 4
>   set_zone_by_team
>   other_zone_avoidance_distance 14
>   bottom_border 3
>   top_border 3
>   left_border 3
>   right_border 3
> }
>
> create_land {
>   terrain_type DIRT3
>   land_percent 70
>   base_size 8
>   border_fuzziness 4
>   base_elevation 3
>   other_zone_avoidance_distance 14
>   bottom_border 10
>   top_border 10
>   left_border 10
>   right_border 10
> }
>
> <ELEVATION_GENERATION>
> create_elevation 5 {
>   base_terrain DIRT3
>   number_of_clumps 20
>   number_of_tiles 8000
>   set_scale_by_groups
>   set_scale_by_size
> }
> create_elevation 7 {
>   base_terrain DIRT3
>   number_of_clumps 6
>   number_of_tiles 3000
>   set_scale_by_groups
>   set_scale_by_size
> }
>
> <TERRAIN_GENERATION>
> create_terrain FOREST {
>   base_terrain DIRT3
>   land_percent 12
>   number_of_clumps 20
>   clumping_factor 25
>   spacing_to_other_terrain_types 4
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain PINE_FOREST {
>   base_terrain GRASS
>   land_percent 1
>   number_of_clumps 10
>   clumping_factor 20
>   spacing_to_other_terrain_types 2
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> <OBJECTS_GENERATION>
> create_object SHEEP {
>   number_of_objects 2
>   number_of_groups 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 30
> }
> create_object DEER {
>   number_of_objects 3
>   number_of_groups 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 16
> }
> create_object BOAR {
>   number_of_objects 2
>   number_of_groups 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 9
>   max_distance_to_players 16
> }
> create_object RELIC {
>   number_of_objects 5
>   min_distance_to_players 25
>   temp_min_distance_group_placement 20
> }
> create_object HAWK {
>   number_of_objects 6
> }
> create_object PINETREE {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 4
>   max_distance_to_players 5
>   min_distance_group_placement 2
> }
> create_object PINETREE {
>   number_of_objects 3
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 8
>   min_distance_group_placement 2
> }
> create_object DORADO {
>   number_of_objects 16
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>   min_distance_group_placement 4
> }
> create_object TUNA {
>   number_of_objects 16
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 4
>   min_distance_group_placement 4
> }
> create_object SNAPPER {
>   number_of_objects 16
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>   min_distance_group_placement 4
> }
> ```

**Vitruvius:** I have read it from top to bottom. This is what your players will meet.

- **The land:** desert everywhere; one grass land of 8 percent for each player; a dirt 3 land of 70 percent, 3 steps high
- **Hills:** 20 hills of up to 5 steps on dirt 3, more on larger maps; 6 hills of up to 7 steps on dirt 3, more on larger maps
- **Woods:** forest of 12 percent in 20 clumps on dirt 3, pine forest of 1 percent in 10 clumps on grass
- **Near home:** 2 sheep for each player, 12 to 30 tiles from the town; 3 deer for each player, 12 to 16 tiles from the town; 2 boars for each player, 9 to 16 tiles from the town
- **Out in the field:** 5 relics, at least 25 tiles from the towns
- **Beasts and the rest:** 6 hawks; 2 pine trees for each player, 4 to 5 tiles from the town; 3 pine trees for each player, 6 to 8 tiles from the town; 16 dorado, more on larger maps; 16 tuna, more on larger maps; 16 snapper, more on larger maps

The relics lie outside the towns: a monastery in good time may pay.

The shapes of woods and lands are left to chance, so for chokepoints and walls you must look at the map itself.

---

### 275

> **They ask:** what is on this map??
>
> > *[Map of 3,284 characters, whole in the lesson itself.]*

**Vitruvius:** So stands the land, as the script orders it.

- **Woods:** jungle of 20 percent in 35 clumps on dirt
- **In the town:** one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
- **Near home:** 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
- **Out in the field:** 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town
- **Beasts and the rest:** 3 macaw; 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin, more on larger maps; 25 shore fish, more on larger maps

There is gold beyond the home mines, so whoever holds the open ground may outlast the other. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 18 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

How it plays, I cannot read here. Generate it a few times and walk round it.

---

### 276

> **They ask:** Count the stone mines for me, we are 4.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object DEER {
>   number_of_objects 4
>   set_place_for_every_player
>   min_distance_to_players 8
>   max_distance_to_players 12
>   set_gaia_object_only
>   group_placement_radius 2
>   set_loose_grouping
> }
> create_object GOLD {
>   number_of_objects 3
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   max_distance_to_players 10
>   min_distance_group_placement 3
>   max_distance_to_other_zones 3
> }
> create_object STONE {
>   number_of_objects 2
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   max_distance_to_players 10
>   min_distance_group_placement 3
>   max_distance_to_other_zones 3
> }
> ```

**Vitruvius:** **8 stone mines** with 4 players, if the game finds room for all of them.

- 2, for each of 4 players: 2 × 4 = 8

---

### 277

> **They ask:** An African savannah look for this one, with the same numbers.
>
> ```rms
> <LAND_GENERATION>
> base_terrain GRASS
> create_player_lands {
>   terrain_type GRASS
>   land_percent 22
>   base_size 12
>   border_fuzziness 12
> }
>
> <ELEVATION_GENERATION>
> create_elevation 5 {
>   base_terrain GRASS
>   number_of_clumps 15
>   number_of_tiles 3500
>   set_scale_by_groups
>   set_scale_by_size
> }
>
> <TERRAIN_GENERATION>
> create_terrain SNOW_FOREST {
>   base_terrain GRASS_SNOW
>   spacing_to_other_terrain_types 4
>   land_percent 5
>   number_of_clumps 5
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain PINE_FOREST {
>   base_terrain GRASS
>   spacing_to_other_terrain_types 4
>   land_percent 7
>   number_of_clumps 7
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain GRASS_SNOW {
>   base_terrain GRASS
>   number_of_clumps 10
>   land_percent 46
>   set_scale_by_groups
>   spacing_to_other_terrain_types 2
> }
>
> <OBJECTS_GENERATION>
> create_object RELIC {
>   number_of_objects 5
>   min_distance_to_players 25
>   temp_min_distance_group_placement 20
> }
> create_object GOLD {
>   number_of_objects 4
>   number_of_groups 1
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 25
>   max_distance_to_players 35
>   min_distance_group_placement 7
>   max_distance_to_other_zones 7
> }
> create_object GOLD {
>   number_of_groups 3
>   number_of_objects 3
>   group_variance 1
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 40
>   min_distance_group_placement 9
> }
> create_object STONE {
>   number_of_groups 2
>   number_of_objects 4
>   group_variance 1
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 40
>   min_distance_group_placement 9
> }
> ```

**Vitruvius:** Dry grass and acacias, and the same bones. Only names have changed; every number stands as it stood.

```rms
<LAND_GENERATION>
base_terrain DLC_SAVANNAH
create_player_lands {
  terrain_type DLC_SAVANNAH
  land_percent 22
  base_size 12
  border_fuzziness 12
}

<ELEVATION_GENERATION>
create_elevation 5 {
  base_terrain DLC_SAVANNAH
  number_of_clumps 15
  number_of_tiles 3500
  set_scale_by_groups
  set_scale_by_size
}

<TERRAIN_GENERATION>
color_correction CC_SAVANNAH
create_terrain DLC_ACACIAFOREST {
  base_terrain DLC_DRYGRASS
  spacing_to_other_terrain_types 4
  land_percent 5
  number_of_clumps 5
  set_avoid_player_start_areas
  set_scale_by_groups
}
create_terrain DLC_ACACIAFOREST {
  base_terrain DLC_SAVANNAH
  spacing_to_other_terrain_types 4
  land_percent 7
  number_of_clumps 7
  set_avoid_player_start_areas
  set_scale_by_groups
}
create_terrain DLC_DRYGRASS {
  base_terrain DLC_SAVANNAH
  number_of_clumps 10
  land_percent 46
  set_scale_by_groups
  spacing_to_other_terrain_types 2
}

<OBJECTS_GENERATION>
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 25
  temp_min_distance_group_placement 20
}
create_object GOLD {
  number_of_objects 4
  number_of_groups 1
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 25
  max_distance_to_players 35
  min_distance_group_placement 7
  max_distance_to_other_zones 7
}
create_object GOLD {
  number_of_groups 3
  number_of_objects 3
  group_variance 1
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 40
  min_distance_group_placement 9
}
create_object STONE {
  number_of_groups 2
  number_of_objects 4
  group_variance 1
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 40
  min_distance_group_placement 9
}
```

What I changed:
- `GRASS` to `DLC_SAVANNAH`
- `GRASS_SNOW` to `DLC_DRYGRASS`
- `SNOW_FOREST` to `DLC_ACACIAFOREST`
- `PINE_FOREST` to `DLC_ACACIAFOREST`
- the light, with `color_correction CC_SAVANNAH` (Definitive Edition only)

Generate it once and see whether the new colours please you.

---

### 278

> **They ask:** Red leaves and brown ground, but play it exactly as before.
>
> ```rms
> <LAND_GENERATION>
> base_terrain DESERT
> create_player_lands {
>   terrain_type DESERT
>   land_percent 50
>   base_size 20
>   border_fuzziness 20
>   clumping_factor 20
>   left_border 5
>   right_border 5
>   top_border 5
>   bottom_border 5
>   other_zone_avoidance_distance 0
> }
>
> create_land {
>   terrain_type GRASS2
>   land_percent 25
>   border_fuzziness 10
>   clumping_factor 15
>   land_id 3
>   left_border 26
>   right_border 26
>   top_border 26
>   bottom_border 26
> }
>
> <TERRAIN_GENERATION>
> create_terrain PALM_DESERT {
>   base_terrain DESERT
>   spacing_to_other_terrain_types 5
>   land_percent 5
>   number_of_clumps 100
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain JUNGLE {
>   base_terrain GRASS2
>   spacing_to_other_terrain_types 0
>   land_percent 3
>   number_of_clumps 20
> }
>
> <OBJECTS_GENERATION>
> create_object RELIC {
>   number_of_objects 1
>   number_of_groups 2
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 25
>   min_distance_group_placement 20
> }
> create_object GOLD {
>   number_of_objects 4
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 25
>   max_distance_to_players 35
>   min_distance_group_placement 7
>   max_distance_to_other_zones 7
> }
> create_object GOLD {
>   number_of_groups 3
>   number_of_objects 3
>   group_variance 1
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 40
>   min_distance_group_placement 9
> }
> create_object STONE {
>   number_of_groups 2
>   number_of_objects 4
>   group_variance 1
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 40
>   min_distance_group_placement 9
> }
> ```

**Vitruvius:** The leaves have turned. Only names have changed; every number stands as it stood.

```rms
<LAND_GENERATION>
base_terrain LEAVES
create_player_lands {
  terrain_type LEAVES
  land_percent 50
  base_size 20
  border_fuzziness 20
  clumping_factor 20
  left_border 5
  right_border 5
  top_border 5
  bottom_border 5
  other_zone_avoidance_distance 0
}

create_land {
  terrain_type GRASS3
  land_percent 25
  border_fuzziness 10
  clumping_factor 15
  land_id 3
  left_border 26
  right_border 26
  top_border 26
  bottom_border 26
}

<TERRAIN_GENERATION>
color_correction CC_AUTUMN
create_terrain DLC_FORESTAUTUMN {
  base_terrain LEAVES
  spacing_to_other_terrain_types 5
  land_percent 5
  number_of_clumps 100
  set_avoid_player_start_areas
  set_scale_by_groups
}
create_terrain DLC_FORESTAUTUMN {
  base_terrain GRASS3
  spacing_to_other_terrain_types 0
  land_percent 3
  number_of_clumps 20
}

<OBJECTS_GENERATION>
create_object RELIC {
  number_of_objects 1
  number_of_groups 2
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 25
  min_distance_group_placement 20
}
create_object GOLD {
  number_of_objects 4
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 25
  max_distance_to_players 35
  min_distance_group_placement 7
  max_distance_to_other_zones 7
}
create_object GOLD {
  number_of_groups 3
  number_of_objects 3
  group_variance 1
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 40
  min_distance_group_placement 9
}
create_object STONE {
  number_of_groups 2
  number_of_objects 4
  group_variance 1
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 40
  min_distance_group_placement 9
}
```

What I changed:
- `DESERT` to `LEAVES`
- `GRASS2` to `GRASS3`
- `PALM_DESERT` to `DLC_FORESTAUTUMN`
- `JUNGLE` to `DLC_FORESTAUTUMN`
- the light, with `color_correction CC_AUTUMN` (Definitive Edition only)

I also left the animals, for another beast may carry another amount of food. Generate it once and see whether the new colours please you.

---

### 279

> **They ask:** Nobody has a Town Center any more! I only gave the lands a number.
>
> ```rms
> <LAND_GENERATION>
> base_terrain BEACH
> create_player_lands {
>   terrain_type DIRT
>   land_percent 15
>   top_border 5
>   bottom_border 5
>   right_border 5
>   left_border 5
>   base_size 9
>   other_zone_avoidance_distance 15
>   land_id 1
> }
>
> <TERRAIN_GENERATION>
> create_terrain MED_WATER {
>   base_terrain DIRT
>   land_percent 1
>   number_of_clumps 8
>   set_scale_by_groups
>   set_avoid_player_start_areas
> }
> create_terrain BEACH {
>   base_terrain DESERT
>   land_percent 15
>   number_of_clumps 32
>   set_scale_by_groups
> }
>
> <OBJECTS_GENERATION>
> create_object TOWN_CENTER {
>   set_place_for_every_player
>   group_placement_radius 18
>   min_distance_to_players 0
>   max_distance_to_players 0
> }
> create_object VILLAGER {
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 6
> }
> create_object SCOUT {
>   set_place_for_every_player
>   min_distance_to_players 7
>   max_distance_to_players 9
> }
> create_object SHEEP {
>   number_of_objects 4
>   number_of_groups 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 9
>   max_distance_to_players 11
> }
> create_object RELIC {
>   number_of_objects 5
>   min_distance_to_players 25
>   temp_min_distance_group_placement 20
> }
> create_object MACAW {
>   number_of_objects 3
> }
> create_object DORADO {
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>   min_distance_group_placement 4
> }
> create_object TUNA {
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 4
>   min_distance_group_placement 4
> }
> create_object SNAPPER {
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>   min_distance_group_placement 4
> }
> create_object MARLIN2 {
>   set_scaling_to_map_size
>   set_gaia_object_only
>   min_distance_group_placement 10
>   max_distance_to_other_zones 7
> }
> create_object SHORE_FISH {
>   number_of_objects 25
>   set_scaling_to_map_size
>   min_distance_group_placement 5
>   set_gaia_object_only
> }
> ```

**Vitruvius:** The line `land_id 1` inside `create_player_lands` is the cause. A land with an id no longer counts as the land of a player for `set_place_for_every_player`, and every object placed in that way is lost. Use `land_id` only in `create_land`.

The mended piece:

```rms
create_player_lands {
  terrain_type DIRT
  land_percent 15
  top_border 5
  bottom_border 5
  right_border 5
  left_border 5
  base_size 9
  other_zone_avoidance_distance 15
}
```

The checker is content with it now. Let the game have the last word.

---

### 280

> **They ask:** One line here does nothing at all. Which?
>
> > *[Map of 3,136 characters, whole in the lesson itself.]*

**Vitruvius:** On line 47 stands `number_oof_objects`, which is no command. The name is `number_of_objects`. The game gives no warning: it passes over words that it does not know, and the setting is lost.

This piece mended, and the rest can stay as it is:

```rms
create_object SHEEP {
  number_of_objects 2
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 30
}
```

Only the game can confirm it, so generate the map two or three times.

---

### 281

> **They ask:** Count the sheep for me, we are 4.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object SHEEP {
>   number_of_objects 2
>   number_of_groups 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 24
> }
> create_object SHEEP {
>   number_of_objects 2
>   number_of_groups 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 30
> }
> create_object DEER {
>   number_of_objects 4
>   number_of_groups 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 26
> }
> create_object BOAR {
>   number_of_objects 1
>   number_of_groups 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 16
>   max_distance_to_players 22
> }
> create_object GOLD {
>   number_of_objects 7
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 16
>   min_distance_group_placement 7
>   max_distance_to_other_zones 7
> }
> create_object STONE {
>   number_of_objects 5
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 18
>   min_distance_group_placement 7
>   max_distance_to_other_zones 7
> }
> ```

**Vitruvius:** **16 sheep** with 4 players, if the game finds room for all of them.

- 2, for each of 4 players: 2 × 4 = 8
- 2, for each of 4 players: 2 × 4 = 8

Together: 16.

---

[Next page](doctor_v1_13.md)
