# A first attempt with a fault, and the mended answer, page 6 of 8

### 123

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
	(timer-done 1)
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

> **They ask:** Our checker read this and found:
> - `timer-done` is not an AI command; real names like it: up-set-timer, up-get-timer, timer-triggered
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

### 124

> **They ask:** Can a `defconst` in an AI file hold text, or only numbers?

**Vitruvius:** It can hold text. The reference on AI limits says a constant may be a whole number from -32768 to 32767, or a string in quotation marks. UserPatch brought text constants in 2012.

```per
(defconst greeting "Ave! Your walls look tired.")

(defrule
	(true)
	(chat-to-all greeting)
	(disable-self)
)
```

Behind the curtain the constant holds the number of a line in a table of texts, so do not compare two texts with it. I have not run this example in Definitive Edition.

> **They ask:** Our checker read this and found:
> - a rule has no `=>` between its conditions and its actions
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** It can hold text. The reference on AI limits says a constant may be a whole number from -32768 to 32767, or a string in quotation marks. UserPatch brought text constants in 2012.

```per
(defconst greeting "Ave! Your walls look tired.")

(defrule
	(true)
=>
	(chat-to-all greeting)
	(disable-self)
)
```

Behind the curtain the constant holds the number of a line in a table of texts, so do not compare two texts with it. I have not run this example in Definitive Edition.

---

### 125

> **They ask:** Hello! Would you write a dry team islands map with oak woods, for Definitive Edition? Thank you!

**Vitruvius:** Allies on common soil, with the sea as their wall. Here is the complete script. `set_zone_by_team` lets allied lands join, while other teams stay 10 tiles away.
```
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  terrain_type DIRT
  land_percent 60
  base_size 9
  set_zone_by_team
  other_zone_avoidance_distance 10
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
This has passed a structure check only. Generate it in the scenario editor before relying on it. *Vale!*

> **They ask:** Our checker read this and found:
> - Line 48: `set_tight_groups` is not a map command; real names like it: set_tight_grouping, set_scale_by_groups, number_of_groups
> - Line 58: `set_tight_groups` is not a map command; real names like it: set_tight_grouping, set_scale_by_groups, number_of_groups
> - Line 68: `set_tight_groups` is not a map command; real names like it: set_tight_grouping, set_scale_by_groups, number_of_groups
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Allies on common soil, with the sea as their wall. Here is the complete script. `set_zone_by_team` lets allied lands join, while other teams stay 10 tiles away.
```
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  terrain_type DIRT
  land_percent 60
  base_size 9
  set_zone_by_team
  other_zone_avoidance_distance 10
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
This has passed a structure check only. Generate it in the scenario editor before relying on it. *Vale!*

---

### 126

> **They ask:** I used `set_zone_by_team`, but allies still start far apart. What did I miss?

**Vitruvius:** That command does not move anybody. It only lets the lands of allies touch, while other zones keep their distance. To seat allies side by side, use `grouped_by_team`:

```rms
<PLAYER_SETUP>
grouped_by_team
<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  terrain_type GRASS
  land_percentage 40
  base_size 9
  set_zone_by_team
  other_zone_avoidance_distance 10
}
```

Here the two work as partners: the first brings friends near, the second lets their shores join. "Team Together" must also be ticked in the lobby, as it is by default.

> **They ask:** Our checker read this and found:
> - Line 7: `land_percentage` is not a map command; real names like it: land_percent, land_position, land_conformity
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** That command does not move anybody. It only lets the lands of allies touch, while other zones keep their distance. To seat allies side by side, use `grouped_by_team`:

```rms
<PLAYER_SETUP>
grouped_by_team
<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  terrain_type GRASS
  land_percent 40
  base_size 9
  set_zone_by_team
  other_zone_avoidance_distance 10
}
```

Here the two work as partners: the first brings friends near, the second lets their shores join. "Team Together" must also be ticked in the lobby, as it is by default.

---

### 127

> **They ask:** Make me a grassy map with a lake in the middle and pine woods. Definitive Edition.

**Vitruvius:** A lake at the heart of the map: every road must bend around it. Here is the complete script. The lake is a non-player land placed at 50 50, the centre of the map.
```
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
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
> - Line 30: `number_of_clumps` does not belong in create_object: take that line out. It goes inside `create_elevation` or inside `create_terrain`.
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** A lake at the heart of the map: every road must bend around it. Here is the complete script. The lake is a non-player land placed at 50 50, the centre of the map.
```
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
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
This has passed a structure check only. Generate it in the scenario editor before relying on it.

---

### 128

> **They ask:** madagascar?

**Vitruvius:** An island that keeps its own counsel, and its own animals. Madagascar, complete. The file does not name its author.

> *[Map of 5,043 characters, whole in the lesson itself.]*

- **It needs a partner.** There are no land commands here. A script of this kind takes its land from a scenario (`.scx`) kept beside it. The script alone will not give you the shape.
- **Work.** The text holds 12 `create_terrain` and 6 `create_object` commands.
- **Chance.** `start_random` is used once, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Empire Wars.
- **Companions.** It reads 2 other files by `#include_drs`, such as `F_WaterMasking.inc`. They belong to the game, and what they contain is not shown in this script.

I have shortened nothing. *Vale.*

> **They ask:** Our checker read this and found:
> - Line 185: `min_distance_to_player` is not a map command; real names like it: min_distance_to_players, min_distance_to_map_edge, max_distance_to_players
> - Line 199: `min_distance_to_player` is not a map command; real names like it: min_distance_to_players, min_distance_to_map_edge, max_distance_to_players
> - Line 210: `min_distance_to_player` is not a map command; real names like it: min_distance_to_players, min_distance_to_map_edge, max_distance_to_players
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** An island that keeps its own counsel, and its own animals. Madagascar, complete. The file does not name its author.

> *[Map of 5,046 characters, whole in the lesson itself.]*

- **It needs a partner.** There are no land commands here. A script of this kind takes its land from a scenario (`.scx`) kept beside it. The script alone will not give you the shape.
- **Work.** The text holds 12 `create_terrain` and 6 `create_object` commands.
- **Chance.** `start_random` is used once, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Empire Wars.
- **Companions.** It reads 2 other files by `#include_drs`, such as `F_WaterMasking.inc`. They belong to the game, and what they contain is not shown in this script.

I have shortened nothing. *Vale.*

---

### 129

> **They ask:** In XS, how do I greet anyone who is playing the Poles or the Bohemians?

**Vitruvius:** Walk along the row of players and ask each one's civilization. A courteous host checks who has come before speaking.

```xs
void greetTheNorth() {
    int p = 1;
    while (p <= 8) {
        if (xsGetPlayerInGame(p)) {
            int civ = xsGetPlayerCivilization(p);
            if (civ == cPoles || civ == cBohemians) {
                xsChat("The northern lords have arrived: player %d", p);
            }
        }
        p = p + 1;
    }
}
```

Call `greetTheNorth()` once, from `main()` or from a trigger.

> **They ask:** Our checker read this and found:
> - `xsChat` is not in XS; real names like it: xsChatData, xsGetTechState, xsCreateUnit
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Walk along the row of players and ask each one's civilization. A courteous host checks who has come before speaking.

```xs
void greetTheNorth() {
    int p = 1;
    while (p <= 8) {
        if (xsGetPlayerInGame(p)) {
            int civ = xsGetPlayerCivilization(p);
            if (civ == cPoles || civ == cBohemians) {
                xsChatData("The northern lords have arrived: player %d", p);
            }
        }
        p = p + 1;
    }
}
```

Call `greetTheNorth()` once, from `main()` or from a trigger.

---

### 130

> **They ask:** can u make a grassy map with a lake in the middle and pine woods and hills? for DE

**Vitruvius:** Water in the middle and high ground about it, a natural amphitheatre. Here is the complete script. The lake is a non-player land placed at 50 50, the centre of the map.
```
<PLAYER_SETUP>
random_placements

<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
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
This has passed a structure check only. Generate it in the scenario editor before relying on it.

> **They ask:** Our checker read this and found:
> - Line 2: `random_placements` is not a map command; real names like it: random_placement, force_placement, group_placement_radius
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Water in the middle and high ground about it, a natural amphitheatre. Here is the complete script. The lake is a non-player land placed at 50 50, the centre of the map.
```
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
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
This has passed a structure check only. Generate it in the scenario editor before relying on it.

---

### 131

> **They ask:** Some of my gold lies jammed against the cliffs, where villagers cannot reach it. Can I prevent that?

**Vitruvius:** Yes, with one line: `avoid_cliff_zone`. The map guide advises at least 2, since cliffs are broad and a distance of 1 leaves no real gap.

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<CLIFF_GENERATION>
min_number_of_cliffs 4
max_number_of_cliffs 7
<OBJECTS_GENERATION>
create_object GOLD {
  base_size 9
  number_of_objects 5
  number_of_groups 6
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 25
  avoid_cliff_zone 3
  avoid_forest_zone 2
}
```

`avoid_forest_zone` is a different guard. It keeps the gold from trees, and does nothing about cliffs or slopes.

> **They ask:** Our checker read this and found:
> - Line 12: `base_size` does not belong in create_object: take that line out. It goes inside `create_player_lands` or `create_land`.
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Yes, with one line: `avoid_cliff_zone`. The map guide advises at least 2, since cliffs are broad and a distance of 1 leaves no real gap.

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<CLIFF_GENERATION>
min_number_of_cliffs 4
max_number_of_cliffs 7
<OBJECTS_GENERATION>
create_object GOLD {
  number_of_objects 5
  number_of_groups 6
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 25
  avoid_cliff_zone 3
  avoid_forest_zone 2
}
```

`avoid_forest_zone` is a different guard. It keeps the gold from trees, and does nothing about cliffs or slopes.

---

### 132

> **They ask:** Do I have to write `terrain_type` and `base_terrain` every time? I was told the game refuses to load without them.

**Vitruvius:** It does not refuse. Leave them out and both quietly become GRASS. That is the danger: on a desert map, a `create_terrain` without `base_terrain` looks for grass, finds none, and does nothing.

So write them always, not because the law demands it, but because the default may not be what you meant:

```rms
<LAND_GENERATION>
base_terrain DESERT
create_player_lands {
  terrain_type DESERT
  land_percent 40
}
<TERRAIN_GENERATION>
create_terrain PALM_DESERT {
  base_terrain DESERT
  land_percent 10
  number_of_clump 12
}
```

> **They ask:** Our checker read this and found:
> - Line 11: `number_of_clump` is not a map command; real names like it: number_of_clumps, number_of_groups, number_of_tiles
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** It does not refuse. Leave them out and both quietly become GRASS. That is the danger: on a desert map, a `create_terrain` without `base_terrain` looks for grass, finds none, and does nothing.

So write them always, not because the law demands it, but because the default may not be what you meant:

```rms
<LAND_GENERATION>
base_terrain DESERT
create_player_lands {
  terrain_type DESERT
  land_percent 40
}
<TERRAIN_GENERATION>
create_terrain PALM_DESERT {
  base_terrain DESERT
  land_percent 10
  number_of_clumps 12
}
```

---

### 133

> **They ask:** Should I use `group_variance` to make the players' starting gold look more natural?

**Vitruvius:** Not for starting gold. Each group is varied separately, so one player might receive eight pieces and another six. Nature may be unjust; a fair map may not.

Use it for the neutral treasures in the wild:

```rms
<LAND_GENERATION>
base_terrain GRASS
create_players_lands {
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

> **They ask:** Our checker read this and found:
> - Line 3: `create_players_lands` is not a map command; real names like it: create_player_lands, create_connect_all_players_land, create_connect_teams_lands
> - Line 4: `terrain_type` does not belong in base_terrain: take that line out. It goes inside `create_player_lands` or `create_land`.
> - Line 5: `land_percent` does not belong in base_terrain: take that line out. It goes inside `create_player_lands` or `create_land` or inside `create_terrain`.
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

### 134

> **They ask:** How do I make my AI's villagers fight back while the town is attacked, and go back to work afterwards?

**Vitruvius:** Raise `sn-allow-civilian-defense` to 3 while there is danger, and return it to its usual 1 when there is none. At 3, villagers defend against all weak units except warships.

```per
(defrule
	(is-town-under-attack)
=>
	(set-strategic-number sn-allow-civilian-defense 3)
)

(defrule
	(not (is-town-under-attack))
=>
	(set-strategic-number sn-allow-civilian-defense 1)
)
```

The second rule is the one people forget. Without it, a single raid turns farmers into soldiers for the rest of the game.

> **They ask:** Our checker read this and found:
> - `is-town-under-attack` is not an AI command; real names like it: town-under-attack, sn-filter-under-attack, sn-ignore-attack-group-under-attack
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Raise `sn-allow-civilian-defense` to 3 while there is danger, and return it to its usual 1 when there is none. At 3, villagers defend against all weak units except warships.

```per
(defrule
	(town-under-attack)
=>
	(set-strategic-number sn-allow-civilian-defense 3)
)

(defrule
	(not (town-under-attack))
=>
	(set-strategic-number sn-allow-civilian-defense 1)
)
```

The second rule is the one people forget. Without it, a single raid turns farmers into soldiers for the rest of the game.

---

### 135

> **They ask:** On an island map, how do I join only the lands of allies with shallows?

**Vitruvius:** Use `create_connect_teams_lands`. It joins members of one team and nobody else.

```rms
<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  terrain_type GRASS
  land_percentage 40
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
> - Line 5: `land_percentage` is not a map command; real names like it: land_percent, land_position, land_conformity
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

### 136

> **They ask:** simplest possible AI that just attacks attacks attacks with whatever units i give it and gives up when its army is dead

**Vitruvius:** Four rules, and not a word wasted. Lord Basse wrote it for Muscovy in the third Jadwiga scenario. Every soldier is an attacker, and a fresh `attack-now` is given whenever timer 10 is not running, which is to say every five seconds. After event 3 arrives, the player resigns once two soldiers or fewer remain.

```per
; Jadwiga - Part III: Duel of the Dukes
; Player 5: Muscovy
; AI by Lord Basse

(defrule
	(true)
=>
	(set-strategic-number sn-wall-targeting-mode 1)
	(goal-set 1 0)
	(disable-self)
)

(defrule
	(up-timer-status 10 != timer-running); Promi was here
=>
	(set-strategic-number sn-total-number-explorers 0)
	(set-strategic-number sn-percent-enemy-sighted-response 90)
	(set-strategic-number sn-enemy-sighted-response-distance 42)
	(set-strategic-number sn-minimum-attack-group-size 2)
	(set-strategic-number sn-maximum-attack-group-size 60)
	(set-strategic-number sn-percent-attack-soldiers 100)
	(attack-now)
	(enable-timer 10 5); Promi was here
)

(defrule
	(event-detected trigger 3)
=>
	(goal-set 1 1)
	(disable-self)
)

(defrule
	(goal 1 1)
	(military-population <= 2)
=>
	(resign)
)
```

- **Size.** 4 rules.
- **What your scenario must send.** It listens for event 3, sent by an **AI Script Goal** effect carrying that number.

Two cautions. It trains nothing, so give it the army yourself. And the usual advice is not to repeat `attack-now` so often in a large battle, because every order makes the men look for their road again; if the game stutters, lengthen the 5.

> **They ask:** Our checker read this and found:
> - `goal-set` is not an AI command; real names like it: goal, set-goal, shared-goal
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Four rules, and not a word wasted. Lord Basse wrote it for Muscovy in the third Jadwiga scenario. Every soldier is an attacker, and a fresh `attack-now` is given whenever timer 10 is not running, which is to say every five seconds. After event 3 arrives, the player resigns once two soldiers or fewer remain.

```per
; Jadwiga - Part III: Duel of the Dukes
; Player 5: Muscovy
; AI by Lord Basse

(defrule
	(true)
=>
	(set-strategic-number sn-wall-targeting-mode 1)
	(set-goal 1 0)
	(disable-self)
)

(defrule
	(up-timer-status 10 != timer-running); Promi was here
=>
	(set-strategic-number sn-total-number-explorers 0)
	(set-strategic-number sn-percent-enemy-sighted-response 90)
	(set-strategic-number sn-enemy-sighted-response-distance 42)
	(set-strategic-number sn-minimum-attack-group-size 2)
	(set-strategic-number sn-maximum-attack-group-size 60)
	(set-strategic-number sn-percent-attack-soldiers 100)
	(attack-now)
	(enable-timer 10 5); Promi was here
)

(defrule
	(event-detected trigger 3)
=>
	(set-goal 1 1)
	(disable-self)
)

(defrule
	(goal 1 1)
	(military-population <= 2)
=>
	(resign)
)
```

- **Size.** 4 rules.
- **What your scenario must send.** It listens for event 3, sent by an **AI Script Goal** effect carrying that number.

Two cautions. It trains nothing, so give it the army yourself. And the usual advice is not to repeat `attack-now` so often in a large battle, because every order makes the men look for their road again; if the game stutters, lengthen the 5.

---

### 137

> **They ask:** This does nothing: `xsEffectAmount(cSetAttribute, cHitpoints, cAttributeSet, 120, cInfantryClass);` I want player 1's infantry to have 120 hitpoints.

**Vitruvius:** The words are right but stand in the wrong places. The order is: effect, **who**, **what**, how much, which player.

```xs
void toughInfantry() {
    xsEffectAmount(cSetAttribute, cInfantryClass, cHitpoints, 120, 1);

```

`cAttributeSet` does not belong here. It is for player resources, with `cModResource`. The same order serves for speed (`cMovementSpeed`), sight (`cLineOfSight`) and the rest. To make every man 10% faster, use `cMulAttribute` with 1.1.

> **They ask:** Our checker read this and found:
> - 1 `{` but 0 `}`
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** The words are right but stand in the wrong places. The order is: effect, **who**, **what**, how much, which player.

```xs
void toughInfantry() {
    xsEffectAmount(cSetAttribute, cInfantryClass, cHitpoints, 120, 1);
}
```

`cAttributeSet` does not belong here. It is for player resources, with `cModResource`. The same order serves for speed (`cMovementSpeed`), sight (`cLineOfSight`) and the rest. To make every man 10% faster, use `cMulAttribute` with 1.1.

---

### 138

> **They ask:** Some of my gold lies jammed against the cliffs, where villagers cannot reach it. Can I prevent that?

**Vitruvius:** Yes, with one line: `avoid_cliff_zone`. The map guide advises at least 2, since cliffs are broad and a distance of 1 leaves no real gap.

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<CLIFF_GENERATION>
min_number_of_cliffs 4
max_number_of_cliffs 7
<OBJECTS_GENERATION>
create_object GOLD {
  number_of_objects 5
  number_of_groups 6
  set_tight_grouping
  set_gaia_objects_only
  min_distance_to_players 25
  avoid_cliff_zone 3
  avoid_forest_zone 2
}
```

`avoid_forest_zone` is a different guard. It keeps the gold from trees, and does nothing about cliffs or slopes.

> **They ask:** Our checker read this and found:
> - Line 15: `set_gaia_objects_only` is not a map command; real names like it: set_gaia_object_only, set_gaia_civilization, set_gaia_unconvertible
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Yes, with one line: `avoid_cliff_zone`. The map guide advises at least 2, since cliffs are broad and a distance of 1 leaves no real gap.

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<CLIFF_GENERATION>
min_number_of_cliffs 4
max_number_of_cliffs 7
<OBJECTS_GENERATION>
create_object GOLD {
  number_of_objects 5
  number_of_groups 6
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 25
  avoid_cliff_zone 3
  avoid_forest_zone 2
}
```

`avoid_forest_zone` is a different guard. It keeps the gold from trees, and does nothing about cliffs or slopes.

---

### 139

> **They ask:** Can a `defconst` in an AI file hold text, or only numbers?

**Vitruvius:** It can hold text. The reference on AI limits says a constant may be a whole number from -32768 to 32767, or a string in quotation marks. UserPatch brought text constants in 2012.

```per
(defconst greeting "Ave! Your walls look tired.")

(defrule
	(true)
=>
	(chat-to-all greeting)
	(disable-self)

```

Behind the curtain the constant holds the number of a line in a table of texts, so do not compare two texts with it. I have not run this example in Definitive Edition.

> **They ask:** Our checker read this and found:
> - 5 opening brackets but 4 closing ones
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** It can hold text. The reference on AI limits says a constant may be a whole number from -32768 to 32767, or a string in quotation marks. UserPatch brought text constants in 2012.

```per
(defconst greeting "Ave! Your walls look tired.")

(defrule
	(true)
=>
	(chat-to-all greeting)
	(disable-self)
)
```

Behind the curtain the constant holds the number of a line in a table of texts, so do not compare two texts with it. I have not run this example in Definitive Edition.

---

### 140

> **They ask:** This does nothing: `xsEffectAmount(cSetAttribute, cHitpoints, cAttributeSet, 120, cInfantryClass);` I want player 1's infantry to have 120 hitpoints.

**Vitruvius:** The words are right but stand in the wrong places. The order is: effect, **who**, **what**, how much, which player.

```xs
void toughInfantry() {
    xsEffect(cSetAttribute, cInfantryClass, cHitpoints, 120, 1);
}
```

`cAttributeSet` does not belong here. It is for player resources, with `cModResource`. The same order serves for speed (`cMovementSpeed`), sight (`cLineOfSight`) and the rest. To make every man 10% faster, use `cMulAttribute` with 1.1.

> **They ask:** Our checker read this and found:
> - `xsEffect` is not in XS; real names like it: xsEffectAmount, cAttrSetEffect, cSelectionEffect
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** The words are right but stand in the wrong places. The order is: effect, **who**, **what**, how much, which player.

```xs
void toughInfantry() {
    xsEffectAmount(cSetAttribute, cInfantryClass, cHitpoints, 120, 1);
}
```

`cAttributeSet` does not belong here. It is for player resources, with `cModResource`. The same order serves for speed (`cMovementSpeed`), sight (`cLineOfSight`) and the rest. To make every man 10% faster, use `cMulAttribute` with 1.1.

---

### 141

> **They ask:** How do I put gold on one particular island and nowhere else?

**Vitruvius:** Give the island a number, and send the gold to that number.

```rms
<LAND_GENERATION>
base_terrains WATER
create_player_lands {
  terrain_type GRASS
  land_percent 30
}
create_land {
  terrain_type GRASS
  land_position 50 50
  base_size 5
  number_of_tiles 150
  land_id 25
}
<OBJECTS_GENERATION>
create_object GOLD {
  number_of_objects 5
  set_tight_grouping
  set_gaia_object_only
  place_on_specific_land_id 25
}
```

If two lands bear the same number, each receives its own gold.

> **They ask:** Our checker read this and found:
> - Line 2: `base_terrains` is not a map command; real names like it: base_terrain, base_layer, base_elevation
> - Line 2: `WATER` is not a map command
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Give the island a number, and send the gold to that number.

```rms
<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  terrain_type GRASS
  land_percent 30
}
create_land {
  terrain_type GRASS
  land_position 50 50
  base_size 5
  number_of_tiles 150
  land_id 25
}
<OBJECTS_GENERATION>
create_object GOLD {
  number_of_objects 5
  set_tight_grouping
  set_gaia_object_only
  place_on_specific_land_id 25
}
```

If two lands bear the same number, each receives its own gold.

---

### 142

> **They ask:** How do I make broad, natural hills, spread fairly over the map?

**Vitruvius:** With more ground beneath a modest height. A hill rises one level at a time, so it needs a wide foot to look gentle.

```rms
<LAND_GENERATION>
base_terrain GRASS
create_players_lands {
  terrain_type GRASS
  land_percent 40
}
<ELEVATION_GENERATION>
create_elevation 4 {
  base_terrain GRASS
  number_of_clumps 8
  number_of_tiles 1500
  set_scale_by_groups
  enable_balanced_elevation
}
```

`enable_balanced_elevation` corrects a habit of the game, which otherwise heaps hills towards the south. `clumping_factor` and `border_fuzziness` are not for hills; they belong to other sections.

> **They ask:** Our checker read this and found:
> - Line 3: `create_players_lands` is not a map command; real names like it: create_player_lands, create_connect_all_players_land, create_connect_teams_lands
> - Line 4: `terrain_type` does not belong in base_terrain: take that line out. It goes inside `create_player_lands` or `create_land`.
> - Line 5: `land_percent` does not belong in base_terrain: take that line out. It goes inside `create_player_lands` or `create_land` or inside `create_terrain`.
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** With more ground beneath a modest height. A hill rises one level at a time, so it needs a wide foot to look gentle.

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<ELEVATION_GENERATION>
create_elevation 4 {
  base_terrain GRASS
  number_of_clumps 8
  number_of_tiles 1500
  set_scale_by_groups
  enable_balanced_elevation
}
```

`enable_balanced_elevation` corrects a habit of the game, which otherwise heaps hills towards the south. `clumping_factor` and `border_fuzziness` are not for hills; they belong to other sections.

---

### 143

> **They ask:** What is the difference between `terrain_mask 1` and `terrain_mask 2`? Is one lighter and the other heavier?

**Vitruvius:** They do look different, but the great difference is which soil rules.

- `terrain_mask 1` lays the new terrain **over** the old. It looks blended, yet still *behaves* like the old one.
- `terrain_mask 2` lays the new terrain **under** the old, and the ground now behaves like the new one.

So a forest painted over grass with mask 1 is only a leafy floor, without trees. With mask 2 it is a forest indeed.

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<TERRAIN_GENERATION>
create_terrain DIRT {
  number_of_objects 4
  base_terrain GRASS
  land_percent 12
  number_of_clumps 25
  terrain_mask 1
}
```

For mere decoration, 1 is the safe choice.

> **They ask:** Our checker read this and found:
> - Line 9: `number_of_objects` does not belong in create_terrain: take that line out. It goes inside `create_object`.
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** They do look different, but the great difference is which soil rules.

- `terrain_mask 1` lays the new terrain **over** the old. It looks blended, yet still *behaves* like the old one.
- `terrain_mask 2` lays the new terrain **under** the old, and the ground now behaves like the new one.

So a forest painted over grass with mask 1 is only a leafy floor, without trees. With mask 2 it is a forest indeed.

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<TERRAIN_GENERATION>
create_terrain DIRT {
  base_terrain GRASS
  land_percent 12
  number_of_clumps 25
  terrain_mask 1
}
```

For mere decoration, 1 is the safe choice.

---

### 144

> **They ask:** put 100 wolves right next to every town center

**Vitruvius:** I can, and your guests will be eaten before they have built a house. May I offer a hundred wolves for the whole map instead, none nearer than thirty tiles to a town? Then the danger is in the leaving, which is much more interesting:

```rms
<OBJECTS_GENERATION>
create_object WOLF {
  land_percent 10
  number_of_objects 100
  set_gaia_object_only
  min_distance_to_players 30
}
```

If you truly want them at the gate, change `30` to `10`, and add the lines `max_distance_to_players 14` and `set_place_for_every_player`. Each player then gets a pack of their own. It is your map, and they are your friends, for the present.

> **They ask:** Our checker read this and found:
> - Line 3: `land_percent` does not belong in create_object: take that line out. It goes inside `create_player_lands` or `create_land` or inside `create_terrain`.
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** I can, and your guests will be eaten before they have built a house. May I offer a hundred wolves for the whole map instead, none nearer than thirty tiles to a town? Then the danger is in the leaving, which is much more interesting:

```rms
<OBJECTS_GENERATION>
create_object WOLF {
  number_of_objects 100
  set_gaia_object_only
  min_distance_to_players 30
}
```

If you truly want them at the gate, change `30` to `10`, and add the lines `max_distance_to_players 14` and `set_place_for_every_player`. Each player then gets a pack of their own. It is your map, and they are your friends, for the present.

---

### 145

> **They ask:** Set the gold cost of Loom to 25 for player 1. My old script used cSetTechCost.

**Vitruvius:** That effect no longer works in Definitive Edition. Use `cModifyTech`, and say which part of the technology you mean:

```xs
void cheapLoom() {
    xsEffect(cModifyTech, 22, cAttrSetGoldCost, 25, 1);
}
```

22 is Loom. There are similar names for food, wood and stone.

> **They ask:** Our checker read this and found:
> - `xsEffect` is not in XS; real names like it: xsEffectAmount, cAttrSetEffect, cSelectionEffect
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** That effect no longer works in Definitive Edition. Use `cModifyTech`, and say which part of the technology you mean:

```xs
void cheapLoom() {
    xsEffectAmount(cModifyTech, 22, cAttrSetGoldCost, 25, 1);
}
```

22 is Loom. There are similar names for food, wood and stone.

---

### 146

> **They ask:** need 4 stone mines for each player, like 10-15 tiles from their tc

**Vitruvius:** ```
<OBJECTS_GENERATION>
create_object STONE {
  number_of_objects 4
  set_tight_grouping
  set_gaia_object_only
  set_place_for_each_player
  min_distance_to_players 10
  max_distance_to_players 15
  set_circular_placement
  min_distance_group_placement 3
}
```
`set_gaia_object_only` keeps the stone mines neutral, and `set_place_for_every_player` repeats the group for each player.

> **They ask:** Our checker read this and found:
> - Line 6: `set_place_for_each_player` is not a map command; real names like it: set_place_for_every_player, set_scaling_to_player_number, create_player_lands
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** ```
<OBJECTS_GENERATION>
create_object STONE {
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
`set_gaia_object_only` keeps the stone mines neutral, and `set_place_for_every_player` repeats the group for each player.

---

### 147

> **They ask:** Make Loom take only 10 seconds to research for player 1, using XS.

**Vitruvius:** Technology 22 is Loom, and `cModifyTech` is the effect that alters a technology.

```xs
void quickLoom() {
    xsEffect(cModifyTech, 22, cAttrSetTime, 10, 1);
}
```

This *sets* the time to ten seconds. It does not subtract ten or halve it.

> **They ask:** Our checker read this and found:
> - `xsEffect` is not in XS; real names like it: xsEffectAmount, cAttrSetEffect, cSelectionEffect
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Technology 22 is Loom, and `cModifyTech` is the effect that alters a technology.

```xs
void quickLoom() {
    xsEffectAmount(cModifyTech, 22, cAttrSetTime, 10, 1);
}
```

This *sets* the time to ten seconds. It does not subtract ten or halve it.

---

### 148

> **They ask:** Do I have to write `terrain_type` and `base_terrain` every time? I was told the game refuses to load without them.

**Vitruvius:** It does not refuse. Leave them out and both quietly become GRASS. That is the danger: on a desert map, a `create_terrain` without `base_terrain` looks for grass, finds none, and does nothing.

So write them always, not because the law demands it, but because the default may not be what you meant:

```rms
<LAND_GENERATION>
base_terrain DESERT
create_player_lands {
  set_tight_grouping
  terrain_type DESERT
  land_percent 40
}
<TERRAIN_GENERATION>
create_terrain PALM_DESERT {
  base_terrain DESERT
  land_percent 10
  number_of_clumps 12
}
```

> **They ask:** Our checker read this and found:
> - Line 4: `set_tight_grouping` does not belong in create_player_lands: take that line out. It goes inside `create_object`.
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** It does not refuse. Leave them out and both quietly become GRASS. That is the danger: on a desert map, a `create_terrain` without `base_terrain` looks for grass, finds none, and does nothing.

So write them always, not because the law demands it, but because the default may not be what you meant:

```rms
<LAND_GENERATION>
base_terrain DESERT
create_player_lands {
  terrain_type DESERT
  land_percent 40
}
<TERRAIN_GENERATION>
create_terrain PALM_DESERT {
  base_terrain DESERT
  land_percent 10
  number_of_clumps 12
}
```

---

### 149

> **They ask:** How do I give a player 500 gold and 500 wood in XS?

**Vitruvius:** Read what they have, add the gift, and write it back.

```xs
void giveResources(int player = 1) {
    xsSetPlayerAttribute(player, cAttributeGold, xsPlayerAttribute(player, cAttributeGold) + 500);
    xsSetPlayerAttribute(player, cAttributeWood, xsPlayerAttribute(player, cAttributeWood) + 500);

```

Setting 500 without first reading would be a poor gift to anyone who already had 800.

> **They ask:** Our checker read this and found:
> - 1 `{` but 0 `}`
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Read what they have, add the gift, and write it back.

```xs
void giveResources(int player = 1) {
    xsSetPlayerAttribute(player, cAttributeGold, xsPlayerAttribute(player, cAttributeGold) + 500);
    xsSetPlayerAttribute(player, cAttributeWood, xsPlayerAttribute(player, cAttributeWood) + 500);
}
```

Setting 500 without first reading would be a poor gift to anyone who already had 800.

---

### 150

> **They ask:** My XS uses `while (gold is below 100) { }` to wait for player 1 to become rich, and the game freezes. How should I wait?

**Vitruvius:** A `while` loop does not wait; it stands in the doorway and nobody can pass. The game must finish your loop before time moves on, and the gold cannot change until it does.

Use a rule, which looks, leaves, and returns:

```xs
rule treasuryWatch
    active
    minInterval 2
    maxInterval 2
{
    if (xsPlayerAttribute(1, cAttributeGold) >= 100) {
        xsChatData("The treasury of player %d is ready.", 1);
        xsDisableSelf();
    }

```

> **They ask:** Our checker read this and found:
> - 2 `{` but 1 `}`
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** A `while` loop does not wait; it stands in the doorway and nobody can pass. The game must finish your loop before time moves on, and the gold cannot change until it does.

Use a rule, which looks, leaves, and returns:

```xs
rule treasuryWatch
    active
    minInterval 2
    maxInterval 2
{
    if (xsPlayerAttribute(1, cAttributeGold) >= 100) {
        xsChatData("The treasury of player %d is ready.", 1);
        xsDisableSelf();
    }
}
```

---

### 151

> **They ask:** How do I start each player with ten soldiers standing in a tight block?

**Vitruvius:** Ask for a tight group, and give it a ring to stand in, clear of the Town Center.

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<OBJECTS_GENERATION>
create_object MILITIA {
  number_of_objects 10
  set_tight_grouping
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_player 14
}
```

Leave out `set_gaia_object_only`, or the men will belong to nobody. For Roman Legionaries, add `#const LEGIONARY 1793` at the top and use that name.

> **They ask:** Our checker read this and found:
> - Line 13: `max_distance_to_player` is not a map command; real names like it: max_distance_to_players, max_distance_to_other_zones, min_distance_to_players
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Ask for a tight group, and give it a ring to stand in, clear of the Town Center.

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<OBJECTS_GENERATION>
create_object MILITIA {
  number_of_objects 10
  set_tight_grouping
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 14
}
```

Leave out `set_gaia_object_only`, or the men will belong to nobody. For Roman Legionaries, add `#const LEGIONARY 1793` at the top and use that name.

---

[Next page](mending_v1_07.md)
