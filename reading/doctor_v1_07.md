# The map doctor: mended, explained, counted, and given a new look, page 7 of 19

### 133

> **They ask:** Nobody has a Town Center any more! I only gave the lands a number.
>
> ```rms
> <LAND_GENERATION>
> base_terrain LEAVES
> create_player_lands {
>   terrain_type GRASS2
>   land_percent 10
>   base_size 14
>   border_fuzziness 15
>   clumping_factor 20
>   land_id 1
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

The mended piece:

```rms
create_player_lands {
  terrain_type GRASS2
  land_percent 10
  base_size 14
  border_fuzziness 15
  clumping_factor 20
}
```

Try it in the game before you trust it; I can only read.

---

### 134

> **They ask:** Some terrain is missing. I checked three times.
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
>   base_terrain WATR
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

**Vitruvius:** On line 50 the ground is called `WATR`. There is no such terrain; the name is `WATER`. The game does not complain about a name it does not know. It passes over it, or uses the last name that it did know, so the map looks wrong without an error.

So it should stand:

```rms
create_terrain MED_WATER {
  base_terrain WATER
  number_of_clumps 30
  spacing_to_other_terrain_types 1
  land_percent 1
}
```

Try it in the game before you trust it; I can only read.

---

### 135

> **They ask:** Boars for each player does not work.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain WATER {
>   base_terrain JUNGLE
>   spacing_to_other_terrain_types 1
>   land_percent 1
>   number_of_clumps 4
>   set_avoid_player_start_areas
>   set_flat_terrain_only
> }
> create_terrain MED_WATER {
>   base_terrain WATER
>   spacing_to_other_terrain_types 2
>   land_percent 1
>   number_of_clumps 4
>   set_avoid_player_start_areas
>   set_flat_terrain_only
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

**Vitruvius:** In `create_object BOAR` the line `set_gaia_object_only` is missing. No player can own boars, so `set_place_for_every_player` alone is not enough: the two lines go together.

The mended piece:

```rms
create_object BOAR {
  number_of_objects 1
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 16
  max_distance_to_players 22
}
```

The checker is content with it now. Let the game have the last word.

---

### 136

> **They ask:** My random number is not random.
>
> ```rms
> <LAND_GENERATION>
> base_terrain GRASS3
> create_player_lands {
>   terrain_type GRASS3
>   land_percent 15
>   base_size 9
>   base_elevation 3
> }
>
> <TERRAIN_GENERATION>
> create_terrain PINE_FOREST {
>   base_terrain GRASS3
>   land_percent 17
>   number_of_clumps 95
>   set_scale_by_groups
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
> create_object SCOUT {
>   set_place_for_every_player
>   min_distance_to_players 7
>   max_distance_to_players 9
> }
> create_object SHEEP {
>   number_of_objects rnd(3, 6)
>   number_of_groups 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 9
>   max_distance_to_players 11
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
> create_object SALMON {
>   number_of_objects 30
>   set_gaia_object_only
>   set_scaling_to_map_size
>   temp_min_distance_group_placement 5
>   max_distance_to_other_zones 2
> }
> ```

**Vitruvius:** In `create_object SHEEP` there is a space inside `rnd(3, 6)`. The game splits words at every space, so it must be written in one piece: `rnd(3,6)`.

Put this in its place:

```rms
create_object SHEEP {
  number_of_objects rnd(3,6)
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 11
}
```

The checker is content with it now. Let the game have the last word.

---

### 137

> **They ask:** We play this on Saturday. Can you tell the players in plain words what to expect?
>
> > *[Map of 4,043 characters, whole in the lesson itself.]*

**Vitruvius:** Here is what the script lays down.

- **The land:** grass everywhere; one grass land of 30 percent for each player; a water land of 10 percent; another water land of 10 percent
- **Hills:** 14 hills of up to 7 steps on grass, more on larger maps
- **Woods:** pine forest of 13 percent in 7 clumps
- **Near home:** 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 2 groups of 2 sheep for each player, 14 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 2 boars for each player, 16 to 22 tiles from the town
- **Out in the field:** 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns; 5 relics, at least 25 tiles from the towns
- **Beasts and the rest:** 2 wolves for each player, 30 to 40 tiles from the town; 3 pine trees for each player, 4 to 6 tiles from the town; 20 pine trees on grass, more on larger maps, at least 10 tiles from the towns; 6 hawks, more on larger maps; 25 shore fish, more on larger maps; 16 snapper, each apart on med water, more on larger maps

There is gold beyond the home mines, so whoever holds the open ground may outlast the other. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 18 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

The shapes of woods and lands are left to chance, so for chokepoints and walls you must look at the map itself.

---

### 138

> **They ask:** Nothing below my note happens any more.
>
> ```rms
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
> /* do not touch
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
> ```

**Vitruvius:** The remark that begins on line 18 is never closed. Everything after `/*` is remark for the game until it meets `*/`, so the rest of your script is not read.

The mended piece:

```rms
/* do not touch */
create_object SHEEP {
  number_of_objects 4
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 11
}
```

I have read it, not played it: generate it once and look.

---

### 139

> **They ask:** It works on one map size and is broken on the others.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain MED_WATER {
>   base_terrain WATER
>   number_of_clumps 10
>   spacing_to_other_terrain_types 3
>   land_percent 35
> }
> create_terrain DEEP_WATER {
>   base_terrain MED_WATER
>   number_of_clumps 6
>   spacing_to_other_terrain_types 5
>   land_percent 8
> }
> create_terrain GRASS2 {
>   base_terrain BEACH
>   land_percent 1
>   number_of_clumps 3
>   set_scale_by_groups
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
> if HUGE_MAP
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
>   max_distance_to_other_zones 7
> }
> ```

**Vitruvius:** Line 60 opens `if HUGE_MAP`, and no `endif` closes it. On every other size the game skips all that follows.

So it should stand:

```rms
if HUGE_MAP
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
endif
```

I have read it, not played it: generate it once and look.

---

### 140

> **They ask:** same map but snow everywhere pls
>
> > *[Map of 3,407 characters, whole in the lesson itself.]*

**Vitruvius:** Hiems venit: winter has come. Only names have changed; every number stands as it stood.

> *[Map of 3,454 characters, whole in the lesson itself.]*

What I changed:
- `GRASS` to `SNOW`
- `JUNGLE` to `SNOW_FOREST`
- `PALMTREE` to `SNOWPINETREE`
- `OAKTREE` to `SNOWPINETREE`
- the light, with `color_correction CC_WINTER` (Definitive Edition only)

I left `MED_WATER`, `SHALLOW` and `WATER` alone. I also left the animals, for another beast may carry another amount of food. Generate it once and see whether the new colours please you.

---

### 141

> **They ask:** 8 players. How many relics in all?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object RELIC {
>   number_of_objects 5
>   min_distance_to_players 25
>   temp_min_distance_group_placement 20
> }
> create_object GOLD {
>   number_of_objects 4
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

**Vitruvius:** **5 relics** with 8 players, if the game finds room for all of them.

- 5, once for the whole map

---

### 142

> **They ask:** Where is my sheep?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain SHALLOW {
>   base_terrain DESERT
>   spacing_to_other_terrain_types 2
>   land_percent 6
>   number_of_clumps 8
>   clumping_factor 100
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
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
> create_object BOAR {
>   number_of_objects 1
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 16
>   max_distance_to_players 22
> }
> create_object BOAR {
>   number_of_objects 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 16
>   max_distance_to_players 22
> }
> create_object STONE {
>   number_of_objects 4
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 18
>   min_distance_group_placement 7
> }
> create_object GOLD {
>   number_of_objects 5
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 16
>   min_distance_group_placement 7
> }
> create_object SHEEP {
>   number_of_groups 2
>   number_of_objects 2
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 24
>   max_distance_to_players 14
> }
> ```

**Vitruvius:** Look at `create_object SHEEP`: `min_distance_to_players 24` is larger than `max_distance_to_players 14`. No tile lies both beyond 24 and within 14, so nothing is placed. The two numbers have changed places.

The mended piece:

```rms
create_object SHEEP {
  number_of_groups 2
  number_of_objects 2
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 24
}
```

Only the game can confirm it, so generate the map two or three times.

---

### 143

> **They ask:** My map is suddenly empty after one point.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object FORAGE {
>   number_of_groups 2
>   number_of_objects 6
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 12
>   min_distance_group_placement 6
> }
> /* changed this on Sunday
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
> create_object TURKEY {
>   number_of_objects 2
>   number_of_groups 2
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 30
> }
> create_object DEER {
>   number_of_objects 8
>   group_variance 1
>   group_placement_radius 3
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 30
> }
> create_object JAVELINA {
>   number_of_objects 2
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 16
>   max_distance_to_players 22
> }
> ```

**Vitruvius:** The remark that begins on line 13 is never closed. Everything after `/*` is remark for the game until it meets `*/`, so the rest of your script is not read.

So it should stand:

```rms
/* changed this on Sunday */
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
```

Fiat lux. Generate it and see.

---

### 144

> **They ask:** Nobody has a Town Center any more! I only gave the lands a number.
>
> ```rms
> <LAND_GENERATION>
> base_terrain GRASS
> create_player_lands {
>   terrain_type GRASS
>   land_percent 20
>   base_size 13
>   border_fuzziness 15
>   clumping_factor 15
>   land_id 1
> }
>
> create_land {
>   terrain_type WATER
>   land_percent 80
>   left_border 15
>   right_border 15
>   top_border 15
>   bottom_border 15
>   border_fuzziness 15
>   clumping_factor 5
>   other_zone_avoidance_distance 2
> }
>
> create_land {
>   terrain_type GRASS2
>   land_percent 1
>   base_size 1
>   left_border 25
>   right_border 25
>   top_border 25
>   bottom_border 25
>   border_fuzziness 15
>   clumping_factor 8
>   other_zone_avoidance_distance 9
>   land_id 170
> }
>
> <ELEVATION_GENERATION>
> create_elevation 7 {
>   base_terrain GRASS
>   number_of_clumps 14
>   number_of_tiles 2000
>   set_scale_by_groups
>   set_scale_by_size
> }
>
> <TERRAIN_GENERATION>
> create_terrain PINE_FOREST {
>   land_percent 10
>   number_of_clumps 12
>   clumping_factor 25
>   spacing_to_other_terrain_types 3
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain PINE_FOREST {
>   base_terrain GRASS2
>   land_percent 1
>   number_of_clumps 3
>   clumping_factor 25
>   spacing_to_other_terrain_types 3
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> <OBJECTS_GENERATION>
> create_object GOLD {
>   number_of_objects 3
>   number_of_groups 1
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_group_placement 7
>   max_distance_to_other_zones 0
>   terrain_to_place_on GRASS2
>   place_on_specific_land_id 170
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
> create_object RELIC {
>   number_of_objects 5
>   min_distance_to_players 25
>   temp_min_distance_group_placement 20
> }
> ```

**Vitruvius:** The line `land_id 1` inside `create_player_lands` is the cause. A land with an id no longer counts as the land of a player for `set_place_for_every_player`, and every object placed in that way is lost. Use `land_id` only in `create_land`.

So it should stand:

```rms
create_player_lands {
  terrain_type GRASS
  land_percent 20
  base_size 13
  border_fuzziness 15
  clumping_factor 15
}
```

The checker is content with it now. Let the game have the last word.

---

### 145

> **They ask:** I want the stone on the road, but there is none.
>
> ```rms
> <LAND_GENERATION>
> base_terrain WATER
> create_land {
>   terrain_type GRASS2
>   land_percent 30
>   left_border 22
>   right_border 22
>   top_border 22
>   bottom_border 22
>   border_fuzziness 15
>   clumping_factor 12
>   other_zone_avoidance_distance 0
>   land_id 190
> }
>
> <TERRAIN_GENERATION>
> create_terrain JUNGLE {
>   base_terrain GRASS
>   land_percent 10
>   number_of_clumps 9
>   clumping_factor 25
>   spacing_to_other_terrain_types 5
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain JUNGLE {
>   base_terrain GRASS2
>   land_percent 2
>   number_of_clumps 3
>   clumping_factor 25
>   spacing_to_other_terrain_types 5
>   set_avoid_player_start_areas
>   set_scale_by_groups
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
> create_object STONE {
>   terrain_to_place_on ROAD
>   number_of_objects 3
>   number_of_groups 1
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_group_placement 18
>   max_distance_to_other_zones 7
>   place_on_specific_land_id 190
> }
> create_object GOLD {
>   terrain_to_place_on GRASS2
>   number_of_objects 3
>   number_of_groups 2
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_group_placement 18
>   max_distance_to_other_zones 7
>   place_on_specific_land_id 190
> }
> create_object RELIC {
>   number_of_objects 5
>   min_distance_to_players 25
>   temp_min_distance_group_placement 20
> }
> create_object JUNGLE_TREE {
>   terrain_to_place_on GRASS2
>   number_of_objects 1
>   number_of_groups 5
>   set_gaia_object_only
>   set_scaling_to_map_size
>   place_on_specific_land_id 190
> }
> create_object WOLF {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_group_placement 12
>   min_distance_to_players 30
>   max_distance_to_players 40
> }
> create_object JUNGLE_TREE {
>   number_of_objects 3
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 4
>   max_distance_to_players 6
>   min_distance_group_placement 4
> }
> create_object JUNGLE_TREE {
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
> ```

**Vitruvius:** `create_object STONE` asks for `terrain_to_place_on ROAD`, and resources cannot stand on a road. So the game finds no place and lays nothing. I put it on `GRASS2`. If you want it beside a road, lay the road through that ground.

The mended piece:

```rms
create_object STONE {
  terrain_to_place_on GRASS2
  number_of_objects 3
  number_of_groups 1
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_group_placement 18
  max_distance_to_other_zones 7
  place_on_specific_land_id 190
}
```

I have read it, not played it: generate it once and look.

---

### 146

> **They ask:** Nobody has a Town Center any more! I only gave the lands a number.
>
> ```rms
> <LAND_GENERATION>
> base_terrain GRASS
> create_player_lands {
>   terrain_type GRASS
>   land_percent 30
>   right_border 4
>   left_border 4
>   top_border 4
>   bottom_border 4
>   base_size 15
>   border_fuzziness 15
>   clumping_factor 15
>   land_id 1
> }
>
> create_land {
>   terrain_type WATER
>   land_percent 10
>   right_border 35
>   left_border 35
>   top_border 35
>   bottom_border 35
>   base_size 10
>   border_fuzziness 15
>   clumping_factor 15
>   other_zone_avoidance_distance 4
> }
>
> <TERRAIN_GENERATION>
> create_terrain PINE_FOREST {
>   land_percent 14
>   number_of_clumps 10
>   clumping_factor 25
>   spacing_to_other_terrain_types 5
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain MED_WATER {
>   base_terrain WATER
>   number_of_clumps 12
>   spacing_to_other_terrain_types 3
>   land_percent 20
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

**Vitruvius:** The line `land_id 1` inside `create_player_lands` is the cause. A land with an id no longer counts as the land of a player for `set_place_for_every_player`, and every object placed in that way is lost. Use `land_id` only in `create_land`.

Put this in its place:

```rms
create_player_lands {
  terrain_type GRASS
  land_percent 30
  right_border 4
  left_border 4
  top_border 4
  bottom_border 4
  base_size 15
  border_fuzziness 15
  clumping_factor 15
}
```

Only the game can confirm it, so generate the map two or three times.

---

### 147

> **They ask:** Some terrain is missing. I checked three times.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain PINE_FOREST {
>   land_percent 2
>   base_terrain LEAVES
>   number_of_clumps 100
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain PINE_FOEST {
>   land_percent 13
>   base_terrain LEAVES
>   number_of_clumps 9
>   clumping_factor 25
>   spacing_to_other_terrain_types 3
>   set_avoid_player_start_areas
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
> create_object HAWK {
>   number_of_objects 3
> }
> create_object DORADO {
>   number_of_objects 16
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>   min_distance_group_placement 4
> }
> create_object TUNA {
>   number_of_objects 16
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 4
>   min_distance_group_placement 4
> }
> create_object SNAPPER {
>   number_of_objects 16
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>   min_distance_group_placement 4
> }
> create_object MARLIN1 {
>   number_of_objects 6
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

**Vitruvius:** On line 9 the ground is called `PINE_FOEST`. There is no such terrain; the name is `PINE_FOREST`. The game does not complain about a name it does not know. It passes over it, or uses the last name that it did know, so the map looks wrong without an error.

The mended piece:

```rms
create_terrain PINE_FOREST {
  land_percent 13
  base_terrain LEAVES
  number_of_clumps 9
  clumping_factor 25
  spacing_to_other_terrain_types 3
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

Fiat lux. Generate it and see.

---

### 148

> **They ask:** It works on one map size and is broken on the others.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain FOREST {
>   base_terrain GRASS
>   land_percent 9
>   number_of_clumps 12
>   set_scale_by_groups
>   clumping_factor 75
>   spacing_to_other_terrain_types 3
> }
> create_terrain MED_WATER {
>   base_terrain WATER
>   number_of_clumps 4
>   land_percent 10
>   spacing_to_other_terrain_types 4
>   set_scale_by_groups
> }
> if HUGE_MAP
> create_terrain GRASS3 {
>   base_terrain GRASS
>   land_percent 9
>   number_of_clumps 20
>   set_scale_by_groups
> }
>
> <OBJECTS_GENERATION>
> create_object RELIC {
>   number_of_objects 5
>   min_distance_to_players 25
>   temp_min_distance_group_placement 20
> }
> create_object TRANSPORT_SHIP {
>   number_of_objects 1
>   set_place_for_every_player
>   terrain_to_place_on BEACH
>   max_distance_to_players 10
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
> create_object SHORE_FISH {
>   number_of_objects 25
>   set_scaling_to_map_size
>   min_distance_group_placement 5
>   set_gaia_object_only
> }
> ```

**Vitruvius:** Line 17 opens `if HUGE_MAP`, and no `endif` closes it. On every other size the game skips all that follows.

Put this in its place:

```rms
if HUGE_MAP
create_terrain GRASS3 {
  base_terrain GRASS
  land_percent 9
  number_of_clumps 20
  set_scale_by_groups
}
endif
```

Try it in the game before you trust it; I can only read.

---

### 149

> **They ask:** Boars for each player does not work.
>
> > *[Map of 3,777 characters, whole in the lesson itself.]*

**Vitruvius:** In `create_object BOAR` the line `set_gaia_object_only` is missing. No player can own boars, so `set_place_for_every_player` alone is not enough: the two lines go together.

Put this in its place:

```rms
create_object BOAR {
  number_of_objects 1
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 16
  max_distance_to_players 22
}
```

Only the game can confirm it, so generate the map two or three times.

---

### 150

> **They ask:** why does this not work
>
> ```rms
> <CONNECTION_GENERATION>
> create_connect_all_players_land {
>   replace_terrain GRASS GRASS
>   replace_terrain GRASS2 GRASS2
>   replace_terrain GRASS3 GRASS3
>   replace_terrain LEAVES LEAVES
>   replace_terrain SNOW SNOW
>   replace_terrain GRASS_SNOW GRASS_SNOW
>   replace_terrain WATER SHALLOW
>   replace_terrain DEEP_WATER SHALLOW
>   replace_teerrain JUNGLE GRASS
>   replace_terrain SNOW_FOREST SNOW
>   replace_terrain FOREST GRASS
>   terrain_cost WATER 5
>   terrain_cost MED_WATER 7
>   terrain_cost ICE 5
>   terrain_cost JUNGLE 2
>   terrain_cost FOREST 2
>   terrain_cost SNOW_FOREST 2
>   terrain_cost GRASS 1
>   terrain_cost GRASS2 1
>   terrain_cost GRASS3 1
>   terrain_cost LEAVES 2
>   terrain_cost SNOW 1
>   terrain_cost GRASS_SNOW 1
>   terrain_cost BEACH 4
>   terrain_size WATER 2 1
>   terrain_size ICE 2 1
>   terrain_size MED_WATER 2 1
>   terrain_size GRASS 0 0
>   terrain_size LEAVES 0 0
>   terrain_size GRASS2 0 0
>   terrain_size GRASS3 0 0
>   terrain_size SNOW 0 0
>   terrain_size GRASS_SNOW 0 0
>   terrain_size JUNGLE 3 1
>   terrain_size FOREST 3 1
>   terrain_size SNOW_FOREST 3 1
>   terrain_size DESERT 0 0
>   terrain_size ROAD2 0 0
> }
>
> <OBJECTS_GENERATION>
> create_object JUNGLETREE {
>   number_of_objects 100
>   set_gaia_object_only
>   min_distance_to_players 6
>   min_distance_group_placement 2
> }
> create_object SHORE_FISH {
>   number_of_objects 3
>   set_gaia_object_only
>   set_scaling_to_map_size
> }
> ```

**Vitruvius:** On line 11 stands `replace_teerrain`, which is no command. The name is `replace_terrain`. The game gives no warning: it passes over words that it does not know, and the setting is lost.

Put this in its place:

```rms
create_connect_all_players_land {
  replace_terrain GRASS GRASS
  replace_terrain GRASS2 GRASS2
  replace_terrain GRASS3 GRASS3
  replace_terrain LEAVES LEAVES
  replace_terrain SNOW SNOW
  replace_terrain GRASS_SNOW GRASS_SNOW
  replace_terrain WATER SHALLOW
  replace_terrain DEEP_WATER SHALLOW
  replace_terrain JUNGLE GRASS
  replace_terrain SNOW_FOREST SNOW
  replace_terrain FOREST GRASS
  terrain_cost WATER 5
  terrain_cost MED_WATER 7
  terrain_cost ICE 5
  terrain_cost JUNGLE 2
  terrain_cost FOREST 2
  terrain_cost SNOW_FOREST 2
  terrain_cost GRASS 1
  terrain_cost GRASS2 1
  terrain_cost GRASS3 1
  terrain_cost LEAVES 2
  terrain_cost SNOW 1
  terrain_cost GRASS_SNOW 1
  terrain_cost BEACH 4
  terrain_size WATER 2 1
  terrain_size ICE 2 1
  terrain_size MED_WATER 2 1
  terrain_size GRASS 0 0
  terrain_size LEAVES 0 0
  terrain_size GRASS2 0 0
  terrain_size GRASS3 0 0
  terrain_size SNOW 0 0
  terrain_size GRASS_SNOW 0 0
  terrain_size JUNGLE 3 1
  terrain_size FOREST 3 1
  terrain_size SNOW_FOREST 3 1
  terrain_size DESERT 0 0
  terrain_size ROAD2 0 0
}
```

Try it in the game before you trust it; I can only read.

---

### 151

> **They ask:** Jungle version of this?
>
> > *[Map of 3,376 characters, whole in the lesson itself.]*

**Vitruvius:** The jungle has closed over it. Only names have changed; every number stands as it stood.

> *[Map of 3,490 characters, whole in the lesson itself.]*

What I changed:
- `GRASS` to `DLC_JUNGLEGRASS`
- `LEAVES` to `GRASS2`
- `GRASS3` to `DLC_JUNGLELEAVES`
- `PALMTREE` to `JUNGLETREE`
- `OAKTREE` to `JUNGLETREE`
- the light, with `color_correction CC_JUNGLE` (Definitive Edition only)

I left `DEEP_WATER`, `MED_WATER` and `WATER` alone. I also left the animals, for another beast may carry another amount of food. Generate it once and see whether the new colours please you.

---

### 152

> **They ask:** How many boars are on this map with 8 players?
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
> create_object BOAR {
>   number_of_objects 1
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 16
>   max_distance_to_players 22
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
> ```

**Vitruvius:** **16 boars** with 8 players, if the game finds room for all of them.

- 1, for each of 8 players: 1 × 8 = 8
- 1, for each of 8 players: 1 × 8 = 8

Together: 16.

---

### 153

> **They ask:** Some terrain is missing. I checked three times.
>
> ```rms
> <LAND_GENERATION>
> base_terrain SNOW
> create_land {
>   terrain_type SNOW_FOREST
>   land_percent 60
>   left_border 20
>   right_border 20
>   top_border 20
>   bottom_border 20
>   zone 16
> }
>
> create_land {
>   terrain_type ICE
>   land_percent 5
>   left_border 40
>   right_border 40
>   top_border 40
>   bottom_border 40
>   zone 15
> }
>
> create_player_lands {
>   terrain_type SNOW
>   land_percent 30
>   base_size 7
>   zone 1
>   other_zone_avoidance_distance 5
>   border_fuzziness 10
> }
>
> <TERRAIN_GENERATION>
> create_terrain SNOW_FOREST {
>   base_terrain SNOW
>   spacing_to_other_terrain_types 5
>   land_percent 3
>   number_of_clumps 12
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain DEEP_WATER {
>   base_terrain MED_WATER
>   number_of_clumps 6
>   spacing_to_other_terrain_types 5
>   land_percent 1
> }
> create_terrain DIRT_SNOW {
>   base_terrain SNOW
>   number_of_clumps 8
>   spacing_to_other_terrain_types 1
>   land_percent 4
>   set_scale_by_size
> }
> create_terrain GRASS_SNW {
>   base_terrain SNOW
>   number_of_clumps 24
>   spacing_to_other_terrain_types 1
>   land_percent 5
>   set_scale_by_size
> }
> ```

**Vitruvius:** On line 54 the ground is called `GRASS_SNW`. There is no such terrain; the name is `GRASS_SNOW`. The game does not complain about a name it does not know. It passes over it, or uses the last name that it did know, so the map looks wrong without an error.

The mended piece:

```rms
create_terrain GRASS_SNOW {
  base_terrain SNOW
  number_of_clumps 24
  spacing_to_other_terrain_types 1
  land_percent 5
  set_scale_by_size
}
```

I have read it, not played it: generate it once and look.

---

### 154

> **They ask:** I only added a comment, and now the rest is gone!
>
> > *[Map of 3,302 characters, whole in the lesson itself.]*

**Vitruvius:** The remark that begins on line 51 is never closed. Everything after `/*` is remark for the game until it meets `*/`, so the rest of your script is not read.

So it should stand:

```rms
/* do not touch */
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

### 155

> **They ask:** Write a short briefing for the players from this script.
>
> > *[Map of 3,981 characters, whole in the lesson itself.]*

**Vitruvius:** A short briefing, taken from the script alone.

- **The land:** water everywhere; one grass 2 land of 45 percent for each player
- **Hills:** 14 hills of up to 7 steps on grass 2, more on larger maps
- **Woods:** pine forest of 8 percent in 8 clumps on grass 2
- **Near home:** 6 berries for each player, 10 to 12 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 2 groups of 2 sheep for each player, 14 to 30 tiles from the town; 3 deer for each player, 14 to 22 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town
- **Out in the field:** 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns; 5 relics, each apart, at least 25 tiles from the towns
- **Beasts and the rest:** 2 wolves for each player, 30 to 40 tiles from the town; 2 pine trees for each player, 4 to 5 tiles from the town; 3 pine trees for each player, 6 to 8 tiles from the town; 3 wolves, each apart, more on larger maps, 40 to 120 tiles from the town; 20 pine trees, more on larger maps, at least 8 tiles from the towns; 16 dorado, more on larger maps

There is gold beyond the home mines, so whoever holds the open ground may outlast the other. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 18 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

How it plays, I cannot read here. Generate it a few times and walk round it.

---

### 156

> **They ask:** Count the boars for me, we are 6.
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
>   max_distance_to_players 24
> }
> create_object DEER {
>   number_of_objects 4
>   number_of_groups 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 24
> }
> create_object BOAR {
>   number_of_objects 1
>   number_of_groups 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 18
> }
> create_object BOAR {
>   number_of_objects 1
>   number_of_groups 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 16
>   max_distance_to_players 20
> }
> create_object GOLD {
>   number_of_objects 7
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 14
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
>   max_distance_to_players 16
>   min_distance_group_placement 7
>   max_distance_to_other_zones 7
> }
> ```

**Vitruvius:** **12 boars** with 6 players, if the game finds room for all of them.

- 1, for each of 6 players: 1 × 6 = 6
- 1, for each of 6 players: 1 × 6 = 6

Together: 12.

---

### 157

> **They ask:** Can this be in the desert instead?
>
> ```rms
> <LAND_GENERATION>
> base_terrain GRASS
> create_player_lands {
>   terrain_type LEAVES
>   land_percent 16
>   base_size 12
>   top_border 18
>   bottom_border 18
>   left_border 18
>   right_border 18
>   clumping_factor 15
>   other_zone_avoidance_distance 16
> }
>
> create_land {
>   terrain_type FOREST
>   land_percent 90
>   top_border 20
>   bottom_border 20
>   right_border 20
>   left_border 20
>   clumping_factor 15
>   other_zone_avoidance_distance 0
>   zone 52
> }
>
> <ELEVATION_GENERATION>
> create_elevation 4 {
>   base_terrain GRASS
>   number_of_clumps 10
>   number_of_tiles 1000
>   set_scale_by_groups
>   set_scale_by_size
> }
>
> <TERRAIN_GENERATION>
> create_terrain PINE_FOREST {
>   base_terrain GRASS
>   land_percent 4
>   number_of_clumps 8
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> <OBJECTS_GENERATION>
> create_object GOLD {
>   number_of_objects 4
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 24
>   max_distance_to_players 32
>   min_distance_group_placement 9
>   max_distance_to_other_zones 7
> }
> create_object GOLD {
>   number_of_objects 3
>   number_of_groups 2
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 40
>   set_scaling_to_map_size
>   temp_min_distance_group_placement 20
>   min_distance_group_placement 12
>   terrain_to_place_on GRASS
> }
> create_object STONE {
>   number_of_objects 3
>   number_of_groups 1
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 40
>   set_scaling_to_map_size
>   temp_min_distance_group_placement 20
>   min_distance_group_placement 12
>   terrain_to_place_on GRASS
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
> create_object PINETREE {
>   number_of_objects 30
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 8
> }
> create_object WOLF {
>   number_of_groups 3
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
base_terrain DESERT
create_player_lands {
  terrain_type DIRT3
  land_percent 16
  base_size 12
  top_border 18
  bottom_border 18
  left_border 18
  right_border 18
  clumping_factor 15
  other_zone_avoidance_distance 16
}

create_land {
  terrain_type PALM_DESERT
  land_percent 90
  top_border 20
  bottom_border 20
  right_border 20
  left_border 20
  clumping_factor 15
  other_zone_avoidance_distance 0
  zone 52
}

<ELEVATION_GENERATION>
create_elevation 4 {
  base_terrain DESERT
  number_of_clumps 10
  number_of_tiles 1000
  set_scale_by_groups
  set_scale_by_size
}

<TERRAIN_GENERATION>
color_correction CC_DESERT
create_terrain PALM_DESERT {
  base_terrain DESERT
  land_percent 4
  number_of_clumps 8
  set_avoid_player_start_areas
  set_scale_by_groups
}

<OBJECTS_GENERATION>
create_object GOLD {
  number_of_objects 4
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 24
  max_distance_to_players 32
  min_distance_group_placement 9
  max_distance_to_other_zones 7
}
create_object GOLD {
  number_of_objects 3
  number_of_groups 2
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 40
  set_scaling_to_map_size
  temp_min_distance_group_placement 20
  min_distance_group_placement 12
  terrain_to_place_on DESERT
}
create_object STONE {
  number_of_objects 3
  number_of_groups 1
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 40
  set_scaling_to_map_size
  temp_min_distance_group_placement 20
  min_distance_group_placement 12
  terrain_to_place_on DESERT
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
create_object PALMTREE {
  number_of_objects 30
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 8
}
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

What I changed:
- `GRASS` to `DESERT`
- `LEAVES` to `DIRT3`
- `FOREST` to `PALM_DESERT`
- `PINE_FOREST` to `PALM_DESERT`
- `PINETREE` to `PALMTREE`
- the light, with `color_correction CC_DESERT` (Definitive Edition only)

I also left the animals, for another beast may carry another amount of food. Generate it once and see whether the new colours please you.

---

### 158

> **They ask:** My friend sent me this. What kind of map is it?
>
> > *[Map of 4,126 characters, whole in the lesson itself.]*

**Vitruvius:** A short briefing, taken from the script alone.

- **The land:** water everywhere; a grass land of 4 percent as land 100
- **Hills:** 14 hills of up to 7 steps on grass, more on larger maps
- **Woods:** pine forest of 16 percent in 11 clumps
- **Near home:** 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 2 groups of 2 sheep for each player, 14 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 2 boars for each player, 16 to 22 tiles from the town
- **Out in the field:** 7 gold on land 100; 2 groups of 5 gold on land 100; 5 stone on land 100; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns
- **Beasts and the rest:** 2 wolves for each player, 30 to 40 tiles from the town; 3 pine trees for each player, 4 to 6 tiles from the town; 20 pine trees on grass, more on larger maps, at least 10 tiles from the towns; 6 hawks, more on larger maps; 25 shore fish, more on larger maps; 16 snapper, each apart on med water, more on larger maps

There is gold beyond the home mines, so whoever holds the open ground may outlast the other. The home mines lie within 18 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

How it plays, I cannot read here. Generate it a few times and walk round it.

---

### 159

> **They ask:** Give this an autumn look, please.
>
> > *[Map of 3,985 characters, whole in the lesson itself.]*

**Vitruvius:** The leaves have turned. Only names have changed; every number stands as it stood.

> *[Map of 4,042 characters, whole in the lesson itself.]*

What I changed:
- `GRASS` to `LEAVES`
- `FOREST` to `DLC_FORESTAUTUMN`
- `OAKTREE` to `DLC_AUTUMNTREE`
- the light, with `color_correction CC_AUTUMN` (Definitive Edition only)

I left `DEEP_WATER`, `MED_WATER` and `WATER` alone. Generate it once and see whether the new colours please you.

---

[Next page](doctor_v1_08.md)
