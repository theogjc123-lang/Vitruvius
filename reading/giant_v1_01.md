# The giant workshop: lists of layouts, and drawings, page 1 of 9

### 1

> **They ask:** We build a giant random map for Age of Empires II: Definitive Edition. It holds 3 layouts, and the game chooses one of them each time it is played. The wish: Greek city-states! seas and mountains, everybody close to the coast, one map with all of it
>
> Write no script yet. Give 3 lines, one for each layout: its own name, a colon, then where the water, the woods and the heights lie, and what is worth fighting for. The layouts share the wish, but no two may have the same shape of land. Two lines of another map, to show the form:
> The Long Lake: a narrow lake from west to east that keeps the towns apart, with gold on its two shores
> The Broken Ring: a ring of dark pines around the middle, open at four places, and the relics inside it
>
> These we have already. Give others:
> The Cyclades: nine small islands in three rows in the middle of the sea
> The Gulf: an arm of the sea that enters from the east corner and ends in the middle of the land
> The Isthmus: sea on both sides, southwest and northeast, and a broad neck of land between them

**Vitruvius:** The Hot Gates: a mountain along the northwest side, the sea along the southeast side, and the road between them
The Oracle: a high round terrace in the middle with olive woods below it, open on four sides
The Vale of Sparta: a long valley from north to south between two mountains, and a small stream down its middle

---

### 2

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
> Every kind of land in one map, and gold in different places each time.
> This layout is Mediterranean: dirt everywhere; a water land of 80 percent; one dirt land of 25 percent for every player

**Vitruvius:** Theme: Mediterranean, one land among many
Players: in a circle
Lands: dirt everywhere; a water land of 80 percent; one dirt land of 25 percent for every player
Heights: 14 hills of up to 7 steps on dirt, more on larger maps
Forests: palm desert of 9 percent in 12 clumps on dirt, forest of 1 percent in 3 clumps on grass
Ground: med water of 40 percent in 3 clumps on water, deep water of 5 percent in 6 clumps on med water, deep water of 1 percent in 30 clumps on med water, med water of 1 percent in 30 clumps on deep water, water of 1 percent in 30 clumps on med water
Roads and fords: all players can reach each other
Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
Near resources: 2 groups of 2 sheep for each player, 12 to 30 tiles from the town; 2 groups of 3 sheep for each player, at least 35 tiles from the towns; 4 deer for each player, 19 to 22 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town
Far resources: 4 gold for each player, 3 gold in each of 3 groups, 4 stone in each of 2 groups, 5 relics
Wild things: 2 wolves for each player, 30 to 40 tiles from the town; 2 wolves, each apart, more on larger maps, 40 to 120 tiles from the town; 30 palm trees, more on larger maps, at least 8 tiles from the towns; 15 dorado, more on larger maps; 10 snapper, more on larger maps; 25 shore fish, more on larger maps

---

### 3

> **They ask:** We build a giant random map for Age of Empires II: Definitive Edition. It holds 6 layouts, and the game chooses one of them each time it is played. The wish: Hannibal's war with Rome, one map with loads of different battlefields. Snow, rivers, dry south, whatever fits.
>
> Write no script yet. Give 6 lines, one for each layout: its own name, a colon, then where the water, the woods and the heights lie, and what is worth fighting for. The layouts share the wish, but no two may have the same shape of land. Two lines of another map, to show the form:
> The Long Lake: a narrow lake from west to east that keeps the towns apart, with gold on its two shores
> The Broken Ring: a ring of dark pines around the middle, open at four places, and the relics inside it

**Vitruvius:** The Ticinus: a cold river from the northwest side to the southeast side with two fords, and the first gold on the far bank
The High Pass: two snowy ridges that leave one road between them from west to east, with relics in the pass
Lake Trasimene: one great lake in the middle with broken woods all round its shore, good for an ambush
Cannae: an open plain of dry earth, a river along the northwest side, and nowhere to hide
The Gates of Capua: a round belt of woods with four gates, and the richest gold in the dusty square inside it
Zama: desert without water, two high dunes to the north and south, and elephants between them

---

### 4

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
line DIRT3 width 6 height 5 through 72 12, 46 38, 20 64
line DIRT3 width 6 height 5 through 84 38, 60 62, 36 88
line SHALLOW width 2 through 99 0, 50 50, 0 99
```

---

### 5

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

### 6

> **They ask:** We build a giant random map for Age of Empires II: Definitive Edition. It holds 3 layouts, and the game chooses one of them each time it is played. The wish: incas and jungle. high places, terraces, thin roads. also some maps with no height at all pls
>
> Write no script yet. Give 3 lines, one for each layout: its own name, a colon, then where the water, the woods and the heights lie, and what is worth fighting for. The layouts share the wish, but no two may have the same shape of land. Two lines of another map, to show the form:
> The Long Lake: a narrow lake from west to east that keeps the towns apart, with gold on its two shores
> The Broken Ring: a ring of dark pines around the middle, open at four places, and the relics inside it
>
> These we have already. Give others:
> The Long Stair: one long ridge from the north to the south, cut by a pass at the middle
> The Flat Green: jungle groves on ground as flat as a table: eight of them in a wide circle
> The Rope Bridge: a gorge with a river from the northwest side to the southeast side, high banks, and one crossing in the middle

**Vitruvius:** The Terraces: three steps of a mountain, one upon the other, in the middle of the land
The Lost City: a paved city with four roads, deep inside a ring of jungle
The High Lake: a lake upon a high plain, with the towns below

---

### 7

> **They ask:** We draw the land of a map. The wish: The Crusades. Dry hills, coast, great sieges. I want at least one map where water is what we fight for.
> This layout is The Horns: two hills side by side in the middle of a burnt plain, and the only water far off toward the east corner
> The plan says of the lands: desert everywhere, one land for each player, and two hills side by side in the middle of a burnt plain, and the only water far off toward the east corner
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
spot DIRT3 radius 6 height 4 at 42 50 rough 2
spot DIRT3 radius 6 height 4 at 58 50 rough 2
spot WATER radius 5 at 74 74
```

---

### 8

> **They ask:** We draw the land of a map. The wish: desert with a green place that is not in the middle
> This layout is The Date Palms: an oasis toward the southeast side with a pool in it
> The plan says of the lands: desert everywhere, one land for each player, and an oasis toward the southeast side with a pool in it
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
spot GRASS radius 9 at 49 73 rough 3
spot WATER radius 4 at 49 73
```

---

### 9

> **They ask:** We draw the land of a map. The wish: emperors of Rome, a map for each of them. Augustus, Trajan, Hadrian and the rest. Make them fit the man.
> This layout is Marcus Aurelius: the cold frontier: a frozen river from west to east, pine woods on its northern bank and snow on the ground
> The plan says of the lands: thin snow on grass everywhere, one land for each player, and the cold frontier: a frozen river from west to east, pine woods on its northern bank and snow on the ground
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
> This is a drawing for another map, a river from corner to corner with two fords, to show the form:
> ```draw
> line WATER width 4 through 0 30, 30 42, 50 50, 70 58, 99 70
> spot SHALLOW radius 4 at 30 42
> spot SHALLOW radius 4 at 70 58
> ```
>
> Give one ```draw block for this layout, and no words outside it.

**Vitruvius:** ```draw
line ICE width 6 through 0 4, 32 30, 66 70, 99 96
line PINE_FOREST width 4 through 48 24, 62 38
line PINE_FOREST width 4 through 70 46, 82 58
```

---

### 10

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
line PINE_FOREST width 4 through 9 12, 12 50, 8 88
```

---

### 11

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

### 12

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

### 13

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

### 14

> **They ask:** We draw the land of a map. The wish: Pirates of the Caribbean type stuff, loads of islands and hidden bays, gold on the small ones
> This layout is The Sandbar: a long bar of sand from west to east, broken twice, with palms at its middle
> The plan says of the lands: water everywhere, one land for each player, and a long bar of sand from west to east, broken twice, with palms at its middle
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
line BEACH width 5 through 12 12, 34 34
line BEACH width 5 through 42 42, 58 58
line BEACH width 5 through 66 66, 88 88
spot PALM_DESERT radius 2 at 50 50
```

---

### 15

> **They ask:** We draw the land of a map. The wish: Sea map with one island that matters.
> This layout is The Near Island: one large island toward the east corner and a small one toward the west corner
> The plan says of the lands: water everywhere, one land for each player, and one large island toward the east corner and a small one toward the west corner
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
spot GRASS radius 10 at 65 66 rough 4
spot GRASS radius 5 at 31 32 rough 2
```

---

### 16

> **They ask:** We draw the land of a map. The wish: the sea should come right into the land
> This layout is The Long Bay: an arm of the sea from the northwest side to the middle of the land
> The plan says of the lands: grass everywhere, one land for each player, and an arm of the sea from the northwest side to the middle of the land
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
line BEACH width 11 through 50 0, 50 25, 50 48
line WATER width 7 through 50 0, 50 25, 50 47
```

---

### 17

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
line DIRT width 2 through 90 10, 50 50, 10 90
spot SHALLOW radius 4 at 70 30
spot SHALLOW radius 4 at 50 50
spot SHALLOW radius 4 at 30 70
```

---

### 18

> **They ask:** We draw the land of a map. The wish: Hannibal's war with Rome, one map with loads of different battlefields. Snow, rivers, dry south, whatever fits.
> This layout is The Ticinus: a cold river from the northwest side to the southeast side with two fords, and the first gold on the far bank
> The plan says of the lands: grass everywhere, one land for each player, and a cold river from the northwest side to the southeast side with two fords, and the first gold on the far bank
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
line WATER width 4 through 45 0, 52 30, 47 65, 55 99
spot SHALLOW radius 4 at 52 30
spot SHALLOW radius 4 at 47 65
```

---

### 19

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

### 20

> **They ask:** We draw the land of a map. The wish: Closed maps for people who like to boom. walls of trees, few ways in. ten or so and all different
> This layout is The Snail: a curl of forest around the middle, with one long way in from the southeast
> The plan says of the lands: grass everywhere, one land for each player, and a curl of forest around the middle, with one long way in from the southeast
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
line PINE_FOREST width 4 through 40 64, 28 50, 36 32, 54 28, 70 40, 70 58, 58 68
line PINE_FOREST width 4 through 44 56, 42 46, 50 41
```

---

### 21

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

### 22

> **They ask:** We draw the land of a map. The wish: The same valley in every season and every state: spring flood, summer, autumn, winter, war, peace.
> This layout is Spring Flood: a river from west to east that has left its bed: broad shallows on both sides of the deep water
> The plan says of the lands: grass everywhere, one land for each player, and a river from west to east that has left its bed: broad shallows on both sides of the deep water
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
line SHALLOW width 14 through 0 2, 30 28, 50 52, 72 68, 99 97 rough 3
line WATER width 4 through 0 2, 30 28, 50 52, 72 68, 99 97
spot SHALLOW radius 4 at 30 28
spot SHALLOW radius 4 at 72 68
```

---

### 23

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

### 24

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

> **They ask:** We draw the land of a map. The wish: Greek city-states! seas and mountains, everybody close to the coast, one map with all of it
> This layout is The Cyclades: nine small islands in three rows in the middle of the sea
> The plan says of the lands: water everywhere, one land for each player, and nine small islands in three rows in the middle of the sea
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
spot DIRT radius 4 at 34 34
spot DIRT radius 4 at 50 34
spot DIRT radius 4 at 66 34
spot DIRT radius 4 at 34 50
spot DIRT radius 4 at 50 50
spot DIRT radius 4 at 66 50
spot DIRT radius 4 at 34 66
spot DIRT radius 4 at 50 66
spot DIRT radius 4 at 66 66
```

---

### 27

> **They ask:** We draw the land of a map. The wish: desert with a green place that is not in the middle
> This layout is The Green Well: an oasis toward the northeast side with a pool in it
> The plan says of the lands: desert everywhere, one land for each player, and an oasis toward the northeast side with a pool in it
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
spot GRASS radius 9 at 73 50 rough 3
spot WATER radius 4 at 73 50
```

---

### 28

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
> Every kind of land in one map, and gold in different places each time.
> This layout is Caribbean: water everywhere; one dirt 3 land of 35 percent for every player; a grass land of 400 tiles

**Vitruvius:** Theme: Caribbean, one land among many
Players: in a circle
Lands: water everywhere; one dirt 3 land of 35 percent for every player; a grass land of 400 tiles
Heights: a few gentle hills
Forests: jungle of 7 percent in 14 clumps on dirt 3, jungle of 3 percent in 6 clumps on grass, jungle of 1 percent in 1 clump on beach
Ground: med water of 35 percent in 10 clumps on water, deep water of 8 percent in 6 clumps on med water, grass 2 of 1 percent in 3 clumps on beach
Roads and fords: all players can reach each other
Town: one Town Center, the usual villagers, one scout, 4 turkeys for each player
Near resources: 2 turkeys for each player; 4 deer for each player; 2 javelinas, each apart for each player; 7 gold for each player; 5 stone for each player; 6 berries for each player
Far resources: 5 relics, at least 25 tiles from the towns
Wild things: 8 dorado, more on larger maps; 8 tuna, more on larger maps; 8 snapper, more on larger maps; 3 marlin 1, more on larger maps; 25 shore fish, more on larger maps; 2 jungle trees for each player

---

### 29

> **They ask:** We draw the land of a map. The wish: desert with a green place that is not in the middle
> This layout is The Oasis Side: an oasis toward the northwest side with a pool in it
> The plan says of the lands: desert everywhere, one land for each player, and an oasis toward the northwest side with a pool in it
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
spot GRASS radius 9 at 50 26 rough 3
spot WATER radius 4 at 50 26
```

---

### 30

> **They ask:** We build a giant random map for Age of Empires II: Definitive Edition. It holds 6 layouts, and the game chooses one of them each time it is played. The wish: Steppe empires, Mongols etc. Mostly wide open, but not boring!! No forests you have to chop through.
>
> Write no script yet. Give 6 lines, one for each layout: its own name, a colon, then where the water, the woods and the heights lie, and what is worth fighting for. The layouts share the wish, but no two may have the same shape of land. Two lines of another map, to show the form:
> The Long Lake: a narrow lake from west to east that keeps the towns apart, with gold on its two shores
> The Broken Ring: a ring of dark pines around the middle, open at four places, and the relics inside it

**Vitruvius:** The Sea of Grass: nothing but grass with six wide patches of longer grass and a shallow stream far to the northwest
The Burial Mounds: seven round mounds in a circle, one of them in the middle higher than the rest
The Blue Lake: a long lake from north to south that armies must ride around
The Khan's Road: one road from the northwest side to the southeast side with a great camp of trampled earth halfway
The Frozen Ford: thin snow, and a river of ice from the southwest side to the northeast side that is no obstacle at all
The Dust Bowl: a wide hollow of cracked earth in the middle with a rim of low hills, open at four places

---

[Next page](giant_v1_02.md)
