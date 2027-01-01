# Gold, stone and berries at home

Section `<OBJECTS_GENERATION>`. `set_gaia_object_only` must stand beside `set_place_for_every_player`, for no player owns a mine.

## 1. From ZN@Wheel

- Berries: 6 for each player, 9 to 13 tiles away.
- Gold: 2 groups of 6 for each player, 10 to 16 tiles away, and 8 tiles between the groups.
- Stone: 5 for each player, 10 to 16 tiles away.

```rms
create_object FORAGE {
  number_of_objects 6
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 13
  set_circular_placement
  min_distance_group_placement 4
  avoid_forest_zone 3
  max_distance_to_other_zones 5
}

create_object GOLD {
  number_of_objects 6
  number_of_groups 2
  temp_min_distance_group_placement 8
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 16
  set_circular_placement
  min_distance_group_placement 4
  max_distance_to_other_zones 3
  avoid_forest_zone 3
}

create_object STONE {
  number_of_objects 5
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 16
  set_circular_placement
  min_distance_group_placement 4
  max_distance_to_other_zones 3
  avoid_forest_zone 2
}
```

## 2. From SYNC_Microphone

- Berries: 6 for each player, 11 to 12 tiles away.
- Gold: 8 for each player, 13 to 16 tiles away.
- Gold: 5 for each player, 20 to 26 tiles away.
- Gold: 4 for each player, 26 to 32 tiles away.
- Stone: 5 for each player, 14 to 19 tiles away.
- Stone: 5 for each player, 20 to 27 tiles away.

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
  number_of_objects 8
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
  number_of_objects 5
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 20
  max_distance_to_players 26
  min_distance_group_placement 8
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
  min_distance_group_placement 8
  max_distance_to_other_zones 6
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

create_object STONE {
  number_of_objects 5
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 20
  max_distance_to_players 27
  min_distance_group_placement 8
  max_distance_to_other_zones 7
}
```

## 3. From SYNC_Windmill

- Berries: 6 for each player, 10 to 12 tiles away.
- Gold: 2 groups of 7 for each player, 13 to 24 tiles away.
- Stone: 2 groups of 5 for each player, 15 to 25 tiles away.

```rms
create_object FORAGE {
  number_of_objects 6
  number_of_groups 1
  set_tight_grouping
  group_placement_radius 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 12
  min_distance_group_placement 6
}

create_object GOLD {
  number_of_objects 7
  number_of_groups 2
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 13
  max_distance_to_players 24
  min_distance_group_placement 8
  max_distance_to_other_zones 7
}

create_object STONE {
  number_of_objects 5
  number_of_groups 2
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 15
  max_distance_to_players 25
  min_distance_group_placement 8
  max_distance_to_other_zones 7
}
```

## 4. From SYNC_Migration

- Berries: 6 for each player, 10 to 14 tiles away.
- Gold: 7 for each player, 11 to 15 tiles away.
- Stone: 5 for each player, 12 to 17 tiles away.

```rms
create_object FORAGE {
  number_of_objects 6
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 14
  min_distance_group_placement 4
  max_distance_to_other_zones 3
}

create_object GOLD {
  number_of_objects 7
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 11
  max_distance_to_players 15
  min_distance_group_placement 4
  max_distance_to_other_zones 3
}

create_object STONE {
  number_of_objects 5
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 17
  min_distance_group_placement 4
  max_distance_to_other_zones 3
}
```

## 5. From SYNC_Golden_Hill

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

## 6. From SYNC_Shallow_Web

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

## 7. From SYNC_Ghost_Lake

- Berries: 6 for each player, 11 to 12 tiles away.
- Gold: 7 for each player, 13 to 16 tiles away.
- Gold: 4 for each player, 19 to 26 tiles away.
- Gold: 4 for each player, 27 to 33 tiles away.
- Stone: 5 for each player, 14 to 19 tiles away.
- Stone: 4 for each player, 21 to 29 tiles away.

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
  min_distance_to_players 27
  max_distance_to_players 33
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

create_object STONE {
  number_of_objects 4
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 21
  max_distance_to_players 29
  min_distance_group_placement 9
  max_distance_to_other_zones 7
}
```

## 8. From RIVER_PIRATES

- Gold: 7 for each player, 12 to 16 tiles away.
- Gold: 4 for each player, 12 to 18 tiles away.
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
}

create_object GOLD {
  number_of_objects 4
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 18
  min_distance_group_placement 4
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
}

create_object STONE {
  number_of_objects 4
  number_of_groups 1
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 20
  max_distance_to_players 26
  min_distance_group_placement 7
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

## 9. From SYNC_Cross

- Berries: 6 for each player, 11 to 12 tiles away.
- Gold: 7 for each player, 13 to 16 tiles away.
- Gold: 4 for each player, 19 to 24 tiles away.
- Gold: 4 for each player, 25 to 30 tiles away.
- Stone: 5 for each player, 14 to 18 tiles away.
- Stone: 4 for each player, 20 to 26 tiles away.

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
  min_distance_to_players 13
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
  min_distance_to_players 19
  max_distance_to_players 24
  min_distance_group_placement 8
  max_distance_to_other_zones 7
}

create_object GOLD {
  number_of_objects 4
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 25
  max_distance_to_players 30
  min_distance_group_placement 8
  max_distance_to_other_zones 7
}

create_object STONE {
  number_of_objects 5
  group_placement_radius 3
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
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 20
  max_distance_to_players 26
  min_distance_group_placement 8
  max_distance_to_other_zones 7
}
```

## 10. From SYNC_Black_Forest

- Berries: 6 for each player, 11 to 12 tiles away.
- Gold: 7 for each player, 12 to 16 tiles away.
- Gold: 4 for each player, 18 to 25 tiles away.
- Gold: 4 for each player, 25 to 31 tiles away.
- Stone: 5 for each player, 13 to 19 tiles away.
- Stone: 4 for each player, 20 to 27 tiles away.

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
  min_distance_group_placement 8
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
  max_distance_to_players 31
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
  max_distance_to_players 19
  min_distance_group_placement 8
  max_distance_to_other_zones 7
}

create_object STONE {
  number_of_objects 4
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 20
  max_distance_to_players 27
  min_distance_group_placement 9
  max_distance_to_other_zones 7
}
```

## 11. From EMIGRATION

- Gold: 7 for each player, 8 to 12 tiles away.
- Stone: 5 for each player, 10 to 14 tiles away.
- Berries: 5 for each player, 10 to 12 tiles away.

```rms
create_object GOLD {
  number_of_objects 7
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 8
  max_distance_to_players 12
  min_distance_group_placement 7
  max_distance_to_other_zones 7
}

create_object STONE {
  number_of_objects 5
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 14
  min_distance_group_placement 7
  max_distance_to_other_zones 7
}

create_object FORAGE {
  number_of_objects 5
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 12
  min_distance_group_placement 6
}
```

## 12. From SYNC_JDGrossrox

- Berries: 5 for each player, 10 to 12 tiles away.
- Gold: 2 groups of 6 for each player, 12 to 15 tiles away, and 9 tiles between the groups.
- Stone: 2 groups of 4 for each player, 14 to 17 tiles away, and 9 tiles between the groups.

```rms
create_object FORAGE {
  number_of_objects 5
  number_of_groups 1
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 12
  min_distance_group_placement 6
}

create_object GOLD {
  number_of_objects 6
  number_of_groups 2
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 15
  min_distance_group_placement 7
  temp_min_distance_group_placement 9
}

create_object STONE {
  number_of_objects 4
  number_of_groups 2
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 17
  min_distance_group_placement 7
  temp_min_distance_group_placement 9
}
```
