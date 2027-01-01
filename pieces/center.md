# A land in the middle

Section `<LAND_GENERATION>`. The land of the players must leave room for it in the middle.

## 1. From Sardis

The land begins on the exact middle, `land_position 50 50`, and is made of `DLC_ROADGRAVEL`.

```rms
create_land {
  terrain_type DLC_ROADGRAVEL
  land_percent 100
  land_position 50 50
  land_id 1
  clumping_factor 35
  other_zone_avoidance_distance 1
}
```

## 2. From ZN@HiddenLake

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

## 3. From ZN@Starfish

The land begins on the exact middle, `land_position 50 50`, and is made of `GRAVEL_DESERT`.

```rms
create_land {
  terrain_type GRAVEL_DESERT
  land_percent 100
  base_size 1
  top_border 22
  right_border 22
  left_border 22
  bottom_border 22
  border_fuzziness 100
  land_position 50 50
}
```

## 4. From AmazonTunnel

The land begins on the exact middle, `land_position 50 50`, and is made of `LAYER_A`.

```rms
create_land {
  terrain_type LAYER_A
  number_of_tiles 0
  base_size 0
  land_position 50 50
  land_id 40
}
```

## 5. From ZN@Wheel

The land begins on the exact middle, `land_position 50 50`, and is made of `DLC_RAINFOREST`.

```rms
create_land {
  land_percent 100
  terrain_type DLC_RAINFOREST
  land_position 50 50
  left_border 22
  right_border 22
  top_border 22
  bottom_border 22
}
```

## 6. From Kilimanjaro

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

## 7. From BR_FallofAxum

The land begins on the exact middle, `land_position 50 50`, and is made of `DIRT`.

```rms
create_land {
  terrain_type DIRT
  number_of_tiles 0
  base_size 1
  base_elevation 7
  land_position 50 50
  zone 4
}
```

## 8. From AmazonTunnel

The land begins on the exact middle, `land_position 50 50`, and is made of `LAYER_A`.

```rms
create_land {
  terrain_type LAYER_A
  land_percent 1
  base_size 2
  land_position 50 50
}
```

## 9. From ZN@RingNomad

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

## 10. From BR_TheMajapahitEmpire

The land begins on the exact middle, `land_position 50 50`, and is made of `DLC_DESERTGRAVEL`.

```rms
create_land {
  terrain_type DLC_DESERTGRAVEL
  number_of_tiles 12
  land_position 50 50
  base_size 0
  zone 98
  other_zone_avoidance_distance 0
}
```

## 11. From ZN@Mesas

The land begins on the exact middle, `land_position 50 50`, and is made of `ICE`.

```rms
create_land {
  terrain_type ICE
  land_percent 100
  zone 1
  land_position 50 50
  left_border 18
  top_border 18
  right_border 18
  bottom_border 18
  clumping_factor 1
}
```

## 12. From Ruin Rumble

The land begins on the exact middle, `land_position 50 50`, and is made of `DLC_ROADGRAVEL`.

```rms
create_land {
  terrain_type DLC_ROADGRAVEL
  land_percent 100
  land_position 50 50
  left_border 28
  right_border 28
  top_border 28
  bottom_border 28
  border_fuzziness 100
  clumping_factor 40
  land_id 11
}
```
