# The map doctor: mended, explained, counted, and given a new look, page 4 of 15

### 81

> **They ask:** My map is suddenly empty after one point.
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
> create_object MACAW {
>   number_of_objects 4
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
> /* looks better so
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

**Vitruvius:** The remark that begins on line 59 is never closed. Everything after `/*` is remark for the game until it meets `*/`, so the rest of your script is not read.

Put this in its place:

```rms
/* looks better so */
create_object SNAPPER {
  number_of_objects 16
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 5
  min_distance_group_placement 4
}
```

Only the game can confirm it, so generate the map two or three times.

---

### 82

> **They ask:** I ask for boars for every player, and I get nothing.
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
>   set_place_for_every_player
>   min_distance_to_players 16
>   max_distance_to_players 22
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
>   number_of_objects 1
>   number_of_groups 7
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 25
>   temp_min_distance_group_placement 20
> }
> create_object DORADO {
>   number_of_objects 22
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>   min_distance_group_placement 4
> }
> create_object TUNA {
>   number_of_objects 22
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 4
>   min_distance_group_placement 4
> }
> create_object SNAPPER {
>   number_of_objects 22
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>   min_distance_group_placement 4
> }
> create_object MARLIN2 {
>   number_of_objects 8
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
> create_object HAWK {
>   number_of_objects 2
> }
> ```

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

Try it in the game before you trust it; I can only read.

---

### 83

> **They ask:** I am casting a game on this map. Give me the facts.
>
> > *[Map of 4,622 characters, whole in the lesson itself.]*

**Vitruvius:** A short briefing, taken from the script alone.

- **The land:** dirt everywhere; one dirt land of 20 percent for each player
- **Hills:** 15 hills of up to 7 steps on dirt, more on larger maps
- **Woods:** palm desert of 5 percent in 13 clumps on dirt
- **In the town:** one Town Center; the usual villagers, 6 to 7 tiles from the town; one scout, 8 to 9 tiles from the town; 4 sheep for each player, 9 to 10 tiles from the town
- **Near home:** 2 groups of 2 sheep for each player, 14 to 27 tiles from the town; 4 deer for each player, 18 to 24 tiles from the town; 1 boar for each player, 16 to 21 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 6 berries for each player, 11 to 12 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town
- **Out in the field:** 4 gold for each player, 25 to 32 tiles from the town; 4 stone for each player, 22 to 28 tiles from the town; 3 gold, more on larger maps, at least 40 tiles from the towns; 3 stone, more on larger maps, at least 40 tiles from the towns; 5 relics, at least 25 tiles from the towns
- **Beasts and the rest:** 2 palm trees for each player, 4 to 5 tiles from the town; 3 palm trees for each player, 6 to 8 tiles from the town; 30 palm trees, more on larger maps, at least 20 tiles from the towns; 2 wolves for each player, 32 to 45 tiles from the town; 6 shore fish, more on larger maps; 6 dorado, more on larger maps

There is gold beyond the home mines, so whoever holds the open ground may outlast the other. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 16 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

What the script cannot tell: whether you can wall easily, or how far the first trees really stand. The game grows those anew each time.

---

### 84

> **They ask:** It loads, but it looks nothing like what I wrote.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain PALM_DESERT {
>   base_terrain DIRT
>   spacing_to_other_terrain_types 5
>   land_percent 8
>   number_of_clumps 10
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain DIRT3 {
>   base_terrain DIRT
>   number_of_clumps 24
>   spacing_to_other_terrain_types 0
>   land_percent 2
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
>   number_of_objects 2
>   set_place_for_every_player
>   min_distance_to_players 7
>   max_distance_to_players 11
> }
> create_object TURKEY {
>   number_of_objects 2
>   group_variance 1
>   group_placement_radius 3
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 8
>   max_distance_to_players 10
> }
> create_object FORAGE {
>   number_of_objects 1
>   number_of_groups 2
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 3
>   max_distance_to_players 5
> create_object DEER {
>   number_of_objects 2
>   number_of_groups 3
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 7
>   max_distance_to_players 10
>   min_distance_group_placement 6
> }
> create_object GOLD {
>   number_of_objects 6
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
>   number_of_objects 4
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 15
>   max_distance_to_players 20
>   min_distance_group_placement 7
>   max_distance_to_other_zones 7
> }
> create_object STONE {
>   number_of_objects 4
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 20
>   min_distance_group_placement 7
>   max_distance_to_other_zones 7
> }
> create_object TURKEY {
>   number_of_objects 1
>   number_of_groups 4
>   group_variance 1
>   group_placement_radius 3
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 18
> }
> ```

**Vitruvius:** The block `create_object FORAGE`, which opens on line 46, is never closed: its `}` is missing. From there on the script no longer says what you meant.

Put this in its place:

```rms
create_object FORAGE {
  number_of_objects 1
  number_of_groups 2
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 3
  max_distance_to_players 5
}
```

The checker is content with it now. Let the game have the last word.

---

### 85

> **They ask:** I think I mixed something up when I copied pieces together.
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
> create_object DORADO {
>   number_of_objects 19
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>   min_distance_group_placement 4
> }
> create_object TUNA {
>   number_of_objects 19
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 4
>   min_distance_group_placement 4
> }
> create_object SNAPPER {
>   number_of_objects 19
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>   min_distance_group_placement 4
> }
> create_object MARLIN2 {
>   number_of_objects 7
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
> create_object HAWK {
>   land_percent 10
>   number_of_objects 2
> }
> ```

**Vitruvius:** Line 85, `land_percent 10`, stands inside `create_object`, where it has no meaning. That word belongs inside `create_land`, `create_player_lands` or `create_terrain`. I took it out.

Put this in its place:

```rms
create_object HAWK {
  number_of_objects 2
}
```

The checker is content with it now. Let the game have the last word.

---

### 86

> **They ask:** The ground is not what I asked for.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain FOREST {
>   base_terrain GRASS2
>   number_of_clumps 11
>   spacing_to_other_terrain_types 2
>   land_percent 9
>   set_scale_by_groups
>   set_avoid_player_start_areas
> }
> create_terrain FOREST {
>   base_terrain DIRT
>   number_of_clumps 2
>   spacing_to_other_terrain_types 2
>   land_percent 1
>   set_scale_by_groups
>   set_avoid_player_start_areas
> }
>
> <CONNECTION_GENERATION>
> create_connect_all_lands {
>   replace_terrain WATER SHALLOW
>   replace_terrain MED_WATER SHALLOW
>   replace_terrain DEEP_WATR SHALLOW
>   terrain_cost WATER 7
>   terrain_cost MED_WATER 9
>   terrain_cost DEEP_WATER 15
>   terrain_cost FOREST 7
>   terrain_cost PINE_FOREST 7
>   terrain_cost BEACH 7
>   terrain_size WATER 5 0
>   terrain_size MED_WATER 5 0
>   terrain_size DEEP_WATER 5 0
>   terrain_size FOREST 0 0
>   terrain_size PINE_FOREST 0 0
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

**Vitruvius:** On line 23 the ground is called `DEEP_WATR`. There is no such terrain; the name is `DEEP_WATER`. The game does not complain about a name it does not know. It passes over it, or uses the last name that it did know, so the map looks wrong without an error.

This piece mended, and the rest can stay as it is:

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
  terrain_size WATER 5 0
  terrain_size MED_WATER 5 0
  terrain_size DEEP_WATER 5 0
  terrain_size FOREST 0 0
  terrain_size PINE_FOREST 0 0
}
```

Only the game can confirm it, so generate the map two or three times.

---

### 87

> **They ask:** I see no berries on my map, and nobody tells me why.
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
>   number_of_objects 1
>   number_of_groups 10
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 25
>   temp_min_distance_group_placement 20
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
> create_object HAWK {
>   number_of_objects 2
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

The checker is content with it now. Let the game have the last word.

---

### 88

> **They ask:** I want between 3 and 6 of these, by lot, and I get something odd.
>
> ```rms
> <ELEVATION_GENERATION>
> create_elevation 7 {
>   number_of_clumps 15
>   number_of_tiles 8000
>   set_scale_by_groups
>   set_scale_by_size
> }
>
> <TERRAIN_GENERATION>
> create_terrain PINE_FOREST {
>   land_percent 11
>   base_terrain SNOW
>   number_of_clumps 15
>   clumping_factor 25
>   spacing_to_other_terrain_types 2
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain SNOW_FOREST {
>   land_percent 1
>   base_terrain SNOW
>   number_of_clumps 100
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
>   number_of_objects rnd(3, 6)
>   number_of_groups 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 9
>   max_distance_to_players 11
> }
> create_object RELIC {
>   number_of_objects 1
>   number_of_groups 2
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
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
> create_object PINETREE {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 4
>   max_distance_to_players 5
>   min_distance_group_placement 2
> }
> ```

**Vitruvius:** In `create_object SHEEP` there is a space inside `rnd(3, 6)`. The game splits words at every space, so it must be written in one piece: `rnd(3,6)`.

So it should stand:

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

I have read it, not played it: generate it once and look.

---

### 89

> **They ask:** I love how this plays. Can it be the far north?
>
> ```rms
> <LAND_GENERATION>
> base_terrain DLC_DRYGRASS
> create_player_lands {
>   terrain_type SNOW
>   land_percent 24
>   base_size 12
>   border_fuzziness 20
>   clumping_factor 6
>   left_border 12
>   right_border 12
>   top_border 12
>   bottom_border 12
>   other_zone_avoidance_distance 14
>   base_elevation 7
>   set_zone_by_team
> }
>
> <TERRAIN_GENERATION>
> create_terrain DLC_FORESTDEAD {
>   base_terrain SNOW
>   land_percent 1
>   number_of_clumps 48
>   spacing_to_other_terrain_types 1
>   set_avoid_player_start_areas
> }
> create_terrain WATER {
>   base_terrain SNOW
>   land_percent 6
>   number_of_clumps 24
>   spacing_to_other_terrain_types 4
>   set_avoid_player_start_areas
> }
> create_terrain GRASS_SNOW {
>   base_terrain SNOW
>   land_percent 1
>   number_of_clumps 48
>   spacing_to_other_terrain_types 0
>   set_avoid_player_start_areas
> }
> ```

**Vitruvius:** Hiems venit: winter has come. Only names have changed; every number stands as it stood.

```rms
<LAND_GENERATION>
base_terrain SNOW
create_player_lands {
  terrain_type GRASS_SNOW
  land_percent 24
  base_size 12
  border_fuzziness 20
  clumping_factor 6
  left_border 12
  right_border 12
  top_border 12
  bottom_border 12
  other_zone_avoidance_distance 14
  base_elevation 7
  set_zone_by_team
}

<TERRAIN_GENERATION>
color_correction CC_WINTER
create_terrain SNOW_FOREST {
  base_terrain GRASS_SNOW
  land_percent 1
  number_of_clumps 48
  spacing_to_other_terrain_types 1
  set_avoid_player_start_areas
}
create_terrain WATER {
  base_terrain GRASS_SNOW
  land_percent 6
  number_of_clumps 24
  spacing_to_other_terrain_types 4
  set_avoid_player_start_areas
}
create_terrain DIRT_SNOW {
  base_terrain GRASS_SNOW
  land_percent 1
  number_of_clumps 48
  spacing_to_other_terrain_types 0
  set_avoid_player_start_areas
}
```

What I changed:
- `DLC_DRYGRASS` to `SNOW`
- `SNOW` to `GRASS_SNOW`
- `GRASS_SNOW` to `DIRT_SNOW`
- `DLC_FORESTDEAD` to `SNOW_FOREST`
- the light, with `color_correction CC_WINTER` (Definitive Edition only)

I left `WATER` alone. I also left the animals, for another beast may carry another amount of food. Generate it once and see whether the new colours please you.

---

### 90

> **They ask:** I see no berries on my map, and nobody tells me why.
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
>   number_of_objects 1
>   number_of_groups 10
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 25
>   temp_min_distance_group_placement 20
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
> create_object MACAW {
>   number_of_objects 2
> }
> ```

**Vitruvius:** Look at `create_object FORAGE`: `min_distance_to_players 12` is larger than `max_distance_to_players 10`. No tile lies both beyond 12 and within 10, so nothing is placed. The two numbers have changed places.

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

Only the game can confirm it, so generate the map two or three times.

---

### 91

> **They ask:** Count the relics for me, we are 8.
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
>   number_of_objects 1
>   number_of_groups 2
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 25
>   min_distance_group_placement 20
> }
> ```

**Vitruvius:** **2 relics** with 8 players, if the game finds room for all of them.

- 1 in each of 2 groups, once for the whole map: 1 × 2 = 2

---

### 92

> **They ask:** I think I mixed something up when I copied pieces together.
>
> ```rms
> <ELEVATION_GENERATION>
> create_elevation 5 {
>   base_terrain GRASS3
>   number_of_tiles 1250
>   number_of_clumps 24
>   set_scale_by_groups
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
>   land_percent 10
>   number_of_objects 4
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 9
>   max_distance_to_players 11
> }
> create_object RELIC {
>   number_of_objects 5
>   min_distance_to_players 25
>   set_gaia_object_only
>   temp_min_distance_group_placement 25
> }
> ```

**Vitruvius:** Line 26, `land_percent 10`, stands inside `create_object`, where it has no meaning. That word belongs inside `create_land`, `create_player_lands` or `create_terrain`. I took it out.

The mended piece:

```rms
create_object SHEEP {
  number_of_objects 4
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 11
}
```

Only the game can confirm it, so generate the map two or three times.

---

### 93

> **They ask:** Explain this script to me like I have never seen one.
>
> > *[Map of 3,719 characters, whole in the lesson itself.]*

**Vitruvius:** So stands the land, as the script orders it.

- **Woods:** pine forest of 10 percent in 12 clumps on grass
- **Ways between the lands:** a way that joins the members of each team; on it water becomes shallow, med water becomes shallow, deep water becomes shallow, beach becomes shallow
- **In the town:** one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
- **Near home:** 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 2 to 4 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
- **Out in the field:** 4 gold for each player, 25 to 35 tiles from the town
- **Beasts and the rest:** 10 dorado, more on larger maps; 10 tuna, more on larger maps; 10 snapper, more on larger maps; 4 marlin, more on larger maps; 25 shore fish, more on larger maps

There is gold beyond the home mines, so whoever holds the open ground may outlast the other. The home mines lie within 18 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

What the script cannot tell: whether you can wall easily, or how far the first trees really stand. The game grows those anew each time.

---

### 94

> **They ask:** I only added a comment, and now the rest is gone!
>
> ```rms
> <LAND_GENERATION>
> base_terrain WATER
> create_land {
>   terrain_type MED_WATER
>   base_size 1
>   number_of_tiles 5
>   land_position 58 100
> }
>
> create_land {
>   terrain_type MED_WATER
>   base_size 1
>   number_of_tiles 5
>   land_position 60 100
> }
>
> create_land {
>   terrain_type MED_WATER
>   base_size 2
>   number_of_tiles 5
>   land_position 61 99
> }
>
> create_land {
>   terrain_type MED_WATER
>   base_size 2
>   number_of_tiles 5
>   land_position 63 99
> }
>
> <TERRAIN_GENERATION>
> /* tournament version
> create_terrain WATER {
>   base_terrain MED_WATER
>   land_percent 30
>   number_of_clumps 99
> }
> create_terrain MED_WATER {
>   base_terrain WATER
>   land_percent 10
>   number_of_clumps 99
>   spacing_to_other_terrain_types 4
>   clumping_factor 1
>   terrain_mask 1
> }
> create_terrain MED_WATER {
>   base_terrain WATER
>   land_percent 10
>   number_of_clumps 99
>   spacing_to_other_terrain_types 3
>   clumping_factor 1
> }
> create_terrain MED_WATER {
>   base_terrain WATER
>   land_percent 10
>   number_of_clumps 99
>   spacing_to_other_terrain_types 2
>   clumping_factor 1
>   terrain_mask 2
> }
> create_terrain WATER {
>   base_terrain MED_WATER
>   land_percent 10
>   number_of_clumps 99
>   clumping_factor 1
>   terrain_mask 2
> }
>
> <OBJECTS_GENERATION>
> create_object TRANSPORT_SHIP {
>   set_place_for_every_player
>   max_distance_to_players 15
>   find_closest
>   avoid_forest_zone 3
>   min_distance_to_map_edge 1
> }
> ```

**Vitruvius:** The remark that begins on line 32 is never closed. Everything after `/*` is remark for the game until it meets `*/`, so the rest of your script is not read.

Put this in its place:

```rms
/* tournament version */
create_terrain WATER {
  base_terrain MED_WATER
  land_percent 30
  number_of_clumps 99
}
```

Fiat lux. Generate it and see.

---

### 95

> **They ask:** It works on one map size and is broken on the others.
>
> ```rms
> <ELEVATION_GENERATION>
> create_elevation 2 {
>   base_terrain DIRT
>   number_of_clumps 8
>   number_of_tiles 2800
>   set_scale_by_groups
>   enable_balanced_elevation
> }
>
> <TERRAIN_GENERATION>
> create_terrain JUNGLE {
>   base_terrain GRASS2
>   number_of_clumps 20
>   spacing_to_other_terrain_types 3
>   land_percent 12
>   set_scale_by_groups
>   clumping_factor 25
> }
> create_terrain FOREST {
>   base_terrain GRASS3
>   number_of_clumps 8
>   spacing_to_other_terrain_types 7
>   land_percent 5
>   set_scale_by_groups
> }
> create_terrain DLC_JUNGLELEAVES {
>   base_terrain GRASS2
>   land_percent 10
>   number_of_clumps 15
>   set_scale_by_groups
>   terrain_mask 1
> }
> if LARGE_MAP
> create_terrain DLC_JUNGLEGRASS {
>   base_terrain GRASS2
>   land_percent 10
>   number_of_clumps 15
>   set_scale_by_groups
>   terrain_mask 1
> }
>
> <OBJECTS_GENERATION>
> create_object RELIC {
>   number_of_objects 5
>   temp_min_distance_group_placement 35
>   min_distance_group_placement 1
>   avoid_forest_zone 1
> }
> ```

**Vitruvius:** Line 33 opens `if LARGE_MAP`, and no `endif` closes it. On every other size the game skips all that follows.

Put this in its place:

```rms
if LARGE_MAP
create_terrain DLC_JUNGLEGRASS {
  base_terrain GRASS2
  land_percent 10
  number_of_clumps 15
  set_scale_by_groups
  terrain_mask 1
}
endif
```

Only the game can confirm it, so generate the map two or three times.

---

### 96

> **They ask:** Since my last change the players start with nothing.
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
> <ELEVATION_GENERATION>
> create_elevation 3 {
>   number_of_clumps 15
>   number_of_tiles 3000
>   set_scale_by_groups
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
> create_object DORADO {
>   number_of_objects 10
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>   min_distance_group_placement 4
> }
> create_object TUNA {
>   number_of_objects 10
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 4
>   min_distance_group_placement 4
> }
> create_object SNAPPER {
>   number_of_objects 10
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>   min_distance_group_placement 4
> }
> create_object MARLIN1 {
>   number_of_objects 4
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

**Vitruvius:** The line `land_id 1` inside `create_player_lands` is the cause. A land with an id no longer counts as the land of a player for `set_place_for_every_player`, and every object placed in that way is lost. Use `land_id` only in `create_land`.

This piece mended, and the rest can stay as it is:

```rms
create_player_lands {
  terrain_type GRASS2
  land_percent 10
  base_size 14
  border_fuzziness 15
  clumping_factor 20
}
```

Only the game can confirm it, so generate the map two or three times.

---

### 97

> **They ask:** Write a short briefing for the players from this script.
>
> > *[Map of 4,018 characters, whole in the lesson itself.]*

**Vitruvius:** I have read it from top to bottom. This is what your players will meet.

- **The land:** desert everywhere; one desert land of 50 percent for each player; a grass 2 land of 25 percent as land 3
- **Woods:** palm desert of 5 percent in 100 clumps on desert, jungle of 3 percent in 20 clumps on grass 2
- **Near home:** 6 berries for each player, 10 to 12 tiles from the town; 2 groups of 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 10 to 22 tiles from the town; 2 boars, each apart for each player, 12 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town
- **Out in the field:** 2 relics, each apart, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
- **Beasts and the rest:** 2 jaguars for each player, 30 to 40 tiles from the town; 2 jaguars, each apart, more on larger maps, 40 to 120 tiles from the town; 2 palm trees for each player, 4 to 5 tiles from the town; 3 palm trees for each player, 6 to 8 tiles from the town; 25 shore fish, more on larger maps

There is gold beyond the home mines, so whoever holds the open ground may outlast the other. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 18 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

What the script cannot tell: whether you can wall easily, or how far the first trees really stand. The game grows those anew each time.

---

### 98

> **They ask:** It loads, but it looks nothing like what I wrote.
>
> > *[Map of 3,531 characters, whole in the lesson itself.]*

**Vitruvius:** The block `create_object PALMTREE`, which opens on line 135, is never closed: its `}` is missing. From there on the script no longer says what you meant.

This piece mended, and the rest can stay as it is:

```rms
create_object PALMTREE {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 5
  min_distance_group_placement 2
}
```

Try it in the game before you trust it; I can only read.

---

### 99

> **They ask:** why does this not work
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
> create_object TRANSPORT_SHIP {
>   set_place_for_every_player
>   max_ddistance_to_players 15
> }
> create_object SHORE_FISH {
>   number_of_objects 100
>   min_distance_group_placement 3
>   temp_min_distance_group_placement 7
>   set_gaia_object_only
>   set_scaling_to_map_size
> }
> create_object TUNA {
>   number_of_objects 100
>   set_gaia_object_only
>   min_distance_group_placement 5
>   set_scaling_to_map_size
>   max_distance_to_other_zones 3
> }
> ```

**Vitruvius:** On line 34 stands `max_ddistance_to_players`, which is no command. The name is `max_distance_to_players`. The game gives no warning: it passes over words that it does not know, and the setting is lost.

Put this in its place:

```rms
create_object TRANSPORT_SHIP {
  set_place_for_every_player
  max_distance_to_players 15
}
```

I have read it, not played it: generate it once and look.

---

### 100

> **They ask:** I love how this plays. Can it be the far north?
>
> ```rms
> <LAND_GENERATION>
> base_terrain GRASS
> create_land {
>   terrain_type WATER
>   land_percent 85
>   left_border 10
>   right_border 10
>   top_border 10
>   bottom_border 10
>   border_fuzziness 40
>   base_size 7
>   zone 16
> }
>
> create_land {
>   terrain_type GRASS2
>   land_percent 5
>   left_border 25
>   right_border 25
>   top_border 25
>   bottom_border 25
>   other_zone_avoidance_distance 10
>   zone 15
> }
>
> create_player_lands {
>   terrain_type GRASS
>   land_percent 50
>   base_size 9
>   other_zone_avoidance_distance 7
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
> create_elevation 7 {
>   base_terrain GRASS2
>   number_of_clumps 14
>   number_of_tiles 2000
>   set_scale_by_groups
>   set_scale_by_size
> }
>
> <TERRAIN_GENERATION>
> create_terrain PINE_FOREST {
>   base_terrain GRASS
>   spacing_to_other_terrain_types 3
>   land_percent 10
>   number_of_clumps 10
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain FOREST {
>   base_terrain GRASS
>   spacing_to_other_terrain_types 3
>   land_percent 4
>   number_of_clumps 20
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
>   spacing_to_other_terrain_types 2
>   land_percent 25
> }
> create_terrain MED_WATER {
>   base_terrain DEEP_WATER
>   number_of_clumps 5
>   spacing_to_other_terrain_types 1
>   land_percent 1
> }
> create_terrain GRASS3 {
>   base_terrain GRASS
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

**Vitruvius:** Hiems venit: winter has come. Only names have changed; every number stands as it stood.

```rms
<LAND_GENERATION>
base_terrain SNOW
create_land {
  terrain_type WATER
  land_percent 85
  left_border 10
  right_border 10
  top_border 10
  bottom_border 10
  border_fuzziness 40
  base_size 7
  zone 16
}

create_land {
  terrain_type GRASS_SNOW
  land_percent 5
  left_border 25
  right_border 25
  top_border 25
  bottom_border 25
  other_zone_avoidance_distance 10
  zone 15
}

create_player_lands {
  terrain_type SNOW
  land_percent 50
  base_size 9
  other_zone_avoidance_distance 7
}

<ELEVATION_GENERATION>
create_elevation 5 {
  base_terrain SNOW
  number_of_clumps 14
  number_of_tiles 2000
  set_scale_by_groups
  set_scale_by_size
}
create_elevation 7 {
  base_terrain GRASS_SNOW
  number_of_clumps 14
  number_of_tiles 2000
  set_scale_by_groups
  set_scale_by_size
}

<TERRAIN_GENERATION>
color_correction CC_WINTER
create_terrain SNOW_FOREST {
  base_terrain SNOW
  spacing_to_other_terrain_types 3
  land_percent 10
  number_of_clumps 10
  set_avoid_player_start_areas
  set_scale_by_groups
}
create_terrain SNOW_FOREST {
  base_terrain SNOW
  spacing_to_other_terrain_types 3
  land_percent 4
  number_of_clumps 20
  set_avoid_player_start_areas
  set_scale_by_groups
}
create_terrain MED_WATER {
  base_terrain WATER
  number_of_clumps 3
  spacing_to_other_terrain_types 1
  land_percent 40
}
create_terrain DEEP_WATER {
  base_terrain MED_WATER
  number_of_clumps 6
  spacing_to_other_terrain_types 2
  land_percent 25
}
create_terrain MED_WATER {
  base_terrain DEEP_WATER
  number_of_clumps 5
  spacing_to_other_terrain_types 1
  land_percent 1
}
create_terrain DIRT_SNOW {
  base_terrain SNOW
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
- `GRASS` to `SNOW`
- `GRASS2` to `GRASS_SNOW`
- `GRASS3` to `DIRT_SNOW`
- `PINE_FOREST` to `SNOW_FOREST`
- `FOREST` to `SNOW_FOREST`
- the light, with `color_correction CC_WINTER` (Definitive Edition only)

I left `DEEP_WATER`, `MED_WATER` and `WATER` alone. I also left the animals, for another beast may carry another amount of food. Generate it once and see whether the new colours please you.

---

### 101

> **They ask:** Count the sheep for me, we are 8.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object DEER {
>   number_of_objects 4
>   group_variance 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 19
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
>   max_distance_to_other_zones 7
> }
> ```

**Vitruvius:** **32 sheep** with 8 players, if the game finds room for all of them.

- 2 in each of 2 groups, for each of 8 players: 2 × 2 × 8 = 32

---

### 102

> **They ask:** We play this on Saturday. Can you tell the players in plain words what to expect?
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
>   number_of_objects 1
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
> create_object PALMTREE {
>   number_of_objects 3
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 4
>   max_distance_to_players 5
>   min_distance_group_placement 2
> }
> create_object PALMTREE {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 8
>   min_distance_group_placement 2
> }
> ```

**Vitruvius:** I have read it from top to bottom. This is what your players will meet.

- **Hills:** 100 hills of up to 2 steps on grass
- **Woods:** palm desert of 11 percent in 14 clumps on grass
- **Near home:** 2 groups of 7 gold for each player on grass, 13 to 16 tiles from the town; 2 groups of 5 stone for each player on grass, 14 to 18 tiles from the town; 2 sheep in each of 2 groups for each player on grass, 14 to 24 tiles from the town; 1 boar for each player, 15 to 19 tiles from the town; another 1 boar for each player, 15 to 19 tiles from the town
- **Out in the field:** 2 groups of 3 gold on grass, more on larger maps, at least 45 tiles from the towns; 3 stone on grass, more on larger maps, at least 45 tiles from the towns; 8 relics on desert, at least 25 tiles from the towns
- **Beasts and the rest:** 3 palm trees for each player, 4 to 5 tiles from the town; 2 palm trees for each player, 6 to 8 tiles from the town

There is gold beyond the home mines, so whoever holds the open ground may outlast the other. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 18 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

The shapes of woods and lands are left to chance, so for chokepoints and walls you must look at the map itself.

---

### 103

> **They ask:** Everything after one point is ignored. Where is the mistake?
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
> create_object JUNGLETREE {
>   number_of_objects 10
>   set_scaling_to_map_size
>   min_distance_group_placement 3
>   terrain_to_place_on GRASS2
> }
> ```

**Vitruvius:** The block `create_object SHORE_FISH`, which opens on line 94, is never closed: its `}` is missing. From there on the script no longer says what you meant.

So it should stand:

```rms
create_object SHORE_FISH {
  number_of_objects 25
  set_scaling_to_map_size
  min_distance_group_placement 5
  set_gaia_object_only
}
```

I have read it, not played it: generate it once and look.

---

### 104

> **They ask:** How many berry bushes are on this map with 8 players?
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
>   max_distance_to_players 55
>   min_distance_group_placement 10
>   terrain_to_place_on DESERT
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
>   terrain_to_place_on DESERT
> }
> create_object SHEEP {
>   number_of_objects 3
>   number_of_groups 4
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 50
>   terrain_to_place_on DESERT
> }
> create_object DEER {
>   number_of_objects 8
>   group_variance 1
>   group_placement_radius 3
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 11
>   max_distance_to_players 16
>   terrain_to_place_on DESERT
> }
> create_object JAVELINA {
>   number_of_objects 3
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 13
>   max_distance_to_players 30
>   terrain_to_place_on DESERT
> }
> create_object BOAR {
>   number_of_objects 1
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 18
>   terrain_to_place_on DESERT
> }
> ```

**Vitruvius:** **48 berry bushes** with 8 players, if the game finds room for all of them.

- 6, for each of 8 players: 6 × 8 = 48

---

[Next page](doctor_v1_05.md)
