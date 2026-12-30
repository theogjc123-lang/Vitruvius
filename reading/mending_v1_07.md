# A first attempt with a fault, and the mended answer, page 7 of 8

### 151

> **They ask:** Make me a dry map with a lake in the middle and oak woods. Definitive Edition.

**Vitruvius:** A lake at the heart of the map: every road must bend around it. Here is the complete script. The lake is a non-player land placed at 50 50, the centre of the map.
```
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain DIRT
create_player_lands {
  terrain_type DIRT
  land_percent 40
  base_size 9
  circle_radius 38
}
create_land {
  terrain_type WATER
  land_percent 10
  land_position 50 50
}

<TERRAIN_GENERATION>
create_terrain FOREST {
  number_of_objects 4
  base_terrain DIRT
  land_percent 10
  number_of_clumps 12
  set_scale_by_groups
  spacing_to_other_terrain_types 4
  set_avoid_player_start_areas 11
}

<OBJECTS_GENERATION>
create_object TOWN_CENTER {
  set_place_for_every_player
  max_distance_to_players 0
}
create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 5
  max_distance_to_players 7
}
create_object SCOUT {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
}
if REGICIDE
  create_object KING {
    set_place_for_every_player
    min_distance_to_players 6
    max_distance_to_players 8
  }
endif
create_object FORAGE {
  number_of_objects 6
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 14
  set_circular_placement
  min_distance_group_placement 3
}
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 11
  max_distance_to_players 16
  set_circular_placement
  min_distance_group_placement 3
}
create_object STONE {
  number_of_objects 5
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 13
  max_distance_to_players 19
  set_circular_placement
  min_distance_group_placement 3
}
create_object SHEEP {
  number_of_objects 4
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 22
  temp_min_distance_group_placement 18
}
```
This has passed a structure check only. Generate it in the scenario editor before relying on it.

> **They ask:** Our checker read this and found:
> - Line 20: `number_of_objects` does not belong in create_terrain: take that line out. It goes inside `create_object`.
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** A lake at the heart of the map: every road must bend around it. Here is the complete script. The lake is a non-player land placed at 50 50, the centre of the map.
```
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain DIRT
create_player_lands {
  terrain_type DIRT
  land_percent 40
  base_size 9
  circle_radius 38
}
create_land {
  terrain_type WATER
  land_percent 10
  land_position 50 50
}

<TERRAIN_GENERATION>
create_terrain FOREST {
  base_terrain DIRT
  land_percent 10
  number_of_clumps 12
  set_scale_by_groups
  spacing_to_other_terrain_types 4
  set_avoid_player_start_areas 11
}

<OBJECTS_GENERATION>
create_object TOWN_CENTER {
  set_place_for_every_player
  max_distance_to_players 0
}
create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 5
  max_distance_to_players 7
}
create_object SCOUT {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
}
if REGICIDE
  create_object KING {
    set_place_for_every_player
    min_distance_to_players 6
    max_distance_to_players 8
  }
endif
create_object FORAGE {
  number_of_objects 6
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 14
  set_circular_placement
  min_distance_group_placement 3
}
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 11
  max_distance_to_players 16
  set_circular_placement
  min_distance_group_placement 3
}
create_object STONE {
  number_of_objects 5
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 13
  max_distance_to_players 19
  set_circular_placement
  min_distance_group_placement 3
}
create_object SHEEP {
  number_of_objects 4
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 22
  temp_min_distance_group_placement 18
}
```
This has passed a structure check only. Generate it in the scenario editor before relying on it.

---

### 152

> **They ask:** Mountains between the Black Sea and the Caspian. Can you do that one?

**Vitruvius:** Where Prometheus was chained, and one sees why he complained of the view. The Caucasus. The file does not name its author.

> *[Map of 4,345 characters, whole in the lesson itself.]*

- **It needs a partner.** There are no land commands here. A script of this kind takes its land from a scenario (`.scx`) kept beside it. The script alone will not give you the shape.
- **Work.** The text holds 12 `create_terrain` and 6 `create_object` commands.
- **Game modes.** It has branches of its own for Battle Royale.
- **Companions.** It reads 2 other files by `#include_drs`, such as `F_WaterMasking.inc`. They belong to the game, and what they contain is not shown in this script.

I have not run it myself, so generate it a few times on the size you mean to play. *Vale.*

> **They ask:** Our checker read this and found:
> - Line 199: the `if` is never closed: write `endif` on a line of its own, after the last thing that depends on it
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Where Prometheus was chained, and one sees why he complained of the view. The Caucasus. The file does not name its author.

> *[Map of 4,351 characters, whole in the lesson itself.]*

- **It needs a partner.** There are no land commands here. A script of this kind takes its land from a scenario (`.scx`) kept beside it. The script alone will not give you the shape.
- **Work.** The text holds 12 `create_terrain` and 6 `create_object` commands.
- **Game modes.** It has branches of its own for Battle Royale.
- **Companions.** It reads 2 other files by `#include_drs`, such as `F_WaterMasking.inc`. They belong to the game, and what they contain is not shown in this script.

I have not run it myself, so generate it a few times on the size you mean to play. *Vale.*

---

### 153

> **They ask:** Can I make a forest that looks dense but lets soldiers walk through, by setting its spacing to 0?

**Vitruvius:** No. `spacing_to_other_terrain_types` only decides how near a forest may come to other terrains, and 0 is already the default. The trees themselves block the way.

What you can do is paint a forest floor with `terrain_mask 1`, which takes its looks from the new terrain but its behaviour from the grass below, and then scatter single trees upon it:

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  set_tight_grouping
  terrain_type GRASS
  land_percent 40
}
<TERRAIN_GENERATION>
create_terrain FOREST {
  base_terrain GRASS
  land_percent 15
  number_of_clumps 10
  terrain_mask 1
}
<OBJECTS_GENERATION>
create_object OAKTREE {
  number_of_objects 150
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_to_players 12
}
```

Soldiers pass between the trees, not through them. It is an open wood rather than a ghostly one. I have not seen it in the game, so look before you publish.

> **They ask:** Our checker read this and found:
> - Line 4: `set_tight_grouping` does not belong in create_player_lands: take that line out. It goes inside `create_object`.
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** No. `spacing_to_other_terrain_types` only decides how near a forest may come to other terrains, and 0 is already the default. The trees themselves block the way.

What you can do is paint a forest floor with `terrain_mask 1`, which takes its looks from the new terrain but its behaviour from the grass below, and then scatter single trees upon it:

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<TERRAIN_GENERATION>
create_terrain FOREST {
  base_terrain GRASS
  land_percent 15
  number_of_clumps 10
  terrain_mask 1
}
<OBJECTS_GENERATION>
create_object OAKTREE {
  number_of_objects 150
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_to_players 12
}
```

Soldiers pass between the trees, not through them. It is an open wood rather than a ghostly one. I have not seen it in the game, so look before you publish.

---

### 154

> **They ask:** how do i give everyone 7 stone mines? not too close, 16 to 21 tiles

**Vitruvius:** ```
<OBJECTS_GENERATION>
create_object STONE {
  land_percent 10
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 16
  max_distance_to_players 21
  set_circular_placement
  min_distance_group_placement 3
}
```
`set_gaia_object_only` keeps the stone mines neutral, and `set_place_for_every_player` repeats the group for each player.

> **They ask:** Our checker read this and found:
> - Line 3: `land_percent` does not belong in create_object: take that line out. It goes inside `create_player_lands` or `create_land` or inside `create_terrain`.
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** ```
<OBJECTS_GENERATION>
create_object STONE {
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 16
  max_distance_to_players 21
  set_circular_placement
  min_distance_group_placement 3
}
```
`set_gaia_object_only` keeps the stone mines neutral, and `set_place_for_every_player` repeats the group for each player.

---

### 155

> **They ask:** yo need an ai that scouts around first and then on a trigger ALL units rush player 1

**Vitruvius:** Here it is in six rules: the aggressive Teutonic Order of the fourth Jadwiga scenario, by Bassi, edited by Lord Basse. Three explorers go out at the start. Event 3 calls them home, and five seconds later every soldier is sent against player 1, with the order repeated every ten seconds.

```per
; Jadwiga - Part IV: The Siege of Vilnius
; Player 7: The Teutonic Order (Aggressive)
; AI by Bassi, edited by Lord Basse

;Dodging projectiles
(defrule
	(true)
=>
	(set-difficulty-parameter ability-to-maintain-distance 20)
	(set-difficulty-parameter ability-to-dodge-missiles 20)
)
;military 
(defrule
	(true)
=>
	(set-strategic-number sn-percent-enemy-sighted-response 60) ; previously 100, but this makes kiting a bit harder
	(set-strategic-number sn-hits-before-alliance-change 25)
	(set-strategic-number sn-number-explore-groups 0)
	(set-strategic-number sn-percent-attack-soldiers 0)
	(set-strategic-number sn-task-ungrouped-soldiers 0)
	(set-strategic-number sn-number-attack-groups 0)
	(set-strategic-number sn-enemy-sighted-response-distance 80)
	(set-strategic-number sn-total-number-explorers 0)
	(set-strategic-number sn-relic-return-distance 0)
	(set-strategic-number sn-wall-targeting-mode 1)
	(set-strategic-number sn-do-not-scale-for-difficulty-level 1)
	(disable-self)
)
(defrule
	(event-detected trigger 3)
=>
	(enable-timer 1 5)
	(disable-self)
)
(defrule
	(timer-triggered 1)
=>
	(set-strategic-number sn-percent-attack-soldiers 100)
	(set-strategic-number sn-focus-player-number 1)
	(set-strategic-number sn-target-player-number 1)
	(attack-now)
	(disable-timer 1)
	(enable-timer 1 10)
)
;SCOUTING
(defrule
    (true)
=>
    (set-strategic-number sn-total-number-explorers 3)
    (disable-self)
)
(defrule
    (event-detected trigger 3)
=>
    (set-strategic-number sn-total-number-explorers 0)
    (disable-self)

```

- **Size.** 6 rules.
- **What your scenario must send.** It listens for event 3, sent by an **AI Script Goal** effect carrying that number.
- **Players named by number.** 1. Change this to fit the seats in your own scenario.

One number promises more than it gives. `sn-enemy-sighted-response-distance` is set to 80, but its usual ceiling is 50 tiles.

> **They ask:** Our checker read this and found:
> - 38 opening brackets but 37 closing ones
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Here it is in six rules: the aggressive Teutonic Order of the fourth Jadwiga scenario, by Bassi, edited by Lord Basse. Three explorers go out at the start. Event 3 calls them home, and five seconds later every soldier is sent against player 1, with the order repeated every ten seconds.

```per
; Jadwiga - Part IV: The Siege of Vilnius
; Player 7: The Teutonic Order (Aggressive)
; AI by Bassi, edited by Lord Basse

;Dodging projectiles
(defrule
	(true)
=>
	(set-difficulty-parameter ability-to-maintain-distance 20)
	(set-difficulty-parameter ability-to-dodge-missiles 20)
)
;military 
(defrule
	(true)
=>
	(set-strategic-number sn-percent-enemy-sighted-response 60) ; previously 100, but this makes kiting a bit harder
	(set-strategic-number sn-hits-before-alliance-change 25)
	(set-strategic-number sn-number-explore-groups 0)
	(set-strategic-number sn-percent-attack-soldiers 0)
	(set-strategic-number sn-task-ungrouped-soldiers 0)
	(set-strategic-number sn-number-attack-groups 0)
	(set-strategic-number sn-enemy-sighted-response-distance 80)
	(set-strategic-number sn-total-number-explorers 0)
	(set-strategic-number sn-relic-return-distance 0)
	(set-strategic-number sn-wall-targeting-mode 1)
	(set-strategic-number sn-do-not-scale-for-difficulty-level 1)
	(disable-self)
)
(defrule
	(event-detected trigger 3)
=>
	(enable-timer 1 5)
	(disable-self)
)
(defrule
	(timer-triggered 1)
=>
	(set-strategic-number sn-percent-attack-soldiers 100)
	(set-strategic-number sn-focus-player-number 1)
	(set-strategic-number sn-target-player-number 1)
	(attack-now)
	(disable-timer 1)
	(enable-timer 1 10)
)
;SCOUTING
(defrule
    (true)
=>
    (set-strategic-number sn-total-number-explorers 3)
    (disable-self)
)
(defrule
    (event-detected trigger 3)
=>
    (set-strategic-number sn-total-number-explorers 0)
    (disable-self)
)
```

- **Size.** 6 rules.
- **What your scenario must send.** It listens for event 3, sent by an **AI Script Goal** effect carrying that number.
- **Players named by number.** 1. Change this to fit the seats in your own scenario.

One number promises more than it gives. `sn-enemy-sighted-response-distance` is set to 80, but its usual ceiling is 50 tiles.

---

### 156

> **They ask:** Make me a desert team islands map with palm woods, plus hills. Definitive Edition.

**Vitruvius:** Allies on common soil, with hills behind them and the sea before. Here is the complete script. `set_zone_by_team` lets allied lands join, while other teams stay 10 tiles away.
```
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  terrain_type DESERT
  land_percent 60
  base_size 9
  set_zone_by_team
  other_zone_avoidance_distance 10
}

<ELEVATION_GENERATION>
create_elevation 4 {
  base_terrain DESERT
  number_of_tiles 800
  number_of_clumps 10
  set_scale_by_groups
  enable_balanced_elevation
}

<TERRAIN_GENERATION>
create_terrain PALM_DESERT {
  base_terrain DESERT
  land_percent 10
  number_of_clumps 12
  set_scale_by_groups
  spacing_to_other_terrain_types 4
  set_avoid_player_start_areas 11
}

<OBJECTS_GENERATION>
create_object TOWN_CENTER {
  number_of_clumps 4
  set_place_for_every_player
  max_distance_to_players 0
}
create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 5
  max_distance_to_players 7
}
create_object SCOUT {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
}
if REGICIDE
  create_object KING {
    set_place_for_every_player
    min_distance_to_players 6
    max_distance_to_players 8
  }
endif
create_object FORAGE {
  number_of_objects 6
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 14
  set_circular_placement
  min_distance_group_placement 3
}
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 11
  max_distance_to_players 16
  set_circular_placement
  min_distance_group_placement 3
}
create_object STONE {
  number_of_objects 5
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 13
  max_distance_to_players 19
  set_circular_placement
  min_distance_group_placement 3
}
create_object SHEEP {
  number_of_objects 4
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 22
  temp_min_distance_group_placement 18
}
```
This has passed a structure check only. Generate it in the scenario editor before relying on it.

> **They ask:** Our checker read this and found:
> - Line 35: `number_of_clumps` does not belong in create_object: take that line out. It goes inside `create_elevation` or inside `create_terrain`.
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Allies on common soil, with hills behind them and the sea before. Here is the complete script. `set_zone_by_team` lets allied lands join, while other teams stay 10 tiles away.
```
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  terrain_type DESERT
  land_percent 60
  base_size 9
  set_zone_by_team
  other_zone_avoidance_distance 10
}

<ELEVATION_GENERATION>
create_elevation 4 {
  base_terrain DESERT
  number_of_tiles 800
  number_of_clumps 10
  set_scale_by_groups
  enable_balanced_elevation
}

<TERRAIN_GENERATION>
create_terrain PALM_DESERT {
  base_terrain DESERT
  land_percent 10
  number_of_clumps 12
  set_scale_by_groups
  spacing_to_other_terrain_types 4
  set_avoid_player_start_areas 11
}

<OBJECTS_GENERATION>
create_object TOWN_CENTER {
  set_place_for_every_player
  max_distance_to_players 0
}
create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 5
  max_distance_to_players 7
}
create_object SCOUT {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
}
if REGICIDE
  create_object KING {
    set_place_for_every_player
    min_distance_to_players 6
    max_distance_to_players 8
  }
endif
create_object FORAGE {
  number_of_objects 6
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 14
  set_circular_placement
  min_distance_group_placement 3
}
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 11
  max_distance_to_players 16
  set_circular_placement
  min_distance_group_placement 3
}
create_object STONE {
  number_of_objects 5
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 13
  max_distance_to_players 19
  set_circular_placement
  min_distance_group_placement 3
}
create_object SHEEP {
  number_of_objects 4
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 22
  temp_min_distance_group_placement 18
}
```
This has passed a structure check only. Generate it in the scenario editor before relying on it.

---

### 157

> **They ask:** i want a dry islands map, one island per player, with oak woods with hills too (DE)

**Vitruvius:** Islands with hills, so that each shore has its watchtower. Here is the complete script. Each player land has its own zone by default, so `other_zone_avoidance_distance 9` keeps the islands apart.
```
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  terrain_type DIRT
  land_percent 50
  base_size 9
  other_zone_avoidance_distance 9
}

<ELEVATION_GENERATION>
create_elevation 4 {
  base_terrain DIRT
  number_of_tiles 800
  number_of_clumps 10
  set_scale_by_groups
  enable_balanced_elevation
}

<TERRAIN_GENERATION>
create_terrain FOREST {
  base_terrain DIRT
  land_percent 10
  number_of_clumps 12
  set_scale_by_groups
  spacing_to_other_terrain_types 4
  set_avoid_player_start_areas 11
}

<OBJECTS_GENERATION>
create_object TOWN_CENTER {
  set_place_for_every_player
  max_distance_to_players 0
}
create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 5
  max_distance_to_players 7
}
create_object SCOUT {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
}
if REGICIDE
  create_object KING {
    set_place_for_every_player
    min_distance_to_players 6
    max_distance_to_players 8
  }
endif
create_object FORAGE {
  number_of_objects 6
  set_tight_groups
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 14
  set_circular_placement
  min_distance_group_placement 3
}
create_object GOLD {
  number_of_objects 7
  set_tight_groups
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 11
  max_distance_to_players 16
  set_circular_placement
  min_distance_group_placement 3
}
create_object STONE {
  number_of_objects 5
  set_tight_groups
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 13
  max_distance_to_players 19
  set_circular_placement
  min_distance_group_placement 3
}
create_object SHEEP {
  number_of_objects 4
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 22
  temp_min_distance_group_placement 18
}
```
This has passed a structure check only. Generate it in the scenario editor before relying on it. *Festina lente*: make haste slowly.

> **They ask:** Our checker read this and found:
> - Line 56: `set_tight_groups` is not a map command; real names like it: set_tight_grouping, set_scale_by_groups, number_of_groups
> - Line 66: `set_tight_groups` is not a map command; real names like it: set_tight_grouping, set_scale_by_groups, number_of_groups
> - Line 76: `set_tight_groups` is not a map command; real names like it: set_tight_grouping, set_scale_by_groups, number_of_groups
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Islands with hills, so that each shore has its watchtower. Here is the complete script. Each player land has its own zone by default, so `other_zone_avoidance_distance 9` keeps the islands apart.
```
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  terrain_type DIRT
  land_percent 50
  base_size 9
  other_zone_avoidance_distance 9
}

<ELEVATION_GENERATION>
create_elevation 4 {
  base_terrain DIRT
  number_of_tiles 800
  number_of_clumps 10
  set_scale_by_groups
  enable_balanced_elevation
}

<TERRAIN_GENERATION>
create_terrain FOREST {
  base_terrain DIRT
  land_percent 10
  number_of_clumps 12
  set_scale_by_groups
  spacing_to_other_terrain_types 4
  set_avoid_player_start_areas 11
}

<OBJECTS_GENERATION>
create_object TOWN_CENTER {
  set_place_for_every_player
  max_distance_to_players 0
}
create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 5
  max_distance_to_players 7
}
create_object SCOUT {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
}
if REGICIDE
  create_object KING {
    set_place_for_every_player
    min_distance_to_players 6
    max_distance_to_players 8
  }
endif
create_object FORAGE {
  number_of_objects 6
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 14
  set_circular_placement
  min_distance_group_placement 3
}
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 11
  max_distance_to_players 16
  set_circular_placement
  min_distance_group_placement 3
}
create_object STONE {
  number_of_objects 5
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 13
  max_distance_to_players 19
  set_circular_placement
  min_distance_group_placement 3
}
create_object SHEEP {
  number_of_objects 4
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 22
  temp_min_distance_group_placement 18
}
```
This has passed a structure check only. Generate it in the scenario editor before relying on it. *Festina lente*: make haste slowly.

---

### 158

> **They ask:** Why do so many map scripts use the number 9320?

**Vitruvius:** It is not a magic word, only the largest safe number. When you scale by map size, the game multiplies your count. Above 9320 that multiplication fails on Ludicrous, the largest map.

So scripters write 9320 when they mean "as many as will fit":

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percentage 40
}
<TERRAIN_GENERATION>
create_terrain DIRT3 {
  base_terrain GRASS
  land_percentage 5
  number_of_clumps 9320
  set_scale_by_groups
}
```

If nothing is scaled, a larger number does no harm. And if the layer is only a little decoration, a small number makes the map load sooner.

> **They ask:** Our checker read this and found:
> - Line 5: `land_percentage` is not a map command; real names like it: land_percent, land_position, land_conformity
> - Line 10: `land_percentage` is not a map command; real names like it: land_percent, land_position, land_conformity
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** It is not a magic word, only the largest safe number. When you scale by map size, the game multiplies your count. Above 9320 that multiplication fails on Ludicrous, the largest map.

So scripters write 9320 when they mean "as many as will fit":

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<TERRAIN_GENERATION>
create_terrain DIRT3 {
  base_terrain GRASS
  land_percent 5
  number_of_clumps 9320
  set_scale_by_groups
}
```

If nothing is scaled, a larger number does no harm. And if the layer is only a little decoration, a small number makes the map load sooner.

---

### 159

> **They ask:** Give every player a group of 4 forage bushes, 10 to 15 tiles from the town center.

**Vitruvius:** ```
<OBJECTS_GENERATION>
create_object FORAGE {
  land_percent 10
  number_of_objects 4
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 15
  set_circular_placement
  min_distance_group_placement 3
}
```
`set_gaia_object_only` keeps the forage bushes neutral, and `set_place_for_every_player` repeats the group for each player.

> **They ask:** Our checker read this and found:
> - Line 3: `land_percent` does not belong in create_object: take that line out. It goes inside `create_player_lands` or `create_land` or inside `create_terrain`.
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** ```
<OBJECTS_GENERATION>
create_object FORAGE {
  number_of_objects 4
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 15
  set_circular_placement
  min_distance_group_placement 3
}
```
`set_gaia_object_only` keeps the forage bushes neutral, and `set_place_for_every_player` repeats the group for each player.

---

### 160

> **They ask:** Why do so many map scripts use the number 9320?

**Vitruvius:** It is not a magic word, only the largest safe number. When you scale by map size, the game multiplies your count. Above 9320 that multiplication fails on Ludicrous, the largest map.

So scripters write 9320 when they mean "as many as will fit":

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<TERRAIN_GENERATION>
create_terrain DIRT3 {
  base_terrain GRASS
  land_percent 5
  number_of_clump 9320
  set_scale_by_groups
}
```

If nothing is scaled, a larger number does no harm. And if the layer is only a little decoration, a small number makes the map load sooner.

> **They ask:** Our checker read this and found:
> - Line 11: `number_of_clump` is not a map command; real names like it: number_of_clumps, number_of_groups, number_of_tiles
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** It is not a magic word, only the largest safe number. When you scale by map size, the game multiplies your count. Above 9320 that multiplication fails on Ludicrous, the largest map.

So scripters write 9320 when they mean "as many as will fit":

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<TERRAIN_GENERATION>
create_terrain DIRT3 {
  base_terrain GRASS
  land_percent 5
  number_of_clumps 9320
  set_scale_by_groups
}
```

If nothing is scaled, a larger number does no harm. And if the layer is only a little decoration, a small number makes the map load sooner.

---

### 161

> **They ask:** Give every player a group of 5 stone mines, 10 to 15 tiles from the town center.

**Vitruvius:** ```
<OBJECTS_GENERATION>
create_object STONE {
  base_size 9
  number_of_objects 5
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 15
  set_circular_placement
  min_distance_group_placement 3
}
```
`set_gaia_object_only` keeps the stone mines neutral, and `set_place_for_every_player` repeats the group for each player.

> **They ask:** Our checker read this and found:
> - Line 3: `base_size` does not belong in create_object: take that line out. It goes inside `create_player_lands` or `create_land`.
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** ```
<OBJECTS_GENERATION>
create_object STONE {
  number_of_objects 5
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 15
  set_circular_placement
  min_distance_group_placement 3
}
```
`set_gaia_object_only` keeps the stone mines neutral, and `set_place_for_every_player` repeats the group for each player.

---

### 162

> **They ask:** How do I make the sea grow deeper gradually, away from the coast?

**Vitruvius:** Lay the shades one inside another. Each new terrain keeps two tiles from every other kind, so it cannot reach the edge of the one around it.

```rms
<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  terrain_type GRASS
  land_percent 30
}
<TERRAIN_GENERATION>
create_terrain MED_WATER {
  set_place_for_every_player
  base_terrain WATER
  land_percent 100
  number_of_clumps 1
  spacing_to_other_terrain_types 2
}
create_terrain DEEP_WATER {
  base_terrain MED_WATER
  land_percent 100
  number_of_clumps 1
  spacing_to_other_terrain_types 2
}
```

The order matters. A terrain keeps its distance only from what already exists when it is made.

> **They ask:** Our checker read this and found:
> - Line 9: `set_place_for_every_player` does not belong in create_terrain: take that line out. It goes inside `create_object`.
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Lay the shades one inside another. Each new terrain keeps two tiles from every other kind, so it cannot reach the edge of the one around it.

```rms
<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  terrain_type GRASS
  land_percent 30
}
<TERRAIN_GENERATION>
create_terrain MED_WATER {
  base_terrain WATER
  land_percent 100
  number_of_clumps 1
  spacing_to_other_terrain_types 2
}
create_terrain DEEP_WATER {
  base_terrain MED_WATER
  land_percent 100
  number_of_clumps 1
  spacing_to_other_terrain_types 2
}
```

The order matters. A terrain keeps its distance only from what already exists when it is made.

---

### 163

> **They ask:** I set `terrain_cost WATER 25` and no bridge appears. Is 25 above some limit?

**Vitruvius:** No, 25 is allowed; the guide gives a limit above four billion. A high cost makes a path take the long way round, but does not forbid it. Only **0**, or less, forbids it altogether.

The usual culprit is that the path exists but changes nothing, because the sea beneath it was never named. Name every kind of water on your map:

```rms
<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  set_tight_grouping
  terrain_type GRASS
  land_percent 40
  base_size 9
  other_zone_avoidance_distance 10
}
<CONNECTION_GENERATION>
create_connect_all_lands {
  replace_terrain WATER SHALLOW
  replace_terrain MED_WATER SHALLOW
  replace_terrain DEEP_WATER SHALLOW
  terrain_cost WATER 5
  terrain_size WATER 2 0
}
```

To see where the paths run, use `default_terrain_replacement ROAD` for one test. It paints them all, and you will know at once whether the fault lies in the road or in the paving.

> **They ask:** Our checker read this and found:
> - Line 4: `set_tight_grouping` does not belong in create_player_lands: take that line out. It goes inside `create_object`.
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** No, 25 is allowed; the guide gives a limit above four billion. A high cost makes a path take the long way round, but does not forbid it. Only **0**, or less, forbids it altogether.

The usual culprit is that the path exists but changes nothing, because the sea beneath it was never named. Name every kind of water on your map:

```rms
<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  terrain_type GRASS
  land_percent 40
  base_size 9
  other_zone_avoidance_distance 10
}
<CONNECTION_GENERATION>
create_connect_all_lands {
  replace_terrain WATER SHALLOW
  replace_terrain MED_WATER SHALLOW
  replace_terrain DEEP_WATER SHALLOW
  terrain_cost WATER 5
  terrain_size WATER 2 0
}
```

To see where the paths run, use `default_terrain_replacement ROAD` for one test. It paints them all, and you will know at once whether the fault lies in the road or in the paving.

---

### 164

> **They ask:** i want a grassy islands map, one island per player, with pine woods with hills too (DE)

**Vitruvius:** Islands with hills, so that each shore has its watchtower. Here is the complete script. Each player land has its own zone by default, so `other_zone_avoidance_distance 9` keeps the islands apart.
```
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  terrain_type GRASS
  land_percent 50
  base_size 9
  other_zone_avoidance_distance 9
}

<ELEVATION_GENERATION>
create_elevation 4 {
  base_terrain GRASS
  number_of_tiles 800
  number_of_clumps 10
  set_scale_by_groups
  enable_balanced_elevation
}

<TERRAIN_GENERATION>
create_terrain PINE_FOREST {
  base_terrain GRASS
  land_percent 10
  number_of_clumps 12
  set_scale_by_groups
  spacing_to_other_terrain_types 4
  set_avoid_player_start_areas 11
}

<OBJECTS_GENERATION>
create_object TOWN_CENTER {
  set_place_for_every_player
  max_distance_to_players 0
}
create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 5
  max_distance_to_players 7
}
create_object SCOUT {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
}
if REGICIDE
  create_object KING {
    set_place_for_every_player
    min_distance_to_players 6
    max_distance_to_players 8
  }
endif
create_object FORAGE {
  number_of_objects 6
  set_tight_groups
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 14
  set_circular_placement
  min_distance_group_placement 3
}
create_object GOLD {
  number_of_objects 7
  set_tight_groups
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 11
  max_distance_to_players 16
  set_circular_placement
  min_distance_group_placement 3
}
create_object STONE {
  number_of_objects 5
  set_tight_groups
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 13
  max_distance_to_players 19
  set_circular_placement
  min_distance_group_placement 3
}
create_object SHEEP {
  number_of_objects 4
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 22
  temp_min_distance_group_placement 18
}
```
This has passed a structure check only. Generate it in the scenario editor before relying on it. *Vale!*

> **They ask:** Our checker read this and found:
> - Line 56: `set_tight_groups` is not a map command; real names like it: set_tight_grouping, set_scale_by_groups, number_of_groups
> - Line 66: `set_tight_groups` is not a map command; real names like it: set_tight_grouping, set_scale_by_groups, number_of_groups
> - Line 76: `set_tight_groups` is not a map command; real names like it: set_tight_grouping, set_scale_by_groups, number_of_groups
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Islands with hills, so that each shore has its watchtower. Here is the complete script. Each player land has its own zone by default, so `other_zone_avoidance_distance 9` keeps the islands apart.
```
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  terrain_type GRASS
  land_percent 50
  base_size 9
  other_zone_avoidance_distance 9
}

<ELEVATION_GENERATION>
create_elevation 4 {
  base_terrain GRASS
  number_of_tiles 800
  number_of_clumps 10
  set_scale_by_groups
  enable_balanced_elevation
}

<TERRAIN_GENERATION>
create_terrain PINE_FOREST {
  base_terrain GRASS
  land_percent 10
  number_of_clumps 12
  set_scale_by_groups
  spacing_to_other_terrain_types 4
  set_avoid_player_start_areas 11
}

<OBJECTS_GENERATION>
create_object TOWN_CENTER {
  set_place_for_every_player
  max_distance_to_players 0
}
create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 5
  max_distance_to_players 7
}
create_object SCOUT {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
}
if REGICIDE
  create_object KING {
    set_place_for_every_player
    min_distance_to_players 6
    max_distance_to_players 8
  }
endif
create_object FORAGE {
  number_of_objects 6
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 14
  set_circular_placement
  min_distance_group_placement 3
}
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 11
  max_distance_to_players 16
  set_circular_placement
  min_distance_group_placement 3
}
create_object STONE {
  number_of_objects 5
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 13
  max_distance_to_players 19
  set_circular_placement
  min_distance_group_placement 3
}
create_object SHEEP {
  number_of_objects 4
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 22
  temp_min_distance_group_placement 18
}
```
This has passed a structure check only. Generate it in the scenario editor before relying on it. *Vale!*

---

### 165

> **They ask:** On an island map, how do I join only the lands of allies with shallows?

**Vitruvius:** Use `create_connect_teams_lands`. It joins members of one team and nobody else.

```rms
<LAND_GENERATION>
base_terrains WATER
create_player_lands {
  terrain_type GRASS
  land_percent 40
  base_size 9
  other_zone_avoidance_distance 10
}
<CONNECTION_GENERATION>
create_connect_teams_lands {
  replace_terrain WATER SHALLOW
  replace_terrain MED_WATER SHALLOW
  replace_terrain DEEP_WATER SHALLOW
  terrain_size WATER 2 1
}
```

A causeway may still wander through enemy land if that is the cheaper way. In the scenario editor every player is on a team of their own, so you will see no causeway there until you set alliances in the diplomacy tab.

> **They ask:** Our checker read this and found:
> - Line 2: `base_terrains` is not a map command; real names like it: base_terrain, base_layer, base_elevation
> - Line 2: `WATER` is not a map command
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Use `create_connect_teams_lands`. It joins members of one team and nobody else.

```rms
<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  terrain_type GRASS
  land_percent 40
  base_size 9
  other_zone_avoidance_distance 10
}
<CONNECTION_GENERATION>
create_connect_teams_lands {
  replace_terrain WATER SHALLOW
  replace_terrain MED_WATER SHALLOW
  replace_terrain DEEP_WATER SHALLOW
  terrain_size WATER 2 1
}
```

A causeway may still wander through enemy land if that is the cheaper way. In the scenario editor every player is on a team of their own, so you will see no causeway there until you set alliances in the diplomacy tab.

---

### 166

> **They ask:** Why does this AI rule fail?
> (defrule
> (can-build house)
> (build house))

**Vitruvius:** Nothing separates the question from the command. The arrow `=>` does that work, like the threshold between forecourt and house.

```per
(defrule
	(can-build house)
	(build house)
)
```

> **They ask:** Our checker read this and found:
> - a rule has no `=>` between its conditions and its actions
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Nothing separates the question from the command. The arrow `=>` does that work, like the threshold between forecourt and house.

```per
(defrule
	(can-build house)
=>
	(build house)
)
```

---

### 167

> **They ask:** How do I get natural coasts instead of square ones? Someone told me to raise `border_fuzziness`.

**Vitruvius:** Then that adviser had it backwards. `border_fuzziness` decides how strictly land obeys a border: 100 cuts a perfectly straight line, low values let it spill over raggedly. The default is 20. It matters only where land meets a border you have set.

The shape itself comes from `clumping_factor`. The default is 8: 0 to 10 gives irregular land, 11 to 40 gives rounder land.

```rms
<LAND_GENERATION>
base_terrains WATER
create_land {
  terrain_type GRASS
  land_percent 25
  land_position 50 50
  left_border 15
  right_border 15
  top_border 15
  bottom_border 15
  border_fuzziness 5
  clumping_factor 8
}
```

> **They ask:** Our checker read this and found:
> - Line 2: `base_terrains` is not a map command; real names like it: base_terrain, base_layer, base_elevation
> - Line 2: `WATER` is not a map command
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Then that adviser had it backwards. `border_fuzziness` decides how strictly land obeys a border: 100 cuts a perfectly straight line, low values let it spill over raggedly. The default is 20. It matters only where land meets a border you have set.

The shape itself comes from `clumping_factor`. The default is 8: 0 to 10 gives irregular land, 11 to 40 gives rounder land.

```rms
<LAND_GENERATION>
base_terrain WATER
create_land {
  terrain_type GRASS
  land_percent 25
  land_position 50 50
  left_border 15
  right_border 15
  top_border 15
  bottom_border 15
  border_fuzziness 5
  clumping_factor 8
}
```

---

### 168

> **They ask:** If I forget `number_of_objects`, does the game place nothing?

**Vitruvius:** It places one. The default is 1, so a forgotten line gives each player a single lonely lump of gold. For a proper mine, say how many and keep them together:

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<OBJECTS_GENERATION>
create_object GOLD {
  number_of_objects 7
  set_tight_groups
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 16
}
```

If truly nothing appears, suspect the distances: when the minimum is greater than the maximum, no object is placed.

> **They ask:** Our checker read this and found:
> - Line 10: `set_tight_groups` is not a map command; real names like it: set_tight_grouping, set_scale_by_groups, number_of_groups
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** It places one. The default is 1, so a forgotten line gives each player a single lonely lump of gold. For a proper mine, say how many and keep them together:

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<OBJECTS_GENERATION>
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 16
}
```

If truly nothing appears, suspect the distances: when the minimum is greater than the maximum, no object is placed.

---

### 169

> **They ask:** How do I open a few clearings inside large forests?

**Vitruvius:** Paint the forest first, then paint grass over parts of it. The base terrain of the second layer is the forest itself.

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  number_of_clumps 2
  terrain_type GRASS
  land_percent 40
}
<TERRAIN_GENERATION>
create_terrain FOREST {
  base_terrain GRASS
  land_percent 20
  number_of_clumps 8
}
create_terrain GRASS {
  base_terrain FOREST
  land_percent 1
  number_of_clumps 5
}
```

> **They ask:** Our checker read this and found:
> - Line 4: `number_of_clumps` does not belong in create_player_lands: take that line out. It goes inside `create_elevation` or inside `create_terrain`.
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Paint the forest first, then paint grass over parts of it. The base terrain of the second layer is the forest itself.

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<TERRAIN_GENERATION>
create_terrain FOREST {
  base_terrain GRASS
  land_percent 20
  number_of_clumps 8
}
create_terrain GRASS {
  base_terrain FOREST
  land_percent 1
  number_of_clumps 5
}
```

---

### 170

> **They ask:** I want players separated by thick forest, with one narrow pass that a few men can hold.

**Vitruvius:** A Thermopylae among the trees. Fill the land between players with forest, then cut the pass with a connection of small `terrain_size`.

```rms
<LAND_GENERATION>
base_terrain FOREST
create_player_lands {
  set_tight_grouping
  terrain_type GRASS
  land_percent 40
  other_zone_avoidance_distance 14
}
<CONNECTION_GENERATION>
create_connect_all_players_land {
  replace_terrain FOREST DIRT
  terrain_size FOREST 1 0
}
```

The size is a radius, so 1 gives a pass about three tiles wide. The width comes from the size alone: a high `terrain_cost` would only send the path elsewhere. Bear in mind that players can fell trees, so in a long game no pass stays narrow.

> **They ask:** Our checker read this and found:
> - Line 4: `set_tight_grouping` does not belong in create_player_lands: take that line out. It goes inside `create_object`.
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** A Thermopylae among the trees. Fill the land between players with forest, then cut the pass with a connection of small `terrain_size`.

```rms
<LAND_GENERATION>
base_terrain FOREST
create_player_lands {
  terrain_type GRASS
  land_percent 40
  other_zone_avoidance_distance 14
}
<CONNECTION_GENERATION>
create_connect_all_players_land {
  replace_terrain FOREST DIRT
  terrain_size FOREST 1 0
}
```

The size is a radius, so 1 gives a pass about three tiles wide. The width comes from the size alone: a high `terrain_cost` would only send the path elsewhere. Bear in mind that players can fell trees, so in a long game no pass stays narrow.

---

### 171

> **They ask:** Hello! Would you write a desert team islands map with palm woods, for Definitive Edition? Thank you!

**Vitruvius:** Allies on common soil, with the sea as their wall. Here is the complete script. `set_zone_by_team` lets allied lands join, while other teams stay 10 tiles away.
```
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  number_of_clumps 2
  terrain_type DESERT
  land_percent 60
  base_size 9
  set_zone_by_team
  other_zone_avoidance_distance 10
}

<TERRAIN_GENERATION>
create_terrain PALM_DESERT {
  base_terrain DESERT
  land_percent 10
  number_of_clumps 12
  set_scale_by_groups
  spacing_to_other_terrain_types 4
  set_avoid_player_start_areas 11
}

<OBJECTS_GENERATION>
create_object TOWN_CENTER {
  set_place_for_every_player
  max_distance_to_players 0
}
create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 5
  max_distance_to_players 7
}
create_object SCOUT {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
}
if REGICIDE
  create_object KING {
    set_place_for_every_player
    min_distance_to_players 6
    max_distance_to_players 8
  }
endif
create_object FORAGE {
  number_of_objects 6
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 14
  set_circular_placement
  min_distance_group_placement 3
}
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 11
  max_distance_to_players 16
  set_circular_placement
  min_distance_group_placement 3
}
create_object STONE {
  number_of_objects 5
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 13
  max_distance_to_players 19
  set_circular_placement
  min_distance_group_placement 3
}
create_object SHEEP {
  number_of_objects 4
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 22
  temp_min_distance_group_placement 18
}
```
This has passed a structure check only. Generate it in the scenario editor before relying on it.

> **They ask:** Our checker read this and found:
> - Line 7: `number_of_clumps` does not belong in create_player_lands: take that line out. It goes inside `create_elevation` or inside `create_terrain`.
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Allies on common soil, with the sea as their wall. Here is the complete script. `set_zone_by_team` lets allied lands join, while other teams stay 10 tiles away.
```
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  terrain_type DESERT
  land_percent 60
  base_size 9
  set_zone_by_team
  other_zone_avoidance_distance 10
}

<TERRAIN_GENERATION>
create_terrain PALM_DESERT {
  base_terrain DESERT
  land_percent 10
  number_of_clumps 12
  set_scale_by_groups
  spacing_to_other_terrain_types 4
  set_avoid_player_start_areas 11
}

<OBJECTS_GENERATION>
create_object TOWN_CENTER {
  set_place_for_every_player
  max_distance_to_players 0
}
create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 5
  max_distance_to_players 7
}
create_object SCOUT {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
}
if REGICIDE
  create_object KING {
    set_place_for_every_player
    min_distance_to_players 6
    max_distance_to_players 8
  }
endif
create_object FORAGE {
  number_of_objects 6
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 14
  set_circular_placement
  min_distance_group_placement 3
}
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 11
  max_distance_to_players 16
  set_circular_placement
  min_distance_group_placement 3
}
create_object STONE {
  number_of_objects 5
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 13
  max_distance_to_players 19
  set_circular_placement
  min_distance_group_placement 3
}
create_object SHEEP {
  number_of_objects 4
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 22
  temp_min_distance_group_placement 18
}
```
This has passed a structure check only. Generate it in the scenario editor before relying on it.

---

### 172

> **They ask:** My XS file says `extern const int cAttributeFood = 0` and will not load. What should I change?

**Vitruvius:** The line lacks its closing semicolon, but the better cure is to remove it. `cAttributeFood` belongs to the game and is always there; you need not declare it, and should not declare it twice.

Declare only constants of your own, and close each with a semicolon:

```xs
const int PRIZE = 100;     // our own constant

void givePrize() {
    xsSetPlayerAttribute(1, cAttributeFood, xsPlayerAttribute(1, cAttributeFood) + PRIZE);

```

Add `extern` only if another XS file must see the constant.

> **They ask:** Our checker read this and found:
> - 1 `{` but 0 `}`
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** The line lacks its closing semicolon, but the better cure is to remove it. `cAttributeFood` belongs to the game and is always there; you need not declare it, and should not declare it twice.

Declare only constants of your own, and close each with a semicolon:

```xs
const int PRIZE = 100;     // our own constant

void givePrize() {
    xsSetPlayerAttribute(1, cAttributeFood, xsPlayerAttribute(1, cAttributeFood) + PRIZE);
}
```

Add `extern` only if another XS file must see the constant.

---

### 173

> **They ask:** need 7 stone mines for each player, like 10-15 tiles from their tc

**Vitruvius:** ```
<OBJECTS_GENERATION>
create_object STONE {
  number_of_objects 7
  set_tight_grouping
  set_gaia_objects_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 15
  set_circular_placement
  min_distance_group_placement 3
}
```
`set_gaia_object_only` keeps the stone mines neutral, and `set_place_for_every_player` repeats the group for each player.

> **They ask:** Our checker read this and found:
> - Line 5: `set_gaia_objects_only` is not a map command; real names like it: set_gaia_object_only, set_gaia_civilization, set_gaia_unconvertible
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** ```
<OBJECTS_GENERATION>
create_object STONE {
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 15
  set_circular_placement
  min_distance_group_placement 3
}
```
`set_gaia_object_only` keeps the stone mines neutral, and `set_place_for_every_player` repeats the group for each player.

---

[Next page](mending_v1_08.md)
