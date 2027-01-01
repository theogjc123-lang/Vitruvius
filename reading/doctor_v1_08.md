# The map doctor: mended, explained, counted, and given a new look, page 8 of 19

### 160

> **They ask:** same thing but tropical
>
> ```rms
> <LAND_GENERATION>
> base_terrain WATER
> create_land {
>   terrain_type GRASS
>   land_percent 4
>   base_size 3
>   left_border 42
>   right_border 42
>   top_border 42
>   bottom_border 42
>   border_fuzziness 15
>   clumping_factor 15
>   land_id 100
> }
>
> <TERRAIN_GENERATION>
> create_terrain PINE_FOREST {
>   land_percent 16
>   number_of_clumps 11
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
>   number_of_objects 7
>   number_of_groups 1
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_group_placement 7
>   max_distance_to_other_zones 3
>   place_on_specific_land_id 100
> }
> create_object GOLD {
>   number_of_objects 5
>   number_of_groups 2
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_group_placement 7
>   max_distance_to_other_zones 3
>   place_on_specific_land_id 100
> }
> create_object STONE {
>   number_of_objects 5
>   number_of_groups 1
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_group_placement 7
>   max_distance_to_other_zones 3
>   place_on_specific_land_id 100
> }
> create_object MACAW {
>   number_of_objects 4
> }
> create_object WOLF {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_group_placement 12
>   min_distance_to_players 30
>   max_distance_to_players 40
> }
> create_object WOLF {
>   number_of_groups 2
>   set_loose_grouping
>   number_of_objects 1
>   set_scaling_to_map_size
>   set_gaia_object_only
>   min_distance_group_placement 12
>   min_distance_to_players 40
>   max_distance_to_players 120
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
> create_object DORADO {
>   number_of_objects 1
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>   min_distance_group_placement 4
> }
> ```

**Vitruvius:** The jungle has closed over it. Only names have changed; every number stands as it stood.

```rms
<LAND_GENERATION>
base_terrain WATER
create_land {
  terrain_type DLC_JUNGLEGRASS
  land_percent 4
  base_size 3
  left_border 42
  right_border 42
  top_border 42
  bottom_border 42
  border_fuzziness 15
  clumping_factor 15
  land_id 100
}

<TERRAIN_GENERATION>
color_correction CC_JUNGLE
create_terrain JUNGLE {
  land_percent 16
  number_of_clumps 11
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
  number_of_objects 7
  number_of_groups 1
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_group_placement 7
  max_distance_to_other_zones 3
  place_on_specific_land_id 100
}
create_object GOLD {
  number_of_objects 5
  number_of_groups 2
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_group_placement 7
  max_distance_to_other_zones 3
  place_on_specific_land_id 100
}
create_object STONE {
  number_of_objects 5
  number_of_groups 1
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_group_placement 7
  max_distance_to_other_zones 3
  place_on_specific_land_id 100
}
create_object MACAW {
  number_of_objects 4
}
create_object WOLF {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_group_placement 12
  min_distance_to_players 30
  max_distance_to_players 40
}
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
create_object JUNGLETREE {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 5
  min_distance_group_placement 2
}
create_object JUNGLETREE {
  number_of_objects 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
  min_distance_group_placement 2
}
create_object DORADO {
  number_of_objects 1
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 5
  min_distance_group_placement 4
}
```

What I changed:
- `GRASS` to `DLC_JUNGLEGRASS`
- `PINE_FOREST` to `JUNGLE`
- `PINETREE` to `JUNGLETREE`
- the light, with `color_correction CC_JUNGLE` (Definitive Edition only)

I left `WATER` alone. Generate it once and see whether the new colours please you.

---

### 161

> **They ask:** My random number is not random.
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
>   right_border 18
>   left_border 18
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
>   border_fuzziness 45
>   zone 52
>   other_zone_avoidance_distance 0
> }
>
> <OBJECTS_GENERATION>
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
>   number_of_objects rnd(1, 3)
>   number_of_groups 2
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 25
>   min_distance_group_placement 20
> }
> ```

**Vitruvius:** In `create_object RELIC` there is a space inside `rnd(1, 3)`. The game splits words at every space, so it must be written in one piece: `rnd(1,3)`.

So it should stand:

```rms
create_object RELIC {
  number_of_objects rnd(1,3)
  number_of_groups 2
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 25
  min_distance_group_placement 20
}
```

Try it in the game before you trust it; I can only read.

---

### 162

> **They ask:** What does this map give each player? No code please.
>
> > *[Map of 4,145 characters, whole in the lesson itself.]*

**Vitruvius:** A short briefing, taken from the script alone.

- **Hills:** 24 hills of up to 1 steps on dirt, more on larger maps
- **Woods:** jungle of 15 percent in 32 clumps on dirt, jungle of 5 percent in 50 clumps on water
- **In the town:** one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
- **Near home:** 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
- **Out in the field:** 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
- **Beasts and the rest:** 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin, more on larger maps; 25 shore fish, more on larger maps; 2 jungle trees for each player, 4 to 5 tiles from the town

There is gold beyond the home mines, so whoever holds the open ground may outlast the other. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 18 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

How it plays, I cannot read here. Generate it a few times and walk round it.

---

### 163

> **They ask:** Give this an autumn look, please.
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
>   land_percent 10
>   right_border 40
>   left_border 40
>   top_border 40
>   bottom_border 40
>   border_fuzziness 15
>   other_zone_avoidance_distance 9
>   clumping_factor 15
> }
>
> create_land {
>   terrain_type PALM_DESERT
>   land_percent 7
>   right_border 52
>   left_border 25
>   top_border 25
>   bottom_border 25
>   border_fuzziness 15
>   other_zone_avoidance_distance 1
>   clumping_factor 15
> }
>
> create_land {
>   terrain_type PALM_DESERT
>   land_percent 7
>   right_border 25
>   left_border 52
>   top_border 25
>   bottom_border 25
>   border_fuzziness 15
>   other_zone_avoidance_distance 1
>   clumping_factor 15
> }
>
> <TERRAIN_GENERATION>
> create_terrain DESERT {
>   base_terrain DIRT
>   spacing_to_other_terrain_types 5
>   land_percent 6
>   number_of_clumps 9
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain DESERT {
>   base_terrain DIRT
>   number_of_clumps 12
>   spacing_to_other_terrain_types 0
>   land_percent 7
>   set_scale_by_size
> }
> create_terrain DIRT3 {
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

**Vitruvius:** The leaves have turned. Only names have changed; every number stands as it stood.

```rms
<LAND_GENERATION>
base_terrain LEAVES
create_player_lands {
  terrain_type LEAVES
  land_percent 30
  base_size 14
  border_fuzziness 15
  clumping_factor 15
  other_zone_avoidance_distance 10
}

create_land {
  terrain_type WATER
  land_percent 10
  right_border 40
  left_border 40
  top_border 40
  bottom_border 40
  border_fuzziness 15
  other_zone_avoidance_distance 9
  clumping_factor 15
}

create_land {
  terrain_type DLC_FORESTAUTUMN
  land_percent 7
  right_border 52
  left_border 25
  top_border 25
  bottom_border 25
  border_fuzziness 15
  other_zone_avoidance_distance 1
  clumping_factor 15
}

create_land {
  terrain_type DLC_FORESTAUTUMN
  land_percent 7
  right_border 25
  left_border 52
  top_border 25
  bottom_border 25
  border_fuzziness 15
  other_zone_avoidance_distance 1
  clumping_factor 15
}

<TERRAIN_GENERATION>
color_correction CC_AUTUMN
create_terrain GRASS3 {
  base_terrain LEAVES
  spacing_to_other_terrain_types 5
  land_percent 6
  number_of_clumps 9
  set_avoid_player_start_areas
  set_scale_by_groups
}
create_terrain GRASS3 {
  base_terrain LEAVES
  number_of_clumps 12
  spacing_to_other_terrain_types 0
  land_percent 7
  set_scale_by_size
}
create_terrain DIRT {
  base_terrain LEAVES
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
- `DIRT` to `LEAVES`
- `DESERT` to `GRASS3`
- `DIRT3` to `DIRT`
- `PALM_DESERT` to `DLC_FORESTAUTUMN`
- the light, with `color_correction CC_AUTUMN` (Definitive Edition only)

I left `WATER` alone. Generate it once and see whether the new colours please you.

---

### 164

> **They ask:** Count the stone mines for me, we are 2.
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
>   min_distance_to_players 14
>   max_distance_to_players 30
> }
> create_object DEER {
>   number_of_objects 4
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
>   min_distance_to_players 10
>   max_distance_to_players 12
> }
> create_object GOLD {
>   number_of_objects 2
>   number_of_groups 1
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 16
>   min_distance_group_placement 5
>   max_distance_to_other_zones 7
> }
> create_object STONE {
>   number_of_objects 2
>   number_of_groups 1
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 14
>   min_distance_group_placement 5
>   max_distance_to_other_zones 7
> }
> ```

**Vitruvius:** **4 stone mines** with 2 players, if the game finds room for all of them.

- 2, for each of 2 players: 2 × 2 = 4

---

### 165

> **They ask:** 8 players. How many sheep in all?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object FORAGE {
>   number_of_objects 7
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
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   min_distance_group_placement 5
> }
> create_object SHEEP {
>   number_of_objects 4
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   min_distance_group_placement 5
> }
> create_object DEER {
>   number_of_objects 4
>   group_variance 1
>   group_placement_radius 3
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 8
>   min_distance_group_placement 4
> }
> ```

**Vitruvius:** **48 sheep** with 8 players, if the game finds room for all of them.

- 2, for each of 8 players: 2 × 8 = 16
- 4, for each of 8 players: 4 × 8 = 32

Together: 48.

---

### 166

> **They ask:** Berries for each player does not work.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain PINE_FOREST {
>   land_percent 12
>   number_of_clumps 25
>   clumping_factor 15
>   spacing_to_other_terrain_types 4
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain FOREST {
>   base_terrain BEACH
>   land_percent 3
>   number_of_clumps 60
>   clumping_factor 25
>   spacing_to_other_terrain_types 2
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> <OBJECTS_GENERATION>
> create_object FORAGE {
>   number_of_objects 6
>   group_placement_radius 3
>   set_tight_grouping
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
>   number_of_objects 1
>   number_of_groups 6
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 25
>   min_distance_group_placement 20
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

**Vitruvius:** In `create_object FORAGE` the line `set_gaia_object_only` is missing. No player can own berries, so `set_place_for_every_player` alone is not enough: the two lines go together.

The mended piece:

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

### 167

> **They ask:** 2 players. How many boars in all?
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
>   max_distance_to_other_zones 7
> }
> create_object SHEEP {
>   number_of_objects 2
>   number_of_groups 2
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 25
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
>   number_of_groups 2
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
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
> ```

**Vitruvius:** **4 boars** with 2 players, if the game finds room for all of them.

- 1 in each of 2 groups, for each of 2 players: 1 × 2 × 2 = 4

---

### 168

> **They ask:** Put this map in the jungle. Nothing else may change.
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
> create_object RELIC {
>   number_of_objects 1
>   number_of_groups 6
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 25
>   min_distance_group_placement 20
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

**Vitruvius:** The jungle has closed over it. Only names have changed; every number stands as it stood.

```rms
<LAND_GENERATION>
base_terrain DLC_JUNGLEGRASS
create_player_lands {
  terrain_type DLC_JUNGLEGRASS
  land_percent 50
  base_size 15
  border_fuzziness 20
  clumping_factor 20
  set_zone_randomly
  other_zone_avoidance_distance 5
}

create_land {
  terrain_type WATER
  land_percent 5
  border_fuzziness 10
  clumping_factor 20
  land_id 3
  left_border 35
  right_border 35
  top_border 35
  bottom_border 35
}

<TERRAIN_GENERATION>
color_correction CC_JUNGLE
create_terrain JUNGLE {
  base_terrain DLC_JUNGLEGRASS
  spacing_to_other_terrain_types 5
  land_percent 15
  number_of_clumps 100
  set_avoid_player_start_areas
  set_scale_by_groups
}

<OBJECTS_GENERATION>
create_object RELIC {
  number_of_objects 1
  number_of_groups 6
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 25
  min_distance_group_placement 20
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
- `DESERT` to `DLC_JUNGLEGRASS`
- `PINE_FOREST` to `JUNGLE`
- the light, with `color_correction CC_JUNGLE` (Definitive Edition only)

I left `WATER` alone. I also left the animals, for another beast may carry another amount of food. Generate it once and see whether the new colours please you.

---

### 169

> **They ask:** Count the gold mines for me, we are 2.
>
> ```rms
> <OBJECTS_GENERATION>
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
>   number_of_objects 1
>   number_of_groups 3
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 25
>   min_distance_group_placement 20
> }
> ```

**Vitruvius:** **22 gold mines** with 2 players, if the game finds room for all of them.

- 7, for each of 2 players: 7 × 2 = 14
- 4, for each of 2 players: 4 × 2 = 8

Together: 22.

---

### 170

> **They ask:** Explain this script to me like I have never seen one.
>
> ```rms
> <LAND_GENERATION>
> base_terrain DESERT
> create_land {
>   terrain_type DIRT3
>   land_percent 70
>   base_size 8
>   base_elevation 3
>   other_zone_avoidance_distance 14
>   bottom_border 9
>   top_border 9
>   left_border 9
>   right_border 9
> }
>
> <ELEVATION_GENERATION>
> create_elevation 5 {
>   base_terrain DIRT3
>   number_of_clumps 15
>   number_of_tiles 8000
>   set_scale_by_groups
>   set_scale_by_size
> }
> create_elevation 7 {
>   base_terrain DIRT3
>   number_of_clumps 5
>   number_of_tiles 3000
>   set_scale_by_groups
>   set_scale_by_size
> }
>
> <TERRAIN_GENERATION>
> create_terrain FOREST {
>   base_terrain DIRT3
>   land_percent 5
>   number_of_clumps 12
>   clumping_factor 25
>   spacing_to_other_terrain_types 4
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain PINE_FOREST {
>   base_terrain GRASS
>   land_percent 1
>   number_of_clumps 14
>   clumping_factor 20
>   spacing_to_other_terrain_types 2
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
>   min_distance_to_players 14
>   max_distance_to_players 25
> }
> create_object DEER {
>   number_of_objects 4
>   number_of_groups 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 11
>   max_distance_to_players 14
> }
> create_object BOAR {
>   number_of_objects 1
>   number_of_groups 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 11
>   max_distance_to_players 16
> }
> create_object RELIC {
>   terrain_to_place_on DIRT3
>   number_of_objects 5
>   temp_min_distance_group_placement 20
> }
> create_object WOLF {
>   terrain_to_place_on DIRT3
>   number_of_groups 2
>   number_of_objects 1
>   set_loose_grouping
>   set_scaling_to_map_size
>   set_gaia_object_only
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
> ```

**Vitruvius:** So stands the land, as the script orders it.

- **The land:** desert everywhere; a dirt 3 land of 70 percent, 3 steps high
- **Hills:** 15 hills of up to 5 steps on dirt 3, more on larger maps; 5 hills of up to 7 steps on dirt 3, more on larger maps
- **Woods:** forest of 5 percent in 12 clumps on dirt 3, pine forest of 1 percent in 14 clumps on grass
- **Near home:** 2 sheep for each player, 14 to 25 tiles from the town; 4 deer for each player, 11 to 14 tiles from the town; 1 boar for each player, 11 to 16 tiles from the town
- **Out in the field:** 5 relics on dirt 3
- **Beasts and the rest:** 2 wolves, each apart on dirt 3, more on larger maps; 2 pine trees for each player, 4 to 5 tiles from the town; 3 pine trees for each player, 6 to 8 tiles from the town

The relics lie outside the towns: a monastery in good time may pay.

What the script cannot tell: whether you can wall easily, or how far the first trees really stand. The game grows those anew each time.

---

### 171

> **They ask:** 8 players. How many berry bushes in all?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object DEER {
>   number_of_objects 5
>   number_of_groups 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 3
>   max_distance_to_players 10
> }
> create_object BOAR {
>   number_of_objects 1
>   number_of_groups 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 3
>   max_distance_to_players 12
> }
> create_object GOLD {
>   number_of_groups 2
>   number_of_objects 6
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 8
>   max_distance_to_players 12
>   min_distance_group_placement 1
>   max_distance_to_other_zones 7
> }
> create_object STONE {
>   number_of_groups 2
>   number_of_objects 4
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 8
>   max_distance_to_players 12
>   min_distance_group_placement 1
>   max_distance_to_other_zones 7
> }
> create_object FORAGE {
>   number_of_objects 2
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 12
>   min_distance_group_placement 6
> }
> ```

**Vitruvius:** **16 berry bushes** with 8 players, if the game finds room for all of them.

- 2, for each of 8 players: 2 × 8 = 16

---

### 172

> **They ask:** what is on this map??
>
> > *[Map of 3,578 characters, whole in the lesson itself.]*

**Vitruvius:** I have read it from top to bottom. This is what your players will meet.

- **Hills:** 15 hills of up to 3 steps on grass, more on larger maps
- **Woods:** forest of 10 percent in 25 clumps on grass
- **In the town:** one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
- **Near home:** 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
- **Out in the field:** 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town
- **Beasts and the rest:** 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin, more on larger maps; 25 shore fish, more on larger maps; 10 dorado, more on larger maps

There is gold beyond the home mines, so whoever holds the open ground may outlast the other. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 18 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

What the script cannot tell: whether you can wall easily, or how far the first trees really stand. The game grows those anew each time.

---

### 173

> **They ask:** Nothing below my note happens any more.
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
>   number_of_groups 1
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 25
>   max_distance_to_players 35
>   min_distance_group_placement 7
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
> /* changed this on Sunday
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

**Vitruvius:** The remark that begins on line 38 is never closed. Everything after `/*` is remark for the game until it meets `*/`, so the rest of your script is not read.

This piece mended, and the rest can stay as it is:

```rms
/* changed this on Sunday */
create_object HAWK {
  number_of_objects 3
}
```

Try it in the game before you trust it; I can only read.

---

### 174

> **They ask:** It loads, but it looks nothing like what I wrote.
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
> create_object HAWK {
>   number_of_objects 6
> create_object MACAW {
>   number_of_objects 6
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
>   min_distance_group_placement 12
>   min_distance_to_players 30
>   max_distance_to_players 40
> }
> create_object WOLF {
>   number_of_groups 2
>   set_loose_grouping
>   number_of_objects 1
>   set_scaling_to_map_size
>   set_gaia_object_only
>   min_distance_group_placement 12
>   min_distance_to_players 40
>   max_distance_to_players 120
> }
> ```

**Vitruvius:** The block `create_object HAWK`, which opens on line 38, is never closed: its `}` is missing. From there on the script no longer says what you meant.

Put this in its place:

```rms
create_object HAWK {
  number_of_objects 6
}
```

The checker is content with it now. Let the game have the last word.

---

### 175

> **They ask:** On some sizes half of it is gone.
>
> > *[Map of 3,200 characters, whole in the lesson itself.]*

**Vitruvius:** Line 125 opens `if GIGANTIC_MAP`, and no `endif` closes it. On every other size the game skips all that follows.

The mended piece:

```rms
if GIGANTIC_MAP
create_object STONE {
  number_of_objects 3
  number_of_groups 1
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 40
  set_scaling_to_map_size
  temp_min_distance_group_placement 25
  min_distance_group_placement 12
}
endif
```

I have read it, not played it: generate it once and look.

---

### 176

> **They ask:** One line here does nothing at all. Which?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain PALM_DESERT {
>   base_terrain DIRT
>   spacing_to_other_terrain_types 4
>   land_percent 12
>   number_of_clumps 35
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
>   set_tightg_rouping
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

**Vitruvius:** On line 43 stands `set_tightg_rouping`, which is no command. The name is `set_tight_grouping`. The game gives no warning: it passes over words that it does not know, and the setting is lost.

The mended piece:

```rms
create_object GOLD {
  number_of_groups 2
  number_of_objects 6
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 18
  min_distance_group_placement 4
  max_distance_to_other_zones 7
}
```

I have read it, not played it: generate it once and look.

---

### 177

> **They ask:** The game gives no error, but something is not obeyed.
>
> > *[Map of 3,524 characters, whole in the lesson itself.]*

**Vitruvius:** On line 121 stands `min_disatnce_group_placement`, which is no command. The name is `min_distance_group_placement`. The game gives no warning: it passes over words that it does not know, and the setting is lost.

This piece mended, and the rest can stay as it is:

```rms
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

Fiat lux. Generate it and see.

---

### 178

> **They ask:** The players get no boars near home. Why not?
>
> > *[Map of 3,947 characters, whole in the lesson itself.]*

**Vitruvius:** In `create_object BOAR` the line `set_gaia_object_only` is missing. No player can own boars, so `set_place_for_every_player` alone is not enough: the two lines go together.

So it should stand:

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

I have read it, not played it: generate it once and look.

---

### 179

> **They ask:** 2 players. How many boars in all?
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
> ```

**Vitruvius:** **4 boars** with 2 players, if the game finds room for all of them.

- 1, for each of 2 players: 1 × 2 = 2
- 1, for each of 2 players: 1 × 2 = 2

Together: 4.

---

### 180

> **They ask:** Is every line here in its right place?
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
>   min_distance_to_players 10
>   max_distance_to_players 12
>   min_distance_group_placement 6
> }
> create_object HAWK {
>   number_of_objects 3
> }
> create_object MACAW {
>   land_percent 10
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

**Vitruvius:** Line 65, `land_percent 10`, stands inside `create_object`, where it has no meaning. That word belongs inside `create_land`, `create_player_lands` or `create_terrain`. I took it out.

Put this in its place:

```rms
create_object MACAW {
  number_of_objects 3
}
```

Only the game can confirm it, so generate the map two or three times.

---

### 181

> **They ask:** same map but snow everywhere pls
>
> > *[Map of 3,020 characters, whole in the lesson itself.]*

**Vitruvius:** Hiems venit: winter has come. Only names have changed; every number stands as it stood.

> *[Map of 3,063 characters, whole in the lesson itself.]*

What I changed:
- `GRASS` to `SNOW`
- `FOREST` to `SNOW_FOREST`
- `PINETREE` to `SNOWPINETREE`
- `OAKTREE` to `SNOWPINETREE`
- the light, with `color_correction CC_WINTER` (Definitive Edition only)

I left `DEEP_WATER`, `MED_WATER` and `WATER` alone. Generate it once and see whether the new colours please you.

---

### 182

> **They ask:** I get the wrong terrain in one place.
>
> ```rms
> <LAND_GENERATION>
> base_terrain DESERT
> create_player_lands {
>   terrain_type DESET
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
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 18
>   min_distance_group_placement 7
>   max_distance_to_other_zones 7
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

**Vitruvius:** On line 4 the ground is called `DESET`. There is no such terrain; the name is `DESERT`. The game does not complain about a name it does not know. It passes over it, or uses the last name that it did know, so the map looks wrong without an error.

Put this in its place:

```rms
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
```

Only the game can confirm it, so generate the map two or three times.

---

### 183

> **They ask:** Berries for each player does not work.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object TOWN_CENTER {
>   set_place_for_every_player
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
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 9
>   max_distance_to_players 11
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
> }
> create_object STONE {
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
>   number_of_objects 2
>   number_of_groups 2
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 30
> }
> create_object FORAGE {
>   number_of_objects 6
>   set_tight_grouping
>   group_placement_radius 4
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
> create_object RELIC {
>   number_of_objects 5
>   min_distance_to_players 25
>   set_gaia_object_only
>   temp_min_distance_group_placement 25
> }
> ```

**Vitruvius:** In `create_object FORAGE` the line `set_gaia_object_only` is missing. No player can own berries, so `set_place_for_every_player` alone is not enough: the two lines go together.

Put this in its place:

```rms
create_object FORAGE {
  number_of_objects 6
  set_tight_grouping
  group_placement_radius 4
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 12
}
```

Fiat lux. Generate it and see.

---

### 184

> **They ask:** same thing but tropical
>
> ```rms
> <LAND_GENERATION>
> base_terrain WATER
> create_player_lands {
>   terrain_type SNOW
>   land_percent 45
>   base_size 12
>   border_fuzziness 15
>   left_border 9
>   right_border 7
>   top_border 9
>   bottom_border 7
>   set_zone_by_team
>   other_zone_avoidance_distance 22
> }
>
> <TERRAIN_GENERATION>
> create_terrain SNOW_FOREST {
>   base_terrain SNOW
>   spacing_to_other_terrain_types 5
>   land_percent 8
>   number_of_clumps 8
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
  land_percent 45
  base_size 12
  border_fuzziness 15
  left_border 9
  right_border 7
  top_border 9
  bottom_border 7
  set_zone_by_team
  other_zone_avoidance_distance 22
}

<TERRAIN_GENERATION>
color_correction CC_JUNGLE
create_terrain JUNGLE {
  base_terrain DLC_JUNGLEGRASS
  spacing_to_other_terrain_types 5
  land_percent 8
  number_of_clumps 8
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
- `SNOW` to `DLC_JUNGLEGRASS`
- `SNOW_FOREST` to `JUNGLE`
- the light, with `color_correction CC_JUNGLE` (Definitive Edition only)

I left `DEEP_WATER`, `MED_WATER` and `WATER` alone. I also left the animals, for another beast may carry another amount of food. Generate it once and see whether the new colours please you.

---

[Next page](doctor_v1_09.md)
