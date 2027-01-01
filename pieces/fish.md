# Fish

Section `<OBJECTS_GENERATION>`. It needs water on the map, or nothing is placed.

## 1. From real_world_byzantium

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

## 2. From WiC_Map_Pack_v4

- `SHORE_FISH`: 25 before scaling, and the number grows with the size of the map.
- `DORADO`: 19 before scaling, and the number grows with the size of the map.
- `MARLIN2`: 6 before scaling, and the number grows with the size of the map.

```rms
create_object SHORE_FISH {
  number_of_objects 25
  set_scaling_to_map_size
  min_distance_group_placement 5
  set_gaia_object_only
}

create_object DORADO {
  number_of_objects 19
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 5
  min_distance_group_placement 4
}

create_object MARLIN2 {
  number_of_objects 6
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 10
  max_distance_to_other_zones 7
}
```

## 3. From CM_Hunger Games

- `SHORE_FISH`: 25 before scaling, and the number grows with the size of the map.
- `SNAPPER`: 6 before scaling, and the number grows with the size of the map.

```rms
create_object SHORE_FISH {
  number_of_objects 25
  set_scaling_to_map_size
  min_distance_group_placement 5
  set_gaia_object_only
}

create_object SNAPPER {
  number_of_objects 6
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 4
  min_distance_group_placement 6
}
```

## 4. From GigaRandom(Standard)

- `DORADO`: 22 before scaling, and the number grows with the size of the map.
- `MARLIN2`: 6 before scaling, and the number grows with the size of the map.
- `SHORE_FISH`: 25 before scaling, and the number grows with the size of the map.

```rms
create_object DORADO {
  number_of_objects 22
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 5
  min_distance_group_placement 4
}

create_object MARLIN2 {
  number_of_objects 6
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 10
  max_distance_to_other_zones 7
}

create_object SHORE_FISH {
  number_of_objects 25
  set_scaling_to_map_size
  min_distance_group_placement 5
  set_gaia_object_only
}
```

## 5. From CM_Atoll

- `SHORE_FISH`: 25 before scaling, and the number grows with the size of the map.
- `MARLIN1`: 5 groups of 1 before scaling, and the number grows with the size of the map.
- `MARLIN2`: 5 groups of 1 before scaling, and the number grows with the size of the map.

```rms
create_object SHORE_FISH {
  number_of_objects 25
  set_scaling_to_map_size
  min_distance_group_placement 5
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

## 6. From real_world_nippon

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

## 7. From GigaRandom(Standard)

- `SNAPPER`: 40 before scaling, and the number grows with the size of the map, and 5 tiles between the groups.
- `SHORE_FISH`: 20 before scaling, and the number grows with the size of the map, and 7 tiles between the groups.

```rms
create_object SNAPPER {
  number_of_objects 40
  set_gaia_object_only
  min_distance_group_placement 2
  temp_min_distance_group_placement 5
  set_scaling_to_map_size
}

create_object SHORE_FISH {
  number_of_objects 20
  set_gaia_object_only
  temp_min_distance_group_placement 7
  set_scaling_to_map_size
}
```

## 8. From MRC_Ring Nomad v2.1

- `SHORE_FISH`: 100 before scaling, and the number grows with the size of the map, and 7 tiles between the groups.
- `TUNA`: 100 before scaling, and the number grows with the size of the map.

```rms
create_object SHORE_FISH {
  number_of_objects 100
  min_distance_group_placement 3
  temp_min_distance_group_placement 7
  set_gaia_object_only
  set_scaling_to_map_size
}

create_object TUNA {
  number_of_objects 100
  set_gaia_object_only
  min_distance_group_placement 5
  set_scaling_to_map_size
  max_distance_to_other_zones 3
}
```

## 9. From SYNC_Team_Islands

- `SHORE_FISH`: 35 before scaling, and the number grows with the size of the map, and 4 tiles between the groups.
- `SALMON`: 30 before scaling, and the number grows with the size of the map, and 6 tiles between the groups.
- `MARLIN1`: 15 before scaling, and the number grows with the size of the map, and 6 tiles between the groups.

```rms
create_object SHORE_FISH {
  number_of_objects 35
  set_scaling_to_map_size
  set_gaia_object_only
  temp_min_distance_group_placement 4
  min_distance_group_placement 3
}

create_object SALMON {
  number_of_objects 30
  set_scaling_to_map_size
  set_gaia_object_only
  temp_min_distance_group_placement 6
  min_distance_group_placement 3
  terrain_to_place_on MED_WATER
}

create_object MARLIN1 {
  number_of_objects 15
  set_scaling_to_map_size
  set_gaia_object_only
  temp_min_distance_group_placement 6
  min_distance_group_placement 3
  terrain_to_place_on MED_WATER
}
```

## 10. From GigaRandom(Standard)

- `SHORE_FISH`: 28 before scaling, and the number grows with the size of the map, and 7 tiles between the groups.
- `SNAPPER`: 30 before scaling, and the number grows with the size of the map.
- `SNAPPER`: 30 before scaling, and the number grows with the size of the map.

```rms
create_object SHORE_FISH {
  number_of_objects 28
  min_distance_group_placement 3
  temp_min_distance_group_placement 7
  set_gaia_object_only
  set_scaling_to_map_size
  terrain_to_place_on WATER
}

create_object SNAPPER {
  number_of_objects 30
  set_gaia_object_only
  min_distance_group_placement 7
  set_scaling_to_map_size
  terrain_to_place_on WATER
}

create_object SNAPPER {
  number_of_objects 30
  set_gaia_object_only
  min_distance_group_placement 7
  set_scaling_to_map_size
  terrain_to_place_on MED_WATER
}
```

## 11. From CM_Atoll

- `SHORE_FISH`: 30 before scaling, and the number grows with the size of the map.
- `MARLIN1`: 5 groups of 1 before scaling, and the number grows with the size of the map.
- `MARLIN2`: 5 groups of 1 before scaling, and the number grows with the size of the map.

```rms
create_object SHORE_FISH {
  number_of_objects 30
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

## 12. From GigaRandom(Standard)

- `DORADO`: 30 before scaling, and the number grows with the size of the map, and 5 tiles between the groups.
- `SHORE_FISH`: 20 before scaling, and the number grows with the size of the map, and 5 tiles between the groups.

```rms
create_object DORADO {
  number_of_objects 30
  set_gaia_object_only
  set_scaling_to_map_size
  temp_min_distance_group_placement 5
  max_distance_to_other_zones 2
  terrain_to_place_on WATER
}

create_object SHORE_FISH {
  number_of_objects 20
  set_gaia_object_only
  set_scaling_to_map_size
  temp_min_distance_group_placement 5
}
```
