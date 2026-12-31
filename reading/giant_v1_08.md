# The giant workshop: lists of layouts, and drawings, page 8 of 9

### 208

> **They ask:** We build a giant random map for Age of Empires II: Definitive Edition. It holds 3 layouts, and the game chooses one of them each time it is played. The wish: Pirates of the Caribbean type stuff, loads of islands and hidden bays, gold on the small ones
>
> Write no script yet. Give 3 lines, one for each layout: its own name, a colon, then where the water, the woods and the heights lie, and what is worth fighting for. The layouts share the wish, but no two may have the same shape of land. Two lines of another map, to show the form:
> The Long Lake: a narrow lake from west to east that keeps the towns apart, with gold on its two shores
> The Broken Ring: a ring of dark pines around the middle, open at four places, and the relics inside it
>
> These we have already. Give others:
> Dead Man's Rocks: twelve scraps of land strewn over the sea around one green island
> The Windward Chain: six islands in a bow from north to west to south
> The Hidden Bay: one large island in the middle with a bay that opens to the south

**Vitruvius:** The Atoll: a broken ring of beach around bright shallow water, with a palm grove at the heart
The Sandbar: a long bar of sand from west to east, broken twice, with palms at its middle
The Two Horns: two curved islands that face each other like horns, one in the northwest and one in the southeast

---

### 209

> **They ask:** We draw the land of a map. The wish: just a road and open land, honest fighting
> This layout is The Road Home: a road from the north corner to the south corner with a paved square in the middle
> The plan says of the lands: grass everywhere, one land for each player, and a road from the north corner to the south corner with a paved square in the middle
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
line ROAD width 3 through 99 0, 50 50, 0 99
spot ROAD radius 6 at 50 50
```

---

### 210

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
> This layout is Stardom: water everywhere; one grass 2 land of 18 percent for each player

**Vitruvius:** Theme: Stardom, one land among many
Players: in a circle
Lands: water everywhere; one grass 2 land of 18 percent for each player
Heights: 15 hills of up to 7 steps on water, more on larger maps; 14 hills of up to 7 steps on grass 2, more on larger maps
Forests: forest of 4 percent in 6 clumps on grass 2, pine forest of 11 percent in 8 clumps on leaves
Ground: patches of dirt in the grass
Roads and fords: a way that joins all lands; on it water becomes shallow, med water becomes shallow, deep water becomes shallow
Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
Near resources: 2 sheep in each of 2 groups for each player, 4 deer for each player, 1 boar for each player, 7 gold for each player, 4 stone in each of 2 groups for each player, 6 berries for each player
Far resources: 3 groups of 3 gold, at least 40 tiles from the towns; 4 stone in each of 2 groups, at least 40 tiles from the towns; 2 relics, each apart, at least 25 tiles from the towns
Wild things: 2 oak forest trees for each player, 4 to 5 tiles from the town; 3 oak forest trees for each player, 6 to 8 tiles from the town; 13 dorado, more on larger maps; 13 tuna, more on larger maps; 13 snapper, more on larger maps; 5 marlin 1, more on larger maps

---

### 211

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
line GRASS3 width 7 height 4 through 38 18, 60 38, 82 60
line GRASS3 width 7 height 4 through 18 38, 40 60, 62 82
line ROAD width 2 through 0 0, 50 50, 99 99
```

---

### 212

> **They ask:** We draw the land of a map. The wish: Medieval England, borders, moors, castles, the channel. one file, a different county every time
> This layout is The Channel: sea in the whole south corner with a white beach, and a harbour cut into the land
> The plan says of the lands: grass everywhere, one land for each player, and sea in the whole south corner with a white beach, and a harbour cut into the land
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
edge BEACH depth 38 from south rough 3
edge WATER depth 34 from south rough 3
spot WATER radius 6 at 28 74
```

---

### 213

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
> A pack for a national cup: the classic lands, one drawn by lot.
> This layout is Duopoly: grass 2 everywhere; a grass 3 land of 1 percent, 4 steps high; another a grass 3 land of 1 percent, 4 steps high

**Vitruvius:** Theme: Duopoly, one land among many
Players: in a circle
Lands: grass 2 everywhere; a grass 3 land of 1 percent, 4 steps high; another a grass 3 land of 1 percent, 4 steps high
Heights: 20 hills of up to 7 steps on grass, more on larger maps
Forests: forest of 12 percent in 27 clumps on grass
Ground: grass 3 of 20 percent in 80 clumps on grass, grass of 12 percent in 50 clumps on grass 3
Roads and fords: all players can reach each other
Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
Near resources: 2 sheep in each of 2 groups for each player, 4 deer for each player, 1 boar for each player, 7 gold for each player, 5 stone for each player, 6 berries for each player
Far resources: 2 relics, each apart, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town
Wild things: 3 oak trees for each player; 20 oak trees on grass, more on larger maps; 2 wolves, each apart, more on larger maps; another 2 wolves, each apart, more on larger maps

---

### 214

> **They ask:** We draw the land of a map. The wish: emperors of Rome, a map for each of them. Augustus, Trajan, Hadrian and the rest. Make them fit the man.
> This layout is Hadrian: his wall from the southwest side to the northeast side, a raised bank with five gates
> The plan says of the lands: grass everywhere, one land for each player, and his wall from the southwest side to the northeast side, a raised bank with five gates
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
line DIRT width 3 height 3 through 0 50, 12 50 rough 0
line DIRT width 3 height 3 through 20 50, 32 50 rough 0
line DIRT width 3 height 3 through 40 50, 46 50 rough 0
line DIRT width 3 height 3 through 54 50, 60 50 rough 0
line DIRT width 3 height 3 through 68 50, 80 50 rough 0
line DIRT width 3 height 3 through 88 50, 99 50 rough 0
```

---

### 215

> **They ask:** We draw the land of a map. The wish: A fantasy world map set, a dark kingdom, elf woods, dwarf hills, that kind of thing. Give every one its own mood.
> This layout is The Dwarf Halls: one steep mountain in the middle with a lower step all round it, and a road that climbs it from the south
> The plan says of the lands: grass everywhere, one land for each player, and one steep mountain in the middle with a lower step all round it, and a road that climbs it from the south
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
spot DIRT3 radius 15 height 3 at 50 50 rough 2
spot DLC_ROCK radius 7 height 6 at 50 50
line ROAD width 2 through 0 99, 38 62
```

---

### 216

> **They ask:** We build a giant random map for Age of Empires II: Definitive Edition. It holds 3 layouts, and the game chooses one of them each time it is played. The wish: A fantasy world map set, a dark kingdom, elf woods, dwarf hills, that kind of thing. Give every one its own mood.
>
> Write no script yet. Give 3 lines, one for each layout: its own name, a colon, then where the water, the woods and the heights lie, and what is worth fighting for. The layouts share the wish, but no two may have the same shape of land. Two lines of another map, to show the form:
> The Long Lake: a narrow lake from west to east that keeps the towns apart, with gold on its two shores
> The Broken Ring: a ring of dark pines around the middle, open at four places, and the relics inside it
>
> These we have already. Give others:
> The Elven Wood: a wood of seven round groves with light green paths of leaves between them
> The Dark Gate: black dead woods in a ring with one gate only, and cracked earth inside it
> The White Waste: endless snow with a frozen lake toward the west and another toward the east

**Vitruvius:** The Dwarf Halls: one steep mountain in the middle with a lower step all round it, and a road that climbs it from the south
The Dead Marsh: a wide mere with a dry island in it, dead trees at its edge
The Last Bridge: a deep river from west to east that can be crossed at one place only, right in the middle

---

### 217

> **They ask:** We build a giant random map for Age of Empires II: Definitive Edition. It holds 6 layouts, and the game chooses one of them each time it is played. The wish: Pirates of the Caribbean type stuff, loads of islands and hidden bays, gold on the small ones
>
> Write no script yet. Give 6 lines, one for each layout: its own name, a colon, then where the water, the woods and the heights lie, and what is worth fighting for. The layouts share the wish, but no two may have the same shape of land. Two lines of another map, to show the form:
> The Long Lake: a narrow lake from west to east that keeps the towns apart, with gold on its two shores
> The Broken Ring: a ring of dark pines around the middle, open at four places, and the relics inside it

**Vitruvius:** The Atoll: a broken ring of beach around bright shallow water, with a palm grove at the heart
The Hidden Bay: one large island in the middle with a bay that opens to the south
The Windward Chain: six islands in a bow from north to west to south
The Sandbar: a long bar of sand from west to east, broken twice, with palms at its middle
Dead Man's Rocks: twelve scraps of land strewn over the sea around one green island
The Two Horns: two curved islands that face each other like horns, one in the northwest and one in the southeast

---

### 218

> **They ask:** We draw the land of a map. The wish: Sea map with one island that matters.
> This layout is The Landing: one large island toward the north corner and a small one toward the south corner
> The plan says of the lands: water everywhere, one land for each player, and one large island toward the north corner and a small one toward the south corner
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
spot GRASS radius 10 at 66 34 rough 4
spot GRASS radius 5 at 32 68 rough 2
```

---

### 219

> **They ask:** We draw the land of a map. The wish: Sea map with one island that matters.
> This layout is The Ferry: one large island toward the west corner and a small one toward the east corner
> The plan says of the lands: water everywhere, one land for each player, and one large island toward the west corner and a small one toward the east corner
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
spot GRASS radius 10 at 34 33 rough 4
spot GRASS radius 5 at 68 67 rough 2
```

---

### 220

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
> As many layouts as you can fit, and please keep every one playable.
> This layout is Boards Of Canada: grass everywhere; a grass 3 land of 60 percent

**Vitruvius:** Theme: Boards Of Canada, one land among many
Players: in a circle
Lands: grass everywhere; a grass 3 land of 60 percent
Heights: a few gentle hills
Forests: pine forest of 10 percent in 12 clumps on grass, forest of 1 percent in 3 clumps on grass
Ground: water of 1 percent in 20 clumps on grass
Roads and fords: all players can reach each other
Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 10 to 12 tiles from the town
Near resources: 3 gold for each player, 6 berries for each player, 2 sheep in each of 2 groups for each player, 4 deer for each player, 1 boar for each player, another 1 boar for each player
Far resources: 6 relics, each apart, at least 25 tiles from the towns; 4 stone in each of 2 groups, at least 40 tiles from the towns
Wild things: 4 macaw; 13 dorado, more on larger maps; 13 tuna, more on larger maps; 13 snapper, more on larger maps; 5 marlin 2, more on larger maps; 25 shore fish, more on larger maps

---

### 221

> **They ask:** We draw the land of a map. The wish: One side of the map should be sea.
> This layout is The Low Shore: the sea along the northwest side with a strip of beach before it
> The plan says of the lands: grass everywhere, one land for each player, and the sea along the northwest side with a strip of beach before it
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
edge BEACH depth 18 from northwest rough 3
edge WATER depth 14 from northwest rough 3
```

---

### 222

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
> As many layouts as you can fit, and please keep every one playable.
> This layout is Zero: water everywhere; a grass land of 4 percent as land 100

**Vitruvius:** Theme: Zero, one land among many
Players: in a circle
Lands: water everywhere; a grass land of 4 percent as land 100
Heights: a few gentle hills
Forests: pine forest of 16 percent in 11 clumps
Ground: patches of dirt in the grass
Roads and fords: all players can reach each other
Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
Far resources: 6 relics, each apart; 4 gold for each player; 7 gold on land 100; 2 groups of 5 gold on land 100; 5 stone on land 100
Wild things: 6 hawks; 13 dorado, more on larger maps; 13 tuna, more on larger maps; 13 snapper, more on larger maps; 5 marlin 2, more on larger maps; 25 shore fish, more on larger maps

---

### 223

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

### 224

> **They ask:** We draw the land of a map. The wish: something with a river, but not through the corners
> This layout is The Side Door: a river from the northwest side to the southeast side with two fords
> The plan says of the lands: grass everywhere, one land for each player, and a river from the northwest side to the southeast side with two fords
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
line WATER width 4 through 50 0, 46 30, 54 70, 50 99
spot SHALLOW radius 4 at 46 30
spot SHALLOW radius 4 at 54 70
```

---

### 225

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
line PINE_FOREST width 3 through 0 50, 15 50
line PINE_FOREST width 3 through 26 50, 43 50
line PINE_FOREST width 3 through 56 50, 73 50
line PINE_FOREST width 3 through 84 50, 99 50
```

---

### 226

> **They ask:** We build a giant random map for Age of Empires II: Definitive Edition. It holds 6 layouts, and the game chooses one of them each time it is played. The wish: Water maps only! islands, straits, lagoons, i want to be surprised each time but always ships
>
> Write no script yet. Give 6 lines, one for each layout: its own name, a colon, then where the water, the woods and the heights lie, and what is worth fighting for. The layouts share the wish, but no two may have the same shape of land. Two lines of another map, to show the form:
> The Long Lake: a narrow lake from west to east that keeps the towns apart, with gold on its two shores
> The Broken Ring: a ring of dark pines around the middle, open at four places, and the relics inside it

**Vitruvius:** The Lagoon: a ring of land around still water, open to the sea at four places, towns out in the deep
The Strait: a long bar of land from north to south across the sea, with one gap in the middle for the ships
Twin Isles: two large islands facing each other across a narrow water, one to the west and one to the east
Stepping Stones: a chain of seven small islands from west to east
The Inland Sea: dry land all round a great sea in the middle, wide enough for war fleets
The Green Heart: one large island in the middle with a high crown and a lake upon it

---

### 227

> **They ask:** We draw the land of a map. The wish: Water maps only! islands, straits, lagoons, i want to be surprised each time but always ships
> This layout is Stepping Stones: a chain of seven small islands from west to east
> The plan says of the lands: water everywhere, one land for each player, and a chain of seven small islands from west to east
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
spot GRASS radius 3 at 20 20
spot GRASS radius 3 at 30 30
spot GRASS radius 3 at 40 40
spot GRASS radius 4 at 50 50
spot GRASS radius 3 at 60 60
spot GRASS radius 3 at 70 70
spot GRASS radius 3 at 80 80
```

---

### 228

> **They ask:** We draw the land of a map. The wish: japan. cherry trees if the game has them, islands, bamboo, narrow passes. make it a big one with lots of variety
> This layout is The Inland Strait: a winding arm of the sea from the southwest side to the northeast side with two shallow crossings
> The plan says of the lands: grass everywhere, one land for each player, and a winding arm of the sea from the southwest side to the northeast side with two shallow crossings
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
line BEACH width 9 through 0 44, 32 54, 66 44, 99 54
line WATER width 6 through 0 44, 32 54, 66 44, 99 54
spot SHALLOW radius 5 at 32 54
spot SHALLOW radius 5 at 66 44
```

---

### 229

> **They ask:** We draw the land of a map. The wish: emperors of Rome, a map for each of them. Augustus, Trajan, Hadrian and the rest. Make them fit the man.
> This layout is Tiberius: a rocky island apart from everyone, alone in the middle of the sea
> The plan says of the lands: water everywhere, one land for each player, and a rocky island apart from everyone, alone in the middle of the sea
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
spot GRASS radius 9 at 50 50 rough 4
spot DLC_ROCK radius 4 height 6 at 50 50
```

---

### 230

> **They ask:** We draw the land of a map. The wish: Sea map with one island that matters.
> This layout is The Sail in Sight: one large island toward the south corner and a small one toward the north corner
> The plan says of the lands: water everywhere, one land for each player, and one large island toward the south corner and a small one toward the north corner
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
spot GRASS radius 10 at 33 65 rough 4
spot GRASS radius 5 at 67 31 rough 2
```

---

### 231

> **They ask:** Plan a random map for Age of Empires II: Definitive Edition. Write no script yet. Give exactly these lines, each saying in plain words what stands there and how much of it. This is a plan for another map, to show the form:
>
> Theme: A desert with one great oasis
> Players: in a circle around the oasis
> Lands: desert everywhere; one land of 40 percent for each player; the oasis as land 11 in the middle, 5 percent
> Heights: eight dunes of up to 3 steps
> Forests: palm woods of 6 percent in 14 clumps, then small groves
> Ground: patches of dirt and of thin grass, and small ponds
> Roads and fords: open ground: all players can reach each other
> Town: one Town Center, villagers, a scout and 4 sheep
> Near resources: 6 berries, 7 gold, 5 stone, 2 boars and 4 gazelles
> Far resources: much gold and stone near the oasis, and 5 relics in the sand
> Wild things: hawks, wolves, dead trees and rocks
>
> Now the plan for this wish. Choose everything anew, so that it fits:
> Maps for a hidden cup. Eleven or so, all fair, all different.
> This layout is Bay: grass 3 everywhere; a desert land of 2 percent; a dirt land of 97 percent

**Vitruvius:** Theme: Bay, one land among many
Players: in a circle
Lands: grass 3 everywhere; a desert land of 2 percent; a dirt land of 97 percent
Heights: a few gentle hills
Forests: woods in clumps, away from the towns
Ground: dirt 2 of 10 percent in 20 clumps on dirt 3
Roads and fords: a way that joins all players; on it water becomes shallow
Town: one Town Center, the usual villagers, one scout, 1 sheep for each player
Near resources: 6 berries for each player, 2 groups of 2 sheep for each player, 4 deer for each player, 1 boar for each player, 2 gold for each player, 2 stone for each player
Far resources: 5 relics, at least 25 tiles from the towns
Wild things: 2 oak trees for each player, 3 oak trees for each player, 1 marlin 1 for each player on shallow, another 1 marlin 1 for each player on shallow

---

### 232

> **They ask:** Plan a random map for Age of Empires II: Definitive Edition. Write no script yet. Give exactly these lines, each saying in plain words what stands there and how much of it. This is a plan for another map, to show the form:
>
> Theme: Clearings in an endless forest
> Players: in a circle, each in a clearing
> Lands: dirt everywhere; one round clearing of 35 percent for each player; a hidden glade as land 11 in the middle
> Heights: a few low hills inside the woods, of up to 2 steps
> Forests: forest of 35 percent in few great clumps, then small groves in the clearings
> Ground: patches of grass and leaves on the forest floor
> Roads and fords: one narrow road through the forest from every town to the others
> Town: one Town Center, villagers, a scout and 4 sheep
> Near resources: 6 berries, 7 gold, 5 stone, 2 boars and 4 deer
> Far resources: gold and 3 relics in the hidden glade, and stone at the edges
> Wild things: many wolves, hawks, and bushes
>
> Now the plan for this wish. Choose everything anew, so that it fits:
> Maps for a hidden cup. Eleven or so, all fair, all different.
> This layout is Hideout: grass everywhere; one grass 2 land of 16 percent for each player; a forest land of 90 percent

**Vitruvius:** Theme: Hideout, one land among many
Players: in a circle
Lands: grass everywhere; one grass 2 land of 16 percent for each player; a forest land of 90 percent
Heights: 10 hills of up to 4 steps on grass, more on larger maps
Forests: forest of 4 percent in 8 clumps on grass
Ground: patches of dirt in the grass
Roads and fords: all players can reach each other
Town: one Town Center; the usual villagers, 6 to 7 tiles from the town; one scout, 8 to 9 tiles from the town; 1 sheep for each player, 9 to 10 tiles from the town
Near resources: 2 sheep in each of 2 groups for each player, 4 deer for each player, 1 boar for each player, another 1 boar for each player, 6 berries for each player, 7 gold for each player
Far resources: 4 gold for each player; 3 gold in each of 2 groups on grass, more on larger maps; 3 stone on grass, more on larger maps; 5 relics
Wild things: 2 oak trees for each player; 3 oak trees for each player; 30 oak trees, more on larger maps; 3 wolves, each apart, more on larger maps; 4 hawks, more on larger maps

---

### 233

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
spot GRASS radius 18 at 50 50 rough 4
spot WATER radius 7 at 46 54
line WATER width 7 through 46 54, 30 70
```

---

### 234

> **They ask:** We build a giant random map for Age of Empires II: Definitive Edition. It holds 6 layouts, and the game chooses one of them each time it is played. The wish: The Crusades. Dry hills, coast, great sieges. I want at least one map where water is what we fight for.
>
> Write no script yet. Give 6 lines, one for each layout: its own name, a colon, then where the water, the woods and the heights lie, and what is worth fighting for. The layouts share the wish, but no two may have the same shape of land. Two lines of another map, to show the form:
> The Long Lake: a narrow lake from west to east that keeps the towns apart, with gold on its two shores
> The Broken Ring: a ring of dark pines around the middle, open at four places, and the relics inside it

**Vitruvius:** The Horns: two hills side by side in the middle of a burnt plain, and the only water far off toward the east corner
The Pilgrim Road: a road from the southwest side to the northeast side, with a well of water at the halfway house
The Harbour of Acre: sea along the northwest side with a round harbour cut into a beach
The Jordan: a narrow river from north to south between green banks, with a ford near each end
The Olive Hills: five low hills with olive woods between them
The Dry Cistern: a square of paved ground in the middle, closed in by four short woods of dead trees

---

### 235

> **They ask:** We build a giant random map for Age of Empires II: Definitive Edition. It holds 3 layouts, and the game chooses one of them each time it is played. The wish: emperors of Rome, a map for each of them. Augustus, Trajan, Hadrian and the rest. Make them fit the man.
>
> Write no script yet. Give 3 lines, one for each layout: its own name, a colon, then where the water, the woods and the heights lie, and what is worth fighting for. The layouts share the wish, but no two may have the same shape of land. Two lines of another map, to show the form:
> The Long Lake: a narrow lake from west to east that keeps the towns apart, with gold on its two shores
> The Broken Ring: a ring of dark pines around the middle, open at four places, and the relics inside it
>
> These we have already. Give others:
> Tiberius: a rocky island apart from everyone, alone in the middle of the sea
> Hadrian: his wall from the southwest side to the northeast side, a raised bank with five gates
> Claudius: the crossing to Britain: a strait from the southwest side to the northeast side, shallow in two places

**Vitruvius:** Augustus: order and peace: green land, a paved square in the middle, and four straight roads to the four corners
Trajan: the great river from west to east, and a causeway of shallows across it in the very middle, where his bridge stood
Marcus Aurelius: the cold frontier: a frozen river from west to east, pine woods on its northern bank and snow on the ground

---

### 236

> **They ask:** We draw the land of a map. The wish: A river map, plain and fair.
> This layout is The Straight River: a river from the west corner to the east corner with a ford in the middle
> The plan says of the lands: grass everywhere, one land for each player, and a river from the west corner to the east corner with a ford in the middle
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
line WATER width 4 through 0 0, 50 50, 99 99
spot SHALLOW radius 4 at 50 50
```

---

### 237

> **They ask:** We build a giant random map for Age of Empires II: Definitive Edition. It holds 6 layouts, and the game chooses one of them each time it is played. The wish: A fantasy world map set, a dark kingdom, elf woods, dwarf hills, that kind of thing. Give every one its own mood.
>
> Write no script yet. Give 6 lines, one for each layout: its own name, a colon, then where the water, the woods and the heights lie, and what is worth fighting for. The layouts share the wish, but no two may have the same shape of land. Two lines of another map, to show the form:
> The Long Lake: a narrow lake from west to east that keeps the towns apart, with gold on its two shores
> The Broken Ring: a ring of dark pines around the middle, open at four places, and the relics inside it

**Vitruvius:** The Dark Gate: black dead woods in a ring with one gate only, and cracked earth inside it
The Elven Wood: a wood of seven round groves with light green paths of leaves between them
The Dwarf Halls: one steep mountain in the middle with a lower step all round it, and a road that climbs it from the south
The Dead Marsh: a wide mere with a dry island in it, dead trees at its edge
The White Waste: endless snow with a frozen lake toward the west and another toward the east
The Last Bridge: a deep river from west to east that can be crossed at one place only, right in the middle

---

### 238

> **They ask:** We build a giant random map for Age of Empires II: Definitive Edition. It holds 3 layouts, and the game chooses one of them each time it is played. The wish: The Crusades. Dry hills, coast, great sieges. I want at least one map where water is what we fight for.
>
> Write no script yet. Give 3 lines, one for each layout: its own name, a colon, then where the water, the woods and the heights lie, and what is worth fighting for. The layouts share the wish, but no two may have the same shape of land. Two lines of another map, to show the form:
> The Long Lake: a narrow lake from west to east that keeps the towns apart, with gold on its two shores
> The Broken Ring: a ring of dark pines around the middle, open at four places, and the relics inside it
>
> These we have already. Give others:
> The Jordan: a narrow river from north to south between green banks, with a ford near each end
> The Pilgrim Road: a road from the southwest side to the northeast side, with a well of water at the halfway house
> The Horns: two hills side by side in the middle of a burnt plain, and the only water far off toward the east corner

**Vitruvius:** The Harbour of Acre: sea along the northwest side with a round harbour cut into a beach
The Olive Hills: five low hills with olive woods between them
The Dry Cistern: a square of paved ground in the middle, closed in by four short woods of dead trees

---

### 239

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
line DIRT width 3 through 50 0, 46 30, 54 70, 50 99
spot DIRT radius 10 at 50 50 rough 4
```

---

[Next page](giant_v1_09.md)
