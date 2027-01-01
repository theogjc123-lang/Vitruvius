# The map doctor: mended, explained, counted, and given a new look, page 7 of 15

### 154

> **They ask:** I see no gold on my map, and nobody tells me why.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object GOLD {
>   number_of_objects 7
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 16
>   max_distance_to_players 12
>   min_distance_group_placement 7
>   max_distance_to_other_zones 7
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
> create_object RELIC {
>   number_of_objects 5
>   min_distance_to_players 25
>   temp_min_distance_group_placement 20
>   terrain_to_place_on GRASS
> }
> create_object HAWK {
>   number_of_objects 4
> }
> create_object MACAW {
>   number_of_objects 4
> }
> create_object JAGUAR {
>   number_of_objects 2
>   set_scaling_to_player_number
>   set_gaia_object_only
>   min_distance_to_players 30
>   max_distance_to_players 40
> }
> create_object PALM_FOREST_TREE {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 4
>   max_distance_to_players 5
>   min_distance_group_placement 2
> }
> create_object PALM_FOREST_TREE {
>   number_of_objects 3
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 8
>   min_distance_group_placement 2
> }
> create_object SNAPPER {
>   number_of_objects 100
>   set_gaia_object_only
>   temp_min_distance_group_placement 15
>   set_scaling_to_map_size
> }
> ```

**Vitruvius:** Look at `create_object GOLD`: `min_distance_to_players 16` is larger than `max_distance_to_players 12`. No tile lies both beyond 16 and within 12, so nothing is placed. The two numbers have changed places.

So it should stand:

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
```

The checker is content with it now. Let the game have the last word.

---

### 155

> **They ask:** what is on this map??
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

**Vitruvius:** A short briefing, taken from the script alone.

- **Woods:** jungle of 6 percent in 12 clumps on grass, jungle of 3 percent in 10 clumps on grass 3
- **In the town:** one Town Center; the usual villagers, 6 to 7 tiles from the town; one scout, 8 to 9 tiles from the town; 4 turkeys for each player on grass 2, 6 to 7 tiles from the town
- **Near home:** 3 deer for each player on grass 2, 11 to 13 tiles from the town; 3 deer for each player on grass 2, 15 to 18 tiles from the town; 6 berries for each player on grass 2, 9 to 11 tiles from the town; 2 stone for each player on grass 2, 12 to 14 tiles from the town; 2 stone for each player on grass 2, 15 to 18 tiles from the town
- **Out in the field:** 5 relics on grass, at least 20 tiles from the towns
- **Beasts and the rest:** 2 jungle trees for each player, 4 to 5 tiles from the town; 3 jungle trees for each player, 6 to 8 tiles from the town

The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 18 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

What the script cannot tell: whether you can wall easily, or how far the first trees really stand. The game grows those anew each time.

---

### 156

> **They ask:** My random number is not random.
>
> ```rms
> <LAND_GENERATION>
> base_terrain GRASS
> create_player_lands {
>   land_percent 1
>   top_border 5
>   bottom_border 5
>   right_border 5
>   left_border 5
>   terrain_type GRASS
>   base_size 9
> }
>
> <TERRAIN_GENERATION>
> create_terrain WATER {
>   base_terrain BEACH
>   land_percent 1
>   number_of_clumps 24
>   set_scale_by_groups
> }
> create_terrain DIRT {
>   base_terrain GRASS
>   land_percent 10
>   number_of_clumps 24
>   set_scale_by_groups
> }
>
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
>   number_of_objects rnd(5, 8)
>   set_tight_grouping
>   group_placement_radius 4
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 12
> }
> create_object RELIC {
>   number_of_objects 5
>   min_distance_to_players 25
>   set_gaia_object_only
>   temp_min_distance_group_placement 25
> }
> ```

**Vitruvius:** In `create_object FORAGE` there is a space inside `rnd(5, 8)`. The game splits words at every space, so it must be written in one piece: `rnd(5,8)`.

So it should stand:

```rms
create_object FORAGE {
  number_of_objects rnd(5,8)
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

### 157

> **They ask:** My random number is not random.
>
> ```rms
> <ELEVATION_GENERATION>
> create_elevation 2 {
>   base_terrain GRASS
>   number_of_tiles 1000000
>   number_of_clumps 100
> }
>
> <TERRAIN_GENERATION>
> create_terrain PALM_DESERT {
>   base_terrain GRASS
>   land_percent 11
>   number_of_clumps 14
>   set_avoid_player_start_areas
>   set_scale_by_groups
>   spacing_to_other_terrain_types 3
> }
> create_terrain WATER {
>   base_terrain DESERT
>   land_percent 2
>   number_of_clumps 80
>   spacing_to_other_terrain_types 2
> }
>
> <OBJECTS_GENERATION>
> create_object GOLD {
>   number_of_objects 7
>   number_of_groups 2
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 13
>   max_distance_to_players 16
>   min_distance_group_placement 7
>   max_distance_to_other_zones 7
>   terrain_to_place_on GRASS
> }
> create_object STONE {
>   number_of_objects 5
>   number_of_groups 2
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 18
>   min_distance_group_placement 7
>   max_distance_to_other_zones 7
>   terrain_to_place_on GRASS
> }
> create_object SHEEP {
>   number_of_objects 2
>   number_of_groups 2
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 24
>   terrain_to_place_on GRASS
> }
> create_object BOAR {
>   number_of_objects 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 15
>   max_distance_to_players 19
> }
> create_object BOAR {
>   number_of_objects rnd(1, 3)
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 15
>   max_distance_to_players 19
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
>   terrain_to_place_on GRASS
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
>   terrain_to_place_on GRASS
> }
> create_object RELIC {
>   number_of_objects 8
>   min_distance_to_players 25
>   min_distance_group_placement 5
>   temp_min_distance_group_placement 30
>   terrain_to_place_on DESERT
> }
> ```

**Vitruvius:** In `create_object BOAR` there is a space inside `rnd(1, 3)`. The game splits words at every space, so it must be written in one piece: `rnd(1,3)`.

This piece mended, and the rest can stay as it is:

```rms
create_object BOAR {
  number_of_objects rnd(1,3)
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 15
  max_distance_to_players 19
}
```

The checker is content with it now. Let the game have the last word.

---

### 158

> **They ask:** I am casting a game on this map. Give me the facts.
>
> > *[Map of 3,153 characters, whole in the lesson itself.]*

**Vitruvius:** I have read it from top to bottom. This is what your players will meet.

- **Hills:** 15 hills of up to 3 steps on grass, more on larger maps
- **Woods:** forest of 7 percent in 14 clumps on grass
- **Near home:** 2 groups of 2 sheep for each player, 14 to 21 tiles from the town; 4 deer for each player, 16 to 19 tiles from the town; 1 boar for each player, 14 to 17 tiles from the town; 5 berries for each player, 10 to 12 tiles from the town; 2 groups of 7 gold for each player, 12 to 16 tiles from the town; 5 stone in each of 2 groups for each player, 14 to 18 tiles from the town
- **Out in the field:** 5 relics, at least 25 tiles from the towns; 2 groups of 3 gold, more on larger maps, at least 36 tiles from the towns; 3 stone, more on larger maps, at least 36 tiles from the towns
- **Beasts and the rest:** 2 pine trees for each player, 4 to 5 tiles from the town; 3 pine trees for each player, 6 to 8 tiles from the town; 25 shore fish, more on larger maps; 20 salmon on med water, more on larger maps

There is gold beyond the home mines, so whoever holds the open ground may outlast the other. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 18 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

How it plays, I cannot read here. Generate it a few times and walk round it.

---

### 159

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
>   number_of_objects 5
>   number_of_groups 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 22
> }
> create_object BOAR {
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 22
> }
> create_object FORAGE {
>   number_of_objects 10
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
>   number_of_objects 4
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

**Vitruvius:** **6 stone mines** with 6 players, if the game finds room for all of them.

- 1, for each of 6 players: 1 × 6 = 6

---

### 160

> **They ask:** 6 players. How many sheep in all?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object GOLD {
>   number_of_objects 7
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 14
>   min_distance_group_placement 7
>   max_distance_to_other_zones 7
> }
> create_object GOLD {
>   number_of_objects 5
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 20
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
>   max_distance_to_players 20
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
> ```

**Vitruvius:** **24 sheep** with 6 players, if the game finds room for all of them.

- 2 in each of 2 groups, for each of 6 players: 2 × 2 × 6 = 24

---

### 161

> **They ask:** Can you reskin this to savannah?
>
> ```rms
> <LAND_GENERATION>
> base_terrain DIRT
> create_player_lands {
>   terrain_type DESERT
>   land_percent 5
>   base_size 15
>   border_fuzziness 20
>   clumping_factor 25
>   other_zone_avoidance_distance 5
> }
>
> <TERRAIN_GENERATION>
> create_terrain FOREST {
>   base_terrain DIRT
>   spacing_to_other_terrain_types 5
>   land_percent 20
>   number_of_clumps 10
>   clumping_factor 25
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain PALM_DESERT {
>   base_terrain DESERT
>   spacing_to_other_terrain_types 3
>   land_percent 1
>   number_of_clumps 16
>   clumping_factor 25
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain DIRT3 {
>   base_terrain DIRT
>   spacing_to_other_terrain_types 3
>   land_percent 10
>   number_of_clumps 5
>   clumping_factor 25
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
>   number_of_objects 1
>   number_of_groups 2
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 25
>   min_distance_group_placement 20
> }
> ```

**Vitruvius:** Dry grass and acacias, and the same bones. Only names have changed; every number stands as it stood.

```rms
<LAND_GENERATION>
base_terrain DLC_SAVANNAH
create_player_lands {
  terrain_type DLC_DRYGRASS
  land_percent 5
  base_size 15
  border_fuzziness 20
  clumping_factor 25
  other_zone_avoidance_distance 5
}

<TERRAIN_GENERATION>
color_correction CC_SAVANNAH
create_terrain DLC_ACACIAFOREST {
  base_terrain DLC_SAVANNAH
  spacing_to_other_terrain_types 5
  land_percent 20
  number_of_clumps 10
  clumping_factor 25
  set_avoid_player_start_areas
  set_scale_by_groups
}
create_terrain DLC_ACACIAFOREST {
  base_terrain DLC_DRYGRASS
  spacing_to_other_terrain_types 3
  land_percent 1
  number_of_clumps 16
  clumping_factor 25
  set_avoid_player_start_areas
  set_scale_by_groups
}
create_terrain DIRT3 {
  base_terrain DLC_SAVANNAH
  spacing_to_other_terrain_types 3
  land_percent 10
  number_of_clumps 5
  clumping_factor 25
  set_avoid_player_start_areas
  set_scale_by_groups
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
  number_of_objects 1
  number_of_groups 2
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 25
  min_distance_group_placement 20
}
```

What I changed:
- `DIRT` to `DLC_SAVANNAH`
- `DESERT` to `DLC_DRYGRASS`
- `FOREST` to `DLC_ACACIAFOREST`
- `PALM_DESERT` to `DLC_ACACIAFOREST`
- the light, with `color_correction CC_SAVANNAH` (Definitive Edition only)

Generate it once and see whether the new colours please you.

---

### 162

> **They ask:** Is every line here in its right place?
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
>   land_percent 10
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

**Vitruvius:** Line 35, `land_percent 10`, stands inside `create_object`, where it has no meaning. That word belongs inside `create_land`, `create_player_lands` or `create_terrain`. I took it out.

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

### 163

> **They ask:** My map is suddenly empty after one point.
>
> > *[Map of 3,075 characters, whole in the lesson itself.]*

**Vitruvius:** The remark that begins on line 106 is never closed. Everything after `/*` is remark for the game until it meets `*/`, so the rest of your script is not read.

Put this in its place:

```rms
/* looks better so */
create_object WOLF {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_group_placement 12
  min_distance_to_players 30
  max_distance_to_players 40
}
```

Fiat lux. Generate it and see.

---

### 164

> **They ask:** My random number is not random.
>
> ```rms
> <LAND_GENERATION>
> base_terrain WATER
> create_player_lands {
>   terrain_type DESERT
>   land_percent 35
>   base_size 14
>   bottom_border 3
>   top_border 3
>   left_border 3
>   right_border 3
>   border_fuzziness 10
>   other_zone_avoidance_distance 15
> }
>
> create_land {
>   terrain_type GRASS
>   number_of_tiles 400
>   border_fuzziness 7
>   right_border 30
>   top_border 30
>   bottom_border 30
>   left_border 30
>   other_zone_avoidance_distance 9
> }
>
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
>   number_of_objects rnd(1, 3)
>   number_of_groups 6
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 25
>   min_distance_group_placement 20
> }
> ```

**Vitruvius:** In `create_object RELIC` there is a space inside `rnd(1, 3)`. The game splits words at every space, so it must be written in one piece: `rnd(1,3)`.

Put this in its place:

```rms
create_object RELIC {
  number_of_objects rnd(1,3)
  number_of_groups 6
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 25
  min_distance_group_placement 20
}
```

I have read it, not played it: generate it once and look.

---

### 165

> **They ask:** Gold for each player does not work.
>
> ```rms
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
>   set_place_for_every_player
>   min_distance_to_players 25
>   max_distance_to_players 35
>   min_distance_group_placement 7
>   max_distance_to_other_zones 7
> }
> create_object HAWK {
>   number_of_objects 6
> }
> create_object OAKTREE {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 4
>   max_distance_to_players 5
>   min_distance_group_placement 2
> }
> create_object OAKTREE {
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
> create_object DORADO {
>   number_of_objects 16
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>   min_distance_group_placement 4
> }
> ```

**Vitruvius:** In `create_object GOLD` the line `set_gaia_object_only` is missing. No player can own gold, so `set_place_for_every_player` alone is not enough: the two lines go together.

This piece mended, and the rest can stay as it is:

```rms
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

I have read it, not played it: generate it once and look.

---

### 166

> **They ask:** I only added a comment, and now the rest is gone!
>
> ```rms
> <LAND_GENERATION>
> base_terrain GRASS3
> create_player_lands {
>   terrain_type GRASS2
>   land_percent 10
>   top_border 8
>   bottom_border 8
>   left_border 8
>   right_border 8
>   base_size 12
> }
>
> <TERRAIN_GENERATION>
> /* changed this on Sunday
> create_terrain GRASS3 {
>   base_terrain DIRT3
>   number_of_clumps 80
>   spacing_to_other_terrain_types 0
>   land_percent 5
>   set_scale_by_size
> }
>
> <OBJECTS_GENERATION>
> create_object GOLD {
>   number_of_groups 4
>   number_of_objects 4
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 26
>   min_distance_group_placement 10
> }
> create_object STONE {
>   number_of_groups 4
>   number_of_objects 4
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 26
>   min_distance_group_placement 10
> }
> create_object RELIC {
>   number_of_objects 1
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 2
>   max_distance_to_players 4
> }
> create_object YURT5 {
>   number_of_objects 1
>   set_loose_grouping
>   set_place_for_every_player
>   min_distance_to_players 4
>   max_distance_to_players 9
> }
> create_object YURT3 {
>   number_of_objects 1
>   set_loose_grouping
>   set_place_for_every_player
>   min_distance_to_players 4
>   max_distance_to_players 9
> }
> create_object YURT {
>   number_of_objects 1
>   set_loose_grouping
>   set_place_for_every_player
>   min_distance_to_players 4
>   max_distance_to_players 9
> }
> create_object OAKTREE {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 4
>   max_distance_to_players 9
>   min_distance_group_placement 2
> }
> create_object PINETREE {
>   number_of_objects 3
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 5
>   max_distance_to_players 11
>   min_distance_group_placement 2
> }
> create_object HAWK {
>   number_of_objects 4
>   set_scaling_to_map_size
> }
> ```

**Vitruvius:** The remark that begins on line 14 is never closed. Everything after `/*` is remark for the game until it meets `*/`, so the rest of your script is not read.

Put this in its place:

```rms
/* changed this on Sunday */
create_terrain GRASS3 {
  base_terrain DIRT3
  number_of_clumps 80
  spacing_to_other_terrain_types 0
  land_percent 5
  set_scale_by_size
}
```

Only the game can confirm it, so generate the map two or three times.

---

### 167

> **They ask:** I ask for boars for every player, and I get nothing.
>
> > *[Map of 3,090 characters, whole in the lesson itself.]*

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

### 168

> **They ask:** Count the boars for me, we are 8.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object DEER {
>   number_of_objects 4
>   group_placement_radius 3
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 17
>   max_distance_to_players 20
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
> create_object FORAGE {
>   number_of_objects 6
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 11
>   max_distance_to_players 12
>   min_distance_group_placement 5
> }
> ```

**Vitruvius:** **16 boars** with 8 players, if the game finds room for all of them.

- 1, for each of 8 players: 1 × 8 = 8
- 1, for each of 8 players: 1 × 8 = 8

Together: 16.

---

### 169

> **They ask:** How many relics are on this map with 8 players?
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
> create_object RELIC {
>   number_of_objects 5
>   min_distance_to_players 25
>   temp_min_distance_group_placement 20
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

### 170

> **They ask:** Everything after one point is ignored. Where is the mistake?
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
>   max_distance_to_players 7
> }
> create_object SCOUT {
>   number_of_objects 1
>   set_place_for_every_player
>   min_distance_to_players 8
>   max_distance_to_players 9
> }
> create_object SHEEP {
>   number_of_objects 4
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 9
>   max_distance_to_players 10
> }
> create_object SHEEP {
>   number_of_objects 2
>   number_of_groups 2
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 25
>   min_distance_group_placement 3
> create_object DEER {
>   number_of_objects 4
>   group_placement_radius 3
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 18
>   max_distance_to_players 23
> }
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
>   max_distance_to_players 21
>   min_distance_group_placement 3
> }
> create_object FORAGE {
>   number_of_objects 6
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 11
>   max_distance_to_players 12
>   min_distance_group_placement 5
> }
> create_object GOLD {
>   number_of_objects 8
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 13
>   max_distance_to_players 16
>   min_distance_group_placement 8
>   max_distance_to_other_zones 7
> }
> create_object OAKTREE {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 4
>   max_distance_to_players 5
>   min_distance_group_placement 2
> }
> create_object OAKTREE {
>   number_of_objects 3
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 8
>   min_distance_group_placement 2
> }
> create_object OAKTREE {
>   number_of_objects 25
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 20
> }
> create_object WOLF {
>   number_of_groups 3
>   number_of_objects 1
>   set_loose_grouping
>   set_scaling_to_map_size
>   set_gaia_object_only
>   temp_min_distance_group_placement 18
>   min_distance_to_players 36
> }
> create_object DORADO {
>   number_of_objects 10
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 3
>   min_distance_group_placement 4
> }
> create_object TUNA {
>   number_of_objects 10
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 3
>   min_distance_group_placement 4
> }
> ```

**Vitruvius:** The block `create_object SHEEP`, which opens on line 27, is never closed: its `}` is missing. From there on the script no longer says what you meant.

The mended piece:

```rms
create_object SHEEP {
  number_of_objects 2
  number_of_groups 2
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 25
  min_distance_group_placement 3
}
```

Only the game can confirm it, so generate the map two or three times.

---

### 171

> **They ask:** What does this map give each player? No code please.
>
> > *[Map of 3,855 characters, whole in the lesson itself.]*

**Vitruvius:** So stands the land, as the script orders it.

- **Hills:** 30 hills of up to 7 steps on dirt, more on larger maps
- **Woods:** palm desert of 8 percent in 30 clumps on dirt, palm desert of 4 percent in 20 clumps on desert
- **Ways between the lands:** a way that joins all players; on it water becomes grass 2, beach becomes grass 2
- **Near home:** 6 berries for each player, 10 to 12 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; another 1 boar for each player, 16 to 22 tiles from the town; 4 stone for each player, 14 to 18 tiles from the town; 5 gold for each player, 12 to 16 tiles from the town; 2 groups of 2 sheep for each player, 14 to 24 tiles from the town
- **Out in the field:** 5 relics, at least 25 tiles from the towns; 100 groups of 4 gold, at least 30 tiles from the towns; 100 groups of 3 stone, at least 30 tiles from the towns
- **Beasts and the rest:** 6 macaw; 2 pine trees for each player, 4 to 5 tiles from the town; 3 pine trees for each player, 6 to 8 tiles from the town; 18 pine trees, more on larger maps, at least 8 tiles from the towns; 2 wolves for each player, 30 to 40 tiles from the town; 2 wolves, each apart, more on larger maps, 40 to 120 tiles from the town

There is gold beyond the home mines, so whoever holds the open ground may outlast the other. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 18 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

The shapes of woods and lands are left to chance, so for chokepoints and walls you must look at the map itself.

---

### 172

> **They ask:** Give this an autumn look, please.
>
> ```rms
> <LAND_GENERATION>
> base_terrain SNOW
> create_player_lands {
>   terrain_type SNOW
>   land_percent 30
>   base_size 12
>   other_zone_avoidance_distance 10
>   zone 1
> }
>
> create_land {
>   terrain_type ICE
>   land_percent 60
>   left_border 18
>   right_border 18
>   top_border 18
>   bottom_border 18
>   other_zone_avoidance_distance 5
>   zone 16
> }
>
> <ELEVATION_GENERATION>
> create_elevation 7 {
>   base_terrain SNOW
>   number_of_clumps 12
>   number_of_tiles 1200
>   set_scale_by_groups
>   set_scale_by_size
> }
>
> <TERRAIN_GENERATION>
> create_terrain SNOW_FOREST {
>   base_terrain SNOW
>   spacing_to_other_terrain_types 4
>   land_percent 9
>   number_of_clumps 12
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
>   min_distance_to_players 27
>   max_distance_to_players 33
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
>   temp_min_distance_group_placement 18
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
>   temp_min_distance_group_placement 20
>   min_distance_group_placement 12
> }
> create_object RELIC {
>   number_of_objects 5
>   min_distance_to_players 22
>   min_distance_group_placement 5
>   temp_min_distance_group_placement 15
>   terrain_to_place_on ICE
> }
> create_object SNOWPINETREE {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 4
>   max_distance_to_players 5
>   min_distance_group_placement 2
> }
> create_object SNOWPINETREE {
>   number_of_objects 3
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 8
>   min_distance_group_placement 2
> }
> create_object SNOWPINETREE {
>   number_of_objects 30
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 8
> }
> create_object WOLF {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 32
>   max_distance_to_players 45
>   temp_min_distance_group_placement 10
> }
> create_object WOLF {
>   number_of_groups 2
>   number_of_objects 1
>   set_loose_grouping
>   set_scaling_to_map_size
>   set_gaia_object_only
>   temp_min_distance_group_placement 10
>   min_distance_to_players 40
> }
> ```

**Vitruvius:** The leaves have turned. Only names have changed; every number stands as it stood.

```rms
<LAND_GENERATION>
base_terrain LEAVES
create_player_lands {
  terrain_type LEAVES
  land_percent 30
  base_size 12
  other_zone_avoidance_distance 10
  zone 1
}

create_land {
  terrain_type ICE
  land_percent 60
  left_border 18
  right_border 18
  top_border 18
  bottom_border 18
  other_zone_avoidance_distance 5
  zone 16
}

<ELEVATION_GENERATION>
create_elevation 7 {
  base_terrain LEAVES
  number_of_clumps 12
  number_of_tiles 1200
  set_scale_by_groups
  set_scale_by_size
}

<TERRAIN_GENERATION>
color_correction CC_AUTUMN
create_terrain DLC_FORESTAUTUMN {
  base_terrain LEAVES
  spacing_to_other_terrain_types 4
  land_percent 9
  number_of_clumps 12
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
  min_distance_to_players 27
  max_distance_to_players 33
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
  temp_min_distance_group_placement 18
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
  temp_min_distance_group_placement 20
  min_distance_group_placement 12
}
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 22
  min_distance_group_placement 5
  temp_min_distance_group_placement 15
  terrain_to_place_on ICE
}
create_object DLC_AUTUMNTREE {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 5
  min_distance_group_placement 2
}
create_object DLC_AUTUMNTREE {
  number_of_objects 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
  min_distance_group_placement 2
}
create_object DLC_AUTUMNTREE {
  number_of_objects 30
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 8
}
create_object WOLF {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 32
  max_distance_to_players 45
  temp_min_distance_group_placement 10
}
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

What I changed:
- `SNOW` to `LEAVES`
- `SNOW_FOREST` to `DLC_FORESTAUTUMN`
- `SNOWPINETREE` to `DLC_AUTUMNTREE`
- the light, with `color_correction CC_AUTUMN` (Definitive Edition only)

I left `ICE` alone. I also left the animals, for another beast may carry another amount of food. Generate it once and see whether the new colours please you.

---

### 173

> **They ask:** The ground is not what I asked for.
>
> ```rms
> <LAND_GENERATION>
> base_terrain SNOW
> create_land {
>   terrain_type ICE
>   land_percent 80
>   left_border 15
>   right_border 20
>   top_border 15
>   bottom_border 20
>   border_fuzziness 40
>   other_zone_avoidance_distance 2
>   zone 16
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
>   land_percent 10
>   number_of_clumps 12
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain GRASS_SNOW {
>   base_terrain SNOW
>   number_of_clumps 12
>   spacing_to_other_terrain_types 1
>   land_percent 11
>   set_scale_by_size
> }
> create_terrain DIRT_SNOW {
>   base_terrain SNOW
>   number_of_clumps 24
>   spacing_to_other_terrain_types 1
>   land_percent 4
>   set_scale_by_size
> }
> create_terrain GRAS2 {
>   base_terrain GRASS_SNOW
>   number_of_clumps 30
>   spacing_to_other_terrain_types 1
>   land_percent 2
>   set_scale_by_size
> }
> create_terrain MED_WATER {
>   base_terrain ICE
>   number_of_clumps 0
>   land_percent 1
>   set_scale_by_size
> }
>
> <OBJECTS_GENERATION>
> create_object SNOWPINETREE {
>   number_of_objects 30
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 8
> }
> create_object SHORE_FISH {
>   number_of_objects 5
>   set_scaling_to_map_size
>   min_distance_group_placement 3
>   set_gaia_object_only
> }
> ```

**Vitruvius:** On line 47 the ground is called `GRAS2`. There is no such terrain; the name is `GRASS2`. The game does not complain about a name it does not know. It passes over it, or uses the last name that it did know, so the map looks wrong without an error.

This piece mended, and the rest can stay as it is:

```rms
create_terrain GRASS2 {
  base_terrain GRASS_SNOW
  number_of_clumps 30
  spacing_to_other_terrain_types 1
  land_percent 2
  set_scale_by_size
}
```

Try it in the game before you trust it; I can only read.

---

### 174

> **They ask:** My random number is not random.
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
>   number_of_objects rnd(1, 3)
>   number_of_groups 5
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 25
>   min_distance_group_placement 20
> }
> create_object OAKTREE {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 4
>   max_distance_to_players 5
>   min_distance_group_placement 2
> }
> create_object OAKTREE {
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

**Vitruvius:** In `create_object RELIC` there is a space inside `rnd(1, 3)`. The game splits words at every space, so it must be written in one piece: `rnd(1,3)`.

So it should stand:

```rms
create_object RELIC {
  number_of_objects rnd(1,3)
  number_of_groups 5
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 25
  min_distance_group_placement 20
}
```

Fiat lux. Generate it and see.

---

### 175

> **They ask:** Nobody has a Town Center any more! I only gave the lands a number.
>
> ```rms
> <LAND_GENERATION>
> base_terrain WATER
> create_player_lands {
>   terrain_type GRASS2
>   land_percent 10
>   border_fuzziness 100
>   base_size 7
>   bottom_border 5
>   top_border 5
>   left_border 5
>   right_border 5
>   set_zone_by_team
>   other_zone_avoidance_distance 8
>   land_id 1
> }
>
> <TERRAIN_GENERATION>
> create_terrain PALM_DESERT {
>   base_terrain DESERT
>   land_percent 18
>   number_of_clumps 100
>   spacing_to_other_terrain_types 2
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
>   number_of_groups 80
>   number_of_objects 5
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 30
>   temp_min_distance_group_placement 36
>   max_distance_to_other_zones 7
> }
> create_object STONE {
>   number_of_groups 4
>   number_of_objects 5
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 30
>   temp_min_distance_group_placement 32
>   max_distance_to_other_zones 7
> }
> create_object OAKTREE {
>   number_of_objects 5
>   number_of_groups 3
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 8
>   max_distance_to_players 22
>   min_distance_group_placement 2
> }
> create_object DORADO {
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 4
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
>   max_distance_to_other_zones 4
>   min_distance_group_placement 4
> }
> create_object SHORE_FISH {
>   number_of_objects 25
>   set_scaling_to_map_size
>   min_distance_group_placement 5
>   set_gaia_object_only
> }
> ```

**Vitruvius:** The line `land_id 1` inside `create_player_lands` is the cause. A land with an id no longer counts as the land of a player for `set_place_for_every_player`, and every object placed in that way is lost. Use `land_id` only in `create_land`.

So it should stand:

```rms
create_player_lands {
  terrain_type GRASS2
  land_percent 10
  border_fuzziness 100
  base_size 7
  bottom_border 5
  top_border 5
  left_border 5
  right_border 5
  set_zone_by_team
  other_zone_avoidance_distance 8
}
```

I have read it, not played it: generate it once and look.

---

### 176

> **They ask:** My yurt 3 never appears. The script looks right to me.
>
> ```rms
> <LAND_GENERATION>
> base_terrain GRASS3
> create_player_lands {
>   terrain_type GRASS2
>   land_percent 10
>   top_border 8
>   bottom_border 8
>   left_border 8
>   right_border 8
>   base_size 12
> }
>
> <TERRAIN_GENERATION>
> create_terrain GRASS3 {
>   base_terrain DIRT3
>   number_of_clumps 80
>   spacing_to_other_terrain_types 0
>   land_percent 5
>   set_scale_by_size
> }
>
> <OBJECTS_GENERATION>
> create_object SHEEP {
>   number_of_objects 2
>   number_of_groups 2
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 20
> }
> create_object BOAR {
>   number_of_objects 1
>   number_of_groups 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 20
> }
> create_object GOLD {
>   number_of_objects 5
>   number_of_groups 2
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 16
>   min_distance_group_placement 5
>   max_distance_to_other_zones 7
> }
> create_object STONE {
>   number_of_objects 4
>   number_of_groups 2
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 16
>   min_distance_group_placement 5
>   max_distance_to_other_zones 7
> }
> create_object FORAGE {
>   number_of_objects 6
>   number_of_groups 1
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 9
> }
> create_object GOLD {
>   number_of_groups 4
>   number_of_objects 4
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 45
>   min_distance_group_placement 10
> }
> create_object STONE {
>   number_of_groups 4
>   number_of_objects 4
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 26
>   min_distance_group_placement 10
> }
> create_object RELIC {
>   number_of_objects 1
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 2
>   max_distance_to_players 4
> }
> create_object RELIC {
>   number_of_objects 3
>   min_distance_to_players 27
>   temp_min_distance_group_placement 25
> }
> create_object YURT {
>   number_of_objects 1
>   set_loose_grouping
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 12
> }
> create_object YURT3 {
>   number_of_objects 1
>   set_loose_grouping
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 10
> }
> create_object YURT8 {
>   number_of_objects 1
>   set_loose_grouping
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 12
> }
> create_object OUTPOST {
>   number_of_objects 1
>   number_of_groups 2
>   set_place_for_every_player
>   min_distance_group_placement 15
>   min_distance_to_players 15
>   max_distance_to_players 15
> }
> create_object HAWK {
>   number_of_objects 4
>   set_scaling_to_map_size
> }
> ```

**Vitruvius:** Look at `create_object YURT3`: `min_distance_to_players 12` is larger than `max_distance_to_players 10`. No tile lies both beyond 12 and within 10, so nothing is placed. The two numbers have changed places.

Put this in its place:

```rms
create_object YURT3 {
  number_of_objects 1
  set_loose_grouping
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 12
}
```

I have read it, not played it: generate it once and look.

---

### 177

> **They ask:** I am casting a game on this map. Give me the facts.
>
> > *[Map of 3,800 characters, whole in the lesson itself.]*

**Vitruvius:** So stands the land, as the script orders it.

- **The land:** dirt 3 everywhere; one dirt land of 20 percent for each player
- **Hills:** 15 hills of up to 6 steps, more on larger maps
- **In the town:** one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
- **Near home:** 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
- **Out in the field:** 3 relics, each apart, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town
- **Beasts and the rest:** 22 dorado, more on larger maps; 22 tuna, more on larger maps; 22 snapper, more on larger maps; 8 marlin, more on larger maps; 25 shore fish, more on larger maps; 28 groups of 28 tree g on dirt 3, more on larger maps, at least 15 tiles from the towns

There is gold beyond the home mines, so whoever holds the open ground may outlast the other. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 18 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

How it plays, I cannot read here. Generate it a few times and walk round it.

---

[Next page](doctor_v1_08.md)
