# The map doctor: mended, explained, counted, and given a new look, page 4 of 19

### 66

> **They ask:** We play this on Saturday. Can you tell the players in plain words what to expect?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain JUNGLE {
>   base_terrain GRASS
>   land_percent 6
>   number_of_clumps 12
>   set_scale_by_groups
>   spacing_to_other_terrain_types 7
> }
> create_terrain JUNGLE {
>   base_terrain GRASS3
>   land_percent 3
>   number_of_clumps 10
>   set_scale_by_groups
>   spacing_to_other_terrain_types 4
> }
>
> <OBJECTS_GENERATION>
> create_object TOWN_CENTER {
>   set_place_for_every_player
>   min_distance_to_players 0
>   max_distance_to_players 0
> }
> create_object VILLAGER {
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 7
> }
> create_object SCOUT {
>   number_of_objects 1
>   set_place_for_every_player
>   min_distance_to_players 8
>   max_distance_to_players 9
> }
> create_object TURKEY {
>   number_of_objects 4
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 7
>   terrain_to_place_on GRASS2
> }
> create_object DEER {
>   number_of_objects 3
>   group_placement_radius 3
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 11
>   max_distance_to_players 13
>   temp_min_distance_group_placement 15
>   terrain_to_place_on GRASS2
> }
> create_object DEER {
>   number_of_objects 3
>   group_placement_radius 3
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 15
>   max_distance_to_players 18
>   temp_min_distance_group_placement 15
>   terrain_to_place_on GRASS2
> }
> create_object FORAGE {
>   number_of_objects 6
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 9
>   max_distance_to_players 11
>   min_distance_group_placement 4
>   terrain_to_place_on GRASS2
> }
> create_object STONE {
>   number_of_objects 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 14
>   temp_min_distance_group_placement 10
>   min_distance_group_placement 3
>   terrain_to_place_on GRASS2
> }
> create_object STONE {
>   number_of_objects 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 15
>   max_distance_to_players 18
>   temp_min_distance_group_placement 10
>   min_distance_group_placement 3
>   terrain_to_place_on GRASS2
> }
> create_object RELIC {
>   number_of_objects 5
>   min_distance_to_players 20
>   min_distance_group_placement 5
>   temp_min_distance_group_placement 35
>   terrain_to_place_on GRASS
> }
> create_object JUNGLETREE {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 4
>   max_distance_to_players 5
>   min_distance_group_placement 2
> }
> create_object JUNGLETREE {
>   number_of_objects 3
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 8
>   min_distance_group_placement 2
> }
> ```

**Vitruvius:** So stands the land, as the script orders it.

- **Woods:** jungle of 6 percent in 12 clumps on grass, jungle of 3 percent in 10 clumps on grass 3
- **In the town:** one Town Center; the usual villagers, 6 to 7 tiles from the town; one scout, 8 to 9 tiles from the town; 4 turkeys for each player on grass 2, 6 to 7 tiles from the town
- **Near home:** 3 deer for each player on grass 2, 11 to 13 tiles from the town; 3 deer for each player on grass 2, 15 to 18 tiles from the town; 6 berries for each player on grass 2, 9 to 11 tiles from the town; 2 stone for each player on grass 2, 12 to 14 tiles from the town; 2 stone for each player on grass 2, 15 to 18 tiles from the town
- **Out in the field:** 5 relics on grass, at least 20 tiles from the towns
- **Beasts and the rest:** 2 jungle trees for each player, 4 to 5 tiles from the town; 3 jungle trees for each player, 6 to 8 tiles from the town

The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 18 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

The shapes of woods and lands are left to chance, so for chokepoints and walls you must look at the map itself.

---

### 67

> **They ask:** What does this map give each player? No code please.
>
> > *[Map of 3,838 characters, whole in the lesson itself.]*

**Vitruvius:** A short briefing, taken from the script alone.

- **Hills:** 6 hills of up to 5 steps on grass, more on larger maps; 10 hills of up to 3 steps on grass, more on larger maps
- **Woods:** forest of 11 percent in 13 clumps on grass, palm desert of 1 percent in 3 clumps on grass
- **In the town:** one Town Center; the usual villagers, 6 to 7 tiles from the town; one scout, 8 to 9 tiles from the town
- **Near home:** 1 boar for each player, 16 to 21 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 12 to 17 tiles from the town
- **Out in the field:** 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 32 tiles from the town; 2 groups of 3 gold, more on larger maps, at least 40 tiles from the towns; 3 stone, more on larger maps, at least 40 tiles from the towns
- **Beasts and the rest:** 2 oak trees for each player, 4 to 5 tiles from the town; 3 oak trees for each player, 6 to 8 tiles from the town; 1 barracks for each player, 15 to 17 tiles from the town; 3 wolves, each apart, more on larger maps, at least 40 tiles from the towns

There is gold beyond the home mines, so whoever holds the open ground may outlast the other. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 17 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

The shapes of woods and lands are left to chance, so for chokepoints and walls you must look at the map itself.

---

### 68

> **They ask:** On some sizes half of it is gone.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object DORADO {
>   number_of_objects 13
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>   min_distance_group_placement 4
> }
> create_object TUNA {
>   number_of_objects 13
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 4
>   min_distance_group_placement 4
> }
> create_object SNAPPER {
>   number_of_objects 13
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>   min_distance_group_placement 4
> }
> create_object MARLIN1 {
>   number_of_objects 5
>   set_scaling_to_map_size
>   set_gaia_object_only
>   min_distance_group_placement 10
>   max_distance_to_other_zones 7
> }
> if GIGANTIC_MAP
> create_object SHORE_FISH {
>   number_of_objects 25
>   set_scaling_to_map_size
>   min_distance_group_placement 5
>   set_gaia_object_only
> }
> create_object PALMTREE {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 4
>   max_distance_to_players 5
>   min_distance_group_placement 2
> }
> ```

**Vitruvius:** Line 30 opens `if GIGANTIC_MAP`, and no `endif` closes it. On every other size the game skips all that follows.

This piece mended, and the rest can stay as it is:

```rms
if GIGANTIC_MAP
create_object SHORE_FISH {
  number_of_objects 25
  set_scaling_to_map_size
  min_distance_group_placement 5
  set_gaia_object_only
}
endif
```

I have read it, not played it: generate it once and look.

---

### 69

> **They ask:** What does this map give each player? No code please.
>
> > *[Map of 3,636 characters, whole in the lesson itself.]*

**Vitruvius:** I have read it from top to bottom. This is what your players will meet.

- **Woods:** pine forest of 10 percent in 25 clumps on grass
- **In the town:** one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
- **Near home:** 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
- **Out in the field:** 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
- **Beasts and the rest:** 3 hawks; 3 macaw; 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin, more on larger maps

There is gold beyond the home mines, so whoever holds the open ground may outlast the other. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 18 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

How it plays, I cannot read here. Generate it a few times and walk round it.

---

### 70

> **They ask:** I want between 4 and 7 of these, by lot, and I get something odd.
>
> ```rms
> <CONNECTION_GENERATION>
> create_connect_all_lands {
>   replace_terrain JUNGLE GRASS2
>   terrain_size JUNGLE 2 0
>   terrain_cost JUNGLE 3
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
>   number_of_objects rnd(4, 7)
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
> ```

**Vitruvius:** In `create_object RELIC` there is a space inside `rnd(4, 7)`. The game splits words at every space, so it must be written in one piece: `rnd(4,7)`.

So it should stand:

```rms
create_object RELIC {
  number_of_objects rnd(4,7)
  min_distance_to_players 25
  temp_min_distance_group_placement 20
}
```

I have read it, not played it: generate it once and look.

---

### 71

> **They ask:** The players get no berries near home. Why not?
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
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 12
>   min_distance_group_placement 6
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

**Vitruvius:** In `create_object FORAGE` the line `set_gaia_object_only` is missing. No player can own berries, so `set_place_for_every_player` alone is not enough: the two lines go together.

Put this in its place:

```rms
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

I have read it, not played it: generate it once and look.

---

### 72

> **They ask:** My random number is not random.
>
> ```rms
> <OBJECTS_GENERATION>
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
> create_object SHEEP {
>   number_of_objects rnd(1, 4)
>   number_of_groups 2
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 30
> }
> create_object DEER {
>   number_of_objects 4
>   group_variance 1
>   group_placement_radius 3
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 30
> }
> create_object BOAR {
>   number_of_objects 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 16
>   max_distance_to_players 22
> }
> ```

**Vitruvius:** In `create_object SHEEP` there is a space inside `rnd(1, 4)`. The game splits words at every space, so it must be written in one piece: `rnd(1,4)`.

The mended piece:

```rms
create_object SHEEP {
  number_of_objects rnd(1,4)
  number_of_groups 2
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 30
}
```

Try it in the game before you trust it; I can only read.

---

### 73

> **They ask:** Explain this script to me like I have never seen one.
>
> > *[Map of 4,339 characters, whole in the lesson itself.]*

**Vitruvius:** So stands the land, as the script orders it.

- **The land:** water everywhere; a snow land of 1 percent as land 20; a snow land of 1 percent as land 23; a snow land of 1 percent as land 24
- **Woods:** snow forest of 8 percent in 8 clumps on snow
- **In the town:** one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
- **Near home:** 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
- **Out in the field:** 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
- **Beasts and the rest:** 3 hawks; 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin, more on larger maps; 25 shore fish, more on larger maps

There is gold beyond the home mines, so whoever holds the open ground may outlast the other. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 18 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

How it plays, I cannot read here. Generate it a few times and walk round it.

---

### 74

> **They ask:** It loads, but it looks nothing like what I wrote.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object WOLF {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 30
>   max_distance_to_players 40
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
> create_object HAWK {
>   number_of_objects 6
>   set_scaling_to_map_size
> }
> create_object WOLF {
>   number_of_groups 3
>   set_loose_grouping
>   number_of_objects 2
>   set_scaling_to_map_size
>   set_gaia_object_only
>   min_distance_group_placement 12
>   min_distance_to_players 40
>   max_distance_to_players 120
> }
> create_object PALMTREE {
>   number_of_objects 30
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 8
> }
> ```

**Vitruvius:** The block `create_object PALMTREE`, which opens on line 17, is never closed: its `}` is missing. From there on the script no longer says what you meant.

Put this in its place:

```rms
create_object PALMTREE {
  number_of_objects 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
  min_distance_group_placement 2
}
```

Fiat lux. Generate it and see.

---

### 75

> **They ask:** Make it a desert map. Same distances, same gold.
>
> ```rms
> <LAND_GENERATION>
> base_terrain DIRT
> create_player_lands {
>   terrain_type DIRT
>   land_percent 10
>   base_size 9
> }
>
> <ELEVATION_GENERATION>
> create_elevation 3 {
>   base_terrain DIRT
>   number_of_tiles 1250
>   number_of_clumps 24
>   set_scale_by_groups
> }
>
> <TERRAIN_GENERATION>
> create_terrain PINE_FOREST {
>   base_terrain DIRT
>   land_percent 15
>   number_of_clumps 24
>   set_scale_by_groups
>   set_avoid_player_start_areas
>   spacing_to_other_terrain_types 3
> }
> create_terrain DIRT_SNOW {
>   base_terrain DIRT
>   land_percent 10
>   number_of_clumps 24
>   set_scale_by_groups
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
  land_percent 10
  base_size 9
}

<ELEVATION_GENERATION>
create_elevation 3 {
  base_terrain DESERT
  number_of_tiles 1250
  number_of_clumps 24
  set_scale_by_groups
}

<TERRAIN_GENERATION>
color_correction CC_DESERT
create_terrain PALM_DESERT {
  base_terrain DESERT
  land_percent 15
  number_of_clumps 24
  set_scale_by_groups
  set_avoid_player_start_areas
  spacing_to_other_terrain_types 3
}
create_terrain DIRT3 {
  base_terrain DESERT
  land_percent 10
  number_of_clumps 24
  set_scale_by_groups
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
- `DIRT_SNOW` to `DIRT3`
- `PINE_FOREST` to `PALM_DESERT`
- the light, with `color_correction CC_DESERT` (Definitive Edition only)

I also left the animals, for another beast may carry another amount of food. Generate it once and see whether the new colours please you.

---

### 76

> **They ask:** How many relics are on this map with 2 players?
>
> ```rms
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
> ```

**Vitruvius:** **5 relics** with 2 players, if the game finds room for all of them.

- 5, once for the whole map

---

### 77

> **They ask:** My friend sent me this. What kind of map is it?
>
> ```rms
> <ELEVATION_GENERATION>
> create_elevation 7 {
>   base_terrain GRASS2
>   number_of_clumps 30
>   number_of_tiles 100000
>   set_scale_by_groups
>   set_scale_by_size
>   spacing 3
> }
>
> <TERRAIN_GENERATION>
> create_terrain PALM_DESERT {
>   base_terrain DIRT
>   land_percent 10
>   number_of_clumps 24
>   set_scale_by_groups
>   spacing_to_other_terrain_types 5
> }
>
> <OBJECTS_GENERATION>
> create_object TURKEY {
>   number_of_objects 2
>   number_of_groups 2
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 20
>   terrain_to_place_on GRASS2
> }
> create_object FORAGE {
>   number_of_objects 6
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 9
>   max_distance_to_players 11
>   min_distance_group_placement 6
> }
> create_object FORAGE {
>   number_of_objects 5
>   number_of_groups 1
>   set_tight_grouping
>   group_placement_radius 4
>   set_gaia_object_only
>   set_place_for_every_player
>   terrain_to_place_on GRASS2
>   min_distance_to_players 10
>   max_distance_to_players 20
>   min_distance_group_placement 3
>   temp_min_distance_group_placement 10
> }
> create_object DEER {
>   number_of_objects 5
>   number_of_groups 1
>   set_place_for_every_player
>   set_gaia_object_only
>   set_loose_grouping
>   terrain_to_place_on GRASS2
>   min_distance_group_placement 3
>   min_distance_to_players 10
>   max_distance_to_players 20
>   temp_min_distance_group_placement 15
> }
> create_object RELIC {
>   number_of_objects 1
>   number_of_groups 3
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 25
>   min_distance_group_placement 20
> }
> create_object DORADO {
>   number_of_objects 13
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>   min_distance_group_placement 4
> }
> create_object TUNA {
>   number_of_objects 13
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 4
>   min_distance_group_placement 4
> }
> create_object SNAPPER {
>   number_of_objects 13
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>   min_distance_group_placement 4
> }
> create_object MARLIN2 {
>   number_of_objects 5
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
> create_object JUNGLETREE {
>   number_of_objects 10
>   set_scaling_to_map_size
>   min_distance_group_placement 3
>   terrain_to_place_on GRASS2
> }
> ```

**Vitruvius:** I have read it from top to bottom. This is what your players will meet.

- **Hills:** 30 hills of up to 7 steps on grass 2, more on larger maps
- **Woods:** palm desert of 10 percent in 24 clumps on dirt
- **Near home:** 2 groups of 2 turkeys for each player on grass 2, 14 to 20 tiles from the town; 6 berries for each player, 9 to 11 tiles from the town; 5 berries for each player on grass 2, 10 to 20 tiles from the town; 5 deer for each player on grass 2, 10 to 20 tiles from the town
- **Out in the field:** 3 relics, each apart, at least 25 tiles from the towns
- **Beasts and the rest:** 13 dorado, more on larger maps; 13 tuna, more on larger maps; 13 snapper, more on larger maps; 5 marlin, more on larger maps; 25 shore fish, more on larger maps; 10 jungle trees on grass 2, more on larger maps

The relics lie outside the towns: a monastery in good time may pay.

What the script cannot tell: whether you can wall easily, or how far the first trees really stand. The game grows those anew each time.

---

### 78

> **They ask:** Nothing below my note happens any more.
>
> ```rms
> <LAND_GENERATION>
> base_terrain WATER
> create_land {
>   terrain_type DIRT
>   land_percent 1
>   land_position 15 50
>   clumping_factor 15
> }
>
> create_land {
>   terrain_type DIRT
>   land_percent 1
>   land_position 85 50
>   clumping_factor 15
> }
>
> create_land {
>   terrain_type DIRT
>   land_percent 1
>   land_position 50 15
>   clumping_factor 15
> }
>
> create_land {
>   terrain_type DIRT
>   land_percent 1
>   land_position 50 85
>   clumping_factor 15
> }
>
> <TERRAIN_GENERATION>
> create_terrain JUNGLE {
>   base_terrain GRASS2
>   land_percent 10
>   number_of_clumps 11
>   set_scale_by_groups
>   clumping_factor 90
> }
> /* do not touch
> create_terrain JUNGLE {
>   base_terrain GRASS2
>   land_percent 3
>   number_of_clumps 12
>   set_scale_by_groups
>   clumping_factor 90
> }
>
> <OBJECTS_GENERATION>
> create_object HAWK {
>   number_of_objects 6
> }
> ```

**Vitruvius:** The remark that begins on line 39 is never closed. Everything after `/*` is remark for the game until it meets `*/`, so the rest of your script is not read.

Put this in its place:

```rms
/* do not touch */
create_terrain JUNGLE {
  base_terrain GRASS2
  land_percent 3
  number_of_clumps 12
  set_scale_by_groups
  clumping_factor 90
}
```

The checker is content with it now. Let the game have the last word.

---

### 79

> **They ask:** The ground is not what I asked for.
>
> ```rms
> <ELEVATION_GENERATION>
> create_elevation 4 {
>   base_terrain GRSS2
>   number_of_clumps 14
>   number_of_tiles 2000
>   set_scale_by_groups
>   set_scale_by_size
> }
>
> <TERRAIN_GENERATION>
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
>   number_of_objects 5
>   min_distance_to_players 25
>   temp_min_distance_group_placement 20
> }
> create_object HAWK {
>   number_of_objects 6
>   set_scaling_to_map_size
> }
> create_object PINETREE {
>   number_of_objects 30
>   set_gaia_object_only
>   set_scaling_to_map_size
>   temp_min_distance_group_placement 15
> }
> create_object SALMON {
>   number_of_objects 140
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>   min_distance_group_placement 7
>   terrain_to_place_on WATER
> }
> create_object SNAPPER {
>   number_of_objects 140
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 4
>   min_distance_group_placement 7
>   terrain_to_place_on WATER
> }
> create_object SALMON {
>   number_of_objects 140
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>   min_distance_group_placement 9
>   terrain_to_place_on MED_WATER
> }
> create_object SNAPPER {
>   number_of_objects 140
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>   min_distance_group_placement 9
>   terrain_to_place_on DEEP_WATER
> }
> ```

**Vitruvius:** On line 3 the ground is called `GRSS2`. There is no such terrain; the name is `GRASS2`. The game does not complain about a name it does not know. It passes over it, or uses the last name that it did know, so the map looks wrong without an error.

This piece mended, and the rest can stay as it is:

```rms
create_elevation 4 {
  base_terrain GRASS2
  number_of_clumps 14
  number_of_tiles 2000
  set_scale_by_groups
  set_scale_by_size
}
```

Try it in the game before you trust it; I can only read.

---

### 80

> **They ask:** Nobody has a Town Center any more! I only gave the lands a number.
>
> ```rms
> <LAND_GENERATION>
> base_terrain LEAVES
> create_player_lands {
>   terrain_type GRASS
>   land_percent 40
>   border_fuzziness 15
>   clumping_factor 12
>   base_size 14
>   bottom_border 15
>   top_border 15
>   left_border 15
>   right_border 15
>   land_id 1
> }
>
> <TERRAIN_GENERATION>
> create_terrain DIRT {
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
>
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
> ```

**Vitruvius:** The line `land_id 1` inside `create_player_lands` is the cause. A land with an id no longer counts as the land of a player for `set_place_for_every_player`, and every object placed in that way is lost. Use `land_id` only in `create_land`.

Put this in its place:

```rms
create_player_lands {
  terrain_type GRASS
  land_percent 40
  border_fuzziness 15
  clumping_factor 12
  base_size 14
  bottom_border 15
  top_border 15
  left_border 15
  right_border 15
}
```

Fiat lux. Generate it and see.

---

### 81

> **They ask:** Jungle version of this?
>
> ```rms
> <LAND_GENERATION>
> base_terrain WATER
> create_player_lands {
>   terrain_type GRASS
>   land_percent 85
>   base_size 9
>   border_fuzziness 15
>   zone 1
>   other_zone_avoidance_distance 7
> }
>
> <ELEVATION_GENERATION>
> create_elevation 5 {
>   base_terrain GRASS
>   number_of_clumps 5
>   number_of_tiles 500
>   set_scale_by_groups
> }
> create_elevation 3 {
>   base_terrain GRASS
>   number_of_clumps 10
>   number_of_tiles 600
>   set_scale_by_groups
> }
>
> <TERRAIN_GENERATION>
> create_terrain SNOW_FOREST {
>   base_terrain GRASS
>   spacing_to_other_terrain_types 1
>   land_percent 9
>   number_of_clumps 10
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain PINE_FOREST {
>   base_terrain GRASS
>   spacing_to_other_terrain_types 1
>   land_percent 1
>   number_of_clumps 3
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain MED_WATER {
>   base_terrain WATER
>   number_of_clumps 10
>   spacing_to_other_terrain_types 2
>   land_percent 40
> }
> create_terrain MED_WATER {
>   base_terrain WATER
>   number_of_clumps 30
>   spacing_to_other_terrain_types 1
>   land_percent 1
> }
> create_terrain DEEP_WATER {
>   base_terrain MED_WATER
>   number_of_clumps 8
>   spacing_to_other_terrain_types 3
>   land_percent 20
> }
> create_terrain DEEP_WATER {
>   base_terrain MED_WATER
>   number_of_clumps 30
>   spacing_to_other_terrain_types 1
>   land_percent 1
> }
> create_terrain MED_WATER {
>   base_terrain DEEP_WATER
>   number_of_clumps 30
>   spacing_to_other_terrain_types 1
>   land_percent 1
> }
>
> <OBJECTS_GENERATION>
> create_object RELIC {
>   number_of_objects 5
>   min_distance_to_players 25
>   temp_min_distance_group_placement 20
> }
> ```

**Vitruvius:** The jungle has closed over it. Only names have changed; every number stands as it stood.

```rms
<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  terrain_type DLC_JUNGLEGRASS
  land_percent 85
  base_size 9
  border_fuzziness 15
  zone 1
  other_zone_avoidance_distance 7
}

<ELEVATION_GENERATION>
create_elevation 5 {
  base_terrain DLC_JUNGLEGRASS
  number_of_clumps 5
  number_of_tiles 500
  set_scale_by_groups
}
create_elevation 3 {
  base_terrain DLC_JUNGLEGRASS
  number_of_clumps 10
  number_of_tiles 600
  set_scale_by_groups
}

<TERRAIN_GENERATION>
color_correction CC_JUNGLE
create_terrain JUNGLE {
  base_terrain DLC_JUNGLEGRASS
  spacing_to_other_terrain_types 1
  land_percent 9
  number_of_clumps 10
  set_avoid_player_start_areas
  set_scale_by_groups
}
create_terrain JUNGLE {
  base_terrain DLC_JUNGLEGRASS
  spacing_to_other_terrain_types 1
  land_percent 1
  number_of_clumps 3
  set_avoid_player_start_areas
  set_scale_by_groups
}
create_terrain MED_WATER {
  base_terrain WATER
  number_of_clumps 10
  spacing_to_other_terrain_types 2
  land_percent 40
}
create_terrain MED_WATER {
  base_terrain WATER
  number_of_clumps 30
  spacing_to_other_terrain_types 1
  land_percent 1
}
create_terrain DEEP_WATER {
  base_terrain MED_WATER
  number_of_clumps 8
  spacing_to_other_terrain_types 3
  land_percent 20
}
create_terrain DEEP_WATER {
  base_terrain MED_WATER
  number_of_clumps 30
  spacing_to_other_terrain_types 1
  land_percent 1
}
create_terrain MED_WATER {
  base_terrain DEEP_WATER
  number_of_clumps 30
  spacing_to_other_terrain_types 1
  land_percent 1
}

<OBJECTS_GENERATION>
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 25
  temp_min_distance_group_placement 20
}
```

What I changed:
- `GRASS` to `DLC_JUNGLEGRASS`
- `SNOW_FOREST` to `JUNGLE`
- `PINE_FOREST` to `JUNGLE`
- the light, with `color_correction CC_JUNGLE` (Definitive Edition only)

I left `DEEP_WATER`, `MED_WATER` and `WATER` alone. Generate it once and see whether the new colours please you.

---

### 82

> **They ask:** I only added a comment, and now the rest is gone!
>
> ```rms
> <LAND_GENERATION>
> base_terrain WATER
> create_player_lands {
>   terrain_type GRASS
>   land_percent 65
>   base_size 12
>   bottom_border 10
>   set_zone_randomly
>   border_fuzziness 7
>   other_zone_avoidance_distance 4
>   clumping_factor 15
> }
>
> create_land {
>   terrain_type GRASS
>   land_percent 1
>   border_fuzziness 10
>   other_zone_avoidance_distance 7
>   land_id 20
> }
>
> create_land {
>   terrain_type GRASS
>   land_percent 1
>   border_fuzziness 10
>   other_zone_avoidance_distance 7
>   land_id 25
> }
>
> <TERRAIN_GENERATION>
> create_terrain JUNGLE {
>   base_terrain GRASS
>   spacing_to_other_terrain_types 5
>   land_percent 9
>   number_of_clumps 15
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain JUNGLE {
>   base_terrain GRASS
>   spacing_to_other_terrain_types 5
>   land_percent 3
>   number_of_clumps 1
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain JUNGLE {
>   base_terrain GRASS
>   spacing_to_other_terrain_types 3
>   land_percent 1
>   number_of_clumps 3
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain SHALLOW {
>   base_terrain WATER
>   number_of_clumps 9
>   land_percent 7
>   set_scale_by_size
> }
> create_terrain SHALLOW {
>   base_terrain WATER
>   number_of_clumps 15
>   land_percent 1
>   set_scale_by_size
> }
> create_terrain SHALLOW {
>   base_terrain GRASS
>   number_of_clumps 12
>   land_percent 4
>   set_avoid_player_start_areas
>   set_scale_by_size
> }
> create_terrain SHALLOW {
>   base_terrain GRASS
>   number_of_clumps 20
>   land_percent 1
>   set_avoid_player_start_areas
>   set_scale_by_size
> }
> /* looks better so
> create_terrain MED_WATER {
>   base_terrain WATER
>   number_of_clumps 20
>   spacing_to_other_terrain_types 2
>   land_percent 15
> }
> ```

**Vitruvius:** The remark that begins on line 81 is never closed. Everything after `/*` is remark for the game until it meets `*/`, so the rest of your script is not read.

This piece mended, and the rest can stay as it is:

```rms
/* looks better so */
create_terrain MED_WATER {
  base_terrain WATER
  number_of_clumps 20
  spacing_to_other_terrain_types 2
  land_percent 15
}
```

Fiat lux. Generate it and see.

---

### 83

> **They ask:** Nothing below my note happens any more.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain FOREST {
>   base_terrain GRASS
>   land_percent 7
>   number_of_clumps 14
>   clumping_factor 100
>   spacing_to_other_terrain_types 5
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> <OBJECTS_GENERATION>
> /* changed this on Sunday
> create_object RELIC {
>   number_of_objects 5
>   min_distance_to_players 25
>   min_distance_group_placement 5
>   temp_min_distance_group_placement 20
> }
> create_object GOLD {
>   number_of_objects 3
>   number_of_groups 2
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 36
>   set_scaling_to_map_size
>   temp_min_distance_group_placement 22
>   min_distance_group_placement 10
> }
> create_object STONE {
>   number_of_objects 3
>   number_of_groups 1
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 36
>   set_scaling_to_map_size
>   temp_min_distance_group_placement 26
>   min_distance_group_placement 10
> }
> ```

**Vitruvius:** The remark that begins on line 13 is never closed. Everything after `/*` is remark for the game until it meets `*/`, so the rest of your script is not read.

Put this in its place:

```rms
/* changed this on Sunday */
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 25
  min_distance_group_placement 5
  temp_min_distance_group_placement 20
}
```

Fiat lux. Generate it and see.

---

### 84

> **They ask:** I see no sheep on my map, and nobody tells me why.
>
> ```rms
> <LAND_GENERATION>
> base_terrain DESERT
> create_player_lands {
>   terrain_type DESERT
>   land_percent 50
>   base_size 15
>   border_fuzziness 20
>   clumping_factor 20
>   set_zone_randomly
>   other_zone_avoidance_distance 5
> }
>
> create_land {
>   terrain_type WATER
>   land_percent 5
>   border_fuzziness 10
>   clumping_factor 20
>   land_id 3
>   left_border 35
>   right_border 35
>   top_border 35
>   bottom_border 35
> }
>
> <TERRAIN_GENERATION>
> create_terrain PINE_FOREST {
>   base_terrain DESERT
>   spacing_to_other_terrain_types 5
>   land_percent 15
>   number_of_clumps 100
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> <OBJECTS_GENERATION>
> create_object SHEEP {
>   number_of_objects 2
>   number_of_groups 2
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 30
>   max_distance_to_players 12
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

**Vitruvius:** Look at `create_object SHEEP`: `min_distance_to_players 30` is larger than `max_distance_to_players 12`. No tile lies both beyond 30 and within 12, so nothing is placed. The two numbers have changed places.

The mended piece:

```rms
create_object SHEEP {
  number_of_objects 2
  number_of_groups 2
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 30
}
```

The checker is content with it now. Let the game have the last word.

---

### 85

> **They ask:** Count the deer for me, we are 8.
>
> ```rms
> <OBJECTS_GENERATION>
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
> create_object SHEEP {
>   number_of_objects 2
>   number_of_groups 2
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 30
> }
> create_object DEER {
>   number_of_objects 5
>   number_of_groups 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 22
> }
> create_object BOAR {
>   number_of_objects 1
>   number_of_groups 2
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 22
> }
> create_object GOLD {
>   number_of_objects 6
>   number_of_groups 2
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
>   number_of_objects 4
>   number_of_groups 2
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 18
>   min_distance_group_placement 7
>   max_distance_to_other_zones 7
> }
> ```

**Vitruvius:** **40 deer** with 8 players, if the game finds room for all of them.

- 5, for each of 8 players: 5 × 8 = 40

---

### 86

> **They ask:** Count the stone mines for me, we are 6.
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
>   min_distance_to_players 10
>   max_distance_to_players 22
> }
> create_object BOAR {
>   number_of_objects 1
>   number_of_groups 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 22
> }
> create_object GOLD {
>   number_of_groups 2
>   number_of_objects 6
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 18
>   min_distance_group_placement 4
>   max_distance_to_other_zones 7
> }
> create_object STONE {
>   number_of_groups 2
>   number_of_objects 4
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 18
>   min_distance_group_placement 4
>   max_distance_to_other_zones 7
> }
> create_object FORAGE {
>   number_of_objects 6
>   number_of_groups 1
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 8
>   max_distance_to_players 18
>   min_distance_group_placement 6
> }
> create_object GOLD {
>   number_of_groups 5
>   number_of_objects 5
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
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
> create_object RELIC {
>   number_of_objects 1
>   number_of_groups 5
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 25
>   min_distance_group_placement 20
> }
> ```

**Vitruvius:** **68 stone mines** with 6 players, if the game finds room for all of them.

- 4 in each of 2 groups, for each of 6 players: 4 × 2 × 6 = 48
- 5 in each of 4 groups, once for the whole map: 5 × 4 = 20

Together: 68.

---

### 87

> **They ask:** Everything after one point is ignored. Where is the mistake?
>
> ```rms
> <LAND_GENERATION>
> base_terrain WATER
> create_land {
>   terrain_type GRASS
>   land_percent 1
>   base_size 1
>   left_border 30
>   right_border 30
>   top_border 30
>   bottom_border 30
>   border_fuzziness 15
>   clumping_factor 15
>   other_zone_avoidance_distance 7
>   land_id 80
> }
>
> <TERRAIN_GENERATION>
> create_terrain BAMBOO {
>   land_percent 9
>   number_of_clumps 12
>   clumping_factor 25
>   spacing_to_other_terrain_types 3
>   set_avoid_player_start_areas
>   set_scale_by_groups
> create_terrain MED_WATER {
>   base_terrain WATER
>   number_of_clumps 12
>   spacing_to_other_terrain_types 2
>   land_percent 30
> }
> create_terrain MED_WATER {
>   base_terrain WATER
>   number_of_clumps 30
>   spacing_to_other_terrain_types 1
>   land_percent 1
> }
> create_terrain DEEP_WATER {
>   base_terrain MED_WATER
>   number_of_clumps 10
>   spacing_to_other_terrain_types 2
>   land_percent 25
> }
> create_terrain DEEP_WATER {
>   base_terrain MED_WATER
>   number_of_clumps 30
>   spacing_to_other_terrain_types 1
>   land_percent 1
> }
> create_terrain MED_WATER {
>   base_terrain DEEP_WATER
>   number_of_clumps 30
>   spacing_to_other_terrain_types 1
>   land_percent 1
> }
>
> <OBJECTS_GENERATION>
> create_object WOLF {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_group_placement 12
>   min_distance_to_players 30
>   max_distance_to_players 40
> }
> create_object BAMBOO_TREE {
>   number_of_objects 3
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 4
>   max_distance_to_players 6
>   min_distance_group_placement 4
> }
> create_object BAMBOO_TREE {
>   terrain_to_place_on GRASS
>   number_of_objects 20
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 10
> }
> create_object HAWK {
>   number_of_objects 6
>   set_scaling_to_map_size
> }
> create_object SHORE_FISH {
>   number_of_objects 25
>   set_scaling_to_map_size
>   min_distance_group_placement 5
>   set_gaia_object_only
> }
> create_object SNAPPER {
>   terrain_to_place_on MED_WATER
>   number_of_groups 16
>   number_of_objects 1
>   set_scaling_to_map_size
>   set_gaia_object_only
>   min_distance_group_placement 4
>   max_distance_to_other_zones 5
> }
> ```

**Vitruvius:** The block `create_terrain BAMBOO`, which opens on line 18, is never closed: its `}` is missing. From there on the script no longer says what you meant.

This piece mended, and the rest can stay as it is:

```rms
create_terrain BAMBOO {
  land_percent 9
  number_of_clumps 12
  clumping_factor 25
  spacing_to_other_terrain_types 3
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

Fiat lux. Generate it and see.

---

### 88

> **They ask:** My berries never appears. The script looks right to me.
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
>   min_distance_to_players 12
>   max_distance_to_players 10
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

**Vitruvius:** Look at `create_object FORAGE`: `min_distance_to_players 12` is larger than `max_distance_to_players 10`. No tile lies both beyond 12 and within 10, so nothing is placed. The two numbers have changed places.

So it should stand:

```rms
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

Try it in the game before you trust it; I can only read.

---

### 89

> **They ask:** I am casting a game on this map. Give me the facts.
>
> > *[Map of 3,627 characters, whole in the lesson itself.]*

**Vitruvius:** So stands the land, as the script orders it.

- **The land:** dirt everywhere; one dirt land of 25 percent for each player
- **Hills:** 20 hills of up to 7 steps on dirt, more on larger maps
- **Woods:** palm desert of 12 percent in 10 clumps on dirt, forest of 1 percent in 3 clumps on dirt
- **Near home:** 4 deer for each player, at least 19 tiles from the towns; 2 groups of 2 sheep for each player, 14 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; another 1 boar for each player, 16 to 22 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
- **Out in the field:** 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
- **Beasts and the rest:** 6 macaw; 2 palm trees for each player, 4 to 5 tiles from the town; 3 palm trees for each player, 6 to 8 tiles from the town; 3 wolves, each apart, more on larger maps, 40 to 120 tiles from the town; 2 wolves for each player, 30 to 40 tiles from the town; 30 palm trees, more on larger maps, at least 8 tiles from the towns

The relics lie outside the towns: a monastery in good time may pay.

How it plays, I cannot read here. Generate it a few times and walk round it.

---

[Next page](doctor_v1_05.md)
