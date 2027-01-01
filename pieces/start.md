# The start: Town Center, villagers, scout

Section `<OBJECTS_GENERATION>`. The players need a land of their own, `create_player_lands`, or nobody is placed.

## 1. From WiC Contest Map Pack v1.0

- Town Center: one for each player, on the very spot where the player begins.
- Villagers: as many as the civilization should have, for no number is written for each player, 6 tiles away.
- The scout: 2 for each player, 7 to 9 tiles away.

```rms
create_object TOWN_CENTER {
  set_place_for_every_player
  group_placement_radius 18
  min_distance_to_players 0
  max_distance_to_players 0
}

create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 6
}

create_object SCOUT {
  number_of_objects 2
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}
```

## 2. From New Forest Maze 256x

- Town Center: one for each player, on the very spot where the player begins.
- Villagers: as many as the civilization should have, for no number is written for each player, 6 tiles away.
- The scout: 1 for each player, 7 to 9 tiles away.

```rms
create_object TOWN_CENTER {
  set_place_for_every_player
  group_placement_radius 18
  min_distance_to_players 0
  max_distance_to_players 0
}

create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 6
}

create_object SCOUT {
  number_of_objects 1
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}
```

## 3. From WiC Contest Map Pack v1.0

- Town Center: one for each player, on the very spot where the player begins.
- Villagers: as many as the civilization should have, for no number is written for each player, 6 tiles away.
- The scout: 1 for each player, 7 to 9 tiles away.

```rms
create_object TOWN_CENTER {
  set_place_for_every_player
  group_placement_radius 10
  min_distance_to_players 0
  max_distance_to_players 0
}

create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 6
}

create_object SCOUT {
  number_of_objects 1
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}
```

## 4. From ES@ParadiseIsland_v2

- Town Center: one for each player, on the very spot where the player begins.
- Villagers: as many as the civilization should have, for no number is written for each player, 5 tiles away.
- The scout: 1 for each player, 7 to 9 tiles away.

```rms
create_object TOWN_CENTER {
  set_place_for_every_player
  group_placement_radius 18
  min_distance_to_players 0
  max_distance_to_players 0
}

create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 5
  max_distance_to_players 5
}

create_object SCOUT {
  number_of_objects 1
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}
```

## 5. From SYNC_Chaos_Pit

- Town Center: one for each player, on the very spot where the player begins.
- Villagers: as many as the civilization should have, for no number is written for each player, 6 to 7 tiles away.
- The scout: 1 for each player, 8 to 9 tiles away.

```rms
create_object TOWN_CENTER {
  set_place_for_every_player
  min_distance_to_players 0
  max_distance_to_players 0
}

create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 7
}

create_object SCOUT {
  number_of_objects 1
  set_place_for_every_player
  min_distance_to_players 8
  max_distance_to_players 9
}
```

## 6. From SY_Ripples

- Town Center: one for each player, on the very spot where the player begins.
- Villagers: as many as the civilization should have, for no number is written for each player, 6 tiles away.
- The scout: one for each player, 7 to 9 tiles away.

```rms
create_object TOWN_CENTER {
  set_place_for_every_player
  min_distance_to_players 0
  max_distance_to_players 0
}

create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 6
}

create_object SCOUT {
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}
```

## 7. From WSVG_Migration

- Town Center: one for each player, on the very spot where the player begins.
- Villagers: as many as the civilization should have, for no number is written for each player, 6 tiles away.
- The scout: 1 for each player, 7 to 9 tiles away.

```rms
create_object TOWN_CENTER {
  set_place_for_every_player
  group_placement_radius 14
  min_distance_to_players 0
  max_distance_to_players 0
}

create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 6
}

create_object SCOUT {
  number_of_objects 1
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}
```

## 8. From ES@Shipwreck_v2

- Town Center: one for each player, on the very spot where the player begins.
- Villagers: as many as the civilization should have, for no number is written for each player, 5 tiles away.
- The scout: 1 for each player, 6 to 8 tiles away.

```rms
create_object TOWN_CENTER {
  set_place_for_every_player
  group_placement_radius 18
  min_distance_to_players 0
  max_distance_to_players 0
}

create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 5
  max_distance_to_players 5
}

create_object SCOUT {
  number_of_objects 1
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
}
```

## 9. From SYNC_Black_Forest

- Town Center: one for each player, on the very spot where the player begins.
- Villagers: as many as the civilization should have, for no number is written for each player, 6 to 7 tiles away.
- The scout: 1 for each player, 8 to 9 tiles away.

```rms
create_object TOWN_CENTER {
  set_place_for_every_player
  group_placement_radius 18
  min_distance_to_players 0
  max_distance_to_players 0
}

create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 7
}

create_object SCOUT {
  number_of_objects 1
  set_place_for_every_player
  min_distance_to_players 8
  max_distance_to_players 9
}
```

## 10. From SYNC_Migration

- Town Center: one for each player, on the very spot where the player begins.
- Villagers: as many as the civilization should have, for no number is written for each player, 6 to 7 tiles away.
- The scout: 1 for each player, 8 to 9 tiles away.

```rms
create_object TOWN_CENTER {
  set_place_for_every_player
  group_placement_radius 18
  min_distance_to_players 0
  max_distance_to_players 0
  min_distance_group_placement 2
}

create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 7
  min_distance_group_placement 2
}

create_object SCOUT {
  number_of_objects 1
  set_place_for_every_player
  min_distance_to_players 8
  max_distance_to_players 9
}
```

## 11. From WiC Contest Map Pack v1.0

- Town Center: one for each player, on the very spot where the player begins.
- The scout: one for each player, 7 to 9 tiles away.
- Villagers: as many as the civilization should have, for no number is written for each player, 6 tiles away.

```rms
create_object TOWN_CENTER {
  set_place_for_every_player
  min_distance_to_players 0
  max_distance_to_players 0
}

create_object SCOUT {
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}

create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 6
}
```

## 12. From CM_Houseboat_v2

- Town Center: one for each player, on the very spot where the player begins.
- Villagers: as many as the civilization should have, for no number is written for each player, 3 to 5 tiles away.
- The scout: 1 for each player, 3 to 5 tiles away.

```rms
create_object TOWN_CENTER {
  set_place_for_every_player
  min_distance_to_players 0
  max_distance_to_players 0
}

create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 3
  max_distance_to_players 5
}

create_object SCOUT {
  number_of_objects 1
  set_place_for_every_player
  min_distance_to_players 3
  max_distance_to_players 5
}
```
