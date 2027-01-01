# Map pieces, and how to fit them into a map, page 1 of 3

### 1

> **They ask:** Give each player deer and boar. Keep it short.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object DEER {
  number_of_objects 3
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 16
}

create_object BOAR {
  number_of_objects 2
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 16
}
```

- Deer: 3 for each player, 12 to 16 tiles away.
- Boar: 2 for each player, 9 to 16 tiles away.

Keep the beasts out of each other's way by the order: what stands first takes its place first. This piece comes from the real map SY_Seize_The_Hump.

---

### 2

> **They ask:** Write a hills section. One I can paste as it is.

**Vitruvius:** Under `<ELEVATION_GENERATION>`:

```rms
create_elevation 7 {
  base_terrain DIRT
  number_of_tiles 2500
  number_of_clumps 100
  set_scale_by_groups
}
```

- Hills up to 7 high, in 100 groups, on DIRT only.

Hills see only the grounds laid in `<LAND_GENERATION>`, for the forests come later. This piece comes from the real map SYNC_Golden_Crater.

---

### 3

> **They ask:** Make my map fit for Regicide. One I can paste as it is.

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
  min_distance_to_players 8
  max_distance_to_players 11
  set_circular_placement
  min_distance_group_placement 2
}
endif
```

- The king: one for each player, at least 6 tiles from the players.
- Villagers: 7 for each player, 6 to 8 tiles away.
- The castle: one for each player, 8 to 11 tiles away.

With `if REGICIDE` around it, other games do not notice it. This piece comes from the real map ZN@BF_RandomRiver.

---

### 4

> **They ask:** Where and how do I put cliffs into this map?
>
> > *[Map of 5,215 characters, whole in the lesson itself.]*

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
```

The section stands between the hills and the terrains. I have read it, not played it: generate the map and look.

---

### 5

> **They ask:** I want single trees here and there, some near the towns.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object OAKTREE {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 5
  set_circular_placement
  min_distance_group_placement 1
}

create_object OAKTREE {
  number_of_objects 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
  set_circular_placement
  min_distance_group_placement 1
}
```

- `OAKTREE`: 2 for each player, 4 to 5 tiles away.
- `OAKTREE`: 3 for each player, 6 to 8 tiles away.

Place them after the mines, so that they do not take the best ground. This piece comes from the real map ZN@PerfectForest.

---

### 6

> **They ask:** The land is flat as a table. Give me hills.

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

Hills see only the grounds laid in `<LAND_GENERATION>`, for the forests come later. This piece comes from the real map ROCKY_POUND.

---

### 7

> **They ask:** How do I place sheep for everybody, some close and some farther off? Something from a real map, please.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object SHEEP {
  number_of_objects 4
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 8
  max_distance_to_players 11
}

create_object SHEEP {
  number_of_objects 2
  number_of_groups 2
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 20
}
```

- Sheep: 4 for each player, 8 to 11 tiles away.
- Sheep: 2 groups of 2 for each player, 14 to 20 tiles away.

Nearer sheep are found at once, farther ones must be scouted. This piece comes from the real map BOP_Steppe.

---

### 8

> **They ask:** This map lacks wolves. What do I paste, and where?
>
> > *[Map of 5,216 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, at the end of the file.

- Wolves: 1 for every player in the game, at least 35 tiles from the players, and 12 tiles between the groups.

```rms
create_object WOLF {
  number_of_objects 1
  set_scaling_to_player_number
  set_gaia_object_only
  min_distance_group_placement 1
  temp_min_distance_group_placement 12
  avoid_forest_zone 2
  min_distance_to_players 35
  set_circular_placement
}
```

The distance keeps them off the first villagers. I have read it, not played it: generate the map and look.

---

### 9

> **They ask:** I want extra gold and stone out in the field, more on larger maps. And tell me what the numbers do.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object GOLD {
  number_of_objects 3
  number_of_groups 1
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 40
  set_scaling_to_map_size
  min_distance_group_placement 15
}

create_object STONE {
  number_of_objects 3
  number_of_groups 1
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 40
  set_scaling_to_map_size
  min_distance_group_placement 15
}
```

- Gold: 3 before scaling, and the number grows with the size of the map, at least 40 tiles from the players.
- Stone: 3 before scaling, and the number grows with the size of the map, at least 40 tiles from the players.

The least distance to the players keeps this gold out of the towns, so it must be fought for. This piece comes from the real map SYNC_Oasis.

---

### 10

> **They ask:** Write a hills section. Something from a real map, please.

**Vitruvius:** Under `<ELEVATION_GENERATION>`:

```rms
create_elevation 3 {
  base_terrain LEAVES
  number_of_clumps 10
  number_of_tiles 600
  set_scale_by_groups
}
```

- Hills up to 3 high, in 10 groups, on LEAVES only.

Hills see only the grounds laid in `<LAND_GENERATION>`, for the forests come later. This piece comes from the real map ES@Sherwood_Forest_v2.

---

### 11

> **They ask:** This map lacks the start of the players. What do I paste, and where?
>
> > *[Map of 4,448 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- Town Center: one for each player, on the very spot where the player begins.
- Villagers: as many as the civilization should have (no number is written), for each player, 6 to 7 tiles away.
- The scout: 1 for each player, 8 to 9 tiles away.

```rms
create_object TOWN_CENTER {
  set_place_for_every_player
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

### 12

> **They ask:** This map lacks wolves. What do I paste, and where?
>
> > *[Map of 5,828 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, at the end of the file.

- Wolves: 2 groups of 1 before scaling, and the number grows with the size of the map, at least 40 tiles from the players, and 10 tiles between the groups.

```rms
create_object WOLF {
  number_of_groups 2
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

### 13

> **They ask:** Give me a relic block.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 25
  set_gaia_object_only
  temp_min_distance_group_placement 20
}
```

- Relics: 5, at least 25 tiles from the players, and 20 tiles between the groups.

Relics belong to nobody, so no player line is needed. This piece comes from the real map EGC_Chaos.

---

### 14

> **They ask:** Add gold, stone and berries for each player to this map. Only the new part, and tell me where it goes.
>
> > *[Map of 4,496 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, at the end of the file.

- Berries: 6 for each player, 11 to 12 tiles away.
- Gold: 8 for each player, 13 to 16 tiles away.
- Gold: 5 for each player, 20 to 26 tiles away.
- Gold: 4 for each player, 26 to 32 tiles away.
- Stone: 5 for each player, 14 to 19 tiles away.
- Stone: 5 for each player, 20 to 27 tiles away.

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
  number_of_objects 8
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
  number_of_objects 5
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 20
  max_distance_to_players 26
  min_distance_group_placement 8
  max_distance_to_other_zones 7
}

create_object GOLD {
  number_of_objects 4
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 26
  max_distance_to_players 32
  min_distance_group_placement 8
  max_distance_to_other_zones 6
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
  number_of_objects 5
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 20
  max_distance_to_players 27
  min_distance_group_placement 8
  max_distance_to_other_zones 7
}
```

`set_gaia_object_only` must stand beside `set_place_for_every_player`, for no player owns a mine. I have read it, not played it: generate the map and look.

---

### 15

> **They ask:** Add fish to this map and give me the whole file back.
>
> > *[Map of 5,043 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- `DORADO`: 10 before scaling, and the number grows with the size of the map.
- `TUNA`: 10 before scaling, and the number grows with the size of the map.
- `SHORE_FISH`: 30 before scaling, and the number grows with the size of the map.

The whole map, from its first line to its last:

> *[Map of 5,502 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 16

> **They ask:** I want relics on this map. Send me the complete script, please.
>
> > *[Map of 5,638 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- Relics: 5, at least 25 tiles from the players, and 20 tiles between the groups.

The whole map, from its first line to its last:

> *[Map of 5,776 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 17

> **They ask:** How do I place the start of every player? One I can paste as it is.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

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

- Town Center: one for each player, on the very spot where the player begins.
- Villagers: as many as the civilization should have (no number is written), for each player, 6 tiles away.
- The scout: one for each player, 7 to 9 tiles away.

The players need a land of their own, `create_player_lands`, or nobody is placed. This piece comes from the real map SY_Ripples.

---

### 18

> **They ask:** Write straggler trees. Keep it short.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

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

- `OAKTREE`: 3 for each player, 4 to 5 tiles away.

Place them after the mines, so that they do not take the best ground. This piece comes from the real map SY_Ripples.

---

### 19

> **They ask:** I want relics on this map. Send me the complete script, please.
>
> > *[Map of 5,425 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- Relics: 5 groups of 1, at least 25 tiles from the players.

The whole map, from its first line to its last:

> *[Map of 5,627 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 20

> **They ask:** Place relics far from the towns and from each other.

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

### 21

> **They ask:** Add the start of the players to this map and give me the whole file back.
>
> > *[Map of 5,271 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- Town Center: one for each player, on the very spot where the player begins.
- Villagers: as many as the civilization should have (no number is written), for each player, 5 tiles away.
- The scout: 1 for each player, 7 to 9 tiles away.

The whole map, from its first line to its last:

> *[Map of 5,660 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 22

> **They ask:** Add deer and boar for each player to this map. Only the new part, and tell me where it goes.
>
> > *[Map of 5,239 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- Deer: 4 for each player, 17 to 20 tiles away.
- Boar: 1 for each player, 15 to 20 tiles away.
- Boar: 1 for each player, 15 to 20 tiles away.

```rms
create_object DEER {
  number_of_objects 4
  group_placement_radius 3
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 17
  max_distance_to_players 20
}

create_object BOAR {
  number_of_objects 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 15
  max_distance_to_players 20
}

create_object BOAR {
  number_of_objects 1
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 15
  max_distance_to_players 20
}
```

Keep the beasts out of each other's way by the order: what stands first takes its place first. I have read it, not played it: generate the map and look.

---

### 23

> **They ask:** Write neutral gold and stone for the middle of the game.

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
  temp_min_distance_group_placement 20
  min_distance_group_placement 9
}

create_object STONE {
  number_of_objects 3
  number_of_groups 1
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 40
  set_scaling_to_map_size
  temp_min_distance_group_placement 20
  min_distance_group_placement 9
}
```

- Gold: 2 groups of 3 before scaling, and the number grows with the size of the map, at least 40 tiles from the players, and 20 tiles between the groups.
- Stone: 3 before scaling, and the number grows with the size of the map, at least 40 tiles from the players, and 20 tiles between the groups.

The least distance to the players keeps this gold out of the towns, so it must be fought for. This piece comes from the real map SYNC_Cross.

---

### 24

> **They ask:** I need fair gold, stone and berries near every town. One I can paste as it is.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object FORAGE {
  number_of_objects 6
  set_tight_grouping
  group_placement_radius 4
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 12
  min_distance_group_placement 4
}

create_object GOLD {
  number_of_objects 7
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 15
  min_distance_group_placement 9
}

create_object STONE {
  number_of_objects 5
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 13
  max_distance_to_players 17
  min_distance_group_placement 9
}

create_object GOLD {
  number_of_objects 5
  set_tight_grouping
  group_placement_radius 3
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 17
  max_distance_to_players 22
  min_distance_group_placement 9
}

create_object STONE {
  number_of_objects 4
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 19
  max_distance_to_players 24
  min_distance_group_placement 9
}

create_object GOLD {
  number_of_objects 4
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 22
  max_distance_to_players 26
  min_distance_group_placement 8
}
```

- Berries: 6 for each player, 10 to 12 tiles away.
- Gold: 7 for each player, 12 to 15 tiles away.
- Stone: 5 for each player, 13 to 17 tiles away.
- Gold: 5 for each player, 17 to 22 tiles away.
- Stone: 4 for each player, 19 to 24 tiles away.
- Gold: 4 for each player, 22 to 26 tiles away.

`set_gaia_object_only` must stand beside `set_place_for_every_player`, for no player owns a mine. This piece comes from the real map SYNC_Shallow_Web.

---

### 25

> **They ask:** I want single trees here and there, some near the towns. Keep it short.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object OAKTREE {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 9
  min_distance_group_placement 2
}

create_object PINETREE {
  number_of_objects 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 5
  max_distance_to_players 11
  min_distance_group_placement 2
}
```

- `OAKTREE`: 2 for each player, 4 to 9 tiles away.
- `PINETREE`: 3 for each player, 5 to 11 tiles away.

Place them after the mines, so that they do not take the best ground. This piece comes from the real map BOP_Steppe.

---

### 26

> **They ask:** I want extra gold and stone out in the field, more on larger maps. One I can paste as it is.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object GOLD {
  number_of_objects 3
  number_of_groups 2
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 45
  set_scaling_to_map_size
  temp_min_distance_group_placement 20
  min_distance_group_placement 12
}

create_object STONE {
  number_of_objects 3
  number_of_groups 1
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 45
  set_scaling_to_map_size
  temp_min_distance_group_placement 30
  min_distance_group_placement 12
}
```

- Gold: 2 groups of 3 before scaling, and the number grows with the size of the map, at least 45 tiles from the players, and 20 tiles between the groups.
- Stone: 3 before scaling, and the number grows with the size of the map, at least 45 tiles from the players, and 30 tiles between the groups.

The least distance to the players keeps this gold out of the towns, so it must be fought for. This piece comes from the real map SYNC_Arabia.

---

### 27

> **They ask:** I want single trees here and there, some near the towns. And tell me what the numbers do.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object SNOWPINETREE {
  number_of_objects 20
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 8
}

create_object SNOWPINETREE {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 5
  min_distance_group_placement 2
}

create_object SNOWPINETREE {
  number_of_objects 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
  min_distance_group_placement 2
}
```

- `SNOWPINETREE`: 20 before scaling, and the number grows with the size of the map, at least 8 tiles from the players.
- `SNOWPINETREE`: 2 for each player, 4 to 5 tiles away.
- `SNOWPINETREE`: 3 for each player, 6 to 8 tiles away.

Place them after the mines, so that they do not take the best ground. This piece comes from the real map WiC_Team Islands_v3(MR).

---

### 28

> **They ask:** Write straggler trees. Something from a real map, please.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object PINE_FOREST_TREE {
  number_of_objects 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 6
  min_distance_group_placement 4
}
```

- `PINE_FOREST_TREE`: 3 for each player, 4 to 6 tiles away.

Place them after the mines, so that they do not take the best ground. This piece comes from the real map WiC_Ancient Lake_v4.

---

### 29

> **They ask:** Put deep fish and shore fish into the sea.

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
  number_of_objects 18
  set_scaling_to_map_size
  set_gaia_object_only
  temp_min_distance_group_placement 6
  min_distance_group_placement 3
  terrain_to_place_on MED_WATER
}

create_object TUNA {
  number_of_objects 12
  set_scaling_to_map_size
  set_gaia_object_only
  temp_min_distance_group_placement 6
  min_distance_group_placement 3
  terrain_to_place_on MED_WATER
}
```

- `SHORE_FISH`: 25 before scaling, and the number grows with the size of the map, and 4 tiles between the groups.
- `SALMON`: 18 before scaling, and the number grows with the size of the map, and 6 tiles between the groups.
- `TUNA`: 12 before scaling, and the number grows with the size of the map, and 6 tiles between the groups.

It needs water on the map, or nothing is placed. This piece comes from the real map SYNC_Baltic.

---

### 30

> **They ask:** Make sure that everybody can reach everybody on foot. Something from a real map, please.

**Vitruvius:** Under `<CONNECTION_GENERATION>`:

```rms
create_connect_all_players_land {
  replace_terrain FOREST GRASS
  terrain_cost FOREST 2
  terrain_size FOREST 4 1
}
```

Wherever the way meets a wood, the trees give place to open ground.

Each kind of forest on your map wants a line of its own here. This piece comes from the real map SYNC_Black_Forest.

---

### 31

> **They ask:** I want single trees on this map. Send me the complete script, please.
>
> > *[Map of 4,554 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- `OAKTREE`: 2 for each player, 4 to 5 tiles away.
- `OAKTREE`: 3 for each player, 6 to 8 tiles away.

The whole map, from its first line to its last:

> *[Map of 4,984 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 32

> **They ask:** Give each player deer and boar. Something from a real map, please.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object DEER {
  number_of_objects 4
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 26
}

create_object BOAR {
  number_of_objects 1
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 16
  max_distance_to_players 22
}

create_object BOAR {
  number_of_objects 1
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 16
  max_distance_to_players 22
}
```

- Deer: 4 for each player, 14 to 26 tiles away.
- Boar: 1 for each player, 16 to 22 tiles away.
- Boar: 1 for each player, 16 to 22 tiles away.

Keep the beasts out of each other's way by the order: what stands first takes its place first. This piece comes from the real map SY_Hideout.

---

### 33

> **They ask:** My forests wall the players in. Cut ways through them. One I can paste as it is.

**Vitruvius:** Under `<CONNECTION_GENERATION>`:

```rms
create_connect_to_nonplayer_land {
  replace_terrain FOREST SNOW_FOREST
}
```

Wherever the way meets a wood, the trees give place to open ground.

Each kind of forest on your map wants a line of its own here. This piece comes from the real map ZN@BR_ForestNothing.

---

### 34

> **They ask:** This map lacks relics. What do I paste, and where?
>
> > *[Map of 5,172 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- Relics: 1, at least 36 tiles from the players.

```rms
create_object RELIC {
  number_of_objects 1
  set_gaia_object_only
  min_distance_group_placement 2
  min_distance_to_players 36
}
```

Relics belong to nobody, so no player line is needed. I have read it, not played it: generate the map and look.

---

### 35

> **They ask:** This map lacks the start of the players. What do I paste, and where?
>
> > *[Map of 5,891 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- Town Center: one for each player, on the very spot where the player begins.
- Villagers: as many as the civilization should have (no number is written), for each player, 6 tiles away.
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

### 36

> **They ask:** Give each player deer and boar. And tell me what the numbers do.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object DEER {
  number_of_objects 4
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 22
}

create_object BOAR {
  number_of_objects 1
  number_of_groups 2
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 22
}
```

- Deer: 4 for each player, 10 to 22 tiles away.
- Boar: 2 groups of 1 for each player, 12 to 22 tiles away.

Keep the beasts out of each other's way by the order: what stands first takes its place first. This piece comes from the real map WSVG_Atacama.

---

### 37

> **They ask:** Add a land in the middle to this map. Only the new part, and tell me where it goes.
>
> > *[Map of 5,485 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<LAND_GENERATION>`, before `<ELEVATION_GENERATION>`.

The land begins on the exact middle, `land_position 50 50`, and is made of `LAYER_A`.

```rms
create_land {
  terrain_type LAYER_A
  land_percent 1
  base_size 2
  land_position 50 50
}
```

The land of the players must leave room for it in the middle. I have read it, not played it: generate the map and look.

---

### 38

> **They ask:** This map lacks wolves. What do I paste, and where?
>
> > *[Map of 5,637 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- Wolves: 4 for every player in the game, 30 to 40 tiles away.

```rms
create_object WOLF {
  number_of_objects 4
  set_scaling_to_player_number
  set_gaia_object_only
  min_distance_to_players 30
  max_distance_to_players 40
}
```

The distance keeps them off the first villagers. I have read it, not played it: generate the map and look.

---

### 39

> **They ask:** I want cliffs on this map. Send me the complete script, please.
>
> > *[Map of 5,485 characters, whole in the lesson itself.]*

**Vitruvius:** Your map has no `<CLIFF_GENERATION>` section yet, so it comes with its heading, before `<TERRAIN_GENERATION>`.

Between 28 and 30 cliffs.

The whole map, from its first line to its last:

> *[Map of 5,922 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 40

> **They ask:** Add the start of the players to this map and give me the whole file back.
>
> > *[Map of 4,878 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- Town Center: one for each player, on the very spot where the player begins.
- Villagers: as many as the civilization should have (no number is written), for each player, 6 to 7 tiles away.
- The scout: 1 for each player, 8 to 9 tiles away.

The whole map, from its first line to its last:

> *[Map of 5,267 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 41

> **They ask:** I want sheep for each player on this map. Send me the complete script, please.
>
> > *[Map of 5,013 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- Sheep: 4 for each player, 9 to 11 tiles away.
- Sheep: 2 for each player, 13 to 19 tiles away.

The whole map, from its first line to its last:

> *[Map of 5,389 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 42

> **They ask:** Give each player deer and boar.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object DEER {
  number_of_objects 4
  group_placement_radius 3
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 18
  max_distance_to_players 21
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

- Deer: 4 for each player, 18 to 21 tiles away.
- Boar: 1 for each player, 16 to 21 tiles away.
- Boar: 1 for each player, 16 to 22 tiles away.

Keep the beasts out of each other's way by the order: what stands first takes its place first. This piece comes from the real map SYNC_Golden_Hill.

---

### 43

> **They ask:** My map has water and no fish. Write some.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object SHORE_FISH {
  number_of_objects 40
  set_scaling_to_map_size
  set_gaia_object_only
  temp_min_distance_group_placement 3
  min_distance_group_placement 3
}

create_object DORADO {
  number_of_objects 25
  set_scaling_to_map_size
  set_gaia_object_only
  temp_min_distance_group_placement 5
  min_distance_group_placement 3
  terrain_to_place_on MED_WATER
}
```

- `SHORE_FISH`: 40 before scaling, and the number grows with the size of the map, and 3 tiles between the groups.
- `DORADO`: 25 before scaling, and the number grows with the size of the map, and 5 tiles between the groups.

It needs water on the map, or nothing is placed. This piece comes from the real map SYNC_Golden_Hill.

---

### 44

> **They ask:** Place relics far from the towns and from each other. One I can paste as it is.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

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

- Relics: 5 groups of 1, at least 25 tiles from the players.

Relics belong to nobody, so no player line is needed. This piece comes from the real map WiC_Golden_Hill.

---

### 45

> **They ask:** Add ways through the woods to this map and give me the whole file back.
>
> > *[Map of 4,711 characters, whole in the lesson itself.]*

**Vitruvius:** Your map has no `<CONNECTION_GENERATION>` section yet, so it comes with its heading, before `<OBJECTS_GENERATION>`.

Wherever the way meets a wood, the trees give place to open ground.

The whole map, from its first line to its last:

> *[Map of 4,810 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 46

> **They ask:** How do I place the start of every player?

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object TOWN_CENTER {
  max_distance_to_players 0
  set_place_for_every_player
}

create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 5
  max_distance_to_players 7
  set_circular_placement
  min_distance_group_placement 1
}

create_object SCOUT {
  set_place_for_every_player
  min_distance_to_players 5
  max_distance_to_players 7
  set_circular_placement
  min_distance_group_placement 1
}
```

- Town Center: one for each player, on the very spot where the player begins.
- Villagers: as many as the civilization should have (no number is written), for each player, 5 to 7 tiles away.
- The scout: one for each player, 5 to 7 tiles away.

The players need a land of their own, `create_player_lands`, or nobody is placed. This piece comes from the real map ZN@BF_Rivers.

---

### 47

> **They ask:** This map lacks hills. What do I paste, and where?
>
> > *[Map of 5,215 characters, whole in the lesson itself.]*

**Vitruvius:** Your map has no `<ELEVATION_GENERATION>` section yet, so it comes with its heading, before `<TERRAIN_GENERATION>`.

- Hills up to 2 high, in 24 groups, on GRASS only.

```rms
<ELEVATION_GENERATION>
create_elevation 2 {
  base_terrain GRASS
  number_of_tiles 1250
  number_of_clumps 24
  set_scale_by_groups
}
```

Hills see only the grounds laid in `<LAND_GENERATION>`, for the forests come later. I have read it, not played it: generate the map and look.

---

### 48

> **They ask:** I want extra gold and stone out in the field, more on larger maps. Something from a real map, please.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object GOLD {
  number_of_objects 3
  number_of_groups 2
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 45
  set_scaling_to_map_size
  temp_min_distance_group_placement 18
  min_distance_group_placement 12
}

create_object STONE {
  number_of_objects 3
  number_of_groups 1
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 45
  set_scaling_to_map_size
  temp_min_distance_group_placement 20
  min_distance_group_placement 12
}
```

- Gold: 2 groups of 3 before scaling, and the number grows with the size of the map, at least 45 tiles from the players, and 18 tiles between the groups.
- Stone: 3 before scaling, and the number grows with the size of the map, at least 45 tiles from the players, and 20 tiles between the groups.

The least distance to the players keeps this gold out of the towns, so it must be fought for. This piece comes from the real map SYNC_Ghost_Lake.

---

### 49

> **They ask:** Write the home resources: gold, stone, berries, the same for everyone. One I can paste as it is.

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
  number_of_objects 4
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 13
  max_distance_to_players 16
  min_distance_group_placement 9
  max_distance_to_other_zones 7
}

create_object GOLD {
  number_of_objects 3
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 19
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
  min_distance_group_placement 9
  max_distance_to_other_zones 7
}
```

- Berries: 6 for each player, 11 to 12 tiles away.
- Gold: 4 for each player, 13 to 16 tiles away.
- Gold: 3 for each player, 14 to 19 tiles away.
- Stone: 5 for each player, 14 to 19 tiles away.

`set_gaia_object_only` must stand beside `set_place_for_every_player`, for no player owns a mine. This piece comes from the real map SYNC_Golden_Hill.

---

### 50

> **They ask:** Write straggler trees.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object OAKTREE {
  number_of_objects 20
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 8
}

create_object OAKTREE {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 5
  min_distance_group_placement 2
}

create_object OAKTREE {
  number_of_objects 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
  min_distance_group_placement 2
}
```

- `OAKTREE`: 20 before scaling, and the number grows with the size of the map, at least 8 tiles from the players.
- `OAKTREE`: 2 for each player, 4 to 5 tiles away.
- `OAKTREE`: 3 for each player, 6 to 8 tiles away.

Place them after the mines, so that they do not take the best ground. This piece comes from the real map WiC_Team Islands_v3(MR).

---

### 51

> **They ask:** Write the home resources: gold, stone, berries, the same for everyone. Another version than the usual one.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object FORAGE {
  number_of_objects 6
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 14
  min_distance_group_placement 4
  max_distance_to_other_zones 3
}

create_object GOLD {
  number_of_objects 7
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 11
  max_distance_to_players 15
  min_distance_group_placement 4
  max_distance_to_other_zones 3
}

create_object STONE {
  number_of_objects 5
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 17
  min_distance_group_placement 4
  max_distance_to_other_zones 3
}
```

- Berries: 6 for each player, 10 to 14 tiles away.
- Gold: 7 for each player, 11 to 15 tiles away.
- Stone: 5 for each player, 12 to 17 tiles away.

`set_gaia_object_only` must stand beside `set_place_for_every_player`, for no player owns a mine. This piece comes from the real map SYNC_Migration.

---

### 52

> **They ask:** I need fair gold, stone and berries near every town.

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
  number_of_objects 8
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
  number_of_objects 5
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 20
  max_distance_to_players 26
  min_distance_group_placement 8
  max_distance_to_other_zones 7
}

create_object GOLD {
  number_of_objects 4
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 26
  max_distance_to_players 32
  min_distance_group_placement 8
  max_distance_to_other_zones 6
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
  number_of_objects 5
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 20
  max_distance_to_players 27
  min_distance_group_placement 8
  max_distance_to_other_zones 7
}
```

- Berries: 6 for each player, 11 to 12 tiles away.
- Gold: 8 for each player, 13 to 16 tiles away.
- Gold: 5 for each player, 20 to 26 tiles away.
- Gold: 4 for each player, 26 to 32 tiles away.
- Stone: 5 for each player, 14 to 19 tiles away.
- Stone: 5 for each player, 20 to 27 tiles away.

`set_gaia_object_only` must stand beside `set_place_for_every_player`, for no player owns a mine. This piece comes from the real map SYNC_Microphone.

---

### 53

> **They ask:** Give each player deer and boar. One I can paste as it is.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object DEER {
  number_of_objects 4
  group_placement_radius 3
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 20
}

create_object BOAR {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 13
  max_distance_to_players 15
}
```

- Deer: 4 for each player, 14 to 20 tiles away.
- Boar: 2 for each player, 13 to 15 tiles away.

Keep the beasts out of each other's way by the order: what stands first takes its place first. This piece comes from the real map WiC_Ancient Lake_v4.

---

### 54

> **They ask:** I want the start of the players on this map. Send me the complete script, please.
>
> > *[Map of 5,071 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- Town Center: one for each player, on the very spot where the player begins.
- Villagers: as many as the civilization should have (no number is written), for each player, 6 to 7 tiles away.
- The scout: 1 for each player, 8 to 9 tiles away.

The whole map, from its first line to its last:

> *[Map of 5,526 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 55

> **They ask:** Put deep fish and shore fish into the sea. And tell me what the numbers do.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object TUNA {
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

- `TUNA`: 15 before scaling, and the number grows with the size of the map.
- `SNAPPER`: 10 before scaling, and the number grows with the size of the map.
- `SHORE_FISH`: 25 before scaling, and the number grows with the size of the map.
- `MARLIN1`: 5 groups of 1 before scaling, and the number grows with the size of the map.
- `MARLIN2`: 5 groups of 1 before scaling, and the number grows with the size of the map.

It needs water on the map, or nothing is placed. This piece comes from the real map real_world_nippon.

---

### 56

> **They ask:** Make my map fit for Regicide.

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
  max_distance_to_players 12
}
endif
```

- Villagers: 7 for each player, 6 tiles away.
- The king: one for each player, 6 tiles away.
- The castle: one for each player, 10 to 12 tiles away.

With `if REGICIDE` around it, other games do not notice it. This piece comes from the real map ATACAMA.

---

### 57

> **They ask:** How do I place the start of every player? Another version than the usual one.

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
  max_distance_to_players 7
}

create_object SCOUT {
  number_of_objects 1
  set_place_for_every_player
  min_distance_to_players 8
  max_distance_to_players 9
}
```

- Town Center: one for each player, on the very spot where the player begins.
- Villagers: as many as the civilization should have (no number is written), for each player, 6 to 7 tiles away.
- The scout: 1 for each player, 8 to 9 tiles away.

The players need a land of their own, `create_player_lands`, or nobody is placed. This piece comes from the real map SYNC_Arabia.

---

### 58

> **They ask:** Add single trees to this map and give me the whole file back.
>
> > *[Map of 6,029 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- `OAKTREE`: 30 before scaling, and the number grows with the size of the map, at least 8 tiles from the players.

The whole map, from its first line to its last:

> *[Map of 6,156 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 59

> **They ask:** Add single trees to this map and give me the whole file back.
>
> > *[Map of 5,126 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, at the end of the file.

- `PINE_FOREST_TREE`: 2 for each player, 4 to 5 tiles away.
- `PINE_FOREST_TREE`: 3 for each player, 6 to 8 tiles away.

The whole map, from its first line to its last:

> *[Map of 5,524 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 60

> **They ask:** Make sure that everybody can reach everybody on foot.

**Vitruvius:** Under `<CONNECTION_GENERATION>`:

```rms
create_connect_all_players_land {
  replace_terrain JUNGLE LEAVES
  terrain_cost JUNGLE 4294967296
  terrain_cost GRASS2 0
  terrain_size JUNGLE 3 0
}
```

Wherever the way meets a wood, the trees give place to open ground.

Each kind of forest on your map wants a line of its own here. This piece comes from the real map ZN@DesertOases.

---

### 61

> **They ask:** Give me the block that sets up each player: Town Center, villagers and scout. Another version than the usual one.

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
  min_distance_to_players 5
  max_distance_to_players 5
}

create_object SCOUT {
  number_of_objects 1
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
}
```

- Town Center: one for each player, on the very spot where the player begins.
- Villagers: as many as the civilization should have (no number is written), for each player, 5 tiles away.
- The scout: 1 for each player, 6 to 8 tiles away.

The players need a land of their own, `create_player_lands`, or nobody is placed. This piece comes from the real map ES@Shipwreck_v2.

---

### 62

> **They ask:** Put one central land on the map, at the same distance from all. One I can paste as it is.

**Vitruvius:** Under `<LAND_GENERATION>`:

```rms
create_land {
  terrain_type PALM_DESERT
  land_percent 100
  base_size 1
  top_border 38
  right_border 38
  left_border 38
  bottom_border 38
  border_fuzziness 100
  land_position 50 50
  zone 2
  land_id 2
  other_zone_avoidance_distance 2
}
```

The land begins on the exact middle, `land_position 50 50`, and is made of `PALM_DESERT`.

The land of the players must leave room for it in the middle. This piece comes from the real map ZN@HiddenLake.

---

### 63

> **They ask:** Put one central land on the map, at the same distance from all. And tell me what the numbers do.

**Vitruvius:** Under `<LAND_GENERATION>`:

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

The land begins on the exact middle, `land_position 50 50`, and is made of `GRASS2`.

The land of the players must leave room for it in the middle. This piece comes from the real map ZN@RingNomad.

---

### 64

> **They ask:** Add the start of the players to this map. Only the new part, and tell me where it goes.
>
> > *[Map of 5,308 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- Town Center: one for each player, on the very spot where the player begins.
- The scout: one for each player, 7 to 9 tiles away.
- Villagers: as many as the civilization should have (no number is written), for each player, 6 tiles away.

```rms
create_object TOWN_CENTER {
  set_place_for_every_player
  min_distance_to_players 0
  max_distance_to_players 0
}

create_object SCOUT {
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}

create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 6
}
```

The players need a land of their own, `create_player_lands`, or nobody is placed. I have read it, not played it: generate the map and look.

---

### 65

> **They ask:** Each player needs sheep at the start. Write it.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object SHEEP {
  number_of_objects 4
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 11
  terrain_to_place_on DIRT
}

create_object SHEEP {
  number_of_objects 2
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 30
  terrain_to_place_on DIRT
}

create_object SHEEP {
  number_of_objects 2
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 30
  terrain_to_place_on DIRT
}
```

- Sheep: 4 for each player, 9 to 11 tiles away.
- Sheep: 2 for each player, 12 to 30 tiles away.
- Sheep: 2 for each player, 12 to 30 tiles away.

Nearer sheep are found at once, farther ones must be scouted. This piece comes from the real map SY_Accessible_Oasis.

---

### 66

> **They ask:** Add cliffs to this map and give me the whole file back.
>
> > *[Map of 5,372 characters, whole in the lesson itself.]*

**Vitruvius:** Your map has no `<CLIFF_GENERATION>` section yet, so it comes with its heading, before `<TERRAIN_GENERATION>`.

Between 5 and 10 cliffs.

The whole map, from its first line to its last:

> *[Map of 5,560 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 67

> **They ask:** Where and how do I put a land in the middle into this map?
>
> > *[Map of 5,565 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<LAND_GENERATION>`, before `<TERRAIN_GENERATION>`.

The land begins on the exact middle, `land_position 50 50`, and is made of `DIRT`.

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

The land of the players must leave room for it in the middle. I have read it, not played it: generate the map and look.

---

### 68

> **They ask:** Make sure that everybody can reach everybody on foot. One I can paste as it is.

**Vitruvius:** Under `<CONNECTION_GENERATION>`:

```rms
create_connect_all_lands {
  replace_terrain FOREST GRASS
  terrain_cost FOREST 7
  terrain_size FOREST 4 1
}
```

Wherever the way meets a wood, the trees give place to open ground.

Each kind of forest on your map wants a line of its own here. This piece comes from the real map FAKESAFETY.

---

### 69

> **They ask:** Give me the block that sets up each player: Town Center, villagers and scout. Keep it short.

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
  min_distance_to_players 5
  max_distance_to_players 5
}

create_object SCOUT {
  number_of_objects 1
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}
```

- Town Center: one for each player, on the very spot where the player begins.
- Villagers: as many as the civilization should have (no number is written), for each player, 5 tiles away.
- The scout: 1 for each player, 7 to 9 tiles away.

The players need a land of their own, `create_player_lands`, or nobody is placed. This piece comes from the real map ES@ParadiseIsland_v2.

---

### 70

> **They ask:** Where and how do I put sheep for each player into this map?
>
> > *[Map of 4,865 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, at the end of the file.

- Sheep: 4 for each player, 8 tiles away.
- Sheep: 2 groups of 2 for each player, 20 to 24 tiles away.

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
  min_distance_to_players 20
  max_distance_to_players 24
}
```

Nearer sheep are found at once, farther ones must be scouted. I have read it, not played it: generate the map and look.

---

### 71

> **They ask:** The land is flat as a table. Give me hills. Something from a real map, please.

**Vitruvius:** Under `<ELEVATION_GENERATION>`:

```rms
create_elevation 2 {
  base_terrain GRASS3
  number_of_tiles 1250
  number_of_clumps 24
  set_scale_by_groups
}
```

- Hills up to 2 high, in 24 groups, on GRASS3 only.

Hills see only the grounds laid in `<LAND_GENERATION>`, for the forests come later. This piece comes from the real map CROP_CIRCLES.

---

### 72

> **They ask:** Make my map fit for Regicide. Keep it short.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
if REGICIDE
create_object KING {
  set_place_for_every_player
  min_distance_to_players 4
  find_closest
}

create_object CASTLE {
  set_place_for_every_player
  min_distance_to_players 8
  max_distance_to_players 16
  find_closest
}
endif
```

- The king: one for each player, at least 4 tiles from the players.
- The castle: one for each player, 8 to 16 tiles away.

With `if REGICIDE` around it, other games do not notice it. This piece comes from the real map Great Plains.

---

### 73

> **They ask:** I want extra gold and stone out in the field, more on larger maps. Another version than the usual one.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object GOLD {
  number_of_groups 100
  number_of_objects 4
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 18
  temp_min_distance_group_placement 35
  min_distance_group_placement 3
}

create_object STONE {
  number_of_groups 100
  number_of_objects 3
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 18
  temp_min_distance_group_placement 35
  min_distance_group_placement 3
}
```

- Gold: 100 groups of 4, at least 18 tiles from the players, and 35 tiles between the groups.
- Stone: 100 groups of 3, at least 18 tiles from the players, and 35 tiles between the groups.

The least distance to the players keeps this gold out of the towns, so it must be fought for. This piece comes from the real map POPPYFIELD.

---

[Next page](pieces_v1_02.md)
