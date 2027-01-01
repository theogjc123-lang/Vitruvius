# Single trees

Section `<OBJECTS_GENERATION>`. Place them after the mines, so that they do not take the best ground.

## 1. From CM_Atoll

- `PALMTREE`: 3 for each player, 4 to 6 tiles away.
- `PALMTREE`: 20 before scaling, and the number grows with the size of the map, at least 10 tiles from the players.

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

## 2. From WiC_Yucatan_v2(MR)

- `PALMTREE`: 2 for each player, 4 to 5 tiles away.
- `PALMTREE`: 3 for each player, 6 to 8 tiles away.
- `PALMTREE`: 100, at least 6 tiles from the players.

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
  number_of_objects 100
  set_gaia_object_only
  min_distance_to_players 6
  min_distance_group_placement 6
}
```

## 3. From GigaRandom(Standard)

- `PALMTREE`: 100, and 7 tiles between the groups.

```rms
create_object PALMTREE {
  number_of_objects 100
  set_gaia_object_only
  temp_min_distance_group_placement 7
  terrain_to_place_on GRASS
}
```

## 4. From WiC Contest Map Pack v1.0

- `SNOWPINETREE`: 2 for each player, 4 to 5 tiles away.
- `SNOWPINETREE`: 3 for each player, 6 to 8 tiles away.
- `SNOWPINETREE`: 18 before scaling, and the number grows with the size of the map, at least 8 tiles from the players.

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

## 5. From GigaRandom(Standard)

- `PINETREE`: 18 before scaling, and the number grows with the size of the map, at least 8 tiles from the players.

```rms
create_object PINETREE {
  number_of_objects 18
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 8
}
```

## 6. From SYNC_Valley

- `PALMTREE`: 3 for each player, 4 to 5 tiles away.
- `PALMTREE`: 2 for each player, 6 to 8 tiles away.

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

## 7. From AP_Agricultural(MR)

- `JUNGLETREE`: 2 for each player, 4 to 5 tiles away.
- `PALMTREE`: 3 for each player, 6 to 8 tiles away.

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

## 8. From WiC Contest Map Pack v1.0

- `OAK_FOREST_TREE`: 100 before scaling, and the number grows with the size of the map, and 3 tiles between the groups.

```rms
create_object OAK_FOREST_TREE {
  number_of_objects 100
  set_gaia_object_only
  set_scaling_to_map_size
  temp_min_distance_group_placement 3
}
```

## 9. From GigaRandom(Standard)

- `PINE_FOREST_TREE`: 2 for each player, 4 to 5 tiles away.
- `PINE_FOREST_TREE`: 3 for each player, 6 to 8 tiles away.

```rms
create_object PINE_FOREST_TREE {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 5
  min_distance_group_placement 2
}

create_object PINE_FOREST_TREE {
  number_of_objects 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
  min_distance_group_placement 2
}
```

## 10. From WiC_Reservoir_v4

- `OAKTREE`: 2 for each player, 4 to 5 tiles away.
- `PINETREE`: 3 for each player, 6 to 8 tiles away.

```rms
create_object OAKTREE {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 5
  min_distance_group_placement 2
}

create_object PINETREE {
  number_of_objects 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
  min_distance_group_placement 2
}
```

## 11. From CM_Atoll

- `JUNGLETREE`: 100, at least 6 tiles from the players.

```rms
create_object JUNGLETREE {
  number_of_objects 100
  set_gaia_object_only
  min_distance_to_players 6
  min_distance_group_placement 2
}
```

## 12. From AP_Agricultural(MR)

- `PALMTREE`: 2 for each player, 4 to 5 tiles away.
- `PALMTREE`: 3 for each player, 6 to 8 tiles away.
- `PALMTREE`: 2 for each player, 4 to 5 tiles away.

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
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 5
  min_distance_group_placement 2
}
```
