# Several wishes in a row about one map, page 2 of 6

### 19

> **They ask:** The hills are too low.
>
> > *[Map of 7,168 characters, whole in the lesson itself.]*

**Vitruvius:** The number behind `create_elevation` is the greatest height. It was 3 and is now 7. Hills on little ground cannot rise so high, so a few stay lower. The number is my choice; change it as you like.

This goes out:

```rms
create_elevation 3 {
  base_terrain LEAVES
  number_of_tiles 200
  number_of_clumps 50
  set_scale_by_size
  set_scale_by_groups
}
```

and this comes in:

```rms
create_elevation 7 {
  base_terrain LEAVES
  number_of_tiles 200
  number_of_clumps 50
  set_scale_by_size
  set_scale_by_groups
}
```

> **They ask:** I want 8 relics instead of 5.

**Vitruvius:** `number_of_objects` was 5 and is now 8.

This goes out:

```rms
create_object RELIC
{
  number_of_objects 5
  min_distance_to_players 25
  set_gaia_object_only
  temp_min_distance_group_placement 25
}
```

and this comes in:

```rms
create_object RELIC
{
  number_of_objects 8
  min_distance_to_players 25
  set_gaia_object_only
  temp_min_distance_group_placement 25
}
```

> **They ask:** I typed it in by hand, and now something is wrong:
>
> ```rms
> create_object RELIC
> {
>   number_of_object 8
>   min_distance_to_players 25
>   set_gaia_object_only
>   temp_min_distance_group_placement 25
> }
> ```

**Vitruvius:** One letter is missing: `number_of_object` should be `number_of_objects`. The game does not know the shorter word. So it should stand:

```rms
create_object RELIC
{
  number_of_objects 8
  min_distance_to_players 25
  set_gaia_object_only
  temp_min_distance_group_placement 25
}
```

> **They ask:** Next: The stone should lie 15 to 24 tiles from the town.

**Vitruvius:** The ring was 9 to 18 tiles and is now 15 to 24. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

This goes out:

```rms
create_object STONE {
  number_of_objects 5
  number_of_groups 1
  set_gaia_object_only
  set_place_for_every_player
  set_tight_grouping
  terrain_to_place_on GRASS2
  min_distance_to_players 9
  max_distance_to_players 18
  max_distance_to_other_zones 6
  min_distance_group_placement 7
}
```

and this comes in:

```rms
create_object STONE {
  number_of_objects 5
  number_of_groups 1
  set_gaia_object_only
  set_place_for_every_player
  set_tight_grouping
  terrain_to_place_on GRASS2
  min_distance_to_players 15
  max_distance_to_players 24
  max_distance_to_other_zones 6
  min_distance_group_placement 7
}
```

> **They ask:** Hmm, take the first change back.

**Vitruvius:** As it was, and the rest stays:

This goes out:

```rms
create_elevation 7 {
  base_terrain LEAVES
  number_of_tiles 200
  number_of_clumps 50
  set_scale_by_size
  set_scale_by_groups
}
```

and this comes in:

```rms
create_elevation 3 {
  base_terrain LEAVES
  number_of_tiles 200
  number_of_clumps 50
  set_scale_by_size
  set_scale_by_groups
}
```

> **They ask:** Then hand me the finished map.

**Vitruvius:** > *[Map of 7,169 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_object RELIC`: `number_of_objects 5` became `number_of_objects 8`
- `create_object STONE`: `min_distance_to_players 9` became `min_distance_to_players 15`, `max_distance_to_players 18` became `max_distance_to_players 24`

I have read it, not played it.

---

### 20

> **They ask:** The stone should lie 11 to 14 tiles from the town.
>
> > *[Map of 9,009 characters, whole in the lesson itself.]*

**Vitruvius:** The ring was 8 to 11 tiles and is now 11 to 14. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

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
    number_of_objects          3
    group_placement_radius     3
    set_tight_grouping
    set_gaia_object_only
    set_place_for_every_player
    min_distance_to_players    11
    max_distance_to_players    14
    min_distance_group_placement  7
}
```

> **They ask:** Next: Change `PINE_FOREST` from 10 to 6 percent.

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

> **They ask:** That is too much of a change. Something in between.

**Vitruvius:** Then 8. That lies between 10, which you had, and 6.

This goes out:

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

and this comes in:

```rms
create_terrain PINE_FOREST
{
  base_terrain DIRT3
  land_percent 8
  number_of_clumps 100
  set_scale_by_groups
  set_avoid_player_start_areas
}
```

> **They ask:** And another thing. Bring the deer farther from the towns.

**Vitruvius:** The ring was 9 to 11 tiles and is now 12 to 14. The number is my choice; change it as you like.

This goes out:

```rms
create_object DEER
{
  number_of_objects 4
  number_of_groups 1
  set_place_for_every_player
  set_gaia_object_only
  set_loose_grouping
  min_distance_to_players 9
  max_distance_to_players 11

}
```

and this comes in:

```rms
create_object DEER
{
  number_of_objects 4
  number_of_groups 1
  set_place_for_every_player
  set_gaia_object_only
  set_loose_grouping
  min_distance_to_players 12
  max_distance_to_players 14

}
```

> **They ask:** That is all. Give me the complete file.

**Vitruvius:** > *[Map of 9,010 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_object STONE`: `min_distance_to_players 8` became `min_distance_to_players 11`, `max_distance_to_players 11` became `max_distance_to_players 14`
- `create_terrain PINE_FOREST`: `land_percent 10` became `land_percent 8`
- `create_object DEER`: `min_distance_to_players 9` became `min_distance_to_players 12`, `max_distance_to_players 11` became `max_distance_to_players 14`

I have read it, not played it.

---

### 21

> **They ask:** Bring the berry bushes farther from the towns.
>
> > *[Map of 7,703 characters, whole in the lesson itself.]*

**Vitruvius:** The ring was 10 to 12 tiles and is now 16 to 18. I moved both numbers: if the least were greater than the most, nothing would be placed at all. The number is my choice; change it as you like.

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
  number_of_objects 6
  set_tight_grouping
  group_placement_radius 4
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 16
  max_distance_to_players 18
}
```

> **They ask:** And another thing. A few more deer for every player.

**Vitruvius:** `number_of_objects` was 4 and is now 5. `set_place_for_every_player` gives it to all alike, so the game stays fair.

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
  number_of_objects 5
  set_tight_grouping
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 14
  max_distance_to_players 30
}
```

> **They ask:** And another thing. I want 9 relics instead of 10.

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

> **They ask:** No, `create_object FORAGE` should be as in my own map again.

**Vitruvius:** As it was, and the rest stays:

This goes out:

```rms
create_object FORAGE
{
  number_of_objects 6
  set_tight_grouping
  group_placement_radius 4
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 16
  max_distance_to_players 18
}
```

and this comes in:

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

> **They ask:** Put it all together for me.

**Vitruvius:** > *[Map of 7,702 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_object DEER`: `number_of_objects 4` became `number_of_objects 5`
- `create_object RELIC`: `number_of_objects 10` became `number_of_objects 9`

I have read it, not played it.

---

### 22

> **They ask:** Here is my map. Less stone for everyone, I do not want castles so early.
>
> `Rubicon.rms`:
>
> > *[Map of 9,133 characters, whole in the lesson itself.]*

**Vitruvius:** Four piles instead of five for each player.

In `Rubicon.rms` this goes out:

```rms
create_object STONE {
  number_of_objects 5
  set_tight_grouping
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 13
  max_distance_to_players 17
  max_distance_to_other_zones 3
}
```

and this comes in:

```rms
create_object STONE {
  number_of_objects 4
  set_tight_grouping
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 13
  max_distance_to_players 17
  max_distance_to_other_zones 3
}
```

> **They ask:** And halve the gold out in the field.

**Vitruvius:** Three groups of four instead of six. `set_scaling_to_map_size` still makes them more on a larger map.

In `Rubicon.rms` this goes out:

```rms
create_object GOLD {
  number_of_objects 4
  number_of_groups 6
  set_scaling_to_map_size
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 26
  temp_min_distance_group_placement 12
  max_distance_to_other_zones 4
}
```

and this comes in:

```rms
create_object GOLD {
  number_of_objects 4
  number_of_groups 3
  set_scaling_to_map_size
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 26
  temp_min_distance_group_placement 12
  max_distance_to_other_zones 4
}
```

> **They ask:** Hmm, put the stone back the way it was. Keep the gold.

**Vitruvius:** The stone as it was at first, five piles:

In `Rubicon.rms` this goes out:

```rms
create_object STONE {
  number_of_objects 4
  set_tight_grouping
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 13
  max_distance_to_players 17
  max_distance_to_other_zones 3
}
```

and this comes in:

```rms
create_object STONE {
  number_of_objects 5
  set_tight_grouping
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 13
  max_distance_to_players 17
  max_distance_to_other_zones 3
}
```

> **They ask:** Now wolves.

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

Pairs, at least 30 tiles from the towns.

> **They ask:** The map will not load any more. I typed this:
>
> ```rms
> create_object WOLF {
>   number_of_objects 2
>   number_of_groups 4
>   set_scaling_to_map_size
>   set_loose_grouping
>   set_gaia_object_only
>   min_distance_to_players 30
>   temp_min_distance_group_placement 15
> ```

**Vitruvius:** The closing brace is missing under the last line. Without it the block never ends. Here it is whole:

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

> **They ask:** It works! Everything together now, please.

**Vitruvius:** The gold in the field halved, wolves in the wild, and the stone as you first had it:

`Rubicon.rms`:

> *[Map of 9,337 characters, whole in the lesson itself.]*

I have read it, not played it.

---

### 23

> **They ask:** Every player should have 8 berry bushes here, not 6.
>
> > *[Map of 6,666 characters, whole in the lesson itself.]*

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

> **They ask:** Half of that would do.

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

> **They ask:** Nice. Change the salmons from 8 to 12.

**Vitruvius:** `number_of_objects` was 8 and is now 12. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.

This goes out:

```rms
create_object SALMON
{
   number_of_objects  8
   set_gaia_object_only
   terrain_to_place_on      WATER
   set_scaling_to_map_size
   min_distance_group_placement    2
}
```

and this comes in:

```rms
create_object SALMON
{
   number_of_objects  12
   set_gaia_object_only
   terrain_to_place_on      WATER
   set_scaling_to_map_size
   min_distance_group_placement    2
}
```

> **They ask:** It does not do what you said. I have this now:
>
> ```rms
> create_object SALMON
> {
>    number_of_objects  12
>    set_gaia object_only
>    terrain_to_place_on      WATER
>    set_scaling_to_map_size
>    min_distance_group_placement    2
> }
> ```

**Vitruvius:** An underscore is missing: `set_gaia object_only` must be one word, `set_gaia_object_only`. So it should stand:

```rms
create_object SALMON
{
   number_of_objects  12
   set_gaia_object_only
   terrain_to_place_on      WATER
   set_scaling_to_map_size
   min_distance_group_placement    2
}
```

> **They ask:** Good. The deer should lie 20 to 36 tiles from the town.

**Vitruvius:** The ring was 14 to 30 tiles and is now 20 to 36. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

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
  min_distance_to_players    20
  max_distance_to_players    36
}
```

> **They ask:** Good. Fewer relics, please.

**Vitruvius:** `number_of_objects` was 8 and is now 3. The number is my choice; change it as you like.

This goes out:

```rms
create_object RELIC
{
   number_of_objects  8
   set_gaia_object_only
   terrain_to_place_on      LEAVES
   set_scaling_to_map_size
   min_distance_group_placement    10
}
```

and this comes in:

```rms
create_object RELIC
{
   number_of_objects  3
   set_gaia_object_only
   terrain_to_place_on      LEAVES
   set_scaling_to_map_size
   min_distance_group_placement    10
}
```

> **They ask:** Now the whole map, please.

**Vitruvius:** > *[Map of 6,667 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_object FORAGE`: `number_of_objects 6` became `number_of_objects 7`
- `create_object SALMON`: `number_of_objects 8` became `number_of_objects 12`
- `create_object DEER`: `min_distance_to_players 14` became `min_distance_to_players 20`, `max_distance_to_players 30` became `max_distance_to_players 36`
- `create_object RELIC`: `number_of_objects 8` became `number_of_objects 3`

I have read it, not played it.

---

### 24

> **They ask:** Change the shore fish from 40 to 80.
>
> > *[Map of 5,395 characters, whole in the lesson itself.]*

**Vitruvius:** `number_of_objects` was 40 and is now 80. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.

This goes out:

```rms
create_object SHORE_FISH
{
number_of_objects 40
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 3
min_distance_group_placement 3
}
```

and this comes in:

```rms
create_object SHORE_FISH
{
number_of_objects 80
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 3
min_distance_group_placement 3
}
```

> **They ask:** You went too far there. Meet me in the middle.

**Vitruvius:** Then 60. That lies between 40, which you had, and 80.

This goes out:

```rms
create_object SHORE_FISH
{
number_of_objects 80
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 3
min_distance_group_placement 3
}
```

and this comes in:

```rms
create_object SHORE_FISH
{
number_of_objects 60
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 3
min_distance_group_placement 3
}
```

> **They ask:** Thank you. Every player should have 7 deer here, not 4.

**Vitruvius:** `number_of_objects` was 4 and is now 7. `set_place_for_every_player` gives it to all alike, so the game stays fair.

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
max_distance_to_players 21
}
```

and this comes in:

```rms
create_object DEER
{
number_of_objects 7
group_placement_radius 3
set_loose_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 18
max_distance_to_players 21
}
```

> **They ask:** It does not do what you said. I have this now:
>
> ```rms
> create_object DEER
> {
> number_of_objects 7
> group_placement_radius 3
> set_loose grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 18
> max_distance_to_players 21
> }
> ```

**Vitruvius:** An underscore is missing: `set_loose grouping` must be one word, `set_loose_grouping`. So it should stand:

```rms
create_object DEER
{
number_of_objects 7
group_placement_radius 3
set_loose_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 18
max_distance_to_players 21
}
```

> **They ask:** Put it all together for me.

**Vitruvius:** > *[Map of 5,395 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_object SHORE_FISH`: `number_of_objects 40` became `number_of_objects 60`
- `create_object DEER`: `number_of_objects 4` became `number_of_objects 7`

I have read it, not played it.

---

### 25

> **They ask:** A few more berry bushes for every player.
>
> > *[Map of 5,216 characters, whole in the lesson itself.]*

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
max_distance_to_other_zones 4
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
max_distance_to_other_zones 4
}
```

> **They ask:** That is too much of a change. Something in between.

**Vitruvius:** Then 6. That lies between 5, which you had, and 8.

This goes out:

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
max_distance_to_other_zones 4
}
```

and this comes in:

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
min_distance_group_placement 6
max_distance_to_other_zones 4
}
```

> **They ask:** Next: I want 3 relics instead of 5.

**Vitruvius:** `number_of_objects` was 5 and is now 3.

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
number_of_objects 3
min_distance_to_players 25
min_distance_group_placement 5
temp_min_distance_group_placement 20
}
```

> **They ask:** The stone should lie 17 to 21 tiles from the town.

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

> **They ask:** No, `create_object FORAGE` should be as in my own map again.

**Vitruvius:** As it was, and the rest stays:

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
min_distance_group_placement 6
max_distance_to_other_zones 4
}
```

and this comes in:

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
max_distance_to_other_zones 4
}
```

> **They ask:** Now the whole map, please.

**Vitruvius:** > *[Map of 5,216 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_object RELIC`: `number_of_objects 5` became `number_of_objects 3`
- `create_object STONE`: `min_distance_to_players 14` became `min_distance_to_players 17`, `max_distance_to_players 18` became `max_distance_to_players 21`

I have read it, not played it.

---

### 26

> **They ask:** Bring the berry bushes nearer to the towns.
>
> > *[Map of 8,984 characters, whole in the lesson itself.]*

**Vitruvius:** The ring was 10 to 12 tiles and is now 7 to 9. I moved both numbers: if the least were greater than the most, nothing would be placed at all. The number is my choice; change it as you like.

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
  min_distance_to_players    7
  max_distance_to_players    9
  min_distance_group_placement  6
}
```

> **They ask:** There are too many wolves.

**Vitruvius:** `number_of_groups` was 2 and is now 1. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.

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
  number_of_groups          1
  set_loose_grouping
  number_of_objects 1
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 12
  min_distance_to_players    40
  max_distance_to_players    120
}
```

> **They ask:** Before we go on: which changes are in it now?

**Vitruvius:** These, compared with the map you sent:

- `create_object FORAGE`: `min_distance_to_players 10` became `min_distance_to_players 7`, `max_distance_to_players 12` became `max_distance_to_players 9`
- `create_object WOLF`: `number_of_groups 2` became `number_of_groups 1`

> **They ask:** Put it all together for me.

**Vitruvius:** > *[Map of 8,982 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_object FORAGE`: `min_distance_to_players 10` became `min_distance_to_players 7`, `max_distance_to_players 12` became `max_distance_to_players 9`
- `create_object WOLF`: `number_of_groups 2` became `number_of_groups 1`

I have read it, not played it.

---

### 27

> **They ask:** More forest in this map, please, it looks bare.
>
> `Rubicon.rms`:
>
> > *[Map of 9,133 characters, whole in the lesson itself.]*

**Vitruvius:** The leafy wood rises from 8 to 14 percent of the map. The number is my choice; the pines stay at 5.

In `Rubicon.rms` this goes out:

```rms
create_terrain FOREST {
  base_terrain GRASS
  land_percent 8
  number_of_clumps 13
  set_scale_by_groups
  spacing_to_other_terrain_types 4
  set_avoid_player_start_areas 12
}
```

and this comes in:

```rms
create_terrain FOREST {
  base_terrain GRASS
  land_percent 14
  number_of_clumps 13
  set_scale_by_groups
  spacing_to_other_terrain_types 4
  set_avoid_player_start_areas 12
}
```

> **They ask:** Now I can hardly walk. A bit less.

**Vitruvius:** Then 11, in the middle.

In `Rubicon.rms` this goes out:

```rms
create_terrain FOREST {
  base_terrain GRASS
  land_percent 14
  number_of_clumps 13
  set_scale_by_groups
  spacing_to_other_terrain_types 4
  set_avoid_player_start_areas 12
}
```

and this comes in:

```rms
create_terrain FOREST {
  base_terrain GRASS
  land_percent 11
  number_of_clumps 13
  set_scale_by_groups
  spacing_to_other_terrain_types 4
  set_avoid_player_start_areas 12
}
```

If it is still too narrow for an army, lower `number_of_clumps` too: the same trees in fewer woods leave wider ways between them.

> **They ask:** Good. A few extra boars out in the wild.

**Vitruvius:** Put this after the last block, `create_object DEER`:

```rms
create_object BOAR {
  number_of_objects 1
  number_of_groups 3
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_to_players 28
  temp_min_distance_group_placement 15
}
```

They stand alone, at least 28 tiles from every town. The two boars that each player has at home are another block, and untouched.

> **They ask:** I put quotation marks around the script name so it looks cleaner: `#includeXS "rubicon.xs"`. Since then nobody is told who crosses.

**Vitruvius:** The marks are the fault. `#includeXS` takes the name bare:

```rms
#includeXS rubicon.xs
```

In an `.xs` file it is the other way round: there `include "river.xs";` needs the marks.

> **They ask:** Thanks! All of it in one piece?

**Vitruvius:** With 11 percent leafy wood, wild boars, and the script hooked in again:

`Rubicon.rms`:

> *[Map of 9,317 characters, whole in the lesson itself.]*

I have read it, not played it.

---

### 28

> **They ask:** There is too little wood. Look at `FOREST`.
>
> > *[Map of 11,818 characters, whole in the lesson itself.]*

**Vitruvius:** `land_percent` was 15 and is now 17. It is a share of the whole map, divided among the clumps, and only ground of `GRASS3` can become wood. The number is my choice; change it as you like.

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

> **They ask:** And another thing. A few more berry bushes for every player.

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

> **They ask:** Good. The water has too many shore fish.

**Vitruvius:** `number_of_objects` was 25 and is now 12. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.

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
  number_of_objects 12
     set_scaling_to_map_size
     min_distance_group_placement 5
     set_gaia_object_only
}
```

> **They ask:** Hmm, take the first change back.

**Vitruvius:** As it was, and the rest stays:

This goes out:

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

and this comes in:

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

> **They ask:** Then hand me the finished map.

**Vitruvius:** > *[Map of 11,818 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_object FORAGE`: `number_of_objects 6` became `number_of_objects 7`
- `create_object SHORE_FISH`: `number_of_objects 25` became `number_of_objects 12`

I have read it, not played it.

---

### 29

> **They ask:** There is too little wood. Look at `FOREST`.
>
> > *[Map of 5,395 characters, whole in the lesson itself.]*

**Vitruvius:** `land_percent` was 10 and is now 15. It is a share of the whole map, divided among the clumps, and only ground of `GRASS` can become wood. The number is my choice; change it as you like.

This goes out:

```rms
create_terrain FOREST
{
base_terrain GRASS
land_percent 10
number_of_clumps 16
set_scale_by_groups
spacing_to_other_terrain_types 4
set_avoid_player_start_areas
}
```

and this comes in:

```rms
create_terrain FOREST
{
base_terrain GRASS
land_percent 15
number_of_clumps 16
set_scale_by_groups
spacing_to_other_terrain_types 4
set_avoid_player_start_areas
}
```

> **They ask:** Thank you. A little more stone for every player.

**Vitruvius:** `number_of_objects` was 5 and is now 7. `set_place_for_every_player` gives it to all alike, so the game stays fair.

This goes out:

```rms
create_object STONE
{
number_of_objects 5
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 14
max_distance_to_players 19
min_distance_group_placement 9
max_distance_to_other_zones 7
}
```

and this comes in:

```rms
create_object STONE
{
number_of_objects 7
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 14
max_distance_to_players 19
min_distance_group_placement 9
max_distance_to_other_zones 7
}
```

> **They ask:** I typed it in by hand, and now something is wrong:
>
> ```rms
> create_object STONE
> {
> number_of_object 7
> group_placement_radius 3
> set_tight_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 14
> max_distance_to_players 19
> min_distance_group_placement 9
> max_distance_to_other_zones 7
> }
> ```

**Vitruvius:** One letter is missing: `number_of_object` should be `number_of_objects`. The game does not know the shorter word. So it should stand:

```rms
create_object STONE
{
number_of_objects 7
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 14
max_distance_to_players 19
min_distance_group_placement 9
max_distance_to_other_zones 7
}
```

> **They ask:** ok. Change the shore fish from 40 to 80.

**Vitruvius:** `number_of_objects` was 40 and is now 80. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.

This goes out:

```rms
create_object SHORE_FISH
{
number_of_objects 40
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 3
min_distance_group_placement 3
}
```

and this comes in:

```rms
create_object SHORE_FISH
{
number_of_objects 80
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 3
min_distance_group_placement 3
}
```

> **They ask:** I liked `create_terrain FOREST` better as it was. Undo that one only.

**Vitruvius:** As it was, and the rest stays:

This goes out:

```rms
create_terrain FOREST
{
base_terrain GRASS
land_percent 15
number_of_clumps 16
set_scale_by_groups
spacing_to_other_terrain_types 4
set_avoid_player_start_areas
}
```

and this comes in:

```rms
create_terrain FOREST
{
base_terrain GRASS
land_percent 10
number_of_clumps 16
set_scale_by_groups
spacing_to_other_terrain_types 4
set_avoid_player_start_areas
}
```

> **They ask:** That is all. Give me the complete file.

**Vitruvius:** > *[Map of 5,395 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_object STONE`: `number_of_objects 5` became `number_of_objects 7`
- `create_object SHORE_FISH`: `number_of_objects 40` became `number_of_objects 80`

I have read it, not played it.

---

### 30

> **They ask:** I want many small woods instead of a few large ones. Look at `PINE_FOREST`.
>
> > *[Map of 10,958 characters, whole in the lesson itself.]*

**Vitruvius:** `number_of_clumps` was 40 and is now 80. The trees stay about as many: the same ground is divided into more pieces, so each is smaller. `set_scale_by_groups` still multiplies the number on larger maps. The number is my choice; change it as you like.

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

> **They ask:** Half of that would do.

**Vitruvius:** Then 60. That lies between 40, which you had, and 80.

This goes out:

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

and this comes in:

```rms
create_terrain        PINE_FOREST
{
  base_terrain        LEAVES
  number_of_clumps      60
  land_percent        5
  set_avoid_player_start_areas
  set_scale_by_groups

}
```

> **They ask:** And another thing. The relics must lie at least 35 tiles from every town.

**Vitruvius:** `min_distance_to_players` was 25 and is now 35. It is measured from the middle of each player's land. On a small map, too great a distance leaves no room and relics go missing, so count them on the smallest size you play.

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
   min_distance_to_players     35
   temp_min_distance_group_placement 20
}
```

> **They ask:** The map will not load any more. This is what I typed:
>
> ```rms
> create_object RELIC
> {
>    number_of_objects            5
>    min_distance_to_players     35
>    temp_min_distance_group_placement 20
> ```

**Vitruvius:** The closing brace is missing at the end, so the block never closes. So it should stand:

```rms
create_object RELIC
{
   number_of_objects            5
   min_distance_to_players     35
   temp_min_distance_group_placement 20
}
```

> **They ask:** Done! Can I have all of it in one piece?

**Vitruvius:** > *[Map of 10,958 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_terrain PINE_FOREST`: `number_of_clumps 40` became `number_of_clumps 60`
- `create_object RELIC`: `min_distance_to_players 25` became `min_distance_to_players 35`

I have read it, not played it.

---

### 31

> **They ask:** The relics must lie at least 35 tiles from every town.
>
> > *[Map of 7,234 characters, whole in the lesson itself.]*

**Vitruvius:** `min_distance_to_players` was 25 and is now 35. It is measured from the middle of each player's land. On a small map, too great a distance leaves no room and relics go missing, so count them on the smallest size you play.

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

> **They ask:** Thank you. The wolves eat my villagers in the first minute. Keep them away from the towns.

**Vitruvius:** `min_distance_to_players` was 40 and is now 55. They begin that far away; they may still walk nearer. The number is my choice; change it as you like.

This goes out:

```rms
create_object WOLF
{
number_of_groups 3
number_of_objects 1
set_loose_grouping
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 15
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
temp_min_distance_group_placement 15
min_distance_to_players 55
}
```

> **They ask:** It does not do what you said. I have this now:
>
> ```rms
> create_object WOLF
> {
> number_of_groups 3
> number_of_objects 1
> set_loose grouping
> set_scaling_to_map_size
> set_gaia_object_only
> temp_min_distance_group_placement 15
> min_distance_to_players 55
> }
> ```

**Vitruvius:** An underscore is missing: `set_loose grouping` must be one word, `set_loose_grouping`. So it should stand:

```rms
create_object WOLF
{
number_of_groups 3
number_of_objects 1
set_loose_grouping
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 15
min_distance_to_players 55
}
```

> **They ask:** And another thing. The hills are too low.

**Vitruvius:** The number behind `create_elevation` is the greatest height. It was 5 and is now 6. Hills on little ground cannot rise so high, so a few stay lower.

This goes out:

```rms
create_elevation 5
{
base_terrain GRASS
number_of_clumps 10
number_of_tiles 1500
set_scale_by_groups
set_scale_by_size
}
```

and this comes in:

```rms
create_elevation 6
{
base_terrain GRASS
number_of_clumps 10
number_of_tiles 1500
set_scale_by_groups
set_scale_by_size
}
```

> **They ask:** Put `create_object RELIC` back the way it was, and keep the rest.

**Vitruvius:** As it was, and the rest stays:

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
min_distance_to_players 25
min_distance_group_placement 5
temp_min_distance_group_placement 20
}
```

> **They ask:** Done! Can I have all of it in one piece?

**Vitruvius:** > *[Map of 7,234 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_object WOLF`: `min_distance_to_players 40` became `min_distance_to_players 55`
- `create_elevation 5`: `create_elevation 5` became `create_elevation 6`

I have read it, not played it.

---

### 32

> **They ask:** No wolves within 55 tiles of a town.
>
> > *[Map of 11,184 characters, whole in the lesson itself.]*

**Vitruvius:** `min_distance_to_players` was 40 and is now 55. They begin that far away; they may still walk nearer.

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
  min_distance_to_players    55
  max_distance_to_players    120
}
```

> **They ask:** `FOREST` should stand in 30 pieces, not 60.

**Vitruvius:** `number_of_clumps` was 60 and is now 30. The trees stay about as many: the same ground is divided into fewer, so each wood is larger. `set_scale_by_groups` still multiplies the number on larger maps.

This goes out:

```rms
  create_terrain FOREST
  {
    base_terrain BEACH
    land_percent 3
    number_of_clumps 60
    clumping_factor 25
    spacing_to_other_terrain_types 2
    set_avoid_player_start_areas
    set_scale_by_groups
  }
```

and this comes in:

```rms
  create_terrain FOREST
  {
    base_terrain BEACH
    land_percent 3
    number_of_clumps 30
    clumping_factor 25
    spacing_to_other_terrain_types 2
    set_avoid_player_start_areas
    set_scale_by_groups
  }
```

> **They ask:** Nice. The water has too few shore fish.

**Vitruvius:** `number_of_objects` was 25 and is now 50. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`. The number is my choice; change it as you like.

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

> **They ask:** Remind me: what is different from my first version?

**Vitruvius:** These, compared with the map you sent:

- `create_object WOLF`: `min_distance_to_players 40` became `min_distance_to_players 55`
- `create_terrain FOREST`: `number_of_clumps 60` became `number_of_clumps 30`
- `create_object SHORE_FISH`: `number_of_objects 25` became `number_of_objects 50`

> **They ask:** No, `create_object WOLF` should be as in my own map again.

**Vitruvius:** As it was, and the rest stays:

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
  min_distance_to_players    55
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
  min_distance_to_players    40
  max_distance_to_players    120
}
```

> **They ask:** Done! Can I have all of it in one piece?

**Vitruvius:** > *[Map of 11,184 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_terrain FOREST`: `number_of_clumps 60` became `number_of_clumps 30`
- `create_object SHORE_FISH`: `number_of_objects 25` became `number_of_objects 50`

I have read it, not played it.

---

### 33

> **They ask:** Make these stone piles richer, but not more of them.
>
> > *[Map of 5,188 characters, whole in the lesson itself.]*

**Vitruvius:** `resource_delta 100` changes what each pile holds; the number of piles stays. Look at it in a real game, for a test from the scenario editor does not show it. The number is my choice; change it as you like.

This goes out:

```rms
create_object STONE
{
  number_of_objects          4
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    6
  max_distance_to_players    12
  temp_min_distance_group_placement  5
}
```

and this comes in:

```rms
create_object STONE
{
  number_of_objects          4
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    6
  max_distance_to_players    12
  temp_min_distance_group_placement  5
  resource_delta 100
}
```

> **They ask:** Good. Give the lands of the players 31 percent of the map, not 24.

**Vitruvius:** `land_percent` was 24 and is now 31. That is for all players together: with eight, each has an eighth of it.

This goes out:

```rms
create_player_lands
{
terrain_type SNOW
  land_percent 24
  base_size 12
  border_fuzziness 20
clumping_factor 6
left_border 12
right_border 12
top_border 12
bottom_border 12
other_zone_avoidance_distance 14
base_elevation 7
set_zone_by_team
}
```

and this comes in:

```rms
create_player_lands
{
terrain_type SNOW
  land_percent 31
  base_size 12
  border_fuzziness 20
clumping_factor 6
left_border 12
right_border 12
top_border 12
bottom_border 12
other_zone_avoidance_distance 14
base_elevation 7
set_zone_by_team
}
```

> **They ask:** The map will not load any more. This is what I typed:
>
> ```rms
> create_player_lands
> {
> terrain_type SNOW
>   land_percent 31
>   base_size 12
>   border_fuzziness 20
> clumping_factor 6
> left_border 12
> right_border 12
> top_border 12
> bottom_border 12
> other_zone_avoidance_distance 14
> base_elevation 7
> set_zone_by_team
> ```

**Vitruvius:** The closing brace is missing at the end, so the block never closes. So it should stand:

```rms
create_player_lands
{
terrain_type SNOW
  land_percent 31
  base_size 12
  border_fuzziness 20
clumping_factor 6
left_border 12
right_border 12
top_border 12
bottom_border 12
other_zone_avoidance_distance 14
base_elevation 7
set_zone_by_team
}
```

> **They ask:** Hmm, take the first change back.

**Vitruvius:** As it was, and the rest stays:

This goes out:

```rms
create_object STONE
{
  number_of_objects          4
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    6
  max_distance_to_players    12
  temp_min_distance_group_placement  5
  resource_delta 100
}
```

and this comes in:

```rms
create_object STONE
{
  number_of_objects          4
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    6
  max_distance_to_players    12
  temp_min_distance_group_placement  5
}
```

> **They ask:** I am content. The whole script, please.

**Vitruvius:** > *[Map of 5,188 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_player_lands`: `land_percent 24` became `land_percent 31`

I have read it, not played it.

---

### 34

> **They ask:** The berry bushes should lie 13 to 15 tiles from the town.
>
> > *[Map of 5,564 characters, whole in the lesson itself.]*

**Vitruvius:** The ring was 10 to 12 tiles and is now 13 to 15. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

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
number_of_objects 5
number_of_groups 1
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 13
max_distance_to_players 15
min_distance_group_placement 6
}
```

> **They ask:** Next: The relics lie too near the towns. Push them out.

**Vitruvius:** `min_distance_to_players` was 25 and is now 33. It is measured from the middle of each player's land. On a small map, too great a distance leaves no room and relics go missing, so count them on the smallest size you play. The number is my choice; change it as you like.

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

> **They ask:** I typed it in by hand, and now something is wrong:
>
> ```rms
> create_object RELIC
> {
> number_of_object 5
> min_distance_to_players 33
> min_distance_group_placement 5
> temp_min_distance_group_placement 20
> }
> ```

**Vitruvius:** One letter is missing: `number_of_object` should be `number_of_objects`. The game does not know the shorter word. So it should stand:

```rms
create_object RELIC
{
number_of_objects 5
min_distance_to_players 33
min_distance_group_placement 5
temp_min_distance_group_placement 20
}
```

> **They ask:** That is all. Give me the complete file.

**Vitruvius:** > *[Map of 5,564 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_object FORAGE`: `min_distance_to_players 10` became `min_distance_to_players 13`, `max_distance_to_players 12` became `max_distance_to_players 15`
- `create_object RELIC`: `min_distance_to_players 25` became `min_distance_to_players 33`

I have read it, not played it.

---

### 35

> **They ask:** The wolves eat my villagers in the first minute. Keep them away from the towns.
>
> > *[Map of 11,384 characters, whole in the lesson itself.]*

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

> **They ask:** Not quite so far, please.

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

> **They ask:** Bring the deer farther from the towns.

**Vitruvius:** The ring was 18 to 24 tiles and is now 21 to 27. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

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
  number_of_objects        4
  group_placement_radius      3
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      21
  max_distance_to_players      27
  min_distance_group_placement  9
  max_distance_to_other_zones  10
}
```

> **They ask:** Put `create_object WOLF` back the way it was, and keep the rest.

**Vitruvius:** As it was, and the rest stays:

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
  min_distance_to_players    42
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
  min_distance_to_players    40
  max_distance_to_players    120
}
```

> **They ask:** Done! Can I have all of it in one piece?

**Vitruvius:** > *[Map of 11,384 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_object DEER`: `min_distance_to_players 18` became `min_distance_to_players 21`, `max_distance_to_players 24` became `max_distance_to_players 27`

I have read it, not played it.

---

### 36

> **They ask:** I want 9 relics instead of 5.
>
> > *[Map of 5,565 characters, whole in the lesson itself.]*

**Vitruvius:** `number_of_objects` was 5 and is now 9.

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
number_of_objects 9
min_distance_to_players 25
min_distance_group_placement 5
temp_min_distance_group_placement 20
}
```

> **They ask:** That is too much of a change. Something in between.

**Vitruvius:** Then 7. That lies between 5, which you had, and 9.

This goes out:

```rms
create_object RELIC
{
number_of_objects 9
min_distance_to_players 25
min_distance_group_placement 5
temp_min_distance_group_placement 20
}
```

and this comes in:

```rms
create_object RELIC
{
number_of_objects 7
min_distance_to_players 25
min_distance_group_placement 5
temp_min_distance_group_placement 20
}
```

> **They ask:** Nice. The berry bushes should lie 7 to 8 tiles from the town.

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

> **They ask:** Nice. There are too few wolves.

**Vitruvius:** `number_of_groups` was 3 and is now 5. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`. The number is my choice; change it as you like.

This goes out:

```rms
create_object WOLF
{
number_of_groups 3
number_of_objects 1
set_loose_grouping
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 15
min_distance_to_players 40
}
```

and this comes in:

```rms
create_object WOLF
{
number_of_groups 5
number_of_objects 1
set_loose_grouping
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 15
min_distance_to_players 40
}
```

> **They ask:** I liked `create_object RELIC` better as it was. Undo that one only.

**Vitruvius:** As it was, and the rest stays:

This goes out:

```rms
create_object RELIC
{
number_of_objects 7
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
}
```

> **They ask:** Done! Can I have all of it in one piece?

**Vitruvius:** > *[Map of 5,563 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_object FORAGE`: `min_distance_to_players 11` became `min_distance_to_players 7`, `max_distance_to_players 12` became `max_distance_to_players 8`
- `create_object WOLF`: `number_of_groups 3` became `number_of_groups 5`

I have read it, not played it.

---

[Next page](wishes_v1_03.md)
