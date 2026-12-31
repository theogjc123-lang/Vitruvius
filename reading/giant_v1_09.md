# The giant workshop: lists of layouts, and drawings, page 9 of 9

### 240

> **They ask:** Plan a random map for Age of Empires II: Definitive Edition. Write no script yet. Give exactly these lines, each saying in plain words what stands there and how much of it. This is a plan for another map, to show the form:
>
> Theme: An open plain for quick battles
> Players: in a circle
> Lands: grass everywhere; one land of 45 percent for each player
> Heights: twelve small hills of up to 3 steps, away from the towns
> Forests: woods of 9 percent in 12 clumps, then 15 small groves
> Ground: patches of dirt, and longer grass
> Roads and fords: open ground: all players can reach each other
> Town: one Town Center, villagers, a scout and 4 sheep
> Near resources: 6 berries, 7 gold, 5 stone, 2 boars and 3 deer
> Far resources: two gold mines of 4 and one stone mine for each player, and 5 relics
> Wild things: a few wolves, hawks and flowers
>
> Now the plan for this wish. Choose everything anew, so that it fits:
> All the water you have, in one file.
> This layout is Craterlake: grass everywhere; a water land of 85 percent; a grass 2 land of 15 percent; one grass land of 50 percent for each player

**Vitruvius:** Theme: Craterlake, one land among many
Players: in a circle
Lands: grass everywhere; a water land of 85 percent; a grass 2 land of 15 percent; one grass land of 50 percent for each player
Heights: 15 hills of up to 7 steps, more on larger maps; 14 hills of up to 7 steps, more on larger maps
Forests: pine forest of 10 percent in 10 clumps on grass, forest of 4 percent in 20 clumps on grass
Ground: med water of 40 percent in 3 clumps on water, deep water of 25 percent in 6 clumps on med water, med water of 1 percent in 5 clumps on deep water, grass 3 of 2 percent in 24 clumps on grass
Roads and fords: a way that joins all lands; on it leaves becomes water, pine forest becomes water
Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
Near resources: 2 groups of 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 4 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
Far resources: 5 relics, each apart
Wild things: 2 oak forest trees for each player; 3 oak forest trees for each player; 2 groups of 4 wolves on grass 2; 2 wolves for each player; 16 dorado, more on larger maps; 16 tuna, more on larger maps

---

### 241

> **They ask:** We draw the land of a map. The wish: A fantasy world map set, a dark kingdom, elf woods, dwarf hills, that kind of thing. Give every one its own mood.
> This layout is The Dead Marsh: a wide mere with a dry island in it, dead trees at its edge
> The plan says of the lands: grass everywhere, one land for each player, and a wide mere with a dry island in it, dead trees at its edge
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
spot MUDDY_SHALLOW radius 19 at 50 50 rough 5
spot GRASS radius 6 at 50 50 rough 2
spot DLC_FORESTDEAD radius 3 at 34 34
spot DLC_FORESTDEAD radius 3 at 66 66
spot DLC_FORESTDEAD radius 3 at 66 34
spot DLC_FORESTDEAD radius 3 at 34 66
```

---

### 242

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

### 243

> **They ask:** We draw the land of a map. The wish: incas and jungle. high places, terraces, thin roads. also some maps with no height at all pls
> This layout is The High Lake: a lake upon a high plain, with the towns below
> The plan says of the lands: grass everywhere, one land for each player, and a lake upon a high plain, with the towns below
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
spot DIRT3 radius 18 height 4 at 50 50 rough 3
spot WATER radius 9 at 50 50 rough 2
```

---

### 244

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

### 245

> **They ask:** We draw the land of a map. The wish: Water maps only! islands, straits, lagoons, i want to be surprised each time but always ships
> This layout is The Lagoon: a ring of land around still water, open to the sea at four places, towns out in the deep
> The plan says of the lands: water everywhere, one land for each player, and a ring of land around still water, open to the sea at four places, towns out in the deep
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
ring GRASS width 6 radius 20 around 50 50 gaps 4
spot SHALLOW radius 7 at 50 50
```

---

### 246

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
spot WATER radius 3 at 18 18
spot WATER radius 3 at 39 39
spot WATER radius 3 at 61 61
spot WATER radius 3 at 82 82
```

---

### 247

> **They ask:** We draw the land of a map. The wish: the sea should come right into the land
> This layout is The Finger: an arm of the sea from the northeast side to the middle of the land
> The plan says of the lands: grass everywhere, one land for each player, and an arm of the sea from the northeast side to the middle of the land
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
line BEACH width 11 through 99 50, 74 50, 51 50
line WATER width 7 through 99 50, 74 50, 52 50
```

---

### 248

> **They ask:** We build a giant random map for Age of Empires II: Definitive Edition. It holds 3 layouts, and the game chooses one of them each time it is played. The wish: I'd like a jungle map with say a dozen different faces. Rivers, clearings, ruins. Relics hidden in the trees.
>
> Write no script yet. Give 3 lines, one for each layout: its own name, a colon, then where the water, the woods and the heights lie, and what is worth fighting for. The layouts share the wish, but no two may have the same shape of land. Two lines of another map, to show the form:
> The Long Lake: a narrow lake from west to east that keeps the towns apart, with gold on its two shores
> The Broken Ring: a ring of dark pines around the middle, open at four places, and the relics inside it
>
> These we have already. Give others:
> The Temple Clearing: a wide clearing in the middle ringed with thick jungle, five narrow ways in, relics at its heart
> Green Walls: three belts of jungle from the northwest side toward the southeast side, broken so that armies can pass
> The Brown River: a muddy river from north to south with jungle in patches on both banks and two fords

**Vitruvius:** The Drowned Forest: shallow water over the whole middle with islands of mangrove in it
The Old Road: a paved road from the southwest side to the northeast side that the leaves have half covered, a ruined square in the middle
The High Falls: a green plateau toward the north, and a stream that leaves it and runs to the south corner

---

[Back to the list](README.md)
