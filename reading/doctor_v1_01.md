# The map doctor: mended, explained, counted, and given a new look, page 1 of 19

### 1

> **They ask:** The players get no stone near home. Why not?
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
> create_object STONE {
>   number_of_objects 5
>   group_placement_radius 2
>   set_tight_grouping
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
> create_object SHORE_FISH {
>   number_of_objects 25
>   set_scaling_to_map_size
>   min_distance_group_placement 5
>   set_gaia_object_only
> }
> create_object PALM_FOREST_TREE {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 4
>   max_distance_to_players 5
>   min_distance_group_placement 2
> }
> ```

**Vitruvius:** In `create_object STONE` the line `set_gaia_object_only` is missing. No player can own stone, so `set_place_for_every_player` alone is not enough: the two lines go together.

This piece mended, and the rest can stay as it is:

```rms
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
```

The checker is content with it now. Let the game have the last word.

---

### 2

> **They ask:** Red leaves and brown ground, but play it exactly as before.
>
> ```rms
> <LAND_GENERATION>
> base_terrain SNOW
> create_player_lands {
>   terrain_type SNOW
>   land_percent 25
>   base_size 9
>   other_zone_avoidance_distance 7
>   border_fuzziness 15
>   clumping_factor 15
>   set_zone_by_team
> }
>
> <ELEVATION_GENERATION>
> create_elevation 7 {
>   base_terrain SNOW
>   number_of_clumps 15
>   number_of_tiles 3000
>   set_scale_by_groups
>   set_scale_by_size
> }
>
> <TERRAIN_GENERATION>
> create_terrain SNOW_FOREST {
>   base_terrain SNOW
>   spacing_to_other_terrain_types 5
>   land_percent 14
>   number_of_clumps 13
>   clumping_factor 100
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain GRASS_SNOW {
>   base_terrain SNOW
>   spacing_to_other_terrain_types 0
>   land_percent 10
>   number_of_clumps 40
>   clumping_factor 1
>   set_avoid_player_start_areas
>   set_scale_by_size
> }
> create_terrain DIRT_SNOW {
>   base_terrain GRASS_SNOW
>   spacing_to_other_terrain_types 0
>   land_percent 1
>   number_of_clumps 15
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
  land_percent 25
  base_size 9
  other_zone_avoidance_distance 7
  border_fuzziness 15
  clumping_factor 15
  set_zone_by_team
}

<ELEVATION_GENERATION>
create_elevation 7 {
  base_terrain LEAVES
  number_of_clumps 15
  number_of_tiles 3000
  set_scale_by_groups
  set_scale_by_size
}

<TERRAIN_GENERATION>
color_correction CC_AUTUMN
create_terrain DLC_FORESTAUTUMN {
  base_terrain LEAVES
  spacing_to_other_terrain_types 5
  land_percent 14
  number_of_clumps 13
  clumping_factor 100
  set_avoid_player_start_areas
  set_scale_by_groups
}
create_terrain GRASS3 {
  base_terrain LEAVES
  spacing_to_other_terrain_types 0
  land_percent 10
  number_of_clumps 40
  clumping_factor 1
  set_avoid_player_start_areas
  set_scale_by_size
}
create_terrain DIRT {
  base_terrain GRASS3
  spacing_to_other_terrain_types 0
  land_percent 1
  number_of_clumps 15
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
- `SNOW` to `LEAVES`
- `GRASS_SNOW` to `GRASS3`
- `DIRT_SNOW` to `DIRT`
- `SNOW_FOREST` to `DLC_FORESTAUTUMN`
- the light, with `color_correction CC_AUTUMN` (Definitive Edition only)

I also left the animals, for another beast may carry another amount of food. Generate it once and see whether the new colours please you.

---

### 3

> **They ask:** An African savannah look for this one, with the same numbers.
>
> > *[Map of 3,265 characters, whole in the lesson itself.]*

**Vitruvius:** Dry grass and acacias, and the same bones. Only names have changed; every number stands as it stood.

> *[Map of 3,335 characters, whole in the lesson itself.]*

What I changed:
- `GRASS2` to `DLC_SAVANNAH`
- `PINE_FOREST` to `DLC_ACACIAFOREST`
- `PINETREE` to `DLC_ACACIATREE`
- the light, with `color_correction CC_SAVANNAH` (Definitive Edition only)

I left `DEEP_WATER`, `MED_WATER` and `WATER` alone. Generate it once and see whether the new colours please you.

---

### 4

> **They ask:** what is on this map??
>
> > *[Map of 4,506 characters, whole in the lesson itself.]*

**Vitruvius:** A short briefing, taken from the script alone.

- **The land:** forest everywhere; one grass land of 70 percent for each player
- **Woods:** pine forest of 14 percent in 20 clumps on grass
- **Ways between the lands:** a way that joins all lands; on it forest becomes water
- **In the town:** one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
- **Near home:** 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
- **Out in the field:** 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
- **Beasts and the rest:** 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin, more on larger maps; 25 shore fish, more on larger maps; 16 dorado, more on larger maps

There is gold beyond the home mines, so whoever holds the open ground may outlast the other. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 18 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

The shapes of woods and lands are left to chance, so for chokepoints and walls you must look at the map itself.

---

### 5

> **They ask:** I want the gold on the road, but there is none.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain SHALLOW {
>   base_terrain WATER
>   land_percent 5
>   number_of_clumps 100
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
>   max_distance_to_players 6
> }
> create_object SCOUT {
>   set_place_for_every_player
>   min_distance_to_players 7
>   max_distance_to_players 9
> }
> create_object SHEEP {
>   number_of_objects 5
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 8
> }
> create_object STONE {
>   number_of_objects 3
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 8
>   max_distance_to_players 11
>   min_distance_group_placement 7
> }
> create_object GOLD {
>   number_of_objects 1
>   number_of_groups 1
>   group_placement_radius 1
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 8
>   max_distance_to_players 8
>   min_distance_group_placement 5
>   terrain_to_place_on ROAD
> }
> create_object SHEEP {
>   number_of_objects 1
>   number_of_groups 5
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 18
> }
> create_object FORAGE {
>   number_of_objects 7
>   set_tight_grouping
>   group_placement_radius 4
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 7
>   max_distance_to_players 9
> }
> create_object DEER {
>   number_of_objects 4
>   number_of_groups 1
>   set_place_for_every_player
>   set_gaia_object_only
>   set_loose_grouping
>   min_distance_to_players 9
>   max_distance_to_players 11
> }
> create_object BOAR {
>   number_of_objects 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 7
>   max_distance_to_players 13
> }
> create_object GRAVE {
>   number_of_objects 27
>   set_gaia_object_only
>   set_scaling_to_map_size
>   terrain_to_place_on LEAVES
>   min_distance_group_placement 5
> }
> create_object OAKTREE {
>   number_of_objects 3
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 4
>   max_distance_to_players 5
>   min_distance_group_placement 2
> }
> create_object HAWK {
>   number_of_objects 12
>   set_scaling_to_map_size
> }
> create_object MACAW {
>   number_of_objects 12
>   set_scaling_to_map_size
> }
> ```

**Vitruvius:** `create_object GOLD` asks for `terrain_to_place_on ROAD`, and resources cannot stand on a road. So the game finds no place and lays nothing. I put it on `GRASS3`. If you want it beside a road, lay the road through that ground.

Put this in its place:

```rms
create_object GOLD {
  number_of_objects 1
  number_of_groups 1
  group_placement_radius 1
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 8
  max_distance_to_players 8
  min_distance_group_placement 5
  terrain_to_place_on GRASS3
}
```

The checker is content with it now. Let the game have the last word.

---

### 6

> **They ask:** what is on this map??
>
> > *[Map of 4,116 characters, whole in the lesson itself.]*

**Vitruvius:** So stands the land, as the script orders it.

- **The land:** beach everywhere; one desert land of 45 percent for each player
- **Woods:** palm desert of 10 percent in 24 clumps on desert
- **In the town:** one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
- **Near home:** 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
- **Out in the field:** 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
- **Beasts and the rest:** 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin, more on larger maps; 25 shore fish, more on larger maps; 2 palm forest trees for each player, 4 to 5 tiles from the town

There is gold beyond the home mines, so whoever holds the open ground may outlast the other. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 18 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

The shapes of woods and lands are left to chance, so for chokepoints and walls you must look at the map itself.

---

### 7

> **They ask:** Count the gold mines for me, we are 2.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object BOAR {
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 22
> }
> create_object FORAGE {
>   number_of_objects 4
>   number_of_groups 1
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 8
>   max_distance_to_players 18
>   min_distance_group_placement 6
>   max_distance_to_other_zones 7
> }
> create_object GOLD {
>   number_of_objects 6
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
>   number_of_objects 6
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
> ```

**Vitruvius:** **18 gold mines** with 2 players, if the game finds room for all of them.

- 6, for each of 2 players: 6 × 2 = 12
- 3, for each of 2 players: 3 × 2 = 6

Together: 18.

---

### 8

> **They ask:** We play this on Saturday. Can you tell the players in plain words what to expect?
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
>   number_of_groups 5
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
> create_object MARLIN1 {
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
- **Out in the field:** 5 relics, each apart, at least 25 tiles from the towns
- **Beasts and the rest:** 13 dorado, more on larger maps; 13 tuna, more on larger maps; 13 snapper, more on larger maps; 5 marlin, more on larger maps; 25 shore fish, more on larger maps; 10 jungle trees on grass 2, more on larger maps

The relics lie outside the towns: a monastery in good time may pay.

What the script cannot tell: whether you can wall easily, or how far the first trees really stand. The game grows those anew each time.

---

### 9

> **They ask:** I want the gold on the road, but there is none.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain PALM_DESERT {
>   base_terrain GRASS3
>   land_percent 9
>   number_of_clumps 150
>   set_scale_by_groups
> }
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
> create_object SHEEP {
>   number_of_objects 2
>   number_of_groups 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 30
>   terrain_to_place_on DIRT
> }
> create_object DEER {
>   number_of_objects 4
>   number_of_groups 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 30
>   terrain_to_place_on DIRT
> }
> create_object BOAR {
>   number_of_objects 1
>   number_of_groups 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 16
>   max_distance_to_players 22
>   terrain_to_place_on DIRT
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
>   terrain_to_place_on ROAD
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
>   terrain_to_place_on DIRT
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
>   terrain_to_place_on DIRT
> }
> ```

**Vitruvius:** `create_object GOLD` asks for `terrain_to_place_on ROAD`, and resources cannot stand on a road. So the game finds no place and lays nothing. I put it on `DIRT`. If you want it beside a road, lay the road through that ground.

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
  terrain_to_place_on DIRT
}
```

I have read it, not played it: generate it once and look.

---

### 10

> **They ask:** An African savannah look for this one, with the same numbers.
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
> <ELEVATION_GENERATION>
> create_elevation 5 {
>   base_terrain GRASS3
>   number_of_tiles 1250
>   number_of_clumps 24
>   set_scale_by_groups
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
> create_terrain DIRT3 {
>   base_terrain GRASS3
>   land_percent 20
>   number_of_clumps 32
>   set_scale_by_groups
> }
>
> <OBJECTS_GENERATION>
> create_object RELIC {
>   number_of_objects 5
>   min_distance_to_players 25
>   set_gaia_object_only
>   temp_min_distance_group_placement 25
> }
> ```

**Vitruvius:** Dry grass and acacias, and the same bones. Only names have changed; every number stands as it stood.

```rms
<LAND_GENERATION>
base_terrain DLC_SAVANNAH
create_player_lands {
  terrain_type DLC_SAVANNAH
  land_percent 15
  base_size 9
  base_elevation 3
}

<ELEVATION_GENERATION>
create_elevation 5 {
  base_terrain DLC_SAVANNAH
  number_of_tiles 1250
  number_of_clumps 24
  set_scale_by_groups
}

<TERRAIN_GENERATION>
color_correction CC_SAVANNAH
create_terrain DLC_ACACIAFOREST {
  base_terrain DLC_SAVANNAH
  land_percent 17
  number_of_clumps 95
  set_scale_by_groups
  set_avoid_player_start_areas
}
create_terrain DLC_DRYGRASS {
  base_terrain DLC_SAVANNAH
  land_percent 20
  number_of_clumps 32
  set_scale_by_groups
}

<OBJECTS_GENERATION>
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 25
  set_gaia_object_only
  temp_min_distance_group_placement 25
}
```

What I changed:
- `GRASS3` to `DLC_SAVANNAH`
- `DIRT3` to `DLC_DRYGRASS`
- `PINE_FOREST` to `DLC_ACACIAFOREST`
- the light, with `color_correction CC_SAVANNAH` (Definitive Edition only)

I also left the animals, for another beast may carry another amount of food. Generate it once and see whether the new colours please you.

---

### 11

> **They ask:** Give this an autumn look, please.
>
> ```rms
> <LAND_GENERATION>
> base_terrain PINE_FOREST
> create_player_lands {
>   terrain_type GRASS
>   land_percent 45
>   base_size 14
>   border_fuzziness 15
>   clumping_factor 15
>   left_border 6
>   right_border 6
>   top_border 6
>   bottom_border 6
> }
>
> <TERRAIN_GENERATION>
> create_terrain PINE_FOREST {
>   land_percent 12
>   number_of_clumps 22
>   clumping_factor 100
>   spacing_to_other_terrain_types 5
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain WATER {
>   base_terrain PINE_FOREST
>   land_percent 10
>   number_of_clumps 7
>   clumping_factor 25
>   spacing_to_other_terrain_types 0
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain MED_WATER {
>   base_terrain WATER
>   number_of_clumps 10
>   spacing_to_other_terrain_types 2
>   land_percent 40
> }
> create_terrain DEEP_WATER {
>   base_terrain MED_WATER
>   number_of_clumps 6
>   spacing_to_other_terrain_types 3
>   land_percent 20
> }
>
> <CONNECTION_GENERATION>
> create_connect_all_lands {
>   replace_terrain PINE_FOREST GRASS
>   terrain_cost PINE_FOREST 7
>   terrain_size PINE_FOREST 8 1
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

**Vitruvius:** The leaves have turned. Only names have changed; every number stands as it stood.

```rms
<LAND_GENERATION>
base_terrain DLC_FORESTAUTUMN
create_player_lands {
  terrain_type LEAVES
  land_percent 45
  base_size 14
  border_fuzziness 15
  clumping_factor 15
  left_border 6
  right_border 6
  top_border 6
  bottom_border 6
}

<TERRAIN_GENERATION>
color_correction CC_AUTUMN
create_terrain DLC_FORESTAUTUMN {
  land_percent 12
  number_of_clumps 22
  clumping_factor 100
  spacing_to_other_terrain_types 5
  set_avoid_player_start_areas
  set_scale_by_groups
}
create_terrain WATER {
  base_terrain DLC_FORESTAUTUMN
  land_percent 10
  number_of_clumps 7
  clumping_factor 25
  spacing_to_other_terrain_types 0
  set_avoid_player_start_areas
  set_scale_by_groups
}
create_terrain MED_WATER {
  base_terrain WATER
  number_of_clumps 10
  spacing_to_other_terrain_types 2
  land_percent 40
}
create_terrain DEEP_WATER {
  base_terrain MED_WATER
  number_of_clumps 6
  spacing_to_other_terrain_types 3
  land_percent 20
}

<CONNECTION_GENERATION>
create_connect_all_lands {
  replace_terrain DLC_FORESTAUTUMN LEAVES
  terrain_cost DLC_FORESTAUTUMN 7
  terrain_size DLC_FORESTAUTUMN 8 1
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
- `GRASS` to `LEAVES`
- `PINE_FOREST` to `DLC_FORESTAUTUMN`
- the light, with `color_correction CC_AUTUMN` (Definitive Edition only)

I left `DEEP_WATER`, `MED_WATER` and `WATER` alone. Generate it once and see whether the new colours please you.

---

### 12

> **They ask:** Give this an autumn look, please.
>
> ```rms
> <LAND_GENERATION>
> base_terrain ICE
> create_player_lands {
>   terrain_type SNOW
>   land_percent 40
>   base_size 14
>   bottom_border 2
>   top_border 2
>   left_border 2
>   right_border 2
>   border_fuzziness 10
>   clumping_factor 10
>   other_zone_avoidance_distance 10
> }
>
> <TERRAIN_GENERATION>
> create_terrain PINE_FOREST {
>   base_terrain SNOW
>   land_percent 6
>   number_of_clumps 14
>   clumping_factor 25
>   spacing_to_other_terrain_types 5
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain PINE_FOREST {
>   land_percent 4
>   base_terrain ICE
>   number_of_clumps 12
>   clumping_factor 25
>   spacing_to_other_terrain_types 5
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain DIRT_SNOW {
>   base_terrain ICE
>   land_percent 8
>   number_of_clumps 50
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
> ```

**Vitruvius:** The leaves have turned. Only names have changed; every number stands as it stood.

```rms
<LAND_GENERATION>
base_terrain ICE
create_player_lands {
  terrain_type LEAVES
  land_percent 40
  base_size 14
  bottom_border 2
  top_border 2
  left_border 2
  right_border 2
  border_fuzziness 10
  clumping_factor 10
  other_zone_avoidance_distance 10
}

<TERRAIN_GENERATION>
color_correction CC_AUTUMN
create_terrain DLC_FORESTAUTUMN {
  base_terrain LEAVES
  land_percent 6
  number_of_clumps 14
  clumping_factor 25
  spacing_to_other_terrain_types 5
  set_avoid_player_start_areas
  set_scale_by_groups
}
create_terrain DLC_FORESTAUTUMN {
  land_percent 4
  base_terrain ICE
  number_of_clumps 12
  clumping_factor 25
  spacing_to_other_terrain_types 5
  set_avoid_player_start_areas
  set_scale_by_groups
}
create_terrain GRASS3 {
  base_terrain ICE
  land_percent 8
  number_of_clumps 50
  spacing_to_other_terrain_types 3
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
- `SNOW` to `LEAVES`
- `DIRT_SNOW` to `GRASS3`
- `PINE_FOREST` to `DLC_FORESTAUTUMN`
- the light, with `color_correction CC_AUTUMN` (Definitive Edition only)

I left `ICE` alone. I also left the animals, for another beast may carry another amount of food. Generate it once and see whether the new colours please you.

---

### 13

> **They ask:** I added one line and it changes nothing.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain PALM_DESERT {
>   base_terrain DESERT
>   land_percent 22
>   number_of_clumps 32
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
>   land_percent 10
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
> ```

**Vitruvius:** Line 28, `land_percent 10`, stands inside `create_object`, where it has no meaning. That word belongs inside `create_land`, `create_player_lands` or `create_terrain`. I took it out.

Put this in its place:

```rms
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

### 14

> **They ask:** How many stone mines are on this map with 8 players?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object DEER {
>   number_of_objects 8
>   number_of_groups 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 16
> }
> create_object GOLD {
>   number_of_groups 1
>   number_of_objects 2
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 8
>   min_distance_group_placement 1
>   max_distance_to_other_zones 1
> }
> create_object STONE {
>   number_of_groups 1
>   number_of_objects 2
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 8
>   min_distance_group_placement 1
>   max_distance_to_other_zones 1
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

**Vitruvius:** **36 stone mines** with 8 players, if the game finds room for all of them.

- 2, for each of 8 players: 2 × 8 = 16
- 5 in each of 4 groups, once for the whole map: 5 × 4 = 20

Together: 36.

---

### 15

> **They ask:** what is on this map??
>
> > *[Map of 3,589 characters, whole in the lesson itself.]*

**Vitruvius:** Here is what the script lays down.

- **Woods:** forest of 12 percent in 10 clumps on grass, pine forest of 2 percent in 8 clumps on grass 2
- **Ways between the lands:** a way that joins all lands; on it water becomes shallow, med water becomes shallow, deep water becomes shallow
- **In the town:** one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
- **Near home:** 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
- **Out in the field:** 5 relics, at least 25 tiles from the towns
- **Beasts and the rest:** 3 hawks; 3 macaw; 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin, more on larger maps

This script lays no second gold in the field, so guard the home mine well. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 18 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

The shapes of woods and lands are left to chance, so for chokepoints and walls you must look at the map itself.

---

### 16

> **They ask:** what is on this map??
>
> > *[Map of 3,330 characters, whole in the lesson itself.]*

**Vitruvius:** Here is what the script lays down.

- **The land:** grass everywhere; one grass land of 15 percent for each player
- **Woods:** forest of 1 percent in 3 clumps on dirt
- **In the town:** one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
- **Near home:** 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
- **Out in the field:** 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town
- **Beasts and the rest:** 3 hawks; 3 macaw; 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin, more on larger maps

There is gold beyond the home mines, so whoever holds the open ground may outlast the other. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 18 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

What the script cannot tell: whether you can wall easily, or how far the first trees really stand. The game grows those anew each time.

---

### 17

> **They ask:** My boars never appears. The script looks right to me.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain GRASS3 {
>   base_terrain GRASS
>   land_percent 10
>   number_of_clumps 40
>   set_scale_by_groups
>   set_avoid_player_start_areas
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
>   min_distance_to_players 22
>   max_distance_to_players 16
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

**Vitruvius:** Look at `create_object BOAR`: `min_distance_to_players 22` is larger than `max_distance_to_players 16`. No tile lies both beyond 22 and within 16, so nothing is placed. The two numbers have changed places.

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

Fiat lux. Generate it and see.

---

### 18

> **They ask:** On some sizes half of it is gone.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain FOREST {
>   base_terrain GRASS
>   spacing_to_other_terrain_types 5
>   land_percent 7
>   number_of_clumps 9
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain PINE_FOREST {
>   base_terrain GRASS2
>   spacing_to_other_terrain_types 3
>   land_percent 1
>   number_of_clumps 8
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain DIRT3 {
>   base_terrain GRASS
>   number_of_clumps 4
>   spacing_to_other_terrain_types 0
>   land_percent 4
>   set_scale_by_groups
> }
> create_terrain GRASS3 {
>   base_terrain GRASS
>   number_of_clumps 6
>   spacing_to_other_terrain_types 0
>   land_percent 6
>   set_scale_by_groups
> }
> if TINY_MAP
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
>
> <OBJECTS_GENERATION>
> create_object SNAPPER {
>   number_of_objects 190
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>   temp_min_distance_group_placement 9
> }
> create_object SHORE_FISH {
>   number_of_objects 25
>   set_scaling_to_map_size
>   min_distance_group_placement 5
>   set_gaia_object_only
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
> ```

**Vitruvius:** Line 32 opens `if TINY_MAP`, and no `endif` closes it. On every other size the game skips all that follows.

The mended piece:

```rms
if TINY_MAP
create_terrain MED_WATER {
  base_terrain WATER
  number_of_clumps 10
  spacing_to_other_terrain_types 3
  land_percent 35
}
endif
```

Try it in the game before you trust it; I can only read.

---

### 19

> **They ask:** Red leaves and brown ground, but play it exactly as before.
>
> > *[Map of 3,863 characters, whole in the lesson itself.]*

**Vitruvius:** The leaves have turned. Only names have changed; every number stands as it stood.

> *[Map of 3,916 characters, whole in the lesson itself.]*

What I changed:
- `GRASS` to `LEAVES`
- `GRASS2` to `GRASS3`
- `PINE_FOREST` to `DLC_FORESTAUTUMN`
- `PINETREE` to `DLC_AUTUMNTREE`
- the light, with `color_correction CC_AUTUMN` (Definitive Edition only)

I left `DEEP_WATER`, `MED_WATER` and `WATER` alone. I also left the animals, for another beast may carry another amount of food. Generate it once and see whether the new colours please you.

---

### 20

> **They ask:** Can this be in the desert instead?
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
> create_object MACAW {
>   number_of_objects 4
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
>   number_of_objects 5
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>   min_distance_group_placement 4
> }
> create_object TUNA {
>   number_of_objects 5
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 4
>   min_distance_group_placement 4
> }
> create_object SNAPPER {
>   number_of_objects 5
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>   min_distance_group_placement 4
> }
> ```

**Vitruvius:** Sand and palms, and the same game beneath them. Only names have changed; every number stands as it stood.

```rms
<LAND_GENERATION>
base_terrain DESERT
create_player_lands {
  terrain_type DIRT3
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
  terrain_type DIRT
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
  base_terrain DIRT
  number_of_clumps 20
  number_of_tiles 8000
  set_scale_by_groups
  set_scale_by_size
}
create_elevation 7 {
  base_terrain DIRT
  number_of_clumps 6
  number_of_tiles 3000
  set_scale_by_groups
  set_scale_by_size
}

<TERRAIN_GENERATION>
color_correction CC_DESERT
create_terrain PALM_DESERT {
  base_terrain DIRT
  land_percent 12
  number_of_clumps 20
  clumping_factor 25
  spacing_to_other_terrain_types 4
  set_avoid_player_start_areas
  set_scale_by_groups
}
create_terrain PALM_DESERT {
  base_terrain DIRT3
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
create_object MACAW {
  number_of_objects 4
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
create_object DORADO {
  number_of_objects 5
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 5
  min_distance_group_placement 4
}
create_object TUNA {
  number_of_objects 5
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 4
  min_distance_group_placement 4
}
create_object SNAPPER {
  number_of_objects 5
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 5
  min_distance_group_placement 4
}
```

What I changed:
- `GRASS` to `DIRT3`
- `DIRT3` to `DIRT`
- `FOREST` to `PALM_DESERT`
- `PINE_FOREST` to `PALM_DESERT`
- `PINETREE` to `PALMTREE`
- the light, with `color_correction CC_DESERT` (Definitive Edition only)

I also left the animals, for another beast may carry another amount of food. Generate it once and see whether the new colours please you.

---

### 21

> **They ask:** I want between 1 and 3 of these, by lot, and I get something odd.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain PALM_DESERT {
>   base_terrain DIRT
>   spacing_to_other_terrain_types 5
>   land_percent 9
>   number_of_clumps 12
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain FOREST {
>   base_terrain GRASS
>   spacing_to_other_terrain_types 3
>   land_percent 1
>   number_of_clumps 3
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain MED_WATER {
>   base_terrain WATER
>   number_of_clumps 3
>   spacing_to_other_terrain_types 1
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
> create_terrain WATER {
>   base_terrain MED_WATER
>   number_of_clumps 30
>   spacing_to_other_terrain_types 1
>   land_percent 1
> }
>
> <OBJECTS_GENERATION>
> create_object PALMTREE {
>   number_of_objects 30
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 8
> }
> create_object DORADO {
>   number_of_objects 15
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 4
> }
> create_object SNAPPER {
>   number_of_objects 10
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 4
> }
> create_object SHORE_FISH {
>   number_of_objects 25
>   set_scaling_to_map_size
>   min_distance_group_placement 5
>   set_gaia_object_only
> }
> create_object MARLIN1 {
>   number_of_groups 5
>   number_of_objects 1
>   set_scaling_to_map_size
>   set_gaia_object_only
>   min_distance_group_placement 10
>   max_distance_to_other_zones 7
> }
> create_object MARLIN2 {
>   number_of_groups 5
>   number_of_objects rnd(1, 3)
>   set_scaling_to_map_size
>   set_gaia_object_only
>   min_distance_group_placement 10
>   max_distance_to_other_zones 7
> }
> ```

**Vitruvius:** In `create_object MARLIN2` there is a space inside `rnd(1, 3)`. The game splits words at every space, so it must be written in one piece: `rnd(1,3)`.

This piece mended, and the rest can stay as it is:

```rms
create_object MARLIN2 {
  number_of_groups 5
  number_of_objects rnd(1,3)
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 10
  max_distance_to_other_zones 7
}
```

Fiat lux. Generate it and see.

---

### 22

> **They ask:** I ask for stone for every player, and I get nothing.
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

**Vitruvius:** In `create_object STONE` the line `set_gaia_object_only` is missing. No player can own stone, so `set_place_for_every_player` alone is not enough: the two lines go together.

So it should stand:

```rms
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
```

Fiat lux. Generate it and see.

---

[Next page](doctor_v1_02.md)
