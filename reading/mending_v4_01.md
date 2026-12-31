# The giant workshop: a drawing that cannot be drawn, and the mended one, page 1 of 2

### 1

> **They ask:** We draw the land of a map. The wish: Closed maps for people who like to boom. walls of trees, few ways in. ten or so and all different
> This layout is The Green Bar: one unbroken bar of forest from west to east: chop through it or go by the two ends
> The plan says of the lands: grass everywhere, one land for each player, and one unbroken bar of forest from west to east: chop through it or go by the two ends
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
line FOREST width 7 from 16 16 to, 50 50, 84 84
```

> **They ask:** The program cannot draw this yet:
> - `line FOREST width 7 from 16 16 to, 50 50, 84 84` is not complete. Write it like this: `line TERRAIN width 4 through 0 30, 50 50, 99 70`
>
> Write the whole drawing again with these things mended.

**Vitruvius:** ```draw
line FOREST width 7 through 16 16, 50 50, 84 84
```

---

### 2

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
line HILL width 3 through 50 0, 46 30, 54 70, 50 99
spot DIRT radius 10 at 50 50 rough 4
```

> **They ask:** The program cannot draw this yet:
> - `HILL` is no terrain that we know
>
> Write the whole drawing again with these things mended.

**Vitruvius:** ```draw
line DIRT width 3 through 50 0, 46 30, 54 70, 50 99
spot DIRT radius 10 at 50 50 rough 4
```

---

### 3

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
line SHALLOW width 4 from 48 0 to, 54 32, 46 66, 52 99
```

> **They ask:** The program cannot draw this yet:
> - `line SHALLOW width 4 from 48 0 to, 54 32, 46 66, 52 99` is not complete. Write it like this: `line TERRAIN width 4 through 0 30, 50 50, 99 70`
>
> Write the whole drawing again with these things mended.

**Vitruvius:** ```draw
line SHALLOW width 4 through 48 0, 54 32, 46 66, 52 99
```

---

### 4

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
spot LEAVES height 5 at 64 36 rough 3
line WATER width 3 through 50 50, 30 66, 0 99
spot SHALLOW radius 4 at 28 68
```

> **They ask:** The program cannot draw this yet:
> - `spot LEAVES height 5 at 64 36 rough 3` is not complete. Write it like this: `spot TERRAIN radius 8 at 50 50`
>
> Write the whole drawing again with these things mended.

**Vitruvius:** ```draw
spot LEAVES radius 10 height 5 at 64 36 rough 3
line WATER width 3 through 50 50, 30 66, 0 99
spot SHALLOW radius 4 at 28 68
```

---

### 5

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

### 6

> **They ask:** We draw the land of a map. The wish: Sieges. Every layout should have a natural fortress somewhere, the kind of ground a general would pay for.
> This layout is The River Bend: a river that runs round three sides of a hill and leaves one side open to the southeast
> The plan says of the lands: grass everywhere, one land for each player, and a river that runs round three sides of a hill and leaves one side open to the southeast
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
line WATER width 4 from 0 28 to, 30 30, 34 66
line WATER width 4 through 30 30, 66 30, 66 66
spot GRASS3 radius 8 height 4 at 50 48
spot SHALLOW radius 4 at 14 29
```

> **They ask:** The program cannot draw this yet:
> - `line WATER width 4 from 0 28 to, 30 30, 34 66` is not complete. Write it like this: `line TERRAIN width 4 through 0 30, 50 50, 99 70`
>
> Write the whole drawing again with these things mended.

**Vitruvius:** ```draw
line WATER width 4 through 0 28, 30 30, 34 66
line WATER width 4 through 30 30, 66 30, 66 66
spot GRASS3 radius 8 height 4 at 50 48
spot SHALLOW radius 4 at 14 29
```

---

### 7

> **They ask:** We draw the land of a map. The wish: the Silk Road!! deserts mountains oases caravans. lots of maps in one file so it never gets old
> This layout is Two Oases: two green places with water, one toward the north corner and one toward the south corner, and sand everywhere else
> The plan says of the lands: desert everywhere, one land for each player, and two green places with water, one toward the north corner and one toward the south corner, and sand everywhere else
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
spot HILL radius 9 at 68 32 rough 3
spot WATER radius 4 at 68 32
spot GRASS radius 9 at 32 68 rough 3
spot WATER radius 4 at 32 68
```

> **They ask:** The program cannot draw this yet:
> - `HILL` is no terrain that we know
>
> Write the whole drawing again with these things mended.

**Vitruvius:** ```draw
spot GRASS radius 9 at 68 32 rough 3
spot WATER radius 4 at 68 32
spot GRASS radius 9 at 32 68 rough 3
spot WATER radius 4 at 32 68
```

---

### 8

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

### 9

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

### 10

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
spot BEACH at 50 50 rough 4
spot WATER radius 21 at 50 50 rough 4
```

> **They ask:** The program cannot draw this yet:
> - `spot BEACH at 50 50 rough 4` is not complete. Write it like this: `spot TERRAIN radius 8 at 50 50`
>
> Write the whole drawing again with these things mended.

**Vitruvius:** ```draw
spot BEACH radius 23 at 50 50 rough 4
spot WATER radius 21 at 50 50 rough 4
```

---

### 11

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
line DIRT width 2 from 90 10 to, 50 50, 10 90
spot SHALLOW radius 4 at 70 30
spot SHALLOW radius 4 at 50 50
spot SHALLOW radius 4 at 30 70
```

> **They ask:** The program cannot draw this yet:
> - `line DIRT width 2 from 90 10 to, 50 50, 10 90` is not complete. Write it like this: `line TERRAIN width 4 through 0 30, 50 50, 99 70`
>
> Write the whole drawing again with these things mended.

**Vitruvius:** ```draw
line DIRT width 2 through 90 10, 50 50, 10 90
spot SHALLOW radius 4 at 70 30
spot SHALLOW radius 4 at 50 50
spot SHALLOW radius 4 at 30 70
```

---

### 12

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
spot SNOW at 50 50 rough 4
spot GRASS_SNOW radius 3 at 50 26
spot GRASS_SNOW radius 3 at 67 33
spot GRASS_SNOW radius 3 at 74 50
spot GRASS_SNOW radius 3 at 67 67
spot GRASS_SNOW radius 3 at 50 74
spot GRASS_SNOW radius 3 at 33 67
spot GRASS_SNOW radius 3 at 26 50
spot GRASS_SNOW radius 3 at 33 33
```

> **They ask:** The program cannot draw this yet:
> - `spot SNOW at 50 50 rough 4` is not complete. Write it like this: `spot TERRAIN radius 8 at 50 50`
>
> Write the whole drawing again with these things mended.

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

### 13

> **They ask:** We draw the land of a map. The wish: The Crusades. Dry hills, coast, great sieges. I want at least one map where water is what we fight for.
> This layout is The Olive Hills: five low hills with olive woods between them
> The plan says of the lands: dry earth everywhere, one land for each player, and five low hills with olive woods between them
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
spot GRASS3 height 2 at 50 50 rough 2
spot GRASS3 radius 5 height 2 at 50 28
spot GRASS3 radius 5 height 2 at 72 50
spot GRASS3 radius 5 height 2 at 50 72
spot GRASS3 radius 5 height 2 at 28 50
spot MEDITERRANEAN_FOREST radius 3 at 39 39
spot MEDITERRANEAN_FOREST radius 3 at 61 39
spot MEDITERRANEAN_FOREST radius 3 at 61 61
spot MEDITERRANEAN_FOREST radius 3 at 39 61
```

> **They ask:** The program cannot draw this yet:
> - `spot GRASS3 height 2 at 50 50 rough 2` is not complete. Write it like this: `spot TERRAIN radius 8 at 50 50`
>
> Write the whole drawing again with these things mended.

**Vitruvius:** ```draw
spot GRASS3 radius 6 height 2 at 50 50 rough 2
spot GRASS3 radius 5 height 2 at 50 28
spot GRASS3 radius 5 height 2 at 72 50
spot GRASS3 radius 5 height 2 at 50 72
spot GRASS3 radius 5 height 2 at 28 50
spot MEDITERRANEAN_FOREST radius 3 at 39 39
spot MEDITERRANEAN_FOREST radius 3 at 61 39
spot MEDITERRANEAN_FOREST radius 3 at 61 61
spot MEDITERRANEAN_FOREST radius 3 at 39 61
```

---

### 14

> **They ask:** We draw the land of a map. The wish: Pirates of the Caribbean type stuff, loads of islands and hidden bays, gold on the small ones
> This layout is The Two Horns: two curved islands that face each other like horns, one in the northwest and one in the southeast
> The plan says of the lands: water everywhere, one land for each player, and two curved islands that face each other like horns, one in the northwest and one in the southeast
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
line HILL width 7 through 30 42, 38 30, 50 26, 62 30, 70 42
line GRASS width 7 through 30 58, 38 70, 50 74, 62 70, 70 58
```

> **They ask:** The program cannot draw this yet:
> - `HILL` is no terrain that we know
>
> Write the whole drawing again with these things mended.

**Vitruvius:** ```draw
line GRASS width 7 through 30 42, 38 30, 50 26, 62 30, 70 42
line GRASS width 7 through 30 58, 38 70, 50 74, 62 70, 70 58
```

---

### 15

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

### 16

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

### 17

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

### 18

> **They ask:** We draw the land of a map. The wish: Hannibal's war with Rome, one map with loads of different battlefields. Snow, rivers, dry south, whatever fits.
> This layout is The High Pass: two snowy ridges that leave one road between them from west to east, with relics in the pass
> The plan says of the lands: snow everywhere, one land for each player, and two snowy ridges that leave one road between them from west to east, with relics in the pass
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
> This is a drawing for another map, a high ridge with a pass through the middle, to show the form:
> ```draw
> line DIRT width 6 height 4 through 10 90, 30 68, 42 57
> line DIRT width 6 height 4 through 58 43, 70 32, 90 10
> spot DIRT3 radius 5 at 50 50
> ```
>
> Give one ```draw block for this layout, and no words outside it.

**Vitruvius:** ```draw
line DIRT_SNOW width 5 height 4 from 45 10 to, 52 25, 62 38
line DIRT_SNOW width 5 height 4 through 38 62, 48 75, 55 90
```

> **They ask:** The program cannot draw this yet:
> - `line DIRT_SNOW width 5 height 4 from 45 10 to, 52 25, 62 38` is not complete. Write it like this: `line TERRAIN width 4 through 0 30, 50 50, 99 70`
>
> Write the whole drawing again with these things mended.

**Vitruvius:** ```draw
line DIRT_SNOW width 5 height 4 through 45 10, 52 25, 62 38
line DIRT_SNOW width 5 height 4 through 38 62, 48 75, 55 90
```

---

### 19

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
spot GRASS at 50 31 rough 3
spot GRASS radius 7 at 69 50 rough 3
spot GRASS radius 7 at 50 69 rough 3
spot GRASS radius 7 at 31 50 rough 3
```

> **They ask:** The program cannot draw this yet:
> - `spot GRASS at 50 31 rough 3` is not complete. Write it like this: `spot TERRAIN radius 8 at 50 50`
>
> Write the whole drawing again with these things mended.

**Vitruvius:** ```draw
spot GRASS radius 7 at 50 31 rough 3
spot GRASS radius 7 at 69 50 rough 3
spot GRASS radius 7 at 50 69 rough 3
spot GRASS radius 7 at 31 50 rough 3
```

---

### 20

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
line ICE width 6 from 0 2 to, 30 28, 50 52, 72 68, 99 97
spot SNOW_FOREST radius 4 at 62 34
spot SNOW_FOREST radius 4 at 36 66
```

> **They ask:** The program cannot draw this yet:
> - `line ICE width 6 from 0 2 to, 30 28, 50 52, 72 68, 99 97` is not complete. Write it like this: `line TERRAIN width 4 through 0 30, 50 50, 99 70`
>
> Write the whole drawing again with these things mended.

**Vitruvius:** ```draw
line ICE width 6 through 0 2, 30 28, 50 52, 72 68, 99 97
spot SNOW_FOREST radius 4 at 62 34
spot SNOW_FOREST radius 4 at 36 66
```

---

### 21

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
line GRASS3 width 7 height 4 from 38 18 to, 60 38, 82 60
line GRASS3 width 7 height 4 through 18 38, 40 60, 62 82
line ROAD width 2 through 0 0, 50 50, 99 99
```

> **They ask:** The program cannot draw this yet:
> - `line GRASS3 width 7 height 4 from 38 18 to, 60 38, 82 60` is not complete. Write it like this: `line TERRAIN width 4 through 0 30, 50 50, 99 70`
>
> Write the whole drawing again with these things mended.

**Vitruvius:** ```draw
line GRASS3 width 7 height 4 through 38 18, 60 38, 82 60
line GRASS3 width 7 height 4 through 18 38, 40 60, 62 82
line ROAD width 2 through 0 0, 50 50, 99 99
```

---

### 22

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

### 23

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

### 24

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

[Next page](mending_v4_02.md)
