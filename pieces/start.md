# The start: Town Center, villagers, scout

Section `<OBJECTS_GENERATION>`. The players need a land of their own, `create_player_lands`, or nobody is placed.

## 1. From ZN@BF_Rivers

- Town Center: one for each player, on the very spot where the player begins.
- Villagers: as many as the civilization should have (no number is written), for each player, 5 to 7 tiles away.
- The scout: one for each player, 5 to 7 tiles away.

```rms
create_object TOWN_CENTER {
  max_distance_to_players 0
  set_place_for_every_player
}

create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 5
  max_distance_to_players 7
  set_circular_placement
  min_distance_group_placement 1
}

create_object SCOUT {
  set_place_for_every_player
  min_distance_to_players 5
  max_distance_to_players 7
  set_circular_placement
  min_distance_group_placement 1
}
```

## 2. From New Forest Maze 256x

- Town Center: one for each player, on the very spot where the player begins.
- Villagers: as many as the civilization should have (no number is written), for each player, 6 tiles away.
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

## 3. From SYNC_Arabia

- Town Center: one for each player, on the very spot where the player begins.
- Villagers: as many as the civilization should have (no number is written), for each player, 6 to 7 tiles away.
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

## 4. From SYNC_Migration

- Town Center: one for each player, on the very spot where the player begins.
- Villagers: as many as the civilization should have (no number is written), for each player, 6 to 7 tiles away.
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

## 5. From WSVG_Migration

- Town Center: one for each player, on the very spot where the player begins.
- Villagers: as many as the civilization should have (no number is written), for each player, 6 tiles away.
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

## 6. From SY_Ripples

- Town Center: one for each player, on the very spot where the player begins.
- Villagers: as many as the civilization should have (no number is written), for each player, 6 tiles away.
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

## 7. From SYNC_Chaos_Pit

- Town Center: one for each player, on the very spot where the player begins.
- Villagers: as many as the civilization should have (no number is written), for each player, 6 to 7 tiles away.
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

## 8. From ES@ParadiseIsland_v2

- Town Center: one for each player, on the very spot where the player begins.
- Villagers: as many as the civilization should have (no number is written), for each player, 5 tiles away.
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

## 9. From ES@Shipwreck_v2

- Town Center: one for each player, on the very spot where the player begins.
- Villagers: as many as the civilization should have (no number is written), for each player, 5 tiles away.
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

## 10. From MRC_Mountainside v1.4

- Town Center: one for each player, on the very spot where the player begins.
- The scout: one for each player, 7 to 9 tiles away.
- Villagers: as many as the civilization should have (no number is written), for each player, 6 tiles away.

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

## 11. From CM_Houseboat_v2

- Town Center: one for each player, on the very spot where the player begins.
- Villagers: as many as the civilization should have (no number is written), for each player, 3 to 5 tiles away.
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

## 12. From ZN@CoastalBeaches

- Town Center: one for each player, on the very spot where the player begins.
- Villagers: as many as the civilization should have (no number is written), for each player, 5 to 7 tiles away.
- The scout: one for each player, 6 to 8 tiles away.

```rms
create_object TOWN_CENTER {
  set_place_for_every_player
  max_distance_to_players 0
}

create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 5
  max_distance_to_players 7
  set_circular_placement
  min_distance_group_placement 1
}

create_object SCOUT {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
  set_circular_placement
  min_distance_group_placement 1
}
```
