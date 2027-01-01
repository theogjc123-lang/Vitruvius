# The giant workshop: lists of layouts, and drawings, page 2 of 9

### 31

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

### 32

> **They ask:** We build a giant random map for Age of Empires II: Definitive Edition. It holds 6 layouts, and the game chooses one of them each time it is played. The wish: emperors of Rome, a map for each of them. Augustus, Trajan, Hadrian and the rest. Make them fit the man.
>
> Write no script yet. Give 6 lines, one for each layout: its own name, a colon, then where the water, the woods and the heights lie, and what is worth fighting for. The layouts share the wish, but no two may have the same shape of land. Two lines of another map, to show the form:
> The Long Lake: a narrow lake from west to east that keeps the towns apart, with gold on its two shores
> The Broken Ring: a ring of dark pines around the middle, open at four places, and the relics inside it

**Vitruvius:** Augustus: order and peace: green land, a paved square in the middle, and four straight roads to the four corners
Tiberius: a rocky island apart from everyone, alone in the middle of the sea
Claudius: the crossing to Britain: a strait from the southwest side to the northeast side, shallow in two places
Trajan: the great river from west to east, and a causeway of shallows across it in the very middle, where his bridge stood
Hadrian: his wall from the southwest side to the northeast side, a raised bank with five gates
Marcus Aurelius: the cold frontier: a frozen river from west to east, pine woods on its northern bank and snow on the ground

---

### 33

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

### 34

> **They ask:** We draw the land of a map. The wish: desert with a green place that is not in the middle
> This layout is The Resting Place: an oasis toward the southwest side with a pool in it
> The plan says of the lands: desert everywhere, one land for each player, and an oasis toward the southwest side with a pool in it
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
spot GRASS radius 9 at 26 49 rough 3
spot WATER radius 4 at 26 49
```

---

### 35

> **They ask:** We draw the land of a map. The wish: Steppe empires, Mongols etc. Mostly wide open, but not boring!! No forests you have to chop through.
> This layout is The Frozen Ford: thin snow, and a river of ice from the southwest side to the northeast side that is no obstacle at all
> The plan says of the lands: thin snow on grass everywhere, one land for each player, and thin snow, and a river of ice from the southwest side to the northeast side that is no obstacle at all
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
line ICE width 6 through 0 56, 36 46, 64 54, 99 44
```

---

### 36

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
> This layout is Desertfox: dirt everywhere; one desert land of 5 percent for each player

**Vitruvius:** Theme: Desertfox, one land among many
Players: in a circle
Lands: dirt everywhere; one desert land of 5 percent for each player
Heights: a few gentle hills
Forests: forest of 20 percent in 10 clumps on dirt, palm desert of 1 percent in 16 clumps on desert
Ground: dirt 3 of 10 percent in 5 clumps on dirt
Roads and fords: all players can reach each other
Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
Far resources: 6 relics, each apart, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 4 stone in each of 2 groups, at least 40 tiles from the towns
Wild things: 4 hawks; 16 dorado, more on larger maps; 16 tuna, more on larger maps; 16 snapper, more on larger maps; 6 marlin 2, more on larger maps; 25 shore fish, more on larger maps

---

### 37

> **They ask:** We draw the land of a map. The wish: One side of the map should be sea.
> This layout is The Long Beach: the sea along the southwest side with a strip of beach before it
> The plan says of the lands: grass everywhere, one land for each player, and the sea along the southwest side with a strip of beach before it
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
edge BEACH depth 18 from southwest rough 3
edge WATER depth 14 from southwest rough 3
```

---

### 38

> **They ask:** We draw the land of a map. The wish: forest that cuts half of the map in two and stops
> This layout is The Stopped Wall: a belt of forest from the east corner to the middle, and nothing beyond it
> The plan says of the lands: grass everywhere, one land for each player, and a belt of forest from the east corner to the middle, and nothing beyond it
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
line FOREST width 5 through 99 99, 53 53
```

---

### 39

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
spot GRASS radius 7 at 50 31 rough 3
spot GRASS radius 7 at 69 50 rough 3
spot GRASS radius 7 at 50 69 rough 3
spot GRASS radius 7 at 31 50 rough 3
```

---

### 40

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
> The two Americas in one map: deserts, jungles, gold, cenotes.
> This layout is Cenotes: grass 2 everywhere; one grass land of 1 percent for every player

**Vitruvius:** Theme: Cenotes, one land among many
Players: in a circle
Lands: grass 2 everywhere; one grass land of 1 percent for every player
Heights: 20 hills of up to 6 steps on grass 2, more on larger maps
Forests: jungle of 8 percent in 15 clumps on grass 2, jungle of 3 percent in 18 clumps on grass
Ground: water of 1600 tiles in 12 clumps on grass 2, shallow of 3 percent in 99 clumps on water, leaves of 9 percent in 26 clumps on grass 2
Roads and fords: all players can reach each other
Town: one Town Center, the usual villagers, one scout
Near resources: 3 deer for each player, 25 to 30 tiles from the town; 2 javelinas, each apart for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 4 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 13 tiles from the town
Far resources: 4 gold for each player, 24 to 34 tiles from the town; 4 gold in each of 3 groups, at least 30 tiles from the towns; 3 groups of 4 stone, at least 30 tiles from the towns; 5 relics, at least 25 tiles from the towns
Wild things: 2 jungle trees for each player, 4 to 5 tiles from the town; 3 jungle trees for each player, 6 to 8 tiles from the town; 100 shore fish, more on larger maps; 3 jaguars, each apart, more on larger maps, at least 40 tiles from the towns; 30 jungle trees, more on larger maps, at least 8 tiles from the towns

---

### 41

> **They ask:** We build a giant random map for Age of Empires II: Definitive Edition. It holds 3 layouts, and the game chooses one of them each time it is played. The wish: japan. cherry trees if the game has them, islands, bamboo, narrow passes. make it a big one with lots of variety
>
> Write no script yet. Give 3 lines, one for each layout: its own name, a colon, then where the water, the woods and the heights lie, and what is worth fighting for. The layouts share the wish, but no two may have the same shape of land. Two lines of another map, to show the form:
> The Long Lake: a narrow lake from west to east that keeps the towns apart, with gold on its two shores
> The Broken Ring: a ring of dark pines around the middle, open at four places, and the relics inside it
>
> These we have already. Give others:
> The Mirror Pond: a round pond in the middle, paved all round, with bamboo on two sides of it
> The Four Provinces: four large islands close together, and the open sea around them
> The Autumn Ring: a ring of autumn wood with three openings around a floor of leaves

**Vitruvius:** The Inland Strait: a winding arm of the sea from the southwest side to the northeast side with two shallow crossings
The Bamboo Gate: a wall of bamboo from the north to the middle and another from the middle to the south, a wide gate between them
The Narrow Pass: two long hills from west to east with a road in the valley between them

---

### 42

> **They ask:** We draw the land of a map. The wish: A big wood on one side only.
> This layout is The Charcoal Wood: a deep forest along the northeast side, and open ground before it
> The plan says of the lands: grass everywhere, one land for each player, and a deep forest along the northeast side, and open ground before it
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
edge FOREST depth 13 from northeast rough 4
```

---

### 43

> **They ask:** We draw the land of a map. The wish: Sieges. Every layout should have a natural fortress somewhere, the kind of ground a general would pay for.
> This layout is The Double Wall: a ring of forest with four gates, and inside it two curved walls of pine that hide the middle
> The plan says of the lands: grass everywhere, one land for each player, and a ring of forest with four gates, and inside it two curved walls of pine that hide the middle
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
ring FOREST width 3 radius 27 around 50 50 gaps 4
line PINE_FOREST width 3 through 42 40, 50 37, 58 40
line PINE_FOREST width 3 through 42 60, 50 63, 58 60
```

---

### 44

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

### 45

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
spot GRASS radius 9 at 36 36 rough 4
spot GRASS radius 9 at 64 64 rough 4
```

---

### 46

> **They ask:** We draw the land of a map. The wish: A big wood on one side only.
> This layout is The Dark Side: a deep forest along the southwest side, and open ground before it
> The plan says of the lands: grass everywhere, one land for each player, and a deep forest along the southwest side, and open ground before it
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
edge FOREST depth 13 from southwest rough 4
```

---

### 47

> **They ask:** Plan a random map for Age of Empires II: Definitive Edition. Write no script yet. Give exactly these lines, each saying in plain words what stands there and how much of it. This is a plan for another map, to show the form:
>
> Theme: Green islands in a warm sea, with a rich one in the middle
> Players: grouped by team, so that allies are neighbours
> Lands: water everywhere; one grass island of 45 percent for each player or team; a small island of 4 percent as land 11 in the middle
> Heights: four low hills on the islands, of up to 3 steps
> Forests: woods of 8 percent in 12 clumps, then palm groves on the shores
> Ground: patches of dirt inland and shallows near the shores
> Roads and fords: a ford of shallows from every island to the others
> Town: one Town Center, villagers, a scout and 4 sheep
> Near resources: 6 berries, 7 gold, 5 stone, 2 boars and 4 deer
> Far resources: 10 gold and 6 stone on land 11 in the middle, and 5 relics
> Wild things: fish in the sea, wolves on the islands, and hawks
>
> Now the plan for this wish. Choose everything anew, so that it fits:
> All the water you have, in one file.
> This layout is Islands: water everywhere; one dirt land of 35 percent for each player; a dirt land of 1 percent as land 20; a dirt land of 1 percent as land 23; a dirt land of 1 percent as land 21

**Vitruvius:** Theme: Islands, one land among many
Players: in a circle
Lands: water everywhere; one dirt land of 35 percent for each player; a dirt land of 1 percent as land 20; a dirt land of 1 percent as land 23; a dirt land of 1 percent as land 21
Heights: 15 hills of up to 7 steps, more on larger maps
Forests: palm desert of 6 percent in 15 clumps on dirt
Ground: med water of 40 percent in 10 clumps on water, deep water of 20 percent in 6 clumps on med water, desert of 2 percent in 10 clumps on dirt, dirt 3 of 1 percent in 24 clumps on dirt
Roads and fords: a way that joins all lands; on it leaves becomes water, pine forest becomes water
Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
Near resources: 2 groups of 2 sheep for each player, 4 deer for each player, 1 boar for each player, 7 gold for each player, 5 stone for each player, 6 berries for each player
Far resources: 3 gold in each of 2 groups on land 20, 2 stone on land 23, 5 gold on land 20, 5 gold on land 21, 6 stone on land 23
Wild things: 2 palm trees for each player; 3 palm trees for each player; 15 palm trees, more on larger maps; 5 dorado, more on larger maps; 5 tuna, more on larger maps; 5 snapper, more on larger maps

---

### 48

> **They ask:** We build a giant random map for Age of Empires II: Definitive Edition. It holds 6 layouts, and the game chooses one of them each time it is played. The wish: One big random map for 1v1 ladder practice: every kind of open map there is, nothing silly
>
> Write no script yet. Give 6 lines, one for each layout: its own name, a colon, then where the water, the woods and the heights lie, and what is worth fighting for. The layouts share the wish, but no two may have the same shape of land. Two lines of another map, to show the form:
> The Long Lake: a narrow lake from west to east that keeps the towns apart, with gold on its two shores
> The Broken Ring: a ring of dark pines around the middle, open at four places, and the relics inside it

**Vitruvius:** Plain Grass: open grass with one small pond in the middle and nothing else in the way
The Long Hill: one long hill from west to east that both sides want to hold
Four Ponds: four ponds in a square around an open middle
Broken Woods: four strips of forest between the towns that are easy to walk around
The Dry Stream: the bed of a dead stream from the northwest side to the southeast side: slow, shallow, and no wall against anyone
The Crossroads: two roads that meet in the middle on a great square, with gold on the dust all round it

---

### 49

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
> We are a small league and want all our maps in one, so nobody knows what comes.
> This layout is Mongolia: grass everywhere; a dirt land of 85 percent; a dirt land of 5 percent as land 22; one grass land of 50 percent for every player

**Vitruvius:** Theme: Mongolia, one land among many
Players: in a circle
Lands: grass everywhere; a dirt land of 85 percent; a dirt land of 5 percent as land 22; one grass land of 50 percent for every player
Heights: 14 hills of up to 5 steps on grass, more on larger maps; 14 hills of up to 7 steps on dirt, more on larger maps
Forests: forest of 12 percent in 10 clumps on grass, forest of 5 percent in 20 clumps on grass
Ground: water of 1 percent in 4 clumps on grass, med water of 1 percent in 4 clumps on water, desert of 8 percent in 24 clumps on dirt, grass 3 of 2 percent in 24 clumps on grass
Roads and fords: all players can reach each other
Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
Near resources: 6 deer for each player, 2 sheep in each of 2 groups for each player, 1 boar for each player, 4 gold for each player, 5 stone for each player, 6 berries for each player
Far resources: 6 relics, each apart, at least 25 tiles from the towns; 12 gold in each of 6 groups on land 22 on dirt; 3 groups of 3 gold, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
Wild things: 16 dorado, more on larger maps; 16 tuna, more on larger maps; 16 snapper, more on larger maps; 6 marlin 1, more on larger maps; 25 shore fish, more on larger maps; 6 macaw

---

### 50

> **They ask:** We build a giant random map for Age of Empires II: Definitive Edition. It holds 6 layouts, and the game chooses one of them each time it is played. The wish: Closed maps for people who like to boom. walls of trees, few ways in. ten or so and all different
>
> Write no script yet. Give 6 lines, one for each layout: its own name, a colon, then where the water, the woods and the heights lie, and what is worth fighting for. The layouts share the wish, but no two may have the same shape of land. Two lines of another map, to show the form:
> The Long Lake: a narrow lake from west to east that keeps the towns apart, with gold on its two shores
> The Broken Ring: a ring of dark pines around the middle, open at four places, and the relics inside it

**Vitruvius:** The Chambers: a cross of thick forest with a narrow gap in each arm, so that the land falls into four rooms
The Hourglass: two forests that reach from the southwest side and the northeast side toward the middle and leave a narrow waist
The Snail: a curl of forest around the middle, with one long way in from the southeast
The Green Bar: one unbroken bar of forest from west to east: chop through it or go by the two ends
The Thicket: the whole middle is one jungle, with a clearing in it that no road reaches
The Three Gates: a belt of pines from north to south with three gates, a pond before the middle one

---

### 51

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
> The two Americas in one map: deserts, jungles, gold, cenotes.
> This layout is Mesas: one ice land of 18 percent for every player

**Vitruvius:** Theme: Mesas, one land among many
Players: in a circle
Lands: one ice land of 18 percent for every player
Heights: 18 hills of up to 4 steps on ice, more on larger maps
Forests: palm desert of 2 percent in 4 clumps on desert
Ground: leaves of 200 tiles in 2 clumps on desert, another leaves of 200 tiles in 2 clumps on desert, dirt of 20 percent in 25 clumps on desert
Roads and fords: all players can reach each other
Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 10 to 12 tiles from the town
Near resources: 6 berries for each player, 10 to 12 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 2 groups of 2 sheep for each player on dirt, 14 to 30 tiles from the town; 1 boar for each player on dirt, 16 to 22 tiles from the town; 1 boar for each player on desert, 16 to 22 tiles from the town
Far resources: 5 relics on dirt, at least 25 tiles from the towns; 4 gold for each player on desert, 25 to 35 tiles from the town
Wild things: 10 crater, more on larger maps; 50 skeleton, more on larger maps; 50 cactus, more on larger maps; 1 palm tree for each player, 4 to 6 tiles from the town; 2 palm trees for each player, 6 to 9 tiles from the town; 1 palm tree for each player, 6 to 9 tiles from the town

---

### 52

> **They ask:** We draw the land of a map. The wish: Vikings. Many layouts. Some of them mostly water, some mostly land, all cold.
> This layout is The Ice Bridge: a strait between two snowy countries, from the southwest side to the northeast side, frozen over at two places
> The plan says of the lands: snow everywhere, one land for each player, and a strait between two snowy countries, from the southwest side to the northeast side, frozen over at two places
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
line WATER width 9 through 0 48, 50 52, 99 50
spot ICE radius 6 at 28 50
spot ICE radius 6 at 72 51
```

---

### 53

> **They ask:** We draw the land of a map. The wish: Steppe empires, Mongols etc. Mostly wide open, but not boring!! No forests you have to chop through.
> This layout is The Sea of Grass: nothing but grass with six wide patches of longer grass and a shallow stream far to the northwest
> The plan says of the lands: grass everywhere, one land for each player, and nothing but grass with six wide patches of longer grass and a shallow stream far to the northwest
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
line SHALLOW width 3 through 0 8, 34 12, 66 7, 99 11
spot GRASS3 radius 6 at 50 50 rough 3
spot GRASS3 radius 5 at 34 38 rough 3
spot GRASS3 radius 5 at 66 38 rough 3
spot GRASS3 radius 5 at 34 62 rough 3
spot GRASS3 radius 5 at 66 62 rough 3
spot GRASS3 radius 5 at 50 76 rough 3
```

---

### 54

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
> I want one map that can be anything: islands, forests, nomads, gold hills.
> This layout is Two Rivers: grass everywhere; one grass 2 land of 10 percent for every player; a water land of 20 percent; another a water land of 20 percent

**Vitruvius:** Theme: Two Rivers, one land among many
Players: in a circle
Lands: grass everywhere; one grass 2 land of 10 percent for every player; a water land of 20 percent; another a water land of 20 percent
Heights: a few gentle hills
Forests: pine forest of 2 percent in 5 clumps on grass 2, forest of 10 percent in 27 clumps on grass
Ground: med water of 2 percent in 10 clumps on water
Roads and fords: a way that joins all lands; on it water becomes shallow, med water becomes shallow, deep water becomes shallow, beach becomes shallow
Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 2 to 12 tiles from the town
Near resources: 1 boar for each player, 12 to 22 tiles from the town; 1 gold mine for each player, 12 to 16 tiles from the town; 6 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 2 sheep in each of 2 groups for each player, 12 to 30 tiles from the town; 5 deer for each player, 10 to 22 tiles from the town
Far resources: 5 relics, each apart, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 4 stone in each of 2 groups, at least 40 tiles from the towns
Wild things: 6 hawks; 4 macaw; 2 wolves for each player; 2 wolves, each apart, more on larger maps; 2 oak trees for each player; 3 oak trees for each player

---

### 55

> **They ask:** We draw the land of a map. The wish: A big wood on one side only.
> This layout is The King's Wood: a deep forest along the southeast side, and open ground before it
> The plan says of the lands: grass everywhere, one land for each player, and a deep forest along the southeast side, and open ground before it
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
edge FOREST depth 13 from southeast rough 4
```

---

### 56

> **They ask:** We draw the land of a map. The wish: a hill that is nearer to some than to others
> This layout is The Old Fort: one steep hill toward the west corner, and a pond toward the east corner
> The plan says of the lands: grass everywhere, one land for each player, and one steep hill toward the west corner, and a pond toward the east corner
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
spot DIRT radius 7 height 5 at 33 32 rough 2
spot WATER radius 5 at 67 66
```

---

### 57

> **They ask:** We draw the land of a map. The wish: A map pack about the great rivers of the world but as one single map, please. I want a different river every game.
> This layout is The Mekong Delta: a river that enters from the north corner and breaks into three arms before it reaches the sea in the south
> The plan says of the lands: grass everywhere, one land for each player, and a river that enters from the north corner and breaks into three arms before it reaches the sea in the south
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
edge WATER depth 14 from south
line WATER width 4 through 99 0, 65 35
line WATER width 3 through 65 35, 35 45, 3 88
line WATER width 3 through 65 35, 50 55, 9 90
line WATER width 3 through 65 35, 60 66, 14 97
spot SHALLOW radius 4 at 35 45
spot SHALLOW radius 4 at 48 57
spot SHALLOW radius 4 at 60 62
```

---

### 58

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

### 59

> **They ask:** We draw the land of a map. The wish: A fantasy world map set, a dark kingdom, elf woods, dwarf hills, that kind of thing. Give every one its own mood.
> This layout is The Last Bridge: a deep river from west to east that can be crossed at one place only, right in the middle
> The plan says of the lands: grass everywhere, one land for each player, and a deep river from west to east that can be crossed at one place only, right in the middle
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
line DEEP_WATER width 7 through 0 0, 30 34, 70 66, 99 99
spot SHALLOW radius 5 at 50 50
```

---

[Next page](giant_v1_03.md)
