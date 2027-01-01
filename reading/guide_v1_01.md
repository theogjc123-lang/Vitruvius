# From the book of Zetnus: laws, sums, mendings and wishes, page 1 of 6

### 1

> **They ask:** create_actor_area 50 50 should be the middle, but it isn't

**Vitruvius:** These two numbers are tiles, not hundredths of the map. On a Medium map of 168 tiles the middle is 84 84. Write one for each size with `if`, or calculate it from the side of the map.

---

### 2

> **They ask:** what is accumulate_connections for

**Vitruvius:** In Definitive Edition every connection sees the ground as it was before the first. `accumulate_connections` at the head of `<CONNECTION_GENERATION>` changes that, and the second may build on the first: a broad gap through the forest, then a road inside it.

---

### 3

> **They ask:** Which corner is land_position 0 0?

**Vitruvius:** The west corner, on the left of your screen. 99 0 is north at the top, 99 99 east on the right, 0 99 south at the bottom. Seen on the screen, the first number leads up and to the right, the second down and to the right.

---

### 4

> **They ask:** is 300 KB too much for a map script

**Vitruvius:** The game reads large ones. MegaRandom has about 380 KB and Dire Straits about 1,700. Above 1 MB it seems to hang for some seconds, and above about 500 KB the lobby may become slow. So 300 KB is large but sound.

---

### 5

> **They ask:** min_number_of_cliffs 10, max_number_of_cliffs 10. How many cliffs can appear?

**Vitruvius:** Exactly 10, since both are the same.

---

### 6

> **They ask:** Can I use group_variance for the players' gold?

**Vitruvius:** You can, but it is not just: the lot is drawn for each player alone, and one gets 9 piles where another gets 5. Draw once for all, with `rnd(6,8)` or `start_random` around the number.

---

### 7

> **They ask:** I left PLAYER_SETUP empty. how will players be placed

**Vitruvius:** No. It is what the game does anyway: the players stand in a circle, with some variation.

---

### 8

> **They ask:** Can I make my map 600 tiles wide?

**Vitruvius:** No. `override_map_size` takes 36 to 480 and pulls anything else back to those limits. The map is always square.

---

### 9

> **They ask:** How do I make gaia buildings look Japanese?

**Vitruvius:** Without a word from you, Gaia builds in the western European manner. Give it a people:

```rms
<PLAYER_SETUP>
set_gaia_civilization CIVILIZATION_JAPANESE
```

The last such line counts for the whole map, so there can be only one style. The scenario editor does not show it: test in a real game.

---

### 10

> **They ask:** one huge forest instead of several
> ```rms
> <TERRAIN_GENERATION>
> create_terrain PALM_DESERT {
>   base_terrain GRASS
>   land_percent 12
>   spacing_to_other_terrain_types 3
> }
> ```

**Vitruvius:** Without `number_of_clumps` there is only one clump, and it takes all the tiles. Divide them:

```rms
<TERRAIN_GENERATION>
create_terrain PALM_DESERT {
  base_terrain GRASS
  land_percent 12
  number_of_clumps 18
  spacing_to_other_terrain_types 3
}
```

---

### 11

> **They ask:** Put a stone mine on my map for each player, 28 to 40 tiles out, and 2 wolves within 6 tiles of it.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object STONE {
  number_of_objects 1
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 28
  max_distance_to_players 40
  actor_area 71
  actor_area_radius 6
}
create_object WOLF {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  actor_area_to_place_in 71
}
```

The first block marks an area with the number 71, the second stays in it. Both must be placed for each player, or they do not find each other.

---

### 12

> **They ask:** I want cliffs to stay at least 10 tiles from water. What number?

**Vitruvius:** `min_terrain_distance 4`. It is counted in pieces of cliff, and each is 3 tiles: 4 × 3 = 12. There is nothing between, so you get a little more than you asked.

---

### 13

> **They ask:** How many HAWK will a Large map have with number_of_objects 4 and set_scaling_to_map_size?

**Vitruvius:** About 19. Without groups the objects themselves are multiplied: 4 × 4.8 = 19.2. It can be fewer if they do not all find room.

---

### 14

> **They ask:** No relic within 33 tiles of the centre on a Normal map, please.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_actor_area 100 100 900 33
create_object RELIC {
  number_of_objects 5
  set_gaia_object_only
  min_distance_to_players 25
  temp_min_distance_group_placement 30
  avoid_actor_area 900
}
```

The first two numbers are tiles, and the middle of 200 is 100. Another size needs others, so write them with `if` when the map is played on several.

---

### 15

> **They ask:** My towns are full of trees at the start.
> ```rms
> <TERRAIN_GENERATION>
> create_terrain PALM_DESERT {
>   base_terrain GRASS
>   land_percent 12
>   number_of_clumps 18
> }
> ```

**Vitruvius:** Nothing keeps the trees away from the players. `set_avoid_player_start_areas` does; the number is the distance in tiles and is read by Definitive Edition only.

```rms
<TERRAIN_GENERATION>
create_terrain PALM_DESERT {
  base_terrain GRASS
  land_percent 12
  number_of_clumps 18
  set_avoid_player_start_areas 15
}
```

---

### 16

> **They ask:** I need a block: one relic for each player, 25 to 33 tiles from the town. It should lie 4 tiles clear of the woods and with an open way to it from the town.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object RELIC {
  number_of_objects 1
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 25
  max_distance_to_players 33
  avoid_forest_zone 4
  require_path 1
}
```

`require_path 1` asks for a mostly straight way from the town.

---

### 17

> **They ask:** On a Normal map, which tile is land_position 30 30?

**Vitruvius:** About tile 60 60: 30% and 30% of 200.

---

### 18

> **They ask:** Should I remove relics for infinite resources games?

**Vitruvius:** Keep them. Gold has no worth there, but some peoples draw strength from relics, as the Lithuanians do. Mines and berries may go.

---

### 19

> **They ask:** how do i remove cliffs from a map

**Vitruvius:** The header alone is an order: 3 to 8 cliffs of ordinary length. If you want none, strike out the header too.

---

### 20

> **They ask:** Three deer together per player, 16 to 21 tiles from the town, measured in a circle, never locked in behind trees, only on ground that belongs to the player's own land, 2 tiles from its edge. how do I write that

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object DEER {
  number_of_objects 3
  set_loose_grouping
  group_placement_radius 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 16
  max_distance_to_players 21
  set_circular_placement
  require_path 1
  avoid_other_land_zones 2
}
```

`require_path 1` asks for a mostly straight way from the town. `avoid_other_land_zones` holds it on the land; without the word it may lie beyond. `set_circular_placement` makes the distances a circle; otherwise they are a square.

---

### 21

> **They ask:** How many WOLF will a Normal map have with number_of_objects 2 and set_scaling_to_map_size?

**Vitruvius:** About 8. Without groups the objects themselves are multiplied: 2 × 4.0 = 8. It can be fewer if they do not all find room.

---

### 22

> **They ask:** How do I put each player's second gold on the side facing the enemy?

**Vitruvius:** Draw it towards the middle with `find_closest_to_map_center`, and limit it by the greatest distance:

```rms
<OBJECTS_GENERATION>
create_object GOLD {
  number_of_objects 4
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 18
  max_distance_to_players 26
  set_circular_placement
  find_closest_to_map_center
}
```

For the safe side there is `find_closest_to_map_edge`.

---

### 23

> **They ask:** My create_player_lands has land_percent 40. How much does each of 2 players get on a Tiny map?

**Vitruvius:** 20% of the map, about 2,880 tiles. The 40% are shared among the 2, and Tiny has 14,400 tiles. Borders and neighbours may leave less.

---

### 24

> **They ask:** base_elevation has no effect, why?
> ```rms
> <LAND_GENERATION>
> create_land {
>   terrain_type PALM_DESERT
>   land_percent 6
>   land_position 50 20
>   base_elevation 4
> }
> ```

**Vitruvius:** `base_elevation` needs the section `<ELEVATION_GENERATION>`, even an empty one.

```rms
<LAND_GENERATION>
create_land {
  terrain_type PALM_DESERT
  land_percent 6
  land_position 50 20
  base_elevation 4
}

<ELEVATION_GENERATION>
```

---

### 25

> **They ask:** Where is the middle of a Incredible map in tiles?

**Vitruvius:** At 180 180, for the map is 360 tiles wide. In hundredths, as `land_position` wants it, the middle is 50 50 on every map.

---

### 26

> **They ask:** On a Medium map, which tile is land_position 50 20?

**Vitruvius:** About tile 84 34: 50% and 20% of 168.

---

### 27

> **They ask:** How many tiles wide is a Normal map, and what is it called in a script?

**Vitruvius:** 200 by 200 tiles, 40,000 in all. The labels are `LARGE_MAP`, the old one, and `MAPSIZE_NORMAL`.

---

### 28

> **They ask:** How do I write "if not" in a map script?

**Vitruvius:** There is no word for it. Leave the first branch empty and write in the `else`:

```rms
<OBJECTS_GENERATION>
if INFINITE_RESOURCES
else
create_object RELIC {
  number_of_objects 5
  set_gaia_object_only
}
endif
```

---

### 29

> **They ask:** Four gold mines in one pile per player, 12 to 18 tiles from the town, measured in a circle, at least 8 tiles from the edge of the map, never locked in behind trees. how do I write that

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object GOLD {
  number_of_objects 4
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 18
  set_circular_placement
  min_distance_to_map_edge 8
  require_path 1
}
```

`require_path 1` asks for a mostly straight way from the town. `set_circular_placement` makes the distances a circle; otherwise they are a square. In a tight group such distances are asked of its middle, so the outermost may lie a little nearer.

---

### 30

> **They ask:** I want 4 groups of 4 gold, counted for a map of 100 by 100, more of them on larger maps. Nobody owns them. At least 35 tiles from every town and 32 tiles apart, at least 4 tiles from any tree and at least 4 tiles from any cliff.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object GOLD {
  number_of_groups 4
  number_of_objects 4
  set_tight_grouping
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_to_players 35
  temp_min_distance_group_placement 32
  avoid_forest_zone 4
  avoid_cliff_zone 4
}
```

`temp_min_distance_group_placement 32` ends with this block, so what comes later is not hindered. For cliffs take at least 2, since they are broader than one tile. `set_scaling_to_map_size` multiplies the groups, not what is in each.

---

### 31

> **They ask:** I made FOREST free for my roads with cost 0, and now there are none.
> ```rms
> <CONNECTION_GENERATION>
> create_connect_all_players_land {
>   replace_terrain GRASS ROAD
>   replace_terrain FOREST LEAVES
>   terrain_cost FOREST 0
> }
> ```

**Vitruvius:** 0 does not mean free but forbidden. Where every way leads through the forest, no road is built at all. 1 is the cheapest, and a higher number makes the road prefer a detour.

```rms
<CONNECTION_GENERATION>
create_connect_all_players_land {
  replace_terrain GRASS ROAD
  replace_terrain FOREST LEAVES
  terrain_cost GRASS 1
  terrain_cost FOREST 7
}
```

---

### 32

> **They ask:** I want 6 relics. Nobody owns them. At least 40 tiles from every town and 20 tiles apart, at least 10 tiles from the edge of the map.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object RELIC {
  number_of_objects 6
  set_gaia_object_only
  min_distance_to_players 40
  temp_min_distance_group_placement 20
  min_distance_to_map_edge 10
}
```

`temp_min_distance_group_placement 20` ends with this block, so what comes later is not hindered.

---

### 33

> **They ask:** Can I put hills on top of a land that has base_elevation?

**Vitruvius:** Yes, and in Definitive Edition they stand on it: on a land of height 3, `create_elevation 4` can reach 7. In UserPatch the height is counted from the ground of the map instead.

---

### 34

> **They ask:** I need a block: three deer together for each player, 16 to 21 tiles from the town. They should lie at least 4 tiles from any tree and on the safe side, towards the edge of the map.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object DEER {
  number_of_objects 3
  set_loose_grouping
  group_placement_radius 4
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 16
  max_distance_to_players 21
  avoid_forest_zone 4
  find_closest_to_map_edge
}
```

`find_closest_to_map_edge` draws it away from the enemy.

---

### 35

> **They ask:** How close to the map edge can a random land be?

**Vitruvius:** As close as its `base_size`. With 10 its centre stays at least 10 tiles from the edge.

---

### 36

> **They ask:** One boar per player, 18 to 24 tiles from the town, measured in a circle, only on ground that belongs to the player's own land, 4 tiles from its edge, 4 tiles clear of the woods. how do I write that

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object BOAR {
  number_of_objects 1
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 18
  max_distance_to_players 24
  set_circular_placement
  avoid_other_land_zones 4
  avoid_forest_zone 4
}
```

`avoid_other_land_zones` holds it on the land; without the word it may lie beyond. `set_circular_placement` makes the distances a circle; otherwise they are a square.

---

### 37

> **They ask:** Which size in the lobby is `TINY_MAP`?

**Vitruvius:** Tiny, 120 tiles on each side.

---

### 38

> **They ask:** What does max_distance_to_other_zones really do?

**Vitruvius:** The opposite of its name. It is the least distance that an object keeps from ground on which it may not stand. `max_distance_to_other_zones 3` keeps gold three tiles away from water.

---

### 39

> **They ask:** I have percent_chance 20, 20, 20 and 20 in one block. Is something always chosen?

**Vitruvius:** No. They make 80, so in about 20 games of a hundred nothing is chosen. Raise them to 99 or 100, or write an `else` for the case where no flag was raised.

---

### 40

> **They ask:** The players should start with four houses, and none is there.
> ```rms
> <OBJECTS_GENERATION>
> create_object HOUSE {
>   number_of_objects 4
>   set_tight_grouping
>   set_place_for_every_player
>   min_distance_to_players 8
>   max_distance_to_players 14
> }
> ```

**Vitruvius:** Tight means on neighbouring tiles, and a house is wider than a tile. Let them stand loosely:

```rms
<OBJECTS_GENERATION>
create_object HOUSE {
  number_of_objects 4
  set_loose_grouping
  group_placement_radius 5
  set_place_for_every_player
  min_distance_to_players 8
  max_distance_to_players 14
}
```

---

### 41

> **They ask:** How many tiles wide is a Colossal map, and what is it called in a script?

**Vitruvius:** 320 by 320 tiles, 102,400 in all. Its only label is `MAPSIZE_COLOSSAL`, and it appears in the lobby only with the launch option MORE_MAP_SIZES.

---

### 42

> **They ask:** Give every player four sheep together, 12 to 16 tiles from the town, measured in a circle, at least 10 tiles from the edge of the map, and only on ground that belongs to the player's own land, 2 tiles from its edge.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object SHEEP {
  number_of_objects 4
  set_loose_grouping
  group_placement_radius 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 16
  set_circular_placement
  min_distance_to_map_edge 10
  avoid_other_land_zones 2
}
```

`avoid_other_land_zones` holds it on the land; without the word it may lie beyond.

---

### 43

> **They ask:** Does make_indestructible work on units?

**Vitruvius:** No, only on buildings. They receive 9,999 hitpoints and armour of 1,000, and cannot even be attacked. Remember that a player whose Town Center cannot fall cannot be beaten.

---

### 44

> **They ask:** Do I need an if to give Aztecs an eagle scout?

**Vitruvius:** No. `SCOUT` becomes an Eagle Scout for the peoples of Mesoamerica by itself, and a scout on horseback for the others.

---

### 45

> **They ask:** Paint some patches of GRASS2 over DIRT3, 15 percent, without changing what the ground does or how it looks on the minimap.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
create_terrain GRASS2 {
  base_terrain DIRT3
  land_percent 15
  number_of_clumps 68
  terrain_mask 1
}
```

`terrain_mask 1` lays it on top as mere paint; the ground below keeps its rules and its colour.

---

### 46

> **They ask:** I am adding behavior_version 1 to an old map. The land has base_size 5 and number_of_tiles 300. What must I write to keep its size?

**Vitruvius:** `number_of_tiles 421`. The base of 11 by 11 is 121 tiles, which used to come on top and is now included. 300 + 121 = 421.

---

### 47

> **They ask:** Give every player four sheep together, 10 to 16 tiles from the town, measured in a circle, 4 tiles clear of the woods, and with an open way to it from the town.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object SHEEP {
  number_of_objects 4
  set_loose_grouping
  group_placement_radius 4
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 16
  set_circular_placement
  avoid_forest_zone 4
  require_path 1
}
```

`require_path 1` asks for a mostly straight way from the town.

---

### 48

> **They ask:** How many tiles does a land with base_size 7 start with?

**Vitruvius:** 15 by 15, so 225 tiles: 7 to each side of the middle tile, and the middle itself.

---

### 49

> **They ask:** ENABLE_TECH doesn't work in my DE map

**Vitruvius:** It no longer exists there. Use `MODIFY_TECH` with `ATTR_SET_STATE`. To switch a technology off, `DISABLE_TECH` still works, with its number at the end.

---

### 50

> **They ask:** GOLD never appears with this.
> ```rms
> <OBJECTS_GENERATION>
> create_object GOLD {
>   number_of_objects 7
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 16
>   max_distance_to_players 12
>   set_tight_grouping
> }
> ```

**Vitruvius:** The distances are turned round: at least 16 and at most 12 leaves no tile. Exchange them.

```rms
<OBJECTS_GENERATION>
create_object GOLD {
  number_of_objects 7
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 16
  set_tight_grouping
}
```

---

### 51

> **They ask:** I need a block: seven gold mines in one pile for each player, 14 to 22 tiles from the town. They should lie never locked in behind trees and only on ground that belongs to the player's own land, 4 tiles from its edge.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 22
  require_path 1
  avoid_other_land_zones 4
}
```

`require_path 1` asks for a mostly straight way from the town. `avoid_other_land_zones` holds it on the land; without the word it may lie beyond. In a tight group such distances are asked of its middle, so the outermost may lie a little nearer.

---

### 52

> **They ask:** Can I put sheep and boars into one create_object_group for the players?

**Vitruvius:** For players, no. The lot is drawn for each anew, so one would have a boar where another has a sheep. Use it for variants of equal worth, such as the colours of a cow.

---

### 53

> **They ask:** How do I turn off the waves on the beach?

**Vitruvius:** `enable_waves 0` in `<LAND_GENERATION>`. It stills only the waves on the shore; the open water is governed by `water_definition`.

---

### 54

> **They ask:** How do I make all trees look the same?

**Vitruvius:** `set_facet` chooses the picture: `set_facet 30` in a block of trees gives them all the same form. For units it is the direction in which they look. On buildings it does not work.

---

### 55

> **They ask:** the players get no BOAR, why
> ```rms
> <OBJECTS_GENERATION>
> create_object BOAR {
>   number_of_objects 1
>   set_place_for_every_player
>   min_distance_to_players 16
>   max_distance_to_players 22
> }
> ```

**Vitruvius:** BOAR cannot belong to a player. Say that it is Gaia's, and each player receives theirs.

```rms
<OBJECTS_GENERATION>
create_object BOAR {
  number_of_objects 1
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 16
  max_distance_to_players 22
}
```

---

### 56

> **They ask:** Walls are broken on my islands map

**Vitruvius:** On islands they do not work well, and Zetnus says so plainly. They may also fail if all players are on one team. Use towers or leave walls to the players.

---

### 57

> **They ask:** How do I make deer distance random but fair?

**Vitruvius:** Draw the distance once for all, in narrow bands:

```rms
<OBJECTS_GENERATION>
create_object DEER {
  number_of_objects 4
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  start_random
    percent_chance 33
      min_distance_to_players 14
      max_distance_to_players 17
    percent_chance 33
      min_distance_to_players 17
      max_distance_to_players 20
    percent_chance 34
      min_distance_to_players 20
      max_distance_to_players 23
  end_random
}
```

Some games have near deer and some far, but never one player alone.

---

### 58

> **They ask:** Why is /*note*/ dangerous in a map script?

**Vitruvius:** Because the game does not see a comment there. `/*` and `*/` must stand alone, with a space on each side. If the closing one sticks to a word, the comment never ends, and the rest of the map is gone.

```rms
/* this is right */
```

---

### 59

> **They ask:** Whoever holds a Monastery should slowly receive gold.

**Vitruvius:** ```rms
<PLAYER_SETUP>
guard_state MONASTERY AMOUNT_GOLD 10 2
```

The 2 at the end means income while it stands, and 10 gives 0.1. A script can have only one `guard_state`.

---

### 60

> **They ask:** Give every player one relic, 24 to 32 tiles from the town, measured in a circle, at least 3 tiles from any tree, and behind the town, seen from the middle.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object RELIC {
  number_of_objects 1
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 24
  max_distance_to_players 32
  set_circular_placement
  avoid_forest_zone 3
  find_closest_to_map_edge
}
```

`find_closest_to_map_edge` draws it away from the enemy.

---

### 61

> **They ask:** What can I leave out of a Death Match map?

**Vitruvius:** Berries, sheep, deer, boars, wolves, single trees and fish at the shore. Nobody has time for them with 20,000 wood and food in store, and they stand in the way.

---

### 62

> **They ask:** Do I have to replace TINY_MAP with MAPSIZE_TINY?

**Vitruvius:** No, the old labels go on working. You need the new ones only for the seven additional sizes, which have no old name.

---

### 63

> **They ask:** I gave assign_to_player lands a land_position but they still stand in a circle

**Vitruvius:** `direct_placement` is missing in `<PLAYER_SETUP>`. Without it the game puts every player's land on its circle and ignores your positions.

---

### 64

> **They ask:** Should a nomad map have wolves?

**Vitruvius:** No wolves and no scout, for both can kill a villager while no Town Center stands. Further: `nomad_resources`, so that the first Town Center can be paid, `ai_info_map_type NOMAD 1 0 0` for the computer players, and `force_nomad_treaty` if you want peace at the beginning.

---

### 65

> **They ask:** Three deer together per player, 16 to 21 tiles from the town, measured in a circle, not within 4 tiles of a cliff, facing the centre of the map. how do I write that

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object DEER {
  number_of_objects 3
  set_loose_grouping
  group_placement_radius 4
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 16
  max_distance_to_players 21
  set_circular_placement
  avoid_cliff_zone 4
  find_closest_to_map_center
}
```

For cliffs take at least 2, since they are broader than one tile. Of all allowed tiles `find_closest_to_map_center` takes the one nearest to the middle.

---

### 66

> **They ask:** Does land_position respect my borders?

**Vitruvius:** It does not. `land_position` puts the land exactly where you say, even beyond a border. But a land whose origin lies outside its borders does not grow: you get only its square base.

---

### 67

> **They ask:** How many tiles wide is a Monstrous map, and what is it called in a script?

**Vitruvius:** 400 by 400 tiles, 160,000 in all. Its only label is `MAPSIZE_MONSTROUS`, and it appears in the lobby only with the launch option MORE_MAP_SIZES.

---

### 68

> **They ask:** gaia castle converts to whoever finds it, how to prevent

**Vitruvius:** Add `set_gaia_unconvertible` after `set_gaia_object_only`. They then stay with Gaia and fight whoever comes near. The scenario editor does not show it; test in a true game.

---

### 69

> **They ask:** How wide is a path with terrain_size GRASS 3 0?

**Vitruvius:** 7 tiles: the tile that the path runs over, and 3 on each side.

---

### 70

> **They ask:** assign_to AT_TEAM 1 does not work in my 1v1 test

**Vitruvius:** A team needs two. Whoever plays alone belongs to no team, which is number 0. Test it with two against two, or assign by player instead.

---

### 71

> **They ask:** Player 1 does not stand where I put them.
> ```rms
> <LAND_GENERATION>
> create_land {
>   terrain_type DIRT
>   land_percent 5
>   land_position 20 50
>   assign_to_player 1
> }
> ```

**Vitruvius:** A player's land goes to the circle unless you write `direct_placement`. Then your position counts, and each of the other players needs such a land too.

```rms
<PLAYER_SETUP>
direct_placement

<LAND_GENERATION>
create_land {
  terrain_type DIRT
  land_percent 5
  land_position 20 50
  assign_to_player 1
}
```

---

### 72

> **They ask:** How wide is a path with terrain_size GRASS 4 0?

**Vitruvius:** 9 tiles: the tile that the path runs over, and 4 on each side.

---

### 73

> **They ask:** Is assign_to_player 1 always the blue player?

**Vitruvius:** No. It means the first in the lobby, whatever their colour. For a colour there is `assign_to AT_COLOR`.

---

### 74

> **They ask:** Does it matter in which order I write the sections of a map?

**Vitruvius:** Not to the game. It always works in its own order: players, lands, elevation, cliffs, terrains, connections, objects. Write them in that order all the same, so that a reader follows what the game does.

---

### 75

> **They ask:** I changed actor_area_radius but it stays the same size

**Vitruvius:** Several objects share that number, and the radius of the first holds for all. Give this one a number of its own.

---

### 76

> **They ask:** How many tiles wide is a Giant map, and what is it called in a script?

**Vitruvius:** 252 by 252 tiles, 63,504 in all. Its only label is `MAPSIZE_GIANT`, and it appears in the lobby only with the launch option MORE_MAP_SIZES.

---

### 77

> **They ask:** How wide is a path with terrain_size GRASS 5 0?

**Vitruvius:** 11 tiles: the tile that the path runs over, and 5 on each side.

---

### 78

> **They ask:** Scatter 4 groups of 4 deer, counted for a map of 100 by 100, over the map, more of them on larger maps: 35 tiles or more from the players, 38 from each other, at least 10 tiles from the edge of the map and not within 4 tiles of a cliff.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object DEER {
  number_of_groups 4
  number_of_objects 4
  set_loose_grouping
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_to_players 35
  temp_min_distance_group_placement 38
  min_distance_to_map_edge 10
  avoid_cliff_zone 4
}
```

`temp_min_distance_group_placement 38` ends with this block, so what comes later is not hindered. For cliffs take at least 2, since they are broader than one tile. `set_scaling_to_map_size` multiplies the groups, not what is in each.

---

### 79

> **They ask:** Is there a limit to how many create_object commands I can use?

**Vitruvius:** In Definitive Edition 100,000 `create_` commands in each section, which you will not reach. Before it the limit was 99, and that is why old maps are so sparing. Commands in a branch that was not chosen do not count.

---

### 80

> **They ask:** max_distance_to_other_zones 3 should keep gold near water right?

**Vitruvius:** The opposite of its name. It is the least distance that an object keeps from ground on which it may not stand. `max_distance_to_other_zones 3` keeps gold three tiles away from water.

---

### 81

> **They ask:** Where is the middle of a Large map in tiles?

**Vitruvius:** At 110 110, for the map is 220 tiles wide. In hundredths, as `land_position` wants it, the middle is 50 50 on every map.

---

### 82

> **They ask:** Scatter 4 groups of 4 gold over the map: 35 tiles or more from the players, 20 from each other, at least 10 tiles from the edge of the map.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object GOLD {
  number_of_groups 4
  number_of_objects 4
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 35
  temp_min_distance_group_placement 20
  min_distance_to_map_edge 10
}
```

`temp_min_distance_group_placement 20` ends with this block, so what comes later is not hindered.

---

### 83

> **They ask:** Paint some patches of DIRT3 over DIRT, 22 percent, without changing what the ground does or how it looks on the minimap.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
create_terrain DIRT3 {
  base_terrain DIRT
  land_percent 22
  number_of_clumps 32
  terrain_mask 1
}
```

`terrain_mask 1` lays it on top as mere paint; the ground below keeps its rules and its colour.

---

### 84

> **They ask:** What does terrain_size WATER 3 1 do to the width?

**Vitruvius:** For every tile of the way the radius is drawn between 2 and 4, so the width goes from 5 to 9 tiles. It looks natural.

---

### 85

> **They ask:** Give every player one relic, 25 to 29 tiles from the town, measured in a circle, only on ground that belongs to the player's own land, 4 tiles from its edge, and at least 8 tiles from the edge of the map.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object RELIC {
  number_of_objects 1
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 25
  max_distance_to_players 29
  set_circular_placement
  avoid_other_land_zones 4
  min_distance_to_map_edge 8
}
```

`avoid_other_land_zones` holds it on the land; without the word it may lie beyond. `set_circular_placement` makes the distances a circle; otherwise they are a square.

---

### 86

> **They ask:** Paint some patches of DIRT over GRASS, 12 percent, without changing what the ground does or how it looks on the minimap.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
create_terrain DIRT {
  base_terrain GRASS
  land_percent 12
  number_of_clumps 56
  terrain_mask 1
}
```

`terrain_mask 1` lays it on top as mere paint; the ground below keeps its rules and its colour.

---

### 87

> **They ask:** Do I need ai_info_map_type on my map?

**Vitruvius:** Only if your map begins without Town Centers or has forests closed like Michi. After the map type come three yes-or-no numbers: nomad, Michi, and show the type, of which the last works only in UserPatch. If your map is like no other, leave the line out. Older scripts write `CUSTOM` as the type, but that name left the game in September 2026.

---

### 88

> **They ask:** How many tiles wide is a Miniature map, and what is it called in a script?

**Vitruvius:** 80 by 80 tiles, 6,400 in all. Its only label is `MAPSIZE_MINI`, and it appears in the lobby only with the launch option MORE_MAP_SIZES.

---

### 89

> **They ask:** 8 to 12 limestone cliffs, 18 to 33 tiles long, winding, at least 3 tiles from water.

**Vitruvius:** ```rms
<CLIFF_GENERATION>
cliff_type CT_LIMESTONE
min_number_of_cliffs 8
max_number_of_cliffs 13
min_length_of_cliff 5
max_length_of_cliff 10
cliff_curliness 45
min_terrain_distance 1
```

Lengths and distances are in pieces of cliff: length 5 is 18 tiles, and a distance of 1 is 3. The largest number is never drawn, so I wrote 13.

---

### 90

> **They ask:** Neutral boars everywhere, but none within 15 tiles of a relic.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object RELIC {
  number_of_objects 5
  set_gaia_object_only
  min_distance_to_players 25
  temp_min_distance_group_placement 40
  actor_area 85
  actor_area_radius 15
}
create_object BOAR {
  number_of_objects 12
  set_gaia_object_only
  min_distance_to_players 30
  avoid_actor_area 85
}
```

Each relic carries an area of 15 tiles, and `avoid_actor_area` keeps out of all that bear the number 85. So the relics must be placed first.

---

### 91

> **They ask:** Four sheep together per player, 10 to 14 tiles from the town, at least 3 tiles from any cliff, 3 tiles clear of the woods. how do I write that

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object SHEEP {
  number_of_objects 4
  set_loose_grouping
  group_placement_radius 4
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 14
  avoid_cliff_zone 3
  avoid_forest_zone 3
}
```

For cliffs take at least 2, since they are broader than one tile.

---

### 92

> **They ask:** The crossing has holes, units can't get over.
> ```rms
> <CONNECTION_GENERATION>
> create_connect_all_lands {
>   replace_terrain WATER SHALLOW
>   terrain_size WATER 2 4
> }
> ```

**Vitruvius:** The variation is greater than the radius: 2 - 4 is below zero, and there nothing is replaced. Turn the two round.

```rms
<CONNECTION_GENERATION>
create_connect_all_lands {
  replace_terrain WATER SHALLOW
  terrain_size WATER 4 2
}
```

---

### 93

> **They ask:** I have number_of_clumps 15 and number_of_tiles 900 with set_scale_by_size for my patches of dirt. What does a Huge map get?

**Vitruvius:** 15 of them, as written, and each larger: 900 × 5.8 = 5,220 tiles, divided by 15, is about 348 each.

---

### 94

> **They ask:** How wide is a path with terrain_size GRASS 0 0?

**Vitruvius:** 1 tile.

---

### 95

> **They ask:** what does require_path do

**Vitruvius:** `require_path 1` asks for a mostly straight way from the town to the object, and without a number, or with 0, for any way at all. Greater numbers allow more of a detour.

```rms
<OBJECTS_GENERATION>
create_object BOAR {
  number_of_objects 1
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 16
  max_distance_to_players 22
  require_path 1
}
```

---

### 96

> **They ask:** Does create_elevation 5 always make hills of height 5?

**Vitruvius:** No, 5 is the most. With several clumps each has a height drawn by lot up to it. Only a single hill always tries to reach the full height.

---

### 97

> **They ask:** How many tiles wide is a Medium map, and what is it called in a script?

**Vitruvius:** 168 by 168 tiles, 28,224 in all. The labels are `MEDIUM_MAP`, the old one, and `MAPSIZE_MEDIUM`.

---

### 98

> **They ask:** Put a relic on my map for each player, 28 to 40 tiles out, and 2 wolves within 4 tiles of it.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object RELIC {
  number_of_objects 1
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 28
  max_distance_to_players 40
  actor_area 50
  actor_area_radius 4
}
create_object WOLF {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  actor_area_to_place_in 50
}
```

The first block marks an area with the number 50, the second stays in it. Both must be placed for each player, or they do not find each other.

---

### 99

> **They ask:** Scatter 4 groups of 4 deer over the map: 25 tiles or more from the players, 38 from each other, at least 10 tiles from the edge of the map and not within 3 tiles of a cliff.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object DEER {
  number_of_groups 4
  number_of_objects 4
  set_loose_grouping
  set_gaia_object_only
  min_distance_to_players 25
  temp_min_distance_group_placement 38
  min_distance_to_map_edge 10
  avoid_cliff_zone 3
}
```

`temp_min_distance_group_placement 38` ends with this block, so what comes later is not hindered. For cliffs take at least 2, since they are broader than one tile.

---

### 100

> **They ask:** No relic within 40 tiles of the centre on a Huge map, please.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_actor_area 120 120 900 40
create_object RELIC {
  number_of_objects 5
  set_gaia_object_only
  min_distance_to_players 25
  temp_min_distance_group_placement 30
  avoid_actor_area 900
}
```

The first two numbers are tiles, and the middle of 240 is 120. Another size needs others, so write them with `if` when the map is played on several.

---

### 101

> **They ask:** set_flat_terrain_only does nothing
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DESERT {
>   base_terrain GRASS
>   land_percent 100
>   number_of_clumps 9320
>   set_flat_terrain_only
> }
> ```

**Vitruvius:** `set_flat_terrain_only` takes its distance from `spacing_to_other_terrain_types`, and without one it does nothing.

```rms
<TERRAIN_GENERATION>
create_terrain DESERT {
  base_terrain GRASS
  land_percent 100
  number_of_clumps 9320
  spacing_to_other_terrain_types 2
  set_flat_terrain_only
}
```

---

### 102

> **They ask:** Do my friends need the .xs file that my map uses?

**Vitruvius:** In the lobby it is sent to them by itself, unlike a file of `#include_drs`. But it is not kept in recorded games, so a recording may not play back rightly without it.

---

### 103

> **They ask:** Give every player five berry bushes together, 12 to 20 tiles from the town, only on ground that belongs to the player's own land, 2 tiles from its edge, and at least 6 tiles from the edge of the map.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object FORAGE {
  number_of_objects 5
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 20
  avoid_other_land_zones 2
  min_distance_to_map_edge 6
}
```

`avoid_other_land_zones` holds it on the land; without the word it may lie beyond. In a tight group such distances are asked of its middle, so the outermost may lie a little nearer.

---

### 104

> **They ask:** Can I name a constant my_gold2?

**Vitruvius:** You may; any signs are allowed. But the custom is capitals and underscores, `MY_GOLD_2`, and whoever reads your map will thank you. Take no name that the game already has.

---

### 105

> **They ask:** Cover the SNOW with GRASS_SNOW wherever the height is 3 to 7.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
create_terrain GRASS_SNOW {
  base_terrain SNOW
  land_percent 100
  number_of_clumps 9320
  height_limits 3 7
}
```

Both ends of `height_limits` count. The many clumps are needed, or only one piece is laid.

---

### 106

> **They ask:** I have percent_chance 33, 33 and 33 in one block. Is something always chosen?

**Vitruvius:** Yes. They make 99, and that is enough; the hundredth part is never drawn.

---

### 107

> **They ask:** Whoever loses their last Monastery loses the game.

**Vitruvius:** ```rms
<PLAYER_SETUP>
guard_state MONASTERY AMOUNT_GOLD 0 1
```

The 1 at the end means defeat when it is gone. Each player must start with one, or is beaten at once. A script can have only one `guard_state`.

---

### 108

> **They ask:** When do I use layer_to_place_on instead of terrain_to_place_on?

**Vitruvius:** For ground that you painted on with `terrain_mask 1` or `base_layer`: that is a layer. With `terrain_mask 2` the new terrain is the true ground, and `terrain_to_place_on` finds it.

---

### 109

> **They ask:** Is there gold in the water in DE?

**Vitruvius:** Two kinds. `OYSTERS` are gathered by villagers and fishing ships, and the Whale, object 2625, holds 1,000 gold for fishing ships. The Whale has no ready name, so write `#const WHALE_GOLD 2625` first.

---

### 110

> **They ask:** How do I get straight cliffs?

**Vitruvius:** `cliff_curliness 5`. It is the chance that the cliff turns at each piece. 36 is usual; near 0 it runs straight, and at 50 and more it winds.

---

### 111

> **They ask:** Can I comment out a part that already has comments in it?

**Vitruvius:** Yes. Comments can stand inside each other, and the inner end does not close the outer. Your editor may colour it wrongly; the game reads it rightly.

---

### 112

> **They ask:** Four stone mines in one pile per player, 15 to 19 tiles from the town, measured in a circle, at least 8 tiles from the edge of the map, not within 4 tiles of a cliff. how do I write that

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object STONE {
  number_of_objects 4
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 15
  max_distance_to_players 19
  set_circular_placement
  min_distance_to_map_edge 8
  avoid_cliff_zone 4
}
```

For cliffs take at least 2, since they are broader than one tile. `set_circular_placement` makes the distances a circle; otherwise they are a square. In a tight group such distances are asked of its middle, so the outermost may lie a little nearer.

---

### 113

> **They ask:** All my lakes end up in the middle of the map on top of each other

**Vitruvius:** They find no room, and a land without room is put in the centre. Either `base_size` is too large, or `min_placement_distance` or `other_zone_avoidance_distance` asks for more space than the map has. Make them smaller, or give each lake its own `land_position`.

---

### 114

> **They ask:** I am adding behavior_version 1 to an old map. The land has base_size 7 and number_of_tiles 500. What must I write to keep its size?

**Vitruvius:** `number_of_tiles 725`. The base of 15 by 15 is 225 tiles, which used to come on top and is now included. 500 + 225 = 725.

---

### 115

> **They ask:** How many forests do I get on Large with number_of_clumps 12 and number_of_tiles 1800, scaled by groups?

**Vitruvius:** About 57, of some 150 tiles each. Large is 4.8 times the measure of 100 by 100, and for terrains `set_scale_by_groups` multiplies both the number and the tiles: 12 × 4.8 = 57.6, and 1,800 × 4.8 = 8,640 tiles in all.

---

### 116

> **They ask:** What does terrain_size WATER 5 1 do to the width?

**Vitruvius:** For every tile of the way the radius is drawn between 4 and 6, so the width goes from 9 to 13 tiles. It looks natural.

---

### 117

> **They ask:** Does override_map_size change the wonder timer?

**Vitruvius:** No. The timer follows only the size chosen in the lobby. Some use this on purpose: eight players choose Tiny, the script enlarges the map, and the Wonder stands for a shorter time.

---

### 118

> **They ask:** What does terrain_size WATER 4 2 do to the width?

**Vitruvius:** For every tile of the way the radius is drawn between 2 and 6, so the width goes from 5 to 13 tiles. It looks natural.

---

### 119

> **They ask:** The game crashes when this map is made.
> ```rms
> <LAND_GENERATION>
> create_land {
>   terrain_type WATER
>   land_percent 2
>   land_position 100 50
>   land_id 4
> }
>
> <OBJECTS_GENERATION>
> create_object SALMON {
>   number_of_objects 3
>   set_gaia_object_only
>   place_on_specific_land_id 4
> }
> ```

**Vitruvius:** `land_position 100 50` lies at or beyond the edge. With objects placed on that land by its number, this brings the game down. Move it inside:

```rms
<LAND_GENERATION>
create_land {
  terrain_type WATER
  land_percent 2
  land_position 95 50
  land_id 4
}

<OBJECTS_GENERATION>
create_object SALMON {
  number_of_objects 3
  set_gaia_object_only
  place_on_specific_land_id 4
}
```

---

### 120

> **They ask:** Is there an invisible object for placing things in DE?

**Vitruvius:** Several, made for this. 1543 may stand on any ground, 1544 on land, 1545 on land and beaches, 1546 on beaches, shallows and water, 1547 on water. They stand in the middle of a tile. Give one a name with `#const` and put the real thing on it with `second_object`.

---

### 121

> **They ask:** find_closest with min_distance_to_players gives predictable spots

**Vitruvius:** `find_closest` measures in a circle, but `min_distance_to_players` in a square, and the nearest points of a square are the middles of its sides. Add `set_circular_placement` and `enable_tile_shuffling`, and they can lie in any direction.

---

### 122

> **They ask:** Six berry bushes together per player, 11 to 19 tiles from the town, not within 2 tiles of a cliff, on the side towards the middle of the map. how do I write that

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object FORAGE {
  number_of_objects 6
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 11
  max_distance_to_players 19
  avoid_cliff_zone 2
  find_closest_to_map_center
}
```

For cliffs take at least 2, since they are broader than one tile. Of all allowed tiles `find_closest_to_map_center` takes the one nearest to the middle. In a tight group such distances are asked of its middle, so the outermost may lie a little nearer.

---

### 123

> **They ask:** create_connect_teams_lands makes no roads in the scenario editor

**Vitruvius:** There everyone is alone, and a team of one has nobody to reach. Set the teams in the diplomacy tab, then generate again.

---

### 124

> **They ask:** I am adding behavior_version 1 to an old map. The land has base_size 3 and number_of_tiles 100. What must I write to keep its size?

**Vitruvius:** `number_of_tiles 149`. The base of 7 by 7 is 49 tiles, which used to come on top and is now included. 100 + 49 = 149.

---

### 125

> **They ask:** Five stone mines in one pile per player, 16 to 20 tiles from the town, measured in a circle, only on ground that belongs to the player's own land, 4 tiles from its edge, at least 4 tiles from any cliff. how do I write that

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object STONE {
  number_of_objects 5
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 16
  max_distance_to_players 20
  set_circular_placement
  avoid_other_land_zones 4
  avoid_cliff_zone 4
}
```

`avoid_other_land_zones` holds it on the land; without the word it may lie beyond. For cliffs take at least 2, since they are broader than one tile. In a tight group such distances are asked of its middle, so the outermost may lie a little nearer.

---

### 126

> **They ask:** How do I give +5 HP to every villager in a map script?

**Vitruvius:** Villagers are many objects under one name: men, women, and one for each trade. `VILLAGER_CLASS` means them all. For five more hitpoints:

```rms
<PLAYER_SETUP>
effect_amount ADD_ATTRIBUTE VILLAGER_CLASS ATTR_HITPOINTS 5
```

---

### 127

> **They ask:** The crossing has holes, units can't get over.
> ```rms
> <CONNECTION_GENERATION>
> create_connect_all_lands {
>   replace_terrain WATER SHALLOW
>   terrain_size WATER 1 3
> }
> ```

**Vitruvius:** The variation is greater than the radius: 1 - 3 is below zero, and there nothing is replaced. Turn the two round.

```rms
<CONNECTION_GENERATION>
create_connect_all_lands {
  replace_terrain WATER SHALLOW
  terrain_size WATER 3 1
}
```

---

### 128

> **They ask:** Can hills appear under my town center?

**Vitruvius:** Hills keep about 9 tiles from the centre of each player's land, without your asking. Beyond that they come as close as they like. For a wider flat town, give the player's land another terrain and make your hills only on the ground outside.

---

### 129

> **They ask:** Give every player one boar, 20 to 28 tiles from the town, not within 3 tiles of a cliff, and only on ground that belongs to the player's own land, 3 tiles from its edge.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object BOAR {
  number_of_objects 1
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 20
  max_distance_to_players 28
  avoid_cliff_zone 3
  avoid_other_land_zones 3
}
```

For cliffs take at least 2, since they are broader than one tile. `avoid_other_land_zones` holds it on the land; without the word it may lie beyond.

---

### 130

> **They ask:** Should default_terrain_replacement come before or after replace_terrain?

**Vitruvius:** Before. It replaces everything and overrules the `replace_terrain` lines above it, while those below it still hold:

```rms
<CONNECTION_GENERATION>
create_connect_all_players_land {
  default_terrain_replacement ROAD
  replace_terrain WATER SHALLOW
}
```

---

### 131

> **They ask:** Scatter 6 groups of 3 stone, counted for a map of 100 by 100, over the map, more of them on larger maps: 40 tiles or more from the players, 38 from each other, at least 8 tiles from the edge of the map and not within 3 tiles of a cliff.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object STONE {
  number_of_groups 6
  number_of_objects 3
  set_tight_grouping
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_to_players 40
  temp_min_distance_group_placement 38
  min_distance_to_map_edge 8
  avoid_cliff_zone 3
}
```

`temp_min_distance_group_placement 38` ends with this block, so what comes later is not hindered. For cliffs take at least 2, since they are broader than one tile. `set_scaling_to_map_size` multiplies the groups, not what is in each.

---

### 132

> **They ask:** base_size 12: how big is the square?

**Vitruvius:** 25 by 25, so 625 tiles: 12 to each side of the middle tile, and the middle itself.

---

### 133

> **They ask:** I want ragged edges where my land meets its border, how

**Vitruvius:** It says how strictly a land obeys its borders. 100 gives a straight edge, 20 is usual, 2 a torn one, and at 0 the land ignores its borders altogether.

---

### 134

> **They ask:** Does the first create_land get more room than the later ones?

**Vitruvius:** Not by being first. The square bases are laid in order, and then all lands grow at the same time, until each has its size or meets a border or a neighbour. Order matters only for the bases: where two overlap, the later one is seen.

---

### 135

> **They ask:** There are no walls at all.
> ```rms
> <OBJECTS_GENERATION>
> create_object TOWN_CENTER {
>   set_place_for_every_player
>   max_distance_to_players 0
> }
> create_object WALL {
>   set_place_for_every_player
>   min_distance_to_players 15
> }
> ```

**Vitruvius:** Walls need both distances. Set them equal and the wall stands in a square of 15, with its gates.

```rms
<OBJECTS_GENERATION>
create_object TOWN_CENTER {
  set_place_for_every_player
  max_distance_to_players 0
}
create_object WALL {
  set_place_for_every_player
  min_distance_to_players 15
  max_distance_to_players 15
}
```

---

### 136

> **They ask:** What does terrain_cost 0 mean?

**Vitruvius:** It means forbidden, not free. 1 is the cheapest. If a land can be reached only through forbidden ground, it gets no road at all.

---

### 137

> **They ask:** What does `(6 * 5 + 1)` give in a map script?

**Vitruvius:** 31. The game goes from left to right: 6 * 5 is 30, and then + 1 makes 31. Here school would say the same.

---

### 138

> **They ask:** I have percent_chance 10, 15 and 40 in one block. Is something always chosen?

**Vitruvius:** No. They make 65, so in about 35 games of a hundred nothing is chosen. Raise them to 99 or 100, or write an `else` for the case where no flag was raised.

---

### 139

> **They ask:** I use number_of_clumps 12 and number_of_tiles 1800 with set_scale_by_groups in create_elevation on Large. What comes out?

**Vitruvius:** About 57 hills, but still only 1,800 tiles for all of them, so about 32 for each. For hills `set_scale_by_groups` raises the number and not the tiles. With `set_scale_by_size` it would be 12 hills on 8,640 tiles.

---

### 140

> **They ask:** Can land_position 100 50 crash the game?

**Vitruvius:** It can. Outside the map the game crashes if a connection must reach that land, if the land belongs to a player, or if you place objects on it by its number. Zetnus puts the danger at 100 for X and already at 99 for Y, so stay between 1 and 98.

---

### 141

> **They ask:** rnd(3, 7) does nothing, whats wrong

**Vitruvius:** With `rnd(3,7)`, and not one space inside it. Both ends are possible, so this gives 3, 4, 5, 6 or 7.

```rms
<OBJECTS_GENERATION>
create_object RELIC {
  number_of_objects rnd(3,7)
  set_gaia_object_only
  min_distance_to_players 25
}
```

---

### 142

> **They ask:** Scatter 6 groups of 2 wolves over the map: 35 tiles or more from the players, 38 from each other, 4 tiles clear of the woods.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object WOLF {
  number_of_groups 6
  number_of_objects 2
  set_loose_grouping
  set_gaia_object_only
  min_distance_to_players 35
  temp_min_distance_group_placement 38
  avoid_forest_zone 4
}
```

`temp_min_distance_group_placement 38` ends with this block, so what comes later is not hindered.

---

### 143

> **They ask:** My two player golds always sit at right angles to each other

**Vitruvius:** `find_closest` measures in a circle, but `min_distance_to_players` in a square, and the nearest points of a square are the middles of its sides. Add `set_circular_placement` and `enable_tile_shuffling`, and they can lie in any direction.

---

### 144

> **They ask:** Where is the middle of a Medium map in tiles?

**Vitruvius:** At 84 84, for the map is 168 tiles wide. In hundredths, as `land_position` wants it, the middle is 50 50 on every map.

---

### 145

> **They ask:** My towns are full of trees at the start.
> ```rms
> <TERRAIN_GENERATION>
> create_terrain PINE_FOREST {
>   base_terrain GRASS
>   land_percent 14
>   number_of_clumps 24
> }
> ```

**Vitruvius:** Nothing keeps the trees away from the players. `set_avoid_player_start_areas` does; the number is the distance in tiles and is read by Definitive Edition only.

```rms
<TERRAIN_GENERATION>
create_terrain PINE_FOREST {
  base_terrain GRASS
  land_percent 14
  number_of_clumps 24
  set_avoid_player_start_areas 15
}
```

---

### 146

> **They ask:** On a Large map, which tile is land_position 80 50?

**Vitruvius:** About tile 176 110: 80% and 50% of 220.

---

### 147

> **They ask:** Does a road cut my land in two for resource placement?

**Vitruvius:** No. Nothing is placed on the road, but beyond it goes on. Water and the like do divide.

---

### 148

> **They ask:** What does `(100 / 4 - 5)` give in a map script?

**Vitruvius:** 20. The game goes from left to right: 100 / 4 is 25, and then - 5 makes 20. Here school would say the same.

---

### 149

> **They ask:** one huge forest instead of several
> ```rms
> <TERRAIN_GENERATION>
> create_terrain FOREST {
>   base_terrain GRASS
>   land_percent 20
>   spacing_to_other_terrain_types 3
> }
> ```

**Vitruvius:** Without `number_of_clumps` there is only one clump, and it takes all the tiles. Divide them:

```rms
<TERRAIN_GENERATION>
create_terrain FOREST {
  base_terrain GRASS
  land_percent 20
  number_of_clumps 30
  spacing_to_other_terrain_types 3
}
```

---

### 150

> **They ask:** Put a relic on my map for each player, 28 to 40 tiles out, and 1 boar within 5 tiles of it.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object RELIC {
  number_of_objects 1
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 28
  max_distance_to_players 40
  actor_area 85
  actor_area_radius 5
}
create_object BOAR {
  number_of_objects 1
  set_gaia_object_only
  set_place_for_every_player
  actor_area_to_place_in 85
}
```

The first block marks an area with the number 85, the second stays in it. Both must be placed for each player, or they do not find each other.

---

### 151

> **They ask:** How wide is a path with terrain_size GRASS 2 0?

**Vitruvius:** 5 tiles: the tile that the path runs over, and 2 on each side.

---

### 152

> **They ask:** the land ignores my land_position
> ```rms
> <LAND_GENERATION>
> create_land {
>   terrain_type DIRT
>   land_percent 5
>   land_position 50 20
>   assign_to_player 3
> }
> ```

**Vitruvius:** A player's land goes to the circle unless you write `direct_placement`. Then your position counts, and each of the other players needs such a land too.

```rms
<PLAYER_SETUP>
direct_placement

<LAND_GENERATION>
create_land {
  terrain_type DIRT
  land_percent 5
  land_position 50 20
  assign_to_player 3
}
```

---

### 153

> **They ask:** Everyone should have an island of their own, but all are on one.
> ```rms
> <LAND_GENERATION>
> base_terrain WATER
> create_player_lands {
>   terrain_type GRASS
>   land_percent 50
>   zone 1
>   other_zone_avoidance_distance 8
> }
> ```

**Vitruvius:** `zone 1` puts all players into one zone, and lands of one zone grow together. Leave the line out, and each has a zone of its own.

```rms
<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  terrain_type GRASS
  land_percent 50
  other_zone_avoidance_distance 8
}
```

---

### 154

> **They ask:** Give every player five berry bushes together, 10 to 16 tiles from the town, measured in a circle, not within 4 tiles of a cliff, and only on ground that belongs to the player's own land, 4 tiles from its edge.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object FORAGE {
  number_of_objects 5
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 16
  set_circular_placement
  avoid_cliff_zone 4
  avoid_other_land_zones 4
}
```

For cliffs take at least 2, since they are broader than one tile. `avoid_other_land_zones` holds it on the land; without the word it may lie beyond. `set_circular_placement` makes the distances a circle; otherwise they are a square. In a tight group such distances are asked of its middle, so the outermost may lie a little nearer.

---

### 155

> **They ask:** What must I multiply by when something scales with the map on Tiny?

**Vitruvius:** By about 1.4. The measure is a map of 100 by 100, which has 10,000 tiles, and Tiny has 14,400.

---

### 156

> **They ask:** How far does set_avoid_player_start_areas keep forests away?

**Vitruvius:** 13 tiles from the centre of each player's land, if you write no number. In Definitive Edition you may give your own, such as `set_avoid_player_start_areas 18`. Without the word, forests may grow right under the Town Center.

---

### 157

> **They ask:** I have number_of_clumps 12 and number_of_tiles 1800 with set_scale_by_size for my forests. What does a Large map get?

**Vitruvius:** 12 of them, as written, and each larger: 1,800 × 4.8 = 8,640 tiles, divided by 12, is about 720 each.

---

### 158

> **They ask:** One relic per player, 28 to 32 tiles from the town, measured in a circle, only on ground that belongs to the player's own land, 2 tiles from its edge, at least 6 tiles from the edge of the map. how do I write that

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object RELIC {
  number_of_objects 1
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 28
  max_distance_to_players 32
  set_circular_placement
  avoid_other_land_zones 2
  min_distance_to_map_edge 6
}
```

`avoid_other_land_zones` holds it on the land; without the word it may lie beyond.

---

### 159

> **They ask:** What must I multiply by when something scales with the map on Incredible?

**Vitruvius:** By about 13.0. The measure is a map of 100 by 100, which has 10,000 tiles, and Incredible has 129,600.

---

[Next page](guide_v1_02.md)
