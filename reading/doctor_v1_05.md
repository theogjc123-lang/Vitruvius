# The map doctor: mended, explained, counted, and given a new look, page 5 of 15

### 105

> **They ask:** what is on this map??
>
> > *[Map of 4,718 characters, whole in the lesson itself.]*

**Vitruvius:** So stands the land, as the script orders it.

- **The land:** water everywhere; one grass land of 20 percent for each player; a grass land of 40 percent as land 10; a grass land of 3 percent as land 11
- **Woods:** pine forest of 8 percent in 10 clumps
- **Ways between the lands:** a way that joins all lands; on it water becomes shallow, med water becomes shallow, deep water becomes shallow
- **Near home:** 7 gold for each player, 8 to 12 tiles from the town; 5 stone for each player, 10 to 14 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 2 groups of 2 sheep for each player, 14 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 2 boars for each player, 16 to 22 tiles from the town
- **Out in the field:** 5 gold on land 10, more on larger maps; 2 groups of 3 gold on land 10, more on larger maps; 4 stone on land 10, more on larger maps; 3 gold on land 11; 5 relics, at least 25 tiles from the towns
- **Beasts and the rest:** 3 pine trees for each player, 4 to 6 tiles from the town; 20 pine trees on grass, more on larger maps, at least 10 tiles from the towns; 6 hawks, more on larger maps; 25 shore fish, more on larger maps; 16 snapper, each apart on med water, more on larger maps; 16 marlin, each apart on deep water, more on larger maps

There is gold beyond the home mines, so whoever holds the open ground may outlast the other. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 14 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

How it plays, I cannot read here. Generate it a few times and walk round it.

---

### 106

> **They ask:** Count the sheep for me, we are 6.
>
> ```rms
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
> create_object DEER {
>   number_of_groups 2
>   number_of_objects 7
>   min_distance_group_placement 10
>   set_place_for_every_player
>   min_distance_to_players 15
>   max_distance_to_players 18
>   set_gaia_object_only
>   min_distance_group_placement 3
> }
> create_object SHEEP {
>   number_of_groups 2
>   number_of_objects 2
>   min_distance_to_players 17
>   max_distance_to_players 22
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_group_placement 4
> }
> create_object FORAGE {
>   number_of_objects 5
>   number_of_groups 1
>   min_distance_to_players 8
>   max_distance_to_players 10
>   set_gaia_object_only
>   set_place_for_every_player
>   set_tight_grouping
>   min_distance_group_placement 4
> }
> create_object GOLD {
>   number_of_objects 7
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 19
>   min_distance_group_placement 4
>   max_distance_to_other_zones 7
> }
> ```

**Vitruvius:** **48 sheep** with 6 players, if the game finds room for all of them.

- 2 in each of 2 groups, for each of 6 players: 2 × 2 × 6 = 24
- 4, for each of 6 players: 4 × 6 = 24

Together: 48.

---

### 107

> **They ask:** what is on this map??
>
> > *[Map of 3,312 characters, whole in the lesson itself.]*

**Vitruvius:** Here is what the script lays down.

- **The land:** grass everywhere; one grass 3 land of 3 percent for each player
- **Hills:** 15 hills of up to 6 steps, more on larger maps
- **In the town:** one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
- **Near home:** 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
- **Out in the field:** 4 gold for each player, 25 to 35 tiles from the town
- **Beasts and the rest:** 19 dorado, more on larger maps; 19 tuna, more on larger maps; 19 snapper, more on larger maps; 7 marlin, more on larger maps; 25 shore fish, more on larger maps

There is gold beyond the home mines, so whoever holds the open ground may outlast the other. The home mines lie within 18 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

The shapes of woods and lands are left to chance, so for chokepoints and walls you must look at the map itself.

---

### 108

> **They ask:** What does this map give each player? No code please.
>
> > *[Map of 4,625 characters, whole in the lesson itself.]*

**Vitruvius:** So stands the land, as the script orders it.

- **Hills:** 14 hills of up to 7 steps on grass, more on larger maps
- **Ways between the lands:** a way that joins the members of each team; on it grass becomes road 2, grass 2 becomes road 2, grass 3 becomes road 2, grass snow becomes road 2, dirt snow becomes road 2, snow becomes road 2
- **Near home:** 2 groups of 6 deer for each player, at least 35 tiles from the towns; 2 boars for each player, at least 35 tiles from the towns; 2 groups of 2 sheep for each player, 12 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town
- **Out in the field:** 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
- **Beasts and the rest:** 4 macaw; 5 dorado, more on larger maps; 10 tuna, more on larger maps; 10 snapper, more on larger maps; 25 shore fish, more on larger maps; 5 marlin, each apart, more on larger maps

There is gold beyond the home mines, so whoever holds the open ground may outlast the other. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 18 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

What the script cannot tell: whether you can wall easily, or how far the first trees really stand. The game grows those anew each time.

---

### 109

> **They ask:** Where is my deer?
>
> > *[Map of 3,885 characters, whole in the lesson itself.]*

**Vitruvius:** Look at `create_object DEER`: `min_distance_to_players 30` is larger than `max_distance_to_players 14`. No tile lies both beyond 30 and within 14, so nothing is placed. The two numbers have changed places.

This piece mended, and the rest can stay as it is:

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

I have read it, not played it: generate it once and look.

---

### 110

> **They ask:** I get the wrong terrain in one place.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object TURKEY {
>   number_of_objects 2
>   number_of_groups 2
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 19
> }
> create_object JAVELINA {
>   number_of_objects 1
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 15
>   max_distance_to_players 19
> }
> create_object DEER {
>   number_of_objects 4
>   set_place_for_every_player
>   set_gaia_object_only
>   set_loose_grouping
>   min_distance_to_players 16
>   max_distance_to_players 20
> }
> create_object FORAGE {
>   number_of_objects 6
>   number_of_groups 1
>   set_tight_grouping
>   group_placement_radius 3
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 12
>   min_distance_group_placement 6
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
>   number_of_objects 40
>   set_gaia_object_only
>   set_scaling_to_map_size
>   temp_min_distance_group_placement 6
> }
> create_object TUNA {
>   number_of_objects 25
>   set_gaia_object_only
>   set_scaling_to_map_size
>   temp_min_distance_group_placement 7
>   terrain_to_place_on MED_WATR
> }
> create_object MARLIN2 {
>   number_of_objects 12
>   set_gaia_object_only
>   set_scaling_to_map_size
>   temp_min_distance_group_placement 8
>   terrain_to_place_on MED_WATER
> }
> ```

**Vitruvius:** On line 64 the ground is called `MED_WATR`. There is no such terrain; the name is `MED_WATER`. The game does not complain about a name it does not know. It passes over it, or uses the last name that it did know, so the map looks wrong without an error.

This piece mended, and the rest can stay as it is:

```rms
create_object TUNA {
  number_of_objects 25
  set_gaia_object_only
  set_scaling_to_map_size
  temp_min_distance_group_placement 7
  terrain_to_place_on MED_WATER
}
```

The checker is content with it now. Let the game have the last word.

---

### 111

> **They ask:** 2 players. How many gold mines in all?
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

**Vitruvius:** **22 gold mines** with 2 players, if the game finds room for all of them.

- 7, for each of 2 players: 7 × 2 = 14
- 4, for each of 2 players: 4 × 2 = 8

Together: 22.

---

### 112

> **They ask:** I love how this plays. Can it be the far north?
>
> > *[Map of 3,020 characters, whole in the lesson itself.]*

**Vitruvius:** Hiems venit: winter has come. Only names have changed; every number stands as it stood.

> *[Map of 3,063 characters, whole in the lesson itself.]*

What I changed:
- `GRASS` to `SNOW`
- `FOREST` to `SNOW_FOREST`
- `OAKTREE` to `SNOWPINETREE`
- `PINETREE` to `SNOWPINETREE`
- the light, with `color_correction CC_WINTER` (Definitive Edition only)

I left `DEEP_WATER`, `MED_WATER` and `WATER` alone. I also left the animals, for another beast may carry another amount of food. Generate it once and see whether the new colours please you.

---

### 113

> **They ask:** what is on this map??
>
> > *[Map of 3,691 characters, whole in the lesson itself.]*

**Vitruvius:** So stands the land, as the script orders it.

- **The land:** dirt everywhere; one desert land of 5 percent for each player
- **Woods:** forest of 20 percent in 10 clumps on dirt, palm desert of 1 percent in 16 clumps on desert
- **Near home:** 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
- **Out in the field:** 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
- **Beasts and the rest:** 4 hawks; 4 macaw; 2 wolves for each player, 30 to 40 tiles from the town; 2 wolves, each apart, more on larger maps, 40 to 120 tiles from the town; 3 palm trees for each player, 4 to 6 tiles from the town; 20 palm trees on dirt, more on larger maps, at least 10 tiles from the towns

There is gold beyond the home mines, so whoever holds the open ground may outlast the other. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 18 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

How it plays, I cannot read here. Generate it a few times and walk round it.

---

### 114

> **They ask:** same thing but tropical
>
> > *[Map of 3,204 characters, whole in the lesson itself.]*

**Vitruvius:** The jungle has closed over it. Only names have changed; every number stands as it stood.

> *[Map of 3,281 characters, whole in the lesson itself.]*

What I changed:
- `GRASS` to `DLC_JUNGLEGRASS`
- `DIRT3` to `GRASS2`
- `GRASS3` to `DLC_JUNGLELEAVES`
- `PINE_FOREST` to `JUNGLE`
- `PINETREE` to `JUNGLETREE`
- the light, with `color_correction CC_JUNGLE` (Definitive Edition only)

I left `WATER` alone. I also left the animals, for another beast may carry another amount of food. Generate it once and see whether the new colours please you.

---

### 115

> **They ask:** I added one line and it changes nothing.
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
> create_object MACAW {
>   number_of_objects 2
> }
> ```

**Vitruvius:** Line 30, `land_percent 10`, stands inside `create_object`, where it has no meaning. That word belongs inside `create_land`, `create_player_lands` or `create_terrain`. I took it out.

Put this in its place:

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

Only the game can confirm it, so generate the map two or three times.

---

### 116

> **They ask:** One line here does nothing at all. Which?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object RELIC {
>   number_of_objects 1
>   number_of_groups 10
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_group_placement 2
>   temp_min_distance_group_placement 10
>   terrain_to_place_on SNOW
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
>   set_place_for_eveyr_player
>   min_distance_to_players 6
>   max_distance_to_players 8
>   min_distance_group_placement 2
> }
> create_object SHORE_FISH {
>   number_of_objects 40
>   set_scaling_to_map_size
>   set_gaia_object_only
>   temp_min_distance_group_placement 3
>   min_distance_group_placement 3
> }
> create_object DORADO {
>   number_of_objects 25
>   set_scaling_to_map_size
>   set_gaia_object_only
>   temp_min_distance_group_placement 5
>   min_distance_group_placement 3
>   terrain_to_place_on MED_WATER
> }
> ```

**Vitruvius:** On line 23 stands `set_place_for_eveyr_player`, which is no command. The name is `set_place_for_every_player`. The game gives no warning: it passes over words that it does not know, and the setting is lost.

Put this in its place:

```rms
create_object PINETREE {
  number_of_objects 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
  min_distance_group_placement 2
}
```

The checker is content with it now. Let the game have the last word.

---

### 117

> **They ask:** why does this not work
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
> create_terrain MED_WATER {
>   base_terrain WATER
>   land_percent 8
>   number_of_clumps 7
>   spacing_to_other_terrain_types 3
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
>   min_distance_group_placment 6
> }
> ```

**Vitruvius:** On line 115 stands `min_distance_group_placment`, which is no command. The name is `min_distance_group_placement`. The game gives no warning: it passes over words that it does not know, and the setting is lost.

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

### 118

> **They ask:** Half of my map is missing since I edited this.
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
> create_object RELIC {
>   number_of_objects 5
>   min_distance_to_players 25
>   set_gaia_object_only
>   temp_min_distance_group_placement 25
> }
> ```

**Vitruvius:** The block `create_player_lands`, which opens on line 3, is never closed: its `}` is missing. From there on the script no longer says what you meant.

The mended piece:

```rms
create_player_lands {
  land_percent 1
  top_border 5
  bottom_border 5
  right_border 5
  left_border 5
  terrain_type GRASS
  base_size 9
}
```

The checker is content with it now. Let the game have the last word.

---

### 119

> **They ask:** Jungle version of this?
>
> ```rms
> <LAND_GENERATION>
> base_terrain FOREST
> create_player_lands {
>   terrain_type GRASS
>   land_percent 52
>   base_size 14
>   other_zone_avoidance_distance 7
> }
>
> <TERRAIN_GENERATION>
> create_terrain FOREST {
>   base_terrain GRASS
>   land_percent 16
>   number_of_clumps 20
>   set_avoid_player_start_areas
>   set_scale_by_groups
>   spacing_to_other_terrain_types 5
> }
> create_terrain LEAVES {
>   base_terrain GRASS
>   spacing_to_other_terrain_types 1
>   land_percent 3
>   number_of_clumps 25
> }
>
> <CONNECTION_GENERATION>
> create_connect_all_players_land {
>   replace_terrain FOREST GRASS
>   terrain_cost FOREST 2
>   terrain_size FOREST 4 1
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
>   max_distance_to_players 31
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
>   temp_min_distance_group_placement 25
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
>   temp_min_distance_group_placement 30
>   min_distance_group_placement 12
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
> create_object WOLF {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 33
>   max_distance_to_players 55
>   temp_min_distance_group_placement 12
> }
> create_object WOLF {
>   number_of_groups 1
>   number_of_objects 1
>   set_loose_grouping
>   set_scaling_to_map_size
>   set_gaia_object_only
>   temp_min_distance_group_placement 10
>   min_distance_to_players 40
> }
> ```

**Vitruvius:** The jungle has closed over it. Only names have changed; every number stands as it stood.

```rms
<LAND_GENERATION>
base_terrain JUNGLE
create_player_lands {
  terrain_type DLC_JUNGLEGRASS
  land_percent 52
  base_size 14
  other_zone_avoidance_distance 7
}

<TERRAIN_GENERATION>
color_correction CC_JUNGLE
create_terrain JUNGLE {
  base_terrain DLC_JUNGLEGRASS
  land_percent 16
  number_of_clumps 20
  set_avoid_player_start_areas
  set_scale_by_groups
  spacing_to_other_terrain_types 5
}
create_terrain GRASS2 {
  base_terrain DLC_JUNGLEGRASS
  spacing_to_other_terrain_types 1
  land_percent 3
  number_of_clumps 25
}

<CONNECTION_GENERATION>
create_connect_all_players_land {
  replace_terrain JUNGLE DLC_JUNGLEGRASS
  terrain_cost JUNGLE 2
  terrain_size JUNGLE 4 1
}

<OBJECTS_GENERATION>
create_object GOLD {
  number_of_objects 4
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 25
  max_distance_to_players 31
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
  temp_min_distance_group_placement 25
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
  temp_min_distance_group_placement 30
  min_distance_group_placement 12
}
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 25
  min_distance_group_placement 5
  temp_min_distance_group_placement 20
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
create_object WOLF {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 33
  max_distance_to_players 55
  temp_min_distance_group_placement 12
}
create_object WOLF {
  number_of_groups 1
  number_of_objects 1
  set_loose_grouping
  set_scaling_to_map_size
  set_gaia_object_only
  temp_min_distance_group_placement 10
  min_distance_to_players 40
}
```

What I changed:
- `GRASS` to `DLC_JUNGLEGRASS`
- `LEAVES` to `GRASS2`
- `FOREST` to `JUNGLE`
- `PINETREE` to `JUNGLETREE`
- the light, with `color_correction CC_JUNGLE` (Definitive Edition only)

Generate it once and see whether the new colours please you.

---

### 120

> **They ask:** 4 players. How many sheep in all?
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
> ```

**Vitruvius:** **16 sheep** with 4 players, if the game finds room for all of them.

- 2 in each of 2 groups, for each of 4 players: 2 × 2 × 4 = 16

---

### 121

> **They ask:** We play this on Saturday. Can you tell the players in plain words what to expect?
>
> > *[Map of 3,427 characters, whole in the lesson itself.]*

**Vitruvius:** So stands the land, as the script orders it.

- **Woods:** forest of 10 percent in 16 clumps on grass
- **Ways between the lands:** a way that joins all lands; on it water becomes shallow, med water becomes shallow, deep water becomes shallow
- **In the town:** one Town Center; the usual villagers, 6 to 7 tiles from the town; one scout, 8 to 9 tiles from the town; 4 sheep for each player, 9 to 10 tiles from the town
- **Near home:** 2 groups of 2 sheep for each player, 14 to 24 tiles from the town; 4 deer for each player, 18 to 21 tiles from the town; 1 boar for each player, 16 to 21 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 6 berries for each player, 11 to 12 tiles from the town; 4 gold for each player, 13 to 16 tiles from the town
- **Out in the field:** 10 relics, each apart on snow
- **Beasts and the rest:** 2 pine trees for each player, 4 to 5 tiles from the town; 3 pine trees for each player, 6 to 8 tiles from the town; 40 shore fish, more on larger maps; 25 dorado on med water, more on larger maps

This script lays no second gold in the field, so guard the home mine well. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 16 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

What the script cannot tell: whether you can wall easily, or how far the first trees really stand. The game grows those anew each time.

---

### 122

> **They ask:** I get the wrong terrain in one place.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain PALM_DSERT {
>   base_terrain DIRT
>   spacing_to_other_terrain_types 5
>   land_percent 12
>   number_of_clumps 10
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain FOREST {
>   base_terrain DIRT
>   spacing_to_other_terrain_types 3
>   land_percent 1
>   number_of_clumps 3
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

**Vitruvius:** On line 2 the ground is called `PALM_DSERT`. There is no such terrain; the name is `PALM_DESERT`. The game does not complain about a name it does not know. It passes over it, or uses the last name that it did know, so the map looks wrong without an error.

Put this in its place:

```rms
create_terrain PALM_DESERT {
  base_terrain DIRT
  spacing_to_other_terrain_types 5
  land_percent 12
  number_of_clumps 10
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

Try it in the game before you trust it; I can only read.

---

### 123

> **They ask:** what is on this map??
>
> > *[Map of 3,010 characters, whole in the lesson itself.]*

**Vitruvius:** I have read it from top to bottom. This is what your players will meet.

- **The land:** grass everywhere; one grass 2 land of 23 percent for each player
- **Woods:** forest of 10 percent in 14 clumps on grass
- **Near home:** 6 berries for each player, 10 to 12 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; another 1 boar for each player, 16 to 22 tiles from the town; 4 stone for each player, 14 to 18 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 2 groups of 2 sheep for each player, 14 to 25 tiles from the town
- **Out in the field:** 5 relics, at least 25 tiles from the towns
- **Beasts and the rest:** 2 oak trees for each player, 4 to 5 tiles from the town; 3 pine trees for each player, 6 to 8 tiles from the town; 2 wolves for each player, 30 to 40 tiles from the town; 2 wolves, each apart, more on larger maps, 40 to 120 tiles from the town; 12 oak trees on grass 2, more on larger maps, at least 8 tiles from the towns; 18 pine trees, more on larger maps, at least 8 tiles from the towns

This script lays no second gold in the field, so guard the home mine well. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 18 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

The shapes of woods and lands are left to chance, so for chokepoints and walls you must look at the map itself.

---

### 124

> **They ask:** I want sand and palms, and the same game.
>
> > *[Map of 3,407 characters, whole in the lesson itself.]*

**Vitruvius:** Sand and palms, and the same game beneath them. Only names have changed; every number stands as it stood.

> *[Map of 3,458 characters, whole in the lesson itself.]*

What I changed:
- `GRASS` to `DESERT`
- `JUNGLE` to `PALM_DESERT`
- `OAKTREE` to `PALMTREE`
- the light, with `color_correction CC_DESERT` (Definitive Edition only)

I left `MED_WATER`, `SHALLOW` and `WATER` alone. I also left the animals, for another beast may carry another amount of food. Generate it once and see whether the new colours please you.

---

### 125

> **They ask:** Give this an autumn look, please.
>
> ```rms
> <LAND_GENERATION>
> base_terrain DESERT
> create_player_lands {
>   terrain_type DESERT
>   land_percent 10
>   left_border 15
>   right_border 10
>   top_border 15
>   bottom_border 10
>   base_size 9
>   border_fuzziness 15
> }
>
> <ELEVATION_GENERATION>
> create_elevation 4 {
>   base_terrain DESERT
>   number_of_clumps 15
>   number_of_tiles 800
>   set_scale_by_groups
>   set_scale_by_size
> }
>
> <TERRAIN_GENERATION>
> create_terrain PALM_DESERT {
>   base_terrain DESERT
>   spacing_to_other_terrain_types 5
>   land_percent 10
>   number_of_clumps 10
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain FOREST {
>   base_terrain DIRT
>   spacing_to_other_terrain_types 3
>   land_percent 1
>   number_of_clumps 3
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain DIRT {
>   base_terrain DESERT
>   number_of_clumps 16
>   spacing_to_other_terrain_types 0
>   land_percent 10
>   set_scale_by_size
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
> create_object PALMTREE {
>   number_of_objects 50
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 8
> }
> create_object SHORE_FISH {
>   number_of_objects 8
>   min_distance_group_placement 3
>   set_gaia_object_only
>   set_scaling_to_map_size
> }
> ```

**Vitruvius:** The leaves have turned. Only names have changed; every number stands as it stood.

```rms
<LAND_GENERATION>
base_terrain LEAVES
create_player_lands {
  terrain_type LEAVES
  land_percent 10
  left_border 15
  right_border 10
  top_border 15
  bottom_border 10
  base_size 9
  border_fuzziness 15
}

<ELEVATION_GENERATION>
create_elevation 4 {
  base_terrain LEAVES
  number_of_clumps 15
  number_of_tiles 800
  set_scale_by_groups
  set_scale_by_size
}

<TERRAIN_GENERATION>
color_correction CC_AUTUMN
create_terrain DLC_FORESTAUTUMN {
  base_terrain LEAVES
  spacing_to_other_terrain_types 5
  land_percent 10
  number_of_clumps 10
  set_avoid_player_start_areas
  set_scale_by_groups
}
create_terrain DLC_FORESTAUTUMN {
  base_terrain GRASS3
  spacing_to_other_terrain_types 3
  land_percent 1
  number_of_clumps 3
  set_avoid_player_start_areas
  set_scale_by_groups
}
create_terrain GRASS3 {
  base_terrain LEAVES
  number_of_clumps 16
  spacing_to_other_terrain_types 0
  land_percent 10
  set_scale_by_size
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
  number_of_objects 5
  min_distance_to_players 25
  temp_min_distance_group_placement 20
}
create_object PALM_FOREST_TREE {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 5
  min_distance_group_placement 2
}
create_object PALM_FOREST_TREE {
  number_of_objects 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
  min_distance_group_placement 2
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
create_object DLC_AUTUMNTREE {
  number_of_objects 50
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 8
}
create_object SHORE_FISH {
  number_of_objects 8
  min_distance_group_placement 3
  set_gaia_object_only
  set_scaling_to_map_size
}
```

What I changed:
- `DESERT` to `LEAVES`
- `DIRT` to `GRASS3`
- `PALM_DESERT` to `DLC_FORESTAUTUMN`
- `FOREST` to `DLC_FORESTAUTUMN`
- `PALMTREE` to `DLC_AUTUMNTREE`
- the light, with `color_correction CC_AUTUMN` (Definitive Edition only)

I also left the animals, for another beast may carry another amount of food. Generate it once and see whether the new colours please you.

---

### 126

> **They ask:** I see no deer on my map, and nobody tells me why.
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
>   number_of_groups 2
>   number_of_objects 2
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 24
>   min_distance_group_placement 5
> }
> create_object DEER {
>   number_of_objects 4
>   group_variance 1
>   group_placement_radius 3
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 30
>   max_distance_to_players 14
>   min_distance_group_placement 4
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
> create_object RELIC {
>   number_of_objects 5
>   min_distance_to_players 25
>   temp_min_distance_group_placement 20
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
> create_object WOLF {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_group_placement 12
>   min_distance_to_players 30
>   max_distance_to_players 50
> }
> create_object DORADO {
>   number_of_objects 10
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 4
> }
> create_object TUNA {
>   number_of_objects 9
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 4
> }
> ```

**Vitruvius:** Look at `create_object DEER`: `min_distance_to_players 30` is larger than `max_distance_to_players 14`. No tile lies both beyond 30 and within 14, so nothing is placed. The two numbers have changed places.

The mended piece:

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
  min_distance_group_placement 4
}
```

I have read it, not played it: generate it once and look.

---

### 127

> **They ask:** 6 players. How many berry bushes in all?
>
> ```rms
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
> ```

**Vitruvius:** **66 berry bushes** with 6 players, if the game finds room for all of them.

- 6, for each of 6 players: 6 × 6 = 36
- 5, for each of 6 players: 5 × 6 = 30

Together: 66.

---

### 128

> **They ask:** Everything after one point is ignored. Where is the mistake?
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
> create_object GOLD {
>   number_of_groups 80
>   number_of_objects 5
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 30
>   temp_min_distance_group_placement 36
>   max_distance_to_other_zones 7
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
> ```

**Vitruvius:** The block `create_object GOLD`, which opens on line 61, is never closed: its `}` is missing. From there on the script no longer says what you meant.

The mended piece:

```rms
create_object GOLD {
  number_of_groups 80
  number_of_objects 5
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 30
  temp_min_distance_group_placement 36
  max_distance_to_other_zones 7
}
```

Only the game can confirm it, so generate the map two or three times.

---

### 129

> **They ask:** Red leaves and brown ground, but play it exactly as before.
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
> create_object WOLF {
>   terrain_to_place_on GRASS2
>   number_of_objects 4
>   number_of_groups 2
>   set_loose_grouping
>   set_gaia_object_only
> }
> create_object SALMON {
>   number_of_objects 25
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
> create_object PINETREE {
>   number_of_objects 30
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 8
> }
> ```

**Vitruvius:** The leaves have turned. Only names have changed; every number stands as it stood.

```rms
<LAND_GENERATION>
base_terrain LEAVES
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
  terrain_type GRASS3
  land_percent 5
  left_border 25
  right_border 25
  top_border 25
  bottom_border 25
  other_zone_avoidance_distance 10
  zone 15
}

create_player_lands {
  terrain_type LEAVES
  land_percent 50
  base_size 9
  other_zone_avoidance_distance 7
}

<ELEVATION_GENERATION>
create_elevation 5 {
  base_terrain LEAVES
  number_of_clumps 14
  number_of_tiles 2000
  set_scale_by_groups
  set_scale_by_size
}
create_elevation 7 {
  base_terrain GRASS3
  number_of_clumps 14
  number_of_tiles 2000
  set_scale_by_groups
  set_scale_by_size
}

<TERRAIN_GENERATION>
color_correction CC_AUTUMN
create_terrain DLC_FORESTAUTUMN {
  base_terrain LEAVES
  spacing_to_other_terrain_types 3
  land_percent 10
  number_of_clumps 10
  set_avoid_player_start_areas
  set_scale_by_groups
}
create_terrain DLC_FORESTAUTUMN {
  base_terrain LEAVES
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
create_terrain DIRT {
  base_terrain LEAVES
  number_of_clumps 24
  spacing_to_other_terrain_types 1
  land_percent 2
  set_scale_by_size
}

<OBJECTS_GENERATION>
create_object WOLF {
  terrain_to_place_on GRASS3
  number_of_objects 4
  number_of_groups 2
  set_loose_grouping
  set_gaia_object_only
}
create_object SALMON {
  number_of_objects 25
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 4
}
create_object SHORE_FISH {
  number_of_objects 25
  set_scaling_to_map_size
  min_distance_group_placement 3
  set_gaia_object_only
}
create_object DLC_AUTUMNTREE {
  number_of_objects 30
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 8
}
```

What I changed:
- `GRASS` to `LEAVES`
- `GRASS2` to `GRASS3`
- `GRASS3` to `DIRT`
- `PINE_FOREST` to `DLC_FORESTAUTUMN`
- `FOREST` to `DLC_FORESTAUTUMN`
- `PINETREE` to `DLC_AUTUMNTREE`
- the light, with `color_correction CC_AUTUMN` (Definitive Edition only)

I left `DEEP_WATER`, `MED_WATER` and `WATER` alone. Generate it once and see whether the new colours please you.

---

### 130

> **They ask:** The players get no berries near home. Why not?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object GOLD {
>   number_of_objects 8
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 12
>   min_distance_group_placement 7
>   max_distance_to_other_zones 7
> }
> create_object GOLD {
>   number_of_objects 6
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 13
>   max_distance_to_players 17
>   min_distance_group_placement 7
>   max_distance_to_other_zones 7
> }
> create_object STONE {
>   number_of_objects 5
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 15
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
>   min_distance_to_players 16
>   max_distance_to_players 20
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
> create_object SHEEP {
>   number_of_objects 2
>   number_of_groups 2
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 18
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
> create_object SNAPPER {
>   terrain_to_place_on MED_WATER
>   number_of_groups 16
>   number_of_objects 1
>   set_scaling_to_map_size
>   set_gaia_object_only
>   min_distance_group_placement 4
>   max_distance_to_other_zones 5
> }
> create_object MARLIN1 {
>   terrain_to_place_on DEEP_WATER
>   number_of_groups 16
>   number_of_objects 1
>   set_scaling_to_map_size
>   set_gaia_object_only
>   min_distance_group_placement 4
>   max_distance_to_other_zones 4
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

[Next page](doctor_v1_06.md)
