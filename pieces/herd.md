# Sheep at home

Section `<OBJECTS_GENERATION>`. Nearer sheep are found at once, farther ones must be scouted.

## 1. From WSVG_Hamburger

- Sheep: 4 for each player, 4 to 8 tiles away.
- Sheep: 2 groups of 2 for each player, 4 to 8 tiles away.

```rms
create_object SHEEP {
  number_of_objects 4
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 8
}

create_object SHEEP {
  number_of_objects 2
  number_of_groups 2
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 8
}
```

## 2. From SY_Accessible_Oasis

- Sheep: 4 for each player, 9 to 11 tiles away.
- Sheep: 2 for each player, 12 to 30 tiles away.
- Sheep: 2 for each player, 12 to 30 tiles away.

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

## 3. From VITAL_RIVER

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

## 4. From WSVG_El Dorado

- Sheep: 4 for each player, 8 tiles away.
- Sheep: 2 groups of 2 for each player, 14 to 30 tiles away.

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
  min_distance_to_players 14
  max_distance_to_players 30
}
```

## 5. From BOP_Steppe

- Sheep: 4 for each player, 8 to 11 tiles away.
- Sheep: 2 groups of 2 for each player, 14 to 20 tiles away.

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

## 6. From SYNC_Two_Rivers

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

## 7. From EGC_Migration_Plus

- Sheep: 4 groups of 1 for each player, 2 to 4 tiles away.

```rms
create_object SHEEP {
  number_of_objects 1
  number_of_groups 4
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 2
  max_distance_to_players 4
}
```

## 8. From LR_SLIPPERY_SPRINGS

- Sheep: 4 for each player, 2 to 12 tiles away.
- Sheep: 2 groups of 2 for each player, 12 to 22 tiles away.

```rms
create_object SHEEP {
  number_of_objects 4
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 2
  max_distance_to_players 12
}

create_object SHEEP {
  number_of_objects 2
  number_of_groups 2
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 22
}
```

## 9. From CM_Burning Plains_v2

- Sheep: 4 for each player, 9 to 11 tiles away.
- Sheep: 2 for each player, 12 to 27 tiles away.
- Sheep: 2 for each player, 12 to 27 tiles away.

```rms
create_object SHEEP {
  number_of_objects 4
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 11
}

create_object SHEEP {
  number_of_objects 2
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 27
}

create_object SHEEP {
  number_of_objects 2
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 27
}
```

## 10. From SY_MFOPlateau_v2

- Sheep: 4 for each player, 9 to 11 tiles away.
- Sheep: 2 groups of 2 for each player, 12 to 30 tiles away.

```rms
create_object SHEEP {
  number_of_objects 4
  number_of_groups 1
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
  min_distance_to_players 12
  max_distance_to_players 30
}
```

## 11. From SYNC_Arabia

- Sheep: 4 for each player, 9 to 10 tiles away.
- Sheep: 2 groups of 2 for each player, 14 to 26 tiles away.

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
  max_distance_to_players 26
  min_distance_group_placement 3
}
```

## 12. From SYNC_Golden_Crater

- Sheep: 4 for each player, 9 to 10 tiles away.
- Sheep: 2 groups of 2 for each player, 14 to 23 tiles away.

```rms
create_object SHEEP {
  number_of_objects 4
  number_of_groups 1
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
  max_distance_to_players 23
}
```
