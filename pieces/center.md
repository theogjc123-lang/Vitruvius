# A land in the middle

Section `<LAND_GENERATION>`. The land of the players must leave room for it in the middle.

## 1. From SYNC_Team_Acropolis

The land begins on the exact middle, `land_position 50 50`, and is made of `DESERT`.

```rms
create_land {
  terrain_type DESERT
  base_elevation 0
  land_position 50 50
  base_size 12
  left_border 42
  right_border 42
  top_border 42
  bottom_border 42
}
```

## 2. From ZN@Danakil

The land begins on the exact middle, `land_position 50 50`, and is made of `DLC_DRYGRASS`.

```rms
create_land {
  terrain_type DLC_DRYGRASS
  land_percent 15
  right_border 35
  left_border 35
  top_border 35
  bottom_border 35
  base_size 14
  zone 1
  land_id 1
  land_position 50 50
  base_elevation 4
}
```

## 3. From ZN@HiddenLake

The land begins on the exact middle, `land_position 50 50`, and is made of `PALM_DESERT`.

```rms
create_land {
  terrain_type PALM_DESERT
  land_percent 100
  base_size 1
  top_border 38
  right_border 38
  left_border 38
  bottom_border 38
  border_fuzziness 100
  land_position 50 50
  zone 2
  land_id 2
  other_zone_avoidance_distance 2
}
```

## 4. From ZN@RingNomad

The land begins on the exact middle, `land_position 50 50`, and is made of `GRASS2`.

```rms
create_land {
  land_percent 100
  terrain_type GRASS2
  land_position 50 50
  left_border 22
  right_border 22
  top_border 22
  bottom_border 22
}
```

## 5. From Metropolis

The land begins on the exact middle, `land_position 50 50`, and is made of `WATER_SHALLOW`.

```rms
create_land {
  terrain_type WATER_SHALLOW
  land_percent 100
  base_size 2
  top_border 28
  left_border 28
  right_border 28
  bottom_border 28
  border_fuzziness 8
  land_position 50 50
  land_id 420
}
```

## 6. From Loch Ness

The land begins on the exact middle, `land_position 50 50`, and is made of `SHALLOWS`.

```rms
create_land {
  terrain_type SHALLOWS
  number_of_tiles 0
  base_size 0
  land_position 50 50
  land_id 420
}
```

## 7. From ZN@PerfectForest

The land begins on the exact middle, `land_position 50 50`, and is made of `GRASS2`.

```rms
create_land {
  terrain_type GRASS2
  number_of_tiles 641
  base_size 10
  land_position 50 50
}
```

## 8. From ZN@GlacialSprings

The land begins on the exact middle, `land_position 50 50`, and is made of `DESERT`.

```rms
create_land {
  terrain_type DESERT
  land_percent 100
  base_size 1
  top_border 45
  right_border 45
  left_border 45
  bottom_border 45
  border_fuzziness 100
  base_elevation 7
  land_position 50 50
  zone 1
  other_zone_avoidance_distance 2
}
```

## 9. From Kilimanjaro

The land begins on the exact middle, `land_position 50 50`, and is made of `SNOW`.

```rms
create_land {
  terrain_type SNOW
  land_percent 100
  base_size 4
  top_border 38
  left_border 38
  right_border 38
  bottom_border 38
  base_elevation 10
  land_position 50 50
  land_id 420
}
```

## 10. From Paradise Island

The land begins on the exact middle, `land_position 50 50`, and is made of `SHALLOWS`.

```rms
create_land {
  terrain_type SHALLOWS
  land_percent 100
  base_size 2
  clumping_factor 15
  top_border 44
  left_border 44
  right_border 44
  bottom_border 44
  land_position 50 50
  land_id 420
}
```

## 11. From ZN@Meteor

The land begins on the exact middle, `land_position 50 50`, and is made of `DIRT`.

```rms
create_land {
  terrain_type DIRT
  land_percent 100
  base_size 1
  top_border 40
  right_border 40
  left_border 40
  bottom_border 40
  border_fuzziness 100
  land_position 50 50
  land_id 2
}
```

## 12. From BR_ElDorado

The land begins on the exact middle, `land_position 50 50`, and is made of `GRASS2`.

```rms
create_land {
  terrain_type GRASS2
  number_of_tiles 6
  land_id 108
  land_position 50 50
  zone 40
}
```
