# Deer and boar at home

Section `<OBJECTS_GENERATION>`. Keep the beasts out of each other's way by the order: what stands first takes its place first.

## 1. From SYNC_Islands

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

## 2. From SYNC_Golden_Hill

- Deer: 4 for each player, 18 to 21 tiles away.
- Boar: 1 for each player, 16 to 21 tiles away.
- Boar: 1 for each player, 16 to 22 tiles away.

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

## 3. From WiC_Ancient Lake_v4

- Deer: 4 for each player, 14 to 20 tiles away.
- Boar: 2 for each player, 13 to 15 tiles away.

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

## 4. From SY_Accessible_Oasis

- Deer: 4 for each player, 14 to 30 tiles away.
- Boar: 1 for each player, 16 to 22 tiles away.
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
  terrain_to_place_on DIRT
}

create_object BOAR {
  number_of_objects 1
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 16
  max_distance_to_players 22
  terrain_to_place_on DIRT
}

create_object BOAR {
  number_of_objects 1
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 16
  max_distance_to_players 22
  terrain_to_place_on DIRT
}
```

## 5. From WSVG_Atacama

- Deer: 4 for each player, 10 to 22 tiles away.
- Boar: 2 groups of 1 for each player, 12 to 22 tiles away.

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

## 6. From SYNC_Arena

- Deer: 4 for each player, 18 to 23 tiles away.
- Boar: 1 for each player, 16 to 22 tiles away.
- Boar: 1 for each player, 16 to 22 tiles away.

```rms
create_object DEER {
  number_of_objects 4
  group_placement_radius 3
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 18
  max_distance_to_players 23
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
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 16
  max_distance_to_players 22
}
```

## 7. From SY_Hideout

- Deer: 4 for each player, 14 to 26 tiles away.
- Boar: 1 for each player, 16 to 22 tiles away.
- Boar: 1 for each player, 16 to 22 tiles away.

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

## 8. From SY_Seize_The_Hump

- Deer: 3 for each player, 12 to 16 tiles away.
- Boar: 2 for each player, 9 to 16 tiles away.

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

## 9. From SYNC_Ghost_Lake

- Deer: 4 for each player, 18 to 24 tiles away.
- Boar: 1 for each player, 16 to 21 tiles away.
- Boar: 1 for each player, 16 to 22 tiles away.

```rms
create_object DEER {
  number_of_objects 4
  group_placement_radius 3
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 18
  max_distance_to_players 24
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

## 10. From DROUGHT

- Boar: 1 for each player, 16 to 22 tiles away.
- Deer: 2 for each player, 18 to 24 tiles away.

```rms
create_object BOAR {
  number_of_objects 1
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 16
  max_distance_to_players 22
}

create_object DEER {
  number_of_objects 2
  set_place_for_every_player
  set_gaia_object_only
  set_loose_grouping
  min_distance_to_players 18
  max_distance_to_players 24
}
```

## 11. From SYNC_Scandinavia

- Deer: 8 for each player, 17 to 20 tiles away.
- Boar: 1 for each player, 15 to 19 tiles away.
- Boar: 1 for each player, 16 to 20 tiles away.
- Boar: 1 for each player, 16 to 20 tiles away.

```rms
create_object DEER {
  number_of_objects 8
  group_placement_radius 4
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 17
  max_distance_to_players 20
  max_distance_to_other_zones 5
}

create_object BOAR {
  number_of_objects 1
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 15
  max_distance_to_players 19
  max_distance_to_other_zones 5
}

create_object BOAR {
  number_of_objects 1
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 16
  max_distance_to_players 20
  max_distance_to_other_zones 5
}

create_object BOAR {
  number_of_objects 1
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 16
  max_distance_to_players 20
  max_distance_to_other_zones 5
}
```

## 12. From EGC_Desert

- Deer: 4 for each player, 14 to 24 tiles away.
- Boar: 1 for each player, 14 to 18 tiles away.
- Boar: 1 for each player, 16 to 20 tiles away.

```rms
create_object DEER {
  number_of_objects 4
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 24
}

create_object BOAR {
  number_of_objects 1
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 18
}

create_object BOAR {
  number_of_objects 1
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 16
  max_distance_to_players 20
}
```
