# From the book of Zetnus: laws, sums, mendings and wishes, page 6 of 6

### 786

> **They ask:** Where is the middle of a Small map in tiles?

**Vitruvius:** At 72 72, for the map is 144 tiles wide. In hundredths, as `land_position` wants it, the middle is 50 50 on every map.

---

### 787

> **They ask:** I am adding behavior_version 1 to an old map. The land has base_size 10 and number_of_tiles 600. What must I write to keep its size?

**Vitruvius:** `number_of_tiles 1041`. The base of 21 by 21 is 441 tiles, which used to come on top and is now included. 600 + 441 = 1,041.

---

### 788

> **They ask:** How do I connect only player 1 with player 2?

**Vitruvius:** By their zones. Lands of `create_player_lands` have the number of the player less 10, so -9 and -8:

```rms
<CONNECTION_GENERATION>
create_connect_land_zones -9 -8 {
  replace_terrain GRASS ROAD
  replace_terrain WATER SHALLOW
}
```

This is for Definitive Edition, and it holds only if you gave those lands no `zone` yourself.

---

### 789

> **They ask:** What is base_size?

**Vitruvius:** The square that a land stands on before it grows, measured from its centre. The ordinary 3 is 3 tiles to each side and one in the middle: 7 × 7.

---

### 790

> **They ask:** The gold always lies in the same four directions from the town.
> ```rms
> <OBJECTS_GENERATION>
> create_object GOLD {
>   number_of_objects 4
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 18
>   find_closest
> }
> ```

**Vitruvius:** `find_closest` measures in a circle and the distance in a square, so the nearest points are always the middles of its sides. Make the distance round and shuffle the tiles:

```rms
<OBJECTS_GENERATION>
create_object GOLD {
  number_of_objects 4
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 18
  find_closest
  set_circular_placement
  enable_tile_shuffling
}
```

---

[Back to the list](README.md)
