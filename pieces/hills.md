# Hills

Section `<ELEVATION_GENERATION>`. Hills see only the grounds laid in `<LAND_GENERATION>`, for the forests come later.

## 1. From GigaRandom(Standard)

- Hills up to 2 high, in 24 groups, on GRASS3 only.

```rms
create_elevation 2 {
  base_terrain GRASS3
  number_of_tiles 1250
  number_of_clumps 24
  set_scale_by_groups
}
```

## 2. From GigaRandom(Standard)

- Hills up to 6 high, in 50 groups, on GRASS only.

```rms
create_elevation 6 {
  base_terrain GRASS
  number_of_clumps 50
  number_of_tiles 100
  set_scale_by_size
}
```

## 3. From GigaRandom(Standard)

- Hills up to 3 high, in 24 groups, on DIRT only.

```rms
create_elevation 3 {
  base_terrain DIRT
  number_of_tiles 1250
  number_of_clumps 24
  set_scale_by_groups
}
```

## 4. From GigaRandom(Standard)

- Hills up to 2 high, in 32 groups, on DIRT only.

```rms
create_elevation 2 {
  base_terrain DIRT
  number_of_tiles 1250
  number_of_clumps 32
  set_scale_by_groups
}
```

## 5. From WiC Contest Map Pack v1.0

- Hills up to 1 high, in 1 groups, on DIRT only.

```rms
create_elevation 1 {
  base_terrain DIRT
  number_of_clumps 1
  number_of_tiles 250
}
```

## 6. From WiC_Ancient Lake_v4

- Hills up to 4 high, in 50 groups, on GRASS only.
- Hills up to 5 high, in 50 groups, on DIRT only.

```rms
create_elevation 4 {
  base_terrain GRASS
  number_of_clumps 50
  number_of_tiles 750
  set_scale_by_groups
}

create_elevation 5 {
  base_terrain DIRT
  number_of_clumps 50
  number_of_tiles 750
  set_scale_by_groups
}
```

## 7. From CM_Atoll

- Hills up to 4 high, in 10 groups, on GRASS3 only.

```rms
create_elevation 4 {
  base_terrain GRASS3
  number_of_clumps 10
  number_of_tiles 2000
  set_scale_by_groups
}
```

## 8. From BR_ElDorado

- Hills up to 4 high, in 99 groups, on DLC_JUNGLEGRASS only.

```rms
create_elevation 4 {
  base_terrain DLC_JUNGLEGRASS
  number_of_clumps 99
  number_of_tiles 999
  enable_balanced_elevation
}
```

## 9. From special_map_journeysouth

- Hills up to 7 high, in 34 groups, on DIRT2 only.
- Hills up to 3 high, in 24 groups, on LEAVES only.

```rms
create_elevation 7 {
  base_terrain DIRT2
  number_of_clumps 34
  number_of_tiles 2000
  enable_balanced_elevation
}

create_elevation 3 {
  base_terrain LEAVES
  number_of_clumps 24
  number_of_tiles 2000
  enable_balanced_elevation
}
```

## 10. From 2015 Map Pack

- Hills up to 2 high, in 32 groups, on DIRT only.

```rms
create_elevation 2 {
  base_terrain DIRT
  number_of_tiles 2500
  number_of_clumps 32
  set_scale_by_groups
}
```

## 11. From GigaRandom(Standard)

- Hills up to 3 high, in 24 groups, on ICE only.
- Hills up to 5 high, in 24 groups, on ICE only.
- Hills up to 7 high, in 24 groups, on ICE only.

```rms
create_elevation 3 {
  number_of_tiles 250
  number_of_clumps 24
  base_terrain ICE
  set_scale_by_groups
}

create_elevation 5 {
  number_of_tiles 250
  number_of_clumps 24
  base_terrain ICE
  set_scale_by_groups
}

create_elevation 7 {
  number_of_tiles 250
  number_of_clumps 24
  base_terrain ICE
  set_scale_by_groups
}
```

## 12. From special_map_junglelanes

- Hills up to 4 high, in 14 groups, on DIRT only.

```rms
create_elevation 4 {
  base_terrain DIRT
  number_of_clumps 14
  number_of_tiles 1200
  enable_balanced_elevation
}
```
