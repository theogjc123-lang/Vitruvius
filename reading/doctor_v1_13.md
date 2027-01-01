# The map doctor: mended, explained, counted, and given a new look, page 13 of 19

### 282

> **They ask:** It works on one map size and is broken on the others.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain PINE_FOREST {
>   base_terrain GRASS
>   land_percent 20
>   number_of_clumps 30
>   spacing_to_other_terrain_types 5
>   set_avoid_player_start_areas
> }
>
> <OBJECTS_GENERATION>
> create_object TOWN_CENTER {
>   set_place_for_every_player
>   group_placement_radius 18
>   min_distance_to_players 0
>   max_distance_to_players 0
> }
> create_object VILLAGER {
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 6
> }
> if LARGE_MAP
> create_object SCOUT {
>   set_place_for_every_player
>   min_distance_to_players 7
>   max_distance_to_players 9
> }
> create_object SHEEP {
>   number_of_objects 4
>   number_of_groups 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 9
>   max_distance_to_players 11
> }
> create_object SHEEP {
>   number_of_objects 2
>   number_of_groups 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 30
> }
> create_object DEER {
>   number_of_objects 4
>   number_of_groups 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 30
> }
> create_object BOAR {
>   number_of_objects 1
>   number_of_groups 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 16
>   max_distance_to_players 22
> }
> create_object GOLD {
>   number_of_objects 7
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 16
>   min_distance_group_placement 7
>   max_distance_to_other_zones 7
> }
> create_object STONE {
>   number_of_objects 5
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 18
>   min_distance_group_placement 7
>   max_distance_to_other_zones 7
> }
> create_object FORAGE {
>   number_of_objects 6
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 12
>   min_distance_group_placement 6
> }
> create_object RELIC {
>   number_of_objects 5
>   min_distance_to_players 25
>   temp_min_distance_group_placement 20
> }
> create_object GOLD {
>   number_of_objects 4
>   number_of_groups 1
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 25
>   max_distance_to_players 35
>   min_distance_group_placement 7
>   max_distance_to_other_zones 7
> }
> create_object GOLD {
>   number_of_groups 3
>   number_of_objects 3
>   group_variance 1
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 40
>   min_distance_group_placement 9
> }
> create_object STONE {
>   number_of_groups 2
>   number_of_objects 4
>   group_variance 1
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 40
>   min_distance_group_placement 9
> }
> ```

**Vitruvius:** Line 22 opens `if LARGE_MAP`, and no `endif` closes it. On every other size the game skips all that follows.

This piece mended, and the rest can stay as it is:

```rms
if LARGE_MAP
create_object SCOUT {
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}
endif
```

Try it in the game before you trust it; I can only read.

---

### 283

> **They ask:** My friend sent me this. What kind of map is it?
>
> > *[Map of 3,042 characters, whole in the lesson itself.]*

**Vitruvius:** A short briefing, taken from the script alone.

- **Hills:** 24 hills of up to 3 steps on grass snow, more on larger maps
- **Woods:** snow forest of 25 tiles in 2 clumps on dirt snow, snow forest of 15 percent in 16 clumps on grass snow
- **In the town:** one Town Center; one scout, 7 to 9 tiles from the town; the usual villagers; 4 sheep for each player, 10 to 12 tiles from the town
- **Near home:** 7 gold for each player, 12 to 16 tiles from the town; 2 groups of 2 sheep for each player, 14 to 30 tiles from the town; 2 boars for each player, 16 to 22 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town
- **Out in the field:** 4 gold for each player, 25 to 35 tiles from the town; 10 relics on dirt snow, more on larger maps
- **Beasts and the rest:** 4 wolves for each player, 30 to 40 tiles from the town; 2 snow pine trees for each player, 4 to 5 tiles from the town; 3 snow pine trees for each player, 6 to 8 tiles from the town; 100 shore fish

There is gold beyond the home mines, so whoever holds the open ground may outlast the other. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 16 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

The shapes of woods and lands are left to chance, so for chokepoints and walls you must look at the map itself.

---

### 284

> **They ask:** Red leaves and brown ground, but play it exactly as before.
>
> ```rms
> <LAND_GENERATION>
> base_terrain LEAVES
> create_player_lands {
>   terrain_type GRASS
>   land_percent 40
>   border_fuzziness 15
>   clumping_factor 12
>   base_size 12
>   bottom_border 15
>   top_border 15
>   left_border 15
>   right_border 15
> }
>
> <TERRAIN_GENERATION>
> create_terrain FOREST {
>   base_terrain GRASS
>   number_of_clumps 6
>   spacing_to_other_terrain_types 3
>   set_avoid_player_start_areas
>   land_percent 1
> }
> create_terrain MED_WATER {
>   base_terrain WATER
>   number_of_clumps 6
>   spacing_to_other_terrain_types 3
>   land_percent 40
> }
> create_terrain DEEP_WATER {
>   base_terrain MED_WATER
>   number_of_clumps 6
>   spacing_to_other_terrain_types 5
>   land_percent 5
> }
> create_terrain DEEP_WATER {
>   base_terrain MED_WATER
>   number_of_clumps 20
>   spacing_to_other_terrain_types 1
>   land_percent 1
> }
> create_terrain MED_WATER {
>   base_terrain DEEP_WATER
>   number_of_clumps 30
>   spacing_to_other_terrain_types 1
>   land_percent 1
> }
> create_terrain WATER {
>   base_terrain MED_WATER
>   number_of_clumps 30
>   spacing_to_other_terrain_types 1
>   land_percent 1
> }
>
> <OBJECTS_GENERATION>
> create_object RELIC {
>   number_of_objects 1
>   number_of_groups 5
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 25
>   min_distance_group_placement 20
> }
> create_object GOLD {
>   number_of_groups 5
>   number_of_objects 5
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 30
>   min_distance_group_placement 20
>   max_distance_to_other_zones 7
> }
> create_object STONE {
>   number_of_groups 4
>   number_of_objects 5
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 30
>   min_distance_group_placement 20
>   max_distance_to_other_zones 7
> }
> ```

**Vitruvius:** The leaves have turned. Only names have changed; every number stands as it stood.

```rms
<LAND_GENERATION>
base_terrain LEAVES
create_player_lands {
  terrain_type GRASS3
  land_percent 40
  border_fuzziness 15
  clumping_factor 12
  base_size 12
  bottom_border 15
  top_border 15
  left_border 15
  right_border 15
}

<TERRAIN_GENERATION>
color_correction CC_AUTUMN
create_terrain DLC_FORESTAUTUMN {
  base_terrain GRASS3
  number_of_clumps 6
  spacing_to_other_terrain_types 3
  set_avoid_player_start_areas
  land_percent 1
}
create_terrain MED_WATER {
  base_terrain WATER
  number_of_clumps 6
  spacing_to_other_terrain_types 3
  land_percent 40
}
create_terrain DEEP_WATER {
  base_terrain MED_WATER
  number_of_clumps 6
  spacing_to_other_terrain_types 5
  land_percent 5
}
create_terrain DEEP_WATER {
  base_terrain MED_WATER
  number_of_clumps 20
  spacing_to_other_terrain_types 1
  land_percent 1
}
create_terrain MED_WATER {
  base_terrain DEEP_WATER
  number_of_clumps 30
  spacing_to_other_terrain_types 1
  land_percent 1
}
create_terrain WATER {
  base_terrain MED_WATER
  number_of_clumps 30
  spacing_to_other_terrain_types 1
  land_percent 1
}

<OBJECTS_GENERATION>
create_object RELIC {
  number_of_objects 1
  number_of_groups 5
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 25
  min_distance_group_placement 20
}
create_object GOLD {
  number_of_groups 5
  number_of_objects 5
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 30
  min_distance_group_placement 20
  max_distance_to_other_zones 7
}
create_object STONE {
  number_of_groups 4
  number_of_objects 5
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 30
  min_distance_group_placement 20
  max_distance_to_other_zones 7
}
```

What I changed:
- `GRASS` to `GRASS3`
- `FOREST` to `DLC_FORESTAUTUMN`
- the light, with `color_correction CC_AUTUMN` (Definitive Edition only)

I left `DEEP_WATER`, `MED_WATER` and `WATER` alone. Generate it once and see whether the new colours please you.

---

### 285

> **They ask:** Can this be in the desert instead?
>
> ```rms
> <LAND_GENERATION>
> base_terrain DESERT
> create_player_lands {
>   terrain_type DESERT
>   land_percent 50
>   base_size 20
>   border_fuzziness 20
>   clumping_factor 20
>   left_border 5
>   right_border 5
>   top_border 5
>   bottom_border 5
>   other_zone_avoidance_distance 0
> }
>
> create_land {
>   terrain_type GRASS2
>   land_percent 25
>   border_fuzziness 10
>   clumping_factor 15
>   land_id 3
>   left_border 26
>   right_border 26
>   top_border 26
>   bottom_border 26
> }
>
> <TERRAIN_GENERATION>
> create_terrain PALM_DESERT {
>   base_terrain DESERT
>   spacing_to_other_terrain_types 5
>   land_percent 5
>   number_of_clumps 100
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain JUNGLE {
>   base_terrain GRASS2
>   spacing_to_other_terrain_types 0
>   land_percent 3
>   number_of_clumps 20
> }
>
> <OBJECTS_GENERATION>
> create_object GOLD {
>   number_of_objects 4
>   number_of_groups 1
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 25
>   max_distance_to_players 35
>   min_distance_group_placement 7
>   max_distance_to_other_zones 7
> }
> create_object GOLD {
>   number_of_groups 3
>   number_of_objects 3
>   group_variance 1
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 40
>   min_distance_group_placement 9
> }
> create_object STONE {
>   number_of_groups 2
>   number_of_objects 4
>   group_variance 1
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 40
>   min_distance_group_placement 9
> }
> create_object RELIC {
>   number_of_objects 5
>   min_distance_to_players 25
>   temp_min_distance_group_placement 20
> }
> create_object HAWK {
>   number_of_objects 6
> }
> create_object JAGUAR {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_group_placement 12
>   min_distance_to_players 30
>   max_distance_to_players 40
> }
> create_object JAGUAR {
>   number_of_groups 2
>   set_loose_grouping
>   number_of_objects 1
>   set_scaling_to_map_size
>   set_gaia_object_only
>   min_distance_group_placement 12
>   min_distance_to_players 40
>   max_distance_to_players 120
> }
> create_object PALMTREE {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 4
>   max_distance_to_players 5
>   min_distance_group_placement 2
> }
> create_object PALMTREE {
>   number_of_objects 3
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 8
>   min_distance_group_placement 2
> }
> create_object SHORE_FISH {
>   number_of_objects 25
>   set_scaling_to_map_size
>   min_distance_group_placement 5
>   set_gaia_object_only
> }
> ```

**Vitruvius:** Sand and palms, and the same game beneath them. Only names have changed; every number stands as it stood.

```rms
<LAND_GENERATION>
base_terrain DESERT
create_player_lands {
  terrain_type DESERT
  land_percent 50
  base_size 20
  border_fuzziness 20
  clumping_factor 20
  left_border 5
  right_border 5
  top_border 5
  bottom_border 5
  other_zone_avoidance_distance 0
}

create_land {
  terrain_type DIRT3
  land_percent 25
  border_fuzziness 10
  clumping_factor 15
  land_id 3
  left_border 26
  right_border 26
  top_border 26
  bottom_border 26
}

<TERRAIN_GENERATION>
color_correction CC_DESERT
create_terrain PALM_DESERT {
  base_terrain DESERT
  spacing_to_other_terrain_types 5
  land_percent 5
  number_of_clumps 100
  set_avoid_player_start_areas
  set_scale_by_groups
}
create_terrain PALM_DESERT {
  base_terrain DIRT3
  spacing_to_other_terrain_types 0
  land_percent 3
  number_of_clumps 20
}

<OBJECTS_GENERATION>
create_object GOLD {
  number_of_objects 4
  number_of_groups 1
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 25
  max_distance_to_players 35
  min_distance_group_placement 7
  max_distance_to_other_zones 7
}
create_object GOLD {
  number_of_groups 3
  number_of_objects 3
  group_variance 1
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 40
  min_distance_group_placement 9
}
create_object STONE {
  number_of_groups 2
  number_of_objects 4
  group_variance 1
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 40
  min_distance_group_placement 9
}
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 25
  temp_min_distance_group_placement 20
}
create_object HAWK {
  number_of_objects 6
}
create_object JAGUAR {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_group_placement 12
  min_distance_to_players 30
  max_distance_to_players 40
}
create_object JAGUAR {
  number_of_groups 2
  set_loose_grouping
  number_of_objects 1
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 12
  min_distance_to_players 40
  max_distance_to_players 120
}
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
create_object SHORE_FISH {
  number_of_objects 25
  set_scaling_to_map_size
  min_distance_group_placement 5
  set_gaia_object_only
}
```

What I changed:
- `GRASS2` to `DIRT3`
- `JUNGLE` to `PALM_DESERT`
- the light, with `color_correction CC_DESERT` (Definitive Edition only)

I also left the animals, for another beast may carry another amount of food. Generate it once and see whether the new colours please you.

---

### 286

> **They ask:** Nothing below my note happens any more.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain PALM_DESERT {
>   base_terrain DIRT
>   spacing_to_other_terrain_types 4
>   land_percent 8
>   number_of_clumps 30
>   clumping_factor 100
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> /* looks better so
> create_terrain PALM_DESERT {
>   base_terrain DESERT
>   spacing_to_other_terrain_types 5
>   land_percent 4
>   number_of_clumps 20
>   clumping_factor 100
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> <CONNECTION_GENERATION>
> create_connect_all_players_land {
>   replace_terrain WATER GRASS2
>   replace_terrain BEACH GRASS2
>   terrain_cost WATER 40
>   terrain_cost FOREST 1
>   terrain_cost PINE_FOREST 1
>   terrain_cost SHALLOW 1
>   terrain_cost GRASS 3
>   terrain_cost GRASS2 1
>   terrain_cost GRASS3 3
>   terrain_cost BEACH 40
>   terrain_size WATER 15 0
>   terrain_size BEACH 7 0
>   terrain_size GRASS 0 0
>   terrain_size GRASS2 0 0
>   terrain_size GRASS3 0 0
>   terrain_size FOREST 0 0
>   terrain_size PINE_FOREST 0 0
> }
>
> <OBJECTS_GENERATION>
> create_object GOLD {
>   number_of_groups 100
>   number_of_objects 4
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 30
>   temp_min_distance_group_placement 40
> }
> create_object STONE {
>   number_of_groups 100
>   number_of_objects 3
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 30
>   temp_min_distance_group_placement 40
> }
> create_object RELIC {
>   number_of_objects 1
>   number_of_groups 2
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 25
>   min_distance_group_placement 20
> }
> ```

**Vitruvius:** The remark that begins on line 11 is never closed. Everything after `/*` is remark for the game until it meets `*/`, so the rest of your script is not read.

Put this in its place:

```rms
/* looks better so */
create_terrain PALM_DESERT {
  base_terrain DESERT
  spacing_to_other_terrain_types 5
  land_percent 4
  number_of_clumps 20
  clumping_factor 100
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

Only the game can confirm it, so generate the map two or three times.

---

### 287

> **They ask:** I am casting a game on this map. Give me the facts.
>
> > *[Map of 3,501 characters, whole in the lesson itself.]*

**Vitruvius:** I have read it from top to bottom. This is what your players will meet.

- **The land:** grass everywhere; one grass 2 land of 55 percent for each player
- **Woods:** pine forest of 6 percent in 15 clumps on grass 2
- **Near home:** 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
- **Out in the field:** 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
- **Beasts and the rest:** 6 hawks; 6 macaw; 2 wolves for each player, 30 to 40 tiles from the town; 2 pine trees for each player, 4 to 5 tiles from the town; 3 pine trees for each player, 6 to 8 tiles from the town; 5 dorado, more on larger maps

There is gold beyond the home mines, so whoever holds the open ground may outlast the other. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 18 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

How it plays, I cannot read here. Generate it a few times and walk round it.

---

### 288

> **They ask:** I am casting a game on this map. Give me the facts.
>
> > *[Map of 4,037 characters, whole in the lesson itself.]*

**Vitruvius:** A short briefing, taken from the script alone.

- **The land:** grass everywhere; one leaves land of 16 percent for each player; a forest land of 90 percent
- **Hills:** 15 hills of up to 4 steps on grass, more on larger maps
- **Woods:** pine forest of 4 percent in 6 clumps on grass, forest of 20 tiles in 10 clumps on leaves, pine forest of 8 percent in 100 clumps on forest
- **Near home:** 2 sheep for each player, 12 to 24 tiles from the town; 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 26 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town
- **Out in the field:** 3 groups of 3 gold, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns; 2 relics, each apart, at least 25 tiles from the towns
- **Beasts and the rest:** 16 dorado, more on larger maps; 16 tuna, more on larger maps; 16 snapper, more on larger maps; 6 marlin, more on larger maps; 25 shore fish, more on larger maps; 2 oak trees for each player, 4 to 5 tiles from the town

There is gold beyond the home mines, so whoever holds the open ground may outlast the other. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 18 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

How it plays, I cannot read here. Generate it a few times and walk round it.

---

### 289

> **They ask:** I added one line and it changes nothing.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object SHEEP {
>   number_of_objects 2
>   number_of_groups 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 30
> }
> create_object DEER {
>   number_of_objects 4
>   number_of_groups 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 30
> }
> create_object BOAR {
>   number_of_objects 1
>   number_of_groups 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 2
>   max_distance_to_players 4
> }
> create_object GOLD {
>   number_of_objects 7
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 16
>   min_distance_group_placement 7
>   max_distance_to_other_zones 7
> }
> create_object STONE {
>   number_of_objects 5
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 18
>   min_distance_group_placement 7
>   max_distance_to_other_zones 7
> }
> create_object FORAGE {
>   number_of_objects 6
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 12
>   min_distance_group_placement 6
> }
> create_object RELIC {
>   number_of_objects 5
>   min_distance_to_players 25
>   temp_min_distance_group_placement 20
> }
> create_object HAWK {
>   number_of_objects 3
> }
> create_object DORADO {
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>   min_distance_group_placement 4
> }
> create_object TUNA {
>   land_percent 10
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 4
>   min_distance_group_placement 4
> }
> create_object SNAPPER {
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>   min_distance_group_placement 4
> }
> create_object MARLIN1 {
>   set_scaling_to_map_size
>   set_gaia_object_only
>   min_distance_group_placement 10
>   max_distance_to_other_zones 7
> }
> create_object SHORE_FISH {
>   number_of_objects 25
>   set_scaling_to_map_size
>   min_distance_group_placement 5
>   set_gaia_object_only
> }
> ```

**Vitruvius:** Line 76, `land_percent 10`, stands inside `create_object`, where it has no meaning. That word belongs inside `create_land`, `create_player_lands` or `create_terrain`. I took it out.

This piece mended, and the rest can stay as it is:

```rms
create_object TUNA {
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 4
  min_distance_group_placement 4
}
```

The checker is content with it now. Let the game have the last word.

---

### 290

> **They ask:** My friend sent me this. What kind of map is it?
>
> > *[Map of 3,744 characters, whole in the lesson itself.]*

**Vitruvius:** So stands the land, as the script orders it.

- **Woods:** forest of 20 percent in 30 clumps on grass 2
- **In the town:** one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
- **Near home:** 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
- **Out in the field:** 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
- **Beasts and the rest:** 3 macaw; 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin, more on larger maps; 25 shore fish, more on larger maps

There is gold beyond the home mines, so whoever holds the open ground may outlast the other. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 18 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

The shapes of woods and lands are left to chance, so for chokepoints and walls you must look at the map itself.

---

### 291

> **They ask:** Count the boars for me, we are 2.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object BOAR {
>   number_of_objects 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 16
>   max_distance_to_players 21
>   min_distance_group_placement 3
> }
> create_object BOAR {
>   number_of_objects 1
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 16
>   max_distance_to_players 22
>   min_distance_group_placement 3
> }
> create_object FORAGE {
>   number_of_objects 6
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 12
>   min_distance_group_placement 3
> }
> create_object GOLD {
>   number_of_objects 7
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 16
>   min_distance_group_placement 6
>   max_distance_to_other_zones 7
> }
> create_object STONE {
>   number_of_objects 5
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 17
>   min_distance_group_placement 6
>   max_distance_to_other_zones 7
> }
> ```

**Vitruvius:** **4 boars** with 2 players, if the game finds room for all of them.

- 1, for each of 2 players: 1 × 2 = 2
- 1, for each of 2 players: 1 × 2 = 2

Together: 4.

---

### 292

> **They ask:** We play this on Saturday. Can you tell the players in plain words what to expect?
>
> > *[Map of 3,903 characters, whole in the lesson itself.]*

**Vitruvius:** I have read it from top to bottom. This is what your players will meet.

- **The land:** forest everywhere; one grass land of 65 percent for each player
- **Woods:** forest of 9 percent in 11 clumps
- **In the town:** one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
- **Near home:** 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
- **Out in the field:** 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
- **Beasts and the rest:** 3 macaw; 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin, more on larger maps; 25 shore fish, more on larger maps

There is gold beyond the home mines, so whoever holds the open ground may outlast the other. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 18 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

What the script cannot tell: whether you can wall easily, or how far the first trees really stand. The game grows those anew each time.

---

### 293

> **They ask:** I am casting a game on this map. Give me the facts.
>
> > *[Map of 3,933 characters, whole in the lesson itself.]*

**Vitruvius:** I have read it from top to bottom. This is what your players will meet.

- **The land:** water everywhere; a grass land of 4 percent as land 100
- **Woods:** pine forest of 16 percent in 11 clumps
- **Near home:** 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
- **Out in the field:** 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 7 gold on land 100; 2 groups of 5 gold on land 100; 5 stone on land 100
- **Beasts and the rest:** 4 macaw; 2 wolves for each player, 30 to 40 tiles from the town; 2 wolves, each apart, more on larger maps, 40 to 120 tiles from the town; 2 pine trees for each player, 4 to 5 tiles from the town; 3 pine trees for each player, 6 to 8 tiles from the town; 1 dorado, more on larger maps

There is gold beyond the home mines, so whoever holds the open ground may outlast the other. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 18 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

What the script cannot tell: whether you can wall easily, or how far the first trees really stand. The game grows those anew each time.

---

### 294

> **They ask:** Count the berry bushes for me, we are 2.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object TURKEY {
>   number_of_objects 2
>   number_of_groups 2
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 27
>   min_distance_group_placement 3
> }
> create_object TURKEY {
>   number_of_objects 2
>   number_of_groups 2
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 18
>   max_distance_to_players 30
>   min_distance_group_placement 3
> }
> create_object DEER {
>   number_of_objects 4
>   group_placement_radius 3
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 18
>   max_distance_to_players 24
> }
> create_object JAVELINA {
>   number_of_objects 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 16
>   max_distance_to_players 21
>   min_distance_group_placement 3
> }
> create_object FORAGE {
>   number_of_objects 6
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 17
>   min_distance_group_placement 6
> }
> create_object GOLD {
>   number_of_objects 7
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 13
>   max_distance_to_players 16
>   min_distance_group_placement 8
>   max_distance_to_other_zones 7
> }
> ```

**Vitruvius:** **12 berry bushes** with 2 players, if the game finds room for all of them.

- 6, for each of 2 players: 6 × 2 = 12

---

### 295

> **They ask:** Is every line here in its right place?
>
> ```rms
> <ELEVATION_GENERATION>
> create_elevation 7 {
>   base_terrain SNOW
>   number_of_clumps 14
>   number_of_tiles 1000
>   set_scale_by_groups
>   set_scale_by_size
> }
>
> <TERRAIN_GENERATION>
> create_terrain DIRT_SNOW {
>   base_terrain SNOW
>   number_of_clumps 8
>   spacing_to_other_terrain_types 0
>   land_percent 9
>   set_scale_by_size
> }
> create_terrain GRASS_SNOW {
>   base_terrain SNOW
>   number_of_clumps 24
>   spacing_to_other_terrain_types 0
>   land_percent 2
>   set_scale_by_size
> }
> create_terrain WATER {
>   number_of_objects 5
>   base_terrain ICE
>   number_of_clumps 8
>   spacing_to_other_terrain_types 2
>   land_percent 0
>   set_scale_by_size
> }
>
> <OBJECTS_GENERATION>
> create_object TOWN_CENTER {
>   set_place_for_every_player
>   group_placement_radius 18
>   min_distance_to_players 0
>   max_distance_to_players 0
> }
> create_object VILLAGER {
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 6
> }
> create_object SCOUT {
>   set_place_for_every_player
>   min_distance_to_players 7
>   max_distance_to_players 9
> }
> create_object SHEEP {
>   number_of_objects 4
>   number_of_groups 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 9
>   max_distance_to_players 11
> }
> create_object RELIC {
>   number_of_objects 5
>   min_distance_to_players 25
>   temp_min_distance_group_placement 20
> }
> create_object GOLD {
>   number_of_objects 4
>   number_of_groups 1
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 25
>   max_distance_to_players 35
>   min_distance_group_placement 7
>   max_distance_to_other_zones 7
> }
> create_object GOLD {
>   number_of_groups 3
>   number_of_objects 3
>   group_variance 1
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 40
>   min_distance_group_placement 9
> }
> create_object STONE {
>   number_of_groups 2
>   number_of_objects 4
>   group_variance 1
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 40
>   min_distance_group_placement 9
> }
> ```

**Vitruvius:** Line 26, `number_of_objects 5`, stands inside `create_terrain`, where it has no meaning. That word belongs inside `create_object`. I took it out.

Put this in its place:

```rms
create_terrain WATER {
  base_terrain ICE
  number_of_clumps 8
  spacing_to_other_terrain_types 2
  land_percent 0
  set_scale_by_size
}
```

Try it in the game before you trust it; I can only read.

---

### 296

> **They ask:** We play this on Saturday. Can you tell the players in plain words what to expect?
>
> > *[Map of 4,035 characters, whole in the lesson itself.]*

**Vitruvius:** I have read it from top to bottom. This is what your players will meet.

- **The land:** water everywhere; one grass land of 34 percent for each player; a grass land of 1 percent as land 20; a grass land of 1 percent as land 21
- **Woods:** forest of 7 percent in 15 clumps on grass
- **In the town:** one Town Center; the usual villagers, 6 to 7 tiles from the town; one scout, 8 to 9 tiles from the town; 4 sheep for each player, 9 to 10 tiles from the town
- **Near home:** 4 deer for each player, 17 to 20 tiles from the town; 1 boar for each player, 15 to 20 tiles from the town; another 1 boar for each player, 15 to 20 tiles from the town; 6 berries for each player, 11 to 12 tiles from the town
- **Out in the field:** 5 relics, at least 25 tiles from the towns; 4 gold on land 20; 4 stone on land 20; 4 gold on land 21; 4 stone on land 21
- **Beasts and the rest:** 35 shore fish, more on larger maps; 36 tuna on med water, more on larger maps; 16 marlin on med water, more on larger maps; 2 pine trees for each player, 4 to 5 tiles from the town; 3 pine trees for each player, 6 to 8 tiles from the town

The relics lie outside the towns: a monastery in good time may pay.

The shapes of woods and lands are left to chance, so for chokepoints and walls you must look at the map itself.

---

### 297

> **They ask:** Some terrain is missing. I checked three times.
>
> ```rms
> <ELEVATION_GENERATION>
> create_elevation 5 {
>   base_terrain DIRT3
>   number_of_clumps 20
>   number_of_tiles 8000
>   set_scale_by_groups
>   set_scale_by_size
> }
> create_elevation 7 {
>   base_terrain DIR3
>   number_of_clumps 6
>   number_of_tiles 3000
>   set_scale_by_groups
>   set_scale_by_size
> }
>
> <TERRAIN_GENERATION>
> create_terrain FOREST {
>   base_terrain DIRT3
>   land_percent 12
>   number_of_clumps 20
>   clumping_factor 25
>   spacing_to_other_terrain_types 4
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain PINE_FOREST {
>   base_terrain GRASS
>   land_percent 1
>   number_of_clumps 10
>   clumping_factor 20
>   spacing_to_other_terrain_types 2
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> ```

**Vitruvius:** On line 10 the ground is called `DIR3`. There is no such terrain; the name is `DIRT3`. The game does not complain about a name it does not know. It passes over it, or uses the last name that it did know, so the map looks wrong without an error.

The mended piece:

```rms
create_elevation 7 {
  base_terrain DIRT3
  number_of_clumps 6
  number_of_tiles 3000
  set_scale_by_groups
  set_scale_by_size
}
```

I have read it, not played it: generate it once and look.

---

### 298

> **They ask:** I think I mixed something up when I copied pieces together.
>
> > *[Map of 3,555 characters, whole in the lesson itself.]*

**Vitruvius:** Line 46, `number_of_objects 5`, stands inside `create_terrain`, where it has no meaning. That word belongs inside `create_object`. I took it out.

So it should stand:

```rms
create_terrain FOREST {
  land_percent 7
  number_of_clumps 14
  clumping_factor 25
  spacing_to_other_terrain_types 3
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

Only the game can confirm it, so generate the map two or three times.

---

### 299

> **They ask:** What does this map give each player? No code please.
>
> > *[Map of 4,226 characters, whole in the lesson itself.]*

**Vitruvius:** Here is what the script lays down.

- **Woods:** pine forest of 10 percent in 12 clumps on grass
- **Ways between the lands:** a way that joins the members of each team; on it water becomes shallow, med water becomes shallow, deep water becomes shallow, beach becomes shallow
- **In the town:** one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
- **Near home:** 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
- **Out in the field:** 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
- **Beasts and the rest:** 3 hawks; 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin, more on larger maps; 25 shore fish, more on larger maps

There is gold beyond the home mines, so whoever holds the open ground may outlast the other. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 18 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

What the script cannot tell: whether you can wall easily, or how far the first trees really stand. The game grows those anew each time.

---

### 300

> **They ask:** I am casting a game on this map. Give me the facts.
>
> > *[Map of 3,770 characters, whole in the lesson itself.]*

**Vitruvius:** A short briefing, taken from the script alone.

- **Hills:** 32 hills of up to 2 steps on dirt, more on larger maps
- **Woods:** palm desert of 8 percent in 24 clumps on dirt
- **In the town:** one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
- **Near home:** 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
- **Out in the field:** 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
- **Beasts and the rest:** 3 hawks; 3 macaw; 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin, more on larger maps

There is gold beyond the home mines, so whoever holds the open ground may outlast the other. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 18 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

How it plays, I cannot read here. Generate it a few times and walk round it.

---

### 301

> **They ask:** Can this be in the desert instead?
>
> ```rms
> <LAND_GENERATION>
> base_terrain FOREST
> create_player_lands {
>   terrain_type GRASS
>   land_percent 52
>   base_size 14
>   other_zone_avoidance_distance 7
> }
>
> <TERRAIN_GENERATION>
> create_terrain FOREST {
>   base_terrain GRASS
>   land_percent 16
>   number_of_clumps 20
>   set_avoid_player_start_areas
>   set_scale_by_groups
>   spacing_to_other_terrain_types 5
> }
> create_terrain LEAVES {
>   base_terrain GRASS
>   spacing_to_other_terrain_types 1
>   land_percent 3
>   number_of_clumps 25
> }
>
> <CONNECTION_GENERATION>
> create_connect_all_players_land {
>   replace_terrain FOREST GRASS
>   terrain_cost FOREST 2
>   terrain_size FOREST 4 1
> }
>
> <OBJECTS_GENERATION>
> create_object GOLD {
>   number_of_objects 4
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 25
>   max_distance_to_players 31
>   min_distance_group_placement 9
>   max_distance_to_other_zones 7
> }
> create_object GOLD {
>   number_of_objects 3
>   number_of_groups 2
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 45
>   set_scaling_to_map_size
>   temp_min_distance_group_placement 25
>   min_distance_group_placement 12
> }
> create_object STONE {
>   number_of_objects 3
>   number_of_groups 1
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 45
>   set_scaling_to_map_size
>   temp_min_distance_group_placement 30
>   min_distance_group_placement 12
> }
> create_object RELIC {
>   number_of_objects 5
>   min_distance_to_players 25
>   min_distance_group_placement 5
>   temp_min_distance_group_placement 20
> }
> create_object PINETREE {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 4
>   max_distance_to_players 5
>   min_distance_group_placement 2
> }
> create_object PINETREE {
>   number_of_objects 3
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 8
>   min_distance_group_placement 2
> }
> create_object WOLF {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 33
>   max_distance_to_players 55
>   temp_min_distance_group_placement 12
> }
> create_object WOLF {
>   number_of_groups 1
>   number_of_objects 1
>   set_loose_grouping
>   set_scaling_to_map_size
>   set_gaia_object_only
>   temp_min_distance_group_placement 10
>   min_distance_to_players 40
> }
> ```

**Vitruvius:** Sand and palms, and the same game beneath them. Only names have changed; every number stands as it stood.

```rms
<LAND_GENERATION>
base_terrain PALM_DESERT
create_player_lands {
  terrain_type DESERT
  land_percent 52
  base_size 14
  other_zone_avoidance_distance 7
}

<TERRAIN_GENERATION>
color_correction CC_DESERT
create_terrain PALM_DESERT {
  base_terrain DESERT
  land_percent 16
  number_of_clumps 20
  set_avoid_player_start_areas
  set_scale_by_groups
  spacing_to_other_terrain_types 5
}
create_terrain DIRT3 {
  base_terrain DESERT
  spacing_to_other_terrain_types 1
  land_percent 3
  number_of_clumps 25
}

<CONNECTION_GENERATION>
create_connect_all_players_land {
  replace_terrain PALM_DESERT DESERT
  terrain_cost PALM_DESERT 2
  terrain_size PALM_DESERT 4 1
}

<OBJECTS_GENERATION>
create_object GOLD {
  number_of_objects 4
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 25
  max_distance_to_players 31
  min_distance_group_placement 9
  max_distance_to_other_zones 7
}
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
}
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 25
  min_distance_group_placement 5
  temp_min_distance_group_placement 20
}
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
create_object WOLF {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 33
  max_distance_to_players 55
  temp_min_distance_group_placement 12
}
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

What I changed:
- `GRASS` to `DESERT`
- `LEAVES` to `DIRT3`
- `FOREST` to `PALM_DESERT`
- `PINETREE` to `PALMTREE`
- the light, with `color_correction CC_DESERT` (Definitive Edition only)

Generate it once and see whether the new colours please you.

---

### 302

> **They ask:** How many boars are on this map with 2 players?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object GOLD {
>   number_of_objects 3
>   set_tight_grouping
>   group_placement_radius 3
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 10
>   max_distance_to_players 12
>   max_distance_to_other_zones 5
> }
> create_object STONE {
>   number_of_objects 2
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 10
>   max_distance_to_players 12
>   max_distance_to_other_zones 5
> }
> create_object BOAR {
>   number_of_objects 1
>   number_of_groups 1
>   set_loose_grouping
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 10
>   max_distance_to_players 12
> }
> ```

**Vitruvius:** **2 boars** with 2 players, if the game finds room for all of them.

- 1, for each of 2 players: 1 × 2 = 2

---

### 303

> **They ask:** On some sizes half of it is gone.
>
> ```rms
> <LAND_GENERATION>
> base_terrain WATER
> create_player_lands {
>   terrain_type GRASS
>   land_percent 47
>   set_zone_randomly
>   base_size 13
>   other_zone_avoidance_distance 6
> }
>
> create_player_lands {
>   terrain_type GRASS
>   land_percent 48
>   set_zone_randomly
>   base_size 13
>   other_zone_avoidance_distance 6
> }
>
> <TERRAIN_GENERATION>
> create_terrain GRASS2 {
>   base_terrain GRASS
>   spacing_to_other_terrain_types 1
>   land_percent 8
>   number_of_clumps 16
> }
> create_terrain GRASS {
>   base_terrain WATER
>   spacing_to_other_terrain_types 0
>   land_percent 3
>   number_of_clumps 10
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain GRASS {
>   base_terrain WATER
>   spacing_to_other_terrain_types 0
>   land_percent 3
>   number_of_clumps 6
>   set_avoid_player_start_areas
> }
> create_terrain MED_WATER {
>   base_terrain WATER
>   number_of_clumps 20
>   spacing_to_other_terrain_types 1
>   land_percent 15
> }
> create_terrain WATER {
>   base_terrain GRASS
>   spacing_to_other_terrain_types 1
>   land_percent 1
>   number_of_clumps 4
>   set_avoid_player_start_areas
>   set_flat_terrain_only
> }
>
> <OBJECTS_GENERATION>
> create_object RELIC {
>   number_of_objects 5
>   min_distance_to_players 25
>   temp_min_distance_group_placement 20
> }
> create_object GOLD {
>   number_of_objects 4
>   number_of_groups 1
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 25
>   max_distance_to_players 35
>   min_distance_group_placement 7
>   max_distance_to_other_zones 7
> }
> if HUGE_MAP
> create_object HAWK {
>   number_of_objects 3
> }
> create_object MACAW {
>   number_of_objects 3
> }
> create_object DORADO {
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>   min_distance_group_placement 4
> }
> create_object TUNA {
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 4
>   min_distance_group_placement 4
> }
> create_object SNAPPER {
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>   min_distance_group_placement 4
> }
> create_object MARLIN2 {
>   set_scaling_to_map_size
>   set_gaia_object_only
>   min_distance_group_placement 10
>   max_distance_to_other_zones 7
> }
> ```

**Vitruvius:** Line 74 opens `if HUGE_MAP`, and no `endif` closes it. On every other size the game skips all that follows.

The mended piece:

```rms
if HUGE_MAP
create_object HAWK {
  number_of_objects 3
}
endif
```

Try it in the game before you trust it; I can only read.

---

### 304

> **They ask:** Count the relics for me, we are 4.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object RELIC {
>   number_of_objects 1
>   number_of_groups 6
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 25
>   min_distance_group_placement 20
> }
> ```

**Vitruvius:** **6 relics** with 4 players, if the game finds room for all of them.

- 1 in each of 6 groups, once for the whole map: 1 × 6 = 6

---

### 305

> **They ask:** Make it a desert map. Same distances, same gold.
>
> ```rms
> <LAND_GENERATION>
> base_terrain DIRT
> create_player_lands {
>   terrain_type DIRT
>   land_percent 30
>   base_size 14
>   border_fuzziness 15
>   clumping_factor 15
>   other_zone_avoidance_distance 10
> }
>
> create_land {
>   terrain_type WATER
>   land_percent 3
>   right_border 57
>   left_border 23
>   top_border 57
>   bottom_border 23
>   border_fuzziness 15
>   other_zone_avoidance_distance 0
>   clumping_factor 15
> }
>
> create_land {
>   terrain_type WATER
>   land_percent 3
>   right_border 57
>   left_border 23
>   top_border 23
>   bottom_border 57
>   border_fuzziness 15
>   other_zone_avoidance_distance 0
>   clumping_factor 15
> }
>
> create_land {
>   terrain_type WATER
>   land_percent 3
>   right_border 23
>   left_border 57
>   top_border 57
>   bottom_border 23
>   border_fuzziness 15
>   other_zone_avoidance_distance 0
>   clumping_factor 15
> }
>
> <ELEVATION_GENERATION>
> create_elevation 6 {
>   base_terrain DIRT
>   number_of_clumps 15
>   number_of_tiles 5000
>   set_scale_by_groups
>   set_scale_by_size
> }
>
> <TERRAIN_GENERATION>
> create_terrain PALM_DESERT {
>   base_terrain DIRT
>   spacing_to_other_terrain_types 5
>   land_percent 12
>   number_of_clumps 9
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain DIRT3 {
>   base_terrain DIRT
>   number_of_clumps 8
>   spacing_to_other_terrain_types 0
>   land_percent 3
>   set_scale_by_size
> }
> create_terrain DESERT {
>   base_terrain DIRT
>   number_of_clumps 12
>   spacing_to_other_terrain_types 1
>   land_percent 1
>   set_scale_by_size
> }
>
> <OBJECTS_GENERATION>
> create_object RELIC {
>   number_of_objects 5
>   min_distance_to_players 25
>   temp_min_distance_group_placement 20
> }
> create_object GOLD {
>   number_of_objects 4
>   number_of_groups 1
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 25
>   max_distance_to_players 35
>   min_distance_group_placement 7
>   max_distance_to_other_zones 7
> }
> create_object GOLD {
>   number_of_groups 3
>   number_of_objects 3
>   group_variance 1
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 40
>   min_distance_group_placement 9
> }
> create_object STONE {
>   number_of_groups 2
>   number_of_objects 4
>   group_variance 1
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 40
>   min_distance_group_placement 9
> }
> ```

**Vitruvius:** Sand and palms, and the same game beneath them. Only names have changed; every number stands as it stood.

```rms
<LAND_GENERATION>
base_terrain DESERT
create_player_lands {
  terrain_type DESERT
  land_percent 30
  base_size 14
  border_fuzziness 15
  clumping_factor 15
  other_zone_avoidance_distance 10
}

create_land {
  terrain_type WATER
  land_percent 3
  right_border 57
  left_border 23
  top_border 57
  bottom_border 23
  border_fuzziness 15
  other_zone_avoidance_distance 0
  clumping_factor 15
}

create_land {
  terrain_type WATER
  land_percent 3
  right_border 57
  left_border 23
  top_border 23
  bottom_border 57
  border_fuzziness 15
  other_zone_avoidance_distance 0
  clumping_factor 15
}

create_land {
  terrain_type WATER
  land_percent 3
  right_border 23
  left_border 57
  top_border 57
  bottom_border 23
  border_fuzziness 15
  other_zone_avoidance_distance 0
  clumping_factor 15
}

<ELEVATION_GENERATION>
create_elevation 6 {
  base_terrain DESERT
  number_of_clumps 15
  number_of_tiles 5000
  set_scale_by_groups
  set_scale_by_size
}

<TERRAIN_GENERATION>
color_correction CC_DESERT
create_terrain PALM_DESERT {
  base_terrain DESERT
  spacing_to_other_terrain_types 5
  land_percent 12
  number_of_clumps 9
  set_avoid_player_start_areas
  set_scale_by_groups
}
create_terrain DIRT3 {
  base_terrain DESERT
  number_of_clumps 8
  spacing_to_other_terrain_types 0
  land_percent 3
  set_scale_by_size
}
create_terrain DIRT {
  base_terrain DESERT
  number_of_clumps 12
  spacing_to_other_terrain_types 1
  land_percent 1
  set_scale_by_size
}

<OBJECTS_GENERATION>
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 25
  temp_min_distance_group_placement 20
}
create_object GOLD {
  number_of_objects 4
  number_of_groups 1
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 25
  max_distance_to_players 35
  min_distance_group_placement 7
  max_distance_to_other_zones 7
}
create_object GOLD {
  number_of_groups 3
  number_of_objects 3
  group_variance 1
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 40
  min_distance_group_placement 9
}
create_object STONE {
  number_of_groups 2
  number_of_objects 4
  group_variance 1
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 40
  min_distance_group_placement 9
}
```

What I changed:
- `DIRT` to `DESERT`
- `DESERT` to `DIRT`
- the light, with `color_correction CC_DESERT` (Definitive Edition only)

I left `WATER` alone. I also left the animals, for another beast may carry another amount of food. Generate it once and see whether the new colours please you.

---

### 306

> **They ask:** Where is my lumber camp?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object RELIC {
>   number_of_objects 5
>   min_distance_to_players 25
>   temp_min_distance_group_placement 20
> }
> create_object TRANSPORT_SHIP {
>   number_of_objects 1
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 14
>   terrain_to_place_on WATER
> }
> create_object LUMBER_CAMP {
>   set_place_for_every_player
>   group_placement_radius 20
>   min_distance_to_players 4
>   max_distance_to_players 0
>   terrain_to_place_on GRASS3
> }
> create_object WOLF {
>   number_of_groups 4
>   number_of_objects 2
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_group_placement 10
>   terrain_to_place_on GRASS2
> }
> create_object OAKTREE {
>   number_of_objects 2
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 9
>   terrain_to_place_on GRASS3
> }
> create_object SHORE_FISH {
>   number_of_objects 45
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_group_placement 3
>   terrain_to_place_on WATER
> }
> create_object TUNA {
>   terrain_to_place_on MED_WATER
>   number_of_objects 15
>   set_gaia_object_only
>   max_distance_to_other_zones 2
>   set_scaling_to_map_size
> }
> ```

**Vitruvius:** Look at `create_object LUMBER_CAMP`: `min_distance_to_players 4` is larger than `max_distance_to_players 0`. No tile lies both beyond 4 and within 0, so nothing is placed. The two numbers have changed places.

So it should stand:

```rms
create_object LUMBER_CAMP {
  set_place_for_every_player
  group_placement_radius 20
  min_distance_to_players 0
  max_distance_to_players 4
  terrain_to_place_on GRASS3
}
```

I have read it, not played it: generate it once and look.

---

[Next page](doctor_v1_14.md)
