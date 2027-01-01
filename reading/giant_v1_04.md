# The giant workshop: lists of layouts, and drawings, page 4 of 9

### 89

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
line SHALLOW width 4 through 48 0, 54 32, 46 66, 52 99
```

---

### 90

> **They ask:** We build a giant random map for Age of Empires II: Definitive Edition. It holds 6 layouts, and the game chooses one of them each time it is played. The wish: the Silk Road!! deserts mountains oases caravans. lots of maps in one file so it never gets old
>
> Write no script yet. Give 6 lines, one for each layout: its own name, a colon, then where the water, the woods and the heights lie, and what is worth fighting for. The layouts share the wish, but no two may have the same shape of land. Two lines of another map, to show the form:
> The Long Lake: a narrow lake from west to east that keeps the towns apart, with gold on its two shores
> The Broken Ring: a ring of dark pines around the middle, open at four places, and the relics inside it

**Vitruvius:** The Oasis Road: a road from west to east through empty desert, with a green oasis where it bends in the middle
The Moving Sands: six dunes in two rows across the desert, high enough to shoot from
The Iron Gate: a belt of dead forest from north to south with three gaps in it, and stone on both sides of every gap
The Salt Lake: a dead white lake in the middle with a shore of cracked earth
Two Oases: two green places with water, one toward the north corner and one toward the south corner, and sand everywhere else
The Bamboo End: the far end of the road: green country with a belt of bamboo across it from the southwest side to the northeast side, cut by the road

---

### 91

> **They ask:** We draw the land of a map. The wish: Medieval England, borders, moors, castles, the channel. one file, a different county every time
> This layout is The Greenwood: one round forest in the middle with a hidden clearing and a road straight through it from north to south
> The plan says of the lands: grass everywhere, one land for each player, and one round forest in the middle with a hidden clearing and a road straight through it from north to south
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
spot FOREST radius 18 at 50 50 rough 5
spot GRASS3 radius 6 at 50 50
line ROAD width 3 through 72 28, 50 50, 28 72
```

---

### 92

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
line DIRT3 width 8 height 5 through 14 24, 50 20, 86 24
edge WATER depth 16 from southeast rough 3
line ROAD width 2 through 0 52, 50 48, 99 52
```

---

### 93

> **They ask:** We draw the land of a map. The wish: incas and jungle. high places, terraces, thin roads. also some maps with no height at all pls
> This layout is The Rope Bridge: a gorge with a river from the northwest side to the southeast side, high banks, and one crossing in the middle
> The plan says of the lands: grass everywhere, one land for each player, and a gorge with a river from the northwest side to the southeast side, high banks, and one crossing in the middle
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
line DIRT width 13 height 4 through 50 0, 44 32, 56 68, 50 99
line WATER width 5 through 50 0, 44 32, 56 68, 50 99
spot SHALLOW radius 6 at 50 50
```

---

### 94

> **They ask:** We draw the land of a map. The wish: something with a river, but not through the corners
> This layout is The Second River: a river from the southeast side to the northwest side with two fords
> The plan says of the lands: grass everywhere, one land for each player, and a river from the southeast side to the northwest side with two fords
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
line WATER width 4 through 49 99, 53 69, 45 29, 49 0
spot SHALLOW radius 4 at 53 69
spot SHALLOW radius 4 at 45 29
```

---

### 95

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

### 96

> **They ask:** We draw the land of a map. The wish: Africa: savannah, the great river Niger, deserts. Lions and elephants everywhere please. Many layouts.
> This layout is The Bend of the Niger: a river that enters on the southwest side, bends to the northeast in the dry land, and leaves on the southeast side
> The plan says of the lands: savannah everywhere, one land for each player, and a river that enters on the southwest side, bends to the northeast in the dry land, and leaves on the southeast side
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
line WATER width 4 through 0 30, 34 26, 64 38, 68 66, 60 99
spot SHALLOW radius 4 at 34 26
spot SHALLOW radius 4 at 68 66
```

---

### 97

> **They ask:** We build a giant random map for Age of Empires II: Definitive Edition. It holds 6 layouts, and the game chooses one of them each time it is played. The wish: japan. cherry trees if the game has them, islands, bamboo, narrow passes. make it a big one with lots of variety
>
> Write no script yet. Give 6 lines, one for each layout: its own name, a colon, then where the water, the woods and the heights lie, and what is worth fighting for. The layouts share the wish, but no two may have the same shape of land. Two lines of another map, to show the form:
> The Long Lake: a narrow lake from west to east that keeps the towns apart, with gold on its two shores
> The Broken Ring: a ring of dark pines around the middle, open at four places, and the relics inside it

**Vitruvius:** The Inland Strait: a winding arm of the sea from the southwest side to the northeast side with two shallow crossings
The Bamboo Gate: a wall of bamboo from the north to the middle and another from the middle to the south, a wide gate between them
The Four Provinces: four large islands close together, and the open sea around them
The Mirror Pond: a round pond in the middle, paved all round, with bamboo on two sides of it
The Narrow Pass: two long hills from west to east with a road in the valley between them
The Autumn Ring: a ring of autumn wood with three openings around a floor of leaves

---

### 98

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
line JUNGLE width 5 through 34 25, 36 75
line JUNGLE width 5 through 50 10, 50 40
line JUNGLE width 5 through 50 60, 50 90
line JUNGLE width 5 through 66 25, 64 75
```

---

### 99

> **They ask:** We build a giant random map for Age of Empires II: Definitive Edition. It holds 3 layouts, and the game chooses one of them each time it is played. The wish: Closed maps for people who like to boom. walls of trees, few ways in. ten or so and all different
>
> Write no script yet. Give 3 lines, one for each layout: its own name, a colon, then where the water, the woods and the heights lie, and what is worth fighting for. The layouts share the wish, but no two may have the same shape of land. Two lines of another map, to show the form:
> The Long Lake: a narrow lake from west to east that keeps the towns apart, with gold on its two shores
> The Broken Ring: a ring of dark pines around the middle, open at four places, and the relics inside it
>
> These we have already. Give others:
> The Chambers: a cross of thick forest with a narrow gap in each arm, so that the land falls into four rooms
> The Thicket: the whole middle is one jungle, with a clearing in it that no road reaches
> The Snail: a curl of forest around the middle, with one long way in from the southeast

**Vitruvius:** The Hourglass: two forests that reach from the southwest side and the northeast side toward the middle and leave a narrow waist
The Green Bar: one unbroken bar of forest from west to east: chop through it or go by the two ends
The Three Gates: a belt of pines from north to south with three gates, a pond before the middle one

---

### 100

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
> As many layouts as you can fit, and please keep every one playable.
> This layout is Seize The Hump: desert everywhere; one grass land of 8 percent for every player; a dirt 3 land of 70 percent, 3 steps high

**Vitruvius:** Theme: Seize The Hump, one land among many
Players: in a circle
Lands: desert everywhere; one grass land of 8 percent for every player; a dirt 3 land of 70 percent, 3 steps high
Heights: 20 hills of up to 5 steps on dirt 3, more on larger maps; 6 hills of up to 7 steps on dirt 3, more on larger maps
Forests: forest of 12 percent in 20 clumps on dirt 3, pine forest of 1 percent in 10 clumps on grass
Ground: patches of dirt in the grass
Roads and fords: all players can reach each other
Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 3 deer for each player, 12 to 16 tiles from the town; 2 boars for each player, 9 to 16 tiles from the town
Far resources: 6 relics, each apart
Wild things: 6 macaw; 13 dorado, more on larger maps; 13 tuna, more on larger maps; 13 snapper, more on larger maps; 5 marlin 2, more on larger maps; 25 shore fish, more on larger maps

---

### 101

> **They ask:** We draw the land of a map. The wish: One side of the map should be sea.
> This layout is The Fishers' Side: the sea along the southeast side with a strip of beach before it
> The plan says of the lands: grass everywhere, one land for each player, and the sea along the southeast side with a strip of beach before it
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
edge BEACH depth 18 from southeast rough 3
edge WATER depth 14 from southeast rough 3
```

---

### 102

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
spot ICE radius 8 at 34 34 rough 4
spot ICE radius 8 at 66 66 rough 4
```

---

### 103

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

### 104

> **They ask:** We draw the land of a map. The wish: japan. cherry trees if the game has them, islands, bamboo, narrow passes. make it a big one with lots of variety
> This layout is The Bamboo Gate: a wall of bamboo from the north to the middle and another from the middle to the south, a wide gate between them
> The plan says of the lands: grass everywhere, one land for each player, and a wall of bamboo from the north to the middle and another from the middle to the south, a wide gate between them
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
line BAMBOO width 5 through 92 7, 61 39
line BAMBOO width 5 through 39 61, 7 92
```

---

### 105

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
> As many layouts as you can fit, and please keep every one playable.
> This layout is Hideout: grass everywhere; one leaves land of 16 percent for every player; a forest land of 90 percent

**Vitruvius:** Theme: Hideout, one land among many
Players: in a circle
Lands: grass everywhere; one leaves land of 16 percent for every player; a forest land of 90 percent
Heights: 15 hills of up to 4 steps, more on larger maps
Forests: pine forest of 4 percent in 6 clumps on grass, forest of 20 tiles in 10 clumps on leaves, pine forest of 8 percent in 100 clumps on forest
Ground: grass 3 of 6 percent in 8 clumps on grass, dirt 3 of 5 percent in 24 clumps on leaves, grass of 2 percent in 30 clumps on leaves
Roads and fords: all players can reach each other
Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
Near resources: 2 sheep for each player, another 2 sheep for each player, 4 deer for each player, 1 boar for each player, 7 gold for each player, 5 stone for each player
Far resources: 5 relics, each apart, at least 25 tiles from the towns; 3 gold in each of 3 groups, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
Wild things: 4 hawks; 6 macaw; 13 dorado, more on larger maps; 13 tuna, more on larger maps; 13 snapper, more on larger maps; 5 marlin 2, more on larger maps

---

### 106

> **They ask:** Plan a random map for Age of Empires II: Definitive Edition. Write no script yet. Give exactly these lines, each saying in plain words what stands there and how much of it. This is a plan for another map, to show the form:
>
> Theme: A frozen valley where wood is plentiful and gold is not
> Players: in a circle, each team on its own side
> Lands: snow everywhere; one land of 40 percent for each player; a frozen lake as land 11 in the middle
> Heights: ten steep hills of up to 5 steps, away from the towns
> Forests: a great pine wood of 12 percent in 8 clumps, then 20 small snowy groves
> Ground: patches of dirt and grass where the snow has melted, and small ice ponds
> Roads and fords: a road from every town to the others, through forest where it must
> Town: one Town Center, villagers, a scout and 4 sheep
> Near resources: 6 berries, 7 gold, 5 stone, 2 boars and 3 deer
> Far resources: two more gold mines of 4 for each player, one stone mine, and 5 relics on the hills
> Wild things: packs of wolves in the woods, hawks, and rocks on the snow
>
> Now the plan for this wish. Choose everything anew, so that it fits:
> All the water you have, in one file.
> This layout is Teamislands: water everywhere; one snow land of 45 percent for every player

**Vitruvius:** Theme: Teamislands, one land among many
Players: in a circle
Lands: water everywhere; one snow land of 45 percent for every player
Heights: 14 hills of up to 7 steps on snow, more on larger maps; 15 hills of up to 7 steps on water, more on larger maps; 14 hills of up to 7 steps on grass 2, more on larger maps
Forests: snow forest of 8 percent in 8 clumps on snow
Ground: med water of 40 percent in 10 clumps on water, med water of 1 percent in 30 clumps on water, deep water of 20 percent in 8 clumps on med water, deep water of 1 percent in 30 clumps on med water, med water of 1 percent in 30 clumps on deep water
Roads and fords: a way that joins all lands; on it leaves becomes water, pine forest becomes water
Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
Near resources: 6 berries for each player, 10 to 12 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 2 sheep in each of 2 groups for each player, 14 to 30 tiles from the town; 3 deer for each player, 23 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town
Far resources: 4 gold for each player, 25 to 35 tiles from the town; 3 gold in each of 3 groups, at least 40 tiles from the towns; 4 stone in each of 2 groups, at least 40 tiles from the towns; 4 relics, each apart, at least 25 tiles from the towns
Wild things: 2 wolves for each player, 30 to 40 tiles from the town; 2 snowpine trees for each player, 4 to 5 tiles from the town; 3 snowpine trees for each player, 6 to 8 tiles from the town; 3 groups of 2 wolves, more on larger maps, 40 to 120 tiles from the town; 20 snowpine trees, more on larger maps, at least 8 tiles from the towns; 13 dorado, more on larger maps

---

### 107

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
> One map file for our tournament, with two dozen different lands in it.
> This layout is Arabia: water everywhere; one desert land of 35 percent for every player; a grass land of 400 tiles

**Vitruvius:** Theme: Arabia, one land among many
Players: in a circle
Lands: water everywhere; one desert land of 35 percent for every player; a grass land of 400 tiles
Heights: a few gentle hills
Forests: palm desert of 7 percent in 14 clumps on desert, jungle of 3 percent in 6 clumps on grass, palm desert of 1 percent in 1 clump on beach
Ground: med water of 35 percent in 10 clumps on water, deep water of 8 percent in 6 clumps on med water, grass 2 of 1 percent in 3 clumps on beach
Roads and fords: all players can reach each other
Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
Far resources: 5 relics, at least 25 tiles from the towns
Wild things: 6 hawks; 2 palm forest trees for each player, 4 to 5 tiles from the town; 3 palm forest trees for each player, 6 to 8 tiles from the town; 5 dorado, more on larger maps; 5 tuna, more on larger maps; 5 snapper, more on larger maps

---

### 108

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
> As many layouts as you can fit, and please keep every one playable.
> This layout is Mfowoogy: desert everywhere; one desert land of 50 percent for each player; a water land of 5 percent as land 3

**Vitruvius:** Theme: Mfowoogy, one land among many
Players: in a circle
Lands: desert everywhere; one desert land of 50 percent for each player; a water land of 5 percent as land 3
Heights: a few gentle hills
Forests: pine forest of 15 percent in 100 clumps on desert
Ground: patches of dirt in the grass
Roads and fords: all players can reach each other
Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
Near resources: 2 groups of 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
Far resources: 5 relics, each apart, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 4 stone in each of 2 groups, at least 40 tiles from the towns
Wild things: 4 macaw; 16 dorado, more on larger maps; 16 tuna, more on larger maps; 16 snapper, more on larger maps; 6 marlin 1, more on larger maps; 25 shore fish, more on larger maps

---

### 109

> **They ask:** We draw the land of a map. The wish: japan. cherry trees if the game has them, islands, bamboo, narrow passes. make it a big one with lots of variety
> This layout is The Autumn Ring: a ring of autumn wood with three openings around a floor of leaves
> The plan says of the lands: grass everywhere, one land for each player, and a ring of autumn wood with three openings around a floor of leaves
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
ring DLC_FORESTAUTUMN width 5 radius 21 around 50 50 gaps 3
spot LEAVES radius 13 at 50 50 rough 3
```

---

### 110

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

### 111

> **They ask:** We draw the land of a map. The wish: a hill that is nearer to some than to others
> This layout is The Watchman: one steep hill toward the east corner, and a pond toward the west corner
> The plan says of the lands: grass everywhere, one land for each player, and one steep hill toward the east corner, and a pond toward the west corner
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
spot DIRT radius 7 height 5 at 66 67 rough 2
spot WATER radius 5 at 32 33
```

---

### 112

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
line ROAD width 2 through 0 0, 50 50, 99 99
line ROAD width 2 through 99 0, 50 50, 0 99
spot ROAD radius 6 at 50 50
```

---

### 113

> **They ask:** We draw the land of a map. The wish: Closed maps for people who like to boom. walls of trees, few ways in. ten or so and all different
> This layout is The Hourglass: two forests that reach from the southwest side and the northeast side toward the middle and leave a narrow waist
> The plan says of the lands: grass everywhere, one land for each player, and two forests that reach from the southwest side and the northeast side toward the middle and leave a narrow waist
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
line FOREST width 12 through 0 50, 38 50
line FOREST width 12 through 62 50, 99 50
```

---

### 114

> **They ask:** We draw the land of a map. The wish: The same valley in every season and every state: spring flood, summer, autumn, winter, war, peace.
> This layout is Market Day: in peace: the river from west to east, a road across it from north to south, and a paved square on the ford
> The plan says of the lands: grass everywhere, one land for each player, and in peace: the river from west to east, a road across it from north to south, and a paved square on the ford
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
line WATER width 4 through 0 2, 30 28, 50 52, 72 68, 99 97
line ROAD width 3 through 99 0, 50 51, 0 99
spot ROAD radius 7 at 50 51
```

---

### 115

> **They ask:** We build a giant random map for Age of Empires II: Definitive Edition. It holds 6 layouts, and the game chooses one of them each time it is played. The wish: incas and jungle. high places, terraces, thin roads. also some maps with no height at all pls
>
> Write no script yet. Give 6 lines, one for each layout: its own name, a colon, then where the water, the woods and the heights lie, and what is worth fighting for. The layouts share the wish, but no two may have the same shape of land. Two lines of another map, to show the form:
> The Long Lake: a narrow lake from west to east that keeps the towns apart, with gold on its two shores
> The Broken Ring: a ring of dark pines around the middle, open at four places, and the relics inside it

**Vitruvius:** The Terraces: three steps of a mountain, one upon the other, in the middle of the land
The Rope Bridge: a gorge with a river from the northwest side to the southeast side, high banks, and one crossing in the middle
The Lost City: a paved city with four roads, deep inside a ring of jungle
The Flat Green: jungle groves on ground as flat as a table: eight of them in a wide circle
The High Lake: a lake upon a high plain, with the towns below
The Long Stair: one long ridge from the north to the south, cut by a pass at the middle

---

### 116

> **They ask:** We build a giant random map for Age of Empires II: Definitive Edition. It holds 6 layouts, and the game chooses one of them each time it is played. The wish: Africa: savannah, the great river Niger, deserts. Lions and elephants everywhere please. Many layouts.
>
> Write no script yet. Give 6 lines, one for each layout: its own name, a colon, then where the water, the woods and the heights lie, and what is worth fighting for. The layouts share the wish, but no two may have the same shape of land. Two lines of another map, to show the form:
> The Long Lake: a narrow lake from west to east that keeps the towns apart, with gold on its two shores
> The Broken Ring: a ring of dark pines around the middle, open at four places, and the relics inside it

**Vitruvius:** The Bend of the Niger: a river that enters on the southwest side, bends to the northeast in the dry land, and leaves on the southeast side
The Watering Place: one wide pool in the middle with a muddy edge, where every beast comes to drink
The Acacia Belt: a belt of thin acacia woods from west to east with three openings
The Edge of the Desert: desert over the whole north corner and savannah over the rest, with a pool where they meet
The Salt Caravans: desert with three small wells in a line from north to south and a track between them
The Granite Domes: four bald round hills, two to the west and two to the east, steep enough to hold

---

### 117

> **They ask:** We draw the land of a map. The wish: two lakes, one on each side of the middle
> This layout is The Two Eyes: a lake toward the north corner and another toward the south corner
> The plan says of the lands: grass everywhere, one land for each player, and a lake toward the north corner and another toward the south corner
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
spot WATER radius 7 at 65 34 rough 3
spot WATER radius 7 at 33 66 rough 3
```

---

[Next page](giant_v1_05.md)
