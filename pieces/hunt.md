# Deer and boar at home

Section `<OBJECTS_GENERATION>`. Keep the beasts out of each other's way by the order: what stands first takes its place first.

## 1. From WiC Contest Map Pack v1.0

- Deer: 4 for each player, 18 to 24 tiles away.
- Boar: 2 for each player, 13 to 18 tiles away.

```rms
create_object DEER {
  number_of_objects 4
  set_place_for_every_player
  set_gaia_object_only
  set_loose_grouping
  min_distance_to_players 18
  max_distance_to_players 24
}

create_object BOAR {
  number_of_objects 2
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 13
  max_distance_to_players 18
}
```

## 2. From WiC_Twinpuddles_v3_GO

- Deer: 4 for each player, 14 to 30 tiles away.
- Boar: 1 for each player, 8 to 16 tiles away.
- Boar: 1 for each player, 16 to 22 tiles away.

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

## 3. From CM_Atoll

- Deer: 4 for each player, 14 to 30 tiles away.
- Boar: 1 for each player, 16 to 22 tiles away.
- Boar: 1 for each player, 16 to 22 tiles away.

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

## 4. From CM_Atoll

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

## 5. From CM_Atoll

- Boar: 2 for each player, 16 to 22 tiles away.
- Deer: 4 for each player, 18 to 24 tiles away.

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

## 6. From SY_Atoll_v2

- Boar: 2 for each player, 16 to 22 tiles away.
- Deer: 4 for each player, 14 to 25 tiles away.

```rms
create_object BOAR {
  number_of_objects 2
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 16
  max_distance_to_players 22
  max_distance_to_other_zones 7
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

## 7. From CM_Atoll

- Deer: 4 for each player, 14 to 30 tiles away.
- Boar: 1 for each player, 16 to 20 tiles away.
- Boar: 1 for each player, 16 to 20 tiles away.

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

## 8. From CM_Atoll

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

## 9. From WiC_Caribbean_v4

- Deer: 4 for each player, 14 to 30 tiles away.
- Boar: 1 for each player, 16 to 22 tiles away.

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

## 10. From SYNC_Black_Forest

- Deer: 4 for each player, 19 to 23 tiles away.
- Boar: 1 for each player, 15 to 20 tiles away.
- Boar: 1 for each player, 15 to 20 tiles away.

```rms
create_object DEER {
  number_of_objects 4
  group_placement_radius 3
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 19
  max_distance_to_players 23
}

create_object BOAR {
  number_of_objects 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 15
  max_distance_to_players 20
  min_distance_group_placement 3
}

create_object BOAR {
  number_of_objects 1
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 15
  max_distance_to_players 20
  min_distance_group_placement 3
}
```

## 11. From WiC Contest Map Pack v1.0

- Deer: 6 for each player, 10 to 20 tiles away.
- Boar: 3 for each player, 10 to 20 tiles away.

```rms
create_object DEER {
  number_of_objects 6
  set_place_for_every_player
  set_gaia_object_only
  set_loose_grouping
  min_distance_to_players 10
  max_distance_to_players 20
}

create_object BOAR {
  number_of_objects 3
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 10
  max_distance_to_players 20
}
```

## 12. From GigaRandom(Standard)

- Deer: 4 for each player, 20 to 24 tiles away.
- Boar: 1 for each player, 16 to 22 tiles away.
- Boar: 1 for each player, 16 to 22 tiles away.

```rms
create_object DEER {
  number_of_objects 4
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 20
  max_distance_to_players 24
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
