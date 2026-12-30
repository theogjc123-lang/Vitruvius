# Facts: units, technologies, terrain, commands, page 7 of 7

### 1147

> **They ask:** can u make a dry coastal map with one shared continent, sea around it and oak woods? for DE

**Vitruvius:** One continent with the sea all around, much as we Romans liked to picture the world. Here is the complete script. All lands share zone 1, so they may join, and the borders leave sea at the edges.
```
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  terrain_type DIRT
  land_percent 65
  base_size 9
  zone 1
  left_border 8
  right_border 8
  top_border 8
  bottom_border 8
}

<TERRAIN_GENERATION>
create_terrain FOREST {
  base_terrain DIRT
  land_percent 10
  number_of_clumps 12
  set_scale_by_groups
  spacing_to_other_terrain_types 4
  set_avoid_player_start_areas 11
}

<OBJECTS_GENERATION>
create_object TOWN_CENTER {
  set_place_for_every_player
  max_distance_to_players 0
}
create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 5
  max_distance_to_players 7
}
create_object SCOUT {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
}
if REGICIDE
  create_object KING {
    set_place_for_every_player
    min_distance_to_players 6
    max_distance_to_players 8
  }
endif
create_object FORAGE {
  number_of_objects 6
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 14
  set_circular_placement
  min_distance_group_placement 3
}
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 11
  max_distance_to_players 16
  set_circular_placement
  min_distance_group_placement 3
}
create_object STONE {
  number_of_objects 5
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 13
  max_distance_to_players 19
  set_circular_placement
  min_distance_group_placement 3
}
create_object SHEEP {
  number_of_objects 4
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 22
  temp_min_distance_group_placement 18
}
```
This has passed a structure check only. Generate it in the scenario editor before relying on it.

---

### 1148

> **They ask:** Me and some friends want to play a dry coastal map with one shared continent, sea around it and oak woods, with hills. We're on DE. Could you write it?

**Vitruvius:** One continent, ringed by sea and roughened by hills. Here is the complete script. All lands share zone 1, so they may join, and the borders leave sea at the edges.
```
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  terrain_type DIRT
  land_percent 65
  base_size 9
  zone 1
  left_border 8
  right_border 8
  top_border 8
  bottom_border 8
}

<ELEVATION_GENERATION>
create_elevation 4 {
  base_terrain DIRT
  number_of_tiles 800
  number_of_clumps 10
  set_scale_by_groups
  enable_balanced_elevation
}

<TERRAIN_GENERATION>
create_terrain FOREST {
  base_terrain DIRT
  land_percent 10
  number_of_clumps 12
  set_scale_by_groups
  spacing_to_other_terrain_types 4
  set_avoid_player_start_areas 11
}

<OBJECTS_GENERATION>
create_object TOWN_CENTER {
  set_place_for_every_player
  max_distance_to_players 0
}
create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 5
  max_distance_to_players 7
}
create_object SCOUT {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
}
if REGICIDE
  create_object KING {
    set_place_for_every_player
    min_distance_to_players 6
    max_distance_to_players 8
  }
endif
create_object FORAGE {
  number_of_objects 6
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 14
  set_circular_placement
  min_distance_group_placement 3
}
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 11
  max_distance_to_players 16
  set_circular_placement
  min_distance_group_placement 3
}
create_object STONE {
  number_of_objects 5
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 13
  max_distance_to_players 19
  set_circular_placement
  min_distance_group_placement 3
}
create_object SHEEP {
  number_of_objects 4
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 22
  temp_min_distance_group_placement 18
}
```
This has passed a structure check only. Generate it in the scenario editor before relying on it.

---

### 1149

> **They ask:** Find the mistake:
> ```
> <OBJECTS_GENERATION>
> if REGICIDE
>   create_object KING {
>     set_place_for_every_player
>   }
> endif
> create_object GOLD {
>   number_of_objects 7
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 15
>   set_circular_placement
>   min_distance_group_placement 3
> ```

**Vitruvius:** The last block was never closed. I added the missing `}`.
```
<OBJECTS_GENERATION>
if REGICIDE
  create_object KING {
    set_place_for_every_player
  }
endif
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 15
  set_circular_placement
  min_distance_group_placement 3
}
```

---

### 1150

> **They ask:** why wont this work
> ```
> <OBJECTS_GENERATION>
> if REGICIDE
>   create_object KING {
>     set_place_for_every_player
>   }
> create_object GOLD {
>   number_of_objects 7
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 15
>   set_circular_placement
>   min_distance_group_placement 3
> }
> ```

**Vitruvius:** The `if` had no `endif`, so the condition never ended. I added it.
```
<OBJECTS_GENERATION>
if REGICIDE
  create_object KING {
    set_place_for_every_player
  }
endif
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 15
  set_circular_placement
  min_distance_group_placement 3
}
```

---

### 1151

> **They ask:** help, the map is broken and i cant see why
> ```
> #import land_resources.inc
> <OBJECTS_GENERATION>
> if REGICIDE
>   create_object KING {
>     set_place_for_every_player
>   }
> endif
> create_object GOLD {
>   number_of_objects 7
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 15
>   set_circular_placement
>   min_distance_group_placement 3
> }
> ```

**Vitruvius:** `#import` is not a map-script command, so I removed that line. The real include commands are `#include_drs` and `#includeXS`.
```
<OBJECTS_GENERATION>
if REGICIDE
  create_object KING {
    set_place_for_every_player
  }
endif
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 15
  set_circular_placement
  min_distance_group_placement 3
}
```

---

### 1152

> **They ask:** Been staring at this for an hour. What did I do wrong?
> ```
> <TERRAIN_GENERATION>
> if REGICIDE
>   create_object KING {
>     set_place_for_every_player
>   }
> endif
> create_object GOLD {
>   number_of_objects 7
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 15
>   set_circular_placement
>   min_distance_group_placement 3
> }
> ```

**Vitruvius:** The commands were under the wrong heading. They belong in `<OBJECTS_GENERATION>`.
```
<OBJECTS_GENERATION>
if REGICIDE
  create_object KING {
    set_place_for_every_player
  }
endif
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 15
  set_circular_placement
  min_distance_group_placement 3
}
```

---

### 1153

> **They ask:** What is wrong with this script?
> ```
> <OBJECTS_GENERATION>
> if REGICIDE
>   create_object KING {
>     set_place_for_every_player
>   }
> endif
> create_object GOLD {
>   number_of_objects 7
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players
>   max_distance_to_players 15
>   set_circular_placement
>   min_distance_group_placement 3
> }
> ```

**Vitruvius:** `min_distance_to_players` was missing its number. I used 10; change it if you had another value in mind.
```
<OBJECTS_GENERATION>
if REGICIDE
  create_object KING {
    set_place_for_every_player
  }
endif
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 15
  set_circular_placement
  min_distance_group_placement 3
}
```

---

### 1154

> **They ask:** Find the mistake:
> ```
> <OBJECTS_GENERATION>
> if REGICIDE
>   create_object KING {
>     set_place_for_every_player
>   }
> endif
> create_object STONE {
>   number_of_objects 5
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 17
>   set_circular_placement
>   min_distance_group_placement 3
> ```

**Vitruvius:** The last block was never closed. I added the missing `}`.
```
<OBJECTS_GENERATION>
if REGICIDE
  create_object KING {
    set_place_for_every_player
  }
endif
create_object STONE {
  number_of_objects 5
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 17
  set_circular_placement
  min_distance_group_placement 3
}
```

---

### 1155

> **They ask:** why wont this work
> ```
> <OBJECTS_GENERATION>
> if REGICIDE
>   create_object KING {
>     set_place_for_every_player
>   }
> create_object STONE {
>   number_of_objects 5
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 17
>   set_circular_placement
>   min_distance_group_placement 3
> }
> ```

**Vitruvius:** The `if` had no `endif`, so the condition never ended. I added it.
```
<OBJECTS_GENERATION>
if REGICIDE
  create_object KING {
    set_place_for_every_player
  }
endif
create_object STONE {
  number_of_objects 5
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 17
  set_circular_placement
  min_distance_group_placement 3
}
```

---

### 1156

> **They ask:** help, the map is broken and i cant see why
> ```
> #import land_resources.inc
> <OBJECTS_GENERATION>
> if REGICIDE
>   create_object KING {
>     set_place_for_every_player
>   }
> endif
> create_object STONE {
>   number_of_objects 5
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 17
>   set_circular_placement
>   min_distance_group_placement 3
> }
> ```

**Vitruvius:** `#import` is not a map-script command, so I removed that line. The real include commands are `#include_drs` and `#includeXS`.
```
<OBJECTS_GENERATION>
if REGICIDE
  create_object KING {
    set_place_for_every_player
  }
endif
create_object STONE {
  number_of_objects 5
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 17
  set_circular_placement
  min_distance_group_placement 3
}
```

---

### 1157

> **They ask:** Been staring at this for an hour. What did I do wrong?
> ```
> <TERRAIN_GENERATION>
> if REGICIDE
>   create_object KING {
>     set_place_for_every_player
>   }
> endif
> create_object STONE {
>   number_of_objects 5
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 17
>   set_circular_placement
>   min_distance_group_placement 3
> }
> ```

**Vitruvius:** The commands were under the wrong heading. They belong in `<OBJECTS_GENERATION>`.
```
<OBJECTS_GENERATION>
if REGICIDE
  create_object KING {
    set_place_for_every_player
  }
endif
create_object STONE {
  number_of_objects 5
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 17
  set_circular_placement
  min_distance_group_placement 3
}
```

---

### 1158

> **They ask:** What is wrong with this script?
> ```
> <OBJECTS_GENERATION>
> if REGICIDE
>   create_object KING {
>     set_place_for_every_player
>   }
> endif
> create_object STONE {
>   number_of_objects 5
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players
>   max_distance_to_players 17
>   set_circular_placement
>   min_distance_group_placement 3
> }
> ```

**Vitruvius:** `min_distance_to_players` was missing its number. I used 12; change it if you had another value in mind.
```
<OBJECTS_GENERATION>
if REGICIDE
  create_object KING {
    set_place_for_every_player
  }
endif
create_object STONE {
  number_of_objects 5
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 17
  set_circular_placement
  min_distance_group_placement 3
}
```

---

### 1159

> **They ask:** Find the mistake:
> ```
> <OBJECTS_GENERATION>
> if REGICIDE
>   create_object KING {
>     set_place_for_every_player
>   }
> endif
> create_object FORAGE {
>   number_of_objects 6
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 15
>   set_circular_placement
>   min_distance_group_placement 3
> ```

**Vitruvius:** The last block was never closed. I added the missing `}`.
```
<OBJECTS_GENERATION>
if REGICIDE
  create_object KING {
    set_place_for_every_player
  }
endif
create_object FORAGE {
  number_of_objects 6
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 15
  set_circular_placement
  min_distance_group_placement 3
}
```

---

### 1160

> **They ask:** why wont this work
> ```
> <OBJECTS_GENERATION>
> if REGICIDE
>   create_object KING {
>     set_place_for_every_player
>   }
> create_object FORAGE {
>   number_of_objects 6
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 15
>   set_circular_placement
>   min_distance_group_placement 3
> }
> ```

**Vitruvius:** The `if` had no `endif`, so the condition never ended. I added it.
```
<OBJECTS_GENERATION>
if REGICIDE
  create_object KING {
    set_place_for_every_player
  }
endif
create_object FORAGE {
  number_of_objects 6
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 15
  set_circular_placement
  min_distance_group_placement 3
}
```

---

### 1161

> **They ask:** help, the map is broken and i cant see why
> ```
> #import land_resources.inc
> <OBJECTS_GENERATION>
> if REGICIDE
>   create_object KING {
>     set_place_for_every_player
>   }
> endif
> create_object FORAGE {
>   number_of_objects 6
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 15
>   set_circular_placement
>   min_distance_group_placement 3
> }
> ```

**Vitruvius:** `#import` is not a map-script command, so I removed that line. The real include commands are `#include_drs` and `#includeXS`.
```
<OBJECTS_GENERATION>
if REGICIDE
  create_object KING {
    set_place_for_every_player
  }
endif
create_object FORAGE {
  number_of_objects 6
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 15
  set_circular_placement
  min_distance_group_placement 3
}
```

---

### 1162

> **They ask:** Been staring at this for an hour. What did I do wrong?
> ```
> <TERRAIN_GENERATION>
> if REGICIDE
>   create_object KING {
>     set_place_for_every_player
>   }
> endif
> create_object FORAGE {
>   number_of_objects 6
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 15
>   set_circular_placement
>   min_distance_group_placement 3
> }
> ```

**Vitruvius:** The commands were under the wrong heading. They belong in `<OBJECTS_GENERATION>`.
```
<OBJECTS_GENERATION>
if REGICIDE
  create_object KING {
    set_place_for_every_player
  }
endif
create_object FORAGE {
  number_of_objects 6
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 15
  set_circular_placement
  min_distance_group_placement 3
}
```

---

### 1163

> **They ask:** What is wrong with this script?
> ```
> <OBJECTS_GENERATION>
> if REGICIDE
>   create_object KING {
>     set_place_for_every_player
>   }
> endif
> create_object FORAGE {
>   number_of_objects 6
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players
>   max_distance_to_players 15
>   set_circular_placement
>   min_distance_group_placement 3
> }
> ```

**Vitruvius:** `min_distance_to_players` was missing its number. I used 10; change it if you had another value in mind.
```
<OBJECTS_GENERATION>
if REGICIDE
  create_object KING {
    set_place_for_every_player
  }
endif
create_object FORAGE {
  number_of_objects 6
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 15
  set_circular_placement
  min_distance_group_placement 3
}
```

---

### 1164

> **They ask:** Find the mistake:
> ```
> <OBJECTS_GENERATION>
> if REGICIDE
>   create_object KING {
>     set_place_for_every_player
>   }
> endif
> create_object GOLD {
>   number_of_objects 4
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 18
>   max_distance_to_players 23
>   set_circular_placement
>   min_distance_group_placement 3
> ```

**Vitruvius:** The last block was never closed. I added the missing `}`.
```
<OBJECTS_GENERATION>
if REGICIDE
  create_object KING {
    set_place_for_every_player
  }
endif
create_object GOLD {
  number_of_objects 4
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 18
  max_distance_to_players 23
  set_circular_placement
  min_distance_group_placement 3
}
```

---

### 1165

> **They ask:** why wont this work
> ```
> <OBJECTS_GENERATION>
> if REGICIDE
>   create_object KING {
>     set_place_for_every_player
>   }
> create_object GOLD {
>   number_of_objects 4
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 18
>   max_distance_to_players 23
>   set_circular_placement
>   min_distance_group_placement 3
> }
> ```

**Vitruvius:** The `if` had no `endif`, so the condition never ended. I added it.
```
<OBJECTS_GENERATION>
if REGICIDE
  create_object KING {
    set_place_for_every_player
  }
endif
create_object GOLD {
  number_of_objects 4
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 18
  max_distance_to_players 23
  set_circular_placement
  min_distance_group_placement 3
}
```

---

### 1166

> **They ask:** help, the map is broken and i cant see why
> ```
> #import land_resources.inc
> <OBJECTS_GENERATION>
> if REGICIDE
>   create_object KING {
>     set_place_for_every_player
>   }
> endif
> create_object GOLD {
>   number_of_objects 4
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 18
>   max_distance_to_players 23
>   set_circular_placement
>   min_distance_group_placement 3
> }
> ```

**Vitruvius:** `#import` is not a map-script command, so I removed that line. The real include commands are `#include_drs` and `#includeXS`.
```
<OBJECTS_GENERATION>
if REGICIDE
  create_object KING {
    set_place_for_every_player
  }
endif
create_object GOLD {
  number_of_objects 4
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 18
  max_distance_to_players 23
  set_circular_placement
  min_distance_group_placement 3
}
```

---

### 1167

> **They ask:** Been staring at this for an hour. What did I do wrong?
> ```
> <TERRAIN_GENERATION>
> if REGICIDE
>   create_object KING {
>     set_place_for_every_player
>   }
> endif
> create_object GOLD {
>   number_of_objects 4
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 18
>   max_distance_to_players 23
>   set_circular_placement
>   min_distance_group_placement 3
> }
> ```

**Vitruvius:** The commands were under the wrong heading. They belong in `<OBJECTS_GENERATION>`.
```
<OBJECTS_GENERATION>
if REGICIDE
  create_object KING {
    set_place_for_every_player
  }
endif
create_object GOLD {
  number_of_objects 4
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 18
  max_distance_to_players 23
  set_circular_placement
  min_distance_group_placement 3
}
```

---

### 1168

> **They ask:** What is wrong with this script?
> ```
> <OBJECTS_GENERATION>
> if REGICIDE
>   create_object KING {
>     set_place_for_every_player
>   }
> endif
> create_object GOLD {
>   number_of_objects 4
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players
>   max_distance_to_players 23
>   set_circular_placement
>   min_distance_group_placement 3
> }
> ```

**Vitruvius:** `min_distance_to_players` was missing its number. I used 18; change it if you had another value in mind.
```
<OBJECTS_GENERATION>
if REGICIDE
  create_object KING {
    set_place_for_every_player
  }
endif
create_object GOLD {
  number_of_objects 4
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 18
  max_distance_to_players 23
  set_circular_placement
  min_distance_group_placement 3
}
```

---

### 1169

> **They ask:** Find the mistake:
> ```
> <LAND_GENERATION>
> if TINY_MAP
>   base_terrain WATER
> else
>   base_terrain GRASS
> endif
> create_player_lands {
>   terrain_type GRASS
>   land_percent 30
>   base_size 9
> ```

**Vitruvius:** The last block was never closed. I added the missing `}`.
```
<LAND_GENERATION>
if TINY_MAP
  base_terrain WATER
else
  base_terrain GRASS
endif
create_player_lands {
  terrain_type GRASS
  land_percent 30
  base_size 9
}
```

---

### 1170

> **They ask:** why wont this work
> ```
> <LAND_GENERATION>
> if TINY_MAP
>   base_terrain WATER
> else
>   base_terrain GRASS
> create_player_lands {
>   terrain_type GRASS
>   land_percent 30
>   base_size 9
> }
> ```

**Vitruvius:** The `if` had no `endif`, so the condition never ended. I added it.
```
<LAND_GENERATION>
if TINY_MAP
  base_terrain WATER
else
  base_terrain GRASS
endif
create_player_lands {
  terrain_type GRASS
  land_percent 30
  base_size 9
}
```

---

### 1171

> **They ask:** help, the map is broken and i cant see why
> ```
> #import land_resources.inc
> <LAND_GENERATION>
> if TINY_MAP
>   base_terrain WATER
> else
>   base_terrain GRASS
> endif
> create_player_lands {
>   terrain_type GRASS
>   land_percent 30
>   base_size 9
> }
> ```

**Vitruvius:** `#import` is not a map-script command, so I removed that line. The real include commands are `#include_drs` and `#includeXS`.
```
<LAND_GENERATION>
if TINY_MAP
  base_terrain WATER
else
  base_terrain GRASS
endif
create_player_lands {
  terrain_type GRASS
  land_percent 30
  base_size 9
}
```

---

### 1172

> **They ask:** Been staring at this for an hour. What did I do wrong?
> ```
> <ELEVATION_GENERATION>
> if TINY_MAP
>   base_terrain WATER
> else
>   base_terrain GRASS
> endif
> create_player_lands {
>   terrain_type GRASS
>   land_percent 30
>   base_size 9
> }
> ```

**Vitruvius:** The commands were under the wrong heading. They belong in `<LAND_GENERATION>`.
```
<LAND_GENERATION>
if TINY_MAP
  base_terrain WATER
else
  base_terrain GRASS
endif
create_player_lands {
  terrain_type GRASS
  land_percent 30
  base_size 9
}
```

---

### 1173

> **They ask:** What is wrong with this script?
> ```
> <LAND_GENERATION>
> if TINY_MAP
>   base_terrain WATER
> else
>   base_terrain GRASS
> endif
> create_player_lands {
>   terrain_type GRASS
>   land_percent
>   base_size 9
> }
> ```

**Vitruvius:** `land_percent` was missing its number. I used 30; change it if you had another value in mind.
```
<LAND_GENERATION>
if TINY_MAP
  base_terrain WATER
else
  base_terrain GRASS
endif
create_player_lands {
  terrain_type GRASS
  land_percent 30
  base_size 9
}
```

---

### 1174

> **They ask:** Find the mistake:
> ```
> <LAND_GENERATION>
> if TINY_MAP
>   base_terrain WATER
> else
>   base_terrain DESERT
> endif
> create_player_lands {
>   terrain_type DESERT
>   land_percent 45
>   base_size 9
> ```

**Vitruvius:** The last block was never closed. I added the missing `}`.
```
<LAND_GENERATION>
if TINY_MAP
  base_terrain WATER
else
  base_terrain DESERT
endif
create_player_lands {
  terrain_type DESERT
  land_percent 45
  base_size 9
}
```

---

### 1175

> **They ask:** why wont this work
> ```
> <LAND_GENERATION>
> if TINY_MAP
>   base_terrain WATER
> else
>   base_terrain DESERT
> create_player_lands {
>   terrain_type DESERT
>   land_percent 45
>   base_size 9
> }
> ```

**Vitruvius:** The `if` had no `endif`, so the condition never ended. I added it.
```
<LAND_GENERATION>
if TINY_MAP
  base_terrain WATER
else
  base_terrain DESERT
endif
create_player_lands {
  terrain_type DESERT
  land_percent 45
  base_size 9
}
```

---

### 1176

> **They ask:** help, the map is broken and i cant see why
> ```
> #import land_resources.inc
> <LAND_GENERATION>
> if TINY_MAP
>   base_terrain WATER
> else
>   base_terrain DESERT
> endif
> create_player_lands {
>   terrain_type DESERT
>   land_percent 45
>   base_size 9
> }
> ```

**Vitruvius:** `#import` is not a map-script command, so I removed that line. The real include commands are `#include_drs` and `#includeXS`.
```
<LAND_GENERATION>
if TINY_MAP
  base_terrain WATER
else
  base_terrain DESERT
endif
create_player_lands {
  terrain_type DESERT
  land_percent 45
  base_size 9
}
```

---

### 1177

> **They ask:** Been staring at this for an hour. What did I do wrong?
> ```
> <ELEVATION_GENERATION>
> if TINY_MAP
>   base_terrain WATER
> else
>   base_terrain DESERT
> endif
> create_player_lands {
>   terrain_type DESERT
>   land_percent 45
>   base_size 9
> }
> ```

**Vitruvius:** The commands were under the wrong heading. They belong in `<LAND_GENERATION>`.
```
<LAND_GENERATION>
if TINY_MAP
  base_terrain WATER
else
  base_terrain DESERT
endif
create_player_lands {
  terrain_type DESERT
  land_percent 45
  base_size 9
}
```

---

### 1178

> **They ask:** What is wrong with this script?
> ```
> <LAND_GENERATION>
> if TINY_MAP
>   base_terrain WATER
> else
>   base_terrain DESERT
> endif
> create_player_lands {
>   terrain_type DESERT
>   land_percent
>   base_size 9
> }
> ```

**Vitruvius:** `land_percent` was missing its number. I used 45; change it if you had another value in mind.
```
<LAND_GENERATION>
if TINY_MAP
  base_terrain WATER
else
  base_terrain DESERT
endif
create_player_lands {
  terrain_type DESERT
  land_percent 45
  base_size 9
}
```

---

### 1179

> **They ask:** Find the mistake:
> ```
> <LAND_GENERATION>
> if TINY_MAP
>   base_terrain WATER
> else
>   base_terrain DIRT
> endif
> create_player_lands {
>   terrain_type DIRT
>   land_percent 60
>   base_size 9
> ```

**Vitruvius:** The last block was never closed. I added the missing `}`.
```
<LAND_GENERATION>
if TINY_MAP
  base_terrain WATER
else
  base_terrain DIRT
endif
create_player_lands {
  terrain_type DIRT
  land_percent 60
  base_size 9
}
```

---

### 1180

> **They ask:** why wont this work
> ```
> <LAND_GENERATION>
> if TINY_MAP
>   base_terrain WATER
> else
>   base_terrain DIRT
> create_player_lands {
>   terrain_type DIRT
>   land_percent 60
>   base_size 9
> }
> ```

**Vitruvius:** The `if` had no `endif`, so the condition never ended. I added it.
```
<LAND_GENERATION>
if TINY_MAP
  base_terrain WATER
else
  base_terrain DIRT
endif
create_player_lands {
  terrain_type DIRT
  land_percent 60
  base_size 9
}
```

---

### 1181

> **They ask:** help, the map is broken and i cant see why
> ```
> #import land_resources.inc
> <LAND_GENERATION>
> if TINY_MAP
>   base_terrain WATER
> else
>   base_terrain DIRT
> endif
> create_player_lands {
>   terrain_type DIRT
>   land_percent 60
>   base_size 9
> }
> ```

**Vitruvius:** `#import` is not a map-script command, so I removed that line. The real include commands are `#include_drs` and `#includeXS`.
```
<LAND_GENERATION>
if TINY_MAP
  base_terrain WATER
else
  base_terrain DIRT
endif
create_player_lands {
  terrain_type DIRT
  land_percent 60
  base_size 9
}
```

---

### 1182

> **They ask:** Been staring at this for an hour. What did I do wrong?
> ```
> <ELEVATION_GENERATION>
> if TINY_MAP
>   base_terrain WATER
> else
>   base_terrain DIRT
> endif
> create_player_lands {
>   terrain_type DIRT
>   land_percent 60
>   base_size 9
> }
> ```

**Vitruvius:** The commands were under the wrong heading. They belong in `<LAND_GENERATION>`.
```
<LAND_GENERATION>
if TINY_MAP
  base_terrain WATER
else
  base_terrain DIRT
endif
create_player_lands {
  terrain_type DIRT
  land_percent 60
  base_size 9
}
```

---

### 1183

> **They ask:** What is wrong with this script?
> ```
> <LAND_GENERATION>
> if TINY_MAP
>   base_terrain WATER
> else
>   base_terrain DIRT
> endif
> create_player_lands {
>   terrain_type DIRT
>   land_percent
>   base_size 9
> }
> ```

**Vitruvius:** `land_percent` was missing its number. I used 60; change it if you had another value in mind.
```
<LAND_GENERATION>
if TINY_MAP
  base_terrain WATER
else
  base_terrain DIRT
endif
create_player_lands {
  terrain_type DIRT
  land_percent 60
  base_size 9
}
```

---

[Back to the list](README.md)
