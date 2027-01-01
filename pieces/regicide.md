# Regicide: king and castle

Section `<OBJECTS_GENERATION>`. With `if REGICIDE` around it, other games do not notice it.

## 1. From ZN@Wheel

- The king: one for each player, at least 6 tiles from the players.
- Villagers: 7 for each player, 6 to 8 tiles away.
- The castle: one for each player.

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
  terrain_to_place_on DLC_ROCK
  find_closest
  ignore_terrain_restrictions
  min_distance_group_placement 2
}
endif
```

## 2. From ATACAMA

- Villagers: 7 for each player, 6 tiles away.
- The king: one for each player, 6 tiles away.
- The castle: one for each player, 10 to 12 tiles away.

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
  max_distance_to_players 12
}
endif
```

## 3. From SYNC_Arabia

- Villagers: 7 for each player, 6 to 7 tiles away.
- The king: one for each player, 6 to 7 tiles away.
- The castle: one for each player, 10 to 11 tiles away.

```rms
if REGICIDE
create_object VILLAGER {
  number_of_objects 7
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 7
}

create_object KING {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 7
}

create_object CASTLE {
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 11
}
endif
```

## 4. From New Forest Maze 256x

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

## 5. From Great Plains

- The king: one for each player, at least 4 tiles from the players.
- The castle: one for each player, 8 to 16 tiles away.

```rms
if REGICIDE
create_object KING {
  set_place_for_every_player
  min_distance_to_players 4
  find_closest
}

create_object CASTLE {
  set_place_for_every_player
  min_distance_to_players 8
  max_distance_to_players 16
  find_closest
}
endif
```

## 6. From ZN@AnyWallArena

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

## 7. From ZN@Antarctica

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

## 8. From CARRIBBEAN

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

## 9. From ZN@BF_RandomRiver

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

## 10. From ZN@UrbanBrawl

- The king: one for each player, at least 6 tiles from the players.
- Villagers: 7 for each player, 6 to 8 tiles away.
- The castle: one for each player, at least 8 tiles from the players.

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
  set_circular_placement
  find_closest
  min_distance_group_placement 4
  terrain_to_place_on ROAD
}
endif
```

## 11. From ZN@SnowArabia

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

## 12. From ZN@BF_Rivers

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
