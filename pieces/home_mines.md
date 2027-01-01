# Gold, stone and berries at home

Section `<OBJECTS_GENERATION>`. `set_gaia_object_only` must stand beside `set_place_for_every_player`, for no player owns a mine.

## 1. From SYNC_Golden_Hill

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

## 2. From ES@Graveyards_v2

- Berries: 6 for each player, 10 to 12 tiles away.
- Gold: 7 for each player, 12 to 16 tiles away.
- Stone: 5 for each player, 14 to 18 tiles away.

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

## 3. From WiC_Map_Pack_v4

- Gold: 7 for each player, 12 to 16 tiles away.
- Gold: 4 for each player, 18 to 26 tiles away.
- Gold: 4 for each player, 18 to 26 tiles away.
- Stone: 5 for each player, 14 to 18 tiles away.
- Stone: 4 for each player, 20 to 26 tiles away.
- Berries: 6 for each player, 10 to 12 tiles away.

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
  min_distance_to_players 18
  max_distance_to_players 26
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

## 4. From SYNC_Arena

- Berries: 6 for each player, 10 to 12 tiles away.
- Gold: 8 for each player, 12 to 16 tiles away.
- Gold: 5 for each player, 17 to 27 tiles away.
- Gold: 5 for each player, 23 to 32 tiles away.
- Stone: 5 for each player, 14 to 18 tiles away.
- Stone: 5 for each player, 19 to 28 tiles away.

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

## 5. From WiC_Map_Pack_v4

- Gold: 7 for each player, 12 to 16 tiles away.
- Gold: 4 for each player, 18 to 26 tiles away.
- Gold: 4 for each player, 25 to 35 tiles away.
- Stone: 5 for each player, 14 to 18 tiles away.
- Stone: 4 for each player, 20 to 26 tiles away.
- Berries: 6 for each player, 10 to 12 tiles away.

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

## 6. From SYNC_Yucatan

- Berries: 6 for each player, 12 to 17 tiles away.
- Berries: 6 for each player, 12 to 17 tiles away.
- Gold: 7 for each player, 13 to 16 tiles away.
- Gold: 4 for each player, 19 to 26 tiles away.
- Gold: 4 for each player, 26 to 32 tiles away.
- Stone: 5 for each player, 14 to 19 tiles away.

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

## 7. From WiC Contest Map Pack v1.0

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

## 8. From WiC Contest Map Pack v1.0

- Berries: 2 for each player, 10 to 12 tiles away.
- Gold: 1 for each player, 12 to 16 tiles away.
- Gold: 2 for each player, 18 to 26 tiles away.
- Gold: 5 for each player, 32 to 35 tiles away.
- Stone: 1 for each player, 14 to 18 tiles away.
- Stone: 4 for each player, 20 to 26 tiles away.

```rms
create_object FORAGE {
  number_of_objects 2
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 12
  min_distance_group_placement 6
}

create_object GOLD {
  number_of_objects 1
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
  number_of_objects 2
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
  number_of_objects 5
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 32
  max_distance_to_players 35
  min_distance_group_placement 7
  max_distance_to_other_zones 7
}

create_object STONE {
  number_of_objects 1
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
```

## 9. From SYNC_Shallow_Web

- Berries: 6 for each player, 10 to 12 tiles away.
- Gold: 7 for each player, 12 to 15 tiles away.
- Stone: 5 for each player, 13 to 17 tiles away.
- Gold: 5 for each player, 17 to 22 tiles away.
- Stone: 4 for each player, 19 to 24 tiles away.
- Gold: 4 for each player, 22 to 26 tiles away.

```rms
create_object FORAGE {
  number_of_objects 6
  set_tight_grouping
  group_placement_radius 4
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 12
  min_distance_group_placement 4
}

create_object GOLD {
  number_of_objects 7
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 15
  min_distance_group_placement 9
}

create_object STONE {
  number_of_objects 5
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 13
  max_distance_to_players 17
  min_distance_group_placement 9
}

create_object GOLD {
  number_of_objects 5
  set_tight_grouping
  group_placement_radius 3
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 17
  max_distance_to_players 22
  min_distance_group_placement 9
}

create_object STONE {
  number_of_objects 4
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 19
  max_distance_to_players 24
  min_distance_group_placement 9
}

create_object GOLD {
  number_of_objects 4
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 22
  max_distance_to_players 26
  min_distance_group_placement 8
}
```

## 10. From ZN@WaterWars

- Berries: 6 for each player, 8 to 12 tiles away.
- Gold: 2 groups of 8 for each player, 8 to 12 tiles away, and 6 tiles between the groups.
- Stone: 8 for each player, 8 to 12 tiles away.

```rms
create_object FORAGE {
  number_of_objects 6
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 8
  max_distance_to_players 12
  min_distance_group_placement 3
}

create_object GOLD {
  number_of_objects 8
  number_of_groups 2
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 8
  max_distance_to_players 12
  min_distance_group_placement 3
  temp_min_distance_group_placement 6
  max_distance_to_other_zones 7
}

create_object STONE {
  number_of_objects 8
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 8
  max_distance_to_players 12
  min_distance_group_placement 3
  max_distance_to_other_zones 7
}
```

## 11. From SYNC_Oasis

- Berries: 6 for each player, 11 to 12 tiles away.
- Gold: 7 for each player, 12 to 16 tiles away.
- Gold: 4 for each player, 18 to 25 tiles away.
- Gold: 4 for each player, 25 to 32 tiles away.
- Stone: 5 for each player, 13 to 18 tiles away.
- Stone: 4 for each player, 22 to 28 tiles away.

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
  number_of_objects 7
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
  number_of_objects 4
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 18
  max_distance_to_players 25
  min_distance_group_placement 9
  max_distance_to_other_zones 7
}

create_object GOLD {
  number_of_objects 4
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 25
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
  min_distance_to_players 13
  max_distance_to_players 18
  min_distance_group_placement 9
  max_distance_to_other_zones 7
}

create_object STONE {
  number_of_objects 4
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 22
  max_distance_to_players 28
  min_distance_group_placement 10
  max_distance_to_other_zones 7
}
```

## 12. From Water Map Pack

- Gold: 7 for each player, 12 to 16 tiles away.
- Gold: 5 for each player, 18 to 26 tiles away.
- Stone: 2 groups of 4 for each player, 14 to 18 tiles away.
- Berries: 6 for each player, 10 to 12 tiles away.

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
  number_of_objects 5
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 18
  max_distance_to_players 26
  min_distance_group_placement 7
  max_distance_to_other_zones 7
}

create_object STONE {
  number_of_objects 4
  number_of_groups 2
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 18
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
