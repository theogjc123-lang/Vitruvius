# The giant workshop: lists of layouts, and drawings, page 1 of 3

### 1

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

### 2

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
line WATER width 4 through 99 0, 62 28, 56 52, 30 58, 0 80
spot SHALLOW radius 4 at 62 28
spot SHALLOW radius 4 at 30 58
```

---

### 3

> **They ask:** We build a giant random map for Age of Empires II: Definitive Edition. It holds 3 layouts, and the game chooses one of them each time it is played. The wish: the Silk Road!! deserts mountains oases caravans. lots of maps in one file so it never gets old
>
> Write no script yet. Give 3 lines, one for each layout: its own name, a colon, then where the water, the woods and the heights lie, and what is worth fighting for. The layouts share the wish, but no two may have the same shape of land. Two lines of another map, to show the form:
> The Long Lake: a narrow lake from west to east that keeps the towns apart, with gold on its two shores
> The Broken Ring: a ring of dark pines around the middle, open at four places, and the relics inside it
>
> These we have already. Give others:
> Two Oases: two green places with water, one toward the north corner and one toward the south corner, and sand everywhere else
> The Oasis Road: a road from west to east through empty desert, with a green oasis where it bends in the middle
> The Salt Lake: a dead white lake in the middle with a shore of cracked earth

**Vitruvius:** The Moving Sands: six dunes in two rows across the desert, high enough to shoot from
The Iron Gate: a belt of dead forest from north to south with three gaps in it, and stone on both sides of every gap
The Bamboo End: the far end of the road: green country with a belt of bamboo across it from the southwest side to the northeast side, cut by the road

---

### 4

> **They ask:** We build a giant random map for Age of Empires II: Definitive Edition. It holds 3 layouts, and the game chooses one of them each time it is played. The wish: Water maps only! islands, straits, lagoons, i want to be surprised each time but always ships
>
> Write no script yet. Give 3 lines, one for each layout: its own name, a colon, then where the water, the woods and the heights lie, and what is worth fighting for. The layouts share the wish, but no two may have the same shape of land. Two lines of another map, to show the form:
> The Long Lake: a narrow lake from west to east that keeps the towns apart, with gold on its two shores
> The Broken Ring: a ring of dark pines around the middle, open at four places, and the relics inside it
>
> These we have already. Give others:
> The Lagoon: a ring of land around still water, open to the sea at four places, towns out in the deep
> Stepping Stones: a chain of seven small islands from west to east
> The Strait: a long bar of land from north to south across the sea, with one gap in the middle for the ships

**Vitruvius:** Twin Isles: two large islands facing each other across a narrow water, one to the west and one to the east
The Inland Sea: dry land all round a great sea in the middle, wide enough for war fleets
The Green Heart: one large island in the middle with a high crown and a lake upon it

---

### 5

> **They ask:** We draw the land of a map. The wish: Medieval England, borders, moors, castles, the channel. one file, a different county every time
> This layout is The Fens: flat wet land with five shallow meres that slow an army and stop none
> The plan says of the lands: grass everywhere, one land for each player, and flat wet land with five shallow meres that slow an army and stop none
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
spot SHALLOW radius 7 at 50 50 rough 4
spot SHALLOW radius 5 at 50 25 rough 3
spot SHALLOW radius 5 at 75 50 rough 3
spot SHALLOW radius 5 at 50 75 rough 3
spot SHALLOW radius 5 at 25 50 rough 3
```

---

### 6

> **They ask:** We draw the land of a map. The wish: Hannibal's war with Rome, one map with loads of different battlefields. Snow, rivers, dry south, whatever fits.
> This layout is Zama: desert without water, two high dunes to the north and south, and elephants between them
> The plan says of the lands: desert everywhere, one land for each player, and desert without water, two high dunes to the north and south, and elephants between them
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
spot DESERT radius 7 height 3 at 68 32 rough 3
spot DESERT radius 7 height 3 at 32 68 rough 3
```

---

### 7

> **They ask:** We draw the land of a map. The wish: Vikings. Many layouts. Some of them mostly water, some mostly land, all cold.
> This layout is Black Pines: an endless land of snow with a cross of thick pine forest that parts it into four, open only at the middle
> The plan says of the lands: snow everywhere, one land for each player, and an endless land of snow with a cross of thick pine forest that parts it into four, open only at the middle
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
> This is a drawing for another map, a ring of forest around a pond, with four gates, to show the form:
> ```draw
> ring FOREST width 4 radius 24 around 50 50 gaps 4
> spot WATER radius 6 at 50 50
> ```
>
> Give one ```draw block for this layout, and no words outside it.

**Vitruvius:** ```draw
line SNOW_FOREST width 5 through 50 3, 50 36
line SNOW_FOREST width 5 through 50 64, 50 96
line SNOW_FOREST width 5 through 3 50, 36 50
line SNOW_FOREST width 5 through 64 50, 96 50
```

---

### 8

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
spot SHALLOW radius 4 at 30 38
spot SHALLOW radius 4 at 70 60
```

---

### 9

> **They ask:** We draw the land of a map. The wish: Vikings. Many layouts. Some of them mostly water, some mostly land, all cold.
> This layout is The Fjord: a long arm of the sea that reaches from the northwest side deep into snowy land, with high ground on both its shores
> The plan says of the lands: snow everywhere, one land for each player, and a long arm of the sea that reaches from the northwest side deep into snowy land, with high ground on both its shores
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
line GRASS_SNOW width 5 height 3 through 32 6, 36 30, 40 52
line GRASS_SNOW width 5 height 3 through 68 6, 64 30, 60 52
line WATER width 9 through 50 0, 48 30, 50 58
```

---

### 10

> **They ask:** We draw the land of a map. The wish: the Silk Road!! deserts mountains oases caravans. lots of maps in one file so it never gets old
> This layout is The Iron Gate: a belt of dead forest from north to south with three gaps in it, and stone on both sides of every gap
> The plan says of the lands: dry earth everywhere, one land for each player, and a belt of dead forest from north to south with three gaps in it, and stone on both sides of every gap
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
line DLC_FORESTDEAD width 4 through 99 0, 82 18
line DLC_FORESTDEAD width 4 through 71 29, 56 44
line DLC_FORESTDEAD width 4 through 44 56, 29 71
line DLC_FORESTDEAD width 4 through 18 82, 0 99
```

---

### 11

> **They ask:** We draw the land of a map. The wish: the Silk Road!! deserts mountains oases caravans. lots of maps in one file so it never gets old
> This layout is The Bamboo End: the far end of the road: green country with a belt of bamboo across it from the southwest side to the northeast side, cut by the road
> The plan says of the lands: grass everywhere, one land for each player, and the far end of the road: green country with a belt of bamboo across it from the southwest side to the northeast side, cut by the road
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
line BAMBOO width 6 through 0 46, 42 50
line BAMBOO width 6 through 58 50, 99 54
line ROAD width 2 through 50 0, 50 99
```

---

### 12

> **They ask:** We build a giant random map for Age of Empires II: Definitive Edition. It holds 6 layouts, and the game chooses one of them each time it is played. The wish: Medieval England, borders, moors, castles, the channel. one file, a different county every time
>
> Write no script yet. Give 6 lines, one for each layout: its own name, a colon, then where the water, the woods and the heights lie, and what is worth fighting for. The layouts share the wish, but no two may have the same shape of land. Two lines of another map, to show the form:
> The Long Lake: a narrow lake from west to east that keeps the towns apart, with gold on its two shores
> The Broken Ring: a ring of dark pines around the middle, open at four places, and the relics inside it

**Vitruvius:** The Scottish Border: a thin line of pines from the southwest side to the northeast side with four gaps, moor on both sides
The Channel: sea in the whole south corner with a white beach, and a harbour cut into the land
The Fens: flat wet land with five shallow meres that slow an army and stop none
The Greenwood: one round forest in the middle with a hidden clearing and a road straight through it from north to south
The Severn: a river that winds from the north corner to the southwest side with fords at two of its bends
The White Cliffs: a high chalk ridge along the southeast side with the sea below it and two ways down

---

### 13

> **They ask:** We build a giant random map for Age of Empires II: Definitive Edition. It holds 3 layouts, and the game chooses one of them each time it is played. The wish: Medieval England, borders, moors, castles, the channel. one file, a different county every time
>
> Write no script yet. Give 3 lines, one for each layout: its own name, a colon, then where the water, the woods and the heights lie, and what is worth fighting for. The layouts share the wish, but no two may have the same shape of land. Two lines of another map, to show the form:
> The Long Lake: a narrow lake from west to east that keeps the towns apart, with gold on its two shores
> The Broken Ring: a ring of dark pines around the middle, open at four places, and the relics inside it
>
> These we have already. Give others:
> The Greenwood: one round forest in the middle with a hidden clearing and a road straight through it from north to south
> The White Cliffs: a high chalk ridge along the southeast side with the sea below it and two ways down
> The Scottish Border: a thin line of pines from the southwest side to the northeast side with four gaps, moor on both sides

**Vitruvius:** The Channel: sea in the whole south corner with a white beach, and a harbour cut into the land
The Fens: flat wet land with five shallow meres that slow an army and stop none
The Severn: a river that winds from the north corner to the southwest side with fords at two of its bends

---

### 14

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

### 15

> **They ask:** We draw the land of a map. The wish: Vikings. Many layouts. Some of them mostly water, some mostly land, all cold.
> This layout is The Frozen Lake: a round lake of ice in the middle, water at its heart, and gold on the snow around it
> The plan says of the lands: thin snow on grass everywhere, one land for each player, and a round lake of ice in the middle, water at its heart, and gold on the snow around it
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
spot ICE radius 17 at 50 50 rough 3
spot WATER radius 6 at 50 50 rough 3
```

---

### 16

> **They ask:** We build a giant random map for Age of Empires II: Definitive Edition. It holds 3 layouts, and the game chooses one of them each time it is played. The wish: Sieges. Every layout should have a natural fortress somewhere, the kind of ground a general would pay for.
>
> Write no script yet. Give 3 lines, one for each layout: its own name, a colon, then where the water, the woods and the heights lie, and what is worth fighting for. The layouts share the wish, but no two may have the same shape of land. Two lines of another map, to show the form:
> The Long Lake: a narrow lake from west to east that keeps the towns apart, with gold on its two shores
> The Broken Ring: a ring of dark pines around the middle, open at four places, and the relics inside it
>
> These we have already. Give others:
> The Causeway: a wide marsh in the middle with one dry road across it from west to east
> The Thorn Ring: a full circle of thick thorny wood with two gates, and high ground inside
> The Moat: a round island inside a ring of water, reached by four dry ways

**Vitruvius:** The River Bend: a river that runs round three sides of a hill and leaves one side open to the southeast
The Double Wall: a ring of forest with four gates, and inside it two curved walls of pine that hide the middle
The Saddle: two steep hills close together in the middle with a low saddle between them

---

### 17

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
spot SHALLOW radius 18 at 50 50 rough 5
line DIRT width 4 through 34 34, 50 50, 66 66
```

---

### 18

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
line ROAD width 2 through 0 0, 50 50, 99 99
line ROAD width 2 through 99 0, 50 50, 0 99
spot ROAD radius 6 at 50 50
```

---

### 19

> **They ask:** We draw the land of a map. The wish: I'd like a jungle map with say a dozen different faces. Rivers, clearings, ruins. Relics hidden in the trees.
> This layout is The Old Road: a paved road from the southwest side to the northeast side that the leaves have half covered, a ruined square in the middle
> The plan says of the lands: grass everywhere, one land for each player, and a paved road from the southwest side to the northeast side that the leaves have half covered, a ruined square in the middle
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
line LEAVES width 8 through 0 50, 50 48, 99 50
line ROAD2 width 2 through 0 50, 50 48, 99 50
spot ROAD2 radius 5 at 50 49
```

---

### 20

> **They ask:** We draw the land of a map. The wish: I'd like a jungle map with say a dozen different faces. Rivers, clearings, ruins. Relics hidden in the trees.
> This layout is The Brown River: a muddy river from north to south with jungle in patches on both banks and two fords
> The plan says of the lands: grass everywhere, one land for each player, and a muddy river from north to south with jungle in patches on both banks and two fords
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
line WATER width 4 through 99 0, 58 38, 44 64, 0 99
spot JUNGLE radius 5 at 36 34
spot JUNGLE radius 5 at 66 66
spot SHALLOW radius 4 at 58 38
spot SHALLOW radius 4 at 44 64
```

---

### 21

> **They ask:** We build a giant random map for Age of Empires II: Definitive Edition. It holds 6 layouts, and the game chooses one of them each time it is played. The wish: A map pack about the great rivers of the world but as one single map, please. I want a different river every game.
>
> Write no script yet. Give 6 lines, one for each layout: its own name, a colon, then where the water, the woods and the heights lie, and what is worth fighting for. The layouts share the wish, but no two may have the same shape of land. Two lines of another map, to show the form:
> The Long Lake: a narrow lake from west to east that keeps the towns apart, with gold on its two shores
> The Broken Ring: a ring of dark pines around the middle, open at four places, and the relics inside it

**Vitruvius:** The Nile: one broad river from north to south through the desert, green on both banks, with three fords
The Danube: a river from west to east that splits around a long island in the middle, with fords onto the island
The Mekong Delta: a river that enters from the north corner and breaks into three arms before it reaches the sea in the south
The Frozen Volga: a wide river of ice from west to east that armies can walk over, deep snow on both sides
The Yellow River: a great bend: the river comes in on the southwest side, climbs to the north and turns back to the southeast side
Two Rivers: two rivers side by side from north to south with a rich green strip between them

---

### 22

> **They ask:** We draw the land of a map. The wish: the Silk Road!! deserts mountains oases caravans. lots of maps in one file so it never gets old
> This layout is The Moving Sands: six dunes in two rows across the desert, high enough to shoot from
> The plan says of the lands: desert everywhere, one land for each player, and six dunes in two rows across the desert, high enough to shoot from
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
spot DESERT radius 5 height 3 at 38 30
spot DESERT radius 5 height 3 at 58 26
spot DESERT radius 5 height 3 at 74 42
spot DESERT radius 5 height 3 at 26 58
spot DESERT radius 5 height 3 at 42 74
spot DESERT radius 5 height 3 at 62 70
```

---

### 23

> **They ask:** We draw the land of a map. The wish: One big random map for 1v1 ladder practice: every kind of open map there is, nothing silly
> This layout is Broken Woods: four strips of forest between the towns that are easy to walk around
> The plan says of the lands: grass everywhere, one land for each player, and four strips of forest between the towns that are easy to walk around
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
line FOREST width 4 through 38 30, 50 26, 62 30
line FOREST width 4 through 38 70, 50 74, 62 70
line FOREST width 4 through 30 40, 26 50, 30 60
line FOREST width 4 through 70 40, 74 50, 70 60
```

---

### 24

> **They ask:** We draw the land of a map. The wish: A map pack about the great rivers of the world but as one single map, please. I want a different river every game.
> This layout is The Danube: a river from west to east that splits around a long island in the middle, with fords onto the island
> The plan says of the lands: grass everywhere, one land for each player, and a river from west to east that splits around a long island in the middle, with fords onto the island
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
line WATER width 4 through 0 0, 28 28, 42 60, 72 72, 99 99
line WATER width 4 through 28 28, 60 42, 72 72
spot SHALLOW radius 5 at 42 60
spot SHALLOW radius 5 at 60 42
```

---

### 25

> **They ask:** We draw the land of a map. The wish: the Silk Road!! deserts mountains oases caravans. lots of maps in one file so it never gets old
> This layout is The Oasis Road: a road from west to east through empty desert, with a green oasis where it bends in the middle
> The plan says of the lands: desert everywhere, one land for each player, and a road from west to east through empty desert, with a green oasis where it bends in the middle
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
line ROAD width 2 through 0 5, 30 38, 50 50, 70 62, 99 95
spot GRASS radius 9 at 50 50 rough 3
spot WATER radius 4 at 50 50
```

---

### 26

> **They ask:** We draw the land of a map. The wish: I'd like a jungle map with say a dozen different faces. Rivers, clearings, ruins. Relics hidden in the trees.
> This layout is The Temple Clearing: a wide clearing in the middle ringed with thick jungle, five narrow ways in, relics at its heart
> The plan says of the lands: grass everywhere, one land for each player, and a wide clearing in the middle ringed with thick jungle, five narrow ways in, relics at its heart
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
ring JUNGLE width 6 radius 22 around 50 50 gaps 5
spot LEAVES radius 9 at 50 50
```

---

### 27

> **They ask:** We draw the land of a map. The wish: One big random map for 1v1 ladder practice: every kind of open map there is, nothing silly
> This layout is Four Ponds: four ponds in a square around an open middle
> The plan says of the lands: grass everywhere, one land for each player, and four ponds in a square around an open middle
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
spot WATER radius 5 at 50 28
spot WATER radius 5 at 72 50
spot WATER radius 5 at 50 72
spot WATER radius 5 at 28 50
```

---

### 28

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
spot DLC_CRACKED radius 18 at 50 50 rough 5
spot SHALLOW radius 11 at 50 50 rough 4
```

---

### 29

> **They ask:** We draw the land of a map. The wish: Sieges. Every layout should have a natural fortress somewhere, the kind of ground a general would pay for.
> This layout is The Saddle: two steep hills close together in the middle with a low saddle between them
> The plan says of the lands: grass everywhere, one land for each player, and two steep hills close together in the middle with a low saddle between them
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
spot DIRT radius 9 height 5 at 38 38 rough 2
spot DIRT radius 9 height 5 at 62 62 rough 2
line ROAD width 2 through 80 20, 50 50, 20 80
```

---

### 30

> **They ask:** We draw the land of a map. The wish: Hannibal's war with Rome, one map with loads of different battlefields. Snow, rivers, dry south, whatever fits.
> This layout is The Gates of Capua: a round belt of woods with four gates, and the richest gold in the dusty square inside it
> The plan says of the lands: grass everywhere, one land for each player, and a round belt of woods with four gates, and the richest gold in the dusty square inside it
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
ring FOREST width 3 radius 19 around 50 50 gaps 4
spot DIRT radius 8 at 50 50
```

---

### 31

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
spot LEAVES radius 10 height 5 at 64 36 rough 3
line WATER width 3 through 50 50, 30 66, 0 99
spot SHALLOW radius 4 at 28 68
```

---

[Next page](giant_v1_02.md)
