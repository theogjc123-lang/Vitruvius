# Sheep at home

Section `<OBJECTS_GENERATION>`. Nearer sheep are found at once, farther ones must be scouted.

## 1. From ZN@AnyWallArena

- Sheep: 4 for each player, 4 to 6 tiles away.
- Sheep: 2 groups of 2 for each player, 13 to 17 tiles away.

```rms
create_object SHEEP {
  number_of_objects 4
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 6
  set_circular_placement
}

create_object SHEEP {
  number_of_objects 2
  number_of_groups 2
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 13
  max_distance_to_players 17
  avoid_forest_zone 2
  min_distance_group_placement 1
}
```

## 2. From CM_Atoll

- Sheep: 4 for each player, 10 to 12 tiles away.
- Sheep: 2 groups of 2 for each player, 14 to 30 tiles away.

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

## 3. From ES@Capricious_v2

- Sheep: 8 for each player, 10 to 12 tiles away.
- Sheep: 4 groups of 2 for each player, 14 to 30 tiles away.

```rms
create_object SHEEP {
  number_of_objects 8
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 12
}

create_object SHEEP {
  number_of_objects 2
  number_of_groups 4
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 30
}
```

## 4. From WiC_Map_Pack_v4

- Sheep: 4 for each player, 10 to 12 tiles away.
- Sheep: 2 groups of 2 for each player, 12 to 25 tiles away.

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

## 5. From GigaRandom(Standard)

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

## 6. From ES@Sherwood_Forest_v2

- Sheep: 4 for each player, 7 to 9 tiles away.
- Sheep: 2 groups of 2 for each player, 17 to 22 tiles away.

```rms
create_object SHEEP {
  number_of_groups 1
  number_of_objects 4
  min_distance_to_players 7
  max_distance_to_players 9
  set_gaia_object_only
  set_place_for_every_player
  min_distance_group_placement 4
}

create_object SHEEP {
  number_of_groups 2
  number_of_objects 2
  min_distance_to_players 17
  max_distance_to_players 22
  set_gaia_object_only
  set_place_for_every_player
  min_distance_group_placement 4
}
```

## 7. From WiC Contest Map Pack v1.0

- Sheep: 2 groups of 2 for each player, 14 to 30 tiles away.

```rms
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

## 8. From GigaRandom(Standard)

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

## 9. From SYNC_Two_Rivers

- Sheep: 4 for each player, 9 to 10 tiles away.
- Sheep: 2 groups of 2 for each player, 14 to 20 tiles away.

```rms
create_object SHEEP {
  number_of_objects 4
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 10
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

## 10. From SYNC_Black_Forest

- Sheep: 4 for each player, 9 to 11 tiles away.
- Sheep: 2 groups of 2 for each player, 14 to 27 tiles away.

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
  max_distance_to_players 27
  min_distance_group_placement 3
}
```

## 11. From 2015 Map Pack

- Sheep: 4 for each player, 2 to 6 tiles away.
- Sheep: 2 for each player, 12 to 30 tiles away.
- Sheep: 2 for each player, 12 to 30 tiles away.

```rms
create_object SHEEP {
  number_of_objects 4
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 2
  max_distance_to_players 6
}

create_object SHEEP {
  number_of_objects 2
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 30
}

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

## 12. From CM_Atoll

- Sheep: 2 groups of 2 for each player, 16 to 24 tiles away, and 4 tiles between the groups.

```rms
create_object SHEEP {
  number_of_objects 2
  number_of_groups 2
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 16
  max_distance_to_players 24
  temp_min_distance_group_placement 4
}
```
