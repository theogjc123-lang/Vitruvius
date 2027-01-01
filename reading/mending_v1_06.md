# A first attempt with a fault, and the mended answer, page 6 of 8

### 121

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

### 122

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

### 123

> **They ask:** garrison ai? like they stay in the castle area but notice you from a bit further than normal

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

```

- **Size.** 2 rules.

Move the 20 up or down by five and try it. That one number is the whole character of the garrison.

> **They ask:** Our checker read this and found:
> - 29 opening brackets but 28 closing ones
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

### 124

> **They ask:** Write an XS rule that announces, once, when player 1 reaches the Castle Age.

**Vitruvius:** Let a sentry look every few seconds, then go off duty when the news is delivered.

```xs
rule castleAgeWatch
    active
    minInterval 5
    maxInterval 5
{
    if (xsPlayerAttribute(1, cAttributeCurrentAge) >= cCastleAge) {
        xsChatData("Player %d has reached the Castle Age.", 1);
        xsDisableThis();
    }
}
```

The function is `xsPlayerAttribute`. There is no `xsGetPlayerAttribute`, natural as the name sounds.

> **They ask:** Our checker read this and found:
> - `xsDisableThis` is not in XS; real names like it: xsDisableSelf, cDisableTech, xsDisableRule
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Let a sentry look every few seconds, then go off duty when the news is delivered.

```xs
rule castleAgeWatch
    active
    minInterval 5
    maxInterval 5
{
    if (xsPlayerAttribute(1, cAttributeCurrentAge) >= cCastleAge) {
        xsChatData("Player %d has reached the Castle Age.", 1);
        xsDisableSelf();
    }
}
```

The function is `xsPlayerAttribute`. There is no `xsGetPlayerAttribute`, natural as the name sounds.

---

### 125

> **They ask:** Write the RMS for 4 forage bushes per player between 16 and 21 tiles away.

**Vitruvius:** ```
<OBJECTS_GENERATION>
create_object FORAGE {
  number_of_clumps 4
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
`set_gaia_object_only` keeps the forage bushes neutral, and `set_place_for_every_player` repeats the group for each player.

> **They ask:** Our checker read this and found:
> - Line 3: `number_of_clumps` does not belong in create_object: take that line out. It goes inside `create_elevation` or inside `create_terrain`.
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** ```
<OBJECTS_GENERATION>
create_object FORAGE {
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
`set_gaia_object_only` keeps the forage bushes neutral, and `set_place_for_every_player` repeats the group for each player.

---

### 126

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

### 127

> **They ask:** Make me the land for a map of many small islands, with one for each player.

**Vitruvius:** Each `create_land` makes one piece, so for several islands write several. A distance between zones keeps them from growing together.

```rms
<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  number_of_clumps 2
  terrain_type GRASS
  land_percent 25
  base_size 8
  other_zone_avoidance_distance 6
}
create_land {
  terrain_type GRASS
  land_percent 3
  land_position 50 50
  base_size 3
  zone 20
  other_zone_avoidance_distance 6
}
create_land {
  terrain_type GRASS
  land_percent 2
  base_size 3
  zone 21
  other_zone_avoidance_distance 6
}
```

Repeat the last piece with a new `zone` for each further island. `number_of_clumps` will not help here; it belongs to terrains.

> **They ask:** Our checker read this and found:
> - Line 4: `number_of_clumps` does not belong in create_player_lands: take that line out. It goes inside `create_elevation` or inside `create_terrain`.
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Each `create_land` makes one piece, so for several islands write several. A distance between zones keeps them from growing together.

```rms
<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  terrain_type GRASS
  land_percent 25
  base_size 8
  other_zone_avoidance_distance 6
}
create_land {
  terrain_type GRASS
  land_percent 3
  land_position 50 50
  base_size 3
  zone 20
  other_zone_avoidance_distance 6
}
create_land {
  terrain_type GRASS
  land_percent 2
  base_size 3
  zone 21
  other_zone_avoidance_distance 6
}
```

Repeat the last piece with a new `zone` for each further island. `number_of_clumps` will not help here; it belongs to terrains.

---

### 128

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

### 129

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

### 130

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

### 131

> **They ask:** put 100 wolves right next to every town center

**Vitruvius:** I can, and your guests will be eaten before they have built a house. May I offer a hundred wolves for the whole map instead, none nearer than thirty tiles to a town? Then the danger is in the leaving, which is much more interesting:

```rms
<OBJECTS_GENERATION>
create_object WOLF {
  number_of_objects 100
  set_gaia_objects_only
  min_distance_to_players 30
}
```

If you truly want them at the gate, change `30` to `10`, and add the lines `max_distance_to_players 14` and `set_place_for_every_player`. Each player then gets a pack of their own. It is your map, and they are your friends, for the present.

> **They ask:** Our checker read this and found:
> - Line 4: `set_gaia_objects_only` is not a map command; real names like it: set_gaia_object_only, set_gaia_civilization, set_gaia_unconvertible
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

### 132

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

### 133

> **They ask:** need 4 stone mines for each player, like 10-15 tiles from their tc

**Vitruvius:** ```
<OBJECTS_GENERATION>
create_object STONE {
  number_of_objects 4
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_player 15
  set_circular_placement
  min_distance_group_placement 3
}
```
`set_gaia_object_only` keeps the stone mines neutral, and `set_place_for_every_player` repeats the group for each player.

> **They ask:** Our checker read this and found:
> - Line 8: `max_distance_to_player` is not a map command; real names like it: max_distance_to_players, max_distance_to_other_zones, min_distance_to_players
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

### 134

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

### 135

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

### 136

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

### 137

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

### 138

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

### 139

> **They ask:** I used `set_zone_by_team`, but allies still start far apart. What did I miss?

**Vitruvius:** That command does not move anybody. It only lets the lands of allies touch, while other zones keep their distance. To seat allies side by side, use `grouped_by_team`:

```rms
<PLAYER_SETUP>
grouped_by_team
<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  set_tight_grouping
  terrain_type GRASS
  land_percent 40
  base_size 9
  set_zone_by_team
  other_zone_avoidance_distance 10
}
```

Here the two work as partners: the first brings friends near, the second lets their shores join. "Team Together" must also be ticked in the lobby, as it is by default.

> **They ask:** Our checker read this and found:
> - Line 6: `set_tight_grouping` does not belong in create_player_lands: take that line out. It goes inside `create_object`.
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

### 140

> **They ask:** I want to see how a special map with a front line is written.

**Vitruvius:** Nearly all of it is paint and planting, for the ground is already drawn in its scenario. Front Line. The file does not name its author.

> *[Map of 3,728 characters, whole in the lesson itself.]*

- **It needs a partner.** There are no land commands here. A script of this kind takes its land from a scenario (`.scx`) kept beside it. The script alone will not give you the shape.
- **Work.** The text holds 14 `create_terrain` and 0 `create_object` commands.
- **Chance.** `start_random` is used once, so some choices differ from one game to the next.
- **Companions.** It reads 2 other files by `#include_drs`, such as `F_seasons.inc`. They belong to the game, and what they contain is not shown in this script.

Try it at two or three map sizes before you invite your friends. *Vale.*

> **They ask:** Our checker read this and found:
> - Line 5: the `start_random` is never closed: write `end_random` on a line of its own, after the last thing that depends on it
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Nearly all of it is paint and planting, for the ground is already drawn in its scenario. Front Line. The file does not name its author.

> *[Map of 3,739 characters, whole in the lesson itself.]*

- **It needs a partner.** There are no land commands here. A script of this kind takes its land from a scenario (`.scx`) kept beside it. The script alone will not give you the shape.
- **Work.** The text holds 14 `create_terrain` and 0 `create_object` commands.
- **Chance.** `start_random` is used once, so some choices differ from one game to the next.
- **Companions.** It reads 2 other files by `#include_drs`, such as `F_seasons.inc`. They belong to the game, and what they contain is not shown in this script.

Try it at two or three map sizes before you invite your friends. *Vale.*

---

### 141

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
base_terrains GRASS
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

> **They ask:** Our checker read this and found:
> - Line 2: `base_terrains` is not a map command; real names like it: base_terrain, base_layer, base_elevation
> - Line 2: `GRASS` is not a map command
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

### 142

> **They ask:** how do i give everyone 5 forage bushes? not too close, 16 to 21 tiles

**Vitruvius:** ```
<OBJECTS_GENERATION>
create_object FORAGE {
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
`set_gaia_object_only` keeps the forage bushes neutral, and `set_place_for_every_player` repeats the group for each player.

> **They ask:** Our checker read this and found:
> - Line 3: `base_size` does not belong in create_object: take that line out. It goes inside `create_player_lands` or `create_land`.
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

### 143

> **They ask:** Special map: a ring of water.

**Vitruvius:** A moat worthy of a giant. Ring of Water. The file does not name its author.

> *[Map of 4,760 characters, whole in the lesson itself.]*

- **It needs a partner.** There are no land commands here. A script of this kind takes its land from a scenario (`.scx`) kept beside it. The script alone will not give you the shape.
- **Work.** The text holds 16 `create_terrain` and 0 `create_object` commands.
- **Chance.** `start_random` is used once, so some choices differ from one game to the next.
- **Companions.** It reads 4 other files by `#include_drs`, such as `F_seasons.inc`. They belong to the game, and what they contain is not shown in this script.

Save it as a text file ending in `.rms`, and change one thing at a time.

> **They ask:** Our checker read this and found:
> - Line 66: the `if` is never closed: write `endif` on a line of its own, after the last thing that depends on it
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** A moat worthy of a giant. Ring of Water. The file does not name its author.

> *[Map of 4,766 characters, whole in the lesson itself.]*

- **It needs a partner.** There are no land commands here. A script of this kind takes its land from a scenario (`.scx`) kept beside it. The script alone will not give you the shape.
- **Work.** The text holds 16 `create_terrain` and 0 `create_object` commands.
- **Chance.** `start_random` is used once, so some choices differ from one game to the next.
- **Companions.** It reads 4 other files by `#include_drs`, such as `F_seasons.inc`. They belong to the game, and what they contain is not shown in this script.

Save it as a text file ending in `.rms`, and change one thing at a time.

---

### 144

> **They ask:** Trees keep growing at the very edge of the sea, and nobody can build a dock. How do I clear the shore?

**Vitruvius:** Ask the forest to keep its distance from other terrains, water among them.

```rms
<LAND_GENERATION>
base_terrains WATER
create_player_lands {
  terrain_type GRASS
  land_percent 60
}
<TERRAIN_GENERATION>
create_terrain FOREST {
  base_terrains GRASS
  land_percent 12
  number_of_clumps 12
  spacing_to_other_terrain_types 5
}
```

The forest avoids only terrain already on the map. If you add ponds or beaches *after* it, give them a spacing of their own.

> **They ask:** Our checker read this and found:
> - Line 2: `base_terrains` is not a map command; real names like it: base_terrain, base_layer, base_elevation
> - Line 2: `WATER` is not a map command
> - Line 9: `base_terrains` is not a map command; real names like it: base_terrain, base_layer, base_elevation
> - Line 9: `GRASS` is not a map command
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

### 145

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

### 146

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

### 147

> **They ask:** How do I open a few clearings inside large forests?

**Vitruvius:** Paint the forest first, then paint grass over parts of it. The base terrain of the second layer is the forest itself.

```rms
<LAND_GENERATION>
base_terrain GRASS
create_players_lands {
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
> - Line 3: `create_players_lands` is not a map command; real names like it: create_player_lands, create_connect_all_players_land, create_connect_teams_lands
> - Line 4: `terrain_type` does not belong in base_terrain: take that line out. It goes inside `create_player_lands` or `create_land`.
> - Line 5: `land_percent` does not belong in base_terrain: take that line out. It goes inside `create_player_lands` or `create_land` or inside `create_terrain`.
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

### 148

> **They ask:** The enemy camp in my scenario is supposed to be patrolling guards, but if you poke one they chase you across the ENTIRE map. how do I stop it

**Vitruvius:** With one number. This is the passive Teutonic Order from the fourth Jadwiga scenario, which Lord Basse based on the standard immobile AI. Nobody works, nobody attacks, and the line that answers you is `sn-maximum-patrol-distance 7`: a patrolling soldier who goes further than seven tiles from his path turns back to it.

```per
; Jadwiga - Part IV: The Siege of Vilnius
; Player 5: The Teutonic Order (passive enemy)
; AI by Lord Basse, based on FE Immobile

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
	(set-strategic-value sn-enemy-sighted-response-distance 10)
	(set-strategic-value sn-total-number-explorers 0)
	(set-strategic-value sn-relic-return-distance 0)
	(set-strategic-value sn-minimum-town-size 0)
	(set-strategic-value sn-maximum-town-size 0)
	(set-strategic-value sn-maximum-patrol-distance 7) ; prevent patrols from chasing the player too far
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

If you already have an AI for that camp, you need only copy that one line into it.

> **They ask:** Our checker read this and found:
> - `set-strategic-value` is not an AI command; real names like it: set-strategic-number, strategic-number, set-shared-goal
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** With one number. This is the passive Teutonic Order from the fourth Jadwiga scenario, which Lord Basse based on the standard immobile AI. Nobody works, nobody attacks, and the line that answers you is `sn-maximum-patrol-distance 7`: a patrolling soldier who goes further than seven tiles from his path turns back to it.

```per
; Jadwiga - Part IV: The Siege of Vilnius
; Player 5: The Teutonic Order (passive enemy)
; AI by Lord Basse, based on FE Immobile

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
	(set-strategic-number sn-maximum-patrol-distance 7) ; prevent patrols from chasing the player too far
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

If you already have an AI for that camp, you need only copy that one line into it.

---

### 149

> **They ask:** My AI file says `(defconst VILLAGER-ID)` and fails. What belongs there?

**Vitruvius:** A value. Every constant needs a name and a value, and for a villager the number is 83.

```per
(defconst villager-id 83)

(defrule
	(can-train villager-id)
=>
	(train villager-id)

```

Beware of old lists that say 129. In Definitive Edition that is a Mill. For most rules you need no number at all, since the AI language already knows the word `villager`.

> **They ask:** Our checker read this and found:
> - 4 opening brackets but 3 closing ones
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

### 150

> **They ask:** I want some deer on my map to hold far more food than others, as a reward for exploring. Is that possible?

**Vitruvius:** It is. `resource_delta` adds to what an object already holds, and `rnd` lets fortune choose the sum.

```rms
<LAND_GENERATION>
base_terrain GRASS
create_players_lands {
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
> - Line 3: `create_players_lands` is not a map command; real names like it: create_player_lands, create_connect_all_players_land, create_connect_teams_lands
> - Line 4: `terrain_type` does not belong in base_terrain: take that line out. It goes inside `create_player_lands` or `create_land`.
> - Line 5: `land_percent` does not belong in base_terrain: take that line out. It goes inside `create_player_lands` or `create_land` or inside `create_terrain`.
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

### 151

> **They ask:** How can I see what a variable holds while my XS script runs?

**Vitruvius:** Let the script speak. `xsChatData` prints a line and puts a whole number where you write `%d`.

```xs
int score = 0;

void addPoint() {
    score = score + 1;
    xsChat("[debug] score is now %d", score);
}
```

Mark such lines with a word like "[debug]", so that you can find and remove them before anyone else plays.

> **They ask:** Our checker read this and found:
> - `xsChat` is not in XS; real names like it: xsSendChat, xsChatData, xsSetChatToPlayer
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

### 152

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
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_player 12
  max_distance_to_players 16
}
```

If truly nothing appears, suspect the distances: when the minimum is greater than the maximum, no object is placed.

> **They ask:** Our checker read this and found:
> - Line 13: `min_distance_to_player` is not a map command; real names like it: min_distance_to_players, min_distance_to_map_edge, max_distance_to_players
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

### 153

> **They ask:** japan real map pls

**Vitruvius:** Bamboo, pine, and sea on every side. The Real World map of Japan. The file does not name its author.

> *[Map of 4,440 characters, whole in the lesson itself.]*

- **It needs a partner.** There are no land commands here. A script of this kind takes its land from a scenario (`.scx`) kept beside it. The script alone will not give you the shape.
- **Work.** The text holds 5 `create_terrain` and 7 `create_object` commands.
- **Game modes.** It has branches of its own for Battle Royale.
- **Companions.** It reads 2 other files by `#include_drs`, such as `F_WaterMasking.inc`. They belong to the game, and what they contain is not shown in this script.

I have not run it myself, so generate it a few times on the size you mean to play. *Vale.*

> **They ask:** Our checker read this and found:
> - Line 146: `set_place_for_each_player` is not a map command; real names like it: set_place_for_every_player, set_scaling_to_player_number, create_player_lands
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Bamboo, pine, and sea on every side. The Real World map of Japan. The file does not name its author.

> *[Map of 4,441 characters, whole in the lesson itself.]*

- **It needs a partner.** There are no land commands here. A script of this kind takes its land from a scenario (`.scx`) kept beside it. The script alone will not give you the shape.
- **Work.** The text holds 5 `create_terrain` and 7 `create_object` commands.
- **Game modes.** It has branches of its own for Battle Royale.
- **Companions.** It reads 2 other files by `#include_drs`, such as `F_WaterMasking.inc`. They belong to the game, and what they contain is not shown in this script.

I have not run it myself, so generate it a few times on the size you mean to play. *Vale.*

---

[Next page](mending_v1_07.md)
