# Relics

Section `<OBJECTS_GENERATION>`. Relics belong to nobody, so no player line is needed.

## 1. From SY_Wet Web

- Relics: 5, at least 25 tiles from the players, and 25 tiles between the groups.

```rms
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 25
  set_gaia_object_only
  temp_min_distance_group_placement 25
}
```

## 2. From AfricanClearing

- Relics: 1, at least 36 tiles from the players.

```rms
create_object RELIC {
  number_of_objects 1
  set_gaia_object_only
  min_distance_group_placement 2
  min_distance_to_players 36
}
```

## 3. From SYNC_Shallow_Web

- Relics: 5, at least 20 tiles from the players, and 40 tiles between the groups.

```rms
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 20
  set_gaia_object_only
  temp_min_distance_group_placement 40
  terrain_to_place_on SHALLOW
}
```

## 4. From WiC Contest Map Pack v1.0

- Relics: 5, at least 25 tiles from the players, and 25 tiles between the groups.

```rms
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 25
  set_gaia_object_only
  temp_min_distance_group_placement 25
  terrain_to_place_on SNOW
}
```

## 5. From Atacama

- Relics: 1, at least 32 tiles from the players.

```rms
create_object RELIC {
  number_of_objects 1
  terrain_to_place_on LAYER_C
  set_gaia_object_only
  min_distance_group_placement 2
  min_distance_to_players 32
  place_on_forest_zone
}
```

## 6. From CM_Hunger Games

- Relics: 5 groups of 1 before scaling, and the number grows with the size of the map, at least 16 tiles from the players, and 60 tiles between the groups.

```rms
create_object RELIC {
  number_of_objects 1
  number_of_groups 5
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_group_placement 4
  temp_min_distance_group_placement 60
  terrain_to_place_on GRASS2
  min_distance_to_players 16
}
```

## 7. From EGC_Chaos

- Relics: 5, at least 25 tiles from the players, and 20 tiles between the groups.

```rms
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 25
  set_gaia_object_only
  temp_min_distance_group_placement 20
}
```

## 8. From WiC_Golden_Hill

- Relics: 5 groups of 1, at least 25 tiles from the players.

```rms
create_object RELIC {
  number_of_objects 1
  number_of_groups 5
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 25
  min_distance_group_placement 20
}
```
