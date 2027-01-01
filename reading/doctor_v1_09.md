# The map doctor: mended, explained, counted, and given a new look, page 9 of 19

### 185

> **They ask:** 8 players. How many stone mines in all?
>
> ```rms
> <OBJECTS_GENERATION>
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
>   number_of_groups 2
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 3
>   max_distance_to_players 12
> }
> create_object GOLD {
>   number_of_objects 6
>   number_of_groups 2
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
>   number_of_objects 4
>   number_of_groups 2
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 8
>   max_distance_to_players 12
>   min_distance_group_placement 1
>   max_distance_to_other_zones 7
> }
> ```

**Vitruvius:** **64 stone mines** with 8 players, if the game finds room for all of them.

- 4 in each of 2 groups, for each of 8 players: 4 × 2 × 8 = 64

---

### 186

> **They ask:** same thing but tropical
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

**Vitruvius:** The jungle has closed over it. Only names have changed; every number stands as it stood.

```rms
<LAND_GENERATION>
base_terrain DLC_JUNGLEGRASS
create_player_lands {
  terrain_type GRASS2
  land_percent 5
  base_size 15
  border_fuzziness 20
  clumping_factor 25
  other_zone_avoidance_distance 5
}

<TERRAIN_GENERATION>
color_correction CC_JUNGLE
create_terrain JUNGLE {
  base_terrain DLC_JUNGLEGRASS
  spacing_to_other_terrain_types 5
  land_percent 20
  number_of_clumps 10
  clumping_factor 25
  set_avoid_player_start_areas
  set_scale_by_groups
}
create_terrain JUNGLE {
  base_terrain GRASS2
  spacing_to_other_terrain_types 3
  land_percent 1
  number_of_clumps 16
  clumping_factor 25
  set_avoid_player_start_areas
  set_scale_by_groups
}
create_terrain DLC_JUNGLELEAVES {
  base_terrain DLC_JUNGLEGRASS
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
- `DIRT` to `DLC_JUNGLEGRASS`
- `DESERT` to `GRASS2`
- `DIRT3` to `DLC_JUNGLELEAVES`
- `FOREST` to `JUNGLE`
- `PALM_DESERT` to `JUNGLE`
- the light, with `color_correction CC_JUNGLE` (Definitive Edition only)

I also left the animals, for another beast may carry another amount of food. Generate it once and see whether the new colours please you.

---

### 187

> **They ask:** why does this not work
>
> > *[Map of 3,674 characters, whole in the lesson itself.]*

**Vitruvius:** On line 20 stands `max_distanceto_players`, which is no command. The name is `max_distance_to_players`. The game gives no warning: it passes over words that it does not know, and the setting is lost.

This piece mended, and the rest can stay as it is:

```rms
create_object TOWN_CENTER {
  set_place_for_every_player
  group_placement_radius 18
  min_distance_to_players 0
  max_distance_to_players 0
}
```

I have read it, not played it: generate it once and look.

---

### 188

> **They ask:** Write a short briefing for the players from this script.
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
>   number_of_objects 5
>   min_distance_to_players 25
>   temp_min_distance_group_placement 20
> }
> create_object MACAW {
>   number_of_objects 4
> }
> create_object JUNGLETREE {
>   number_of_objects 10
>   set_scaling_to_map_size
>   min_distance_group_placement 3
>   terrain_to_place_on GRASS2
> }
> create_object JUNGLETREE {
>   number_of_objects 10
>   set_scaling_to_map_size
>   min_distance_group_placement 3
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

**Vitruvius:** Here is what the script lays down.

- **Hills:** 30 hills of up to 7 steps on grass 2, more on larger maps
- **Woods:** palm desert of 10 percent in 24 clumps on dirt
- **Near home:** 2 groups of 2 turkeys for each player on grass 2, 14 to 20 tiles from the town; 6 berries for each player, 9 to 11 tiles from the town; 5 berries for each player on grass 2, 10 to 20 tiles from the town; 5 deer for each player on grass 2, 10 to 20 tiles from the town
- **Out in the field:** 5 relics, at least 25 tiles from the towns
- **Beasts and the rest:** 4 macaw; 10 jungle trees on grass 2, more on larger maps; 10 jungle trees on grass, more on larger maps; 2 jungle trees for each player, 4 to 5 tiles from the town; 3 jungle trees for each player, 6 to 8 tiles from the town

The relics lie outside the towns: a monastery in good time may pay.

How it plays, I cannot read here. Generate it a few times and walk round it.

---

### 189

> **They ask:** Where is my deer?
>
> > *[Map of 3,015 characters, whole in the lesson itself.]*

**Vitruvius:** Look at `create_object DEER`: `min_distance_to_players 30` is larger than `max_distance_to_players 14`. No tile lies both beyond 30 and within 14, so nothing is placed. The two numbers have changed places.

The mended piece:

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

Try it in the game before you trust it; I can only read.

---

### 190

> **They ask:** same thing but tropical
>
> ```rms
> <LAND_GENERATION>
> base_terrain DIRT
> create_player_lands {
>   terrain_type GRASS3
>   land_percent 87
>   base_size 14
>   border_fuzziness 2
>   clumping_factor 4
>   set_zone_by_team
>   other_zone_avoidance_distance 15
> }
>
> <ELEVATION_GENERATION>
> create_elevation 7 {
>   base_terrain DIRT
>   number_of_clumps 15
>   number_of_tiles 8000
>   set_scale_by_groups
>   set_scale_by_size
> }
>
> <TERRAIN_GENERATION>
> create_terrain JUNGLE {
>   base_terrain GRASS3
>   land_percent 14
>   number_of_clumps 25
>   clumping_factor 15
>   spacing_to_other_terrain_types 4
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain WATER {
>   base_terrain GRASS3
>   land_percent 6
>   number_of_clumps 3
>   clumping_factor 15
>   spacing_to_other_terrain_types 3
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain DESERT {
>   base_terrain DIRT
>   land_percent 6
>   number_of_clumps 3
>   clumping_factor 15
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
> ```

**Vitruvius:** The jungle has closed over it. Only names have changed; every number stands as it stood.

```rms
<LAND_GENERATION>
base_terrain DLC_JUNGLEGRASS
create_player_lands {
  terrain_type GRASS2
  land_percent 87
  base_size 14
  border_fuzziness 2
  clumping_factor 4
  set_zone_by_team
  other_zone_avoidance_distance 15
}

<ELEVATION_GENERATION>
create_elevation 7 {
  base_terrain DLC_JUNGLEGRASS
  number_of_clumps 15
  number_of_tiles 8000
  set_scale_by_groups
  set_scale_by_size
}

<TERRAIN_GENERATION>
color_correction CC_JUNGLE
create_terrain JUNGLE {
  base_terrain GRASS2
  land_percent 14
  number_of_clumps 25
  clumping_factor 15
  spacing_to_other_terrain_types 4
  set_avoid_player_start_areas
  set_scale_by_groups
}
create_terrain WATER {
  base_terrain GRASS2
  land_percent 6
  number_of_clumps 3
  clumping_factor 15
  spacing_to_other_terrain_types 3
  set_avoid_player_start_areas
  set_scale_by_groups
}
create_terrain DLC_JUNGLELEAVES {
  base_terrain DLC_JUNGLEGRASS
  land_percent 6
  number_of_clumps 3
  clumping_factor 15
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
```

What I changed:
- `DIRT` to `DLC_JUNGLEGRASS`
- `GRASS3` to `GRASS2`
- `DESERT` to `DLC_JUNGLELEAVES`
- the light, with `color_correction CC_JUNGLE` (Definitive Edition only)

I left `WATER` alone. Generate it once and see whether the new colours please you.

---

### 191

> **They ask:** I only added a comment, and now the rest is gone!
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain BAMBOO {
>   land_percent 4
>   number_of_clumps 30
>   clumping_factor 100
>   spacing_to_other_terrain_types 4
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain PINE_FOREST {
>   base_terrain GRASS3
>   land_percent 9
>   number_of_clumps 25
>   clumping_factor 100
>   spacing_to_other_terrain_types 2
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
> /* looks better so
> create_object MACAW {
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
>   max_distance_to_other_zones 7
> }
> ```

**Vitruvius:** The remark that begins on line 86 is never closed. Everything after `/*` is remark for the game until it meets `*/`, so the rest of your script is not read.

This piece mended, and the rest can stay as it is:

```rms
/* looks better so */
create_object MACAW {
  number_of_objects 3
}
```

The checker is content with it now. Let the game have the last word.

---

### 192

> **They ask:** same thing but tropical
>
> ```rms
> <LAND_GENERATION>
> base_terrain GRASS
> create_player_lands {
>   terrain_type GRASS
>   land_percent 25
>   base_size 15
>   border_fuzziness 20
>   clumping_factor 20
>   set_zone_by_team
>   other_zone_avoidance_distance 0
> }
>
> create_land {
>   terrain_type WATER
>   land_percent 4
>   clumping_factor 15
>   right_border 80
>   top_border 0
>   bottom_border 80
>   left_border 0
>   border_fuzziness 20
> }
>
> create_land {
>   terrain_type WATER
>   land_percent 4
>   clumping_factor 15
>   right_border 0
>   top_border 80
>   bottom_border 0
>   left_border 80
>   border_fuzziness 20
> }
>
> create_land {
>   terrain_type WATER
>   land_percent 4
>   clumping_factor 15
>   right_border 0
>   top_border 0
>   bottom_border 80
>   left_border 80
>   border_fuzziness 20
> }
>
> <TERRAIN_GENERATION>
> create_terrain JUNGLE {
>   base_terrain GRASS
>   spacing_to_other_terrain_types 5
>   land_percent 10
>   number_of_clumps 30
>   clumping_factor 50
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain DIRT2 {
>   base_terrain GRASS
>   spacing_to_other_terrain_types 0
>   land_percent 3
>   number_of_clumps 27
>   set_avoid_player_start_areas
> }
> create_terrain DIRT2 {
>   base_terrain GRASS
>   spacing_to_other_terrain_types 0
>   land_percent 3
>   number_of_clumps 25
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
  land_percent 25
  base_size 15
  border_fuzziness 20
  clumping_factor 20
  set_zone_by_team
  other_zone_avoidance_distance 0
}

create_land {
  terrain_type WATER
  land_percent 4
  clumping_factor 15
  right_border 80
  top_border 0
  bottom_border 80
  left_border 0
  border_fuzziness 20
}

create_land {
  terrain_type WATER
  land_percent 4
  clumping_factor 15
  right_border 0
  top_border 80
  bottom_border 0
  left_border 80
  border_fuzziness 20
}

create_land {
  terrain_type WATER
  land_percent 4
  clumping_factor 15
  right_border 0
  top_border 0
  bottom_border 80
  left_border 80
  border_fuzziness 20
}

<TERRAIN_GENERATION>
color_correction CC_JUNGLE
create_terrain JUNGLE {
  base_terrain DLC_JUNGLEGRASS
  spacing_to_other_terrain_types 5
  land_percent 10
  number_of_clumps 30
  clumping_factor 50
  set_avoid_player_start_areas
  set_scale_by_groups
}
create_terrain GRASS2 {
  base_terrain DLC_JUNGLEGRASS
  spacing_to_other_terrain_types 0
  land_percent 3
  number_of_clumps 27
  set_avoid_player_start_areas
}
create_terrain GRASS2 {
  base_terrain DLC_JUNGLEGRASS
  spacing_to_other_terrain_types 0
  land_percent 3
  number_of_clumps 25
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
- `GRASS` to `DLC_JUNGLEGRASS`
- `DIRT2` to `GRASS2`
- the light, with `color_correction CC_JUNGLE` (Definitive Edition only)

I left `WATER` alone. I also left the animals, for another beast may carry another amount of food. Generate it once and see whether the new colours please you.

---

### 193

> **They ask:** I think I mixed something up when I copied pieces together.
>
> ```rms
> <LAND_GENERATION>
> base_terrain WATER
> create_player_lands {
>   number_of_clumps 4
>   terrain_type GRASS2
>   land_percent 18
>   base_size 16
>   border_fuzziness 15
>   clumping_factor 15
>   other_zone_avoidance_distance 20
> }
>
> <TERRAIN_GENERATION>
> create_terrain FOREST {
>   base_terrain GRASS2
>   land_percent 4
>   number_of_clumps 6
>   clumping_factor 25
>   spacing_to_other_terrain_types 3
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain PINE_FOREST {
>   base_terrain LEAVES
>   land_percent 11
>   number_of_clumps 8
>   clumping_factor 25
>   spacing_to_other_terrain_types 3
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> ```

**Vitruvius:** Line 4, `number_of_clumps 4`, stands inside `create_player_lands`, where it has no meaning. That word belongs inside `create_terrain` or `create_elevation`. I took it out.

The mended piece:

```rms
create_player_lands {
  terrain_type GRASS2
  land_percent 18
  base_size 16
  border_fuzziness 15
  clumping_factor 15
  other_zone_avoidance_distance 20
}
```

Fiat lux. Generate it and see.

---

### 194

> **They ask:** I ask for berries for every player, and I get nothing.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain PINE_FOREST {
>   base_terrain GRASS2
>   land_percent 2
>   number_of_clumps 6
>   spacing_to_other_terrain_types 3
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain FOREST {
>   base_terrain GRASS
>   spacing_to_other_terrain_types 4
>   land_percent 10
>   number_of_clumps 27
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain MED_WATER {
>   base_terrain WATER
>   land_percent 2
>   number_of_clumps 10
>   spacing_to_other_terrain_types 2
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
> create_object PINETREE {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 4
>   max_distance_to_players 5
>   min_distance_group_placement 2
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
  max_distance_to_other_zones 7
}
```

Fiat lux. Generate it and see.

---

### 195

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
> <ELEVATION_GENERATION>
> create_elevation 7 {
>   base_terrain SNOW
>   number_of_clumps 14
>   number_of_tiles 2000
>   set_scale_by_groups
>   set_scale_by_size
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
> create_terrain DIT_SNOW {
>   base_terrain SNOW
>   number_of_clumps 8
>   spacing_to_other_terrain_types 1
>   land_percent 4
>   set_scale_by_size
> }
> create_terrain GRASS_SNOW {
>   base_terrain SNOW
>   number_of_clumps 24
>   spacing_to_other_terrain_types 1
>   land_percent 5
>   set_scale_by_size
> }
> ```

**Vitruvius:** On line 56 the ground is called `DIT_SNOW`. There is no such terrain; the name is `DIRT_SNOW`. The game does not complain about a name it does not know. It passes over it, or uses the last name that it did know, so the map looks wrong without an error.

So it should stand:

```rms
create_terrain DIRT_SNOW {
  base_terrain SNOW
  number_of_clumps 8
  spacing_to_other_terrain_types 1
  land_percent 4
  set_scale_by_size
}
```

The checker is content with it now. Let the game have the last word.

---

### 196

> **They ask:** Everything after one point is ignored. Where is the mistake?
>
> > *[Map of 3,817 characters, whole in the lesson itself.]*

**Vitruvius:** The block `create_terrain MED_WATER`, which opens on line 2, is never closed: its `}` is missing. From there on the script no longer says what you meant.

So it should stand:

```rms
create_terrain MED_WATER {
  base_terrain WATER
  number_of_clumps 10
  spacing_to_other_terrain_types 2
  land_percent 70
}
```

Fiat lux. Generate it and see.

---

### 197

> **They ask:** What does this map give each player? No code please.
>
> > *[Map of 4,135 characters, whole in the lesson itself.]*

**Vitruvius:** A short briefing, taken from the script alone.

- **The land:** palm desert everywhere; one grass 2 land of 8 percent for each player; a grass land of 90 percent
- **Woods:** palm desert of 5 percent in 15 clumps on grass
- **Ways between the lands:** a way that joins all players; on it grass becomes water, grass 3 becomes water, leaves becomes water, beach becomes water, palm desert becomes water
- **Near home:** 6 berries for each player, 10 to 12 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; another 1 boar for each player, 16 to 22 tiles from the town
- **Out in the field:** 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
- **Beasts and the rest:** 2 wolves for each player, 30 to 40 tiles from the town; 2 palm trees for each player, 4 to 5 tiles from the town; 3 palm trees for each player, 6 to 8 tiles from the town; 6 macaw, more on larger maps; 3 groups of 2 wolves, more on larger maps, 40 to 120 tiles from the town; 100 palm trees, at least 6 tiles from the towns

There is gold beyond the home mines, so whoever holds the open ground may outlast the other. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 18 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

What the script cannot tell: whether you can wall easily, or how far the first trees really stand. The game grows those anew each time.

---

### 198

> **They ask:** Everything after one point is ignored. Where is the mistake?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain PINE_FOREST {
>   base_terrain GRASS2
>   spacing_to_other_terrain_types 5
>   land_percent 9
>   number_of_clumps 10
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain BAMBOO {
>   base_terrain GRASS2
>   spacing_to_other_terrain_types 3
>   land_percent 1
>   number_of_clumps 3
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain MED_WATER {
>   base_terrain WATER
>   number_of_clumps 20
>   spacing_to_other_terrain_types 2
>   land_percent 15
> }
> create_terrain DEEP_WATER {
>   base_terrain MED_WATER
>   number_of_clumps 10
>   spacing_to_other_terrain_types 2
>   land_percent 5
> }
> create_terrain GRASS3 {
>   base_terrain GRASS2
>   number_of_clumps 8
>   spacing_to_other_terrain_types 0
>   land_percent 6
>   set_scale_by_size
> }
> create_terrain DIRT3 {
>   base_terrain GRASS2
>   number_of_clumps 24
>   spacing_to_other_terrain_types 0
>   land_percent 2
>   set_scale_by_size
> create_terrain GRASS {
>   base_terrain GRASS2
>   number_of_clumps 30
>   spacing_to_other_terrain_types 0
>   land_percent 2
>   set_scale_by_size
> }
>
> <OBJECTS_GENERATION>
> create_object HAWK {
>   number_of_objects 4
> }
> ```

**Vitruvius:** The block `create_terrain DIRT3`, which opens on line 37, is never closed: its `}` is missing. From there on the script no longer says what you meant.

This piece mended, and the rest can stay as it is:

```rms
create_terrain DIRT3 {
  base_terrain GRASS2
  number_of_clumps 24
  spacing_to_other_terrain_types 0
  land_percent 2
  set_scale_by_size
}
```

The checker is content with it now. Let the game have the last word.

---

### 199

> **They ask:** Can this be in the desert instead?
>
> ```rms
> <LAND_GENERATION>
> base_terrain LEAVES
> create_player_lands {
>   terrain_type LEAVES
>   land_percent 25
>   zone 1
>   base_size 8
> }
>
> <ELEVATION_GENERATION>
> create_elevation 3 {
>   base_terrain LEAVES
>   number_of_clumps 10
>   number_of_tiles 600
>   set_scale_by_groups
> }
>
> <TERRAIN_GENERATION>
> create_terrain PINE_FOREST {
>   base_terrain LEAVES
>   number_of_clumps 40
>   land_percent 5
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain WATER {
>   base_terrain LEAVES
>   number_of_clumps 5
>   land_percent 3
>   height_limits 0 0
>   set_flat_terrain_only
>   set_avoid_player_start_areas
>   set_scale_by_groups
>   spacing_to_other_terrain_types 1
> }
> create_terrain GRASS3 {
>   base_terrain LEAVES
>   number_of_clumps 35
>   land_percent 8
>   clumping_factor 6
> }
> create_terrain DIRT2 {
>   base_terrain LEAVES
>   number_of_clumps 35
>   land_percent 3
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

**Vitruvius:** Sand and palms, and the same game beneath them. Only names have changed; every number stands as it stood.

```rms
<LAND_GENERATION>
base_terrain DESERT
create_player_lands {
  terrain_type DESERT
  land_percent 25
  zone 1
  base_size 8
}

<ELEVATION_GENERATION>
create_elevation 3 {
  base_terrain DESERT
  number_of_clumps 10
  number_of_tiles 600
  set_scale_by_groups
}

<TERRAIN_GENERATION>
color_correction CC_DESERT
create_terrain PALM_DESERT {
  base_terrain DESERT
  number_of_clumps 40
  land_percent 5
  set_avoid_player_start_areas
  set_scale_by_groups
}
create_terrain WATER {
  base_terrain DESERT
  number_of_clumps 5
  land_percent 3
  height_limits 0 0
  set_flat_terrain_only
  set_avoid_player_start_areas
  set_scale_by_groups
  spacing_to_other_terrain_types 1
}
create_terrain DIRT3 {
  base_terrain DESERT
  number_of_clumps 35
  land_percent 8
  clumping_factor 6
}
create_terrain DIRT {
  base_terrain DESERT
  number_of_clumps 35
  land_percent 3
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
- `LEAVES` to `DESERT`
- `GRASS3` to `DIRT3`
- `DIRT2` to `DIRT`
- `PINE_FOREST` to `PALM_DESERT`
- the light, with `color_correction CC_DESERT` (Definitive Edition only)

I left `WATER` alone. Generate it once and see whether the new colours please you.

---

### 200

> **They ask:** Can you reskin this to savannah?
>
> > *[Map of 3,252 characters, whole in the lesson itself.]*

**Vitruvius:** Dry grass and acacias, and the same bones. Only names have changed; every number stands as it stood.

> *[Map of 3,326 characters, whole in the lesson itself.]*

What I changed:
- `GRASS` to `DLC_SAVANNAH`
- `PINE_FOREST` to `DLC_ACACIAFOREST`
- `PINETREE` to `DLC_ACACIATREE`
- the light, with `color_correction CC_SAVANNAH` (Definitive Edition only)

I left `DEEP_WATER`, `MED_WATER` and `WATER` alone. I also left the animals, for another beast may carry another amount of food. Generate it once and see whether the new colours please you.

---

### 201

> **They ask:** We play this on Saturday. Can you tell the players in plain words what to expect?
>
> > *[Map of 3,575 characters, whole in the lesson itself.]*

**Vitruvius:** I have read it from top to bottom. This is what your players will meet.

- **The land:** water everywhere; a grass 2 land of 60 percent; one grass land of 20 percent for each player
- **Woods:** pine forest of 1 percent in 3 clumps on grass 2
- **Near home:** 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; another 1 boar for each player, 16 to 22 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town
- **Out in the field:** 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
- **Beasts and the rest:** 6 hawks; 6 macaw; 2 pine trees for each player, 4 to 5 tiles from the town; 3 pine trees for each player, 6 to 8 tiles from the town; 2 wolves for each player, 30 to 40 tiles from the town; 2 wolves, each apart, more on larger maps, 40 to 120 tiles from the town

There is gold beyond the home mines, so whoever holds the open ground may outlast the other. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 16 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

How it plays, I cannot read here. Generate it a few times and walk round it.

---

### 202

> **They ask:** Put this map in the jungle. Nothing else may change.
>
> ```rms
> <LAND_GENERATION>
> base_terrain GRASS
> create_player_lands {
>   terrain_type GRASS2
>   land_percent 35
>   base_size 14
>   border_fuzziness 20
>   clumping_factor 20
>   set_zone_randomly
> }
>
> <TERRAIN_GENERATION>
> create_terrain FOREST {
>   base_terrain GRASS2
>   spacing_to_other_terrain_types 1
>   land_percent 5
>   number_of_clumps 9
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain FOREST {
>   base_terrain GRASS
>   spacing_to_other_terrain_types 1
>   land_percent 10
>   number_of_clumps 25
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain GRASS3 {
>   base_terrain GRASS
>   land_percent 10
>   number_of_clumps 40
>   set_scale_by_groups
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
  terrain_type GRASS2
  land_percent 35
  base_size 14
  border_fuzziness 20
  clumping_factor 20
  set_zone_randomly
}

<TERRAIN_GENERATION>
color_correction CC_JUNGLE
create_terrain JUNGLE {
  base_terrain GRASS2
  spacing_to_other_terrain_types 1
  land_percent 5
  number_of_clumps 9
  set_avoid_player_start_areas
  set_scale_by_groups
}
create_terrain JUNGLE {
  base_terrain DLC_JUNGLEGRASS
  spacing_to_other_terrain_types 1
  land_percent 10
  number_of_clumps 25
  set_avoid_player_start_areas
  set_scale_by_groups
}
create_terrain DLC_JUNGLELEAVES {
  base_terrain DLC_JUNGLEGRASS
  land_percent 10
  number_of_clumps 40
  set_scale_by_groups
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
- `GRASS` to `DLC_JUNGLEGRASS`
- `GRASS3` to `DLC_JUNGLELEAVES`
- `FOREST` to `JUNGLE`
- the light, with `color_correction CC_JUNGLE` (Definitive Edition only)

Generate it once and see whether the new colours please you.

---

### 203

> **They ask:** Everything after one point is ignored. Where is the mistake?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object WOLF {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 30
>   max_distance_to_players 40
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
> create_object HAWK {
>   number_of_objects 6
>   set_scaling_to_map_size
> }
> create_object WOLF {
>   number_of_groups 3
>   set_loose_grouping
>   number_of_objects 1
>   set_scaling_to_map_size
>   set_gaia_object_only
>   min_distance_group_placement 12
>   min_distance_to_players 40
>   max_distance_to_players 120
> }
> create_object PALMTREE {
>   number_of_objects 30
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 8
> }
> ```

**Vitruvius:** The block `create_object WOLF`, which opens on line 2, is never closed: its `}` is missing. From there on the script no longer says what you meant.

Put this in its place:

```rms
create_object WOLF {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 30
  max_distance_to_players 40
}
```

I have read it, not played it: generate it once and look.

---

### 204

> **They ask:** I want the gold on the road, but there is none.
>
> ```rms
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

The mended piece:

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

Fiat lux. Generate it and see.

---

### 205

> **They ask:** why does this not work
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DIRT3 {
>   base_terrain GRASS2
>   number_of_clumps 6
>   land_percent 3
>   spacing_to_other_terrain_types 0
>   set_sccale_by_groups
> }
> create_terrain DEEP_WATER {
>   base_terrain MED_WATER
>   number_of_clumps 8
>   spacing_to_other_terrain_types 3
>   land_percent 5
> }
> create_terrain DEEP_WATER {
>   base_terrain MED_WATER
>   number_of_clumps 30
>   spacing_to_other_terrain_types 1
>   land_percent 1
> }
>
> <OBJECTS_GENERATION>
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
> ```

**Vitruvius:** On line 7 stands `set_sccale_by_groups`, which is no command. The name is `set_scale_by_groups`. The game gives no warning: it passes over words that it does not know, and the setting is lost.

Put this in its place:

```rms
create_terrain DIRT3 {
  base_terrain GRASS2
  number_of_clumps 6
  land_percent 3
  spacing_to_other_terrain_types 0
  set_scale_by_groups
}
```

Try it in the game before you trust it; I can only read.

---

### 206

> **They ask:** I get the wrong terrain in one place.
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
> create_terrain PALM_DESERT {
>   base_terrain DIRT
>   spacing_to_other_terrain_types 5
>   land_percent 3
>   number_of_clumps 12
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain MED_WATER {
>   base_terrain WATR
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

**Vitruvius:** On line 42 the ground is called `WATR`. There is no such terrain; the name is `WATER`. The game does not complain about a name it does not know. It passes over it, or uses the last name that it did know, so the map looks wrong without an error.

This piece mended, and the rest can stay as it is:

```rms
create_terrain MED_WATER {
  base_terrain WATER
  number_of_clumps 3
  spacing_to_other_terrain_types 1
  land_percent 2
}
```

The checker is content with it now. Let the game have the last word.

---

### 207

> **They ask:** How many relics are on this map with 2 players?
>
> ```rms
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
>   number_of_objects 5
>   min_distance_to_players 25
>   temp_min_distance_group_placement 20
> }
> ```

**Vitruvius:** **5 relics** with 2 players, if the game finds room for all of them.

- 5, once for the whole map

---

### 208

> **They ask:** I see no turkey on my map, and nobody tells me why.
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
> create_terrain LEAVES {
>   base_terrain GRASS2
>   land_percent 4
>   number_of_clumps 16
>   set_scale_by_groups
>   spacing_to_other_terrain_types 3
> }
>
> <OBJECTS_GENERATION>
> create_object TURKEY {
>   number_of_objects 2
>   number_of_groups 2
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 20
>   max_distance_to_players 14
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

**Vitruvius:** Look at `create_object TURKEY`: `min_distance_to_players 20` is larger than `max_distance_to_players 14`. No tile lies both beyond 20 and within 14, so nothing is placed. The two numbers have changed places.

The mended piece:

```rms
create_object TURKEY {
  number_of_objects 2
  number_of_groups 2
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 20
  terrain_to_place_on GRASS2
}
```

I have read it, not played it: generate it once and look.

---

### 209

> **They ask:** One line here does nothing at all. Which?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain FOREST {
>   base_terrain GRASS
>   spacing_to_other_terrain_types 5
>   land_percent 10
>   number_of_clumps 7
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
>   min_disance_group_placement 6
> }
> create_object HAWK {
>   number_of_objects 3
> }
> create_object MACAW {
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
>   max_distance_to_other_zones 7
> }
> ```

**Vitruvius:** On line 69 stands `min_disance_group_placement`, which is no command. The name is `min_distance_group_placement`. The game gives no warning: it passes over words that it does not know, and the setting is lost.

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

### 210

> **They ask:** We play this on Saturday. Can you tell the players in plain words what to expect?
>
> > *[Map of 3,318 characters, whole in the lesson itself.]*

**Vitruvius:** So stands the land, as the script orders it.

- **The land:** leaves everywhere; one grass land of 40 percent for each player
- **In the town:** one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
- **Near home:** 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
- **Out in the field:** 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town
- **Beasts and the rest:** 3 macaw; 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin, more on larger maps; 25 shore fish, more on larger maps

There is gold beyond the home mines, so whoever holds the open ground may outlast the other. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 18 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

How it plays, I cannot read here. Generate it a few times and walk round it.

---

### 211

> **They ask:** Where is my boars?
>
> > *[Map of 3,141 characters, whole in the lesson itself.]*

**Vitruvius:** Look at `create_object BOAR`: `min_distance_to_players 22` is larger than `max_distance_to_players 16`. No tile lies both beyond 22 and within 16, so nothing is placed. The two numbers have changed places.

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

Fiat lux. Generate it and see.

---

[Next page](doctor_v1_10.md)
