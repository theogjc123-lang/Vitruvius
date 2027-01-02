# Equal chances for every player, and scripts of another game, page 1 of 1

### 1

> **They ask:** My random map for AoE2 DE does nothing. What's wrong with it?
>
> ```
> void main(void) {
>    rmSetMapSize(200, 200);
>    rmTerrainInitialize("grass");
>    int goldID = rmCreateObjectDef("gold");
> }
> ```

**Vitruvius:** It is written for another game. Commands that begin with `rm`, such as `rmSetMapSize`, belong to the map scripts of Age of Empires III. Age of Empires II does not know them.

A map for AoE2 has no functions. It is built of sections such as `<LAND_GENERATION>` and of blocks. The gold of your last line, for example, is a block in `<OBJECTS_GENERATION>`:

```rms
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  set_circular_placement
  min_distance_to_players 12
  max_distance_to_players 16
}
```

It cannot be translated line by line. Tell me what your map should look like, and I shall write it whole for AoE2.

---

### 2

> **They ask:** The official Age of Empires support site has a page "Random Map Scripting Commands" with rmEchoInfo, rmCreateArea and so on. Can I use those in my aoe2 .rms?

**Vitruvius:** No. That page describes Age of Empires III, although its title does not say so; the folders it names, such as `Age of Empires 3`, betray it.

Its language is a programming language with functions. The `.rms` of AoE2 has sections like `<LAND_GENERATION>` and blocks like `create_land { }`. For Definitive Edition, look to the scripting guide by Zetnus.

---

### 3

> **They ask:** how do i set the size of the map in aoe2? i found rmSetMapSize but it gives nothing

**Vitruvius:** `rmSetMapSize` is a command of Age of Empires III. In AoE2 the players choose the size in the lobby. In Definitive Edition your script may set it aside:

```rms
<PLAYER_SETUP>
override_map_size 200
```

The number is one side in tiles, from 36 to 480, and the map is always a square. Put it before `<LAND_GENERATION>`. Most maps do better without it: the players then get the size they chose.

---

### 4

> **They ask:** Some players have their gold much farther away than others, though all have the same min and max distance. Why?

**Vitruvius:** Because the distances are measured as a square. On the diagonal a pile at "16" lies about 23 tiles away, since 16 times the square root of 2 is 22.6.

`set_circular_placement` turns the square into a circle:

```rms
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  set_circular_placement
  min_distance_to_players 12
  max_distance_to_players 16
}
```

Leave it out where walls stand around the town, for those are laid as a square.

---

### 5

> **They ask:** What is the difference between min_distance_group_placement and temp_min_distance_group_placement?

**Vitruvius:** The first also binds everything that is placed later. The second ends with its own block.

- `min_distance_group_placement 4`: the groups of this block keep 4 tiles apart, and **all later objects** keep 4 tiles away from them.
- `temp_min_distance_group_placement 20`: only the groups of this block keep 20 tiles apart.

So take small numbers for the first, and the second for scattering gold or relics widely. A large number in the first can leave no room for what comes after.

---

### 6

> **They ask:** An article says min_distance_group_placement only looks at piles that already exist and keeps nothing free for later ones. True?

**Vitruvius:** No, by Zetnus's guide it is the other way round: **all future objects** must keep that distance as well. The one that forgets everything after its own block is `temp_min_distance_group_placement`.

If you want to keep one kind of thing away and let the others come near, use an area with a number: `actor_area 20` and `actor_area_radius 7` in the first block, `avoid_actor_area 20` in the one that must stay away.

---

### 7

> **They ask:** The main gold often lies in front of the town, toward the enemy. How do I put it behind?

**Vitruvius:** Let it seek the edge of the map, within the ring around the town:

```rms
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  set_circular_placement
  min_distance_to_players 12
  max_distance_to_players 16
  find_closest_to_map_edge
}
```

`set_circular_placement` alone does not help here: a circle has a front as well. Do this with the first gold only. If stone and berries all go the same way, they crowd one another, and the town has nothing left to defend.

---

### 8

> **They ask:** I gave my gold an actor_area so that it stays out of the front of the base, but it still spawns there.

**Vitruvius:** `actor_area` only marks the ground around the gold. It keeps nothing away by itself, and least of all the gold that carries it. Another object must say `avoid_actor_area` with the same number.

To keep the gold out of the front, place it with `find_closest_to_map_edge` between its two distances. Then it goes to the side that is turned away from the middle.

---

### 9

> **They ask:** Do I need enable_balanced_elevation, and does it make the hills completely fair?

**Vitruvius:** Write it in every `create_elevation`. Without it the hills gather toward the south of the map. With it they are spread far more evenly, though a slight lean to the south remains, as the guide says.

```rms
<ELEVATION_GENERATION>
create_elevation 4 {
  base_terrain GRASS
  number_of_clumps 12
  number_of_tiles 1400
  set_scale_by_groups
  enable_balanced_elevation
}
```

It is for Definitive Edition only.

---

### 10

> **They ask:** avoid_cliff_zone 1 and my stone still touches the cliffs. Bug?

**Vitruvius:** No, the cliffs are large. By the guide you need at least 2 before a gap appears:

```rms
create_object STONE {
  number_of_objects 5
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 19
  avoid_cliff_zone 3
}
```

---

### 11

> **They ask:** Can I use group_variance to give the players' berries a bit of variety?

**Vitruvius:** Not for what every player gets. Each group throws its own dice, so one player may find four bushes and another eight.

Throw once for all instead:

```rms
<OBJECTS_GENERATION>
start_random
  percent_chance 50
    #const BERRIES 6
  percent_chance 50
    #const BERRIES 7
end_random
create_object FORAGE {
  number_of_objects BERRIES
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 12
}
```

For things in the open field, `group_variance` is welcome.

---

### 12

> **They ask:** My two boars for each player always end up at a right angle to each other since I added find_closest. Can I change that?

**Vitruvius:** Yes. `find_closest` measures in a circle, while the other distances make a square, and the nearest places on a square are the middles of its sides. Use a circle for both, and shuffle the tiles:

```rms
create_object BOAR {
  number_of_objects 1
  number_of_groups 2
  set_gaia_object_only
  set_place_for_every_player
  set_circular_placement
  enable_tile_shuffling
  min_distance_to_players 15
  max_distance_to_players 20
  find_closest
}
```

---

### 13

> **They ask:** How do I check whether my random map is fair before a tournament?

**Vitruvius:** Make it many times and count, for one good map proves nothing. On the smallest and the largest size, with two players and with eight, look at each of them:

1. Is everything there? Sheep, two boars, berries, gold, stone. What finds no room is left out without a word.
2. How far is the main gold, and does it lie in front or behind?
3. Can the villagers reach it, or do trees and cliffs close it off?
4. Who sits below a hill?
5. Is the way to the nearest enemy equally long for all?

Write the numbers down. If one player is the loser in every tenth map, you will only see it in the list. I can read the script for likely faults, but I cannot make the maps for you here.

---

[Back to the list](README.md)
