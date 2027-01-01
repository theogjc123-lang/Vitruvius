# Gold and stone in the open field

Section `<OBJECTS_GENERATION>`. The least distance to the players keeps this gold out of the towns, so it must be fought for.

## 1. From SYNC_Hideout

- Gold: 2 groups of 3 before scaling, and the number grows with the size of the map, at least 40 tiles from the players, and 20 tiles between the groups.
- Stone: 3 before scaling, and the number grows with the size of the map, at least 40 tiles from the players, and 20 tiles between the groups.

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

## 2. From SYNC_Twin_Puddles

- Gold: 2 groups of 3 before scaling, and the number grows with the size of the map, at least 36 tiles from the players, and 22 tiles between the groups.
- Stone: 3 before scaling, and the number grows with the size of the map, at least 36 tiles from the players, and 26 tiles between the groups.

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

## 3. From SYNC_Shallow_Web

- Gold: 2 groups of 3 before scaling, and the number grows with the size of the map, at least 40 tiles from the players, and 20 tiles between the groups.
- Stone: 3 before scaling, and the number grows with the size of the map, at least 40 tiles from the players, and 20 tiles between the groups.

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

## 4. From CM_Atoll

- Gold: 100 groups of 4, at least 30 tiles from the players, and 40 tiles between the groups.
- Stone: 100 groups of 3, at least 30 tiles from the players, and 40 tiles between the groups.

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

## 5. From SYNC_Fortress

- Gold: 2 groups of 3 before scaling, and the number grows with the size of the map, at least 40 tiles from the players, and 20 tiles between the groups.
- Stone: 3 before scaling, and the number grows with the size of the map, at least 40 tiles from the players, and 20 tiles between the groups.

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
}
```

## 6. From ZN@KingOfTheHole

- Gold: 2 groups of 4 for every player in the game, at least 20 tiles from the players, and 20 tiles between the groups.
- Stone: 2 groups of 3 for every player in the game, at least 20 tiles from the players, and 20 tiles between the groups.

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

## 7. From GigaRandom(Standard)

- Gold: 7 groups of 6 before scaling, and the number grows with the size of the map, at least 20 tiles from the players, and 18 tiles between the groups.
- Stone: 4 groups of 6 before scaling, and the number grows with the size of the map, at least 20 tiles from the players, and 32 tiles between the groups.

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

## 8. From SYNC_Oasis

- Gold: 3 before scaling, and the number grows with the size of the map, at least 40 tiles from the players.
- Stone: 3 before scaling, and the number grows with the size of the map, at least 40 tiles from the players.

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

## 9. From ZN@DesertOases

- Gold: 4 before scaling, and the number grows with the size of the map, at least 35 tiles from the players.
- Stone: 4 before scaling, and the number grows with the size of the map, at least 35 tiles from the players.

```rms
create_object GOLD {
  number_of_groups 1
  terrain_to_place_on DESERT
  number_of_objects 4
  group_variance 1
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 35
  set_circular_placement
  min_distance_group_placement 7
  set_scaling_to_map_size
}

create_object STONE {
  number_of_groups 1
  terrain_to_place_on DESERT
  number_of_objects 4
  group_variance 1
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 35
  set_circular_placement
  min_distance_group_placement 7
  set_scaling_to_map_size
}
```

## 10. From Forest Michi

- Gold: 3 groups of 4 for every player in the game, 24 to 48 tiles away, and 40 tiles between the groups.
- Stone: 3 groups of 4 for every player in the game, 24 to 48 tiles away, and 40 tiles between the groups.

```rms
create_object GOLD {
  number_of_objects 4
  number_of_groups 3
  set_scaling_to_player_number
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 24
  max_distance_to_players 48
  min_distance_group_placement 4
  temp_min_distance_group_placement 40
  avoid_forest_zone 2
  enable_tile_shuffling
}

create_object STONE {
  number_of_objects 4
  number_of_groups 3
  set_scaling_to_player_number
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 24
  max_distance_to_players 48
  min_distance_group_placement 4
  temp_min_distance_group_placement 40
  avoid_forest_zone 2
  enable_tile_shuffling
}
```

## 11. From SYNC_Yucatan

- Gold: 2 groups of 3 before scaling, and the number grows with the size of the map, at least 40 tiles from the players, and 25 tiles between the groups.
- Stone: 3 before scaling, and the number grows with the size of the map, at least 40 tiles from the players, and 25 tiles between the groups.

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

## 12. From SYNC_Valley

- Gold: 2 groups of 3 before scaling, and the number grows with the size of the map, at least 45 tiles from the players, and 25 tiles between the groups.
- Stone: 3 before scaling, and the number grows with the size of the map, at least 45 tiles from the players, and 30 tiles between the groups.

```rms
create_object GOLD {
  number_of_objects 3
  number_of_groups 2
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 45
  set_scaling_to_map_size
  temp_min_distance_group_placement 25
  min_distance_group_placement 12
  terrain_to_place_on GRASS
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
  terrain_to_place_on GRASS
}
```
