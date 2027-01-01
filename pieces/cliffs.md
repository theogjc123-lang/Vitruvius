# Cliffs

Section `<CLIFF_GENERATION>`. The section stands between the hills and the terrains.

## 1. From MOUNTAINSIDE

Between 28 and 30 cliffs.

```rms
if TINY_MAP
  min_number_of_cliffs 8
  max_number_of_cliffs 10
elseif SMALL_MAP
  min_number_of_cliffs 12
  max_number_of_cliffs 14
elseif MEDIUM_MAP
  min_number_of_cliffs 16
  max_number_of_cliffs 18
elseif LARGE_MAP
  min_number_of_cliffs 20
  max_number_of_cliffs 22
elseif HUGE_MAP
  min_number_of_cliffs 24
  max_number_of_cliffs 26
elseif GIGANTIC_MAP
  min_number_of_cliffs 28
  max_number_of_cliffs 30
endif
```

## 2. From CHEESE

Between 5 and 8 cliffs.

```rms
if TINY_MAP
  min_number_of_cliffs      4
  max_number_of_cliffs      6
  min_length_of_cliff        3
  max_length_of_cliff        6
  cliff_curliness          0
  min_distance_cliffs        3
else
  min_number_of_cliffs      5
  max_number_of_cliffs      8
  min_length_of_cliff        4
  max_length_of_cliff        10
  cliff_curliness          5
  min_distance_cliffs        3
endif
 #define STANDARD_RESOURCES
if TINY_MAP #define TEAM_RANDOM
elseif SMALL_MAP #define TEAM_RANDOM
endif
 #define TEAM_RANDOM
```

## 3. From WSVG_Migration

Between 3 and 5 cliffs.

```rms
min_number_of_cliffs 3
max_number_of_cliffs 5
min_length_of_cliff  4
max_length_of_cliff  5
cliff_curliness      10
min_distance_cliffs  3
```

## 4. From ZN@Frontier

Between 12 and 25 cliffs.

```rms
if TINY_MAP
  min_number_of_cliffs 5
  max_number_of_cliffs 11
  min_length_of_cliff 4
  max_length_of_cliff 6
  cliff_curliness 25
  min_distance_cliffs 1
elseif SMALL_MAP
  min_number_of_cliffs 8
  max_number_of_cliffs 17
  min_length_of_cliff 4
  max_length_of_cliff 7
  cliff_curliness 25
  min_distance_cliffs 1
elseif MEDIUM_MAP
  min_number_of_cliffs 11
  max_number_of_cliffs 22
  min_length_of_cliff 5
  max_length_of_cliff 8
  cliff_curliness 25
  min_distance_cliffs 1
else
  min_number_of_cliffs 12
  max_number_of_cliffs 25
  min_length_of_cliff 6
  max_length_of_cliff 18
  cliff_curliness 25
  min_distance_cliffs 1
endif
```

## 5. From ZN@Deadwood

Between 92 and 184 cliffs.

```rms
cliff_type CT_DESERT
min_distance_cliffs  5
if TINY_MAP
  min_number_of_cliffs 5
  max_number_of_cliffs 11
  min_length_of_cliff 4
  max_length_of_cliff 6
elseif SMALL_MAP
  min_number_of_cliffs 8
  max_number_of_cliffs 17
  min_length_of_cliff 4
  max_length_of_cliff 7
elseif MEDIUM_MAP
  min_number_of_cliffs 11
  max_number_of_cliffs 22
  min_length_of_cliff 5
  max_length_of_cliff 8
elseif LARGE_MAP
  min_number_of_cliffs 16
  max_number_of_cliffs 32
  min_length_of_cliff 6
  max_length_of_cliff 9
elseif HUGE_MAP
  min_number_of_cliffs 19
  max_number_of_cliffs 38
  min_length_of_cliff 6
  max_length_of_cliff 10
elseif GIGANTIC_MAP
  min_number_of_cliffs 23
  max_number_of_cliffs 46
  min_length_of_cliff 6
  max_length_of_cliff 10
elseif LUDIKRIS_MAP
  min_number_of_cliffs 92
  max_number_of_cliffs 184
  min_length_of_cliff 6
  max_length_of_cliff 10
endif
```

## 6. From Mediterranean

Between 5 and 8 cliffs.

```rms
min_number_of_cliffs 5
max_number_of_cliffs 8
min_length_of_cliff  2
max_length_of_cliff  5
cliff_curliness      10
min_distance_cliffs  3
cliff_type           CLIFF
```

## 7. From ZN@Pamirs

Between 9320 and 9320 cliffs.

```rms
cliff_curliness 5
min_distance_cliffs 3 
min_terrain_distance 0
min_number_of_cliffs 9320
max_number_of_cliffs 9320
min_length_of_cliff 4
max_length_of_cliff 8
```

## 8. From SY_Dry_Arabia

Between 10 and 15 cliffs.

```rms
min_number_of_cliffs 10
max_number_of_cliffs 15
min_length_of_cliff  3
max_length_of_cliff  10
```

## 9. From ZN@Kraken

Between 9320 and 9320 cliffs.

```rms
min_number_of_cliffs 9320
max_number_of_cliffs 9320
min_length_of_cliff 3
max_length_of_cliff 8
cliff_curliness 25
min_distance_cliffs 1
min_terrain_distance 0
cliff_type CT_SNOW
```

## 10. From ARABIA_

Between 10 and 15 cliffs.

```rms
min_number_of_cliffs 10
max_number_of_cliffs 15
min_length_of_cliff  3
max_length_of_cliff  10 #define STANDARD_RESOURCES
```

## 11. From SYNC_Scandinavia

Between 5 and 11 cliffs.

```rms
min_number_of_cliffs 5
max_number_of_cliffs 11
min_length_of_cliff 3
max_length_of_cliff 5
```

## 12. From Cliffbound

Between 0 and 0 cliffs.

```rms
  if THEME_AFRICAN
    cliff_type CT_DESERT
  elseif THEME_EASTERN
    cliff_type CT_DESERT
  endif
  if ENABLE_CLIFFS
    if TINY_MAP
      min_number_of_cliffs 2867
      max_number_of_cliffs 2867
    elseif SMALL_MAP
      min_number_of_cliffs 4301
      max_number_of_cliffs 4301
    elseif MEDIUM_MAP
      min_number_of_cliffs 5734
      max_number_of_cliffs 5734
    elseif LARGE_MAP
      min_number_of_cliffs 8192
      max_number_of_cliffs 8192
    elseif HUGE_MAP
      min_number_of_cliffs 9830
      max_number_of_cliffs 9830
    elseif GIGANTIC_MAP
      min_number_of_cliffs 11878
      max_number_of_cliffs 11878
    elseif LUDIKRIS_MAP
      min_number_of_cliffs 47104
      max_number_of_cliffs 47104
    endif
    min_length_of_cliff 1
    max_length_of_cliff 4
    cliff_curliness 80
    min_distance_cliffs 0
  else
    min_number_of_cliffs 0
    max_number_of_cliffs 0
  endif
```
