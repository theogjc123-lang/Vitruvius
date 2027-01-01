# From the book of Zetnus: laws, sums, mendings and wishes, page 2 of 6

### 160

> **They ask:** I need a block: four sheep together for each player, 12 to 16 tiles from the town. They should lie never locked in behind trees and only on ground that belongs to the player's own land, 3 tiles from its edge.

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
  require_path 1
  avoid_other_land_zones 3
}
```

`require_path 1` asks for a mostly straight way from the town. `avoid_other_land_zones` holds it on the land; without the word it may lie beyond.

---

### 161

> **They ask:** What must I multiply by when something scales with the map on Massive?

**Vitruvius:** By about 7.6. The measure is a map of 100 by 100, which has 10,000 tiles, and Massive has 76,176.

---

### 162

> **They ask:** The editor crashes when I test my map with make_indestructible

**Vitruvius:** A known fault of "test map" in the scenario editor. Start a real single-player game instead, or take the word out while you test there.

---

### 163

> **They ask:** if KING_OF_THE_HILL is always true on my map

**Vitruvius:** That name was a type of map, not the mode of the game, and types of maps are always true. In September 2026 it was taken out of the game altogether. The mode is `KING_OT_HILL`, and its odd spelling is the game's own.

---

### 164

> **They ask:** I want neutral guards, but the first scout takes them over

**Vitruvius:** Add `set_gaia_unconvertible` after `set_gaia_object_only`. They then stay with Gaia and fight whoever comes near. The scenario editor does not show it; test in a true game.

---

### 165

> **They ask:** What is the difference between terrain_mask 1 and terrain_mask 2?

**Vitruvius:** Both blend two terrains. With `terrain_mask 1` the new one lies on top and is only paint: the old ground keeps its trees, its rules and its colour on the minimap. With `terrain_mask 2` the new one lies below and gives all of these itself. For patches of dirt on grass, take 1.

---

### 166

> **They ask:** One boar per player, 18 to 24 tiles from the town, measured in a circle, with an open way to it from the town, on the side towards the middle of the map. how do I write that

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object BOAR {
  number_of_objects 1
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 18
  max_distance_to_players 24
  set_circular_placement
  require_path 1
  find_closest_to_map_center
}
```

`require_path 1` asks for a mostly straight way from the town. Of all allowed tiles `find_closest_to_map_center` takes the one nearest to the middle.

---

### 167

> **They ask:** place_on_specific_land_id 21 finds no land
> ```rms
> <PLAYER_SETUP>
> direct_placement
>
> <LAND_GENERATION>
> create_land {
>   terrain_type DIRT
>   land_percent 5
>   land_position 50 20
>   land_id 21
>   assign_to_player 3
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
  land_position 50 20
  assign_to_player 3
  land_id 21
}
```

---

### 168

> **They ask:** What is force_nomad_treaty?

**Vitruvius:** A peace at the beginning of a nomad game. Nobody can fight, and nobody can build within 10 tiles of another's Town Center, until every player has one or five minutes are past. It is for Definitive Edition only.

```rms
<PLAYER_SETUP>
nomad_resources
force_nomad_treaty
```

---

### 169

> **They ask:** I need a block: four deer together for each player, 15 to 21 tiles from the town, measured in a circle. They should lie only on ground that belongs to the player's own land, 3 tiles from its edge and never locked in behind trees.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object DEER {
  number_of_objects 4
  set_loose_grouping
  group_placement_radius 4
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 15
  max_distance_to_players 21
  set_circular_placement
  avoid_other_land_zones 3
  require_path 1
}
```

`avoid_other_land_zones` holds it on the land; without the word it may lie beyond. `require_path 1` asks for a mostly straight way from the town. `set_circular_placement` makes the distances a circle; otherwise they are a square.

---

### 170

> **They ask:** How many tiles wide is a Incredible map, and what is it called in a script?

**Vitruvius:** 360 by 360 tiles, 129,600 in all. Its only label is `MAPSIZE_INCREDIBLE`, and it appears in the lobby only with the launch option MORE_MAP_SIZES.

---

### 171

> **They ask:** How do I keep forests away from cliffs?

**Vitruvius:** `spacing_to_other_terrain_types` does it, for under each cliff lies a terrain of its own. 2 or 3 leaves a passage to walk through.

---

### 172

> **They ask:** Give every player four stone mines in one pile, 15 to 20 tiles from the town, measured in a circle, at least 6 tiles from the edge of the map, and only on ground that belongs to the player's own land, 4 tiles from its edge.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object STONE {
  number_of_objects 4
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 15
  max_distance_to_players 20
  set_circular_placement
  min_distance_to_map_edge 6
  avoid_other_land_zones 4
}
```

`avoid_other_land_zones` holds it on the land; without the word it may lie beyond. In a tight group such distances are asked of its middle, so the outermost may lie a little nearer.

---

### 173

> **They ask:** Whoever loses their last villager loses the game.

**Vitruvius:** ```rms
<PLAYER_SETUP>
guard_state VILLAGER_CLASS AMOUNT_GOLD 0 1
```

The 1 at the end means defeat when it is gone. A script can have only one `guard_state`.

---

### 174

> **They ask:** What must I multiply by when something scales with the map on Normal?

**Vitruvius:** By about 4.0. The measure is a map of 100 by 100, which has 10,000 tiles, and Normal has 40,000.

---

### 175

> **They ask:** stone disappears after the RELIC block
> ```rms
> <OBJECTS_GENERATION>
> create_object RELIC {
>   number_of_objects 5
>   set_gaia_object_only
>   min_distance_to_players 25
>   min_distance_group_placement 40
> }
> create_object STONE {
>   number_of_groups 6
>   number_of_objects 3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 30
> }
> ```

**Vitruvius:** `min_distance_group_placement 40` binds everything that comes after it, so the stone must also stay 40 tiles away and finds no room. The form with `temp_` ends with its block.

```rms
<OBJECTS_GENERATION>
create_object RELIC {
  number_of_objects 5
  set_gaia_object_only
  min_distance_to_players 25
  temp_min_distance_group_placement 40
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

### 176

> **They ask:** 2 to 4 terraced cliffs, 18 to 24 tiles long, of ordinary shape, at least 9 tiles from water.

**Vitruvius:** ```rms
<CLIFF_GENERATION>
cliff_type CT_TERRACE
min_number_of_cliffs 2
max_number_of_cliffs 5
min_length_of_cliff 5
max_length_of_cliff 7
cliff_curliness 20
min_terrain_distance 3
```

Lengths and distances are in pieces of cliff: length 5 is 18 tiles, and a distance of 3 is 9. The largest number is never drawn, so I wrote 5.

---

### 177

> **They ask:** Which size in the lobby is `SMALL_MAP`?

**Vitruvius:** Small, 144 tiles on each side.

---

### 178

> **They ask:** Can percent_chance 0 still happen?

**Vitruvius:** If it stands first, yes, now and then. It is a fault of the game. Delete the branch instead of setting it to 0.

---

### 179

> **They ask:** Two neutral BARRACKS buildings that pass to whoever has units beside them, as often as it happens. They must not be destroyed.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object BARRACKS {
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

### 180

> **They ask:** min_number_of_cliffs 4, max_number_of_cliffs 11. How many cliffs can appear?

**Vitruvius:** 4 to 10. The upper number itself is never drawn. If you want 11 to be possible, write 12.

---

### 181

> **They ask:** With `#const SIDE 168`, what is `(SIDE / 12)`?

**Vitruvius:** 14.

---

### 182

> **They ask:** I want 5 relics. Nobody owns them. At least 25 tiles from every town and 38 tiles apart, 2 tiles clear of the woods.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object RELIC {
  number_of_objects 5
  set_gaia_object_only
  min_distance_to_players 25
  temp_min_distance_group_placement 38
  avoid_forest_zone 2
}
```

`temp_min_distance_group_placement 38` ends with this block, so what comes later is not hindered.

---

### 183

> **They ask:** I get one giant forest instead of many

**Vitruvius:** `number_of_clumps` is missing, and without it there is one. Write for instance `number_of_clumps 40`, and the tiles are divided among 40 forests. If they still run together, add more spacing or lower the share of the land.

---

### 184

> **They ask:** Scatter 8 groups of 4 gold over the map: 35 tiles or more from the players, 38 from each other, at least 10 tiles from the edge of the map and at least 3 tiles from any cliff.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object GOLD {
  number_of_groups 8
  number_of_objects 4
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 35
  temp_min_distance_group_placement 38
  min_distance_to_map_edge 10
  avoid_cliff_zone 3
}
```

`temp_min_distance_group_placement 38` ends with this block, so what comes later is not hindered. For cliffs take at least 2, since they are broader than one tile.

---

### 185

> **They ask:** what does beach_terrain do

**Vitruvius:** Look at `beach_terrain`. It sets what lies between your new terrain and the water, and if that is no beach, docks cannot be built there. Name a true beach such as `DLC_BEACH2`, or leave it out for the ordinary `BEACH`.

---

### 186

> **They ask:** Where is the middle of a Huge map in tiles?

**Vitruvius:** At 120 120, for the map is 240 tiles wide. In hundredths, as `land_position` wants it, the middle is 50 50 on every map.

---

### 187

> **They ask:** base_size 9: how big is the square?

**Vitruvius:** 19 by 19, so 361 tiles: 9 to each side of the middle tile, and the middle itself.

---

### 188

> **They ask:** I wanted many woods and got a single one.
> ```rms
> <TERRAIN_GENERATION>
> create_terrain PINE_FOREST {
>   base_terrain GRASS
>   land_percent 14
>   spacing_to_other_terrain_types 3
> }
> ```

**Vitruvius:** Without `number_of_clumps` there is only one clump, and it takes all the tiles. Divide them:

```rms
<TERRAIN_GENERATION>
create_terrain PINE_FOREST {
  base_terrain GRASS
  land_percent 14
  number_of_clumps 24
  spacing_to_other_terrain_types 3
}
```

---

### 189

> **They ask:** I am adding behavior_version 1 to an old map. The land has base_size 9 and number_of_tiles 0. What must I write to keep its size?

**Vitruvius:** `number_of_tiles 361`. The base of 19 by 19 is 361 tiles, which used to come on top and is now included. 0 + 361 = 361.

---

### 190

> **They ask:** Can I use set_zone_by_team in create_land?

**Vitruvius:** Do not. There it always gives the zone of player 1's team, whoever owns the land. It belongs in `create_player_lands`. In a `create_land` write the number with `zone`.

---

### 191

> **They ask:** what are the three numbers after ai_info_map_type

**Vitruvius:** Only if your map begins without Town Centers or has forests closed like Michi. After the map type come three yes-or-no numbers: nomad, Michi, and show the type, of which the last works only in UserPatch. If your map is like no other, leave the line out. Older scripts write `CUSTOM` as the type, but that name left the game in September 2026.

---

### 192

> **They ask:** This block places no STONE.
> ```rms
> <OBJECTS_GENERATION>
> create_object STONE {
>   number_of_objects 5
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 20
>   max_distance_to_players 14
>   set_tight_grouping
> }
> ```

**Vitruvius:** The distances are turned round: at least 20 and at most 14 leaves no tile. Exchange them.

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

### 193

> **They ask:** My forests have both scalings, as in the official maps. Is that right?
> ```rms
> <TERRAIN_GENERATION>
> create_terrain FOREST {
>   base_terrain DIRT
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
  base_terrain DIRT
  land_percent 15
  number_of_clumps 12
  set_scale_by_groups
}
```

---

### 194

> **They ask:** How many objects fit into a group with group_placement_radius 2?

**Vitruvius:** At most 25, for the group has 5 by 5 tiles and each object takes one. Whatever goes beyond that is not placed.

---

### 195

> **They ask:** The neutral castles join whoever finds them.
> ```rms
> <OBJECTS_GENERATION>
> create_object CASTLE {
>   number_of_objects 3
>   set_gaia_object_only
>   min_distance_to_players 40
> }
> ```

**Vitruvius:** That is the custom with everything of Gaia's. `set_gaia_unconvertible` keeps them hostile; it must stand below `set_gaia_object_only`. The editor does not show it, so test in a real game.

```rms
<OBJECTS_GENERATION>
create_object CASTLE {
  number_of_objects 3
  set_gaia_object_only
  set_gaia_unconvertible
  min_distance_to_players 40
}
```

---

### 196

> **They ask:** How do I connect only player 3 with player 5?

**Vitruvius:** By their zones. Lands of `create_player_lands` have the number of the player less 10, so -7 and -5:

```rms
<CONNECTION_GENERATION>
create_connect_land_zones -7 -5 {
  replace_terrain GRASS ROAD
  replace_terrain WATER SHALLOW
}
```

This is for Definitive Edition, and it holds only if you gave those lands no `zone` yourself.

---

### 197

> **They ask:** What does `(10 - 4 / 2)` give in a map script?

**Vitruvius:** 3. The game goes from left to right: 10 - 4 is 6, and then / 2 makes 3. At school it would be 8.

---

### 198

> **They ask:** What are the least and the most objects with number_of_objects 6 and group_variance 3?

**Vitruvius:** 3 and 8. Downwards the whole variation counts; upwards it is one less, so 6 + 3 - 1 = 8.

---

### 199

> **They ask:** What must I multiply by when something scales with the map on Colossal?

**Vitruvius:** By about 10.2. The measure is a map of 100 by 100, which has 10,000 tiles, and Colossal has 102,400.

---

### 200

> **They ask:** Woods of PINE_FOREST on GRASS: 12 percent of the map in 28 pieces, 3 tiles between them and other ground, 9 from WATER, and 12 from the towns.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
create_terrain PINE_FOREST {
  base_terrain GRASS
  land_percent 12
  number_of_clumps 28
  spacing_to_other_terrain_types 3
  spacing_to_specific_terrain WATER 9
  set_avoid_player_start_areas 12
}
```

`spacing_to_specific_terrain` is for the one ground that needs more room than the rest. Water must already be there when the woods are laid.

---

### 201

> **They ask:** I can't find my map in the scenario list

**Vitruvius:** An `.rms` is no scenario. Choose "Random Map" as the game, and set the map style to "Custom". There it stands.

---

### 202

> **They ask:** I want 5 groups of 2 wolves. Nobody owns them. At least 40 tiles from every town and 32 tiles apart, at least 5 tiles from the edge of the map and at least 4 tiles from any tree.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object WOLF {
  number_of_groups 5
  number_of_objects 2
  set_loose_grouping
  set_gaia_object_only
  min_distance_to_players 40
  temp_min_distance_group_placement 32
  min_distance_to_map_edge 5
  avoid_forest_zone 4
}
```

`temp_min_distance_group_placement 32` ends with this block, so what comes later is not hindered.

---

### 203

> **They ask:** forest grows under the town center
> ```rms
> <TERRAIN_GENERATION>
> create_terrain FOREST {
>   base_terrain GRASS
>   land_percent 20
>   number_of_clumps 30
> }
> ```

**Vitruvius:** Nothing keeps the trees away from the players. `set_avoid_player_start_areas` does; the number is the distance in tiles and is read by Definitive Edition only.

```rms
<TERRAIN_GENERATION>
create_terrain FOREST {
  base_terrain GRASS
  land_percent 20
  number_of_clumps 30
  set_avoid_player_start_areas 15
}
```

---

### 204

> **They ask:** what sizes does override_map_size allow

**Vitruvius:** No. `override_map_size` takes 36 to 480 and pulls anything else back to those limits. The map is always square.

---

### 205

> **They ask:** My towns are full of trees at the start.
> ```rms
> <TERRAIN_GENERATION>
> create_terrain BAMBOO {
>   base_terrain GRASS
>   land_percent 16
>   number_of_clumps 40
> }
> ```

**Vitruvius:** Nothing keeps the trees away from the players. `set_avoid_player_start_areas` does; the number is the distance in tiles and is read by Definitive Edition only.

```rms
<TERRAIN_GENERATION>
create_terrain BAMBOO {
  base_terrain GRASS
  land_percent 16
  number_of_clumps 40
  set_avoid_player_start_areas 15
}
```

---

### 206

> **They ask:** math expressions order of operations rms

**Vitruvius:** 20, not 14. The game reckons from left to right and knows no precedence. Write the multiplication first: `(3 * 4 + 2)`.

---

### 207

> **They ask:** Give every player seven gold mines in one pile, 13 to 19 tiles from the town, at least 4 tiles from any cliff, and never locked in behind trees.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 13
  max_distance_to_players 19
  avoid_cliff_zone 4
  require_path 1
}
```

For cliffs take at least 2, since they are broader than one tile. `require_path 1` asks for a mostly straight way from the town. In a tight group such distances are asked of its middle, so the outermost may lie a little nearer.

---

### 208

> **They ask:** What is a normal value for circle_radius?

**Vitruvius:** About 40 is what you get without it. 20 brings the players close to the centre, and 50 or more drives them to the edges and corners. A second number gives the variation: 0 is a perfect circle, and about 20 is the ordinary scatter.

---

### 209

> **They ask:** Where on my screen is land_position 20 80?

**Vitruvius:** In the south, at the bottom. 0 0 is the west corner, 99 0 north, 99 99 east, 0 99 south.

---

### 210

> **They ask:** Quick way to switch off the second half of my script while testing?

**Vitruvius:** Write `/*` alone where it should stop, and never close it. All that follows is passed over. Remember to take it out again.

---

### 211

> **They ask:** Can I put land_id into create_player_lands?

**Vitruvius:** You can, but those lands then no longer count as the players' own, and `set_place_for_every_player` finds nothing there. It serves for false player lands, such as a pond between every two players. Your real towns must go without it.

---

### 212

> **They ask:** My second connection ignores the first one in DE

**Vitruvius:** In Definitive Edition every connection sees the ground as it was before the first. `accumulate_connections` at the head of `<CONNECTION_GENERATION>` changes that, and the second may build on the first: a broad gap through the forest, then a road inside it.

---

### 213

> **They ask:** I have number_of_clumps 6 and number_of_tiles 600 with set_scale_by_size for my lakes. What does a Medium map get?

**Vitruvius:** 6 of them, as written, and each larger: 600 × 2.8 = 1,680 tiles, divided by 6, is about 280 each.

---

### 214

> **They ask:** I have number_of_clumps 4 and number_of_tiles 400 with set_scale_by_size for my lakes. What does a Small map get?

**Vitruvius:** 4 of them, as written, and each larger: 400 × 2.1 = 840 tiles, divided by 4, is about 210 each.

---

### 215

> **They ask:** How large does a land become with base_size 8 and number_of_tiles 400?

**Vitruvius:** 689 tiles: the base of 289 and 400 more. With `behavior_version 1` the base is counted in, and the land has 400.

---

### 216

> **They ask:** With `#const SIDE 220`, what is `(SIDE / 20)`?

**Vitruvius:** 11.

---

### 217

> **They ask:** The walls stand around the middle of the map.
> ```rms
> <OBJECTS_GENERATION>
> create_object FORTIFIED_WALL {
>   set_place_for_every_player
>   min_distance_to_players 18
>   max_distance_to_players 18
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
create_object FORTIFIED_WALL {
  set_place_for_every_player
  min_distance_to_players 18
  max_distance_to_players 18
}
```

---

### 218

> **They ask:** How many objects fit into a group with group_placement_radius 5?

**Vitruvius:** At most 121, for the group has 11 by 11 tiles and each object takes one. Whatever goes beyond that is not placed.

---

### 219

> **They ask:** A perfectly round place of DESERT in the middle, 15 tiles across.

**Vitruvius:** ```rms
<LAND_GENERATION>
create_land {
  terrain_type DESERT
  land_position 50 50
  base_size 7
  set_circular_base
  number_of_tiles 0
}
```

It does not grow, so only its base is seen: 7 tiles on each side of the middle one.

---

### 220

> **They ask:** land_percent 100 in create_terrain does not cover everything. Why?

**Vitruvius:** It makes only as many clumps as you allow, and without a number that is one. It also replaces only the `base_terrain` that you name. To cover all of a ground, add `number_of_clumps 9320`.

---

### 221

> **They ask:** How many DEER will a Huge map have with number_of_groups 2, number_of_objects 2 and set_scaling_to_map_size?

**Vitruvius:** About 11 groups of 2, so near 22. Only the groups are multiplied: 2 × 5.8 = 11.6. It can be fewer if they do not all find room.

---

### 222

> **They ask:** I want 5 groups of 4 deer. Nobody owns them. At least 25 tiles from every town and 26 tiles apart, at least 2 tiles from any tree.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object DEER {
  number_of_groups 5
  number_of_objects 4
  set_loose_grouping
  set_gaia_object_only
  min_distance_to_players 25
  temp_min_distance_group_placement 26
  avoid_forest_zone 2
}
```

`temp_min_distance_group_placement 26` ends with this block, so what comes later is not hindered.

---

### 223

> **They ask:** Which size in the lobby is `HUGE_MAP`?

**Vitruvius:** Large, 220 tiles on each side. The old labels run one step ahead of the lobby here, so do not trust the sound of the word.

---

### 224

> **They ask:** Two of my FOREST blocks grow into each other, even with spacing

**Vitruvius:** `spacing_to_other_terrain_types` means other terrains, and a forest is not another terrain to a forest. Make the first one of a placeholder that you use nowhere else, let the second keep away from it, and turn the placeholder into forest at the end. Or make the two of different trees.

---

### 225

> **They ask:** Two neutral MONASTERY buildings that pass to whoever has units beside them, as often as it happens. They must not be destroyed.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object MONASTERY {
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

### 226

> **They ask:** My gold forms a long thin line instead of a pile

**Vitruvius:** Add `group_placement_radius 2` beside `set_tight_grouping`. It holds the group to five tiles by five.

---

### 227

> **They ask:** How many objects fit into a group with group_placement_radius 1?

**Vitruvius:** At most 9, for the group has 3 by 3 tiles and each object takes one. Whatever goes beyond that is not placed.

---

### 228

> **They ask:** I want cliffs to stay at least 9 tiles from water. What number?

**Vitruvius:** `min_terrain_distance 3`. It is counted in pieces of cliff, and each is 3 tiles: 3 × 3 = 9.

---

### 229

> **They ask:** Where is the middle of a Giant map in tiles?

**Vitruvius:** At 126 126, for the map is 252 tiles wide. In hundredths, as `land_position` wants it, the middle is 50 50 on every map.

---

### 230

> **They ask:** I asked for hills of height 7 but they are only bumps, and most are in the south.
> ```rms
> <ELEVATION_GENERATION>
> create_elevation 7 {
>   base_terrain GRASS
>   number_of_tiles 400
>   number_of_clumps 20
> }
> ```

**Vitruvius:** 400 tiles for 20 hills make 20 each, far too few for seven steps. Give them more ground, and put in `enable_balanced_elevation` against the leaning to the south.

```rms
<ELEVATION_GENERATION>
create_elevation 7 {
  base_terrain GRASS
  number_of_tiles 6000
  number_of_clumps 20
  enable_balanced_elevation
}
```

---

### 231

> **They ask:** is clumping_factor the same for lands and terrains

**Vitruvius:** For lands the ordinary value is 8, and 11 to 40 makes them rounder, while under 10 they become irregular. For terrains it is 20, and there only about 0 to 25 is useful. Below zero both grow like snakes.

---

### 232

> **They ask:** I want cliffs to stay at least 3 tiles from water. What number?

**Vitruvius:** `min_terrain_distance 1`. It is counted in pieces of cliff, and each is 3 tiles: 1 × 3 = 3.

---

### 233

> **They ask:** other_zone_avoidance_distance is set but my island touches the next one

**Vitruvius:** Both lands must have it. If only one does, they may meet. And when the two numbers differ, the smaller one counts.

---

### 234

> **They ask:** Scatter 8 groups of 4 gold over the map: 40 tiles or more from the players, 38 from each other, at least 2 tiles from any cliff.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object GOLD {
  number_of_groups 8
  number_of_objects 4
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 40
  temp_min_distance_group_placement 38
  avoid_cliff_zone 2
}
```

`temp_min_distance_group_placement 38` ends with this block, so what comes later is not hindered. For cliffs take at least 2, since they are broader than one tile.

---

### 235

> **They ask:** After I added relics with min_distance_group_placement 40 my other objects are gone

**Vitruvius:** That distance binds all later objects too, and 40 tiles around each relic leave nothing free. Use `temp_min_distance_group_placement 40` for the relics, which ends with the block.

---

### 236

> **They ask:** How long is a cliff of length 8?

**Vitruvius:** 27 tiles. Length 3 is 12 tiles, and each further piece adds 3. It may be shorter if it runs out of space.

---

### 237

> **They ask:** With `#const SIDE 200`, what is `(SIDE / 10)`?

**Vitruvius:** 20.

---

### 238

> **They ask:** no error message but half my map is missing, why

**Vitruvius:** Because its reader forgives everything. What it does not understand, or cannot place, it passes over in silence and goes on. So a missing forest is often a misspelt word. Test after every few lines, and you will know which line was at fault.

---

### 239

> **They ask:** What does behavior_version 1 change?

**Vitruvius:** How the size of a land is counted. In the old way the square under the land, set by `base_size`, comes on top of `number_of_tiles` or `land_percent`. With `behavior_version 1` it is included, so the lands become smaller. To keep an old size, add the square to your number: (2 × base_size + 1)².

---

### 240

> **They ask:** direct_placement made my player positions chaotic

**Vitruvius:** In Definitive Edition `direct_placement` switches off the circle, and `create_player_lands` then throws its lands down at random. Use one or the other: either drop `direct_placement`, or give every player a `create_land` of his own with `assign_to_player` and `land_position`.

---

### 241

> **They ask:** How large does a land become with base_size 3 and number_of_tiles 100?

**Vitruvius:** 149 tiles: the base of 49 and 100 more. With `behavior_version 1` the base is counted in, and the land has 100.

---

### 242

> **They ask:** I need a block: one relic for each player, 25 to 33 tiles from the town. It should lie never locked in behind trees and only on ground that belongs to the player's own land, 3 tiles from its edge.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object RELIC {
  number_of_objects 1
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 25
  max_distance_to_players 33
  require_path 1
  avoid_other_land_zones 3
}
```

`require_path 1` asks for a mostly straight way from the town. `avoid_other_land_zones` holds it on the land; without the word it may lie beyond.

---

### 243

> **They ask:** Do I have to restart the game after changing my map script?

**Vitruvius:** No. Keep the script and the scenario editor open side by side, save, and press "generate map" again. Use the same seed while you hunt a fault, and then change the seed to see whether it is truly gone.

---

### 244

> **They ask:** There are no walls at all.
> ```rms
> <OBJECTS_GENERATION>
> create_object TOWN_CENTER {
>   set_place_for_every_player
>   max_distance_to_players 0
> }
> create_object PALISADE_WALL {
>   set_place_for_every_player
>   min_distance_to_players 20
> }
> ```

**Vitruvius:** Walls need both distances. Set them equal and the wall stands in a square of 20, with its gates.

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

### 245

> **They ask:** I need a block: four stone mines in one pile for each player, 16 to 21 tiles from the town. They should lie with an open way to it from the town and at least 10 tiles from the edge of the map.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object STONE {
  number_of_objects 4
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 16
  max_distance_to_players 21
  require_path 1
  min_distance_to_map_edge 10
}
```

`require_path 1` asks for a mostly straight way from the town. In a tight group such distances are asked of its middle, so the outermost may lie a little nearer.

---

### 246

> **They ask:** Neutral WOLF should lie between 25 and 50 tiles from the towns, but it is everywhere.
> ```rms
> <OBJECTS_GENERATION>
> create_object WOLF {
>   number_of_groups 8
>   number_of_objects 3
>   set_loose_grouping
>   set_gaia_object_only
>   min_distance_to_players 25
>   max_distance_to_players 50
> }
> ```

**Vitruvius:** Without `set_place_for_every_player` the greatest distance has no meaning: there is no one town to measure from. Place it for each player.

```rms
<OBJECTS_GENERATION>
create_object WOLF {
  number_of_groups 8
  number_of_objects 3
  set_loose_grouping
  set_gaia_object_only
  min_distance_to_players 25
  set_place_for_every_player
  max_distance_to_players 50
}
```

---

### 247

> **They ask:** Scatter 5 groups of 4 deer, counted for a map of 100 by 100, over the map, more of them on larger maps: 35 tiles or more from the players, 26 from each other, at least 2 tiles from any cliff.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object DEER {
  number_of_groups 5
  number_of_objects 4
  set_loose_grouping
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_to_players 35
  temp_min_distance_group_placement 26
  avoid_cliff_zone 2
}
```

`temp_min_distance_group_placement 26` ends with this block, so what comes later is not hindered. For cliffs take at least 2, since they are broader than one tile. `set_scaling_to_map_size` multiplies the groups, not what is in each.

---

### 248

> **They ask:** What should base_terrain in LAND_GENERATION be?

**Vitruvius:** What you want to see wherever no land reaches. Water for islands and rivers, a forest for closed maps, grass or dirt for open ones. If you leave it out, it is `GRASS`.

---

### 249

> **They ask:** My create_player_lands has land_percent 100. How much does each of 8 players get on a Huge map?

**Vitruvius:** 12.5% of the map, about 7,200 tiles. The 100% are shared among the 8, and Huge has 57,600 tiles. Borders and neighbours may leave less.

---

### 250

> **They ask:** How many GOLD will a Medium map have with number_of_groups 3, number_of_objects 4 and set_scaling_to_map_size?

**Vitruvius:** About 8 groups of 4, so near 32. Only the groups are multiplied: 3 × 2.8 = 8.4. It can be fewer if they do not all find room.

---

### 251

> **They ask:** What is (2 + 3 * 4) in a map script?

**Vitruvius:** 20, not 14. The game reckons from left to right and knows no precedence. Write the multiplication first: `(3 * 4 + 2)`.

---

### 252

> **They ask:** What are the least and the most objects with number_of_objects 4 and group_variance 1?

**Vitruvius:** 3 and 4. Downwards the whole variation counts; upwards it is one less, so 4 + 1 - 1 = 4.

---

### 253

> **They ask:** I need a block: one relic for each player, 28 to 33 tiles from the town, measured in a circle. It should lie at least 6 tiles from the edge of the map and with an open way to it from the town.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object RELIC {
  number_of_objects 1
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 28
  max_distance_to_players 33
  set_circular_placement
  min_distance_to_map_edge 6
  require_path 1
}
```

`require_path 1` asks for a mostly straight way from the town. `set_circular_placement` makes the distances a circle; otherwise they are a square.

---

### 254

> **They ask:** My direct_placement map only gives the first 4 players a base

**Vitruvius:** Count your `create_land` blocks. Each player needs his own, from `assign_to_player 1` to `assign_to_player 8`. Whoever has none starts somewhere at random without your resources.

---

### 255

> **They ask:** Cover the DESERT with DIRT2 wherever the height is 4 to 7.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
create_terrain DIRT2 {
  base_terrain DESERT
  land_percent 100
  number_of_clumps 9320
  height_limits 4 7
}
```

Both ends of `height_limits` count. The many clumps are needed, or only one piece is laid.

---

### 256

> **They ask:** I want cliffs to stay at least 5 tiles from water. What number?

**Vitruvius:** `min_terrain_distance 2`. It is counted in pieces of cliff, and each is 3 tiles: 2 × 3 = 6. There is nothing between, so you get a little more than you asked.

---

### 257

> **They ask:** Woods of PALM_DESERT on DESERT: 18 percent of the map in 20 pieces, 4 tiles between them and other ground, 6 from WATER, and 12 from the towns.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
create_terrain PALM_DESERT {
  base_terrain DESERT
  land_percent 18
  number_of_clumps 20
  spacing_to_other_terrain_types 4
  spacing_to_specific_terrain WATER 6
  set_avoid_player_start_areas 12
}
```

`spacing_to_specific_terrain` is for the one ground that needs more room than the rest. Water must already be there when the woods are laid.

---

### 258

> **They ask:** Paint some patches of DIRT2 over DESERT, 18 percent, without changing what the ground does or how it looks on the minimap.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
create_terrain DIRT2 {
  base_terrain DESERT
  land_percent 18
  number_of_clumps 40
  terrain_mask 1
}
```

`terrain_mask 1` lays it on top as mere paint; the ground below keeps its rules and its colour.

---

### 259

> **They ask:** What are the least and the most objects with number_of_objects 5 and group_variance 2?

**Vitruvius:** 3 and 6. Downwards the whole variation counts; upwards it is one less, so 5 + 2 - 1 = 6.

---

### 260

> **They ask:** Paint some patches of GRASS2 over DIRT, 22 percent, without changing what the ground does or how it looks on the minimap.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
create_terrain GRASS2 {
  base_terrain DIRT
  land_percent 22
  number_of_clumps 56
  terrain_mask 1
}
```

`terrain_mask 1` lays it on top as mere paint; the ground below keeps its rules and its colour.

---

### 261

> **They ask:** What must I multiply by when something scales with the map on Huge?

**Vitruvius:** By about 5.8. The measure is a map of 100 by 100, which has 10,000 tiles, and Huge has 57,600.

---

### 262

> **They ask:** Four gold mines in one pile per player, 13 to 19 tiles from the town, measured in a circle, at least 12 tiles from the edge of the map, only on ground that belongs to the player's own land, 2 tiles from its edge. how do I write that

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object GOLD {
  number_of_objects 4
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 13
  max_distance_to_players 19
  set_circular_placement
  min_distance_to_map_edge 12
  avoid_other_land_zones 2
}
```

`avoid_other_land_zones` holds it on the land; without the word it may lie beyond. `set_circular_placement` makes the distances a circle; otherwise they are a square. In a tight group such distances are asked of its middle, so the outermost may lie a little nearer.

---

### 263

> **They ask:** Whoever holds a Monument should slowly receive food.

**Vitruvius:** ```rms
<PLAYER_SETUP>
guard_state MONUMENT AMOUNT_FOOD 20 2
```

The 2 at the end means income while it stands, and 20 gives 0.2. A script can have only one `guard_state`.

---

### 264

> **They ask:** How high can base_elevation be?

**Vitruvius:** Up to 16 in Definitive Edition, though above 7 the ground may be drawn badly on some screens. Before it, 7 was the most. Up to 9 the slope lies in the ground around the land; what is higher climbs inside the land itself and takes its room.

---

### 265

> **They ask:** Are there animals that give gold?

**Vitruvius:** The foxes: the Red Fox, 1955, and the Arctic Fox, 1958. Each holds 35 gold, and the villager need not carry it home.

---

### 266

> **They ask:** What does "restart" do when I test my map in single player?

**Vitruvius:** It makes the map anew from the same seed, but with the script as you have saved it since. For another seed begin a new game.

---

### 267

> **They ask:** How many patches of dirt do I get on Huge with number_of_clumps 15 and number_of_tiles 900, scaled by groups?

**Vitruvius:** About 87, of some 60 tiles each. Huge is 5.8 times the measure of 100 by 100, and for terrains `set_scale_by_groups` multiplies both the number and the tiles: 15 × 5.8 = 87, and 900 × 5.8 = 5,220 tiles in all.

---

### 268

> **They ask:** What are the least and the most objects with number_of_objects 7 and group_variance 3?

**Vitruvius:** 4 and 9. Downwards the whole variation counts; upwards it is one less, so 7 + 3 - 1 = 9.

---

### 269

> **They ask:** One relic per player, 24 to 29 tiles from the town, at least 8 tiles from the edge of the map, on the safe side, towards the edge of the map. how do I write that

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object RELIC {
  number_of_objects 1
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 24
  max_distance_to_players 29
  min_distance_to_map_edge 8
  find_closest_to_map_edge
}
```

`find_closest_to_map_edge` draws it away from the enemy.

---

### 270

> **They ask:** create_connect_same_land_zones connects lands of every zone. Bug?

**Vitruvius:** It promises more than it does: it works exactly like `create_connect_all_lands`. To choose by zone use `create_connect_land_zones` with two numbers, in Definitive Edition.

---

### 271

> **They ask:** Four gold mines in one pile per player, 16 to 24 tiles from the town, measured in a circle, only on ground that belongs to the player's own land, 4 tiles from its edge, never locked in behind trees. how do I write that

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object GOLD {
  number_of_objects 4
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 16
  max_distance_to_players 24
  set_circular_placement
  avoid_other_land_zones 4
  require_path 1
}
```

`avoid_other_land_zones` holds it on the land; without the word it may lie beyond. `require_path 1` asks for a mostly straight way from the town. In a tight group such distances are asked of its middle, so the outermost may lie a little nearer.

---

### 272

> **They ask:** How many forests do I get on Normal with number_of_clumps 10 and number_of_tiles 1500, scaled by groups?

**Vitruvius:** About 40, of some 150 tiles each. Normal is 4.0 times the measure of 100 by 100, and for terrains `set_scale_by_groups` multiplies both the number and the tiles: 10 × 4.0 = 40, and 1,500 × 4.0 = 6,000 tiles in all.

---

### 273

> **They ask:** This block places no FORAGE.
> ```rms
> <OBJECTS_GENERATION>
> create_object FORAGE {
>   number_of_objects 6
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 10
>   set_tight_grouping
> }
> ```

**Vitruvius:** The distances are turned round: at least 12 and at most 10 leaves no tile. Exchange them.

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

### 274

> **They ask:** How should I scatter extra gold on an islands map?

**Vitruvius:** Not by chance over the map, or one island becomes rich and another poor. Give each player the same additional amount with `set_place_for_every_player`, and put the rest on a neutral island in the middle.

---

### 275

> **They ask:** I deleted a random block at the end and now the whole map looks different with the same seed

**Vitruvius:** All the lots come from one urn. If you take out one drawing, the others may fall differently, even those before it. It is no fault in your script.

---

### 276

> **They ask:** I added behavior_version 1 and all my lands shrank

**Vitruvius:** How the size of a land is counted. In the old way the square under the land, set by `base_size`, comes on top of `number_of_tiles` or `land_percent`. With `behavior_version 1` it is included, so the lands become smaller. To keep an old size, add the square to your number: (2 × base_size + 1)².

---

### 277

> **They ask:** What are the least and the most objects with number_of_objects 3 and group_variance 3?

**Vitruvius:** 1 and 5. Downwards the whole variation counts, though never below one; upwards it is one less, so 3 + 3 - 1 = 5.

---

### 278

> **They ask:** Since I spread out the RELIC objects, the stone is missing.
> ```rms
> <OBJECTS_GENERATION>
> create_object RELIC {
>   number_of_objects 7
>   set_gaia_object_only
>   min_distance_to_players 25
>   min_distance_group_placement 35
> }
> create_object STONE {
>   number_of_groups 6
>   number_of_objects 3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 30
> }
> ```

**Vitruvius:** `min_distance_group_placement 35` binds everything that comes after it, so the stone must also stay 35 tiles away and finds no room. The form with `temp_` ends with its block.

```rms
<OBJECTS_GENERATION>
create_object RELIC {
  number_of_objects 7
  set_gaia_object_only
  min_distance_to_players 25
  temp_min_distance_group_placement 35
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

### 279

> **They ask:** Which scaling should I use for forests?

**Vitruvius:** `set_scale_by_groups`. For terrains it multiplies both the clumps and the tiles, so a large map has more forests of the same size. `set_scale_by_size` keeps their number and makes each of them larger.

---

### 280

> **They ask:** Paint some patches of GRASS3 over GRASS2, 15 percent, without changing what the ground does or how it looks on the minimap.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
create_terrain GRASS3 {
  base_terrain GRASS2
  land_percent 15
  number_of_clumps 40
  terrain_mask 1
}
```

`terrain_mask 1` lays it on top as mere paint; the ground below keeps its rules and its colour.

---

### 281

> **They ask:** do distance rules apply to every object in a group

**Vitruvius:** With `set_tight_grouping` most of these rules are asked only of the middle of the group. Raise the distance by the breadth of the group, or use `set_loose_grouping`, where each member obeys for itself.

---

### 282

> **They ask:** order of land_id and assign_to_player

**Vitruvius:** Write `land_id` after `assign_to_player`. The other way round, the assignment wipes the number away.

---

### 283

> **They ask:** min_number_of_cliffs 7, max_number_of_cliffs 13. How many cliffs can appear?

**Vitruvius:** 7 to 12. The upper number itself is never drawn. If you want 13 to be possible, write 14.

---

### 284

> **They ask:** I asked for hills of height 7 but they are only bumps, and most are in the south.
> ```rms
> <ELEVATION_GENERATION>
> create_elevation 7 {
>   base_terrain DIRT3
>   number_of_tiles 400
>   number_of_clumps 14
> }
> ```

**Vitruvius:** 400 tiles for 14 hills make 28 each, far too few for seven steps. Give them more ground, and put in `enable_balanced_elevation` against the leaning to the south.

```rms
<ELEVATION_GENERATION>
create_elevation 7 {
  base_terrain DIRT3
  number_of_tiles 4200
  number_of_clumps 14
  enable_balanced_elevation
}
```

---

### 285

> **They ask:** What does guard_state do?

**Vitruvius:** It ties defeat, a small income, or both to one kind of object. Here whoever loses the King is beaten, in any game mode:

```rms
<PLAYER_SETUP>
guard_state KING AMOUNT_GOLD 0 1
```

Only one `guard_state` may stand in a script.

---

### 286

> **They ask:** How many objects fit into a group with group_placement_radius 3?

**Vitruvius:** At most 49, for the group has 7 by 7 tiles and each object takes one. Whatever goes beyond that is not placed.

---

### 287

> **They ask:** Four deer together per player, 16 to 20 tiles from the town, measured in a circle, not within 4 tiles of a cliff, only on ground that belongs to the player's own land, 4 tiles from its edge. how do I write that

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object DEER {
  number_of_objects 4
  set_loose_grouping
  group_placement_radius 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 16
  max_distance_to_players 20
  set_circular_placement
  avoid_cliff_zone 4
  avoid_other_land_zones 4
}
```

For cliffs take at least 2, since they are broader than one tile. `avoid_other_land_zones` holds it on the land; without the word it may lie beyond. `set_circular_placement` makes the distances a circle; otherwise they are a square.

---

### 288

> **They ask:** Give every player six berry bushes together, 14 to 22 tiles from the town, measured in a circle, with an open way to it from the town, and 4 tiles clear of the woods.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object FORAGE {
  number_of_objects 6
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 22
  set_circular_placement
  require_path 1
  avoid_forest_zone 4
}
```

`require_path 1` asks for a mostly straight way from the town. `set_circular_placement` makes the distances a circle; otherwise they are a square. In a tight group such distances are asked of its middle, so the outermost may lie a little nearer.

---

### 289

> **They ask:** Can I have an inner and an outer ring of player lands with two circle_radius values?

**Vitruvius:** No. Only the last `circle_radius` counts, for all player lands. Different borders do not help either, for all the lands stay in one circle. For two rings, place each land yourself with `direct_placement`.

---

### 290

> **They ask:** What is the largest number a #const can hold?

**Vitruvius:** 16,777,216. Above it Definitive Edition keeps it only inexactly.

---

### 291

> **They ask:** My old map has no forests in DE

**Vitruvius:** Perhaps `create_terrain` names no `base_terrain`. For some years Definitive Edition did not take grass by itself. The update of February 2026 mended that, but write `base_terrain GRASS` all the same: it costs nothing and is safe everywhere.

---

### 292

> **They ask:** How do I pick a random number in a map script?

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

### 293

> **They ask:** 4 to 7 brown cliffs, 15 to 33 tiles long, nearly straight, at least 6 tiles from water.

**Vitruvius:** ```rms
<CLIFF_GENERATION>
cliff_type CT_DESERT
min_number_of_cliffs 4
max_number_of_cliffs 8
min_length_of_cliff 4
max_length_of_cliff 10
cliff_curliness 10
min_terrain_distance 2
```

Lengths and distances are in pieces of cliff: length 4 is 15 tiles, and a distance of 2 is 6. The largest number is never drawn, so I wrote 8.

---

### 294

> **They ask:** set_flat_terrain_only does nothing
> ```rms
> <TERRAIN_GENERATION>
> create_terrain SNOW {
>   base_terrain GRASS
>   land_percent 100
>   number_of_clumps 9320
>   set_flat_terrain_only
> }
> ```

**Vitruvius:** `set_flat_terrain_only` takes its distance from `spacing_to_other_terrain_types`, and without one it does nothing.

```rms
<TERRAIN_GENERATION>
create_terrain SNOW {
  base_terrain GRASS
  land_percent 100
  number_of_clumps 9320
  spacing_to_other_terrain_types 3
  set_flat_terrain_only
}
```

---

### 295

> **They ask:** What is second_object good for?

**Vitruvius:** It sets a second thing on the same tile as the first. That is how a villager stands on a farm, or a cow under the Town Center. And it breaks rules of ground: an invisible placeholder that may stand anywhere carries an object that otherwise could not.

---

### 296

> **They ask:** How many forests do I get on Tiny with number_of_clumps 8 and number_of_tiles 1000, scaled by groups?

**Vitruvius:** About 11, of some 125 tiles each. Tiny is 1.4 times the measure of 100 by 100, and for terrains `set_scale_by_groups` multiplies both the number and the tiles: 8 × 1.4 = 11.2, and 1,000 × 1.4 = 1,400 tiles in all.

---

### 297

> **They ask:** Neutral deer everywhere, but none within 21 tiles of a gold mine.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object GOLD {
  number_of_objects 5
  set_gaia_object_only
  min_distance_to_players 25
  temp_min_distance_group_placement 30
  actor_area 78
  actor_area_radius 21
}
create_object DEER {
  number_of_objects 12
  set_gaia_object_only
  min_distance_to_players 30
  avoid_actor_area 78
}
```

Each gold mine carries an area of 21 tiles, and `avoid_actor_area` keeps out of all that bear the number 78. So the gold mines must be placed first.

---

### 298

> **They ask:** Why do tournament nomad maps leave out force_nomad_treaty?

**Vitruvius:** Because the treaty betrays you. Its border of 10 tiles is visible on explored ground, so an enemy Town Center is easily found. Tournaments prefer a rule against early villager fights.

---

### 299

> **They ask:** How many STONE will a Small map have with number_of_groups 5, number_of_objects 3 and set_scaling_to_map_size?

**Vitruvius:** About 10 groups of 3, so near 30. Only the groups are multiplied: 5 × 2.1 = 10.5. It can be fewer if they do not all find room.

---

### 300

> **They ask:** set_tight_grouping with houses places nothing

**Vitruvius:** Tight means side by side on neighbouring tiles, and a house covers more than one. Use `set_loose_grouping` with a wide `group_placement_radius`.

---

### 301

> **They ask:** I want 20 SHEEP on a few tiles, but only 9 come.
> ```rms
> <OBJECTS_GENERATION>
> create_object SHEEP {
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
create_object SHEEP {
  number_of_objects 20
  set_place_for_every_player
  max_distance_to_players 1
  force_placement
}
```

---

### 302

> **They ask:** Player 2 does not stand where I put them.
> ```rms
> <LAND_GENERATION>
> create_land {
>   terrain_type DIRT
>   land_percent 5
>   land_position 80 50
>   assign_to_player 2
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
  land_position 80 50
  assign_to_player 2
}
```

---

### 303

> **They ask:** What must I multiply by when something scales with the map on Enormous?

**Vitruvius:** By about 9.0. The measure is a map of 100 by 100, which has 10,000 tiles, and Enormous has 90,000.

---

### 304

> **They ask:** Whoever loses their King loses the game.

**Vitruvius:** ```rms
<PLAYER_SETUP>
guard_state KING AMOUNT_GOLD 0 1
```

The 1 at the end means defeat when it is gone. Each player must start with one, or is beaten at once. A script can have only one `guard_state`.

---

### 305

> **They ask:** How large should avoid_cliff_zone be?

**Vitruvius:** At least 2. A cliff is broader than its tile, and with 1 your gold still leans on the rock. Count one more than the gap that you want.

---

### 306

> **They ask:** How do I put deer right at the edge of the woods?

**Vitruvius:** `place_on_forest_zone`. It allows only tiles with trees and those beside them. It is for Definitive Edition.

---

### 307

> **They ask:** players on one island instead of separate ones

**Vitruvius:** Use `create_player_lands` on water, with `other_zone_avoidance_distance` and without any `zone`. Each player's land then has a zone of its own, and lands of different zones keep their distance. With the same `zone` for all they grow together.

---

### 308

> **They ask:** min_number_of_cliffs 3, max_number_of_cliffs 5. How many cliffs can appear?

**Vitruvius:** 3 to 4, that is 3 or 4. The upper number itself is never drawn. If you want 5 to be possible, write 6.

---

### 309

> **They ask:** min_distance_to_players 30: how far away can the object really be at the corner of that square?

**Vitruvius:** About 42 tiles. The distance is a square, and its corners lie farther out than its sides. With `set_circular_placement` it is 30 in every direction.

---

### 310

> **They ask:** Where do I put my .rms file on Windows with the Steam version of DE?

**Vitruvius:** In `Users\<you>\Games\Age of Empires 2 DE\<a long number>\resources\_common\random-map-scripts`. The last folders do not exist at first; make them. In the game the map is under "Custom".

---

### 311

> **They ask:** How wide is terrain_size GRASS 1 0?

**Vitruvius:** Three tiles: the one in the middle and one to each side. 0 makes a path of one tile, and 2 makes five. The second number is the variation, which makes the edge ragged.

---

### 312

> **They ask:** Scatter 8 groups of 4 gold, counted for a map of 100 by 100, over the map, more of them on larger maps: 30 tiles or more from the players, 26 from each other, at least 8 tiles from the edge of the map.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object GOLD {
  number_of_groups 8
  number_of_objects 4
  set_tight_grouping
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_to_players 30
  temp_min_distance_group_placement 26
  min_distance_to_map_edge 8
}
```

`temp_min_distance_group_placement 26` ends with this block, so what comes later is not hindered. `set_scaling_to_map_size` multiplies the groups, not what is in each.

---

### 313

> **They ask:** How do I put stone walls around every player?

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

### 314

> **They ask:** I assigned lands to 8 players. What happens in a 1v1?

**Vitruvius:** The six lands without a player are simply not made, and their ground stays what it was. So you need no `if` for it. But think whether places 1 and 2 are fair to each other when only these two are taken.

---

### 315

> **They ask:** what does terrain_mask do

**Vitruvius:** Both blend two terrains. With `terrain_mask 1` the new one lies on top and is only paint: the old ground keeps its trees, its rules and its colour on the minimap. With `terrain_mask 2` the new one lies below and gives all of these itself. For patches of dirt on grass, take 1.

---

### 316

> **They ask:** How can I see where an object is allowed to spawn?

**Vitruvius:** Place far too many of it: `number_of_objects 9320`, and no grouping. Every tile that remains empty is forbidden by one of your conditions. Then set the true number again.

---

### 317

> **They ask:** A round hill of DESERT in the middle, flat on top, 15 tiles across and raised by 4.

**Vitruvius:** ```rms
<LAND_GENERATION>
create_land {
  terrain_type DESERT
  land_position 50 50
  base_size 7
  set_circular_base
  number_of_tiles 0
  base_elevation 4
  land_conformity 99
}

<ELEVATION_GENERATION>
```

Without `land_conformity 99` the whole square beneath the circle would be raised, by a fault of the game. The empty section must stand, or nothing is raised.

---

### 318

> **They ask:** I used spacing_to_specific_terrain FOREST inside create_terrain FOREST and got single trees

**Vitruvius:** A terrain must not avoid itself: the second tile already flees from the first, so only single tiles remain. Name only other terrains there.

---

### 319

> **They ask:** does number_of_objects 3.7 round up

**Vitruvius:** It depends on the word. Most take whole numbers only and cut off what follows the point, so `number_of_objects 3.7` is 3. Definitive Edition accepts fractions in some, among them `land_percent`, `land_position`, the four borders, `circle_radius` and `terrain_cost`.

---

### 320

> **They ask:** Should I use land_conformity?

**Vitruvius:** Avoid it. It is meant to hold a land to the shape of its base, but it is faulty, and the makers themselves advise against it. `clumping_factor` with a larger `base_size` does most of the work. The one use Zetnus recommends is `land_conformity 99` on a raised round land.

---

[Next page](guide_v1_03.md)
