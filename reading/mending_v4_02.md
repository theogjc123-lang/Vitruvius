# The giant workshop: a drawing that cannot be drawn, and the mended one, page 2 of 2

### 26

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

### 27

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

### 28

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

### 29

> **They ask:** We draw the land of a map. The wish: One big random map for 1v1 ladder practice: every kind of open map there is, nothing silly
> This layout is The Crossroads: two roads that meet in the middle on a great square, with gold on the dust all round it
> The plan says of the lands: grass everywhere, one land for each player, and two roads that meet in the middle on a great square, with gold on the dust all round it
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

### 30

> **They ask:** We draw the land of a map. The wish: Greek city-states! seas and mountains, everybody close to the coast, one map with all of it
> This layout is The Vale of Sparta: a long valley from north to south between two mountains, and a small stream down its middle
> The plan says of the lands: grass everywhere, one land for each player, and a long valley from north to south between two mountains, and a small stream down its middle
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
line DIRT3 width 6 height 5 from 72 12 to, 46 38, 20 64
line DIRT3 width 6 height 5 through 84 38, 60 62, 36 88
line SHALLOW width 2 through 99 0, 50 50, 0 99
```

> **They ask:** The program cannot draw this yet:
> - `line DIRT3 width 6 height 5 from 72 12 to, 46 38, 20 64` is not complete. Write it like this: `line TERRAIN width 4 through 0 30, 50 50, 99 70`
>
> Write the whole drawing again with these things mended.

**Vitruvius:** ```draw
line DIRT3 width 6 height 5 through 72 12, 46 38, 20 64
line DIRT3 width 6 height 5 through 84 38, 60 62, 36 88
line SHALLOW width 2 through 99 0, 50 50, 0 99
```

---

### 31

> **They ask:** We draw the land of a map. The wish: Vikings. Many layouts. Some of them mostly water, some mostly land, all cold.
> This layout is The Longship Coast: sea along the whole northeast side with a beach before it, and forest far inland on the other side
> The plan says of the lands: thin snow on grass everywhere, one land for each player, and sea along the whole northeast side with a beach before it, and forest far inland on the other side
> The plan says of the roads and fords: all players can reach each other on foot
>
> The ground everywhere is GRASS_SNOW. Say in two to eight lines what is drawn on it, and a program will work out every point. The kinds of line:
> - `line TERRAIN width 4 through 0 30, 50 50, 99 70`
> - `ring TERRAIN width 3 radius 24 around 50 50 gaps 4`
> - `spot TERRAIN radius 8 at 50 50`
> - `edge TERRAIN depth 15 from north`
>
> Any line may also end with `height 3` for high ground or `rough 4` for a ragged edge. Places are two numbers from 0 to 99: `0 0` is the west corner, `99 0` the north corner, `99 99` the east corner, `0 99` the south corner, `50 50` the middle. A later line lies over an earlier one. Terrains: WATER, DEEP_WATER, SHALLOW, BEACH, GRASS, GRASS3, DIRT, DIRT3, DESERT, SNOW, ICE, ROAD, FOREST, PINE_FOREST, SNOW_FOREST, PALM_DESERT (a palm wood), JUNGLE, BAMBOO, MEDITERRANEAN_FOREST, DLC_MANGROVEFOREST, DLC_FORESTDEAD, LEAVES, GRASS_SNOW, DIRT_SNOW, DLC_CRACKED, ROAD2. Leave open ground for eight towns, and a ford or a gap wherever water would part the players.
>
> This is a drawing for another map, a coast in the northwest with a strip of beach, and a stream that runs to it, to show the form:
> ```draw
> edge BEACH depth 20 from northwest rough 4
> edge WATER depth 17 from northwest rough 4
> line WATER width 3 through 55 12, 52 50, 70 99
> spot SHALLOW radius 4 at 52 50
> ```
>
> Give one ```draw block for this layout, and no words outside it.

**Vitruvius:** ```draw
edge BEACH depth 17 from northeast rough 4
edge WATER depth 14 from northeast rough 4
line PINE_FOREST width 4 from 9 12 to, 12 50, 8 88
```

> **They ask:** The program cannot draw this yet:
> - `line PINE_FOREST width 4 from 9 12 to, 12 50, 8 88` is not complete. Write it like this: `line TERRAIN width 4 through 0 30, 50 50, 99 70`
>
> Write the whole drawing again with these things mended.

**Vitruvius:** ```draw
edge BEACH depth 17 from northeast rough 4
edge WATER depth 14 from northeast rough 4
line PINE_FOREST width 4 through 9 12, 12 50, 8 88
```

---

### 32

> **They ask:** We draw the land of a map. The wish: emperors of Rome, a map for each of them. Augustus, Trajan, Hadrian and the rest. Make them fit the man.
> This layout is Trajan: the great river from west to east, and a causeway of shallows across it in the very middle, where his bridge stood
> The plan says of the lands: grass everywhere, one land for each player, and the great river from west to east, and a causeway of shallows across it in the very middle, where his bridge stood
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
line WATER width 6 from 0 6 to, 30 34, 50 50, 70 66, 99 94
line SHALLOW width 4 through 57 43, 43 57 rough 0
```

> **They ask:** The program cannot draw this yet:
> - `line WATER width 6 from 0 6 to, 30 34, 50 50, 70 66, 99 94` is not complete. Write it like this: `line TERRAIN width 4 through 0 30, 50 50, 99 70`
>
> Write the whole drawing again with these things mended.

**Vitruvius:** ```draw
line WATER width 6 through 0 6, 30 34, 50 50, 70 66, 99 94
line SHALLOW width 4 through 57 43, 43 57 rough 0
```

---

### 33

> **They ask:** We draw the land of a map. The wish: Steppe empires, Mongols etc. Mostly wide open, but not boring!! No forests you have to chop through.
> This layout is The Dust Bowl: a wide hollow of cracked earth in the middle with a rim of low hills, open at four places
> The plan says of the lands: dry earth everywhere, one land for each player, and a wide hollow of cracked earth in the middle with a rim of low hills, open at four places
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
spot DLC_CRACKED at 50 50 rough 3
ring DIRT3 width 4 height 3 radius 21 around 50 50 gaps 4
```

> **They ask:** The program cannot draw this yet:
> - `spot DLC_CRACKED at 50 50 rough 3` is not complete. Write it like this: `spot TERRAIN radius 8 at 50 50`
>
> Write the whole drawing again with these things mended.

**Vitruvius:** ```draw
spot DLC_CRACKED radius 15 at 50 50 rough 3
ring DIRT3 width 4 height 3 radius 21 around 50 50 gaps 4
```

---

### 34

> **They ask:** We draw the land of a map. The wish: The same valley in every season and every state: spring flood, summer, autumn, winter, war, peace.
> This layout is High Summer: the same river from west to east, gone to a string of four pools in cracked mud
> The plan says of the lands: dry earth everywhere, one land for each player, and the same river from west to east, gone to a string of four pools in cracked mud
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
line DLC_CRACKED width 6 through 0 2, 30 28, 50 52, 72 68, 99 97
spot WATER at 18 18
spot WATER radius 3 at 39 39
spot WATER radius 3 at 61 61
spot WATER radius 3 at 82 82
```

> **They ask:** The program cannot draw this yet:
> - `spot WATER at 18 18` is not complete. Write it like this: `spot TERRAIN radius 8 at 50 50`
>
> Write the whole drawing again with these things mended.

**Vitruvius:** ```draw
line DLC_CRACKED width 6 through 0 2, 30 28, 50 52, 72 68, 99 97
spot WATER radius 3 at 18 18
spot WATER radius 3 at 39 39
spot WATER radius 3 at 61 61
spot WATER radius 3 at 82 82
```

---

### 35

> **They ask:** We draw the land of a map. The wish: Medieval England, borders, moors, castles, the channel. one file, a different county every time
> This layout is The Severn: a river that winds from the north corner to the southwest side with fords at two of its bends
> The plan says of the lands: grass everywhere, one land for each player, and a river that winds from the north corner to the southwest side with fords at two of its bends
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
line WATER width 4 from 99 0 to, 62 28, 56 52, 30 58, 0 80
spot SHALLOW radius 4 at 62 28
spot SHALLOW radius 4 at 30 58
```

> **They ask:** The program cannot draw this yet:
> - `line WATER width 4 from 99 0 to, 62 28, 56 52, 30 58, 0 80` is not complete. Write it like this: `line TERRAIN width 4 through 0 30, 50 50, 99 70`
>
> Write the whole drawing again with these things mended.

**Vitruvius:** ```draw
line WATER width 4 through 99 0, 62 28, 56 52, 30 58, 0 80
spot SHALLOW radius 4 at 62 28
spot SHALLOW radius 4 at 30 58
```

---

### 36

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

### 37

> **They ask:** We draw the land of a map. The wish: Pirates of the Caribbean type stuff, loads of islands and hidden bays, gold on the small ones
> This layout is The Hidden Bay: one large island in the middle with a bay that opens to the south
> The plan says of the lands: water everywhere, one land for each player, and one large island in the middle with a bay that opens to the south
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
spot GRASS at 50 50 rough 4
spot WATER radius 7 at 46 54
line WATER width 7 through 46 54, 30 70
```

> **They ask:** The program cannot draw this yet:
> - `spot GRASS at 50 50 rough 4` is not complete. Write it like this: `spot TERRAIN radius 8 at 50 50`
> - `spot WATER` is not seen, for the ground there is WATER already
> - `line WATER` is not seen, for the ground there is WATER already
>
> Write the whole drawing again with these things mended.

**Vitruvius:** ```draw
spot GRASS radius 18 at 50 50 rough 4
spot WATER radius 7 at 46 54
line WATER width 7 through 46 54, 30 70
```

---

### 38

> **They ask:** We draw the land of a map. The wish: I'd like a jungle map with say a dozen different faces. Rivers, clearings, ruins. Relics hidden in the trees.
> This layout is Green Walls: three belts of jungle from the northwest side toward the southeast side, broken so that armies can pass
> The plan says of the lands: grass everywhere, one land for each player, and three belts of jungle from the northwest side toward the southeast side, broken so that armies can pass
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
line JUNGLE width 5 from 34 25 to, 36 75
line JUNGLE width 5 through 50 10, 50 40
line JUNGLE width 5 through 50 60, 50 90
line JUNGLE width 5 through 66 25, 64 75
```

> **They ask:** The program cannot draw this yet:
> - `line JUNGLE width 5 from 34 25 to, 36 75` is not complete. Write it like this: `line TERRAIN width 4 through 0 30, 50 50, 99 70`
>
> Write the whole drawing again with these things mended.

**Vitruvius:** ```draw
line JUNGLE width 5 through 34 25, 36 75
line JUNGLE width 5 through 50 10, 50 40
line JUNGLE width 5 through 50 60, 50 90
line JUNGLE width 5 through 66 25, 64 75
```

---

### 39

> **They ask:** We draw the land of a map. The wish: Water maps only! islands, straits, lagoons, i want to be surprised each time but always ships
> This layout is Twin Isles: two large islands facing each other across a narrow water, one to the west and one to the east
> The plan says of the lands: water everywhere, one land for each player, and two large islands facing each other across a narrow water, one to the west and one to the east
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
spot HILL radius 9 at 36 36 rough 4
spot GRASS radius 9 at 64 64 rough 4
```

> **They ask:** The program cannot draw this yet:
> - `HILL` is no terrain that we know
>
> Write the whole drawing again with these things mended.

**Vitruvius:** ```draw
spot GRASS radius 9 at 36 36 rough 4
spot GRASS radius 9 at 64 64 rough 4
```

---

### 40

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

[Back to the list](README.md)
