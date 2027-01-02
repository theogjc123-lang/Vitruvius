# Several wishes in a row about one map, page 3 of 6

### 37

> **They ask:** The players have too little land of their own.
>
> > *[Map of 7,168 characters, whole in the lesson itself.]*

**Vitruvius:** `land_percent` was 20 and is now 30. That is for all players together: with eight, each has an eighth of it. The number is my choice; change it as you like.

This goes out:

```rms
create_player_lands {
  terrain_type GRASS
  land_percent 20
  base_size 13
  other_zone_avoidance_distance 25
  clumping_factor 100
  border_fuzziness 100
}
```

and this comes in:

```rms
create_player_lands {
  terrain_type GRASS
  land_percent 30
  base_size 13
  other_zone_avoidance_distance 25
  clumping_factor 100
  border_fuzziness 100
}
```

> **They ask:** Half of that would do.

**Vitruvius:** Then 25. That lies between 20, which you had, and 30.

This goes out:

```rms
create_player_lands {
  terrain_type GRASS
  land_percent 30
  base_size 13
  other_zone_avoidance_distance 25
  clumping_factor 100
  border_fuzziness 100
}
```

and this comes in:

```rms
create_player_lands {
  terrain_type GRASS
  land_percent 25
  base_size 13
  other_zone_avoidance_distance 25
  clumping_factor 100
  border_fuzziness 100
}
```

> **They ask:** Good. The hills are too low.

**Vitruvius:** The number behind `create_elevation` is the greatest height. It was 3 and is now 7. Hills on little ground cannot rise so high, so a few stay lower.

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

> **They ask:** I typed it in by hand, and now something is wrong:
>
> ```rms
> create_elevation 7 {
>   base_terrain LEAVES
>   number_of_tile 200
>   number_of_clumps 50
>   set_scale_by_size
>   set_scale_by_groups
> }
> ```

**Vitruvius:** One letter is missing: `number_of_tile` should be `number_of_tiles`. The game does not know the shorter word. So it should stand:

```rms
create_elevation 7 {
  base_terrain LEAVES
  number_of_tiles 200
  number_of_clumps 50
  set_scale_by_size
  set_scale_by_groups
}
```

> **They ask:** Every player should have 8 stone piles here, not 5.

**Vitruvius:** `number_of_objects` was 5 and is now 8. `set_place_for_every_player` gives it to all alike, so the game stays fair.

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
  number_of_objects 8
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

> **They ask:** Thank you. A little more gold for every player.

**Vitruvius:** `number_of_objects` was 5 and is now 6. `set_place_for_every_player` gives it to all alike, so the game stays fair.

This goes out:

```rms
create_object GOLD {
  number_of_objects 5
  number_of_groups 1
  set_gaia_object_only
  set_place_for_every_player
  set_tight_grouping
  terrain_to_place_on GRASS2
  min_distance_to_players 9
  max_distance_to_players 15
  max_distance_to_other_zones 8
  min_distance_group_placement 7
}
```

and this comes in:

```rms
create_object GOLD {
  number_of_objects 6
  number_of_groups 1
  set_gaia_object_only
  set_place_for_every_player
  set_tight_grouping
  terrain_to_place_on GRASS2
  min_distance_to_players 9
  max_distance_to_players 15
  max_distance_to_other_zones 8
  min_distance_group_placement 7
}
```

> **They ask:** Put it all together for me.

**Vitruvius:** > *[Map of 7,168 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_player_lands`: `land_percent 20` became `land_percent 25`
- `create_elevation 3`: `create_elevation 3` became `create_elevation 7`
- `create_object STONE`: `number_of_objects 5` became `number_of_objects 8`
- `create_object GOLD`: `number_of_objects 5` became `number_of_objects 6`

I have read it, not played it.

---

### 38

> **They ask:** The relics lie too near the towns. Push them out.
>
> > *[Map of 6,595 characters, whole in the lesson itself.]*

**Vitruvius:** `min_distance_to_players` was 25 and is now 40. It is measured from the middle of each player's land. On a small map, too great a distance leaves no room and relics go missing, so count them on the smallest size you play. The number is my choice; change it as you like.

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
  number_of_objects        5
  min_distance_to_players      40
  temp_min_distance_group_placement 20
}
```

> **They ask:** And another thing. The berry bushes should lie 13 to 15 tiles from the town.

**Vitruvius:** The ring was 10 to 12 tiles and is now 13 to 15. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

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
  min_distance_to_players      13
  max_distance_to_players      15
  min_distance_group_placement  6
}
```

> **They ask:** The map will not load any more. This is what I typed:
>
> ```rms
> create_object FORAGE
> {
>   number_of_objects        6
>   group_placement_radius      3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players      13
>   max_distance_to_players      15
>   min_distance_group_placement  6
> ```

**Vitruvius:** The closing brace is missing at the end, so the block never closes. So it should stand:

```rms
create_object FORAGE
{
  number_of_objects        6
  group_placement_radius      3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      13
  max_distance_to_players      15
  min_distance_group_placement  6
}
```

> **They ask:** I liked `create_object RELIC` better as it was. Undo that one only.

**Vitruvius:** As it was, and the rest stays:

This goes out:

```rms
create_object RELIC
{
  number_of_objects        5
  min_distance_to_players      40
  temp_min_distance_group_placement 20
}
```

and this comes in:

```rms
create_object RELIC
{
  number_of_objects        5
  min_distance_to_players      25
  temp_min_distance_group_placement 20
}
```

> **They ask:** I am content. The whole script, please.

**Vitruvius:** > *[Map of 6,595 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_object FORAGE`: `min_distance_to_players 10` became `min_distance_to_players 13`, `max_distance_to_players 12` became `max_distance_to_players 15`

I have read it, not played it.

---

### 39

> **They ask:** No wolves within 50 tiles of a town.
>
> > *[Map of 8,984 characters, whole in the lesson itself.]*

**Vitruvius:** `min_distance_to_players` was 40 and is now 50. They begin that far away; they may still walk nearer.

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

> **They ask:** Half of that would do.

**Vitruvius:** Then 45. That lies between 40, which you had, and 50.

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
  min_distance_to_players    50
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

> **They ask:** Thank you. Every player should have 9 berry bushes here, not 6.

**Vitruvius:** `number_of_objects` was 6 and is now 9. `set_place_for_every_player` gives it to all alike, so the game stays fair.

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

> **They ask:** Nice. Every player should have 7 deer here, not 4.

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
  min_distance_to_players 14
  max_distance_to_players 30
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
  min_distance_to_players 14
  max_distance_to_players 30
}
```

> **They ask:** Then hand me the finished map.

**Vitruvius:** > *[Map of 8,984 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_object WOLF`: `min_distance_to_players 40` became `min_distance_to_players 45`
- `create_object FORAGE`: `number_of_objects 6` became `number_of_objects 9`
- `create_object DEER`: `number_of_objects 4` became `number_of_objects 7`

I have read it, not played it.

---

### 40

> **They ask:** Fewer relics, please.
>
> > *[Map of 11,362 characters, whole in the lesson itself.]*

**Vitruvius:** `number_of_objects` was 5 and is now 3. The number is my choice; change it as you like.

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

> **They ask:** And another thing. Bring the deer farther from the towns.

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
>   min_distance_to_players 17
>   max_distance_to_players 33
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
  min_distance_to_players 17
  max_distance_to_players 33
}
```

> **They ask:** Before we go on: which changes are in it now?

**Vitruvius:** These, compared with the map you sent:

- `create_object RELIC`: `number_of_objects 5` became `number_of_objects 3`
- `create_object DEER`: `min_distance_to_players 14` became `min_distance_to_players 17`, `max_distance_to_players 30` became `max_distance_to_players 33`

> **They ask:** ok. The hills are too high.

**Vitruvius:** The number behind `create_elevation` is the greatest height. It was 7 and is now 4.

This goes out:

```rms
create_elevation 7 {
  base_terrain DIRT
  number_of_tiles 99999
  number_of_clumps 99999
}
```

and this comes in:

```rms
create_elevation 4 {
  base_terrain DIRT
  number_of_tiles 99999
  number_of_clumps 99999
}
```

> **They ask:** Then hand me the finished map.

**Vitruvius:** > *[Map of 11,362 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_object RELIC`: `number_of_objects 5` became `number_of_objects 3`
- `create_object DEER`: `min_distance_to_players 14` became `min_distance_to_players 17`, `max_distance_to_players 30` became `max_distance_to_players 33`
- `create_elevation 7`: `create_elevation 7` became `create_elevation 4`

I have read it, not played it.

---

### 41

> **They ask:** The players have too little land of their own.
>
> > *[Map of 8,756 characters, whole in the lesson itself.]*

**Vitruvius:** `land_percent` was 75 and is now 85. That is for all players together: with eight, each has an eighth of it. The number is my choice; change it as you like.

This goes out:

```rms
create_player_lands
{
  terrain_type                    DESERT
  land_percent                    75
  set_zone_by_team
  left_border                     10
  right_border                    10
  top_border                      10
  bottom_border                     10
  border_fuzziness      5
  zone 16
}
```

and this comes in:

```rms
create_player_lands
{
  terrain_type                    DESERT
  land_percent                    85
  set_zone_by_team
  left_border                     10
  right_border                    10
  top_border                      10
  bottom_border                     10
  border_fuzziness      5
  zone 16
}
```

> **They ask:** You went too far there. Meet me in the middle.

**Vitruvius:** Then 80. That lies between 75, which you had, and 85.

This goes out:

```rms
create_player_lands
{
  terrain_type                    DESERT
  land_percent                    85
  set_zone_by_team
  left_border                     10
  right_border                    10
  top_border                      10
  bottom_border                     10
  border_fuzziness      5
  zone 16
}
```

and this comes in:

```rms
create_player_lands
{
  terrain_type                    DESERT
  land_percent                    80
  set_zone_by_team
  left_border                     10
  right_border                    10
  top_border                      10
  bottom_border                     10
  border_fuzziness      5
  zone 16
}
```

> **They ask:** And another thing. Change the tunas from 15 to 22.

**Vitruvius:** `number_of_objects` was 15 and is now 22. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.

This goes out:

```rms
create_object TUNA
{
  terrain_to_place_on      WATER
  number_of_objects              15
  set_gaia_object_only
  max_distance_to_other_zones    2
  set_scaling_to_map_size
}
```

and this comes in:

```rms
create_object TUNA
{
  terrain_to_place_on      WATER
  number_of_objects              22
  set_gaia_object_only
  max_distance_to_other_zones    2
  set_scaling_to_map_size
}
```

> **They ask:** Before we go on: which changes are in it now?

**Vitruvius:** These, compared with the map you sent:

- `create_player_lands`: `land_percent 75` became `land_percent 80`
- `create_object TUNA`: `number_of_objects 15` became `number_of_objects 22`

> **They ask:** Next: Set the jaguars from 2 to 1.

**Vitruvius:** `number_of_objects` was 2 and is now 1.

This goes out:

```rms
create_object JAGUAR
{
  number_of_objects               2
  set_scaling_to_map_size
  terrain_to_place_on      GRASS3
  set_gaia_object_only
}
```

and this comes in:

```rms
create_object JAGUAR
{
  number_of_objects               1
  set_scaling_to_map_size
  terrain_to_place_on      GRASS3
  set_gaia_object_only
}
```

> **They ask:** ok. There is too little wood. Look at `JUNGLE`.

**Vitruvius:** `land_percent` was 6 and is now 9. It is a share of the whole map, divided among the clumps, and only ground of `GRASS2` can become wood.

This goes out:

```rms
create_terrain  JUNGLE
{
  base_terrain        GRASS2
  land_percent        6
  number_of_clumps      9
  clumping_factor      30
  set_scale_by_groups
  set_avoid_player_start_areas
  spacing_to_other_terrain_types  4
}
```

and this comes in:

```rms
create_terrain  JUNGLE
{
  base_terrain        GRASS2
  land_percent        9
  number_of_clumps      9
  clumping_factor      30
  set_scale_by_groups
  set_avoid_player_start_areas
  spacing_to_other_terrain_types  4
}
```

> **They ask:** Now the whole map, please.

**Vitruvius:** > *[Map of 8,756 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_player_lands`: `land_percent 75` became `land_percent 80`
- `create_object TUNA`: `number_of_objects 15` became `number_of_objects 22`
- `create_object JAGUAR`: `number_of_objects 2` became `number_of_objects 1`
- `create_terrain JUNGLE`: `land_percent 6` became `land_percent 9`

I have read it, not played it.

---

### 42

> **They ask:** A few more berry bushes for every player.
>
> > *[Map of 10,252 characters, whole in the lesson itself.]*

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

> **They ask:** And another thing. Large maps need more relics.

**Vitruvius:** `set_scaling_to_map_size` multiplies `number_of_objects`, and the number you have now counts for a map of 100 by 100 tiles. So every larger map gets more.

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
   temp_min_distance_group_placement 20
   set_scaling_to_map_size
}
```

> **They ask:** It does not do what you said. I have this now:
>
> ```rms
> create_object RELIC
> {
>    number_of_objects            5
>    min_distance to_players     25
>    temp_min_distance_group_placement 20
>    set_scaling_to_map_size
> }
> ```

**Vitruvius:** An underscore is missing: `min_distance to_players` must be one word, `min_distance_to_players`. So it should stand:

```rms
create_object RELIC
{
   number_of_objects            5
   min_distance_to_players     25
   temp_min_distance_group_placement 20
   set_scaling_to_map_size
}
```

> **They ask:** What have we changed so far?

**Vitruvius:** These, compared with the map you sent:

- `create_object FORAGE`: `number_of_objects 6` became `number_of_objects 7`
- `create_object RELIC`: `set_scaling_to_map_size` is new

> **They ask:** That is all. Give me the complete file.

**Vitruvius:** > *[Map of 10,279 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_object FORAGE`: `number_of_objects 6` became `number_of_objects 7`
- `create_object RELIC`: `set_scaling_to_map_size` is new

I have read it, not played it.

---

### 43

> **They ask:** The stone should lie 11 to 16 tiles from the town.
>
> > *[Map of 5,485 characters, whole in the lesson itself.]*

**Vitruvius:** The ring was 14 to 19 tiles and is now 11 to 16. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

This goes out:

```rms
create_object STONE
{
number_of_objects 3
number_of_groups 2
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 14
max_distance_to_players 19
min_distance_group_placement 6
temp_min_distance_group_placement 6
min_distance_group_placement 4
}
```

and this comes in:

```rms
create_object STONE
{
number_of_objects 3
number_of_groups 2
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 11
max_distance_to_players 16
min_distance_group_placement 6
temp_min_distance_group_placement 6
min_distance_group_placement 4
}
```

> **They ask:** Each pile of this gold should hold 100 more.

**Vitruvius:** `resource_delta 100` changes what each pile holds; the number of piles stays. Look at it in a real game, for a test from the scenario editor does not show it.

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
number_of_objects 4
number_of_groups 1
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 12
max_distance_to_players 16
min_distance_group_placement 4
resource_delta 100
}
```

> **They ask:** I typed it in by hand, and now something is wrong:
>
> ```rms
> create_object GOLD
> {
> number_of_object 4
> number_of_groups 1
> group_placement_radius 3
> set_tight_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 12
> max_distance_to_players 16
> min_distance_group_placement 4
> resource_delta 100
> }
> ```

**Vitruvius:** One letter is missing: `number_of_object` should be `number_of_objects`. The game does not know the shorter word. So it should stand:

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
resource_delta 100
}
```

> **They ask:** wait, list what you changed until now

**Vitruvius:** These, compared with the map you sent:

- `create_object STONE`: `min_distance_to_players 14` became `min_distance_to_players 11`, `max_distance_to_players 19` became `max_distance_to_players 16`
- `create_object GOLD`: `resource_delta 100` is new

> **They ask:** ok. `JUNGLE` should stand in 3 pieces, not 6.

**Vitruvius:** `number_of_clumps` was 6 and is now 3. The trees stay about as many: the same ground is divided into fewer, so each wood is larger. `set_scale_by_groups` still multiplies the number on larger maps.

This goes out:

```rms
create_terrain JUNGLE
{
base_terrain DIRT
land_percent 2
number_of_clumps 6
set_scale_by_groups
set_avoid_player_start_areas
spacing_to_other_terrain_types 3
}
```

and this comes in:

```rms
create_terrain JUNGLE
{
base_terrain DIRT
land_percent 2
number_of_clumps 3
set_scale_by_groups
set_avoid_player_start_areas
spacing_to_other_terrain_types 3
}
```

> **They ask:** That is all. Give me the complete file.

**Vitruvius:** > *[Map of 5,504 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_object STONE`: `min_distance_to_players 14` became `min_distance_to_players 11`, `max_distance_to_players 19` became `max_distance_to_players 16`
- `create_object GOLD`: `resource_delta 100` is new
- `create_terrain JUNGLE`: `number_of_clumps 6` became `number_of_clumps 3`

I have read it, not played it.

---

### 44

> **They ask:** Games with eight players need more relics.
>
> > *[Map of 10,131 characters, whole in the lesson itself.]*

**Vitruvius:** `set_scaling_to_player_number` multiplies `number_of_objects`: twice for two players, eight times for eight. So your number now counts for **one** player; make it smaller if that is too much. The number is my choice; change it as you like.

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
   temp_min_distance_group_placement 20
   set_scaling_to_player_number
}
```

> **They ask:** The woods are too thick. Look at `BAMBOO`.

**Vitruvius:** `land_percent` was 5 and is now 3. It is a share of the whole map, divided among the clumps, and only ground of `GRASS` can become wood.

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
  land_percent 3
  number_of_clumps 16
  set_scale_by_groups
  set_avoid_player_start_areas
}
```

> **They ask:** Before we go on: which changes are in it now?

**Vitruvius:** These, compared with the map you sent:

- `create_object RELIC`: `set_scaling_to_player_number` is new
- `create_terrain BAMBOO`: `land_percent 5` became `land_percent 3`

> **They ask:** Thank you. Every player should have 4 boars here, not 2.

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

> **They ask:** Hmm, take the first change back.

**Vitruvius:** As it was, and the rest stays:

This goes out:

```rms
create_object RELIC
{
   number_of_objects            5
   min_distance_to_players     25
   temp_min_distance_group_placement 20
   set_scaling_to_player_number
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

> **They ask:** Then hand me the finished map.

**Vitruvius:** > *[Map of 10,131 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_terrain BAMBOO`: `land_percent 5` became `land_percent 3`
- `create_object BOAR`: `number_of_objects 2` became `number_of_objects 4`

I have read it, not played it.

---

### 45

> **They ask:** Each pile of this gold should hold 300 more.
>
> > *[Map of 10,635 characters, whole in the lesson itself.]*

**Vitruvius:** `resource_delta 300` changes what each pile holds; the number of piles stays. Look at it in a real game, for a test from the scenario editor does not show it.

This goes out:

```rms
create_object GOLD
{
  number_of_objects          7
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    12
  max_distance_to_players    16
  min_distance_group_placement  7
  max_distance_to_other_zones  7
}
```

and this comes in:

```rms
create_object GOLD
{
  number_of_objects          7
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    12
  max_distance_to_players    16
  min_distance_group_placement  7
  max_distance_to_other_zones  7
  resource_delta 300
}
```

> **They ask:** Good. The relics must lie at least 33 tiles from every town.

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

> **They ask:** Not quite so far, please.

**Vitruvius:** Then 29. That lies between 25, which you had, and 33.

This goes out:

```rms
create_object RELIC
{
   number_of_objects            5
   min_distance_to_players     33
   temp_min_distance_group_placement 20
}
```

and this comes in:

```rms
create_object RELIC
{
   number_of_objects            5
   min_distance_to_players     29
   temp_min_distance_group_placement 20
}
```

> **They ask:** Good. Fewer deer for every player.

**Vitruvius:** `number_of_objects` was 4 and is now 3. `set_place_for_every_player` gives it to all alike, so the game stays fair. The number is my choice; change it as you like.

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

> **They ask:** The boars should lie 22 to 28 tiles from the town.

**Vitruvius:** The ring was 16 to 22 tiles and is now 22 to 28. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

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
  number_of_objects 2
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 22
  max_distance_to_players 28
}
```

> **They ask:** That is all. Give me the complete file.

**Vitruvius:** > *[Map of 10,656 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_object GOLD`: `resource_delta 300` is new
- `create_object RELIC`: `min_distance_to_players 25` became `min_distance_to_players 29`
- `create_object DEER`: `number_of_objects 4` became `number_of_objects 3`
- `create_object BOAR`: `min_distance_to_players 16` became `min_distance_to_players 22`, `max_distance_to_players 22` became `max_distance_to_players 28`

I have read it, not played it.

---

### 46

> **They ask:** Every player should have 6 stone piles here, not 4.
>
> > *[Map of 5,188 characters, whole in the lesson itself.]*

**Vitruvius:** `number_of_objects` was 4 and is now 6. `set_place_for_every_player` gives it to all alike, so the game stays fair.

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
  number_of_objects          6
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    6
  max_distance_to_players    12
  temp_min_distance_group_placement  5
}
```

> **They ask:** Thank you. Give the lands of the players 31 percent of the map, not 24.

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

> **They ask:** It does not do what you said. I have this now:
>
> ```rms
> create_player_lands
> {
> terrain_type SNOW
>   land percent 31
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
> }
> ```

**Vitruvius:** An underscore is missing: `land percent` must be one word, `land_percent`. So it should stand:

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

> **They ask:** Then hand me the finished map.

**Vitruvius:** > *[Map of 5,188 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_object STONE`: `number_of_objects 4` became `number_of_objects 6`
- `create_player_lands`: `land_percent 24` became `land_percent 31`

I have read it, not played it.

---

### 47

> **They ask:** Let the relics in the field grow with the size of the map.
>
> > *[Map of 11,362 characters, whole in the lesson itself.]*

**Vitruvius:** `set_scaling_to_map_size` multiplies `number_of_objects`, and the number you have now counts for a map of 100 by 100 tiles. So every larger map gets more.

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
   temp_min_distance_group_placement 20
   set_scaling_to_map_size
}
```

> **They ask:** Nice. Bring the deer farther from the towns.

**Vitruvius:** The ring was 14 to 30 tiles and is now 17 to 33. I moved both numbers: if the least were greater than the most, nothing would be placed at all. The number is my choice; change it as you like.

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

> **They ask:** Thank you. The water has too many shore fish.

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

> **They ask:** wait, list what you changed until now

**Vitruvius:** These, compared with the map you sent:

- `create_object RELIC`: `set_scaling_to_map_size` is new
- `create_object DEER`: `min_distance_to_players 14` became `min_distance_to_players 17`, `max_distance_to_players 30` became `max_distance_to_players 33`
- `create_object SHORE_FISH`: `number_of_objects 25` became `number_of_objects 12`

> **They ask:** `BAMBOO` should stand in 30 pieces, not 15.

**Vitruvius:** `number_of_clumps` was 15 and is now 30. The trees stay about as many: the same ground is divided into more pieces, so each is smaller. `set_scale_by_groups` still multiplies the number on larger maps.

This goes out:

```rms
create_terrain BAMBOO {
  base_terrain GRASS3
  land_percent 14
  number_of_clumps 15
  clumping_factor 100
  set_scale_by_groups
  spacing_to_other_terrain_types 1
  set_avoid_player_start_areas
}
```

and this comes in:

```rms
create_terrain BAMBOO {
  base_terrain GRASS3
  land_percent 14
  number_of_clumps 30
  clumping_factor 100
  set_scale_by_groups
  spacing_to_other_terrain_types 1
  set_avoid_player_start_areas
}
```

> **They ask:** No, `create_object RELIC` should be as in my own map again.

**Vitruvius:** As it was, and the rest stays:

This goes out:

```rms
create_object RELIC
{
   number_of_objects            5
   min_distance_to_players     25
   temp_min_distance_group_placement 20
   set_scaling_to_map_size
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

> **They ask:** Put it all together for me.

**Vitruvius:** > *[Map of 11,362 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_object DEER`: `min_distance_to_players 14` became `min_distance_to_players 17`, `max_distance_to_players 30` became `max_distance_to_players 33`
- `create_object SHORE_FISH`: `number_of_objects 25` became `number_of_objects 12`
- `create_terrain BAMBOO`: `number_of_clumps 15` became `number_of_clumps 30`

I have read it, not played it.

---

### 48

> **They ask:** Make these stone piles poorer, but keep their number.
>
> > *[Map of 5,215 characters, whole in the lesson itself.]*

**Vitruvius:** `resource_delta -100` changes what each pile holds; the number of piles stays. Look at it in a real game, for a test from the scenario editor does not show it. The number is my choice; change it as you like.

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
min_distance_to_players 15
max_distance_to_players 25
min_distance_group_placement 8
max_distance_to_other_zones 7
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
min_distance_to_players 15
max_distance_to_players 25
min_distance_group_placement 8
max_distance_to_other_zones 7
resource_delta -100
}
```

> **They ask:** Good. The players have too little land of their own.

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

> **They ask:** It does not do what you said. I have this now:
>
> ```rms
> create_player_lands
> {
> terrain_type GRASS
> land percent 78
> base_size 14
> left_border 6
> right_border 6
> top_border 6
> bottom_border 6
> other_zone_avoidance_distance 12
> clumping_factor 15
> }
> ```

**Vitruvius:** An underscore is missing: `land percent` must be one word, `land_percent`. So it should stand:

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

> **They ask:** Thank you. I want many small woods instead of a few large ones. Look at `PALM_DESERT`.

**Vitruvius:** `number_of_clumps` was 20 and is now 40. The trees stay about as many: the same ground is divided into more pieces, so each is smaller. `set_scale_by_groups` still multiplies the number on larger maps.

This goes out:

```rms
create_terrain PALM_DESERT
{
base_terrain GRASS
land_percent 9
number_of_clumps 20
set_scale_by_groups
set_avoid_player_start_areas
spacing_to_other_terrain_types 2
}
```

and this comes in:

```rms
create_terrain PALM_DESERT
{
base_terrain GRASS
land_percent 9
number_of_clumps 40
set_scale_by_groups
set_avoid_player_start_areas
spacing_to_other_terrain_types 2
}
```

> **They ask:** whole file pls

**Vitruvius:** > *[Map of 5,235 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_object STONE`: `resource_delta -100` is new
- `create_player_lands`: `land_percent 68` became `land_percent 78`
- `create_terrain PALM_DESERT`: `number_of_clumps 20` became `number_of_clumps 40`

I have read it, not played it.

---

### 49

> **They ask:** More relics, please.
>
> > *[Map of 6,595 characters, whole in the lesson itself.]*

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

> **They ask:** ok. A few more berry bushes for every player.

**Vitruvius:** `number_of_objects` was 6 and is now 8. `set_place_for_every_player` gives it to all alike, so the game stays fair.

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
}
```

and this comes in:

```rms
create_object FORAGE
{
  number_of_objects        8
  group_placement_radius      3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      10
  max_distance_to_players      12
  min_distance_group_placement  6
}
```

> **They ask:** What have we changed so far?

**Vitruvius:** These, compared with the map you sent:

- `create_object RELIC`: `number_of_objects 5` became `number_of_objects 7`
- `create_object FORAGE`: `number_of_objects 6` became `number_of_objects 8`

> **They ask:** Next: The woods are too thick. Look at `FOREST`.

**Vitruvius:** `land_percent` was 14 and is now 8. It is a share of the whole map, divided among the clumps, and only ground of `GRASS` can become wood.

This goes out:

```rms
create_terrain FOREST
{
  base_terrain          GRASS
  spacing_to_other_terrain_types  5
  land_percent          14
  number_of_clumps        13
  clumping_factor          100
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

and this comes in:

```rms
create_terrain FOREST
{
  base_terrain          GRASS
  spacing_to_other_terrain_types  5
  land_percent          8
  number_of_clumps        13
  clumping_factor          100
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

> **They ask:** Done! Can I have all of it in one piece?

**Vitruvius:** > *[Map of 6,594 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_object RELIC`: `number_of_objects 5` became `number_of_objects 7`
- `create_object FORAGE`: `number_of_objects 6` became `number_of_objects 8`
- `create_terrain FOREST`: `land_percent 14` became `land_percent 8`

I have read it, not played it.

---

### 50

> **They ask:** Bring the berry bushes nearer to the towns.
>
> > *[Map of 12,685 characters, whole in the lesson itself.]*

**Vitruvius:** The ring was 10 to 12 tiles and is now 6 to 8. I moved both numbers: if the least were greater than the most, nothing would be placed at all. The number is my choice; change it as you like.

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

> **They ask:** Thank you. Give the lands of the players 32 percent of the map, not 25.

**Vitruvius:** `land_percent` was 25 and is now 32. That is for all players together: with eight, each has an eighth of it.

This goes out:

```rms
create_player_lands
{
  terrain_type                     DIRT
  land_percent                       25
  base_size                           9
  border_fuzziness                   15
}
```

and this comes in:

```rms
create_player_lands
{
  terrain_type                     DIRT
  land_percent                       32
  base_size                           9
  border_fuzziness                   15
}
```

> **They ask:** Nice. The woods are too thick. Look at `PINE_FOREST`.

**Vitruvius:** `land_percent` was 12 and is now 10. It is a share of the whole map, divided among the clumps, and only ground of `DIRT` can become wood.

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

> **They ask:** Hmm, take the first change back.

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

> **They ask:** Then hand me the finished map.

**Vitruvius:** > *[Map of 12,685 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_player_lands`: `land_percent 25` became `land_percent 32`
- `create_terrain PINE_FOREST`: `land_percent 12` became `land_percent 10`

I have read it, not played it.

---

### 51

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

> **They ask:** Good. The woods are too thick. Look at `FOREST`.

**Vitruvius:** `land_percent` was 20 and is now 12. It is a share of the whole map, divided among the clumps, and only ground of `DIRT` can become wood. The number is my choice; change it as you like.

This goes out:

```rms
create_terrain FOREST
{
     base_terrain DIRT
     spacing_to_other_terrain_types 5
     land_percent 20
     number_of_clumps 10
     clumping_factor 25
     set_avoid_player_start_areas
     set_scale_by_groups
}
```

and this comes in:

```rms
create_terrain FOREST
{
     base_terrain DIRT
     spacing_to_other_terrain_types 5
     land_percent 12
     number_of_clumps 10
     clumping_factor 25
     set_avoid_player_start_areas
     set_scale_by_groups
}
```

> **They ask:** What have we changed so far?

**Vitruvius:** These, compared with the map you sent:

- `create_object DEER`: `min_distance_to_players 14` became `min_distance_to_players 17`, `max_distance_to_players 30` became `max_distance_to_players 33`
- `create_terrain FOREST`: `land_percent 20` became `land_percent 12`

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
  min_distance_to_players 17
  max_distance_to_players 33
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
  max_distance_to_players 30
}
```

> **They ask:** Then hand me the finished map.

**Vitruvius:** > *[Map of 10,955 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_terrain FOREST`: `land_percent 20` became `land_percent 12`

I have read it, not played it.

---

### 52

> **They ask:** The players have too little land of their own.
>
> > *[Map of 10,977 characters, whole in the lesson itself.]*

**Vitruvius:** `land_percent` was 50 and is now 60. That is for all players together: with eight, each has an eighth of it. The number is my choice; change it as you like.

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

> **They ask:** You went too far there. Meet me in the middle.

**Vitruvius:** Then 55. That lies between 50, which you had, and 60.

This goes out:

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

and this comes in:

```rms
create_player_lands
{
     terrain_type DESERT
     land_percent 55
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

> **They ask:** Good. The boars should lie 16 to 26 tiles from the town.

**Vitruvius:** The ring was 12 to 22 tiles and is now 16 to 26. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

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
  min_distance_to_players 16
  max_distance_to_players 26
}
```

> **They ask:** Nice. I want many small woods instead of a few large ones. Look at `JUNGLE`.

**Vitruvius:** `number_of_clumps` was 20 and is now 40. The trees stay about as many: the same ground is divided into more pieces, so each is smaller.

This goes out:

```rms
create_terrain JUNGLE
{
     base_terrain GRASS2
     spacing_to_other_terrain_types 0
     land_percent 3
     number_of_clumps 20
}
```

and this comes in:

```rms
create_terrain JUNGLE
{
     base_terrain GRASS2
     spacing_to_other_terrain_types 0
     land_percent 3
     number_of_clumps 40
}
```

> **They ask:** Remind me: what is different from my first version?

**Vitruvius:** These, compared with the map you sent:

- `create_player_lands`: `land_percent 50` became `land_percent 55`
- `create_object BOAR`: `min_distance_to_players 12` became `min_distance_to_players 16`, `max_distance_to_players 22` became `max_distance_to_players 26`
- `create_terrain JUNGLE`: `number_of_clumps 20` became `number_of_clumps 40`

> **They ask:** Then hand me the finished map.

**Vitruvius:** > *[Map of 10,977 characters, whole in the lesson itself.]*

In it, compared with the map you sent:

- `create_player_lands`: `land_percent 50` became `land_percent 55`
- `create_object BOAR`: `min_distance_to_players 12` became `min_distance_to_players 16`, `max_distance_to_players 22` became `max_distance_to_players 26`
- `create_terrain JUNGLE`: `number_of_clumps 20` became `number_of_clumps 40`

I have read it, not played it.

---

### 53

> **They ask:** These are the map and the script that knows where the river is. Caesar would laugh at this brook. Make the river about twice as wide.
>
> `Rubicon.rms`:
>
> > *[Map of 9,133 characters, whole in the lesson itself.]*
>
> `river.xs`:
>
> > *[File of 3,341 characters, whole in the lesson itself.]*

**Vitruvius:** This needs both files, for the script must know where the bank begins.

**In `Rubicon.rms`**, the first connection, which makes the bank. Its three lines become:

```rms
  terrain_size GRASS 7 0
  terrain_size PINE_FOREST 7 0
  terrain_size FOREST 7 0
```

The second, which puts the water inside it:

```rms
  terrain_size BEACH 4 0
```

**In `river.xs`:**

```xs
const int BANK = 9;
```

The number is the reach to each side of the middle: 4 gives water about nine tiles wide. `BANK` must stay larger than the reach of the sand, now 7. If it stayed 7, a soldier on the edge of the sand could be counted as across.

> **They ask:** Too wide. Something in the middle.

**Vitruvius:** Water of three to each side, and sand of five.

In `Rubicon.rms` this goes out:

```rms
  terrain_size GRASS 7 0
  terrain_size PINE_FOREST 7 0
  terrain_size FOREST 7 0
```

and this comes in:

```rms
  terrain_size GRASS 5 0
  terrain_size PINE_FOREST 5 0
  terrain_size FOREST 5 0
```

And in the second connection:

```rms
  terrain_size BEACH 3 0
```

`BANK` may stay 9. It is larger than 5, so a crossing now counts a few steps beyond the sand.

> **They ask:** Nice. Now close the ford in the middle.

**Vitruvius:** Take out this one connection:

```rms
create_connect_land_zones 11 21 {
  replace_terrain WATER SHALLOW
  terrain_size WATER 2 0
}
```

The two small lands with the zones 11 and 21 may stay. Without the connection they are only grass. The fords in the west and in the east remain, so both sides can still reach each other.

> **They ask:** Will the message about crossing still work, or does the script need to know about the ford?

**Vitruvius:** It will work. `river.xs` does not know the fords at all: it asks only whether a soldier stands north or south of the water, and how far from its middle. However he came over, by ford or by ship, he has crossed.

> **They ask:** Both files whole, please.

**Vitruvius:** The river is three tiles wide to each side of its middle, and the middle ford is closed:

`Rubicon.rms`:

> *[Map of 9,040 characters, whole in the lesson itself.]*

`river.xs`:

> *[File of 3,341 characters, whole in the lesson itself.]*

I have read it, not played it.

---

[Next page](wishes_v1_04.md)
