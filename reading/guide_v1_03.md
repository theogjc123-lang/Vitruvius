# From the book of Zetnus: laws, sums, mendings and wishes, page 3 of 6

### 321

> **They ask:** How do I connect only player 4 with player 8?

**Vitruvius:** By their zones. Lands of `create_player_lands` have the number of the player less 10, so -6 and -2:

```rms
<CONNECTION_GENERATION>
create_connect_land_zones -6 -2 {
  replace_terrain GRASS ROAD
  replace_terrain WATER SHALLOW
}
```

This is for Definitive Edition, and it holds only if you gave those lands no `zone` yourself.

---

### 322

> **They ask:** What does a standard Empire Wars start contain?

**Vitruvius:** A working town of the Feudal Age with 28 villagers: 2 on farms, 4 at the berries, 4 at the gold, 12 at three lumber camps and 6 idle beneath the Town Center. With them a mill, a mining camp, a blacksmith, a barracks, 6 houses and a scout. The game does nothing of this for you. You must place it all under `if EMPIRE_WARS`.

---

### 323

> **They ask:** I set water_definition but my water looks the same

**Vitruvius:** Look in your graphics settings: it is seen only with "Render 3D Water" on. Your players may have it off, so let nothing in the game depend on it.

---

### 324

> **They ask:** How do I make hills with gentle terraces?

**Vitruvius:** `spacing` sets the tiles between two steps of height. 1 is an unbroken slope; with 3 or 4 each step becomes a flat ring where one can build. The hill needs more tiles for it, or it stays low.

---

### 325

> **They ask:** what does spacing do in create_elevation

**Vitruvius:** `spacing` sets the tiles between two steps of height. 1 is an unbroken slope; with 3 or 4 each step becomes a flat ring where one can build. The hill needs more tiles for it, or it stays low.

---

### 326

> **They ask:** Can create_actor_area crash the game?

**Vitruvius:** Yes, if the map has no lands at all. A finished map always has some, but a small trial with objects alone may fall over this.

---

### 327

> **They ask:** I wrote create_elevation 7 but my hills are only 2 high

**Vitruvius:** They are too small. A hill rises step by step and needs breadth for every step. Give more `number_of_tiles` or fewer `number_of_clumps`, for the tiles are shared among the hills.

---

### 328

> **They ask:** What happens if my map has no player lands at all?

**Vitruvius:** Each player starts somewhere at random with a Town Center, villagers and a scout, and you can give them nothing else: no gold, no sheep. So always have `create_player_lands`, or a `create_land` assigned to each player.

---

### 329

> **They ask:** What must I multiply by when something scales with the map on Medium?

**Vitruvius:** By about 2.8. The measure is a map of 100 by 100, which has 10,000 tiles, and Medium has 28,224.

---

### 330

> **They ask:** I want 4 groups of 3 stone. Nobody owns them. At least 25 tiles from every town and 20 tiles apart, at least 10 tiles from the edge of the map and not within 4 tiles of a cliff.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object STONE {
  number_of_groups 4
  number_of_objects 3
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 25
  temp_min_distance_group_placement 20
  min_distance_to_map_edge 10
  avoid_cliff_zone 4
}
```

`temp_min_distance_group_placement 20` ends with this block, so what comes later is not hindered. For cliffs take at least 2, since they are broader than one tile.

---

### 331

> **They ask:** Where on my screen is land_position 80 80?

**Vitruvius:** In the east, on the right. 0 0 is the west corner, 99 0 north, 99 99 east, 0 99 south.

---

### 332

> **They ask:** number_of_tiles or land_percent for player lands?

**Vitruvius:** `number_of_tiles` gives every player the same land in every game. `land_percent` divides one share among all, so four players receive twice as much as eight. For a town that must always fit its walls, take tiles; for a map that should be filled, take the percentage.

---

### 333

> **They ask:** all my neutral buildings look western european

**Vitruvius:** Without a word from you, Gaia builds in the western European manner. Give it a people:

```rms
<PLAYER_SETUP>
set_gaia_civilization CIVILIZATION_JAPANESE
```

The last such line counts for the whole map, so there can be only one style. The scenario editor does not show it: test in a real game.

---

### 334

> **They ask:** How do I give my map its own icon?

**Vitruvius:** Put a `.png` with the same name as the map beside the `.rms`. The corners should be transparent. Restart the game once, or it will not be seen.

---

### 335

> **They ask:** Woods of FOREST on GRASS: 22 percent of the map in 34 pieces, 3 tiles between them and other ground, 9 from WATER, and 20 from the towns.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
create_terrain FOREST {
  base_terrain GRASS
  land_percent 22
  number_of_clumps 34
  spacing_to_other_terrain_types 3
  spacing_to_specific_terrain WATER 9
  set_avoid_player_start_areas 20
}
```

`spacing_to_specific_terrain` is for the one ground that needs more room than the rest. Water must already be there when the woods are laid.

---

### 336

> **They ask:** The game crashes when this map is made.
> ```rms
> <LAND_GENERATION>
> create_land {
>   terrain_type WATER
>   land_percent 2
>   land_position 50 99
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

**Vitruvius:** `land_position 50 99` lies at or beyond the edge. With objects placed on that land by its number, this brings the game down. Move it inside:

```rms
<LAND_GENERATION>
create_land {
  terrain_type WATER
  land_percent 2
  land_position 50 95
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

### 337

> **They ask:** No relic within 36 tiles of the centre on a Large map, please.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_actor_area 110 110 900 36
create_object RELIC {
  number_of_objects 5
  set_gaia_object_only
  min_distance_to_players 25
  temp_min_distance_group_placement 30
  avoid_actor_area 900
}
```

The first two numbers are tiles, and the middle of 220 is 110. Another size needs others, so write them with `if` when the map is played on several.

---

### 338

> **They ask:** whats the max HP with effect_amount

**Vitruvius:** 32,767 is the most that an object can bear; above it, it is destroyed at once. Keep well below, for upgrades and civilization bonuses are added later.

---

### 339

> **They ask:** the players get no GOLD, why
> ```rms
> <OBJECTS_GENERATION>
> create_object GOLD {
>   number_of_objects 7
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 16
>   set_tight_grouping
> }
> ```

**Vitruvius:** GOLD cannot belong to a player. Say that it is Gaia's, and each player receives theirs.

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

### 340

> **They ask:** base_elevation 4 but my land is flat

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

### 341

> **They ask:** My desert map has grey cliffs. Can I change the colour?

**Vitruvius:** Yes, in Definitive Edition: `cliff_type CT_DESERT` in `<CLIFF_GENERATION>`. Besides it there are `CT_GRANITE`, which is the usual one, `CT_SNOW`, `CT_MARBLE`, `CT_LIMESTONE` and `CT_TERRACE`.

---

### 342

> **They ask:** I use direct_placement with create_player_lands and the players stand anywhere. Why?

**Vitruvius:** In Definitive Edition `direct_placement` switches off the circle, and `create_player_lands` then throws its lands down at random. Use one or the other: either drop `direct_placement`, or give every player a `create_land` of his own with `assign_to_player` and `land_position`.

---

### 343

> **They ask:** I need a block: four sheep together for each player, 8 to 16 tiles from the town, measured in a circle. They should lie at least 10 tiles from the edge of the map and at least 3 tiles from any cliff.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object SHEEP {
  number_of_objects 4
  set_loose_grouping
  group_placement_radius 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 8
  max_distance_to_players 16
  set_circular_placement
  min_distance_to_map_edge 10
  avoid_cliff_zone 3
}
```

For cliffs take at least 2, since they are broader than one tile. `set_circular_placement` makes the distances a circle; otherwise they are a square.

---

### 344

> **They ask:** how do I let lands spawn in the corners

**Vitruvius:** By default the game places lands in a cross, and the corners stay empty. `generate_mode 1` inside the land allows them everywhere. It is for Definitive Edition.

```rms
<LAND_GENERATION>
create_land {
  generate_mode 1
  terrain_type WATER
  land_percent 2
}
```

---

### 345

> **They ask:** I need a block: one relic for each player, 25 to 31 tiles from the town, measured in a circle. It should lie not within 4 tiles of a cliff and never locked in behind trees.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object RELIC {
  number_of_objects 1
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 25
  max_distance_to_players 31
  set_circular_placement
  avoid_cliff_zone 4
  require_path 1
}
```

For cliffs take at least 2, since they are broader than one tile. `require_path 1` asks for a mostly straight way from the town. `set_circular_placement` makes the distances a circle; otherwise they are a square.

---

### 346

> **They ask:** Scatter 8 groups of 3 stone over the map: 35 tiles or more from the players, 26 from each other, 3 tiles clear of the woods.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object STONE {
  number_of_groups 8
  number_of_objects 3
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 35
  temp_min_distance_group_placement 26
  avoid_forest_zone 3
}
```

`temp_min_distance_group_placement 26` ends with this block, so what comes later is not hindered.

---

### 347

> **They ask:** my friends see a broken map when I use #include_drs with my own file

**Vitruvius:** Not for playing with others: the lobby sends only the map itself, never the files it includes. The game's own files, such as `F_seasons.inc`, are safe, since everyone has them. Put the rest into the one script.

---

### 348

> **They ask:** I need a block: five stone mines in one pile for each player, 14 to 22 tiles from the town. They should lie at least 6 tiles from the edge of the map and never locked in behind trees.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object STONE {
  number_of_objects 5
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 22
  min_distance_to_map_edge 6
  require_path 1
}
```

`require_path 1` asks for a mostly straight way from the town. In a tight group such distances are asked of its middle, so the outermost may lie a little nearer.

---

### 349

> **They ask:** Can an object be in two actor areas at once?

**Vitruvius:** It can have only one `actor_area_to_place_in`. But it may avoid as many as you like, each with its own `avoid_actor_area` line, or all of them with `avoid_all_actor_areas`.

---

### 350

> **They ask:** Why isn't my plateau raised?
> ```rms
> <LAND_GENERATION>
> create_land {
>   terrain_type DESERT
>   land_percent 6
>   land_position 70 30
>   base_elevation 2
> }
> ```

**Vitruvius:** `base_elevation` needs the section `<ELEVATION_GENERATION>`, even an empty one.

```rms
<LAND_GENERATION>
create_land {
  terrain_type DESERT
  land_percent 6
  land_position 70 30
  base_elevation 2
}

<ELEVATION_GENERATION>
```

---

### 351

> **They ask:** find_closest puts my object beside the centre, not on it

**Vitruvius:** So it has been since a change in the game. For the very centre of the land use `max_distance_to_players 0`.

---

### 352

> **They ask:** How wide is a path with terrain_size GRASS 1 0?

**Vitruvius:** 3 tiles: the tile that the path runs over, and 1 on each side.

---

### 353

> **They ask:** How many tiles does a land with base_size 14 start with?

**Vitruvius:** 29 by 29, so 841 tiles: 14 to each side of the middle tile, and the middle itself.

---

### 354

> **They ask:** How large does a land become with base_size 7 and number_of_tiles 500?

**Vitruvius:** 725 tiles: the base of 225 and 500 more. With `behavior_version 1` the base is counted in, and the land has 500.

---

### 355

> **They ask:** How many tiles wide is a Large map, and what is it called in a script?

**Vitruvius:** 220 by 220 tiles, 48,400 in all. The labels are `HUGE_MAP`, the old one, and `MAPSIZE_LARGE`.

---

### 356

> **They ask:** How do I place allies next to each other?

**Vitruvius:** Write `grouped_by_team` in `<PLAYER_SETUP>`. The distance between allies is twice the `base_size` of your player lands, so a larger base spreads them further. It works only with the Team Together box ticked in the lobby, which is so by default.

---

### 357

> **They ask:** stone disappears after the GOLD block
> ```rms
> <OBJECTS_GENERATION>
> create_object GOLD {
>   number_of_objects 6
>   set_gaia_object_only
>   min_distance_to_players 25
>   min_distance_group_placement 38
> }
> create_object STONE {
>   number_of_groups 6
>   number_of_objects 3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 30
> }
> ```

**Vitruvius:** `min_distance_group_placement 38` binds everything that comes after it, so the stone must also stay 38 tiles away and finds no room. The form with `temp_` ends with its block.

```rms
<OBJECTS_GENERATION>
create_object GOLD {
  number_of_objects 6
  set_gaia_object_only
  min_distance_to_players 25
  temp_min_distance_group_placement 38
}
create_object STONE {
  number_of_groups 6
  number_of_objects 3
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 30
}
```

---

### 358

> **They ask:** Can I edit the official Arabia script directly?

**Vitruvius:** Make a copy with another name and change that. The originals lie in `AoE2DE\resources\_common\drs\gamedata_x2`.

---

### 359

> **They ask:** What does nomad_resources give the players?

**Vitruvius:** The price of a Town Center: usually 275 wood and 100 stone. Definitive Edition adds the true price for each civilization, so the Incas receive 85 stone instead of 100.

---

### 360

> **They ask:** One relic per player, 25 to 30 tiles from the town, measured in a circle, 2 tiles clear of the woods, not within 2 tiles of a cliff. how do I write that

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object RELIC {
  number_of_objects 1
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 25
  max_distance_to_players 30
  set_circular_placement
  avoid_forest_zone 2
  avoid_cliff_zone 2
}
```

For cliffs take at least 2, since they are broader than one tile.

---

### 361

> **They ask:** Can I write <OBJECTS_GENERATION> twice in one script?

**Vitruvius:** You may. Two sections of the same kind work as one. Only mind the order of your names: a `#const` or `#define` is known only below the line where it stands, whatever the header says.

---

### 362

> **They ask:** I use number_of_clumps 4 and number_of_tiles 400 with set_scale_by_groups in create_elevation on Small. What comes out?

**Vitruvius:** About 8 hills, but still only 400 tiles for all of them, so about 50 for each. For hills `set_scale_by_groups` raises the number and not the tiles. With `set_scale_by_size` it would be 4 hills on 840 tiles.

---

### 363

> **They ask:** How long is a cliff of length 12?

**Vitruvius:** 39 tiles. Length 3 is 12 tiles, and each further piece adds 3. It may be shorter if it runs out of space.

---

### 364

> **They ask:** I need a block: one boar for each player, 18 to 23 tiles from the town, measured in a circle. It should lie at least 2 tiles from any cliff and at least 2 tiles from any tree.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object BOAR {
  number_of_objects 1
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 18
  max_distance_to_players 23
  set_circular_placement
  avoid_cliff_zone 2
  avoid_forest_zone 2
}
```

For cliffs take at least 2, since they are broader than one tile. `set_circular_placement` makes the distances a circle; otherwise they are a square.

---

### 365

> **They ask:** How do I give every player his own island?

**Vitruvius:** Use `create_player_lands` on water, with `other_zone_avoidance_distance` and without any `zone`. Each player's land then has a zone of its own, and lands of different zones keep their distance. With the same `zone` for all they grow together.

---

### 366

> **They ask:** min_number_of_cliffs 5, max_number_of_cliffs 8. How many cliffs can appear?

**Vitruvius:** 5 to 7. The upper number itself is never drawn. If you want 8 to be possible, write 9.

---

### 367

> **They ask:** Which official maps should a beginner read?

**Vitruvius:** The old ones from the time of the Conquerors, which are short and clear. Zetnus warns expressly against today's Arabia and the maps of Red Bull Wololo: they are made of many layers and hard to read.

---

### 368

> **They ask:** I set left_border 30 but the land sits at the left edge

**Vitruvius:** It does not. `land_position` puts the land exactly where you say, even beyond a border. But a land whose origin lies outside its borders does not grow: you get only its square base.

---

### 369

> **They ask:** Where is the middle of a Monstrous map in tiles?

**Vitruvius:** At 200 200, for the map is 400 tiles wide. In hundredths, as `land_position` wants it, the middle is 50 50 on every map.

---

### 370

> **They ask:** What does terrain_size WATER 2 2 do to the width?

**Vitruvius:** For every tile of the way the radius is drawn between 0 and 4, so the width goes from 1 to 9 tiles. It looks natural.

---

### 371

> **They ask:** king of the hill style building that can be captured again and again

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

### 372

> **They ask:** min_length_of_cliff 1 gives me no cliffs

**Vitruvius:** 3 is the least. The unit is not a tile but a piece of cliff: 3 makes 12 tiles, and every further piece adds 3.

---

### 373

> **They ask:** Neutral wolves everywhere, but none within 15 tiles of a gold mine.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object GOLD {
  number_of_objects 5
  set_gaia_object_only
  min_distance_to_players 25
  temp_min_distance_group_placement 36
  actor_area 57
  actor_area_radius 15
}
create_object WOLF {
  number_of_objects 12
  set_gaia_object_only
  min_distance_to_players 30
  avoid_actor_area 57
}
```

Each gold mine carries an area of 15 tiles, and `avoid_actor_area` keeps out of all that bear the number 57. So the gold mines must be placed first.

---

### 374

> **They ask:** color_correction does nothing for my friend. Is the map broken?

**Vitruvius:** No. It is seen only by those who have "Map Lighting" on in their settings.

---

### 375

> **They ask:** Four sheep together per player, 8 to 12 tiles from the town, measured in a circle, at least 3 tiles from any tree, at least 3 tiles from any cliff. how do I write that

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object SHEEP {
  number_of_objects 4
  set_loose_grouping
  group_placement_radius 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 8
  max_distance_to_players 12
  set_circular_placement
  avoid_forest_zone 3
  avoid_cliff_zone 3
}
```

For cliffs take at least 2, since they are broader than one tile. `set_circular_placement` makes the distances a circle; otherwise they are a square.

---

### 376

> **They ask:** What terrain is under cliffs?

**Vitruvius:** Number 16, which looks like grass, whatever your map is made of. Before the objects are placed it becomes the base terrain of the map. Until then `create_terrain` may cover it, and a connection that should avoid cliffs must avoid the map's base terrain.

---

### 377

> **They ask:** I need a block: five berry bushes together for each player, 10 to 15 tiles from the town, measured in a circle. They should lie at least 6 tiles from the edge of the map and on the side towards the middle of the map.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object FORAGE {
  number_of_objects 5
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 15
  set_circular_placement
  min_distance_to_map_edge 6
  find_closest_to_map_center
}
```

Of all allowed tiles `find_closest_to_map_center` takes the one nearest to the middle. In a tight group such distances are asked of its middle, so the outermost may lie a little nearer.

---

### 378

> **They ask:** Exactly 5 grey cliffs, 18 to 33 tiles long, of ordinary shape, at least 6 tiles from water.

**Vitruvius:** ```rms
<CLIFF_GENERATION>
cliff_type CT_GRANITE
min_number_of_cliffs 5
max_number_of_cliffs 5
min_length_of_cliff 5
max_length_of_cliff 10
cliff_curliness 36
min_terrain_distance 2
```

Lengths and distances are in pieces of cliff: length 5 is 18 tiles, and a distance of 2 is 6. With equal numbers you get exactly that many.

---

### 379

> **They ask:** Where does DE save a map that I received in a lobby?

**Vitruvius:** Only in a temporary folder, `AppData\Local\Temp\AOE2DE_Temp`, and it is emptied when you leave the game. Copy it out before that if you wish to keep it, and ask its author.

---

### 380

> **They ask:** Five berry bushes together per player, 12 to 20 tiles from the town, measured in a circle, at least 2 tiles from any tree, never locked in behind trees. how do I write that

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object FORAGE {
  number_of_objects 5
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 20
  set_circular_placement
  avoid_forest_zone 2
  require_path 1
}
```

`require_path 1` asks for a mostly straight way from the town. In a tight group such distances are asked of its middle, so the outermost may lie a little nearer.

---

### 381

> **They ask:** What does circle_placement do?

**Vitruvius:** Nothing. It stands in some of the official maps and in the official notes, but it has no effect. `circle_radius` is the one that works.

---

### 382

> **They ask:** Scatter 6 groups of 4 gold over the map: 30 tiles or more from the players, 26 from each other, at least 4 tiles from any cliff and 4 tiles clear of the woods.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object GOLD {
  number_of_groups 6
  number_of_objects 4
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

### 383

> **They ask:** number_of_objects 6 and group_variance 2: how many do I get?

**Vitruvius:** 4 to 7. Downwards the full variation counts, upwards one less. There is always at least one object.

---

### 384

> **They ask:** Put a gold mine on my map for each player, 28 to 40 tiles out, and 3 deer within 7 tiles of it.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object GOLD {
  number_of_objects 1
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 28
  max_distance_to_players 40
  actor_area 78
  actor_area_radius 7
}
create_object DEER {
  number_of_objects 3
  set_gaia_object_only
  set_place_for_every_player
  actor_area_to_place_in 78
}
```

The first block marks an area with the number 78, the second stays in it. Both must be placed for each player, or they do not find each other.

---

### 385

> **They ask:** Does water_definition have names I can use?

**Vitruvius:** Yes. Zetnus's guide first says that you must name them yourself, but its own notes of October 2025 add the names, `WD_DEFAULT` to `WD_TROPICAL`. Storm is `WD_STORMY`, and for a worse one there is `WD_HURRICANE`.

```rms
<PLAYER_SETUP>
water_definition WD_STORMY
```

On an older version, write `#const WD_STORMY 16` above it.

---

### 386

> **They ask:** I uploaded my map as a mod but it does not show up in game

**Vitruvius:** Open your zip. The first thing in it must be the folder `resources`, and not another folder with the name of your mod. The right way is `resources/_common/random-map-scripts/` and then your `.rms`. Pack it again so, and upload.

---

### 387

> **They ask:** What must I multiply by when something scales with the map on Miniature?

**Vitruvius:** By about 0.6. The measure is a map of 100 by 100, which has 10,000 tiles, and Miniature has 6,400.

---

### 388

> **They ask:** Scatter 6 groups of 3 stone, counted for a map of 100 by 100, over the map, more of them on larger maps: 35 tiles or more from the players, 26 from each other, at least 8 tiles from the edge of the map.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object STONE {
  number_of_groups 6
  number_of_objects 3
  set_tight_grouping
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_to_players 35
  temp_min_distance_group_placement 26
  min_distance_to_map_edge 8
}
```

`temp_min_distance_group_placement 26` ends with this block, so what comes later is not hindered. `set_scaling_to_map_size` multiplies the groups, not what is in each.

---

### 389

> **They ask:** 2 players, Tiny map, land_percent 36 for the player lands. How big is one player's land?

**Vitruvius:** 18% of the map, about 2,592 tiles. The 36% are shared among the 2, and Tiny has 14,400 tiles. Borders and neighbours may leave less.

---

### 390

> **They ask:** What must I multiply by when something scales with the map on Giant?

**Vitruvius:** By about 6.4. The measure is a map of 100 by 100, which has 10,000 tiles, and Giant has 63,504.

---

### 391

> **They ask:** I have number_of_clumps 8 and number_of_tiles 1000 with set_scale_by_size for my forests. What does a Tiny map get?

**Vitruvius:** 8 of them, as written, and each larger: 1,000 × 1.4 = 1,400 tiles, divided by 8, is about 175 each.

---

### 392

> **They ask:** Cover the DIRT3 with GRASS2 wherever the height is 4 to 7.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
create_terrain GRASS2 {
  base_terrain DIRT3
  land_percent 100
  number_of_clumps 9320
  height_limits 4 7
}
```

Both ends of `height_limits` count. The many clumps are needed, or only one piece is laid.

---

### 393

> **They ask:** What exactly does set_scaling_to_map_size multiply?

**Vitruvius:** The number of groups. If there are no groups, the number of objects. The size of each group stays as it is.

---

### 394

> **They ask:** On a Tiny map, which tile is land_position 50 50?

**Vitruvius:** About tile 60 60: 50% and 50% of 120.

---

### 395

> **They ask:** base_layer SNOW above base_terrain does nothing

**Vitruvius:** Write it after `base_terrain`. It lays a second look over the ground but changes nothing else: you walk and build on the terrain below.

```rms
<LAND_GENERATION>
base_terrain DIRT3
base_layer SNOW
```

If you want hills on it, name the same `base_layer` in `create_elevation`.

---

### 396

> **They ask:** Woods of BAMBOO on GRASS2: 15 percent of the map in 20 pieces, 2 tiles between them and other ground, 6 from WATER, and 17 from the towns.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
create_terrain BAMBOO {
  base_terrain GRASS2
  land_percent 15
  number_of_clumps 20
  spacing_to_other_terrain_types 2
  spacing_to_specific_terrain WATER 6
  set_avoid_player_start_areas 17
}
```

`spacing_to_specific_terrain` is for the one ground that needs more room than the rest. Water must already be there when the woods are laid.

---

### 397

> **They ask:** resource_delta does nothing in the editor

**Vitruvius:** `resource_delta`, `set_gaia_civilization`, `set_gaia_unconvertible` and much of what `effect_amount` changes. Start a single-player game for these, with all visible. For lands, forests and distances the editor is the quicker way.

---

### 398

> **They ask:** Where is the middle of a Colossal map in tiles?

**Vitruvius:** At 160 160, for the map is 320 tiles wide. In hundredths, as `land_position` wants it, the middle is 50 50 on every map.

---

### 399

> **They ask:** Scatter 5 relics, counted for a map of 100 by 100, over the map, more of them on larger maps: 40 tiles or more from the players, 38 from each other, at least 2 tiles from any tree.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object RELIC {
  number_of_objects 5
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_to_players 40
  temp_min_distance_group_placement 38
  avoid_forest_zone 2
}
```

`temp_min_distance_group_placement 38` ends with this block, so what comes later is not hindered. `set_scaling_to_map_size` multiplies the relics.

---

### 400

> **They ask:** Give every player one boar, 18 to 26 tiles from the town, only on ground that belongs to the player's own land, 3 tiles from its edge, and not within 3 tiles of a cliff.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object BOAR {
  number_of_objects 1
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 18
  max_distance_to_players 26
  avoid_other_land_zones 3
  avoid_cliff_zone 3
}
```

`avoid_other_land_zones` holds it on the land; without the word it may lie beyond. For cliffs take at least 2, since they are broader than one tile.

---

### 401

> **They ask:** Give every player seven gold mines in one pile, 12 to 18 tiles from the town, measured in a circle, not within 4 tiles of a cliff, and facing the centre of the map.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 18
  set_circular_placement
  avoid_cliff_zone 4
  find_closest_to_map_center
}
```

For cliffs take at least 2, since they are broader than one tile. Of all allowed tiles `find_closest_to_map_center` takes the one nearest to the middle. In a tight group such distances are asked of its middle, so the outermost may lie a little nearer.

---

### 402

> **They ask:** How long is a cliff of length 3?

**Vitruvius:** 12 tiles. Length 3 is 12 tiles, and each further piece adds 3. It may be shorter if it runs out of space.

---

### 403

> **They ask:** I want 4 groups of 3 stone. Nobody owns them. At least 30 tiles from every town and 38 tiles apart, at least 8 tiles from the edge of the map.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object STONE {
  number_of_groups 4
  number_of_objects 3
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 30
  temp_min_distance_group_placement 38
  min_distance_to_map_edge 8
}
```

`temp_min_distance_group_placement 38` ends with this block, so what comes later is not hindered.

---

### 404

> **They ask:** I want cliffs to stay at least 6 tiles from water. What number?

**Vitruvius:** `min_terrain_distance 2`. It is counted in pieces of cliff, and each is 3 tiles: 2 × 3 = 6.

---

### 405

> **They ask:** I want 8 groups of 4 gold. Nobody owns them. At least 35 tiles from every town and 38 tiles apart, not within 3 tiles of a cliff and at least 5 tiles from the edge of the map.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object GOLD {
  number_of_groups 8
  number_of_objects 4
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 35
  temp_min_distance_group_placement 38
  avoid_cliff_zone 3
  min_distance_to_map_edge 5
}
```

`temp_min_distance_group_placement 38` ends with this block, so what comes later is not hindered. For cliffs take at least 2, since they are broader than one tile.

---

### 406

> **They ask:** Does weather_type work in Definitive Edition?

**Vitruvius:** No, it belongs to UserPatch, and so does its rain and snow. In Definitive Edition you have only light and water: `color_correction CC_MURKY` for a dull sky, `water_definition WD_STORMY` for rough water.

---

### 407

> **They ask:** if 2_TEAM_GAME isn't true in my 1v1

**Vitruvius:** A single player is no team. In a duel it is `0_TEAM_GAME`. Ask with `2_PLAYER_GAME` if you mean the duel.

---

### 408

> **They ask:** What are the standard starting resources in DE?

**Vitruvius:** For each player: 7 gold at 10 tiles or more, then 4 at 18 and 4 at 21. Stone: 5 at 12, 4 at 16. Six berry bushes at 10. Four sheep at about 7 and two pairs further out, two boars from 16, three or four deer at 14 to 24. Two trees at 4 to 5 tiles and three at 6 to 8.

---

### 409

> **They ask:** Scatter 5 groups of 4 deer, counted for a map of 100 by 100, over the map, more of them on larger maps: 40 tiles or more from the players, 32 from each other, not within 4 tiles of a cliff and at least 8 tiles from the edge of the map.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object DEER {
  number_of_groups 5
  number_of_objects 4
  set_loose_grouping
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_to_players 40
  temp_min_distance_group_placement 32
  avoid_cliff_zone 4
  min_distance_to_map_edge 8
}
```

`temp_min_distance_group_placement 32` ends with this block, so what comes later is not hindered. For cliffs take at least 2, since they are broader than one tile. `set_scaling_to_map_size` multiplies the groups, not what is in each.

---

### 410

> **They ask:** My road stops at the PINE_FOREST trees and goes on behind them.
> ```rms
> <CONNECTION_GENERATION>
> create_connect_all_players_land {
>   replace_terrain GRASS ROAD
> }
> ```

**Vitruvius:** The way does pass through the forest, but only what you name is changed. Name PINE_FOREST too, and the trees give way.

```rms
<CONNECTION_GENERATION>
create_connect_all_players_land {
  replace_terrain GRASS ROAD
  replace_terrain PINE_FOREST LEAVES
  terrain_size PINE_FOREST 2 0
}
```

---

### 411

> **They ask:** fastest way to test a map

**Vitruvius:** No. Keep the script and the scenario editor open side by side, save, and press "generate map" again. Use the same seed while you hunt a fault, and then change the seed to see whether it is truly gone.

---

### 412

> **They ask:** base_size 15: how big is the square?

**Vitruvius:** 31 by 31, so 961 tiles: 15 to each side of the middle tile, and the middle itself.

---

### 413

> **They ask:** What must I multiply by when something scales with the map on Monstrous?

**Vitruvius:** By about 16.0. The measure is a map of 100 by 100, which has 10,000 tiles, and Monstrous has 160,000.

---

### 414

> **They ask:** I wrote only <CLIFF_GENERATION> with nothing in it and got cliffs. Why?

**Vitruvius:** The header alone is an order: 3 to 8 cliffs of ordinary length. If you want none, strike out the header too.

---

### 415

> **They ask:** Is create_object the same as Create_Object?

**Vitruvius:** No, they are two different words to the game, and it knows only the first. Commands are written small, as in `create_object`, and names of things large, as in `TOWN_CENTER`.

---

### 416

> **They ask:** I want each player to have 10% of the map. Is land_percent 10 right?

**Vitruvius:** No, the percentage is shared. With `land_percent 10` eight players have 1.25 each. For a fixed size that does not depend on their number, use `number_of_tiles`: that is given to each.

---

### 417

> **They ask:** how do i stop people fighting with villagers on my nomad map

**Vitruvius:** A peace at the beginning of a nomad game. Nobody can fight, and nobody can build within 10 tiles of another's Town Center, until every player has one or five minutes are past. It is for Definitive Edition only.

```rms
<PLAYER_SETUP>
nomad_resources
force_nomad_treaty
```

---

### 418

> **They ask:** What are the least and the most objects with number_of_objects 8 and group_variance 4?

**Vitruvius:** 4 and 11. Downwards the whole variation counts; upwards it is one less, so 8 + 4 - 1 = 11.

---

### 419

> **They ask:** min_distance_to_players 10: how far away can the object really be at the corner of that square?

**Vitruvius:** About 14 tiles. The distance is a square, and its corners lie farther out than its sides. With `set_circular_placement` it is 10 in every direction.

---

### 420

> **They ask:** What does terrain_size WATER 1 2 do to the width?

**Vitruvius:** For every tile of the way the radius is drawn between -1 and 3, so the width goes from nothing to 7 tiles. Below zero nothing is replaced, so the crossing will have gaps. Keep the second number no larger than the first.

---

### 421

> **They ask:** How do I use base_layer for the whole map?

**Vitruvius:** Write it after `base_terrain`. It lays a second look over the ground but changes nothing else: you walk and build on the terrain below.

```rms
<LAND_GENERATION>
base_terrain DIRT3
base_layer SNOW
```

If you want hills on it, name the same `base_layer` in `create_elevation`.

---

### 422

> **They ask:** I placed gold on land_id 5 but some of it lies outside that land

**Vitruvius:** `place_on_specific_land_id` measures from the land but does not stop at its edge. Add `avoid_other_land_zones 0` and everything stays on the land; a larger number also keeps it away from the edge.

---

### 423

> **They ask:** How large does a land become with base_size 9 and number_of_tiles 0?

**Vitruvius:** 361 tiles: the base of 361 and 0 more. With `behavior_version 1` the base is counted in, and the land has 361, since it cannot be smaller than its base.

---

### 424

> **They ask:** Paint some patches of GRASS_SNOW over SNOW, 12 percent, without changing what the ground does or how it looks on the minimap.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
create_terrain GRASS_SNOW {
  base_terrain SNOW
  land_percent 12
  number_of_clumps 40
  terrain_mask 1
}
```

`terrain_mask 1` lays it on top as mere paint; the ground below keeps its rules and its colour. `GRASS_SNOW` itself is already a blend and blends badly, so you may prefer `GRASS`.

---

### 425

> **They ask:** How many tiles wide is a Small map, and what is it called in a script?

**Vitruvius:** 144 by 144 tiles, 20,736 in all. The labels are `SMALL_MAP`, the old one, and `MAPSIZE_SMALL`.

---

### 426

> **They ask:** Three pieces of SNOW at random places, corners allowed, 4 percent each and 35 tiles apart.

**Vitruvius:** ```rms
<LAND_GENERATION>
create_land {
  generate_mode 1
  terrain_type SNOW
  land_percent 4
  min_placement_distance 35
}
create_land {
  generate_mode 1
  terrain_type SNOW
  land_percent 4
  min_placement_distance 35
}
create_land {
  generate_mode 1
  terrain_type SNOW
  land_percent 4
  min_placement_distance 35
}
```

`generate_mode 1` opens the corners. `min_placement_distance` is measured between the centres, so large pieces may still come near each other.

---

### 427

> **They ask:** Three pieces of FOREST at random places, corners allowed, 2 percent each and 20 tiles apart.

**Vitruvius:** ```rms
<LAND_GENERATION>
create_land {
  generate_mode 1
  terrain_type FOREST
  land_percent 2
  min_placement_distance 20
}
create_land {
  generate_mode 1
  terrain_type FOREST
  land_percent 2
  min_placement_distance 20
}
create_land {
  generate_mode 1
  terrain_type FOREST
  land_percent 2
  min_placement_distance 20
}
```

`generate_mode 1` opens the corners. `min_placement_distance` is measured between the centres, so large pieces may still come near each other.

---

### 428

> **They ask:** How far do cliffs stay from players?

**Vitruvius:** 22 tiles from the centre of every land, the players' and the neutral ones alike. They also avoid water and slopes. So a map full of small lands may have no room for cliffs at all.

---

### 429

> **They ask:** I need a block: three deer together for each player, 19 to 27 tiles from the town, measured in a circle. They should lie only on ground that belongs to the player's own land, 4 tiles from its edge and at least 4 tiles from any tree.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object DEER {
  number_of_objects 3
  set_loose_grouping
  group_placement_radius 4
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 19
  max_distance_to_players 27
  set_circular_placement
  avoid_other_land_zones 4
  avoid_forest_zone 4
}
```

`avoid_other_land_zones` holds it on the land; without the word it may lie beyond.

---

### 430

> **They ask:** My random lakes never appear in the corners of the map

**Vitruvius:** By default the game places lands in a cross, and the corners stay empty. `generate_mode 1` inside the land allows them everywhere. It is for Definitive Edition.

```rms
<LAND_GENERATION>
create_land {
  generate_mode 1
  terrain_type WATER
  land_percent 2
}
```

---

### 431

> **They ask:** what's the difference between the two group placement distances

**Vitruvius:** `min_distance_group_placement` also binds everything you place afterwards, so keep it small, about 4. `temp_min_distance_group_placement` holds only for its own block, so it may be large: 35 or more scatters relics over the map. They work well together.

---

### 432

> **They ask:** Cover the DIRT with GRASS2 wherever the height is 5 to 7.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
create_terrain GRASS2 {
  base_terrain DIRT
  land_percent 100
  number_of_clumps 9320
  height_limits 5 7
}
```

Both ends of `height_limits` count. The many clumps are needed, or only one piece is laid.

---

### 433

> **They ask:** Paint some patches of DIRT2 over GRASS, 22 percent, without changing what the ground does or how it looks on the minimap.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
create_terrain DIRT2 {
  base_terrain GRASS
  land_percent 22
  number_of_clumps 68
  terrain_mask 1
}
```

`terrain_mask 1` lays it on top as mere paint; the ground below keeps its rules and its colour.

---

### 434

> **They ask:** Cover the GRASS with DIRT wherever the height is 1 to 3.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
create_terrain DIRT {
  base_terrain GRASS
  land_percent 100
  number_of_clumps 9320
  height_limits 1 3
}
```

Both ends of `height_limits` count. The many clumps are needed, or only one piece is laid.

---

### 435

> **They ask:** I need a block: one boar for each player, 17 to 22 tiles from the town. It should lie not within 4 tiles of a cliff and at least 4 tiles from any tree.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object BOAR {
  number_of_objects 1
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 17
  max_distance_to_players 22
  avoid_cliff_zone 4
  avoid_forest_zone 4
}
```

For cliffs take at least 2, since they are broader than one tile.

---

### 436

> **They ask:** How many objects fit into a group with group_placement_radius 4?

**Vitruvius:** At most 81, for the group has 9 by 9 tiles and each object takes one. Whatever goes beyond that is not placed.

---

### 437

> **They ask:** I want 5 groups of 2 wolves, counted for a map of 100 by 100, more of them on larger maps. Nobody owns them. At least 40 tiles from every town and 32 tiles apart, not within 3 tiles of a cliff.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object WOLF {
  number_of_groups 5
  number_of_objects 2
  set_loose_grouping
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_to_players 40
  temp_min_distance_group_placement 32
  avoid_cliff_zone 3
}
```

`temp_min_distance_group_placement 32` ends with this block, so what comes later is not hindered. For cliffs take at least 2, since they are broader than one tile. `set_scaling_to_map_size` multiplies the groups, not what is in each.

---

### 438

> **They ask:** How long is a cliff of length 10?

**Vitruvius:** 33 tiles. Length 3 is 12 tiles, and each further piece adds 3. It may be shorter if it runs out of space.

---

### 439

> **They ask:** I need a block: five stone mines in one pile for each player, 15 to 19 tiles from the town. They should lie at least 4 tiles from any tree and on the safe side, towards the edge of the map.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object STONE {
  number_of_objects 5
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 15
  max_distance_to_players 19
  avoid_forest_zone 4
  find_closest_to_map_edge
}
```

`find_closest_to_map_edge` draws it away from the enemy. In a tight group such distances are asked of its middle, so the outermost may lie a little nearer.

---

### 440

> **They ask:** What is an actor_area?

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

### 441

> **They ask:** Can I split my map into several files with #include_drs?

**Vitruvius:** Not for playing with others: the lobby sends only the map itself, never the files it includes. The game's own files, such as `F_seasons.inc`, are safe, since everyone has them. Put the rest into the one script.

---

### 442

> **They ask:** What does `(1 + 1 * 50)` give in a map script?

**Vitruvius:** 100. The game goes from left to right: 1 + 1 is 2, and then * 50 makes 100. At school it would be 51.

---

### 443

> **They ask:** Scatter 4 groups of 3 stone over the map: 40 tiles or more from the players, 20 from each other, 4 tiles clear of the woods and not within 4 tiles of a cliff.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object STONE {
  number_of_groups 4
  number_of_objects 3
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 40
  temp_min_distance_group_placement 20
  avoid_forest_zone 4
  avoid_cliff_zone 4
}
```

`temp_min_distance_group_placement 20` ends with this block, so what comes later is not hindered. For cliffs take at least 2, since they are broader than one tile.

---

### 444

> **They ask:** Which size in the lobby is `LUDIKRIS_MAP`?

**Vitruvius:** Ludicrous, 480 tiles on each side.

---

### 445

> **They ask:** What are the least and the most objects with number_of_objects 2 and group_variance 3?

**Vitruvius:** 1 and 4. Downwards the whole variation counts, though never below one; upwards it is one less, so 2 + 3 - 1 = 4.

---

### 446

> **They ask:** Where is the middle of a Miniature map in tiles?

**Vitruvius:** At 40 40, for the map is 80 tiles wide. In hundredths, as `land_position` wants it, the middle is 50 50 on every map.

---

### 447

> **They ask:** how much wood does nomad_resources add

**Vitruvius:** The price of a Town Center: usually 275 wood and 100 stone. Definitive Edition adds the true price for each civilization, so the Incas receive 85 stone instead of 100.

---

### 448

> **They ask:** Scatter 8 groups of 4 gold over the map: 30 tiles or more from the players, 26 from each other, at least 2 tiles from any tree.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object GOLD {
  number_of_groups 8
  number_of_objects 4
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 30
  temp_min_distance_group_placement 26
  avoid_forest_zone 2
}
```

`temp_min_distance_group_placement 26` ends with this block, so what comes later is not hindered.

---

### 449

> **They ask:** Give every player four sheep together, 12 to 17 tiles from the town, measured in a circle, never locked in behind trees, and behind the town, seen from the middle.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object SHEEP {
  number_of_objects 4
  set_loose_grouping
  group_placement_radius 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 17
  set_circular_placement
  require_path 1
  find_closest_to_map_edge
}
```

`require_path 1` asks for a mostly straight way from the town. `find_closest_to_map_edge` draws it away from the enemy.

---

### 450

> **They ask:** Do long comments slow down my map?

**Vitruvius:** A little. The game reads every letter, comments and unused branches too. In an ordinary map you will not notice it; in one of a million letters it is worth clearing out.

---

### 451

> **They ask:** 8 players, Large map, land_percent 80 for the player lands. How big is one player's land?

**Vitruvius:** 10% of the map, about 4,840 tiles. The 80% are shared among the 8, and Large has 48,400 tiles. Borders and neighbours may leave less.

---

### 452

> **They ask:** My shallows across the river have gaps in them

**Vitruvius:** Your variation is larger than the radius. Where the lot falls badly the width drops below zero, and that piece stays deep water. Write `terrain_size WATER 3 1` rather than `terrain_size WATER 1 3`.

---

### 453

> **They ask:** I wanted many woods and got a single one.
> ```rms
> <TERRAIN_GENERATION>
> create_terrain BAMBOO {
>   base_terrain GRASS
>   land_percent 16
>   spacing_to_other_terrain_types 3
> }
> ```

**Vitruvius:** Without `number_of_clumps` there is only one clump, and it takes all the tiles. Divide them:

```rms
<TERRAIN_GENERATION>
create_terrain BAMBOO {
  base_terrain GRASS
  land_percent 16
  number_of_clumps 40
  spacing_to_other_terrain_types 3
}
```

---

### 454

> **They ask:** What does border_fuzziness do?

**Vitruvius:** It says how strictly a land obeys its borders. 100 gives a straight edge, 20 is usual, 2 a torn one, and at 0 the land ignores its borders altogether.

---

### 455

> **They ask:** I gave my wonder 40000 hitpoints and it vanishes at once

**Vitruvius:** 32,767 is the most that an object can bear; above it, it is destroyed at once. Keep well below, for upgrades and civilization bonuses are added later.

---

### 456

> **They ask:** Which side of the map is top_border?

**Vitruvius:** The sides are those of the slanted map: left is the southwest edge, right the northeast, top the northwest, bottom the southeast. Each number is a percentage of the map that the land keeps free from that edge.

---

### 457

> **They ask:** With `#const SIDE 144`, what is `(SIDE / 4)`?

**Vitruvius:** 36.

---

### 458

> **They ask:** I have a round land with base_elevation but the hill is square

**Vitruvius:** That is a fault of the game: the whole square under a `set_circular_base` is raised. Zetnus gives the remedy, `land_conformity 99` in the same land.

---

### 459

> **They ask:** Is min_connected_tiles useful?

**Vitruvius:** No. It should keep groups off tiny islands and clearings, but it drives everything to the top left of the map. Zetnus advises `max_distance_to_other_zones` or `avoid_forest_zone` instead.

---

### 460

> **They ask:** One relic per player, 28 to 33 tiles from the town, measured in a circle, at least 8 tiles from the edge of the map, on the side towards the middle of the map. how do I write that

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object RELIC {
  number_of_objects 1
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 28
  max_distance_to_players 33
  set_circular_placement
  min_distance_to_map_edge 8
  find_closest_to_map_center
}
```

Of all allowed tiles `find_closest_to_map_center` takes the one nearest to the middle.

---

### 461

> **They ask:** I have number_of_clumps 10 and number_of_tiles 1500 with set_scale_by_size for my forests. What does a Normal map get?

**Vitruvius:** 10 of them, as written, and each larger: 1,500 × 4.0 = 6,000 tiles, divided by 10, is about 600 each.

---

### 462

> **They ask:** Do tabs and line breaks matter in an .rms file?

**Vitruvius:** Only to human eyes. Spaces, tabs and new lines are all mere separators, and a whole map could stand on one line. What does matter is that something separates the words: `{` and `}` need a space beside them as much as names do.

---

### 463

> **They ask:** One boar per player, 18 to 26 tiles from the town, measured in a circle, at least 8 tiles from the edge of the map, only on ground that belongs to the player's own land, 3 tiles from its edge. how do I write that

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object BOAR {
  number_of_objects 1
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 18
  max_distance_to_players 26
  set_circular_placement
  min_distance_to_map_edge 8
  avoid_other_land_zones 3
}
```

`avoid_other_land_zones` holds it on the land; without the word it may lie beyond. `set_circular_placement` makes the distances a circle; otherwise they are a square.

---

### 464

> **They ask:** Which size in the lobby is `MEDIUM_MAP`?

**Vitruvius:** Medium, 168 tiles on each side.

---

### 465

> **They ask:** The game crashes when this map is made.
> ```rms
> <LAND_GENERATION>
> create_land {
>   terrain_type WATER
>   land_percent 2
>   land_position 100 100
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

**Vitruvius:** `land_position 100 100` lies at or beyond the edge. With objects placed on that land by its number, this brings the game down. Move it inside:

```rms
<LAND_GENERATION>
create_land {
  terrain_type WATER
  land_percent 2
  land_position 95 95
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

### 466

> **They ask:** Can I put a dock on dry land or a fish in the grass?

**Vitruvius:** In Definitive Edition, with `ignore_terrain_restrictions`. It works only for things tied to a land, by `set_place_for_every_player` or `place_on_specific_land_id`.

---

### 467

> **They ask:** Is ai_info_map_type CUSTOM still right?

**Vitruvius:** Not since September 2026: `CUSTOM` was taken out of the game's list of names then. In the same update the computer players began to heed the type you name. So name the map that yours is most like, as in `ai_info_map_type NOMAD 1 0 0`, or leave the line out if there is none.

---

### 468

> **They ask:** How many lakes do I get on Medium with number_of_clumps 6 and number_of_tiles 600, scaled by groups?

**Vitruvius:** About 16, of some 100 tiles each. Medium is 2.8 times the measure of 100 by 100, and for terrains `set_scale_by_groups` multiplies both the number and the tiles: 6 × 2.8 = 16.8, and 600 × 2.8 = 1,680 tiles in all.

---

### 469

> **They ask:** BOAR never appears with this.
> ```rms
> <OBJECTS_GENERATION>
> create_object BOAR {
>   number_of_objects 1
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 22
>   max_distance_to_players 16
> }
> ```

**Vitruvius:** The distances are turned round: at least 22 and at most 16 leaves no tile. Exchange them.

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

### 470

> **They ask:** the official maps use both set_scale_by_size and set_scale_by_groups, should i?

**Vitruvius:** They exclude each other, and only the last one counts. Many official maps do write both, but it gains them nothing. For terrains `set_scale_by_groups` already scales number and tiles together.

---

### 471

> **They ask:** how much gold should each player get near the town

**Vitruvius:** For each player: 7 gold at 10 tiles or more, then 4 at 18 and 4 at 21. Stone: 5 at 12, 4 at 16. Six berry bushes at 10. Four sheep at about 7 and two pairs further out, two boars from 16, three or four deer at 14 to 24. Two trees at 4 to 5 tiles and three at 6 to 8.

---

### 472

> **They ask:** This land stays flat.
> ```rms
> <LAND_GENERATION>
> create_land {
>   terrain_type DIRT
>   land_percent 6
>   land_position 50 50
>   base_elevation 3
> }
> ```

**Vitruvius:** `base_elevation` needs the section `<ELEVATION_GENERATION>`, even an empty one.

```rms
<LAND_GENERATION>
create_land {
  terrain_type DIRT
  land_percent 6
  land_position 50 50
  base_elevation 3
}

<ELEVATION_GENERATION>
```

---

### 473

> **They ask:** islands map but the land is all connected
> ```rms
> <LAND_GENERATION>
> base_terrain WATER
> create_player_lands {
>   terrain_type GRASS
>   land_percent 50
>   zone 4
>   other_zone_avoidance_distance 8
> }
> ```

**Vitruvius:** `zone 4` puts all players into one zone, and lands of one zone grow together. Leave the line out, and each has a zone of its own.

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

### 474

> **They ask:** How can I see where my connections run?

**Vitruvius:** Paint them: `default_terrain_replacement ICE` in the block turns every tile of the way to ice. Generate, look, and take it out again.

---

### 475

> **They ask:** Two neutral CASTLE buildings that pass to whoever has units beside them, as often as it happens. They must not be destroyed.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object CASTLE {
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

### 476

> **They ask:** avoid_forest_zone is set, yet part of my gold sticks in the trees

**Vitruvius:** With `set_tight_grouping` most of these rules are asked only of the middle of the group. Raise the distance by the breadth of the group, or use `set_loose_grouping`, where each member obeys for itself.

---

### 477

> **They ask:** Can I rename an animal in my map?

**Vitruvius:** Yes, with the number of a text that the game already has. Nine are named for you, `STRING_ALLIGATOR` among them:

```rms
<PLAYER_SETUP>
effect_amount GAIA_SET_ATTRIBUTE DLC_CROCODILE ATTR_NAME_ID STRING_ALLIGATOR
```

---

### 478

> **They ask:** how do I make loom cheaper on my map

**Vitruvius:** The game gives no technology a name in map scripts. Name it yourself first; Loom is 22:

```rms
#const RI_LOOM 22

<PLAYER_SETUP>
effect_amount SET_TECH_COST RI_LOOM AMOUNT_GOLD 10
```

---

### 479

> **They ask:** How do I put sheep under the town center?

**Vitruvius:** Simply there: in Definitive Edition no trick is needed any more.

```rms
<OBJECTS_GENERATION>
create_object TOWN_CENTER {
  set_place_for_every_player
  max_distance_to_players 0
}
create_object SHEEP {
  number_of_objects 4
  set_place_for_every_player
  max_distance_to_players 0
  force_placement
}
```

---

[Next page](guide_v1_04.md)
