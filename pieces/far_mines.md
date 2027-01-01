# Gold and stone in the open field

Section `<OBJECTS_GENERATION>`. The least distance to the players keeps this gold out of the towns, so it must be fought for.

## 1. From SYNC_Cross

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

## 2. From SYNC_Yucatan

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

## 3. From SYNC_JDGrossrox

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

## 4. From SYNC_Oasis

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

## 5. From POPPYFIELD

- Gold: 100 groups of 4, at least 18 tiles from the players, and 35 tiles between the groups.
- Stone: 100 groups of 3, at least 18 tiles from the players, and 35 tiles between the groups.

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

## 6. From SYNC_Arabia

- Gold: 2 groups of 3 before scaling, and the number grows with the size of the map, at least 45 tiles from the players, and 20 tiles between the groups.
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

## 7. From SYNC_Ghost_Lake

- Gold: 2 groups of 3 before scaling, and the number grows with the size of the map, at least 45 tiles from the players, and 18 tiles between the groups.
- Stone: 3 before scaling, and the number grows with the size of the map, at least 45 tiles from the players, and 20 tiles between the groups.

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

## 8. From SYNC_Valley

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

## 9. From SYNC_Scandinavia

- Gold: 2 groups of 3 before scaling, and the number grows with the size of the map, at least 40 tiles from the players, and 20 tiles between the groups.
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
  temp_min_distance_group_placement 20
  min_distance_group_placement 10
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
  min_distance_group_placement 10
}
```

## 10. From WSVG_nC@Decentring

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

## 11. From SYNC_Two_Rivers

- Gold: 2 groups of 3 before scaling, and the number grows with the size of the map, at least 36 tiles from the players, and 24 tiles between the groups.
- Stone: 3 before scaling, and the number grows with the size of the map, at least 36 tiles from the players, and 28 tiles between the groups.

```rms
create_object GOLD {
  number_of_objects 3
  number_of_groups 2
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 36
  set_scaling_to_map_size
  temp_min_distance_group_placement 24
  min_distance_group_placement 12
}

create_object STONE {
  number_of_objects 3
  number_of_groups 1
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 36
  set_scaling_to_map_size
  temp_min_distance_group_placement 28
  min_distance_group_placement 12
}
```

## 12. From SYNC_Fortress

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
