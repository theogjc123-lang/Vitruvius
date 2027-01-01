# Map pieces, and how to fit them into a map, page 2 of 3

### 74

> **They ask:** Put one central land on the map, at the same distance from all. Another version than the usual one.

**Vitruvius:** Under `<LAND_GENERATION>`:

```rms
create_land {
  terrain_type SHALLOWS
  number_of_tiles 0
  base_size 0
  land_position 50 50
  land_id 420
}
```

The land begins on the exact middle, `land_position 50 50`, and is made of `SHALLOWS`.

The land of the players must leave room for it in the middle. This piece comes from the real map Loch Ness.

---

### 75

> **They ask:** Which block gives every player some hunt? Something from a real map, please.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object DEER {
  number_of_objects 4
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 30
  terrain_to_place_on DIRT
}

create_object BOAR {
  number_of_objects 1
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 16
  max_distance_to_players 22
  terrain_to_place_on DIRT
}

create_object BOAR {
  number_of_objects 1
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 16
  max_distance_to_players 22
  terrain_to_place_on DIRT
}
```

- Deer: 4 for each player, 14 to 30 tiles away.
- Boar: 1 for each player, 16 to 22 tiles away.
- Boar: 1 for each player, 16 to 22 tiles away.

Keep the beasts out of each other's way by the order: what stands first takes its place first. This piece comes from the real map SY_Accessible_Oasis.

---

### 76

> **They ask:** I want some cliffs. And tell me what the numbers do.

**Vitruvius:** Under `<CLIFF_GENERATION>`:

```rms
if TINY_MAP
  min_number_of_cliffs 5
  max_number_of_cliffs 11
  min_length_of_cliff 4
  max_length_of_cliff 6
  cliff_curliness 25
  min_distance_cliffs 1
elseif SMALL_MAP
  min_number_of_cliffs 8
  max_number_of_cliffs 17
  min_length_of_cliff 4
  max_length_of_cliff 7
  cliff_curliness 25
  min_distance_cliffs 1
elseif MEDIUM_MAP
  min_number_of_cliffs 11
  max_number_of_cliffs 22
  min_length_of_cliff 5
  max_length_of_cliff 8
  cliff_curliness 25
  min_distance_cliffs 1
else
  min_number_of_cliffs 12
  max_number_of_cliffs 25
  min_length_of_cliff 6
  max_length_of_cliff 18
  cliff_curliness 25
  min_distance_cliffs 1
endif
```

Between 12 and 25 cliffs.

The section stands between the hills and the terrains. This piece comes from the real map ZN@Frontier.

---

### 77

> **They ask:** I want some cliffs.

**Vitruvius:** Under `<CLIFF_GENERATION>`:

```rms
if TINY_MAP
  min_number_of_cliffs      4
  max_number_of_cliffs      6
  min_length_of_cliff        3
  max_length_of_cliff        6
  cliff_curliness          0
  min_distance_cliffs        3
else
  min_number_of_cliffs      5
  max_number_of_cliffs      8
  min_length_of_cliff        4
  max_length_of_cliff        10
  cliff_curliness          5
  min_distance_cliffs        3
endif
 #define STANDARD_RESOURCES
if TINY_MAP #define TEAM_RANDOM
elseif SMALL_MAP #define TEAM_RANDOM
endif
 #define TEAM_RANDOM
```

Between 5 and 8 cliffs.

The section stands between the hills and the terrains. This piece comes from the real map CHEESE.

---

### 78

> **They ask:** I want extra gold and stone out in the field, more on larger maps. Keep it short.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object GOLD {
  number_of_objects 3
  number_of_groups 2
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 36
  set_scaling_to_map_size
  temp_min_distance_group_placement 22
  min_distance_group_placement 7
}

create_object STONE {
  number_of_objects 3
  number_of_groups 1
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 36
  set_scaling_to_map_size
  temp_min_distance_group_placement 26
  min_distance_group_placement 7
}
```

- Gold: 2 groups of 3 before scaling, and the number grows with the size of the map, at least 36 tiles from the players, and 22 tiles between the groups.
- Stone: 3 before scaling, and the number grows with the size of the map, at least 36 tiles from the players, and 26 tiles between the groups.

The least distance to the players keeps this gold out of the towns, so it must be fought for. This piece comes from the real map SYNC_JDGrossrox.

---

### 79

> **They ask:** This map lacks fords through the water. What do I paste, and where?
>
> > *[Map of 6,385 characters, whole in the lesson itself.]*

**Vitruvius:** Your map has no `<CONNECTION_GENERATION>` section yet, so it comes with its heading, before `<OBJECTS_GENERATION>`.

Where the way crosses water, the water turns to shallows, and units walk through. It joins the lands of all players.

```rms
<CONNECTION_GENERATION>
create_connect_all_players_land {
  replace_terrain WATER SHALLOW
  replace_terrain MED_WATER SHALLOW
  replace_terrain DEEP_WATER SHALLOW
  terrain_cost WATER 7
  terrain_cost MED_WATER 9
  terrain_cost DEEP_WATER 15
  terrain_cost GRASS 2
  terrain_cost FOREST 7
  terrain_cost PINE_FOREST 7
  terrain_cost BEACH 7
  terrain_size WATER 3 1
  terrain_size MED_WATER 3 1
  terrain_size DEEP_WATER 3 1
  terrain_size GRASS 0 0
  terrain_size FOREST 0 0
  terrain_size PINE_FOREST 0 0
}
```

Write a `replace_terrain` for every kind of water the way may meet: a kind that is not named stays as it is. I have read it, not played it: generate the map and look.

---

### 80

> **They ask:** I want the start of the players on this map. Send me the complete script, please.
>
> > *[Map of 4,767 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<CONNECTION_GENERATION>`.

- Town Center: one for each player, on the very spot where the player begins.
- Villagers: as many as the civilization should have (no number is written), for each player, 5 to 7 tiles away.
- The scout: one for each player, 6 to 8 tiles away.

The whole map, from its first line to its last:

> *[Map of 5,194 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 81

> **They ask:** Add sheep for each player to this map and give me the whole file back.
>
> > *[Map of 5,213 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- Sheep: 4 for each player, 6 to 10 tiles away.
- Sheep: 2 groups of 2 for each player, 12 to 14 tiles away.

The whole map, from its first line to its last:

> *[Map of 5,589 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 82

> **They ask:** Make sure that everybody can reach everybody on foot. Another version than the usual one.

**Vitruvius:** Under `<CONNECTION_GENERATION>`:

```rms
create_connect_all_lands {
  replace_terrain PINE_FOREST GRASS
  terrain_cost PINE_FOREST 7
  terrain_size PINE_FOREST 8 1
}
```

Wherever the way meets a wood, the trees give place to open ground.

Each kind of forest on your map wants a line of its own here. This piece comes from the real map ACER.

---

### 83

> **They ask:** This map lacks deer and boar for each player. What do I paste, and where?
>
> > *[Map of 4,711 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- Deer: 4 for each player, 14 to 30 tiles away.
- Boar: 1 for each player, 16 to 22 tiles away.
- Boar: 1 for each player, 16 to 22 tiles away.

```rms
create_object DEER {
  number_of_objects 4
  group_variance 1
  group_placement_radius 3
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 30
}

create_object BOAR {
  number_of_objects 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 16
  max_distance_to_players 22
}

create_object BOAR {
  number_of_objects 1
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 16
  max_distance_to_players 22
}
```

Keep the beasts out of each other's way by the order: what stands first takes its place first. I have read it, not played it: generate the map and look.

---

### 84

> **They ask:** I need fair gold, stone and berries near every town. Something from a real map, please.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object FORAGE {
  number_of_objects 6
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 11
  max_distance_to_players 12
  min_distance_group_placement 5
}

create_object GOLD {
  number_of_objects 7
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 13
  max_distance_to_players 16
  min_distance_group_placement 8
  max_distance_to_other_zones 7
}

create_object GOLD {
  number_of_objects 4
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 19
  max_distance_to_players 26
  min_distance_group_placement 9
  max_distance_to_other_zones 7
}

create_object GOLD {
  number_of_objects 4
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 27
  max_distance_to_players 33
  min_distance_group_placement 9
  max_distance_to_other_zones 7
}

create_object STONE {
  number_of_objects 5
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 19
  min_distance_group_placement 8
  max_distance_to_other_zones 7
}

create_object STONE {
  number_of_objects 4
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 21
  max_distance_to_players 29
  min_distance_group_placement 9
  max_distance_to_other_zones 7
}
```

- Berries: 6 for each player, 11 to 12 tiles away.
- Gold: 7 for each player, 13 to 16 tiles away.
- Gold: 4 for each player, 19 to 26 tiles away.
- Gold: 4 for each player, 27 to 33 tiles away.
- Stone: 5 for each player, 14 to 19 tiles away.
- Stone: 4 for each player, 21 to 29 tiles away.

`set_gaia_object_only` must stand beside `set_place_for_every_player`, for no player owns a mine. This piece comes from the real map SYNC_Ghost_Lake.

---

### 85

> **They ask:** Each player needs sheep at the start. Write it. One I can paste as it is.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object SHEEP {
  number_of_objects 4
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 8
  max_distance_to_players 8
}

create_object SHEEP {
  number_of_objects 2
  number_of_groups 2
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 30
}
```

- Sheep: 4 for each player, 8 tiles away.
- Sheep: 2 groups of 2 for each player, 14 to 30 tiles away.

Nearer sheep are found at once, farther ones must be scouted. This piece comes from the real map WSVG_El Dorado.

---

### 86

> **They ask:** Give me the block that sets up each player: Town Center, villagers and scout.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object TOWN_CENTER {
  set_place_for_every_player
  group_placement_radius 18
  min_distance_to_players 0
  max_distance_to_players 0
}

create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 6
}

create_object SCOUT {
  number_of_objects 1
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}
```

- Town Center: one for each player, on the very spot where the player begins.
- Villagers: as many as the civilization should have (no number is written), for each player, 6 tiles away.
- The scout: 1 for each player, 7 to 9 tiles away.

The players need a land of their own, `create_player_lands`, or nobody is placed. This piece comes from the real map New Forest Maze 256x.

---

### 87

> **They ask:** Add cliffs to this map. Only the new part, and tell me where it goes.
>
> > *[Map of 6,385 characters, whole in the lesson itself.]*

**Vitruvius:** Your map has no `<CLIFF_GENERATION>` section yet, so it comes with its heading, before `<TERRAIN_GENERATION>`.

Between 5 and 8 cliffs.

```rms
<CLIFF_GENERATION>
min_number_of_cliffs 5
max_number_of_cliffs 8
min_length_of_cliff  4
max_length_of_cliff  10
cliff_curliness      10
min_distance_cliffs  3
cliff_type           CT_DESERT
```

The section stands between the hills and the terrains. I have read it, not played it: generate the map and look.

---

### 88

> **They ask:** Add fish to this map. Only the new part, and tell me where it goes.
>
> > *[Map of 5,212 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- `DORADO`: 10 before scaling, and the number grows with the size of the map.
- `TUNA`: 10 before scaling, and the number grows with the size of the map.
- `SHORE_FISH`: 30 before scaling, and the number grows with the size of the map.

```rms
create_object DORADO {
  number_of_objects 10
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 3
  min_distance_group_placement 4
}

create_object TUNA {
  number_of_objects 10
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 3
  min_distance_group_placement 4
}

create_object SHORE_FISH {
  number_of_objects 30
  set_scaling_to_map_size
  min_distance_group_placement 5
  set_gaia_object_only
}
```

It needs water on the map, or nothing is placed. I have read it, not played it: generate the map and look.

---

### 89

> **They ask:** The land is flat as a table. Give me hills. And tell me what the numbers do.

**Vitruvius:** Under `<ELEVATION_GENERATION>`:

```rms
create_elevation 4 {
  base_terrain GRASS
  number_of_clumps 50
  number_of_tiles 750
  set_scale_by_groups
}

create_elevation 5 {
  base_terrain DIRT
  number_of_clumps 50
  number_of_tiles 750
  set_scale_by_groups
}
```

- Hills up to 4 high, in 50 groups, on GRASS only.
- Hills up to 5 high, in 50 groups, on DIRT only.

Hills see only the grounds laid in `<LAND_GENERATION>`, for the forests come later. This piece comes from the real map WiC_Ancient Lake_v4.

---

### 90

> **They ask:** I want a piece of land of its own in the exact middle. Something from a real map, please.

**Vitruvius:** Under `<LAND_GENERATION>`:

```rms
create_land {
  terrain_type WATER_SHALLOW
  land_percent 100
  base_size 2
  top_border 28
  left_border 28
  right_border 28
  bottom_border 28
  border_fuzziness 8
  land_position 50 50
  land_id 420
}
```

The land begins on the exact middle, `land_position 50 50`, and is made of `WATER_SHALLOW`.

The land of the players must leave room for it in the middle. This piece comes from the real map Metropolis.

---

### 91

> **They ask:** I want a land in the middle on this map. Send me the complete script, please.
>
> > *[Map of 5,802 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<LAND_GENERATION>`, before `<TERRAIN_GENERATION>`.

The land begins on the exact middle, `land_position 50 50`, and is made of `SHALLOWS`.

The whole map, from its first line to its last:

> *[Map of 5,913 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 92

> **They ask:** How do I make a shallow crossing? And tell me what the numbers do.

**Vitruvius:** Under `<CONNECTION_GENERATION>`:

```rms
create_connect_all_players_land {
  replace_terrain WATER SHALLOW
  replace_terrain MED_WATER SHALLOW
  replace_terrain DEEP_WATER SHALLOW
  terrain_cost WATER 7
  terrain_cost MED_WATER 9
  terrain_cost DEEP_WATER 15
  terrain_cost FOREST 7
  terrain_cost BAMBOO 7
  terrain_cost PALM_DESERT 7
  terrain_cost PINE_FOREST 7
  terrain_cost SHALLOW 3
  terrain_cost DESERT 1
  terrain_cost DIRT2 2
  terrain_cost DIRT3 3
  terrain_cost GRASS 2
  terrain_cost GRASS2 2
  terrain_cost GRASS3 2
  terrain_cost BEACH 7
  terrain_size WATER 4 1
  terrain_size MED_WATER 4 1
  terrain_size DEEP_WATER 4 1
}
```

Where the way crosses water, the water turns to shallows, and units walk through. It joins the lands of all players.

Write a `replace_terrain` for every kind of water the way may meet: a kind that is not named stays as it is. This piece comes from the real map SYNC_Windmill.

---

### 93

> **They ask:** Where and how do I put a land in the middle into this map?
>
> > *[Map of 4,942 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<LAND_GENERATION>`, before `<TERRAIN_GENERATION>`.

The land begins on the exact middle, `land_position 50 50`, and is made of `GRAVEL_DESERT`.

```rms
create_land {
  terrain_type GRAVEL_DESERT
  land_percent 100
  base_size 1
  top_border 22
  right_border 22
  left_border 22
  bottom_border 22
  border_fuzziness 100
  land_position 50 50
}
```

The land of the players must leave room for it in the middle. I have read it, not played it: generate the map and look.

---

### 94

> **They ask:** How do I place sheep for everybody, some close and some farther off? One I can paste as it is.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object SHEEP {
  number_of_objects 1
  number_of_groups 4
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 2
  max_distance_to_players 4
}
```

- Sheep: 4 groups of 1 for each player, 2 to 4 tiles away.

Nearer sheep are found at once, farther ones must be scouted. This piece comes from the real map EGC_Migration_Plus.

---

### 95

> **They ask:** This map lacks cliffs. What do I paste, and where?
>
> > *[Map of 4,711 characters, whole in the lesson itself.]*

**Vitruvius:** Your map has no `<CLIFF_GENERATION>` section yet, so it comes with its heading, before `<TERRAIN_GENERATION>`.

Between 0 and 0 cliffs.

```rms
<CLIFF_GENERATION>
  if ENABLE_CLIFFS
    if TINY_MAP
      min_number_of_cliffs 4
      max_number_of_cliffs 7
    elseif SMALL_MAP
      min_number_of_cliffs 6
      max_number_of_cliffs 11
    elseif MEDIUM_MAP
      min_number_of_cliffs 8
      max_number_of_cliffs 14
    elseif LARGE_MAP
      min_number_of_cliffs 12
      max_number_of_cliffs 20
    elseif HUGE_MAP
      min_number_of_cliffs 14
      max_number_of_cliffs 24
    elseif GIGANTIC_MAP
      min_number_of_cliffs 17
      max_number_of_cliffs 29
    elseif LUDIKRIS_MAP
      min_number_of_cliffs 69
      max_number_of_cliffs 115
    endif
    min_length_of_cliff 4
    max_length_of_cliff 6
    cliff_curliness 10
    min_distance_cliffs 2
  else
    min_number_of_cliffs 0
    max_number_of_cliffs 0
  endif
```

The section stands between the hills and the terrains. I have read it, not played it: generate the map and look.

---

### 96

> **They ask:** I want sheep for each player on this map. Send me the complete script, please.
>
> > *[Map of 5,226 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- Sheep: 4 for each player, 4 to 6 tiles away.
- Sheep: 2 groups of 2 for each player, 16 to 20 tiles away.

The whole map, from its first line to its last:

> *[Map of 5,706 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 97

> **They ask:** Write straggler trees. One I can paste as it is.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object PALMTREE {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 5
  min_distance_group_placement 2
}

create_object PALMTREE {
  number_of_objects 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
  min_distance_group_placement 2
}

create_object PALMTREE {
  number_of_objects 30
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 20
}
```

- `PALMTREE`: 2 for each player, 4 to 5 tiles away.
- `PALMTREE`: 3 for each player, 6 to 8 tiles away.
- `PALMTREE`: 30 before scaling, and the number grows with the size of the map, at least 20 tiles from the players.

Place them after the mines, so that they do not take the best ground. This piece comes from the real map SYNC_Arabia.

---

### 98

> **They ask:** Write a hills section.

**Vitruvius:** Under `<ELEVATION_GENERATION>`:

```rms
create_elevation 3 {
  base_terrain GRASS2
  number_of_tiles 500
  number_of_clumps 15
  set_scale_by_groups
}
```

- Hills up to 3 high, in 15 groups, on GRASS2 only.

Hills see only the grounds laid in `<LAND_GENERATION>`, for the forests come later. This piece comes from the real map SYNC_Microphone.

---

### 99

> **They ask:** Add deer and boar for each player to this map and give me the whole file back.
>
> > *[Map of 5,386 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- Deer: 4 for each player, 16 to 20 tiles away.
- Boar: 1 for each player, 15 to 20 tiles away.
- Boar: 1 for each player, 15 to 20 tiles away.

The whole map, from its first line to its last:

> *[Map of 5,989 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 100

> **They ask:** Add deer and boar for each player to this map and give me the whole file back.
>
> > *[Map of 5,002 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- Deer: 4 for each player, 14 to 30 tiles away.
- Boar: 1 for each player, 16 to 22 tiles away.

The whole map, from its first line to its last:

> *[Map of 5,398 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 101

> **They ask:** Write the cliff section. One I can paste as it is.

**Vitruvius:** Under `<CLIFF_GENERATION>`:

```rms
min_number_of_cliffs 10
max_number_of_cliffs 15
min_length_of_cliff  3
max_length_of_cliff  10
```

Between 10 and 15 cliffs.

The section stands between the hills and the terrains. This piece comes from the real map SY_Dry_Arabia.

---

### 102

> **They ask:** How do I make a shallow crossing? One I can paste as it is.

**Vitruvius:** Under `<CONNECTION_GENERATION>`:

```rms
create_connect_all_lands {
  replace_terrain WATER SHALLOW
  terrain_cost WATER 7
  terrain_size WATER 3 1
  replace_terrain MED_WATER SHALLOW
  terrain_cost MED_WATER 11
  terrain_size MED_WATER 2 0
  replace_terrain DEEP_WATER SHALLOW
  terrain_cost DEEP_WATER 15
  terrain_size DEEP_WATER 1 0
}
```

Where the way crosses water, the water turns to shallows, and units walk through. It joins the lands that the command names.

Write a `replace_terrain` for every kind of water the way may meet: a kind that is not named stays as it is. This piece comes from the real map ZN@Frontier.

---

### 103

> **They ask:** I want single trees on this map. Send me the complete script, please.
>
> > *[Map of 4,894 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- `OAKTREE`: 2 for each player, 4 to 5 tiles away.
- `PINETREE`: 3 for each player, 6 to 8 tiles away.
- `OAKTREE`: 15 before scaling, and the number grows with the size of the map, at least 8 tiles from the players.

The whole map, from its first line to its last:

> *[Map of 5,402 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 104

> **They ask:** This map lacks deer and boar for each player. What do I paste, and where?
>
> > *[Map of 4,832 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- Deer: 4 for each player, 18 to 22 tiles away.
- Boar: 1 for each player, 16 to 21 tiles away.
- Boar: 1 for each player, 16 to 22 tiles away.

```rms
create_object DEER {
  number_of_objects 4
  group_placement_radius 3
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 18
  max_distance_to_players 22
}

create_object BOAR {
  number_of_objects 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 16
  max_distance_to_players 21
  min_distance_group_placement 3
}

create_object BOAR {
  number_of_objects 1
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 16
  max_distance_to_players 22
  min_distance_group_placement 3
}
```

Keep the beasts out of each other's way by the order: what stands first takes its place first. I have read it, not played it: generate the map and look.

---

### 105

> **They ask:** This map lacks fords through the water. What do I paste, and where?
>
> > *[Map of 4,711 characters, whole in the lesson itself.]*

**Vitruvius:** Your map has no `<CONNECTION_GENERATION>` section yet, so it comes with its heading, before `<OBJECTS_GENERATION>`.

Where the way crosses water, the water turns to shallows, and units walk through. It joins the lands that the command names.

```rms
<CONNECTION_GENERATION>
create_connect_all_lands {
  replace_terrain JUNGLE GRASS
  replace_terrain WATER SHALLOW
  terrain_cost GRASS 1
  terrain_cost GRASS2 1
  terrain_cost GRASS3 1
  terrain_cost JUNGLE 4
  terrain_cost BEACH 3
  terrain_cost SHALLOW 3
  terrain_cost WATER 4
  terrain_size JUNGLE 8 4
  terrain_size WATER 8 4
}
```

Write a `replace_terrain` for every kind of water the way may meet: a kind that is not named stays as it is. I have read it, not played it: generate the map and look.

---

### 106

> **They ask:** I want sheep for each player on this map. Send me the complete script, please.
>
> > *[Map of 5,226 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- Sheep: 4 for each player, 10 to 12 tiles away.

The whole map, from its first line to its last:

> *[Map of 5,436 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 107

> **They ask:** Place relics far from the towns and from each other. Keep it short.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 20
  set_gaia_object_only
  temp_min_distance_group_placement 40
  terrain_to_place_on SHALLOW
}
```

- Relics: 5, at least 20 tiles from the players, and 40 tiles between the groups.

Relics belong to nobody, so no player line is needed. This piece comes from the real map SYNC_Shallow_Web.

---

### 108

> **They ask:** Place relics far from the towns and from each other. Another version than the usual one.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 25
  set_gaia_object_only
  temp_min_distance_group_placement 25
}
```

- Relics: 5, at least 25 tiles from the players, and 25 tiles between the groups.

Relics belong to nobody, so no player line is needed. This piece comes from the real map SY_Wet Web.

---

### 109

> **They ask:** How do I make a shallow crossing?

**Vitruvius:** Under `<CONNECTION_GENERATION>`:

```rms
create_connect_all_lands {
  replace_terrain WATER SHALLOW
  replace_terrain MED_WATER SHALLOW
  replace_terrain DEEP_WATER SHALLOW
  terrain_cost WATER 7
  terrain_cost MED_WATER 9
  terrain_cost DEEP_WATER 15
  terrain_cost GRASS 2
  terrain_cost FOREST 7
  terrain_cost PINE_FOREST 7
  terrain_cost BEACH 7
  terrain_size WATER 4 1
  terrain_size MED_WATER 4 1
  terrain_size DEEP_WATER 4 1
  terrain_size GRASS 0 0
  terrain_size FOREST 0 0
  terrain_size PINE_FOREST 0 0
}
```

Where the way crosses water, the water turns to shallows, and units walk through. It joins the lands that the command names.

Write a `replace_terrain` for every kind of water the way may meet: a kind that is not named stays as it is. This piece comes from the real map WiC_Golden_Hill.

---

### 110

> **They ask:** Write the cliff section.

**Vitruvius:** Under `<CLIFF_GENERATION>`:

```rms
if TINY_MAP
  min_number_of_cliffs 8
  max_number_of_cliffs 10
elseif SMALL_MAP
  min_number_of_cliffs 12
  max_number_of_cliffs 14
elseif MEDIUM_MAP
  min_number_of_cliffs 16
  max_number_of_cliffs 18
elseif LARGE_MAP
  min_number_of_cliffs 20
  max_number_of_cliffs 22
elseif HUGE_MAP
  min_number_of_cliffs 24
  max_number_of_cliffs 26
elseif GIGANTIC_MAP
  min_number_of_cliffs 28
  max_number_of_cliffs 30
endif
```

Between 28 and 30 cliffs.

The section stands between the hills and the terrains. This piece comes from the real map MOUNTAINSIDE.

---

### 111

> **They ask:** Add fish to this map and give me the whole file back.
>
> > *[Map of 4,768 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<CONNECTION_GENERATION>`.

- `SHORE_FISH`: 25 before scaling, and the number grows with the size of the map.
- `DORADO`: 2 before scaling, and the number grows with the size of the map.
- `TUNA`: 2 before scaling, and the number grows with the size of the map.
- `SNAPPER`: 2 before scaling, and the number grows with the size of the map.

The whole map, from its first line to its last:

> *[Map of 5,388 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 112

> **They ask:** Add ways through the woods to this map and give me the whole file back.
>
> > *[Map of 5,372 characters, whole in the lesson itself.]*

**Vitruvius:** Your map has no `<CONNECTION_GENERATION>` section yet, so it comes with its heading, before `<OBJECTS_GENERATION>`.

Wherever the way meets a wood, the trees give place to open ground.

The whole map, from its first line to its last:

> *[Map of 5,522 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 113

> **They ask:** This map lacks sheep for each player. What do I paste, and where?
>
> > *[Map of 4,388 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- Sheep: 5 for each player, 6 to 8 tiles away.
- Sheep: 5 groups of 1 for each player, 12 to 18 tiles away.

```rms
create_object SHEEP {
  number_of_objects 5
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
}

create_object SHEEP {
  number_of_objects 1
  number_of_groups 5
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 18
}
```

Nearer sheep are found at once, farther ones must be scouted. I have read it, not played it: generate the map and look.

---

### 114

> **They ask:** I want wolves on this map. Send me the complete script, please.
>
> > *[Map of 5,485 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, at the end of the file.

- Wolves: 3 groups of 1 before scaling, and the number grows with the size of the map, at least 40 tiles from the players, and 15 tiles between the groups.

The whole map, from its first line to its last:

> *[Map of 5,690 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 115

> **They ask:** Put one central land on the map, at the same distance from all. Something from a real map, please.

**Vitruvius:** Under `<LAND_GENERATION>`:

```rms
create_land {
  terrain_type DESERT
  land_percent 100
  base_size 1
  top_border 45
  right_border 45
  left_border 45
  bottom_border 45
  border_fuzziness 100
  base_elevation 7
  land_position 50 50
  zone 1
  other_zone_avoidance_distance 2
}
```

The land begins on the exact middle, `land_position 50 50`, and is made of `DESERT`.

The land of the players must leave room for it in the middle. This piece comes from the real map ZN@GlacialSprings.

---

### 116

> **They ask:** Where and how do I put single trees into this map?
>
> > *[Map of 5,206 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- `JUNGLETREE`: 2 for each player, 4 to 5 tiles away.
- `JUNGLETREE`: 3 for each player, 6 to 8 tiles away.
- `JUNGLETREE`: 25 before scaling, and the number grows with the size of the map, at least 20 tiles from the players.

```rms
create_object JUNGLETREE {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 5
  min_distance_group_placement 2
}

create_object JUNGLETREE {
  number_of_objects 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
  min_distance_group_placement 2
}

create_object JUNGLETREE {
  number_of_objects 25
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 20
}
```

Place them after the mines, so that they do not take the best ground. I have read it, not played it: generate the map and look.

---

### 117

> **They ask:** Add deer and boar for each player to this map. Only the new part, and tell me where it goes.
>
> > *[Map of 5,835 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- Deer: 4 for each player, 14 to 30 tiles away.
- Boar: 2 for each player, 16 to 22 tiles away.

```rms
create_object DEER {
  number_of_objects 4
  group_variance 1
  group_placement_radius 3
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 30
}

create_object BOAR {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 16
  max_distance_to_players 22
}
```

Keep the beasts out of each other's way by the order: what stands first takes its place first. I have read it, not played it: generate the map and look.

---

### 118

> **They ask:** I want extra gold and stone out in the field, more on larger maps.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object GOLD {
  number_of_objects 3
  number_of_groups 2
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 40
  set_scaling_to_map_size
  temp_min_distance_group_placement 25
  min_distance_group_placement 12
}

create_object STONE {
  number_of_objects 3
  number_of_groups 1
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 40
  set_scaling_to_map_size
  temp_min_distance_group_placement 25
  min_distance_group_placement 12
}
```

- Gold: 2 groups of 3 before scaling, and the number grows with the size of the map, at least 40 tiles from the players, and 25 tiles between the groups.
- Stone: 3 before scaling, and the number grows with the size of the map, at least 40 tiles from the players, and 25 tiles between the groups.

The least distance to the players keeps this gold out of the towns, so it must be fought for. This piece comes from the real map SYNC_Yucatan.

---

### 119

> **They ask:** I want a piece of land of its own in the exact middle.

**Vitruvius:** Under `<LAND_GENERATION>`:

```rms
create_land {
  terrain_type DLC_DRYGRASS
  land_percent 15
  right_border 35
  left_border 35
  top_border 35
  bottom_border 35
  base_size 14
  zone 1
  land_id 1
  land_position 50 50
  base_elevation 4
}
```

The land begins on the exact middle, `land_position 50 50`, and is made of `DLC_DRYGRASS`.

The land of the players must leave room for it in the middle. This piece comes from the real map ZN@Danakil.

---

### 120

> **They ask:** A river parts the players. Make fords so that they can walk across.

**Vitruvius:** Under `<CONNECTION_GENERATION>`:

```rms
create_connect_all_lands {
  replace_terrain DLC_WATER5 DLC_NEWSHALLOW
  replace_terrain WATER DLC_NEWSHALLOW
  replace_terrain MED_WATER WATER
  replace_terrain DEEP_WATER WATER
  replace_terrain DLC_WATER4 WATER
  terrain_cost DESERT 0
  terrain_cost DIRT 0
  terrain_cost SHALLOW 0
  terrain_size DLC_WATER5 6 0
}
```

Where the way crosses water, the water turns to shallows, and units walk through. It joins the lands that the command names.

Write a `replace_terrain` for every kind of water the way may meet: a kind that is not named stays as it is. This piece comes from the real map ZN@Pag.

---

### 121

> **They ask:** Put deep fish and shore fish into the sea. One I can paste as it is.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object SHORE_FISH {
  number_of_objects 25
  set_scaling_to_map_size
  set_gaia_object_only
  temp_min_distance_group_placement 4
  min_distance_group_placement 3
}

create_object SALMON {
  number_of_objects 20
  set_scaling_to_map_size
  set_gaia_object_only
  temp_min_distance_group_placement 5
  min_distance_group_placement 3
  terrain_to_place_on MED_WATER
}
```

- `SHORE_FISH`: 25 before scaling, and the number grows with the size of the map, and 4 tiles between the groups.
- `SALMON`: 20 before scaling, and the number grows with the size of the map, and 5 tiles between the groups.

It needs water on the map, or nothing is placed. This piece comes from the real map SYNC_Twin_Puddles.

---

### 122

> **They ask:** Add ways through the woods to this map and give me the whole file back.
>
> > *[Map of 5,827 characters, whole in the lesson itself.]*

**Vitruvius:** Your map has no `<CONNECTION_GENERATION>` section yet, so it comes with its heading, before `<OBJECTS_GENERATION>`.

Wherever the way meets a wood, the trees give place to open ground.

The whole map, from its first line to its last:

> *[Map of 5,969 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 123

> **They ask:** Where and how do I put gold, stone and berries for each player into this map?
>
> > *[Map of 3,908 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, at the end of the file.

- Berries: 6 for each player, 10 to 12 tiles away.
- Stone: 4 for each player, 10 to 18 tiles away.
- Gold: 5 for each player, 10 to 18 tiles away.

```rms
create_object FORAGE {
  number_of_objects 6
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 12
  min_distance_group_placement 3
  max_distance_to_other_zones 7
}

create_object STONE {
  number_of_objects 4
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 18
  min_distance_group_placement 3
  max_distance_to_other_zones 7
}

create_object GOLD {
  number_of_objects 5
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 18
  min_distance_group_placement 3
  max_distance_to_other_zones 7
}
```

`set_gaia_object_only` must stand beside `set_place_for_every_player`, for no player owns a mine. I have read it, not played it: generate the map and look.

---

### 124

> **They ask:** Add fords through the water to this map and give me the whole file back.
>
> > *[Map of 5,564 characters, whole in the lesson itself.]*

**Vitruvius:** Your map has no `<CONNECTION_GENERATION>` section yet, so it comes with its heading, before `<OBJECTS_GENERATION>`.

Where the way crosses water, the water turns to shallows, and units walk through. It joins the lands of all players.

The whole map, from its first line to its last:

> *[Map of 6,188 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 125

> **They ask:** Add deer and boar for each player to this map and give me the whole file back.
>
> > *[Map of 4,169 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- Deer: 4 for each player, 16 to 18 tiles away.
- Boar: 1 for each player, 14 to 17 tiles away.
- Boar: 1 for each player, 14 to 17 tiles away.

The whole map, from its first line to its last:

> *[Map of 4,685 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 126

> **They ask:** My forests wall the players in. Cut ways through them. And tell me what the numbers do.

**Vitruvius:** Under `<CONNECTION_GENERATION>`:

```rms
create_connect_all_players_land {
  replace_terrain DLC_MANGROVEFOREST DLC_NEWSHALLOW
  replace_terrain DLC_MANGROVESHALLOW DLC_NEWSHALLOW
  terrain_cost DLC_MANGROVEFOREST 4
  terrain_cost DLC_MANGROVESHALLOW 6
  terrain_size DLC_MANGROVEFOREST 2 1
  terrain_size DLC_MANGROVESHALLOW 2 1
}
```

Wherever the way meets a wood, the trees give place to open ground.

Each kind of forest on your map wants a line of its own here. This piece comes from the real map Sandbank.

---

### 127

> **They ask:** Where and how do I put single trees into this map?
>
> > *[Map of 4,584 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- `OAKTREE`: 3 for each player, 4 to 5 tiles away.

```rms
create_object OAKTREE {
  number_of_objects 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 5
  min_distance_group_placement 2
}
```

Place them after the mines, so that they do not take the best ground. I have read it, not played it: generate the map and look.

---

### 128

> **They ask:** I want fish on this map. Send me the complete script, please.
>
> > *[Map of 5,315 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, at the end of the file.

- `SHORE_FISH`: 25 before scaling, and the number grows with the size of the map.
- `SHORE_FISH`: 18 before scaling, and the number grows with the size of the map.
- `SNAPPER`: 111 before scaling, and the number grows with the size of the map.

The whole map, from its first line to its last:

> *[Map of 5,748 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 129

> **They ask:** Add fish to this map. Only the new part, and tell me where it goes.
>
> > *[Map of 4,468 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- `SHORE_FISH`: 25 before scaling, and the number grows with the size of the map.
- `SNAPPER`: 16 groups of 1 before scaling, and the number grows with the size of the map.
- `MARLIN1`: 16 groups of 1 before scaling, and the number grows with the size of the map.
- `DORADO`: 16 groups of 1 before scaling, and the number grows with the size of the map.

```rms
create_object SHORE_FISH {
  number_of_objects 25
  set_scaling_to_map_size
  min_distance_group_placement 5
  set_gaia_object_only
}

create_object SNAPPER {
  number_of_groups 16
  number_of_objects 1
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 4
  max_distance_to_other_zones 5
}

create_object MARLIN1 {
  number_of_groups 16
  number_of_objects 1
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 4
  max_distance_to_other_zones 4
}

create_object DORADO {
  number_of_groups 16
  number_of_objects 1
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 4
  max_distance_to_other_zones 5
}
```

It needs water on the map, or nothing is placed. I have read it, not played it: generate the map and look.

---

### 130

> **They ask:** I want single trees on this map. Send me the complete script, please.
>
> > *[Map of 5,087 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- `PALMTREE`: 3 for each player, 4 to 5 tiles away.
- `PALMTREE`: 2 for each player, 6 to 8 tiles away.

The whole map, from its first line to its last:

> *[Map of 5,469 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 131

> **They ask:** I want fish on this map. Send me the complete script, please.
>
> > *[Map of 5,096 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- `FISH`: 25 before scaling, and the number grows with the size of the map.
- `SHORE_FISH`: 35 before scaling, and the number grows with the size of the map.

The whole map, from its first line to its last:

> *[Map of 5,326 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 132

> **They ask:** This map lacks relics. What do I paste, and where?
>
> > *[Map of 4,834 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- Relics: 5, at least 20 tiles from the players, and 40 tiles between the groups.

```rms
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 20
  set_gaia_object_only
  temp_min_distance_group_placement 40
  terrain_to_place_on SHALLOW
}
```

Relics belong to nobody, so no player line is needed. I have read it, not played it: generate the map and look.

---

### 133

> **They ask:** My forests wall the players in. Cut ways through them. Something from a real map, please.

**Vitruvius:** Under `<CONNECTION_GENERATION>`:

```rms
create_connect_teams_lands {
  replace_terrain BAMBOO GRASS3
  replace_terrain GRASS3 GRASS3
  terrain_cost BAMBOO 100
  terrain_cost GRASS3 1
  terrain_size GRASS3 3 0
}
```

Wherever the way meets a wood, the trees give place to open ground.

Each kind of forest on your map wants a line of its own here. This piece comes from the real map REVERSE_ARENA.

---

### 134

> **They ask:** Add sheep for each player to this map. Only the new part, and tell me where it goes.
>
> > *[Map of 5,832 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- Sheep: 4 groups of 1 for each player, 2 to 4 tiles away.
- Sheep: 2 groups of 2 for each player, 14 to 22 tiles away.

```rms
create_object SHEEP {
  number_of_objects 1
  number_of_groups 4
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 2
  max_distance_to_players 4
}

create_object SHEEP {
  number_of_objects 2
  number_of_groups 2
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 22
  terrain_to_place_on GRASS
}
```

Nearer sheep are found at once, farther ones must be scouted. I have read it, not played it: generate the map and look.

---

### 135

> **They ask:** How do I make a shallow crossing? Keep it short.

**Vitruvius:** Under `<CONNECTION_GENERATION>`:

```rms
create_connect_all_players_land {
  replace_terrain WATER SHALLOW
  replace_terrain MED_WATER SHALLOW
  terrain_cost WATER 10
  terrain_cost MED_WATER 100
  terrain_size SHALLOW 4 0
}
```

Where the way crosses water, the water turns to shallows, and units walk through. It joins the lands of all players.

Write a `replace_terrain` for every kind of water the way may meet: a kind that is not named stays as it is. This piece comes from the real map EGC_Migration_Plus.

---

### 136

> **They ask:** This map lacks a land in the middle. What do I paste, and where?
>
> > *[Map of 5,372 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<LAND_GENERATION>`, before `<TERRAIN_GENERATION>`.

The land begins on the exact middle, `land_position 50 50`, and is made of `WOODIES`.

```rms
create_land {
  terrain_type WOODIES
  land_percent 1
  base_size 10
  border_fuzziness 50
  land_position 50 50
}
```

The land of the players must leave room for it in the middle. I have read it, not played it: generate the map and look.

---

### 137

> **They ask:** Where and how do I put the start of the players into this map?
>
> > *[Map of 5,039 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, at the end of the file.

- Town Center: one for each player, on the very spot where the player begins.
- Villagers: as many as the civilization should have (no number is written), for each player, 6 tiles away.
- The scout: one for each player, 7 to 9 tiles away.

```rms
create_object TOWN_CENTER {
  set_place_for_every_player
  min_distance_to_players 0
  max_distance_to_players 0
}

create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 6
}

create_object SCOUT {
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}
```

The players need a land of their own, `create_player_lands`, or nobody is placed. I have read it, not played it: generate the map and look.

---

### 138

> **They ask:** I want some cliffs. Another version than the usual one.

**Vitruvius:** Under `<CLIFF_GENERATION>`:

```rms
cliff_type CT_DESERT
min_distance_cliffs  5
if TINY_MAP
  min_number_of_cliffs 5
  max_number_of_cliffs 11
  min_length_of_cliff 4
  max_length_of_cliff 6
elseif SMALL_MAP
  min_number_of_cliffs 8
  max_number_of_cliffs 17
  min_length_of_cliff 4
  max_length_of_cliff 7
elseif MEDIUM_MAP
  min_number_of_cliffs 11
  max_number_of_cliffs 22
  min_length_of_cliff 5
  max_length_of_cliff 8
elseif LARGE_MAP
  min_number_of_cliffs 16
  max_number_of_cliffs 32
  min_length_of_cliff 6
  max_length_of_cliff 9
elseif HUGE_MAP
  min_number_of_cliffs 19
  max_number_of_cliffs 38
  min_length_of_cliff 6
  max_length_of_cliff 10
elseif GIGANTIC_MAP
  min_number_of_cliffs 23
  max_number_of_cliffs 46
  min_length_of_cliff 6
  max_length_of_cliff 10
elseif LUDIKRIS_MAP
  min_number_of_cliffs 92
  max_number_of_cliffs 184
  min_length_of_cliff 6
  max_length_of_cliff 10
endif
```

Between 92 and 184 cliffs.

The section stands between the hills and the terrains. This piece comes from the real map ZN@Deadwood.

---

### 139

> **They ask:** Let some wolves roam, but not at the town gates.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object WOLF {
  number_of_groups 3
  number_of_objects 1
  set_loose_grouping
  set_scaling_to_map_size
  set_gaia_object_only
  temp_min_distance_group_placement 15
  min_distance_to_players 40
}
```

- Wolves: 3 groups of 1 before scaling, and the number grows with the size of the map, at least 40 tiles from the players, and 15 tiles between the groups.

The distance keeps them off the first villagers. This piece comes from the real map SYNC_Baltic.

---

### 140

> **They ask:** Add fords through the water to this map and give me the whole file back.
>
> > *[Map of 5,216 characters, whole in the lesson itself.]*

**Vitruvius:** Your map has no `<CONNECTION_GENERATION>` section yet, so it comes with its heading, before `<OBJECTS_GENERATION>`.

Where the way crosses water, the water turns to shallows, and units walk through. It joins the lands that the command names.

The whole map, from its first line to its last:

> *[Map of 5,537 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 141

> **They ask:** I want sheep for each player on this map. Send me the complete script, please.
>
> > *[Map of 5,477 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, at the end of the file.

- Sheep: 4 for each player, 8 to 11 tiles away.
- Sheep: 2 groups of 2 for each player, 14 to 20 tiles away.

The whole map, from its first line to its last:

> *[Map of 5,874 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 142

> **They ask:** What must I add so that Regicide works, with a king and a castle?

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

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

- The king: one for each player, at least 6 tiles from the players.
- Villagers: 7 for each player, 6 to 8 tiles away.
- The castle: one for each player.

With `if REGICIDE` around it, other games do not notice it. This piece comes from the real map ZN@Wheel.

---

### 143

> **They ask:** Add ways through the woods to this map. Only the new part, and tell me where it goes.
>
> > *[Map of 5,565 characters, whole in the lesson itself.]*

**Vitruvius:** Your map has no `<CONNECTION_GENERATION>` section yet, so it comes with its heading, before `<OBJECTS_GENERATION>`.

Wherever the way meets a wood, the trees give place to open ground.

```rms
<CONNECTION_GENERATION>
create_connect_all_lands {
  replace_terrain PINE_FOREST GRASS
  terrain_cost PINE_FOREST 7
  terrain_size PINE_FOREST 8 1
}
```

Each kind of forest on your map wants a line of its own here. I have read it, not played it: generate the map and look.

---

### 144

> **They ask:** Add hills to this map and give me the whole file back.
>
> > *[Map of 5,828 characters, whole in the lesson itself.]*

**Vitruvius:** Your map has no `<ELEVATION_GENERATION>` section yet, so it comes with its heading, before `<TERRAIN_GENERATION>`.

- Hills up to 4 high, in 1 groups, on GRASS2 only.

The whole map, from its first line to its last:

> *[Map of 5,966 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 145

> **They ask:** Where and how do I put a land in the middle into this map?
>
> > *[Map of 5,216 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<LAND_GENERATION>`, before `<TERRAIN_GENERATION>`.

The land begins on the exact middle, `land_position 50 50`, and is made of `WOODIES`.

```rms
create_land {
  terrain_type WOODIES
  land_percent 1
  base_size 10
  border_fuzziness 50
  land_position 50 50
}
```

The land of the players must leave room for it in the middle. I have read it, not played it: generate the map and look.

---

### 146

> **They ask:** Add cliffs to this map and give me the whole file back.
>
> > *[Map of 4,942 characters, whole in the lesson itself.]*

**Vitruvius:** Your map has no `<CLIFF_GENERATION>` section yet, so it comes with its heading, before `<TERRAIN_GENERATION>`.

Between 5 and 8 cliffs.

The whole map, from its first line to its last:

> *[Map of 5,474 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 147

> **They ask:** Let some wolves roam, but not at the town gates. Something from a real map, please.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object WOLF {
  number_of_groups 3
  set_loose_grouping
  number_of_objects 1
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 15
  min_distance_to_players 40
  max_distance_to_players 120
  terrain_to_place_on DESERT
}
```

- Wolves: 3 groups of 1 before scaling, and the number grows with the size of the map, 40 to 120 tiles away.

The distance keeps them off the first villagers. This piece comes from the real map SY_Accessible_Oasis.

---

### 148

> **They ask:** Where and how do I put cliffs into this map?
>
> > *[Map of 5,395 characters, whole in the lesson itself.]*

**Vitruvius:** Your map has no `<CLIFF_GENERATION>` section yet, so it comes with its heading, before `<TERRAIN_GENERATION>`.

Between 5 and 10 cliffs.

```rms
<CLIFF_GENERATION>
min_number_of_cliffs 5
max_number_of_cliffs 10
min_length_of_cliff  4
max_length_of_cliff  10
cliff_curliness      10
min_distance_cliffs  3
cliff_type           CLIFF
```

The section stands between the hills and the terrains. I have read it, not played it: generate the map and look.

---

### 149

> **They ask:** Add relics to this map. Only the new part, and tell me where it goes.
>
> > *[Map of 5,485 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, at the end of the file.

- Relics: 5 groups of 1, at least 25 tiles from the players.

```rms
create_object RELIC {
  number_of_objects 1
  number_of_groups 5
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 25
  min_distance_group_placement 20
}
```

Relics belong to nobody, so no player line is needed. I have read it, not played it: generate the map and look.

---

### 150

> **They ask:** Add a land in the middle to this map. Only the new part, and tell me where it goes.
>
> > *[Map of 5,215 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<LAND_GENERATION>`, before `<TERRAIN_GENERATION>`.

The land begins on the exact middle, `land_position 50 50`, and is made of `GRASS2`.

```rms
create_land {
  land_percent 100
  terrain_type GRASS2
  land_position 50 50
  left_border 22
  right_border 22
  top_border 22
  bottom_border 22
}
```

The land of the players must leave room for it in the middle. I have read it, not played it: generate the map and look.

---

### 151

> **They ask:** This map lacks ways through the woods. What do I paste, and where?
>
> > *[Map of 6,385 characters, whole in the lesson itself.]*

**Vitruvius:** Your map has no `<CONNECTION_GENERATION>` section yet, so it comes with its heading, before `<OBJECTS_GENERATION>`.

Wherever the way meets a wood, the trees give place to open ground.

```rms
<CONNECTION_GENERATION>
create_connect_all_players_land {
  replace_terrain FOREST GRASS
  terrain_cost FOREST 2
  terrain_size FOREST 4 1
}
```

Each kind of forest on your map wants a line of its own here. I have read it, not played it: generate the map and look.

---

[Next page](pieces_v1_03.md)
