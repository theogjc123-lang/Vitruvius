# Regicide: king and castle

Section `<OBJECTS_GENERATION>`. With `if REGICIDE` around it, other games do not notice it.

## 1. From ZN@BF_Rivers

- The king: one for each player, at least 6 tiles from the players.
- Villagers: 7 for each player, 6 to 8 tiles away.
- The castle: one for each player, 7 to 10 tiles away.

```rms
if REGICIDE
create_object KING {
  set_place_for_every_player
  min_distance_to_players 6
  set_circular_placement
  find_closest
  min_distance_group_placement 1
}

create_object VILLAGER {
  number_of_objects 7
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
  set_circular_placement
}

create_object CASTLE {
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 10
  set_circular_placement
  min_distance_group_placement 2
}
endif
```

## 2. From 2015 Map Pack

- The king: one for each player, 6 tiles away.
- The castle: one for each player, 10 tiles away.

```rms
if REGICIDE
create_object KING {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 6
}

create_object CASTLE {
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 10
}
endif
```

## 3. From ZN@AnyWallArena

- The king: one for each player, at least 6 tiles from the players.
- Villagers: 7 for each player, 6 to 8 tiles away.
- The castle: one for each player, 9 to 11 tiles away.

```rms
if REGICIDE
create_object KING {
  set_place_for_every_player
  min_distance_to_players 6
  set_circular_placement
  find_closest
  min_distance_group_placement 1
}

create_object VILLAGER {
  number_of_objects 7
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
  set_circular_placement
}

create_object CASTLE {
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 11
  set_circular_placement
  min_distance_group_placement 2
  find_closest_to_map_center
}
endif
```

## 4. From WiC_Map_Pack_v4

- Villagers: 7 for each player, 6 tiles away.
- The king: one for each player, 6 tiles away.
- The castle: one for each player, 10 tiles away.

```rms
if REGICIDE
create_object VILLAGER {
  number_of_objects 7
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 6
}

create_object KING {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 6
}

create_object CASTLE {
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 10
  max_distance_to_other_zones 7
}
endif
```

## 5. From ZN@SnowArabia

- Villagers: 7 for each player, 6 to 7 tiles away.
- The king: one for each player, at least 6 tiles from the players.
- The castle: one for each player, at least 10 tiles from the players.

```rms
if REGICIDE
create_object VILLAGER {
  number_of_objects 7
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 7
  set_circular_placement
  force_placement
}

create_object KING {
  set_place_for_every_player
  min_distance_to_players 6
  set_circular_placement
  find_closest
}

create_object CASTLE {
  set_place_for_every_player
  min_distance_to_players 10
  set_circular_placement
  find_closest
  min_distance_group_placement 2
}
endif
```

## 6. From ZN@BF_RandomRiver

- The king: one for each player, at least 6 tiles from the players.
- Villagers: 7 for each player, 6 to 8 tiles away.
- The castle: one for each player, 8 to 11 tiles away.

```rms
if REGICIDE
create_object KING {
  set_place_for_every_player
  min_distance_to_players 6
  set_circular_placement
  find_closest
  min_distance_group_placement 1
}

create_object VILLAGER {
  number_of_objects 7
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
  set_circular_placement
}

create_object CASTLE {
  set_place_for_every_player
  min_distance_to_players 8
  max_distance_to_players 11
  set_circular_placement
  min_distance_group_placement 2
}
endif
```

## 7. From ZN@Canberra

- The king: one for each player, at least 6 tiles from the players.
- Villagers: 7 for each player, 6 to 8 tiles away.
- The castle: one for each player, 9 to 11 tiles away.

```rms
if REGICIDE
create_object KING {
  set_place_for_every_player
  min_distance_to_players 6
  set_circular_placement
  find_closest
  min_distance_group_placement 1
}

create_object VILLAGER {
  number_of_objects 7
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
  set_circular_placement
}

create_object CASTLE {
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 11
  set_circular_placement
  min_distance_group_placement 2
  avoid_forest_zone 4
}
endif
```

## 8. From WiC Contest Map Pack v1.0

- The king: one for each player, 6 tiles away.
- The castle: one for each player, 9 to 12 tiles away.
- Villagers: 7 for each player, 6 tiles away.

```rms
if REGICIDE
create_object KING {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 6
}

create_object CASTLE {
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 12
}

create_object VILLAGER {
  number_of_objects 7
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 6
}
endif
```

## 9. From New Forest Maze 256x

- Villagers: 7 for each player, 6 tiles away.
- The king: one for each player, 6 tiles away.
- The castle: one for each player, 10 tiles away.

```rms
if REGICIDE
create_object VILLAGER {
  number_of_objects 7
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 6
}

create_object KING {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 6
}

create_object CASTLE {
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 10
}
endif
```

## 10. From ZN@CircleArena

- The king: one for each player, at least 6 tiles from the players.
- Villagers: 7 for each player, 6 to 8 tiles away.
- The castle: one for each player, at most 11 tiles away.

```rms
if REGICIDE
create_object KING {
  set_place_for_every_player
  min_distance_to_players 6
  set_circular_placement
  find_closest
  min_distance_group_placement 1
}

create_object VILLAGER {
  number_of_objects 7
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
  set_circular_placement
}

create_object CASTLE {
  set_place_for_every_player
  max_distance_to_players 11
  set_circular_placement
  min_distance_group_placement 2
  find_closest_to_map_center
}
endif
```

## 11. From WiC Contest Map Pack v1.0

- The king: one for each player, 6 tiles away.
- The castle: one for each player, 7 to 10 tiles away.

```rms
if REGICIDE
create_object KING {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 6
}

create_object CASTLE {
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 10
}
endif
```

## 12. From ZN@Antarctica

- The king: one for each player, at least 6 tiles from the players.
- Villagers: 7 for each player, 6 to 8 tiles away.
- The castle: one for each player, 9 to 11 tiles away.

```rms
if REGICIDE
create_object KING {
  set_place_for_every_player
  min_distance_to_players 6
  set_circular_placement
  find_closest
  min_distance_group_placement 1
}

create_object VILLAGER {
  number_of_objects 7
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
  set_circular_placement
}

create_object CASTLE {
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 11
  set_circular_placement
  min_distance_group_placement 2
}
endif
```
