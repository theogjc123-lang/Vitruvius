# A first attempt with a fault, and the mended answer, page 8 of 8

### 174

> **They ask:** Make me a map where everyone fights over one hill in the middle. Definitive Edition.

**Vitruvius:** Salve! Then let the ground itself pick the quarrel. One raised land stands at the centre, with extra gold on top, and whoever holds it strikes downward at 1.25 times damage.

```rms
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 30
  base_size 9
  circle_radius 38
}
/* The prize: one raised land in the centre, on ground of its own. */
create_land {
  terrain_type DIRT
  land_position 50 50
  base_size 6
  number_of_tiles 160
  base_elevation 4
}

<ELEVATION_GENERATION>

<TERRAIN_GENERATION>
create_terrain FOREST {
  base_terrain GRASS
  land_percent 8
  number_of_clumps 12
  set_scale_by_groups
  spacing_to_other_terrain 5
  set_avoid_player_start_areas 11
}

<OBJECTS_GENERATION>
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
  min_distance_to_players 8
  max_distance_to_players 9
}
create_object FORAGE {
  number_of_objects 6
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 13
}
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 16
}
create_object STONE {
  number_of_objects 5
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 18
}
/* Extra gold only on the hill, found by its terrain. */
create_object GOLD {
  number_of_objects 5
  number_of_groups 2
  set_tight_grouping
  set_gaia_object_only
  terrain_to_place_on DIRT
}
```

**How it works:** `base_elevation 4` raises the central land, and the slope forms around it. The section `<ELEVATION_GENERATION>` must be present, even though it is empty. The hill has a terrain of its own, `DIRT`, so the extra gold can find it.

This has passed a structure check only. Generate it in the scenario editor, and look at the slope before you invite your legions up it.

> **They ask:** Our checker read this and found:
> - Line 29: `spacing_to_other_terrain` is not a map command; real names like it: spacing_to_other_terrain_types, spacing_to_specific_terrain, max_distance_to_other_zones
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Salve! Then let the ground itself pick the quarrel. One raised land stands at the centre, with extra gold on top, and whoever holds it strikes downward at 1.25 times damage.

```rms
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 30
  base_size 9
  circle_radius 38
}
/* The prize: one raised land in the centre, on ground of its own. */
create_land {
  terrain_type DIRT
  land_position 50 50
  base_size 6
  number_of_tiles 160
  base_elevation 4
}

<ELEVATION_GENERATION>

<TERRAIN_GENERATION>
create_terrain FOREST {
  base_terrain GRASS
  land_percent 8
  number_of_clumps 12
  set_scale_by_groups
  spacing_to_other_terrain_types 5
  set_avoid_player_start_areas 11
}

<OBJECTS_GENERATION>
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
  min_distance_to_players 8
  max_distance_to_players 9
}
create_object FORAGE {
  number_of_objects 6
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 13
}
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 16
}
create_object STONE {
  number_of_objects 5
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 18
}
/* Extra gold only on the hill, found by its terrain. */
create_object GOLD {
  number_of_objects 5
  number_of_groups 2
  set_tight_grouping
  set_gaia_object_only
  terrain_to_place_on DIRT
}
```

**How it works:** `base_elevation 4` raises the central land, and the slope forms around it. The section `<ELEVATION_GENERATION>` must be present, even though it is empty. The hill has a terrain of its own, `DIRT`, so the extra gold can find it.

This has passed a structure check only. Generate it in the scenario editor, and look at the slope before you invite your legions up it.

---

### 175

> **They ask:** Write the RMS for 7 forage bushes per player between 16 and 21 tiles away.

**Vitruvius:** ```
<OBJECTS_GENERATION>
create_object FORAGE {
  number_of_clumps 4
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
`set_gaia_object_only` keeps the forage bushes neutral, and `set_place_for_every_player` repeats the group for each player.

> **They ask:** Our checker read this and found:
> - Line 3: `number_of_clumps` does not belong in create_object: take that line out. It goes inside `create_elevation` or inside `create_terrain`.
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** ```
<OBJECTS_GENERATION>
create_object FORAGE {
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
`set_gaia_object_only` keeps the forage bushes neutral, and `set_place_for_every_player` repeats the group for each player.

---

### 176

> **They ask:** Trees keep growing at the very edge of the sea, and nobody can build a dock. How do I clear the shore?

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
  number_of_objects 4
  base_terrain GRASS
  land_percent 12
  number_of_clumps 12
  spacing_to_other_terrain_types 5
}
```

The forest avoids only terrain already on the map. If you add ponds or beaches *after* it, give them a spacing of their own.

> **They ask:** Our checker read this and found:
> - Line 9: `number_of_objects` does not belong in create_terrain: take that line out. It goes inside `create_object`.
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

### 177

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

### 178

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

### 179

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
> - Line 39: the `if` is never closed: write `endif` on a line of its own, after the last thing that depends on it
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

### 180

> **They ask:** How do I make monuments bring player 1 more gold?

**Vitruvius:** By raising one of that player's resources with `xsEffectAmount`.

```xs
void richerMonuments() {
    xsEffect(cModResource, cAttributeMonumentGoldTrickle, cAttributeAdd, 0.5, 1);
}
```

The five values are: the kind of effect, the resource, add or set, the amount, and the player. There are sister resources for food, wood and stone. I have no source for how much gold 0.5 yields in a minute, so measure it in a test game before you promise anyone riches.

> **They ask:** Our checker read this and found:
> - `xsEffect` is not in XS; real names like it: xsEffectAmount, cAttrSetEffect, cSelectionEffect
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** By raising one of that player's resources with `xsEffectAmount`.

```xs
void richerMonuments() {
    xsEffectAmount(cModResource, cAttributeMonumentGoldTrickle, cAttributeAdd, 0.5, 1);
}
```

The five values are: the kind of effect, the resource, add or set, the amount, and the player. There are sister resources for food, wood and stone. I have no source for how much gold 0.5 yields in a minute, so measure it in a test game before you promise anyone riches.

---

### 181

> **They ask:** I set `terrain_cost WATER 25` and no bridge appears. Is 25 above some limit?

**Vitruvius:** No, 25 is allowed; the guide gives a limit above four billion. A high cost makes a path take the long way round, but does not forbid it. Only **0**, or less, forbids it altogether.

The usual culprit is that the path exists but changes nothing, because the sea beneath it was never named. Name every kind of water on your map:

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
> - Line 5: `land_percentage` is not a map command; real names like it: land_percent, land_position, land_conformity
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

### 182

> **They ask:** My forests look right on a small map, but on the largest they become a few enormous blots. Why?

**Vitruvius:** `land_percent` already grows with the map, but `number_of_clumps` does not. The same twenty clumps must share far more forest, so each becomes a monster. Let the number of clumps grow too:

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<TERRAIN_GENERATION>
create_terrain FOREST {
  set_place_for_every_player
  base_terrain GRASS
  land_percent 10
  number_of_clumps 12
  set_scale_by_groups
  set_avoid_player_start_areas
}
```

The number you write is for a map of 100 by 100 tiles, so choose it a little lower than before.

> **They ask:** Our checker read this and found:
> - Line 9: `set_place_for_every_player` does not belong in create_terrain: take that line out. It goes inside `create_object`.
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** `land_percent` already grows with the map, but `number_of_clumps` does not. The same twenty clumps must share far more forest, so each becomes a monster. Let the number of clumps grow too:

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
  land_percent 10
  number_of_clumps 12
  set_scale_by_groups
  set_avoid_player_start_areas
}
```

The number you write is for a map of 100 by 100 tiles, so choose it a little lower than before.

---

### 183

> **They ask:** be honest. is this good
> ```rms
> <TERRAIN_GENERATION>
> create_terrain FOREST {
>   base_terrain GRASS
>   land_percent 60
>   number_of_clumps 3
> }
> ```

**Vitruvius:** Honestly? It is sound in grammar and harsh to live in. Three things:

1. **Sixty percent forest in three patches** buries most of the map. That can be a style, but then it should be chosen, not stumbled into.
2. **Nothing keeps the trees off the towns.** You want `set_avoid_player_start_areas`.
3. **I see no gold or stone.** Perhaps they are in a part you did not paste.

A gentler version, with the mines:

```rms
<TERRAIN_GENERATION>
create_terrain FOREST {
  base_terrain GRASS
  land_percent 15
  number_of_clumps 14
  set_scale_by_groups
  spacing_to_other_terrain_types 4
  set_avoid_player_start_areas 11
}

<OBJECTS_GENERATION>
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_player 11
  max_distance_to_players 16
}
create_object STONE {
  number_of_objects 5
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_player 13
  max_distance_to_players 19
}
```

What you did well: the block is complete, and the forest is correctly told which ground to grow on. That is more than most first attempts manage.

> **They ask:** Our checker read this and found:
> - Line 17: `min_distance_to_player` is not a map command; real names like it: min_distance_to_players, min_distance_to_map_edge, max_distance_to_players
> - Line 25: `min_distance_to_player` is not a map command; real names like it: min_distance_to_players, min_distance_to_map_edge, max_distance_to_players
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Honestly? It is sound in grammar and harsh to live in. Three things:

1. **Sixty percent forest in three patches** buries most of the map. That can be a style, but then it should be chosen, not stumbled into.
2. **Nothing keeps the trees off the towns.** You want `set_avoid_player_start_areas`.
3. **I see no gold or stone.** Perhaps they are in a part you did not paste.

A gentler version, with the mines:

```rms
<TERRAIN_GENERATION>
create_terrain FOREST {
  base_terrain GRASS
  land_percent 15
  number_of_clumps 14
  set_scale_by_groups
  spacing_to_other_terrain_types 4
  set_avoid_player_start_areas 11
}

<OBJECTS_GENERATION>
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
```

What you did well: the block is complete, and the forest is correctly told which ground to grow on. That is more than most first attempts manage.

---

### 184

> **They ask:** how do i give everyone 5 gold mines? not too close, 16 to 21 tiles

**Vitruvius:** ```
<OBJECTS_GENERATION>
create_object GOLD {
  number_of_objects 5
  set_tight_grouping
  set_gaia_object_only
  set_place_for_each_player
  min_distance_to_players 16
  max_distance_to_players 21
  set_circular_placement
  min_distance_group_placement 3
}
```
`set_gaia_object_only` keeps the gold mines neutral, and `set_place_for_every_player` repeats the group for each player.

> **They ask:** Our checker read this and found:
> - Line 6: `set_place_for_each_player` is not a map command; real names like it: set_place_for_every_player, set_scaling_to_player_number, create_player_lands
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

### 185

> **They ask:** I want a one-against-one map where neither player can blame the gold. How close can a random map come?

**Vitruvius:** Very close in distance, though not a perfect mirror. Give both players the same objects on the same ring:

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<OBJECTS_GENERATION>
create_object TOWN_CENTER {
  set_place_for_every_player
  max_distance_to_players 0
}
create_object GOLD {
  number_of_objects 7
  set_tight_groups
  set_gaia_object_only
  set_place_for_every_player
  set_circular_placement
  min_distance_to_players 12
  max_distance_to_players 12
}
```

`set_circular_placement` measures a true circle; without it the distance is a square, and gold in a corner lies farther away. The direction is still left to chance: one player may find gold behind the town, the other in front. If you want every stone mirrored, place each piece at a fixed `land_position`.

> **They ask:** Our checker read this and found:
> - Line 14: `set_tight_groups` is not a map command; real names like it: set_tight_grouping, set_scale_by_groups, number_of_groups
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Very close in distance, though not a perfect mirror. Give both players the same objects on the same ring:

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<OBJECTS_GENERATION>
create_object TOWN_CENTER {
  set_place_for_every_player
  max_distance_to_players 0
}
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  set_circular_placement
  min_distance_to_players 12
  max_distance_to_players 12
}
```

`set_circular_placement` measures a true circle; without it the distance is a square, and gold in a corner lies farther away. The direction is still left to chance: one player may find gold behind the town, the other in front. If you want every stone mirrored, place each piece at a fixed `land_position`.

---

### 186

> **They ask:** Give every player a group of 7 forage bushes, 10 to 15 tiles from the town center.

**Vitruvius:** ```
<OBJECTS_GENERATION>
create_object FORAGE {
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_player 10
  max_distance_to_players 15
  set_circular_placement
  min_distance_group_placement 3
}
```
`set_gaia_object_only` keeps the forage bushes neutral, and `set_place_for_every_player` repeats the group for each player.

> **They ask:** Our checker read this and found:
> - Line 7: `min_distance_to_player` is not a map command; real names like it: min_distance_to_players, min_distance_to_map_edge, max_distance_to_players
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** ```
<OBJECTS_GENERATION>
create_object FORAGE {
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
`set_gaia_object_only` keeps the forage bushes neutral, and `set_place_for_every_player` repeats the group for each player.

---

### 187

> **They ask:** How do I make my AI's villagers fight back while the town is attacked, and go back to work afterwards?

**Vitruvius:** Raise `sn-allow-civilian-defense` to 3 while there is danger, and return it to its usual 1 when there is none. At 3, villagers defend against all weak units except warships.

```per
(defrule
	(town-under-attack)
=>
	(set-strategic-value sn-allow-civilian-defense 3)
)

(defrule
	(not (town-under-attack))
=>
	(set-strategic-value sn-allow-civilian-defense 1)
)
```

The second rule is the one people forget. Without it, a single raid turns farmers into soldiers for the rest of the game.

> **They ask:** Our checker read this and found:
> - `set-strategic-value` is not an AI command; real names like it: set-strategic-number, strategic-number, set-shared-goal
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

### 188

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

[Back to the list](README.md)
