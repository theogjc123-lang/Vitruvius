# The map doctor: mended, explained, counted, and given a new look, page 10 of 15

### 228

> **They ask:** We play this on Saturday. Can you tell the players in plain words what to expect?
>
> > *[Map of 4,888 characters, whole in the lesson itself.]*

**Vitruvius:** A short briefing, taken from the script alone.

- **Woods:** pine forest of 1 percent in 100 clumps on grass 3, forest of 15 percent in 15 clumps on grass
- **Ways between the lands:** a way that joins the members of each team; on it grass becomes road 2, grass 2 becomes road 2, grass 3 becomes road 2, grass snow becomes road 2, dirt snow becomes road 2, snow becomes road 2
- **In the town:** one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
- **Near home:** 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
- **Beasts and the rest:** 19 dorado, more on larger maps; 19 tuna, more on larger maps; 19 snapper, more on larger maps; 7 marlin, more on larger maps; 25 shore fish, more on larger maps; 2 pine trees for each player, 4 to 5 tiles from the town

The home mines lie within 18 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

The shapes of woods and lands are left to chance, so for chokepoints and walls you must look at the map itself.

---

### 229

> **They ask:** Give this an autumn look, please.
>
> > *[Map of 3,161 characters, whole in the lesson itself.]*

**Vitruvius:** The leaves have turned. Only names have changed; every number stands as it stood.

> *[Map of 3,218 characters, whole in the lesson itself.]*

What I changed:
- `DIRT` to `LEAVES`
- `DESERT` to `GRASS3`
- `DIRT3` to `DIRT`
- `PALM_DESERT` to `DLC_FORESTAUTUMN`
- `PALMTREE` to `DLC_AUTUMNTREE`
- the light, with `color_correction CC_AUTUMN` (Definitive Edition only)

I left `DEEP_WATER`, `MED_WATER` and `WATER` alone. Generate it once and see whether the new colours please you.

---

### 230

> **They ask:** It loads, but it looks nothing like what I wrote.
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
>   number_of_objects 7
>   number_of_groups 1
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_group_placement 7
>   max_distance_to_other_zones 3
>   place_on_specific_land_id 100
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

**Vitruvius:** The block `create_object GOLD`, which opens on line 29, is never closed: its `}` is missing. From there on the script no longer says what you meant.

The mended piece:

```rms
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
```

Only the game can confirm it, so generate the map two or three times.

---

### 231

> **They ask:** I am casting a game on this map. Give me the facts.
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
> <ELEVATION_GENERATION>
> create_elevation 4 {
>   base_terrain GRASS
>   number_of_clumps 15
>   number_of_tiles 800
>   set_scale_by_groups
>   set_scale_by_size
> }
>
> <TERRAIN_GENERATION>
> create_terrain PINE_FOREST {
>   base_terrain GRASS
>   spacing_to_other_terrain_types 0
>   land_percent 4
>   number_of_clumps 6
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain FOREST {
>   base_terrain LEAVES
>   number_of_clumps 10
>   spacing_to_other_terrain_types 2
>   number_of_tiles 20
>   set_avoid_player_start_areas
>   set_scale_by_size
> }
> create_terrain PINE_FOREST {
>   base_terrain FOREST
>   land_percent 8
>   number_of_clumps 100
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
>   max_distance_to_players 24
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
>   max_distance_to_players 26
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
> create_object GOLD {
>   number_of_groups 3
>   number_of_objects 3
>   group_variance 1
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 45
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
>   min_distance_to_players 30
>   temp_min_distance_group_placement 25
> }
> ```

**Vitruvius:** A short briefing, taken from the script alone.

- **The land:** grass everywhere; one leaves land of 16 percent for each player; a forest land of 90 percent
- **Hills:** 15 hills of up to 4 steps on grass, more on larger maps
- **Woods:** pine forest of 4 percent in 6 clumps on grass, forest of 20 tiles in 10 clumps on leaves, pine forest of 8 percent in 100 clumps on forest
- **Near home:** 2 sheep for each player, 12 to 24 tiles from the town; 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 26 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town
- **Out in the field:** 3 groups of 3 gold, at least 45 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns; 5 relics, at least 30 tiles from the towns

There is gold beyond the home mines, so whoever holds the open ground may outlast the other. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 18 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

How it plays, I cannot read here. Generate it a few times and walk round it.

---

### 232

> **They ask:** It works on one map size and is broken on the others.
>
> ```rms
> <LAND_GENERATION>
> base_terrain GRASS
> create_player_lands {
>   terrain_type GRASS3
>   land_percent 5
>   base_size 12
>   border_fuzziness 20
>   clumping_factor 10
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
> if HUGE_MAP
> create_object RELIC {
>   number_of_objects 1
>   number_of_groups 3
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

**Vitruvius:** Line 37 opens `if HUGE_MAP`, and no `endif` closes it. On every other size the game skips all that follows.

So it should stand:

```rms
if HUGE_MAP
create_object RELIC {
  number_of_objects 1
  number_of_groups 3
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 25
  temp_min_distance_group_placement 20
}
endif
```

I have read it, not played it: generate it once and look.

---

### 233

> **They ask:** I added one line and it changes nothing.
>
> ```rms
> <LAND_GENERATION>
> base_terrain WATER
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
>   number_of_clumps 4
>   terrain_type GRASS
>   land_percent 20
>   base_size 12
>   left_border 5
>   right_border 5
>   top_border 5
>   bottom_border 5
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
> ```

**Vitruvius:** Line 15, `number_of_clumps 4`, stands inside `create_player_lands`, where it has no meaning. That word belongs inside `create_terrain` or `create_elevation`. I took it out.

The mended piece:

```rms
create_player_lands {
  terrain_type GRASS
  land_percent 20
  base_size 12
  left_border 5
  right_border 5
  top_border 5
  bottom_border 5
  border_fuzziness 1
  other_zone_avoidance_distance 30
}
```

Fiat lux. Generate it and see.

---

### 234

> **They ask:** What does this map give each player? No code please.
>
> > *[Map of 3,335 characters, whole in the lesson itself.]*

**Vitruvius:** I have read it from top to bottom. This is what your players will meet.

- **The land:** grass everywhere; one grass 3 land of 5 percent for each player
- **Ways between the lands:** a way that joins all players; on it pine forest becomes grass
- **In the town:** one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
- **Near home:** 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
- **Out in the field:** 4 gold for each player, 25 to 35 tiles from the town
- **Beasts and the rest:** 13 dorado, more on larger maps; 13 tuna, more on larger maps; 13 snapper, more on larger maps; 5 marlin, more on larger maps; 25 shore fish, more on larger maps

There is gold beyond the home mines, so whoever holds the open ground may outlast the other. The home mines lie within 18 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

What the script cannot tell: whether you can wall easily, or how far the first trees really stand. The game grows those anew each time.

---

### 235

> **They ask:** Write a short briefing for the players from this script.
>
> > *[Map of 4,753 characters, whole in the lesson itself.]*

**Vitruvius:** Here is what the script lays down.

- **The land:** pine forest everywhere; a grass 2 land of 60 percent; one grass land of 20 percent for each player
- **Woods:** bamboo of 1 percent in 3 clumps on grass 2
- **Ways between the lands:** a way that joins all players; on it water becomes shallow, med water becomes shallow, deep water becomes shallow, forest becomes grass, pine forest becomes grass, bamboo becomes grass
- **Near home:** 6 berries for each player, 10 to 12 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 2 groups of 2 sheep for each player, 14 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town
- **Out in the field:** 5 relics on grass 2; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
- **Beasts and the rest:** 2 wolves for each player, 30 to 40 tiles from the town; 2 bamboo trees for each player, 4 to 5 tiles from the town; 3 pine trees for each player, 6 to 8 tiles from the town; 6 hawks, more on larger maps; 3 groups of 2 wolves, more on larger maps, 40 to 120 tiles from the town; 30 bamboo trees, more on larger maps, at least 8 tiles from the towns

There is gold beyond the home mines, so whoever holds the open ground may outlast the other. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 18 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

How it plays, I cannot read here. Generate it a few times and walk round it.

---

### 236

> **They ask:** I am casting a game on this map. Give me the facts.
>
> > *[Map of 3,200 characters, whole in the lesson itself.]*

**Vitruvius:** A short briefing, taken from the script alone.

- **The land:** grass 3 everywhere; one grass 3 land of 15 percent for each player
- **Hills:** 24 hills of up to 5 steps on grass 3, more on larger maps
- **Woods:** pine forest of 15 percent in 45 clumps on grass 3
- **In the town:** one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
- **Near home:** 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 12 to 16 tiles from the town; 2 groups of 2 sheep for each player, 14 to 30 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 2 boars for each player, 16 to 22 tiles from the town; 4 deer for each player, 14 to 23 tiles from the town
- **Out in the field:** 5 relics, at least 25 tiles from the towns
- **Beasts and the rest:** 2 wolves for each player, 30 to 40 tiles from the town; 2 pine forest trees for each player, 4 to 5 tiles from the town; 3 pine forest trees for each player, 6 to 8 tiles from the town; 30 salmon, more on larger maps; 20 shore fish, more on larger maps

This script lays no second gold in the field, so guard the home mine well. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 16 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

What the script cannot tell: whether you can wall easily, or how far the first trees really stand. The game grows those anew each time.

---

### 237

> **They ask:** 6 players. How many gold mines in all?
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
>   number_of_objects 1
>   number_of_groups 3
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

**Vitruvius:** **66 gold mines** with 6 players, if the game finds room for all of them.

- 7, for each of 6 players: 7 × 6 = 42
- 4, for each of 6 players: 4 × 6 = 24

Together: 66.

---

### 238

> **They ask:** On some sizes half of it is gone.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain PINE_FOREST {
>   base_terrain DIRT
>   spacing_to_other_terrain_types 5
>   land_percent 12
>   number_of_clumps 20
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain SNOW_FOREST {
>   base_terrain PINE_FOREST
>   land_percent 3
>   number_of_clumps 30
>   set_scale_by_groups
> }
>
> <OBJECTS_GENERATION>
> if HUGE_MAP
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

**Vitruvius:** Line 18 opens `if HUGE_MAP`, and no `endif` closes it. On every other size the game skips all that follows.

Put this in its place:

```rms
if HUGE_MAP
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
endif
```

Try it in the game before you trust it; I can only read.

---

### 239

> **They ask:** Where is my deer?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain PINE_FOREST {
>   base_terrain GRASS
>   spacing_to_other_terrain_types 0
>   land_percent 4
>   number_of_clumps 6
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain FOREST {
>   base_terrain LEAVES
>   number_of_clumps 10
>   spacing_to_other_terrain_types 2
>   number_of_tiles 20
>   set_avoid_player_start_areas
>   set_scale_by_size
> }
> create_terrain PINE_FOREST {
>   base_terrain FOREST
>   land_percent 8
>   number_of_clumps 100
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
>   max_distance_to_players 24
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
>   min_distance_to_players 26
>   max_distance_to_players 14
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
> create_object GOLD {
>   number_of_groups 3
>   number_of_objects 3
>   group_variance 1
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 45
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
>   min_distance_to_players 30
>   temp_min_distance_group_placement 25
> }
> ```

**Vitruvius:** Look at `create_object DEER`: `min_distance_to_players 26` is larger than `max_distance_to_players 14`. No tile lies both beyond 26 and within 14, so nothing is placed. The two numbers have changed places.

So it should stand:

```rms
create_object DEER {
  number_of_objects 4
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 26
}
```

Fiat lux. Generate it and see.

---

### 240

> **They ask:** Everything after one point is ignored. Where is the mistake?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain MED_WATER {
>   base_terrain WATER
>   number_of_clumps 12
>   spacing_to_other_terrain_types 2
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
>   spacing_to_other_terrain_types 2
>   land_percent 25
> }
> create_terrain DEEP_WATER {
>   base_terrain MED_WATER
>   number_of_clumps 30
>   spacing_to_other_terrain_types 1
>   land_percent 1
> create_terrain MED_WATER {
>   base_terrain DEEP_WATER
>   number_of_clumps 30
>   spacing_to_other_terrain_types 1
>   land_percent 1
> }
> ```

**Vitruvius:** The block `create_terrain DEEP_WATER`, which opens on line 20, is never closed: its `}` is missing. From there on the script no longer says what you meant.

This piece mended, and the rest can stay as it is:

```rms
create_terrain DEEP_WATER {
  base_terrain MED_WATER
  number_of_clumps 30
  spacing_to_other_terrain_types 1
  land_percent 1
}
```

Fiat lux. Generate it and see.

---

### 241

> **They ask:** I am casting a game on this map. Give me the facts.
>
> > *[Map of 3,578 characters, whole in the lesson itself.]*

**Vitruvius:** Here is what the script lays down.

- **Hills:** 15 hills of up to 6 steps, more on larger maps
- **Woods:** forest of 16 percent in 10 clumps on grass 2
- **In the town:** one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
- **Near home:** 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
- **Out in the field:** 7 relics, each apart, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town
- **Beasts and the rest:** 10 dorado, more on larger maps; 10 tuna, more on larger maps; 10 snapper, more on larger maps; 4 marlin, more on larger maps; 25 shore fish, more on larger maps

There is gold beyond the home mines, so whoever holds the open ground may outlast the other. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 18 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

What the script cannot tell: whether you can wall easily, or how far the first trees really stand. The game grows those anew each time.

---

### 242

> **They ask:** The ground is not what I asked for.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain MED_WATER {
>   base_terrain WATR
>   land_percent 40
>   spacing_to_other_terrain_types 3
>   number_of_clumps 20
> }
> create_terrain DEEP_WATER {
>   base_terrain MED_WATER
>   land_percent 40
>   spacing_to_other_terrain_types 4
>   number_of_clumps 10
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
> create_object PINETREE {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 4
>   max_distance_to_players 5
>   min_distance_group_placement 2
> }
> ```

**Vitruvius:** On line 3 the ground is called `WATR`. There is no such terrain; the name is `WATER`. The game does not complain about a name it does not know. It passes over it, or uses the last name that it did know, so the map looks wrong without an error.

This piece mended, and the rest can stay as it is:

```rms
create_terrain MED_WATER {
  base_terrain WATER
  land_percent 40
  spacing_to_other_terrain_types 3
  number_of_clumps 20
}
```

Try it in the game before you trust it; I can only read.

---

### 243

> **They ask:** An African savannah look for this one, with the same numbers.
>
> ```rms
> <LAND_GENERATION>
> base_terrain SNOW
> create_land {
>   terrain_type DIRT3
>   land_percent 80
>   left_border 24
>   right_border 24
>   top_border 24
>   bottom_border 24
>   border_fuzziness 14
>   base_elevation 3
> }
>
> create_player_lands {
>   terrain_type SNOW
>   land_percent 6
>   base_size 12
>   border_fuzziness 1
>   clumping_factor 15
>   left_border 8
>   right_border 8
>   top_border 8
>   bottom_border 8
>   other_zone_avoidance_distance 0
>   base_elevation 0
>   set_zone_by_team
>   circle_radius 31
> }
>
> <TERRAIN_GENERATION>
> create_terrain DLC_FORESTDEAD {
>   base_terrain SNOW
>   land_percent 2
>   number_of_clumps 32
>   spacing_to_other_terrain_types 2
>   set_avoid_player_start_areas
> }
> create_terrain DLC_FORESTDEAD {
>   base_terrain DIRT3
>   land_percent 3
>   number_of_clumps 180
>   spacing_to_other_terrain_types 3
>   set_avoid_player_start_areas
> }
> create_terrain GRASS {
>   base_terrain SNOW
>   land_percent 3
>   number_of_clumps 8
>   spacing_to_other_terrain_types 0
>   set_avoid_player_start_areas
>   height_limits 0 0
>   terrain_mask 1
> }
> create_terrain GRASS {
>   base_terrain SNOW
>   land_percent 7
>   number_of_clumps 40
>   spacing_to_other_terrain_types 4
>   set_avoid_player_start_areas
>   terrain_mask 1
> }
> ```

**Vitruvius:** Dry grass and acacias, and the same bones. Only names have changed; every number stands as it stood.

```rms
<LAND_GENERATION>
base_terrain DLC_SAVANNAH
create_land {
  terrain_type DLC_DRYGRASS
  land_percent 80
  left_border 24
  right_border 24
  top_border 24
  bottom_border 24
  border_fuzziness 14
  base_elevation 3
}

create_player_lands {
  terrain_type DLC_SAVANNAH
  land_percent 6
  base_size 12
  border_fuzziness 1
  clumping_factor 15
  left_border 8
  right_border 8
  top_border 8
  bottom_border 8
  other_zone_avoidance_distance 0
  base_elevation 0
  set_zone_by_team
  circle_radius 31
}

<TERRAIN_GENERATION>
color_correction CC_SAVANNAH
create_terrain DLC_ACACIAFOREST {
  base_terrain DLC_SAVANNAH
  land_percent 2
  number_of_clumps 32
  spacing_to_other_terrain_types 2
  set_avoid_player_start_areas
}
create_terrain DLC_ACACIAFOREST {
  base_terrain DLC_DRYGRASS
  land_percent 3
  number_of_clumps 180
  spacing_to_other_terrain_types 3
  set_avoid_player_start_areas
}
create_terrain DIRT3 {
  base_terrain DLC_SAVANNAH
  land_percent 3
  number_of_clumps 8
  spacing_to_other_terrain_types 0
  set_avoid_player_start_areas
  height_limits 0 0
  terrain_mask 1
}
create_terrain DIRT3 {
  base_terrain DLC_SAVANNAH
  land_percent 7
  number_of_clumps 40
  spacing_to_other_terrain_types 4
  set_avoid_player_start_areas
  terrain_mask 1
}
```

What I changed:
- `SNOW` to `DLC_SAVANNAH`
- `DIRT3` to `DLC_DRYGRASS`
- `GRASS` to `DIRT3`
- `DLC_FORESTDEAD` to `DLC_ACACIAFOREST`
- the light, with `color_correction CC_SAVANNAH` (Definitive Edition only)

Generate it once and see whether the new colours please you.

---

### 244

> **They ask:** I see no skeleton on my map, and nobody tells me why.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain JUNGLE {
>   base_terrain DIRT
>   spacing_to_other_terrain_types 5
>   land_percent 1
>   number_of_clumps 6
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain JUNGLE {
>   base_terrain GRASS3
>   spacing_to_other_terrain_types 5
>   land_percent 12
>   number_of_clumps 15
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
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
> create_object FORAGE {
>   number_of_objects 6
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 8
>   max_distance_to_players 10
>   min_distance_group_placement 6
> }
> create_object GOLD {
>   number_of_objects 5
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 8
>   max_distance_to_players 11
>   min_distance_group_placement 7
>   max_distance_to_other_zones 7
> }
> create_object TURKEY {
>   number_of_objects 2
>   number_of_groups 2
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 35
>   min_distance_group_placement 5
> }
> create_object DEER {
>   number_of_objects 4
>   group_variance 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 19
> }
> create_object SHIPWRECK {
>   number_of_objects 1
>   set_place_for_every_player
>   min_distance_to_players 7
>   max_distance_to_players 15
>   terrain_to_place_on BEACH
> }
> create_object SKELETON {
>   number_of_objects 6
>   set_place_for_every_player
>   min_distance_to_players 16
>   max_distance_to_players 6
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

**Vitruvius:** Look at `create_object SKELETON`: `min_distance_to_players 16` is larger than `max_distance_to_players 6`. No tile lies both beyond 16 and within 6, so nothing is placed. The two numbers have changed places.

So it should stand:

```rms
create_object SKELETON {
  number_of_objects 6
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 16
  terrain_to_place_on DIRT
  set_gaia_object_only
}
```

Try it in the game before you trust it; I can only read.

---

### 245

> **They ask:** Nothing below my note happens any more.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain FOREST {
>   land_percent 7
>   number_of_clumps 14
>   clumping_factor 25
>   spacing_to_other_terrain_types 3
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> /* looks better so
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
> ```

**Vitruvius:** The remark that begins on line 10 is never closed. Everything after `/*` is remark for the game until it meets `*/`, so the rest of your script is not read.

Put this in its place:

```rms
/* looks better so */
create_terrain FOREST {
  land_percent 20
  base_terrain GRASS3
  clumping_factor 10
  spacing_to_other_terrain_types 8
  set_scale_by_groups
}
```

Fiat lux. Generate it and see.

---

### 246

> **They ask:** How many boars are on this map with 4 players?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object SHEEP {
>   number_of_objects 2
>   number_of_groups 2
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 21
>   min_distance_group_placement 3
> }
> create_object DEER {
>   number_of_objects 4
>   group_placement_radius 3
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 16
>   max_distance_to_players 20
> }
> create_object BOAR {
>   number_of_objects 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 15
>   max_distance_to_players 20
>   min_distance_group_placement 3
> }
> create_object BOAR {
>   number_of_objects 1
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 15
>   max_distance_to_players 20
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
>   min_distance_group_placement 5
> }
> create_object GOLD {
>   number_of_objects 7
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 15
>   min_distance_group_placement 7
>   max_distance_to_other_zones 7
> }
> ```

**Vitruvius:** **8 boars** with 4 players, if the game finds room for all of them.

- 1, for each of 4 players: 1 × 4 = 4
- 1, for each of 4 players: 1 × 4 = 4

Together: 8.

---

### 247

> **They ask:** I only added a comment, and now the rest is gone!
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain LEAVES {
>   base_terrain GRASS
>   set_avoid_player_start_areas
>   land_percent 5
>   number_of_clumps 34
>   set_scale_by_groups
> }
> create_terrain LEAVES {
>   base_terrain GRASS
>   number_of_clumps 30
>   spacing_to_other_terrain_types 0
>   land_percent 4
>   set_scale_by_size
> }
> create_terrain GRASS3 {
>   base_terrain GRASS
>   number_of_clumps 14
>   spacing_to_other_terrain_types 0
>   land_percent 6
>   set_scale_by_size
> }
>
> <CONNECTION_GENERATION>
> create_connect_teams_lands {
>   replace_terrain WATER SHALLOW
>   replace_terrain MED_WATER SHALLOW
>   replace_terrain DEEP_WATER SHALLOW
>   replace_terrain BEACH SHALLOW
>   terrain_cost WATER 4
>   terrain_cost MED_WATER 7
>   terrain_cost DEEP_WATER 12
>   terrain_cost FOREST 7
>   terrain_cost BEACH 4
>   terrain_size WATER 6 1
>   terrain_size MED_WATER 6 1
>   terrain_size DEEP_WATER 6 1
>   terrain_size BEACH 3 1
>   terrain_size GRASS 0 0
>   terrain_size FOREST 0 0
> }
>
> <OBJECTS_GENERATION>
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
> /* looks better so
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
> ```

**Vitruvius:** The remark that begins on line 65 is never closed. Everything after `/*` is remark for the game until it meets `*/`, so the rest of your script is not read.

This piece mended, and the rest can stay as it is:

```rms
/* looks better so */
create_object MARLIN2 {
  number_of_objects 8
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 10
  max_distance_to_other_zones 7
}
```

Try it in the game before you trust it; I can only read.

---

### 248

> **They ask:** Write a short briefing for the players from this script.
>
> ```rms
> <ELEVATION_GENERATION>
> create_elevation 2 {
>   base_terrain DIRT
>   number_of_tiles 2500
>   number_of_clumps 32
>   set_scale_by_groups
> }
>
> <TERRAIN_GENERATION>
> create_terrain PALM_DESERT {
>   base_terrain DIRT
>   land_percent 12
>   number_of_clumps 24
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
>   number_of_groups 3
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 25
>   min_distance_group_placement 25
> }
> create_object HAWK {
>   number_of_objects 4
> }
> create_object MACAW {
>   number_of_objects 6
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
> ```

**Vitruvius:** Here is what the script lays down.

- **Hills:** 32 hills of up to 2 steps on dirt, more on larger maps
- **Woods:** palm desert of 12 percent in 24 clumps on dirt
- **Near home:** 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
- **Out in the field:** 3 relics, each apart, at least 25 tiles from the towns
- **Beasts and the rest:** 4 hawks; 6 macaw; 10 dorado, more on larger maps; 10 tuna, more on larger maps; 10 snapper, more on larger maps; 4 marlin, more on larger maps

This script lays no second gold in the field, so guard the home mine well. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 18 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

The shapes of woods and lands are left to chance, so for chokepoints and walls you must look at the map itself.

---

### 249

> **They ask:** Nothing below my note happens any more.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain PINE_FOREST {
>   land_percent 1
>   base_terrain GRASS3
>   number_of_clumps 100
>   set_avoid_player_start_areas
>   spacing_to_other_terrain_types 0
>   set_scale_by_groups
> }
> create_terrain FOREST {
>   base_terrain GRASS
>   spacing_to_other_terrain_types 4
>   land_percent 15
>   number_of_clumps 15
>   clumping_factor 25
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain GRASS3 {
>   base_terrain WATER
>   number_of_clumps 20
>   number_of_tiles 250
>   spacing_to_other_terrain_types 5
>   set_scale_by_size
> }
>
> <OBJECTS_GENERATION>
> /* looks better so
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
> create_object PINETREE {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 4
>   max_distance_to_players 5
>   min_distance_group_placement 2
> }
> ```

**Vitruvius:** The remark that begins on line 28 is never closed. Everything after `/*` is remark for the game until it meets `*/`, so the rest of your script is not read.

Put this in its place:

```rms
/* looks better so */
create_object DORADO {
  number_of_objects 19
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 5
  min_distance_group_placement 4
}
```

I have read it, not played it: generate it once and look.

---

### 250

> **They ask:** what is on this map??
>
> > *[Map of 3,834 characters, whole in the lesson itself.]*

**Vitruvius:** So stands the land, as the script orders it.

- **The land:** dirt everywhere; one dirt land of 25 percent for each player
- **Hills:** 20 hills of up to 7 steps on dirt, more on larger maps
- **Woods:** palm desert of 12 percent in 10 clumps on dirt, forest of 1 percent in 3 clumps on dirt
- **Near home:** 6 berries for each player, 10 to 12 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 2 groups of 2 sheep for each player, 14 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town
- **Out in the field:** 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
- **Beasts and the rest:** 2 wolves for each player, 30 to 40 tiles from the town; 2 palm trees for each player, 4 to 5 tiles from the town; 3 palm trees for each player, 6 to 8 tiles from the town; 6 hawks, more on larger maps; 3 groups of 2 wolves, more on larger maps, 40 to 120 tiles from the town; 30 palm trees, more on larger maps, at least 8 tiles from the towns

There is gold beyond the home mines, so whoever holds the open ground may outlast the other. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 18 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

How it plays, I cannot read here. Generate it a few times and walk round it.

---

### 251

> **They ask:** How many stone mines are on this map with 8 players?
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

**Vitruvius:** **84 stone mines** with 8 players, if the game finds room for all of them.

- 4 in each of 2 groups, for each of 8 players: 4 × 2 × 8 = 64
- 5 in each of 4 groups, once for the whole map: 5 × 4 = 20

Together: 84.

---

### 252

> **They ask:** On some sizes half of it is gone.
>
> > *[Map of 3,111 characters, whole in the lesson itself.]*

**Vitruvius:** Line 112 opens `if GIGANTIC_MAP`, and no `endif` closes it. On every other size the game skips all that follows.

The mended piece:

```rms
if GIGANTIC_MAP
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
endif
```

The checker is content with it now. Let the game have the last word.

---

### 253

> **They ask:** We play this on Saturday. Can you tell the players in plain words what to expect?
>
> > *[Map of 3,976 characters, whole in the lesson itself.]*

**Vitruvius:** I have read it from top to bottom. This is what your players will meet.

- **The land:** desert everywhere; one desert land of 50 percent for each player; a grass 2 land of 25 percent as land 3
- **Woods:** palm desert of 5 percent in 100 clumps on desert, jungle of 3 percent in 20 clumps on grass 2
- **Near home:** 6 berries for each player, 10 to 12 tiles from the town; 2 groups of 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 10 to 22 tiles from the town; 2 boars, each apart for each player, 12 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town
- **Out in the field:** 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns; 5 relics, at least 25 tiles from the towns
- **Beasts and the rest:** 6 hawks; 2 jaguars for each player, 30 to 40 tiles from the town; 2 jaguars, each apart, more on larger maps, 40 to 120 tiles from the town; 2 palm trees for each player, 4 to 5 tiles from the town; 3 palm trees for each player, 6 to 8 tiles from the town; 25 shore fish, more on larger maps

There is gold beyond the home mines, so whoever holds the open ground may outlast the other. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 18 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

What the script cannot tell: whether you can wall easily, or how far the first trees really stand. The game grows those anew each time.

---

### 254

> **They ask:** Write a short briefing for the players from this script.
>
> > *[Map of 3,834 characters, whole in the lesson itself.]*

**Vitruvius:** Here is what the script lays down.

- **The land:** dirt everywhere; one dirt land of 25 percent for each player
- **Hills:** 20 hills of up to 7 steps on dirt, more on larger maps
- **Woods:** palm desert of 12 percent in 10 clumps on dirt, forest of 1 percent in 3 clumps on dirt
- **Near home:** 6 berries for each player, 10 to 12 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 2 groups of 2 sheep for each player, 14 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town
- **Out in the field:** 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
- **Beasts and the rest:** 2 wolves for each player, 30 to 40 tiles from the town; 2 palm trees for each player, 4 to 5 tiles from the town; 3 palm trees for each player, 6 to 8 tiles from the town; 6 hawks, more on larger maps; 3 groups of 2 wolves, more on larger maps, 40 to 120 tiles from the town; 30 palm trees, more on larger maps, at least 8 tiles from the towns

There is gold beyond the home mines, so whoever holds the open ground may outlast the other. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 18 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

The shapes of woods and lands are left to chance, so for chokepoints and walls you must look at the map itself.

---

### 255

> **They ask:** no towns, no villagers, no gold at home. help
>
> ```rms
> <LAND_GENERATION>
> base_terrain LEAVES
> create_player_lands {
>   terrain_type LEAVES
>   land_percent 25
>   zone 1
>   base_size 8
>   land_id 1
> }
>
> <OBJECTS_GENERATION>
> create_object VILLAGER {
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 6
> }
> create_object TOWN_CENTER {
>   set_place_for_every_player
>   min_distance_to_players 0
>   max_distance_to_players 0
> }
> create_object SHEEP {
>   number_of_groups 1
>   number_of_objects 4
>   min_distance_to_players 7
>   max_distance_to_players 9
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_group_placement 4
> }
> ```

**Vitruvius:** The line `land_id 1` inside `create_player_lands` is the cause. A land with an id no longer counts as the land of a player for `set_place_for_every_player`, and every object placed in that way is lost. Use `land_id` only in `create_land`.

The mended piece:

```rms
create_player_lands {
  terrain_type LEAVES
  land_percent 25
  zone 1
  base_size 8
}
```

Only the game can confirm it, so generate the map two or three times.

---

### 256

> **They ask:** Write a short briefing for the players from this script.
>
> > *[Map of 3,404 characters, whole in the lesson itself.]*

**Vitruvius:** So stands the land, as the script orders it.

- **The land:** water everywhere; one snow land of 30 percent for each player
- **Woods:** snow forest of 7 percent in 12 clumps on snow
- **In the town:** one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
- **Near home:** 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
- **Beasts and the rest:** 16 dorado, more on larger maps; 16 tuna, more on larger maps; 16 snapper, more on larger maps; 6 marlin, more on larger maps; 25 shore fish, more on larger maps; 2 snowpine trees for each player, 4 to 5 tiles from the town

The home mines lie within 18 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

How it plays, I cannot read here. Generate it a few times and walk round it.

---

[Next page](doctor_v1_11.md)
