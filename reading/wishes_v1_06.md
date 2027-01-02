# Several wishes in a row about one map, page 6 of 6

### 88

> **They ask:** This is my map. Gaul feels too tame: put some wolves into it.
>
> `Rubicon.rms`:
>
> > *[Map of 9,133 characters, whole in the lesson itself.]*

**Vitruvius:** Put this after the last block, `create_object DEER`:

```rms
create_object WOLF {
  number_of_objects 2
  number_of_groups 4
  set_scaling_to_map_size
  set_loose_grouping
  set_gaia_object_only
  min_distance_to_players 30
  temp_min_distance_group_placement 15
}
```

They come in pairs, never nearer than 30 tiles to a town at the start. The four packs are for a map of 100 by 100 tiles and grow with it. If Gaul becomes too wild, lower `number_of_groups`.

> **They ask:** Good. And more gold for every player at home.

**Vitruvius:** Ten piles instead of seven. Of the two gold blocks this is the one with `set_place_for_every_player`; the other lies out in the field.

In `Rubicon.rms` this goes out:

```rms
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 11
  max_distance_to_players 14
  max_distance_to_other_zones 3
}
```

and this comes in:

```rms
create_object GOLD {
  number_of_objects 10
  set_tight_grouping
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 11
  max_distance_to_players 14
  max_distance_to_other_zones 3
}
```

> **They ask:** That is far too much gold.

**Vitruvius:** Then eight, one more than there was at first.

In `Rubicon.rms` this goes out:

```rms
create_object GOLD {
  number_of_objects 10
  set_tight_grouping
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 11
  max_distance_to_players 14
  max_distance_to_other_zones 3
}
```

and this comes in:

```rms
create_object GOLD {
  number_of_objects 8
  set_tight_grouping
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 11
  max_distance_to_players 14
  max_distance_to_other_zones 3
}
```

> **They ask:** I moved it a little farther away myself, and now there is no gold at home at all!
>
> ```rms
> create_object GOLD {
>   number_of_objects 8
>   set_tight_grouping
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 16
>   max_distance_to_players 14
>   max_distance_to_other_zones 3
> }
> ```

**Vitruvius:** You raised the least distance to 16, but the greatest is still 14. Between them lies no ring, so nothing is placed, and the game does not complain. Move both.

In `Rubicon.rms` this goes out:

```rms
create_object GOLD {
  number_of_objects 8
  set_tight_grouping
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 11
  max_distance_to_players 14
  max_distance_to_other_zones 3
}
```

and this comes in:

```rms
create_object GOLD {
  number_of_objects 8
  set_tight_grouping
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 16
  max_distance_to_players 19
  max_distance_to_other_zones 3
}
```

If you have your own version in the file, take that one out instead.

> **They ask:** Perfect. The whole map, please.

**Vitruvius:** The Rubicon, with wolves, and with eight gold piles for each player between 16 and 19 tiles from the town:

`Rubicon.rms`:

> *[Map of 9,337 characters, whole in the lesson itself.]*

I have read it, not played it.

---

### 89

> **They ask:** Every player should have 3 gold piles here, not 4.
>
> > *[Map of 5,485 characters, whole in the lesson itself.]*

**Vitruvius:** `number_of_objects` was 4 and is now 3. `set_place_for_every_player` gives it to all alike, so the game stays fair.

This goes out:

```rms
create_object GOLD
{
number_of_objects 4
number_of_groups 1
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 12
max_distance_to_players 16
min_distance_group_placement 4
}
```

and this comes in:

```rms
create_object GOLD
{
number_of_objects 3
number_of_groups 1
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 12
max_distance_to_players 16
min_distance_group_placement 4
}
```

> **They ask:** Next: 50 hills instead of 100.

**Vitruvius:** `number_of_clumps` was 100 and is now 50. `number_of_tiles` stays and is divided among them, so each hill is broader now. `set_scale_by_groups` raises the number of hills on larger maps, but not the ground they share.

This goes out:

```rms
create_elevation 7
{
base_terrain DIRT
number_of_tiles 2500
number_of_clumps 100
set_scale_by_groups
}
```

and this comes in:

```rms
create_elevation 7
{
base_terrain DIRT
number_of_tiles 2500
number_of_clumps 50
set_scale_by_groups
}
```

> **They ask:** The map will not load any more. This is what I typed:
>
> ```rms
> create_elevation 7
> {
> base_terrain DIRT
> number_of_tiles 2500
> number_of_clumps 50
> set_scale_by_groups
> ```

**Vitruvius:** The closing brace is missing at the end, so the block never closes. So it should stand:

```rms
create_elevation 7
{
base_terrain DIRT
number_of_tiles 2500
number_of_clumps 50
set_scale_by_groups
}
```

> **They ask:** Nice. Every player should have 7 berry bushes here, not 6.

**Vitruvius:** `number_of_objects` was 6 and is now 7. `set_place_for_every_player` gives it to all alike, so the game stays fair.

This goes out:

```rms
create_object FORAGE
{
number_of_objects 6
set_tight_grouping
group_placement_radius 4
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 10
max_distance_to_players 12
min_distance_group_placement 4
}
```

and this comes in:

```rms
create_object FORAGE
{
number_of_objects 7
set_tight_grouping
group_placement_radius 4
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 10
max_distance_to_players 12
min_distance_group_placement 4
}
```

> **They ask:** Nice. The deer should lie 22 to 28 tiles from the town.

**Vitruvius:** The ring was 18 to 24 tiles and is now 22 to 28. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

This goes out:

```rms
create_object DEER
{
number_of_objects 4
set_place_for_every_player
set_gaia_object_only
set_loose_grouping
min_distance_to_players 18
max_distance_to_players 24
}
```

and this comes in:

```rms
create_object DEER
{
number_of_objects 4
set_place_for_every_player
set_gaia_object_only
set_loose_grouping
min_distance_to_players 22
max_distance_to_players 28
}
```

> **They ask:** Before we go on: which changes are in it now?

**Vitruvius:** These, compared with the map you sent:

- `create_object GOLD`: `number_of_objects 4` became `number_of_objects 3`
- `create_elevation 7`: `number_of_clumps 100` became `number_of_clumps 50`
- `create_object FORAGE`: `number_of_objects 6` became `number_of_objects 7`
- `create_object DEER`: `min_distance_to_players 18` became `min_distance_to_players 22`, `max_distance_to_players 24` became `max_distance_to_players 28`

> **They ask:** Done! Can I have all of it in one piece?

**Vitruvius:** > *[Map of 5,484 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_object GOLD`: `number_of_objects 4` became `number_of_objects 3`
- `create_elevation 7`: `number_of_clumps 100` became `number_of_clumps 50`
- `create_object FORAGE`: `number_of_objects 6` became `number_of_objects 7`
- `create_object DEER`: `min_distance_to_players 18` became `min_distance_to_players 22`, `max_distance_to_players 24` became `max_distance_to_players 28`

I have read it, not played it.

---

### 90

> **They ask:** More relics, please.
>
> > *[Map of 4,942 characters, whole in the lesson itself.]*

**Vitruvius:** `number_of_objects` was 5 and is now 9. The number is my choice; change it as you like.

This goes out:

```rms
create_object RELIC
{
terrain_to_place_on DIRT3
number_of_objects 5
temp_min_distance_group_placement 20
}
```

and this comes in:

```rms
create_object RELIC
{
terrain_to_place_on DIRT3
number_of_objects 9
temp_min_distance_group_placement 20
}
```

> **They ask:** Half of that would do.

**Vitruvius:** Then 7. That lies between 5, which you had, and 9.

This goes out:

```rms
create_object RELIC
{
terrain_to_place_on DIRT3
number_of_objects 9
temp_min_distance_group_placement 20
}
```

and this comes in:

```rms
create_object RELIC
{
terrain_to_place_on DIRT3
number_of_objects 7
temp_min_distance_group_placement 20
}
```

> **They ask:** Thank you. Set the wolves from 2 to 4.

**Vitruvius:** `number_of_groups` was 2 and is now 4. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.

This goes out:

```rms
create_object WOLF
{
terrain_to_place_on DIRT3
number_of_groups 2
number_of_objects 1
set_loose_grouping
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 20
}
```

and this comes in:

```rms
create_object WOLF
{
terrain_to_place_on DIRT3
number_of_groups 4
number_of_objects 1
set_loose_grouping
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 20
}
```

> **They ask:** What have we changed so far?

**Vitruvius:** These, compared with the map you sent:

- `create_object RELIC`: `number_of_objects 5` became `number_of_objects 7`
- `create_object WOLF`: `number_of_groups 2` became `number_of_groups 4`

> **They ask:** And another thing. The deer should lie 7 to 10 tiles from the town.

**Vitruvius:** The ring was 11 to 14 tiles and is now 7 to 10. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

This goes out:

```rms
create_object DEER
{
number_of_objects 4
number_of_groups 1
set_loose_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 11
max_distance_to_players 14
}
```

and this comes in:

```rms
create_object DEER
{
number_of_objects 4
number_of_groups 1
set_loose_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 7
max_distance_to_players 10
}
```

> **They ask:** And another thing. Give the lands of the players 21 percent of the map, not 11.

**Vitruvius:** `land_percent` was 11 and is now 21. That is for all players together: with eight, each has an eighth of it.

This goes out:

```rms
create_player_lands
{
terrain_type GRASS
land_percent 11
base_size 10
set_zone_by_team
other_zone_avoidance_distance 14
bottom_border 2
top_border 2
left_border 2
right_border 2hc
}
```

and this comes in:

```rms
create_player_lands
{
terrain_type GRASS
land_percent 21
base_size 10
set_zone_by_team
other_zone_avoidance_distance 14
bottom_border 2
top_border 2
left_border 2
right_border 2hc
}
```

> **They ask:** whole file pls

**Vitruvius:** > *[Map of 4,941 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_object RELIC`: `number_of_objects 5` became `number_of_objects 7`
- `create_object WOLF`: `number_of_groups 2` became `number_of_groups 4`
- `create_object DEER`: `min_distance_to_players 11` became `min_distance_to_players 7`, `max_distance_to_players 14` became `max_distance_to_players 10`
- `create_player_lands`: `land_percent 11` became `land_percent 21`

I have read it, not played it.

---

### 91

> **They ask:** The water has too few shore fish.
>
> > *[Map of 5,564 characters, whole in the lesson itself.]*

**Vitruvius:** `number_of_objects` was 25 and is now 37. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`. The number is my choice; change it as you like.

This goes out:

```rms
create_object SHORE_FISH
{
number_of_objects 25
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 4
min_distance_group_placement 3
}
```

and this comes in:

```rms
create_object SHORE_FISH
{
number_of_objects 37
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 4
min_distance_group_placement 3
}
```

> **They ask:** Nice. Bring the stone farther from the towns.

**Vitruvius:** The ring was 14 to 18 tiles and is now 20 to 24. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

This goes out:

```rms
create_object STONE
{
number_of_objects 5
number_of_groups 2
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 14
max_distance_to_players 18
min_distance_group_placement 8
}
```

and this comes in:

```rms
create_object STONE
{
number_of_objects 5
number_of_groups 2
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 20
max_distance_to_players 24
min_distance_group_placement 8
}
```

> **They ask:** It does not do what you said. I have this now:
>
> ```rms
> create_object STONE
> {
> number_of_objects 5
> number_of_groups 2
> group_placement_radius 3
> set_tight grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 20
> max_distance_to_players 24
> min_distance_group_placement 8
> }
> ```

**Vitruvius:** An underscore is missing: `set_tight grouping` must be one word, `set_tight_grouping`. So it should stand:

```rms
create_object STONE
{
number_of_objects 5
number_of_groups 2
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 20
max_distance_to_players 24
min_distance_group_placement 8
}
```

> **They ask:** Next: The hills should rise at most 4 steps, not 3.

**Vitruvius:** The number behind `create_elevation` is the greatest height. It was 3 and is now 4. Hills on little ground cannot rise so high, so a few stay lower.

This goes out:

```rms
create_elevation 3
{
  base_terrain GRASS
  number_of_clumps 15
  number_of_tiles 3000
  set_scale_by_groups
  set_scale_by_size
}
```

and this comes in:

```rms
create_elevation 4
{
  base_terrain GRASS
  number_of_clumps 15
  number_of_tiles 3000
  set_scale_by_groups
  set_scale_by_size
}
```

> **They ask:** Remind me: what is different from my first version?

**Vitruvius:** These, compared with the map you sent:

- `create_object SHORE_FISH`: `number_of_objects 25` became `number_of_objects 37`
- `create_object STONE`: `min_distance_to_players 14` became `min_distance_to_players 20`, `max_distance_to_players 18` became `max_distance_to_players 24`
- `create_elevation 3`: `create_elevation 3` became `create_elevation 4`

> **They ask:** That is all. Give me the complete file.

**Vitruvius:** > *[Map of 5,564 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_object SHORE_FISH`: `number_of_objects 25` became `number_of_objects 37`
- `create_object STONE`: `min_distance_to_players 14` became `min_distance_to_players 20`, `max_distance_to_players 18` became `max_distance_to_players 24`
- `create_elevation 3`: `create_elevation 3` became `create_elevation 4`

I have read it, not played it.

---

### 92

> **They ask:** Each pile of this gold should hold 200 more.
>
> > *[Map of 10,448 characters, whole in the lesson itself.]*

**Vitruvius:** `resource_delta 200` changes what each pile holds; the number of piles stays. Look at it in a real game, for a test from the scenario editor does not show it.

This goes out:

```rms
create_object GOLD
{
  number_of_objects        5
  group_placement_radius      3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      6
  max_distance_to_players      11
  min_distance_group_placement  2
}
```

and this comes in:

```rms
create_object GOLD
{
  number_of_objects        5
  group_placement_radius      3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      6
  max_distance_to_players      11
  min_distance_group_placement  2
  resource_delta 200
}
```

> **They ask:** Good. The relics lie in a heap. Scatter them.

**Vitruvius:** `temp_min_distance_group_placement` was 20 and is now 32. It keeps the relics apart from each other, and troubles nothing that is placed later. The number is my choice; change it as you like.

This goes out:

```rms
create_object RELIC
{
   number_of_objects            5
   min_distance_to_players     25
   temp_min_distance_group_placement 20
}
```

and this comes in:

```rms
create_object RELIC
{
   number_of_objects            5
   min_distance_to_players     25
   temp_min_distance_group_placement 32
}
```

> **They ask:** Half of that would do.

**Vitruvius:** Then 26. That lies between 20, which you had, and 32.

This goes out:

```rms
create_object RELIC
{
   number_of_objects            5
   min_distance_to_players     25
   temp_min_distance_group_placement 32
}
```

and this comes in:

```rms
create_object RELIC
{
   number_of_objects            5
   min_distance_to_players     25
   temp_min_distance_group_placement 26
}
```

> **They ask:** Every player should have 2 sheep here, not 4.

**Vitruvius:** `number_of_objects` was 4 and is now 2. `set_place_for_every_player` gives it to all alike, so the game stays fair.

This goes out:

```rms
create_object SHEEP
{
  number_of_objects        4
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      8
  max_distance_to_players      10
}
```

and this comes in:

```rms
create_object SHEEP
{
  number_of_objects        2
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      8
  max_distance_to_players      10
}
```

> **They ask:** wait, list what you changed until now

**Vitruvius:** These, compared with the map you sent:

- `create_object GOLD`: `resource_delta 200` is new
- `create_object RELIC`: `temp_min_distance_group_placement 20` became `temp_min_distance_group_placement 26`
- `create_object SHEEP`: `number_of_objects 4` became `number_of_objects 2`

> **They ask:** That is all. Give me the complete file.

**Vitruvius:** > *[Map of 10,469 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_object GOLD`: `resource_delta 200` is new
- `create_object RELIC`: `temp_min_distance_group_placement 20` became `temp_min_distance_group_placement 26`
- `create_object SHEEP`: `number_of_objects 4` became `number_of_objects 2`

I have read it, not played it.

---

### 93

> **They ask:** Change the shore fish from 40 to 20.
>
> > *[Map of 5,215 characters, whole in the lesson itself.]*

**Vitruvius:** `number_of_objects` was 40 and is now 20. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.

This goes out:

```rms
create_object SHORE_FISH
{
number_of_objects 40
set_gaia_object_only
set_scaling_to_map_size
temp_min_distance_group_placement 6
}
```

and this comes in:

```rms
create_object SHORE_FISH
{
number_of_objects 20
set_gaia_object_only
set_scaling_to_map_size
temp_min_distance_group_placement 6
}
```

> **They ask:** Next: Let the gold in the field grow with the number of players.

**Vitruvius:** `set_scaling_to_player_number` multiplies `number_of_groups`: twice for two players, eight times for eight. So your number now counts for **one** player; make it smaller if that is too much.

This goes out:

```rms
create_object GOLD
{
number_of_objects 12
number_of_groups 1
set_tight_grouping
set_gaia_object_only
terrain_to_place_on DESERT
}
```

and this comes in:

```rms
create_object GOLD
{
number_of_objects 12
number_of_groups 1
set_tight_grouping
set_gaia_object_only
terrain_to_place_on DESERT
set_scaling_to_player_number
}
```

> **They ask:** I typed it in by hand, and now something is wrong:
>
> ```rms
> create_object GOLD
> {
> number_of_object 12
> number_of_groups 1
> set_tight_grouping
> set_gaia_object_only
> terrain_to_place_on DESERT
> set_scaling_to_player_number
> }
> ```

**Vitruvius:** One letter is missing: `number_of_object` should be `number_of_objects`. The game does not know the shorter word. So it should stand:

```rms
create_object GOLD
{
number_of_objects 12
number_of_groups 1
set_tight_grouping
set_gaia_object_only
terrain_to_place_on DESERT
set_scaling_to_player_number
}
```

> **They ask:** ok. Give the lands of the players 78 percent of the map, not 68.

**Vitruvius:** `land_percent` was 68 and is now 78. That is for all players together: with eight, each has an eighth of it.

This goes out:

```rms
create_player_lands
{
terrain_type GRASS
land_percent 68
base_size 14
left_border 6
right_border 6
top_border 6
bottom_border 6
other_zone_avoidance_distance 12
clumping_factor 15
}
```

and this comes in:

```rms
create_player_lands
{
terrain_type GRASS
land_percent 78
base_size 14
left_border 6
right_border 6
top_border 6
bottom_border 6
other_zone_avoidance_distance 12
clumping_factor 15
}
```

> **They ask:** Put `create_object SHORE_FISH` back the way it was, and keep the rest.

**Vitruvius:** As it was, and the rest stays:

This goes out:

```rms
create_object SHORE_FISH
{
number_of_objects 20
set_gaia_object_only
set_scaling_to_map_size
temp_min_distance_group_placement 6
}
```

and this comes in:

```rms
create_object SHORE_FISH
{
number_of_objects 40
set_gaia_object_only
set_scaling_to_map_size
temp_min_distance_group_placement 6
}
```

> **They ask:** Put it all together for me.

**Vitruvius:** > *[Map of 5,244 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_object GOLD`: `set_scaling_to_player_number` is new
- `create_player_lands`: `land_percent 68` became `land_percent 78`

I have read it, not played it.

---

### 94

> **They ask:** More hills, but the same ground for all of them together.
>
> > *[Map of 5,565 characters, whole in the lesson itself.]*

**Vitruvius:** `number_of_clumps` was 20 and is now 40. `number_of_tiles` stays and is divided among them, so each hill is smaller now. The number is my choice; change it as you like.

This goes out:

```rms
create_elevation 7
{
base_terrain DIRT
number_of_clumps 20
number_of_tiles 2500
set_scale_by_groups
set_scale_by_size
}
```

and this comes in:

```rms
create_elevation 7
{
base_terrain DIRT
number_of_clumps 40
number_of_tiles 2500
set_scale_by_groups
set_scale_by_size
}
```

> **They ask:** Next: The relics lie in a heap. Scatter them.

**Vitruvius:** `temp_min_distance_group_placement` was 20 and is now 32. It keeps the relics apart from each other, and troubles nothing that is placed later.

This goes out:

```rms
create_object RELIC
{
number_of_objects 5
min_distance_to_players 25
min_distance_group_placement 5
temp_min_distance_group_placement 20
}
```

and this comes in:

```rms
create_object RELIC
{
number_of_objects 5
min_distance_to_players 25
min_distance_group_placement 5
temp_min_distance_group_placement 32
}
```

> **They ask:** The map will not load any more. This is what I typed:
>
> ```rms
> create_object RELIC
> {
> number_of_objects 5
> min_distance_to_players 25
> min_distance_group_placement 5
> temp_min_distance_group_placement 32
> ```

**Vitruvius:** The closing brace is missing at the end, so the block never closes. So it should stand:

```rms
create_object RELIC
{
number_of_objects 5
min_distance_to_players 25
min_distance_group_placement 5
temp_min_distance_group_placement 32
}
```

> **They ask:** Then hand me the finished map.

**Vitruvius:** > *[Map of 5,565 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_elevation 7`: `number_of_clumps 20` became `number_of_clumps 40`
- `create_object RELIC`: `temp_min_distance_group_placement 20` became `temp_min_distance_group_placement 32`

I have read it, not played it.

---

### 95

> **They ask:** Keep `FOREST` 15 tiles away from the middle of the towns.
>
> > *[Map of 4,711 characters, whole in the lesson itself.]*

**Vitruvius:** `set_avoid_player_start_areas 15` keeps this wood about 15 tiles from the middle of each player's land. The number behind it works only in the Definitive Edition.

This goes out:

```rms
create_terrain FOREST
{
  base_terrain LAND
  land_percent 20
  number_of_clumps 60
  set_scale_by_groups
  spacing_to_other_terrain_types 2
}
```

and this comes in:

```rms
create_terrain FOREST
{
  base_terrain LAND
  land_percent 20
  number_of_clumps 60
  set_scale_by_groups
  spacing_to_other_terrain_types 2
  set_avoid_player_start_areas 15
}
```

> **They ask:** Nice. The water has too many shore fish.

**Vitruvius:** `number_of_objects` was 50 and is now 25. That is for one player: `set_scaling_to_player_number` multiplies it. The number is my choice; change it as you like.

This goes out:

```rms
create_object SHORE_FISH
{
  number_of_objects 50
  set_scaling_to_player_number
  temp_min_distance_group_placement 5
}
```

and this comes in:

```rms
create_object SHORE_FISH
{
  number_of_objects 25
  set_scaling_to_player_number
  temp_min_distance_group_placement 5
}
```

> **They ask:** Not quite so far, please.

**Vitruvius:** Then 37. That lies between 50, which you had, and 25.

This goes out:

```rms
create_object SHORE_FISH
{
  number_of_objects 25
  set_scaling_to_player_number
  temp_min_distance_group_placement 5
}
```

and this comes in:

```rms
create_object SHORE_FISH
{
  number_of_objects 37
  set_scaling_to_player_number
  temp_min_distance_group_placement 5
}
```

> **They ask:** Next: Every player should have 5 sheep here, not 2.

**Vitruvius:** `number_of_objects` was 2 and is now 5. `set_place_for_every_player` gives it to all alike, so the game stays fair.

This goes out:

```rms
create_object SHEEP
{
  number_of_objects 2
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 3
  max_distance_to_players 5
}
```

and this comes in:

```rms
create_object SHEEP
{
  number_of_objects 5
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 3
  max_distance_to_players 5
}
```

> **They ask:** It does not do what you said. I have this now:
>
> ```rms
> create_object SHEEP
> {
>   number_of_objects 5
>   set_place_for_every_player
>   set_gaia object_only
>   min_distance_to_players 3
>   max_distance_to_players 5
> }
> ```

**Vitruvius:** An underscore is missing: `set_gaia object_only` must be one word, `set_gaia_object_only`. So it should stand:

```rms
create_object SHEEP
{
  number_of_objects 5
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 3
  max_distance_to_players 5
}
```

> **They ask:** Done! Can I have all of it in one piece?

**Vitruvius:** > *[Map of 4,745 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_terrain FOREST`: `set_avoid_player_start_areas 15` is new
- `create_object SHORE_FISH`: `number_of_objects 50` became `number_of_objects 37`
- `create_object SHEEP`: `number_of_objects 2` became `number_of_objects 5`

I have read it, not played it.

---

### 96

> **They ask:** Change `SNOW_FOREST` from 9 to 14 percent.
>
> > *[Map of 5,802 characters, whole in the lesson itself.]*

**Vitruvius:** `land_percent` was 9 and is now 14. It is a share of the whole map, divided among the clumps, and only ground of `SNOW` can become wood.

This goes out:

```rms
create_terrain SNOW_FOREST
{
base_terrain SNOW
spacing_to_other_terrain_types 4
land_percent 9
number_of_clumps 12
set_avoid_player_start_areas
set_scale_by_groups
}
```

and this comes in:

```rms
create_terrain SNOW_FOREST
{
base_terrain SNOW
spacing_to_other_terrain_types 4
land_percent 14
number_of_clumps 12
set_avoid_player_start_areas
set_scale_by_groups
}
```

> **They ask:** Nice. The hills should rise at most 5 steps, not 7.

**Vitruvius:** The number behind `create_elevation` is the greatest height. It was 7 and is now 5.

This goes out:

```rms
create_elevation 7
{
base_terrain SNOW
number_of_clumps 12
number_of_tiles 1200
set_scale_by_groups
set_scale_by_size
}
```

and this comes in:

```rms
create_elevation 5
{
base_terrain SNOW
number_of_clumps 12
number_of_tiles 1200
set_scale_by_groups
set_scale_by_size
}
```

> **They ask:** I typed it in by hand, and now something is wrong:
>
> ```rms
> create_elevation 5
> {
> base_terrain SNOW
> number_of_clump 12
> number_of_tiles 1200
> set_scale_by_groups
> set_scale_by_size
> }
> ```

**Vitruvius:** One letter is missing: `number_of_clump` should be `number_of_clumps`. The game does not know the shorter word. So it should stand:

```rms
create_elevation 5
{
base_terrain SNOW
number_of_clumps 12
number_of_tiles 1200
set_scale_by_groups
set_scale_by_size
}
```

> **They ask:** wait, list what you changed until now

**Vitruvius:** These, compared with the map you sent:

- `create_terrain SNOW_FOREST`: `land_percent 9` became `land_percent 14`
- `create_elevation 7`: `create_elevation 7` became `create_elevation 5`

> **They ask:** whole file pls

**Vitruvius:** > *[Map of 5,803 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_terrain SNOW_FOREST`: `land_percent 9` became `land_percent 14`
- `create_elevation 7`: `create_elevation 7` became `create_elevation 5`

I have read it, not played it.

---

### 97

> **They ask:** The berry bushes should lie 6 to 8 tiles from the town.
>
> > *[Map of 10,955 characters, whole in the lesson itself.]*

**Vitruvius:** The ring was 10 to 12 tiles and is now 6 to 8. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

This goes out:

```rms
create_object FORAGE
{
  number_of_objects          6
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    12
  min_distance_group_placement  6
}
```

and this comes in:

```rms
create_object FORAGE
{
  number_of_objects          6
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    6
  max_distance_to_players    8
  min_distance_group_placement  6
}
```

> **They ask:** Thank you. The deer should lie 17 to 33 tiles from the town.

**Vitruvius:** The ring was 14 to 30 tiles and is now 17 to 33.

This goes out:

```rms
create_object DEER
{
  number_of_objects 4
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 30
}
```

and this comes in:

```rms
create_object DEER
{
  number_of_objects 4
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 17
  max_distance_to_players 33
}
```

> **They ask:** wait, list what you changed until now

**Vitruvius:** These, compared with the map you sent:

- `create_object FORAGE`: `min_distance_to_players 10` became `min_distance_to_players 6`, `max_distance_to_players 12` became `max_distance_to_players 8`
- `create_object DEER`: `min_distance_to_players 14` became `min_distance_to_players 17`, `max_distance_to_players 30` became `max_distance_to_players 33`

> **They ask:** No, `create_object FORAGE` should be as in my own map again.

**Vitruvius:** As it was, and the rest stays:

This goes out:

```rms
create_object FORAGE
{
  number_of_objects          6
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    6
  max_distance_to_players    8
  min_distance_group_placement  6
}
```

and this comes in:

```rms
create_object FORAGE
{
  number_of_objects          6
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    12
  min_distance_group_placement  6
}
```

> **They ask:** That is all. Give me the complete file.

**Vitruvius:** > *[Map of 10,955 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_object DEER`: `min_distance_to_players 14` became `min_distance_to_players 17`, `max_distance_to_players 30` became `max_distance_to_players 33`

I have read it, not played it.

---

### 98

> **They ask:** I want many small woods instead of a few large ones. Look at `FOREST`.
>
> > *[Map of 7,641 characters, whole in the lesson itself.]*

**Vitruvius:** `number_of_clumps` was 20 and is now 40. The trees stay about as many: the same ground is divided into more pieces, so each is smaller. `set_scale_by_groups` still multiplies the number on larger maps. The number is my choice; change it as you like.

This goes out:

```rms
create_terrain FOREST
{
  base_terrain DIRT3
  land_percent                   12
  number_of_clumps               20
  clumping_factor                25
  spacing_to_other_terrain_types 4
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

and this comes in:

```rms
create_terrain FOREST
{
  base_terrain DIRT3
  land_percent                   12
  number_of_clumps               40
  clumping_factor                25
  spacing_to_other_terrain_types 4
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

> **They ask:** Not quite so far, please.

**Vitruvius:** Then 30. That lies between 20, which you had, and 40.

This goes out:

```rms
create_terrain FOREST
{
  base_terrain DIRT3
  land_percent                   12
  number_of_clumps               40
  clumping_factor                25
  spacing_to_other_terrain_types 4
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

and this comes in:

```rms
create_terrain FOREST
{
  base_terrain DIRT3
  land_percent                   12
  number_of_clumps               30
  clumping_factor                25
  spacing_to_other_terrain_types 4
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

> **They ask:** Thank you. The deer should lie 9 to 13 tiles from the town.

**Vitruvius:** The ring was 12 to 16 tiles and is now 9 to 13. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

This goes out:

```rms
create_object DEER
{
  number_of_objects 3
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 16
}
```

and this comes in:

```rms
create_object DEER
{
  number_of_objects 3
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 13
}
```

> **They ask:** Nice. A few more boars for every player.

**Vitruvius:** `number_of_objects` was 2 and is now 4. `set_place_for_every_player` gives it to all alike, so the game stays fair.

This goes out:

```rms
create_object BOAR
{
  number_of_objects 2
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 16
}
```

and this comes in:

```rms
create_object BOAR
{
  number_of_objects 4
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 16
}
```

> **They ask:** Done! Can I have all of it in one piece?

**Vitruvius:** > *[Map of 7,640 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_terrain FOREST`: `number_of_clumps 20` became `number_of_clumps 30`
- `create_object DEER`: `min_distance_to_players 12` became `min_distance_to_players 9`, `max_distance_to_players 16` became `max_distance_to_players 13`
- `create_object BOAR`: `number_of_objects 2` became `number_of_objects 4`

I have read it, not played it.

---

### 99

> **They ask:** There is too little wood. Look at `PINE_FOREST`.
>
> > *[Map of 5,372 characters, whole in the lesson itself.]*

**Vitruvius:** `land_percent` was 4 and is now 6. It is a share of the whole map, divided among the clumps, and only ground of `GRASS` can become wood. The number is my choice; change it as you like.

This goes out:

```rms
create_terrain PINE_FOREST
{
base_terrain GRASS
land_percent 4
number_of_clumps 8
set_avoid_player_start_areas
set_scale_by_groups
}
```

and this comes in:

```rms
create_terrain PINE_FOREST
{
base_terrain GRASS
land_percent 6
number_of_clumps 8
set_avoid_player_start_areas
set_scale_by_groups
}
```

> **They ask:** Thank you. The hills should rise at most 3 steps, not 4.

**Vitruvius:** The number behind `create_elevation` is the greatest height. It was 4 and is now 3.

This goes out:

```rms
create_elevation 4
{
base_terrain GRASS
number_of_clumps 10
number_of_tiles 1000
set_scale_by_groups
set_scale_by_size
}
```

and this comes in:

```rms
create_elevation 3
{
base_terrain GRASS
number_of_clumps 10
number_of_tiles 1000
set_scale_by_groups
set_scale_by_size
}
```

> **They ask:** Next: The wolves eat my villagers in the first minute. Keep them away from the towns.

**Vitruvius:** `min_distance_to_players` was 40 and is now 45. They begin that far away; they may still walk nearer.

This goes out:

```rms
create_object WOLF
{
number_of_groups 3
number_of_objects 1
set_loose_grouping
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 10
min_distance_to_players 40
}
```

and this comes in:

```rms
create_object WOLF
{
number_of_groups 3
number_of_objects 1
set_loose_grouping
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 10
min_distance_to_players 45
}
```

> **They ask:** Put `create_terrain PINE_FOREST` back the way it was, and keep the rest.

**Vitruvius:** As it was, and the rest stays:

This goes out:

```rms
create_terrain PINE_FOREST
{
base_terrain GRASS
land_percent 6
number_of_clumps 8
set_avoid_player_start_areas
set_scale_by_groups
}
```

and this comes in:

```rms
create_terrain PINE_FOREST
{
base_terrain GRASS
land_percent 4
number_of_clumps 8
set_avoid_player_start_areas
set_scale_by_groups
}
```

> **They ask:** That is all. Give me the complete file.

**Vitruvius:** > *[Map of 5,372 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_elevation 4`: `create_elevation 4` became `create_elevation 3`
- `create_object WOLF`: `min_distance_to_players 40` became `min_distance_to_players 45`

I have read it, not played it.

---

### 100

> **They ask:** In my Rubicon map five soldiers count as a crossing. That is a patrol, not a legion. Make it ten.
>
> `rubicon.xs`:
>
> ```xs
> // The Rubicon, for the map: tells everyone who has crossed, and pays the legion once.
> // The map script loads this file with #includeXS.
>
> include "river.xs";
>
> const int LEGION_PAY = 300;      // gold for a player's first crossing
>
> int crossedBefore = -1;
> int nextPlayer = 1;              // one player is examined each second, to keep the game smooth
>
> rule rubiconWatch
>     active
>     minInterval 1
>     maxInterval 1
> {
>     if (riverReady == false) {
>         setUpRiver();
>         crossedBefore = xsArrayCreateInt(9, 0, "rubiconCrossed");
>         xsChatData("This is the Rubicon. Whoever leads %d soldiers across it, begins a war.", LEGION);
>     }
>     if (xsGetPlayerInGame(nextPlayer)) {
>         if (xsArrayGetInt(crossedBefore, nextPlayer) == 0) {
>             if (hasCrossed(nextPlayer)) {
>                 xsArraySetInt(crossedBefore, nextPlayer, 1);
>                 xsSetPlayerAttribute(nextPlayer, cAttributeGold, xsPlayerAttribute(nextPlayer, cAttributeGold) + LEGION_PAY);
>                 xsChatData("Alea iacta est! Player %d has crossed the Rubicon.", nextPlayer);
>             }
>         }
>     }
>     nextPlayer = nextPlayer + 1;
>     if (nextPlayer > 8) {
>         nextPlayer = 1;
>     }
> }
> ```
>
> `river.xs`:
>
> > *[File of 3,341 characters, whole in the lesson itself.]*

**Vitruvius:** One number, in the file that both the map and the computer opponent include.

In `river.xs` this goes out:

```xs
const int LEGION = 5; 
```

and this comes in:

```xs
const int LEGION = 10; 
```

The message at the start says ten by itself, because it reads `LEGION`. Put the new file into the `xs` folder of the mod, and Senatus will count to ten as well.

> **They ask:** And pay them better.

**Vitruvius:** 500 gold instead of 300. The number is my choice. It is paid once for each player.

In `rubicon.xs` this goes out:

```xs
const int LEGION_PAY = 300; 
```

and this comes in:

```xs
const int LEGION_PAY = 500; 
```

> **They ask:** Could the script also tell Senatus directly who crossed? Then he would not have to look himself.

**Vitruvius:** No. Every computer opponent runs its XS apart from the map, with its own variables. What `rubicon.xs` writes, Senatus never sees, and no error would tell you. That is why he includes `river.xs` and looks for himself. Leave it so.

> **They ask:** Fine. 500 is too much after all, put it back.

**Vitruvius:** Back to 300, as it was. The ten soldiers stay.

In `rubicon.xs` this goes out:

```xs
const int LEGION_PAY = 500; 
```

and this comes in:

```xs
const int LEGION_PAY = 300; 
```

> **They ask:** Give me what has changed in the end.

**Vitruvius:** Only one file differs from what you sent, for the pay is again what it was:

`river.xs`:

> *[File of 3,342 characters, whole in the lesson itself.]*

I have read it, not played it.

---

### 101

> **They ask:** `PINE_FOREST` should stand in 24 pieces, not 12.
>
> > *[Map of 10,301 characters, whole in the lesson itself.]*

**Vitruvius:** `number_of_clumps` was 12 and is now 24. The trees stay about as many: the same ground is divided into more pieces, so each is smaller. `set_scale_by_groups` still multiplies the number on larger maps.

This goes out:

```rms
create_terrain PINE_FOREST
{
  base_terrain DIRT2
  land_percent 5
  number_of_clumps 12
  set_scale_by_groups
  set_avoid_player_start_areas
}
```

and this comes in:

```rms
create_terrain PINE_FOREST
{
  base_terrain DIRT2
  land_percent 5
  number_of_clumps 24
  set_scale_by_groups
  set_avoid_player_start_areas
}
```

> **They ask:** Not quite so far, please.

**Vitruvius:** Then 18. That lies between 12, which you had, and 24.

This goes out:

```rms
create_terrain PINE_FOREST
{
  base_terrain DIRT2
  land_percent 5
  number_of_clumps 24
  set_scale_by_groups
  set_avoid_player_start_areas
}
```

and this comes in:

```rms
create_terrain PINE_FOREST
{
  base_terrain DIRT2
  land_percent 5
  number_of_clumps 18
  set_scale_by_groups
  set_avoid_player_start_areas
}
```

> **They ask:** Next: Bring the deer nearer to the towns.

**Vitruvius:** The ring was 18 to 24 tiles and is now 14 to 20. I moved both numbers: if the least were greater than the most, nothing would be placed at all. The number is my choice; change it as you like.

This goes out:

```rms
create_object DEER
{
  number_of_objects 4
  set_place_for_every_player
  set_gaia_object_only
  set_loose_grouping
  min_distance_to_players 18
  max_distance_to_players 24
}
```

and this comes in:

```rms
create_object DEER
{
  number_of_objects 4
  set_place_for_every_player
  set_gaia_object_only
  set_loose_grouping
  min_distance_to_players 14
  max_distance_to_players 20
}
```

> **They ask:** Put it all together for me.

**Vitruvius:** > *[Map of 10,301 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_terrain PINE_FOREST`: `number_of_clumps 12` became `number_of_clumps 18`
- `create_object DEER`: `min_distance_to_players 18` became `min_distance_to_players 14`, `max_distance_to_players 24` became `max_distance_to_players 20`

I have read it, not played it.

---

### 102

> **They ask:** The stone should lie 20 to 24 tiles from the town.
>
> > *[Map of 5,564 characters, whole in the lesson itself.]*

**Vitruvius:** The ring was 14 to 18 tiles and is now 20 to 24. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

This goes out:

```rms
create_object STONE
{
number_of_objects 5
number_of_groups 2
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 14
max_distance_to_players 18
min_distance_group_placement 8
}
```

and this comes in:

```rms
create_object STONE
{
number_of_objects 5
number_of_groups 2
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 20
max_distance_to_players 24
min_distance_group_placement 8
}
```

> **They ask:** Good. A few more berry bushes for every player.

**Vitruvius:** `number_of_objects` was 5 and is now 8. `set_place_for_every_player` gives it to all alike, so the game stays fair. The number is my choice; change it as you like.

This goes out:

```rms
create_object FORAGE
{
number_of_objects 5
number_of_groups 1
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 10
max_distance_to_players 12
min_distance_group_placement 6
}
```

and this comes in:

```rms
create_object FORAGE
{
number_of_objects 8
number_of_groups 1
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 10
max_distance_to_players 12
min_distance_group_placement 6
}
```

> **They ask:** Before we go on: which changes are in it now?

**Vitruvius:** These, compared with the map you sent:

- `create_object STONE`: `min_distance_to_players 14` became `min_distance_to_players 20`, `max_distance_to_players 18` became `max_distance_to_players 24`
- `create_object FORAGE`: `number_of_objects 5` became `number_of_objects 8`

> **They ask:** ok. The relics must lie at least 33 tiles from every town.

**Vitruvius:** `min_distance_to_players` was 25 and is now 33. It is measured from the middle of each player's land. On a small map, too great a distance leaves no room and relics go missing, so count them on the smallest size you play.

This goes out:

```rms
create_object RELIC
{
number_of_objects 5
min_distance_to_players 25
min_distance_group_placement 5
temp_min_distance_group_placement 20
}
```

and this comes in:

```rms
create_object RELIC
{
number_of_objects 5
min_distance_to_players 33
min_distance_group_placement 5
temp_min_distance_group_placement 20
}
```

> **They ask:** No, `create_object STONE` should be as in my own map again.

**Vitruvius:** As it was, and the rest stays:

This goes out:

```rms
create_object STONE
{
number_of_objects 5
number_of_groups 2
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 20
max_distance_to_players 24
min_distance_group_placement 8
}
```

and this comes in:

```rms
create_object STONE
{
number_of_objects 5
number_of_groups 2
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 14
max_distance_to_players 18
min_distance_group_placement 8
}
```

> **They ask:** Done! Can I have all of it in one piece?

**Vitruvius:** > *[Map of 5,564 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_object FORAGE`: `number_of_objects 5` became `number_of_objects 8`
- `create_object RELIC`: `min_distance_to_players 25` became `min_distance_to_players 33`

I have read it, not played it.

---

### 103

> **They ask:** Bring the deer farther from the towns.
>
> > *[Map of 12,945 characters, whole in the lesson itself.]*

**Vitruvius:** The ring was 14 to 30 tiles and is now 17 to 33. I moved both numbers: if the least were greater than the most, nothing would be placed at all. The number is my choice; change it as you like.

This goes out:

```rms
create_object DEER
{
  number_of_objects          4
  group_variance             1
  group_placement_radius     3
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    14
  max_distance_to_players    30
}
```

and this comes in:

```rms
create_object DEER
{
  number_of_objects          4
  group_variance             1
  group_placement_radius     3
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    17
  max_distance_to_players    33
}
```

> **They ask:** And another thing. I want fewer but larger woods. Look at `PALM_DESERT`.

**Vitruvius:** `number_of_clumps` was 15 and is now 5. The trees stay about as many: the same ground is divided into fewer, so each wood is larger. `set_scale_by_groups` still multiplies the number on larger maps.

This goes out:

```rms
create_terrain PALM_DESERT
{
  base_terrain                   GRASS
  spacing_to_other_terrain_types 5
  land_percent                   5
  number_of_clumps               15
  set_scale_by_groups
  set_avoid_player_start_areas
}
```

and this comes in:

```rms
create_terrain PALM_DESERT
{
  base_terrain                   GRASS
  spacing_to_other_terrain_types 5
  land_percent                   5
  number_of_clumps               5
  set_scale_by_groups
  set_avoid_player_start_areas
}
```

> **They ask:** Half of that would do.

**Vitruvius:** Then 10. That lies between 15, which you had, and 5.

This goes out:

```rms
create_terrain PALM_DESERT
{
  base_terrain                   GRASS
  spacing_to_other_terrain_types 5
  land_percent                   5
  number_of_clumps               5
  set_scale_by_groups
  set_avoid_player_start_areas
}
```

and this comes in:

```rms
create_terrain PALM_DESERT
{
  base_terrain                   GRASS
  spacing_to_other_terrain_types 5
  land_percent                   5
  number_of_clumps               10
  set_scale_by_groups
  set_avoid_player_start_areas
}
```

> **They ask:** I am content. The whole script, please.

**Vitruvius:** > *[Map of 12,945 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_object DEER`: `min_distance_to_players 14` became `min_distance_to_players 17`, `max_distance_to_players 30` became `max_distance_to_players 33`
- `create_terrain PALM_DESERT`: `number_of_clumps 15` became `number_of_clumps 10`

I have read it, not played it.

---

### 104

> **They ask:** I want 11 relics instead of 5.
>
> > *[Map of 11,818 characters, whole in the lesson itself.]*

**Vitruvius:** `number_of_objects` was 5 and is now 11.

This goes out:

```rms
create_object RELIC
{
   number_of_objects            5
   min_distance_to_players     25
   temp_min_distance_group_placement 20
}
```

and this comes in:

```rms
create_object RELIC
{
   number_of_objects            11
   min_distance_to_players     25
   temp_min_distance_group_placement 20
}
```

> **They ask:** And another thing. Bring the deer nearer to the towns.

**Vitruvius:** The ring was 14 to 30 tiles and is now 11 to 27. I moved both numbers: if the least were greater than the most, nothing would be placed at all. The number is my choice; change it as you like.

This goes out:

```rms
create_object DEER
{
  number_of_objects 4
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 30
}
```

and this comes in:

```rms
create_object DEER
{
  number_of_objects 4
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 11
  max_distance_to_players 27
}
```

> **They ask:** ok. There is too little wood. Look at `FOREST`.

**Vitruvius:** `land_percent` was 15 and is now 17. It is a share of the whole map, divided among the clumps, and only ground of `GRASS3` can become wood.

This goes out:

```rms
create_terrain FOREST
{
  base_terrain GRASS3
  land_percent 15
  number_of_clumps 24
  set_scale_by_groups
  set_avoid_player_start_areas
}
```

and this comes in:

```rms
create_terrain FOREST
{
  base_terrain GRASS3
  land_percent 17
  number_of_clumps 24
  set_scale_by_groups
  set_avoid_player_start_areas
}
```

> **They ask:** Remind me: what is different from my first version?

**Vitruvius:** These, compared with the map you sent:

- `create_object RELIC`: `number_of_objects 5` became `number_of_objects 11`
- `create_object DEER`: `min_distance_to_players 14` became `min_distance_to_players 11`, `max_distance_to_players 30` became `max_distance_to_players 27`
- `create_terrain FOREST`: `land_percent 15` became `land_percent 17`

> **They ask:** No, `create_object RELIC` should be as in my own map again.

**Vitruvius:** As it was, and the rest stays:

This goes out:

```rms
create_object RELIC
{
   number_of_objects            11
   min_distance_to_players     25
   temp_min_distance_group_placement 20
}
```

and this comes in:

```rms
create_object RELIC
{
   number_of_objects            5
   min_distance_to_players     25
   temp_min_distance_group_placement 20
}
```

> **They ask:** I am content. The whole script, please.

**Vitruvius:** > *[Map of 11,818 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_object DEER`: `min_distance_to_players 14` became `min_distance_to_players 11`, `max_distance_to_players 30` became `max_distance_to_players 27`
- `create_terrain FOREST`: `land_percent 15` became `land_percent 17`

I have read it, not played it.

---

### 105

> **They ask:** The stone should lie 9 to 11 tiles from the town.
>
> > *[Map of 6,660 characters, whole in the lesson itself.]*

**Vitruvius:** The ring was 6 to 8 tiles and is now 9 to 11. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

This goes out:

```rms
create_object STONE
{
  number_of_groups 1
  number_of_objects 2
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
  min_distance_group_placement 1
max_distance_to_other_zones 1
}
```

and this comes in:

```rms
create_object STONE
{
  number_of_groups 1
  number_of_objects 2
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 11
  min_distance_group_placement 1
max_distance_to_other_zones 1
}
```

> **They ask:** And another thing. Change the shore fish from 25 to 50.

**Vitruvius:** `number_of_objects` was 25 and is now 50. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.

This goes out:

```rms
create_object SHORE_FISH
{
  number_of_objects 25
     set_scaling_to_map_size
     min_distance_group_placement 5
     set_gaia_object_only
}
```

and this comes in:

```rms
create_object SHORE_FISH
{
  number_of_objects 50
     set_scaling_to_map_size
     min_distance_group_placement 5
     set_gaia_object_only
}
```

> **They ask:** The map will not load any more. This is what I typed:
>
> ```rms
> create_object SHORE_FISH
> {
>   number_of_objects 50
>      set_scaling_to_map_size
>      min_distance_group_placement 5
>      set_gaia_object_only
> ```

**Vitruvius:** The closing brace is missing at the end, so the block never closes. So it should stand:

```rms
create_object SHORE_FISH
{
  number_of_objects 50
     set_scaling_to_map_size
     min_distance_group_placement 5
     set_gaia_object_only
}
```

> **They ask:** The relics must lie at least 33 tiles from every town.

**Vitruvius:** `min_distance_to_players` was 25 and is now 33. It is measured from the middle of each player's land. On a small map, too great a distance leaves no room and relics go missing, so count them on the smallest size you play.

This goes out:

```rms
create_object RELIC
{
   number_of_objects            5
   min_distance_to_players     25
   temp_min_distance_group_placement 20
}
```

and this comes in:

```rms
create_object RELIC
{
   number_of_objects            5
   min_distance_to_players     33
   temp_min_distance_group_placement 20
}
```

> **They ask:** And another thing. The players have too little land of their own.

**Vitruvius:** `land_percent` was 10 and is now 13. That is for all players together: with eight, each has an eighth of it. The number is my choice; change it as you like.

This goes out:

```rms
create_player_lands
{
  terrain_type GRASS2
  land_percent 10
  border_fuzziness 100
base_size 7
bottom_border 5
top_border 5
left_border 5
right_border 5
set_zone_by_team
other_zone_avoidance_distance 8
}
```

and this comes in:

```rms
create_player_lands
{
  terrain_type GRASS2
  land_percent 13
  border_fuzziness 100
base_size 7
bottom_border 5
top_border 5
left_border 5
right_border 5
set_zone_by_team
other_zone_avoidance_distance 8
}
```

> **They ask:** whole file pls

**Vitruvius:** > *[Map of 6,661 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_object STONE`: `min_distance_to_players 6` became `min_distance_to_players 9`, `max_distance_to_players 8` became `max_distance_to_players 11`
- `create_object SHORE_FISH`: `number_of_objects 25` became `number_of_objects 50`
- `create_object RELIC`: `min_distance_to_players 25` became `min_distance_to_players 33`
- `create_player_lands`: `land_percent 10` became `land_percent 13`

I have read it, not played it.

---

[Back to the list](README.md)
