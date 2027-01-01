# The map doctor: mended, explained, counted, and given a new look, page 10 of 19

### 212

> **They ask:** The game gives no error, but something is not obeyed.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DIRT {
>   base_terrain DESERT
>   number_of_clumps 3
>   spacing_to_other_terrain_types 0
>   land_percent 3
>   set_scale_by_groups
> }
> create_terrain DIRT {
>   base_terrain GRASS
>   number_of_cluumps 27
>   spacing_to_other_terrain_types 0
>   land_percent 2
>   set_scale_by_groups
> }
>
> <OBJECTS_GENERATION>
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
> create_object DORADO {
>   number_of_objects 19
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>   min_distance_group_placement 4
> }
> create_object TUNA {
> }
> create_object SNAPPER {
> }
> create_object MARLIN2 {
>   number_of_objects 6
>   set_scaling_to_map_size
>   set_gaia_object_only
>   min_distance_group_placement 10
>   max_distance_to_other_zones 7
> }
> ```

**Vitruvius:** On line 11 stands `number_of_cluumps`, which is no command. The name is `number_of_clumps`. The game gives no warning: it passes over words that it does not know, and the setting is lost.

So it should stand:

```rms
create_terrain DIRT {
  base_terrain GRASS
  number_of_clumps 27
  spacing_to_other_terrain_types 0
  land_percent 2
  set_scale_by_groups
}
```

Only the game can confirm it, so generate the map two or three times.

---

### 213

> **They ask:** I love how this plays. Can it be the far north?
>
> ```rms
> <LAND_GENERATION>
> base_terrain DESERT
> create_player_lands {
>   terrain_type GRASS
>   land_percent 8
>   base_size 8
>   border_fuzziness 4
>   set_zone_by_team
>   other_zone_avoidance_distance 14
>   bottom_border 3
>   top_border 3
>   left_border 3
>   right_border 3
> }
>
> create_land {
>   terrain_type DIRT3
>   land_percent 70
>   base_size 8
>   border_fuzziness 4
>   base_elevation 3
>   other_zone_avoidance_distance 14
>   bottom_border 10
>   top_border 10
>   left_border 10
>   right_border 10
> }
>
> <ELEVATION_GENERATION>
> create_elevation 5 {
>   base_terrain DIRT3
>   number_of_clumps 20
>   number_of_tiles 8000
>   set_scale_by_groups
>   set_scale_by_size
> }
> create_elevation 7 {
>   base_terrain DIRT3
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
>
> <OBJECTS_GENERATION>
> create_object RELIC {
>   number_of_objects 5
>   min_distance_to_players 25
>   temp_min_distance_group_placement 20
> }
> ```

**Vitruvius:** Hiems venit: winter has come. Only names have changed; every number stands as it stood.

```rms
<LAND_GENERATION>
base_terrain SNOW
create_player_lands {
  terrain_type GRASS_SNOW
  land_percent 8
  base_size 8
  border_fuzziness 4
  set_zone_by_team
  other_zone_avoidance_distance 14
  bottom_border 3
  top_border 3
  left_border 3
  right_border 3
}

create_land {
  terrain_type DIRT_SNOW
  land_percent 70
  base_size 8
  border_fuzziness 4
  base_elevation 3
  other_zone_avoidance_distance 14
  bottom_border 10
  top_border 10
  left_border 10
  right_border 10
}

<ELEVATION_GENERATION>
create_elevation 5 {
  base_terrain DIRT_SNOW
  number_of_clumps 20
  number_of_tiles 8000
  set_scale_by_groups
  set_scale_by_size
}
create_elevation 7 {
  base_terrain DIRT_SNOW
  number_of_clumps 6
  number_of_tiles 3000
  set_scale_by_groups
  set_scale_by_size
}

<TERRAIN_GENERATION>
color_correction CC_WINTER
create_terrain SNOW_FOREST {
  base_terrain DIRT_SNOW
  land_percent 12
  number_of_clumps 20
  clumping_factor 25
  spacing_to_other_terrain_types 4
  set_avoid_player_start_areas
  set_scale_by_groups
}
create_terrain SNOW_FOREST {
  base_terrain GRASS_SNOW
  land_percent 1
  number_of_clumps 10
  clumping_factor 20
  spacing_to_other_terrain_types 2
  set_avoid_player_start_areas
  set_scale_by_groups
}

<OBJECTS_GENERATION>
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 25
  temp_min_distance_group_placement 20
}
```

What I changed:
- `DESERT` to `SNOW`
- `GRASS` to `GRASS_SNOW`
- `DIRT3` to `DIRT_SNOW`
- `FOREST` to `SNOW_FOREST`
- `PINE_FOREST` to `SNOW_FOREST`
- the light, with `color_correction CC_WINTER` (Definitive Edition only)

I also left the animals, for another beast may carry another amount of food. Generate it once and see whether the new colours please you.

---

### 214

> **They ask:** what is on this map??
>
> > *[Map of 3,542 characters, whole in the lesson itself.]*

**Vitruvius:** Here is what the script lays down.

- **The land:** forest everywhere; one grass land of 65 percent for each player
- **Woods:** forest of 9 percent in 11 clumps
- **Near home:** 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 2 groups of 2 sheep for each player, 14 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 2 boars for each player, 16 to 22 tiles from the town
- **Out in the field:** 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns; 5 relics, at least 25 tiles from the towns
- **Beasts and the rest:** 2 wolves for each player, 30 to 40 tiles from the town; 3 oak trees for each player, 4 to 6 tiles from the town; 20 oak trees on grass, more on larger maps, at least 10 tiles from the towns; 6 hawks, more on larger maps; 25 shore fish, more on larger maps; 16 snapper, each apart on med water, more on larger maps

There is gold beyond the home mines, so whoever holds the open ground may outlast the other. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 18 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

What the script cannot tell: whether you can wall easily, or how far the first trees really stand. The game grows those anew each time.

---

### 215

> **They ask:** 6 players. How many stone mines in all?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object GOLD {
>   number_of_groups 12
>   number_of_objects 4
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 25
>   min_distance_group_placement 25
>   terrain_to_place_on GRASS
> }
> create_object STONE {
>   number_of_groups 9
>   number_of_objects 3
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 25
>   min_distance_group_placement 15
>   terrain_to_place_on GRASS
> }
> create_object RELIC {
>   number_of_objects 5
>   min_distance_to_players 25
>   temp_min_distance_group_placement 20
> }
> ```

**Vitruvius:** **27 stone mines** with 6 players, if the game finds room for all of them.

- 3 in each of 9 groups, once for the whole map: 3 × 9 = 27

---

### 216

> **They ask:** Can this be in the desert instead?
>
> > *[Map of 3,272 characters, whole in the lesson itself.]*

**Vitruvius:** Sand and palms, and the same game beneath them. Only names have changed; every number stands as it stood.

> *[Map of 3,297 characters, whole in the lesson itself.]*

What I changed:
- `GRASS2` to `DESERT`
- `GRASS3` to `DIRT3`
- `DIRT3` to `DIRT`
- `PINE_FOREST` to `PALM_DESERT`
- `PINETREE` to `PALMTREE`
- the light, with `color_correction CC_DESERT` (Definitive Edition only)

I left `DEEP_WATER`, `MED_WATER` and `WATER` alone. Generate it once and see whether the new colours please you.

---

### 217

> **They ask:** Turn this into a winter map, but do not touch the resources.
>
> > *[Map of 3,113 characters, whole in the lesson itself.]*

**Vitruvius:** Hiems venit: winter has come. Only names have changed; every number stands as it stood.

> *[Map of 3,151 characters, whole in the lesson itself.]*

What I changed:
- `GRASS2` to `SNOW`
- `GRASS` to `GRASS_SNOW`
- `PINE_FOREST` to `SNOW_FOREST`
- `FOREST` to `SNOW_FOREST`
- `OAKTREE` to `SNOWPINETREE`
- the light, with `color_correction CC_WINTER` (Definitive Edition only)

I left `WATER` alone. I also left the animals, for another beast may carry another amount of food. Generate it once and see whether the new colours please you.

---

### 218

> **They ask:** I get the wrong terrain in one place.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain FOREST {
>   land_percent 8
>   number_of_clumps 16
>   clumping_factor 25
>   spacing_to_other_terrain_types 5
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain LEAVS {
>   base_terrain GRASS
>   set_avoid_player_start_areas
>   land_percent 10
>   number_of_clumps 42
>   set_scale_by_groups
>   spacing_to_other_terrain_types 1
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

**Vitruvius:** On line 10 the ground is called `LEAVS`. There is no such terrain; the name is `LEAVES`. The game does not complain about a name it does not know. It passes over it, or uses the last name that it did know, so the map looks wrong without an error.

This piece mended, and the rest can stay as it is:

```rms
create_terrain LEAVES {
  base_terrain GRASS
  set_avoid_player_start_areas
  land_percent 10
  number_of_clumps 42
  set_scale_by_groups
  spacing_to_other_terrain_types 1
}
```

Try it in the game before you trust it; I can only read.

---

### 219

> **They ask:** Nothing below my note happens any more.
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
> create_terrain GRASS3 {
>   base_terrain GRASS
>   land_percent 9
>   number_of_clumps 20
>   set_scale_by_groups
> }
>
> <OBJECTS_GENERATION>
> /* tournament version
> create_object DEER {
>   number_of_objects 4
>   set_place_for_every_player
>   min_distance_to_players 8
>   max_distance_to_players 12
>   set_gaia_object_only
>   group_placement_radius 2
>   set_loose_grouping
> }
> create_object GOLD {
>   number_of_objects 3
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   max_distance_to_players 10
>   min_distance_group_placement 3
>   max_distance_to_other_zones 3
> }
> create_object STONE {
>   number_of_objects 2
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   max_distance_to_players 10
>   min_distance_group_placement 3
>   max_distance_to_other_zones 3
> }
> create_object TRANSPORT_SHIP {
>   number_of_objects 1
>   set_place_for_every_player
>   terrain_to_place_on BEACH
>   max_distance_to_players 10
> }
> create_object FOREST_TREE {
>   number_of_objects 8
>   number_of_groups 4
>   group_placement_radius 3
>   terrain_to_place_on GRASS2
>   set_tight_grouping
>   min_distance_group_placement 3
>   set_gaia_object_only
>   max_distance_to_players 12
>   set_place_for_every_player
>   max_distance_to_other_zones 2
> }
> create_object PINETREE {
>   number_of_objects 30
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 20
> }
> create_object HAWK {
>   number_of_objects 6
>   set_scaling_to_map_size
> }
> ```

**Vitruvius:** The remark that begins on line 25 is never closed. Everything after `/*` is remark for the game until it meets `*/`, so the rest of your script is not read.

Put this in its place:

```rms
/* tournament version */
create_object DEER {
  number_of_objects 4
  set_place_for_every_player
  min_distance_to_players 8
  max_distance_to_players 12
  set_gaia_object_only
  group_placement_radius 2
  set_loose_grouping
}
```

I have read it, not played it: generate it once and look.

---

### 220

> **They ask:** The game gives no error, but something is not obeyed.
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
>   temp_min_distannce_group_placement 20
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

**Vitruvius:** On line 126 stands `temp_min_distannce_group_placement`, which is no command. The name is `temp_min_distance_group_placement`. The game gives no warning: it passes over words that it does not know, and the setting is lost.

The mended piece:

```rms
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 25
  temp_min_distance_group_placement 20
}
```

The checker is content with it now. Let the game have the last word.

---

### 221

> **They ask:** The players get no berries near home. Why not?
>
> ```rms
> <LAND_GENERATION>
> base_terrain PINE_FOREST
> create_land {
>   terrain_type GRASS2
>   land_percent 60
>   base_size 10
>   left_border 18
>   right_border 18
>   top_border 18
>   bottom_border 18
>   zone 1
> }
>
> create_player_lands {
>   terrain_type GRASS
>   land_percent 20
>   base_size 12
>   left_border 3
>   right_border 3
>   top_border 3
>   bottom_border 3
>   border_fuzziness 1
>   other_zone_avoidance_distance 30
> }
>
> <TERRAIN_GENERATION>
> create_terrain PINE_FOREST {
>   base_terrain GRASS2
>   spacing_to_other_terrain_types 5
>   land_percent 1
>   number_of_clumps 3
>   set_avoid_player_start_areas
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

**Vitruvius:** In `create_object FORAGE` the line `set_gaia_object_only` is missing. No player can own berries, so `set_place_for_every_player` alone is not enough: the two lines go together.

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

Only the game can confirm it, so generate the map two or three times.

---

### 222

> **They ask:** The players get no stone near home. Why not?
>
> ```rms
> <LAND_GENERATION>
> base_terrain WATER
> create_player_lands {
>   terrain_type GRASS
>   land_percent 42
>   base_size 14
>   left_border 6
>   right_border 6
>   top_border 6
>   bottom_border 6
>   set_zone_by_team
>   other_zone_avoidance_distance 22
> }
>
> <OBJECTS_GENERATION>
> create_object DEER {
>   number_of_objects 4
>   group_placement_radius 3
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 19
>   max_distance_to_players 22
> }
> create_object BOAR {
>   number_of_objects 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 15
>   max_distance_to_players 20
> }
> create_object BOAR {
>   number_of_objects 1
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 15
>   max_distance_to_players 20
> }
> create_object BOAR {
>   number_of_groups 1
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 33
>   max_distance_to_players 38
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
> create_object STONE {
>   number_of_objects 5
>   group_placement_radius 3
>   set_tight_grouping
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 19
>   min_distance_group_placement 8
>   max_distance_to_other_zones 7
> }
> create_object GOLD {
>   number_of_objects 4
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 26
>   max_distance_to_players 31
>   min_distance_group_placement 9
>   max_distance_to_other_zones 7
> }
> create_object RELIC {
>   number_of_objects 5
>   min_distance_to_players 25
>   min_distance_group_placement 5
>   temp_min_distance_group_placement 25
> }
> ```

**Vitruvius:** In `create_object STONE` the line `set_gaia_object_only` is missing. No player can own stone, so `set_place_for_every_player` alone is not enough: the two lines go together.

So it should stand:

```rms
create_object STONE {
  number_of_objects 5
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 19
  min_distance_group_placement 8
  max_distance_to_other_zones 7
}
```

I have read it, not played it: generate it once and look.

---

### 223

> **They ask:** what is on this map??
>
> > *[Map of 4,014 characters, whole in the lesson itself.]*

**Vitruvius:** I have read it from top to bottom. This is what your players will meet.

- **Ways between the lands:** a way that joins all lands; on it jungle becomes grass 2
- **In the town:** one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
- **Near home:** 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
- **Out in the field:** 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
- **Beasts and the rest:** 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin, more on larger maps; 25 shore fish, more on larger maps; 16 dorado, more on larger maps

There is gold beyond the home mines, so whoever holds the open ground may outlast the other. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 18 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

How it plays, I cannot read here. Generate it a few times and walk round it.

---

### 224

> **They ask:** Can this be in the desert instead?
>
> ```rms
> <LAND_GENERATION>
> base_terrain JUNGLE
> create_player_lands {
>   terrain_type GRASS
>   land_percent 50
>   base_size 13
>   other_zone_avoidance_distance 6
> }
>
> <ELEVATION_GENERATION>
> create_elevation 4 {
>   base_terrain GRASS
>   number_of_clumps 10
>   number_of_tiles 700
>   set_scale_by_groups
> }
> create_elevation 7 {
>   base_terrain JUNGLE
>   number_of_clumps 7
>   number_of_tiles 4300
>   set_scale_by_groups
> }
>
> <TERRAIN_GENERATION>
> create_terrain JUNGLE {
>   base_terrain GRASS
>   spacing_to_other_terrain_types 5
>   land_percent 20
>   number_of_clumps 24
>   set_avoid_player_start_areas
> }
> create_terrain GRASS {
>   base_terrain JUNGLE
>   spacing_to_other_terrain_types 1
>   land_percent 7
>   number_of_clumps 9
>   set_avoid_player_start_areas
> }
> create_terrain LEAVES {
>   base_terrain GRASS
>   spacing_to_other_terrain_types 1
>   land_percent 3
>   number_of_clumps 26
> }
> create_terrain LEAVES {
>   base_terrain GRASS
>   spacing_to_other_terrain_types 1
>   land_percent 1
>   number_of_clumps 40
> }
> create_terrain GRASS3 {
>   base_terrain GRASS
>   number_of_clumps 24
>   spacing_to_other_terrain_types 1
>   land_percent 2
>   set_scale_by_size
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
> ```

**Vitruvius:** Sand and palms, and the same game beneath them. Only names have changed; every number stands as it stood.

```rms
<LAND_GENERATION>
base_terrain PALM_DESERT
create_player_lands {
  terrain_type DESERT
  land_percent 50
  base_size 13
  other_zone_avoidance_distance 6
}

<ELEVATION_GENERATION>
create_elevation 4 {
  base_terrain DESERT
  number_of_clumps 10
  number_of_tiles 700
  set_scale_by_groups
}
create_elevation 7 {
  base_terrain PALM_DESERT
  number_of_clumps 7
  number_of_tiles 4300
  set_scale_by_groups
}

<TERRAIN_GENERATION>
color_correction CC_DESERT
create_terrain PALM_DESERT {
  base_terrain DESERT
  spacing_to_other_terrain_types 5
  land_percent 20
  number_of_clumps 24
  set_avoid_player_start_areas
}
create_terrain DESERT {
  base_terrain PALM_DESERT
  spacing_to_other_terrain_types 1
  land_percent 7
  number_of_clumps 9
  set_avoid_player_start_areas
}
create_terrain DIRT3 {
  base_terrain DESERT
  spacing_to_other_terrain_types 1
  land_percent 3
  number_of_clumps 26
}
create_terrain DIRT3 {
  base_terrain DESERT
  spacing_to_other_terrain_types 1
  land_percent 1
  number_of_clumps 40
}
create_terrain DIRT {
  base_terrain DESERT
  number_of_clumps 24
  spacing_to_other_terrain_types 1
  land_percent 2
  set_scale_by_size
}
create_terrain WATER {
  base_terrain DESERT
  spacing_to_other_terrain_types 1
  land_percent 1
  number_of_clumps 4
  set_avoid_player_start_areas
  set_flat_terrain_only
}

<OBJECTS_GENERATION>
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 25
  temp_min_distance_group_placement 20
}
```

What I changed:
- `GRASS` to `DESERT`
- `LEAVES` to `DIRT3`
- `GRASS3` to `DIRT`
- `JUNGLE` to `PALM_DESERT`
- the light, with `color_correction CC_DESERT` (Definitive Edition only)

I left `WATER` alone. I also left the animals, for another beast may carry another amount of food. Generate it once and see whether the new colours please you.

---

### 225

> **They ask:** what is on this map??
>
> > *[Map of 3,865 characters, whole in the lesson itself.]*

**Vitruvius:** So stands the land, as the script orders it.

- **Woods:** pine forest of 13 percent in 12 clumps
- **In the town:** one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
- **Near home:** 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
- **Out in the field:** 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
- **Beasts and the rest:** 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin, more on larger maps; 25 shore fish, more on larger maps; 16 snapper, each apart, more on larger maps

There is gold beyond the home mines, so whoever holds the open ground may outlast the other. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 18 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

What the script cannot tell: whether you can wall easily, or how far the first trees really stand. The game grows those anew each time.

---

### 226

> **They ask:** same map but snow everywhere pls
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
> }
>
> create_land {
>   terrain_type WATER
>   land_percent 10
>   left_border 60
>   top_border 60
>   base_size 5
>   border_fuzziness 15
>   clumping_factor 10
> }
>
> create_land {
>   terrain_type WATER
>   land_percent 10
>   right_border 60
>   bottom_border 60
>   base_size 5
>   border_fuzziness 15
>   clumping_factor 10
> }
>
> <ELEVATION_GENERATION>
> create_elevation 5 {
>   base_terrain GRASS
>   number_of_clumps 14
>   number_of_tiles 2000
>   set_scale_by_groups
>   set_scale_by_size
> }
>
> <TERRAIN_GENERATION>
> create_terrain PINE_FOREST {
>   land_percent 13
>   number_of_clumps 7
>   clumping_factor 25
>   spacing_to_other_terrain_types 5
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
> ```

**Vitruvius:** Hiems venit: winter has come. Only names have changed; every number stands as it stood.

```rms
<LAND_GENERATION>
base_terrain SNOW
create_player_lands {
  terrain_type SNOW
  land_percent 30
  right_border 4
  left_border 4
  top_border 4
  bottom_border 4
  base_size 15
  border_fuzziness 15
  clumping_factor 15
}

create_land {
  terrain_type WATER
  land_percent 10
  left_border 60
  top_border 60
  base_size 5
  border_fuzziness 15
  clumping_factor 10
}

create_land {
  terrain_type WATER
  land_percent 10
  right_border 60
  bottom_border 60
  base_size 5
  border_fuzziness 15
  clumping_factor 10
}

<ELEVATION_GENERATION>
create_elevation 5 {
  base_terrain SNOW
  number_of_clumps 14
  number_of_tiles 2000
  set_scale_by_groups
  set_scale_by_size
}

<TERRAIN_GENERATION>
color_correction CC_WINTER
create_terrain SNOW_FOREST {
  land_percent 13
  number_of_clumps 7
  clumping_factor 25
  spacing_to_other_terrain_types 5
  set_avoid_player_start_areas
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
- `GRASS` to `SNOW`
- `PINE_FOREST` to `SNOW_FOREST`
- the light, with `color_correction CC_WINTER` (Definitive Edition only)

I left `WATER` alone. Generate it once and see whether the new colours please you.

---

### 227

> **They ask:** Half of my map is missing since I edited this.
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

**Vitruvius:** The block `create_object BOAR`, which opens on line 20, is never closed: its `}` is missing. From there on the script no longer says what you meant.

This piece mended, and the rest can stay as it is:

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

### 228

> **They ask:** I want the gold on the road, but there is none.
>
> ```rms
> <CONNECTION_GENERATION>
> create_connect_teams_lands {
>   replace_terrain WATER SHALLOW
>   replace_terrain MED_WATER SHALLOW
>   terrain_cost WATER 10
>   terrain_cost MED_WATER 100
>   terrain_size SHALLOW 2 0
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
>   number_of_objects 1
>   number_of_groups 4
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 2
>   max_distance_to_players 4
> }
> create_object FORAGE {
>   number_of_objects 6
>   number_of_groups 1
>   set_gaia_object_only
>   set_place_for_every_player
>   set_tight_grouping
>   terrain_to_place_on GRASS2
>   min_distance_to_players 8
>   max_distance_to_players 12
>   max_distance_to_other_zones 3
>   min_distance_group_placement 3
> }
> create_object BOAR {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 15
>   max_distance_to_players 20
> }
> create_object SHEEP {
>   number_of_objects 2
>   number_of_groups 2
>   group_placement_radius 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 20
>   terrain_to_place_on GRASS2
> }
> create_object GOLD {
>   number_of_objects 5
>   number_of_groups 1
>   set_gaia_object_only
>   set_place_for_every_player
>   set_tight_grouping
>   terrain_to_place_on ROAD
>   min_distance_to_players 9
>   max_distance_to_players 15
>   max_distance_to_other_zones 8
>   min_distance_group_placement 7
> }
> create_object STONE {
>   number_of_objects 5
>   number_of_groups 1
>   set_gaia_object_only
>   set_place_for_every_player
>   set_tight_grouping
>   terrain_to_place_on GRASS2
>   min_distance_to_players 9
>   max_distance_to_players 18
>   max_distance_to_other_zones 6
>   min_distance_group_placement 7
> }
> create_object DEER {
>   number_of_objects 4
>   number_of_groups 1
>   set_gaia_object_only
>   set_place_for_every_player
>   set_tight_grouping
>   min_distance_to_players 18
>   max_distance_to_players 25
> }
> ```

**Vitruvius:** `create_object GOLD` asks for `terrain_to_place_on ROAD`, and resources cannot stand on a road. So the game finds no place and lays nothing. I put it on `GRASS2`. If you want it beside a road, lay the road through that ground.

So it should stand:

```rms
create_object GOLD {
  number_of_objects 5
  number_of_groups 1
  set_gaia_object_only
  set_place_for_every_player
  set_tight_grouping
  terrain_to_place_on GRASS2
  min_distance_to_players 9
  max_distance_to_players 15
  max_distance_to_other_zones 8
  min_distance_group_placement 7
}
```

Only the game can confirm it, so generate the map two or three times.

---

### 229

> **They ask:** why does this not work
>
> ```rms
> <OBJECTS_GENERATION>
> create_object RELIC {
>   number_of_objects 5
>   min_distance_to_players 25
>   temp_min_distance_group_placement 20
> }
> create_object STONE {
>   number_of_groups 2
>   number_of_objects 4
>   group_variance 1
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 40
>   min_distance_group_placement 24
> }
> create_object GOLD {
>   number_of_groups 3
>   number_of_objects 3
>   group_variance 1
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 40
>   min_distance_group_placement 24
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
>   max_distance_to_other_znes 7
> }
> create_object SHORE_FISH {
>   number_of_objects 25
>   set_scaling_to_map_size
>   min_distance_group_placement 5
>   set_gaia_object_only
> }
> ```

**Vitruvius:** On line 52 stands `max_distance_to_other_znes`, which is no command. The name is `max_distance_to_other_zones`. The game gives no warning: it passes over words that it does not know, and the setting is lost.

This piece mended, and the rest can stay as it is:

```rms
create_object MARLIN1 {
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 10
  max_distance_to_other_zones 7
}
```

Try it in the game before you trust it; I can only read.

---

### 230

> **They ask:** What does this map give each player? No code please.
>
> > *[Map of 3,766 characters, whole in the lesson itself.]*

**Vitruvius:** Here is what the script lays down.

- **The land:** water everywhere; one grass 3 land of 12 percent for each player
- **Woods:** palm desert of 4 percent in 15 clumps on grass 3, jungle of 7 percent in 15 clumps on grass
- **In the town:** one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
- **Near home:** 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 4 gold for each player, 12 to 18 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town
- **Out in the field:** 5 relics, at least 25 tiles from the towns; 5 groups of 5 gold on grass 2, at least 30 tiles from the towns; 4 groups of 5 stone on grass 2, at least 30 tiles from the towns
- **Beasts and the rest:** 3 hawks; 3 macaw; 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin, more on larger maps

There is gold beyond the home mines, so whoever holds the open ground may outlast the other. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 18 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

How it plays, I cannot read here. Generate it a few times and walk round it.

---

### 231

> **They ask:** 4 players. How many sheep in all?
>
> ```rms
> <OBJECTS_GENERATION>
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
> create_object SHEEP {
>   number_of_objects 2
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
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 16
>   max_distance_to_players 22
> }
> ```

**Vitruvius:** **16 sheep** with 4 players, if the game finds room for all of them.

- 2 in each of 2 groups, for each of 4 players: 2 × 2 × 4 = 16

---

### 232

> **They ask:** My sheep never appears. The script looks right to me.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain PINE_FOREST {
>   base_terrain DIRT2
>   land_percent 5
>   number_of_clumps 12
>   set_scale_by_groups
>   set_avoid_player_start_areas
> }
> create_terrain FOREST {
>   base_terrain GRASS
>   land_percent 10
>   number_of_clumps 32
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
>   max_distance_to_players 14
> }
> create_object FORAGE {
>   number_of_objects 6
>   set_tight_grouping
>   group_placement_radius 4
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 12
> }
> create_object BOAR {
>   number_of_objects 2
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 16
>   max_distance_to_players 22
> }
> create_object DEER {
>   number_of_objects 4
>   set_place_for_every_player
>   set_gaia_object_only
>   set_loose_grouping
>   min_distance_to_players 18
>   max_distance_to_players 24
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
> create_object RELIC {
>   number_of_objects 5
>   min_distance_to_players 25
>   temp_min_distance_group_placement 20
> }
> ```

**Vitruvius:** Look at `create_object SHEEP`: `min_distance_to_players 30` is larger than `max_distance_to_players 14`. No tile lies both beyond 30 and within 14, so nothing is placed. The two numbers have changed places.

The mended piece:

```rms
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

Only the game can confirm it, so generate the map two or three times.

---

### 233

> **They ask:** Jungle version of this?
>
> ```rms
> <LAND_GENERATION>
> base_terrain WATER
> create_player_lands {
>   terrain_type GRASS3
>   land_percent 30
>   base_size 16
> }
>
> <TERRAIN_GENERATION>
> create_terrain BAMBOO {
>   base_terrain GRASS3
>   spacing_to_other_terrain_types 5
>   land_percent 6
>   number_of_clumps 20
>   set_avoid_player_start_areas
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
> ```

**Vitruvius:** The jungle has closed over it. Only names have changed; every number stands as it stood.

```rms
<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  terrain_type DLC_JUNGLEGRASS
  land_percent 30
  base_size 16
}

<TERRAIN_GENERATION>
color_correction CC_JUNGLE
create_terrain JUNGLE {
  base_terrain DLC_JUNGLEGRASS
  spacing_to_other_terrain_types 5
  land_percent 6
  number_of_clumps 20
  set_avoid_player_start_areas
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
```

What I changed:
- `GRASS3` to `DLC_JUNGLEGRASS`
- `BAMBOO` to `JUNGLE`
- the light, with `color_correction CC_JUNGLE` (Definitive Edition only)

I left `WATER` alone. I also left the animals, for another beast may carry another amount of food. Generate it once and see whether the new colours please you.

---

### 234

> **They ask:** I am casting a game on this map. Give me the facts.
>
> ```rms
> <LAND_GENERATION>
> base_terrain WATER
> create_land {
>   terrain_type GRASS3
>   land_percent 25
>   right_border 90
>   left_border 0
>   top_border 0
>   bottom_border 0
>   border_fuzziness 15
>   clumping_factor 5
> }
>
> create_land {
>   terrain_type GRASS3
>   land_percent 25
>   right_border 0
>   left_border 90
>   top_border 0
>   bottom_border 0
>   border_fuzziness 15
>   clumping_factor 5
> }
>
> create_land {
>   terrain_type WATER
>   land_percent 3
>   right_border 0
>   left_border 0
>   top_border 97
> }
>
> <TERRAIN_GENERATION>
> create_terrain FOREST {
>   land_percent 7
>   number_of_clumps 14
>   clumping_factor 25
>   spacing_to_other_terrain_types 3
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain FOREST {
>   land_percent 20
>   base_terrain GRASS3
>   clumping_factor 10
>   spacing_to_other_terrain_types 8
>   set_scale_by_groups
> }
>
> <CONNECTION_GENERATION>
> create_connect_all_players_land {
>   replace_terrain WATER SHALLOW
>   terrain_cost WATER 4
>   terrain_cost MED_WATER 2
>   terrain_size WATER 3 1
>   terrain_size MED_WATER 1 1
>   terrain_cost GRASS 2
>   terrain_cost FOREST 7
>   terrain_cost BEACH 4
>   terrain_size GRASS 0 0
>   terrain_size FOREST 0 0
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
> create_object RELIC {
>   number_of_objects 5
>   min_distance_to_players 25
>   temp_min_distance_group_placement 20
> }
> ```

**Vitruvius:** I have read it from top to bottom. This is what your players will meet.

- **The land:** water everywhere; a grass 3 land of 25 percent; another grass 3 land of 25 percent; a water land of 3 percent
- **Woods:** forest of 7 percent in 14 clumps, forest of 20 percent in 1 clump on grass 3
- **Ways between the lands:** a way that joins all players; on it water becomes shallow
- **Near home:** 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
- **Out in the field:** 4 gold for each player, 25 to 35 tiles from the town; 5 relics, at least 25 tiles from the towns

There is gold beyond the home mines, so whoever holds the open ground may outlast the other. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 18 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

The shapes of woods and lands are left to chance, so for chokepoints and walls you must look at the map itself.

---

### 235

> **They ask:** Give this an autumn look, please.
>
> ```rms
> <LAND_GENERATION>
> base_terrain WATER
> create_player_lands {
>   terrain_type GRASS3
>   land_percent 95
>   set_zone_randomly
>   base_size 13
>   other_zone_avoidance_distance 6
> }
>
> <ELEVATION_GENERATION>
> create_elevation 4 {
>   base_terrain GRASS3
>   number_of_clumps 10
>   number_of_tiles 2000
>   set_scale_by_groups
> }
> create_elevation 7 {
>   base_terrain JUNGLE
>   number_of_clumps 7
>   number_of_tiles 4300
>   set_scale_by_groups
> }
>
> <TERRAIN_GENERATION>
> create_terrain JUNGLE {
>   base_terrain GRASS3
>   spacing_to_other_terrain_types 5
>   land_percent 30
>   number_of_clumps 30
>   set_avoid_player_start_areas
> }
> create_terrain JUNGLE {
>   base_terrain GRASS3
>   spacing_to_other_terrain_types 5
>   land_percent 1
>   number_of_clumps 20
>   set_avoid_player_start_areas
> }
> create_terrain GRASS3 {
>   base_terrain JUNGLE
>   spacing_to_other_terrain_types 1
>   land_percent 7
>   number_of_clumps 19
>   set_avoid_player_start_areas
> }
> create_terrain GRASS3 {
>   base_terrain WATER
>   spacing_to_other_terrain_types 1
>   land_percent 3
>   number_of_clumps 10
>   set_avoid_player_start_areas
> }
> create_terrain LEAVES {
>   base_terrain GRASS3
>   spacing_to_other_terrain_types 1
>   land_percent 3
>   number_of_clumps 26
> }
> create_terrain LEAVES {
>   base_terrain GRASS3
>   spacing_to_other_terrain_types 1
>   land_percent 1
>   number_of_clumps 40
> }
> create_terrain GRASS {
>   base_terrain GRASS3
>   number_of_clumps 24
>   spacing_to_other_terrain_types 1
>   land_percent 2
>   set_scale_by_size
> }
>
> <OBJECTS_GENERATION>
> create_object RELIC {
>   number_of_objects 5
>   min_distance_to_players 25
>   temp_min_distance_group_placement 20
> }
> ```

**Vitruvius:** The leaves have turned. Only names have changed; every number stands as it stood.

```rms
<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  terrain_type LEAVES
  land_percent 95
  set_zone_randomly
  base_size 13
  other_zone_avoidance_distance 6
}

<ELEVATION_GENERATION>
create_elevation 4 {
  base_terrain LEAVES
  number_of_clumps 10
  number_of_tiles 2000
  set_scale_by_groups
}
create_elevation 7 {
  base_terrain DLC_FORESTAUTUMN
  number_of_clumps 7
  number_of_tiles 4300
  set_scale_by_groups
}

<TERRAIN_GENERATION>
color_correction CC_AUTUMN
create_terrain DLC_FORESTAUTUMN {
  base_terrain LEAVES
  spacing_to_other_terrain_types 5
  land_percent 30
  number_of_clumps 30
  set_avoid_player_start_areas
}
create_terrain DLC_FORESTAUTUMN {
  base_terrain LEAVES
  spacing_to_other_terrain_types 5
  land_percent 1
  number_of_clumps 20
  set_avoid_player_start_areas
}
create_terrain LEAVES {
  base_terrain DLC_FORESTAUTUMN
  spacing_to_other_terrain_types 1
  land_percent 7
  number_of_clumps 19
  set_avoid_player_start_areas
}
create_terrain LEAVES {
  base_terrain WATER
  spacing_to_other_terrain_types 1
  land_percent 3
  number_of_clumps 10
  set_avoid_player_start_areas
}
create_terrain GRASS3 {
  base_terrain LEAVES
  spacing_to_other_terrain_types 1
  land_percent 3
  number_of_clumps 26
}
create_terrain GRASS3 {
  base_terrain LEAVES
  spacing_to_other_terrain_types 1
  land_percent 1
  number_of_clumps 40
}
create_terrain DIRT {
  base_terrain LEAVES
  number_of_clumps 24
  spacing_to_other_terrain_types 1
  land_percent 2
  set_scale_by_size
}

<OBJECTS_GENERATION>
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 25
  temp_min_distance_group_placement 20
}
```

What I changed:
- `GRASS3` to `LEAVES`
- `LEAVES` to `GRASS3`
- `GRASS` to `DIRT`
- `JUNGLE` to `DLC_FORESTAUTUMN`
- the light, with `color_correction CC_AUTUMN` (Definitive Edition only)

I left `WATER` alone. Generate it once and see whether the new colours please you.

---

[Next page](doctor_v1_11.md)
