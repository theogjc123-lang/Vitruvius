# Several wishes in a row about one map, page 5 of 6

### 72

> **They ask:** Sometimes `PALM_DESERT` grows right beside my Town Center. Stop that.
>
> > *[Map of 10,131 characters, whole in the lesson itself.]*

**Vitruvius:** `set_avoid_player_start_areas 10` keeps this wood about 10 tiles from the middle of each player's land. The number behind it works only in the Definitive Edition. The number is my choice; change it as you like.

This goes out:

```rms
create_terrain PALM_DESERT
{
  base_terrain BEACH
  land_percent 1
  number_of_clumps 32
  set_scale_by_groups
}
```

and this comes in:

```rms
create_terrain PALM_DESERT
{
  base_terrain BEACH
  land_percent 1
  number_of_clumps 32
  set_scale_by_groups
  set_avoid_player_start_areas 10
}
```

> **They ask:** A few more boars for every player.

**Vitruvius:** `number_of_objects` was 2 and is now 4. `set_place_for_every_player` gives it to all alike, so the game stays fair.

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
  number_of_objects 4
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 16
  max_distance_to_players 22
}
```

> **They ask:** Half of that would do.

**Vitruvius:** Then 3. That lies between 2, which you had, and 4.

This goes out:

```rms
create_object BOAR
{
  number_of_objects 4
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

> **They ask:** Remind me: what is different from my first version?

**Vitruvius:** These, compared with the map you sent:

- `create_terrain PALM_DESERT`: `set_avoid_player_start_areas 10` is new
- `create_object BOAR`: `number_of_objects 2` became `number_of_objects 3`

> **They ask:** Good. I want fewer but larger woods. Look at `BAMBOO`.

**Vitruvius:** `number_of_clumps` was 16 and is now 5. The trees stay about as many: the same ground is divided into fewer, so each wood is larger. `set_scale_by_groups` still multiplies the number on larger maps.

This goes out:

```rms
create_terrain BAMBOO
{
  base_terrain GRASS
  land_percent 5
  number_of_clumps 16
  set_scale_by_groups
  set_avoid_player_start_areas
}
```

and this comes in:

```rms
create_terrain BAMBOO
{
  base_terrain GRASS
  land_percent 5
  number_of_clumps 5
  set_scale_by_groups
  set_avoid_player_start_areas
}
```

> **They ask:** Good. The berry bushes should lie 13 to 15 tiles from the town.

**Vitruvius:** The ring was 10 to 12 tiles and is now 13 to 15. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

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
  number_of_objects 6
  set_tight_grouping
  group_placement_radius 4
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 13
  max_distance_to_players 15
}
```

> **They ask:** Then hand me the finished map.

**Vitruvius:** > *[Map of 10,164 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_terrain PALM_DESERT`: `set_avoid_player_start_areas 10` is new
- `create_object BOAR`: `number_of_objects 2` became `number_of_objects 3`
- `create_terrain BAMBOO`: `number_of_clumps 16` became `number_of_clumps 5`
- `create_object FORAGE`: `min_distance_to_players 10` became `min_distance_to_players 13`, `max_distance_to_players 12` became `max_distance_to_players 15`

I have read it, not played it.

---

### 73

> **They ask:** The hills are too high.
>
> > *[Map of 5,395 characters, whole in the lesson itself.]*

**Vitruvius:** The number behind `create_elevation` is the greatest height. It was 7 and is now 6. The number is my choice; change it as you like.

This goes out:

```rms
create_elevation 7
{
base_terrain GRASS3
number_of_tiles 9999
number_of_clumps 9999
}
```

and this comes in:

```rms
create_elevation 6
{
base_terrain GRASS3
number_of_tiles 9999
number_of_clumps 9999
}
```

> **They ask:** ok. The berry bushes should lie 15 to 16 tiles from the town.

**Vitruvius:** The ring was 11 to 12 tiles and is now 15 to 16. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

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
min_distance_to_players 15
max_distance_to_players 16
min_distance_group_placement 5
}
```

> **They ask:** wait, list what you changed until now

**Vitruvius:** These, compared with the map you sent:

- `create_elevation 7`: `create_elevation 7` became `create_elevation 6`
- `create_object FORAGE`: `min_distance_to_players 11` became `min_distance_to_players 15`, `max_distance_to_players 12` became `max_distance_to_players 16`

> **They ask:** Thank you. Change the shore fish from 40 to 80.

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

> **They ask:** Put `create_elevation 7` back the way it was, and keep the rest.

**Vitruvius:** As it was, and the rest stays:

This goes out:

```rms
create_elevation 6
{
base_terrain GRASS3
number_of_tiles 9999
number_of_clumps 9999
}
```

and this comes in:

```rms
create_elevation 7
{
base_terrain GRASS3
number_of_tiles 9999
number_of_clumps 9999
}
```

> **They ask:** I am content. The whole script, please.

**Vitruvius:** > *[Map of 5,395 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_object FORAGE`: `min_distance_to_players 11` became `min_distance_to_players 15`, `max_distance_to_players 12` became `max_distance_to_players 16`
- `create_object SHORE_FISH`: `number_of_objects 40` became `number_of_objects 80`

I have read it, not played it.

---

### 74

> **They ask:** Bring the boars farther from the towns.
>
> > *[Map of 11,611 characters, whole in the lesson itself.]*

**Vitruvius:** The ring was 12 to 16 tiles and is now 16 to 20. I moved both numbers: if the least were greater than the most, nothing would be placed at all. The number is my choice; change it as you like.

This goes out:

```rms
create_object BOAR {
  number_of_groups 2
  set_gaia_object_only
  set_place_for_every_player
  avoid_forest_zone 1
  min_distance_to_players 12
  max_distance_to_players 16
  set_circular_placement
}
```

and this comes in:

```rms
create_object BOAR {
  number_of_groups 2
  set_gaia_object_only
  set_place_for_every_player
  avoid_forest_zone 1
  min_distance_to_players 16
  max_distance_to_players 20
  set_circular_placement
}
```

> **They ask:** Next: `BUSH_FOREST` should stand in 40 pieces, not 20.

**Vitruvius:** `number_of_clumps` was 20 and is now 40. The trees stay about as many: the same ground is divided into more pieces, so each is smaller. `set_scale_by_groups` still multiplies the number on larger maps.

This goes out:

```rms
create_terrain BUSH_FOREST {
  base_terrain DIRT3
  land_percent 1
  number_of_clumps 20
  spacing_to_other_terrain_types 1
  set_scale_by_groups
}
```

and this comes in:

```rms
create_terrain BUSH_FOREST {
  base_terrain DIRT3
  land_percent 1
  number_of_clumps 40
  spacing_to_other_terrain_types 1
  set_scale_by_groups
}
```

> **They ask:** And another thing. Make these gold piles richer, but not more of them.

**Vitruvius:** `resource_delta 100` changes what each pile holds; the number of piles stays. Look at it in a real game, for a test from the scenario editor does not show it.

This goes out:

```rms
create_object GOLD {
  number_of_objects 4
  number_of_groups 2
  group_placement_radius 1
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 15
  set_circular_placement
  min_distance_group_placement 3
  max_distance_to_other_zones 4
  temp_min_distance_group_placement 8
  avoid_forest_zone 3
  avoid_actor_area 6730
}
```

and this comes in:

```rms
create_object GOLD {
  number_of_objects 4
  number_of_groups 2
  group_placement_radius 1
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 15
  set_circular_placement
  min_distance_group_placement 3
  max_distance_to_other_zones 4
  temp_min_distance_group_placement 8
  avoid_forest_zone 3
  avoid_actor_area 6730
  resource_delta 100
}
```

> **They ask:** What have we changed so far?

**Vitruvius:** These, compared with the map you sent:

- `create_object BOAR`: `min_distance_to_players 12` became `min_distance_to_players 16`, `max_distance_to_players 16` became `max_distance_to_players 20`
- `create_terrain BUSH_FOREST`: `number_of_clumps 20` became `number_of_clumps 40`
- `create_object GOLD`: `resource_delta 100` is new

> **They ask:** Keep `FOREST` 12 tiles away from the middle of the towns.

**Vitruvius:** `set_avoid_player_start_areas 12` keeps this wood about 12 tiles from the middle of each player's land. The number behind it works only in the Definitive Edition.

This goes out:

```rms
create_terrain FOREST {
  base_terrain DIRT3
  land_percent 100
  number_of_clumps 9320
  spacing_to_other_terrain_types 0
}
```

and this comes in:

```rms
create_terrain FOREST {
  base_terrain DIRT3
  land_percent 100
  number_of_clumps 9320
  spacing_to_other_terrain_types 0
  set_avoid_player_start_areas 12
}
```

> **They ask:** I liked `create_object BOAR` better as it was. Undo that one only.

**Vitruvius:** As it was, and the rest stays:

This goes out:

```rms
create_object BOAR {
  number_of_groups 2
  set_gaia_object_only
  set_place_for_every_player
  avoid_forest_zone 1
  min_distance_to_players 16
  max_distance_to_players 20
  set_circular_placement
}
```

and this comes in:

```rms
create_object BOAR {
  number_of_groups 2
  set_gaia_object_only
  set_place_for_every_player
  avoid_forest_zone 1
  min_distance_to_players 12
  max_distance_to_players 16
  set_circular_placement
}
```

> **They ask:** whole file pls

**Vitruvius:** > *[Map of 11,666 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_terrain BUSH_FOREST`: `number_of_clumps 20` became `number_of_clumps 40`
- `create_object GOLD`: `resource_delta 100` is new
- `create_terrain FOREST`: `set_avoid_player_start_areas 12` is new

I have read it, not played it.

---

### 75

> **They ask:** Keep the relics 32 tiles apart.
>
> > *[Map of 10,791 characters, whole in the lesson itself.]*

**Vitruvius:** `temp_min_distance_group_placement` was 20 and is now 32. It keeps the relics apart from each other, and troubles nothing that is placed later.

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

> **They ask:** ok. Give the lands of the players 18 percent of the map, not 25.

**Vitruvius:** `land_percent` was 25 and is now 18. That is for all players together: with eight, each has an eighth of it.

This goes out:

```rms
create_player_lands
{
  terrain_type        LEAVES
  land_percent        25
  zone          1
  base_size        8
}
```

and this comes in:

```rms
create_player_lands
{
  terrain_type        LEAVES
  land_percent        18
  zone          1
  base_size        8
}
```

> **They ask:** The map will not load any more. This is what I typed:
>
> ```rms
> create_player_lands
> {
>   terrain_type        LEAVES
>   land_percent        18
>   zone          1
>   base_size        8
> ```

**Vitruvius:** The closing brace is missing at the end, so the block never closes. So it should stand:

```rms
create_player_lands
{
  terrain_type        LEAVES
  land_percent        18
  zone          1
  base_size        8
}
```

> **They ask:** What have we changed so far?

**Vitruvius:** These, compared with the map you sent:

- `create_object RELIC`: `temp_min_distance_group_placement 20` became `temp_min_distance_group_placement 32`
- `create_player_lands`: `land_percent 25` became `land_percent 18`

> **They ask:** Thank you. Change `PINE_FOREST` from 5 to 3 percent.

**Vitruvius:** `land_percent` was 5 and is now 3. It is a share of the whole map, divided among the clumps, and only ground of `LEAVES` can become wood.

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
  number_of_clumps      40
  land_percent        3
  set_avoid_player_start_areas
  set_scale_by_groups

}
```

> **They ask:** whole file pls

**Vitruvius:** > *[Map of 10,791 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_object RELIC`: `temp_min_distance_group_placement 20` became `temp_min_distance_group_placement 32`
- `create_player_lands`: `land_percent 25` became `land_percent 18`
- `create_terrain PINE_FOREST`: `land_percent 5` became `land_percent 3`

I have read it, not played it.

---

### 76

> **They ask:** Change the shore fish from 25 to 37.
>
> > *[Map of 6,385 characters, whole in the lesson itself.]*

**Vitruvius:** `number_of_objects` was 25 and is now 37. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.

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

> **They ask:** The relics lie too near the towns. Push them out.

**Vitruvius:** `min_distance_to_players` was 20 and is now 28. It is measured from the middle of each player's land. On a small map, too great a distance leaves no room and relics go missing, so count them on the smallest size you play. The number is my choice; change it as you like.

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
number_of_objects 5
temp_min_distance_group_placement 25
min_distance_to_players 28
min_distance_group_placement 8
}
```

> **They ask:** Each pile of this stone should hold 200 more.

**Vitruvius:** `resource_delta 200` changes what each pile holds; the number of piles stays. Look at it in a real game, for a test from the scenario editor does not show it.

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
number_of_objects 5
number_of_groups 1
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 10
max_distance_to_players 14
min_distance_group_placement 4
resource_delta 200
}
```

> **They ask:** Put `create_object SHORE_FISH` back the way it was, and keep the rest.

**Vitruvius:** As it was, and the rest stays:

This goes out:

```rms
create_object SHORE_FISH
{
number_of_objects 37
set_scaling_to_map_size
min_distance_group_placement 3
set_gaia_object_only
}
```

and this comes in:

```rms
create_object SHORE_FISH
{
number_of_objects 25
set_scaling_to_map_size
min_distance_group_placement 3
set_gaia_object_only
}
```

> **They ask:** Done! Can I have all of it in one piece?

**Vitruvius:** > *[Map of 6,404 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_object RELIC`: `min_distance_to_players 20` became `min_distance_to_players 28`
- `create_object STONE`: `resource_delta 200` is new

I have read it, not played it.

---

### 77

> **They ask:** No wolves within 45 tiles of a town.
>
> > *[Map of 5,372 characters, whole in the lesson itself.]*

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

> **They ask:** ok. Let the relics in the field grow with the number of players.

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

> **They ask:** I typed it in by hand, and now something is wrong:
>
> ```rms
> create_object RELIC
> {
> number_of_object 5
> min_distance_to_players 25
> min_distance_group_placement 5
> temp_min_distance_group_placement 20
> set_scaling_to_player_number
> }
> ```

**Vitruvius:** One letter is missing: `number_of_object` should be `number_of_objects`. The game does not know the shorter word. So it should stand:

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

> **They ask:** wait, list what you changed until now

**Vitruvius:** These, compared with the map you sent:

- `create_object WOLF`: `min_distance_to_players 40` became `min_distance_to_players 45`
- `create_object RELIC`: `set_scaling_to_player_number` is new

> **They ask:** 5 hills instead of 10.

**Vitruvius:** `number_of_clumps` was 10 and is now 5. `number_of_tiles` stays and is divided among them, so each hill is broader now.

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
create_elevation 4
{
base_terrain GRASS
number_of_clumps 5
number_of_tiles 1000
set_scale_by_groups
set_scale_by_size
}
```

> **They ask:** Then hand me the finished map.

**Vitruvius:** > *[Map of 5,400 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_object WOLF`: `min_distance_to_players 40` became `min_distance_to_players 45`
- `create_object RELIC`: `set_scaling_to_player_number` is new
- `create_elevation 4`: `number_of_clumps 10` became `number_of_clumps 5`

I have read it, not played it.

---

### 78

> **They ask:** The berry bushes should lie 7 to 9 tiles from the town.
>
> > *[Map of 8,984 characters, whole in the lesson itself.]*

**Vitruvius:** The ring was 10 to 12 tiles and is now 7 to 9. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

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

> **They ask:** The wolves eat my villagers in the first minute. Keep them away from the towns.

**Vitruvius:** `min_distance_to_players` was 40 and is now 50. They begin that far away; they may still walk nearer. The number is my choice; change it as you like.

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
  min_distance_to_players    50
  max_distance_to_players    120
}
```

> **They ask:** The map will not load any more. This is what I typed:
>
> ```rms
> create_object WOLF
> {
>   number_of_groups          2
>   set_loose_grouping
>   number_of_objects 1
>   set_scaling_to_map_size
>   set_gaia_object_only
>   min_distance_group_placement 12
>   min_distance_to_players    50
>   max_distance_to_players    120
> ```

**Vitruvius:** The closing brace is missing at the end, so the block never closes. So it should stand:

```rms
create_object WOLF
{
  number_of_groups          2
  set_loose_grouping
  number_of_objects 1
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 12
  min_distance_to_players    50
  max_distance_to_players    120
}
```

> **They ask:** What have we changed so far?

**Vitruvius:** These, compared with the map you sent:

- `create_object FORAGE`: `min_distance_to_players 10` became `min_distance_to_players 7`, `max_distance_to_players 12` became `max_distance_to_players 9`
- `create_object WOLF`: `min_distance_to_players 40` became `min_distance_to_players 50`

> **They ask:** Bring the deer farther from the towns.

**Vitruvius:** The ring was 14 to 30 tiles and is now 18 to 34.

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
  min_distance_to_players 18
  max_distance_to_players 34
}
```

> **They ask:** Now the whole map, please.

**Vitruvius:** > *[Map of 8,982 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_object FORAGE`: `min_distance_to_players 10` became `min_distance_to_players 7`, `max_distance_to_players 12` became `max_distance_to_players 9`
- `create_object WOLF`: `min_distance_to_players 40` became `min_distance_to_players 50`
- `create_object DEER`: `min_distance_to_players 14` became `min_distance_to_players 18`, `max_distance_to_players 30` became `max_distance_to_players 34`

I have read it, not played it.

---

### 79

> **They ask:** Give the lands of the players 25 percent of the map, not 15.
>
> > *[Map of 9,225 characters, whole in the lesson itself.]*

**Vitruvius:** `land_percent` was 15 and is now 25. That is for all players together: with eight, each has an eighth of it.

This goes out:

```rms
create_player_lands
{
     terrain_type DIRT
     land_percent 15
     base_size 12
     border_fuzziness 20
     clumping_factor 20
     other_zone_avoidance_distance 9
set_zone_by_team
}
```

and this comes in:

```rms
create_player_lands
{
     terrain_type DIRT
     land_percent 25
     base_size 12
     border_fuzziness 20
     clumping_factor 20
     other_zone_avoidance_distance 9
set_zone_by_team
}
```

> **They ask:** You went too far there. Meet me in the middle.

**Vitruvius:** Then 20. That lies between 15, which you had, and 25.

This goes out:

```rms
create_player_lands
{
     terrain_type DIRT
     land_percent 25
     base_size 12
     border_fuzziness 20
     clumping_factor 20
     other_zone_avoidance_distance 9
set_zone_by_team
}
```

and this comes in:

```rms
create_player_lands
{
     terrain_type DIRT
     land_percent 20
     base_size 12
     border_fuzziness 20
     clumping_factor 20
     other_zone_avoidance_distance 9
set_zone_by_team
}
```

> **They ask:** Nice. Every player should have 4 berry bushes here, not 6.

**Vitruvius:** `number_of_objects` was 6 and is now 4. `set_place_for_every_player` gives it to all alike, so the game stays fair.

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
  min_distance_group_placement  3
  max_distance_to_other_zones  7
}
```

and this comes in:

```rms
create_object FORAGE
{
  number_of_objects        4
  group_placement_radius      3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      10
  max_distance_to_players      12
  min_distance_group_placement  3
  max_distance_to_other_zones  7
}
```

> **They ask:** I typed it in by hand, and now something is wrong:
>
> ```rms
> create_object FORAGE
> {
>   number_of_object        4
>   group_placement_radius      3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players      10
>   max_distance_to_players      12
>   min_distance_group_placement  3
>   max_distance_to_other_zones  7
> }
> ```

**Vitruvius:** One letter is missing: `number_of_object` should be `number_of_objects`. The game does not know the shorter word. So it should stand:

```rms
create_object FORAGE
{
  number_of_objects        4
  group_placement_radius      3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      10
  max_distance_to_players      12
  min_distance_group_placement  3
  max_distance_to_other_zones  7
}
```

> **They ask:** Nice. A little more stone for every player.

**Vitruvius:** `number_of_objects` was 4 and is now 7. `set_place_for_every_player` gives it to all alike, so the game stays fair. The number is my choice; change it as you like.

This goes out:

```rms
create_object STONE
{
  number_of_objects        4
  group_placement_radius      2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      10
  max_distance_to_players      18
  min_distance_group_placement  3
max_distance_to_other_zones  5
}
```

and this comes in:

```rms
create_object STONE
{
  number_of_objects        7
  group_placement_radius      2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      10
  max_distance_to_players      18
  min_distance_group_placement  3
max_distance_to_other_zones  5
}
```

> **They ask:** Nice. Every player should have 4 gold piles here, not 5.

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
  min_distance_to_players      10
  max_distance_to_players      18
  min_distance_group_placement  3
max_distance_to_other_zones  5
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
  min_distance_to_players      10
  max_distance_to_players      18
  min_distance_group_placement  3
max_distance_to_other_zones  5
}
```

> **They ask:** Then hand me the finished map.

**Vitruvius:** > *[Map of 9,225 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_player_lands`: `land_percent 15` became `land_percent 20`
- `create_object FORAGE`: `number_of_objects 6` became `number_of_objects 4`
- `create_object STONE`: `number_of_objects 4` became `number_of_objects 7`
- `create_object GOLD`: `number_of_objects 5` became `number_of_objects 4`

I have read it, not played it.

---

### 80

> **They ask:** Bring the deer farther from the towns.
>
> > *[Map of 11,184 characters, whole in the lesson itself.]*

**Vitruvius:** The ring was 10 to 22 tiles and is now 14 to 26. I moved both numbers: if the least were greater than the most, nothing would be placed at all. The number is my choice; change it as you like.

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
number_of_objects 4
number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 26
}
```

> **They ask:** Thank you. The boars should lie 9 to 19 tiles from the town.

**Vitruvius:** The ring was 12 to 22 tiles and is now 9 to 19.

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

> **They ask:** Next: Change `FOREST` from 3 to 5 percent.

**Vitruvius:** `land_percent` was 3 and is now 5. It is a share of the whole map, divided among the clumps, and only ground of `BEACH` can become wood.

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
    land_percent 5
    number_of_clumps 60
    clumping_factor 25
    spacing_to_other_terrain_types 2
    set_avoid_player_start_areas
    set_scale_by_groups
  }
```

> **They ask:** Not quite so far, please.

**Vitruvius:** Then 4. That lies between 3, which you had, and 5.

This goes out:

```rms
  create_terrain FOREST
  {
    base_terrain BEACH
    land_percent 5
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
    land_percent 4
    number_of_clumps 60
    clumping_factor 25
    spacing_to_other_terrain_types 2
    set_avoid_player_start_areas
    set_scale_by_groups
  }
```

> **They ask:** ok. Fewer berry bushes for every player.

**Vitruvius:** `number_of_objects` was 6 and is now 5. `set_place_for_every_player` gives it to all alike, so the game stays fair.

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
  number_of_objects          5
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
create_object DEER
{
number_of_objects 4
number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 26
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
  max_distance_to_players 22
}
```

> **They ask:** That is all. Give me the complete file.

**Vitruvius:** > *[Map of 11,183 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_object BOAR`: `min_distance_to_players 12` became `min_distance_to_players 9`, `max_distance_to_players 22` became `max_distance_to_players 19`
- `create_terrain FOREST`: `land_percent 3` became `land_percent 4`
- `create_object FORAGE`: `number_of_objects 6` became `number_of_objects 5`

I have read it, not played it.

---

### 81

> **They ask:** The deer should lie 24 to 28 tiles from the town.
>
> > *[Map of 7,234 characters, whole in the lesson itself.]*

**Vitruvius:** The ring was 18 to 22 tiles and is now 24 to 28. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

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
max_distance_to_players 22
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
min_distance_to_players 24
max_distance_to_players 28
}
```

> **They ask:** Thank you. Large maps need more relics.

**Vitruvius:** `set_scaling_to_map_size` multiplies `number_of_objects`, and the number you have now counts for a map of 100 by 100 tiles. So every larger map gets more. The number is my choice; change it as you like.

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

> **They ask:** Change the salmons from 18 to 27.

**Vitruvius:** `number_of_objects` was 18 and is now 27. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.

This goes out:

```rms
create_object SALMON
{
number_of_objects 18
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 6
min_distance_group_placement 3
terrain_to_place_on MED_WATER
}
```

and this comes in:

```rms
create_object SALMON
{
number_of_objects 27
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 6
min_distance_group_placement 3
terrain_to_place_on MED_WATER
}
```

> **They ask:** That is too much of a change. Something in between.

**Vitruvius:** Then 22. That lies between 18, which you had, and 27.

This goes out:

```rms
create_object SALMON
{
number_of_objects 27
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 6
min_distance_group_placement 3
terrain_to_place_on MED_WATER
}
```

and this comes in:

```rms
create_object SALMON
{
number_of_objects 22
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 6
min_distance_group_placement 3
terrain_to_place_on MED_WATER
}
```

> **They ask:** And another thing. No wolves within 55 tiles of a town.

**Vitruvius:** `min_distance_to_players` was 40 and is now 55. They begin that far away; they may still walk nearer.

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

> **They ask:** Hmm, take the first change back.

**Vitruvius:** As it was, and the rest stays:

This goes out:

```rms
create_object DEER
{
number_of_objects 4
group_placement_radius 3
set_loose_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 24
max_distance_to_players 28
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
min_distance_to_players 18
max_distance_to_players 22
}
```

> **They ask:** Now the whole map, please.

**Vitruvius:** > *[Map of 7,258 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_object RELIC`: `set_scaling_to_map_size` is new
- `create_object SALMON`: `number_of_objects 18` became `number_of_objects 22`
- `create_object WOLF`: `min_distance_to_players 40` became `min_distance_to_players 55`

I have read it, not played it.

---

### 82

> **They ask:** I want 11 relics instead of 5.
>
> > *[Map of 12,945 characters, whole in the lesson itself.]*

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

> **They ask:** Change `PALM_DESERT` from 5 to 3 percent.

**Vitruvius:** `land_percent` was 5 and is now 3. It is a share of the whole map, divided among the clumps, and only ground of `GRASS` can become wood.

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
  land_percent                   3
  number_of_clumps               15
  set_scale_by_groups
  set_avoid_player_start_areas
}
```

> **They ask:** I typed it in by hand, and now something is wrong:
>
> ```rms
> create_terrain PALM_DESERT
> {
>   base_terrain                   GRASS
>   spacing_to_other_terrain_types 5
>   land_percent                   3
>   number_of_clump               15
>   set_scale_by_groups
>   set_avoid_player_start_areas
> }
> ```

**Vitruvius:** One letter is missing: `number_of_clump` should be `number_of_clumps`. The game does not know the shorter word. So it should stand:

```rms
create_terrain PALM_DESERT
{
  base_terrain                   GRASS
  spacing_to_other_terrain_types 5
  land_percent                   3
  number_of_clumps               15
  set_scale_by_groups
  set_avoid_player_start_areas
}
```

> **They ask:** Next: The deer should lie 17 to 33 tiles from the town.

**Vitruvius:** The ring was 14 to 30 tiles and is now 17 to 33. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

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

> **They ask:** Now the whole map, please.

**Vitruvius:** > *[Map of 12,945 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_terrain PALM_DESERT`: `land_percent 5` became `land_percent 3`
- `create_object DEER`: `min_distance_to_players 14` became `min_distance_to_players 17`, `max_distance_to_players 30` became `max_distance_to_players 33`

I have read it, not played it.

---

### 83

> **They ask:** Every player should have 7 stone piles here, not 4.
>
> > *[Map of 9,225 characters, whole in the lesson itself.]*

**Vitruvius:** `number_of_objects` was 4 and is now 7. `set_place_for_every_player` gives it to all alike, so the game stays fair.

This goes out:

```rms
create_object STONE
{
  number_of_objects        4
  group_placement_radius      2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      10
  max_distance_to_players      18
  min_distance_group_placement  3
max_distance_to_other_zones  5
}
```

and this comes in:

```rms
create_object STONE
{
  number_of_objects        7
  group_placement_radius      2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      10
  max_distance_to_players      18
  min_distance_group_placement  3
max_distance_to_other_zones  5
}
```

> **They ask:** ok. The berry bushes should lie 7 to 9 tiles from the town.

**Vitruvius:** The ring was 10 to 12 tiles and is now 7 to 9. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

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
  min_distance_group_placement  3
  max_distance_to_other_zones  7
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
  min_distance_to_players      7
  max_distance_to_players      9
  min_distance_group_placement  3
  max_distance_to_other_zones  7
}
```

> **They ask:** Thank you. 70 hills instead of 35.

**Vitruvius:** `number_of_clumps` was 35 and is now 70. `number_of_tiles` stays and is divided among them, so each hill is smaller now.

This goes out:

```rms
create_elevation 5
{
 base_terrain GRASS2
  number_of_clumps 35
  number_of_tiles 14000
clumping_factor 1
spacing 8
}
```

and this comes in:

```rms
create_elevation 5
{
 base_terrain GRASS2
  number_of_clumps 70
  number_of_tiles 14000
clumping_factor 1
spacing 8
}
```

> **They ask:** Put `create_object STONE` back the way it was, and keep the rest.

**Vitruvius:** As it was, and the rest stays:

This goes out:

```rms
create_object STONE
{
  number_of_objects        7
  group_placement_radius      2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      10
  max_distance_to_players      18
  min_distance_group_placement  3
max_distance_to_other_zones  5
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
  min_distance_to_players      10
  max_distance_to_players      18
  min_distance_group_placement  3
max_distance_to_other_zones  5
}
```

> **They ask:** That is all. Give me the complete file.

**Vitruvius:** > *[Map of 9,223 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_object FORAGE`: `min_distance_to_players 10` became `min_distance_to_players 7`, `max_distance_to_players 12` became `max_distance_to_players 9`
- `create_elevation 5`: `number_of_clumps 35` became `number_of_clumps 70`

I have read it, not played it.

---

### 84

> **They ask:** The water has too many shore fish.
>
> > *[Map of 10,977 characters, whole in the lesson itself.]*

**Vitruvius:** `number_of_objects` was 25 and is now 12. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`. The number is my choice; change it as you like.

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

> **They ask:** And another thing. Give the lands of the players 60 percent of the map, not 50.

**Vitruvius:** `land_percent` was 50 and is now 60. That is for all players together: with eight, each has an eighth of it.

This goes out:

```rms
create_player_lands
{
     terrain_type DESERT
     land_percent 50
     base_size 20
     border_fuzziness 20
     clumping_factor 20
     left_border 5
     right_border 5
     top_border 5
     bottom_border 5
     /* no zone given, each player in seperate zone */
     other_zone_avoidance_distance 0
}
```

and this comes in:

```rms
create_player_lands
{
     terrain_type DESERT
     land_percent 60
     base_size 20
     border_fuzziness 20
     clumping_factor 20
     left_border 5
     right_border 5
     top_border 5
     bottom_border 5
     /* no zone given, each player in seperate zone */
     other_zone_avoidance_distance 0
}
```

> **They ask:** wait, list what you changed until now

**Vitruvius:** These, compared with the map you sent:

- `create_object SHORE_FISH`: `number_of_objects 25` became `number_of_objects 12`
- `create_player_lands`: `land_percent 50` became `land_percent 60`

> **They ask:** And another thing. A few more deer for every player.

**Vitruvius:** `number_of_objects` was 4 and is now 5. `set_place_for_every_player` gives it to all alike, so the game stays fair.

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
number_of_objects 5
number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 22
}
```

> **They ask:** That is all. Give me the complete file.

**Vitruvius:** > *[Map of 10,977 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_object SHORE_FISH`: `number_of_objects 25` became `number_of_objects 12`
- `create_player_lands`: `land_percent 50` became `land_percent 60`
- `create_object DEER`: `number_of_objects 4` became `number_of_objects 5`

I have read it, not played it.

---

### 85

> **They ask:** The relics lie too near the towns. Push them out.
>
> > *[Map of 7,912 characters, whole in the lesson itself.]*

**Vitruvius:** `min_distance_to_players` was 25 and is now 40. It is measured from the middle of each player's land. On a small map, too great a distance leaves no room and relics go missing, so count them on the smallest size you play. The number is my choice; change it as you like.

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

> **They ask:** Nice. The berry bushes should lie 16 to 19 tiles from the town.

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

> **They ask:** What have we changed so far?

**Vitruvius:** These, compared with the map you sent:

- `create_object RELIC`: `min_distance_to_players 25` became `min_distance_to_players 32`
- `create_object FORAGE`: `min_distance_to_players 10` became `min_distance_to_players 16`, `max_distance_to_players 13` became `max_distance_to_players 19`

> **They ask:** And another thing. The deer should lie 15 to 20 tiles from the town.

**Vitruvius:** The ring was 18 to 23 tiles and is now 15 to 20.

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
number_of_objects 4
group_placement_radius 3
set_loose_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 15
max_distance_to_players 20
}
```

> **They ask:** I am content. The whole script, please.

**Vitruvius:** > *[Map of 7,912 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_object RELIC`: `min_distance_to_players 25` became `min_distance_to_players 32`
- `create_object FORAGE`: `min_distance_to_players 10` became `min_distance_to_players 16`, `max_distance_to_players 13` became `max_distance_to_players 19`
- `create_object DEER`: `min_distance_to_players 18` became `min_distance_to_players 15`, `max_distance_to_players 23` became `max_distance_to_players 20`

I have read it, not played it.

---

### 86

> **They ask:** A few more berry bushes for every player.
>
> > *[Map of 11,288 characters, whole in the lesson itself.]*

**Vitruvius:** `number_of_objects` was 6 and is now 7. `set_place_for_every_player` gives it to all alike, so the game stays fair. The number is my choice; change it as you like.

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

> **They ask:** ok. The hills are too low.

**Vitruvius:** The number behind `create_elevation` is the greatest height. It was 3 and is now 7. Hills on little ground cannot rise so high, so a few stay lower.

This goes out:

```rms
create_elevation 3
{
  base_terrain DESERT
  number_of_tiles 10000
  number_of_clumps 1000
  set_scale_by_groups
}
```

and this comes in:

```rms
create_elevation 7
{
  base_terrain DESERT
  number_of_tiles 10000
  number_of_clumps 1000
  set_scale_by_groups
}
```

> **They ask:** Thank you. Every player should have 3 deer here, not 4.

**Vitruvius:** `number_of_objects` was 4 and is now 3. `set_place_for_every_player` gives it to all alike, so the game stays fair.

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
  number_of_objects 3
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 30
}
```

> **They ask:** Put `create_object FORAGE` back the way it was, and keep the rest.

**Vitruvius:** As it was, and the rest stays:

This goes out:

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

> **They ask:** Then hand me the finished map.

**Vitruvius:** > *[Map of 11,288 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_elevation 3`: `create_elevation 3` became `create_elevation 7`
- `create_object DEER`: `number_of_objects 4` became `number_of_objects 3`

I have read it, not played it.

---

### 87

> **They ask:** The water has too few salmons.
>
> > *[Map of 5,216 characters, whole in the lesson itself.]*

**Vitruvius:** `number_of_objects` was 20 and is now 40. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`. The number is my choice; change it as you like.

This goes out:

```rms
create_object SALMON
{
number_of_objects 20
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 5
min_distance_group_placement 3
terrain_to_place_on MED_WATER
}
```

and this comes in:

```rms
create_object SALMON
{
number_of_objects 40
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 5
min_distance_group_placement 3
terrain_to_place_on MED_WATER
}
```

> **They ask:** That is too much of a change. Something in between.

**Vitruvius:** Then 30. That lies between 20, which you had, and 40.

This goes out:

```rms
create_object SALMON
{
number_of_objects 40
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 5
min_distance_group_placement 3
terrain_to_place_on MED_WATER
}
```

and this comes in:

```rms
create_object SALMON
{
number_of_objects 30
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 5
min_distance_group_placement 3
terrain_to_place_on MED_WATER
}
```

> **They ask:** Thank you. The woods are too thick. Look at `FOREST`.

**Vitruvius:** `land_percent` was 8 and is now 6. It is a share of the whole map, divided among the clumps, and only ground of `GRASS` can become wood.

This goes out:

```rms
create_terrain FOREST
{
base_terrain GRASS
spacing_to_other_terrain_types 5
land_percent 8
number_of_clumps 16
set_avoid_player_start_areas
set_scale_by_groups
}
```

and this comes in:

```rms
create_terrain FOREST
{
base_terrain GRASS
spacing_to_other_terrain_types 5
land_percent 6
number_of_clumps 16
set_avoid_player_start_areas
set_scale_by_groups
}
```

> **They ask:** What have we changed so far?

**Vitruvius:** These, compared with the map you sent:

- `create_object SALMON`: `number_of_objects 20` became `number_of_objects 30`
- `create_terrain FOREST`: `land_percent 8` became `land_percent 6`

> **They ask:** Now the whole map, please.

**Vitruvius:** > *[Map of 5,216 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_object SALMON`: `number_of_objects 20` became `number_of_objects 30`
- `create_terrain FOREST`: `land_percent 8` became `land_percent 6`

I have read it, not played it.

---

[Next page](wishes_v1_06.md)
