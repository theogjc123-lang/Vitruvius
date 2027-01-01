# A first attempt with a fault, and the mended answer, page 5 of 8

### 98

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
  base_terrain DESERT
  land_percent 10
  number_of_clumps 12
  set_scale_by_groups
  spacing_to_other_terrain_types 4
  set_avoid_player_start_areas 11
}

<OBJECTS_GENERATION>
create_object TOWN_CENTER {
  base_size 9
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
> - Line 39: `base_size` does not belong in create_object: take that line out. It goes inside `create_player_lands` or `create_land`.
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

### 99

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

### 100

> **They ask:** can u make a desert coastal map with one shared continent, sea around it and palm woods? for DE

**Vitruvius:** One continent with the sea all around, much as we Romans liked to picture the world. Here is the complete script. All lands share zone 1, so they may join, and the borders leave sea at the edges.
```
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  terrain_type DESERT
  land_percent 65
  base_size 9
  zone 1
  left_border 8
  right_border 8
  top_border 8
  bottom_border 8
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
> - Line 19: `set_place_for_every_player` does not belong in create_terrain: take that line out. It goes inside `create_object`.
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** One continent with the sea all around, much as we Romans liked to picture the world. Here is the complete script. All lands share zone 1, so they may join, and the borders leave sea at the edges.
```
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  terrain_type DESERT
  land_percent 65
  base_size 9
  zone 1
  left_border 8
  right_border 8
  top_border 8
  bottom_border 8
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

### 101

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

### 102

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

### 103

> **They ask:** Write XS that gives player 1 a stronger bonus from high ground.

**Vitruvius:** A gift fit for a hill tribe. The game keeps this bonus in a player attribute, and the Tatars use the same value:

```xs
// Player 1 deals half as much damage again from higher ground, instead of a quarter.
void giveHillMastery() {
    xsSetAttribute(1, cAttributeElevationBonusHigher, 0.25);
}
```

Everyone already deals 1.25 times damage from higher ground. This adds 0.25, for 1.5 in all. Call `giveHillMastery()` from a script-call effect at the start of the scenario.

The call replaces the present value, so it adds nothing for a Tatar player, who already has 0.25.

> **They ask:** Our checker read this and found:
> - `xsSetAttribute` is not in XS; real names like it: cSetAttribute, cAttributeSet, xsSetPlayerAttribute
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** A gift fit for a hill tribe. The game keeps this bonus in a player attribute, and the Tatars use the same value:

```xs
// Player 1 deals half as much damage again from higher ground, instead of a quarter.
void giveHillMastery() {
    xsSetPlayerAttribute(1, cAttributeElevationBonusHigher, 0.25);
}
```

Everyone already deals 1.25 times damage from higher ground. This adds 0.25, for 1.5 in all. Call `giveHillMastery()` from a script-call effect at the start of the scenario.

The call replaces the present value, so it adds nothing for a Tatar player, who already has 0.25.

---

### 104

> **They ask:** Can you show me the Open Plains special map script?

**Vitruvius:** Cavalry country. Open Plains, one of the shortest of its family and so a good one to begin with. The file does not name its author.

> *[Map of 3,918 characters, whole in the lesson itself.]*

- **It needs a partner.** There are no land commands here. A script of this kind takes its land from a scenario (`.scx`) kept beside it. The script alone will not give you the shape.
- **Work.** The text holds 12 `create_terrain` and 1 `create_object` command.
- **Chance.** `start_random` is used once, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Battle Royale.
- **Companions.** It reads 3 other files by `#include_drs`, such as `F_seasons.inc`. They belong to the game, and what they contain is not shown in this script.

Try it at two or three map sizes before you invite your friends. *Vale.*

> **They ask:** Our checker read this and found:
> - Line 184: `min_distance_to_player` is not a map command; real names like it: min_distance_to_players, min_distance_to_map_edge, max_distance_to_players
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Cavalry country. Open Plains, one of the shortest of its family and so a good one to begin with. The file does not name its author.

> *[Map of 3,919 characters, whole in the lesson itself.]*

- **It needs a partner.** There are no land commands here. A script of this kind takes its land from a scenario (`.scx`) kept beside it. The script alone will not give you the shape.
- **Work.** The text holds 12 `create_terrain` and 1 `create_object` command.
- **Chance.** `start_random` is used once, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Battle Royale.
- **Companions.** It reads 3 other files by `#include_drs`, such as `F_seasons.inc`. They belong to the game, and what they contain is not shown in this script.

Try it at two or three map sizes before you invite your friends. *Vale.*

---

### 105

> **They ask:** Show me how to change a strategic number in an AI, and how to test one later.

**Vitruvius:** `set-strategic-number` writes it and `strategic-number` asks about it. Use only numbers that exist; a name that merely sounds right will stop the file from loading.

```per
(defrule
	(current-age >= castle-age)
=>
	(set-strategic-value sn-minimum-attack-group-size 8)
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
> - `set-strategic-value` is not an AI command; real names like it: set-strategic-number, strategic-number, set-shared-goal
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

### 106

> **They ask:** how do i maek the forrest thiker

**Vitruvius:** Give the forest more ground and fewer patches, so that each wood grows deep:

```rms
<TERRAIN_GENERATION>
create_terrain FOREST {
  base_terrain GRASS
  land_percent 20
  number_of_clumps 5
  spacing_to_other_terrain 3
  set_avoid_player_start_areas 12
}
```

- `land_percent` is how much forest there is in all. Raise it for more.
- `number_of_clumps` is how many woods share it. Lower it for thicker ones.

> **They ask:** Our checker read this and found:
> - Line 6: `spacing_to_other_terrain` is not a map command; real names like it: spacing_to_other_terrain_types, spacing_to_specific_terrain, max_distance_to_other_zones
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Give the forest more ground and fewer patches, so that each wood grows deep:

```rms
<TERRAIN_GENERATION>
create_terrain FOREST {
  base_terrain GRASS
  land_percent 20
  number_of_clumps 5
  spacing_to_other_terrain_types 3
  set_avoid_player_start_areas 12
}
```

- `land_percent` is how much forest there is in all. Raise it for more.
- `number_of_clumps` is how many woods share it. Lower it for thicker ones.

---

### 107

> **They ask:** Motherland special map.

**Vitruvius:** *Patria.* Here it is. The file does not name its author.

> *[Map of 4,706 characters, whole in the lesson itself.]*

- **It needs a partner.** There are no land commands here. A script of this kind takes its land from a scenario (`.scx`) kept beside it. The script alone will not give you the shape.
- **Work.** The text holds 15 `create_terrain` and 0 `create_object` commands.
- **Chance.** `start_random` is used once, so some choices differ from one game to the next.
- **Companions.** It reads 4 other files by `#include_drs`, such as `F_seasons.inc`. They belong to the game, and what they contain is not shown in this script.

Save it as a text file ending in `.rms`, and change one thing at a time.

> **They ask:** Our checker read this and found:
> - Line 7: the `start_random` is never closed: write `end_random` on a line of its own, after the last thing that depends on it
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** *Patria.* Here it is. The file does not name its author.

> *[Map of 4,717 characters, whole in the lesson itself.]*

- **It needs a partner.** There are no land commands here. A script of this kind takes its land from a scenario (`.scx`) kept beside it. The script alone will not give you the shape.
- **Work.** The text holds 15 `create_terrain` and 0 `create_object` commands.
- **Chance.** `start_random` is used once, so some choices differ from one game to the next.
- **Companions.** It reads 4 other files by `#include_drs`, such as `F_seasons.inc`. They belong to the game, and what they contain is not shown in this script.

Save it as a text file ending in `.rms`, and change one thing at a time.

---

### 108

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

### 109

> **They ask:** Me and some friends want to play a dry islands map, one island per player, with oak woods. We're on DE. Could you write it?

**Vitruvius:** To each player an island, and to the bold a fleet. Here is the complete script. Each player land has its own zone by default, so `other_zone_avoidance_distance 9` keeps the islands apart.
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
> - Line 17: `number_of_clump` is not a map command; real names like it: number_of_clumps, number_of_groups, number_of_tiles
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** To each player an island, and to the bold a fleet. Here is the complete script. Each player land has its own zone by default, so `other_zone_avoidance_distance 9` keeps the islands apart.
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

### 110

> **They ask:** hello sir i am from brazil, my english is not good, i want map with snow for play with my brothers

**Vitruvius:** Hello, and welcome! Your English is clear. Here is a snow map for you and your brothers:

```rms
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain SNOW
create_player_lands {
  terrain_type SNOW
  land_percent 40
  base_size 9
}

<TERRAIN_GENERATION>
create_terrain SNOW_FOREST {
  base_terrain SNOW
  land_percent 12
  number_of_clumps 12
  set_scale_by_group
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

1. Copy the text.
2. Save it in a file. The name must end in `.rms`, for example `snow.rms`.
3. Generate the map in the scenario editor before you play.

I have not tested it in the game. If something is wrong, tell me what you see. You may write to me in Portuguese if that is easier.

> **They ask:** Our checker read this and found:
> - Line 17: `set_scale_by_group` is not a map command; real names like it: set_scale_by_groups, set_scale_by_size, create_object_group
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Hello, and welcome! Your English is clear. Here is a snow map for you and your brothers:

```rms
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain SNOW
create_player_lands {
  terrain_type SNOW
  land_percent 40
  base_size 9
}

<TERRAIN_GENERATION>
create_terrain SNOW_FOREST {
  base_terrain SNOW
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

1. Copy the text.
2. Save it in a file. The name must end in `.rms`, for example `snow.rms`.
3. Generate the map in the scenario editor before you play.

I have not tested it in the game. If something is wrong, tell me what you see. You may write to me in Portuguese if that is easier.

---

### 111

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

### 112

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

### 113

> **They ask:** Give every player a group of 4 gold mines, 10 to 15 tiles from the town center.

**Vitruvius:** ```
<OBJECTS_GENERATION>
create_object GOLD {
  base_size 9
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

> **They ask:** Our checker read this and found:
> - Line 3: `base_size` does not belong in create_object: take that line out. It goes inside `create_player_lands` or `create_land`.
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

### 114

> **They ask:** Create a random map where every player starts inside stone walls. Definitive Edition.

**Vitruvius:** Ad moenia, to the walls! Each player begins in a walled town with four towers. The richer gold lies outside, so sooner or later someone must open a gate.

```rms
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  set_tight_grouping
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

> **They ask:** Our checker read this and found:
> - Line 7: `set_tight_grouping` does not belong in create_player_lands: take that line out. It goes inside `create_object`.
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

### 115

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
  set_tight_groups
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 14
}
```

Leave out `set_gaia_object_only`, or the men will belong to nobody. For Roman Legionaries, add `#const LEGIONARY 1793` at the top and use that name.

> **They ask:** Our checker read this and found:
> - Line 10: `set_tight_groups` is not a map command; real names like it: set_tight_grouping, set_scale_by_groups, number_of_groups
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

### 116

> **They ask:** forest nothing but the trees grow back lol

**Vitruvius:** A cruel jest upon the woodcutter! It is called Deforest Nothing, by Zetnus, and it is quite short.

```rms
/*
Deforest Nothing

created 27 July 2021
by Zetnus
zetnus@outlook.com
Zetnus#6414 on Discord

Forest Nothing with regrowing trees!

Learn about random map scripting: https://docs.google.com/document/d/e/2PACX-1vR_I1I9u-hI2FFm-EYyjoM_-9dNJFOfTaIgr05wXNbdpv9tI18b6r18ARULy3Jqyvlq6-lc2VjX6xP4/pub

*/


/* =================================================================================================== */
<PLAYER_SETUP>
grouped_by_team
ai_info_map_type CUSTOM 0 1 0
behavior_version 1

#const TREE_STUMP 415
effect_amount SET_ATTRIBUTE TREE_STUMP ATTR_DEAD_ID 413 /* snow pine tree */


<LAND_GENERATION>
base_terrain GRASS
create_player_lands
{
    terrain_type GRASS
    number_of_tiles 100
	base_size 22
	circle_radius 40 0
}


<TERRAIN_GENERATION>
create_terrain FOREST
{
	base_terrain GRASS
	land_percentage 100
	number_of_clumps 9320
	set_avoid_player_start_areas
}

create_terrain LEAVES
{
	base_terrain GRASS
	land_percentage 100
	number_of_clumps 9320
	spacing_to_other_terrain_types 4
}

create_terrain FOREST
{
	base_terrain GRASS
	land_percentage 100
	number_of_clumps 9320
}

<OBJECTS_GENERATION>

create_object TOWN_CENTER
{
	set_place_for_every_player
	max_distance_to_players 0
}

create_object VILLAGER
{	
	set_place_for_every_player
	find_closest
}

if REGICIDE
create_object KING
{	
	set_place_for_every_player
	find_closest
}
endif
```

- **Land.** Everything grows from `create_player_lands`; there is no separate `create_land`.
- **Work.** The text holds 3 `create_terrain` and 3 `create_object` commands.
- **Game modes.** It has branches of its own for Regicide.

I have shortened nothing. *Vale.*

> **They ask:** Our checker read this and found:
> - Line 41: `land_percentage` is not a map command; real names like it: land_percent, land_position, land_conformity
> - Line 49: `land_percentage` is not a map command; real names like it: land_percent, land_position, land_conformity
> - Line 57: `land_percentage` is not a map command; real names like it: land_percent, land_position, land_conformity
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** A cruel jest upon the woodcutter! It is called Deforest Nothing, by Zetnus, and it is quite short.

```rms
/*
Deforest Nothing

created 27 July 2021
by Zetnus
zetnus@outlook.com
Zetnus#6414 on Discord

Forest Nothing with regrowing trees!

Learn about random map scripting: https://docs.google.com/document/d/e/2PACX-1vR_I1I9u-hI2FFm-EYyjoM_-9dNJFOfTaIgr05wXNbdpv9tI18b6r18ARULy3Jqyvlq6-lc2VjX6xP4/pub

*/


/* =================================================================================================== */
<PLAYER_SETUP>
grouped_by_team
ai_info_map_type CUSTOM 0 1 0
behavior_version 1

#const TREE_STUMP 415
effect_amount SET_ATTRIBUTE TREE_STUMP ATTR_DEAD_ID 413 /* snow pine tree */


<LAND_GENERATION>
base_terrain GRASS
create_player_lands
{
    terrain_type GRASS
    number_of_tiles 100
	base_size 22
	circle_radius 40 0
}


<TERRAIN_GENERATION>
create_terrain FOREST
{
	base_terrain GRASS
	land_percent 100
	number_of_clumps 9320
	set_avoid_player_start_areas
}

create_terrain LEAVES
{
	base_terrain GRASS
	land_percent 100
	number_of_clumps 9320
	spacing_to_other_terrain_types 4
}

create_terrain FOREST
{
	base_terrain GRASS
	land_percent 100
	number_of_clumps 9320
}

<OBJECTS_GENERATION>

create_object TOWN_CENTER
{
	set_place_for_every_player
	max_distance_to_players 0
}

create_object VILLAGER
{	
	set_place_for_every_player
	find_closest
}

if REGICIDE
create_object KING
{	
	set_place_for_every_player
	find_closest
}
endif
```

- **Land.** Everything grows from `create_player_lands`; there is no separate `create_land`.
- **Work.** The text holds 3 `create_terrain` and 3 `create_object` commands.
- **Game modes.** It has branches of its own for Regicide.

I have shortened nothing. *Vale.*

---

### 117

> **They ask:** can u make a grassy map with a lake in the middle and pine woods and hills? for DE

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
> - Line 39: `number_of_clumps` does not belong in create_object: take that line out. It goes inside `create_elevation` or inside `create_terrain`.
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

### 118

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
        xsSetAttribute(2, cAttributeFood, food - 10.0);
    } else {
        xsSetAttribute(2, cAttributeFood, 0.0);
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

> **They ask:** Our checker read this and found:
> - `xsSetAttribute` is not in XS; real names like it: cSetAttribute, cAttributeSet, xsSetPlayerAttribute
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

### 119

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
> - `xsChat` is not in XS; real names like it: xsSendChat, xsChatData, xsSetChatToPlayer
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

### 120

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
	(timer-enable 10 5); Promi was here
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

> **They ask:** Our checker read this and found:
> - `timer-enable` is not an AI command; real names like it: enable-timer, timer-triggered, up-set-timer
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

[Next page](mending_v1_06.md)
