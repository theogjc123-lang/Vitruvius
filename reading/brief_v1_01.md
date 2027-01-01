# For the next class: a place or a battle in plain words, and the plan or the map for it, page 1 of 6

### 1

> **They ask:** Picture Elysium, the fields of the blessed, before anyone has built there. Every people begins on its own good land with its own woods, with neutral land and lakes between them and swamp forest here and there. Nobody has a town yet: it has to be founded. I want plenty of gold and stone lying about for whoever settles first, herds on the grass, and fords so that everyone can reach everyone.

**Vitruvius:** The blessed have no walls yet, and no excuse either. Here is Elysium for wanderers. This is the real map *ZN@ElysiumNomad* by Zetnus, whole and unchanged in its commands. I chose it because it answers your brief; I did not write it.

How I read your brief:

- **What lies everywhere at first:** `base_terrain MAP_BASE_TERRAIN`
- **The towns:** `create_player_lands` with `terrain_type PLAYER_LAND_TERRAIN`
- **Other land:** `create_land`, 9 blocks of it
- **The hills:** `create_elevation 7`
- **The woods:** `create_terrain PLAYER_LAND_FOREST`, `create_terrain NEUTRAL_LAND_FOREST`, `create_terrain SWAMP_FOREST`
- **The ways:** `create_connect_all_lands`
- **Away from the towns**, on a medium map for four: 81 to 145 gold mines, 88 to 174 stone mines, 41 to 51 sheep or other herd animals, 8 boars or the like, 7 to 9 relics

> *[Map of 60,644 characters, whole in the lesson itself.]*

I have read it, not played it.

---

### 2

> **They ask:** A cold spring rises under the snow on high ground and runs down as a small stream between the players. The land falls from white heights to green grass. Each player rules three towns from the start, as a petty king would. The water must be fordable, with fish in it, and five relics for the monks.

**Vitruvius:** Three towns each, and one stream to quarrel over. This is the real map *ZN@Rivulet_3TC* by Zetnus, whole and unchanged in its commands. I chose it because it answers your brief; I did not write it.

How I read your brief:

- **What lies everywhere at first:** `base_terrain GRASS`
- **Other land:** `create_land`, 10 blocks of it
- **The woods:** `create_terrain SNOW_FOREST`, `create_terrain PINE_FOREST`, `create_terrain OAK_BUSH_FOREST`
- **The ways:** `create_connect_all_lands`
- **Away from the towns**, on a medium map for four: 52 gold mines, 2 sheep or other herd animals, deer or the like wherever there is room, 5 relics

> *[Map of 29,725 characters, whole in the lesson itself.]*

I have read it, not played it.

---

### 3

> **They ask:** Odysseus never knew what the next morning would bring, and I want a map like that. Sea all around, grassy homelands with woods and high hills, and the treasure a matter of luck: in one game gold and stone are scarce, in the next there is a feast of them. Wolves on land, five relics.

**Vitruvius:** Neptune throws the dice here, not you. This is the real map *ES@Capricious_v2*, whole and unchanged in its commands. Its file does not name the author. I chose it because it answers your brief; I did not write it.

How I read your brief:

- **What lies everywhere at first:** `base_terrain WATER`
- **The towns:** `create_player_lands` with `terrain_type GRASS`, `land_percent 90` for all players together
- **The hills:** `create_elevation 7`
- **The woods:** `create_terrain FOREST`, `create_terrain PINE_FOREST`
- **Away from the towns**, on a medium map for four: 6 to 49 gold mines, 6 to 48 stone mines, 2 to 30 berry bushes, 5 relics

> *[Map of 22,903 characters, whole in the lesson itself.]*

I have read it, not played it.

---

### 4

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
> Odysseus never knew what the next morning would bring, and I want a map like that. Sea all around, grassy homelands with woods and high hills, and the treasure a matter of luck: in one game gold and stone are scarce, in the next there is a feast of them. Wolves on land, five relics.

**Vitruvius:** Theme: The moods of Neptune
Players: in a circle
Lands: water everywhere; one grass land of 90 percent for every player
Heights: 14 hills of up to 7 steps on grass, more on larger maps
Forests: forest of 11 percent in 10 clumps on grass
Ground: med water of 7 percent in 10 clumps on water, med water of 1 percent in 30 clumps on water, deep water of 5 percent in 8 clumps on med water, deep water of 1 percent in 30 clumps on med water, med water of 1 percent in 30 clumps on deep water
Roads and fords: none; nothing is opened by the script
Town: one Town Center, the usual villagers, one scout, 2 sheep for each player
Near resources: 3 berries for each player, 10 to 12 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 10 stone for each player, 14 to 18 tiles from the town; 2 sheep, each apart for each player, 14 to 30 tiles from the town; 2 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town
Far resources: 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 gold in each of 3 groups, at least 40 tiles from the towns; 4 groups of 10 stone, at least 40 tiles from the towns; 4 stone in each of 2 groups, at least 40 tiles from the towns
Wild things: 2 oak trees for each player; 3 pine trees for each player; 6 hawks, more on larger maps; 3 groups of 2 wolves, more on larger maps; 15 oak trees, more on larger maps; 15 pine trees, more on larger maps

---

### 5

> **They ask:** The Cyclades in the age of the sea kings: open water, one green island for every player, jungle on it, and a few smaller islands that belong to nobody but hold gold and stone. No hills. Whoever has no fleet has no second gold mine. Five relics.

**Vitruvius:** An island for everyone, and the best gold on the islands of no one. This is the real map *Islands*, whole and unchanged in its commands. Its file does not name the author. I chose it because it answers your brief; I did not write it.

How I read your brief:

- **What lies everywhere at first:** `base_terrain WATER`
- **The towns:** `create_player_lands` with `terrain_type DIRT`, `land_percent 35` for all players together
- **Other land:** `create_land`, 11 blocks of it
- **The woods:** `create_terrain PALM_DESERT`, `create_terrain PINE_FOREST`, `create_terrain JUNGLE`
- **Away from the towns**, on a medium map for four: 14 to 16 gold mines, 7 to 8 stone mines, 5 relics

> *[Map of 22,314 characters, whole in the lesson itself.]*

I have read it, not played it.

---

### 6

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
> The Cyclades in the age of the sea kings: open water, one green island for every player, jungle on it, and a few smaller islands that belong to nobody but hold gold and stone. No hills. Whoever has no fleet has no second gold mine. Five relics.

**Vitruvius:** Theme: The Cyclades
Players: in a circle
Lands: water everywhere; one grass land of 35 percent for every player; a grass land of 1 percent as land 20; a grass land of 1 percent as land 23; a grass land of 1 percent as land 21
Heights: no hills; the ground is flat
Forests: jungle of 6 percent in 15 clumps on grass
Ground: med water of 40 percent in 10 clumps on water, deep water of 20 percent in 6 clumps on med water, leaves of 2 percent in 10 clumps on grass, grass 3 of 1 percent in 24 clumps on grass
Roads and fords: none; nothing is opened by the script
Town: one Town Center, the usual villagers, one scout, 4 turkeys for each player
Near resources: 6 berries for each player, 10 to 12 tiles from the town; 2 groups of 2 turkeys for each player, 14 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; another 1 boar for each player, 16 to 22 tiles from the town
Far resources: 5 relics, at least 25 tiles from the towns; 3 gold in each of 2 groups on land 20; 2 stone on land 23; 5 gold on land 20; 5 gold on land 21
Wild things: 2 palm trees for each player, 4 to 5 tiles from the town; 3 oak trees for each player, 6 to 8 tiles from the town; 6 hawks, more on larger maps; 10 dorado, more on larger maps; 9 tuna, more on larger maps; 9 snapper, more on larger maps

---

### 7

> **They ask:** The delta of a great eastern river: green land cut by water, groves of bamboo, low hills of three steps at the most. Rivers part the players, but there have to be fords, so that armies on foot can cross. Some gold and stone away from the towns, five relics, and wolves in the thickets.

**Vitruvius:** Rivers that divide, and fords that betray them. This is the real map *Fairrivers_v4*, whole and unchanged in its commands. Its file does not name the author. I chose it because it answers your brief; I did not write it.

How I read your brief:

- **What lies everywhere at first:** `base_terrain WATER`
- **The towns:** `create_player_lands` with `terrain_type GRASS`, `land_percent 100` for all players together
- **Other land:** `create_land`, 3 blocks of it
- **The hills:** `create_elevation 3`
- **The woods:** `create_terrain BAMBOO`
- **The ways:** `create_connect_all_lands`
- **Away from the towns**, on a medium map for four: 9 to 12 gold mines, 6 to 8 stone mines, 0 to 4 sheep or other herd animals, 0 to 10 deer or the like, 5 relics

> *[Map of 19,721 characters, whole in the lesson itself.]*

I have read it, not played it.

---

### 8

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
> The delta of a great eastern river: green land cut by water, groves of bamboo, low hills of three steps at the most. Rivers part the players, but there have to be fords, so that armies on foot can cross. Some gold and stone away from the towns, five relics, and wolves in the thickets.

**Vitruvius:** Theme: The land of many rivers
Players: in a circle
Lands: water everywhere; a grass land of 1 percent as land 80
Heights: 10 hills of up to 3 steps, more on larger maps
Forests: bamboo of 9 percent in 12 clumps
Ground: med water of 30 percent in 12 clumps on water, med water of 1 percent in 30 clumps on water, deep water of 20 percent in 8 clumps on med water, deep water of 1 percent in 30 clumps on med water, med water of 1 percent in 30 clumps on deep water
Roads and fords: a way that joins all lands; on it water becomes shallow, med water becomes shallow, deep water becomes shallow
Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
Near resources: 7 gold for each player, 5 stone for each player, 6 berries for each player, 2 groups of 2 sheep for each player, 4 deer for each player, 2 boars for each player
Far resources: 3 gold on land 80, 4 gold for each player, 3 gold in each of 3 groups, 4 stone in each of 2 groups, 5 relics
Wild things: 2 wolves for each player, 30 to 40 tiles from the town; 3 bamboo trees for each player, 4 to 6 tiles from the town; 20 bamboo trees on grass, more on larger maps, at least 10 tiles from the towns; 6 hawks, more on larger maps; 25 shore fish, more on larger maps; 16 snapper, each apart on med water, more on larger maps

---

### 9

> **They ask:** One great continent in the middle of the ocean, and all of us on it. I want both wars at once: armies in the interior, with forest and palm groves and real hills, and fleets that sail round the coast. Rivers may cut through it if they can be forded. Five relics, wolves.

**Vitruvius:** One land, one coast, two wars. This is the real map *WSVG_Continental*, whole and unchanged in its commands. Its file does not name the author. I chose it because it answers your brief; I did not write it.

How I read your brief:

- **What lies everywhere at first:** `base_terrain WATER`
- **The towns:** `create_player_lands` with `terrain_type GRASS2`, `land_percent 50` for all players together
- **Other land:** `create_land`, one block of it
- **The hills:** `create_elevation 7`
- **The woods:** `create_terrain PINE_FOREST`, `create_terrain FOREST`, `create_terrain BAMBOO`
- **The ways:** `create_connect_all_players_land`
- **Away from the towns**, on a medium map for four: 6 to 9 gold mines, 6 to 8 stone mines, 5 berry bushes, 5 relics

> *[Map of 19,553 characters, whole in the lesson itself.]*

I have read it, not played it.

---

### 10

> **They ask:** An amphitheatre made by the forest itself. Woods everywhere, and every player in a clearing behind his own walls, so nobody dies in the first ten minutes. In the middle there is one open field where the games are held, with the gold, the stone and five relics nearby. Flat ground. Wolves are the only early guests.

**Vitruvius:** The gates are shut. What you do behind them is your own affair, for a while. This is the real map *WiC_Arena*, whole and unchanged in its commands. Its file does not name the author. I chose it because it answers your brief; I did not write it.

How I read your brief:

- **What lies everywhere at first:** `base_terrain PINE_FOREST`
- **The towns:** `create_player_lands` with `terrain_type GRASS`, `land_percent 20` for all players together
- **Other land:** `create_land`, one block of it
- **The woods:** `create_terrain BAMBOO`, `create_terrain PINE_FOREST`, `create_terrain FOREST`
- **The ways:** `create_connect_all_players_land`
- **Away from the towns**, on a medium map for four: 6 to 9 gold mines, 6 to 8 stone mines, 5 berry bushes, 5 relics

> *[Map of 19,570 characters, whole in the lesson itself.]*

I have read it, not played it.

---

### 11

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
> An amphitheatre made by the forest itself. Woods everywhere, and every player in a clearing behind his own walls, so nobody dies in the first ten minutes. In the middle there is one open field where the games are held, with the gold, the stone and five relics nearby. Flat ground. Wolves are the only early guests.

**Vitruvius:** Theme: The amphitheatre
Players: in a circle
Lands: pine forest everywhere; a grass 2 land of 60 percent; one grass land of 20 percent for every player
Heights: no hills; the ground is flat
Forests: pine forest of 1 percent in 3 clumps on grass 2
Ground: grass 3 of 6 percent in 8 clumps on grass 2, dirt 3 of 2 percent in 24 clumps on grass 2, grass of 2 percent in 30 clumps on grass 2
Roads and fords: a way that joins all players; on it water becomes shallow, med water becomes shallow, deep water becomes shallow, forest becomes grass, pine forest becomes grass, bamboo becomes grass
Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 10 to 12 tiles from the town
Near resources: 6 berries for each player, 10 to 12 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 2 sheep in each of 2 groups for each player, 14 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town
Far resources: 5 relics on grass 2, 4 gold for each player, 3 gold in each of 3 groups, 2 groups of 4 stone
Wild things: 2 wolves for each player, 30 to 40 tiles from the town; 2 pine trees for each player, 4 to 5 tiles from the town; 3 pine trees for each player, 6 to 8 tiles from the town; 6 hawks, more on larger maps; 3 groups of 2 wolves, more on larger maps, 40 to 120 tiles from the town; 30 pine trees, more on larger maps, at least 8 tiles from the towns

---

### 12

> **They ask:** Mare Nostrum: a single sea in the middle, and our towns on the grass all around it, like frogs around a pond, as Plato has it. Pine woods behind us, high hills, deer now and then. We can march along the shore or sail straight across. Five relics.

**Vitruvius:** Like frogs around a pond, said Plato. He did not mention the war galleys. This is the real map *Sea_v4*, whole and unchanged in its commands. Its file does not name the author. I chose it because it answers your brief; I did not write it.

How I read your brief:

- **What lies everywhere at first:** `base_terrain GRASS`
- **The towns:** `create_player_lands` with `terrain_type GRASS`, `land_percent 20` for all players together
- **Other land:** `create_land`, 6 blocks of it
- **The hills:** `create_elevation 7`
- **The woods:** `create_terrain PINE_FOREST`
- **Away from the towns**, on a medium map for four: 9 to 12 gold mines, 6 to 8 stone mines, 0 to 4 sheep or other herd animals, 0 to 10 deer or the like, 5 relics

> *[Map of 19,513 characters, whole in the lesson itself.]*

I have read it, not played it.

---

### 13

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
> Mare Nostrum: a single sea in the middle, and our towns on the grass all around it, like frogs around a pond, as Plato has it. Pine woods behind us, high hills, deer now and then. We can march along the shore or sail straight across. Five relics.

**Vitruvius:** Theme: Our sea
Players: in a circle
Lands: grass everywhere; one grass land of 20 percent for every player; a water land of 80 percent; a grass 2 land of 1 percent as land 170
Heights: 14 hills of up to 7 steps on grass, more on larger maps
Forests: pine forest of 10 percent in 12 clumps, pine forest of 1 percent in 3 clumps on grass 2
Ground: med water of 20 percent in 15 clumps on water, med water of 1 percent in 30 clumps on water, deep water of 20 percent in 10 clumps on med water, deep water of 1 percent in 30 clumps on med water, med water of 1 percent in 30 clumps on deep water
Roads and fords: none; nothing is opened by the script
Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 10 to 12 tiles from the town
Near resources: 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 2 groups of 2 sheep for each player, 14 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 2 boars for each player, 16 to 22 tiles from the town
Far resources: 3 gold on land 170 on grass 2; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 4 stone in each of 2 groups, at least 40 tiles from the towns; 5 relics, at least 25 tiles from the towns
Wild things: 2 wolves for each player, 30 to 40 tiles from the town; 3 pine trees for each player, 4 to 6 tiles from the town; 20 pine trees on grass, more on larger maps, at least 10 tiles from the towns; 6 hawks, more on larger maps; 25 shore fish, more on larger maps; 16 snapper, each apart on med water, more on larger maps

---

### 14

> **They ask:** Cut a round land into slices like a sacrificial cake and give every player one slice. Water runs between the slices, but there are shallows, so the neighbours can come for a visit. Each slice has its wood and its hills, and there is far more gold about than usual, so the game can go long.

**Vitruvius:** Every guest has his slice. Let us see who is still hungry. This is the real map *Pizza_v4*, whole and unchanged in its commands. Its file does not name the author. I chose it because it answers your brief; I did not write it.

How I read your brief:

- **What lies everywhere at first:** `base_terrain WATER`
- **The towns:** `create_player_lands` with `terrain_type GRASS`, `land_percent 100` for all players together
- **Other land:** `create_land`, 3 blocks of it
- **The hills:** `create_elevation 7`
- **The woods:** `create_terrain FOREST`
- **The ways:** `create_connect_all_lands`
- **Away from the towns**, on a medium map for four: 24 to 27 gold mines, 9 to 11 stone mines, 0 to 4 sheep or other herd animals, 0 to 10 deer or the like, 5 relics

> *[Map of 19,434 characters, whole in the lesson itself.]*

I have read it, not played it.

---

### 15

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
> Cut a round land into slices like a sacrificial cake and give every player one slice. Water runs between the slices, but there are shallows, so the neighbours can come for a visit. Each slice has its wood and its hills, and there is far more gold about than usual, so the game can go long.

**Vitruvius:** Theme: A cake cut for the gods
Players: in a circle
Lands: water everywhere; a grass land of 5 percent as land 71
Heights: 14 hills of up to 7 steps, more on larger maps
Forests: forest of 14 percent in 12 clumps
Ground: med water of 20 percent in 12 clumps on water, med water of 1 percent in 30 clumps on water, deep water of 25 percent in 10 clumps on med water, deep water of 1 percent in 30 clumps on med water, med water of 1 percent in 30 clumps on deep water
Roads and fords: a way that joins all lands; on it water becomes shallow, med water becomes shallow, deep water becomes shallow
Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
Near resources: 7 gold for each player, 5 stone for each player, 6 berries for each player, 2 sheep in each of 2 groups for each player, 4 deer for each player, 2 boars for each player
Far resources: 5 gold in each of 3 groups on land 71, 4 gold for each player, 3 groups of 3 gold, 4 stone in each of 2 groups, 5 relics
Wild things: 2 wolves for each player, 30 to 40 tiles from the town; 3 oak trees for each player, 4 to 6 tiles from the town; 20 oak trees on grass, more on larger maps, at least 10 tiles from the towns; 6 hawks, more on larger maps; 25 shore fish, more on larger maps; 16 snapper, each apart on med water, more on larger maps

---

### 16

> **They ask:** A treasure fleet went down here, and the survivors founded our towns. We all sit together on a piece of dry dirt in the heart of the map, with water around us, and beyond the water lies green country with jungle and high hills. Put a mad amount of gold and stone into the world, so that nobody who ventures out comes home poor. Five relics.

**Vitruvius:** Aurum sub aquis: a poor place to keep gold, and a good reason to leave home. This is the real map *ES@Shipwreck_v2*, whole and unchanged in its commands. Its file does not name the author. I chose it because it answers your brief; I did not write it.

How I read your brief:

- **What lies everywhere at first:** `base_terrain GRASS3`
- **The towns:** `create_player_lands` with `terrain_type DIRT`, `land_percent 100` for all players together
- **Other land:** `create_land`, one block of it
- **The hills:** `create_elevation 7`
- **The woods:** `create_terrain JUNGLE`
- **Away from the towns**, on a medium map for four: 88 to 96 gold mines, 56 to 72 stone mines, 15 berry bushes, 5 relics

> *[Map of 19,088 characters, whole in the lesson itself.]*

I have read it, not played it.

---

### 17

> **They ask:** Dry dirt with large palm woods, and one open patch of different earth in the middle where the caravans used to meet. Hills that are worth holding, more gold than on Arabia, wolves, five relics. Land only as far as armies are concerned.

**Vitruvius:** Palms, dust and a meeting place. Caravans came here for trade; you come for something else. This is the real map *Woodland_v4*, whole and unchanged in its commands. Its file does not name the author. I chose it because it answers your brief; I did not write it.

How I read your brief:

- **What lies everywhere at first:** `base_terrain DIRT`
- **The towns:** `create_player_lands` with `terrain_type DIRT`, `land_percent 30` for all players together
- **Other land:** `create_land`, 5 blocks of it
- **The hills:** `create_elevation 7`
- **The woods:** `create_terrain PALM_DESERT`
- **Away from the towns**, on a medium map for four: 16 to 19 gold mines, 10 to 12 stone mines, 0 to 4 sheep or other herd animals, 0 to 10 deer or the like, 5 relics

> *[Map of 19,000 characters, whole in the lesson itself.]*

I have read it, not played it.

---

### 18

> **They ask:** El Dorado! The conquistadors were right for once. A desert in the heart of the map with an absurd amount of gold and stone in it, and all of us sitting around it, each thinking that he alone knows the way. Hills up to eight steps. Five relics among the treasure seekers.

**Vitruvius:** For once the rumour is true. This is the real map *WiC_El_Dorado_v4* by PleaseBeGentle_, whole and unchanged in its commands. I chose it because it answers your brief; I did not write it.

How I read your brief:

- **What lies everywhere at first:** `base_terrain GRASS3`
- **The towns:** `create_player_lands` with `terrain_type SHALLOW`, `land_percent 1` for all players together
- **Other land:** `create_land`, 2 blocks of it
- **The hills:** `create_elevation 8`
- **The woods:** `create_terrain BAMBOO`, `create_terrain PINE_FOREST`, `create_terrain SNOW_FOREST`
- **Away from the towns**, on a medium map for four: 84 to 112 gold mines, 84 to 112 stone mines, 5 relics

> *[Map of 17,579 characters, whole in the lesson itself.]*

I have read it, not played it.

---

### 19

> **They ask:** Open Arabia, but happy Arabia: everything at home twice as rich, so that nobody starves after a bad start. Grass and palm groves, high hills, wolves, no water to hide behind. It should still be a land of raids. Five relics.

**Vitruvius:** Arabia Felix, the Romans called it. They also failed to conquer it. This is the real map *CoT_DoubleArabia*, whole and unchanged in its commands. Its file does not name the author. I chose it because it answers your brief; I did not write it.

How I read your brief:

- **What lies everywhere at first:** `base_terrain DIRT`
- **The towns:** `create_player_lands` with `terrain_type DIRT`, `land_percent 25` for all players together
- **The hills:** `create_elevation 7`
- **The woods:** `create_terrain PALM_DESERT`, `create_terrain FOREST`
- **Away from the towns**, on a medium map for four: 6 to 9 gold mines, 6 to 8 stone mines, 5 relics

> *[Map of 17,625 characters, whole in the lesson itself.]*

I have read it, not played it.

---

### 20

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
> Open Arabia, but happy Arabia: everything at home twice as rich, so that nobody starves after a bad start. Grass and palm groves, high hills, wolves, no water to hide behind. It should still be a land of raids. Five relics.

**Vitruvius:** Theme: Arabia Felix
Players: in a circle
Lands: dirt everywhere; one dirt land of 25 percent for every player
Heights: 20 hills of up to 7 steps on dirt, more on larger maps
Forests: palm desert of 12 percent in 10 clumps on dirt, forest of 1 percent in 3 clumps on dirt
Ground: desert of 20 percent in 16 clumps on dirt, dirt 3 of 2 percent in 24 clumps on dirt, grass 3 of 2 percent in 30 clumps on dirt, water of 1 percent in 8 clumps on palm desert
Roads and fords: none; nothing is opened by the script
Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 10 to 12 tiles from the town
Near resources: 6 berries for each player, 10 to 12 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 2 groups of 2 sheep for each player, 14 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town
Far resources: 5 relics, 4 gold for each player, 3 groups of 3 gold, 4 stone in each of 2 groups
Wild things: 2 wolves for each player, 30 to 40 tiles from the town; 2 palm trees for each player, 4 to 5 tiles from the town; 3 palm trees for each player, 6 to 8 tiles from the town; 6 hawks, more on larger maps; 3 wolves, each apart, more on larger maps, 40 to 120 tiles from the town; 30 palm trees, more on larger maps, at least 8 tiles from the towns

---

### 21

> **They ask:** The lake country of North America: grass, pine forest and two large lakes that lie across from each other. An army has to walk around the water, a fisherman sits beside it. Hills, wolves, now and then deer. Nothing exotic, a good honest land map with some fish.

**Vitruvius:** Pines, lakes and a long way round. This is the real map *Ontario_v4*, whole and unchanged in its commands. Its file does not name the author. I chose it because it answers your brief; I did not write it.

How I read your brief:

- **What lies everywhere at first:** `base_terrain GRASS`
- **The towns:** `create_player_lands` with `terrain_type GRASS`, `land_percent 30` for all players together
- **Other land:** `create_land`, 4 blocks of it
- **The hills:** `create_elevation 7`
- **The woods:** `create_terrain PINE_FOREST`
- **Away from the towns**, on a medium map for four: 6 to 9 gold mines, 6 to 8 stone mines, 0 to 4 sheep or other herd animals, 0 to 10 deer or the like, 5 relics

> *[Map of 17,598 characters, whole in the lesson itself.]*

I have read it, not played it.

---

### 22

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
> The lake country of North America: grass, pine forest and two large lakes that lie across from each other. An army has to walk around the water, a fisherman sits beside it. Hills, wolves, now and then deer. Nothing exotic, a good honest land map with some fish.

**Vitruvius:** Theme: The country of lakes
Players: in a circle
Lands: grass everywhere; one grass land of 30 percent for each player; a water land of 10 percent; another a water land of 10 percent
Heights: 14 hills of up to 7 steps, more on larger maps
Forests: pine forest of 13 percent in 7 clumps
Ground: med water of 30 percent in 12 clumps on water, med water of 1 percent in 30 clumps on water, deep water of 20 percent in 8 clumps on med water, deep water of 1 percent in 30 clumps on med water, med water of 1 percent in 30 clumps on deep water
Roads and fords: none; nothing is opened by the script
Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
Near resources: 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 2 groups of 2 sheep for each player, 14 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 2 boars for each player, 16 to 22 tiles from the town
Far resources: 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 4 stone in each of 2 groups, at least 40 tiles from the towns; 5 relics, at least 25 tiles from the towns
Wild things: 2 wolves for each player, 30 to 40 tiles from the town; 3 pine trees for each player, 4 to 6 tiles from the town; 20 pine trees on grass, more on larger maps, at least 10 tiles from the towns; 6 hawks, more on larger maps; 25 shore fish, more on larger maps; 16 snapper, each apart on med water, more on larger maps

---

### 23

> **They ask:** Everybody in this country drinks from one water hole in the middle. Grass around it, pine woods, hills. I want it small enough that you can fight around it and big enough for some fish. Sooner or later every herd and every army comes there. Five relics, wolves.

**Vitruvius:** He who holds the well decides who drinks. This is the real map *Waterhole_v4*, whole and unchanged in its commands. Its file does not name the author. I chose it because it answers your brief; I did not write it.

How I read your brief:

- **What lies everywhere at first:** `base_terrain GRASS`
- **The towns:** `create_player_lands` with `terrain_type GRASS`, `land_percent 30` for all players together
- **Other land:** `create_land`, one block of it
- **The hills:** `create_elevation 7`
- **The woods:** `create_terrain PINE_FOREST`
- **Away from the towns**, on a medium map for four: 6 to 9 gold mines, 6 to 8 stone mines, 0 to 4 sheep or other herd animals, 0 to 10 deer or the like, 5 relics

> *[Map of 16,799 characters, whole in the lesson itself.]*

I have read it, not played it.

---

### 24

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
> Everybody in this country drinks from one water hole in the middle. Grass around it, pine woods, hills. I want it small enough that you can fight around it and big enough for some fish. Sooner or later every herd and every army comes there. Five relics, wolves.

**Vitruvius:** Theme: The only well
Players: in a circle
Lands: grass everywhere; one grass land of 30 percent for each player; a water land of 10 percent
Heights: 14 hills of up to 7 steps on grass, more on larger maps
Forests: pine forest of 14 percent in 10 clumps
Ground: med water of 30 percent in 15 clumps on water, med water of 1 percent in 30 clumps on water, deep water of 25 percent in 10 clumps on med water, deep water of 1 percent in 30 clumps on med water, med water of 1 percent in 30 clumps on deep water
Roads and fords: none; nothing is opened by the script
Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 10 to 12 tiles from the town
Near resources: 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 2 sheep in each of 2 groups for each player, 14 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 2 boars for each player, 16 to 22 tiles from the town
Far resources: 4 gold for each player, 25 to 35 tiles from the town; 3 gold in each of 3 groups, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns; 5 relics, at least 25 tiles from the towns
Wild things: 2 wolves for each player, 30 to 40 tiles from the town; 3 pine trees for each player, 4 to 6 tiles from the town; 20 pine trees on grass, more on larger maps, at least 10 tiles from the towns; 6 hawks, more on larger maps; 25 shore fish, more on larger maps; 16 snapper, each apart on med water, more on larger maps

---

### 25

> **They ask:** The coast of Ravenna before anyone drained it: flat wet land between salt water, patches of green ground, woods on them. Honorius hid there because no army could find a dry road. No hills at all. Berries beyond the towns as well, five relics and wolves.

**Vitruvius:** Honorius slept well behind such a marsh. Rome did not. This is the real map *Salt Marsh*, whole and unchanged in its commands. Its file does not name the author. I chose it because it answers your brief; I did not write it.

How I read your brief:

- **What lies everywhere at first:** `base_terrain WATER`
- **The towns:** `create_player_lands` with `terrain_type GRASS`, `land_percent 65` for all players together
- **Other land:** `create_land`, 3 blocks of it
- **The woods:** `create_terrain JUNGLE`, `create_terrain FOREST`
- **Away from the towns**, on a medium map for four: 6 to 9 gold mines, 6 to 8 stone mines, 12 berry bushes, 5 relics

> *[Map of 17,580 characters, whole in the lesson itself.]*

I have read it, not played it.

---

### 26

> **They ask:** A ring of land with sea outside and sea inside, like the harbour of Carthage, and one grass island in the very middle with a great deal of gold. We live on the ring, so each of us has two neighbours, and a fleet can appear on either side. Hills and pine woods. Five relics.

**Vitruvius:** Two neighbours, two seas and one rich island. Sleep lightly. This is the real map *Zero_v4*, whole and unchanged in its commands. Its file does not name the author. I chose it because it answers your brief; I did not write it.

How I read your brief:

- **What lies everywhere at first:** `base_terrain WATER`
- **The towns:** `create_player_lands` with `terrain_type GRASS`, `land_percent 100` for all players together
- **Other land:** `create_land`, one block of it
- **The hills:** `create_elevation 7`
- **The woods:** `create_terrain PINE_FOREST`
- **Away from the towns**, on a medium map for four: 23 to 26 gold mines, 11 to 13 stone mines, 0 to 4 sheep or other herd animals, 0 to 10 deer or the like, 5 relics

> *[Map of 17,510 characters, whole in the lesson itself.]*

I have read it, not played it.

---

### 27

> **They ask:** Alexander marched through the desert to the oasis of Siwa to ask the god who he was. Give me that: dirt as far as one can see, and in the middle one grove of palms with water inside it. High hills, wolves, and five relics for those who also have a question.

**Vitruvius:** Alexander asked his question here. Yours will probably be about wood. This is the real map *Oasis_v4*, whole and unchanged in its commands. Its file does not name the author. I chose it because it answers your brief; I did not write it.

How I read your brief:

- **What lies everywhere at first:** `base_terrain DIRT`
- **The towns:** `create_player_lands` with `terrain_type DIRT`, `land_percent 30` for all players together
- **Other land:** `create_land`, 2 blocks of it
- **The hills:** `create_elevation 7`
- **The woods:** `create_terrain PALM_DESERT`
- **Away from the towns**, on a medium map for four: 6 to 9 gold mines, 6 to 8 stone mines, 0 to 4 sheep or other herd animals, 0 to 10 deer or the like, 5 relics

> *[Map of 17,332 characters, whole in the lesson itself.]*

I have read it, not played it.

---

### 28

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
> Alexander marched through the desert to the oasis of Siwa to ask the god who he was. Give me that: dirt as far as one can see, and in the middle one grove of palms with water inside it. High hills, wolves, and five relics for those who also have a question.

**Vitruvius:** Theme: The oasis of Siwa
Players: in a circle
Lands: dirt everywhere; one dirt land of 30 percent for each player; a water land of 10 percent; a palm desert land of 30 percent
Heights: 14 hills of up to 7 steps, more on larger maps; another 14 hills of up to 7 steps, more on larger maps
Forests: palm desert of 9 percent in 11 clumps on dirt
Ground: desert of 7 percent in 12 clumps on dirt, dirt 3 of 1 percent in 12 clumps on dirt, med water of 20 percent in 15 clumps on water, med water of 1 percent in 30 clumps on water, deep water of 20 percent in 8 clumps on med water
Roads and fords: none; nothing is opened by the script
Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 10 to 12 tiles from the town
Near resources: 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 2 sheep in each of 2 groups for each player, 14 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 2 boars for each player, 16 to 22 tiles from the town
Far resources: 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 4 stone in each of 2 groups, at least 40 tiles from the towns; 5 relics, at least 25 tiles from the towns
Wild things: 2 wolves for each player, 30 to 40 tiles from the town; 3 palm trees for each player, 4 to 6 tiles from the town; 20 palm trees on dirt, more on larger maps, at least 10 tiles from the towns; 6 hawks, more on larger maps; 25 shore fish, more on larger maps; 16 snapper, each apart on med water, more on larger maps

---

### 29

> **They ask:** Lawrence country. Nothing but dirt, palms and high ground, and perhaps a small pond by chance. Open on every side, so that horsemen win. Six to nine gold mines in the field, a little less stone, five relics, wolves at night.

**Vitruvius:** Nothing to hide behind but your own horsemen. This is the real map *DesertArabia_v4*, whole and unchanged in its commands. Its file does not name the author. I chose it because it answers your brief; I did not write it.

How I read your brief:

- **What lies everywhere at first:** `base_terrain DIRT`
- **The towns:** `create_player_lands` with `terrain_type DIRT`, `land_percent 60` for all players together
- **The hills:** `create_elevation 7`
- **The woods:** `create_terrain PALM_DESERT`
- **Away from the towns**, on a medium map for four: 6 to 9 gold mines, 6 to 8 stone mines, 0 to 4 sheep or other herd animals, 0 to 10 deer or the like, 5 relics

> *[Map of 16,953 characters, whole in the lesson itself.]*

I have read it, not played it.

---

### 30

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
> Lawrence country. Nothing but dirt, palms and high ground, and perhaps a small pond by chance. Open on every side, so that horsemen win. Six to nine gold mines in the field, a little less stone, five relics, wolves at night.

**Vitruvius:** Theme: The empty quarter
Players: in a circle
Lands: dirt everywhere; one dirt land of 60 percent for every player
Heights: 25 hills of up to 7 steps on dirt, more on larger maps
Forests: palm desert of 14 percent in 11 clumps on dirt
Ground: desert of 20 percent in 16 clumps on dirt, dirt 3 of 2 percent in 24 clumps on dirt, grass 3 of 2 percent in 30 clumps on dirt, water of 2 percent in 16 clumps on palm desert, med water of 20 percent in 15 clumps on water
Roads and fords: none; nothing is opened by the script
Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 10 to 12 tiles from the town
Near resources: 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 2 groups of 2 sheep for each player, 14 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 2 boars for each player, 16 to 22 tiles from the town
Far resources: 4 gold for each player, 25 to 35 tiles from the town; 3 gold in each of 3 groups, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns; 5 relics, at least 25 tiles from the towns
Wild things: 2 wolves for each player; 3 palm trees for each player; 20 palm trees on dirt, more on larger maps; 6 hawks, more on larger maps; 25 shore fish, more on larger maps; 16 snapper, each apart on med water, more on larger maps

---

### 31

> **They ask:** The voyage of Aeneas. We begin on small islands with little to eat, and there is one great green land across the water that has all of it: gold, stone, berries, flocks, boars. We have to sail there and found the new city before the others do. Hills on the promised land, wolves too. Five relics.

**Vitruvius:** Arms and the man, and a transport ship. Italy is waiting. This is the real map *Migration*, whole and unchanged in its commands. Its file does not name the author. I chose it because it answers your brief; I did not write it.

How I read your brief:

- **What lies everywhere at first:** `base_terrain WATER`
- **The towns:** `create_player_lands` with `terrain_type DIRT`, `land_percent 15` for all players together
- **Other land:** `create_land`, one block of it
- **The hills:** `create_elevation 7`
- **The woods:** `create_terrain PALM_DESERT`, `create_terrain PINE_FOREST`, `create_terrain FOREST`
- **Away from the towns**, on a medium map for four: 24 gold mines, 24 stone mines, 20 berry bushes, 16 sheep or other herd animals, 2 boars or the like, 5 relics

> *[Map of 16,785 characters, whole in the lesson itself.]*

I have read it, not played it.

---

### 32

> **They ask:** A swamp where the dead of an old battle are said to walk. One broad shallow marsh in the middle that men can wade through, bamboo around it, flat grass beyond. Sheep that strayed from some lost village, wolves that did not stray at all, and five relics.

**Vitruvius:** The dead are quiet. It is the wolves you should mind. This is the real map *Ghostswamp_v4*, whole and unchanged in its commands. Its file does not name the author. I chose it because it answers your brief; I did not write it.

How I read your brief:

- **What lies everywhere at first:** `base_terrain GRASS`
- **The towns:** `create_player_lands` with `terrain_type GRASS`, `land_percent 20` for all players together
- **Other land:** `create_land`, one block of it
- **The woods:** `create_terrain BAMBOO`
- **Away from the towns**, on a medium map for four: 6 to 9 gold mines, 6 to 8 stone mines, 4 to 8 sheep or other herd animals, 0 to 10 deer or the like, 5 relics

> *[Map of 16,545 characters, whole in the lesson itself.]*

I have read it, not played it.

---

### 33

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
> A swamp where the dead of an old battle are said to walk. One broad shallow marsh in the middle that men can wade through, bamboo around it, flat grass beyond. Sheep that strayed from some lost village, wolves that did not stray at all, and five relics.

**Vitruvius:** Theme: The swamp of the dead
Players: in a circle
Lands: grass everywhere; one grass land of 20 percent for each player; a shallow land of 60 percent
Heights: no hills; the ground is flat
Forests: bamboo of 14 percent in 10 clumps
Ground: med water of 20 percent in 12 clumps on water, med water of 1 percent in 30 clumps on water, deep water of 25 percent in 10 clumps on med water, deep water of 1 percent in 30 clumps on med water, med water of 1 percent in 30 clumps on deep water
Roads and fords: none; nothing is opened by the script
Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 10 to 12 tiles from the town
Near resources: 7 gold for each player, 5 stone for each player, 6 berries for each player, 2 groups of 2 sheep for each player, 4 deer for each player, 2 boars for each player
Far resources: 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns; 5 relics, at least 25 tiles from the towns
Wild things: 2 wolves for each player; 3 bamboo trees for each player; 20 bamboo trees on grass, more on larger maps; 6 hawks, more on larger maps; 25 shore fish, more on larger maps; 16 snapper, each apart on med water, more on larger maps

---

### 34

> **They ask:** I would like to begin as a castellan and not as a shepherd: every player already has a fortress when the game starts. Water here and there, forest and palm groves, moderate hills, nine gold mines out in the country and five relics. And wolves before the gates.

**Vitruvius:** You begin with the castle. The family quarrel you must supply yourself. This is the real map *Fortress*, whole and unchanged in its commands. Its file does not name the author. I chose it because it answers your brief; I did not write it.

How I read your brief:

- **What lies everywhere at first:** `base_terrain WATER`
- **The towns:** `create_player_lands` with `terrain_type DIRT`, `land_percent 85` for all players together
- **The hills:** `create_elevation 5`
- **The woods:** `create_terrain PALM_DESERT`, `create_terrain SNOW_FOREST`, `create_terrain FOREST`
- **Away from the towns**, on a medium map for four: 9 gold mines, 6 to 8 stone mines, 5 relics

> *[Map of 16,015 characters, whole in the lesson itself.]*

I have read it, not played it.

---

[Next page](brief_v1_02.md)
