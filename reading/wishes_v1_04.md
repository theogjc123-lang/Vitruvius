# Several wishes in a row about one map, page 4 of 6

### 54

> **They ask:** I want 12 to 15 cliffs.
>
> > *[Map of 12,685 characters, whole in the lesson itself.]*

**Vitruvius:** Now there are 12 to 15. The second number is 16 on purpose: **the greatest number is never reached**, so one writes one more than one wants. Cliffs do not grow with the map.

This goes out:

```rms
min_number_of_cliffs 30
max_number_of_cliffs 60
```

and this comes in:

```rms
min_number_of_cliffs 12
max_number_of_cliffs 16
```

> **They ask:** Next: I want many small woods instead of a few large ones. Look at `PINE_FOREST`.

**Vitruvius:** `number_of_clumps` was 20 and is now 40. The trees stay about as many: the same ground is divided into more pieces, so each is smaller. `set_scale_by_groups` still multiplies the number on larger maps. The number is my choice; change it as you like.

This goes out:

```rms
create_terrain PINE_FOREST
{
  base_terrain                   DIRT
  spacing_to_other_terrain_types 5
  land_percent                   12
  number_of_clumps               20
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

and this comes in:

```rms
create_terrain PINE_FOREST
{
  base_terrain                   DIRT
  spacing_to_other_terrain_types 5
  land_percent                   12
  number_of_clumps               40
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

> **They ask:** I typed it in by hand, and now something is wrong:
>
> ```rms
> create_terrain PINE_FOREST
> {
>   base_terrain                   DIRT
>   spacing_to_other_terrain_types 5
>   land_percent                   12
>   number_of_clump               40
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> ```

**Vitruvius:** One letter is missing: `number_of_clump` should be `number_of_clumps`. The game does not know the shorter word. So it should stand:

```rms
create_terrain PINE_FOREST
{
  base_terrain                   DIRT
  spacing_to_other_terrain_types 5
  land_percent                   12
  number_of_clumps               40
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

> **They ask:** ok. Every player should have 8 berry bushes here, not 6.

**Vitruvius:** `number_of_objects` was 6 and is now 8. `set_place_for_every_player` gives it to all alike, so the game stays fair.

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
  number_of_objects          8
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    12
  min_distance_group_placement  6
}
```

> **They ask:** Hmm, take the first change back.

**Vitruvius:** As it was, and the rest stays:

This goes out:

```rms
min_number_of_cliffs 12
max_number_of_cliffs 16
```

and this comes in:

```rms
min_number_of_cliffs 30
max_number_of_cliffs 60
```

> **They ask:** whole file pls

**Vitruvius:** > *[Map of 12,685 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_terrain PINE_FOREST`: `number_of_clumps 20` became `number_of_clumps 40`
- `create_object FORAGE`: `number_of_objects 6` became `number_of_objects 8`

I have read it, not played it.

---

### 55

> **They ask:** Every player should have 8 berry bushes here, not 6.
>
> > *[Map of 12,685 characters, whole in the lesson itself.]*

**Vitruvius:** `number_of_objects` was 6 and is now 8. `set_place_for_every_player` gives it to all alike, so the game stays fair.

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
  number_of_objects          8
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    12
  min_distance_group_placement  6
}
```

> **They ask:** That is too much of a change. Something in between.

**Vitruvius:** Then 7. That lies between 6, which you had, and 8.

This goes out:

```rms
create_object FORAGE
{
  number_of_objects          8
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

> **They ask:** And another thing. The woods are too thick. Look at `PINE_FOREST`.

**Vitruvius:** `land_percent` was 12 and is now 10. It is a share of the whole map, divided among the clumps, and only ground of `DIRT` can become wood. The number is my choice; change it as you like.

This goes out:

```rms
create_terrain PINE_FOREST
{
  base_terrain                   DIRT
  spacing_to_other_terrain_types 5
  land_percent                   12
  number_of_clumps               20
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

and this comes in:

```rms
create_terrain PINE_FOREST
{
  base_terrain                   DIRT
  spacing_to_other_terrain_types 5
  land_percent                   10
  number_of_clumps               20
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

> **They ask:** I typed it in by hand, and now something is wrong:
>
> ```rms
> create_terrain PINE_FOREST
> {
>   base_terrain                   DIRT
>   spacing_to_other_terrain_types 5
>   land_percent                   10
>   number_of_clump               20
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> ```

**Vitruvius:** One letter is missing: `number_of_clump` should be `number_of_clumps`. The game does not know the shorter word. So it should stand:

```rms
create_terrain PINE_FOREST
{
  base_terrain                   DIRT
  spacing_to_other_terrain_types 5
  land_percent                   10
  number_of_clumps               20
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

> **They ask:** Then hand me the finished map.

**Vitruvius:** > *[Map of 12,685 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_object FORAGE`: `number_of_objects 6` became `number_of_objects 7`
- `create_terrain PINE_FOREST`: `land_percent 12` became `land_percent 10`

I have read it, not played it.

---

### 56

> **They ask:** Change the snappers from 170 to 340.
>
> > *[Map of 11,384 characters, whole in the lesson itself.]*

**Vitruvius:** `number_of_objects` was 170 and is now 340. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.

This goes out:

```rms
create_object SNAPPER
{
  number_of_objects                   170
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones         4
  min_distance_group_placement  10
}
```

and this comes in:

```rms
create_object SNAPPER
{
  number_of_objects                   340
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones         4
  min_distance_group_placement  10
}
```

> **They ask:** The berry bushes should lie 6 to 8 tiles from the town.

**Vitruvius:** The ring was 10 to 12 tiles and is now 6 to 8. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

This goes out:

```rms
create_object FORAGE
{
  number_of_objects        6
  group_placement_radius      3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      10
  max_distance_to_players      12
  min_distance_group_placement  6
  max_distance_to_other_zones  10
}
```

and this comes in:

```rms
create_object FORAGE
{
  number_of_objects        6
  group_placement_radius      3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      6
  max_distance_to_players      8
  min_distance_group_placement  6
  max_distance_to_other_zones  10
}
```

> **They ask:** Next: No wolves within 45 tiles of a town.

**Vitruvius:** `min_distance_to_players` was 40 and is now 45. They begin that far away; they may still walk nearer.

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

> **They ask:** No, `create_object SNAPPER` should be as in my own map again.

**Vitruvius:** As it was, and the rest stays:

This goes out:

```rms
create_object SNAPPER
{
  number_of_objects                   340
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones         4
  min_distance_group_placement  10
}
```

and this comes in:

```rms
create_object SNAPPER
{
  number_of_objects                   170
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones         4
  min_distance_group_placement  10
}
```

> **They ask:** I am content. The whole script, please.

**Vitruvius:** > *[Map of 11,382 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_object FORAGE`: `min_distance_to_players 10` became `min_distance_to_players 6`, `max_distance_to_players 12` became `max_distance_to_players 8`
- `create_object WOLF`: `min_distance_to_players 40` became `min_distance_to_players 45`

I have read it, not played it.

---

### 57

> **They ask:** Give the lands of the players 32 percent of the map, not 25.
>
> > *[Map of 6,595 characters, whole in the lesson itself.]*

**Vitruvius:** `land_percent` was 25 and is now 32. That is for all players together: with eight, each has an eighth of it.

This goes out:

```rms
create_player_lands
{
  terrain_type          GRASS
  land_percent          25
  base_size            9
  other_zone_avoidance_distance  7
  border_fuzziness        15
  clumping_factor          15
  set_zone_by_team
}
```

and this comes in:

```rms
create_player_lands
{
  terrain_type          GRASS
  land_percent          32
  base_size            9
  other_zone_avoidance_distance  7
  border_fuzziness        15
  clumping_factor          15
  set_zone_by_team
}
```

> **They ask:** Nice. More relics, please.

**Vitruvius:** `number_of_objects` was 5 and is now 7. The number is my choice; change it as you like.

This goes out:

```rms
create_object RELIC
{
  number_of_objects        5
  min_distance_to_players      25
  temp_min_distance_group_placement 20
}
```

and this comes in:

```rms
create_object RELIC
{
  number_of_objects        7
  min_distance_to_players      25
  temp_min_distance_group_placement 20
}
```

> **They ask:** The map will not load any more. This is what I typed:
>
> ```rms
> create_object RELIC
> {
>   number_of_objects        7
>   min_distance_to_players      25
>   temp_min_distance_group_placement 20
> ```

**Vitruvius:** The closing brace is missing at the end, so the block never closes. So it should stand:

```rms
create_object RELIC
{
  number_of_objects        7
  min_distance_to_players      25
  temp_min_distance_group_placement 20
}
```

> **They ask:** Before we go on: which changes are in it now?

**Vitruvius:** These, compared with the map you sent:

- `create_player_lands`: `land_percent 25` became `land_percent 32`
- `create_object RELIC`: `number_of_objects 5` became `number_of_objects 7`

> **They ask:** Now the whole map, please.

**Vitruvius:** > *[Map of 6,595 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_player_lands`: `land_percent 25` became `land_percent 32`
- `create_object RELIC`: `number_of_objects 5` became `number_of_objects 7`

I have read it, not played it.

---

### 58

> **They ask:** The relics lie in a heap. Scatter them.
>
> > *[Map of 6,025 characters, whole in the lesson itself.]*

**Vitruvius:** `temp_min_distance_group_placement` was 20 and is now 26. It keeps the relics apart from each other, and troubles nothing that is placed later. The number is my choice; change it as you like.

This goes out:

```rms
create_object RELIC
{
  number_of_objects 5
  min_distance_to_players 25
  set_gaia_object_only
  temp_min_distance_group_placement 20
}
```

and this comes in:

```rms
create_object RELIC
{
  number_of_objects 5
  min_distance_to_players 25
  set_gaia_object_only
  temp_min_distance_group_placement 26
}
```

> **They ask:** Thank you. More hills, but the same ground for all of them together.

**Vitruvius:** `number_of_clumps` was 15 and is now 30. `number_of_tiles` stays and is divided among them, so each hill is smaller now. `set_scale_by_groups` raises the number of hills on larger maps, but not the ground they share.

This goes out:

```rms
create_elevation 5 {
  base_terrain GRASS
  number_of_tiles 500
  number_of_clumps 15
  set_scale_by_size
  set_scale_by_groups
}
```

and this comes in:

```rms
create_elevation 5 {
  base_terrain GRASS
  number_of_tiles 500
  number_of_clumps 30
  set_scale_by_size
  set_scale_by_groups
}
```

> **They ask:** And another thing. Bring the berry bushes farther from the towns.

**Vitruvius:** The ring was 10 to 12 tiles and is now 16 to 18. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

This goes out:

```rms
create_object FORAGE {
  number_of_objects 6
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 12
  min_distance_group_placement 5
  max_distance_to_other_zones 3
  terrain_to_place_on GRASS2
}
```

and this comes in:

```rms
create_object FORAGE {
  number_of_objects 6
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 16
  max_distance_to_players 18
  min_distance_group_placement 5
  max_distance_to_other_zones 3
  terrain_to_place_on GRASS2
}
```

> **They ask:** What have we changed so far?

**Vitruvius:** These, compared with the map you sent:

- `create_object RELIC`: `temp_min_distance_group_placement 20` became `temp_min_distance_group_placement 26`
- `create_elevation 5`: `number_of_clumps 15` became `number_of_clumps 30`
- `create_object FORAGE`: `min_distance_to_players 10` became `min_distance_to_players 16`, `max_distance_to_players 12` became `max_distance_to_players 18`

> **They ask:** Hmm, take the first change back.

**Vitruvius:** As it was, and the rest stays:

This goes out:

```rms
create_object RELIC
{
  number_of_objects 5
  min_distance_to_players 25
  set_gaia_object_only
  temp_min_distance_group_placement 26
}
```

and this comes in:

```rms
create_object RELIC
{
  number_of_objects 5
  min_distance_to_players 25
  set_gaia_object_only
  temp_min_distance_group_placement 20
}
```

> **They ask:** That is all. Give me the complete file.

**Vitruvius:** > *[Map of 6,025 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_elevation 5`: `number_of_clumps 15` became `number_of_clumps 30`
- `create_object FORAGE`: `min_distance_to_players 10` became `min_distance_to_players 16`, `max_distance_to_players 12` became `max_distance_to_players 18`

I have read it, not played it.

---

### 59

> **They ask:** The wolves eat my villagers in the first minute. Keep them away from the towns.
>
> > *[Map of 5,802 characters, whole in the lesson itself.]*

**Vitruvius:** `min_distance_to_players` was 40 and is now 55. They begin that far away; they may still walk nearer. The number is my choice; change it as you like.

This goes out:

```rms
create_object WOLF
{
number_of_groups 2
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
number_of_groups 2
number_of_objects 1
set_loose_grouping
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 10
min_distance_to_players 55
}
```

> **They ask:** That is too much of a change. Something in between.

**Vitruvius:** Then 47. That lies between 40, which you had, and 55.

This goes out:

```rms
create_object WOLF
{
number_of_groups 2
number_of_objects 1
set_loose_grouping
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 10
min_distance_to_players 55
}
```

and this comes in:

```rms
create_object WOLF
{
number_of_groups 2
number_of_objects 1
set_loose_grouping
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 10
min_distance_to_players 47
}
```

> **They ask:** And another thing. The relics lie too near the towns. Push them out.

**Vitruvius:** `min_distance_to_players` was 22 and is now 30. It is measured from the middle of each player's land. On a small map, too great a distance leaves no room and relics go missing, so count them on the smallest size you play.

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
number_of_objects 5
min_distance_to_players 30
min_distance_group_placement 5
temp_min_distance_group_placement 15
terrain_to_place_on ICE
}
```

> **They ask:** And another thing. There is too little wood. Look at `SNOW_FOREST`.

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

> **They ask:** Now the whole map, please.

**Vitruvius:** > *[Map of 5,803 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_object WOLF`: `min_distance_to_players 40` became `min_distance_to_players 47`
- `create_object RELIC`: `min_distance_to_players 22` became `min_distance_to_players 30`
- `create_terrain SNOW_FOREST`: `land_percent 9` became `land_percent 14`

I have read it, not played it.

---

### 60

> **They ask:** A little more stone for every player.
>
> > *[Map of 9,009 characters, whole in the lesson itself.]*

**Vitruvius:** `number_of_objects` was 3 and is now 5. `set_place_for_every_player` gives it to all alike, so the game stays fair. The number is my choice; change it as you like.

This goes out:

```rms
create_object STONE /* primary */
{
    number_of_objects          3
    group_placement_radius     3
    set_tight_grouping
    set_gaia_object_only
    set_place_for_every_player
    min_distance_to_players    8
    max_distance_to_players    11
    min_distance_group_placement  7
}
```

and this comes in:

```rms
create_object STONE /* primary */
{
    number_of_objects          5
    group_placement_radius     3
    set_tight_grouping
    set_gaia_object_only
    set_place_for_every_player
    min_distance_to_players    8
    max_distance_to_players    11
    min_distance_group_placement  7
}
```

> **They ask:** Half of that would do.

**Vitruvius:** Then 4. That lies between 3, which you had, and 5.

This goes out:

```rms
create_object STONE /* primary */
{
    number_of_objects          5
    group_placement_radius     3
    set_tight_grouping
    set_gaia_object_only
    set_place_for_every_player
    min_distance_to_players    8
    max_distance_to_players    11
    min_distance_group_placement  7
}
```

and this comes in:

```rms
create_object STONE /* primary */
{
    number_of_objects          4
    group_placement_radius     3
    set_tight_grouping
    set_gaia_object_only
    set_place_for_every_player
    min_distance_to_players    8
    max_distance_to_players    11
    min_distance_group_placement  7
}
```

> **They ask:** ok. The berry bushes should lie 11 to 13 tiles from the town.

**Vitruvius:** The ring was 7 to 9 tiles and is now 11 to 13. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

This goes out:

```rms
create_object FORAGE
{
  number_of_objects 7
  set_tight_grouping
  group_placement_radius 4
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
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
  min_distance_to_players 11
  max_distance_to_players 13
}
```

> **They ask:** It does not do what you said. I have this now:
>
> ```rms
> create_object FORAGE
> {
>   number_of_objects 7
>   set_tight grouping
>   group_placement_radius 4
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 11
>   max_distance_to_players 13
> }
> ```

**Vitruvius:** An underscore is missing: `set_tight grouping` must be one word, `set_tight_grouping`. So it should stand:

```rms
create_object FORAGE
{
  number_of_objects 7
  set_tight_grouping
  group_placement_radius 4
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 11
  max_distance_to_players 13
}
```

> **They ask:** The woods are too thick. Look at `PINE_FOREST`.

**Vitruvius:** `land_percent` was 10 and is now 6. It is a share of the whole map, divided among the clumps, and only ground of `DIRT3` can become wood.

This goes out:

```rms
create_terrain PINE_FOREST
{
  base_terrain DIRT3
  land_percent 10
  number_of_clumps 100
  set_scale_by_groups
  set_avoid_player_start_areas
}
```

and this comes in:

```rms
create_terrain PINE_FOREST
{
  base_terrain DIRT3
  land_percent 6
  number_of_clumps 100
  set_scale_by_groups
  set_avoid_player_start_areas
}
```

> **They ask:** That is all. Give me the complete file.

**Vitruvius:** > *[Map of 9,010 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_object STONE`: `number_of_objects 3` became `number_of_objects 4`
- `create_object FORAGE`: `min_distance_to_players 7` became `min_distance_to_players 11`, `max_distance_to_players 9` became `max_distance_to_players 13`
- `create_terrain PINE_FOREST`: `land_percent 10` became `land_percent 6`

I have read it, not played it.

---

### 61

> **They ask:** Every player should have 4 deer here, not 3.
>
> > *[Map of 7,641 characters, whole in the lesson itself.]*

**Vitruvius:** `number_of_objects` was 3 and is now 4. `set_place_for_every_player` gives it to all alike, so the game stays fair.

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
  number_of_objects 4
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 16
}
```

> **They ask:** Good. I want many small woods instead of a few large ones. Look at `FOREST`.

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

> **They ask:** Remind me: what is different from my first version?

**Vitruvius:** These, compared with the map you sent:

- `create_object DEER`: `number_of_objects 3` became `number_of_objects 4`
- `create_terrain FOREST`: `number_of_clumps 20` became `number_of_clumps 40`

> **They ask:** No, `create_object DEER` should be as in my own map again.

**Vitruvius:** As it was, and the rest stays:

This goes out:

```rms
create_object DEER
{
  number_of_objects 4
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
  min_distance_to_players 12
  max_distance_to_players 16
}
```

> **They ask:** I am content. The whole script, please.

**Vitruvius:** > *[Map of 7,641 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_terrain FOREST`: `number_of_clumps 20` became `number_of_clumps 40`

I have read it, not played it.

---

### 62

> **They ask:** There are too few wolves.
>
> > *[Map of 11,384 characters, whole in the lesson itself.]*

**Vitruvius:** `number_of_groups` was 2 and is now 4. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`. The number is my choice; change it as you like.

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
  number_of_groups          4
  set_loose_grouping
  number_of_objects 1
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 12
  min_distance_to_players    40
  max_distance_to_players    120
}
```

> **They ask:** Not quite so far, please.

**Vitruvius:** Then 3. That lies between 2, which you had, and 4.

This goes out:

```rms
create_object WOLF
{
  number_of_groups          4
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
  number_of_groups          3
  set_loose_grouping
  number_of_objects 1
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 12
  min_distance_to_players    40
  max_distance_to_players    120
}
```

> **They ask:** And another thing. Every player should have 9 berry bushes here, not 6.

**Vitruvius:** `number_of_objects` was 6 and is now 9. `set_place_for_every_player` gives it to all alike, so the game stays fair.

This goes out:

```rms
create_object FORAGE
{
  number_of_objects        6
  group_placement_radius      3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      10
  max_distance_to_players      12
  min_distance_group_placement  6
  max_distance_to_other_zones  10
}
```

and this comes in:

```rms
create_object FORAGE
{
  number_of_objects        9
  group_placement_radius      3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      10
  max_distance_to_players      12
  min_distance_group_placement  6
  max_distance_to_other_zones  10
}
```

> **They ask:** wait, list what you changed until now

**Vitruvius:** These, compared with the map you sent:

- `create_object WOLF`: `number_of_groups 2` became `number_of_groups 3`
- `create_object FORAGE`: `number_of_objects 6` became `number_of_objects 9`

> **They ask:** And another thing. A few more deer for every player.

**Vitruvius:** `number_of_objects` was 4 and is now 5. `set_place_for_every_player` gives it to all alike, so the game stays fair.

This goes out:

```rms
create_object DEER
{
  number_of_objects        4
  group_placement_radius      3
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      18
  max_distance_to_players      24
  min_distance_group_placement  9
  max_distance_to_other_zones  10
}
```

and this comes in:

```rms
create_object DEER
{
  number_of_objects        5
  group_placement_radius      3
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      18
  max_distance_to_players      24
  min_distance_group_placement  9
  max_distance_to_other_zones  10
}
```

> **They ask:** That is all. Give me the complete file.

**Vitruvius:** > *[Map of 11,384 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_object WOLF`: `number_of_groups 2` became `number_of_groups 3`
- `create_object FORAGE`: `number_of_objects 6` became `number_of_objects 9`
- `create_object DEER`: `number_of_objects 4` became `number_of_objects 5`

I have read it, not played it.

---

### 63

> **They ask:** Every player should have 3 boars here, not 2.
>
> > *[Map of 7,703 characters, whole in the lesson itself.]*

**Vitruvius:** `number_of_objects` was 2 and is now 3. `set_place_for_every_player` gives it to all alike, so the game stays fair.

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

> **They ask:** Next: The deer should lie 18 to 34 tiles from the town.

**Vitruvius:** The ring was 14 to 30 tiles and is now 18 to 34. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

This goes out:

```rms
create_object DEER
{
  number_of_objects 4
  set_tight_grouping
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 14
  max_distance_to_players 30
}
```

and this comes in:

```rms
create_object DEER
{
  number_of_objects 4
  set_tight_grouping
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 18
  max_distance_to_players 34
}
```

> **They ask:** What have we changed so far?

**Vitruvius:** These, compared with the map you sent:

- `create_object BOAR`: `number_of_objects 2` became `number_of_objects 3`
- `create_object DEER`: `min_distance_to_players 14` became `min_distance_to_players 18`, `max_distance_to_players 30` became `max_distance_to_players 34`

> **They ask:** Thank you. Every player should have 7 berry bushes here, not 6.

**Vitruvius:** `number_of_objects` was 6 and is now 7. `set_place_for_every_player` gives it to all alike, so the game stays fair.

This goes out:

```rms
create_object FORAGE
{
  number_of_objects 6
  set_tight_grouping
  group_placement_radius 4
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 10
  max_distance_to_players 12
}
```

and this comes in:

```rms
create_object FORAGE
{
  number_of_objects 7
  set_tight_grouping
  group_placement_radius 4
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 10
  max_distance_to_players 12
}
```

> **They ask:** Then hand me the finished map.

**Vitruvius:** > *[Map of 7,703 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_object BOAR`: `number_of_objects 2` became `number_of_objects 3`
- `create_object DEER`: `min_distance_to_players 14` became `min_distance_to_players 18`, `max_distance_to_players 30` became `max_distance_to_players 34`
- `create_object FORAGE`: `number_of_objects 6` became `number_of_objects 7`

I have read it, not played it.

---

### 64

> **They ask:** I want 11 relics instead of 5.
>
> > *[Map of 6,385 characters, whole in the lesson itself.]*

**Vitruvius:** `number_of_objects` was 5 and is now 11.

This goes out:

```rms
create_object RELIC
{
number_of_objects 5
temp_min_distance_group_placement 25
min_distance_to_players 20
min_distance_group_placement 8
}
```

and this comes in:

```rms
create_object RELIC
{
number_of_objects 11
temp_min_distance_group_placement 25
min_distance_to_players 20
min_distance_group_placement 8
}
```

> **They ask:** Half of that would do.

**Vitruvius:** Then 8. That lies between 5, which you had, and 11.

This goes out:

```rms
create_object RELIC
{
number_of_objects 11
temp_min_distance_group_placement 25
min_distance_to_players 20
min_distance_group_placement 8
}
```

and this comes in:

```rms
create_object RELIC
{
number_of_objects 8
temp_min_distance_group_placement 25
min_distance_to_players 20
min_distance_group_placement 8
}
```

> **They ask:** ok. The water has too few shore fish.

**Vitruvius:** `number_of_objects` was 25 and is now 37. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`. The number is my choice; change it as you like.

This goes out:

```rms
create_object SHORE_FISH
{
number_of_objects 25
set_scaling_to_map_size
min_distance_group_placement 3
set_gaia_object_only
}
```

and this comes in:

```rms
create_object SHORE_FISH
{
number_of_objects 37
set_scaling_to_map_size
min_distance_group_placement 3
set_gaia_object_only
}
```

> **They ask:** A little more stone for every player.

**Vitruvius:** `number_of_objects` was 5 and is now 6. `set_place_for_every_player` gives it to all alike, so the game stays fair.

This goes out:

```rms
create_object STONE
{
number_of_objects 5
number_of_groups 1
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 10
max_distance_to_players 14
min_distance_group_placement 4
}
```

and this comes in:

```rms
create_object STONE
{
number_of_objects 6
number_of_groups 1
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 10
max_distance_to_players 14
min_distance_group_placement 4
}
```

> **They ask:** Thank you. A few more berry bushes for every player.

**Vitruvius:** `number_of_objects` was 6 and is now 9. `set_place_for_every_player` gives it to all alike, so the game stays fair.

This goes out:

```rms
create_object FORAGE
{
number_of_objects 6
number_of_groups 1
group_placement_radius 3
set_tight_grouping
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
number_of_objects 9
number_of_groups 1
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 10
max_distance_to_players 12
min_distance_group_placement 4
}
```

> **They ask:** Hmm, take the first change back.

**Vitruvius:** As it was, and the rest stays:

This goes out:

```rms
create_object RELIC
{
number_of_objects 8
temp_min_distance_group_placement 25
min_distance_to_players 20
min_distance_group_placement 8
}
```

and this comes in:

```rms
create_object RELIC
{
number_of_objects 5
temp_min_distance_group_placement 25
min_distance_to_players 20
min_distance_group_placement 8
}
```

> **They ask:** I am content. The whole script, please.

**Vitruvius:** > *[Map of 6,385 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_object SHORE_FISH`: `number_of_objects 25` became `number_of_objects 37`
- `create_object STONE`: `number_of_objects 5` became `number_of_objects 6`
- `create_object FORAGE`: `number_of_objects 6` became `number_of_objects 9`

I have read it, not played it.

---

### 65

> **They ask:** The hills should rise at most 6 steps, not 5.
>
> > *[Map of 5,827 characters, whole in the lesson itself.]*

**Vitruvius:** The number behind `create_elevation` is the greatest height. It was 5 and is now 6. Hills on little ground cannot rise so high, so a few stay lower.

This goes out:

```rms
create_elevation 5
{
base_terrain GRASS
number_of_clumps 3
number_of_tiles 300
set_scale_by_groups
set_scale_by_size
}
```

and this comes in:

```rms
create_elevation 6
{
base_terrain GRASS
number_of_clumps 3
number_of_tiles 300
set_scale_by_groups
set_scale_by_size
}
```

> **They ask:** Good. Every player should have 2 deer here, not 4.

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

> **They ask:** Nice. Change the salmons from 16 to 24.

**Vitruvius:** `number_of_objects` was 16 and is now 24. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.

This goes out:

```rms
create_object SALMON
{
number_of_objects 16
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 6
min_distance_group_placement 4
terrain_to_place_on MED_WATER
}
```

and this comes in:

```rms
create_object SALMON
{
number_of_objects 24
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 6
min_distance_group_placement 4
terrain_to_place_on MED_WATER
}
```

> **They ask:** Remind me: what is different from my first version?

**Vitruvius:** These, compared with the map you sent:

- `create_elevation 5`: `create_elevation 5` became `create_elevation 6`
- `create_object DEER`: `number_of_objects 4` became `number_of_objects 2`
- `create_object SALMON`: `number_of_objects 16` became `number_of_objects 24`

> **They ask:** Put `create_elevation 5` back the way it was, and keep the rest.

**Vitruvius:** As it was, and the rest stays:

This goes out:

```rms
create_elevation 6
{
base_terrain GRASS
number_of_clumps 3
number_of_tiles 300
set_scale_by_groups
set_scale_by_size
}
```

and this comes in:

```rms
create_elevation 5
{
base_terrain GRASS
number_of_clumps 3
number_of_tiles 300
set_scale_by_groups
set_scale_by_size
}
```

> **They ask:** whole file pls

**Vitruvius:** > *[Map of 5,827 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_object DEER`: `number_of_objects 4` became `number_of_objects 2`
- `create_object SALMON`: `number_of_objects 16` became `number_of_objects 24`

I have read it, not played it.

---

### 66

> **They ask:** Keep the relics 26 tiles apart.
>
> > *[Map of 6,025 characters, whole in the lesson itself.]*

**Vitruvius:** `temp_min_distance_group_placement` was 20 and is now 26. It keeps the relics apart from each other, and troubles nothing that is placed later.

This goes out:

```rms
create_object RELIC
{
  number_of_objects 5
  min_distance_to_players 25
  set_gaia_object_only
  temp_min_distance_group_placement 20
}
```

and this comes in:

```rms
create_object RELIC
{
  number_of_objects 5
  min_distance_to_players 25
  set_gaia_object_only
  temp_min_distance_group_placement 26
}
```

> **They ask:** Every player should have 7 berry bushes here, not 6.

**Vitruvius:** `number_of_objects` was 6 and is now 7. `set_place_for_every_player` gives it to all alike, so the game stays fair.

This goes out:

```rms
create_object FORAGE {
  number_of_objects 6
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 12
  min_distance_group_placement 5
  max_distance_to_other_zones 3
  terrain_to_place_on GRASS2
}
```

and this comes in:

```rms
create_object FORAGE {
  number_of_objects 7
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 12
  min_distance_group_placement 5
  max_distance_to_other_zones 3
  terrain_to_place_on GRASS2
}
```

> **They ask:** I typed it in by hand, and now something is wrong:
>
> ```rms
> create_object FORAGE {
>   number_of_object 7
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 12
>   min_distance_group_placement 5
>   max_distance_to_other_zones 3
>   terrain_to_place_on GRASS2
> }
> ```

**Vitruvius:** One letter is missing: `number_of_object` should be `number_of_objects`. The game does not know the shorter word. So it should stand:

```rms
create_object FORAGE {
  number_of_objects 7
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 12
  min_distance_group_placement 5
  max_distance_to_other_zones 3
  terrain_to_place_on GRASS2
}
```

> **They ask:** Remind me: what is different from my first version?

**Vitruvius:** These, compared with the map you sent:

- `create_object RELIC`: `temp_min_distance_group_placement 20` became `temp_min_distance_group_placement 26`
- `create_object FORAGE`: `number_of_objects 6` became `number_of_objects 7`

> **They ask:** ok. Bring the deer nearer to the towns.

**Vitruvius:** The ring was 16 to 23 tiles and is now 13 to 20. I moved both numbers: if the least were greater than the most, nothing would be placed at all. The number is my choice; change it as you like.

This goes out:

```rms
create_object DEER {
  number_of_objects 4
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 16
  max_distance_to_players 23
}
```

and this comes in:

```rms
create_object DEER {
  number_of_objects 4
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 13
  max_distance_to_players 20
}
```

> **They ask:** Next: The hills are too low.

**Vitruvius:** The number behind `create_elevation` is the greatest height. It was 5 and is now 6. Hills on little ground cannot rise so high, so a few stay lower.

This goes out:

```rms
create_elevation 5 {
  base_terrain GRASS
  number_of_tiles 500
  number_of_clumps 15
  set_scale_by_size
  set_scale_by_groups
}
```

and this comes in:

```rms
create_elevation 6 {
  base_terrain GRASS
  number_of_tiles 500
  number_of_clumps 15
  set_scale_by_size
  set_scale_by_groups
}
```

> **They ask:** That is all. Give me the complete file.

**Vitruvius:** > *[Map of 6,025 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_object RELIC`: `temp_min_distance_group_placement 20` became `temp_min_distance_group_placement 26`
- `create_object FORAGE`: `number_of_objects 6` became `number_of_objects 7`
- `create_object DEER`: `min_distance_to_players 16` became `min_distance_to_players 13`, `max_distance_to_players 23` became `max_distance_to_players 20`
- `create_elevation 5`: `create_elevation 5` became `create_elevation 6`

I have read it, not played it.

---

### 67

> **They ask:** The players have too little land of their own.
>
> > *[Map of 5,216 characters, whole in the lesson itself.]*

**Vitruvius:** `land_percent` was 10 and is now 20. That is for all players together: with eight, each has an eighth of it. The number is my choice; change it as you like.

This goes out:

```rms
create_player_lands
{
terrain_type GRASS
land_percent 10
base_size 10
right_border 1
left_border 1
top_border 1
bottom_border 1
}
```

and this comes in:

```rms
create_player_lands
{
terrain_type GRASS
land_percent 20
base_size 10
right_border 1
left_border 1
top_border 1
bottom_border 1
}
```

> **They ask:** You went too far there. Meet me in the middle.

**Vitruvius:** Then 15. That lies between 10, which you had, and 20.

This goes out:

```rms
create_player_lands
{
terrain_type GRASS
land_percent 20
base_size 10
right_border 1
left_border 1
top_border 1
bottom_border 1
}
```

and this comes in:

```rms
create_player_lands
{
terrain_type GRASS
land_percent 15
base_size 10
right_border 1
left_border 1
top_border 1
bottom_border 1
}
```

> **They ask:** Next: Bring the stone farther from the towns.

**Vitruvius:** The ring was 14 to 18 tiles and is now 17 to 21. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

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
max_distance_to_other_zones 5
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
min_distance_to_players 17
max_distance_to_players 21
min_distance_group_placement 8
max_distance_to_other_zones 5
}
```

> **They ask:** Thank you. The deer should lie 13 to 15 tiles from the town.

**Vitruvius:** The ring was 16 to 18 tiles and is now 13 to 15.

This goes out:

```rms
create_object DEER
{
number_of_objects 4
group_placement_radius 3
set_loose_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 16
max_distance_to_players 18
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
min_distance_to_players 13
max_distance_to_players 15
}
```

> **They ask:** That is all. Give me the complete file.

**Vitruvius:** > *[Map of 5,216 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_player_lands`: `land_percent 10` became `land_percent 15`
- `create_object STONE`: `min_distance_to_players 14` became `min_distance_to_players 17`, `max_distance_to_players 18` became `max_distance_to_players 21`
- `create_object DEER`: `min_distance_to_players 16` became `min_distance_to_players 13`, `max_distance_to_players 18` became `max_distance_to_players 15`

I have read it, not played it.

---

### 68

> **They ask:** I want 11 relics instead of 5.
>
> > *[Map of 6,660 characters, whole in the lesson itself.]*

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

> **They ask:** That is too much of a change. Something in between.

**Vitruvius:** Then 8. That lies between 5, which you had, and 11.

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
   number_of_objects            8
   min_distance_to_players     25
   temp_min_distance_group_placement 20
}
```

> **They ask:** And another thing. Every player should have 5 gold piles here, not 2.

**Vitruvius:** `number_of_objects` was 2 and is now 5. `set_place_for_every_player` gives it to all alike, so the game stays fair.

This goes out:

```rms
create_object GOLD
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
create_object GOLD
{
  number_of_groups 1
  number_of_objects 5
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

> **They ask:** wait, list what you changed until now

**Vitruvius:** These, compared with the map you sent:

- `create_object RELIC`: `number_of_objects 5` became `number_of_objects 8`
- `create_object GOLD`: `number_of_objects 2` became `number_of_objects 5`

> **They ask:** That is all. Give me the complete file.

**Vitruvius:** > *[Map of 6,660 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_object RELIC`: `number_of_objects 5` became `number_of_objects 8`
- `create_object GOLD`: `number_of_objects 2` became `number_of_objects 5`

I have read it, not played it.

---

### 69

> **They ask:** The water has too few snappers.
>
> > *[Map of 4,711 characters, whole in the lesson itself.]*

**Vitruvius:** `number_of_objects` was 100 and is now 200. The number is my choice; change it as you like.

This goes out:

```rms
create_object SNAPPER
{
  number_of_objects 100
  max_distance_to_other_zones 2
  temp_min_distance_group_placement 6
}
```

and this comes in:

```rms
create_object SNAPPER
{
  number_of_objects 200
  max_distance_to_other_zones 2
  temp_min_distance_group_placement 6
}
```

> **They ask:** Nice. I want fewer but larger woods. Look at `FOREST`.

**Vitruvius:** `number_of_clumps` was 60 and is now 20. The trees stay about as many: the same ground is divided into fewer, so each wood is larger. `set_scale_by_groups` still multiplies the number on larger maps.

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
  number_of_clumps 20
  set_scale_by_groups
  spacing_to_other_terrain_types 2
}
```

> **They ask:** Put `create_object SNAPPER` back the way it was, and keep the rest.

**Vitruvius:** As it was, and the rest stays:

This goes out:

```rms
create_object SNAPPER
{
  number_of_objects 200
  max_distance_to_other_zones 2
  temp_min_distance_group_placement 6
}
```

and this comes in:

```rms
create_object SNAPPER
{
  number_of_objects 100
  max_distance_to_other_zones 2
  temp_min_distance_group_placement 6
}
```

> **They ask:** Put it all together for me.

**Vitruvius:** > *[Map of 4,711 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_terrain FOREST`: `number_of_clumps 60` became `number_of_clumps 20`

I have read it, not played it.

---

### 70

> **They ask:** Make these stone piles poorer, but keep their number.
>
> > *[Map of 5,828 characters, whole in the lesson itself.]*

**Vitruvius:** `resource_delta -100` changes what each pile holds; the number of piles stays. Look at it in a real game, for a test from the scenario editor does not show it. The number is my choice; change it as you like.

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
min_distance_to_players 14
max_distance_to_players 17
min_distance_group_placement 7
temp_min_distance_group_placement 9
resource_delta -100
}
```

> **They ask:** And another thing. The gold should lie 9 to 12 tiles from the town.

**Vitruvius:** The ring was 12 to 15 tiles and is now 9 to 12. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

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

> **They ask:** The map will not load any more. This is what I typed:
>
> ```rms
> create_object GOLD
> {
> number_of_objects 6
> number_of_groups 2
> group_placement_radius 3
> set_tight_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 9
> max_distance_to_players 12
> min_distance_group_placement 7
> temp_min_distance_group_placement 9
> ```

**Vitruvius:** The closing brace is missing at the end, so the block never closes. So it should stand:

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

> **They ask:** ok. Let the relics in the field grow with the size of the map.

**Vitruvius:** `set_scaling_to_map_size` multiplies `number_of_objects`, and the number you have now counts for a map of 100 by 100 tiles. So every larger map gets more.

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
set_scaling_to_map_size
}
```

> **They ask:** Remind me: what is different from my first version?

**Vitruvius:** These, compared with the map you sent:

- `create_object STONE`: `resource_delta -100` is new
- `create_object GOLD`: `min_distance_to_players 12` became `min_distance_to_players 9`, `max_distance_to_players 15` became `max_distance_to_players 12`
- `create_object RELIC`: `set_scaling_to_map_size` is new

> **They ask:** whole file pls

**Vitruvius:** > *[Map of 5,871 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_object STONE`: `resource_delta -100` is new
- `create_object GOLD`: `min_distance_to_players 12` became `min_distance_to_players 9`, `max_distance_to_players 15` became `max_distance_to_players 12`
- `create_object RELIC`: `set_scaling_to_map_size` is new

I have read it, not played it.

---

### 71

> **They ask:** I want 3 relics instead of 5.
>
> > *[Map of 10,252 characters, whole in the lesson itself.]*

**Vitruvius:** `number_of_objects` was 5 and is now 3.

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
   number_of_objects            3
   min_distance_to_players     25
   temp_min_distance_group_placement 20
}
```

> **They ask:** Nice. The berry bushes should lie 16 to 18 tiles from the town.

**Vitruvius:** The ring was 10 to 12 tiles and is now 16 to 18. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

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

> **They ask:** I liked `create_object RELIC` better as it was. Undo that one only.

**Vitruvius:** As it was, and the rest stays:

This goes out:

```rms
create_object RELIC
{
   number_of_objects            3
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

> **They ask:** Done! Can I have all of it in one piece?

**Vitruvius:** > *[Map of 10,252 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_object FORAGE`: `min_distance_to_players 10` became `min_distance_to_players 16`, `max_distance_to_players 12` became `max_distance_to_players 18`

I have read it, not played it.

---

[Next page](wishes_v1_05.md)
