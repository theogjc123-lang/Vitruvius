# Single trees

Section `<OBJECTS_GENERATION>`. Place them after the mines, so that they do not take the best ground.

## 1. From WiC_Team Islands_v3(MR)

- `OAKTREE`: 20 before scaling, and the number grows with the size of the map, at least 8 tiles from the players.
- `OAKTREE`: 2 for each player, 4 to 5 tiles away.
- `OAKTREE`: 3 for each player, 6 to 8 tiles away.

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

## 2. From ZN@PerfectForest

- `OAKTREE`: 2 for each player, 4 to 5 tiles away.
- `OAKTREE`: 3 for each player, 6 to 8 tiles away.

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

## 3. From WiC_Ancient Lake_v4

- `PINE_FOREST_TREE`: 3 for each player, 4 to 6 tiles away.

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

## 4. From SY_Ripples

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

## 5. From BOP_Steppe

- `OAKTREE`: 2 for each player, 4 to 9 tiles away.
- `PINETREE`: 3 for each player, 5 to 11 tiles away.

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

## 6. From SYNC_Arabia

- `PALMTREE`: 2 for each player, 4 to 5 tiles away.
- `PALMTREE`: 3 for each player, 6 to 8 tiles away.
- `PALMTREE`: 30 before scaling, and the number grows with the size of the map, at least 20 tiles from the players.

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

## 7. From WiC_Team Islands_v3(MR)

- `SNOWPINETREE`: 20 before scaling, and the number grows with the size of the map, at least 8 tiles from the players.
- `SNOWPINETREE`: 2 for each player, 4 to 5 tiles away.
- `SNOWPINETREE`: 3 for each player, 6 to 8 tiles away.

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

## 8. From RESERVOIR2

- `OAKTREE`: 12 before scaling, and the number grows with the size of the map, at least 8 tiles from the players.
- `PINETREE`: 18 before scaling, and the number grows with the size of the map, at least 8 tiles from the players.
- `SNOW_PINE_TREE`: 2 for each player, 4 to 5 tiles away.

```rms
create_object OAKTREE {
  number_of_objects 12
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 8
  min_distance_group_placement 2
  terrain_to_place_on DIRT_SNOW
}

create_object PINETREE {
  number_of_objects 18
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 8
}

create_object SNOW_PINE_TREE {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 5
  min_distance_group_placement 2
}
```

## 9. From WiC_Ancient Lake_v4

- `PINETREE`: 3 for each player, 4 to 6 tiles away.

```rms
create_object PINETREE {
  number_of_objects 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 6
  min_distance_group_placement 4
}
```

## 10. From BOP_Steppe

- `OAKTREE`: 6 before scaling, and the number grows with the size of the map, at least 8 tiles from the players.
- `PINETREE`: 6 before scaling, and the number grows with the size of the map, at least 8 tiles from the players.

```rms
create_object OAKTREE {
  number_of_objects 6
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 8
  terrain_to_place_on GRASS3
}

create_object PINETREE {
  number_of_objects 6
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 8
  terrain_to_place_on GRASS3
}
```

## 11. From MFO_DOUBLEMEDI

- `PINE_FOREST_TREE`: 30 before scaling, and the number grows with the size of the map, at least 8 tiles from the players.
- `PINE_FOREST_TREE`: 2 for each player, 4 to 5 tiles away.
- `PINE_FOREST_TREE`: 3 for each player, 6 to 8 tiles away.

```rms
create_object PINE_FOREST_TREE {
  number_of_objects 30
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 8
}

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

## 12. From WSVG_Team Islands

- `OAKTREE`: 20 before scaling, and the number grows with the size of the map, at least 8 tiles from the players.

```rms
create_object OAKTREE {
  number_of_objects 20
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 8
}
```
