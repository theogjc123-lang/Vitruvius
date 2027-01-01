# Wolves

Section `<OBJECTS_GENERATION>`. The distance keeps them off the first villagers.

## 1. From CM_AP_Two_Rivers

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

## 2. From SYNC_Baltic

- Wolves: 3 groups of 1 before scaling, and the number grows with the size of the map, at least 40 tiles from the players, and 15 tiles between the groups.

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

## 3. From SYNC_Hideout

- Wolves: 3 groups of 1 before scaling, and the number grows with the size of the map, at least 40 tiles from the players, and 10 tiles between the groups.

```rms
create_object WOLF {
  number_of_groups 3
  number_of_objects 1
  set_loose_grouping
  set_scaling_to_map_size
  set_gaia_object_only
  temp_min_distance_group_placement 10
  min_distance_to_players 40
}
```

## 4. From SYNC_Cross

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

## 5. From ZN@AnyWallArena

- Wolves: 1 for every player in the game, at least 30 tiles from the players, and 12 tiles between the groups.

```rms
create_object WOLF {
  number_of_objects 1
  set_scaling_to_player_number
  set_gaia_object_only
  min_distance_group_placement 1
  temp_min_distance_group_placement 12
  avoid_forest_zone 2
  min_distance_to_players 30
}
```

## 6. From SY_Accessible_Oasis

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
  terrain_to_place_on DIRT
}
```

## 7. From SYNC_Black_Forest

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

## 8. From MRC_Kingless Hill v1.3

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

## 9. From SY_Accessible_Oasis

- Wolves: 3 groups of 1 before scaling, and the number grows with the size of the map, 40 to 120 tiles away.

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

## 10. From SYNC_Microphone

- Wolves: 3 groups of 1 before scaling, and the number grows with the size of the map, at least 36 tiles from the players, and 18 tiles between the groups.

```rms
create_object WOLF {
  number_of_groups 3
  number_of_objects 1
  set_loose_grouping
  set_scaling_to_map_size
  set_gaia_object_only
  temp_min_distance_group_placement 18
  min_distance_to_players 36
}
```

## 11. From SYNC_Oasis

- Wolves: 2 groups of 1 before scaling, and the number grows with the size of the map, at least 40 tiles from the players, and 20 tiles between the groups.

```rms
create_object WOLF {
  number_of_groups 2
  number_of_objects 1
  set_loose_grouping
  set_scaling_to_map_size
  set_gaia_object_only
  temp_min_distance_group_placement 20
  min_distance_to_players 40
  min_distance_group_placement 12
}
```

## 12. From SYNC_Arabia

- Wolves: 2 groups of 1 before scaling, and the number grows with the size of the map, at least 40 tiles from the players, and 20 tiles between the groups.

```rms
create_object WOLF {
  number_of_groups 2
  number_of_objects 1
  set_loose_grouping
  set_scaling_to_map_size
  set_gaia_object_only
  temp_min_distance_group_placement 20
  min_distance_to_players 40
}
```
