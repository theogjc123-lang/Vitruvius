# The map doctor: mended, explained, counted, and given a new look, page 1 of 15

### 1

> **They ask:** what is on this map??
>
> > *[Map of 4,486 characters, whole in the lesson itself.]*

**Vitruvius:** So stands the land, as the script orders it.

- **Hills:** 14 hills of up to 7 steps on grass, more on larger maps
- **Ways between the lands:** a way that joins the members of each team; on it grass becomes road 2, grass 2 becomes road 2, grass 3 becomes road 2, grass snow becomes road 2, dirt snow becomes road 2, snow becomes road 2
- **Near home:** 2 groups of 6 deer for each player, at least 35 tiles from the towns; 2 boars for each player, at least 35 tiles from the towns; 2 groups of 2 sheep for each player, 12 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town
- **Out in the field:** 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
- **Beasts and the rest:** 6 hawks; 4 macaw; 5 dorado, more on larger maps; 10 tuna, more on larger maps; 10 snapper, more on larger maps; 25 shore fish, more on larger maps

There is gold beyond the home mines, so whoever holds the open ground may outlast the other. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 18 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

The shapes of woods and lands are left to chance, so for chokepoints and walls you must look at the map itself.

---

### 2

> **They ask:** My friend sent me this. What kind of map is it?
>
> > *[Map of 4,025 characters, whole in the lesson itself.]*

**Vitruvius:** I have read it from top to bottom. This is what your players will meet.

- **The land:** water everywhere; one grass 2 land of 35 percent for each player; a grass 2 land of 1 percent as land 20; a grass 2 land of 1 percent as land 23; a grass 2 land of 1 percent as land 21
- **Woods:** pine forest of 6 percent in 15 clumps on grass 2
- **Near home:** 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 10 to 22 tiles from the town; 1 boar for each player, 12 to 22 tiles from the town; 2 berries for each player, 8 to 18 tiles from the town; 1 gold mine for each player, 12 to 16 tiles from the town; 4 stone for each player, 14 to 18 tiles from the town
- **Out in the field:** 2 groups of 3 gold on land 20, 2 stone on land 23, 5 gold on land 20, 5 gold on land 21, 6 stone on land 23
- **Beasts and the rest:** 18 salmon, more on larger maps; 10 snapper, more on larger maps; 30 shore fish, more on larger maps; 5 marlin, each apart, more on larger maps; 5 marlin, each apart, more on larger maps; 15 pine trees, more on larger maps, at least 8 tiles from the towns

There is gold beyond the home mines, so whoever holds the open ground may outlast the other. The home mines lie within 18 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

How it plays, I cannot read here. Generate it a few times and walk round it.

---

### 3

> **They ask:** I get the wrong terrain in one place.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain MED_WATER {
>   base_terrain WAER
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

**Vitruvius:** On line 3 the ground is called `WAER`. There is no such terrain; the name is `WATER`. The game does not complain about a name it does not know. It passes over it, or uses the last name that it did know, so the map looks wrong without an error.

So it should stand:

```rms
create_terrain MED_WATER {
  base_terrain WATER
  number_of_clumps 4
  land_percent 10
  spacing_to_other_terrain_types 4
  set_scale_by_groups
}
```

Fiat lux. Generate it and see.

---

### 4

> **They ask:** Nothing below my note happens any more.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain PINE_FOREST {
>   base_terrain GRASS2
>   number_of_clumps 15
>   land_percent 17
>   spacing_to_other_terrain_types 1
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
>   min_distance_to_players 12
>   max_distance_to_players 14
>   terrain_to_place_on WATER
> }
> create_object LUMBER_CAMP {
>   set_place_for_every_player
>   group_placement_radius 20
>   min_distance_to_players 0
>   max_distance_to_players 4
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
> /* tournament version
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

**Vitruvius:** The remark that begins on line 40 is never closed. Everything after `/*` is remark for the game until it meets `*/`, so the rest of your script is not read.

Put this in its place:

```rms
/* tournament version */
create_object OAKTREE {
  number_of_objects 2
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 9
  terrain_to_place_on GRASS3
}
```

Try it in the game before you trust it; I can only read.

---

### 5

> **They ask:** The players get no deer near home. Why not?
>
> > *[Map of 3,429 characters, whole in the lesson itself.]*

**Vitruvius:** In `create_object DEER` the line `set_gaia_object_only` is missing. No player can own deer, so `set_place_for_every_player` alone is not enough: the two lines go together.

So it should stand:

```rms
create_object DEER {
  number_of_objects 4
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 30
}
```

The checker is content with it now. Let the game have the last word.

---

### 6

> **They ask:** Nobody has a Town Center any more! I only gave the lands a number.
>
> > *[Map of 4,030 characters, whole in the lesson itself.]*

**Vitruvius:** The line `land_id 1` inside `create_player_lands` is the cause. A land with an id no longer counts as the land of a player for `set_place_for_every_player`, and every object placed in that way is lost. Use `land_id` only in `create_land`.

So it should stand:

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

Try it in the game before you trust it; I can only read.

---

### 7

> **They ask:** Nothing below my note happens any more.
>
> ```rms
> <LAND_GENERATION>
> base_terrain DIRT
> create_land {
>   terrain_type PALM_DESERT
>   land_percent 60
>   left_border 20
>   right_border 20
>   top_border 20
>   bottom_border 20
>   zone 16
> }
>
> create_land {
>   terrain_type WATER
>   land_percent 5
>   left_border 40
>   right_border 40
>   top_border 40
>   bottom_border 40
>   zone 15
> }
>
> /* changed this on Sunday
> create_player_lands {
>   terrain_type DIRT
>   land_percent 30
>   base_size 7
>   zone 1
>   other_zone_avoidance_distance 5
>   border_fuzziness 10
> }
>
> <TERRAIN_GENERATION>
> create_terrain MED_WATER {
>   base_terrain WATER
>   number_of_clumps 3
>   spacing_to_other_terrain_types 1
>   land_percent 2
> }
> create_terrain DEEP_WATER {
>   base_terrain MED_WATER
>   number_of_clumps 6
>   spacing_to_other_terrain_types 5
>   land_percent 1
> }
> create_terrain GRASS {
>   base_terrain DIRT
>   number_of_clumps 8
>   spacing_to_other_terrain_types 1
>   land_percent 4
>   set_scale_by_size
> }
> create_terrain DESERT {
>   base_terrain DIRT
>   number_of_clumps 24
>   spacing_to_other_terrain_types 1
>   land_percent 5
>   set_scale_by_size
> }
> create_terrain GRASS3 {
>   base_terrain DIRT
>   number_of_clumps 30
>   spacing_to_other_terrain_types 1
>   land_percent 2
>   set_scale_by_size
> }
> ```

**Vitruvius:** The remark that begins on line 23 is never closed. Everything after `/*` is remark for the game until it meets `*/`, so the rest of your script is not read.

This piece mended, and the rest can stay as it is:

```rms
/* changed this on Sunday */
create_player_lands {
  terrain_type DIRT
  land_percent 30
  base_size 7
  zone 1
  other_zone_avoidance_distance 5
  border_fuzziness 10
}
```

The checker is content with it now. Let the game have the last word.

---

### 8

> **They ask:** Nobody has a Town Center any more! I only gave the lands a number.
>
> ```rms
> <LAND_GENERATION>
> base_terrain WATER
> create_player_lands {
>   terrain_type SNOW
>   land_percent 30
>   base_size 15
>   border_fuzziness 10
>   clumping_factor 10
>   other_zone_avoidance_distance 10
>   left_border 7
>   right_border 7
>   top_border 7
>   bottom_border 7
>   land_id 1
> }
>
> <TERRAIN_GENERATION>
> create_terrain SNOW_FOREST {
>   land_percent 7
>   base_terrain SNOW
>   number_of_clumps 12
>   clumping_factor 20
>   spacing_to_other_terrain_types 5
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

So it should stand:

```rms
create_player_lands {
  terrain_type SNOW
  land_percent 30
  base_size 15
  border_fuzziness 10
  clumping_factor 10
  other_zone_avoidance_distance 10
  left_border 7
  right_border 7
  top_border 7
  bottom_border 7
}
```

Try it in the game before you trust it; I can only read.

---

### 9

> **They ask:** what is on this map??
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

**Vitruvius:** A short briefing, taken from the script alone.

- **The land:** water everywhere; one grass 2 land of 10 percent for each player
- **Woods:** palm desert of 18 percent in 100 clumps on desert
- **Near home:** 8 deer for each player, 6 to 16 tiles from the town; 2 gold for each player, 6 to 8 tiles from the town; 2 stone for each player, 6 to 8 tiles from the town
- **Out in the field:** 5 relics, at least 25 tiles from the towns; 80 groups of 5 gold, at least 30 tiles from the towns; 4 groups of 5 stone, at least 30 tiles from the towns
- **Beasts and the rest:** 3 groups of 5 oak trees for each player, 8 to 22 tiles from the town; 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 25 shore fish, more on larger maps

There is gold beyond the home mines, so whoever holds the open ground may outlast the other. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 8 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

How it plays, I cannot read here. Generate it a few times and walk round it.

---

### 10

> **They ask:** why does this not work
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
> create_object RELIC {
>   number_of_objects 1
>   number_of_groups 10
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 25
>   temp_min_distance_gruop_placement 20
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
> create_object MARLIN2 {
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
> create_object HAWK {
>   number_of_objects 2
> }
> ```

**Vitruvius:** On line 57 stands `temp_min_distance_gruop_placement`, which is no command. The name is `temp_min_distance_group_placement`. The game gives no warning: it passes over words that it does not know, and the setting is lost.

The mended piece:

```rms
create_object RELIC {
  number_of_objects 1
  number_of_groups 10
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 25
  temp_min_distance_group_placement 20
}
```

Try it in the game before you trust it; I can only read.

---

### 11

> **They ask:** This only works when I pick one size. Why?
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
> create_object MARLIN2 {
>   number_of_objects 6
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
> create_object MACAW {
>   number_of_objects 2
> }
> ```

**Vitruvius:** Line 87 opens `if GIGANTIC_MAP`, and no `endif` closes it. On every other size the game skips all that follows.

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

Fiat lux. Generate it and see.

---

### 12

> **They ask:** The players get no deer near home. Why not?
>
> ```rms
> <ELEVATION_GENERATION>
> create_elevation 7 {
>   base_terrain GRASS
>   number_of_clumps 14
>   number_of_tiles 2000
>   set_scale_by_groups
>   set_scale_by_size
> }
>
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
>   set_place_for_every_player
>   min_distance_to_players 8
>   min_distance_group_placement 4
> }
> create_object HAWK {
>   number_of_objects 4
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
>   number_of_objects 30
>   set_gaia_object_only
>   min_distance_to_players 8
>   set_scaling_to_map_size
> }
> create_object DORADO {
>   number_of_objects 10
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 4
> }
> create_object TUNA {
>   number_of_objects 10
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 4
> }
> ```

**Vitruvius:** In `create_object DEER` the line `set_gaia_object_only` is missing. No player can own deer, so `set_place_for_every_player` alone is not enough: the two lines go together.

This piece mended, and the rest can stay as it is:

```rms
create_object DEER {
  number_of_objects 4
  group_variance 1
  group_placement_radius 3
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 8
  min_distance_group_placement 4
}
```

I have read it, not played it: generate it once and look.

---

### 13

> **They ask:** My random number is not random.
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
>   number_of_objects rnd(21, 24)
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>   min_distance_group_placement 4
> }
> create_object MARLIN1 {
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

**Vitruvius:** In `create_object SNAPPER` there is a space inside `rnd(21, 24)`. The game splits words at every space, so it must be written in one piece: `rnd(21,24)`.

So it should stand:

```rms
create_object SNAPPER {
  number_of_objects rnd(21,24)
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 5
  min_distance_group_placement 4
}
```

The checker is content with it now. Let the game have the last word.

---

### 14

> **They ask:** Explain this script to me like I have never seen one.
>
> > *[Map of 3,271 characters, whole in the lesson itself.]*

**Vitruvius:** A short briefing, taken from the script alone.

- **The land:** grass everywhere; a grass 3 land of 60 percent
- **Woods:** pine forest of 10 percent in 12 clumps on grass, forest of 1 percent in 3 clumps on grass
- **Near home:** 3 gold for each player, 12 to 16 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 2 groups of 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 20 tiles from the town; another 1 boar for each player, 16 to 20 tiles from the town
- **Out in the field:** 2 groups of 4 stone, at least 40 tiles from the towns; 4 relics, each apart, at least 25 tiles from the towns
- **Beasts and the rest:** 16 dorado, more on larger maps; 16 tuna, more on larger maps; 16 snapper, more on larger maps; 6 marlin, more on larger maps; 25 shore fish, more on larger maps; 2 wolves for each player, 30 to 40 tiles from the town

This script lays no second gold in the field, so guard the home mine well. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 16 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

How it plays, I cannot read here. Generate it a few times and walk round it.

---

### 15

> **They ask:** I think I mixed something up when I copied pieces together.
>
> ```rms
> <ELEVATION_GENERATION>
> create_elevation 7 {
>   base_terrain DIRT
>   number_of_clumps 30
>   number_of_tiles 9500
>   set_scale_by_groups
>   set_scale_by_size
>   spacing 4
> }
>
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
> create_terrain MED_WATER {
>   base_terrain WATER
>   number_of_clumps 10
>   spacing_to_other_terrain_types 2
>   land_percent 40
> }
> create_terrain DEEP_WATER {
>   number_of_objects 5
>   base_terrain MED_WATER
>   number_of_clumps 6
>   spacing_to_other_terrain_types 3
>   land_percent 20
> }
> create_terrain GRASS3 {
>   base_terrain GRASS
>   number_of_clumps 24
>   spacing_to_other_terrain_types 1
>   land_percent 1
>   set_scale_by_size
> }
> ```

**Vitruvius:** Line 28, `number_of_objects 5`, stands inside `create_terrain`, where it has no meaning. That word belongs inside `create_object`. I took it out.

So it should stand:

```rms
create_terrain DEEP_WATER {
  base_terrain MED_WATER
  number_of_clumps 6
  spacing_to_other_terrain_types 3
  land_percent 20
}
```

The checker is content with it now. Let the game have the last word.

---

### 16

> **They ask:** why does this not work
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
>   set_agia_object_only
>   max_distance_to_other_zones 5
>   min_distance_group_placement 4
> }
> create_object MARLIN2 {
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

**Vitruvius:** On line 76 stands `set_agia_object_only`, which is no command. The name is `set_gaia_object_only`. The game gives no warning: it passes over words that it does not know, and the setting is lost.

Put this in its place:

```rms
create_object SNAPPER {
  number_of_objects 10
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 5
  min_distance_group_placement 4
}
```

The checker is content with it now. Let the game have the last word.

---

### 17

> **They ask:** The players get no deer near home. Why not?
>
> > *[Map of 3,292 characters, whole in the lesson itself.]*

**Vitruvius:** In `create_object DEER` the line `set_gaia_object_only` is missing. No player can own deer, so `set_place_for_every_player` alone is not enough: the two lines go together.

The mended piece:

```rms
create_object DEER {
  number_of_objects 2
  number_of_groups 3
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 10
  min_distance_group_placement 6
}
```

Only the game can confirm it, so generate the map two or three times.

---

### 18

> **They ask:** My map is suddenly empty after one point.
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
> /* do not touch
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
>   number_of_groups 2
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 25
>   temp_min_distance_group_placement 20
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
>   number_of_objects 2
> }
> ```

**Vitruvius:** The remark that begins on line 40 is never closed. Everything after `/*` is remark for the game until it meets `*/`, so the rest of your script is not read.

Put this in its place:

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

The checker is content with it now. Let the game have the last word.

---

### 19

> **They ask:** The players get no boars near home. Why not?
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
>   number_of_objects 3
>   number_of_groups 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 16
> }
> create_object BOAR {
>   number_of_objects 2
>   number_of_groups 1
>   set_loose_grouping
>   set_place_for_every_player
>   min_distance_to_players 9
>   max_distance_to_players 16
> }
> create_object RELIC {
>   number_of_objects 5
>   min_distance_to_players 25
>   temp_min_distance_group_placement 20
> }
> create_object HAWK {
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
> ```

**Vitruvius:** In `create_object BOAR` the line `set_gaia_object_only` is missing. No player can own boars, so `set_place_for_every_player` alone is not enough: the two lines go together.

This piece mended, and the rest can stay as it is:

```rms
create_object BOAR {
  number_of_objects 2
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 16
}
```

Try it in the game before you trust it; I can only read.

---

### 20

> **They ask:** This only works when I pick one size. Why?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DIRT3 {
>   base_terrain GRASS
>   set_avoid_player_start_areas
>   land_percent 8
>   number_of_clumps 34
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
> if LARGE_MAP
> create_object SNAPPER {
>   number_of_objects 19
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>   min_distance_group_placement 4
> }
> create_object MARLIN1 {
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
> ```

**Vitruvius:** Line 50 opens `if LARGE_MAP`, and no `endif` closes it. On every other size the game skips all that follows.

The mended piece:

```rms
if LARGE_MAP
create_object SNAPPER {
  number_of_objects 19
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 5
  min_distance_group_placement 4
}
endif
```

Try it in the game before you trust it; I can only read.

---

### 21

> **They ask:** Is every line here in its right place?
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
>   land_percent 10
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
>   terrain_to_place_on DESERT
> }
> create_object GOLD {
>   number_of_groups 6
>   number_of_objects 5
>   group_variance 1
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 40
>   min_distance_group_placement 9
>   terrain_to_place_on DESERT
> }
> create_object STONE {
>   number_of_groups 6
>   number_of_objects 4
>   group_variance 1
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 40
>   min_distance_group_placement 9
>   terrain_to_place_on DESERT
> }
> create_object HAWK {
>   number_of_objects 4
> }
> create_object SHORE_FISH {
>   number_of_objects 200
>   set_scaling_to_map_size
>   set_gaia_object_only
>   resource_delta 100
> }
> ```

**Vitruvius:** Line 14, `land_percent 10`, stands inside `create_object`, where it has no meaning. That word belongs inside `create_land`, `create_player_lands` or `create_terrain`. I took it out.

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
  terrain_to_place_on DESERT
}
```

Only the game can confirm it, so generate the map two or three times.

---

### 22

> **They ask:** Count the berry bushes for me, we are 8.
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
>   number_of_groups 1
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
> ```

**Vitruvius:** **48 berry bushes** with 8 players, if the game finds room for all of them.

- 6, for each of 8 players: 6 × 8 = 48

---

### 23

> **They ask:** Red leaves and brown ground, but play it exactly as before.
>
> > *[Map of 3,113 characters, whole in the lesson itself.]*

**Vitruvius:** The leaves have turned. Only names have changed; every number stands as it stood.

> *[Map of 3,171 characters, whole in the lesson itself.]*

What I changed:
- `GRASS2` to `LEAVES`
- `GRASS` to `GRASS3`
- `PINE_FOREST` to `DLC_FORESTAUTUMN`
- `FOREST` to `DLC_FORESTAUTUMN`
- `OAKTREE` to `DLC_AUTUMNTREE`
- the light, with `color_correction CC_AUTUMN` (Definitive Edition only)

I left `WATER` alone. I also left the animals, for another beast may carry another amount of food. Generate it once and see whether the new colours please you.

---

### 24

> **They ask:** We play this on Saturday. Can you tell the players in plain words what to expect?
>
> > *[Map of 3,111 characters, whole in the lesson itself.]*

**Vitruvius:** A short briefing, taken from the script alone.

- **The land:** desert everywhere; one desert land of 50 percent for each player; a grass 2 land of 25 percent as land 3
- **Woods:** palm desert of 5 percent in 100 clumps on desert, jungle of 3 percent in 20 clumps on grass 2
- **Near home:** 2 sheep for each player, 12 to 30 tiles from the town; 5 deer for each player, 10 to 22 tiles from the town; 1 boar for each player, 12 to 22 tiles from the town; 10 berries for each player, 8 to 18 tiles from the town; 4 gold for each player, 12 to 16 tiles from the town; 1 stone mine for each player, 14 to 18 tiles from the town
- **Out in the field:** 5 relics, each apart, at least 25 tiles from the towns
- **Beasts and the rest:** 1 outpost for each player, 13 to 15 tiles from the town; 1 archery range for each player, 8 to 14 tiles from the town; 6 hawks; 6 macaw; 2 jaguars for each player, 30 to 40 tiles from the town; 2 jaguars, each apart, more on larger maps, 40 to 120 tiles from the town

This script lays no second gold in the field, so guard the home mine well. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 18 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

How it plays, I cannot read here. Generate it a few times and walk round it.

---

### 25

> **They ask:** 2 players. How many relics in all?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object RELIC {
>   max_distance_to_other_zones 2
>   avoid_forest_zone 1
>   min_distance_to_players 25
>   set_circular_placement
>   min_distance_group_placement 1
>   number_of_objects 5
>   temp_min_distance_group_placement 38
> }
> create_object GOLD {
>   number_of_objects 4
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 30
>   max_distance_to_players 35
>   set_circular_placement
>   min_distance_group_placement 4
>   avoid_forest_zone 2
> }
> ```

**Vitruvius:** **5 relics** with 2 players, if the game finds room for all of them.

- 5, once for the whole map

---

### 26

> **They ask:** I want sand and palms, and the same game.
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
> create_object PINETREE {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 4
>   max_distance_to_players 5
>   min_distance_group_placement 2
> }
> ```

**Vitruvius:** Sand and palms, and the same game beneath them. Only names have changed; every number stands as it stood.

```rms
<LAND_GENERATION>
base_terrain PALM_DESERT
create_land {
  terrain_type DESERT
  land_percent 60
  base_size 10
  left_border 18
  right_border 18
  top_border 18
  bottom_border 18
  zone 1
}

create_player_lands {
  terrain_type DIRT3
  land_percent 20
  base_size 12
  left_border 3
  right_border 3
  top_border 3
  bottom_border 3
  border_fuzziness 1
  other_zone_avoidance_distance 30
}

<TERRAIN_GENERATION>
color_correction CC_DESERT
create_terrain PALM_DESERT {
  base_terrain DESERT
  spacing_to_other_terrain_types 5
  land_percent 1
  number_of_clumps 3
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
  number_of_groups 5
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 25
  min_distance_group_placement 20
}
create_object DORADO {
  number_of_objects 13
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 5
  min_distance_group_placement 4
}
create_object TUNA {
  number_of_objects 13
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 4
  min_distance_group_placement 4
}
create_object SNAPPER {
  number_of_objects 13
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 5
  min_distance_group_placement 4
}
create_object MARLIN1 {
  number_of_objects 5
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 10
  max_distance_to_other_zones 7
}
create_object SHORE_FISH {
  number_of_objects 25
  set_scaling_to_map_size
  min_distance_group_placement 5
  set_gaia_object_only
}
create_object PALMTREE {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 5
  min_distance_group_placement 2
}
```

What I changed:
- `GRASS2` to `DESERT`
- `GRASS` to `DIRT3`
- `PINE_FOREST` to `PALM_DESERT`
- `PINETREE` to `PALMTREE`
- the light, with `color_correction CC_DESERT` (Definitive Edition only)

Generate it once and see whether the new colours please you.

---

### 27

> **They ask:** This only works when I pick one size. Why?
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
> if HUGE_MAP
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
>   number_of_objects 1
>   number_of_groups 7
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
> ```

**Vitruvius:** Line 11 opens `if HUGE_MAP`, and no `endif` closes it. On every other size the game skips all that follows.

This piece mended, and the rest can stay as it is:

```rms
if HUGE_MAP
create_object DEER {
  number_of_objects 4
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 30
}
endif
```

Fiat lux. Generate it and see.

---

[Next page](doctor_v1_02.md)
