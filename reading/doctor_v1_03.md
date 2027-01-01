# The map doctor: mended, explained, counted, and given a new look, page 3 of 15

### 55

> **They ask:** My random number is not random.
>
> ```rms
> <ELEVATION_GENERATION>
> create_elevation 7 {
>   base_terrain GRASS
>   number_of_clumps 14
>   number_of_tiles 1200
>   set_scale_by_groups
>   set_scale_by_size
> }
>
> <OBJECTS_GENERATION>
> create_object DEER {
>   number_of_objects 6
>   number_of_groups 2
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 35
>   min_distance_group_placement 5
> }
> create_object BOAR {
>   number_of_objects 2
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 35
>   min_distance_group_placement 5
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
> create_object RELIC {
>   number_of_objects rnd(4, 7)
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
> }
> create_object MACAW {
>   number_of_objects 4
> }
> create_object DORADO {
>   number_of_objects 5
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
> create_object SNAPPER {
>   number_of_objects 10
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 4
> }
> create_object SHORE_FISH {
>   number_of_objects 25
>   set_scaling_to_map_size
>   min_distance_group_placement 3
>   set_gaia_object_only
> }
> ```

**Vitruvius:** In `create_object RELIC` there is a space inside `rnd(4, 7)`. The game splits words at every space, so it must be written in one piece: `rnd(4,7)`.

The mended piece:

```rms
create_object RELIC {
  number_of_objects rnd(4,7)
  min_distance_to_players 25
  temp_min_distance_group_placement 20
}
```

Fiat lux. Generate it and see.

---

### 56

> **They ask:** I see no deer on my map, and nobody tells me why.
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
>   min_distance_to_players 24
>   max_distance_to_players 18
> }
> create_object RELIC {
>   number_of_objects 5
>   min_distance_to_players 25
>   set_gaia_object_only
>   temp_min_distance_group_placement 25
> }
> create_object WOLF {
>   number_of_objects 2
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 30
>   max_distance_to_players 40
> }
> create_object TUNA {
>   number_of_objects 100
>   set_gaia_object_only
>   temp_min_distance_group_placement 5
>   set_scaling_to_map_size
> }
> create_object SHORE_FISH {
>   number_of_objects 20
>   set_gaia_object_only
>   temp_min_distance_group_placement 7
>   set_scaling_to_map_size
> }
> ```

**Vitruvius:** Look at `create_object DEER`: `min_distance_to_players 24` is larger than `max_distance_to_players 18`. No tile lies both beyond 24 and within 18, so nothing is placed. The two numbers have changed places.

This piece mended, and the rest can stay as it is:

```rms
create_object DEER {
  number_of_objects 4
  set_place_for_every_player
  set_gaia_object_only
  set_loose_grouping
  min_distance_to_players 18
  max_distance_to_players 24
}
```

Only the game can confirm it, so generate the map two or three times.

---

### 57

> **They ask:** Count the berry bushes for me, we are 4.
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
>   number_of_objects 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 16
>   max_distance_to_players 22
> }
> ```

**Vitruvius:** **24 berry bushes** with 4 players, if the game finds room for all of them.

- 6, for each of 4 players: 6 × 4 = 24

---

### 58

> **They ask:** Since my last change the players start with nothing.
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
>   land_id 1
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
> create_object PINETREE {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 4
>   max_distance_to_players 5
>   min_distance_group_placement 2
> }
> ```

**Vitruvius:** The line `land_id 1` inside `create_player_lands` is the cause. A land with an id no longer counts as the land of a player for `set_place_for_every_player`, and every object placed in that way is lost. Use `land_id` only in `create_land`.

This piece mended, and the rest can stay as it is:

```rms
create_player_lands {
  terrain_type DESERT
  land_percent 50
  base_size 15
  border_fuzziness 20
  clumping_factor 20
  set_zone_randomly
  other_zone_avoidance_distance 5
}
```

Fiat lux. Generate it and see.

---

### 59

> **They ask:** I want between 5 and 8 of these, by lot, and I get something odd.
>
> ```rms
> <ELEVATION_GENERATION>
> create_elevation 7 {
>   base_terrain GRASS3
>   number_of_clumps 14
>   number_of_tiles 2000
>   set_scale_by_groups
>   set_scale_by_size
> }
>
> <TERRAIN_GENERATION>
> create_terrain SHALLOW {
>   base_terrain WATER
>   number_of_clumps 8
>   spacing_to_other_terrain_types 0
>   land_percent 8
>   set_scale_by_size
> }
> create_terrain WATER {
>   base_terrain GRASS3
>   spacing_to_other_terrain_types 5
>   land_percent 1
>   number_of_clumps 5
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain DIRT3 {
>   base_terrain GRASS3
>   number_of_clumps 8
>   spacing_to_other_terrain_types 0
>   land_percent 6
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
>   min_distance_to_players 5
>   max_distance_to_players 5
> }
> create_object SCOUT {
>   number_of_objects 1
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 8
> }
> create_object SHEEP {
>   number_of_objects 4
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 10
> }
> create_object SHIPWRECK {
>   number_of_objects 1
>   set_place_for_every_player
>   min_distance_to_players 7
>   max_distance_to_players 15
>   terrain_to_place_on BEACH
> }
> create_object SKELETON {
>   number_of_objects rnd(5, 8)
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 16
>   terrain_to_place_on DIRT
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
> create_object PALMTREE {
>   number_of_objects 3
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 8
>   min_distance_group_placement 2
> }
> create_object MACAW {
>   number_of_objects 6
>   set_scaling_to_map_size
> }
> create_object PALMTREE {
>   number_of_objects 100
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 8
> }
> ```

**Vitruvius:** In `create_object SKELETON` there is a space inside `rnd(5, 8)`. The game splits words at every space, so it must be written in one piece: `rnd(5,8)`.

So it should stand:

```rms
create_object SKELETON {
  number_of_objects rnd(5,8)
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 16
  terrain_to_place_on DIRT
  set_gaia_object_only
}
```

Try it in the game before you trust it; I can only read.

---

### 60

> **They ask:** I only added a comment, and now the rest is gone!
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain GRASS3 {
>   base_terrain GRASS
>   spacing_to_other_terrain_types 0
>   land_percent 4
>   number_of_clumps 16
>   set_avoid_player_start_areas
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
> /* looks better so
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
> ```

**Vitruvius:** The remark that begins on line 23 is never closed. Everything after `/*` is remark for the game until it meets `*/`, so the rest of your script is not read.

The mended piece:

```rms
/* looks better so */
create_object SCOUT {
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}
```

Fiat lux. Generate it and see.

---

### 61

> **They ask:** Count the boars for me, we are 2.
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
> ```

**Vitruvius:** **2 boars** with 2 players, if the game finds room for all of them.

- 1, for each of 2 players: 1 × 2 = 2

---

### 62

> **They ask:** Explain this script to me like I have never seen one.
>
> > *[Map of 3,751 characters, whole in the lesson itself.]*

**Vitruvius:** So stands the land, as the script orders it.

- **The land:** pine forest everywhere; a grass 2 land of 60 percent; one grass land of 20 percent for each player
- **Woods:** pine forest of 1 percent in 3 clumps on grass 2
- **Near home:** 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; another 1 boar for each player, 16 to 22 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town
- **Out in the field:** 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns; 5 relics, each apart, at least 25 tiles from the towns
- **Beasts and the rest:** 13 dorado, more on larger maps; 13 tuna, more on larger maps; 13 snapper, more on larger maps; 5 marlin, more on larger maps; 25 shore fish, more on larger maps; 2 pine trees for each player, 4 to 5 tiles from the town

There is gold beyond the home mines, so whoever holds the open ground may outlast the other. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 16 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

The shapes of woods and lands are left to chance, so for chokepoints and walls you must look at the map itself.

---

### 63

> **They ask:** no towns, no villagers, no gold at home. help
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
>   land_id 1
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
> create_object RELIC {
>   number_of_objects 1
>   number_of_groups 5
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 25
>   min_distance_group_placement 20
> }
> create_object OUTPOST {
>   number_of_objects 1
>   set_place_for_every_player
>   min_distance_to_players 13
>   max_distance_to_players 15
>   min_distance_group_placement 3
> }
> create_object ARCHERY_RANGE {
>   set_place_for_every_player
>   min_distance_to_players 8
>   max_distance_to_players 14
> }
> create_object HAWK {
>   number_of_objects 6
> }
> create_object MACAW {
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
> ```

**Vitruvius:** The line `land_id 1` inside `create_player_lands` is the cause. A land with an id no longer counts as the land of a player for `set_place_for_every_player`, and every object placed in that way is lost. Use `land_id` only in `create_land`.

The mended piece:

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

### 64

> **They ask:** The ground is not what I asked for.
>
> ```rms
> <LAND_GENERATION>
> base_terrain GRASS3
> create_player_lands {
>   terrain_type GRSS3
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
>   group_placement_radius 3
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 23
> }
> ```

**Vitruvius:** On line 4 the ground is called `GRSS3`. There is no such terrain; the name is `GRASS3`. The game does not complain about a name it does not know. It passes over it, or uses the last name that it did know, so the map looks wrong without an error.

So it should stand:

```rms
create_player_lands {
  terrain_type GRASS3
  land_percent 15
  base_size 9
  base_elevation 3
}
```

Only the game can confirm it, so generate the map two or three times.

---

### 65

> **They ask:** I ask for deer for every player, and I get nothing.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain PINE_FOREST {
>   base_terrain DIRT
>   land_percent 18
>   number_of_clumps 13
>   clumping_factor 25
>   spacing_to_other_terrain_types 5
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain DIRT3 {
>   base_terrain DIRT
>   number_of_clumps 24
>   spacing_to_other_terrain_types 0
>   land_percent 6
>   set_scale_by_size
> }
> create_terrain GRASS3 {
>   number_of_clumps 8
>   spacing_to_other_terrain_types 0
>   land_percent 6
>   set_scale_by_size
> }
> create_terrain DIRT3 {
>   number_of_clumps 24
>   spacing_to_other_terrain_types 0
>   land_percent 2
>   set_scale_by_size
> }
> create_terrain GRASS {
>   number_of_clumps 30
>   spacing_to_other_terrain_types 0
>   land_percent 2
>   set_scale_by_size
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

**Vitruvius:** In `create_object DEER` the line `set_gaia_object_only` is missing. No player can own deer, so `set_place_for_every_player` alone is not enough: the two lines go together.

So it should stand:

```rms
create_object DEER {
  number_of_objects 4
  group_variance 1
  group_placement_radius 3
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 30
}
```

I have read it, not played it: generate it once and look.

---

### 66

> **They ask:** The game gives no error, but something is not obeyed.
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
>   set_loose_ggrouping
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

**Vitruvius:** On line 60 stands `set_loose_ggrouping`, which is no command. The name is `set_loose_grouping`. The game gives no warning: it passes over words that it does not know, and the setting is lost.

The mended piece:

```rms
create_object BOAR {
  number_of_objects 1
  number_of_groups 2
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 22
}
```

I have read it, not played it: generate it once and look.

---

### 67

> **They ask:** Berries for each player does not work.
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
>   number_of_groups 3
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 25
>   min_distance_group_placement 20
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

Fiat lux. Generate it and see.

---

### 68

> **They ask:** what is on this map??
>
> > *[Map of 3,891 characters, whole in the lesson itself.]*

**Vitruvius:** I have read it from top to bottom. This is what your players will meet.

- **The land:** grass 3 everywhere; a water land of 24 percent; a water land of 16 percent; a water land of 10 percent; a water land of 14 percent
- **Hills:** 10 hills of up to 7 steps on grass 3, more on larger maps
- **Woods:** jungle of 9 percent in 17 clumps on grass 3, jungle of 5 percent in 7 clumps on grass 3
- **Near home:** 2 turkeys for each player, 16 to 20 tiles from the town; 7 berries for each player, 9 to 12 tiles from the town; 4 gold for each player, 10 to 14 tiles from the town; 3 gold for each player, 15 to 20 tiles from the town; 4 stone for each player, 10 to 20 tiles from the town; 7 deer for each player, 14 to 30 tiles from the town
- **Out in the field:** 2 relics, at least 25 tiles from the towns; 3 gold, at least 40 tiles from the towns
- **Beasts and the rest:** 1 jaguar for each player, 24 to 40 tiles from the town; 2 jungle trees for each player, 4 to 5 tiles from the town; 3 jungle trees for each player, 6 to 8 tiles from the town; 15 snapper, more on larger maps; 30 shore fish, more on larger maps; 6 macaw, more on larger maps

There is gold beyond the home mines, so whoever holds the open ground may outlast the other. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 20 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

How it plays, I cannot read here. Generate it a few times and walk round it.

---

### 69

> **They ask:** Some terrain is missing. I checked three times.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain WAER {
>   base_terrain ICE
>   land_percent 1
>   number_of_clumps 30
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
>   number_of_groups 1
>   number_of_objects 2
>   set_loose_grouping
>   set_place_for_every_player
>   min_distance_to_players 18
>   max_distance_to_players 24
>   set_gaia_object_only
> }
> create_object FORAGE {
>   number_of_groups 1
>   number_of_objects 4
>   set_tight_grouping
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 12
>   set_gaia_object_only
>   min_distance_group_placement 5
> }
> create_object BOAR {
>   number_of_groups 2
>   number_of_objects 1
>   set_tight_grouping
>   set_place_for_every_player
>   min_distance_to_players 15
>   max_distance_to_players 19
>   set_gaia_object_only
> }
> create_object BOAR {
>   number_of_groups 2
>   number_of_objects 1
>   set_tight_grouping
>   set_place_for_every_player
>   min_distance_to_players 30
>   max_distance_to_players 34
>   set_gaia_object_only
> }
> create_object FOREST_TREE {
>   number_of_objects 3
>   set_place_for_every_player
>   min_distance_to_players 4
>   max_distance_to_players 6
>   set_gaia_object_only
> }
> create_object FOREST_TREE {
>   number_of_objects 2
>   set_place_for_every_player
>   min_distance_to_players 8
>   max_distance_to_players 10
>   set_gaia_object_only
> }
> create_object WOLF {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 30
>   max_distance_to_players 40
> }
> ```

**Vitruvius:** On line 2 the ground is called `WAER`. There is no such terrain; the name is `WATER`. The game does not complain about a name it does not know. It passes over it, or uses the last name that it did know, so the map looks wrong without an error.

So it should stand:

```rms
create_terrain WATER {
  base_terrain ICE
  land_percent 1
  number_of_clumps 30
  set_scale_by_groups
}
```

The checker is content with it now. Let the game have the last word.

---

### 70

> **They ask:** 4 players. How many relics in all?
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

**Vitruvius:** **5 relics** with 4 players, if the game finds room for all of them.

- 5, once for the whole map

---

### 71

> **They ask:** Where is my wolves?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain FOREST {
>   base_terrain GRASS2
>   land_percent 18
>   number_of_clumps 23
>   set_scale_by_groups
>   set_avoid_player_start_areas
> }
> create_terrain LEAVES {
>   base_terrain GRASS2
>   land_percent 35
>   number_of_clumps 12
>   clumping_factor 40
>   set_scale_by_groups
>   set_avoid_player_start_areas
>   spacing_to_other_terrain_types 4
> }
>
> <OBJECTS_GENERATION>
> create_object WOLF {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 40
>   max_distance_to_players 30
> }
> create_object TREE_F {
>   number_of_objects 3
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 4
>   max_distance_to_players 6
> }
> create_object TREE_F {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 8
>   max_distance_to_players 10
> }
> create_object TREE_F {
>   number_of_objects 50
>   set_gaia_object_only
>   terrain_to_place_on GRASS2
> }
> create_object GRAVE {
>   number_of_groups 110
>   number_of_objects 6
>   set_loose_grouping
>   set_gaia_object_only
>   terrain_to_place_on LEAVES
>   set_scaling_to_map_size
> }
> create_object SKELETON {
>   number_of_groups 90
>   number_of_objects 6
>   set_loose_grouping
>   set_gaia_object_only
>   terrain_to_place_on LEAVES
>   set_scaling_to_map_size
> }
> ```

**Vitruvius:** Look at `create_object WOLF`: `min_distance_to_players 40` is larger than `max_distance_to_players 30`. No tile lies both beyond 40 and within 30, so nothing is placed. The two numbers have changed places.

So it should stand:

```rms
create_object WOLF {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 30
  max_distance_to_players 40
}
```

Fiat lux. Generate it and see.

---

### 72

> **They ask:** My random number is not random.
>
> > *[Map of 3,151 characters, whole in the lesson itself.]*

**Vitruvius:** In `create_object SHEEP` there is a space inside `rnd(1, 4)`. The game splits words at every space, so it must be written in one piece: `rnd(1,4)`.

So it should stand:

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

I have read it, not played it: generate it once and look.

---

### 73

> **They ask:** Write a short briefing for the players from this script.
>
> > *[Map of 3,550 characters, whole in the lesson itself.]*

**Vitruvius:** I have read it from top to bottom. This is what your players will meet.

- **The land:** leaves everywhere; one grass 2 land of 10 percent for each player
- **Hills:** 15 hills of up to 3 steps, more on larger maps
- **In the town:** one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
- **Near home:** 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
- **Out in the field:** 7 relics, each apart on shallow, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town
- **Beasts and the rest:** 10 dorado, more on larger maps; 10 tuna, more on larger maps; 10 snapper, more on larger maps; 4 marlin, more on larger maps; 25 shore fish, more on larger maps

There is gold beyond the home mines, so whoever holds the open ground may outlast the other. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 18 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

How it plays, I cannot read here. Generate it a few times and walk round it.

---

### 74

> **They ask:** what is on this map??
>
> > *[Map of 3,539 characters, whole in the lesson itself.]*

**Vitruvius:** A short briefing, taken from the script alone.

- **The land:** grass everywhere; one grass 3 land of 5 percent for each player
- **Ways between the lands:** a way that joins all players; on it pine forest becomes grass
- **In the town:** one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
- **Near home:** 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 2 to 4 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
- **Out in the field:** 3 relics, each apart, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town
- **Beasts and the rest:** 13 dorado, more on larger maps; 13 tuna, more on larger maps; 13 snapper, more on larger maps; 5 marlin, more on larger maps; 25 shore fish, more on larger maps

There is gold beyond the home mines, so whoever holds the open ground may outlast the other. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 18 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

The shapes of woods and lands are left to chance, so for chokepoints and walls you must look at the map itself.

---

### 75

> **They ask:** How many berry bushes are on this map with 2 players?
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
>   number_of_objects 7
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
> create_object FORAGE {
>   number_of_objects 6
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 7
>   max_distance_to_players 8
>   min_distance_group_placement 5
>   max_distance_to_other_zones 7
> }
> create_object GOLD {
>   number_of_objects 7
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 9
>   max_distance_to_players 12
>   min_distance_group_placement 6
>   max_distance_to_other_zones 7
> }
> ```

**Vitruvius:** **26 berry bushes** with 2 players, if the game finds room for all of them.

- 7, for each of 2 players: 7 × 2 = 14
- 6, for each of 2 players: 6 × 2 = 12

Together: 26.

---

### 76

> **They ask:** Count the gold mines for me, we are 4.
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
> ```

**Vitruvius:** **28 gold mines** with 4 players, if the game finds room for all of them.

- 7, for each of 4 players: 7 × 4 = 28

---

### 77

> **They ask:** I am casting a game on this map. Give me the facts.
>
> > *[Map of 3,885 characters, whole in the lesson itself.]*

**Vitruvius:** So stands the land, as the script orders it.

- **The land:** desert everywhere; one desert land of 50 percent for each player; a water land of 5 percent as land 3
- **Woods:** pine forest of 15 percent in 100 clumps on desert
- **Near home:** 2 groups of 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
- **Out in the field:** 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns; 3 relics, each apart, at least 25 tiles from the towns
- **Beasts and the rest:** 16 dorado, more on larger maps; 16 tuna, more on larger maps; 16 snapper, more on larger maps; 6 marlin, more on larger maps; 25 shore fish, more on larger maps; 2 pine trees for each player, 4 to 5 tiles from the town

There is gold beyond the home mines, so whoever holds the open ground may outlast the other. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 18 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

What the script cannot tell: whether you can wall easily, or how far the first trees really stand. The game grows those anew each time.

---

### 78

> **They ask:** We play this on Saturday. Can you tell the players in plain words what to expect?
>
> > *[Map of 4,294 characters, whole in the lesson itself.]*

**Vitruvius:** Here is what the script lays down.

- **Hills:** 30 hills of up to 7 steps on dirt, more on larger maps
- **Woods:** palm desert of 8 percent in 30 clumps on dirt, palm desert of 4 percent in 20 clumps on desert
- **Ways between the lands:** a way that joins all players; on it water becomes grass 2, beach becomes grass 2
- **Near home:** 2 groups of 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
- **Out in the field:** 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns; 5 relics, at least 25 tiles from the towns
- **Beasts and the rest:** 13 dorado, more on larger maps; 13 tuna, more on larger maps; 13 snapper, more on larger maps; 5 marlin, more on larger maps; 25 shore fish, more on larger maps; 2 pine trees for each player, 4 to 5 tiles from the town

There is gold beyond the home mines, so whoever holds the open ground may outlast the other. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 18 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

How it plays, I cannot read here. Generate it a few times and walk round it.

---

### 79

> **They ask:** what is on this map??
>
> > *[Map of 3,615 characters, whole in the lesson itself.]*

**Vitruvius:** I have read it from top to bottom. This is what your players will meet.

- **The land:** grass everywhere; one grass 2 land of 55 percent for each player
- **Woods:** pine forest of 6 percent in 15 clumps on grass 2
- **Near home:** 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
- **Out in the field:** 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
- **Beasts and the rest:** 4 macaw; 2 wolves for each player, 30 to 40 tiles from the town; 2 pine trees for each player, 4 to 5 tiles from the town; 3 pine trees for each player, 6 to 8 tiles from the town; 5 dorado, more on larger maps; 5 tuna, more on larger maps

There is gold beyond the home mines, so whoever holds the open ground may outlast the other. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 18 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

How it plays, I cannot read here. Generate it a few times and walk round it.

---

### 80

> **They ask:** I think I mixed something up when I copied pieces together.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object SHEEP {
>   land_percent 10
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
>   number_of_groups 3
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
>   set_gaia_object_only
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

**Vitruvius:** Line 3, `land_percent 10`, stands inside `create_object`, where it has no meaning. That word belongs inside `create_land`, `create_player_lands` or `create_terrain`. I took it out.

So it should stand:

```rms
create_object SHEEP {
  number_of_objects 2
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 30
}
```

Fiat lux. Generate it and see.

---

[Next page](doctor_v1_04.md)
