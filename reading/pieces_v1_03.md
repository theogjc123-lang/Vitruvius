# Map pieces, and how to fit them into a map, page 3 of 3

### 151

> **They ask:** I want single trees here and there, some near the towns.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object PALMTREE {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 5
  min_distance_group_placement 2
}

create_object PALMTREE {
  number_of_objects 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
  min_distance_group_placement 2
}

create_object PALMTREE {
  number_of_objects 100
  set_gaia_object_only
  min_distance_to_players 6
  min_distance_group_placement 6
}
```

- `PALMTREE`: 2 for each player, 4 to 5 tiles away.
- `PALMTREE`: 3 for each player, 6 to 8 tiles away.
- `PALMTREE`: 100, at least 6 tiles from the players.

Place them after the mines, so that they do not take the best ground. This piece comes from the real map WiC_Yucatan_v2(MR).

---

### 152

> **They ask:** Add a land in the middle to this map. Only the new part, and tell me where it goes.
>
> > *[Map of 5,802 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<LAND_GENERATION>`, before `<TERRAIN_GENERATION>`.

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

The land of the players must leave room for it in the middle. I have read it, not played it: generate the map and look.

---

### 153

> **They ask:** How do I add wolves? One I can paste as it is.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object WOLF {
  number_of_groups 3
  number_of_objects 1
  set_loose_grouping
  set_scaling_to_map_size
  set_gaia_object_only
  temp_min_distance_group_placement 15
  min_distance_to_players 40
}
```

- Wolves: 3 groups of 1 before scaling, and the number grows with the size of the map, at least 40 tiles from the players, and 15 tiles between the groups.

The distance keeps them off the first villagers. This piece comes from the real map SYNC_Mongolia.

---

### 154

> **They ask:** This map lacks fords through the water. What do I paste, and where?
>
> > *[Map of 5,828 characters, whole in the lesson itself.]*

**Vitruvius:** Your map has no `<CONNECTION_GENERATION>` section yet, so it comes with its heading, before `<OBJECTS_GENERATION>`.

Where the way crosses water, the water turns to shallows, and units walk through. It joins the lands of all players.

```rms
<CONNECTION_GENERATION>
create_connect_all_players_land {
  replace_terrain WATER SHALLOW
  replace_terrain MED_WATER SHALLOW
  replace_terrain DEEP_WATER SHALLOW
  terrain_cost WATER 7
  terrain_cost MED_WATER 9
  terrain_cost DEEP_WATER 15
  terrain_cost GRASS 2
  terrain_cost FOREST 7
  terrain_cost PINE_FOREST 7
  terrain_cost BEACH 7
  terrain_size WATER 4 1
  terrain_size MED_WATER 4 1
  terrain_size DEEP_WATER 4 1
  terrain_size GRASS 0 0
  terrain_size FOREST 0 0
  terrain_size PINE_FOREST 0 0
}
```

Write a `replace_terrain` for every kind of water the way may meet: a kind that is not named stays as it is. I have read it, not played it: generate the map and look.

---

### 155

> **They ask:** This map lacks the start of the players. What do I paste, and where?
>
> > *[Map of 4,767 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<CONNECTION_GENERATION>`.

- Town Center: one for each player, on the very spot where the player begins.
- Villagers: as many as the civilization should have, for no number is written for each player, 6 to 7 tiles away.
- The scout: 1 for each player, 8 to 9 tiles away.

```rms
create_object TOWN_CENTER {
  set_place_for_every_player
  group_placement_radius 18
  min_distance_to_players 0
  max_distance_to_players 0
  min_distance_group_placement 2
}

create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 7
  min_distance_group_placement 2
}

create_object SCOUT {
  number_of_objects 1
  set_place_for_every_player
  min_distance_to_players 8
  max_distance_to_players 9
}
```

The players need a land of their own, `create_player_lands`, or nobody is placed. I have read it, not played it: generate the map and look.

---

### 156

> **They ask:** Write the cliff section. Keep it short.

**Vitruvius:** Under `<CLIFF_GENERATION>`:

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

Between 5 and 8 cliffs.

The section stands between the hills and the terrains. This piece comes from the real map Coastal.

---

### 157

> **They ask:** Put one central land on the map, at the same distance from all. One I can paste as it is.

**Vitruvius:** Under `<LAND_GENERATION>`:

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

The land begins on the exact middle, `land_position 50 50`, and is made of `GRAVEL_DESERT`.

The land of the players must leave room for it in the middle. This piece comes from the real map ZN@Starfish.

---

### 158

> **They ask:** Add wolves to this map and give me the whole file back.
>
> > *[Map of 5,428 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- Wolves: 3 groups of 1 before scaling, and the number grows with the size of the map, at least 40 tiles from the players.

The whole map, from its first line to its last:

> *[Map of 5,594 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 159

> **They ask:** What must I add so that Regicide works, with a king and a castle? And tell me what the numbers do.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
if REGICIDE
create_object KING {
  set_place_for_every_player
  min_distance_to_players 6
  set_circular_placement
  find_closest
  min_distance_group_placement 1
}

create_object VILLAGER {
  number_of_objects 7
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
  set_circular_placement
}

create_object CASTLE {
  set_place_for_every_player
  max_distance_to_players 11
  set_circular_placement
  min_distance_group_placement 2
  find_closest_to_map_center
}
endif
```

- The king: one for each player, at least 6 tiles from the players.
- Villagers: 7 for each player, 6 to 8 tiles away.
- The castle: one for each player, at most 11 tiles away.

With `if REGICIDE` around it, other games do not notice it. This piece comes from the real map ZN@CircleArena.

---

### 160

> **They ask:** Write the home resources: gold, stone, berries, the same for everyone.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object FORAGE {
  number_of_objects 6
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 11
  max_distance_to_players 12
  min_distance_group_placement 5
}

create_object GOLD {
  number_of_objects 4
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 13
  max_distance_to_players 16
  min_distance_group_placement 9
  max_distance_to_other_zones 7
}

create_object GOLD {
  number_of_objects 3
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 19
  min_distance_group_placement 9
  max_distance_to_other_zones 7
}

create_object STONE {
  number_of_objects 5
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 19
  min_distance_group_placement 9
  max_distance_to_other_zones 7
}
```

- Berries: 6 for each player, 11 to 12 tiles away.
- Gold: 4 for each player, 13 to 16 tiles away.
- Gold: 3 for each player, 14 to 19 tiles away.
- Stone: 5 for each player, 14 to 19 tiles away.

`set_gaia_object_only` must stand beside `set_place_for_every_player`, for no player owns a mine. This piece comes from the real map SYNC_Golden_Hill.

---

### 161

> **They ask:** I want deer and boar for each player on this map. Send me the complete script, please.
>
> > *[Map of 4,169 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- Deer: 3 for each player, 20 to 24 tiles away.
- Boar: 1 for each player, 14 to 18 tiles away.
- Boar: 1 for each player, 14 to 18 tiles away.

The whole map, from its first line to its last:

> *[Map of 4,725 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 162

> **They ask:** My forests wall the players in. Cut ways through them. Keep it short.

**Vitruvius:** Under `<CONNECTION_GENERATION>`:

```rms
create_connect_teams_lands {
  replace_terrain BAMBOO ICE
  terrain_cost BAMBOO 4
  terrain_size ICE 1 0
}
```

Wherever the way meets a wood, the trees give place to open ground.

Each kind of forest on your map wants a line of its own here. This piece comes from the real map GigaRandom(Standard).

---

### 163

> **They ask:** Add fords through the water to this map and give me the whole file back.
>
> > *[Map of 5,216 characters, whole in the lesson itself.]*

**Vitruvius:** Your map has no `<CONNECTION_GENERATION>` section yet, so it comes with its heading, before `<OBJECTS_GENERATION>`.

Where the way crosses water, the water turns to shallows, and units walk through. It joins the lands of all players.

The whole map, from its first line to its last:

> *[Map of 5,488 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 164

> **They ask:** Where and how do I put fords through the water into this map?
>
> > *[Map of 4,711 characters, whole in the lesson itself.]*

**Vitruvius:** Your map has no `<CONNECTION_GENERATION>` section yet, so it comes with its heading, before `<OBJECTS_GENERATION>`.

Where the way crosses water, the water turns to shallows, and units walk through. It joins the lands of all players.

```rms
<CONNECTION_GENERATION>
create_connect_all_players_land {
  replace_terrain WATER SHALLOW
  replace_terrain MED_WATER SHALLOW
  terrain_cost WATER 10
  terrain_cost MED_WATER 100
  terrain_size SHALLOW 2 0
}
```

Write a `replace_terrain` for every kind of water the way may meet: a kind that is not named stays as it is. I have read it, not played it: generate the map and look.

---

### 165

> **They ask:** I want single trees on this map. Send me the complete script, please.
>
> > *[Map of 5,126 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, at the end of the file.

- `JUNGLETREE`: 16 groups of 1 before scaling, and the number grows with the size of the map, at least 27 tiles from the players, and 9 tiles between the groups.

The whole map, from its first line to its last:

> *[Map of 5,349 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 166

> **They ask:** I want some cliffs.

**Vitruvius:** Under `<CLIFF_GENERATION>`:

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

Between 92 and 184 cliffs.

The section stands between the hills and the terrains. This piece comes from the real map ZN@Deadwood.

---

### 167

> **They ask:** I want cliffs on this map. Send me the complete script, please.
>
> > *[Map of 5,564 characters, whole in the lesson itself.]*

**Vitruvius:** Your map has no `<CLIFF_GENERATION>` section yet, so it comes with its heading, before `<TERRAIN_GENERATION>`.

Between 9320 and 9320 cliffs.

The whole map, from its first line to its last:

> *[Map of 5,763 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 168

> **They ask:** Add cliffs to this map. Only the new part, and tell me where it goes.
>
> > *[Map of 4,942 characters, whole in the lesson itself.]*

**Vitruvius:** Your map has no `<CLIFF_GENERATION>` section yet, so it comes with its heading, before `<TERRAIN_GENERATION>`.

Between 5 and 8 cliffs.

```rms
<CLIFF_GENERATION>
min_number_of_cliffs 5
max_number_of_cliffs 8
min_length_of_cliff  3
max_length_of_cliff  10
```

The section stands between the hills and the terrains. I have read it, not played it: generate the map and look.

---

### 169

> **They ask:** Add sheep for each player to this map. Only the new part, and tell me where it goes.
>
> > *[Map of 5,116 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, at the end of the file.

- Sheep: 4 for each player, 9 to 11 tiles away.
- Sheep: 2 groups of 2 for each player, 14 to 30 tiles away.

```rms
create_object SHEEP {
  number_of_objects 4
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 11
}

create_object SHEEP {
  number_of_objects 2
  number_of_groups 2
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 30
}
```

Nearer sheep are found at once, farther ones must be scouted. I have read it, not played it: generate the map and look.

---

### 170

> **They ask:** This map lacks ways through the woods. What do I paste, and where?
>
> > *[Map of 5,828 characters, whole in the lesson itself.]*

**Vitruvius:** Your map has no `<CONNECTION_GENERATION>` section yet, so it comes with its heading, before `<OBJECTS_GENERATION>`.

Wherever the way meets a wood, the trees give place to open ground.

```rms
<CONNECTION_GENERATION>
create_connect_all_players_land {
  replace_terrain SNOW SNOW
  replace_terrain GRASS_SNOW GRASS_SNOW
  replace_terrain SNOW_FOREST SNOW
  replace_terrain PINE_FOREST GRASS_SNOW
  terrain_cost PINE_FOREST 2
  terrain_cost SNOW_FOREST 2
  terrain_cost SNOW 1
  terrain_cost GRASS_SNOW 1
  terrain_size SNOW 0 0
  terrain_size GRASS_SNOW 0 0
  terrain_size PINE_FOREST 3 1
  terrain_size SNOW_FOREST 3 1
  terrain_size ROAD2 0 0
}
```

Each kind of forest on your map wants a line of its own here. I have read it, not played it: generate the map and look.

---

### 171

> **They ask:** How do I add wolves? Another version than the usual one.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object WOLF {
  number_of_groups 3
  number_of_objects 1
  set_loose_grouping
  set_scaling_to_map_size
  set_gaia_object_only
  temp_min_distance_group_placement 20
  min_distance_to_players 40
}
```

- Wolves: 3 groups of 1 before scaling, and the number grows with the size of the map, at least 40 tiles from the players, and 20 tiles between the groups.

The distance keeps them off the first villagers. This piece comes from the real map SYNC_Fortress.

---

### 172

> **They ask:** Where and how do I put sheep for each player into this map?
>
> > *[Map of 4,388 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- Sheep: 2 for each player, 3 to 5 tiles away.

```rms
create_object SHEEP {
  number_of_objects 2
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 3
  max_distance_to_players 5
}
```

Nearer sheep are found at once, farther ones must be scouted. I have read it, not played it: generate the map and look.

---

### 173

> **They ask:** I need fair gold, stone and berries near every town. And tell me what the numbers do.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object GOLD {
  number_of_objects 7
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 16
  min_distance_group_placement 7
  max_distance_to_other_zones 7
}

create_object GOLD {
  number_of_objects 4
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 18
  max_distance_to_players 26
  min_distance_group_placement 7
  max_distance_to_other_zones 7
}

create_object GOLD {
  number_of_objects 4
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 18
  max_distance_to_players 26
  min_distance_group_placement 7
  max_distance_to_other_zones 7
}

create_object STONE {
  number_of_objects 5
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 18
  min_distance_group_placement 7
  max_distance_to_other_zones 7
}

create_object STONE {
  number_of_objects 4
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 20
  max_distance_to_players 26
  min_distance_group_placement 7
  max_distance_to_other_zones 7
}

create_object FORAGE {
  number_of_objects 6
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 12
  min_distance_group_placement 6
}
```

- Gold: 7 for each player, 12 to 16 tiles away.
- Gold: 4 for each player, 18 to 26 tiles away.
- Gold: 4 for each player, 18 to 26 tiles away.
- Stone: 5 for each player, 14 to 18 tiles away.
- Stone: 4 for each player, 20 to 26 tiles away.
- Berries: 6 for each player, 10 to 12 tiles away.

`set_gaia_object_only` must stand beside `set_place_for_every_player`, for no player owns a mine. This piece comes from the real map WiC_Map_Pack_v4.

---

### 174

> **They ask:** Add cliffs to this map. Only the new part, and tell me where it goes.
>
> > *[Map of 5,485 characters, whole in the lesson itself.]*

**Vitruvius:** Your map has no `<CLIFF_GENERATION>` section yet, so it comes with its heading, before `<TERRAIN_GENERATION>`.

Between 5 and 10 cliffs.

```rms
<CLIFF_GENERATION>
min_number_of_cliffs 5
max_number_of_cliffs 10
min_length_of_cliff  4
max_length_of_cliff  10
cliff_curliness      10
min_distance_cliffs  3
```

The section stands between the hills and the terrains. I have read it, not played it: generate the map and look.

---

### 175

> **They ask:** My map has water and no fish. Write some. And tell me what the numbers do.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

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

- `SHORE_FISH`: 25 before scaling, and the number grows with the size of the map.
- `SNAPPER`: 6 before scaling, and the number grows with the size of the map.

It needs water on the map, or nothing is placed. This piece comes from the real map CM_Hunger Games.

---

### 176

> **They ask:** Where and how do I put the start of the players into this map?
>
> > *[Map of 5,308 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- Town Center: one for each player, on the very spot where the player begins.
- Villagers: as many as the civilization should have, for no number is written for each player, 5 tiles away.
- The scout: 1 for each player, 7 to 9 tiles away.

```rms
create_object TOWN_CENTER {
  set_place_for_every_player
  group_placement_radius 18
  min_distance_to_players 0
  max_distance_to_players 0
}

create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 5
  max_distance_to_players 5
}

create_object SCOUT {
  number_of_objects 1
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}
```

The players need a land of their own, `create_player_lands`, or nobody is placed. I have read it, not played it: generate the map and look.

---

### 177

> **They ask:** How do I make a shallow crossing? One I can paste as it is.

**Vitruvius:** Under `<CONNECTION_GENERATION>`:

```rms
create_connect_all_lands {
  replace_terrain WATER SHALLOW
  replace_terrain MED_WATER SHALLOW
  replace_terrain DEEP_WATER SHALLOW
  terrain_cost WATER 7
  terrain_cost MED_WATER 9
  terrain_cost DEEP_WATER 15
  terrain_cost FOREST 7
  terrain_cost PINE_FOREST 7
  terrain_cost BEACH 7
  terrain_size WATER 4 1
  terrain_size MED_WATER 4 1
  terrain_size DEEP_WATER 4 1
  terrain_size FOREST 0 0
  terrain_size PINE_FOREST 0 0
}
```

Where the way crosses water, the water turns to shallows, and units walk through. It joins the lands that the command names.

Write a `replace_terrain` for every kind of water the way may meet: a kind that is not named stays as it is. This piece comes from the real map GigaRandom(Standard).

---

### 178

> **They ask:** Write a hills section. One I can paste as it is.

**Vitruvius:** Under `<ELEVATION_GENERATION>`:

```rms
create_elevation 1 {
  base_terrain DIRT
  number_of_clumps 1
  number_of_tiles 250
}
```

- Hills up to 1 high, in 1 groups, on DIRT only.

Hills see only the grounds laid in `<LAND_GENERATION>`, for the forests come later. This piece comes from the real map WiC Contest Map Pack v1.0.

---

### 179

> **They ask:** Add ways through the woods to this map. Only the new part, and tell me where it goes.
>
> > *[Map of 5,372 characters, whole in the lesson itself.]*

**Vitruvius:** Your map has no `<CONNECTION_GENERATION>` section yet, so it comes with its heading, before `<OBJECTS_GENERATION>`.

Wherever the way meets a wood, the trees give place to open ground.

```rms
<CONNECTION_GENERATION>
create_connect_teams_lands {
  replace_terrain SNOW ROAD2
  replace_terrain GRASS_SNOW ROAD2
  replace_terrain SNOW_FOREST ROAD2
  replace_terrain PINE_FOREST ROAD2
  terrain_cost PINE_FOREST 7
  terrain_cost SNOW_FOREST 7
  terrain_cost SNOW 2
  terrain_cost GRASS_SNOW 2
  terrain_cost ROAD2 1
  terrain_size SNOW 1 0
  terrain_size GRASS_SNOW 1 0
  terrain_size PINE_FOREST 1 0
  terrain_size SNOW_FOREST 1 0
  terrain_size ROAD2 1 0
}
```

Each kind of forest on your map wants a line of its own here. I have read it, not played it: generate the map and look.

---

### 180

> **They ask:** Let some wolves roam, but not at the town gates. One I can paste as it is.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object WOLF {
  number_of_groups 2
  set_loose_grouping
  number_of_objects 1
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 12
  min_distance_to_players 40
  max_distance_to_players 120
  terrain_to_place_on DIRT
}
```

- Wolves: 2 groups of 1 before scaling, and the number grows with the size of the map, 40 to 120 tiles away.

The distance keeps them off the first villagers. This piece comes from the real map SY_Accessible_Oasis.

---

### 181

> **They ask:** Make my map fit for Regicide. Another version than the usual one.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
if REGICIDE
create_object KING {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 6
}

create_object CASTLE {
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 12
}

create_object VILLAGER {
  number_of_objects 7
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 6
}
endif
```

- The king: one for each player, 6 tiles away.
- The castle: one for each player, 9 to 12 tiles away.
- Villagers: 7 for each player, 6 tiles away.

With `if REGICIDE` around it, other games do not notice it. This piece comes from the real map WiC Contest Map Pack v1.0.

---

### 182

> **They ask:** How do I place sheep for everybody, some close and some farther off?

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object SHEEP {
  number_of_objects 4
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 6
  set_circular_placement
}

create_object SHEEP {
  number_of_objects 2
  number_of_groups 2
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 13
  max_distance_to_players 17
  avoid_forest_zone 2
  min_distance_group_placement 1
}
```

- Sheep: 4 for each player, 4 to 6 tiles away.
- Sheep: 2 groups of 2 for each player, 13 to 17 tiles away.

Nearer sheep are found at once, farther ones must be scouted. This piece comes from the real map ZN@AnyWallArena.

---

### 183

> **They ask:** How do I place sheep for everybody, some close and some farther off? Something from a real map, please.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object SHEEP {
  number_of_objects 8
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 12
}

create_object SHEEP {
  number_of_objects 2
  number_of_groups 4
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 30
}
```

- Sheep: 8 for each player, 10 to 12 tiles away.
- Sheep: 4 groups of 2 for each player, 14 to 30 tiles away.

Nearer sheep are found at once, farther ones must be scouted. This piece comes from the real map ES@Capricious_v2.

---

### 184

> **They ask:** Which block gives every player some hunt?

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object DEER {
  number_of_objects 4
  set_place_for_every_player
  set_gaia_object_only
  set_loose_grouping
  min_distance_to_players 18
  max_distance_to_players 24
}

create_object BOAR {
  number_of_objects 2
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 13
  max_distance_to_players 18
}
```

- Deer: 4 for each player, 18 to 24 tiles away.
- Boar: 2 for each player, 13 to 18 tiles away.

Keep the beasts out of each other's way by the order: what stands first takes its place first. This piece comes from the real map WiC Contest Map Pack v1.0.

---

[Back to the list](README.md)
