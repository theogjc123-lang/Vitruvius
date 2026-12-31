# A first attempt with a fault, and the mended answer, page 2 of 8

### 26

> **They ask:** Create a random map where every player starts inside stone walls. Definitive Edition.

**Vitruvius:** Ad moenia, to the walls! Each player begins in a walled town with four towers. The richer gold lies outside, so sooner or later someone must open a gate.

```rms
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 30
  base_size 12
  circle_radius 30
}

<TERRAIN_GENERATION>
create_terrain FOREST {
  number_of_objects 4
  base_terrain GRASS
  land_percent 9
  number_of_clumps 14
  set_scale_by_groups
  spacing_to_other_terrain_types 3
  set_avoid_player_start_areas 23
}

<OBJECTS_GENERATION>
/* The town center comes first: the walls take their centre from it. */
create_object TOWN_CENTER {
  set_place_for_every_player
  max_distance_to_players 0
}
create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 7
}
create_object SCOUT {
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}
/* Equal distances keep the ring free of gaps. The game adds the gates. */
create_object WALL {
  set_place_for_every_player
  min_distance_to_players 18
  max_distance_to_players 18
}
create_object WATCH_TOWER {
  number_of_objects 4
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 15
  temp_min_distance_group_placement 14
}
create_object FORAGE {
  number_of_objects 6
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 8
  max_distance_to_players 11
}
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 13
}
create_object STONE {
  number_of_objects 5
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 13
}
/* The richer gold lies outside, so no one can sit at home for ever. */
create_object GOLD {
  number_of_objects 7
  number_of_groups 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 24
  max_distance_to_players 32
}
```

**Three things to know**
- The town center is placed before the wall. Otherwise the wall forms around the middle of the map.
- The two wall distances are equal, for a varying radius may leave gaps beside the gates.
- Forests keep 23 tiles away from the start, so they do not swallow the wall at 18.

This has passed a structure check only. Generate it several times in the editor and walk the whole ring, looking for gaps.

> **They ask:** Our checker read this and found:
> - Line 15: `number_of_objects` does not belong in create_terrain: take that line out. It goes inside `create_object`.
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Ad moenia, to the walls! Each player begins in a walled town with four towers. The richer gold lies outside, so sooner or later someone must open a gate.

```rms
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 30
  base_size 12
  circle_radius 30
}

<TERRAIN_GENERATION>
create_terrain FOREST {
  base_terrain GRASS
  land_percent 9
  number_of_clumps 14
  set_scale_by_groups
  spacing_to_other_terrain_types 3
  set_avoid_player_start_areas 23
}

<OBJECTS_GENERATION>
/* The town center comes first: the walls take their centre from it. */
create_object TOWN_CENTER {
  set_place_for_every_player
  max_distance_to_players 0
}
create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 7
}
create_object SCOUT {
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}
/* Equal distances keep the ring free of gaps. The game adds the gates. */
create_object WALL {
  set_place_for_every_player
  min_distance_to_players 18
  max_distance_to_players 18
}
create_object WATCH_TOWER {
  number_of_objects 4
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 15
  temp_min_distance_group_placement 14
}
create_object FORAGE {
  number_of_objects 6
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 8
  max_distance_to_players 11
}
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 13
}
create_object STONE {
  number_of_objects 5
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 13
}
/* The richer gold lies outside, so no one can sit at home for ever. */
create_object GOLD {
  number_of_objects 7
  number_of_groups 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 24
  max_distance_to_players 32
}
```

**Three things to know**
- The town center is placed before the wall. Otherwise the wall forms around the middle of the map.
- The two wall distances are equal, for a varying radius may leave gaps beside the gates.
- Forests keep 23 tiles away from the start, so they do not swallow the wall at 18.

This has passed a structure check only. Generate it several times in the editor and walk the whole ring, looking for gaps.

---

### 27

> **They ask:** In XS, make players 1 and 2 allies, and players 1 and 3 enemies.

**Vitruvius:** Name both players first and the stance after them. The fourth value, `true`, makes the feeling mutual.

```xs
void setAlliances() {
    xsSetDiplomacy(1, 2, cDiplomacyAlly, true);
    xsSetDiplomacy(1, 3, cDiplomacyEnemy, true);

```

Use the names, not numbers: ally is 0, neutral is 1 and enemy is 3. One old list gave 1 for enemy, and would have left you with a very polite war.

> **They ask:** Our checker read this and found:
> - 1 `{` but 0 `}`
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Name both players first and the stance after them. The fourth value, `true`, makes the feeling mutual.

```xs
void setAlliances() {
    xsSetDiplomacy(1, 2, cDiplomacyAlly, true);
    xsSetDiplomacy(1, 3, cDiplomacyEnemy, true);
}
```

Use the names, not numbers: ally is 0, neutral is 1 and enemy is 3. One old list gave 1 for enemy, and would have left you with a very polite war.

---

### 28

> **They ask:** My map script does not recognize VILLAGER. Must I write `#include_drs random_map.def` at the top?

**Vitruvius:** No. The game always includes `random_map.def` by itself, and `VILLAGER` is defined there. Look instead for a fault nearby: a missing space, or a comment that was never closed. The names must be in capitals.

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<OBJECTS_GENERATION>
create_object VILLAGER {
  land_percent 10
  number_of_objects 3
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 6
}
```

A name that is *not* predefined is another matter. For that you need a `#const` line with the right number.

> **They ask:** Our checker read this and found:
> - Line 9: `land_percent` does not belong in create_object: take that line out. It goes inside `create_player_lands` or `create_land` or inside `create_terrain`.
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** No. The game always includes `random_map.def` by itself, and `VILLAGER` is defined there. Look instead for a fault nearby: a missing space, or a comment that was never closed. The names must be in capitals.

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<OBJECTS_GENERATION>
create_object VILLAGER {
  number_of_objects 3
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 6
}
```

A name that is *not* predefined is another matter. For that you need a `#const` line with the right number.

---

### 29

> **They ask:** i want a desert islands map, one island per player, with palm woods with hills too (DE)

**Vitruvius:** Islands with hills, so that each shore has its watchtower. Here is the complete script. Each player land has its own zone by default, so `other_zone_avoidance_distance 9` keeps the islands apart.
```
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  terrain_type DESERT
  land_percent 50
  base_size 9
  other_zone_avoidance_distance 9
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
This has passed a structure check only. Generate it in the scenario editor before relying on it. Measure twice, build once.

> **They ask:** Our checker read this and found:
> - Line 34: `number_of_clumps` does not belong in create_object: take that line out. It goes inside `create_elevation` or inside `create_terrain`.
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Islands with hills, so that each shore has its watchtower. Here is the complete script. Each player land has its own zone by default, so `other_zone_avoidance_distance 9` keeps the islands apart.
```
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  terrain_type DESERT
  land_percent 50
  base_size 9
  other_zone_avoidance_distance 9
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
This has passed a structure check only. Generate it in the scenario editor before relying on it. Measure twice, build once.

---

### 30

> **They ask:** I wrote `// boundary stones` in my map script and now it misbehaves. Are comments not allowed?

**Vitruvius:** They are, but with other marks. A map script knows only `/* like this */`, with a space inside each mark. The `//` belongs to XS; here the game tries to read your note as commands.

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<OBJECTS_GENERATION>
/* boundary stones */
create_object STONE {
  number_of_clumps 4
  number_of_objects 4
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 30
}
```

> **They ask:** Our checker read this and found:
> - Line 10: `number_of_clumps` does not belong in create_object: take that line out. It goes inside `create_elevation` or inside `create_terrain`.
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** They are, but with other marks. A map script knows only `/* like this */`, with a space inside each mark. The `//` belongs to XS; here the game tries to read your note as commands.

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<OBJECTS_GENERATION>
/* boundary stones */
create_object STONE {
  number_of_objects 4
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 30
}
```

---

### 31

> **They ask:** Show me how to change a strategic number in an AI, and how to test one later.

**Vitruvius:** `set-strategic-number` writes it and `strategic-number` asks about it. Use only numbers that exist; a name that merely sounds right will stop the file from loading.

```per
(defrule
	(age-now >= castle-age)
=>
	(set-strategic-number sn-minimum-attack-group-size 8)
	(disable-self)
)

(defrule
	(strategic-number sn-minimum-attack-group-size >= 8)
=>
	(chat-to-allies "We attack only in strength now.")
	(disable-self)
)
```

> **They ask:** Our checker read this and found:
> - `age-now` is not an AI command; real names like it: attack-now, up-retreat-now, current-age
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** `set-strategic-number` writes it and `strategic-number` asks about it. Use only numbers that exist; a name that merely sounds right will stop the file from loading.

```per
(defrule
	(current-age >= castle-age)
=>
	(set-strategic-number sn-minimum-attack-group-size 8)
	(disable-self)
)

(defrule
	(strategic-number sn-minimum-attack-group-size >= 8)
=>
	(chat-to-allies "We attack only in strength now.")
	(disable-self)
)
```

---

### 32

> **They ask:** In XS, how do I greet anyone who is playing the Poles or the Bohemians?

**Vitruvius:** Walk along the row of players and ask each one's civilization. A courteous host checks who has come before speaking.

```xs
void greetTheNorth() {
    int p = 1;
    while (p <= 8) {
        if (xsPlayerInGame(p)) {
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

> **They ask:** Our checker read this and found:
> - `xsPlayerInGame` is not in XS; real names like it: xsGetPlayerInGame, xsGetPlayerName, xsPlayerAttribute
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

### 33

> **They ask:** India please, with jungle and predators.

**Vitruvius:** Alexander's men turned back before they reached the best of it. India, and the script gives its predators a modern placement of their own. The file does not name its author.

> *[Map of 5,024 characters, whole in the lesson itself.]*

- **It needs a partner.** There are no land commands here. A script of this kind takes its land from a scenario (`.scx`) kept beside it. The script alone will not give you the shape.
- **Work.** The text holds 11 `create_terrain` and 6 `create_object` commands.
- **Game modes.** It has branches of its own for Empire Wars.
- **Companions.** It reads 2 other files by `#include_drs`, such as `F_WaterMasking.inc`. They belong to the game, and what they contain is not shown in this script.

If you would alter it, tell me what, and we shall alter that and nothing else.

> **They ask:** Our checker read this and found:
> - Line 183: `max_distance_to_player` is not a map command; real names like it: max_distance_to_players, max_distance_to_other_zones, min_distance_to_players
> - Line 194: `max_distance_to_player` is not a map command; real names like it: max_distance_to_players, max_distance_to_other_zones, min_distance_to_players
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Alexander's men turned back before they reached the best of it. India, and the script gives its predators a modern placement of their own. The file does not name its author.

> *[Map of 5,026 characters, whole in the lesson itself.]*

- **It needs a partner.** There are no land commands here. A script of this kind takes its land from a scenario (`.scx`) kept beside it. The script alone will not give you the shape.
- **Work.** The text holds 11 `create_terrain` and 6 `create_object` commands.
- **Game modes.** It has branches of its own for Empire Wars.
- **Companions.** It reads 2 other files by `#include_drs`, such as `F_WaterMasking.inc`. They belong to the game, and what they contain is not shown in this script.

If you would alter it, tell me what, and we shall alter that and nothing else.

---

### 34

> **They ask:** Why do all my hills gather toward the bottom of the map?

**Vitruvius:** It is an old habit of the generator, not your fault. Definitive Edition offers a cure that is switched *off* by default:

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<ELEVATION_GENERATION>
create_elevation 5 {
  base_terrain GRASS
  number_of_clump 12
  number_of_tiles 1500
  set_scale_by_groups
  enable_balanced_elevation
}
```

A slight leaning to the south remains even so. The guide advises using the command always.

> **They ask:** Our checker read this and found:
> - Line 10: `number_of_clump` is not a map command; real names like it: number_of_clumps, number_of_groups, number_of_tiles
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** It is an old habit of the generator, not your fault. Definitive Edition offers a cure that is switched *off* by default:

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<ELEVATION_GENERATION>
create_elevation 5 {
  base_terrain GRASS
  number_of_clumps 12
  number_of_tiles 1500
  set_scale_by_groups
  enable_balanced_elevation
}
```

A slight leaning to the south remains even so. The guide advises using the command always.

---

### 35

> **They ask:** how do i give everyone 5 gold mines? not too close, 16 to 21 tiles

**Vitruvius:** ```
<OBJECTS_GENERATION>
create_object GOLD {
  base_size 9
  number_of_objects 5
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 16
  max_distance_to_players 21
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
  number_of_objects 5
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 16
  max_distance_to_players 21
  set_circular_placement
  min_distance_group_placement 3
}
```
`set_gaia_object_only` keeps the gold mines neutral, and `set_place_for_every_player` repeats the group for each player.

---

### 36

> **They ask:** Hello! Would you write a grassy team islands map with pine woods, for Definitive Edition? Thank you!

**Vitruvius:** Allies on common soil, with the sea as their wall. Here is the complete script. `set_zone_by_team` lets allied lands join, while other teams stay 10 tiles away.
```
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  terrain_type GRASS
  land_percent 60
  base_size 9
  set_zone_by_team
  other_zone_avoidance_distance 10
}

<TERRAIN_GENERATION>
create_terrain PINE_FOREST {
  base_terrain GRASS
  land_percent 10
  number_of_clumps 12
  set_scale_by_groups
  spacing_to_other_terrain 4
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
> - Line 20: `spacing_to_other_terrain` is not a map command; real names like it: spacing_to_other_terrain_types, spacing_to_specific_terrain, max_distance_to_other_zones
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Allies on common soil, with the sea as their wall. Here is the complete script. `set_zone_by_team` lets allied lands join, while other teams stay 10 tiles away.
```
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  terrain_type GRASS
  land_percent 60
  base_size 9
  set_zone_by_team
  other_zone_avoidance_distance 10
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

### 37

> **They ask:** In AI rules, must I write `greater-than` instead of `>`?

**Vitruvius:** Either will do. The parameter tables give both the words and the symbols, and the symbols are what most real scripts use: `<`, `<=`, `>`, `>=`, `==` and `!=`.

```per
(defrule
	(food-amount > 500)
	(can-train villager)
=>
	(do-train villager)
)
```

If a rule with a symbol fails, look elsewhere for the fault, beginning with the brackets.

> **They ask:** Our checker read this and found:
> - `do-train` is not an AI command; real names like it: train, up-train, can-train
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Either will do. The parameter tables give both the words and the symbols, and the symbols are what most real scripts use: `<`, `<=`, `>`, `>=`, `==` and `!=`.

```per
(defrule
	(food-amount > 500)
	(can-train villager)
=>
	(train villager)
)
```

If a rule with a symbol fails, look elsewhere for the fault, beginning with the brackets.

---

### 38

> **They ask:** i want an open desert land map with palm woods (DE)

**Vitruvius:** Salve! Open ground, then, where a commander has nowhere to hide. Here is the complete script.
```
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain DESERT
create_player_lands {
  terrain_type DESERT
  land_percentage 40
  base_size 9
  circle_radius 36
}

<TERRAIN_GENERATION>
create_terrain PALM_DESERT {
  base_terrain DESERT
  land_percentage 10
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
> - Line 8: `land_percentage` is not a map command; real names like it: land_percent, land_position, land_conformity
> - Line 16: `land_percentage` is not a map command; real names like it: land_percent, land_position, land_conformity
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Salve! Open ground, then, where a commander has nowhere to hide. Here is the complete script.
```
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain DESERT
create_player_lands {
  terrain_type DESERT
  land_percent 40
  base_size 9
  circle_radius 36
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
This has passed a structure check only. Generate it in the scenario editor before relying on it. Measure twice, build once.

---

### 39

> **They ask:** my ai villagers and soldiers keep wandering off in the scenario editor, how do i make a player just STAND THERE

**Vitruvius:** Give that player this one. Its header says it was made with AIBuilder, and the third Jadwiga scenario uses it. The first rule sets every gathering percentage and drop-off distance to nothing, so the villagers have no work to walk to. The second does the same for explorers, attack groups and town size, so the soldiers have no errand. They will still answer an attack within ten tiles.

```per
;Generate with AIBuilder
;Ai that's always immobile

(defrule ;villagers
	(true)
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
	(disable-self)
)
(defrule ;military
	(true)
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
	(set-strategic-number sn-minimum-town-size 0)
	(set-strategic-number sn-maximum-town-size 0)
	(disable-self)
)

(defrule
	(true)
	(difficulty == easy)
	=>
	(set-signal 1)
	(disable-self)
)

(defrule
	(true)
	(difficulty == moderate)
	=>
	(set-signal 2)
	(disable-self)
)

(defrule
	(true)
	(difficulty == hard)
	=>
	(set-signal 3)
	(disable-self)

```

- **Size.** 5 rules.
- **What it tells your scenario.** It sends signals 1, 2 and 3, read with the **AI Signal** condition. Signals 1, 2 and 3 report easy, moderate and hard.

The last three rules send signal 1, 2 or 3 to say which difficulty was chosen, so your triggers can add or remove units to match. Delete them if you have no use for that.

> **They ask:** Our checker read this and found:
> - 43 opening brackets but 42 closing ones
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Give that player this one. Its header says it was made with AIBuilder, and the third Jadwiga scenario uses it. The first rule sets every gathering percentage and drop-off distance to nothing, so the villagers have no work to walk to. The second does the same for explorers, attack groups and town size, so the soldiers have no errand. They will still answer an attack within ten tiles.

```per
;Generate with AIBuilder
;Ai that's always immobile

(defrule ;villagers
	(true)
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
	(disable-self)
)
(defrule ;military
	(true)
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
	(set-strategic-number sn-minimum-town-size 0)
	(set-strategic-number sn-maximum-town-size 0)
	(disable-self)
)

(defrule
	(true)
	(difficulty == easy)
	=>
	(set-signal 1)
	(disable-self)
)

(defrule
	(true)
	(difficulty == moderate)
	=>
	(set-signal 2)
	(disable-self)
)

(defrule
	(true)
	(difficulty == hard)
	=>
	(set-signal 3)
	(disable-self)
)
```

- **Size.** 5 rules.
- **What it tells your scenario.** It sends signals 1, 2 and 3, read with the **AI Signal** condition. Signals 1, 2 and 3 report easy, moderate and hard.

The last three rules send signal 1, 2 or 3 to say which difficulty was chosen, so your triggers can add or remove units to match. Delete them if you have no use for that.

---

### 40

> **They ask:** Me and some friends want to play a desert islands map, one island per player, with palm woods. We're on DE. Could you write it?

**Vitruvius:** To each player an island, and to the bold a fleet. Here is the complete script. Each player land has its own zone by default, so `other_zone_avoidance_distance 9` keeps the islands apart.
```
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  number_of_clumps 2
  terrain_type DESERT
  land_percent 50
  base_size 9
  other_zone_avoidance_distance 9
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
This has passed a structure check only. Generate it in the scenario editor before relying on it. *Festina lente*: make haste slowly.

> **They ask:** Our checker read this and found:
> - Line 7: `number_of_clumps` does not belong in create_player_lands: take that line out. It goes inside `create_elevation` or inside `create_terrain`.
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** To each player an island, and to the bold a fleet. Here is the complete script. Each player land has its own zone by default, so `other_zone_avoidance_distance 9` keeps the islands apart.
```
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  terrain_type DESERT
  land_percent 50
  base_size 9
  other_zone_avoidance_distance 9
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
This has passed a structure check only. Generate it in the scenario editor before relying on it. *Festina lente*: make haste slowly.

---

### 41

> **They ask:** garrison ai? like they stay in the castle area but notice you from a bit further than normal

**Vitruvius:** Two rules will do it. This immobile AI, made with AIBuilder, holds player 2 in the sixth Jadwiga scenario. Someone has raised `sn-enemy-sighted-response-distance` to 20 and noted beside it that the usual figure is 10, so the garrison answers an attack from twice as far. A second line keeps any patrol within seven tiles of its path.

```per
;Generate with AIBuilder
;Ai that's always immobile

(defrule ;villagers
	(true)
=>
	(set-strategic-value sn-maximum-food-drop-distance 0)
	(set-strategic-value sn-maximum-wood-drop-distance 0)
	(set-strategic-value sn-maximum-gold-drop-distance 0)
	(set-strategic-value sn-maximum-hunt-drop-distance 0)
	(set-strategic-value sn-maximum-stone-drop-distance 0)
	(set-strategic-value sn-food-gatherer-percentage 0)
	(set-strategic-value sn-wood-gatherer-percentage 0)
	(set-strategic-value sn-gold-gatherer-percentage 0)
	(set-strategic-value sn-stone-gatherer-percentage 0)
	(set-strategic-value sn-cap-civilian-explorers 0)
	(set-strategic-value sn-percent-civilian-explorers 0) 
	(disable-self)
)
(defrule ;military
	(true)
=>
	(set-strategic-value sn-percent-enemy-sighted-response 100)
	(set-strategic-value sn-hits-before-alliance-change 25)
	(set-strategic-value sn-number-explore-groups 0)
	(set-strategic-value sn-percent-attack-soldiers 0)
	(set-strategic-value sn-task-ungrouped-soldiers 0)
	(set-strategic-value sn-number-attack-groups 0)
	(set-strategic-value sn-enemy-sighted-response-distance 20)	; normally 10
	(set-strategic-value sn-maximum-patrol-distance 7) ; prevent patrols from chasing the player too far
	(set-strategic-value sn-total-number-explorers 0)
	(set-strategic-value sn-relic-return-distance 0)
	(set-strategic-value sn-minimum-town-size 0)
	(set-strategic-value sn-maximum-town-size 0)
	(disable-self)
)
```

- **Size.** 2 rules.

Move the 20 up or down by five and try it. That one number is the whole character of the garrison.

> **They ask:** Our checker read this and found:
> - `set-strategic-value` is not an AI command; real names like it: set-strategic-number, strategic-number, set-shared-goal
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Two rules will do it. This immobile AI, made with AIBuilder, holds player 2 in the sixth Jadwiga scenario. Someone has raised `sn-enemy-sighted-response-distance` to 20 and noted beside it that the usual figure is 10, so the garrison answers an attack from twice as far. A second line keeps any patrol within seven tiles of its path.

```per
;Generate with AIBuilder
;Ai that's always immobile

(defrule ;villagers
	(true)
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
	(disable-self)
)
(defrule ;military
	(true)
=>
	(set-strategic-number sn-percent-enemy-sighted-response 100)
	(set-strategic-number sn-hits-before-alliance-change 25)
	(set-strategic-number sn-number-explore-groups 0)
	(set-strategic-number sn-percent-attack-soldiers 0)
	(set-strategic-number sn-task-ungrouped-soldiers 0)
	(set-strategic-number sn-number-attack-groups 0)
	(set-strategic-number sn-enemy-sighted-response-distance 20)	; normally 10
	(set-strategic-number sn-maximum-patrol-distance 7) ; prevent patrols from chasing the player too far
	(set-strategic-number sn-total-number-explorers 0)
	(set-strategic-number sn-relic-return-distance 0)
	(set-strategic-number sn-minimum-town-size 0)
	(set-strategic-number sn-maximum-town-size 0)
	(disable-self)
)
```

- **Size.** 2 rules.

Move the 20 up or down by five and try it. That one number is the whole character of the garrison.

---

### 42

> **They ask:** is there a way for the AI to notice when a player types a taunt number in chat and then trigger something in my scenario?? like a secret password

**Vitruvius:** There is, and it makes a splendid password. This little AI, made with AIBuilder and used in the fifth Jadwiga scenario, keeps its player standing still. After event 42 it forgets any earlier shout of taunt 14 from player 1 and begins to listen. When player 1 next types 14, it sends signal 42, and your trigger picks that up with the AI Signal condition.

```per
;Generate with AIBuilder
;Ai that's always immobile

(defrule ;villagers
	(true)
=>
	(set-strategic-value sn-maximum-food-drop-distance 0)
	(set-strategic-value sn-maximum-wood-drop-distance 0)
	(set-strategic-value sn-maximum-gold-drop-distance 0)
	(set-strategic-value sn-maximum-hunt-drop-distance 0)
	(set-strategic-value sn-maximum-stone-drop-distance 0)
	(set-strategic-value sn-food-gatherer-percentage 0)
	(set-strategic-value sn-wood-gatherer-percentage 0)
	(set-strategic-value sn-gold-gatherer-percentage 0)
	(set-strategic-value sn-stone-gatherer-percentage 0)
	(set-strategic-value sn-cap-civilian-explorers 0)
	(set-strategic-value sn-percent-civilian-explorers 0) 
	(set-goal 1 0)
	(disable-self)
)
(defrule ;military
	(true)
=>
	(set-strategic-value sn-percent-enemy-sighted-response 100)
	(set-strategic-value sn-hits-before-alliance-change 25)
	(set-strategic-value sn-number-explore-groups 0)
	(set-strategic-value sn-percent-attack-soldiers 0)
	(set-strategic-value sn-task-ungrouped-soldiers 0)
	(set-strategic-value sn-number-attack-groups 0)
	(set-strategic-value sn-enemy-sighted-response-distance 10)
	(set-strategic-value sn-total-number-explorers 0)
	(set-strategic-value sn-relic-return-distance 0)
	(set-strategic-value sn-minimum-town-size 0)
	(set-strategic-value sn-maximum-town-size 0)
	(disable-self)
)

(defrule
	(true)
	(difficulty == easy)
	=>
	(set-signal 1)
	(disable-self)
)

(defrule
	(true)
	(difficulty == moderate)
	=>
	(set-signal 2)
	(disable-self)
)

(defrule
	(true)
	(difficulty == hard)
	=>
	(set-signal 3)
	(disable-self)
)

(defrule
	(event-detected trigger 42)
=>
	(acknowledge-taunt 1 14)
	(set-goal 1 1)
	(disable-self)
)

(defrule
	(goal 1 1)
	(taunt-detected 1 14)
=>
	(set-signal 42)
)
```

- **Size.** 7 rules.
- **What your scenario must send.** It listens for event 42, sent by an **AI Script Goal** effect carrying that number.
- **What it tells your scenario.** It sends signals 1, 2, 3 and 42, read with the **AI Signal** condition. Signals 1, 2 and 3 report easy, moderate and hard.
- **Players named by number.** 1. Change this to fit the seats in your own scenario.

Change both 14s to choose another password. The clearing step matters: without `acknowledge-taunt`, a 14 typed ten minutes earlier would open the door at once.

> **They ask:** Our checker read this and found:
> - `set-strategic-value` is not an AI command; real names like it: set-strategic-number, strategic-number, set-shared-goal
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** There is, and it makes a splendid password. This little AI, made with AIBuilder and used in the fifth Jadwiga scenario, keeps its player standing still. After event 42 it forgets any earlier shout of taunt 14 from player 1 and begins to listen. When player 1 next types 14, it sends signal 42, and your trigger picks that up with the AI Signal condition.

```per
;Generate with AIBuilder
;Ai that's always immobile

(defrule ;villagers
	(true)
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
	(set-goal 1 0)
	(disable-self)
)
(defrule ;military
	(true)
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
	(set-strategic-number sn-minimum-town-size 0)
	(set-strategic-number sn-maximum-town-size 0)
	(disable-self)
)

(defrule
	(true)
	(difficulty == easy)
	=>
	(set-signal 1)
	(disable-self)
)

(defrule
	(true)
	(difficulty == moderate)
	=>
	(set-signal 2)
	(disable-self)
)

(defrule
	(true)
	(difficulty == hard)
	=>
	(set-signal 3)
	(disable-self)
)

(defrule
	(event-detected trigger 42)
=>
	(acknowledge-taunt 1 14)
	(set-goal 1 1)
	(disable-self)
)

(defrule
	(goal 1 1)
	(taunt-detected 1 14)
=>
	(set-signal 42)
)
```

- **Size.** 7 rules.
- **What your scenario must send.** It listens for event 42, sent by an **AI Script Goal** effect carrying that number.
- **What it tells your scenario.** It sends signals 1, 2, 3 and 42, read with the **AI Signal** condition. Signals 1, 2 and 3 report easy, moderate and hard.
- **Players named by number.** 1. Change this to fit the seats in your own scenario.

Change both 14s to choose another password. The clearing step matters: without `acknowledge-taunt`, a 14 typed ten minutes earlier would open the door at once.

---

### 43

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

### 44

> **They ask:** What does `set_circular_placement` measure: the distance from the middle of the map, or from the player?

**Vitruvius:** From the player, when the object belongs to one. It makes `min_distance_to_players` and `max_distance_to_players` a true circle. Without it they are a square, whose corners lie much farther away.

```rms
<LAND_GENERATION>
base_terrain GRASS
create_players_lands {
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

> **They ask:** Our checker read this and found:
> - Line 3: `create_players_lands` is not a map command; real names like it: create_player_lands, create_connect_all_players_land, create_connect_teams_lands
> - Line 4: `terrain_type` does not belong in base_terrain: take that line out. It goes inside `create_player_lands` or `create_land`.
> - Line 5: `land_percent` does not belong in base_terrain: take that line out. It goes inside `create_player_lands` or `create_land` or inside `create_terrain`.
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

### 45

> **They ask:** My XS file says `extern const int cAttributeFood = 0` and will not load. What should I change?

**Vitruvius:** The line lacks its closing semicolon, but the better cure is to remove it. `cAttributeFood` belongs to the game and is always there; you need not declare it, and should not declare it twice.

Declare only constants of your own, and close each with a semicolon:

```xs
const int PRIZE = 100;     // our own constant

void givePrize() {
    xsSetAttribute(1, cAttributeFood, xsPlayerAttribute(1, cAttributeFood) + PRIZE);
}
```

Add `extern` only if another XS file must see the constant.

> **They ask:** Our checker read this and found:
> - `xsSetAttribute` is not in XS; real names like it: cSetAttribute, cAttributeSet, xsSetPlayerAttribute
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

### 46

> **They ask:** Why does this AI rule fail?
> (defrule
> (can-build house)
> (build house))

**Vitruvius:** Nothing separates the question from the command. The arrow `=>` does that work, like the threshold between forecourt and house.

```per
(defrule
	(can-build house)
=>
	(build house)

```

> **They ask:** Our checker read this and found:
> - 3 opening brackets but 2 closing ones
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

### 47

> **They ask:** The game rejects this AI rule. What is wrong?
> (defrule train-villager
> (can-train villager)
> =>
> (train villager)

**Vitruvius:** Two faults, and the second hides behind the first. The final bracket is missing, and the rule has a name. AI rules have no names: after `defrule` the tests begin at once.

```per
; do-train a villager whenever we can
(defrule
	(can-train villager)
=>
	(do-train villager)
)
```

If you want a label, write it as a comment after a semicolon. *Nomen non est omen* here: the game does not want the name at all.

> **They ask:** Our checker read this and found:
> - `do-train` is not an AI command; real names like it: train, up-train, can-train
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

[Next page](mending_v1_03.md)
