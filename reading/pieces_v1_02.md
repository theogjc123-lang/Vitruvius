# Map pieces, and how to fit them into a map, page 2 of 3

### 71

> **They ask:** The land is flat as a table. Give me hills. Another version than the usual one.

**Vitruvius:** Under `<ELEVATION_GENERATION>`:

```rms
create_elevation 3 {
  base_terrain DIRT
  number_of_tiles 1250
  number_of_clumps 24
  set_scale_by_groups
}
```

- Hills up to 3 high, in 24 groups, on DIRT only.

Hills see only the grounds laid in `<LAND_GENERATION>`, for the forests come later. This piece comes from the real map GigaRandom(Standard).

---

### 72

> **They ask:** Write neutral gold and stone for the middle of the game. One I can paste as it is.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object GOLD {
  number_of_groups 100
  number_of_objects 4
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 30
  temp_min_distance_group_placement 40
}

create_object STONE {
  number_of_groups 100
  number_of_objects 3
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 30
  temp_min_distance_group_placement 40
}
```

- Gold: 100 groups of 4, at least 30 tiles from the players, and 40 tiles between the groups.
- Stone: 100 groups of 3, at least 30 tiles from the players, and 40 tiles between the groups.

The least distance to the players keeps this gold out of the towns, so it must be fought for. This piece comes from the real map CM_Atoll.

---

### 73

> **They ask:** Where and how do I put gold, stone and berries for each player into this map?
>
> > *[Map of 3,825 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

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
  max_distance_to_other_zones 5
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
  max_distance_to_other_zones 5
}
```

`set_gaia_object_only` must stand beside `set_place_for_every_player`, for no player owns a mine. I have read it, not played it: generate the map and look.

---

### 74

> **They ask:** This map lacks wolves. What do I paste, and where?
>
> > *[Map of 5,181 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- Wolves: 2 groups of 1 before scaling, and the number grows with the size of the map, 40 to 120 tiles away.

```rms
create_object WOLF {
  number_of_groups 2
  set_loose_grouping
  number_of_objects 1
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 12
  min_distance_to_players 40
  max_distance_to_players 120
}
```

The distance keeps them off the first villagers. I have read it, not played it: generate the map and look.

---

### 75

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

### 76

> **They ask:** I want relics on this map. Send me the complete script, please.
>
> > *[Map of 5,232 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- Relics: 5 groups of 1, at least 25 tiles from the players.

The whole map, from its first line to its last:

> *[Map of 5,434 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 77

> **They ask:** Write the home resources: gold, stone, berries, the same for everyone. One I can paste as it is.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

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
  max_distance_to_other_zones 5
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
  max_distance_to_other_zones 5
}
```

- Berries: 6 for each player, 10 to 12 tiles away.
- Stone: 4 for each player, 10 to 18 tiles away.
- Gold: 5 for each player, 10 to 18 tiles away.

`set_gaia_object_only` must stand beside `set_place_for_every_player`, for no player owns a mine. This piece comes from the real map WiC Contest Map Pack v1.0.

---

### 78

> **They ask:** How do I place sheep for everybody, some close and some farther off? Keep it short.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object SHEEP {
  number_of_objects 4
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 12
}

create_object SHEEP {
  number_of_objects 2
  number_of_groups 2
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 25
}
```

- Sheep: 4 for each player, 10 to 12 tiles away.
- Sheep: 2 groups of 2 for each player, 12 to 25 tiles away.

Nearer sheep are found at once, farther ones must be scouted. This piece comes from the real map WiC_Map_Pack_v4.

---

### 79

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
- Villagers: as many as the civilization should have, for no number is written for each player, 6 tiles away.
- The scout: 1 for each player, 7 to 9 tiles away.

The players need a land of their own, `create_player_lands`, or nobody is placed. This piece comes from the real map New Forest Maze 256x.

---

### 80

> **They ask:** Where and how do I put single trees into this map?
>
> > *[Map of 5,312 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- `JUNGLETREE`: 100, at least 6 tiles from the players.

```rms
create_object JUNGLETREE {
  number_of_objects 100
  set_gaia_object_only
  min_distance_to_players 6
  min_distance_group_placement 2
}
```

Place them after the mines, so that they do not take the best ground. I have read it, not played it: generate the map and look.

---

### 81

> **They ask:** Where and how do I put single trees into this map?
>
> > *[Map of 4,584 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- `OAKTREE`: 2 for each player, 20 to 50 tiles away.
- `PINETREE`: 4 for each player, 3 to 6 tiles away.

```rms
create_object OAKTREE {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 20
  max_distance_to_players 50
  min_distance_group_placement 2
}

create_object PINETREE {
  number_of_objects 4
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 3
  max_distance_to_players 6
}
```

Place them after the mines, so that they do not take the best ground. I have read it, not played it: generate the map and look.

---

### 82

> **They ask:** Put one central land on the map, at the same distance from all.

**Vitruvius:** Under `<LAND_GENERATION>`:

```rms
create_land {
  terrain_type DLC_ROADGRAVEL
  land_percent 100
  land_position 50 50
  land_id 1
  clumping_factor 35
  other_zone_avoidance_distance 1
}
```

The land begins on the exact middle, `land_position 50 50`, and is made of `DLC_ROADGRAVEL`.

The land of the players must leave room for it in the middle. This piece comes from the real map Sardis.

---

### 83

> **They ask:** Where and how do I put the start of the players into this map?
>
> > *[Map of 5,071 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- Town Center: one for each player, on the very spot where the player begins.
- Villagers: as many as the civilization should have, for no number is written for each player, 6 tiles away.
- The scout: 1 for each player, 7 to 9 tiles away.

```rms
create_object TOWN_CENTER {
  set_place_for_every_player
  group_placement_radius 14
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

The players need a land of their own, `create_player_lands`, or nobody is placed. I have read it, not played it: generate the map and look.

---

### 84

> **They ask:** Where and how do I put cliffs into this map?
>
> > *[Map of 5,827 characters, whole in the lesson itself.]*

**Vitruvius:** Your map has no `<CLIFF_GENERATION>` section yet, so it comes with its heading, before `<TERRAIN_GENERATION>`.

Between 3 and 5 cliffs.

```rms
<CLIFF_GENERATION>
min_number_of_cliffs 3
max_number_of_cliffs 5
min_length_of_cliff  4
max_length_of_cliff  5
cliff_curliness      10
min_distance_cliffs  3
```

The section stands between the hills and the terrains. I have read it, not played it: generate the map and look.

---

### 85

> **They ask:** Add deer and boar for each player to this map. Only the new part, and tell me where it goes.
>
> > *[Map of 5,239 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- Deer: 3 for each player, 20 to 24 tiles away.
- Boar: 1 for each player, 14 to 18 tiles away.
- Boar: 1 for each player, 14 to 18 tiles away.

```rms
create_object DEER {
  number_of_objects 3
  group_variance 0
  group_placement_radius 3
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 20
  max_distance_to_players 24
}

create_object BOAR {
  number_of_objects 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 18
}

create_object BOAR {
  number_of_objects 1
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 18
}
```

Keep the beasts out of each other's way by the order: what stands first takes its place first. I have read it, not played it: generate the map and look.

---

### 86

> **They ask:** Each player needs sheep at the start. Write it. Keep it short.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object SHEEP {
  number_of_objects 3
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 11
}
```

- Sheep: 3 for each player, 9 to 11 tiles away.

Nearer sheep are found at once, farther ones must be scouted. This piece comes from the real map GigaRandom(Standard).

---

### 87

> **They ask:** I want cliffs on this map. Send me the complete script, please.
>
> > *[Map of 4,711 characters, whole in the lesson itself.]*

**Vitruvius:** Your map has no `<CLIFF_GENERATION>` section yet, so it comes with its heading, before `<TERRAIN_GENERATION>`.

Between 0 and 0 cliffs.

The whole map, from its first line to its last:

> *[Map of 5,870 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 88

> **They ask:** Put deep fish and shore fish into the sea.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object DORADO {
  number_of_objects 15
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 4
}

create_object SNAPPER {
  number_of_objects 10
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 4
}

create_object SHORE_FISH {
  number_of_objects 25
  set_scaling_to_map_size
  min_distance_group_placement 3
  set_gaia_object_only
}

create_object MARLIN1 {
  number_of_groups 5
  number_of_objects 1
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 10
  max_distance_to_other_zones 7
}

create_object MARLIN2 {
  number_of_groups 5
  number_of_objects 1
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 10
  max_distance_to_other_zones 7
}
```

- `DORADO`: 15 before scaling, and the number grows with the size of the map.
- `SNAPPER`: 10 before scaling, and the number grows with the size of the map.
- `SHORE_FISH`: 25 before scaling, and the number grows with the size of the map.
- `MARLIN1`: 5 groups of 1 before scaling, and the number grows with the size of the map.
- `MARLIN2`: 5 groups of 1 before scaling, and the number grows with the size of the map.

It needs water on the map, or nothing is placed. This piece comes from the real map real_world_byzantium.

---

### 89

> **They ask:** The land is flat as a table. Give me hills.

**Vitruvius:** Under `<ELEVATION_GENERATION>`:

```rms
create_elevation 6 {
  base_terrain GRASS
  number_of_clumps 50
  number_of_tiles 100
  set_scale_by_size
}
```

- Hills up to 6 high, in 50 groups, on GRASS only.

Hills see only the grounds laid in `<LAND_GENERATION>`, for the forests come later. This piece comes from the real map GigaRandom(Standard).

---

### 90

> **They ask:** This map lacks deer and boar for each player. What do I paste, and where?
>
> > *[Map of 5,386 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- Deer: 8 for each player, 14 to 30 tiles away.
- Boar: 2 for each player, 16 to 22 tiles away.
- Boar: 1 for each player, 16 to 22 tiles away.

```rms
create_object DEER {
  number_of_objects 8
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

### 91

> **They ask:** I want relics on this map. Send me the complete script, please.
>
> > *[Map of 5,719 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- Relics: 1, at least 36 tiles from the players.

The whole map, from its first line to its last:

> *[Map of 5,851 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 92

> **They ask:** Write the cliff section.

**Vitruvius:** Under `<CLIFF_GENERATION>`:

```rms
min_number_of_cliffs 5
max_number_of_cliffs 10
min_length_of_cliff  4
max_length_of_cliff  10
cliff_curliness      10
min_distance_cliffs  3
cliff_type           CLIFF
```

Between 5 and 10 cliffs.

The section stands between the hills and the terrains. This piece comes from the real map Crater_Lake.

---

### 93

> **They ask:** Make sure that everybody can reach everybody on foot.

**Vitruvius:** Under `<CONNECTION_GENERATION>`:

```rms
create_connect_to_nonplayer_land {
  replace_terrain FOREST SNOW_FOREST
}
```

Wherever the way meets a wood, the trees give place to open ground.

Each kind of forest on your map wants a line of its own here. This piece comes from the real map ZN@BR_ForestNothing.

---

### 94

> **They ask:** Add fords through the water to this map. Only the new part, and tell me where it goes.
>
> > *[Map of 5,827 characters, whole in the lesson itself.]*

**Vitruvius:** Your map has no `<CONNECTION_GENERATION>` section yet, so it comes with its heading, before `<OBJECTS_GENERATION>`.

Where the way crosses water, the water turns to shallows, and units walk through. It joins the lands of all players.

```rms
<CONNECTION_GENERATION>
create_connect_all_players_land {
  replace_terrain WATER SHALLOW
  replace_terrain MED_WATER SHALLOW
  replace_terrain BEACH SHALLOW
  terrain_cost WATER 21
  terrain_cost MED_WATER 21
  terrain_cost BAMBOO 7
  terrain_cost SNOW_FOREST 7
  terrain_cost BEACH 5
  terrain_cost DIRT 1
  terrain_size WATER 7 1
  terrain_size MED_WATER 7 1
  terrain_size DIRT 0 0
}
```

Write a `replace_terrain` for every kind of water the way may meet: a kind that is not named stays as it is. I have read it, not played it: generate the map and look.

---

### 95

> **They ask:** Where and how do I put sheep for each player into this map?
>
> > *[Map of 5,477 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, at the end of the file.

- Sheep: 2 groups of 2 for each player, 10 to 20 tiles away.

```rms
create_object SHEEP {
  number_of_objects 2
  number_of_groups 2
  group_placement_radius 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 20
  terrain_to_place_on GRASS2
}
```

Nearer sheep are found at once, farther ones must be scouted. I have read it, not played it: generate the map and look.

---

### 96

> **They ask:** This map lacks ways through the woods. What do I paste, and where?
>
> > *[Map of 5,827 characters, whole in the lesson itself.]*

**Vitruvius:** Your map has no `<CONNECTION_GENERATION>` section yet, so it comes with its heading, before `<OBJECTS_GENERATION>`.

Wherever the way meets a wood, the trees give place to open ground.

```rms
<CONNECTION_GENERATION>
create_connect_all_lands {
  replace_terrain FOREST GRASS
  terrain_cost FOREST 7
  terrain_size FOREST 4 1
}
```

Each kind of forest on your map wants a line of its own here. I have read it, not played it: generate the map and look.

---

### 97

> **They ask:** How do I add wolves?

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object WOLF {
  terrain_to_place_on DIRT
  number_of_objects 4
  number_of_groups 4
  set_loose_grouping
  set_gaia_object_only
  min_distance_to_players 25
}
```

- Wolves: 4 groups of 4, at least 25 tiles from the players.

The distance keeps them off the first villagers. This piece comes from the real map SLU_Map_Pack_v2.

---

### 98

> **They ask:** Let some wolves roam, but not at the town gates.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object WOLF {
  number_of_objects 2
  set_scaling_to_player_number
  set_gaia_object_only
  min_distance_to_players 30
  max_distance_to_players 40
}
```

- Wolves: 2 for every player in the game, 30 to 40 tiles away.

The distance keeps them off the first villagers. This piece comes from the real map MRC_Flooded Cross v1.0.

---

### 99

> **They ask:** A river parts the players. Make fords so that they can walk across.

**Vitruvius:** Under `<CONNECTION_GENERATION>`:

```rms
create_connect_all_players_land {
  replace_terrain WATER SHALLOW
  replace_terrain MED_WATER SHALLOW
  replace_terrain DEEP_WATER SHALLOW
  terrain_cost WATER 7
  terrain_cost MED_WATER 9
  terrain_cost DEEP_WATER 15
  terrain_size SHALLOW 3 1
}
```

Where the way crosses water, the water turns to shallows, and units walk through. It joins the lands of all players.

Write a `replace_terrain` for every kind of water the way may meet: a kind that is not named stays as it is. This piece comes from the real map GigaRandom(Standard).

---

### 100

> **They ask:** I want some cliffs. Keep it short.

**Vitruvius:** Under `<CLIFF_GENERATION>`:

```rms
min_number_of_cliffs 30
max_number_of_cliffs 60
min_length_of_cliff  5
max_length_of_cliff  20
```

Between 30 and 60 cliffs.

The section stands between the hills and the terrains. This piece comes from the real map Mongolia.

---

### 101

> **They ask:** Where and how do I put ways through the woods into this map?
>
> > *[Map of 5,485 characters, whole in the lesson itself.]*

**Vitruvius:** Your map has no `<CONNECTION_GENERATION>` section yet, so it comes with its heading, before `<OBJECTS_GENERATION>`.

Wherever the way meets a wood, the trees give place to open ground.

```rms
<CONNECTION_GENERATION>
create_connect_all_players_land {
  replace_terrain GRASS GRASS
  replace_terrain GRASS2 GRASS2
  replace_terrain GRASS3 GRASS3
  replace_terrain FOREST GRASS3
  replace_terrain JUNGLE GRASS3
  terrain_cost FOREST 2
  terrain_cost JUNGLE 2
  terrain_cost GRASS 1
  terrain_cost GRASS2 1
  terrain_cost GRASS3 1
  terrain_size FOREST 2 1
  terrain_size JUNGLE 2 1
  terrain_size GRASS 1 0
  terrain_size GRASS2 1 0
  terrain_size GRASS3 1 0
}
```

Each kind of forest on your map wants a line of its own here. I have read it, not played it: generate the map and look.

---

### 102

> **They ask:** Add wolves to this map. Only the new part, and tell me where it goes.
>
> > *[Map of 5,395 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- Wolves: 1 before scaling, and the number grows with the size of the map, at least 40 tiles from the players, and 10 tiles between the groups.

```rms
create_object WOLF {
  number_of_groups 1
  number_of_objects 1
  set_loose_grouping
  set_scaling_to_map_size
  set_gaia_object_only
  temp_min_distance_group_placement 10
  min_distance_to_players 40
}
```

The distance keeps them off the first villagers. I have read it, not played it: generate the map and look.

---

### 103

> **They ask:** Where and how do I put the start of the players into this map?
>
> > *[Map of 5,271 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- Town Center: one for each player, on the very spot where the player begins.
- Villagers: as many as the civilization should have, for no number is written for each player, 6 to 7 tiles away.
- The scout: 1 for each player, 8 to 9 tiles away.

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
  max_distance_to_players 7
}

create_object SCOUT {
  number_of_objects 1
  set_place_for_every_player
  min_distance_to_players 8
  max_distance_to_players 9
}
```

The players need a land of their own, `create_player_lands`, or nobody is placed. I have read it, not played it: generate the map and look.

---

### 104

> **They ask:** Make my map fit for Regicide. Something from a real map, please.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
if REGICIDE
create_object VILLAGER {
  number_of_objects 7
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 6
}

create_object KING {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 6
}

create_object CASTLE {
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 10
  max_distance_to_other_zones 7
}
endif
```

- Villagers: 7 for each player, 6 tiles away.
- The king: one for each player, 6 tiles away.
- The castle: one for each player, 10 tiles away.

With `if REGICIDE` around it, other games do not notice it. This piece comes from the real map WiC_Map_Pack_v4.

---

### 105

> **They ask:** Add cliffs to this map. Only the new part, and tell me where it goes.
>
> > *[Map of 5,395 characters, whole in the lesson itself.]*

**Vitruvius:** Your map has no `<CLIFF_GENERATION>` section yet, so it comes with its heading, before `<TERRAIN_GENERATION>`.

Between 0 and 0 cliffs.

```rms
<CLIFF_GENERATION>
min_number_of_cliffs 0
max_number_of_cliffs 0
min_length_of_cliff  0
max_length_of_cliff  0
```

The section stands between the hills and the terrains. I have read it, not played it: generate the map and look.

---

### 106

> **They ask:** I want extra gold and stone out in the field, more on larger maps.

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
  min_distance_group_placement 10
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
  min_distance_group_placement 10
}
```

- Gold: 2 groups of 3 before scaling, and the number grows with the size of the map, at least 36 tiles from the players, and 22 tiles between the groups.
- Stone: 3 before scaling, and the number grows with the size of the map, at least 36 tiles from the players, and 26 tiles between the groups.

The least distance to the players keeps this gold out of the towns, so it must be fought for. This piece comes from the real map SYNC_Twin_Puddles.

---

### 107

> **They ask:** Add the start of the players to this map and give me the whole file back.
>
> > *[Map of 4,901 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- Town Center: one for each player, on the very spot where the player begins.
- Villagers: as many as the civilization should have, for no number is written for each player, 6 to 7 tiles away.
- The scout: 1 for each player, 8 to 9 tiles away.

The whole map, from its first line to its last:

> *[Map of 5,290 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 108

> **They ask:** Where and how do I put gold, stone and berries for each player into this map?
>
> > *[Map of 3,588 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- Berries: 6 for each player, 10 to 12 tiles away.
- Gold: 7 for each player, 12 to 16 tiles away.
- Gold: 4 for each player, 18 to 26 tiles away.
- Stone: 5 for each player, 14 to 18 tiles away.
- Stone: 4 for each player, 20 to 26 tiles away.

```rms
create_object FORAGE {
  number_of_objects 6
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 12
  min_distance_group_placement 6
}

create_object GOLD {
  number_of_objects 7
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 16
  min_distance_group_placement 7
  max_distance_to_other_zones 7
}

create_object GOLD {
  number_of_objects 4
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 18
  max_distance_to_players 26
  min_distance_group_placement 7
  max_distance_to_other_zones 7
}

create_object STONE {
  number_of_objects 5
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 18
  min_distance_group_placement 7
  max_distance_to_other_zones 7
}

create_object STONE {
  number_of_objects 4
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 20
  max_distance_to_players 26
  min_distance_group_placement 7
  max_distance_to_other_zones 7
}
```

`set_gaia_object_only` must stand beside `set_place_for_every_player`, for no player owns a mine. I have read it, not played it: generate the map and look.

---

### 109

> **They ask:** Add a land in the middle to this map. Only the new part, and tell me where it goes.
>
> > *[Map of 5,485 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<LAND_GENERATION>`, before `<ELEVATION_GENERATION>`.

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

### 110

> **They ask:** I want single trees on this map. Send me the complete script, please.
>
> > *[Map of 4,894 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- `PINETREE`: 15 before scaling, and the number grows with the size of the map, at least 8 tiles from the players.
- `PINETREE`: 2 for each player, 4 to 5 tiles away.
- `PINETREE`: 3 for each player, 6 to 8 tiles away.

The whole map, from its first line to its last:

> *[Map of 5,404 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 111

> **They ask:** Make sure that everybody can reach everybody on foot. One I can paste as it is.

**Vitruvius:** Under `<CONNECTION_GENERATION>`:

```rms
create_connect_all_lands {
  replace_terrain PINE_FOREST GRASS
  terrain_cost PINE_FOREST 7
  terrain_size PINE_FOREST 8 1
}
```

Wherever the way meets a wood, the trees give place to open ground.

Each kind of forest on your map wants a line of its own here. This piece comes from the real map GigaRandom(Standard).

---

### 112

> **They ask:** This map lacks hills. What do I paste, and where?
>
> > *[Map of 5,215 characters, whole in the lesson itself.]*

**Vitruvius:** Your map has no `<ELEVATION_GENERATION>` section yet, so it comes with its heading, before `<TERRAIN_GENERATION>`.

- Hills up to 5 high, in 24 groups, on GRASS2 only.

```rms
<ELEVATION_GENERATION>
create_elevation 5 {
  base_terrain GRASS2
  number_of_tiles 1250
  number_of_clumps 24
  set_scale_by_groups
}
```

Hills see only the grounds laid in `<LAND_GENERATION>`, for the forests come later. I have read it, not played it: generate the map and look.

---

### 113

> **They ask:** My forests wall the players in. Cut ways through them. Something from a real map, please.

**Vitruvius:** Under `<CONNECTION_GENERATION>`:

```rms
create_connect_all_players_land {
  replace_terrain GRASS GRASS
  replace_terrain GRASS2 GRASS2
  replace_terrain GRASS3 GRASS3
  replace_terrain FOREST GRASS3
  replace_terrain JUNGLE GRASS3
  terrain_cost FOREST 2
  terrain_cost JUNGLE 2
  terrain_cost GRASS 1
  terrain_cost GRASS2 1
  terrain_cost GRASS3 1
  terrain_size FOREST 2 1
  terrain_size JUNGLE 2 1
  terrain_size GRASS 1 0
  terrain_size GRASS2 1 0
  terrain_size GRASS3 1 0
}
```

Wherever the way meets a wood, the trees give place to open ground.

Each kind of forest on your map wants a line of its own here. This piece comes from the real map CM_Atoll.

---

### 114

> **They ask:** Add fish to this map and give me the whole file back.
>
> > *[Map of 4,768 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<CONNECTION_GENERATION>`.

- `SHORE_FISH`: 100 before scaling, and the number grows with the size of the map, and 7 tiles between the groups.
- `SNAPPER`: 100 before scaling, and the number grows with the size of the map, and 12 tiles between the groups.

The whole map, from its first line to its last:

> *[Map of 5,048 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 115

> **They ask:** Add fish to this map and give me the whole file back.
>
> > *[Map of 5,212 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- `SNAPPER`: 40 before scaling, and the number grows with the size of the map, and 5 tiles between the groups.
- `SHORE_FISH`: 20 before scaling, and the number grows with the size of the map, and 7 tiles between the groups.

The whole map, from its first line to its last:

> *[Map of 5,489 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 116

> **They ask:** Put deep fish and shore fish into the sea. One I can paste as it is.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object SNAPPER {
  number_of_objects 40
  set_gaia_object_only
  min_distance_group_placement 2
  temp_min_distance_group_placement 5
  set_scaling_to_map_size
}

create_object SHORE_FISH {
  number_of_objects 20
  set_gaia_object_only
  temp_min_distance_group_placement 7
  set_scaling_to_map_size
}
```

- `SNAPPER`: 40 before scaling, and the number grows with the size of the map, and 5 tiles between the groups.
- `SHORE_FISH`: 20 before scaling, and the number grows with the size of the map, and 7 tiles between the groups.

It needs water on the map, or nothing is placed. This piece comes from the real map GigaRandom(Standard).

---

### 117

> **They ask:** I want wolves on this map. Send me the complete script, please.
>
> > *[Map of 5,215 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<CONNECTION_GENERATION>`.

- Wolves: 3 groups of 1 before scaling, and the number grows with the size of the map, at least 40 tiles from the players.

The whole map, from its first line to its last:

> *[Map of 5,381 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 118

> **They ask:** Put one central land on the map, at the same distance from all. Another version than the usual one.

**Vitruvius:** Under `<LAND_GENERATION>`:

```rms
create_land {
  terrain_type DIRT
  number_of_tiles 0
  base_size 1
  base_elevation 7
  land_position 50 50
  zone 4
}
```

The land begins on the exact middle, `land_position 50 50`, and is made of `DIRT`.

The land of the players must leave room for it in the middle. This piece comes from the real map BR_FallofAxum.

---

### 119

> **They ask:** Add hills to this map and give me the whole file back.
>
> > *[Map of 5,828 characters, whole in the lesson itself.]*

**Vitruvius:** Your map has no `<ELEVATION_GENERATION>` section yet, so it comes with its heading, before `<TERRAIN_GENERATION>`.

- Hills up to 5 high, in 24 groups, on GRASS2 only.

The whole map, from its first line to its last:

> *[Map of 5,964 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 120

> **They ask:** Where and how do I put a land in the middle into this map?
>
> > *[Map of 4,711 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<LAND_GENERATION>`, before `<TERRAIN_GENERATION>`.

The land begins on the exact middle, `land_position 50 50`, and is made of `SHALLOWS`.

```rms
create_land {
  terrain_type SHALLOWS
  land_percent 100
  base_size 2
  clumping_factor 15
  top_border 44
  left_border 44
  right_border 44
  bottom_border 44
  land_position 50 50
  land_id 420
}
```

The land of the players must leave room for it in the middle. I have read it, not played it: generate the map and look.

---

### 121

> **They ask:** Add a land in the middle to this map. Only the new part, and tell me where it goes.
>
> > *[Map of 4,942 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<LAND_GENERATION>`, before `<TERRAIN_GENERATION>`.

The land begins on the exact middle, `land_position 50 50`, and is made of `WATER_SHALLOW`.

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

The land of the players must leave room for it in the middle. I have read it, not played it: generate the map and look.

---

### 122

> **They ask:** How do I make a shallow crossing? Something from a real map, please.

**Vitruvius:** Under `<CONNECTION_GENERATION>`:

```rms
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

Where the way crosses water, the water turns to shallows, and units walk through. It joins the lands that the command names.

Write a `replace_terrain` for every kind of water the way may meet: a kind that is not named stays as it is. This piece comes from the real map GigaRandom(Standard).

---

### 123

> **They ask:** This map lacks wolves. What do I paste, and where?
>
> > *[Map of 5,216 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, at the end of the file.

- Wolves: 2 for every player in the game, 30 to 40 tiles away.

```rms
create_object WOLF {
  number_of_objects 2
  set_scaling_to_player_number
  set_gaia_object_only
  min_distance_to_players 30
  max_distance_to_players 40
}
```

The distance keeps them off the first villagers. I have read it, not played it: generate the map and look.

---

### 124

> **They ask:** This map lacks the start of the players. What do I paste, and where?
>
> > *[Map of 5,039 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, at the end of the file.

- Town Center: one for each player, on the very spot where the player begins.
- Villagers: as many as the civilization should have, for no number is written for each player, 6 tiles away.
- The scout: 1 for each player, 7 to 9 tiles away.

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

The players need a land of their own, `create_player_lands`, or nobody is placed. I have read it, not played it: generate the map and look.

---

### 125

> **They ask:** This map lacks a land in the middle. What do I paste, and where?
>
> > *[Map of 5,565 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<LAND_GENERATION>`, before `<TERRAIN_GENERATION>`.

The land begins on the exact middle, `land_position 50 50`, and is made of `LAYER_A`.

```rms
create_land {
  terrain_type LAYER_A
  number_of_tiles 0
  base_size 0
  land_position 50 50
  land_id 40
}
```

The land of the players must leave room for it in the middle. I have read it, not played it: generate the map and look.

---

### 126

> **They ask:** Place relics far from the towns and from each other. One I can paste as it is.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object RELIC {
  number_of_objects 1
  terrain_to_place_on LAYER_C
  set_gaia_object_only
  min_distance_group_placement 2
  min_distance_to_players 32
  place_on_forest_zone
}
```

- Relics: 1, at least 32 tiles from the players.

Relics belong to nobody, so no player line is needed. This piece comes from the real map Atacama.

---

### 127

> **They ask:** A river parts the players. Make fords so that they can walk across. Something from a real map, please.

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
  terrain_size WATER 3 1
  terrain_size MED_WATER 3 1
  terrain_size DEEP_WATER 3 1
  terrain_size GRASS2 0 0
  terrain_size GRASS3 0 0
  terrain_size GRASS 0 0
  terrain_size FOREST 0 0
  terrain_size BAMBOO 0 0
  terrain_size PINE_FOREST 0 0
  terrain_size PALM_DESERT 0 0
  terrain_size DESERT 0 0
  terrain_size DIRT2 0 0
  terrain_size DIRT3 0 0
}
```

Where the way crosses water, the water turns to shallows, and units walk through. It joins the lands of all players.

Write a `replace_terrain` for every kind of water the way may meet: a kind that is not named stays as it is. This piece comes from the real map CM_Atoll.

---

### 128

> **They ask:** How do I make a shallow crossing? Another version than the usual one.

**Vitruvius:** Under `<CONNECTION_GENERATION>`:

```rms
create_connect_teams_lands {
  replace_terrain WATER SHALLOW
  replace_terrain MED_WATER SHALLOW
  replace_terrain DEEP_WATER SHALLOW
  replace_terrain BEACH SHALLOW
  terrain_cost WATER 4
  terrain_cost MED_WATER 7
  terrain_cost DEEP_WATER 12
  terrain_cost FOREST 7
  terrain_cost BEACH 4
  terrain_size WATER 6 1
  terrain_size MED_WATER 6 1
  terrain_size DEEP_WATER 6 1
  terrain_size BEACH 3 1
  terrain_size GRASS 0 0
  terrain_size FOREST 0 0
}
```

Where the way crosses water, the water turns to shallows, and units walk through. It joins the lands of each team.

Write a `replace_terrain` for every kind of water the way may meet: a kind that is not named stays as it is. This piece comes from the real map AP_Agricultural(MR).

---

### 129

> **They ask:** Add single trees to this map. Only the new part, and tell me where it goes.
>
> > *[Map of 5,206 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- `OAKTREE`: 30 before scaling, and the number grows with the size of the map, at least 8 tiles from the players.

```rms
create_object OAKTREE {
  number_of_objects 30
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 8
}
```

Place them after the mines, so that they do not take the best ground. I have read it, not played it: generate the map and look.

---

### 130

> **They ask:** I want sheep for each player on this map. Send me the complete script, please.
>
> > *[Map of 5,183 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- Sheep: 4 for each player, 8 to 11 tiles away.
- Sheep: 2 groups of 2 for each player, 14 to 20 tiles away.

The whole map, from its first line to its last:

> *[Map of 5,580 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 131

> **They ask:** How do I add wolves? And tell me what the numbers do.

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

### 132

> **They ask:** I want deer and boar for each player on this map. Send me the complete script, please.
>
> > *[Map of 4,711 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- Deer: 4 for each player, 18 to 21 tiles away.
- Boar: 1 for each player, 16 to 21 tiles away.
- Boar: 1 for each player, 16 to 22 tiles away.

The whole map, from its first line to its last:

> *[Map of 5,314 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 133

> **They ask:** This map lacks deer and boar for each player. What do I paste, and where?
>
> > *[Map of 4,734 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, at the end of the file.

- Boar: 2 for each player, 16 to 22 tiles away.
- Deer: 4 for each player, 14 to 25 tiles away.

```rms
create_object BOAR {
  number_of_objects 2
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 16
  max_distance_to_players 22
}

create_object DEER {
  number_of_objects 4
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 25
  max_distance_to_other_zones 7
}
```

Keep the beasts out of each other's way by the order: what stands first takes its place first. I have read it, not played it: generate the map and look.

---

### 134

> **They ask:** Make my map fit for Regicide. One I can paste as it is.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
if REGICIDE
create_object VILLAGER {
  number_of_objects 7
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 7
  set_circular_placement
  force_placement
}

create_object KING {
  set_place_for_every_player
  min_distance_to_players 6
  set_circular_placement
  find_closest
}

create_object CASTLE {
  set_place_for_every_player
  min_distance_to_players 10
  set_circular_placement
  find_closest
  min_distance_group_placement 2
}
endif
```

- Villagers: 7 for each player, 6 to 7 tiles away.
- The king: one for each player, at least 6 tiles from the players.
- The castle: one for each player, at least 10 tiles from the players.

With `if REGICIDE` around it, other games do not notice it. This piece comes from the real map ZN@SnowArabia.

---

### 135

> **They ask:** I want wolves on this map. Send me the complete script, please.
>
> > *[Map of 5,828 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, at the end of the file.

- Wolves: 2 groups of 1 before scaling, and the number grows with the size of the map, at least 40 tiles from the players, and 10 tiles between the groups.

The whole map, from its first line to its last:

> *[Map of 6,033 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 136

> **They ask:** Where and how do I put fish into this map?
>
> > *[Map of 5,043 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- `SHORE_FISH`: 6 before scaling, and the number grows with the size of the map.
- `DORADO`: 6 before scaling, and the number grows with the size of the map.

```rms
create_object SHORE_FISH {
  number_of_objects 6
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 5
}

create_object DORADO {
  number_of_objects 6
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 4
  max_distance_to_other_zones 4
}
```

It needs water on the map, or nothing is placed. I have read it, not played it: generate the map and look.

---

### 137

> **They ask:** Add wolves to this map. Only the new part, and tell me where it goes.
>
> > *[Map of 5,564 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- Wolves: 3 groups of 1 before scaling, and the number grows with the size of the map, 40 to 120 tiles away.

```rms
create_object WOLF {
  number_of_groups 3
  number_of_objects 1
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 12
  min_distance_to_players 40
  max_distance_to_players 120
}
```

The distance keeps them off the first villagers. I have read it, not played it: generate the map and look.

---

### 138

> **They ask:** I want ways through the woods on this map. Send me the complete script, please.
>
> > *[Map of 5,565 characters, whole in the lesson itself.]*

**Vitruvius:** Your map has no `<CONNECTION_GENERATION>` section yet, so it comes with its heading, before `<OBJECTS_GENERATION>`.

Wherever the way meets a wood, the trees give place to open ground.

The whole map, from its first line to its last:

> *[Map of 6,019 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 139

> **They ask:** I want single trees here and there, some near the towns. Something from a real map, please.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object PALMTREE {
  number_of_objects 100
  set_gaia_object_only
  temp_min_distance_group_placement 7
  terrain_to_place_on GRASS
}
```

- `PALMTREE`: 100, and 7 tiles between the groups.

Place them after the mines, so that they do not take the best ground. This piece comes from the real map GigaRandom(Standard).

---

### 140

> **They ask:** I want relics on this map. Send me the complete script, please.
>
> > *[Map of 5,638 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- Relics: 5, at least 25 tiles from the players, and 20 tiles between the groups.

The whole map, from its first line to its last:

> *[Map of 5,776 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 141

> **They ask:** This map lacks a land in the middle. What do I paste, and where?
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

### 142

> **They ask:** Add gold, stone and berries for each player to this map and give me the whole file back.
>
> > *[Map of 4,344 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- Berries: 6 for each player, 8 to 10 tiles away.
- Gold: 7 for each player, 8 to 10 tiles away.
- Gold: 2 groups of 4 for each player, 12 to 16 tiles away.
- Stone: 5 for each player, 8 to 10 tiles away.
- Stone: 4 for each player, 12 to 16 tiles away.

The whole map, from its first line to its last:

> *[Map of 5,786 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 143

> **They ask:** Add deer and boar for each player to this map and give me the whole file back.
>
> > *[Map of 5,082 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- Deer: 3 for each player, 20 to 24 tiles away.
- Boar: 1 for each player, 14 to 18 tiles away.
- Boar: 1 for each player, 14 to 18 tiles away.

The whole map, from its first line to its last:

> *[Map of 5,638 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 144

> **They ask:** Give me a relic block. Something from a real map, please.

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

### 145

> **They ask:** Write straggler trees.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object PALMTREE {
  number_of_objects 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 6
  min_distance_group_placement 4
}

create_object PALMTREE {
  terrain_to_place_on DIRT
  number_of_objects 20
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 10
}
```

- `PALMTREE`: 3 for each player, 4 to 6 tiles away.
- `PALMTREE`: 20 before scaling, and the number grows with the size of the map, at least 10 tiles from the players.

Place them after the mines, so that they do not take the best ground. This piece comes from the real map CM_Atoll.

---

### 146

> **They ask:** Put one central land on the map, at the same distance from all. Keep it short.

**Vitruvius:** Under `<LAND_GENERATION>`:

```rms
create_land {
  land_percent 100
  terrain_type DLC_RAINFOREST
  land_position 50 50
  left_border 22
  right_border 22
  top_border 22
  bottom_border 22
}
```

The land begins on the exact middle, `land_position 50 50`, and is made of `DLC_RAINFOREST`.

The land of the players must leave room for it in the middle. This piece comes from the real map ZN@Wheel.

---

### 147

> **They ask:** I want single trees on this map. Send me the complete script, please.
>
> > *[Map of 5,087 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- `PALMTREE`: 8 groups of 2 before scaling, and the number grows with the size of the map, 8 to 30 tiles away.
- `PALMTREE`: 12 before scaling, and the number grows with the size of the map, 8 to 30 tiles away.

The whole map, from its first line to its last:

> *[Map of 5,421 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 148

> **They ask:** Give me the block that sets up each player: Town Center, villagers and scout. Keep it short.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object TOWN_CENTER {
  set_place_for_every_player
  min_distance_to_players 0
  max_distance_to_players 0
}

create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 3
  max_distance_to_players 5
}

create_object SCOUT {
  number_of_objects 1
  set_place_for_every_player
  min_distance_to_players 3
  max_distance_to_players 5
}
```

- Town Center: one for each player, on the very spot where the player begins.
- Villagers: as many as the civilization should have, for no number is written for each player, 3 to 5 tiles away.
- The scout: 1 for each player, 3 to 5 tiles away.

The players need a land of their own, `create_player_lands`, or nobody is placed. This piece comes from the real map CM_Houseboat_v2.

---

### 149

> **They ask:** Put deep fish and shore fish into the sea. And tell me what the numbers do.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object SHORE_FISH {
  number_of_objects 100
  min_distance_group_placement 3
  temp_min_distance_group_placement 7
  set_gaia_object_only
  set_scaling_to_map_size
}

create_object TUNA {
  number_of_objects 100
  set_gaia_object_only
  min_distance_group_placement 5
  set_scaling_to_map_size
  max_distance_to_other_zones 3
}
```

- `SHORE_FISH`: 100 before scaling, and the number grows with the size of the map, and 7 tiles between the groups.
- `TUNA`: 100 before scaling, and the number grows with the size of the map.

It needs water on the map, or nothing is placed. This piece comes from the real map MRC_Ring Nomad v2.1.

---

### 150

> **They ask:** How do I make a shallow crossing?

**Vitruvius:** Under `<CONNECTION_GENERATION>`:

```rms
create_connect_all_players_land {
  replace_terrain GRASS GRASS
  replace_terrain GRASS2 GRASS2
  replace_terrain GRASS3 GRASS3
  replace_terrain LEAVES LEAVES
  replace_terrain SNOW SNOW
  replace_terrain GRASS_SNOW GRASS_SNOW
  replace_terrain WATER SHALLOW
  replace_terrain DEEP_WATER SHALLOW
  replace_terrain JUNGLE GRASS
  replace_terrain SNOW_FOREST SNOW
  replace_terrain FOREST GRASS
  terrain_cost WATER 5
  terrain_cost MED_WATER 7
  terrain_cost ICE 5
  terrain_cost JUNGLE 2
  terrain_cost FOREST 2
  terrain_cost SNOW_FOREST 2
  terrain_cost GRASS 1
  terrain_cost GRASS2 1
  terrain_cost GRASS3 1
  terrain_cost LEAVES 2
  terrain_cost SNOW 1
  terrain_cost GRASS_SNOW 1
  terrain_cost BEACH 4
  terrain_size WATER 2 1
  terrain_size ICE 2 1
  terrain_size MED_WATER 2 1
  terrain_size GRASS 0 0
  terrain_size LEAVES 0 0
  terrain_size GRASS2 0 0
  terrain_size GRASS3 0 0
  terrain_size SNOW 0 0
  terrain_size GRASS_SNOW 0 0
  terrain_size JUNGLE 3 1
  terrain_size FOREST 3 1
  terrain_size SNOW_FOREST 3 1
  terrain_size DESERT 0 0
  terrain_size ROAD2 0 0
}
```

Where the way crosses water, the water turns to shallows, and units walk through. It joins the lands of all players.

Write a `replace_terrain` for every kind of water the way may meet: a kind that is not named stays as it is. This piece comes from the real map GigaRandom(Standard).

---

[Next page](pieces_v1_03.md)
