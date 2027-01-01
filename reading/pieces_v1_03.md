# Map pieces, and how to fit them into a map, page 3 of 3

### 152

> **They ask:** I want gold, stone and berries for each player on this map. Send me the complete script, please.
>
> > *[Map of 4,538 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, at the end of the file.

- Berries: 6 for each player, 8 to 10 tiles away.
- Gold: 7 for each player, 8 to 10 tiles away.
- Gold: 2 groups of 4 for each player, 12 to 16 tiles away.
- Stone: 5 for each player, 8 to 10 tiles away.
- Stone: 4 for each player, 12 to 16 tiles away.

The whole map, from its first line to its last:

> *[Map of 5,980 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 153

> **They ask:** Write neutral gold and stone for the middle of the game. One I can paste as it is.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object GOLD {
  number_of_objects 3
  number_of_groups 2
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 45
  set_scaling_to_map_size
  temp_min_distance_group_placement 25
  min_distance_group_placement 12
  terrain_to_place_on GRASS
}

create_object STONE {
  number_of_objects 3
  number_of_groups 1
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 45
  set_scaling_to_map_size
  temp_min_distance_group_placement 30
  min_distance_group_placement 12
  terrain_to_place_on GRASS
}
```

- Gold: 2 groups of 3 before scaling, and the number grows with the size of the map, at least 45 tiles from the players, and 25 tiles between the groups.
- Stone: 3 before scaling, and the number grows with the size of the map, at least 45 tiles from the players, and 30 tiles between the groups.

The least distance to the players keeps this gold out of the towns, so it must be fought for. This piece comes from the real map SYNC_Valley.

---

### 154

> **They ask:** How do I add wolves? Something from a real map, please.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object WOLF {
  number_of_groups 1
  number_of_objects 1
  set_loose_grouping
  set_scaling_to_map_size
  set_gaia_object_only
  temp_min_distance_group_placement 10
  min_distance_to_players 40
}
```

- Wolves: 1 before scaling, and the number grows with the size of the map, at least 40 tiles from the players, and 10 tiles between the groups.

The distance keeps them off the first villagers. This piece comes from the real map SYNC_Black_Forest.

---

### 155

> **They ask:** Put one central land on the map, at the same distance from all.

**Vitruvius:** Under `<LAND_GENERATION>`:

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

The land begins on the exact middle, `land_position 50 50`, and is made of `DESERT`.

The land of the players must leave room for it in the middle. This piece comes from the real map SYNC_Team_Acropolis.

---

### 156

> **They ask:** I want gold, stone and berries for each player on this map. Send me the complete script, please.
>
> > *[Map of 3,825 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- Gold: 2 groups of 7 for each player, 13 to 24 tiles away, and 8 tiles between the groups.
- Stone: 2 groups of 5 for each player, 15 to 25 tiles away, and 8 tiles between the groups.
- Berries: 6 for each player, 11 to 12 tiles away.

The whole map, from its first line to its last:

> *[Map of 4,721 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 157

> **They ask:** Give me the block that sets up each player: Town Center, villagers and scout. Something from a real map, please.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object TOWN_CENTER {
  set_place_for_every_player
  min_distance_to_players 0
  max_distance_to_players 0
}

create_object SCOUT {
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}

create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 6
}
```

- Town Center: one for each player, on the very spot where the player begins.
- The scout: one for each player, 7 to 9 tiles away.
- Villagers: as many as the civilization should have (no number is written), for each player, 6 tiles away.

The players need a land of their own, `create_player_lands`, or nobody is placed. This piece comes from the real map MRC_Mountainside v1.4.

---

### 158

> **They ask:** Put deep fish and shore fish into the sea. Something from a real map, please.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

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

- `SHORE_FISH`: 30 before scaling, and the number grows with the size of the map, and 4 tiles between the groups.
- `DORADO`: 25 before scaling, and the number grows with the size of the map, and 4 tiles between the groups.
- `SALMON`: 20 before scaling, and the number grows with the size of the map, and 5 tiles between the groups.
- `MARLIN1`: 15 before scaling, and the number grows with the size of the map, and 6 tiles between the groups.

It needs water on the map, or nothing is placed. This piece comes from the real map SYNC_Cross.

---

### 159

> **They ask:** My map has water and no fish. Write some. One I can paste as it is.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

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

- `SHORE_FISH`: 28 before scaling, and the number grows with the size of the map, and 7 tiles between the groups.
- `SNAPPER`: 30 before scaling, and the number grows with the size of the map, and 7 tiles between the groups.

It needs water on the map, or nothing is placed. This piece comes from the real map GOLDEN_ATOLL.

---

### 160

> **They ask:** How do I add wolves? Keep it short.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object WOLF {
  number_of_objects 4
  set_scaling_to_player_number
  set_gaia_object_only
  min_distance_to_players 30
  max_distance_to_players 40
}
```

- Wolves: 4 for every player in the game, 30 to 40 tiles away.

The distance keeps them off the first villagers. This piece comes from the real map MRC_Kingless Hill v1.3.

---

### 161

> **They ask:** Add cliffs to this map and give me the whole file back.
>
> > *[Map of 5,564 characters, whole in the lesson itself.]*

**Vitruvius:** Your map has no `<CLIFF_GENERATION>` section yet, so it comes with its heading, before `<TERRAIN_GENERATION>`.

Between 5 and 8 cliffs.

The whole map, from its first line to its last:

> *[Map of 5,771 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 162

> **They ask:** How do I add wolves? Another version than the usual one.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object WOLF {
  number_of_groups 3
  number_of_objects 1
  set_loose_grouping
  set_scaling_to_map_size
  set_gaia_object_only
  temp_min_distance_group_placement 10
  min_distance_to_players 40
}
```

- Wolves: 3 groups of 1 before scaling, and the number grows with the size of the map, at least 40 tiles from the players, and 10 tiles between the groups.

The distance keeps them off the first villagers. This piece comes from the real map SYNC_Hideout.

---

### 163

> **They ask:** Add single trees to this map and give me the whole file back.
>
> > *[Map of 5,037 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- `PINETREE`: 20 before scaling, and the number grows with the size of the map, at least 8 tiles from the players.

The whole map, from its first line to its last:

> *[Map of 5,165 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 164

> **They ask:** I want wolves on this map. Send me the complete script, please.
>
> > *[Map of 5,395 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- Wolves: 3 groups of 1 before scaling, and the number grows with the size of the map, at least 40 tiles from the players, and 20 tiles between the groups.

The whole map, from its first line to its last:

> *[Map of 5,600 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 165

> **They ask:** What must I add so that Regicide works, with a king and a castle? One I can paste as it is.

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
  min_distance_to_players 8
  set_circular_placement
  find_closest
  min_distance_group_placement 4
  terrain_to_place_on ROAD
}
endif
```

- The king: one for each player, at least 6 tiles from the players.
- Villagers: 7 for each player, 6 to 8 tiles away.
- The castle: one for each player, at least 8 tiles from the players.

With `if REGICIDE` around it, other games do not notice it. This piece comes from the real map ZN@UrbanBrawl.

---

### 166

> **They ask:** The land is flat as a table. Give me hills. Another version than the usual one.

**Vitruvius:** Under `<ELEVATION_GENERATION>`:

```rms
create_elevation 3 {
  base_terrain DIRT
  number_of_clumps 14
  number_of_tiles 2000
  enable_balanced_elevation
}
```

- Hills up to 3 high, in 14 groups, on DIRT only.

Hills see only the grounds laid in `<LAND_GENERATION>`, for the forests come later. This piece comes from the real map special_map_theeye.

---

### 167

> **They ask:** Add hills to this map. Only the new part, and tell me where it goes.
>
> > *[Map of 5,216 characters, whole in the lesson itself.]*

**Vitruvius:** Your map has no `<ELEVATION_GENERATION>` section yet, so it comes with its heading, before `<TERRAIN_GENERATION>`.

- Hills up to 1 high, in 32 groups, on GRASS only.

```rms
<ELEVATION_GENERATION>
create_elevation 1 {
  base_terrain GRASS
  number_of_tiles 1250
  number_of_clumps 32
  set_scale_by_groups
}
```

Hills see only the grounds laid in `<LAND_GENERATION>`, for the forests come later. I have read it, not played it: generate the map and look.

---

### 168

> **They ask:** Make my map fit for Regicide. Something from a real map, please.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
if REGICIDE
create_object VILLAGER {
  number_of_objects 7
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 6
}

create_object KING {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 6
}

create_object CASTLE {
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 10
}
endif
```

- Villagers: 7 for each player, 6 tiles away.
- The king: one for each player, 6 tiles away.
- The castle: one for each player, 10 tiles away.

With `if REGICIDE` around it, other games do not notice it. This piece comes from the real map New Forest Maze 256x.

---

### 169

> **They ask:** Write the home resources: gold, stone, berries, the same for everyone.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object FORAGE {
  number_of_objects 6
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 13
  set_circular_placement
  min_distance_group_placement 4
  avoid_forest_zone 3
  max_distance_to_other_zones 5
}

create_object GOLD {
  number_of_objects 6
  number_of_groups 2
  temp_min_distance_group_placement 8
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 16
  set_circular_placement
  min_distance_group_placement 4
  max_distance_to_other_zones 3
  avoid_forest_zone 3
}

create_object STONE {
  number_of_objects 5
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 16
  set_circular_placement
  min_distance_group_placement 4
  max_distance_to_other_zones 3
  avoid_forest_zone 2
}
```

- Berries: 6 for each player, 9 to 13 tiles away.
- Gold: 2 groups of 6 for each player, 10 to 16 tiles away, and 8 tiles between the groups.
- Stone: 5 for each player, 10 to 16 tiles away.

`set_gaia_object_only` must stand beside `set_place_for_every_player`, for no player owns a mine. This piece comes from the real map ZN@Wheel.

---

### 170

> **They ask:** Add gold, stone and berries for each player to this map and give me the whole file back.
>
> > *[Map of 4,344 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- Berries: 6 for each player, 10 to 12 tiles away.
- Gold: 2 groups of 7 for each player, 13 to 24 tiles away.
- Stone: 2 groups of 5 for each player, 15 to 25 tiles away.

The whole map, from its first line to its last:

> *[Map of 5,185 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 171

> **They ask:** My forests wall the players in. Cut ways through them.

**Vitruvius:** Under `<CONNECTION_GENERATION>`:

```rms
create_connect_all_lands {
  replace_terrain DLC_MANGROVEFOREST RICE_FARM_66%
  terrain_cost DLC_MANGROVEFOREST 15
  terrain_size DLC_MANGROVEFOREST 5 0
}
```

Wherever the way meets a wood, the trees give place to open ground.

Each kind of forest on your map wants a line of its own here. This piece comes from the real map ZN@RiceTerraces.

---

### 172

> **They ask:** Add gold, stone and berries for each player to this map and give me the whole file back.
>
> > *[Map of 3,588 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- Berries: 6 for each player, 10 to 13 tiles away.
- Gold: 7 for each player, 13 to 16 tiles away.
- Gold: 4 for each player, 19 to 24 tiles away.
- Gold: 4 for each player, 25 to 30 tiles away.
- Stone: 5 for each player, 14 to 19 tiles away.
- Stone: 4 for each player, 22 to 29 tiles away.

The whole map, from its first line to its last:

> *[Map of 5,174 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 173

> **They ask:** Where and how do I put relics into this map?
>
> > *[Map of 5,215 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<CONNECTION_GENERATION>`.

- Relics: 5 groups of 1, at least 25 tiles from the players.

```rms
create_object RELIC {
  number_of_objects 1
  number_of_groups 5
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 25
  min_distance_group_placement 20
}
```

Relics belong to nobody, so no player line is needed. I have read it, not played it: generate the map and look.

---

### 174

> **They ask:** This map lacks wolves. What do I paste, and where?
>
> > *[Map of 5,215 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<CONNECTION_GENERATION>`.

- Wolves: 3 groups of 1 before scaling, and the number grows with the size of the map, at least 40 tiles from the players, and 15 tiles between the groups.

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

The distance keeps them off the first villagers. I have read it, not played it: generate the map and look.

---

### 175

> **They ask:** What must I add so that Regicide works, with a king and a castle? Something from a real map, please.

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
  min_distance_to_players 9
  max_distance_to_players 11
  set_circular_placement
  min_distance_group_placement 2
  find_closest_to_map_center
}
endif
```

- The king: one for each player, at least 6 tiles from the players.
- Villagers: 7 for each player, 6 to 8 tiles away.
- The castle: one for each player, 9 to 11 tiles away.

With `if REGICIDE` around it, other games do not notice it. This piece comes from the real map ZN@AnyWallArena.

---

### 176

> **They ask:** I want ways through the woods on this map. Send me the complete script, please.
>
> > *[Map of 5,564 characters, whole in the lesson itself.]*

**Vitruvius:** Your map has no `<CONNECTION_GENERATION>` section yet, so it comes with its heading, before `<OBJECTS_GENERATION>`.

Wherever the way meets a wood, the trees give place to open ground.

The whole map, from its first line to its last:

> *[Map of 5,699 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 177

> **They ask:** I want some cliffs. Something from a real map, please.

**Vitruvius:** Under `<CLIFF_GENERATION>`:

```rms
min_number_of_cliffs 3
max_number_of_cliffs 5
min_length_of_cliff  4
max_length_of_cliff  5
cliff_curliness      10
min_distance_cliffs  3
```

Between 3 and 5 cliffs.

The section stands between the hills and the terrains. This piece comes from the real map WSVG_Migration.

---

### 178

> **They ask:** I want fords through the water on this map. Send me the complete script, please.
>
> > *[Map of 5,827 characters, whole in the lesson itself.]*

**Vitruvius:** Your map has no `<CONNECTION_GENERATION>` section yet, so it comes with its heading, before `<OBJECTS_GENERATION>`.

Where the way crosses water, the water turns to shallows, and units walk through. It joins the lands of all players.

The whole map, from its first line to its last:

> *[Map of 6,036 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 179

> **They ask:** Add ways through the woods to this map. Only the new part, and tell me where it goes.
>
> > *[Map of 5,828 characters, whole in the lesson itself.]*

**Vitruvius:** Your map has no `<CONNECTION_GENERATION>` section yet, so it comes with its heading, before `<OBJECTS_GENERATION>`.

Wherever the way meets a wood, the trees give place to open ground.

```rms
<CONNECTION_GENERATION>
create_connect_all_lands {
  replace_terrain PINE_FOREST GRASS
  terrain_cost PINE_FOREST 7
  terrain_size PINE_FOREST 8 1
}
```

Each kind of forest on your map wants a line of its own here. I have read it, not played it: generate the map and look.

---

### 180

> **They ask:** How do I add wolves?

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
}
```

- Wolves: 2 groups of 1 before scaling, and the number grows with the size of the map, 40 to 120 tiles away.

The distance keeps them off the first villagers. This piece comes from the real map CM_AP_Two_Rivers.

---

### 181

> **They ask:** Add wolves to this map and give me the whole file back.
>
> > *[Map of 5,181 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- Wolves: 3 groups of 1 before scaling, and the number grows with the size of the map, at least 40 tiles from the players, and 15 tiles between the groups.

The whole map, from its first line to its last:

> *[Map of 5,386 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 182

> **They ask:** This map lacks gold, stone and berries for each player. What do I paste, and where?
>
> > *[Map of 3,343 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- Gold: 2 groups of 6 for each player, 8 to 12 tiles away.
- Stone: 2 groups of 4 for each player, 8 to 12 tiles away.
- Berries: 2 for each player, 10 to 12 tiles away.

```rms
create_object GOLD {
  number_of_groups 2
  number_of_objects 6
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 8
  max_distance_to_players 12
  min_distance_group_placement 1
  max_distance_to_other_zones 7
}

create_object STONE {
  number_of_groups 2
  number_of_objects 4
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 8
  max_distance_to_players 12
  min_distance_group_placement 1
  max_distance_to_other_zones 7
}

create_object FORAGE {
  number_of_objects 2
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 12
  min_distance_group_placement 6
}
```

`set_gaia_object_only` must stand beside `set_place_for_every_player`, for no player owns a mine. I have read it, not played it: generate the map and look.

---

### 183

> **They ask:** Write the home resources: gold, stone, berries, the same for everyone. Something from a real map, please.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object FORAGE {
  number_of_objects 6
  number_of_groups 1
  set_tight_grouping
  group_placement_radius 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 12
  min_distance_group_placement 6
}

create_object GOLD {
  number_of_objects 7
  number_of_groups 2
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 13
  max_distance_to_players 24
  min_distance_group_placement 8
  max_distance_to_other_zones 7
}

create_object STONE {
  number_of_objects 5
  number_of_groups 2
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 15
  max_distance_to_players 25
  min_distance_group_placement 8
  max_distance_to_other_zones 7
}
```

- Berries: 6 for each player, 10 to 12 tiles away.
- Gold: 2 groups of 7 for each player, 13 to 24 tiles away.
- Stone: 2 groups of 5 for each player, 15 to 25 tiles away.

`set_gaia_object_only` must stand beside `set_place_for_every_player`, for no player owns a mine. This piece comes from the real map SYNC_Windmill.

---

### 184

> **They ask:** Where and how do I put wolves into this map?
>
> > *[Map of 5,428 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- Wolves: 4 for every player in the game, 30 to 40 tiles away.

```rms
create_object WOLF {
  number_of_objects 4
  set_scaling_to_player_number
  set_gaia_object_only
  min_distance_to_players 30
  max_distance_to_players 40
}
```

The distance keeps them off the first villagers. I have read it, not played it: generate the map and look.

---

### 185

> **They ask:** Write straggler trees. And tell me what the numbers do.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object OAKTREE {
  number_of_objects 12
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 8
  min_distance_group_placement 2
  terrain_to_place_on DIRT_SNOW
}

create_object PINETREE {
  number_of_objects 18
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 8
}

create_object SNOW_PINE_TREE {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 5
  min_distance_group_placement 2
}
```

- `OAKTREE`: 12 before scaling, and the number grows with the size of the map, at least 8 tiles from the players.
- `PINETREE`: 18 before scaling, and the number grows with the size of the map, at least 8 tiles from the players.
- `SNOW_PINE_TREE`: 2 for each player, 4 to 5 tiles away.

Place them after the mines, so that they do not take the best ground. This piece comes from the real map RESERVOIR2.

---

### 186

> **They ask:** Add relics to this map and give me the whole file back.
>
> > *[Map of 4,566 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, before `<ELEVATION_GENERATION>`.

- Relics: 5, at least 25 tiles from the players, and 20 tiles between the groups.

The whole map, from its first line to its last:

> *[Map of 4,704 characters, whole in the lesson itself.]*

The rest I left as it was. I have read it, not played it: generate the map and look.

---

### 187

> **They ask:** How do I make a shallow crossing? Another version than the usual one.

**Vitruvius:** Under `<CONNECTION_GENERATION>`:

```rms
create_connect_teams_lands {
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

Where the way crosses water, the water turns to shallows, and units walk through. It joins the lands of each team.

Write a `replace_terrain` for every kind of water the way may meet: a kind that is not named stays as it is. This piece comes from the real map ARCHIPEL.

---

### 188

> **They ask:** Write a hills section. And tell me what the numbers do.

**Vitruvius:** Under `<ELEVATION_GENERATION>`:

```rms
create_elevation 4 {
  base_terrain GRASS
  number_of_tiles 2500
  number_of_clumps 32
  set_scale_by_groups
}
```

- Hills up to 4 high, in 32 groups, on GRASS only.

Hills see only the grounds laid in `<LAND_GENERATION>`, for the forests come later. This piece comes from the real map EPICENTER.

---

### 189

> **They ask:** Where and how do I put fish into this map?
>
> > *[Map of 4,864 characters, whole in the lesson itself.]*

**Vitruvius:** It goes to the end of `<OBJECTS_GENERATION>`, at the end of the file.

- `SHORE_FISH`: 40 before scaling, and the number grows with the size of the map, and 6 tiles between the groups.
- `TUNA`: 25 before scaling, and the number grows with the size of the map, and 7 tiles between the groups.
- `MARLIN2`: 12 before scaling, and the number grows with the size of the map, and 8 tiles between the groups.

```rms
create_object SHORE_FISH {
  number_of_objects 40
  set_gaia_object_only
  set_scaling_to_map_size
  temp_min_distance_group_placement 6
}

create_object TUNA {
  number_of_objects 25
  set_gaia_object_only
  set_scaling_to_map_size
  temp_min_distance_group_placement 7
  terrain_to_place_on MED_WATER
}

create_object MARLIN2 {
  number_of_objects 12
  set_gaia_object_only
  set_scaling_to_map_size
  temp_min_distance_group_placement 8
  terrain_to_place_on MED_WATER
}
```

It needs water on the map, or nothing is placed. I have read it, not played it: generate the map and look.

---

### 190

> **They ask:** Where and how do I put fords through the water into this map?
>
> > *[Map of 5,828 characters, whole in the lesson itself.]*

**Vitruvius:** Your map has no `<CONNECTION_GENERATION>` section yet, so it comes with its heading, before `<OBJECTS_GENERATION>`.

Where the way crosses water, the water turns to shallows, and units walk through. It joins the lands that the command names.

```rms
<CONNECTION_GENERATION>
create_connect_all_lands {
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

### 191

> **They ask:** Let some wolves roam, but not at the town gates. And tell me what the numbers do.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object WOLF {
  number_of_groups 2
  number_of_objects 1
  set_loose_grouping
  set_scaling_to_map_size
  set_gaia_object_only
  temp_min_distance_group_placement 10
  min_distance_to_players 40
}
```

- Wolves: 2 groups of 1 before scaling, and the number grows with the size of the map, at least 40 tiles from the players, and 10 tiles between the groups.

The distance keeps them off the first villagers. This piece comes from the real map SYNC_Cross.

---

### 192

> **They ask:** What must I add so that Regicide works, with a king and a castle? Another version than the usual one.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
if REGICIDE
create_object VILLAGER {
  number_of_objects 7
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 7
}

create_object KING {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 7
}

create_object CASTLE {
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 11
}
endif
```

- Villagers: 7 for each player, 6 to 7 tiles away.
- The king: one for each player, 6 to 7 tiles away.
- The castle: one for each player, 10 to 11 tiles away.

With `if REGICIDE` around it, other games do not notice it. This piece comes from the real map SYNC_Arabia.

---

### 193

> **They ask:** How do I place sheep for everybody, some close and some farther off?

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object SHEEP {
  number_of_objects 4
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 8
}

create_object SHEEP {
  number_of_objects 2
  number_of_groups 2
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 8
}
```

- Sheep: 4 for each player, 4 to 8 tiles away.
- Sheep: 2 groups of 2 for each player, 4 to 8 tiles away.

Nearer sheep are found at once, farther ones must be scouted. This piece comes from the real map WSVG_Hamburger.

---

### 194

> **They ask:** Each player needs sheep at the start. Write it. Something from a real map, please.

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object SHEEP {
  number_of_objects 3
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 11
}
```

- Sheep: 3 for each player, 9 to 11 tiles away.

Nearer sheep are found at once, farther ones must be scouted. This piece comes from the real map VITAL_RIVER.

---

### 195

> **They ask:** Which block gives every player some hunt?

**Vitruvius:** Under `<OBJECTS_GENERATION>`:

```rms
create_object DEER {
  number_of_objects 4
  group_placement_radius 3
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 17
  max_distance_to_players 20
}

create_object BOAR {
  number_of_objects 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 15
  max_distance_to_players 20
}

create_object BOAR {
  number_of_objects 1
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 15
  max_distance_to_players 20
}
```

- Deer: 4 for each player, 17 to 20 tiles away.
- Boar: 1 for each player, 15 to 20 tiles away.
- Boar: 1 for each player, 15 to 20 tiles away.

Keep the beasts out of each other's way by the order: what stands first takes its place first. This piece comes from the real map SYNC_Islands.

---

[Back to the list](README.md)
