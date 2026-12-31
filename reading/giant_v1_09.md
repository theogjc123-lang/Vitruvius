# The giant workshop: lists of layouts, and drawings, page 9 of 9

### 239

> **They ask:** We draw the land of a map. The wish: The Crusades. Dry hills, coast, great sieges. I want at least one map where water is what we fight for.
> This layout is The Dry Cistern: a square of paved ground in the middle, closed in by four short woods of dead trees
> The plan says of the lands: desert everywhere, one land for each player, and a square of paved ground in the middle, closed in by four short woods of dead trees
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
> This is a drawing for another map, a ring of forest around a pond, with four gates, to show the form:
> ```draw
> ring FOREST width 4 radius 24 around 50 50 gaps 4
> spot WATER radius 6 at 50 50
> ```
>
> Give one ```draw block for this layout, and no words outside it.

**Vitruvius:** ```draw
spot ROAD2 radius 9 at 50 50
line DLC_FORESTDEAD width 3 through 38 32, 62 32
line DLC_FORESTDEAD width 3 through 38 68, 62 68
line DLC_FORESTDEAD width 3 through 32 40, 32 60
line DLC_FORESTDEAD width 3 through 68 40, 68 60
```

---

### 240

> **They ask:** We draw the land of a map. The wish: I want sea in just one corner, for a few docks.
> This layout is The Last Harbour: the sea in the south corner and dry land everywhere else
> The plan says of the lands: dry earth everywhere, one land for each player, and the sea in the south corner and dry land everywhere else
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
edge BEACH depth 32 from south rough 3
edge WATER depth 28 from south rough 3
```

---

### 241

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
line FOREST width 6 through 50 0, 50 22
line FOREST width 6 through 50 31, 50 69
line FOREST width 6 through 50 78, 50 99
line FOREST width 6 through 0 50, 22 50
line FOREST width 6 through 31 50, 69 50
line FOREST width 6 through 78 50, 99 50
```

---

### 242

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
line ICE width 6 through 0 2, 30 28, 50 52, 72 68, 99 97
spot SNOW_FOREST radius 4 at 62 34
spot SNOW_FOREST radius 4 at 36 66
```

---

### 243

> **They ask:** We draw the land of a map. The wish: One big random map for 1v1 ladder practice: every kind of open map there is, nothing silly
> This layout is The Long Hill: one long hill from west to east that both sides want to hold
> The plan says of the lands: grass everywhere, one land for each player, and one long hill from west to east that both sides want to hold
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
line GRASS3 width 9 height 3 through 25 25, 50 50, 75 75
```

---

### 244

> **They ask:** We draw the land of a map. The wish: A map pack about the great rivers of the world but as one single map, please. I want a different river every game.
> This layout is The Frozen Volga: a wide river of ice from west to east that armies can walk over, deep snow on both sides
> The plan says of the lands: snow everywhere, one land for each player, and a wide river of ice from west to east that armies can walk over, deep snow on both sides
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
line ICE width 10 through 0 12, 35 40, 65 58, 99 88
```

---

### 245

> **They ask:** We draw the land of a map. The wish: One side of the map should be sea.
> This layout is The Salt Wind: the sea along the northeast side with a strip of beach before it
> The plan says of the lands: grass everywhere, one land for each player, and the sea along the northeast side with a strip of beach before it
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
edge BEACH depth 18 from northeast rough 3
edge WATER depth 14 from northeast rough 3
```

---

### 246

> **They ask:** We build a giant random map for Age of Empires II: Definitive Edition. It holds 6 layouts, and the game chooses one of them each time it is played. The wish: Greek city-states! seas and mountains, everybody close to the coast, one map with all of it
>
> Write no script yet. Give 6 lines, one for each layout: its own name, a colon, then where the water, the woods and the heights lie, and what is worth fighting for. The layouts share the wish, but no two may have the same shape of land. Two lines of another map, to show the form:
> The Long Lake: a narrow lake from west to east that keeps the towns apart, with gold on its two shores
> The Broken Ring: a ring of dark pines around the middle, open at four places, and the relics inside it

**Vitruvius:** The Isthmus: sea on both sides, southwest and northeast, and a broad neck of land between them
The Hot Gates: a mountain along the northwest side, the sea along the southeast side, and the road between them
The Cyclades: nine small islands in three rows in the middle of the sea
The Oracle: a high round terrace in the middle with olive woods below it, open on four sides
The Vale of Sparta: a long valley from north to south between two mountains, and a small stream down its middle
The Gulf: an arm of the sea that enters from the east corner and ends in the middle of the land

---

### 247

> **They ask:** We draw the land of a map. The wish: I want sea in just one corner, for a few docks.
> This layout is The Corner Sea: the sea in the north corner and dry land everywhere else
> The plan says of the lands: dry earth everywhere, one land for each player, and the sea in the north corner and dry land everywhere else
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
edge BEACH depth 32 from north rough 3
edge WATER depth 28 from north rough 3
```

---

### 248

> **They ask:** We draw the land of a map. The wish: Africa: savannah, the great river Niger, deserts. Lions and elephants everywhere please. Many layouts.
> This layout is The Edge of the Desert: desert over the whole north corner and savannah over the rest, with a pool where they meet
> The plan says of the lands: savannah everywhere, one land for each player, and desert over the whole north corner and savannah over the rest, with a pool where they meet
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
> This is a drawing for another map, a river from corner to corner with two fords, to show the form:
> ```draw
> line WATER width 4 through 0 30, 30 42, 50 50, 70 58, 99 70
> spot SHALLOW radius 4 at 30 42
> spot SHALLOW radius 4 at 70 58
> ```
>
> Give one ```draw block for this layout, and no words outside it.

**Vitruvius:** ```draw
edge DESERT depth 45 from north rough 6
spot WATER radius 5 at 66 34
```

---

[Back to the list](README.md)
