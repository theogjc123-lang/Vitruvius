# From the book of Zetnus: laws, sums, mendings and wishes, page 5 of 6

### 635

> **They ask:** I need a block: seven gold mines in one pile for each player, 12 to 20 tiles from the town, measured in a circle. They should lie with an open way to it from the town and behind the town, seen from the middle.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 20
  set_circular_placement
  require_path 1
  find_closest_to_map_edge
}
```

`require_path 1` asks for a mostly straight way from the town. `find_closest_to_map_edge` draws it away from the enemy.

---

### 636

> **They ask:** I wrote number_of_objects twice in the same block. Which one counts?

**Vitruvius:** The last one. The same is true of two that exclude each other, such as `set_tight_grouping` and `set_loose_grouping`.

---

### 637

> **They ask:** Scatter 8 groups of 3 stone over the map: 35 tiles or more from the players, 32 from each other, 3 tiles clear of the woods.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object STONE {
  number_of_groups 8
  number_of_objects 3
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 35
  temp_min_distance_group_placement 32
  avoid_forest_zone 3
}
```

`temp_min_distance_group_placement 32` ends with this block, so what comes later is not hindered.

---

### 638

> **They ask:** what happens when two attributes contradict each other

**Vitruvius:** The last one. The same is true of two that exclude each other, such as `set_tight_grouping` and `set_loose_grouping`.

---

### 639

> **They ask:** effect_amount SET_TECH_COST LOOM does nothing

**Vitruvius:** The game gives no technology a name in map scripts. Name it yourself first; Loom is 22:

```rms
#const RI_LOOM 22

<PLAYER_SETUP>
effect_amount SET_TECH_COST RI_LOOM AMOUNT_GOLD 10
```

---

### 640

> **They ask:** Woods of FOREST on DIRT: 22 percent of the map in 28 pieces, 4 tiles between them and other ground, 6 from WATER, and 12 from the towns.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
create_terrain FOREST {
  base_terrain DIRT
  land_percent 22
  number_of_clumps 28
  spacing_to_other_terrain_types 4
  spacing_to_specific_terrain WATER 6
  set_avoid_player_start_areas 12
}
```

`spacing_to_specific_terrain` is for the one ground that needs more room than the rest. Water must already be there when the woods are laid.

---

### 641

> **They ask:** Woods of SNOW_FOREST on SNOW: 12 percent of the map in 20 pieces, 4 tiles between them and other ground, 9 from WATER, and 17 from the towns.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
create_terrain SNOW_FOREST {
  base_terrain SNOW
  land_percent 12
  number_of_clumps 20
  spacing_to_other_terrain_types 4
  spacing_to_specific_terrain WATER 9
  set_avoid_player_start_areas 17
}
```

`spacing_to_specific_terrain` is for the one ground that needs more room than the rest. Water must already be there when the woods are laid.

---

### 642

> **They ask:** I need a block: four gold mines in one pile for each player, 14 to 22 tiles from the town, measured in a circle. They should lie at least 3 tiles from any tree and at least 3 tiles from any cliff.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object GOLD {
  number_of_objects 4
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 22
  set_circular_placement
  avoid_forest_zone 3
  avoid_cliff_zone 3
}
```

For cliffs take at least 2, since they are broader than one tile. `set_circular_placement` makes the distances a circle; otherwise they are a square. In a tight group such distances are asked of its middle, so the outermost may lie a little nearer.

---

### 643

> **They ask:** the official seasons file has strange names, what language is that

**Vitruvius:** Czech, for the one who wrote them is Czech. VODA is water, MELCINA shallows, CESTA a road, KERICEK a berry bush, and MELKARYBA a small fish. The seasons file gives each a fitting terrain or object for spring, winter and so on.

---

### 644

> **They ask:** Should I always use enable_balanced_elevation?

**Vitruvius:** The game favours the south when it places hills. In Definitive Edition put `enable_balanced_elevation` into every `create_elevation`. A slight leaning to the south remains even so.

---

### 645

> **They ask:** 3 players, Small map, land_percent 30 for the player lands. How big is one player's land?

**Vitruvius:** 10% of the map, about 2,074 tiles. The 30% are shared among the 3, and Small has 20,736 tiles. Borders and neighbours may leave less.

---

### 646

> **They ask:** How much food has the Javelina?

**Vitruvius:** 300. Until February 2026 it had 340, like the boar. If you want it equal again, `resource_delta 40`.

---

### 647

> **They ask:** Give every player four stone mines in one pile, 14 to 22 tiles from the town, measured in a circle, never locked in behind trees, and only on ground that belongs to the player's own land, 3 tiles from its edge.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object STONE {
  number_of_objects 4
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 22
  set_circular_placement
  require_path 1
  avoid_other_land_zones 3
}
```

`require_path 1` asks for a mostly straight way from the town. `avoid_other_land_zones` holds it on the land; without the word it may lie beyond. `set_circular_placement` makes the distances a circle; otherwise they are a square. In a tight group such distances are asked of its middle, so the outermost may lie a little nearer.

---

### 648

> **They ask:** What is a good clumping_factor for a land?

**Vitruvius:** For lands the ordinary value is 8, and 11 to 40 makes them rounder, while under 10 they become irregular. For terrains it is 20, and there only about 0 to 25 is useful. Below zero both grow like snakes.

---

### 649

> **They ask:** Can beach_terrain be water?

**Vitruvius:** Do not. A water terrain there replaces the whole `create_terrain`, not just its edge.

---

### 650

> **They ask:** I want a lake near the east corner. What position?

**Vitruvius:** `land_position 80 80`, for example:

```rms
<LAND_GENERATION>
create_land {
  terrain_type WATER
  land_percent 4
  land_position 80 80
}
```

---

### 651

> **They ask:** I use number_of_clumps 8 and number_of_tiles 1000 with set_scale_by_groups in create_elevation on Tiny. What comes out?

**Vitruvius:** About 11 hills, but still only 1,000 tiles for all of them, so about 91 for each. For hills `set_scale_by_groups` raises the number and not the tiles. With `set_scale_by_size` it would be 8 hills on 1,400 tiles.

---

### 652

> **They ask:** How large does a land become with base_size 13 and number_of_tiles 900?

**Vitruvius:** 1,629 tiles: the base of 729 and 900 more. With `behavior_version 1` the base is counted in, and the land has 900.

---

### 653

> **They ask:** Where is the middle of a Tiny map in tiles?

**Vitruvius:** At 60 60, for the map is 120 tiles wide. In hundredths, as `land_position` wants it, the middle is 50 50 on every map.

---

### 654

> **They ask:** I need a block: four stone mines in one pile for each player, 16 to 20 tiles from the town, measured in a circle. They should lie only on ground that belongs to the player's own land, 3 tiles from its edge and at least 10 tiles from the edge of the map.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object STONE {
  number_of_objects 4
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 16
  max_distance_to_players 20
  set_circular_placement
  avoid_other_land_zones 3
  min_distance_to_map_edge 10
}
```

`avoid_other_land_zones` holds it on the land; without the word it may lie beyond. `set_circular_placement` makes the distances a circle; otherwise they are a square. In a tight group such distances are asked of its middle, so the outermost may lie a little nearer.

---

### 655

> **They ask:** guard_state VILLAGER doesn't count all my villagers

**Vitruvius:** Villagers are many objects under one name: men, women, and one for each trade. `VILLAGER_CLASS` means them all. For five more hitpoints:

```rms
<PLAYER_SETUP>
effect_amount ADD_ATTRIBUTE VILLAGER_CLASS ATTR_HITPOINTS 5
```

---

### 656

> **They ask:** Neutral deer everywhere, but none within 18 tiles of a relic.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object RELIC {
  number_of_objects 5
  set_gaia_object_only
  min_distance_to_players 25
  temp_min_distance_group_placement 40
  actor_area 64
  actor_area_radius 18
}
create_object DEER {
  number_of_objects 12
  set_gaia_object_only
  min_distance_to_players 30
  avoid_actor_area 64
}
```

Each relic carries an area of 18 tiles, and `avoid_actor_area` keeps out of all that bear the number 64. So the relics must be placed first.

---

### 657

> **They ask:** my shallows are interrupted in places
> ```rms
> <CONNECTION_GENERATION>
> create_connect_all_lands {
>   replace_terrain WATER SHALLOW
>   terrain_size WATER 1 2
> }
> ```

**Vitruvius:** The variation is greater than the radius: 1 - 2 is below zero, and there nothing is replaced. Turn the two round.

```rms
<CONNECTION_GENERATION>
create_connect_all_lands {
  replace_terrain WATER SHALLOW
  terrain_size WATER 2 1
}
```

---

### 658

> **They ask:** I use number_of_clumps 6 and number_of_tiles 600 with set_scale_by_groups in create_elevation on Medium. What comes out?

**Vitruvius:** About 16 hills, but still only 600 tiles for all of them, so about 38 for each. For hills `set_scale_by_groups` raises the number and not the tiles. With `set_scale_by_size` it would be 6 hills on 1,680 tiles.

---

### 659

> **They ask:** What must I multiply by when something scales with the map on Small?

**Vitruvius:** By about 2.1. The measure is a map of 100 by 100, which has 10,000 tiles, and Small has 20,736.

---

### 660

> **They ask:** Five berry bushes together per player, 11 to 19 tiles from the town, measured in a circle, only on ground that belongs to the player's own land, 4 tiles from its edge, at least 10 tiles from the edge of the map. how do I write that

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object FORAGE {
  number_of_objects 5
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 11
  max_distance_to_players 19
  set_circular_placement
  avoid_other_land_zones 4
  min_distance_to_map_edge 10
}
```

`avoid_other_land_zones` holds it on the land; without the word it may lie beyond. `set_circular_placement` makes the distances a circle; otherwise they are a square. In a tight group such distances are asked of its middle, so the outermost may lie a little nearer.

---

### 661

> **They ask:** I need a block: seven gold mines in one pile for each player, 12 to 18 tiles from the town. They should lie never locked in behind trees and 3 tiles clear of the woods.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 18
  require_path 1
  avoid_forest_zone 3
}
```

`require_path 1` asks for a mostly straight way from the town. In a tight group such distances are asked of its middle, so the outermost may lie a little nearer.

---

### 662

> **They ask:** Neutral wolves everywhere, but none within 12 tiles of a relic.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object RELIC {
  number_of_objects 5
  set_gaia_object_only
  min_distance_to_players 25
  temp_min_distance_group_placement 36
  actor_area 50
  actor_area_radius 12
}
create_object WOLF {
  number_of_objects 12
  set_gaia_object_only
  min_distance_to_players 30
  avoid_actor_area 50
}
```

Each relic carries an area of 12 tiles, and `avoid_actor_area` keeps out of all that bear the number 50. So the relics must be placed first.

---

### 663

> **They ask:** How long is a cliff of length 4?

**Vitruvius:** 15 tiles. Length 3 is 12 tiles, and each further piece adds 3. It may be shorter if it runs out of space.

---

### 664

> **They ask:** My walls surround the centre of the map and not the towns

**Vitruvius:** Place the Town Center or the villagers before the walls. The game needs something there first to build around.

---

### 665

> **They ask:** What must I multiply by when something scales with the map on Ludicrous?

**Vitruvius:** By about 23.0. The measure is a map of 100 by 100, which has 10,000 tiles, and Ludicrous has 230,400.

---

### 666

> **They ask:** Scatter 6 groups of 2 wolves over the map: 40 tiles or more from the players, 38 from each other, not within 3 tiles of a cliff and at least 3 tiles from any tree.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object WOLF {
  number_of_groups 6
  number_of_objects 2
  set_loose_grouping
  set_gaia_object_only
  min_distance_to_players 40
  temp_min_distance_group_placement 38
  avoid_cliff_zone 3
  avoid_forest_zone 3
}
```

`temp_min_distance_group_placement 38` ends with this block, so what comes later is not hindered. For cliffs take at least 2, since they are broader than one tile.

---

### 667

> **They ask:** How large does a land become with base_size 5 and number_of_tiles 300?

**Vitruvius:** 421 tiles: the base of 121 and 300 more. With `behavior_version 1` the base is counted in, and the land has 300.

---

### 668

> **They ask:** in what order should objects be placed

**Vitruvius:** Relics. Objects are set in the order of the script, one to a tile, and what finds no room is left out without a word. So: Town Centers, villagers, each player's mines and animals, relics, neutral mines, and last of all trees and ornament.

---

### 669

> **They ask:** My percent_chance lines add up to 80. What happens in the other 20?

**Vitruvius:** Nothing: in about a fifth of all games none of them is chosen. If you want that, good. If not, fill up to 99 or 100, or write an `else` for the empty case.

---

### 670

> **They ask:** Three pieces of DESERT at random places, corners allowed, 3 percent each and 25 tiles apart.

**Vitruvius:** ```rms
<LAND_GENERATION>
create_land {
  generate_mode 1
  terrain_type DESERT
  land_percent 3
  min_placement_distance 25
}
create_land {
  generate_mode 1
  terrain_type DESERT
  land_percent 3
  min_placement_distance 25
}
create_land {
  generate_mode 1
  terrain_type DESERT
  land_percent 3
  min_placement_distance 25
}
```

`generate_mode 1` opens the corners. `min_placement_distance` is measured between the centres, so large pieces may still come near each other.

---

### 671

> **They ask:** How do I calculate with a random number?

**Vitruvius:** Give the lot a name first, then reckon with the name:

```rms
#const PILES rnd(4,6)

<OBJECTS_GENERATION>
create_object GOLD {
  number_of_objects (PILES + 1)
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 16
}
```

---

### 672

> **They ask:** Give every player three deer together, 15 to 21 tiles from the town, measured in a circle, never locked in behind trees, and only on ground that belongs to the player's own land, 3 tiles from its edge.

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
  require_path 1
  avoid_other_land_zones 3
}
```

`require_path 1` asks for a mostly straight way from the town. `avoid_other_land_zones` holds it on the land; without the word it may lie beyond. `set_circular_placement` makes the distances a circle; otherwise they are a square.

---

### 673

> **They ask:** Can I use set_scale_by_size and set_scale_by_groups together?

**Vitruvius:** They exclude each other, and only the last one counts. Many official maps do write both, but it gains them nothing. For terrains `set_scale_by_groups` already scales number and tiles together.

---

### 674

> **They ask:** I need a block: four sheep together for each player, 10 to 14 tiles from the town. They should lie at least 12 tiles from the edge of the map and at least 3 tiles from any tree.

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
  min_distance_to_map_edge 12
  avoid_forest_zone 3
}
```



---

### 675

> **They ask:** My neutral wolves don't spawn in the players' actor areas

**Vitruvius:** An area made by an object with `set_place_for_every_player` is for the objects of that player. Give the wolves `set_place_for_every_player` and `set_gaia_object_only`, and each finds the area of his own player.

---

### 676

> **They ask:** What must I multiply by when something scales with the map on Large?

**Vitruvius:** By about 4.8. The measure is a map of 100 by 100, which has 10,000 tiles, and Large has 48,400.

---

### 677

> **They ask:** On a Huge map, which tile is land_position 10 90?

**Vitruvius:** About tile 24 216: 10% and 90% of 240.

---

### 678

> **They ask:** Woods of PINE_FOREST on DIRT3: 15 percent of the map in 34 pieces, 3 tiles between them and other ground, 9 from WATER, and 14 from the towns.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
create_terrain PINE_FOREST {
  base_terrain DIRT3
  land_percent 15
  number_of_clumps 34
  spacing_to_other_terrain_types 3
  spacing_to_specific_terrain WATER 9
  set_avoid_player_start_areas 14
}
```

`spacing_to_specific_terrain` is for the one ground that needs more room than the rest. Water must already be there when the woods are laid.

---

### 679

> **They ask:** min_distance_to_players 15: how far away can the object really be at the corner of that square?

**Vitruvius:** About 21 tiles. The distance is a square, and its corners lie farther out than its sides. With `set_circular_placement` it is 15 in every direction.

---

### 680

> **They ask:** Should I use the object number 936 for the elephant?

**Vitruvius:** No, take 1301 and its like: in Definitive Edition everything in the 900s was copied into the 1300s, because the 900s are needed for classes. Look up the new number of your animal before you write it.

---

### 681

> **They ask:** do comments need spaces

**Vitruvius:** Because the game does not see a comment there. `/*` and `*/` must stand alone, with a space on each side. If the closing one sticks to a word, the comment never ends, and the rest of the map is gone.

```rms
/* this is right */
```

---

### 682

> **They ask:** is it bad if a section header appears two times

**Vitruvius:** You may. Two sections of the same kind work as one. Only mind the order of your names: a `#const` or `#define` is known only below the line where it stands, whatever the header says.

---

### 683

> **They ask:** Where is the middle of a Ludicrous map in tiles?

**Vitruvius:** At 240 240, for the map is 480 tiles wide. In hundredths, as `land_position` wants it, the middle is 50 50 on every map.

---

### 684

> **They ask:** How large does a land become with base_size 10 and number_of_tiles 600?

**Vitruvius:** 1,041 tiles: the base of 441 and 600 more. With `behavior_version 1` the base is counted in, and the land has 600.

---

### 685

> **They ask:** 4 players, Medium map, land_percent 60 for the player lands. How big is one player's land?

**Vitruvius:** 15% of the map, about 4,234 tiles. The 60% are shared among the 4, and Medium has 28,224 tiles. Borders and neighbours may leave less.

---

### 686

> **They ask:** ( LENGTH / 4 ) does not work

**Vitruvius:** No space may follow the opening bracket or stand before the closing one, but there must be one on each side of the sign: `(LENGTH / 4)`.

---

### 687

> **They ask:** How do I give Chinese 6 villagers and everyone else 3?

**Vitruvius:** Leave `number_of_objects` out. In Definitive Edition everyone then has 3, and the Town Center sends out the additional ones of such peoples as the Chinese. On a nomad map without a Town Center they come when the first is built.

---

### 688

> **They ask:** 3 to 5 marble cliffs, 15 to 27 tiles long, nearly straight, at least 9 tiles from water.

**Vitruvius:** ```rms
<CLIFF_GENERATION>
cliff_type CT_MARBLE
min_number_of_cliffs 3
max_number_of_cliffs 6
min_length_of_cliff 4
max_length_of_cliff 8
cliff_curliness 5
min_terrain_distance 3
```

Lengths and distances are in pieces of cliff: length 4 is 15 tiles, and a distance of 3 is 9. The largest number is never drawn, so I wrote 6.

---

### 689

> **They ask:** I want 4 groups of 4 deer. Nobody owns them. At least 25 tiles from every town and 38 tiles apart, 3 tiles clear of the woods and not within 3 tiles of a cliff.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object DEER {
  number_of_groups 4
  number_of_objects 4
  set_loose_grouping
  set_gaia_object_only
  min_distance_to_players 25
  temp_min_distance_group_placement 38
  avoid_forest_zone 3
  avoid_cliff_zone 3
}
```

`temp_min_distance_group_placement 38` ends with this block, so what comes later is not hindered. For cliffs take at least 2, since they are broader than one tile.

---

### 690

> **They ask:** avoid_forest_zone 1 is not enough on my baobab map

**Vitruvius:** It counts from the trees, not from the edge of the forest terrain. Baobabs stand far apart, and gold fits between them. Take a larger number, such as 4.

---

### 691

> **They ask:** I need a block: five stone mines in one pile for each player, 16 to 20 tiles from the town. They should lie never locked in behind trees and not within 2 tiles of a cliff.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object STONE {
  number_of_objects 5
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 16
  max_distance_to_players 20
  require_path 1
  avoid_cliff_zone 2
}
```

`require_path 1` asks for a mostly straight way from the town. For cliffs take at least 2, since they are broader than one tile. In a tight group such distances are asked of its middle, so the outermost may lie a little nearer.

---

### 692

> **They ask:** Scatter 5 groups of 3 stone over the map: 30 tiles or more from the players, 26 from each other, at least 4 tiles from any cliff and at least 4 tiles from any tree.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object STONE {
  number_of_groups 5
  number_of_objects 3
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 30
  temp_min_distance_group_placement 26
  avoid_cliff_zone 4
  avoid_forest_zone 4
}
```

`temp_min_distance_group_placement 26` ends with this block, so what comes later is not hindered. For cliffs take at least 2, since they are broader than one tile.

---

### 693

> **They ask:** I need a block: five berry bushes together for each player, 11 to 15 tiles from the town, measured in a circle. They should lie with an open way to it from the town and behind the town, seen from the middle.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object FORAGE {
  number_of_objects 5
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 11
  max_distance_to_players 15
  set_circular_placement
  require_path 1
  find_closest_to_map_edge
}
```

`require_path 1` asks for a mostly straight way from the town. `find_closest_to_map_edge` draws it away from the enemy.

---

### 694

> **They ask:** My boars cannot be lured

**Vitruvius:** See whether their block has `set_gaia_unconvertible`. It is for guards and buildings; on a boar it prevents the luring. Take it out.

---

### 695

> **They ask:** Does the order of create_terrain blocks matter?

**Vitruvius:** Very much. They are worked from top to bottom, and each changes what the next one finds. Forests come first, then patches of other ground, and the small decorations last, for a patch of dirt laid first takes the grass from your forest.

---

### 696

> **They ask:** Give every player four gold mines in one pile, 12 to 18 tiles from the town, measured in a circle, at least 4 tiles from any cliff, and at least 12 tiles from the edge of the map.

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
  avoid_cliff_zone 4
  min_distance_to_map_edge 12
}
```

For cliffs take at least 2, since they are broader than one tile. `set_circular_placement` makes the distances a circle; otherwise they are a square. In a tight group such distances are asked of its middle, so the outermost may lie a little nearer.

---

### 697

> **They ask:** I want 8 relics, counted for a map of 100 by 100, more of them on larger maps. Nobody owns them. At least 30 tiles from every town and 32 tiles apart, 4 tiles clear of the woods and not within 4 tiles of a cliff.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object RELIC {
  number_of_objects 8
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_to_players 30
  temp_min_distance_group_placement 32
  avoid_forest_zone 4
  avoid_cliff_zone 4
}
```

`temp_min_distance_group_placement 32` ends with this block, so what comes later is not hindered. For cliffs take at least 2, since they are broader than one tile. `set_scaling_to_map_size` multiplies the relics.

---

### 698

> **They ask:** I want 5 groups of 2 wolves. Nobody owns them. At least 25 tiles from every town and 26 tiles apart, at least 8 tiles from the edge of the map.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object WOLF {
  number_of_groups 5
  number_of_objects 2
  set_loose_grouping
  set_gaia_object_only
  min_distance_to_players 25
  temp_min_distance_group_placement 26
  min_distance_to_map_edge 8
}
```

`temp_min_distance_group_placement 26` ends with this block, so what comes later is not hindered.

---

### 699

> **They ask:** The walls stand around the middle of the map.
> ```rms
> <OBJECTS_GENERATION>
> create_object PALISADE_WALL {
>   set_place_for_every_player
>   min_distance_to_players 20
>   max_distance_to_players 20
> }
> create_object TOWN_CENTER {
>   set_place_for_every_player
>   max_distance_to_players 0
> }
> ```

**Vitruvius:** The walls come first, so there is nothing yet to build around. Place the Town Center before them.

```rms
<OBJECTS_GENERATION>
create_object TOWN_CENTER {
  set_place_for_every_player
  max_distance_to_players 0
}
create_object PALISADE_WALL {
  set_place_for_every_player
  min_distance_to_players 20
  max_distance_to_players 20
}
```

---

### 700

> **They ask:** do lands grow one after another

**Vitruvius:** Not by being first. The square bases are laid in order, and then all lands grow at the same time, until each has its size or meets a border or a neighbour. Order matters only for the bases: where two overlap, the later one is seen.

---

### 701

> **They ask:** how can i make it rain on my DE map

**Vitruvius:** No, it belongs to UserPatch, and so does its rain and snow. In Definitive Edition you have only light and water: `color_correction CC_MURKY` for a dull sky, `water_definition WD_STORMY` for rough water.

---

### 702

> **They ask:** On a Small map, which tile is land_position 25 75?

**Vitruvius:** About tile 36 108: 25% and 75% of 144.

---

### 703

> **They ask:** Why isn't my plateau raised?
> ```rms
> <LAND_GENERATION>
> create_land {
>   terrain_type GRASS2
>   land_percent 6
>   land_position 30 70
>   base_elevation 5
> }
> ```

**Vitruvius:** `base_elevation` needs the section `<ELEVATION_GENERATION>`, even an empty one.

```rms
<LAND_GENERATION>
create_land {
  terrain_type GRASS2
  land_percent 6
  land_position 30 70
  base_elevation 5
}

<ELEVATION_GENERATION>
```

---

### 704

> **They ask:** min_distance_to_players 30 and max_distance_to_players 20: what happens?

**Vitruvius:** Nothing is placed. The smallest distance must not be greater than the largest.

---

### 705

> **They ask:** No STONE next to any player.
> ```rms
> <OBJECTS_GENERATION>
> create_object STONE {
>   number_of_objects 5
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 20
>   set_tight_grouping
> }
> ```

**Vitruvius:** STONE cannot belong to a player. Say that it is Gaia's, and each player receives theirs.

```rms
<OBJECTS_GENERATION>
create_object STONE {
  number_of_objects 5
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 20
  set_tight_grouping
}
```

---

### 706

> **They ask:** I want 5 relics. Nobody owns them. At least 35 tiles from every town and 38 tiles apart, not within 2 tiles of a cliff and 2 tiles clear of the woods.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object RELIC {
  number_of_objects 5
  set_gaia_object_only
  min_distance_to_players 35
  temp_min_distance_group_placement 38
  avoid_cliff_zone 2
  avoid_forest_zone 2
}
```

`temp_min_distance_group_placement 38` ends with this block, so what comes later is not hindered. For cliffs take at least 2, since they are broader than one tile.

---

### 707

> **They ask:** I want 20 VILLAGER on a few tiles, but only 9 come.
> ```rms
> <OBJECTS_GENERATION>
> create_object VILLAGER {
>   number_of_objects 20
>   set_place_for_every_player
>   max_distance_to_players 1
>   set_loose_grouping
>   force_placement
> }
> ```

**Vitruvius:** `set_loose_grouping` switches `force_placement` off, and then each tile holds only one. Without it they stand on top of each other.

```rms
<OBJECTS_GENERATION>
create_object VILLAGER {
  number_of_objects 20
  set_place_for_every_player
  max_distance_to_players 1
  force_placement
}
```

---

### 708

> **They ask:** I have percent_chance 50 and 25 in one block. Is something always chosen?

**Vitruvius:** No. They make 75, so in about 25 games of a hundred nothing is chosen. Raise them to 99 or 100, or write an `else` for the case where no flag was raised.

---

### 709

> **They ask:** How long is a cliff of length 6?

**Vitruvius:** 21 tiles. Length 3 is 12 tiles, and each further piece adds 3. It may be shorter if it runs out of space.

---

### 710

> **They ask:** place_on_specific_land_id 12 finds no land
> ```rms
> <PLAYER_SETUP>
> direct_placement
>
> <LAND_GENERATION>
> create_land {
>   terrain_type DIRT
>   land_percent 5
>   land_position 80 50
>   land_id 12
>   assign_to_player 2
> }
> ```

**Vitruvius:** `assign_to_player` wipes the number away if it comes later. Write `land_id` below it.

```rms
<PLAYER_SETUP>
direct_placement

<LAND_GENERATION>
create_land {
  terrain_type DIRT
  land_percent 5
  land_position 80 50
  assign_to_player 2
  land_id 12
}
```

---

### 711

> **They ask:** I want 6 relics. Nobody owns them. At least 25 tiles from every town and 38 tiles apart, at least 4 tiles from any tree and at least 5 tiles from the edge of the map.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object RELIC {
  number_of_objects 6
  set_gaia_object_only
  min_distance_to_players 25
  temp_min_distance_group_placement 38
  avoid_forest_zone 4
  min_distance_to_map_edge 5
}
```

`temp_min_distance_group_placement 38` ends with this block, so what comes later is not hindered.

---

### 712

> **They ask:** What does `(8 + 8 / 4)` give in a map script?

**Vitruvius:** 4. The game goes from left to right: 8 + 8 is 16, and then / 4 makes 4. At school it would be 10.

---

### 713

> **They ask:** 6 to 9 snowy cliffs, 15 to 27 tiles long, winding, at least 3 tiles from water.

**Vitruvius:** ```rms
<CLIFF_GENERATION>
cliff_type CT_SNOW
min_number_of_cliffs 6
max_number_of_cliffs 10
min_length_of_cliff 4
max_length_of_cliff 8
cliff_curliness 60
min_terrain_distance 1
```

Lengths and distances are in pieces of cliff: length 4 is 15 tiles, and a distance of 1 is 3. The largest number is never drawn, so I wrote 10.

---

### 714

> **They ask:** If two conditions are true, do both branches run?

**Vitruvius:** Not within one `if`. The first that is true is taken, and the remaining `elseif` are not even asked. So put the narrower one first. If both should run, write two separate `if` with an `endif` each.

---

### 715

> **They ask:** Whats the difference between min_placement_distance and other_zone_avoidance_distance?

**Vitruvius:** `min_placement_distance` is measured from centre to centre, and only when a random land chooses its place. `other_zone_avoidance_distance` is measured from edge to edge, and it also stops the growth of lands of different zones. Use the first to scatter lakes, the second to keep a channel open.

---

### 716

> **They ask:** My road stops at the BAMBOO trees and goes on behind them.
> ```rms
> <CONNECTION_GENERATION>
> create_connect_all_players_land {
>   replace_terrain GRASS ROAD
> }
> ```

**Vitruvius:** The way does pass through the forest, but only what you name is changed. Name BAMBOO too, and the trees give way.

```rms
<CONNECTION_GENERATION>
create_connect_all_players_land {
  replace_terrain GRASS ROAD
  replace_terrain BAMBOO DIRT2
  terrain_size BAMBOO 2 0
}
```

---

### 717

> **They ask:** Woods of PALM_DESERT on DIRT: 22 percent of the map in 16 pieces, 2 tiles between them and other ground, 6 from WATER, and 12 from the towns.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
create_terrain PALM_DESERT {
  base_terrain DIRT
  land_percent 22
  number_of_clumps 16
  spacing_to_other_terrain_types 2
  spacing_to_specific_terrain WATER 6
  set_avoid_player_start_areas 12
}
```

`spacing_to_specific_terrain` is for the one ground that needs more room than the rest. Water must already be there when the woods are laid.

---

### 718

> **They ask:** place_on_specific_land_id finds nothing on my assigned land

**Vitruvius:** Write `land_id` after `assign_to_player`. The other way round, the assignment wipes the number away.

---

### 719

> **They ask:** Can I combine find_closest with find_closest_to_map_center?

**Vitruvius:** No. `find_closest` overrules `find_closest_to_map_center`, and both overrule `find_closest_to_map_edge`. Choose one.

---

### 720

> **They ask:** Can I write 2.5 in a map script?

**Vitruvius:** It depends on the word. Most take whole numbers only and cut off what follows the point, so `number_of_objects 3.7` is 3. Definitive Edition accepts fractions in some, among them `land_percent`, `land_position`, the four borders, `circle_radius` and `terrain_cost`.

---

### 721

> **They ask:** How many tiles does a land with base_size 2 start with?

**Vitruvius:** 5 by 5, so 25 tiles: 2 to each side of the middle tile, and the middle itself.

---

### 722

> **They ask:** All GRASS2 that lies flat at height 0 should become GRASS3.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
create_terrain GRASS3 {
  base_terrain GRASS2
  land_percent 100
  number_of_clumps 9320
  height_limits 0 0
}
```

Both ends of `height_limits` count. The many clumps are needed, or only one piece is laid.

---

### 723

> **They ask:** How many tiles wide is a Ludicrous map, and what is it called in a script?

**Vitruvius:** 480 by 480 tiles, 230,400 in all. The labels are `LUDIKRIS_MAP`, the old one, and `MAPSIZE_LUDICROUS`.

---

### 724

> **They ask:** I want to know how large the base of a land is at base_size 3.

**Vitruvius:** 7 by 7, so 49 tiles: 3 to each side of the middle tile, and the middle itself.

---

### 725

> **They ask:** Can I place a forest at an exact spot with create_terrain?

**Vitruvius:** No, `create_terrain` takes no position. For an exact place make the forest a land: `create_land` with `terrain_type FOREST` and `land_position`. Or lay a land of some rare terrain there, and use that as the `base_terrain` of your forest.

---

### 726

> **They ask:** How do I put snow only on high ground?

**Vitruvius:** With `height_limits`, the lowest and the highest step, both included. 0 is the plain and 7 the usual top.

```rms
<TERRAIN_GENERATION>
create_terrain SNOW {
  base_terrain GRASS
  land_percent 100
  number_of_clumps 9320
  height_limits 4 7
}
```

---

### 727

> **They ask:** Sometimes a player's boar is locked behind trees. How do I prevent that?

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

### 728

> **They ask:** Put a gold mine on my map for each player, 28 to 40 tiles out, and 3 wolves within 5 tiles of it.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object GOLD {
  number_of_objects 1
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 28
  max_distance_to_players 40
  actor_area 57
  actor_area_radius 5
}
create_object WOLF {
  number_of_objects 3
  set_gaia_object_only
  set_place_for_every_player
  actor_area_to_place_in 57
}
```

The first block marks an area with the number 57, the second stays in it. Both must be placed for each player, or they do not find each other.

---

### 729

> **They ask:** How many tiles does a land with base_size 8 start with?

**Vitruvius:** 17 by 17, so 289 tiles: 8 to each side of the middle tile, and the middle itself.

---

### 730

> **They ask:** why don't I need number_of_objects for VILLAGER

**Vitruvius:** Leave `number_of_objects` out. In Definitive Edition everyone then has 3, and the Town Center sends out the additional ones of such peoples as the Chinese. On a nomad map without a Town Center they come when the first is built.

---

### 731

> **They ask:** Must I write random_placement?

**Vitruvius:** No. It is what the game does anyway: the players stand in a circle, with some variation.

---

### 732

> **They ask:** Scatter 8 groups of 4 gold, counted for a map of 100 by 100, over the map, more of them on larger maps: 35 tiles or more from the players, 38 from each other, at least 2 tiles from any tree.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object GOLD {
  number_of_groups 8
  number_of_objects 4
  set_tight_grouping
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_to_players 35
  temp_min_distance_group_placement 38
  avoid_forest_zone 2
}
```

`temp_min_distance_group_placement 38` ends with this block, so what comes later is not hindered. `set_scaling_to_map_size` multiplies the groups, not what is in each.

---

### 733

> **They ask:** avoid_other_land_zones 0 still changes where my gold goes

**Vitruvius:** Yes. Its mere presence binds the object to its own land; the number only adds a distance from the edge. If things may lie beyond the edge, leave the word out.

---

### 734

> **They ask:** I need a block: five stone mines in one pile for each player, 18 to 23 tiles from the town, measured in a circle. They should lie at least 3 tiles from any cliff and with an open way to it from the town.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object STONE {
  number_of_objects 5
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 18
  max_distance_to_players 23
  set_circular_placement
  avoid_cliff_zone 3
  require_path 1
}
```

For cliffs take at least 2, since they are broader than one tile. `require_path 1` asks for a mostly straight way from the town. `set_circular_placement` makes the distances a circle; otherwise they are a square. In a tight group such distances are asked of its middle, so the outermost may lie a little nearer.

---

### 735

> **They ask:** is terrain_cost 0 the cheapest

**Vitruvius:** It means forbidden, not free. 1 is the cheapest. If a land can be reached only through forbidden ground, it gets no road at all.

---

### 736

> **They ask:** The walls stand around the middle of the map.
> ```rms
> <OBJECTS_GENERATION>
> create_object WALL {
>   set_place_for_every_player
>   min_distance_to_players 15
>   max_distance_to_players 15
> }
> create_object TOWN_CENTER {
>   set_place_for_every_player
>   max_distance_to_players 0
> }
> ```

**Vitruvius:** The walls come first, so there is nothing yet to build around. Place the Town Center before them.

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

### 737

> **They ask:** Which game modes must my map support?

**Vitruvius:** Regicide above all: whoever has no King has lost in the first second. Give each player one with `if REGICIDE`, and usually a Castle and 7 more villagers. Empire Wars plays like an ordinary game if you do nothing. In Death Match, leaving out berries and sheep is only tidiness.

---

### 738

> **They ask:** I am adding behavior_version 1 to an old map. The land has base_size 12 and number_of_tiles 250. What must I write to keep its size?

**Vitruvius:** `number_of_tiles 875`. The base of 25 by 25 is 625 tiles, which used to come on top and is now included. 250 + 625 = 875.

---

### 739

> **They ask:** I used set_place_for_every_player for gold and nothing appears

**Vitruvius:** `set_gaia_object_only` is missing. Gold, stone, berries, boars and trees cannot belong to a player, so without it they are not placed.

---

### 740

> **They ask:** My create_object_group picks the first animal too often

**Vitruvius:** You see rightly: since the update of September 2026 the first entry comes too often, and that is the game's fault. Put there the one that may safely be common.

---

### 741

> **They ask:** create_elevation with base_terrain FOREST makes no hills but I do have forests

**Vitruvius:** Your forests come from `<TERRAIN_GENERATION>`, and that is done after the hills. When the hills rise, there is only the ground of `<LAND_GENERATION>`. Name that one; the forests will grow on the hills afterwards.

---

### 742

> **They ask:** Four sheep together per player, 9 to 14 tiles from the town, measured in a circle, 3 tiles clear of the woods, behind the town, seen from the middle. how do I write that

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object SHEEP {
  number_of_objects 4
  set_loose_grouping
  group_placement_radius 4
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 14
  set_circular_placement
  avoid_forest_zone 3
  find_closest_to_map_edge
}
```

`find_closest_to_map_edge` draws it away from the enemy.

---

### 743

> **They ask:** I want to know how large the base of a land is at base_size 4.

**Vitruvius:** 9 by 9, so 81 tiles: 4 to each side of the middle tile, and the middle itself.

---

### 744

> **They ask:** Give every player four gold mines in one pile, 13 to 17 tiles from the town, not within 3 tiles of a cliff, and behind the town, seen from the middle.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object GOLD {
  number_of_objects 4
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 13
  max_distance_to_players 17
  avoid_cliff_zone 3
  find_closest_to_map_edge
}
```

For cliffs take at least 2, since they are broader than one tile. `find_closest_to_map_edge` draws it away from the enemy. In a tight group such distances are asked of its middle, so the outermost may lie a little nearer.

---

### 745

> **They ask:** I want 5 groups of 2 wolves, counted for a map of 100 by 100, more of them on larger maps. Nobody owns them. At least 35 tiles from every town and 38 tiles apart, not within 3 tiles of a cliff and at least 8 tiles from the edge of the map.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object WOLF {
  number_of_groups 5
  number_of_objects 2
  set_loose_grouping
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_to_players 35
  temp_min_distance_group_placement 38
  avoid_cliff_zone 3
  min_distance_to_map_edge 8
}
```

`temp_min_distance_group_placement 38` ends with this block, so what comes later is not hindered. For cliffs take at least 2, since they are broader than one tile. `set_scaling_to_map_size` multiplies the groups, not what is in each.

---

### 746

> **They ask:** I need a block: one boar for each player, 16 to 24 tiles from the town. It should lie not within 4 tiles of a cliff and on the safe side, towards the edge of the map.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object BOAR {
  number_of_objects 1
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 16
  max_distance_to_players 24
  avoid_cliff_zone 4
  find_closest_to_map_edge
}
```

For cliffs take at least 2, since they are broader than one tile. `find_closest_to_map_edge` draws it away from the enemy.

---

### 747

> **They ask:** Give every player one relic, 26 to 34 tiles from the town, at least 6 tiles from the edge of the map, and only on ground that belongs to the player's own land, 4 tiles from its edge.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object RELIC {
  number_of_objects 1
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 26
  max_distance_to_players 34
  min_distance_to_map_edge 6
  avoid_other_land_zones 4
}
```

`avoid_other_land_zones` holds it on the land; without the word it may lie beyond.

---

### 748

> **They ask:** How do I connect only player 2 with player 7?

**Vitruvius:** By their zones. Lands of `create_player_lands` have the number of the player less 10, so -8 and -3:

```rms
<CONNECTION_GENERATION>
create_connect_land_zones -8 -3 {
  replace_terrain GRASS ROAD
  replace_terrain WATER SHALLOW
}
```

This is for Definitive Edition, and it holds only if you gave those lands no `zone` yourself.

---

### 749

> **They ask:** How many relics are normal?

**Vitruvius:** 5 on Tiny, Small and Medium, 7 on the size for six players, 8 on that for eight, and beyond it as many as fit at a good distance.

---

### 750

> **They ask:** I want 4 groups of 4 deer. Nobody owns them. At least 35 tiles from every town and 20 tiles apart, not within 3 tiles of a cliff.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object DEER {
  number_of_groups 4
  number_of_objects 4
  set_loose_grouping
  set_gaia_object_only
  min_distance_to_players 35
  temp_min_distance_group_placement 20
  avoid_cliff_zone 3
}
```

`temp_min_distance_group_placement 20` ends with this block, so what comes later is not hindered. For cliffs take at least 2, since they are broader than one tile.

---

### 751

> **They ask:** is the DE Arabia script good to learn from

**Vitruvius:** The old ones from the time of the Conquerors, which are short and clear. Zetnus warns expressly against today's Arabia and the maps of Red Bull Wololo: they are made of many layers and hard to read.

---

### 752

> **They ask:** Scatter 4 groups of 3 stone over the map: 40 tiles or more from the players, 38 from each other, at least 3 tiles from any tree and not within 3 tiles of a cliff.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object STONE {
  number_of_groups 4
  number_of_objects 3
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 40
  temp_min_distance_group_placement 38
  avoid_forest_zone 3
  avoid_cliff_zone 3
}
```

`temp_min_distance_group_placement 38` ends with this block, so what comes later is not hindered. For cliffs take at least 2, since they are broader than one tile.

---

### 753

> **They ask:** Three pieces of WATER at random places, corners allowed, 2 percent each and 30 tiles apart.

**Vitruvius:** ```rms
<LAND_GENERATION>
create_land {
  generate_mode 1
  terrain_type WATER
  land_percent 2
  min_placement_distance 30
}
create_land {
  generate_mode 1
  terrain_type WATER
  land_percent 2
  min_placement_distance 30
}
create_land {
  generate_mode 1
  terrain_type WATER
  land_percent 2
  min_placement_distance 30
}
```

`generate_mode 1` opens the corners. `min_placement_distance` is measured between the centres, so large pieces may still come near each other.

---

### 754

> **They ask:** When should I not use enable_tile_shuffling?

**Vitruvius:** When the place must be exact, such as sheep or villagers under the Town Center. It is made to disorder.

---

### 755

> **They ask:** Cover the GRASS with DIRT2 wherever the height is 1 to 3.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
create_terrain DIRT2 {
  base_terrain GRASS
  land_percent 100
  number_of_clumps 9320
  height_limits 1 3
}
```

Both ends of `height_limits` count. The many clumps are needed, or only one piece is laid.

---

### 756

> **They ask:** Scatter 8 groups of 4 deer over the map: 30 tiles or more from the players, 38 from each other, at least 10 tiles from the edge of the map.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object DEER {
  number_of_groups 8
  number_of_objects 4
  set_loose_grouping
  set_gaia_object_only
  min_distance_to_players 30
  temp_min_distance_group_placement 38
  min_distance_to_map_edge 10
}
```

`temp_min_distance_group_placement 38` ends with this block, so what comes later is not hindered.

---

### 757

> **They ask:** Six berry bushes together per player, 10 to 16 tiles from the town, measured in a circle, at least 10 tiles from the edge of the map, never locked in behind trees. how do I write that

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object FORAGE {
  number_of_objects 6
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 16
  set_circular_placement
  min_distance_to_map_edge 10
  require_path 1
}
```

`require_path 1` asks for a mostly straight way from the town. `set_circular_placement` makes the distances a circle; otherwise they are a square. In a tight group such distances are asked of its middle, so the outermost may lie a little nearer.

---

### 758

> **They ask:** My minimap looks messy. What can I do?

**Vitruvius:** Too many small patches of another colour. Grass is green there and dirt pale brown, so sprinkled dirt looks like noise. Make the patches fewer and larger, or paint them on with `terrain_mask 1`: then the grass below gives the colour.

---

### 759

> **They ask:** How do I make roads go around forests?

**Vitruvius:** Make the forest dear and the grass cheap: `terrain_cost FOREST 7` and `terrain_cost GRASS 1`. The road then prefers a detour. With equal prices it runs straight.

---

### 760

> **They ask:** #includeXS with a file name in quotes doesn't load

**Vitruvius:** It takes no quotation marks, so the name must have no spaces either. `#include_drs` does allow them.

---

### 761

> **They ask:** I want 4 groups of 4 gold. Nobody owns them. At least 25 tiles from every town and 38 tiles apart, at least 8 tiles from the edge of the map and 2 tiles clear of the woods.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object GOLD {
  number_of_groups 4
  number_of_objects 4
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 25
  temp_min_distance_group_placement 38
  min_distance_to_map_edge 8
  avoid_forest_zone 2
}
```

`temp_min_distance_group_placement 38` ends with this block, so what comes later is not hindered.

---

### 762

> **They ask:** Which size in the lobby is `GIGANTIC_MAP`?

**Vitruvius:** Huge, 240 tiles on each side. The old labels run one step ahead of the lobby here, so do not trust the sound of the word.

---

### 763

> **They ask:** Neutral wolves everywhere, but none within 18 tiles of a stone mine.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object STONE {
  number_of_objects 5
  set_gaia_object_only
  min_distance_to_players 25
  temp_min_distance_group_placement 36
  actor_area 71
  actor_area_radius 18
}
create_object WOLF {
  number_of_objects 12
  set_gaia_object_only
  min_distance_to_players 30
  avoid_actor_area 71
}
```

Each stone mine carries an area of 18 tiles, and `avoid_actor_area` keeps out of all that bear the number 71. So the stone mines must be placed first.

---

### 764

> **They ask:** anything to remember when making a nomad map?

**Vitruvius:** No wolves and no scout, for both can kill a villager while no Town Center stands. Further: `nomad_resources`, so that the first Town Center can be paid, `ai_info_map_type NOMAD 1 0 0` for the computer players, and `force_nomad_treaty` if you want peace at the beginning.

---

### 765

> **They ask:** After create_connect_to_nonplayer_land my other connections are missing

**Vitruvius:** A known fault: it blocks every connection after it. It also spoils team connections that stand before it, except those of player 1. Let it be the only connection of your map, or use `create_connect_land_zones` instead.

---

### 766

> **They ask:** Three deer together per player, 15 to 21 tiles from the town, at least 2 tiles from any tree, at least 2 tiles from any cliff. how do I write that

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
  avoid_forest_zone 2
  avoid_cliff_zone 2
}
```

For cliffs take at least 2, since they are broader than one tile.

---

### 767

> **They ask:** which cliff types exist

**Vitruvius:** Yes, in Definitive Edition: `cliff_type CT_DESERT` in `<CLIFF_GENERATION>`. Besides it there are `CT_GRANITE`, which is the usual one, `CT_SNOW`, `CT_MARBLE`, `CT_LIMESTONE` and `CT_TERRACE`.

---

### 768

> **They ask:** Scatter 4 groups of 4 deer over the map: 25 tiles or more from the players, 26 from each other, not within 3 tiles of a cliff.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object DEER {
  number_of_groups 4
  number_of_objects 4
  set_loose_grouping
  set_gaia_object_only
  min_distance_to_players 25
  temp_min_distance_group_placement 26
  avoid_cliff_zone 3
}
```

`temp_min_distance_group_placement 26` ends with this block, so what comes later is not hindered. For cliffs take at least 2, since they are broader than one tile.

---

### 769

> **They ask:** how close together does grouped_by_team put allies

**Vitruvius:** Write `grouped_by_team` in `<PLAYER_SETUP>`. The distance between allies is twice the `base_size` of your player lands, so a larger base spreads them further. It works only with the Team Together box ticked in the lobby, which is so by default.

---

### 770

> **They ask:** How much food does a wild chicken give?

**Vitruvius:** 75. It was 65 before December 2025.

---

### 771

> **They ask:** How many spacing_to_specific_terrain lines may one block have?

**Vitruvius:** As many as you need. The makers' notes speak of four, but Zetnus found that this is not so. If `spacing_to_other_terrain_types` is larger, it wins.

---

### 772

> **They ask:** What does `(2 + 3 * 4)` give in a map script?

**Vitruvius:** 20. The game goes from left to right: 2 + 3 is 5, and then * 4 makes 20. At school it would be 14.

---

### 773

> **They ask:** Can I put start_random inside another start_random?

**Vitruvius:** No. Let the first raise a flag, and ask for that flag later:

```rms
start_random
  percent_chance 50 #define COLD
  percent_chance 49 #define WARM
end_random

if COLD
start_random
  percent_chance 50 #define DEEP_SNOW
  percent_chance 49 #define THIN_ICE
end_random
endif
```

---

### 774

> **They ask:** Scatter 5 groups of 2 wolves over the map: 25 tiles or more from the players, 32 from each other, at least 2 tiles from any tree and at least 8 tiles from the edge of the map.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object WOLF {
  number_of_groups 5
  number_of_objects 2
  set_loose_grouping
  set_gaia_object_only
  min_distance_to_players 25
  temp_min_distance_group_placement 32
  avoid_forest_zone 2
  min_distance_to_map_edge 8
}
```

`temp_min_distance_group_placement 32` ends with this block, so what comes later is not hindered.

---

### 775

> **They ask:** I have percent_chance 30, 30 and 20 in one block. Is something always chosen?

**Vitruvius:** No. They make 80, so in about 20 games of a hundred nothing is chosen. Raise them to 99 or 100, or write an `else` for the case where no flag was raised.

---

### 776

> **They ask:** Give every player one boar, 20 to 24 tiles from the town, measured in a circle, with an open way to it from the town, and 2 tiles clear of the woods.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object BOAR {
  number_of_objects 1
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 20
  max_distance_to_players 24
  set_circular_placement
  require_path 1
  avoid_forest_zone 2
}
```

`require_path 1` asks for a mostly straight way from the town.

---

### 777

> **They ask:** Why do people write number_of_objects 9320?

**Vitruvius:** It means "as many as fit". It is the largest number that can still be scaled to the greatest map size without breaking. The true count is then held down by something else, usually `temp_min_distance_group_placement`.

---

### 778

> **They ask:** When do I need effect_percent instead of effect_amount?

**Vitruvius:** In Definitive Edition hardly ever, since `effect_amount` accepts fractions itself. `effect_percent` divides its number by 100, so `effect_percent ADD_ATTRIBUTE VILLAGER_CLASS ATTR_MOVE_SPEED 30` adds 0.3 to the speed. UserPatch needs it, for it knows only whole numbers.

---

### 779

> **They ask:** I placed a Castle Age barracks by its ID but it cannot train units

**Vitruvius:** Use `BARRACKS`. A building has one object for every age, but only the ordinary one works. It takes on the right look by itself.

---

### 780

> **They ask:** What do players normally start with in regicide?

**Vitruvius:** A King, a Castle and 7 villagers more than usual; the Castle houses them. Some maps give a tower instead.

---

### 781

> **They ask:** place_on_specific_land_id 7 finds no land
> ```rms
> <PLAYER_SETUP>
> direct_placement
>
> <LAND_GENERATION>
> create_land {
>   terrain_type DIRT
>   land_percent 5
>   land_position 20 50
>   land_id 7
>   assign_to_player 1
> }
> ```

**Vitruvius:** `assign_to_player` wipes the number away if it comes later. Write `land_id` below it.

```rms
<PLAYER_SETUP>
direct_placement

<LAND_GENERATION>
create_land {
  terrain_type DIRT
  land_percent 5
  land_position 20 50
  assign_to_player 1
  land_id 7
}
```

---

### 782

> **They ask:** My map works but the indentation is a mess. Is that a problem?

**Vitruvius:** Only to human eyes. Spaces, tabs and new lines are all mere separators, and a whole map could stand on one line. What does matter is that something separates the words: `{` and `}` need a space beside them as much as names do.

---

### 783

> **They ask:** What does `(20 - 5 * 2)` give in a map script?

**Vitruvius:** 30. The game goes from left to right: 20 - 5 is 15, and then * 2 makes 30. At school it would be 10.

---

### 784

> **They ask:** does upper and lower case matter in rms

**Vitruvius:** No, they are two different words to the game, and it knows only the first. Commands are written small, as in `create_object`, and names of things large, as in `TOWN_CENTER`.

---

### 785

> **They ask:** Where on my screen is land_position 20 20?

**Vitruvius:** In the west, on the left. 0 0 is the west corner, 99 0 north, 99 99 east, 0 99 south.

---

[Next page](guide_v1_06.md)
