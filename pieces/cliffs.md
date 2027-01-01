# Cliffs

Section `<CLIFF_GENERATION>`. The section stands between the hills and the terrains.

## 1. From Crater_Lake

Between 5 and 10 cliffs.

```rms
min_number_of_cliffs 5
max_number_of_cliffs 10
min_length_of_cliff  4
max_length_of_cliff  10
cliff_curliness      10
min_distance_cliffs  3
cliff_type           CLIFF
```

## 2. From ZN@Deadwood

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

## 3. From Cliffbound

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

## 4. From Coastal

Between 5 and 8 cliffs.

```rms
min_number_of_cliffs 5
max_number_of_cliffs 8
min_length_of_cliff  4
max_length_of_cliff  10
cliff_curliness      10
min_distance_cliffs  3
cliff_type           CLIFF
#const ICY_SHORE 37
```

## 5. From WSVG_Regicide_Fortress

Between 5 and 10 cliffs.

```rms
min_number_of_cliffs 5
max_number_of_cliffs 10
min_length_of_cliff  3
max_length_of_cliff  10
```

## 6. From Mongolia

Between 30 and 60 cliffs.

```rms
min_number_of_cliffs 30
max_number_of_cliffs 60
min_length_of_cliff  5
max_length_of_cliff  20
```

## 7. From WSVG_Ghost Lake

Between 5 and 8 cliffs.

```rms
min_number_of_cliffs 5
max_number_of_cliffs 8
min_length_of_cliff  4
max_length_of_cliff  10
cliff_curliness      10
min_distance_cliffs  3
```

## 8. From WiC_El_Dorado_v4

Between 0 and 0 cliffs.

```rms
min_number_of_cliffs 0
max_number_of_cliffs 0
min_length_of_cliff  0
max_length_of_cliff  0
```

## 9. From Shrubland

Between 0 and 0 cliffs.

```rms
  if KING_OT_HILL
    min_number_of_cliffs 0
    max_number_of_cliffs 0
  elseif CAPTURE_THE_RELIC
    min_number_of_cliffs 0
    max_number_of_cliffs 0
  else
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
  endif
```

## 10. From Fortress

Between 5 and 10 cliffs.

```rms
min_number_of_cliffs 5
max_number_of_cliffs 10
min_length_of_cliff  2
max_length_of_cliff  4
cliff_type           CLIFF
```

## 11. From SY_Dry_Arabia

Between 10 and 15 cliffs.

```rms
min_number_of_cliffs 10
max_number_of_cliffs 15
min_length_of_cliff  3
max_length_of_cliff  10
```

## 12. From WSVG_Team Islands

Between 3 and 5 cliffs.

```rms
min_number_of_cliffs 3
max_number_of_cliffs 5
min_length_of_cliff  4
max_length_of_cliff  8
cliff_curliness      10
min_distance_cliffs  3
```
