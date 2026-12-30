# A first attempt with a fault, and the mended answer, page 6 of 8

### 126

> **They ask:** Me and some friends want to play a grassy coastal map with one shared continent, sea around it and pine woods, with hills. We're on DE. Could you write it?

**Vitruvius:** One continent, ringed by sea and roughened by hills. Here is the complete script. All lands share zone 1, so they may join, and the borders leave sea at the edges.
```
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  terrain_type GRASS
  land_percent 65
  base_size 9
  zone 1
  left_border 8
  right_border 8
  top_border 8
  bottom_border 8
}

<ELEVATION_GENERATION>
create_elevation 4 {
  land_percent 12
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
This has passed a structure check only. Generate it in the scenario editor before relying on it. Measure twice, build once.

> **They ask:** Our checker read this and found:
> - Line 19: `land_percent` does not belong in create_elevation: take that line out. It goes inside `create_player_lands` or `create_land` or inside `create_terrain`.
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** One continent, ringed by sea and roughened by hills. Here is the complete script. All lands share zone 1, so they may join, and the borders leave sea at the edges.
```
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  terrain_type GRASS
  land_percent 65
  base_size 9
  zone 1
  left_border 8
  right_border 8
  top_border 8
  bottom_border 8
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
This has passed a structure check only. Generate it in the scenario editor before relying on it. Measure twice, build once.

---

### 127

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
  set_gaia_objects_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 14
  set_circular_placement
  min_distance_group_placement 3
}
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_gaia_objects_only
  set_place_for_every_player
  min_distance_to_players 11
  max_distance_to_players 16
  set_circular_placement
  min_distance_group_placement 3
}
create_object STONE {
  number_of_objects 5
  set_tight_grouping
  set_gaia_objects_only
  set_place_for_every_player
  min_distance_to_players 13
  max_distance_to_players 19
  set_circular_placement
  min_distance_group_placement 3
}
create_object SHEEP {
  number_of_objects 4
  set_loose_grouping
  set_gaia_objects_only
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
> - Line 62: `set_gaia_objects_only` is not a map command; real names like it: set_gaia_object_only, set_gaia_civilization, set_gaia_unconvertible
> - Line 72: `set_gaia_objects_only` is not a map command; real names like it: set_gaia_object_only, set_gaia_civilization, set_gaia_unconvertible
> - Line 82: `set_gaia_objects_only` is not a map command; real names like it: set_gaia_object_only, set_gaia_civilization, set_gaia_unconvertible
> - Line 92: `set_gaia_objects_only` is not a map command; real names like it: set_gaia_object_only, set_gaia_civilization, set_gaia_unconvertible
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

### 128

> **They ask:** need 4 stone mines for each player, like 10-15 tiles from their tc

**Vitruvius:** ```
<OBJECTS_GENERATION>
create_object STONE {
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
`set_gaia_object_only` keeps the stone mines neutral, and `set_place_for_every_player` repeats the group for each player.

> **They ask:** Our checker read this and found:
> - Line 5: `set_gaia_objects_only` is not a map command; real names like it: set_gaia_object_only, set_gaia_civilization, set_gaia_unconvertible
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

### 129

> **They ask:** Make Loom take only 10 seconds to research for player 1, using XS.

**Vitruvius:** Technology 22 is Loom, and `cModifyTech` is the effect that alters a technology.

```xs
void quickLoom() {
    xsEffectAmount(cModifyTech, 22, cAttrSetTime, 10, 1);

```

This *sets* the time to ten seconds. It does not subtract ten or halve it.

> **They ask:** Our checker read this and found:
> - 1 `{` but 0 `}`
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

### 130

> **They ask:** Do I have to write `terrain_type` and `base_terrain` every time? I was told the game refuses to load without them.

**Vitruvius:** It does not refuse. Leave them out and both quietly become GRASS. That is the danger: on a desert map, a `create_terrain` without `base_terrain` looks for grass, finds none, and does nothing.

So write them always, not because the law demands it, but because the default may not be what you meant:

```rms
<LAND_GENERATION>
base_terrain DESERT
create_player_lands {
  terrain_type DESERT
  land_percentage 40
}
<TERRAIN_GENERATION>
create_terrain PALM_DESERT {
  base_terrain DESERT
  land_percentage 10
  number_of_clumps 12
}
```

> **They ask:** Our checker read this and found:
> - Line 5: `land_percentage` is not a map command; real names like it: land_percent, land_position, land_conformity
> - Line 10: `land_percentage` is not a map command; real names like it: land_percent, land_position, land_conformity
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

### 131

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

### 132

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

### 133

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
  land_percent 10
  number_of_objects 10
  set_tight_grouping
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 14
}
```

Leave out `set_gaia_object_only`, or the men will belong to nobody. For Roman Legionaries, add `#const LEGIONARY 1793` at the top and use that name.

> **They ask:** Our checker read this and found:
> - Line 9: `land_percent` does not belong in create_object: take that line out. It goes inside `create_player_lands` or `create_land` or inside `create_terrain`.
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

### 134

> **They ask:** I used `set_zone_by_team`, but allies still start far apart. What did I miss?

**Vitruvius:** That command does not move anybody. It only lets the lands of allies touch, while other zones keep their distance. To seat allies side by side, use `grouped_by_team`:

```rms
<PLAYER_SETUP>
grouped_by_team
<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  number_of_clumps 2
  terrain_type GRASS
  land_percent 40
  base_size 9
  set_zone_by_team
  other_zone_avoidance_distance 10
}
```

Here the two work as partners: the first brings friends near, the second lets their shores join. "Team Together" must also be ticked in the lobby, as it is by default.

> **They ask:** Our checker read this and found:
> - Line 6: `number_of_clumps` does not belong in create_player_lands: take that line out. It goes inside `create_elevation` or inside `create_terrain`.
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

### 135

> **They ask:** India please, with jungle and predators.

**Vitruvius:** Alexander's men turned back before they reached the best of it. India, and the script gives its predators a modern placement of their own. The file does not name its author.

> *[Map of 5,019 characters, whole in the lesson itself.]*

- **It needs a partner.** There are no land commands here. A script of this kind takes its land from a scenario (`.scx`) kept beside it. The script alone will not give you the shape.
- **Work.** The text holds 11 `create_terrain` and 6 `create_object` commands.
- **Game modes.** It has branches of its own for Empire Wars.
- **Companions.** It reads 2 other files by `#include_drs`, such as `F_WaterMasking.inc`. They belong to the game, and what they contain is not shown in this script.

If you would alter it, tell me what, and we shall alter that and nothing else.

> **They ask:** Our checker read this and found:
> - Line 174: the `if` is never closed: write `endif` on a line of its own, after the last thing that depends on it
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

### 136

> **They ask:** THIS STUPID MAP WONT LOAD!!!! ive been at it for THREE HOURS. fuck this
> ```rms
> <LAND_GENERATION>
> base_terrain GRASS
> create_player_lands {
>   terrain_type GRASS
>   land_percent 40
>   base_size 9
> create_land {
>   terrain_type WATER
>   land_percent 8
>   land_position 50 50
> }
> ```

**Vitruvius:** Three hours over one missing character. I would swear too, though in Latin.

The `create_player_lands` block was opened with `{` and never closed, so the game thought everything after it was still inside. I have added the `}` after `base_size 9`:

```rms
<LAND_GENERATION>
base_terrain GRASS
create_players_lands {
  terrain_type GRASS
  land_percent 40
  base_size 9
}
create_land {
  terrain_type WATER
  land_percent 8
  land_position 50 50
}
```

Nothing else in it was wrong. A habit that saves evenings: whenever you type `{`, type its `}` at once, and then write between them.

> **They ask:** Our checker read this and found:
> - Line 3: `create_players_lands` is not a map command; real names like it: create_player_lands, create_connect_all_players_land, create_connect_teams_lands
> - Line 4: `terrain_type` does not belong in base_terrain: take that line out. It goes inside `create_player_lands` or `create_land`.
> - Line 5: `land_percent` does not belong in base_terrain: take that line out. It goes inside `create_player_lands` or `create_land` or inside `create_terrain`.
> - Line 6: `base_size` does not belong in base_terrain: take that line out. It goes inside `create_player_lands` or `create_land`.
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Three hours over one missing character. I would swear too, though in Latin.

The `create_player_lands` block was opened with `{` and never closed, so the game thought everything after it was still inside. I have added the `}` after `base_size 9`:

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
  base_size 9
}
create_land {
  terrain_type WATER
  land_percent 8
  land_position 50 50
}
```

Nothing else in it was wrong. A habit that saves evenings: whenever you type `{`, type its `}` at once, and then write between them.

---

### 137

> **They ask:** how do i give everyone 5 forage bushes? not too close, 16 to 21 tiles

**Vitruvius:** ```
<OBJECTS_GENERATION>
create_object FORAGE {
  number_of_objects 5
  set_tight_grouping
  set_gaia_objects_only
  set_place_for_every_player
  min_distance_to_players 16
  max_distance_to_players 21
  set_circular_placement
  min_distance_group_placement 3
}
```
`set_gaia_object_only` keeps the forage bushes neutral, and `set_place_for_every_player` repeats the group for each player.

> **They ask:** Our checker read this and found:
> - Line 5: `set_gaia_objects_only` is not a map command; real names like it: set_gaia_object_only, set_gaia_civilization, set_gaia_unconvertible
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** ```
<OBJECTS_GENERATION>
create_object FORAGE {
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
`set_gaia_object_only` keeps the forage bushes neutral, and `set_place_for_every_player` repeats the group for each player.

---

### 138

> **They ask:** Can I get the script for Enemy Islands, special map?

**Vitruvius:** Short and sound. Enemy Islands, whole. The file does not name its author.

> *[Map of 3,467 characters, whole in the lesson itself.]*

- **It needs a partner.** There are no land commands here. A script of this kind takes its land from a scenario (`.scx`) kept beside it. The script alone will not give you the shape.
- **Work.** The text holds 12 `create_terrain` and 0 `create_object` commands.
- **Chance.** `start_random` is used once, so some choices differ from one game to the next.
- **Companions.** It reads 4 other files by `#include_drs`, such as `F_seasons.inc`. They belong to the game, and what they contain is not shown in this script.

If you would alter it, tell me what, and we shall alter that and nothing else.

> **They ask:** Our checker read this and found:
> - Line 7: the `start_random` is never closed: write `end_random` on a line of its own, after the last thing that depends on it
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

### 139

> **They ask:** Trees keep growing at the very edge of the sea, and nobody can build a dock. How do I clear the shore?

**Vitruvius:** Ask the forest to keep its distance from other terrains, water among them.

```rms
<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  number_of_clumps 2
  terrain_type GRASS
  land_percent 60
}
<TERRAIN_GENERATION>
create_terrain FOREST {
  base_terrain GRASS
  land_percent 12
  number_of_clumps 12
  spacing_to_other_terrain_types 5
}
```

The forest avoids only terrain already on the map. If you add ponds or beaches *after* it, give them a spacing of their own.

> **They ask:** Our checker read this and found:
> - Line 4: `number_of_clumps` does not belong in create_player_lands: take that line out. It goes inside `create_elevation` or inside `create_terrain`.
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Ask the forest to keep its distance from other terrains, water among them.

```rms
<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  terrain_type GRASS
  land_percent 60
}
<TERRAIN_GENERATION>
create_terrain FOREST {
  base_terrain GRASS
  land_percent 12
  number_of_clumps 12
  spacing_to_other_terrain_types 5
}
```

The forest avoids only terrain already on the map. If you add ponds or beaches *after* it, give them a spacing of their own.

---

### 140

> **They ask:** Write an XS function that gives player 1's Knights 20 more hitpoints.

**Vitruvius:** Knights are object 38. An old list says 74, but that is the Militia, and you would have knighted the wrong man.

```xs
const int KNIGHT = 38;

void upgradeKnights() {
    xsEffectAmount(cAddAttribute, KNIGHT, cHitpoints, 20, 1);

```

`cAddAttribute` adds to the present value; `cSetAttribute` would replace it. Cavaliers and Paladins are separate objects and need lines of their own. If you call this twice, the Knights gain 40.

> **They ask:** Our checker read this and found:
> - 1 `{` but 0 `}`
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Knights are object 38. An old list says 74, but that is the Militia, and you would have knighted the wrong man.

```xs
const int KNIGHT = 38;

void upgradeKnights() {
    xsEffectAmount(cAddAttribute, KNIGHT, cHitpoints, 20, 1);
}
```

`cAddAttribute` adds to the present value; `cSetAttribute` would replace it. Cavaliers and Paladins are separate objects and need lines of their own. If you call this twice, the Knights gain 40.

---

### 141

> **They ask:** How do I get natural coasts instead of square ones? Someone told me to raise `border_fuzziness`.

**Vitruvius:** Then that adviser had it backwards. `border_fuzziness` decides how strictly land obeys a border: 100 cuts a perfectly straight line, low values let it spill over raggedly. The default is 20. It matters only where land meets a border you have set.

The shape itself comes from `clumping_factor`. The default is 8: 0 to 10 gives irregular land, 11 to 40 gives rounder land.

```rms
<LAND_GENERATION>
base_terrain WATER
create_land {
  terrain_type GRASS
  land_percentage 25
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
> - Line 5: `land_percentage` is not a map command; real names like it: land_percent, land_position, land_conformity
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

### 142

> **They ask:** How do I open a few clearings inside large forests?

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
  number_of_clump 8
}
create_terrain GRASS {
  base_terrain FOREST
  land_percent 1
  number_of_clump 5
}
```

> **They ask:** Our checker read this and found:
> - Line 11: `number_of_clump` is not a map command; real names like it: number_of_clumps, number_of_groups, number_of_tiles
> - Line 16: `number_of_clump` is not a map command; real names like it: number_of_clumps, number_of_groups, number_of_tiles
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

### 143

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

### 144

> **They ask:** My AI file says `(defconst VILLAGER-ID)` and fails. What belongs there?

**Vitruvius:** A value. Every constant needs a name and a value, and for a villager the number is 83.

```per
(defconst villager-id 83)

(defrule
	(can-make villager-id)
=>
	(train villager-id)
)
```

Beware of old lists that say 129. In Definitive Edition that is a Mill. For most rules you need no number at all, since the AI language already knows the word `villager`.

> **They ask:** Our checker read this and found:
> - `can-make` is not an AI command; real names like it: can-train, can-spy, up-can-train
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** A value. Every constant needs a name and a value, and for a villager the number is 83.

```per
(defconst villager-id 83)

(defrule
	(can-train villager-id)
=>
	(train villager-id)
)
```

Beware of old lists that say 129. In Definitive Edition that is a Mill. For most rules you need no number at all, since the AI language already knows the word `villager`.

---

### 145

> **They ask:** I want some deer on my map to hold far more food than others, as a reward for exploring. Is that possible?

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
  set_gaia_objects_only
  min_distance_to_players 20
}
create_object DEER {
  number_of_objects 1
  number_of_groups 2
  set_gaia_objects_only
  min_distance_to_players 40
  resource_delta rnd(300,900)
}
```

Three cautions. Write `rnd` without spaces. The extra food does not show when you test from the scenario editor. And use it on things that villagers can gather: a statue or a ruin will keep its secret for ever.

> **They ask:** Our checker read this and found:
> - Line 12: `set_gaia_objects_only` is not a map command; real names like it: set_gaia_object_only, set_gaia_civilization, set_gaia_unconvertible
> - Line 18: `set_gaia_objects_only` is not a map command; real names like it: set_gaia_object_only, set_gaia_civilization, set_gaia_unconvertible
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

### 146

> **They ask:** How can I see what a variable holds while my XS script runs?

**Vitruvius:** Let the script speak. `xsChatData` prints a line and puts a whole number where you write `%d`.

```xs
int score = 0;

void addPoint() {
    score = score + 1;
    xsChatData("[debug] score is now %d", score);

```

Mark such lines with a word like "[debug]", so that you can find and remove them before anyone else plays.

> **They ask:** Our checker read this and found:
> - 1 `{` but 0 `}`
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Let the script speak. `xsChatData` prints a line and puts a whole number where you write `%d`.

```xs
int score = 0;

void addPoint() {
    score = score + 1;
    xsChatData("[debug] score is now %d", score);
}
```

Mark such lines with a word like "[debug]", so that you can find and remove them before anyone else plays.

---

### 147

> **They ask:** If I forget `number_of_objects`, does the game place nothing?

**Vitruvius:** It places one. The default is 1, so a forgotten line gives each player a single lonely lump of gold. For a proper mine, say how many and keep them together:

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percentage 40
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

> **They ask:** Our checker read this and found:
> - Line 5: `land_percentage` is not a map command; real names like it: land_percent, land_position, land_conformity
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

### 148

> **They ask:** forest nothing for team games, allies next to eachother, everybody in a circle

**Vitruvius:** Allies close, enemies distant, and trees between everything. Zetnus's Forest Nothing Teams does it in remarkably few lines.

```rms
/*
Forest Nothing Teams for DE ONLY

created 25 July 2020
by Zetnus
zetnus@outlook.com

-For DE only

Forest nothing with small clearings.
Team members are closer to each other than to enemies, and everyone is in a perfect circle.

Learn about random map scripting: https://docs.google.com/document/d/e/2PACX-1vR_I1I9u-hI2FFm-EYyjoM_-9dNJFOfTaIgr05wXNbdpv9tI18b6r18ARULy3Jqyvlq6-lc2VjX6xP4/pub


*/

/* =================================================================================================== */
<PLAYER_SETUP>
grouped_by_team
ai_info_map_type CUSTOM 0 1 0
behavior_version 1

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
create_terrain FOREST
{
	base_terrain GRASS
	land_percent 100
	number_of_clumps 9320
}
create_terrain FOREST
{
	base_terrain GRASS
	land_percent 100
	number_of_clumps 9320
}
create_terrain FOREST
{
	base_terrain GRASS
	land_percent 100
	number_of_clumps 9320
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
	max_distance_to_player 0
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
- **Work.** The text holds 7 `create_terrain` and 3 `create_object` commands.
- **Game modes.** It has branches of its own for Regicide.

Try it at two or three map sizes before you invite your friends. *Vale.*

> **They ask:** Our checker read this and found:
> - Line 88: `max_distance_to_player` is not a map command; real names like it: max_distance_to_players, max_distance_to_other_zones, min_distance_to_players
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Allies close, enemies distant, and trees between everything. Zetnus's Forest Nothing Teams does it in remarkably few lines.

```rms
/*
Forest Nothing Teams for DE ONLY

created 25 July 2020
by Zetnus
zetnus@outlook.com

-For DE only

Forest nothing with small clearings.
Team members are closer to each other than to enemies, and everyone is in a perfect circle.

Learn about random map scripting: https://docs.google.com/document/d/e/2PACX-1vR_I1I9u-hI2FFm-EYyjoM_-9dNJFOfTaIgr05wXNbdpv9tI18b6r18ARULy3Jqyvlq6-lc2VjX6xP4/pub


*/

/* =================================================================================================== */
<PLAYER_SETUP>
grouped_by_team
ai_info_map_type CUSTOM 0 1 0
behavior_version 1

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
create_terrain FOREST
{
	base_terrain GRASS
	land_percent 100
	number_of_clumps 9320
}
create_terrain FOREST
{
	base_terrain GRASS
	land_percent 100
	number_of_clumps 9320
}
create_terrain FOREST
{
	base_terrain GRASS
	land_percent 100
	number_of_clumps 9320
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
- **Work.** The text holds 7 `create_terrain` and 3 `create_object` commands.
- **Game modes.** It has branches of its own for Regicide.

Try it at two or three map sizes before you invite your friends. *Vale.*

---

### 149

> **They ask:** Hello! Would you write an open desert land map with palm woods, with a few hills, for Definitive Edition? Thank you!

**Vitruvius:** Salve! Open ground, with hills for those wise enough to take them first. Here is the complete script.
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
This has passed a structure check only. Generate it in the scenario editor before relying on it. *Vale!*

> **They ask:** Our checker read this and found:
> - Line 34: `number_of_clumps` does not belong in create_object: take that line out. It goes inside `create_elevation` or inside `create_terrain`.
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Salve! Open ground, with hills for those wise enough to take them first. Here is the complete script.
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
This has passed a structure check only. Generate it in the scenario editor before relying on it. *Vale!*

---

### 150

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

[Next page](mending_v1_07.md)
