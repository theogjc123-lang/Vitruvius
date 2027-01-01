# Hills

Section `<ELEVATION_GENERATION>`. Hills see only the grounds laid in `<LAND_GENERATION>`, for the forests come later.

## 1. From SYNC_Microphone

- Hills up to 3 high, in 15 groups, on GRASS2 only.

```rms
create_elevation 3 {
  base_terrain GRASS2
  number_of_tiles 500
  number_of_clumps 15
  set_scale_by_groups
}
```

## 2. From ROCKY_POUND

- Hills up to 3 high, in 24 groups, on DIRT only.

```rms
create_elevation 3 {
  base_terrain DIRT
  number_of_tiles 1250
  number_of_clumps 24
  set_scale_by_groups
}
```

## 3. From SYNC_Golden_Crater

- Hills up to 7 high, in 100 groups, on DIRT only.

```rms
create_elevation 7 {
  base_terrain DIRT
  number_of_tiles 2500
  number_of_clumps 100
  set_scale_by_groups
}
```

## 4. From EPICENTER

- Hills up to 4 high, in 32 groups, on GRASS only.

```rms
create_elevation 4 {
  base_terrain GRASS
  number_of_tiles 2500
  number_of_clumps 32
  set_scale_by_groups
}
```

## 5. From WiC_Ancient Lake_v4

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

## 6. From ES@Sherwood_Forest_v2

- Hills up to 3 high, in 10 groups, on LEAVES only.

```rms
create_elevation 3 {
  base_terrain LEAVES
  number_of_clumps 10
  number_of_tiles 600
  set_scale_by_groups
}
```

## 7. From special_map_theeye

- Hills up to 3 high, in 14 groups, on DIRT only.

```rms
create_elevation 3 {
  base_terrain DIRT
  number_of_clumps 14
  number_of_tiles 2000
  enable_balanced_elevation
}
```

## 8. From CROP_CIRCLES

- Hills up to 2 high, in 24 groups, on GRASS3 only.

```rms
create_elevation 2 {
  base_terrain GRASS3
  number_of_tiles 1250
  number_of_clumps 24
  set_scale_by_groups
}
```

## 9. From EMIGRATION

- Hills up to 7 high, in 50 groups, on GRASS only.

```rms
create_elevation 7 {
  base_terrain GRASS
  number_of_clumps 50
  number_of_tiles 200
  set_scale_by_groups
}
```

## 10. From WiC_Yucatan_v2(MR)

- Hills up to 4 high, in 10 groups, on GRASS3 only.

```rms
create_elevation 4 {
  base_terrain GRASS3
  number_of_clumps 10
  number_of_tiles 2000
  set_scale_by_groups
}
```

## 11. From BR_ElDorado

- Hills up to 4 high, in 200 groups, on DLC_JUNGLEGRASS only.

```rms
create_elevation 4 {
  base_terrain DLC_JUNGLEGRASS
  number_of_clumps 200
  number_of_tiles 999
  enable_balanced_elevation
}
```

## 12. From BR_ElDorado

- Hills up to 4 high, in 1 groups, on GRASS2 only.

```rms
create_elevation 4 {
  base_terrain GRASS2
  number_of_clumps 1
  number_of_tiles 2
  enable_balanced_elevation
}
```
