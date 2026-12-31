# The giant workshop: a drawing that cannot be drawn, and the mended one, page 2 of 2

### 25

> **They ask:** We draw the land of a map. The wish: Medieval England, borders, moors, castles, the channel. one file, a different county every time
> This layout is The Scottish Border: a thin line of pines from the southwest side to the northeast side with four gaps, moor on both sides
> The plan says of the lands: grass everywhere, one land for each player, and a thin line of pines from the southwest side to the northeast side with four gaps, moor on both sides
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
line PINE_FOREST width 3 from 0 50 to, 15 50
line PINE_FOREST width 3 through 26 50, 43 50
line PINE_FOREST width 3 through 56 50, 73 50
line PINE_FOREST width 3 through 84 50, 99 50
```

> **They ask:** The program cannot draw this yet:
> - `line PINE_FOREST width 3 from 0 50 to, 15 50` is not complete. Write it like this: `line TERRAIN width 4 through 0 30, 50 50, 99 70`
>
> Write the whole drawing again with these things mended.

**Vitruvius:** ```draw
line PINE_FOREST width 3 through 0 50, 15 50
line PINE_FOREST width 3 through 26 50, 43 50
line PINE_FOREST width 3 through 56 50, 73 50
line PINE_FOREST width 3 through 84 50, 99 50
```

---

### 26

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

### 27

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

### 28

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

### 29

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

### 30

> **They ask:** We draw the land of a map. The wish: Closed maps for people who like to boom. walls of trees, few ways in. ten or so and all different
> This layout is The Chambers: a cross of thick forest with a narrow gap in each arm, so that the land falls into four rooms
> The plan says of the lands: grass everywhere, one land for each player, and a cross of thick forest with a narrow gap in each arm, so that the land falls into four rooms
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
line FOREST width 6 from 50 0 to, 50 22
line FOREST width 6 through 50 31, 50 69
line FOREST width 6 through 50 78, 50 99
line FOREST width 6 through 0 50, 22 50
line FOREST width 6 through 31 50, 69 50
line FOREST width 6 through 78 50, 99 50
```

> **They ask:** The program cannot draw this yet:
> - `line FOREST width 6 from 50 0 to, 50 22` is not complete. Write it like this: `line TERRAIN width 4 through 0 30, 50 50, 99 70`
>
> Write the whole drawing again with these things mended.

**Vitruvius:** ```draw
line FOREST width 6 through 50 0, 50 22
line FOREST width 6 through 50 31, 50 69
line FOREST width 6 through 50 78, 50 99
line FOREST width 6 through 0 50, 22 50
line FOREST width 6 through 31 50, 69 50
line FOREST width 6 through 78 50, 99 50
```

---

### 31

> **They ask:** We draw the land of a map. The wish: Sieges. Every layout should have a natural fortress somewhere, the kind of ground a general would pay for.
> This layout is The Causeway: a wide marsh in the middle with one dry road across it from west to east
> The plan says of the lands: grass everywhere, one land for each player, and a wide marsh in the middle with one dry road across it from west to east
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
spot SHALLOW at 50 50 rough 5
line DIRT width 4 through 34 34, 50 50, 66 66
```

> **They ask:** The program cannot draw this yet:
> - `spot SHALLOW at 50 50 rough 5` is not complete. Write it like this: `spot TERRAIN radius 8 at 50 50`
>
> Write the whole drawing again with these things mended.

**Vitruvius:** ```draw
spot SHALLOW radius 18 at 50 50 rough 5
line DIRT width 4 through 34 34, 50 50, 66 66
```

---

### 32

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

### 33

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

### 34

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

### 35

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

### 36

> **They ask:** We draw the land of a map. The wish: A map pack about the great rivers of the world but as one single map, please. I want a different river every game.
> This layout is The Nile: one broad river from north to south through the desert, green on both banks, with three fords
> The plan says of the lands: desert everywhere, one land for each player, and one broad river from north to south through the desert, green on both banks, with three fords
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
line GRASS width 12 from 99 0 to, 60 42, 42 58, 0 99
line WATER width 5 through 99 0, 60 42, 42 58, 0 99
spot SHALLOW radius 4 at 80 22
spot SHALLOW radius 4 at 50 50
spot SHALLOW radius 4 at 20 80
```

> **They ask:** The program cannot draw this yet:
> - `line GRASS width 12 from 99 0 to, 60 42, 42 58, 0 99` is not complete. Write it like this: `line TERRAIN width 4 through 0 30, 50 50, 99 70`
>
> Write the whole drawing again with these things mended.

**Vitruvius:** ```draw
line GRASS width 12 through 99 0, 60 42, 42 58, 0 99
line WATER width 5 through 99 0, 60 42, 42 58, 0 99
spot SHALLOW radius 4 at 80 22
spot SHALLOW radius 4 at 50 50
spot SHALLOW radius 4 at 20 80
```

---

### 37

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

### 38

> **They ask:** We draw the land of a map. The wish: Africa: savannah, the great river Niger, deserts. Lions and elephants everywhere please. Many layouts.
> This layout is The Acacia Belt: a belt of thin acacia woods from west to east with three openings
> The plan says of the lands: savannah everywhere, one land for each player, and a belt of thin acacia woods from west to east with three openings
> The plan says of the roads and fords: all players can reach each other on foot
>
> The ground everywhere is DLC_SAVANNAH. Say in two to eight lines what is drawn on it, and a program will work out every point. The kinds of line:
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
line DLC_ACACIAFOREST width 5 from 5 5 to, 20 20
line DLC_ACACIAFOREST width 5 through 30 30, 43 43
line DLC_ACACIAFOREST width 5 through 57 57, 70 70
line DLC_ACACIAFOREST width 5 through 80 80, 95 95
```

> **They ask:** The program cannot draw this yet:
> - `line DLC_ACACIAFOREST width 5 from 5 5 to, 20 20` is not complete. Write it like this: `line TERRAIN width 4 through 0 30, 50 50, 99 70`
>
> Write the whole drawing again with these things mended.

**Vitruvius:** ```draw
line DLC_ACACIAFOREST width 5 through 5 5, 20 20
line DLC_ACACIAFOREST width 5 through 30 30, 43 43
line DLC_ACACIAFOREST width 5 through 57 57, 70 70
line DLC_ACACIAFOREST width 5 through 80 80, 95 95
```

---

### 39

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

### 40

> **They ask:** We draw the land of a map. The wish: One big random map for 1v1 ladder practice: every kind of open map there is, nothing silly
> This layout is The Crossroads: two roads that meet in the middle on a great square, with gold at the meeting
> The plan says of the lands: grass everywhere, one land for each player, and two roads that meet in the middle on a great square, with gold at the meeting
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
line ROAD width 2 from 0 0 to, 50 50, 99 99
line ROAD width 2 through 99 0, 50 50, 0 99
spot ROAD radius 6 at 50 50
```

> **They ask:** The program cannot draw this yet:
> - `line ROAD width 2 from 0 0 to, 50 50, 99 99` is not complete. Write it like this: `line TERRAIN width 4 through 0 30, 50 50, 99 70`
>
> Write the whole drawing again with these things mended.

**Vitruvius:** ```draw
line ROAD width 2 through 0 0, 50 50, 99 99
line ROAD width 2 through 99 0, 50 50, 0 99
spot ROAD radius 6 at 50 50
```

---

[Back to the list](README.md)
