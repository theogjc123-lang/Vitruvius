# A first attempt with a fault, and the mended answer, page 4 of 8

### 74

> **They ask:** can an AI sit still and then 30 sec after i fire a trigger go absolutely berserk

**Vitruvius:** It can. This is the Teutonic Order of the sixth Jadwiga scenario, by Lord Basse, and it works in three clear stages kept in goal 1. At 0 it stands still. Event 42 makes it 1, and a timer of 30 seconds begins. When that rings the goal becomes 2 and every soldier attacks, with the order renewed every five seconds.

```per
; Jadwiga - Part VI: The Fruits of Her Labor
; Player 5: The Teutonic Order (Aggressive Enemy)
; AI by Lord Basse

(defrule
	(true)
	=>
	(set-goal 1 0)
	(disable-self)
)

(defrule
	(event-detected trigger 42)
	=>
	(set-goal 1 1)
	(disable-self)
)


(defrule		; keeps the AI immobile at the start
	(goal 1 0)
=>
        (set-strategic-number sn-maximum-food-drop-distance 0)
	(set-strategic-number sn-maximum-wood-drop-distance 0)
	(set-strategic-number sn-maximum-gold-drop-distance 0)
	(set-strategic-number sn-maximum-hunt-drop-distance 0)
	(set-strategic-number sn-maximum-stone-drop-distance 0)
	(set-strategic-number sn-food-gatherer-percentage 0)
	(set-strategic-number sn-wood-gatherer-percentage 0)
	(set-strategic-number sn-gold-gatherer-percentage 0)
	(set-strategic-number sn-stone-gatherer-percentage 0)
	(set-strategic-number sn-cap-civilian-explorers 0)
	(set-strategic-number sn-percent-civilian-explorers 0)
)

(defrule
	(goal 1 0)
=>
	(set-strategic-number sn-percent-enemy-sighted-response 100)
	(set-strategic-number sn-hits-before-alliance-change 25)
	(set-strategic-number sn-number-explore-groups 0)
	(set-strategic-number sn-percent-attack-soldiers 0)
	(set-strategic-number sn-task-ungrouped-soldiers 0)
	(set-strategic-number sn-number-attack-groups 0)
	(set-strategic-number sn-enemy-sighted-response-distance 10)
	(set-strategic-number sn-total-number-explorers 0)
	(set-strategic-number sn-relic-return-distance 0)
)

(defrule 		; makes the AI go aggressive after a while
	(goal 1 1)
	=>
	(enable-timer 1 30)
	(disable-self)
)

(defrule
	(goal 1 1)
	(timer-triggered 1)
=>
	(enable-timer 10 5)
	(set-strategic-number sn-total-number-explorers 0)
	(set-strategic-number sn-percent-enemy-sighted-response 100)
	(set-strategic-number sn-enemy-sighted-response-distance 42)
	(set-strategic-number sn-minimum-attack-group-size 2)
	(set-strategic-number sn-maximum-attack-group-size 20)
	(set-strategic-number sn-percent-attack-soldiers 100)
	(attack-now)
	(set-goal 1 2)
	(disable-self)
)

(defrule
	(up-timer-status 10 != timer-running); Promi was here
	(goal 1 2)
=>
	(set-strategic-number sn-total-number-explorers 0)
	(set-strategic-number sn-percent-enemy-sighted-response 100)
	(set-strategic-number sn-enemy-sighted-response-distance 42)
	(set-strategic-number sn-minimum-attack-group-size 2)
	(set-strategic-number sn-maximum-attack-group-size 20)
	(set-strategic-number sn-percent-attack-soldiers 100)
	(attack-now)
	(enable-timer 10 5); Promi was here

```

- **Size.** 7 rules.
- **What your scenario must send.** It listens for event 42, sent by an **AI Script Goal** effect carrying that number.

The thirty seconds are in `(enable-timer 1 30)`. Keep that number long enough for your warning message to be read, and no longer.

> **They ask:** Our checker read this and found:
> - 60 opening brackets but 59 closing ones
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** It can. This is the Teutonic Order of the sixth Jadwiga scenario, by Lord Basse, and it works in three clear stages kept in goal 1. At 0 it stands still. Event 42 makes it 1, and a timer of 30 seconds begins. When that rings the goal becomes 2 and every soldier attacks, with the order renewed every five seconds.

```per
; Jadwiga - Part VI: The Fruits of Her Labor
; Player 5: The Teutonic Order (Aggressive Enemy)
; AI by Lord Basse

(defrule
	(true)
	=>
	(set-goal 1 0)
	(disable-self)
)

(defrule
	(event-detected trigger 42)
	=>
	(set-goal 1 1)
	(disable-self)
)


(defrule		; keeps the AI immobile at the start
	(goal 1 0)
=>
        (set-strategic-number sn-maximum-food-drop-distance 0)
	(set-strategic-number sn-maximum-wood-drop-distance 0)
	(set-strategic-number sn-maximum-gold-drop-distance 0)
	(set-strategic-number sn-maximum-hunt-drop-distance 0)
	(set-strategic-number sn-maximum-stone-drop-distance 0)
	(set-strategic-number sn-food-gatherer-percentage 0)
	(set-strategic-number sn-wood-gatherer-percentage 0)
	(set-strategic-number sn-gold-gatherer-percentage 0)
	(set-strategic-number sn-stone-gatherer-percentage 0)
	(set-strategic-number sn-cap-civilian-explorers 0)
	(set-strategic-number sn-percent-civilian-explorers 0)
)

(defrule
	(goal 1 0)
=>
	(set-strategic-number sn-percent-enemy-sighted-response 100)
	(set-strategic-number sn-hits-before-alliance-change 25)
	(set-strategic-number sn-number-explore-groups 0)
	(set-strategic-number sn-percent-attack-soldiers 0)
	(set-strategic-number sn-task-ungrouped-soldiers 0)
	(set-strategic-number sn-number-attack-groups 0)
	(set-strategic-number sn-enemy-sighted-response-distance 10)
	(set-strategic-number sn-total-number-explorers 0)
	(set-strategic-number sn-relic-return-distance 0)
)

(defrule 		; makes the AI go aggressive after a while
	(goal 1 1)
	=>
	(enable-timer 1 30)
	(disable-self)
)

(defrule
	(goal 1 1)
	(timer-triggered 1)
=>
	(enable-timer 10 5)
	(set-strategic-number sn-total-number-explorers 0)
	(set-strategic-number sn-percent-enemy-sighted-response 100)
	(set-strategic-number sn-enemy-sighted-response-distance 42)
	(set-strategic-number sn-minimum-attack-group-size 2)
	(set-strategic-number sn-maximum-attack-group-size 20)
	(set-strategic-number sn-percent-attack-soldiers 100)
	(attack-now)
	(set-goal 1 2)
	(disable-self)
)

(defrule
	(up-timer-status 10 != timer-running); Promi was here
	(goal 1 2)
=>
	(set-strategic-number sn-total-number-explorers 0)
	(set-strategic-number sn-percent-enemy-sighted-response 100)
	(set-strategic-number sn-enemy-sighted-response-distance 42)
	(set-strategic-number sn-minimum-attack-group-size 2)
	(set-strategic-number sn-maximum-attack-group-size 20)
	(set-strategic-number sn-percent-attack-soldiers 100)
	(attack-now)
	(enable-timer 10 5); Promi was here
)
```

- **Size.** 7 rules.
- **What your scenario must send.** It listens for event 42, sent by an **AI Script Goal** effect carrying that number.

The thirty seconds are in `(enable-timer 1 30)`. Keep that number long enough for your warning message to be read, and no longer.

---

### 75

> **They ask:** u forgot the gold

**Vitruvius:** So a map with no gold would leave you, and my reputation, poor. If your script has none, add this under `<OBJECTS_GENERATION>`, after the town centres. If that heading is already in your file, do not repeat it:

```rms
<OBJECTS_GENERATION>
create_object GOLD {
  number_of_clumps 4
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 11
  max_distance_to_players 16
}
```

Seven mines for each player, eleven to sixteen tiles from home.

> **They ask:** Our checker read this and found:
> - Line 3: `number_of_clumps` does not belong in create_object: take that line out. It goes inside `create_elevation` or inside `create_terrain`.
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** So a map with no gold would leave you, and my reputation, poor. If your script has none, add this under `<OBJECTS_GENERATION>`, after the town centres. If that heading is already in your file, do not repeat it:

```rms
<OBJECTS_GENERATION>
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 11
  max_distance_to_players 16
}
```

Seven mines for each player, eleven to sixteen tiles from home.

---

### 76

> **They ask:** I want some deer on my map to hold far more food than others, as a reward for exploring. Is that possible?

**Vitruvius:** It is. `resource_delta` adds to what an object already holds, and `rnd` lets fortune choose the sum.

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  set_tight_grouping
  terrain_type GRASS
  land_percent 40
}
<OBJECTS_GENERATION>
create_object DEER {
  number_of_objects 3
  number_of_groups 6
  set_loose_grouping
  set_gaia_object_only
  min_distance_to_players 20
}
create_object DEER {
  number_of_objects 1
  number_of_groups 2
  set_gaia_object_only
  min_distance_to_players 40
  resource_delta rnd(300,900)
}
```

Three cautions. Write `rnd` without spaces. The extra food does not show when you test from the scenario editor. And use it on things that villagers can gather: a statue or a ruin will keep its secret for ever.

> **They ask:** Our checker read this and found:
> - Line 4: `set_tight_grouping` does not belong in create_player_lands: take that line out. It goes inside `create_object`.
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** It is. `resource_delta` adds to what an object already holds, and `rnd` lets fortune choose the sum.

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<OBJECTS_GENERATION>
create_object DEER {
  number_of_objects 3
  number_of_groups 6
  set_loose_grouping
  set_gaia_object_only
  min_distance_to_players 20
}
create_object DEER {
  number_of_objects 1
  number_of_groups 2
  set_gaia_object_only
  min_distance_to_players 40
  resource_delta rnd(300,900)
}
```

Three cautions. Write `rnd` without spaces. The extra food does not show when you test from the scenario editor. And use it on things that villagers can gather: a statue or a ruin will keep its secret for ever.

---

### 77

> **They ask:** The game rejects this AI rule. What is wrong?
> (defrule train-villager
> (can-train villager)
> =>
> (train villager)

**Vitruvius:** Two faults, and the second hides behind the first. The final bracket is missing, and the rule has a name. AI rules have no names: after `defrule` the tests begin at once.

```per
; train a villager whenever we can
(defrule
	(can-train villager)
=>
	(train villager)

```

If you want a label, write it as a comment after a semicolon. *Nomen non est omen* here: the game does not want the name at all.

> **They ask:** Our checker read this and found:
> - 3 opening brackets but 2 closing ones
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Two faults, and the second hides behind the first. The final bracket is missing, and the rule has a name. AI rules have no names: after `defrule` the tests begin at once.

```per
; train a villager whenever we can
(defrule
	(can-train villager)
=>
	(train villager)
)
```

If you want a label, write it as a comment after a semicolon. *Nomen non est omen* here: the game does not want the name at all.

---

### 78

> **They ask:** can u make a desert map with a lake in the middle and palm woods and hills? for DE

**Vitruvius:** Water in the middle and high ground about it, a natural amphitheatre. Here is the complete script. The lake is a non-player land placed at 50 50, the centre of the map.
```
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain DESERT
create_player_lands {
  terrain_type DESERT
  land_percent 40
  base_size 9
  circle_radius 38
}
create_land {
  terrain_type WATER
  land_percent 10
  land_position 50 50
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
  set_place_for_every_player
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
> - Line 29: `set_place_for_every_player` does not belong in create_terrain: take that line out. It goes inside `create_object`.
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Water in the middle and high ground about it, a natural amphitheatre. Here is the complete script. The lake is a non-player land placed at 50 50, the centre of the map.
```
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain DESERT
create_player_lands {
  terrain_type DESERT
  land_percent 40
  base_size 9
  circle_radius 38
}
create_land {
  terrain_type WATER
  land_percent 10
  land_position 50 50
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

### 79

> **They ask:** need 5 gold mines for each player, like 10-15 tiles from their tc

**Vitruvius:** ```
<OBJECTS_GENERATION>
create_object GOLD {
  number_of_clumps 4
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
`set_gaia_object_only` keeps the gold mines neutral, and `set_place_for_every_player` repeats the group for each player.

> **They ask:** Our checker read this and found:
> - Line 3: `number_of_clumps` does not belong in create_object: take that line out. It goes inside `create_elevation` or inside `create_terrain`.
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** ```
<OBJECTS_GENERATION>
create_object GOLD {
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
`set_gaia_object_only` keeps the gold mines neutral, and `set_place_for_every_player` repeats the group for each player.

---

### 80

> **They ask:** water nomad, tropical

**Vitruvius:** No town, no road, and wet sandals. Water Nomad, of 2021: a short one. The file does not name its author.

> *[Map of 5,395 characters, whole in the lesson itself.]*

- **Land.** Everything grows from `create_player_lands`; there is no separate `create_land`.
- **Work.** The text holds 9 `create_terrain` and 17 `create_object` commands.
- **Game modes.** It has branches of its own for Regicide, Empire Wars, Battle Royale and Death Match.

If you would alter it, tell me what, and we shall alter that and nothing else.

> **They ask:** Our checker read this and found:
> - Line 202: `set_tight_groups` is not a map command; real names like it: set_tight_grouping, set_scale_by_groups, number_of_groups
> - Line 216: `set_tight_groups` is not a map command; real names like it: set_tight_grouping, set_scale_by_groups, number_of_groups
> - Line 236: `set_tight_groups` is not a map command; real names like it: set_tight_grouping, set_scale_by_groups, number_of_groups
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** No town, no road, and wet sandals. Water Nomad, of 2021: a short one. The file does not name its author.

> *[Map of 5,401 characters, whole in the lesson itself.]*

- **Land.** Everything grows from `create_player_lands`; there is no separate `create_land`.
- **Work.** The text holds 9 `create_terrain` and 17 `create_object` commands.
- **Game modes.** It has branches of its own for Regicide, Empire Wars, Battle Royale and Death Match.

If you would alter it, tell me what, and we shall alter that and nothing else.

---

### 81

> **They ask:** Me and some friends want to play a grassy islands map, one island per player, with pine woods. We're on DE. Could you write it?

**Vitruvius:** To each player an island, and to the bold a fleet. Here is the complete script. Each player land has its own zone by default, so `other_zone_avoidance_distance 9` keeps the islands apart.
```
<PLAYER_SETUP>
random_placements

<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  terrain_type GRASS
  land_percent 50
  base_size 9
  other_zone_avoidance_distance 9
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
This has passed a structure check only. Generate it in the scenario editor before relying on it. Measure twice, build once.

> **They ask:** Our checker read this and found:
> - Line 2: `random_placements` is not a map command; real names like it: random_placement, force_placement, group_placement_radius
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** To each player an island, and to the bold a fleet. Here is the complete script. Each player land has its own zone by default, so `other_zone_avoidance_distance 9` keeps the islands apart.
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
This has passed a structure check only. Generate it in the scenario editor before relying on it. Measure twice, build once.

---

### 82

> **They ask:** Give every player a group of 7 gold mines, 10 to 15 tiles from the town center.

**Vitruvius:** ```
<OBJECTS_GENERATION>
create_object GOLD {
  base_size 9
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
`set_gaia_object_only` keeps the gold mines neutral, and `set_place_for_every_player` repeats the group for each player.

> **They ask:** Our checker read this and found:
> - Line 3: `base_size` does not belong in create_object: take that line out. It goes inside `create_player_lands` or `create_land`.
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** ```
<OBJECTS_GENERATION>
create_object GOLD {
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
`set_gaia_object_only` keeps the gold mines neutral, and `set_place_for_every_player` repeats the group for each player.

---

### 83

> **They ask:** Mountains between the Black Sea and the Caspian. Can you do that one?

**Vitruvius:** Where Prometheus was chained, and one sees why he complained of the view. The Caucasus. The file does not name its author.

> *[Map of 4,349 characters, whole in the lesson itself.]*

- **It needs a partner.** There are no land commands here. A script of this kind takes its land from a scenario (`.scx`) kept beside it. The script alone will not give you the shape.
- **Work.** The text holds 12 `create_terrain` and 6 `create_object` commands.
- **Game modes.** It has branches of its own for Battle Royale.
- **Companions.** It reads 2 other files by `#include_drs`, such as `F_WaterMasking.inc`. They belong to the game, and what they contain is not shown in this script.

I have not run it myself, so generate it a few times on the size you mean to play. *Vale.*

> **They ask:** Our checker read this and found:
> - Line 225: `set_scale_by_group` is not a map command; real names like it: set_scale_by_groups, set_scale_by_size, create_object_group
> - Line 234: `set_scale_by_group` is not a map command; real names like it: set_scale_by_groups, set_scale_by_size, create_object_group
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

### 84

> **They ask:** My AI attacks walls with swordsmen. How do I make it build rams?

**Vitruvius:** Give it the right tool:
```per
(defrule
	(unit-type-count-total battering-ram-line < 4)
	(can-train battering-ram-line)
=>
	(train battering-ram-line)

```
This keeps up to four rams, counting those in training. `can-train` already checks the age, the building and the cost, but the AI must have built a Siege Workshop.

A rule elsewhere must send them into the attack.

> **They ask:** Our checker read this and found:
> - 4 opening brackets but 3 closing ones
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Give it the right tool:
```per
(defrule
	(unit-type-count-total battering-ram-line < 4)
	(can-train battering-ram-line)
=>
	(train battering-ram-line)
)
```
This keeps up to four rams, counting those in training. `can-train` already checks the age, the building and the cost, but the AI must have built a Siege Workshop.

A rule elsewhere must send them into the attack.

---

### 85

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

### 86

> **They ask:** Hey so basically me and four friends play every friday, two of them are really good and the other two (plus me lol) are kinda bad, and last week it was a massacre, and Dave kept complaining about the wood, anyway can you do a map where we're not all dead in 10 minutes. somewhere green. and tell dave to shut up

**Vitruvius:** I have extracted the following from your testimony: five players, a wide gap in skill, nobody dead in ten minutes, somewhere green, and wood enough to silence Dave.

```rms
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  set_tight_grouping
  terrain_type GRASS
  land_percent 40
  base_size 9
}

<TERRAIN_GENERATION>
create_terrain FOREST {
  base_terrain GRASS
  land_percent 12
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
create_object FORAGE {
  number_of_objects 6
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 12
}
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 11
  max_distance_to_players 16
}
create_object STONE {
  number_of_objects 5
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 13
  max_distance_to_players 19
}
create_object SHEEP {
  number_of_objects 4
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}
```

Everyone gets their own berries, gold, stone and sheep near home, and there is a good amount of forest. If Dave still complains, raise the forest's `land_percent` from 12 to 16 and invite him to apologise.

The map cannot make the games even by itself, so put one strong player on each side. With five of you, give the third seat to the weaker side. If it is still over too fast, tell me how people died, and I will work on that: walls, distance or water, each cures a different ailment.

> **They ask:** Our checker read this and found:
> - Line 7: `set_tight_grouping` does not belong in create_player_lands: take that line out. It goes inside `create_object`.
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** I have extracted the following from your testimony: five players, a wide gap in skill, nobody dead in ten minutes, somewhere green, and wood enough to silence Dave.

```rms
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
  base_size 9
}

<TERRAIN_GENERATION>
create_terrain FOREST {
  base_terrain GRASS
  land_percent 12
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
create_object FORAGE {
  number_of_objects 6
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 12
}
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 11
  max_distance_to_players 16
}
create_object STONE {
  number_of_objects 5
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 13
  max_distance_to_players 19
}
create_object SHEEP {
  number_of_objects 4
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}
```

Everyone gets their own berries, gold, stone and sheep near home, and there is a good amount of forest. If Dave still complains, raise the forest's `land_percent` from 12 to 16 and invite him to apologise.

The map cannot make the games even by itself, so put one strong player on each side. With five of you, give the third seat to the weaker side. If it is still over too fast, tell me how people died, and I will work on that: walls, distance or water, each cures a different ailment.

---

### 87

> **They ask:** I put a desert at `land_position 50 90`, expecting it at the bottom of the screen. It appeared to the lower right. Why?

**Vitruvius:** Because the map is a diamond, and its corners are not where the numbers suggest.

| Corner on screen | land_position |
|---|---|
| West, left | 0 0 |
| North, top | 99 0 |
| East, right | 99 99 |
| South, bottom | 0 99 |

So 50 90 lies towards the edge between south and east. For the true south, take a small first number and a large second one:

```rms
<LAND_GENERATION>
base_terrain GRASS
create_land {
  terrain_type DESERT
  land_percentage 12
  land_position 12 88
  clumping_factor 15
}
```

For the frozen north, reverse them: 88 12.

> **They ask:** Our checker read this and found:
> - Line 5: `land_percentage` is not a map command; real names like it: land_percent, land_position, land_conformity
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Because the map is a diamond, and its corners are not where the numbers suggest.

| Corner on screen | land_position |
|---|---|
| West, left | 0 0 |
| North, top | 99 0 |
| East, right | 99 99 |
| South, bottom | 0 99 |

So 50 90 lies towards the edge between south and east. For the true south, take a small first number and a large second one:

```rms
<LAND_GENERATION>
base_terrain GRASS
create_land {
  terrain_type DESERT
  land_percent 12
  land_position 12 88
  clumping_factor 15
}
```

For the frozen north, reverse them: 88 12.

---

### 88

> **They ask:** My AI rule has `(can-train villager)` as its test and `(villager)` as its action. Nothing is trained. Why?

**Vitruvius:** You have named the man but given him no order. After the arrow, every line must be a command.

```per
(defrule
	(can-train villager)
	(train villager)
)
```

`can-train` already checks the cost, so a separate test for food is not needed.

> **They ask:** Our checker read this and found:
> - a rule has no `=>` between its conditions and its actions
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** You have named the man but given him no order. After the arrow, every line must be a command.

```per
(defrule
	(can-train villager)
=>
	(train villager)
)
```

`can-train` already checks the cost, so a separate test for food is not needed.

---

### 89

> **They ask:** What does `set_circular_placement` measure: the distance from the middle of the map, or from the player?

**Vitruvius:** From the player, when the object belongs to one. It makes `min_distance_to_players` and `max_distance_to_players` a true circle. Without it they are a square, whose corners lie much farther away.

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<OBJECTS_GENERATION>
create_object SHEEP {
  number_of_objects 4
  set_tight_grouping
  set_gaia_object_only
  set_place_for_each_player
  set_circular_placement
  min_distance_to_players 8
  max_distance_to_players 9
}
```

It does not arrange anything around the centre of the map, and it does not seat the players. If you surround a town with walls, leave it out: those are traditionally square.

> **They ask:** Our checker read this and found:
> - Line 12: `set_place_for_each_player` is not a map command; real names like it: set_place_for_every_player, set_scaling_to_player_number, create_player_lands
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** From the player, when the object belongs to one. It makes `min_distance_to_players` and `max_distance_to_players` a true circle. Without it they are a square, whose corners lie much farther away.

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<OBJECTS_GENERATION>
create_object SHEEP {
  number_of_objects 4
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  set_circular_placement
  min_distance_to_players 8
  max_distance_to_players 9
}
```

It does not arrange anything around the centre of the map, and it does not seat the players. If you surround a town with walls, leave it out: those are traditionally square.

---

### 90

> **They ask:** How do I roll a six-sided die in XS?

**Vitruvius:** With `xsGetRandomNumberLH`. The low number is included and the high one is not, so ask for 1 and 7.

```xs
int rollDie() {
    return (xsGetRandomNumberLH(1, 7));

```

The function must be declared `int`, because it returns a number; a `void` returns nothing. Its cousin `xsGetRandomNumberMax(6)` gives 0 to 5.

> **They ask:** Our checker read this and found:
> - 1 `{` but 0 `}`
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** With `xsGetRandomNumberLH`. The low number is included and the high one is not, so ask for 1 and 7.

```xs
int rollDie() {
    return (xsGetRandomNumberLH(1, 7));
}
```

The function must be declared `int`, because it returns a number; a `void` returns nothing. Its cousin `xsGetRandomNumberMax(6)` gives 0 to 5.

---

### 91

> **They ask:** One of the special maps, with a border running between the players?

**Vitruvius:** *Terminus*, the god of boundary stones, yielded to nobody, not even Jupiter. This is the special map Border Stones. As with the others of its kind, a scenario supplies the shape and the script supplies the dress. The file does not name its author.

> *[Map of 4,706 characters, whole in the lesson itself.]*

- **It needs a partner.** There are no land commands here. A script of this kind takes its land from a scenario (`.scx`) kept beside it. The script alone will not give you the shape.
- **Connections.** The lands are joined with `create_connect_all_lands`.
- **Work.** The text holds 13 `create_terrain` and 10 `create_object` commands.
- **Chance.** `start_random` is used once, so some choices differ from one game to the next.
- **Companions.** It reads 4 other files by `#include_drs`, such as `F_seasons.inc`. They belong to the game, and what they contain is not shown in this script.

I have not run it myself, so generate it a few times on the size you mean to play. *Vale.*

> **They ask:** Our checker read this and found:
> - Line 221: `set_tight_groups` is not a map command; real names like it: set_tight_grouping, set_scale_by_groups, number_of_groups
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** *Terminus*, the god of boundary stones, yielded to nobody, not even Jupiter. This is the special map Border Stones. As with the others of its kind, a scenario supplies the shape and the script supplies the dress. The file does not name its author.

> *[Map of 4,708 characters, whole in the lesson itself.]*

- **It needs a partner.** There are no land commands here. A script of this kind takes its land from a scenario (`.scx`) kept beside it. The script alone will not give you the shape.
- **Connections.** The lands are joined with `create_connect_all_lands`.
- **Work.** The text holds 13 `create_terrain` and 10 `create_object` commands.
- **Chance.** `start_random` is used once, so some choices differ from one game to the next.
- **Companions.** It reads 4 other files by `#include_drs`, such as `F_seasons.inc`. They belong to the game, and what they contain is not shown in this script.

I have not run it myself, so generate it a few times on the size you mean to play. *Vale.*

---

### 92

> **They ask:** how do i give everyone 4 stone mines? not too close, 16 to 21 tiles

**Vitruvius:** ```
<OBJECTS_GENERATION>
create_object STONE {
  number_of_object 4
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
> - Line 3: `number_of_object` is not a map command; real names like it: number_of_objects, number_of_tiles, number_of_groups
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** ```
<OBJECTS_GENERATION>
create_object STONE {
  number_of_objects 4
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

### 93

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
  base_terrain DIRT
  land_percent 10
  number_of_clump 12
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
> - Line 22: `number_of_clump` is not a map command; real names like it: number_of_clumps, number_of_groups, number_of_tiles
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

### 94

> **They ask:** I want more loose trees on larger maps. I tried `set_scale_by_groups` inside `create_object`. Why is it ignored?

**Vitruvius:** It belongs to terrains and hills. Objects have a scaling command of their own, `set_scaling_to_map_size`:

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<OBJECTS_GENERATION>
create_object OAKTREE {
  land_percent 10
  number_of_objects 20
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_to_players 10
}
```

To scale by the number of players instead, use `set_scaling_to_player_number`. Choose one; they do not work together.

> **They ask:** Our checker read this and found:
> - Line 9: `land_percent` does not belong in create_object: take that line out. It goes inside `create_player_lands` or `create_land` or inside `create_terrain`.
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** It belongs to terrains and hills. Objects have a scaling command of their own, `set_scaling_to_map_size`:

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<OBJECTS_GENERATION>
create_object OAKTREE {
  number_of_objects 20
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_to_players 10
}
```

To scale by the number of players instead, use `set_scaling_to_player_number`. Choose one; they do not work together.

---

### 95

> **They ask:** Give every player a group of 4 gold mines, 10 to 15 tiles from the town center.

**Vitruvius:** ```
<OBJECTS_GENERATION>
create_object GOLD {
  number_of_objects 4
  set_tight_grouping
  set_gaia_objects_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 15
  set_circular_placement
  min_distance_group_placement 3
}
```
`set_gaia_object_only` keeps the gold mines neutral, and `set_place_for_every_player` repeats the group for each player.

> **They ask:** Our checker read this and found:
> - Line 5: `set_gaia_objects_only` is not a map command; real names like it: set_gaia_object_only, set_gaia_civilization, set_gaia_unconvertible
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** ```
<OBJECTS_GENERATION>
create_object GOLD {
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
`set_gaia_object_only` keeps the gold mines neutral, and `set_place_for_every_player` repeats the group for each player.

---

### 96

> **They ask:** Can you do the Aral Sea in autumn colours?

**Vitruvius:** A sea that the maps remember better than the shore does. The Aral Sea, dressed in autumn woods and dry grass. The file does not name its author.

> *[Map of 4,093 characters, whole in the lesson itself.]*

- **It needs a partner.** There are no land commands here. A script of this kind takes its land from a scenario (`.scx`) kept beside it. The script alone will not give you the shape.
- **Work.** The text holds 10 `create_terrain` and 6 `create_object` commands.
- **Companions.** It reads 2 other files by `#include_drs`, such as `F_WaterMasking.inc`. They belong to the game, and what they contain is not shown in this script.

If you would alter it, tell me what, and we shall alter that and nothing else.

> **They ask:** Our checker read this and found:
> - Line 154: `min_distance_to_player` is not a map command; real names like it: min_distance_to_players, min_distance_to_map_edge, max_distance_to_players
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** A sea that the maps remember better than the shore does. The Aral Sea, dressed in autumn woods and dry grass. The file does not name its author.

> *[Map of 4,094 characters, whole in the lesson itself.]*

- **It needs a partner.** There are no land commands here. A script of this kind takes its land from a scenario (`.scx`) kept beside it. The script alone will not give you the shape.
- **Work.** The text holds 10 `create_terrain` and 6 `create_object` commands.
- **Companions.** It reads 2 other files by `#include_drs`, such as `F_WaterMasking.inc`. They belong to the game, and what they contain is not shown in this script.

If you would alter it, tell me what, and we shall alter that and nothing else.

---

### 97

> **They ask:** Should I use `group_variance` to make the players' starting gold look more natural?

**Vitruvius:** Not for starting gold. Each group is varied separately, so one player might receive eight pieces and another six. Nature may be unjust; a fair map may not.

Use it for the neutral treasures in the wild:

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<OBJECTS_GENERATION>
create_object DEER {
  base_size 9
  number_of_objects 4
  group_variance 2
  number_of_groups 8
  set_loose_grouping
  set_gaia_object_only
  min_distance_to_players 25
}
```

At least one object is always placed, however low the dice fall.

> **They ask:** Our checker read this and found:
> - Line 9: `base_size` does not belong in create_object: take that line out. It goes inside `create_player_lands` or `create_land`.
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Not for starting gold. Each group is varied separately, so one player might receive eight pieces and another six. Nature may be unjust; a fair map may not.

Use it for the neutral treasures in the wild:

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<OBJECTS_GENERATION>
create_object DEER {
  number_of_objects 4
  group_variance 2
  number_of_groups 8
  set_loose_grouping
  set_gaia_object_only
  min_distance_to_players 25
}
```

At least one object is always placed, however low the dice fall.

---

### 98

> **They ask:** Can I get the script for Enemy Islands, special map?

**Vitruvius:** Short and sound. Enemy Islands, whole. The file does not name its author.

> *[Map of 3,454 characters, whole in the lesson itself.]*

- **It needs a partner.** There are no land commands here. A script of this kind takes its land from a scenario (`.scx`) kept beside it. The script alone will not give you the shape.
- **Work.** The text holds 12 `create_terrain` and 0 `create_object` commands.
- **Chance.** `start_random` is used once, so some choices differ from one game to the next.
- **Companions.** It reads 4 other files by `#include_drs`, such as `F_seasons.inc`. They belong to the game, and what they contain is not shown in this script.

If you would alter it, tell me what, and we shall alter that and nothing else.

> **They ask:** Our checker read this and found:
> - Line 53: `spacing_to_other_terrain` is not a map command; real names like it: spacing_to_other_terrain_types, spacing_to_specific_terrain, max_distance_to_other_zones
> - Line 72: `spacing_to_other_terrain` is not a map command; real names like it: spacing_to_other_terrain_types, spacing_to_specific_terrain, max_distance_to_other_zones
> - Line 81: `spacing_to_other_terrain` is not a map command; real names like it: spacing_to_other_terrain_types, spacing_to_specific_terrain, max_distance_to_other_zones
> - Line 115: `spacing_to_other_terrain` is not a map command; real names like it: spacing_to_other_terrain_types, spacing_to_specific_terrain, max_distance_to_other_zones
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Short and sound. Enemy Islands, whole. The file does not name its author.

> *[Map of 3,478 characters, whole in the lesson itself.]*

- **It needs a partner.** There are no land commands here. A script of this kind takes its land from a scenario (`.scx`) kept beside it. The script alone will not give you the shape.
- **Work.** The text holds 12 `create_terrain` and 0 `create_object` commands.
- **Chance.** `start_random` is used once, so some choices differ from one game to the next.
- **Companions.** It reads 4 other files by `#include_drs`, such as `F_seasons.inc`. They belong to the game, and what they contain is not shown in this script.

If you would alter it, tell me what, and we shall alter that and nothing else.

---

### 99

> **They ask:** Write XS that makes a besieged player slowly run out of food.

**Vitruvius:** Hunger, the oldest siege engine. Vercingetorix knew it at Alesia, where "he had barely corn for thirty days, but could hold out a little longer by economy."

```xs
// Player 2 is besieged. Every 5 seconds the town eats 10 food.
rule siegeHunger
    inactive
    minInterval 5
    maxInterval 5
{
    float food = xsPlayerAttribute(2, cAttributeFood);
    if (food > 10.0) {
        xsSetPlayerAttribute(2, cAttributeFood, food - 10.0);
    } else {
        xsSetPlayerAttribute(2, cAttributeFood, 0.0);
    }
}

void beginSiegeHunger() {
    xsEnableRule("siegeHunger");
}

void endSiegeHunger() {
    xsDisableRule("siegeHunger");

```

The town eats 2 food each second, so 600 food lasts five minutes. Call `beginSiegeHunger()` from a script-call effect when the ring closes, and `endSiegeHunger()` when relief arrives.

The script only empties the store. Add a trigger that watches for player 2 having no food, and let it bring the surrender. Test the pace in the game, since villagers still gathering will slow it.

Sources: Caesar, *Gallic War* 7.71 (tr. W. A. MacDevitt).

> **They ask:** Our checker read this and found:
> - 5 `{` but 4 `}`
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Hunger, the oldest siege engine. Vercingetorix knew it at Alesia, where "he had barely corn for thirty days, but could hold out a little longer by economy."

```xs
// Player 2 is besieged. Every 5 seconds the town eats 10 food.
rule siegeHunger
    inactive
    minInterval 5
    maxInterval 5
{
    float food = xsPlayerAttribute(2, cAttributeFood);
    if (food > 10.0) {
        xsSetPlayerAttribute(2, cAttributeFood, food - 10.0);
    } else {
        xsSetPlayerAttribute(2, cAttributeFood, 0.0);
    }
}

void beginSiegeHunger() {
    xsEnableRule("siegeHunger");
}

void endSiegeHunger() {
    xsDisableRule("siegeHunger");
}
```

The town eats 2 food each second, so 600 food lasts five minutes. Call `beginSiegeHunger()` from a script-call effect when the ring closes, and `endSiegeHunger()` when relief arrives.

The script only empties the store. Add a trigger that watches for player 2 having no food, and let it bring the surrender. Test the pace in the game, since villagers still gathering will slow it.

Sources: Caesar, *Gallic War* 7.71 (tr. W. A. MacDevitt).

---

[Next page](mending_v1_05.md)
