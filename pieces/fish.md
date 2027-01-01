# Fish

Section `<OBJECTS_GENERATION>`. It needs water on the map, or nothing is placed.

## 1. From SYNC_Baltic

- `SHORE_FISH`: 25 before scaling, and the number grows with the size of the map, and 4 tiles between the groups.
- `SALMON`: 18 before scaling, and the number grows with the size of the map, and 6 tiles between the groups.
- `TUNA`: 12 before scaling, and the number grows with the size of the map, and 6 tiles between the groups.

```rms
create_object SHORE_FISH {
  number_of_objects 25
  set_scaling_to_map_size
  set_gaia_object_only
  temp_min_distance_group_placement 4
  min_distance_group_placement 3
}

create_object SALMON {
  number_of_objects 18
  set_scaling_to_map_size
  set_gaia_object_only
  temp_min_distance_group_placement 6
  min_distance_group_placement 3
  terrain_to_place_on MED_WATER
}

create_object TUNA {
  number_of_objects 12
  set_scaling_to_map_size
  set_gaia_object_only
  temp_min_distance_group_placement 6
  min_distance_group_placement 3
  terrain_to_place_on MED_WATER
}
```

## 2. From SYNC_Golden_Hill

- `SHORE_FISH`: 40 before scaling, and the number grows with the size of the map, and 3 tiles between the groups.
- `DORADO`: 25 before scaling, and the number grows with the size of the map, and 5 tiles between the groups.

```rms
create_object SHORE_FISH {
  number_of_objects 40
  set_scaling_to_map_size
  set_gaia_object_only
  temp_min_distance_group_placement 3
  min_distance_group_placement 3
}

create_object DORADO {
  number_of_objects 25
  set_scaling_to_map_size
  set_gaia_object_only
  temp_min_distance_group_placement 5
  min_distance_group_placement 3
  terrain_to_place_on MED_WATER
}
```

## 3. From real_world_nippon

- `TUNA`: 15 before scaling, and the number grows with the size of the map.
- `SNAPPER`: 10 before scaling, and the number grows with the size of the map.
- `SHORE_FISH`: 25 before scaling, and the number grows with the size of the map.
- `MARLIN1`: 5 groups of 1 before scaling, and the number grows with the size of the map.
- `MARLIN2`: 5 groups of 1 before scaling, and the number grows with the size of the map.

```rms
create_object TUNA {
  number_of_objects 15
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 4
}

create_object SNAPPER {
  number_of_objects 10
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 4
}

create_object SHORE_FISH {
  number_of_objects 25
  set_scaling_to_map_size
  min_distance_group_placement 3
  set_gaia_object_only
}

create_object MARLIN1 {
  number_of_groups 5
  number_of_objects 1
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 10
  max_distance_to_other_zones 7
}

create_object MARLIN2 {
  number_of_groups 5
  number_of_objects 1
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 10
  max_distance_to_other_zones 7
}
```

## 4. From SYNC_Twin_Puddles

- `SHORE_FISH`: 25 before scaling, and the number grows with the size of the map, and 4 tiles between the groups.
- `SALMON`: 20 before scaling, and the number grows with the size of the map, and 5 tiles between the groups.

```rms
create_object SHORE_FISH {
  number_of_objects 25
  set_scaling_to_map_size
  set_gaia_object_only
  temp_min_distance_group_placement 4
  min_distance_group_placement 3
}

create_object SALMON {
  number_of_objects 20
  set_scaling_to_map_size
  set_gaia_object_only
  temp_min_distance_group_placement 5
  min_distance_group_placement 3
  terrain_to_place_on MED_WATER
}
```

## 5. From real_world_byzantium

- `DORADO`: 15 before scaling, and the number grows with the size of the map.
- `SNAPPER`: 10 before scaling, and the number grows with the size of the map.
- `SHORE_FISH`: 25 before scaling, and the number grows with the size of the map.
- `MARLIN1`: 5 groups of 1 before scaling, and the number grows with the size of the map.
- `MARLIN2`: 5 groups of 1 before scaling, and the number grows with the size of the map.

```rms
create_object DORADO {
  number_of_objects 15
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 4
}

create_object SNAPPER {
  number_of_objects 10
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 4
}

create_object SHORE_FISH {
  number_of_objects 25
  set_scaling_to_map_size
  min_distance_group_placement 3
  set_gaia_object_only
}

create_object MARLIN1 {
  number_of_groups 5
  number_of_objects 1
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 10
  max_distance_to_other_zones 7
}

create_object MARLIN2 {
  number_of_groups 5
  number_of_objects 1
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 10
  max_distance_to_other_zones 7
}
```

## 6. From SYNC_Cross

- `SHORE_FISH`: 30 before scaling, and the number grows with the size of the map, and 4 tiles between the groups.
- `DORADO`: 25 before scaling, and the number grows with the size of the map, and 4 tiles between the groups.
- `SALMON`: 20 before scaling, and the number grows with the size of the map, and 5 tiles between the groups.
- `MARLIN1`: 15 before scaling, and the number grows with the size of the map, and 6 tiles between the groups.

```rms
create_object SHORE_FISH {
  number_of_objects 30
  set_scaling_to_map_size
  set_gaia_object_only
  temp_min_distance_group_placement 4
}

create_object DORADO {
  number_of_objects 25
  set_scaling_to_map_size
  set_gaia_object_only
  temp_min_distance_group_placement 4
  min_distance_group_placement 2
  terrain_to_place_on WATER
}

create_object SALMON {
  number_of_objects 20
  set_scaling_to_map_size
  set_gaia_object_only
  temp_min_distance_group_placement 5
  min_distance_group_placement 2
  terrain_to_place_on MED_WATER
}

create_object MARLIN1 {
  number_of_objects 15
  set_scaling_to_map_size
  set_gaia_object_only
  temp_min_distance_group_placement 6
  min_distance_group_placement 2
  terrain_to_place_on DEEP_WATER
}
```

## 7. From GOLDEN_ATOLL

- `SHORE_FISH`: 28 before scaling, and the number grows with the size of the map, and 7 tiles between the groups.
- `SNAPPER`: 30 before scaling, and the number grows with the size of the map, and 7 tiles between the groups.

```rms
create_object SHORE_FISH {
  number_of_objects 28
  temp_min_distance_group_placement 7
  set_gaia_object_only
  set_scaling_to_map_size
}

create_object SNAPPER {
  number_of_objects 30
  set_gaia_object_only
  temp_min_distance_group_placement 7
  set_scaling_to_map_size
}
```

## 8. From CM_Burning Plains_v2

- `SHORE_FISH`: 8 before scaling, and the number grows with the size of the map.
- `SALMON`: 15 before scaling, and the number grows with the size of the map.
- `MARLIN1`: 3 groups of 1 before scaling, and the number grows with the size of the map.
- `MARLIN2`: 2 groups of 1 before scaling, and the number grows with the size of the map.

```rms
create_object SHORE_FISH {
  number_of_objects 8
  min_distance_group_placement 3
  set_gaia_object_only
  set_scaling_to_map_size
}

create_object SALMON {
  number_of_objects 15
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 4
}

create_object MARLIN1 {
  number_of_groups 3
  number_of_objects 1
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 10
  max_distance_to_other_zones 7
}

create_object MARLIN2 {
  number_of_groups 2
  number_of_objects 1
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 10
  max_distance_to_other_zones 7
}
```

## 9. From SYNC_Migration

- `SHORE_FISH`: 30 before scaling, and the number grows with the size of the map, and 5 tiles between the groups.
- `DORADO`: 20 before scaling, and the number grows with the size of the map, and 6 tiles between the groups.
- `SALMON`: 16 before scaling, and the number grows with the size of the map, and 6 tiles between the groups.
- `MARLIN1`: 12 before scaling, and the number grows with the size of the map, and 8 tiles between the groups.

```rms
create_object SHORE_FISH {
  number_of_objects 30
  set_scaling_to_map_size
  set_gaia_object_only
  temp_min_distance_group_placement 5
  min_distance_group_placement 3
}

create_object DORADO {
  number_of_objects 20
  set_scaling_to_map_size
  set_gaia_object_only
  temp_min_distance_group_placement 6
  min_distance_group_placement 4
  terrain_to_place_on MED_WATER
}

create_object SALMON {
  number_of_objects 16
  set_scaling_to_map_size
  set_gaia_object_only
  temp_min_distance_group_placement 6
  min_distance_group_placement 4
  terrain_to_place_on MED_WATER
}

create_object MARLIN1 {
  number_of_objects 12
  set_scaling_to_map_size
  set_gaia_object_only
  temp_min_distance_group_placement 8
  min_distance_group_placement 6
  terrain_to_place_on MED_WATER
}
```

## 10. From EYE_OF_SAURON

- `SHORE_FISH`: 25 before scaling, and the number grows with the size of the map.
- `SHORE_FISH`: 18 before scaling, and the number grows with the size of the map.
- `SNAPPER`: 111 before scaling, and the number grows with the size of the map.

```rms
create_object SHORE_FISH {
  number_of_objects 25
  set_scaling_to_map_size
  min_distance_group_placement 5
  set_gaia_object_only
}

create_object SHORE_FISH {
  number_of_objects 18
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 4
}

create_object SNAPPER {
  number_of_objects 111
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 8
  min_distance_group_placement 8
}
```

## 11. From SYNC_Two_Rivers

- `SHORE_FISH`: 30 before scaling, and the number grows with the size of the map, and 4 tiles between the groups.
- `SALMON`: 20 before scaling, and the number grows with the size of the map, and 5 tiles between the groups.

```rms
create_object SHORE_FISH {
  number_of_objects 30
  set_scaling_to_map_size
  set_gaia_object_only
  temp_min_distance_group_placement 4
  min_distance_group_placement 3
}

create_object SALMON {
  number_of_objects 20
  set_scaling_to_map_size
  set_gaia_object_only
  temp_min_distance_group_placement 5
  min_distance_group_placement 3
  terrain_to_place_on MED_WATER
}
```

## 12. From TREE_FORTS

- `SHORE_FISH`: 100 before scaling, and the number grows with the size of the map, and 7 tiles between the groups.
- `SNAPPER`: 100 before scaling, and the number grows with the size of the map, and 12 tiles between the groups.

```rms
create_object SHORE_FISH {
  number_of_objects 100
  set_scaling_to_map_size
  set_gaia_object_only
  temp_min_distance_group_placement 7
}

create_object SNAPPER {
  number_of_objects 100
  set_scaling_to_map_size
  set_gaia_object_only
  temp_min_distance_group_placement 12
}
```
