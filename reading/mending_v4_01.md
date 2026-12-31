# The giant workshop: a drawing that cannot be drawn, and the mended one, page 1 of 2

### 1

> **They ask:** We draw the land of a map. The wish: japan. cherry trees if the game has them, islands, bamboo, narrow passes. make it a big one with lots of variety
> This layout is The Four Provinces: four large islands close together, and the open sea around them
> The plan says of the lands: water everywhere, one land for each player, and four large islands close together, and the open sea around them
> The plan says of the roads and fords: ships and shallows between the lands
>
> The ground everywhere is WATER. Say in two to eight lines what is drawn on it, and a program will work out every point. The kinds of line:
> - `line TERRAIN width 4 through 0 30, 50 50, 99 70`
> - `ring TERRAIN width 3 radius 24 around 50 50 gaps 4`
> - `spot TERRAIN radius 8 at 50 50`
> - `edge TERRAIN depth 15 from north`
>
> Any line may also end with `height 3` for high ground or `rough 4` for a ragged edge. Places are two numbers from 0 to 99: `0 0` is the west corner, `99 0` the north corner, `99 99` the east corner, `0 99` the south corner, `50 50` the middle. A later line lies over an earlier one. Terrains: WATER, DEEP_WATER, SHALLOW, BEACH, GRASS, GRASS3, DIRT, DIRT3, DESERT, SNOW, ICE, ROAD, FOREST, PINE_FOREST, SNOW_FOREST, PALM_DESERT (a palm wood), JUNGLE, BAMBOO, MEDITERRANEAN_FOREST, DLC_MANGROVEFOREST, DLC_FORESTDEAD, LEAVES, GRASS_SNOW, DIRT_SNOW, DLC_CRACKED, ROAD2. Leave open ground for eight towns, and a ford or a gap wherever water would part the players.
>
> This is a drawing for another map, an island in the middle of the sea, and four small ones around it, to show the form:
> ```draw
> spot GRASS radius 9 at 50 50 rough 4
> spot GRASS radius 4 at 50 22
> spot GRASS radius 4 at 78 50
> spot GRASS radius 4 at 50 78
> spot GRASS radius 4 at 22 50
> ```
>
> Give one ```draw block for this layout, and no words outside it.

**Vitruvius:** ```draw
spot GRASS at 50 31 rough 3
spot GRASS radius 7 at 69 50 rough 3
spot GRASS radius 7 at 50 69 rough 3
spot GRASS radius 7 at 31 50 rough 3
```

> **They ask:** The program cannot draw this yet:
> - `spot GRASS at 50 31 rough 3` is not complete. Write it like this: `spot TERRAIN radius 8 at 50 50`
>
> Write the whole drawing again with these things mended.

**Vitruvius:** ```draw
spot GRASS radius 7 at 50 31 rough 3
spot GRASS radius 7 at 69 50 rough 3
spot GRASS radius 7 at 50 69 rough 3
spot GRASS radius 7 at 31 50 rough 3
```

---

### 2

> **They ask:** We draw the land of a map. The wish: Steppe empires, Mongols etc. Mostly wide open, but not boring!! No forests you have to chop through.
> This layout is The Khan's Road: one road from the northwest side to the southeast side with a great camp of trampled earth halfway
> The plan says of the lands: grass everywhere, one land for each player, and one road from the northwest side to the southeast side with a great camp of trampled earth halfway
> The plan says of the roads and fords: all players can reach each other on foot
>
> The ground everywhere is GRASS. Say in two to eight lines what is drawn on it, and a program will work out every point. The kinds of line:
> - `line TERRAIN width 4 through 0 30, 50 50, 99 70`
> - `ring TERRAIN width 3 radius 24 around 50 50 gaps 4`
> - `spot TERRAIN radius 8 at 50 50`
> - `edge TERRAIN depth 15 from north`
>
> Any line may also end with `height 3` for high ground or `rough 4` for a ragged edge. Places are two numbers from 0 to 99: `0 0` is the west corner, `99 0` the north corner, `99 99` the east corner, `0 99` the south corner, `50 50` the middle. A later line lies over an earlier one. Terrains: WATER, DEEP_WATER, SHALLOW, BEACH, GRASS, GRASS3, DIRT, DIRT3, DESERT, SNOW, ICE, ROAD, FOREST, PINE_FOREST, SNOW_FOREST, PALM_DESERT (a palm wood), JUNGLE, BAMBOO, MEDITERRANEAN_FOREST, DLC_MANGROVEFOREST, DLC_FORESTDEAD, LEAVES, GRASS_SNOW, DIRT_SNOW, DLC_CRACKED, ROAD2. Leave open ground for eight towns, and a ford or a gap wherever water would part the players.
>
> This is a drawing for another map, a river from corner to corner with two fords, to show the form:
> ```draw
> line WATER width 4 through 0 30, 30 42, 50 50, 70 58, 99 70
> spot SHALLOW radius 4 at 30 42
> spot SHALLOW radius 4 at 70 58
> ```
>
> Give one ```draw block for this layout, and no words outside it.

**Vitruvius:** ```draw
line HILL width 3 through 50 0, 46 30, 54 70, 50 99
spot DIRT radius 10 at 50 50 rough 4
```

> **They ask:** The program cannot draw this yet:
> - `HILL` is no terrain that we know
>
> Write the whole drawing again with these things mended.

**Vitruvius:** ```draw
line DIRT width 3 through 50 0, 46 30, 54 70, 50 99
spot DIRT radius 10 at 50 50 rough 4
```

---

### 3

> **They ask:** We draw the land of a map. The wish: The Crusades. Dry hills, coast, great sieges. I want at least one map where water is what we fight for.
> This layout is The Pilgrim Road: a road from the southwest side to the northeast side, with a well of water at the halfway house
> The plan says of the lands: desert everywhere, one land for each player, and a road from the southwest side to the northeast side, with a well of water at the halfway house
> The plan says of the roads and fords: all players can reach each other on foot
>
> The ground everywhere is DESERT. Say in two to eight lines what is drawn on it, and a program will work out every point. The kinds of line:
> - `line TERRAIN width 4 through 0 30, 50 50, 99 70`
> - `ring TERRAIN width 3 radius 24 around 50 50 gaps 4`
> - `spot TERRAIN radius 8 at 50 50`
> - `edge TERRAIN depth 15 from north`
>
> Any line may also end with `height 3` for high ground or `rough 4` for a ragged edge. Places are two numbers from 0 to 99: `0 0` is the west corner, `99 0` the north corner, `99 99` the east corner, `0 99` the south corner, `50 50` the middle. A later line lies over an earlier one. Terrains: WATER, DEEP_WATER, SHALLOW, BEACH, GRASS, GRASS3, DIRT, DIRT3, DESERT, SNOW, ICE, ROAD, FOREST, PINE_FOREST, SNOW_FOREST, PALM_DESERT (a palm wood), JUNGLE, BAMBOO, MEDITERRANEAN_FOREST, DLC_MANGROVEFOREST, DLC_FORESTDEAD, LEAVES, GRASS_SNOW, DIRT_SNOW, DLC_CRACKED, ROAD2. Leave open ground for eight towns, and a ford or a gap wherever water would part the players.
>
> This is a drawing for another map, an island in the middle of the sea, and four small ones around it, to show the form:
> ```draw
> spot GRASS radius 9 at 50 50 rough 4
> spot GRASS radius 4 at 50 22
> spot GRASS radius 4 at 78 50
> spot GRASS radius 4 at 50 78
> spot GRASS radius 4 at 22 50
> ```
>
> Give one ```draw block for this layout, and no words outside it.

**Vitruvius:** ```draw
line ROAD width 2 through 0 52, 30 46, 50 50, 70 54, 99 48
spot ROAD2 at 50 50
spot WATER radius 2 at 50 50
```

> **They ask:** The program cannot draw this yet:
> - `spot ROAD2 at 50 50` is not complete. Write it like this: `spot TERRAIN radius 8 at 50 50`
>
> Write the whole drawing again with these things mended.

**Vitruvius:** ```draw
line ROAD width 2 through 0 52, 30 46, 50 50, 70 54, 99 48
spot ROAD2 radius 5 at 50 50
spot WATER radius 2 at 50 50
```

---

### 4

> **They ask:** We draw the land of a map. The wish: Africa: savannah, the great river Niger, deserts. Lions and elephants everywhere please. Many layouts.
> This layout is The Salt Caravans: desert with three small wells in a line from north to south and a track between them
> The plan says of the lands: desert everywhere, one land for each player, and desert with three small wells in a line from north to south and a track between them
> The plan says of the roads and fords: all players can reach each other on foot
>
> The ground everywhere is DESERT. Say in two to eight lines what is drawn on it, and a program will work out every point. The kinds of line:
> - `line TERRAIN width 4 through 0 30, 50 50, 99 70`
> - `ring TERRAIN width 3 radius 24 around 50 50 gaps 4`
> - `spot TERRAIN radius 8 at 50 50`
> - `edge TERRAIN depth 15 from north`
>
> Any line may also end with `height 3` for high ground or `rough 4` for a ragged edge. Places are two numbers from 0 to 99: `0 0` is the west corner, `99 0` the north corner, `99 99` the east corner, `0 99` the south corner, `50 50` the middle. A later line lies over an earlier one. Terrains: WATER, DEEP_WATER, SHALLOW, BEACH, GRASS, GRASS3, DIRT, DIRT3, DESERT, SNOW, ICE, ROAD, FOREST, PINE_FOREST, SNOW_FOREST, PALM_DESERT (a palm wood), JUNGLE, BAMBOO, MEDITERRANEAN_FOREST, DLC_MANGROVEFOREST, DLC_FORESTDEAD, LEAVES, GRASS_SNOW, DIRT_SNOW, DLC_CRACKED, ROAD2. Leave open ground for eight towns, and a ford or a gap wherever water would part the players.
>
> This is a drawing for another map, a river from corner to corner with two fords, to show the form:
> ```draw
> line WATER width 4 through 0 30, 30 42, 50 50, 70 58, 99 70
> spot SHALLOW radius 4 at 30 42
> spot SHALLOW radius 4 at 70 58
> ```
>
> Give one ```draw block for this layout, and no words outside it.

**Vitruvius:** ```draw
line DIRT width 2 from 90 10 to, 50 50, 10 90
spot SHALLOW radius 4 at 70 30
spot SHALLOW radius 4 at 50 50
spot SHALLOW radius 4 at 30 70
```

> **They ask:** The program cannot draw this yet:
> - `line DIRT width 2 from 90 10 to, 50 50, 10 90` is not complete. Write it like this: `line TERRAIN width 4 through 0 30, 50 50, 99 70`
>
> Write the whole drawing again with these things mended.

**Vitruvius:** ```draw
line DIRT width 2 through 90 10, 50 50, 10 90
spot SHALLOW radius 4 at 70 30
spot SHALLOW radius 4 at 50 50
spot SHALLOW radius 4 at 30 70
```

---

### 5

> **They ask:** We draw the land of a map. The wish: incas and jungle. high places, terraces, thin roads. also some maps with no height at all pls
> This layout is The Lost City: a paved city with four roads, deep inside a ring of jungle
> The plan says of the lands: grass everywhere, one land for each player, and a paved city with four roads, deep inside a ring of jungle
> The plan says of the roads and fords: all players can reach each other on foot
>
> The ground everywhere is GRASS. Say in two to eight lines what is drawn on it, and a program will work out every point. The kinds of line:
> - `line TERRAIN width 4 through 0 30, 50 50, 99 70`
> - `ring TERRAIN width 3 radius 24 around 50 50 gaps 4`
> - `spot TERRAIN radius 8 at 50 50`
> - `edge TERRAIN depth 15 from north`
>
> Any line may also end with `height 3` for high ground or `rough 4` for a ragged edge. Places are two numbers from 0 to 99: `0 0` is the west corner, `99 0` the north corner, `99 99` the east corner, `0 99` the south corner, `50 50` the middle. A later line lies over an earlier one. Terrains: WATER, DEEP_WATER, SHALLOW, BEACH, GRASS, GRASS3, DIRT, DIRT3, DESERT, SNOW, ICE, ROAD, FOREST, PINE_FOREST, SNOW_FOREST, PALM_DESERT (a palm wood), JUNGLE, BAMBOO, MEDITERRANEAN_FOREST, DLC_MANGROVEFOREST, DLC_FORESTDEAD, LEAVES, GRASS_SNOW, DIRT_SNOW, DLC_CRACKED, ROAD2. Leave open ground for eight towns, and a ford or a gap wherever water would part the players.
>
> This is a drawing for another map, a ring of forest around a pond, with four gates, to show the form:
> ```draw
> ring FOREST width 4 radius 24 around 50 50 gaps 4
> spot WATER radius 6 at 50 50
> ```
>
> Give one ```draw block for this layout, and no words outside it.

**Vitruvius:** ```draw
ring JUNGLE width 7 radius 23 around 50 50 gaps 4
line ROAD2 width 3 through 30 30, 70 70
line ROAD2 width 3 through 70 30, 30 70
spot ROAD2 at 50 50
```

> **They ask:** The program cannot draw this yet:
> - `spot ROAD2 at 50 50` is not complete. Write it like this: `spot TERRAIN radius 8 at 50 50`
>
> Write the whole drawing again with these things mended.

**Vitruvius:** ```draw
ring JUNGLE width 7 radius 23 around 50 50 gaps 4
line ROAD2 width 3 through 30 30, 70 70
line ROAD2 width 3 through 70 30, 30 70
spot ROAD2 radius 8 at 50 50
```

---

### 6

> **They ask:** We draw the land of a map. The wish: A map pack about the great rivers of the world but as one single map, please. I want a different river every game.
> This layout is The Yellow River: a great bend: the river comes in on the southwest side, climbs to the north and turns back to the southeast side
> The plan says of the lands: dry earth everywhere, one land for each player, and a great bend: the river comes in on the southwest side, climbs to the north and turns back to the southeast side
> The plan says of the roads and fords: all players can reach each other on foot
>
> The ground everywhere is DIRT. Say in two to eight lines what is drawn on it, and a program will work out every point. The kinds of line:
> - `line TERRAIN width 4 through 0 30, 50 50, 99 70`
> - `ring TERRAIN width 3 radius 24 around 50 50 gaps 4`
> - `spot TERRAIN radius 8 at 50 50`
> - `edge TERRAIN depth 15 from north`
>
> Any line may also end with `height 3` for high ground or `rough 4` for a ragged edge. Places are two numbers from 0 to 99: `0 0` is the west corner, `99 0` the north corner, `99 99` the east corner, `0 99` the south corner, `50 50` the middle. A later line lies over an earlier one. Terrains: WATER, DEEP_WATER, SHALLOW, BEACH, GRASS, GRASS3, DIRT, DIRT3, DESERT, SNOW, ICE, ROAD, FOREST, PINE_FOREST, SNOW_FOREST, PALM_DESERT (a palm wood), JUNGLE, BAMBOO, MEDITERRANEAN_FOREST, DLC_MANGROVEFOREST, DLC_FORESTDEAD, LEAVES, GRASS_SNOW, DIRT_SNOW, DLC_CRACKED, ROAD2. Leave open ground for eight towns, and a ford or a gap wherever water would part the players.
>
> This is a drawing for another map, a river from corner to corner with two fords, to show the form:
> ```draw
> line WATER width 4 through 0 30, 30 42, 50 50, 70 58, 99 70
> spot SHALLOW radius 4 at 30 42
> spot SHALLOW radius 4 at 70 58
> ```
>
> Give one ```draw block for this layout, and no words outside it.

**Vitruvius:** ```draw
line WATER width 4 through 0 60, 30 38, 58 34, 70 60, 72 99
spot SHALLOW at 30 38
spot SHALLOW radius 4 at 70 60
```

> **They ask:** The program cannot draw this yet:
> - `spot SHALLOW at 30 38` is not complete. Write it like this: `spot TERRAIN radius 8 at 50 50`
>
> Write the whole drawing again with these things mended.

**Vitruvius:** ```draw
line WATER width 4 through 0 60, 30 38, 58 34, 70 60, 72 99
spot SHALLOW radius 4 at 30 38
spot SHALLOW radius 4 at 70 60
```

---

### 7

> **They ask:** We draw the land of a map. The wish: The Crusades. Dry hills, coast, great sieges. I want at least one map where water is what we fight for.
> This layout is The Olive Hills: five low hills with olive woods between them
> The plan says of the lands: dry earth everywhere, one land for each player, and five low hills with olive woods between them
> The plan says of the roads and fords: all players can reach each other on foot
>
> The ground everywhere is DIRT. Say in two to eight lines what is drawn on it, and a program will work out every point. The kinds of line:
> - `line TERRAIN width 4 through 0 30, 50 50, 99 70`
> - `ring TERRAIN width 3 radius 24 around 50 50 gaps 4`
> - `spot TERRAIN radius 8 at 50 50`
> - `edge TERRAIN depth 15 from north`
>
> Any line may also end with `height 3` for high ground or `rough 4` for a ragged edge. Places are two numbers from 0 to 99: `0 0` is the west corner, `99 0` the north corner, `99 99` the east corner, `0 99` the south corner, `50 50` the middle. A later line lies over an earlier one. Terrains: WATER, DEEP_WATER, SHALLOW, BEACH, GRASS, GRASS3, DIRT, DIRT3, DESERT, SNOW, ICE, ROAD, FOREST, PINE_FOREST, SNOW_FOREST, PALM_DESERT (a palm wood), JUNGLE, BAMBOO, MEDITERRANEAN_FOREST, DLC_MANGROVEFOREST, DLC_FORESTDEAD, LEAVES, GRASS_SNOW, DIRT_SNOW, DLC_CRACKED, ROAD2. Leave open ground for eight towns, and a ford or a gap wherever water would part the players.
>
> This is a drawing for another map, a high ridge with a pass through the middle, to show the form:
> ```draw
> line DIRT width 6 height 4 through 10 90, 30 68, 42 57
> line DIRT width 6 height 4 through 58 43, 70 32, 90 10
> spot DIRT3 radius 5 at 50 50
> ```
>
> Give one ```draw block for this layout, and no words outside it.

**Vitruvius:** ```draw
spot GRASS3 height 2 at 50 50 rough 2
spot GRASS3 radius 5 height 2 at 50 28
spot GRASS3 radius 5 height 2 at 72 50
spot GRASS3 radius 5 height 2 at 50 72
spot GRASS3 radius 5 height 2 at 28 50
spot MEDITERRANEAN_FOREST radius 3 at 39 39
spot MEDITERRANEAN_FOREST radius 3 at 61 39
spot MEDITERRANEAN_FOREST radius 3 at 61 61
spot MEDITERRANEAN_FOREST radius 3 at 39 61
```

> **They ask:** The program cannot draw this yet:
> - `spot GRASS3 height 2 at 50 50 rough 2` is not complete. Write it like this: `spot TERRAIN radius 8 at 50 50`
>
> Write the whole drawing again with these things mended.

**Vitruvius:** ```draw
spot GRASS3 radius 6 height 2 at 50 50 rough 2
spot GRASS3 radius 5 height 2 at 50 28
spot GRASS3 radius 5 height 2 at 72 50
spot GRASS3 radius 5 height 2 at 50 72
spot GRASS3 radius 5 height 2 at 28 50
spot MEDITERRANEAN_FOREST radius 3 at 39 39
spot MEDITERRANEAN_FOREST radius 3 at 61 39
spot MEDITERRANEAN_FOREST radius 3 at 61 61
spot MEDITERRANEAN_FOREST radius 3 at 39 61
```

---

### 8

> **They ask:** We draw the land of a map. The wish: A fantasy world map set, a dark kingdom, elf woods, dwarf hills, that kind of thing. Give every one its own mood.
> This layout is The White Waste: endless snow with a frozen lake toward the west and another toward the east
> The plan says of the lands: snow everywhere, one land for each player, and endless snow with a frozen lake toward the west and another toward the east
> The plan says of the roads and fords: all players can reach each other on foot
>
> The ground everywhere is SNOW. Say in two to eight lines what is drawn on it, and a program will work out every point. The kinds of line:
> - `line TERRAIN width 4 through 0 30, 50 50, 99 70`
> - `ring TERRAIN width 3 radius 24 around 50 50 gaps 4`
> - `spot TERRAIN radius 8 at 50 50`
> - `edge TERRAIN depth 15 from north`
>
> Any line may also end with `height 3` for high ground or `rough 4` for a ragged edge. Places are two numbers from 0 to 99: `0 0` is the west corner, `99 0` the north corner, `99 99` the east corner, `0 99` the south corner, `50 50` the middle. A later line lies over an earlier one. Terrains: WATER, DEEP_WATER, SHALLOW, BEACH, GRASS, GRASS3, DIRT, DIRT3, DESERT, SNOW, ICE, ROAD, FOREST, PINE_FOREST, SNOW_FOREST, PALM_DESERT (a palm wood), JUNGLE, BAMBOO, MEDITERRANEAN_FOREST, DLC_MANGROVEFOREST, DLC_FORESTDEAD, LEAVES, GRASS_SNOW, DIRT_SNOW, DLC_CRACKED, ROAD2. Leave open ground for eight towns, and a ford or a gap wherever water would part the players.
>
> This is a drawing for another map, three lakes with shallow edges, to show the form:
> ```draw
> spot SHALLOW radius 10 at 50 50 rough 3
> spot WATER radius 7 at 50 50 rough 3
> spot SHALLOW radius 7 at 25 50
> spot WATER radius 4 at 25 50
> spot SHALLOW radius 7 at 75 50
> spot WATER radius 4 at 75 50
> ```
>
> Give one ```draw block for this layout, and no words outside it.

**Vitruvius:** ```draw
spot ICE at 34 34 rough 4
spot ICE radius 8 at 66 66 rough 4
```

> **They ask:** The program cannot draw this yet:
> - `spot ICE at 34 34 rough 4` is not complete. Write it like this: `spot TERRAIN radius 8 at 50 50`
>
> Write the whole drawing again with these things mended.

**Vitruvius:** ```draw
spot ICE radius 8 at 34 34 rough 4
spot ICE radius 8 at 66 66 rough 4
```

---

### 9

> **They ask:** We draw the land of a map. The wish: the Silk Road!! deserts mountains oases caravans. lots of maps in one file so it never gets old
> This layout is The Salt Lake: a dead white lake in the middle with a shore of cracked earth
> The plan says of the lands: desert everywhere, one land for each player, and a dead white lake in the middle with a shore of cracked earth
> The plan says of the roads and fords: all players can reach each other on foot
>
> The ground everywhere is DESERT. Say in two to eight lines what is drawn on it, and a program will work out every point. The kinds of line:
> - `line TERRAIN width 4 through 0 30, 50 50, 99 70`
> - `ring TERRAIN width 3 radius 24 around 50 50 gaps 4`
> - `spot TERRAIN radius 8 at 50 50`
> - `edge TERRAIN depth 15 from north`
>
> Any line may also end with `height 3` for high ground or `rough 4` for a ragged edge. Places are two numbers from 0 to 99: `0 0` is the west corner, `99 0` the north corner, `99 99` the east corner, `0 99` the south corner, `50 50` the middle. A later line lies over an earlier one. Terrains: WATER, DEEP_WATER, SHALLOW, BEACH, GRASS, GRASS3, DIRT, DIRT3, DESERT, SNOW, ICE, ROAD, FOREST, PINE_FOREST, SNOW_FOREST, PALM_DESERT (a palm wood), JUNGLE, BAMBOO, MEDITERRANEAN_FOREST, DLC_MANGROVEFOREST, DLC_FORESTDEAD, LEAVES, GRASS_SNOW, DIRT_SNOW, DLC_CRACKED, ROAD2. Leave open ground for eight towns, and a ford or a gap wherever water would part the players.
>
> This is a drawing for another map, three lakes with shallow edges, to show the form:
> ```draw
> spot SHALLOW radius 10 at 50 50 rough 3
> spot WATER radius 7 at 50 50 rough 3
> spot SHALLOW radius 7 at 25 50
> spot WATER radius 4 at 25 50
> spot SHALLOW radius 7 at 75 50
> spot WATER radius 4 at 75 50
> ```
>
> Give one ```draw block for this layout, and no words outside it.

**Vitruvius:** ```draw
spot DLC_CRACKED at 50 50 rough 5
spot SHALLOW radius 11 at 50 50 rough 4
```

> **They ask:** The program cannot draw this yet:
> - `spot DLC_CRACKED at 50 50 rough 5` is not complete. Write it like this: `spot TERRAIN radius 8 at 50 50`
>
> Write the whole drawing again with these things mended.

**Vitruvius:** ```draw
spot DLC_CRACKED radius 18 at 50 50 rough 5
spot SHALLOW radius 11 at 50 50 rough 4
```

---

### 10

> **They ask:** We draw the land of a map. The wish: incas and jungle. high places, terraces, thin roads. also some maps with no height at all pls
> This layout is The Flat Green: jungle groves on ground as flat as a table: eight of them in a wide circle
> The plan says of the lands: grass everywhere, one land for each player, and jungle groves on ground as flat as a table: eight of them in a wide circle
> The plan says of the roads and fords: all players can reach each other on foot
>
> The ground everywhere is GRASS. Say in two to eight lines what is drawn on it, and a program will work out every point. The kinds of line:
> - `line TERRAIN width 4 through 0 30, 50 50, 99 70`
> - `ring TERRAIN width 3 radius 24 around 50 50 gaps 4`
> - `spot TERRAIN radius 8 at 50 50`
> - `edge TERRAIN depth 15 from north`
>
> Any line may also end with `height 3` for high ground or `rough 4` for a ragged edge. Places are two numbers from 0 to 99: `0 0` is the west corner, `99 0` the north corner, `99 99` the east corner, `0 99` the south corner, `50 50` the middle. A later line lies over an earlier one. Terrains: WATER, DEEP_WATER, SHALLOW, BEACH, GRASS, GRASS3, DIRT, DIRT3, DESERT, SNOW, ICE, ROAD, FOREST, PINE_FOREST, SNOW_FOREST, PALM_DESERT (a palm wood), JUNGLE, BAMBOO, MEDITERRANEAN_FOREST, DLC_MANGROVEFOREST, DLC_FORESTDEAD, LEAVES, GRASS_SNOW, DIRT_SNOW, DLC_CRACKED, ROAD2. Leave open ground for eight towns, and a ford or a gap wherever water would part the players.
>
> This is a drawing for another map, a ring of forest around a pond, with four gates, to show the form:
> ```draw
> ring FOREST width 4 radius 24 around 50 50 gaps 4
> spot WATER radius 6 at 50 50
> ```
>
> Give one ```draw block for this layout, and no words outside it.

**Vitruvius:** ```draw
ring JUNGLE width 30 radius 22 around 50 50 gaps 8
```

> **They ask:** The program cannot draw this yet:
> - `ring JUNGLE width 30 radius 22 around 50 50 gaps 8`: width goes from 2 to 20
>
> Write the whole drawing again with these things mended.

**Vitruvius:** ```draw
ring JUNGLE width 7 radius 22 around 50 50 gaps 8
```

---

### 11

> **They ask:** We draw the land of a map. The wish: Greek city-states! seas and mountains, everybody close to the coast, one map with all of it
> This layout is The Hot Gates: a mountain along the northwest side, the sea along the southeast side, and the road between them
> The plan says of the lands: grass everywhere, one land for each player, and a mountain along the northwest side, the sea along the southeast side, and the road between them
> The plan says of the roads and fords: all players can reach each other on foot
>
> The ground everywhere is GRASS. Say in two to eight lines what is drawn on it, and a program will work out every point. The kinds of line:
> - `line TERRAIN width 4 through 0 30, 50 50, 99 70`
> - `ring TERRAIN width 3 radius 24 around 50 50 gaps 4`
> - `spot TERRAIN radius 8 at 50 50`
> - `edge TERRAIN depth 15 from north`
>
> Any line may also end with `height 3` for high ground or `rough 4` for a ragged edge. Places are two numbers from 0 to 99: `0 0` is the west corner, `99 0` the north corner, `99 99` the east corner, `0 99` the south corner, `50 50` the middle. A later line lies over an earlier one. Terrains: WATER, DEEP_WATER, SHALLOW, BEACH, GRASS, GRASS3, DIRT, DIRT3, DESERT, SNOW, ICE, ROAD, FOREST, PINE_FOREST, SNOW_FOREST, PALM_DESERT (a palm wood), JUNGLE, BAMBOO, MEDITERRANEAN_FOREST, DLC_MANGROVEFOREST, DLC_FORESTDEAD, LEAVES, GRASS_SNOW, DIRT_SNOW, DLC_CRACKED, ROAD2. Leave open ground for eight towns, and a ford or a gap wherever water would part the players.
>
> This is a drawing for another map, a high ridge with a pass through the middle, to show the form:
> ```draw
> line DIRT width 6 height 4 through 10 90, 30 68, 42 57
> line DIRT width 6 height 4 through 58 43, 70 32, 90 10
> spot DIRT3 radius 5 at 50 50
> ```
>
> Give one ```draw block for this layout, and no words outside it.

**Vitruvius:** ```draw
line DIRT3 width 8 height 5 from 14 24 to, 50 20, 86 24
edge WATER depth 16 from southeast rough 3
line ROAD width 2 through 0 52, 50 48, 99 52
```

> **They ask:** The program cannot draw this yet:
> - `line DIRT3 width 8 height 5 from 14 24 to, 50 20, 86 24` is not complete. Write it like this: `line TERRAIN width 4 through 0 30, 50 50, 99 70`
>
> Write the whole drawing again with these things mended.

**Vitruvius:** ```draw
line DIRT3 width 8 height 5 through 14 24, 50 20, 86 24
edge WATER depth 16 from southeast rough 3
line ROAD width 2 through 0 52, 50 48, 99 52
```

---

### 12

> **They ask:** We draw the land of a map. The wish: Hannibal's war with Rome, one map with loads of different battlefields. Snow, rivers, dry south, whatever fits.
> This layout is The High Pass: two snowy ridges that leave one road between them from west to east, with relics in the pass
> The plan says of the lands: snow everywhere, one land for each player, and two snowy ridges that leave one road between them from west to east, with relics in the pass
> The plan says of the roads and fords: all players can reach each other on foot
>
> The ground everywhere is SNOW. Say in two to eight lines what is drawn on it, and a program will work out every point. The kinds of line:
> - `line TERRAIN width 4 through 0 30, 50 50, 99 70`
> - `ring TERRAIN width 3 radius 24 around 50 50 gaps 4`
> - `spot TERRAIN radius 8 at 50 50`
> - `edge TERRAIN depth 15 from north`
>
> Any line may also end with `height 3` for high ground or `rough 4` for a ragged edge. Places are two numbers from 0 to 99: `0 0` is the west corner, `99 0` the north corner, `99 99` the east corner, `0 99` the south corner, `50 50` the middle. A later line lies over an earlier one. Terrains: WATER, DEEP_WATER, SHALLOW, BEACH, GRASS, GRASS3, DIRT, DIRT3, DESERT, SNOW, ICE, ROAD, FOREST, PINE_FOREST, SNOW_FOREST, PALM_DESERT (a palm wood), JUNGLE, BAMBOO, MEDITERRANEAN_FOREST, DLC_MANGROVEFOREST, DLC_FORESTDEAD, LEAVES, GRASS_SNOW, DIRT_SNOW, DLC_CRACKED, ROAD2. Leave open ground for eight towns, and a ford or a gap wherever water would part the players.
>
> This is a drawing for another map, a high ridge with a pass through the middle, to show the form:
> ```draw
> line DIRT width 6 height 4 through 10 90, 30 68, 42 57
> line DIRT width 6 height 4 through 58 43, 70 32, 90 10
> spot DIRT3 radius 5 at 50 50
> ```
>
> Give one ```draw block for this layout, and no words outside it.

**Vitruvius:** ```draw
line DIRT_SNOW width 5 height 4 from 45 10 to, 52 25, 62 38
line DIRT_SNOW width 5 height 4 through 38 62, 48 75, 55 90
```

> **They ask:** The program cannot draw this yet:
> - `line DIRT_SNOW width 5 height 4 from 45 10 to, 52 25, 62 38` is not complete. Write it like this: `line TERRAIN width 4 through 0 30, 50 50, 99 70`
>
> Write the whole drawing again with these things mended.

**Vitruvius:** ```draw
line DIRT_SNOW width 5 height 4 through 45 10, 52 25, 62 38
line DIRT_SNOW width 5 height 4 through 38 62, 48 75, 55 90
```

---

### 13

> **They ask:** We draw the land of a map. The wish: the Silk Road!! deserts mountains oases caravans. lots of maps in one file so it never gets old
> This layout is Two Oases: two green places with water, one toward the north corner and one toward the south corner, and sand everywhere else
> The plan says of the lands: desert everywhere, one land for each player, and two green places with water, one toward the north corner and one toward the south corner, and sand everywhere else
> The plan says of the roads and fords: all players can reach each other on foot
>
> The ground everywhere is DESERT. Say in two to eight lines what is drawn on it, and a program will work out every point. The kinds of line:
> - `line TERRAIN width 4 through 0 30, 50 50, 99 70`
> - `ring TERRAIN width 3 radius 24 around 50 50 gaps 4`
> - `spot TERRAIN radius 8 at 50 50`
> - `edge TERRAIN depth 15 from north`
>
> Any line may also end with `height 3` for high ground or `rough 4` for a ragged edge. Places are two numbers from 0 to 99: `0 0` is the west corner, `99 0` the north corner, `99 99` the east corner, `0 99` the south corner, `50 50` the middle. A later line lies over an earlier one. Terrains: WATER, DEEP_WATER, SHALLOW, BEACH, GRASS, GRASS3, DIRT, DIRT3, DESERT, SNOW, ICE, ROAD, FOREST, PINE_FOREST, SNOW_FOREST, PALM_DESERT (a palm wood), JUNGLE, BAMBOO, MEDITERRANEAN_FOREST, DLC_MANGROVEFOREST, DLC_FORESTDEAD, LEAVES, GRASS_SNOW, DIRT_SNOW, DLC_CRACKED, ROAD2. Leave open ground for eight towns, and a ford or a gap wherever water would part the players.
>
> This is a drawing for another map, an island in the middle of the sea, and four small ones around it, to show the form:
> ```draw
> spot GRASS radius 9 at 50 50 rough 4
> spot GRASS radius 4 at 50 22
> spot GRASS radius 4 at 78 50
> spot GRASS radius 4 at 50 78
> spot GRASS radius 4 at 22 50
> ```
>
> Give one ```draw block for this layout, and no words outside it.

**Vitruvius:** ```draw
spot HILL radius 9 at 68 32 rough 3
spot WATER radius 4 at 68 32
spot GRASS radius 9 at 32 68 rough 3
spot WATER radius 4 at 32 68
```

> **They ask:** The program cannot draw this yet:
> - `HILL` is no terrain that we know
>
> Write the whole drawing again with these things mended.

**Vitruvius:** ```draw
spot GRASS radius 9 at 68 32 rough 3
spot WATER radius 4 at 68 32
spot GRASS radius 9 at 32 68 rough 3
spot WATER radius 4 at 32 68
```

---

### 14

> **They ask:** We draw the land of a map. The wish: emperors of Rome, a map for each of them. Augustus, Trajan, Hadrian and the rest. Make them fit the man.
> This layout is Claudius: the crossing to Britain: a strait from the southwest side to the northeast side, shallow in two places
> The plan says of the lands: grass everywhere, one land for each player, and the crossing to Britain: a strait from the southwest side to the northeast side, shallow in two places
> The plan says of the roads and fords: all players can reach each other on foot
>
> The ground everywhere is GRASS. Say in two to eight lines what is drawn on it, and a program will work out every point. The kinds of line:
> - `line TERRAIN width 4 through 0 30, 50 50, 99 70`
> - `ring TERRAIN width 3 radius 24 around 50 50 gaps 4`
> - `spot TERRAIN radius 8 at 50 50`
> - `edge TERRAIN depth 15 from north`
>
> Any line may also end with `height 3` for high ground or `rough 4` for a ragged edge. Places are two numbers from 0 to 99: `0 0` is the west corner, `99 0` the north corner, `99 99` the east corner, `0 99` the south corner, `50 50` the middle. A later line lies over an earlier one. Terrains: WATER, DEEP_WATER, SHALLOW, BEACH, GRASS, GRASS3, DIRT, DIRT3, DESERT, SNOW, ICE, ROAD, FOREST, PINE_FOREST, SNOW_FOREST, PALM_DESERT (a palm wood), JUNGLE, BAMBOO, MEDITERRANEAN_FOREST, DLC_MANGROVEFOREST, DLC_FORESTDEAD, LEAVES, GRASS_SNOW, DIRT_SNOW, DLC_CRACKED, ROAD2. Leave open ground for eight towns, and a ford or a gap wherever water would part the players.
>
> This is a drawing for another map, a river from corner to corner with two fords, to show the form:
> ```draw
> line WATER width 4 through 0 30, 30 42, 50 50, 70 58, 99 70
> spot SHALLOW radius 4 at 30 42
> spot SHALLOW radius 4 at 70 58
> ```
>
> Give one ```draw block for this layout, and no words outside it.

**Vitruvius:** ```draw
line BEACH width 13 through 0 50, 50 47, 99 52
line WATER width 9 through 0 50, 50 47, 99 52
spot SHALLOW at 30 48
spot SHALLOW radius 6 at 72 49
```

> **They ask:** The program cannot draw this yet:
> - `spot SHALLOW at 30 48` is not complete. Write it like this: `spot TERRAIN radius 8 at 50 50`
>
> Write the whole drawing again with these things mended.

**Vitruvius:** ```draw
line BEACH width 13 through 0 50, 50 47, 99 52
line WATER width 9 through 0 50, 50 47, 99 52
spot SHALLOW radius 6 at 30 48
spot SHALLOW radius 6 at 72 49
```

---

### 15

> **They ask:** We draw the land of a map. The wish: Sieges. Every layout should have a natural fortress somewhere, the kind of ground a general would pay for.
> This layout is The River Bend: a river that runs round three sides of a hill and leaves one side open to the southeast
> The plan says of the lands: grass everywhere, one land for each player, and a river that runs round three sides of a hill and leaves one side open to the southeast
> The plan says of the roads and fords: all players can reach each other on foot
>
> The ground everywhere is GRASS. Say in two to eight lines what is drawn on it, and a program will work out every point. The kinds of line:
> - `line TERRAIN width 4 through 0 30, 50 50, 99 70`
> - `ring TERRAIN width 3 radius 24 around 50 50 gaps 4`
> - `spot TERRAIN radius 8 at 50 50`
> - `edge TERRAIN depth 15 from north`
>
> Any line may also end with `height 3` for high ground or `rough 4` for a ragged edge. Places are two numbers from 0 to 99: `0 0` is the west corner, `99 0` the north corner, `99 99` the east corner, `0 99` the south corner, `50 50` the middle. A later line lies over an earlier one. Terrains: WATER, DEEP_WATER, SHALLOW, BEACH, GRASS, GRASS3, DIRT, DIRT3, DESERT, SNOW, ICE, ROAD, FOREST, PINE_FOREST, SNOW_FOREST, PALM_DESERT (a palm wood), JUNGLE, BAMBOO, MEDITERRANEAN_FOREST, DLC_MANGROVEFOREST, DLC_FORESTDEAD, LEAVES, GRASS_SNOW, DIRT_SNOW, DLC_CRACKED, ROAD2. Leave open ground for eight towns, and a ford or a gap wherever water would part the players.
>
> This is a drawing for another map, a river from corner to corner with two fords, to show the form:
> ```draw
> line WATER width 4 through 0 30, 30 42, 50 50, 70 58, 99 70
> spot SHALLOW radius 4 at 30 42
> spot SHALLOW radius 4 at 70 58
> ```
>
> Give one ```draw block for this layout, and no words outside it.

**Vitruvius:** ```draw
line WATER width 4 from 0 28 to, 30 30, 34 66
line WATER width 4 through 30 30, 66 30, 66 66
spot GRASS3 radius 8 height 4 at 50 48
spot SHALLOW radius 4 at 14 29
```

> **They ask:** The program cannot draw this yet:
> - `line WATER width 4 from 0 28 to, 30 30, 34 66` is not complete. Write it like this: `line TERRAIN width 4 through 0 30, 50 50, 99 70`
>
> Write the whole drawing again with these things mended.

**Vitruvius:** ```draw
line WATER width 4 through 0 28, 30 30, 34 66
line WATER width 4 through 30 30, 66 30, 66 66
spot GRASS3 radius 8 height 4 at 50 48
spot SHALLOW radius 4 at 14 29
```

---

### 16

> **They ask:** We draw the land of a map. The wish: Vikings. Many layouts. Some of them mostly water, some mostly land, all cold.
> This layout is Skerries: open sea with a snowy island in the middle and eight small rocks of land around it
> The plan says of the lands: water everywhere, one land for each player, and open sea with a snowy island in the middle and eight small rocks of land around it
> The plan says of the roads and fords: ships and shallows between the lands
>
> The ground everywhere is WATER. Say in two to eight lines what is drawn on it, and a program will work out every point. The kinds of line:
> - `line TERRAIN width 4 through 0 30, 50 50, 99 70`
> - `ring TERRAIN width 3 radius 24 around 50 50 gaps 4`
> - `spot TERRAIN radius 8 at 50 50`
> - `edge TERRAIN depth 15 from north`
>
> Any line may also end with `height 3` for high ground or `rough 4` for a ragged edge. Places are two numbers from 0 to 99: `0 0` is the west corner, `99 0` the north corner, `99 99` the east corner, `0 99` the south corner, `50 50` the middle. A later line lies over an earlier one. Terrains: WATER, DEEP_WATER, SHALLOW, BEACH, GRASS, GRASS3, DIRT, DIRT3, DESERT, SNOW, ICE, ROAD, FOREST, PINE_FOREST, SNOW_FOREST, PALM_DESERT (a palm wood), JUNGLE, BAMBOO, MEDITERRANEAN_FOREST, DLC_MANGROVEFOREST, DLC_FORESTDEAD, LEAVES, GRASS_SNOW, DIRT_SNOW, DLC_CRACKED, ROAD2. Leave open ground for eight towns, and a ford or a gap wherever water would part the players.
>
> This is a drawing for another map, an island in the middle of the sea, and four small ones around it, to show the form:
> ```draw
> spot GRASS radius 9 at 50 50 rough 4
> spot GRASS radius 4 at 50 22
> spot GRASS radius 4 at 78 50
> spot GRASS radius 4 at 50 78
> spot GRASS radius 4 at 22 50
> ```
>
> Give one ```draw block for this layout, and no words outside it.

**Vitruvius:** ```draw
spot SNOW at 50 50 rough 4
spot GRASS_SNOW radius 3 at 50 26
spot GRASS_SNOW radius 3 at 67 33
spot GRASS_SNOW radius 3 at 74 50
spot GRASS_SNOW radius 3 at 67 67
spot GRASS_SNOW radius 3 at 50 74
spot GRASS_SNOW radius 3 at 33 67
spot GRASS_SNOW radius 3 at 26 50
spot GRASS_SNOW radius 3 at 33 33
```

> **They ask:** The program cannot draw this yet:
> - `spot SNOW at 50 50 rough 4` is not complete. Write it like this: `spot TERRAIN radius 8 at 50 50`
>
> Write the whole drawing again with these things mended.

**Vitruvius:** ```draw
spot SNOW radius 10 at 50 50 rough 4
spot GRASS_SNOW radius 3 at 50 26
spot GRASS_SNOW radius 3 at 67 33
spot GRASS_SNOW radius 3 at 74 50
spot GRASS_SNOW radius 3 at 67 67
spot GRASS_SNOW radius 3 at 50 74
spot GRASS_SNOW radius 3 at 33 67
spot GRASS_SNOW radius 3 at 26 50
spot GRASS_SNOW radius 3 at 33 33
```

---

### 17

> **They ask:** We draw the land of a map. The wish: The same valley in every season and every state: spring flood, summer, autumn, winter, war, peace.
> This layout is Deep Winter: the river from west to east frozen hard, a white road for any army
> The plan says of the lands: snow everywhere, one land for each player, and the river from west to east frozen hard, a white road for any army
> The plan says of the roads and fords: all players can reach each other on foot
>
> The ground everywhere is SNOW. Say in two to eight lines what is drawn on it, and a program will work out every point. The kinds of line:
> - `line TERRAIN width 4 through 0 30, 50 50, 99 70`
> - `ring TERRAIN width 3 radius 24 around 50 50 gaps 4`
> - `spot TERRAIN radius 8 at 50 50`
> - `edge TERRAIN depth 15 from north`
>
> Any line may also end with `height 3` for high ground or `rough 4` for a ragged edge. Places are two numbers from 0 to 99: `0 0` is the west corner, `99 0` the north corner, `99 99` the east corner, `0 99` the south corner, `50 50` the middle. A later line lies over an earlier one. Terrains: WATER, DEEP_WATER, SHALLOW, BEACH, GRASS, GRASS3, DIRT, DIRT3, DESERT, SNOW, ICE, ROAD, FOREST, PINE_FOREST, SNOW_FOREST, PALM_DESERT (a palm wood), JUNGLE, BAMBOO, MEDITERRANEAN_FOREST, DLC_MANGROVEFOREST, DLC_FORESTDEAD, LEAVES, GRASS_SNOW, DIRT_SNOW, DLC_CRACKED, ROAD2. Leave open ground for eight towns, and a ford or a gap wherever water would part the players.
>
> This is a drawing for another map, a river from corner to corner with two fords, to show the form:
> ```draw
> line WATER width 4 through 0 30, 30 42, 50 50, 70 58, 99 70
> spot SHALLOW radius 4 at 30 42
> spot SHALLOW radius 4 at 70 58
> ```
>
> Give one ```draw block for this layout, and no words outside it.

**Vitruvius:** ```draw
line ICE width 6 from 0 2 to, 30 28, 50 52, 72 68, 99 97
spot SNOW_FOREST radius 4 at 62 34
spot SNOW_FOREST radius 4 at 36 66
```

> **They ask:** The program cannot draw this yet:
> - `line ICE width 6 from 0 2 to, 30 28, 50 52, 72 68, 99 97` is not complete. Write it like this: `line TERRAIN width 4 through 0 30, 50 50, 99 70`
>
> Write the whole drawing again with these things mended.

**Vitruvius:** ```draw
line ICE width 6 through 0 2, 30 28, 50 52, 72 68, 99 97
spot SNOW_FOREST radius 4 at 62 34
spot SNOW_FOREST radius 4 at 36 66
```

---

### 18

> **They ask:** We draw the land of a map. The wish: I'd like a jungle map with say a dozen different faces. Rivers, clearings, ruins. Relics hidden in the trees.
> This layout is The High Falls: a green plateau toward the north, and a stream that leaves it and runs to the south corner
> The plan says of the lands: grass everywhere, one land for each player, and a green plateau toward the north, and a stream that leaves it and runs to the south corner
> The plan says of the roads and fords: all players can reach each other on foot
>
> The ground everywhere is GRASS. Say in two to eight lines what is drawn on it, and a program will work out every point. The kinds of line:
> - `line TERRAIN width 4 through 0 30, 50 50, 99 70`
> - `ring TERRAIN width 3 radius 24 around 50 50 gaps 4`
> - `spot TERRAIN radius 8 at 50 50`
> - `edge TERRAIN depth 15 from north`
>
> Any line may also end with `height 3` for high ground or `rough 4` for a ragged edge. Places are two numbers from 0 to 99: `0 0` is the west corner, `99 0` the north corner, `99 99` the east corner, `0 99` the south corner, `50 50` the middle. A later line lies over an earlier one. Terrains: WATER, DEEP_WATER, SHALLOW, BEACH, GRASS, GRASS3, DIRT, DIRT3, DESERT, SNOW, ICE, ROAD, FOREST, PINE_FOREST, SNOW_FOREST, PALM_DESERT (a palm wood), JUNGLE, BAMBOO, MEDITERRANEAN_FOREST, DLC_MANGROVEFOREST, DLC_FORESTDEAD, LEAVES, GRASS_SNOW, DIRT_SNOW, DLC_CRACKED, ROAD2. Leave open ground for eight towns, and a ford or a gap wherever water would part the players.
>
> This is a drawing for another map, a high ridge with a pass through the middle, to show the form:
> ```draw
> line DIRT width 6 height 4 through 10 90, 30 68, 42 57
> line DIRT width 6 height 4 through 58 43, 70 32, 90 10
> spot DIRT3 radius 5 at 50 50
> ```
>
> Give one ```draw block for this layout, and no words outside it.

**Vitruvius:** ```draw
spot LEAVES height 5 at 64 36 rough 3
line WATER width 3 through 50 50, 30 66, 0 99
spot SHALLOW radius 4 at 28 68
```

> **They ask:** The program cannot draw this yet:
> - `spot LEAVES height 5 at 64 36 rough 3` is not complete. Write it like this: `spot TERRAIN radius 8 at 50 50`
>
> Write the whole drawing again with these things mended.

**Vitruvius:** ```draw
spot LEAVES radius 10 height 5 at 64 36 rough 3
line WATER width 3 through 50 50, 30 66, 0 99
spot SHALLOW radius 4 at 28 68
```

---

### 19

> **They ask:** We draw the land of a map. The wish: Pirates of the Caribbean type stuff, loads of islands and hidden bays, gold on the small ones
> This layout is The Two Horns: two curved islands that face each other like horns, one in the northwest and one in the southeast
> The plan says of the lands: water everywhere, one land for each player, and two curved islands that face each other like horns, one in the northwest and one in the southeast
> The plan says of the roads and fords: ships and shallows between the lands
>
> The ground everywhere is WATER. Say in two to eight lines what is drawn on it, and a program will work out every point. The kinds of line:
> - `line TERRAIN width 4 through 0 30, 50 50, 99 70`
> - `ring TERRAIN width 3 radius 24 around 50 50 gaps 4`
> - `spot TERRAIN radius 8 at 50 50`
> - `edge TERRAIN depth 15 from north`
>
> Any line may also end with `height 3` for high ground or `rough 4` for a ragged edge. Places are two numbers from 0 to 99: `0 0` is the west corner, `99 0` the north corner, `99 99` the east corner, `0 99` the south corner, `50 50` the middle. A later line lies over an earlier one. Terrains: WATER, DEEP_WATER, SHALLOW, BEACH, GRASS, GRASS3, DIRT, DIRT3, DESERT, SNOW, ICE, ROAD, FOREST, PINE_FOREST, SNOW_FOREST, PALM_DESERT (a palm wood), JUNGLE, BAMBOO, MEDITERRANEAN_FOREST, DLC_MANGROVEFOREST, DLC_FORESTDEAD, LEAVES, GRASS_SNOW, DIRT_SNOW, DLC_CRACKED, ROAD2. Leave open ground for eight towns, and a ford or a gap wherever water would part the players.
>
> This is a drawing for another map, an island in the middle of the sea, and four small ones around it, to show the form:
> ```draw
> spot GRASS radius 9 at 50 50 rough 4
> spot GRASS radius 4 at 50 22
> spot GRASS radius 4 at 78 50
> spot GRASS radius 4 at 50 78
> spot GRASS radius 4 at 22 50
> ```
>
> Give one ```draw block for this layout, and no words outside it.

**Vitruvius:** ```draw
line HILL width 7 through 30 42, 38 30, 50 26, 62 30, 70 42
line GRASS width 7 through 30 58, 38 70, 50 74, 62 70, 70 58
```

> **They ask:** The program cannot draw this yet:
> - `HILL` is no terrain that we know
>
> Write the whole drawing again with these things mended.

**Vitruvius:** ```draw
line GRASS width 7 through 30 42, 38 30, 50 26, 62 30, 70 42
line GRASS width 7 through 30 58, 38 70, 50 74, 62 70, 70 58
```

---

### 20

> **They ask:** We draw the land of a map. The wish: Closed maps for people who like to boom. walls of trees, few ways in. ten or so and all different
> This layout is The Green Bar: one unbroken bar of forest from west to east: chop through it or go by the two ends
> The plan says of the lands: grass everywhere, one land for each player, and one unbroken bar of forest from west to east: chop through it or go by the two ends
> The plan says of the roads and fords: all players can reach each other on foot
>
> The ground everywhere is GRASS. Say in two to eight lines what is drawn on it, and a program will work out every point. The kinds of line:
> - `line TERRAIN width 4 through 0 30, 50 50, 99 70`
> - `ring TERRAIN width 3 radius 24 around 50 50 gaps 4`
> - `spot TERRAIN radius 8 at 50 50`
> - `edge TERRAIN depth 15 from north`
>
> Any line may also end with `height 3` for high ground or `rough 4` for a ragged edge. Places are two numbers from 0 to 99: `0 0` is the west corner, `99 0` the north corner, `99 99` the east corner, `0 99` the south corner, `50 50` the middle. A later line lies over an earlier one. Terrains: WATER, DEEP_WATER, SHALLOW, BEACH, GRASS, GRASS3, DIRT, DIRT3, DESERT, SNOW, ICE, ROAD, FOREST, PINE_FOREST, SNOW_FOREST, PALM_DESERT (a palm wood), JUNGLE, BAMBOO, MEDITERRANEAN_FOREST, DLC_MANGROVEFOREST, DLC_FORESTDEAD, LEAVES, GRASS_SNOW, DIRT_SNOW, DLC_CRACKED, ROAD2. Leave open ground for eight towns, and a ford or a gap wherever water would part the players.
>
> This is a drawing for another map, a ring of forest around a pond, with four gates, to show the form:
> ```draw
> ring FOREST width 4 radius 24 around 50 50 gaps 4
> spot WATER radius 6 at 50 50
> ```
>
> Give one ```draw block for this layout, and no words outside it.

**Vitruvius:** ```draw
line FOREST width 7 from 16 16 to, 50 50, 84 84
```

> **They ask:** The program cannot draw this yet:
> - `line FOREST width 7 from 16 16 to, 50 50, 84 84` is not complete. Write it like this: `line TERRAIN width 4 through 0 30, 50 50, 99 70`
>
> Write the whole drawing again with these things mended.

**Vitruvius:** ```draw
line FOREST width 7 through 16 16, 50 50, 84 84
```

---

### 21

> **They ask:** We draw the land of a map. The wish: japan. cherry trees if the game has them, islands, bamboo, narrow passes. make it a big one with lots of variety
> This layout is The Narrow Pass: two long hills from west to east with a road in the valley between them
> The plan says of the lands: grass everywhere, one land for each player, and two long hills from west to east with a road in the valley between them
> The plan says of the roads and fords: all players can reach each other on foot
>
> The ground everywhere is GRASS. Say in two to eight lines what is drawn on it, and a program will work out every point. The kinds of line:
> - `line TERRAIN width 4 through 0 30, 50 50, 99 70`
> - `ring TERRAIN width 3 radius 24 around 50 50 gaps 4`
> - `spot TERRAIN radius 8 at 50 50`
> - `edge TERRAIN depth 15 from north`
>
> Any line may also end with `height 3` for high ground or `rough 4` for a ragged edge. Places are two numbers from 0 to 99: `0 0` is the west corner, `99 0` the north corner, `99 99` the east corner, `0 99` the south corner, `50 50` the middle. A later line lies over an earlier one. Terrains: WATER, DEEP_WATER, SHALLOW, BEACH, GRASS, GRASS3, DIRT, DIRT3, DESERT, SNOW, ICE, ROAD, FOREST, PINE_FOREST, SNOW_FOREST, PALM_DESERT (a palm wood), JUNGLE, BAMBOO, MEDITERRANEAN_FOREST, DLC_MANGROVEFOREST, DLC_FORESTDEAD, LEAVES, GRASS_SNOW, DIRT_SNOW, DLC_CRACKED, ROAD2. Leave open ground for eight towns, and a ford or a gap wherever water would part the players.
>
> This is a drawing for another map, a high ridge with a pass through the middle, to show the form:
> ```draw
> line DIRT width 6 height 4 through 10 90, 30 68, 42 57
> line DIRT width 6 height 4 through 58 43, 70 32, 90 10
> spot DIRT3 radius 5 at 50 50
> ```
>
> Give one ```draw block for this layout, and no words outside it.

**Vitruvius:** ```draw
line GRASS3 width 7 height 4 from 38 18 to, 60 38, 82 60
line GRASS3 width 7 height 4 through 18 38, 40 60, 62 82
line ROAD width 2 through 0 0, 50 50, 99 99
```

> **They ask:** The program cannot draw this yet:
> - `line GRASS3 width 7 height 4 from 38 18 to, 60 38, 82 60` is not complete. Write it like this: `line TERRAIN width 4 through 0 30, 50 50, 99 70`
>
> Write the whole drawing again with these things mended.

**Vitruvius:** ```draw
line GRASS3 width 7 height 4 through 38 18, 60 38, 82 60
line GRASS3 width 7 height 4 through 18 38, 40 60, 62 82
line ROAD width 2 through 0 0, 50 50, 99 99
```

---

### 22

> **They ask:** We draw the land of a map. The wish: A fantasy world map set, a dark kingdom, elf woods, dwarf hills, that kind of thing. Give every one its own mood.
> This layout is The Elven Wood: a wood of seven round groves with light green paths of leaves between them
> The plan says of the lands: grass everywhere, one land for each player, and a wood of seven round groves with light green paths of leaves between them
> The plan says of the roads and fords: all players can reach each other on foot
>
> The ground everywhere is GRASS. Say in two to eight lines what is drawn on it, and a program will work out every point. The kinds of line:
> - `line TERRAIN width 4 through 0 30, 50 50, 99 70`
> - `ring TERRAIN width 3 radius 24 around 50 50 gaps 4`
> - `spot TERRAIN radius 8 at 50 50`
> - `edge TERRAIN depth 15 from north`
>
> Any line may also end with `height 3` for high ground or `rough 4` for a ragged edge. Places are two numbers from 0 to 99: `0 0` is the west corner, `99 0` the north corner, `99 99` the east corner, `0 99` the south corner, `50 50` the middle. A later line lies over an earlier one. Terrains: WATER, DEEP_WATER, SHALLOW, BEACH, GRASS, GRASS3, DIRT, DIRT3, DESERT, SNOW, ICE, ROAD, FOREST, PINE_FOREST, SNOW_FOREST, PALM_DESERT (a palm wood), JUNGLE, BAMBOO, MEDITERRANEAN_FOREST, DLC_MANGROVEFOREST, DLC_FORESTDEAD, LEAVES, GRASS_SNOW, DIRT_SNOW, DLC_CRACKED, ROAD2. Leave open ground for eight towns, and a ford or a gap wherever water would part the players.
>
> This is a drawing for another map, a ring of forest around a pond, with four gates, to show the form:
> ```draw
> ring FOREST width 4 radius 24 around 50 50 gaps 4
> spot WATER radius 6 at 50 50
> ```
>
> Give one ```draw block for this layout, and no words outside it.

**Vitruvius:** ```draw
spot LEAVES at 50 50 rough 4
spot FOREST radius 5 at 50 50
spot FOREST radius 5 at 50 34
spot FOREST radius 5 at 64 42
spot FOREST radius 5 at 64 58
spot FOREST radius 5 at 50 66
spot FOREST radius 5 at 36 58
spot FOREST radius 5 at 36 42
```

> **They ask:** The program cannot draw this yet:
> - `spot LEAVES at 50 50 rough 4` is not complete. Write it like this: `spot TERRAIN radius 8 at 50 50`
>
> Write the whole drawing again with these things mended.

**Vitruvius:** ```draw
spot LEAVES radius 22 at 50 50 rough 4
spot FOREST radius 5 at 50 50
spot FOREST radius 5 at 50 34
spot FOREST radius 5 at 64 42
spot FOREST radius 5 at 64 58
spot FOREST radius 5 at 50 66
spot FOREST radius 5 at 36 58
spot FOREST radius 5 at 36 42
```

---

### 23

> **They ask:** We draw the land of a map. The wish: Hannibal's war with Rome, one map with loads of different battlefields. Snow, rivers, dry south, whatever fits.
> This layout is Cannae: an open plain of dry earth, a river along the northwest side, and nowhere to hide
> The plan says of the lands: dry earth everywhere, one land for each player, and an open plain of dry earth, a river along the northwest side, and nowhere to hide
> The plan says of the roads and fords: all players can reach each other on foot
>
> The ground everywhere is DIRT. Say in two to eight lines what is drawn on it, and a program will work out every point. The kinds of line:
> - `line TERRAIN width 4 through 0 30, 50 50, 99 70`
> - `ring TERRAIN width 3 radius 24 around 50 50 gaps 4`
> - `spot TERRAIN radius 8 at 50 50`
> - `edge TERRAIN depth 15 from north`
>
> Any line may also end with `height 3` for high ground or `rough 4` for a ragged edge. Places are two numbers from 0 to 99: `0 0` is the west corner, `99 0` the north corner, `99 99` the east corner, `0 99` the south corner, `50 50` the middle. A later line lies over an earlier one. Terrains: WATER, DEEP_WATER, SHALLOW, BEACH, GRASS, GRASS3, DIRT, DIRT3, DESERT, SNOW, ICE, ROAD, FOREST, PINE_FOREST, SNOW_FOREST, PALM_DESERT (a palm wood), JUNGLE, BAMBOO, MEDITERRANEAN_FOREST, DLC_MANGROVEFOREST, DLC_FORESTDEAD, LEAVES, GRASS_SNOW, DIRT_SNOW, DLC_CRACKED, ROAD2. Leave open ground for eight towns, and a ford or a gap wherever water would part the players.
>
> This is a drawing for another map, a river from corner to corner with two fords, to show the form:
> ```draw
> line WATER width 4 through 0 30, 30 42, 50 50, 70 58, 99 70
> spot SHALLOW radius 4 at 30 42
> spot SHALLOW radius 4 at 70 58
> ```
>
> Give one ```draw block for this layout, and no words outside it.

**Vitruvius:** ```draw
line WATER width 5 from 0 10 to, 35 14, 70 9, 99 13
spot SHALLOW radius 4 at 50 11
```

> **They ask:** The program cannot draw this yet:
> - `line WATER width 5 from 0 10 to, 35 14, 70 9, 99 13` is not complete. Write it like this: `line TERRAIN width 4 through 0 30, 50 50, 99 70`
>
> Write the whole drawing again with these things mended.

**Vitruvius:** ```draw
line WATER width 5 through 0 10, 35 14, 70 9, 99 13
spot SHALLOW radius 4 at 50 11
```

---

### 24

> **They ask:** We draw the land of a map. The wish: Water maps only! islands, straits, lagoons, i want to be surprised each time but always ships
> This layout is The Inland Sea: dry land all round a great sea in the middle, wide enough for war fleets
> The plan says of the lands: desert everywhere, one land for each player, and dry land all round a great sea in the middle, wide enough for war fleets
> The plan says of the roads and fords: all players can reach each other on foot
>
> The ground everywhere is DESERT. Say in two to eight lines what is drawn on it, and a program will work out every point. The kinds of line:
> - `line TERRAIN width 4 through 0 30, 50 50, 99 70`
> - `ring TERRAIN width 3 radius 24 around 50 50 gaps 4`
> - `spot TERRAIN radius 8 at 50 50`
> - `edge TERRAIN depth 15 from north`
>
> Any line may also end with `height 3` for high ground or `rough 4` for a ragged edge. Places are two numbers from 0 to 99: `0 0` is the west corner, `99 0` the north corner, `99 99` the east corner, `0 99` the south corner, `50 50` the middle. A later line lies over an earlier one. Terrains: WATER, DEEP_WATER, SHALLOW, BEACH, GRASS, GRASS3, DIRT, DIRT3, DESERT, SNOW, ICE, ROAD, FOREST, PINE_FOREST, SNOW_FOREST, PALM_DESERT (a palm wood), JUNGLE, BAMBOO, MEDITERRANEAN_FOREST, DLC_MANGROVEFOREST, DLC_FORESTDEAD, LEAVES, GRASS_SNOW, DIRT_SNOW, DLC_CRACKED, ROAD2. Leave open ground for eight towns, and a ford or a gap wherever water would part the players.
>
> This is a drawing for another map, an island in the middle of the sea, and four small ones around it, to show the form:
> ```draw
> spot GRASS radius 9 at 50 50 rough 4
> spot GRASS radius 4 at 50 22
> spot GRASS radius 4 at 78 50
> spot GRASS radius 4 at 50 78
> spot GRASS radius 4 at 22 50
> ```
>
> Give one ```draw block for this layout, and no words outside it.

**Vitruvius:** ```draw
spot BEACH at 50 50 rough 4
spot WATER radius 21 at 50 50 rough 4
```

> **They ask:** The program cannot draw this yet:
> - `spot BEACH at 50 50 rough 4` is not complete. Write it like this: `spot TERRAIN radius 8 at 50 50`
>
> Write the whole drawing again with these things mended.

**Vitruvius:** ```draw
spot BEACH radius 23 at 50 50 rough 4
spot WATER radius 21 at 50 50 rough 4
```

---

### 25

> **They ask:** We draw the land of a map. The wish: One big random map for 1v1 ladder practice: every kind of open map there is, nothing silly
> This layout is The Dry Stream: the bed of a dead stream from the northwest side to the southeast side: slow, shallow, and no wall against anyone
> The plan says of the lands: dry earth everywhere, one land for each player, and the bed of a dead stream from the northwest side to the southeast side: slow, shallow, and no wall against anyone
> The plan says of the roads and fords: all players can reach each other on foot
>
> The ground everywhere is DIRT. Say in two to eight lines what is drawn on it, and a program will work out every point. The kinds of line:
> - `line TERRAIN width 4 through 0 30, 50 50, 99 70`
> - `ring TERRAIN width 3 radius 24 around 50 50 gaps 4`
> - `spot TERRAIN radius 8 at 50 50`
> - `edge TERRAIN depth 15 from north`
>
> Any line may also end with `height 3` for high ground or `rough 4` for a ragged edge. Places are two numbers from 0 to 99: `0 0` is the west corner, `99 0` the north corner, `99 99` the east corner, `0 99` the south corner, `50 50` the middle. A later line lies over an earlier one. Terrains: WATER, DEEP_WATER, SHALLOW, BEACH, GRASS, GRASS3, DIRT, DIRT3, DESERT, SNOW, ICE, ROAD, FOREST, PINE_FOREST, SNOW_FOREST, PALM_DESERT (a palm wood), JUNGLE, BAMBOO, MEDITERRANEAN_FOREST, DLC_MANGROVEFOREST, DLC_FORESTDEAD, LEAVES, GRASS_SNOW, DIRT_SNOW, DLC_CRACKED, ROAD2. Leave open ground for eight towns, and a ford or a gap wherever water would part the players.
>
> This is a drawing for another map, a ring of forest around a pond, with four gates, to show the form:
> ```draw
> ring FOREST width 4 radius 24 around 50 50 gaps 4
> spot WATER radius 6 at 50 50
> ```
>
> Give one ```draw block for this layout, and no words outside it.

**Vitruvius:** ```draw
line SHALLOW width 4 from 48 0 to, 54 32, 46 66, 52 99
```

> **They ask:** The program cannot draw this yet:
> - `line SHALLOW width 4 from 48 0 to, 54 32, 46 66, 52 99` is not complete. Write it like this: `line TERRAIN width 4 through 0 30, 50 50, 99 70`
>
> Write the whole drawing again with these things mended.

**Vitruvius:** ```draw
line SHALLOW width 4 through 48 0, 54 32, 46 66, 52 99
```

---

[Next page](mending_v4_02.md)
