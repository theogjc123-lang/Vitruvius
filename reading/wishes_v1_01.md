# Several wishes in a row about one map, page 1 of 6

### 1

> **They ask:** A few more boars for every player.
>
> > *[Map of 7,703 characters, whole in the lesson itself.]*

**Vitruvius:** `number_of_objects` was 2 and is now 3. `set_place_for_every_player` gives it to all alike, so the game stays fair. The number is my choice; change it as you like.

This goes out:

```rms
create_object BOAR
{
  number_of_objects 2
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 16
  max_distance_to_players 22
}
```

and this comes in:

```rms
create_object BOAR
{
  number_of_objects 3
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 16
  max_distance_to_players 22
}
```

> **They ask:** Next: Fewer relics, please.

**Vitruvius:** `number_of_objects` was 10 and is now 9. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.

This goes out:

```rms
create_object RELIC /* in center */
{
  number_of_objects 10
  set_gaia_object_only
  terrain_to_place_on DIRT_SNOW
  temp_min_distance_group_placement 3
  set_scaling_to_map_size
}
```

and this comes in:

```rms
create_object RELIC /* in center */
{
  number_of_objects 9
  set_gaia_object_only
  terrain_to_place_on DIRT_SNOW
  temp_min_distance_group_placement 3
  set_scaling_to_map_size
}
```

> **They ask:** Nice. Change the shore fish from 100 to 200.

**Vitruvius:** `number_of_objects` was 100 and is now 200.

This goes out:

```rms
create_object SHORE_FISH
{
  number_of_objects 100
  temp_min_distance_group_placement 5
}
```

and this comes in:

```rms
create_object SHORE_FISH
{
  number_of_objects 200
  temp_min_distance_group_placement 5
}
```

> **They ask:** What have we changed so far?

**Vitruvius:** These, compared with the map you sent:

- `create_object BOAR`: `number_of_objects 2` became `number_of_objects 3`
- `create_object RELIC`: `number_of_objects 10` became `number_of_objects 9`
- `create_object SHORE_FISH`: `number_of_objects 100` became `number_of_objects 200`

> **They ask:** I liked `create_object BOAR` better as it was. Undo that one only.

**Vitruvius:** As it was, and the rest stays:

This goes out:

```rms
create_object BOAR
{
  number_of_objects 3
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 16
  max_distance_to_players 22
}
```

and this comes in:

```rms
create_object BOAR
{
  number_of_objects 2
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 16
  max_distance_to_players 22
}
```

> **They ask:** Then hand me the finished map.

**Vitruvius:** > *[Map of 7,702 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_object RELIC`: `number_of_objects 10` became `number_of_objects 9`
- `create_object SHORE_FISH`: `number_of_objects 100` became `number_of_objects 200`

I have read it, not played it.

---

### 2

> **They ask:** The deer should lie 14 to 20 tiles from the town.
>
> > *[Map of 7,160 characters, whole in the lesson itself.]*

**Vitruvius:** The ring was 18 to 24 tiles and is now 14 to 20. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

This goes out:

```rms
create_object DEER
{
number_of_objects 4
group_placement_radius 3
set_loose_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 18
max_distance_to_players 24
}
```

and this comes in:

```rms
create_object DEER
{
number_of_objects 4
group_placement_radius 3
set_loose_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 14
max_distance_to_players 20
}
```

> **They ask:** I want 11 relics instead of 5.

**Vitruvius:** `number_of_objects` was 5 and is now 11.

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
number_of_objects 11
min_distance_to_players 25
min_distance_group_placement 5
temp_min_distance_group_placement 20
}
```

> **They ask:** Half of that would do.

**Vitruvius:** Then 8. That lies between 5, which you had, and 11.

This goes out:

```rms
create_object RELIC
{
number_of_objects 11
min_distance_to_players 25
min_distance_group_placement 5
temp_min_distance_group_placement 20
}
```

and this comes in:

```rms
create_object RELIC
{
number_of_objects 8
min_distance_to_players 25
min_distance_group_placement 5
temp_min_distance_group_placement 20
}
```

> **They ask:** Nice. Set the wolves from 2 to 4.

**Vitruvius:** `number_of_groups` was 2 and is now 4. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.

This goes out:

```rms
create_object WOLF
{
number_of_groups 2
number_of_objects 1
set_loose_grouping
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 20
min_distance_to_players 40
min_distance_group_placement 12
}
```

and this comes in:

```rms
create_object WOLF
{
number_of_groups 4
number_of_objects 1
set_loose_grouping
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 20
min_distance_to_players 40
min_distance_group_placement 12
}
```

> **They ask:** The map will not load any more. This is what I typed:
>
> ```rms
> create_object WOLF
> {
> number_of_groups 4
> number_of_objects 1
> set_loose_grouping
> set_scaling_to_map_size
> set_gaia_object_only
> temp_min_distance_group_placement 20
> min_distance_to_players 40
> min_distance_group_placement 12
> ```

**Vitruvius:** The closing brace is missing at the end, so the block never closes. So it should stand:

```rms
create_object WOLF
{
number_of_groups 4
number_of_objects 1
set_loose_grouping
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 20
min_distance_to_players 40
min_distance_group_placement 12
}
```

> **They ask:** Thank you. The berry bushes should lie 7 to 8 tiles from the town.

**Vitruvius:** The ring was 11 to 12 tiles and is now 7 to 8.

This goes out:

```rms
create_object FORAGE
{
number_of_objects 6
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 11
max_distance_to_players 12
min_distance_group_placement 5
}
```

and this comes in:

```rms
create_object FORAGE
{
number_of_objects 6
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 7
max_distance_to_players 8
min_distance_group_placement 5
}
```

> **They ask:** That is all. Give me the complete file.

**Vitruvius:** > *[Map of 7,158 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_object DEER`: `min_distance_to_players 18` became `min_distance_to_players 14`, `max_distance_to_players 24` became `max_distance_to_players 20`
- `create_object RELIC`: `number_of_objects 5` became `number_of_objects 8`
- `create_object WOLF`: `number_of_groups 2` became `number_of_groups 4`
- `create_object FORAGE`: `min_distance_to_players 11` became `min_distance_to_players 7`, `max_distance_to_players 12` became `max_distance_to_players 8`

I have read it, not played it.

---

### 3

> **They ask:** The relics lie too near the towns. Push them out.
>
> > *[Map of 7,160 characters, whole in the lesson itself.]*

**Vitruvius:** `min_distance_to_players` was 25 and is now 35. It is measured from the middle of each player's land. On a small map, too great a distance leaves no room and relics go missing, so count them on the smallest size you play. The number is my choice; change it as you like.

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
min_distance_to_players 35
min_distance_group_placement 5
temp_min_distance_group_placement 20
}
```

> **They ask:** Half of that would do.

**Vitruvius:** Then 30. That lies between 25, which you had, and 35.

This goes out:

```rms
create_object RELIC
{
number_of_objects 5
min_distance_to_players 35
min_distance_group_placement 5
temp_min_distance_group_placement 20
}
```

and this comes in:

```rms
create_object RELIC
{
number_of_objects 5
min_distance_to_players 30
min_distance_group_placement 5
temp_min_distance_group_placement 20
}
```

> **They ask:** Thank you. The berry bushes should lie 7 to 8 tiles from the town.

**Vitruvius:** The ring was 11 to 12 tiles and is now 7 to 8. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

This goes out:

```rms
create_object FORAGE
{
number_of_objects 6
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 11
max_distance_to_players 12
min_distance_group_placement 5
}
```

and this comes in:

```rms
create_object FORAGE
{
number_of_objects 6
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 7
max_distance_to_players 8
min_distance_group_placement 5
}
```

> **They ask:** Done! Can I have all of it in one piece?

**Vitruvius:** > *[Map of 7,158 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_object RELIC`: `min_distance_to_players 25` became `min_distance_to_players 30`
- `create_object FORAGE`: `min_distance_to_players 11` became `min_distance_to_players 7`, `max_distance_to_players 12` became `max_distance_to_players 8`

I have read it, not played it.

---

### 4

> **They ask:** Set the wolves from 2 to 1.
>
> > *[Map of 5,827 characters, whole in the lesson itself.]*

**Vitruvius:** `number_of_groups` was 2 and is now 1. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.

This goes out:

```rms
create_object WOLF
{
terrain_to_place_on GRASS
number_of_groups 2
number_of_objects 1
set_loose_grouping
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 10
}
```

and this comes in:

```rms
create_object WOLF
{
terrain_to_place_on GRASS
number_of_groups 1
number_of_objects 1
set_loose_grouping
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 10
}
```

> **They ask:** Thank you. Every player should have 2 deer here, not 4.

**Vitruvius:** `number_of_objects` was 4 and is now 2. `set_place_for_every_player` gives it to all alike, so the game stays fair.

This goes out:

```rms
create_object DEER
{
number_of_objects 4
group_placement_radius 3
set_loose_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 13
max_distance_to_players 18
max_distance_to_other_zones 3
}
```

and this comes in:

```rms
create_object DEER
{
number_of_objects 2
group_placement_radius 3
set_loose_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 13
max_distance_to_players 18
max_distance_to_other_zones 3
}
```

> **They ask:** You went too far there. Meet me in the middle.

**Vitruvius:** Then 3. That lies between 4, which you had, and 2.

This goes out:

```rms
create_object DEER
{
number_of_objects 2
group_placement_radius 3
set_loose_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 13
max_distance_to_players 18
max_distance_to_other_zones 3
}
```

and this comes in:

```rms
create_object DEER
{
number_of_objects 3
group_placement_radius 3
set_loose_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 13
max_distance_to_players 18
max_distance_to_other_zones 3
}
```

> **They ask:** Before we go on: which changes are in it now?

**Vitruvius:** These, compared with the map you sent:

- `create_object WOLF`: `number_of_groups 2` became `number_of_groups 1`
- `create_object DEER`: `number_of_objects 4` became `number_of_objects 3`

> **They ask:** Good. Each pile of this gold should hold 100 less.

**Vitruvius:** `resource_delta -100` changes what each pile holds; the number of piles stays. Look at it in a real game, for a test from the scenario editor does not show it.

This goes out:

```rms
create_object GOLD
{
number_of_objects 7
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 11
max_distance_to_players 15
min_distance_group_placement 4
max_distance_to_other_zones 3
}
```

and this comes in:

```rms
create_object GOLD
{
number_of_objects 7
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 11
max_distance_to_players 15
min_distance_group_placement 4
max_distance_to_other_zones 3
resource_delta -100
}
```

> **They ask:** Put it all together for me.

**Vitruvius:** > *[Map of 5,847 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_object WOLF`: `number_of_groups 2` became `number_of_groups 1`
- `create_object DEER`: `number_of_objects 4` became `number_of_objects 3`
- `create_object GOLD`: `resource_delta -100` is new

I have read it, not played it.

---

### 5

> **They ask:** Bring the gold nearer to the towns.
>
> > *[Map of 5,828 characters, whole in the lesson itself.]*

**Vitruvius:** The ring was 12 to 15 tiles and is now 9 to 12. I moved both numbers: if the least were greater than the most, nothing would be placed at all. The number is my choice; change it as you like.

This goes out:

```rms
create_object GOLD
{
number_of_objects 6
number_of_groups 2
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 12
max_distance_to_players 15
min_distance_group_placement 7
temp_min_distance_group_placement 9
}
```

and this comes in:

```rms
create_object GOLD
{
number_of_objects 6
number_of_groups 2
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 9
max_distance_to_players 12
min_distance_group_placement 7
temp_min_distance_group_placement 9
}
```

> **They ask:** Next: The stone should lie 20 to 23 tiles from the town.

**Vitruvius:** The ring was 14 to 17 tiles and is now 20 to 23.

This goes out:

```rms
create_object STONE
{
number_of_objects 4
number_of_groups 2
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 14
max_distance_to_players 17
min_distance_group_placement 7
temp_min_distance_group_placement 9
}
```

and this comes in:

```rms
create_object STONE
{
number_of_objects 4
number_of_groups 2
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 20
max_distance_to_players 23
min_distance_group_placement 7
temp_min_distance_group_placement 9
}
```

> **They ask:** The relics must lie at least 40 tiles from every town.

**Vitruvius:** `min_distance_to_players` was 25 and is now 40. It is measured from the middle of each player's land. On a small map, too great a distance leaves no room and relics go missing, so count them on the smallest size you play.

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
min_distance_to_players 40
min_distance_group_placement 5
temp_min_distance_group_placement 20
}
```

> **They ask:** Half of that would do.

**Vitruvius:** Then 32. That lies between 25, which you had, and 40.

This goes out:

```rms
create_object RELIC
{
number_of_objects 5
min_distance_to_players 40
min_distance_group_placement 5
temp_min_distance_group_placement 20
}
```

and this comes in:

```rms
create_object RELIC
{
number_of_objects 5
min_distance_to_players 32
min_distance_group_placement 5
temp_min_distance_group_placement 20
}
```

> **They ask:** Put `create_object GOLD` back the way it was, and keep the rest.

**Vitruvius:** As it was, and the rest stays:

This goes out:

```rms
create_object GOLD
{
number_of_objects 6
number_of_groups 2
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 9
max_distance_to_players 12
min_distance_group_placement 7
temp_min_distance_group_placement 9
}
```

and this comes in:

```rms
create_object GOLD
{
number_of_objects 6
number_of_groups 2
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 12
max_distance_to_players 15
min_distance_group_placement 7
temp_min_distance_group_placement 9
}
```

> **They ask:** I am content. The whole script, please.

**Vitruvius:** > *[Map of 5,828 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_object STONE`: `min_distance_to_players 14` became `min_distance_to_players 20`, `max_distance_to_players 17` became `max_distance_to_players 23`
- `create_object RELIC`: `min_distance_to_players 25` became `min_distance_to_players 32`

I have read it, not played it.

---

### 6

> **They ask:** The hills should rise at most 6 steps, not 3.
>
> > *[Map of 11,818 characters, whole in the lesson itself.]*

**Vitruvius:** The number behind `create_elevation` is the greatest height. It was 3 and is now 6. Hills on little ground cannot rise so high, so a few stay lower.

This goes out:

```rms
create_elevation 3
{
  base_terrain GRASS3
  number_of_tiles 2500
  number_of_clumps 24
  set_scale_by_groups
}
```

and this comes in:

```rms
create_elevation 6
{
  base_terrain GRASS3
  number_of_tiles 2500
  number_of_clumps 24
  set_scale_by_groups
}
```

> **They ask:** ok. The deer should lie 11 to 27 tiles from the town.

**Vitruvius:** The ring was 14 to 30 tiles and is now 11 to 27. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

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

> **They ask:** Before we go on: which changes are in it now?

**Vitruvius:** These, compared with the map you sent:

- `create_elevation 3`: `create_elevation 3` became `create_elevation 6`
- `create_object DEER`: `min_distance_to_players 14` became `min_distance_to_players 11`, `max_distance_to_players 30` became `max_distance_to_players 27`

> **They ask:** Put it all together for me.

**Vitruvius:** > *[Map of 11,818 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_elevation 3`: `create_elevation 3` became `create_elevation 6`
- `create_object DEER`: `min_distance_to_players 14` became `min_distance_to_players 11`, `max_distance_to_players 30` became `max_distance_to_players 27`

I have read it, not played it.

---

### 7

> **They ask:** Every player should have 7 berry bushes here, not 6.
>
> > *[Map of 11,288 characters, whole in the lesson itself.]*

**Vitruvius:** `number_of_objects` was 6 and is now 7. `set_place_for_every_player` gives it to all alike, so the game stays fair.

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
  number_of_objects          7
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    12
  min_distance_group_placement  6
}
```

> **They ask:** And another thing. I want 7 relics instead of 5.

**Vitruvius:** `number_of_objects` was 5 and is now 7.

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
   number_of_objects            7
   min_distance_to_players     25
   temp_min_distance_group_placement 20
}
```

> **They ask:** You went too far there. Meet me in the middle.

**Vitruvius:** Then 6. That lies between 5, which you had, and 7.

This goes out:

```rms
create_object RELIC
{
   number_of_objects            7
   min_distance_to_players     25
   temp_min_distance_group_placement 20
}
```

and this comes in:

```rms
create_object RELIC
{
   number_of_objects            6
   min_distance_to_players     25
   temp_min_distance_group_placement 20
}
```

> **They ask:** Good. Change `PALM_DESERT` from 22 to 20 percent.

**Vitruvius:** `land_percent` was 22 and is now 20. It is a share of the whole map, divided among the clumps, and only ground of `DESERT` can become wood.

This goes out:

```rms
create_terrain PALM_DESERT
{
  base_terrain DESERT
  land_percent 22
  number_of_clumps 32
  set_scale_by_groups
  set_avoid_player_start_areas
}
```

and this comes in:

```rms
create_terrain PALM_DESERT
{
  base_terrain DESERT
  land_percent 20
  number_of_clumps 32
  set_scale_by_groups
  set_avoid_player_start_areas
}
```

> **They ask:** Put it all together for me.

**Vitruvius:** > *[Map of 11,288 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_object FORAGE`: `number_of_objects 6` became `number_of_objects 7`
- `create_object RELIC`: `number_of_objects 5` became `number_of_objects 6`
- `create_terrain PALM_DESERT`: `land_percent 22` became `land_percent 20`

I have read it, not played it.

---

### 8

> **They ask:** Change the shore fish from 25 to 50.
>
> > *[Map of 11,184 characters, whole in the lesson itself.]*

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

> **They ask:** Half of that would do.

**Vitruvius:** Then 37. That lies between 25, which you had, and 50.

This goes out:

```rms
create_object SHORE_FISH
{
  number_of_objects 50
     set_scaling_to_map_size
     min_distance_group_placement 5
     set_gaia_object_only
}
```

and this comes in:

```rms
create_object SHORE_FISH
{
  number_of_objects 37
     set_scaling_to_map_size
     min_distance_group_placement 5
     set_gaia_object_only
}
```

> **They ask:** Good. Every player should have 7 deer here, not 4.

**Vitruvius:** `number_of_objects` was 4 and is now 7. `set_place_for_every_player` gives it to all alike, so the game stays fair.

This goes out:

```rms
create_object DEER
{
number_of_objects 4
number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 22
}
```

and this comes in:

```rms
create_object DEER
{
number_of_objects 7
number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 22
}
```

> **They ask:** The boars should lie 9 to 19 tiles from the town.

**Vitruvius:** The ring was 12 to 22 tiles and is now 9 to 19. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

This goes out:

```rms
create_object BOAR
{
   number_of_objects 1
number_of_groups 2
set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 22
}
```

and this comes in:

```rms
create_object BOAR
{
   number_of_objects 1
number_of_groups 2
set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 19
}
```

> **They ask:** Before we go on: which changes are in it now?

**Vitruvius:** These, compared with the map you sent:

- `create_object SHORE_FISH`: `number_of_objects 25` became `number_of_objects 37`
- `create_object DEER`: `number_of_objects 4` became `number_of_objects 7`
- `create_object BOAR`: `min_distance_to_players 12` became `min_distance_to_players 9`, `max_distance_to_players 22` became `max_distance_to_players 19`

> **They ask:** Now the whole map, please.

**Vitruvius:** > *[Map of 11,183 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_object SHORE_FISH`: `number_of_objects 25` became `number_of_objects 37`
- `create_object DEER`: `number_of_objects 4` became `number_of_objects 7`
- `create_object BOAR`: `min_distance_to_players 12` became `min_distance_to_players 9`, `max_distance_to_players 22` became `max_distance_to_players 19`

I have read it, not played it.

---

### 9

> **They ask:** Every player should have 3 deer here, not 4.
>
> > *[Map of 10,635 characters, whole in the lesson itself.]*

**Vitruvius:** `number_of_objects` was 4 and is now 3. `set_place_for_every_player` gives it to all alike, so the game stays fair.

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
  number_of_objects 3
  set_place_for_every_player
  set_gaia_object_only
  set_loose_grouping
  min_distance_to_players 18
  max_distance_to_players 24
}
```

> **They ask:** And another thing. Every player should have 4 berry bushes here, not 6.

**Vitruvius:** `number_of_objects` was 6 and is now 4. `set_place_for_every_player` gives it to all alike, so the game stays fair.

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
}
```

and this comes in:

```rms
create_object FORAGE
{
  number_of_objects 4
  set_tight_grouping
  group_placement_radius 4
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 12
}
```

> **They ask:** The map will not load any more. This is what I typed:
>
> ```rms
> create_object FORAGE
> {
>   number_of_objects 4
>   set_tight_grouping
>   group_placement_radius 4
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 12
> ```

**Vitruvius:** The closing brace is missing at the end, so the block never closes. So it should stand:

```rms
create_object FORAGE
{
  number_of_objects 4
  set_tight_grouping
  group_placement_radius 4
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 12
}
```

> **They ask:** Nice. Each pile of this stone should hold 200 more.

**Vitruvius:** `resource_delta 200` changes what each pile holds; the number of piles stays. Look at it in a real game, for a test from the scenario editor does not show it.

This goes out:

```rms
create_object STONE
{
  number_of_objects          5
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    14
  max_distance_to_players    18
  min_distance_group_placement  7
  max_distance_to_other_zones  7
}
```

and this comes in:

```rms
create_object STONE
{
  number_of_objects          5
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    14
  max_distance_to_players    18
  min_distance_group_placement  7
  max_distance_to_other_zones  7
  resource_delta 200
}
```

> **They ask:** No, `create_object DEER` should be as in my own map again.

**Vitruvius:** As it was, and the rest stays:

This goes out:

```rms
create_object DEER
{
  number_of_objects 3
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
  min_distance_to_players 18
  max_distance_to_players 24
}
```

> **They ask:** Now the whole map, please.

**Vitruvius:** > *[Map of 10,656 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_object FORAGE`: `number_of_objects 6` became `number_of_objects 4`
- `create_object STONE`: `resource_delta 200` is new

I have read it, not played it.

---

### 10

> **They ask:** The deer should lie 17 to 33 tiles from the town.
>
> > *[Map of 10,955 characters, whole in the lesson itself.]*

**Vitruvius:** The ring was 14 to 30 tiles and is now 17 to 33. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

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

> **They ask:** Next: The wolves eat my villagers in the first minute. Keep them away from the towns.

**Vitruvius:** `min_distance_to_players` was 40 and is now 45. They begin that far away; they may still walk nearer. The number is my choice; change it as you like.

This goes out:

```rms
create_object WOLF
{
  number_of_groups          2
  set_loose_grouping
  number_of_objects 1
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 12
  min_distance_to_players    40
  max_distance_to_players    120
}
```

and this comes in:

```rms
create_object WOLF
{
  number_of_groups          2
  set_loose_grouping
  number_of_objects 1
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 12
  min_distance_to_players    45
  max_distance_to_players    120
}
```

> **They ask:** You went too far there. Meet me in the middle.

**Vitruvius:** Then 42. That lies between 40, which you had, and 45.

This goes out:

```rms
create_object WOLF
{
  number_of_groups          2
  set_loose_grouping
  number_of_objects 1
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 12
  min_distance_to_players    45
  max_distance_to_players    120
}
```

and this comes in:

```rms
create_object WOLF
{
  number_of_groups          2
  set_loose_grouping
  number_of_objects 1
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 12
  min_distance_to_players    42
  max_distance_to_players    120
}
```

> **They ask:** Good. `PALM_DESERT` should stand in 5 pieces, not 16.

**Vitruvius:** `number_of_clumps` was 16 and is now 5. The trees stay about as many: the same ground is divided into fewer, so each wood is larger. `set_scale_by_groups` still multiplies the number on larger maps.

This goes out:

```rms
create_terrain PALM_DESERT
{
     base_terrain DESERT
     spacing_to_other_terrain_types 3
     land_percent 1
     number_of_clumps 16
     clumping_factor 25
     set_avoid_player_start_areas
     set_scale_by_groups
}
```

and this comes in:

```rms
create_terrain PALM_DESERT
{
     base_terrain DESERT
     spacing_to_other_terrain_types 3
     land_percent 1
     number_of_clumps 5
     clumping_factor 25
     set_avoid_player_start_areas
     set_scale_by_groups
}
```

> **They ask:** Then hand me the finished map.

**Vitruvius:** > *[Map of 10,954 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_object DEER`: `min_distance_to_players 14` became `min_distance_to_players 17`, `max_distance_to_players 30` became `max_distance_to_players 33`
- `create_object WOLF`: `min_distance_to_players 40` became `min_distance_to_players 42`
- `create_terrain PALM_DESERT`: `number_of_clumps 16` became `number_of_clumps 5`

I have read it, not played it.

---

### 11

> **They ask:** Please put fish into the river of this map.
>
> `Rubicon.rms`:
>
> > *[Map of 9,133 characters, whole in the lesson itself.]*

**Vitruvius:** Put this after the last block, `create_object DEER`:

```rms
create_object SHORE_FISH {
  number_of_objects 12
  set_gaia_object_only
  temp_min_distance_group_placement 6
}
```

Twelve of them, at least six tiles apart. They need water by themselves, so the block names no terrain.

> **They ask:** And seven relics.

**Vitruvius:** Seven instead of five.

In `Rubicon.rms` this goes out:

```rms
create_object RELIC {
  number_of_objects 5
  set_gaia_object_only
  min_distance_to_players 25
  temp_min_distance_group_placement 18
}
```

and this comes in:

```rms
create_object RELIC {
  number_of_objects 7
  set_gaia_object_only
  min_distance_to_players 25
  temp_min_distance_group_placement 18
}
```

They keep 18 tiles from each other and 25 from the towns. On the smallest map, count them once: what finds no room is left out.

> **They ask:** I tidied up and took out the line `accumulate_connections`, it did nothing. Now the river is gone and so are the fish!

**Vitruvius:** That line did a great deal. In Definitive Edition each connection sees the ground as it was before all connections. The first lays the sand, and the second turns sand into water. Without the line the second finds no sand, so there is no water, and the fish have nowhere to swim.

Put it back as the first line of its section:

```rms
<CONNECTION_GENERATION>
accumulate_connections
```

> **They ask:** ah ok. so what have i changed now compared to the beginning?

**Vitruvius:** Two things:

- new: twelve shore fish, after the deer;
- `create_object RELIC`: `number_of_objects` from 5 to 7.

`accumulate_connections` is back where it was, so that is no change.

> **They ask:** Then give me the finished map.

**Vitruvius:** With the fish, seven relics, and the line that carries the river:

`Rubicon.rms`:

> *[Map of 9,246 characters, whole in the lesson itself.]*

I have read it, not played it.

---

### 12

> **They ask:** I want 7 relics instead of 5.
>
> > *[Map of 12,670 characters, whole in the lesson itself.]*

**Vitruvius:** `number_of_objects` was 5 and is now 7.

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
   number_of_objects            7
   min_distance_to_players     25
   temp_min_distance_group_placement 20
}
```

> **They ask:** Next: Every player should have 4 berry bushes here, not 6.

**Vitruvius:** `number_of_objects` was 6 and is now 4. `set_place_for_every_player` gives it to all alike, so the game stays fair.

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
  number_of_objects          4
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    12
  min_distance_group_placement  6
}
```

> **They ask:** The map will not load any more. This is what I typed:
>
> ```rms
> create_object FORAGE
> {
>   number_of_objects          4
>   group_placement_radius     3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    10
>   max_distance_to_players    12
>   min_distance_group_placement  6
> ```

**Vitruvius:** The closing brace is missing at the end, so the block never closes. So it should stand:

```rms
create_object FORAGE
{
  number_of_objects          4
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    12
  min_distance_group_placement  6
}
```

> **They ask:** What have we changed so far?

**Vitruvius:** These, compared with the map you sent:

- `create_object RELIC`: `number_of_objects 5` became `number_of_objects 7`
- `create_object FORAGE`: `number_of_objects 6` became `number_of_objects 4`

> **They ask:** ok. Give the lands of the players 10 percent of the map, not 15.

**Vitruvius:** `land_percent` was 15 and is now 10. That is for all players together: with eight, each has an eighth of it.

This goes out:

```rms
create_player_lands
{
terrain_type                     GRASS
land_percent                     15
base_size                        12
other_zone_avoidance_distance    16
}
```

and this comes in:

```rms
create_player_lands
{
terrain_type                     GRASS
land_percent                     10
base_size                        12
other_zone_avoidance_distance    16
}
```

> **They ask:** whole file pls

**Vitruvius:** > *[Map of 12,670 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_object RELIC`: `number_of_objects 5` became `number_of_objects 7`
- `create_object FORAGE`: `number_of_objects 6` became `number_of_objects 4`
- `create_player_lands`: `land_percent 15` became `land_percent 10`

I have read it, not played it.

---

### 13

> **They ask:** Change the salmons from 12 to 24.
>
> > *[Map of 10,958 characters, whole in the lesson itself.]*

**Vitruvius:** `number_of_objects` was 12 and is now 24. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.

This goes out:

```rms
create_object SALMON
{
  number_of_objects          12
  set_gaia_object_only
  min_distance_group_placement 1
  set_scaling_to_map_size
}
```

and this comes in:

```rms
create_object SALMON
{
  number_of_objects          24
  set_gaia_object_only
  min_distance_group_placement 1
  set_scaling_to_map_size
}
```

> **They ask:** Not quite so far, please.

**Vitruvius:** Then 18. That lies between 12, which you had, and 24.

This goes out:

```rms
create_object SALMON
{
  number_of_objects          24
  set_gaia_object_only
  min_distance_group_placement 1
  set_scaling_to_map_size
}
```

and this comes in:

```rms
create_object SALMON
{
  number_of_objects          18
  set_gaia_object_only
  min_distance_group_placement 1
  set_scaling_to_map_size
}
```

> **They ask:** The hills should rise at most 5 steps, not 3.

**Vitruvius:** The number behind `create_elevation` is the greatest height. It was 3 and is now 5. Hills on little ground cannot rise so high, so a few stay lower.

This goes out:

```rms
create_elevation        3
{
  base_terrain       LEAVES
  number_of_clumps     10
  number_of_tiles     600
  set_scale_by_groups
}
```

and this comes in:

```rms
create_elevation        5
{
  base_terrain       LEAVES
  number_of_clumps     10
  number_of_tiles     600
  set_scale_by_groups
}
```

> **They ask:** And another thing. `PINE_FOREST` should stand in 80 pieces, not 40.

**Vitruvius:** `number_of_clumps` was 40 and is now 80. The trees stay about as many: the same ground is divided into more pieces, so each is smaller. `set_scale_by_groups` still multiplies the number on larger maps.

This goes out:

```rms
create_terrain        PINE_FOREST
{
  base_terrain        LEAVES
  number_of_clumps      40
  land_percent        5
  set_avoid_player_start_areas
  set_scale_by_groups

}
```

and this comes in:

```rms
create_terrain        PINE_FOREST
{
  base_terrain        LEAVES
  number_of_clumps      80
  land_percent        5
  set_avoid_player_start_areas
  set_scale_by_groups

}
```

> **They ask:** Remind me: what is different from my first version?

**Vitruvius:** These, compared with the map you sent:

- `create_object SALMON`: `number_of_objects 12` became `number_of_objects 18`
- `create_elevation 3`: `create_elevation 3` became `create_elevation 5`
- `create_terrain PINE_FOREST`: `number_of_clumps 40` became `number_of_clumps 80`

> **They ask:** Put it all together for me.

**Vitruvius:** > *[Map of 10,958 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_object SALMON`: `number_of_objects 12` became `number_of_objects 18`
- `create_elevation 3`: `create_elevation 3` became `create_elevation 5`
- `create_terrain PINE_FOREST`: `number_of_clumps 40` became `number_of_clumps 80`

I have read it, not played it.

---

### 14

> **They ask:** Bring the berry bushes farther from the towns.
>
> > *[Map of 8,106 characters, whole in the lesson itself.]*

**Vitruvius:** The ring was 10 to 12 tiles and is now 16 to 18. I moved both numbers: if the least were greater than the most, nothing would be placed at all. The number is my choice; change it as you like.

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
  min_distance_to_players    16
  max_distance_to_players    18
  min_distance_group_placement  6
}
```

> **They ask:** And another thing. The deer should lie 10 to 26 tiles from the town.

**Vitruvius:** The ring was 14 to 30 tiles and is now 10 to 26.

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
  min_distance_to_players 10
  max_distance_to_players 26
}
```

> **They ask:** It does not do what you said. I have this now:
>
> ```rms
> create_object DEER
> {
>   number_of_objects 4
>   number_of_groups 1
>   set_loose grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 26
> }
> ```

**Vitruvius:** An underscore is missing: `set_loose grouping` must be one word, `set_loose_grouping`. So it should stand:

```rms
create_object DEER
{
  number_of_objects 4
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 26
}
```

> **They ask:** wait, list what you changed until now

**Vitruvius:** These, compared with the map you sent:

- `create_object FORAGE`: `min_distance_to_players 10` became `min_distance_to_players 16`, `max_distance_to_players 12` became `max_distance_to_players 18`
- `create_object DEER`: `min_distance_to_players 14` became `min_distance_to_players 10`, `max_distance_to_players 30` became `max_distance_to_players 26`

> **They ask:** Then hand me the finished map.

**Vitruvius:** > *[Map of 8,106 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_object FORAGE`: `min_distance_to_players 10` became `min_distance_to_players 16`, `max_distance_to_players 12` became `max_distance_to_players 18`
- `create_object DEER`: `min_distance_to_players 14` became `min_distance_to_players 10`, `max_distance_to_players 30` became `max_distance_to_players 26`

I have read it, not played it.

---

### 15

> **They ask:** Every player should have 4 gold piles here, not 5.
>
> > *[Map of 10,448 characters, whole in the lesson itself.]*

**Vitruvius:** `number_of_objects` was 5 and is now 4. `set_place_for_every_player` gives it to all alike, so the game stays fair.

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
  number_of_objects        4
  group_placement_radius      3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      6
  max_distance_to_players      11
  min_distance_group_placement  2
}
```

> **They ask:** Next: Make these stone piles richer, but not more of them.

**Vitruvius:** `resource_delta 300` changes what each pile holds; the number of piles stays. Look at it in a real game, for a test from the scenario editor does not show it. The number is my choice; change it as you like.

This goes out:

```rms
create_object STONE
{
  number_of_objects        4
  group_placement_radius      2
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
create_object STONE
{
  number_of_objects        4
  group_placement_radius      2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      6
  max_distance_to_players      11
min_distance_group_placement  2
resource_delta 300
}
```

> **They ask:** The map will not load any more. This is what I typed:
>
> ```rms
> create_object STONE
> {
>   number_of_objects        4
>   group_placement_radius      2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players      6
>   max_distance_to_players      11
> min_distance_group_placement  2
> resource_delta 300
> ```

**Vitruvius:** The closing brace is missing at the end, so the block never closes. So it should stand:

```rms
create_object STONE
{
  number_of_objects        4
  group_placement_radius      2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      6
  max_distance_to_players      11
min_distance_group_placement  2
resource_delta 300
}
```

> **They ask:** Remind me: what is different from my first version?

**Vitruvius:** These, compared with the map you sent:

- `create_object GOLD`: `number_of_objects 5` became `number_of_objects 4`
- `create_object STONE`: `resource_delta 300` is new

> **They ask:** Good. `FOREST` should stand in 42 pieces, not 85.

**Vitruvius:** `number_of_clumps` was 85 and is now 42. The trees stay about as many: the same ground is divided into fewer, so each wood is larger.

This goes out:

```rms
create_terrain FOREST
{
base_terrain LEAVES
land_percent 4
number_of_clumps 85
spacing_to_other_terrain_types 3
height_limits 0 0
}
```

and this comes in:

```rms
create_terrain FOREST
{
base_terrain LEAVES
land_percent 4
number_of_clumps 42
spacing_to_other_terrain_types 3
height_limits 0 0
}
```

> **They ask:** Put it all together for me.

**Vitruvius:** > *[Map of 10,467 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_object GOLD`: `number_of_objects 5` became `number_of_objects 4`
- `create_object STONE`: `resource_delta 300` is new
- `create_terrain FOREST`: `number_of_clumps 85` became `number_of_clumps 42`

I have read it, not played it.

---

### 16

> **They ask:** Every player should have 2 deer here, not 4.
>
> > *[Map of 8,106 characters, whole in the lesson itself.]*

**Vitruvius:** `number_of_objects` was 4 and is now 2. `set_place_for_every_player` gives it to all alike, so the game stays fair.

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
  number_of_objects 2
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 30
}
```

> **They ask:** Good. A few more berry bushes for every player.

**Vitruvius:** `number_of_objects` was 6 and is now 9. `set_place_for_every_player` gives it to all alike, so the game stays fair. The number is my choice; change it as you like.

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
  number_of_objects          9
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    12
  min_distance_group_placement  6
}
```

> **They ask:** It does not do what you said. I have this now:
>
> ```rms
> create_object FORAGE
> {
>   number_of_objects          9
>   group_placement_radius     3
>   set_tight grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    10
>   max_distance_to_players    12
>   min_distance_group_placement  6
> }
> ```

**Vitruvius:** An underscore is missing: `set_tight grouping` must be one word, `set_tight_grouping`. So it should stand:

```rms
create_object FORAGE
{
  number_of_objects          9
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

**Vitruvius:** > *[Map of 8,106 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_object DEER`: `number_of_objects 4` became `number_of_objects 2`
- `create_object FORAGE`: `number_of_objects 6` became `number_of_objects 9`

I have read it, not played it.

---

### 17

> **They ask:** I want 8 relics instead of 5.
>
> > *[Map of 5,802 characters, whole in the lesson itself.]*

**Vitruvius:** `number_of_objects` was 5 and is now 8.

This goes out:

```rms
create_object RELIC
{
number_of_objects 5
min_distance_to_players 22
min_distance_group_placement 5
temp_min_distance_group_placement 15
terrain_to_place_on ICE
}
```

and this comes in:

```rms
create_object RELIC
{
number_of_objects 8
min_distance_to_players 22
min_distance_group_placement 5
temp_min_distance_group_placement 15
terrain_to_place_on ICE
}
```

> **They ask:** Good. Every player should have 3 deer here, not 4.

**Vitruvius:** `number_of_objects` was 4 and is now 3. `set_place_for_every_player` gives it to all alike, so the game stays fair.

This goes out:

```rms
create_object DEER
{
number_of_objects 4
group_placement_radius 3
set_loose_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 18
max_distance_to_players 24
}
```

and this comes in:

```rms
create_object DEER
{
number_of_objects 3
group_placement_radius 3
set_loose_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 18
max_distance_to_players 24
}
```

> **They ask:** I typed it in by hand, and now something is wrong:
>
> ```rms
> create_object DEER
> {
> number_of_object 3
> group_placement_radius 3
> set_loose_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 18
> max_distance_to_players 24
> }
> ```

**Vitruvius:** One letter is missing: `number_of_object` should be `number_of_objects`. The game does not know the shorter word. So it should stand:

```rms
create_object DEER
{
number_of_objects 3
group_placement_radius 3
set_loose_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 18
max_distance_to_players 24
}
```

> **They ask:** Hmm, take the first change back.

**Vitruvius:** As it was, and the rest stays:

This goes out:

```rms
create_object RELIC
{
number_of_objects 8
min_distance_to_players 22
min_distance_group_placement 5
temp_min_distance_group_placement 15
terrain_to_place_on ICE
}
```

and this comes in:

```rms
create_object RELIC
{
number_of_objects 5
min_distance_to_players 22
min_distance_group_placement 5
temp_min_distance_group_placement 15
terrain_to_place_on ICE
}
```

> **They ask:** Put it all together for me.

**Vitruvius:** > *[Map of 5,802 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_object DEER`: `number_of_objects 4` became `number_of_objects 3`

I have read it, not played it.

---

### 18

> **They ask:** The berry bushes should lie 16 to 19 tiles from the town.
>
> > *[Map of 7,912 characters, whole in the lesson itself.]*

**Vitruvius:** The ring was 10 to 13 tiles and is now 16 to 19. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

This goes out:

```rms
create_object FORAGE
{
number_of_objects 6
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 10
max_distance_to_players 13
min_distance_group_placement 5
}
```

and this comes in:

```rms
create_object FORAGE
{
number_of_objects 6
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 16
max_distance_to_players 19
min_distance_group_placement 5
}
```

> **They ask:** Next: Fewer deer for every player.

**Vitruvius:** `number_of_objects` was 4 and is now 3. `set_place_for_every_player` gives it to all alike, so the game stays fair. The number is my choice; change it as you like.

This goes out:

```rms
create_object DEER
{
number_of_objects 4
group_placement_radius 3
set_loose_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 18
max_distance_to_players 23
}
```

and this comes in:

```rms
create_object DEER
{
number_of_objects 3
group_placement_radius 3
set_loose_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 18
max_distance_to_players 23
}
```

> **They ask:** It does not do what you said. I have this now:
>
> ```rms
> create_object DEER
> {
> number_of_objects 3
> group_placement_radius 3
> set_loose grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 18
> max_distance_to_players 23
> }
> ```

**Vitruvius:** An underscore is missing: `set_loose grouping` must be one word, `set_loose_grouping`. So it should stand:

```rms
create_object DEER
{
number_of_objects 3
group_placement_radius 3
set_loose_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 18
max_distance_to_players 23
}
```

> **They ask:** And another thing. Let the relics in the field grow with the number of players.

**Vitruvius:** `set_scaling_to_player_number` multiplies `number_of_objects`: twice for two players, eight times for eight. So your number now counts for **one** player; make it smaller if that is too much.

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
temp_min_distance_group_placement 20
set_scaling_to_player_number
}
```

> **They ask:** Nice. Set the wolves from 2 to 1.

**Vitruvius:** `number_of_groups` was 2 and is now 1. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.

This goes out:

```rms
create_object WOLF
{
number_of_groups 2
number_of_objects 1
set_loose_grouping
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 20
min_distance_to_players 40
}
```

and this comes in:

```rms
create_object WOLF
{
number_of_groups 1
number_of_objects 1
set_loose_grouping
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 20
min_distance_to_players 40
}
```

> **They ask:** Done! Can I have all of it in one piece?

**Vitruvius:** > *[Map of 7,941 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_object FORAGE`: `min_distance_to_players 10` became `min_distance_to_players 16`, `max_distance_to_players 13` became `max_distance_to_players 19`
- `create_object DEER`: `number_of_objects 4` became `number_of_objects 3`
- `create_object RELIC`: `set_scaling_to_player_number` is new
- `create_object WOLF`: `number_of_groups 2` became `number_of_groups 1`

I have read it, not played it.

---

[Next page](wishes_v1_02.md)
