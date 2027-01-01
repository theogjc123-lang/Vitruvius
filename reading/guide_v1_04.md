# From the book of Zetnus: laws, sums, mendings and wishes, page 4 of 6

### 480

> **They ask:** I use number_of_clumps 10 and number_of_tiles 1500 with set_scale_by_groups in create_elevation on Normal. What comes out?

**Vitruvius:** About 40 hills, but still only 1,500 tiles for all of them, so about 38 for each. For hills `set_scale_by_groups` raises the number and not the tiles. With `set_scale_by_size` it would be 10 hills on 6,000 tiles.

---

### 481

> **They ask:** How many tiles does a land with base_size 10 start with?

**Vitruvius:** 21 by 21, so 441 tiles: 10 to each side of the middle tile, and the middle itself.

---

### 482

> **They ask:** I want 6 groups of 2 wolves, counted for a map of 100 by 100, more of them on larger maps. Nobody owns them. At least 35 tiles from every town and 26 tiles apart, 3 tiles clear of the woods and at least 5 tiles from the edge of the map.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object WOLF {
  number_of_groups 6
  number_of_objects 2
  set_loose_grouping
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_to_players 35
  temp_min_distance_group_placement 26
  avoid_forest_zone 3
  min_distance_to_map_edge 5
}
```

`temp_min_distance_group_placement 26` ends with this block, so what comes later is not hindered. `set_scaling_to_map_size` multiplies the groups, not what is in each.

---

### 483

> **They ask:** Can I raise a lake with base_elevation?

**Vitruvius:** Not in Definitive Edition: a land of water stays low. Raise a land of grass, and lay the lake on it afterwards with `create_terrain`.

---

### 484

> **They ask:** How many lakes do I get on Small with number_of_clumps 4 and number_of_tiles 400, scaled by groups?

**Vitruvius:** About 8, of some 100 tiles each. Small is 2.1 times the measure of 100 by 100, and for terrains `set_scale_by_groups` multiplies both the number and the tiles: 4 × 2.1 = 8.4, and 400 × 2.1 = 840 tiles in all.

---

### 485

> **They ask:** Give every player one boar, 17 to 21 tiles from the town, measured in a circle, never locked in behind trees, and at least 8 tiles from the edge of the map.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object BOAR {
  number_of_objects 1
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 17
  max_distance_to_players 21
  set_circular_placement
  require_path 1
  min_distance_to_map_edge 8
}
```

`require_path 1` asks for a mostly straight way from the town. `set_circular_placement` makes the distances a circle; otherwise they are a square.

---

### 486

> **They ask:** My forest avoids the lake but the later dirt touches it

**Vitruvius:** Spacing binds only the block in which it stands, and looks only at what is there at that moment. Each later terrain needs its own `spacing_to_other_terrain_types`.

---

### 487

> **They ask:** require_path on a walled map removes the outer gold

**Vitruvius:** Walls and gates bar the way in its eyes, so nothing outside them passes the test. Leave it out for everything that lies beyond the walls.

---

### 488

> **They ask:** How do I get hills on both grass and desert?

**Vitruvius:** One `create_elevation` for each ground, for each block takes only one `base_terrain`:

```rms
<ELEVATION_GENERATION>
create_elevation 5 {
  base_terrain GRASS
  number_of_tiles 2000
  number_of_clumps 10
  enable_balanced_elevation
}
create_elevation 5 {
  base_terrain DESERT
  number_of_tiles 2000
  number_of_clumps 10
  enable_balanced_elevation
}
```

Only grounds from `<LAND_GENERATION>` count here. What `create_terrain` lays down does not exist yet.

---

### 489

> **They ask:** How large does a land become with base_size 12 and number_of_tiles 250?

**Vitruvius:** 875 tiles: the base of 625 and 250 more. With `behavior_version 1` the base is counted in, and the land has 625, since it cannot be smaller than its base.

---

### 490

> **They ask:** my neutral lands stack in the center

**Vitruvius:** They find no room, and a land without room is put in the centre. Either `base_size` is too large, or `min_placement_distance` or `other_zone_avoidance_distance` asks for more space than the map has. Make them smaller, or give each lake its own `land_position`.

---

### 491

> **They ask:** Do I need object 1639 for King of the Hill?

**Vitruvius:** No longer. The monument itself pays its owner now. Object 1639 was a help for the time before, and you may strike it from old maps.

---

### 492

> **They ask:** Why does the game never show an error when my map script has a typo?

**Vitruvius:** Because its reader forgives everything. What it does not understand, or cannot place, it passes over in silence and goes on. So a missing forest is often a misspelt word. Test after every few lines, and you will know which line was at fault.

---

### 493

> **They ask:** I subscribed to a map on the website but don't have it

**Vitruvius:** The website only notes your wish. Open the mods within the game and subscribe there, and it is loaded.

---

### 494

> **They ask:** Where on my screen is land_position 80 20?

**Vitruvius:** In the north, at the top. 0 0 is the west corner, 99 0 north, 99 99 east, 0 99 south.

---

### 495

> **They ask:** min_distance_to_players 20: how far away can the object really be at the corner of that square?

**Vitruvius:** About 28 tiles. The distance is a square, and its corners lie farther out than its sides. With `set_circular_placement` it is 20 in every direction.

---

### 496

> **They ask:** Where is the middle of a Normal map in tiles?

**Vitruvius:** At 100 100, for the map is 200 tiles wide. In hundredths, as `land_position` wants it, the middle is 50 50 on every map.

---

### 497

> **They ask:** Put a relic on my map for each player, 28 to 40 tiles out, and 4 deer within 6 tiles of it.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object RELIC {
  number_of_objects 1
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 28
  max_distance_to_players 40
  actor_area 64
  actor_area_radius 6
}
create_object DEER {
  number_of_objects 4
  set_gaia_object_only
  set_place_for_every_player
  actor_area_to_place_in 64
}
```

The first block marks an area with the number 64, the second stays in it. Both must be placed for each player, or they do not find each other.

---

### 498

> **They ask:** Can every player start with two towns?

**Vitruvius:** Yes: write `create_player_lands` twice, and each player has two lands. Every object with `set_place_for_every_player` is then placed on both. What must exist once, such as a King, needs `generate_for_first_land_only`.

---

### 499

> **They ask:** One boar per player, 20 to 28 tiles from the town, measured in a circle, only on ground that belongs to the player's own land, 2 tiles from its edge, not within 2 tiles of a cliff. how do I write that

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object BOAR {
  number_of_objects 1
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 20
  max_distance_to_players 28
  set_circular_placement
  avoid_other_land_zones 2
  avoid_cliff_zone 2
}
```

`avoid_other_land_zones` holds it on the land; without the word it may lie beyond. For cliffs take at least 2, since they are broader than one tile.

---

### 500

> **They ask:** How many tiles wide is a Massive map, and what is it called in a script?

**Vitruvius:** 276 by 276 tiles, 76,176 in all. Its only label is `MAPSIZE_MASSIVE`, and it appears in the lobby only with the launch option MORE_MAP_SIZES.

---

### 501

> **They ask:** I want 4 relics, counted for a map of 100 by 100, more of them on larger maps. Nobody owns them. At least 40 tiles from every town and 32 tiles apart, not within 2 tiles of a cliff and at least 10 tiles from the edge of the map.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object RELIC {
  number_of_objects 4
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_to_players 40
  temp_min_distance_group_placement 32
  avoid_cliff_zone 2
  min_distance_to_map_edge 10
}
```

`temp_min_distance_group_placement 32` ends with this block, so what comes later is not hindered. For cliffs take at least 2, since they are broader than one tile. `set_scaling_to_map_size` multiplies the relics.

---

### 502

> **They ask:** Scatter 4 groups of 3 stone, counted for a map of 100 by 100, over the map, more of them on larger maps: 35 tiles or more from the players, 26 from each other, at least 10 tiles from the edge of the map.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object STONE {
  number_of_groups 4
  number_of_objects 3
  set_tight_grouping
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_to_players 35
  temp_min_distance_group_placement 26
  min_distance_to_map_edge 10
}
```

`temp_min_distance_group_placement 26` ends with this block, so what comes later is not hindered. `set_scaling_to_map_size` multiplies the groups, not what is in each.

---

### 503

> **They ask:** Three deer together per player, 17 to 23 tiles from the town, measured in a circle, at least 2 tiles from any tree, only on ground that belongs to the player's own land, 2 tiles from its edge. how do I write that

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object DEER {
  number_of_objects 3
  set_loose_grouping
  group_placement_radius 4
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 17
  max_distance_to_players 23
  set_circular_placement
  avoid_forest_zone 2
  avoid_other_land_zones 2
}
```

`avoid_other_land_zones` holds it on the land; without the word it may lie beyond.

---

### 504

> **They ask:** what is special about the number 9320

**Vitruvius:** It means "as many as fit". It is the largest number that can still be scaled to the greatest map size without breaking. The true count is then held down by something else, usually `temp_min_distance_group_placement`.

---

### 505

> **They ask:** I need a block: five berry bushes together for each player, 10 to 18 tiles from the town. They should lie only on ground that belongs to the player's own land, 3 tiles from its edge and at least 3 tiles from any cliff.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object FORAGE {
  number_of_objects 5
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 18
  avoid_other_land_zones 3
  avoid_cliff_zone 3
}
```

`avoid_other_land_zones` holds it on the land; without the word it may lie beyond. For cliffs take at least 2, since they are broader than one tile. In a tight group such distances are asked of its middle, so the outermost may lie a little nearer.

---

### 506

> **They ask:** No FORAGE next to any player.
> ```rms
> <OBJECTS_GENERATION>
> create_object FORAGE {
>   number_of_objects 6
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 12
>   set_tight_grouping
> }
> ```

**Vitruvius:** FORAGE cannot belong to a player. Say that it is Gaia's, and each player receives theirs.

```rms
<OBJECTS_GENERATION>
create_object FORAGE {
  number_of_objects 6
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 12
  set_tight_grouping
}
```

---

### 507

> **They ask:** Give every player four sheep together, 9 to 13 tiles from the town, measured in a circle, not within 4 tiles of a cliff, and with an open way to it from the town.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object SHEEP {
  number_of_objects 4
  set_loose_grouping
  group_placement_radius 4
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 13
  set_circular_placement
  avoid_cliff_zone 4
  require_path 1
}
```

For cliffs take at least 2, since they are broader than one tile. `require_path 1` asks for a mostly straight way from the town. `set_circular_placement` makes the distances a circle; otherwise they are a square.

---

### 508

> **They ask:** I am adding behavior_version 1 to an old map. The land has base_size 8 and number_of_tiles 400. What must I write to keep its size?

**Vitruvius:** `number_of_tiles 689`. The base of 17 by 17 is 289 tiles, which used to come on top and is now included. 400 + 289 = 689.

---

### 509

> **They ask:** What happens if I divide by zero in an rms expression?

**Vitruvius:** The game answers 0 and goes on. No crash, and no warning either.

---

### 510

> **They ask:** Which size in the lobby is `LARGE_MAP`?

**Vitruvius:** Normal, 200 tiles on each side. The old labels run one step ahead of the lobby here, so do not trust the sound of the word.

---

### 511

> **They ask:** The FOREST should stay 5 tiles from the water, but it comes as single tiles.
> ```rms
> <TERRAIN_GENERATION>
> create_terrain FOREST {
>   base_terrain GRASS
>   land_percent 18
>   number_of_clumps 30
>   spacing_to_specific_terrain WATER 5
>   spacing_to_specific_terrain FOREST 5
> }
> ```

**Vitruvius:** It is told to avoid itself: each tile of FOREST flees from the one before. Strike that line out.

```rms
<TERRAIN_GENERATION>
create_terrain FOREST {
  base_terrain GRASS
  land_percent 18
  number_of_clumps 30
  spacing_to_specific_terrain WATER 5
}
```

---

### 512

> **They ask:** do i need an if for every player count with direct_placement

**Vitruvius:** The six lands without a player are simply not made, and their ground stays what it was. So you need no `if` for it. But think whether places 1 and 2 are fair to each other when only these two are taken.

---

### 513

> **They ask:** My hills disappeared after I added base_layer to the map

**Vitruvius:** `create_elevation` must name both, the ground and the layer on it:

```rms
<LAND_GENERATION>
base_terrain DIRT3
base_layer SNOW

<ELEVATION_GENERATION>
create_elevation 5 {
  base_terrain DIRT3
  base_layer SNOW
  number_of_tiles 3000
  number_of_clumps 12
  enable_balanced_elevation
}
```

---

### 514

> **They ask:** My connection crosses the forest but the trees are still there

**Vitruvius:** The way passes through everything, but it changes only what you name. Add `replace_terrain FOREST LEAVES`, and the same for each forest of your map.

---

### 515

> **They ask:** I put my terrains above my lands in the file, will the forests be placed first?

**Vitruvius:** Not to the game. It always works in its own order: players, lands, elevation, cliffs, terrains, connections, objects. Write them in that order all the same, so that a reader follows what the game does.

---

### 516

> **They ask:** base_size 3 what does that mean exactly

**Vitruvius:** The square that a land stands on before it grows, measured from its centre. The ordinary 3 is 3 tiles to each side and one in the middle: 7 × 7.

---

### 517

> **They ask:** max_distance_to_players is ignored for my neutral gold

**Vitruvius:** Without `set_place_for_every_player` or `place_on_specific_land_id` it has no meaning, for there is no one land to measure from. The smallest distance does work, and counts for every player.

---

### 518

> **They ask:** Give every player one relic, 26 to 34 tiles from the town, measured in a circle, at least 12 tiles from the edge of the map, and not within 4 tiles of a cliff.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object RELIC {
  number_of_objects 1
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 26
  max_distance_to_players 34
  set_circular_placement
  min_distance_to_map_edge 12
  avoid_cliff_zone 4
}
```

For cliffs take at least 2, since they are broader than one tile. `set_circular_placement` makes the distances a circle; otherwise they are a square.

---

### 519

> **They ask:** set_circular_base doesn't make a circle on my small land

**Vitruvius:** With a `base_size` of 3 or less it stays a square: there are too few tiles to round it. From about 6 the circle can be seen.

---

### 520

> **They ask:** I am adding behavior_version 1 to an old map. The land has base_size 13 and number_of_tiles 900. What must I write to keep its size?

**Vitruvius:** `number_of_tiles 1629`. The base of 27 by 27 is 729 tiles, which used to come on top and is now included. 900 + 729 = 1,629.

---

### 521

> **They ask:** min_number_of_cliffs 4 and max_number_of_cliffs 7: how many do I get?

**Vitruvius:** 4, 5 or 6. The smaller number can be drawn, the larger cannot. If both are the same, you get exactly that many. They do not grow with the map.

---

### 522

> **They ask:** I want to know how large the base of a land is at base_size 5.

**Vitruvius:** 11 by 11, so 121 tiles: 5 to each side of the middle tile, and the middle itself.

---

### 523

> **They ask:** set_flat_terrain_only doesn't keep my terrain off the slopes

**Vitruvius:** It needs a distance beside it: `spacing_to_other_terrain_types 1` or more. That number is then also the distance from every slope.

---

### 524

> **They ask:** What do words like MELCINA and KERICEK mean in the official maps?

**Vitruvius:** Czech, for the one who wrote them is Czech. VODA is water, MELCINA shallows, CESTA a road, KERICEK a berry bush, and MELKARYBA a small fish. The seasons file gives each a fitting terrain or object for spring, winter and so on.

---

### 525

> **They ask:** what is create_object_group

**Vitruvius:** A pool from which each object is drawn by lot. Make it once, then use its name like an object:

```rms
<OBJECTS_GENERATION>
create_object_group HERD_MIX {
  add_object DLC_COW 25
  add_object DLC_COW_B 25
  add_object DLC_COW_C 25
  add_object DLC_COW_D 25
}
create_object HERD_MIX {
  number_of_objects 4
  number_of_groups 10
  set_gaia_object_only
}
```

What is missing to 100 goes to the first.

---

### 526

> **They ask:** A perfectly round place of DIRT in the middle, 19 tiles across.

**Vitruvius:** ```rms
<LAND_GENERATION>
create_land {
  terrain_type DIRT
  land_position 50 50
  base_size 9
  set_circular_base
  number_of_tiles 0
}
```

It does not grow, so only its base is seen: 9 tiles on each side of the middle one.

---

### 527

> **They ask:** How do I get 2 relics per player?

**Vitruvius:** `number_of_objects 2` with `set_scaling_to_player_number`. Two players then have 4 on the map and eight have 16. It does not say where they lie; for a fixed place near each player you need `set_place_for_every_player`.

---

### 528

> **They ask:** No relic within 28 tiles of the centre on a Medium map, please.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_actor_area 84 84 900 28
create_object RELIC {
  number_of_objects 5
  set_gaia_object_only
  min_distance_to_players 25
  temp_min_distance_group_placement 30
  avoid_actor_area 900
}
```

The first two numbers are tiles, and the middle of 168 is 84. Another size needs others, so write them with `if` when the map is played on several.

---

### 529

> **They ask:** A round hill of GRASS2 in the middle, flat on top, 25 tiles across and raised by 2.

**Vitruvius:** ```rms
<LAND_GENERATION>
create_land {
  terrain_type GRASS2
  land_position 50 50
  base_size 12
  set_circular_base
  number_of_tiles 0
  base_elevation 2
  land_conformity 99
}

<ELEVATION_GENERATION>
```

Without `land_conformity 99` the whole square beneath the circle would be raised, by a fault of the game. The empty section must stand, or nothing is raised.

---

### 530

> **They ask:** Where is the middle of a Enormous map in tiles?

**Vitruvius:** At 150 150, for the map is 300 tiles wide. In hundredths, as `land_position` wants it, the middle is 50 50 on every map.

---

### 531

> **They ask:** min_number_of_cliffs 6, max_number_of_cliffs 9. How many cliffs can appear?

**Vitruvius:** 6 to 8. The upper number itself is never drawn. If you want 9 to be possible, write 10.

---

### 532

> **They ask:** min_distance_group_placement or temp_min_distance_group_placement?

**Vitruvius:** `min_distance_group_placement` also binds everything you place afterwards, so keep it small, about 4. `temp_min_distance_group_placement` holds only for its own block, so it may be large: 35 or more scatters relics over the map. They work well together.

---

### 533

> **They ask:** Can I write ((A + 2) * 3)?

**Vitruvius:** No, brackets cannot stand within brackets. Name the first part, then go on with it:

```rms
#const A 5
#const B (A + 2)
#const C (B * 3)
```

Here `(A + 2 * 3)` would even give the same, for the game counts from left to right.

---

### 534

> **They ask:** force_placement does not stack my sheep

**Vitruvius:** It is switched off by `set_loose_grouping`. And it works only for what can share a tile: units, not buildings.

---

### 535

> **They ask:** My starting villagers are always on the left side

**Vitruvius:** Your two distances are equal or nearly so, and then the game leans to the west. Give more room, for example 6 and 9. `enable_tile_shuffling` does not cure this case.

---

### 536

> **They ask:** my walls don't generate at all

**Vitruvius:** Equal distances, and no number of objects:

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

Without `max_distance_to_players` no wall is built. The gates come by themselves.

---

### 537

> **They ask:** What if min_placement_distance is too large?

**Vitruvius:** Then the land finds no place and is put in the centre, on top of whatever is there. If several lands heap up in the middle, this number is the first to lower.

---

### 538

> **They ask:** I use number_of_clumps 15 and number_of_tiles 900 with set_scale_by_groups in create_elevation on Huge. What comes out?

**Vitruvius:** About 87 hills, but still only 900 tiles for all of them, so about 10 for each. For hills `set_scale_by_groups` raises the number and not the tiles. With `set_scale_by_size` it would be 15 hills on 5,220 tiles.

---

### 539

> **They ask:** how do I place deer around a mill

**Vitruvius:** A marked square around an object, with a number. Later objects can be told to stand in it or to keep out.

```rms
<OBJECTS_GENERATION>
create_object MILL {
  set_place_for_every_player
  min_distance_to_players 16
  max_distance_to_players 20
  actor_area 61
  actor_area_radius 7
}
create_object DEER {
  number_of_objects 5
  set_place_for_every_player
  set_gaia_object_only
  actor_area_to_place_in 61
}
```

Without a radius it is three tiles by three.

---

### 540

> **They ask:** I made PINE_FOREST free for my roads with cost 0, and now there are none.
> ```rms
> <CONNECTION_GENERATION>
> create_connect_all_players_land {
>   replace_terrain GRASS ROAD
>   replace_terrain PINE_FOREST LEAVES
>   terrain_cost PINE_FOREST 0
> }
> ```

**Vitruvius:** 0 does not mean free but forbidden. Where every way leads through the forest, no road is built at all. 1 is the cheapest, and a higher number makes the road prefer a detour.

```rms
<CONNECTION_GENERATION>
create_connect_all_players_land {
  replace_terrain GRASS ROAD
  replace_terrain PINE_FOREST LEAVES
  terrain_cost GRASS 1
  terrain_cost PINE_FOREST 7
}
```

---

### 541

> **They ask:** I need a block: five stone mines in one pile for each player, 15 to 19 tiles from the town, measured in a circle. They should lie not within 3 tiles of a cliff and on the safe side, towards the edge of the map.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object STONE {
  number_of_objects 5
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 15
  max_distance_to_players 19
  set_circular_placement
  avoid_cliff_zone 3
  find_closest_to_map_edge
}
```

For cliffs take at least 2, since they are broader than one tile. `find_closest_to_map_edge` draws it away from the enemy. In a tight group such distances are asked of its middle, so the outermost may lie a little nearer.

---

### 542

> **They ask:** 6 players, Normal map, land_percent 48 for the player lands. How big is one player's land?

**Vitruvius:** 8% of the map, about 3,200 tiles. The 48% are shared among the 6, and Normal has 40,000 tiles. Borders and neighbours may leave less.

---

### 543

> **They ask:** Does #undefine work in rms?

**Vitruvius:** No. The word can be found within the game's files, but it does nothing. A flag that is raised stays raised.

---

### 544

> **They ask:** Nobody can build docks on my coast

**Vitruvius:** Look at `beach_terrain`. It sets what lies between your new terrain and the water, and if that is no beach, docks cannot be built there. Name a true beach such as `DLC_BEACH2`, or leave it out for the ordinary `BEACH`.

---

### 545

> **They ask:** How big can an .rms file be?

**Vitruvius:** The game reads large ones. MegaRandom has about 380 KB and Dire Straits about 1,700. Above 1 MB it seems to hang for some seconds, and above about 500 KB the lobby may become slow. So 300 KB is large but sound.

---

### 546

> **They ask:** min_distance_to_players 25: how far away can the object really be at the corner of that square?

**Vitruvius:** About 35 tiles. The distance is a square, and its corners lie farther out than its sides. With `set_circular_placement` it is 25 in every direction.

---

### 547

> **They ask:** Neutral GOLD should lie between 25 and 40 tiles from the towns, but it is everywhere.
> ```rms
> <OBJECTS_GENERATION>
> create_object GOLD {
>   number_of_groups 8
>   number_of_objects 3
>   set_loose_grouping
>   set_gaia_object_only
>   min_distance_to_players 25
>   max_distance_to_players 40
> }
> ```

**Vitruvius:** Without `set_place_for_every_player` the greatest distance has no meaning: there is no one town to measure from. Place it for each player.

```rms
<OBJECTS_GENERATION>
create_object GOLD {
  number_of_groups 8
  number_of_objects 3
  set_loose_grouping
  set_gaia_object_only
  min_distance_to_players 25
  set_place_for_every_player
  max_distance_to_players 40
}
```

---

### 548

> **They ask:** can I make players lose when they lose a certain unit

**Vitruvius:** It ties defeat, a small income, or both to one kind of object. Here whoever loses the King is beaten, in any game mode:

```rms
<PLAYER_SETUP>
guard_state KING AMOUNT_GOLD 0 1
```

Only one `guard_state` may stand in a script.

---

### 549

> **They ask:** Scatter 4 relics over the map: 30 tiles or more from the players, 26 from each other, at least 10 tiles from the edge of the map and not within 4 tiles of a cliff.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object RELIC {
  number_of_objects 4
  set_gaia_object_only
  min_distance_to_players 30
  temp_min_distance_group_placement 26
  min_distance_to_map_edge 10
  avoid_cliff_zone 4
}
```

`temp_min_distance_group_placement 26` ends with this block, so what comes later is not hindered. For cliffs take at least 2, since they are broader than one tile.

---

### 550

> **They ask:** does land_percent in create_player_lands count per player

**Vitruvius:** No, the percentage is shared. With `land_percent 10` eight players have 1.25 each. For a fixed size that does not depend on their number, use `number_of_tiles`: that is given to each.

---

### 551

> **They ask:** Can a player's gold end up on another island?

**Vitruvius:** No. It is placed only where no forbidden ground lies between it and the middle of the land, and for gold, water is such ground. That is also why it is missing when the island is too small.

---

### 552

> **They ask:** I want a lake near the west corner. What position?

**Vitruvius:** `land_position 20 20`, for example:

```rms
<LAND_GENERATION>
create_land {
  terrain_type WATER
  land_percent 4
  land_position 20 20
}
```

---

### 553

> **They ask:** I need a block: four stone mines in one pile for each player, 14 to 18 tiles from the town, measured in a circle. They should lie with an open way to it from the town and on the side towards the middle of the map.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object STONE {
  number_of_objects 4
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 18
  set_circular_placement
  require_path 1
  find_closest_to_map_center
}
```

`require_path 1` asks for a mostly straight way from the town. Of all allowed tiles `find_closest_to_map_center` takes the one nearest to the middle.

---

### 554

> **They ask:** How many tiles wide is a Huge map, and what is it called in a script?

**Vitruvius:** 240 by 240 tiles, 57,600 in all. The labels are `GIGANTIC_MAP`, the old one, and `MAPSIZE_HUGE`.

---

### 555

> **They ask:** I asked for 30 gold with group_placement_radius 1 and only 9 appear

**Vitruvius:** A radius of 1 is three tiles by three, and nine is all it holds. Use 2 for up to 25, or 3 for up to 49.

---

### 556

> **They ask:** Scatter 5 groups of 2 wolves over the map: 35 tiles or more from the players, 20 from each other, at least 5 tiles from the edge of the map.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object WOLF {
  number_of_groups 5
  number_of_objects 2
  set_loose_grouping
  set_gaia_object_only
  min_distance_to_players 35
  temp_min_distance_group_placement 20
  min_distance_to_map_edge 5
}
```

`temp_min_distance_group_placement 20` ends with this block, so what comes later is not hindered.

---

### 557

> **They ask:** Seven gold mines in one pile per player, 13 to 21 tiles from the town, measured in a circle, at least 2 tiles from any cliff, never locked in behind trees. how do I write that

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 13
  max_distance_to_players 21
  set_circular_placement
  avoid_cliff_zone 2
  require_path 1
}
```

For cliffs take at least 2, since they are broader than one tile. `require_path 1` asks for a mostly straight way from the town. In a tight group such distances are asked of its middle, so the outermost may lie a little nearer.

---

### 558

> **They ask:** I need a block: four sheep together for each player, 12 to 18 tiles from the town. They should lie 4 tiles clear of the woods and facing the centre of the map.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object SHEEP {
  number_of_objects 4
  set_loose_grouping
  group_placement_radius 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 18
  avoid_forest_zone 4
  find_closest_to_map_center
}
```

Of all allowed tiles `find_closest_to_map_center` takes the one nearest to the middle.

---

### 559

> **They ask:** Scatter 6 relics over the map: 35 tiles or more from the players, 20 from each other, not within 2 tiles of a cliff.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object RELIC {
  number_of_objects 6
  set_gaia_object_only
  min_distance_to_players 35
  temp_min_distance_group_placement 20
  avoid_cliff_zone 2
}
```

`temp_min_distance_group_placement 20` ends with this block, so what comes later is not hindered. For cliffs take at least 2, since they are broader than one tile.

---

### 560

> **They ask:** What does `(3 * 4 - 2)` give in a map script?

**Vitruvius:** 10. The game goes from left to right: 3 * 4 is 12, and then - 2 makes 10. Here school would say the same.

---

### 561

> **They ask:** How do I place a neutral market to trade with?

**Vitruvius:** Use object 1646, which was made for it: nobody can destroy it, and all can trade there. An ordinary `MARKET` with `set_gaia_unconvertible` cannot be traded with.

```rms
#const NEUTRAL_MARKET 1646

<OBJECTS_GENERATION>
create_object NEUTRAL_MARKET {
  set_gaia_object_only
  number_of_objects 2
  min_distance_to_players 40
  temp_min_distance_group_placement 50
}
```

---

### 562

> **They ask:** How many OAKTREE will a Tiny map have with number_of_objects 30 and set_scaling_to_map_size?

**Vitruvius:** About 42. Without groups the objects themselves are multiplied: 30 × 1.4 = 42. It can be fewer if they do not all find room.

---

### 563

> **They ask:** Give every player six berry bushes together, 12 to 18 tiles from the town, 4 tiles clear of the woods, and at least 12 tiles from the edge of the map.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object FORAGE {
  number_of_objects 6
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 18
  avoid_forest_zone 4
  min_distance_to_map_edge 12
}
```

In a tight group such distances are asked of its middle, so the outermost may lie a little nearer.

---

### 564

> **They ask:** My forests have both scalings, as in the official maps. Is that right?
> ```rms
> <TERRAIN_GENERATION>
> create_terrain FOREST {
>   base_terrain GRASS
>   land_percent 15
>   number_of_clumps 12
>   set_scale_by_size
>   set_scale_by_groups
> }
> ```

**Vitruvius:** Only the last one counts, so the first is idle. For forests `set_scale_by_groups` is the right one: it gives more of them on a larger map.

```rms
<TERRAIN_GENERATION>
create_terrain FOREST {
  base_terrain GRASS
  land_percent 15
  number_of_clumps 12
  set_scale_by_groups
}
```

---

### 565

> **They ask:** terrain_mask on GRASS_SNOW looks wrong

**Vitruvius:** That terrain is already a blend of two pictures and cannot be blended again. The same holds for `DIRT_SNOW`, `DLC_MOORLAND`, `DLC_JUNGLELEAVES`, `DLC_DRYROAD`, `DLC_JUNGLEROAD` and `DLC_ROADGRAVEL`. Take the pure one instead, such as `SNOW` on `GRASS`.

---

### 566

> **They ask:** Does terrain_state work in DE?

**Vitruvius:** No, it stayed in UserPatch. To build on shallows in Definitive Edition one must change the rules of the building itself, with `effect_amount` and `ATTR_TERRAIN_ID`.

---

### 567

> **They ask:** I want a lake near the south corner. What position?

**Vitruvius:** `land_position 20 80`, for example:

```rms
<LAND_GENERATION>
create_land {
  terrain_type WATER
  land_percent 4
  land_position 20 80
}
```

---

### 568

> **They ask:** What are the least and the most objects with number_of_objects 10 and group_variance 2?

**Vitruvius:** 8 and 11. Downwards the whole variation counts; upwards it is one less, so 10 + 2 - 1 = 11.

---

### 569

> **They ask:** The DIRT should stay 5 tiles from the water, but it comes as single tiles.
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DIRT {
>   base_terrain GRASS
>   land_percent 10
>   number_of_clumps 60
>   spacing_to_specific_terrain WATER 5
>   spacing_to_specific_terrain DIRT 5
> }
> ```

**Vitruvius:** It is told to avoid itself: each tile of DIRT flees from the one before. Strike that line out.

```rms
<TERRAIN_GENERATION>
create_terrain DIRT {
  base_terrain GRASS
  land_percent 10
  number_of_clumps 60
  spacing_to_specific_terrain WATER 5
}
```

---

### 570

> **They ask:** How do I mix different cows in one herd?

**Vitruvius:** A pool from which each object is drawn by lot. Make it once, then use its name like an object:

```rms
<OBJECTS_GENERATION>
create_object_group HERD_MIX {
  add_object DLC_COW 25
  add_object DLC_COW_B 25
  add_object DLC_COW_C 25
  add_object DLC_COW_D 25
}
create_object HERD_MIX {
  number_of_objects 4
  number_of_groups 10
  set_gaia_object_only
}
```

What is missing to 100 goes to the first.

---

### 571

> **They ask:** My create_player_lands has land_percent 56. How much does each of 8 players get on a Large map?

**Vitruvius:** 7% of the map, about 3,388 tiles. The 56% are shared among the 8, and Large has 48,400 tiles. Borders and neighbours may leave less.

---

### 572

> **They ask:** One boar per player, 16 to 22 tiles from the town, measured in a circle, not within 2 tiles of a cliff, on the side towards the middle of the map. how do I write that

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object BOAR {
  number_of_objects 1
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 16
  max_distance_to_players 22
  set_circular_placement
  avoid_cliff_zone 2
  find_closest_to_map_center
}
```

For cliffs take at least 2, since they are broader than one tile. Of all allowed tiles `find_closest_to_map_center` takes the one nearest to the middle.

---

### 573

> **They ask:** Why do my hills get smaller on bigger maps with set_scale_by_groups?

**Vitruvius:** For hills it raises only their number. The tiles remain the same and are divided among more hills, so each is smaller. Use `set_scale_by_size` to scale the tiles. If you want both, calculate one of the two yourself.

---

### 574

> **They ask:** I want cliffs to stay at least 12 tiles from water. What number?

**Vitruvius:** `min_terrain_distance 4`. It is counted in pieces of cliff, and each is 3 tiles: 4 × 3 = 12.

---

### 575

> **They ask:** What do the flags of guard_state mean?

**Vitruvius:** The last number is a sum. 1: you lose when you no longer have the object. 2: you receive a trickle of the resource while you have it. 4: turn the condition round, so that it holds while you do not have it. So 3 is defeat and income together, and 6 is an effect for those who lack the object.

---

### 576

> **They ask:** A round hill of DIRT in the middle, flat on top, 19 tiles across and raised by 3.

**Vitruvius:** ```rms
<LAND_GENERATION>
create_land {
  terrain_type DIRT
  land_position 50 50
  base_size 9
  set_circular_base
  number_of_tiles 0
  base_elevation 3
  land_conformity 99
}

<ELEVATION_GENERATION>
```

Without `land_conformity 99` the whole square beneath the circle would be raised, by a fault of the game. The empty section must stand, or nothing is raised.

---

### 577

> **They ask:** Two neutral OUTPOST buildings that pass to whoever has units beside them, as often as it happens. They must not be destroyed.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object OUTPOST {
  number_of_objects 2
  set_gaia_object_only
  make_indestructible
  set_building_capturable
  min_distance_to_players 35
  temp_min_distance_group_placement 40
}
```

Without `set_building_capturable` the first finder would keep it for good. Do not test this with "test map" in the scenario editor: `make_indestructible` crashes it.

---

### 578

> **They ask:** What do effects that begin with GAIA_ do?

**Vitruvius:** They touch only what belongs to nobody: animals, mines, guards of Gaia. Without `GAIA_` an effect is for the players. One warning: if the script also uses `set_gaia_civilization`, such effects fail on things that a player could own.

---

### 579

> **They ask:** Three deer together per player, 17 to 25 tiles from the town, only on ground that belongs to the player's own land, 4 tiles from its edge, with an open way to it from the town. how do I write that

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object DEER {
  number_of_objects 3
  set_loose_grouping
  group_placement_radius 4
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 17
  max_distance_to_players 25
  avoid_other_land_zones 4
  require_path 1
}
```

`avoid_other_land_zones` holds it on the land; without the word it may lie beyond. `require_path 1` asks for a mostly straight way from the town.

---

### 580

> **They ask:** which way do the two numbers of land_position run

**Vitruvius:** The west corner, on the left of your screen. 99 0 is north at the top, 99 99 east on the right, 0 99 south at the bottom. Seen on the screen, the first number leads up and to the right, the second down and to the right.

---

### 581

> **They ask:** Should I place relics or trees first?

**Vitruvius:** Relics. Objects are set in the order of the script, one to a tile, and what finds no room is left out without a word. So: Town Centers, villagers, each player's mines and animals, relics, neutral mines, and last of all trees and ornament.

---

### 582

> **They ask:** How long is a cliff of length 7?

**Vitruvius:** 24 tiles. Length 3 is 12 tiles, and each further piece adds 3. It may be shorter if it runs out of space.

---

### 583

> **They ask:** How do I play on map sizes like 300x300?

**Vitruvius:** Add the word MORE_MAP_SIZES to the launch options of the game. Then Miniature, Giant, Massive, Enormous, Colossal, Incredible and Monstrous can be chosen. In a script they have names of the new kind only, such as `MAPSIZE_ENORMOUS`.

---

### 584

> **They ask:** How many tiles wide is a Tiny map, and what is it called in a script?

**Vitruvius:** 120 by 120 tiles, 14,400 in all. The labels are `TINY_MAP`, the old one, and `MAPSIZE_TINY`.

---

### 585

> **They ask:** I made BAMBOO free for my roads with cost 0, and now there are none.
> ```rms
> <CONNECTION_GENERATION>
> create_connect_all_players_land {
>   replace_terrain GRASS ROAD
>   replace_terrain BAMBOO DIRT2
>   terrain_cost BAMBOO 0
> }
> ```

**Vitruvius:** 0 does not mean free but forbidden. Where every way leads through the forest, no road is built at all. 1 is the cheapest, and a higher number makes the road prefer a detour.

```rms
<CONNECTION_GENERATION>
create_connect_all_players_land {
  replace_terrain GRASS ROAD
  replace_terrain BAMBOO DIRT2
  terrain_cost GRASS 1
  terrain_cost BAMBOO 7
}
```

---

### 586

> **They ask:** Cover the DIRT with DIRT3 wherever the height is 1 to 7.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
create_terrain DIRT3 {
  base_terrain DIRT
  land_percent 100
  number_of_clumps 9320
  height_limits 1 7
}
```

Both ends of `height_limits` count. The many clumps are needed, or only one piece is laid.

---

### 587

> **They ask:** No relic within 24 tiles of the centre on a Small map, please.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_actor_area 72 72 900 24
create_object RELIC {
  number_of_objects 5
  set_gaia_object_only
  min_distance_to_players 25
  temp_min_distance_group_placement 30
  avoid_actor_area 900
}
```

The first two numbers are tiles, and the middle of 144 is 72. Another size needs others, so write them with `if` when the map is played on several.

---

### 588

> **They ask:** No relic within 20 tiles of the centre on a Tiny map, please.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_actor_area 60 60 900 20
create_object RELIC {
  number_of_objects 5
  set_gaia_object_only
  min_distance_to_players 25
  temp_min_distance_group_placement 30
  avoid_actor_area 900
}
```

The first two numbers are tiles, and the middle of 120 is 60. Another size needs others, so write them with `if` when the map is played on several.

---

### 589

> **They ask:** how do i put players closer to the middle

**Vitruvius:** About 40 is what you get without it. 20 brings the players close to the centre, and 50 or more drives them to the edges and corners. A second number gives the variation: 0 is a perfect circle, and about 20 is the ordinary scatter.

---

### 590

> **They ask:** Will (LENGTH * 2) work in the HD edition or UserPatch?

**Vitruvius:** No. Calculating came to Definitive Edition in April 2025, and nothing earlier knows it. There you write out each map size with `if`.

---

### 591

> **They ask:** Why is some player gold further away than other gold at the same distance setting?

**Vitruvius:** Because the distance is a square. At "20 tiles" a corner of it is 28 tiles away. `set_circular_placement` makes it a true circle, and is right for nearly all that belongs to a player, unless he stands within square walls.

---

### 592

> **They ask:** Give every player three deer together, 15 to 21 tiles from the town, measured in a circle, at least 4 tiles from any cliff, and on the safe side, towards the edge of the map.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object DEER {
  number_of_objects 3
  set_loose_grouping
  group_placement_radius 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 15
  max_distance_to_players 21
  set_circular_placement
  avoid_cliff_zone 4
  find_closest_to_map_edge
}
```

For cliffs take at least 2, since they are broader than one tile. `find_closest_to_map_edge` draws it away from the enemy.

---

### 593

> **They ask:** My small script takes forever to load. Why?

**Vitruvius:** The usual culprits are many `actor_area_to_place_in` lines, or connections that are hard to calculate. Take out one half, measure, and you will soon find the guilty one. The very first loading is always slower.

---

### 594

> **They ask:** Where should override_map_size stand?

**Vitruvius:** Before the lands. It may stand anywhere, but lands are laid on the size that holds at that point of the script. It also governs everything that scales afterwards: hills, terrains and objects.

---

### 595

> **They ask:** why isn't my land raised

**Vitruvius:** Without `<ELEVATION_GENERATION>` nothing is raised. The section may be empty, but it must stand there:

```rms
<LAND_GENERATION>
create_land {
  terrain_type DIRT
  land_percent 6
  land_position 50 50
  base_elevation 4
}

<ELEVATION_GENERATION>
```

---

### 596

> **They ask:** How many tiles does a land with base_size 6 start with?

**Vitruvius:** 13 by 13, so 169 tiles: 6 to each side of the middle tile, and the middle itself.

---

### 597

> **They ask:** my map crashes the game when it loads, I use land_position 100 99

**Vitruvius:** It can. Outside the map the game crashes if a connection must reach that land, if the land belongs to a player, or if you place objects on it by its number. Zetnus puts the danger at 100 for X and already at 99 for Y, so stay between 1 and 98.

---

### 598

> **They ask:** walls dont show up
> ```rms
> <OBJECTS_GENERATION>
> create_object TOWN_CENTER {
>   set_place_for_every_player
>   max_distance_to_players 0
> }
> create_object FORTIFIED_WALL {
>   set_place_for_every_player
>   min_distance_to_players 18
> }
> ```

**Vitruvius:** Walls need both distances. Set them equal and the wall stands in a square of 18, with its gates.

```rms
<OBJECTS_GENERATION>
create_object TOWN_CENTER {
  set_place_for_every_player
  max_distance_to_players 0
}
create_object FORTIFIED_WALL {
  set_place_for_every_player
  min_distance_to_players 18
  max_distance_to_players 18
}
```

---

### 599

> **They ask:** How do I connect only player 1 with player 6?

**Vitruvius:** By their zones. Lands of `create_player_lands` have the number of the player less 10, so -9 and -4:

```rms
<CONNECTION_GENERATION>
create_connect_land_zones -9 -4 {
  replace_terrain GRASS ROAD
  replace_terrain WATER SHALLOW
}
```

This is for Definitive Edition, and it holds only if you gave those lands no `zone` yourself.

---

### 600

> **They ask:** Is "Huge" in the lobby the same as HUGE_MAP in a script?

**Vitruvius:** No, and this has caught many. The old names run one step ahead: what the lobby calls Huge, 240 tiles, is `GIGANTIC_MAP`, while `HUGE_MAP` is the lobby's Large, 220 tiles. The newer names are honest: `MAPSIZE_HUGE` is Huge.

---

### 601

> **They ask:** place_on_specific_land_id -11: what is that?

**Vitruvius:** It means no land at all: in Definitive Edition the object falls on a random spot of the map. Anything lower places nothing.

---

### 602

> **They ask:** Scatter 4 groups of 2 wolves, counted for a map of 100 by 100, over the map, more of them on larger maps: 35 tiles or more from the players, 20 from each other, at least 5 tiles from the edge of the map.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object WOLF {
  number_of_groups 4
  number_of_objects 2
  set_loose_grouping
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_to_players 35
  temp_min_distance_group_placement 20
  min_distance_to_map_edge 5
}
```

`temp_min_distance_group_placement 20` ends with this block, so what comes later is not hindered. `set_scaling_to_map_size` multiplies the groups, not what is in each.

---

### 603

> **They ask:** Why are all my hills at the bottom of the map?

**Vitruvius:** The game favours the south when it places hills. In Definitive Edition put `enable_balanced_elevation` into every `create_elevation`. A slight leaning to the south remains even so.

---

### 604

> **They ask:** Where is the middle of a Massive map in tiles?

**Vitruvius:** At 138 138, for the map is 276 tiles wide. In hundredths, as `land_position` wants it, the middle is 50 50 on every map.

---

### 605

> **They ask:** I want a lake near the north corner. What position?

**Vitruvius:** `land_position 80 20`, for example:

```rms
<LAND_GENERATION>
create_land {
  terrain_type WATER
  land_percent 4
  land_position 80 20
}
```

---

### 606

> **They ask:** how do i make the water stormy

**Vitruvius:** Yes. Zetnus's guide first says that you must name them yourself, but its own notes of October 2025 add the names, `WD_DEFAULT` to `WD_TROPICAL`. Storm is `WD_STORMY`, and for a worse one there is `WD_HURRICANE`.

```rms
<PLAYER_SETUP>
water_definition WD_STORMY
```

On an older version, write `#const WD_STORMY 16` above it.

---

### 607

> **They ask:** The gap in the forest is there, but the road inside it is missing in DE.
> ```rms
> <CONNECTION_GENERATION>
> create_connect_all_players_land {
>   replace_terrain FOREST LEAVES
>   terrain_size FOREST 6 0
> }
> create_connect_all_players_land {
>   replace_terrain LEAVES ROAD
>   terrain_size LEAVES 1 0
> }
> ```

**Vitruvius:** In Definitive Edition each connection sees the ground as it was before the first, so the second finds no leaves. `accumulate_connections` lets it build on the first.

```rms
<CONNECTION_GENERATION>
accumulate_connections
create_connect_all_players_land {
  replace_terrain FOREST LEAVES
  terrain_size FOREST 6 0
}
create_connect_all_players_land {
  replace_terrain LEAVES ROAD
  terrain_size LEAVES 1 0
}
```

---

### 608

> **They ask:** DIRT still covers the slopes.
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DIRT {
>   base_terrain GRASS
>   land_percent 100
>   number_of_clumps 9320
>   set_flat_terrain_only
> }
> ```

**Vitruvius:** `set_flat_terrain_only` takes its distance from `spacing_to_other_terrain_types`, and without one it does nothing.

```rms
<TERRAIN_GENERATION>
create_terrain DIRT {
  base_terrain GRASS
  land_percent 100
  number_of_clumps 9320
  spacing_to_other_terrain_types 1
  set_flat_terrain_only
}
```

---

### 609

> **They ask:** Can I use circle_radius with grouped_by_team and two lands per player?

**Vitruvius:** Better not: with `grouped_by_team` and more than one land for each player, `circle_radius` leaves the further lands badly placed. Drop one of the three.

---

### 610

> **They ask:** I want 8 groups of 4 deer. Nobody owns them. At least 40 tiles from every town and 38 tiles apart, at least 3 tiles from any tree and at least 3 tiles from any cliff.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object DEER {
  number_of_groups 8
  number_of_objects 4
  set_loose_grouping
  set_gaia_object_only
  min_distance_to_players 40
  temp_min_distance_group_placement 38
  avoid_forest_zone 3
  avoid_cliff_zone 3
}
```

`temp_min_distance_group_placement 38` ends with this block, so what comes later is not hindered. For cliffs take at least 2, since they are broader than one tile.

---

### 611

> **They ask:** How many tiles wide is a Enormous map, and what is it called in a script?

**Vitruvius:** 300 by 300 tiles, 90,000 in all. Its only label is `MAPSIZE_ENORMOUS`, and it appears in the lobby only with the launch option MORE_MAP_SIZES.

---

### 612

> **They ask:** How can I make a perfectly square land?

**Vitruvius:** Forbid it to grow, and only its base remains:

```rms
<LAND_GENERATION>
create_land {
  terrain_type ICE
  land_position 50 50
  base_size 6
  number_of_tiles 0
}
```

The square is 13 tiles by 13. Add `set_circular_base` and it becomes a circle.

---

### 613

> **They ask:** land_position in create_player_lands has no effect

**Vitruvius:** It is not meant for it: all those lands share one block, so they cannot share one place. For exact places write `direct_placement`, and one `create_land` with `assign_to_player` for each player.

---

### 614

> **They ask:** what happens if i write create_player_lands twice

**Vitruvius:** Yes: write `create_player_lands` twice, and each player has two lands. Every object with `set_place_for_every_player` is then placed on both. What must exist once, such as a King, needs `generate_for_first_land_only`.

---

### 615

> **They ask:** Some of my players have no road

**Vitruvius:** Then the way is barred, and a barred road is not half built but left out. Look for `terrain_cost` with 0: nothing may pass there. Give such ground a high price instead, perhaps 15.

---

### 616

> **They ask:** I place 7 deer but sometimes a player gets only 5

**Vitruvius:** Your group is loose. The game chooses the place without asking whether all find room there, and those who do not are left out. Fewer conditions, a wider `group_placement_radius` or `set_tight_grouping` help.

---

### 617

> **They ask:** My road stops at the FOREST trees and goes on behind them.
> ```rms
> <CONNECTION_GENERATION>
> create_connect_all_players_land {
>   replace_terrain GRASS ROAD
> }
> ```

**Vitruvius:** The way does pass through the forest, but only what you name is changed. Name FOREST too, and the trees give way.

```rms
<CONNECTION_GENERATION>
create_connect_all_players_land {
  replace_terrain GRASS ROAD
  replace_terrain FOREST LEAVES
  terrain_size FOREST 2 0
}
```

---

### 618

> **They ask:** Can I use direct_placement together with grouped_by_team?

**Vitruvius:** Not in Definitive Edition: `direct_placement` switches `grouped_by_team` off. You decide every position yourself, so put the allies side by side with your own `land_position` lines. `assign_to AT_TEAM` chooses by team who receives which land.

---

### 619

> **They ask:** Give every player six berry bushes together, 11 to 16 tiles from the town, measured in a circle, only on ground that belongs to the player's own land, 4 tiles from its edge, and at least 4 tiles from any tree.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object FORAGE {
  number_of_objects 6
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 11
  max_distance_to_players 16
  set_circular_placement
  avoid_other_land_zones 4
  avoid_forest_zone 4
}
```

`avoid_other_land_zones` holds it on the land; without the word it may lie beyond. In a tight group such distances are asked of its middle, so the outermost may lie a little nearer.

---

### 620

> **They ask:** Four deer together per player, 17 to 22 tiles from the town, with an open way to it from the town, not within 3 tiles of a cliff. how do I write that

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object DEER {
  number_of_objects 4
  set_loose_grouping
  group_placement_radius 4
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 17
  max_distance_to_players 22
  require_path 1
  avoid_cliff_zone 3
}
```

`require_path 1` asks for a mostly straight way from the town. For cliffs take at least 2, since they are broader than one tile.

---

### 621

> **They ask:** Can a map script know whether computer players take part?

**Vitruvius:** Yes: `if AI_PLAYERS` is true when there is at least one. It was brought by UserPatch and works in Definitive Edition.

---

### 622

> **They ask:** Four sheep together per player, 12 to 16 tiles from the town, measured in a circle, 3 tiles clear of the woods, only on ground that belongs to the player's own land, 3 tiles from its edge. how do I write that

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object SHEEP {
  number_of_objects 4
  set_loose_grouping
  group_placement_radius 4
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 16
  set_circular_placement
  avoid_forest_zone 3
  avoid_other_land_zones 3
}
```

`avoid_other_land_zones` holds it on the land; without the word it may lie beyond. `set_circular_placement` makes the distances a circle; otherwise they are a square.

---

### 623

> **They ask:** left_border pushes my land from which side

**Vitruvius:** The sides are those of the slanted map: left is the southwest edge, right the northeast, top the northwest, bottom the southeast. Each number is a percentage of the map that the land keeps free from that edge.

---

### 624

> **They ask:** I want 6 relics, counted for a map of 100 by 100, more of them on larger maps. Nobody owns them. At least 30 tiles from every town and 38 tiles apart, at least 4 tiles from any cliff.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object RELIC {
  number_of_objects 6
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_to_players 30
  temp_min_distance_group_placement 38
  avoid_cliff_zone 4
}
```

`temp_min_distance_group_placement 38` ends with this block, so what comes later is not hindered. For cliffs take at least 2, since they are broader than one tile. `set_scaling_to_map_size` multiplies the relics.

---

### 625

> **They ask:** Can I draw one single road from player 1 to the middle?

**Vitruvius:** Not as one road by itself in the old way, for connections come as whole systems: all players, teams, or all lands. In Definitive Edition `create_connect_land_zones` comes near: player 1's land has zone -9. Give the middle a `zone` of its own, and connect these two.

---

### 626

> **They ask:** I changed the house with effect_amount but after Feudal Age it went back

**Vitruvius:** A building has a separate object for each age. `HOUSE` is only the first; the others are `HOUSE_F`, `HOUSE_C` and `HOUSE_I`. Give each its line.

---

### 627

> **They ask:** What can't be tested in the scenario editor?

**Vitruvius:** `resource_delta`, `set_gaia_civilization`, `set_gaia_unconvertible` and much of what `effect_amount` changes. Start a single-player game for these, with all visible. For lands, forests and distances the editor is the quicker way.

---

### 628

> **They ask:** A perfectly round place of GRASS2 in the middle, 25 tiles across.

**Vitruvius:** ```rms
<LAND_GENERATION>
create_land {
  terrain_type GRASS2
  land_position 50 50
  base_size 12
  set_circular_base
  number_of_tiles 0
}
```

It does not grow, so only its base is seen: 12 tiles on each side of the middle one.

---

### 629

> **They ask:** What does set_zone_randomly do?

**Vitruvius:** It draws lots for who shares an island. Lands with the same zone grow together, and here each land receives its zone by chance, so you may stand with an ally, an enemy, or nobody. Archipelago works in this way.

---

### 630

> **They ask:** how many create_land can one map have

**Vitruvius:** In Definitive Edition 100,000 `create_` commands in each section, which you will not reach. Before it the limit was 99, and that is why old maps are so sparing. Commands in a branch that was not chosen do not count.

---

### 631

> **They ask:** I have percent_chance 60 and 40 in one block. Is something always chosen?

**Vitruvius:** Yes. They make 100, and that is enough; the hundredth part is never drawn.

---

### 632

> **They ask:** Is there a bug with top_border?

**Vitruvius:** Yes, for player lands: if `top_border` is larger than the other borders, their placement may go wrong. Zetnus's advice is never to use it alone, but always with another border beside it.

---

### 633

> **They ask:** How do I make an outpost that changes hands?

**Vitruvius:** `set_building_capturable`: the building always goes to the one who last has units beside it.

```rms
<OBJECTS_GENERATION>
create_object OUTPOST {
  set_gaia_object_only
  make_indestructible
  set_building_capturable
}
```

Without `make_indestructible` it can be razed. Do not combine it with `set_gaia_unconvertible`; they exclude each other.

---

### 634

> **They ask:** Can I count up a #const like a variable?

**Vitruvius:** No, a name keeps its first value. Make a new one from it: `#const NEXT (FIRST + 1)`.

---

[Next page](guide_v1_05.md)
