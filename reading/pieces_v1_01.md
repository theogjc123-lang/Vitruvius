# Map pieces, and how to fit them into a map, page 1 of 3

### 1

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

### 2

> **They ask:** My map has water and no fish. Write some.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object SHORE_FISH {
  number_of_objects 25
  set_scaling_to_map_size
  min_distance_group_placement 5
  set_gaia_object_only
}

create_object DORADO {
  number_of_objects 19
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 5
  min_distance_group_placement 4
}

create_object MARLIN2 {
  number_of_objects 6
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 10
  max_distance_to_other_zones 7
}
```

- `SHORE_FISH`: 25 before scaling, and the number grows with the size of the map.
- `DORADO`: 19 before scaling, and the number grows with the size of the map.
- `MARLIN2`: 6 before scaling, and the number grows with the size of the map.

It needs water on the map, or nothing is placed. This piece comes from the real map WiC_Map_Pack_v4.

---

### 3

> **They ask:** Write straggler trees. Something from a real map, please.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object PALMTREE {
  number_of_objects 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 5
  min_distance_group_placement 2
}

create_object PALMTREE {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
  min_distance_group_placement 2
}
```

- `PALMTREE`: 3 for each player, 4 to 5 tiles away.
- `PALMTREE`: 2 for each player, 6 to 8 tiles away.

Place them after the mines, so that they do not take the best ground. This piece comes from the real map SYNC_Valley.

---

### 4

> **They ask:** Add sheep for each player to this map. Only the new part, and tell me where it goes.
>
> > *[Map of 4,990 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- Sheep: 4 for each player, 9 to 11 tiles away.
- Sheep: 2 groups of 2 for each player, 14 to 30 tiles away.

```rms
create_object SHEEP {
  number_of_objects 4
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 11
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

Nearer sheep are found at once, farther ones must be scouted. I have read it, not played it: generate the map and look.

---

### 5

> **They ask:** Where and how do I put sheep for each player into this map?
>
> > *[Map of 5,013 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- Sheep: 3 for each player, 9 to 11 tiles away.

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

Nearer sheep are found at once, farther ones must be scouted. I have read it, not played it: generate the map and look.

---

### 6

> **They ask:** Add single trees to this map. Only the new part, and tell me where it goes.
>
> > *[Map of 5,037 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- `PALMTREE`: 2 for each player, 4 to 5 tiles away.
- `OAKTREE`: 3 for each player, 6 to 8 tiles away.

```rms
create_object PALMTREE {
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

Place them after the mines, so that they do not take the best ground. I have read it, not played it: generate the map and look.

---

### 7

> **They ask:** Write a hills section.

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

Hills see only the grounds laid in `<LAND_GENERATION>`, for the forests come later. This piece comes from the real map GigaRandom(Standard).

---

### 8

> **They ask:** Write straggler trees. And tell me what the numbers do.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object OAK_FOREST_TREE {
  number_of_objects 100
  set_gaia_object_only
  set_scaling_to_map_size
  temp_min_distance_group_placement 3
}
```

- `OAK_FOREST_TREE`: 100 before scaling, and the number grows with the size of the map, and 3 tiles between the groups.

Place them after the mines, so that they do not take the best ground. This piece comes from the real map WiC Contest Map Pack v1.0.

---

### 9

> **They ask:** Give each player deer and boar. Another version than the usual one.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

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
  set_place_for_every_player
  set_gaia_object_only
  set_loose_grouping
  min_distance_to_players 18
  max_distance_to_players 24
}
```

- Boar: 2 for each player, 16 to 22 tiles away.
- Deer: 4 for each player, 18 to 24 tiles away.

Keep the beasts out of each other's way by the order: what stands first takes its place first. This piece comes from the real map CM_Atoll.

---

### 10

> **They ask:** Each player needs sheep at the start. Write it. Something from a real map, please.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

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

- Sheep: 2 groups of 2 for each player, 10 to 20 tiles away.

Nearer sheep are found at once, farther ones must be scouted. This piece comes from the real map GigaRandom(Standard).

---

### 11

> **They ask:** Write straggler trees. One I can paste as it is.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object JUNGLETREE {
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
```

- `JUNGLETREE`: 2 for each player, 4 to 5 tiles away.
- `PALMTREE`: 3 for each player, 6 to 8 tiles away.

Place them after the mines, so that they do not take the best ground. This piece comes from the real map AP_Agricultural(MR).

---

### 12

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
  min_distance_to_players 7
  max_distance_to_players 10
  set_circular_placement
  min_distance_group_placement 2
}
endif
```

- The king: one for each player, at least 6 tiles from the players.
- Villagers: 7 for each player, 6 to 8 tiles away.
- The castle: one for each player, 7 to 10 tiles away.

With `if REGICIDE` around it, other games do not notice it. This piece comes from the real map ZN@BF_Rivers.

---

### 13

> **They ask:** Add a land in the middle to this map and give me the whole file back.
>
> > *[Map of 5,828 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<LAND_GENERATION>`, before `<TERRAIN_GENERATION>`.

The land begins on the exact middle, `land_position 50 50`, and is made of `SHALLOWS`.

The whole map, from its first line to its last:

> *[Map of 6,029 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 14

> **They ask:** Add gold, stone and berries for each player to this map and give me the whole file back.
>
> > *[Map of 3,929 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- Gold: 7 for each player, 12 to 16 tiles away.
- Gold: 4 for each player, 18 to 26 tiles away.
- Gold: 4 for each player, 18 to 26 tiles away.
- Stone: 5 for each player, 14 to 18 tiles away.
- Stone: 4 for each player, 20 to 26 tiles away.
- Berries: 6 for each player, 10 to 12 tiles away.

The whole map, from its first line to its last:

> *[Map of 5,515 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 15

> **They ask:** My forests wall the players in. Cut ways through them. One I can paste as it is.

**Vitruvius:** Under `<CONNECTION_GENERATION>`:

```rms
create_connect_all_lands {
  replace_terrain JUNGLE GRASS2
  terrain_size JUNGLE 2 0
  terrain_cost JUNGLE 3
}
```

Wherever the way meets a wood, the trees give place to open ground.

Each kind of forest on your map wants a line of its own here. This piece comes from the real map GigaRandom(Standard).

---

### 16

> **They ask:** I need fair gold, stone and berries near every town. Something from a real map, please.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object FORAGE {
  number_of_objects 6
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 17
  min_distance_group_placement 6
}

create_object FORAGE {
  number_of_objects 6
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 17
  min_distance_group_placement 6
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
  min_distance_to_players 26
  max_distance_to_players 32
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
```

- Berries: 6 for each player, 12 to 17 tiles away.
- Berries: 6 for each player, 12 to 17 tiles away.
- Gold: 7 for each player, 13 to 16 tiles away.
- Gold: 4 for each player, 19 to 26 tiles away.
- Gold: 4 for each player, 26 to 32 tiles away.
- Stone: 5 for each player, 14 to 19 tiles away.

`set_gaia_object_only` must stand beside `set_place_for_every_player`, for no player owns a mine. This piece comes from the real map SYNC_Yucatan.

---

### 17

> **They ask:** Add cliffs to this map. Only the new part, and tell me where it goes.
>
> > *[Map of 5,216 characters, whole in the lesson itself.]*

**Vitruvius:** Your map has no `<CLIFF_GENERATION>` section yet, so it comes with its heading, before `<TERRAIN_GENERATION>`.

Between 30 and 45 cliffs.

```rms
<CLIFF_GENERATION>
min_number_of_cliffs 30
max_number_of_cliffs 45
min_length_of_cliff 4
max_length_of_cliff 9
min_distance_cliffs 6
```

The section stands between the hills and the terrains. I have read it, not played it: generate the map and look.

---

### 18

> **They ask:** I want some cliffs. And tell me what the numbers do.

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

### 19

> **They ask:** Where and how do I put the start of the players into this map?
>
> > *[Map of 4,350 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- Town Center: one for each player, on the very spot where the player begins.
- Villagers: as many as the civilization should have, for no number is written for each player, 3 to 5 tiles away.
- The scout: 1 for each player, 3 to 5 tiles away.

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

The players need a land of their own, `create_player_lands`, or nobody is placed. I have read it, not played it: generate the map and look.

---

### 20

> **They ask:** Add gold, stone and berries for each player to this map and give me the whole file back.
>
> > *[Map of 3,343 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- Gold: 7 for each player, 12 to 16 tiles away.
- Gold: 4 for each player, 18 to 26 tiles away.
- Gold: 4 for each player, 25 to 35 tiles away.
- Stone: 5 for each player, 14 to 18 tiles away.
- Stone: 4 for each player, 20 to 26 tiles away.
- Berries: 6 for each player, 10 to 12 tiles away.

The whole map, from its first line to its last:

> *[Map of 4,929 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 21

> **They ask:** Give me a relic block. Keep it short.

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

### 22

> **They ask:** Give me a relic block.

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

### 23

> **They ask:** I want fish on this map. Send me the complete script, please.
>
> > *[Map of 4,468 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- `SALMON`: 25 before scaling, and the number grows with the size of the map.
- `SHORE_FISH`: 25 before scaling, and the number grows with the size of the map.

The whole map, from its first line to its last:

> *[Map of 4,733 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 24

> **They ask:** This map lacks hills. What do I paste, and where?
>
> > *[Map of 5,216 characters, whole in the lesson itself.]*

**Vitruvius:** Your map has no `<ELEVATION_GENERATION>` section yet, so it comes with its heading, before `<TERRAIN_GENERATION>`.

- Hills up to 1 high, in 32 groups, on GRASS only.

```rms
<ELEVATION_GENERATION>
create_elevation 1 {
  base_terrain GRASS
  number_of_tiles 1250
  number_of_clumps 32
  set_scale_by_groups
}
```

Hills see only the grounds laid in `<LAND_GENERATION>`, for the forests come later. I have read it, not played it: generate the map and look.

---

### 25

> **They ask:** My forests wall the players in. Cut ways through them.

**Vitruvius:** Under `<CONNECTION_GENERATION>`:

```rms
create_connect_all_lands {
  replace_terrain FOREST GRASS
  terrain_cost FOREST 2
  terrain_size FOREST 5 1
}
```

Wherever the way meets a wood, the trees give place to open ground.

Each kind of forest on your map wants a line of its own here. This piece comes from the real map AP_Agricultural(MR).

---

### 26

> **They ask:** Add fords through the water to this map and give me the whole file back.
>
> > *[Map of 5,564 characters, whole in the lesson itself.]*

**Vitruvius:** Your map has no `<CONNECTION_GENERATION>` section yet, so it comes with its heading, before `<OBJECTS_GENERATION>`.

Where the way crosses water, the water turns to shallows, and units walk through. It joins the lands of each team.

The whole map, from its first line to its last:

> *[Map of 6,069 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 27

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
  min_distance_group_placement 12
  terrain_to_place_on GRASS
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
  min_distance_group_placement 12
  terrain_to_place_on GRASS
}
```

- Gold: 2 groups of 3 before scaling, and the number grows with the size of the map, at least 40 tiles from the players, and 20 tiles between the groups.
- Stone: 3 before scaling, and the number grows with the size of the map, at least 40 tiles from the players, and 20 tiles between the groups.

The least distance to the players keeps this gold out of the towns, so it must be fought for. This piece comes from the real map SYNC_Hideout.

---

### 28

> **They ask:** Add fish to this map. Only the new part, and tell me where it goes.
>
> > *[Map of 4,864 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, at the end of the file.

- `DORADO`: 15 before scaling, and the number grows with the size of the map.
- `SNAPPER`: 10 before scaling, and the number grows with the size of the map.
- `SHORE_FISH`: 25 before scaling, and the number grows with the size of the map.
- `MARLIN1`: 5 groups of 1 before scaling, and the number grows with the size of the map.
- `MARLIN2`: 5 groups of 1 before scaling, and the number grows with the size of the map.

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

It needs water on the map, or nothing is placed. I have read it, not played it: generate the map and look.

---

### 29

> **They ask:** Give each player deer and boar. And tell me what the numbers do.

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

- Deer: 4 for each player, 14 to 30 tiles away.
- Boar: 1 for each player, 16 to 22 tiles away.

Keep the beasts out of each other's way by the order: what stands first takes its place first. This piece comes from the real map WiC_Caribbean_v4.

---

### 30

> **They ask:** Which block gives every player some hunt? Another version than the usual one.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object DEER {
  number_of_objects 4
  group_placement_radius 3
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 30
}

create_object BOAR {
  number_of_objects 1
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 16
  max_distance_to_players 20
}

create_object BOAR {
  number_of_objects 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 16
  max_distance_to_players 20
}
```

- Deer: 4 for each player, 14 to 30 tiles away.
- Boar: 1 for each player, 16 to 20 tiles away.
- Boar: 1 for each player, 16 to 20 tiles away.

Keep the beasts out of each other's way by the order: what stands first takes its place first. This piece comes from the real map CM_Atoll.

---

### 31

> **They ask:** I want extra gold and stone out in the field, more on larger maps. And tell me what the numbers do.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object GOLD {
  number_of_objects 4
  number_of_groups 2
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_scaling_to_player_number
  min_distance_to_players 20
  set_circular_placement
  min_distance_group_placement 2
  temp_min_distance_group_placement 20
}

create_object STONE {
  number_of_objects 3
  number_of_groups 2
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_scaling_to_player_number
  min_distance_to_players 20
  set_circular_placement
  min_distance_group_placement 2
  temp_min_distance_group_placement 20
}
```

- Gold: 2 groups of 4 for every player in the game, at least 20 tiles from the players, and 20 tiles between the groups.
- Stone: 2 groups of 3 for every player in the game, at least 20 tiles from the players, and 20 tiles between the groups.

The least distance to the players keeps this gold out of the towns, so it must be fought for. This piece comes from the real map ZN@KingOfTheHole.

---

### 32

> **They ask:** Each player needs sheep at the start. Write it.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object SHEEP {
  number_of_objects 4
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
  min_distance_to_players 14
  max_distance_to_players 30
}
```

- Sheep: 4 for each player, 10 to 12 tiles away.
- Sheep: 2 groups of 2 for each player, 14 to 30 tiles away.

Nearer sheep are found at once, farther ones must be scouted. This piece comes from the real map CM_Atoll.

---

### 33

> **They ask:** I want some cliffs. Something from a real map, please.

**Vitruvius:** Under `<CLIFF_GENERATION>`:

```rms
  if THEME_AFRICAN
    cliff_type CT_DESERT
  elseif THEME_EASTERN
    cliff_type CT_DESERT
  endif
  if ENABLE_CLIFFS
    if TINY_MAP
      min_number_of_cliffs 2867
      max_number_of_cliffs 2867
    elseif SMALL_MAP
      min_number_of_cliffs 4301
      max_number_of_cliffs 4301
    elseif MEDIUM_MAP
      min_number_of_cliffs 5734
      max_number_of_cliffs 5734
    elseif LARGE_MAP
      min_number_of_cliffs 8192
      max_number_of_cliffs 8192
    elseif HUGE_MAP
      min_number_of_cliffs 9830
      max_number_of_cliffs 9830
    elseif GIGANTIC_MAP
      min_number_of_cliffs 11878
      max_number_of_cliffs 11878
    elseif LUDIKRIS_MAP
      min_number_of_cliffs 47104
      max_number_of_cliffs 47104
    endif
    min_length_of_cliff 1
    max_length_of_cliff 4
    cliff_curliness 80
    min_distance_cliffs 0
  else
    min_number_of_cliffs 0
    max_number_of_cliffs 0
  endif
```

Between 0 and 0 cliffs.

The section stands between the hills and the terrains. This piece comes from the real map Cliffbound.

---

### 34

> **They ask:** Give me a relic block. One I can paste as it is.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object RELIC {
  number_of_objects 1
  number_of_groups 5
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_group_placement 4
  temp_min_distance_group_placement 60
  terrain_to_place_on GRASS2
  min_distance_to_players 16
}
```

- Relics: 5 groups of 1 before scaling, and the number grows with the size of the map, at least 16 tiles from the players, and 60 tiles between the groups.

Relics belong to nobody, so no player line is needed. This piece comes from the real map CM_Hunger Games.

---

### 35

> **They ask:** I want a piece of land of its own in the exact middle.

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

### 36

> **They ask:** Where and how do I put deer and boar for each player into this map?
>
> > *[Map of 4,809 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- Deer: 6 for each player, 14 to 30 tiles away.
- Boar: 1 for each player, 16 to 22 tiles away.
- Boar: 1 for each player, 16 to 22 tiles away.

```rms
create_object DEER {
  number_of_objects 6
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

### 37

> **They ask:** I want single trees here and there, some near the towns. And tell me what the numbers do.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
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

create_object SNOWPINETREE {
  number_of_objects 18
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 8
}
```

- `SNOWPINETREE`: 2 for each player, 4 to 5 tiles away.
- `SNOWPINETREE`: 3 for each player, 6 to 8 tiles away.
- `SNOWPINETREE`: 18 before scaling, and the number grows with the size of the map, at least 8 tiles from the players.

Place them after the mines, so that they do not take the best ground. This piece comes from the real map WiC Contest Map Pack v1.0.

---

### 38

> **They ask:** The land is flat as a table. Give me hills. And tell me what the numbers do.

**Vitruvius:** Under `<ELEVATION_GENERATION>`:

```rms
create_elevation 2 {
  base_terrain DIRT
  number_of_tiles 1250
  number_of_clumps 32
  set_scale_by_groups
}
```

- Hills up to 2 high, in 32 groups, on DIRT only.

Hills see only the grounds laid in `<LAND_GENERATION>`, for the forests come later. This piece comes from the real map GigaRandom(Standard).

---

### 39

> **They ask:** How do I place the start of every player?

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
  number_of_objects 2
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}
```

- Town Center: one for each player, on the very spot where the player begins.
- Villagers: as many as the civilization should have, for no number is written for each player, 6 tiles away.
- The scout: 2 for each player, 7 to 9 tiles away.

The players need a land of their own, `create_player_lands`, or nobody is placed. This piece comes from the real map WiC Contest Map Pack v1.0.

---

### 40

> **They ask:** Place relics far from the towns and from each other.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object RELIC {
  number_of_objects 1
  set_gaia_object_only
  min_distance_group_placement 2
  min_distance_to_players 36
}
```

- Relics: 1, at least 36 tiles from the players.

Relics belong to nobody, so no player line is needed. This piece comes from the real map AfricanClearing.

---

### 41

> **They ask:** Put deep fish and shore fish into the sea. Something from a real map, please.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object DORADO {
  number_of_objects 22
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 5
  min_distance_group_placement 4
}

create_object MARLIN2 {
  number_of_objects 6
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 10
  max_distance_to_other_zones 7
}

create_object SHORE_FISH {
  number_of_objects 25
  set_scaling_to_map_size
  min_distance_group_placement 5
  set_gaia_object_only
}
```

- `DORADO`: 22 before scaling, and the number grows with the size of the map.
- `MARLIN2`: 6 before scaling, and the number grows with the size of the map.
- `SHORE_FISH`: 25 before scaling, and the number grows with the size of the map.

It needs water on the map, or nothing is placed. This piece comes from the real map GigaRandom(Standard).

---

### 42

> **They ask:** I need fair gold, stone and berries near every town. Another version than the usual one.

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
  min_distance_group_placement 6
}

create_object GOLD {
  number_of_objects 8
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 16
  min_distance_group_placement 9
  max_distance_to_other_zones 7
}

create_object GOLD {
  number_of_objects 5
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 17
  max_distance_to_players 27
  min_distance_group_placement 9
  max_distance_to_other_zones 7
}

create_object GOLD {
  number_of_objects 5
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 23
  max_distance_to_players 32
  min_distance_group_placement 10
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
  min_distance_group_placement 9
  max_distance_to_other_zones 7
}

create_object STONE {
  number_of_objects 5
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 19
  max_distance_to_players 28
  min_distance_group_placement 10
  max_distance_to_other_zones 7
}
```

- Berries: 6 for each player, 10 to 12 tiles away.
- Gold: 8 for each player, 12 to 16 tiles away.
- Gold: 5 for each player, 17 to 27 tiles away.
- Gold: 5 for each player, 23 to 32 tiles away.
- Stone: 5 for each player, 14 to 18 tiles away.
- Stone: 5 for each player, 19 to 28 tiles away.

`set_gaia_object_only` must stand beside `set_place_for_every_player`, for no player owns a mine. This piece comes from the real map SYNC_Arena.

---

### 43

> **They ask:** I need fair gold, stone and berries near every town.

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
```

- Berries: 6 for each player, 10 to 12 tiles away.
- Gold: 7 for each player, 12 to 16 tiles away.
- Stone: 5 for each player, 14 to 18 tiles away.

`set_gaia_object_only` must stand beside `set_place_for_every_player`, for no player owns a mine. This piece comes from the real map ES@Graveyards_v2.

---

### 44

> **They ask:** Give each player deer and boar. Keep it short.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object DEER {
  number_of_objects 4
  number_of_groups 1
  group_placement_radius 3
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 30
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

- Deer: 4 for each player, 14 to 30 tiles away.
- Boar: 1 for each player, 16 to 22 tiles away.
- Boar: 1 for each player, 16 to 22 tiles away.

Keep the beasts out of each other's way by the order: what stands first takes its place first. This piece comes from the real map CM_Atoll.

---

### 45

> **They ask:** My map has water and no fish. Write some. Another version than the usual one.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object SHORE_FISH {
  number_of_objects 25
  set_scaling_to_map_size
  min_distance_group_placement 5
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

- `SHORE_FISH`: 25 before scaling, and the number grows with the size of the map.
- `MARLIN1`: 5 groups of 1 before scaling, and the number grows with the size of the map.
- `MARLIN2`: 5 groups of 1 before scaling, and the number grows with the size of the map.

It needs water on the map, or nothing is placed. This piece comes from the real map CM_Atoll.

---

### 46

> **They ask:** Add ways through the woods to this map and give me the whole file back.
>
> > *[Map of 4,711 characters, whole in the lesson itself.]*

**Vitruvius:** Your map has no `<CONNECTION_GENERATION>` section yet, so it comes with its heading, before `<OBJECTS_GENERATION>`.

Wherever the way meets a wood, the trees give place to open ground.

The whole map, from its first line to its last:

> *[Map of 4,846 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 47

> **They ask:** Put one central land on the map, at the same distance from all. Something from a real map, please.

**Vitruvius:** Under `<LAND_GENERATION>`:

```rms
create_land {
  terrain_type LAYER_A
  number_of_tiles 0
  base_size 0
  land_position 50 50
  land_id 40
}
```

The land begins on the exact middle, `land_position 50 50`, and is made of `LAYER_A`.

The land of the players must leave room for it in the middle. This piece comes from the real map AmazonTunnel.

---

### 48

> **They ask:** This map lacks relics. What do I paste, and where?
>
> > *[Map of 5,076 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, at the end of the file.

- Relics: 1, at least 32 tiles from the players.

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

Relics belong to nobody, so no player line is needed. I have read it, not played it: generate the map and look.

---

### 49

> **They ask:** Make my map fit for Regicide.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
if REGICIDE
create_object KING {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 6
}

create_object CASTLE {
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 10
}
endif
```

- The king: one for each player, 6 tiles away.
- The castle: one for each player, 10 tiles away.

With `if REGICIDE` around it, other games do not notice it. This piece comes from the real map 2015 Map Pack.

---

### 50

> **They ask:** Give me the block that sets up each player: Town Center, villagers and scout. One I can paste as it is.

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
- Villagers: as many as the civilization should have, for no number is written for each player, 6 tiles away.
- The scout: one for each player, 7 to 9 tiles away.

The players need a land of their own, `create_player_lands`, or nobody is placed. This piece comes from the real map SY_Ripples.

---

### 51

> **They ask:** Make my map fit for Regicide. Keep it short.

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

### 52

> **They ask:** How do I place the start of every player? One I can paste as it is.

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
- Villagers: as many as the civilization should have, for no number is written for each player, 5 tiles away.
- The scout: 1 for each player, 6 to 8 tiles away.

The players need a land of their own, `create_player_lands`, or nobody is placed. This piece comes from the real map ES@Shipwreck_v2.

---

### 53

> **They ask:** Add relics to this map. Only the new part, and tell me where it goes.
>
> > *[Map of 5,485 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, at the end of the file.

- Relics: 5, at least 25 tiles from the players, and 25 tiles between the groups.

```rms
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 25
  set_gaia_object_only
  temp_min_distance_group_placement 25
}
```

Relics belong to nobody, so no player line is needed. I have read it, not played it: generate the map and look.

---

### 54

> **They ask:** Where and how do I put gold, stone and berries for each player into this map?
>
> > *[Map of 4,301 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<CONNECTION_GENERATION>`.

- Berries: 6 for each player, 11 to 12 tiles away.
- Gold: 4 for each player, 13 to 16 tiles away.
- Gold: 3 for each player, 14 to 19 tiles away.
- Stone: 5 for each player, 14 to 19 tiles away.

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

`set_gaia_object_only` must stand beside `set_place_for_every_player`, for no player owns a mine. I have read it, not played it: generate the map and look.

---

### 55

> **They ask:** Give each player deer and boar.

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
}

create_object BOAR {
  number_of_objects 1
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 8
  max_distance_to_players 16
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

- Deer: 4 for each player, 14 to 30 tiles away.
- Boar: 1 for each player, 8 to 16 tiles away.
- Boar: 1 for each player, 16 to 22 tiles away.

Keep the beasts out of each other's way by the order: what stands first takes its place first. This piece comes from the real map WiC_Twinpuddles_v3_GO.

---

### 56

> **They ask:** I need fair gold, stone and berries near every town. One I can paste as it is.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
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
```

- Gold: 7 for each player, 12 to 16 tiles away.
- Gold: 4 for each player, 18 to 26 tiles away.
- Gold: 4 for each player, 25 to 35 tiles away.
- Stone: 5 for each player, 14 to 18 tiles away.
- Stone: 4 for each player, 20 to 26 tiles away.
- Berries: 6 for each player, 10 to 12 tiles away.

`set_gaia_object_only` must stand beside `set_place_for_every_player`, for no player owns a mine. This piece comes from the real map WiC_Map_Pack_v4.

---

### 57

> **They ask:** Add relics to this map and give me the whole file back.
>
> > *[Map of 5,215 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<CONNECTION_GENERATION>`.

- Relics: 5, at least 20 tiles from the players, and 40 tiles between the groups.

The whole map, from its first line to its last:

> *[Map of 5,383 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 58

> **They ask:** Where and how do I put fish into this map?
>
> > *[Map of 5,315 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, at the end of the file.

- `TUNA`: 100 before scaling, and the number grows with the size of the map, and 5 tiles between the groups.
- `SHORE_FISH`: 20 before scaling, and the number grows with the size of the map, and 7 tiles between the groups.

```rms
create_object TUNA {
  number_of_objects 100
  set_gaia_object_only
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

It needs water on the map, or nothing is placed. I have read it, not played it: generate the map and look.

---

### 59

> **They ask:** How do I place the start of every player? Something from a real map, please.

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
- Villagers: as many as the civilization should have, for no number is written for each player, 6 to 7 tiles away.
- The scout: 1 for each player, 8 to 9 tiles away.

The players need a land of their own, `create_player_lands`, or nobody is placed. This piece comes from the real map SYNC_Chaos_Pit.

---

### 60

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
  min_distance_to_players 7
  max_distance_to_players 9
}
```

- Town Center: one for each player, on the very spot where the player begins.
- Villagers: as many as the civilization should have, for no number is written for each player, 5 tiles away.
- The scout: 1 for each player, 7 to 9 tiles away.

The players need a land of their own, `create_player_lands`, or nobody is placed. This piece comes from the real map ES@ParadiseIsland_v2.

---

### 61

> **They ask:** Write straggler trees. Another version than the usual one.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object PINETREE {
  number_of_objects 18
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 8
}
```

- `PINETREE`: 18 before scaling, and the number grows with the size of the map, at least 8 tiles from the players.

Place them after the mines, so that they do not take the best ground. This piece comes from the real map GigaRandom(Standard).

---

### 62

> **They ask:** I want wolves on this map. Send me the complete script, please.
>
> > *[Map of 4,752 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- Wolves: 1 for every player in the game, at least 35 tiles from the players, and 12 tiles between the groups.

The whole map, from its first line to its last:

> *[Map of 5,000 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 63

> **They ask:** My map has water and no fish. Write some. Something from a real map, please.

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

### 64

> **They ask:** I want relics on this map. Send me the complete script, please.
>
> > *[Map of 5,425 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- Relics: 1, at least 32 tiles from the players.

The whole map, from its first line to its last:

> *[Map of 5,610 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 65

> **They ask:** What must I add so that Regicide works, with a king and a castle? One I can paste as it is.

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
  min_distance_to_players 9
  max_distance_to_players 11
  set_circular_placement
  min_distance_group_placement 2
  find_closest_to_map_center
}
endif
```

- The king: one for each player, at least 6 tiles from the players.
- Villagers: 7 for each player, 6 to 8 tiles away.
- The castle: one for each player, 9 to 11 tiles away.

With `if REGICIDE` around it, other games do not notice it. This piece comes from the real map ZN@AnyWallArena.

---

### 66

> **They ask:** I want a piece of land of its own in the exact middle. Another version than the usual one.

**Vitruvius:** Under `<LAND_GENERATION>`:

```rms
create_land {
  terrain_type LAYER_A
  land_percent 1
  base_size 2
  land_position 50 50
}
```

The land begins on the exact middle, `land_position 50 50`, and is made of `LAYER_A`.

The land of the players must leave room for it in the middle. This piece comes from the real map AmazonTunnel.

---

### 67

> **They ask:** Write neutral gold and stone for the middle of the game. And tell me what the numbers do.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object GOLD {
  number_of_objects 6
  number_of_groups 7
  group_variance 1
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_group_placement 8
  temp_min_distance_group_placement 18
  max_distance_to_other_zones 3
  min_distance_to_players 20
}

create_object STONE {
  number_of_objects 6
  number_of_groups 4
  group_variance 1
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_group_placement 8
  temp_min_distance_group_placement 32
  max_distance_to_other_zones 3
  min_distance_to_players 20
}
```

- Gold: 7 groups of 6 before scaling, and the number grows with the size of the map, at least 20 tiles from the players, and 18 tiles between the groups.
- Stone: 4 groups of 6 before scaling, and the number grows with the size of the map, at least 20 tiles from the players, and 32 tiles between the groups.

The least distance to the players keeps this gold out of the towns, so it must be fought for. This piece comes from the real map GigaRandom(Standard).

---

### 68

> **They ask:** Where and how do I put gold, stone and berries for each player into this map?
>
> > *[Map of 4,201 characters, whole in the lesson itself.]*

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

### 69

> **They ask:** Give each player deer and boar. One I can paste as it is.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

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

- Boar: 2 for each player, 16 to 22 tiles away.
- Deer: 4 for each player, 14 to 25 tiles away.

Keep the beasts out of each other's way by the order: what stands first takes its place first. This piece comes from the real map CM_Atoll.

---

### 70

> **They ask:** Add fish to this map and give me the whole file back.
>
> > *[Map of 5,096 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- `SHORE_FISH`: 30 before scaling, and the number grows with the size of the map, and 4 tiles between the groups.
- `SALMON`: 20 before scaling, and the number grows with the size of the map, and 5 tiles between the groups.

The whole map, from its first line to its last:

> *[Map of 5,470 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

[Next page](pieces_v1_02.md)
