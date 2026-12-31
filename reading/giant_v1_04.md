# The giant workshop: lists of layouts, and drawings, page 4 of 9

### 89

> **They ask:** We draw the land of a map. The wish: The Crusades. Dry hills, coast, great sieges. I want at least one map where water is what we fight for.
> This layout is The Harbour of Acre: sea along the northwest side with a round harbour cut into a beach
> The plan says of the lands: desert everywhere, one land for each player, and sea along the northwest side with a round harbour cut into a beach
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
edge BEACH depth 16 from northwest rough 3
edge WATER depth 12 from northwest rough 3
spot BEACH radius 10 at 50 16
spot WATER radius 7 at 50 14
```

---

### 90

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

### 91

> **They ask:** We build a giant random map for Age of Empires II: Definitive Edition. It holds 6 layouts, and the game chooses one of them each time it is played. The wish: The same valley in every season and every state: spring flood, summer, autumn, winter, war, peace.
>
> Write no script yet. Give 6 lines, one for each layout: its own name, a colon, then where the water, the woods and the heights lie, and what is worth fighting for. The layouts share the wish, but no two may have the same shape of land. Two lines of another map, to show the form:
> The Long Lake: a narrow lake from west to east that keeps the towns apart, with gold on its two shores
> The Broken Ring: a ring of dark pines around the middle, open at four places, and the relics inside it

**Vitruvius:** Spring Flood: a river from west to east that has left its bed: broad shallows on both sides of the deep water
High Summer: the same river from west to east, gone to a string of four pools in cracked mud
Late Autumn: the river from west to east with autumn woods along it and two fords
Deep Winter: the river from west to east frozen hard, a white road for any army
The Burnt Valley: after the war: the river from west to east, black stumps on both banks, one ford left
Market Day: in peace: the river from west to east, a road across it from north to south, and a paved square on the ford

---

### 92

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
spot BEACH radius 23 at 50 50 rough 4
spot WATER radius 21 at 50 50 rough 4
```

---

### 93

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

### 94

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
> Eleven good maps for a national championship, behind one name.
> This layout is Eldorado: grass 3 everywhere; a dirt snow land of 2 percent; a grass snow land of 97 percent; one beach land of 1 percent for every player

**Vitruvius:** Theme: Eldorado, one land among many
Players: in a circle
Lands: grass 3 everywhere; a dirt snow land of 2 percent; a grass snow land of 97 percent; one beach land of 1 percent for every player
Heights: a few gentle hills
Forests: woods in clumps, away from the towns
Ground: leaves of 10 percent in 20 clumps on snow
Roads and fords: a way that joins all players; on it water becomes beach
Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
Near resources: 6 berries for each player, 10 to 12 tiles from the town; 2 sheep in each of 2 groups for each player, 14 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 10 to 12 tiles from the town; 2 gold for each player, 12 to 16 tiles from the town; 2 stone for each player, 10 to 14 tiles from the town
Far resources: 5 relics, at least 25 tiles from the towns
Wild things: 1 hawk; 1 macaw; 2 oak trees for each player, 4 to 5 tiles from the town; 3 oak trees for each player, 6 to 8 tiles from the town; 2 marlin 1, each apart for each player on beach, 1 to 5 tiles from the town

---

### 95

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

### 96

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

### 97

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

### 98

> **They ask:** We draw the land of a map. The wish: The Crusades. Dry hills, coast, great sieges. I want at least one map where water is what we fight for.
> This layout is The Jordan: a narrow river from north to south between green banks, with a ford near each end
> The plan says of the lands: desert everywhere, one land for each player, and a narrow river from north to south between green banks, with a ford near each end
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
line GRASS width 9 through 99 0, 66 36, 54 48, 34 64, 0 99
line WATER width 3 through 99 0, 66 36, 54 48, 34 64, 0 99
spot SHALLOW radius 4 at 73 28
spot SHALLOW radius 4 at 27 70
```

---

### 99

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
> We are a small league and want all our maps in one, so nobody knows what comes.
> This layout is Bigfoot: pine forest everywhere; a grass 2 land of 60 percent; one grass land of 20 percent for every player

**Vitruvius:** Theme: Bigfoot, one land among many
Players: in a circle
Lands: pine forest everywhere; a grass 2 land of 60 percent; one grass land of 20 percent for every player
Heights: a few gentle hills
Forests: bamboo of 1 percent in 3 clumps on grass 2
Ground: grass 3 of 4 percent in 8 clumps on grass 2, dirt 3 of 2 percent in 24 clumps on grass 2, grass of 2 percent in 30 clumps on grass 2
Roads and fords: a way that joins all players; on it water becomes shallow, med water becomes shallow, deep water becomes shallow, forest becomes grass, pine forest becomes grass, bamboo becomes grass
Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 10 to 12 tiles from the town
Near resources: 6 berries for each player, 7 gold for each player, 5 stone for each player, 2 sheep in each of 2 groups for each player, 4 deer for each player, 1 boar for each player
Far resources: 2 relics, each apart, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 gold in each of 3 groups, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
Wild things: 13 dorado, more on larger maps; 13 tuna, more on larger maps; 13 snapper, more on larger maps; 5 marlin 1, more on larger maps; 25 shore fish, more on larger maps; 6 hawks

---

### 100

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
> A pack for a national cup: the classic lands, one drawn by lot.
> This layout is Ghostlake: snow everywhere; a ice land of 80 percent; one snow land of 30 percent for every player

**Vitruvius:** Theme: Ghostlake, one land among many
Players: in a circle
Lands: snow everywhere; a ice land of 80 percent; one snow land of 30 percent for every player
Heights: 14 hills of up to 7 steps on snow, more on larger maps
Forests: snow forest of 10 percent in 12 clumps on snow
Ground: grass snow of 11 percent in 12 clumps on snow, dirt snow of 4 percent in 24 clumps on snow, grass 2 of 2 percent in 30 clumps on grass snow, med water of 1 percent in 3 clumps on ice
Roads and fords: all players can reach each other
Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 2 to 12 tiles from the town
Near resources: 2 groups of 3 sheep for each player, at least 35 tiles from the towns; 6 berries for each player, 10 to 12 tiles from the town; 2 groups of 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 10 to 22 tiles from the town; 2 boars, each apart for each player, 12 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town
Far resources: 5 relics, each apart, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 4 stone in each of 2 groups, at least 40 tiles from the towns
Wild things: 2 snowpine trees for each player, 4 to 5 tiles from the town; 3 snowpine trees for each player, 6 to 8 tiles from the town; 30 snowpine trees, more on larger maps, at least 8 tiles from the towns; 5 shore fish, more on larger maps; 2 wolves for each player, 30 to 40 tiles from the town; 2 wolves, each apart, more on larger maps, 40 to 120 tiles from the town

---

### 101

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

### 102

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

### 103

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

### 104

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

### 105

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

### 106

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

### 107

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

### 108

> **They ask:** We draw the land of a map. The wish: A big wood on one side only.
> This layout is The Side Wood: a deep forest along the northwest side, and open ground before it
> The plan says of the lands: grass everywhere, one land for each player, and a deep forest along the northwest side, and open ground before it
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
edge FOREST depth 13 from northwest rough 4
```

---

### 109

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
> This layout is Dry Arabia: dirt everywhere; one dirt land of 25 percent for each player

**Vitruvius:** Theme: Dry Arabia, one land among many
Players: in a circle
Lands: dirt everywhere; one dirt land of 25 percent for each player
Heights: 20 hills of up to 7 steps on dirt, more on larger maps
Forests: palm desert of 12 percent in 10 clumps on dirt, forest of 1 percent in 3 clumps on dirt
Ground: desert of 10 percent in 16 clumps on dirt, dirt 3 of 2 percent in 24 clumps on dirt, grass 3 of 2 percent in 30 clumps on dirt
Roads and fords: all players can reach each other
Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 10 to 12 tiles from the town
Near resources: 2 groups of 2 sheep for each player, 4 deer for each player, 1 boar for each player, another 1 boar for each player, 6 berries for each player, 7 gold for each player
Far resources: 4 relics, each apart, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 gold in each of 3 groups, at least 40 tiles from the towns; 4 stone in each of 2 groups, at least 40 tiles from the towns
Wild things: 4 macaw; 13 dorado, more on larger maps; 13 tuna, more on larger maps; 13 snapper, more on larger maps; 5 marlin 2, more on larger maps; 25 shore fish, more on larger maps

---

### 110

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

### 111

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

### 112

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

### 113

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

### 114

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

### 115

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

### 116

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

### 117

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
spot SHALLOW radius 6 at 30 48
spot SHALLOW radius 6 at 72 49
```

---

### 118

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

[Next page](giant_v1_05.md)
