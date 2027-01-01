# For the next class: a place or a battle in plain words, and the plan or the map for it, page 2 of 6

### 35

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
> I would like to begin as a castellan and not as a shepherd: every player already has a fortress when the game starts. Water here and there, forest and palm groves, moderate hills, nine gold mines out in the country and five relics. And wolves before the gates.

**Vitruvius:** Theme: The castle from the first hour
Players: in a circle
Lands: water everywhere; one dirt land of 85 percent for each player
Heights: 5 hills of up to 5 steps on dirt, more on larger maps; 10 hills of up to 3 steps on dirt, more on larger maps
Forests: palm desert of 9 percent in 10 clumps on dirt, forest of 1 percent in 3 clumps on grass
Ground: med water of 40 percent in 10 clumps on water, med water of 1 percent in 30 clumps on water, deep water of 20 percent in 8 clumps on med water, deep water of 1 percent in 30 clumps on med water, med water of 1 percent in 30 clumps on deep water
Roads and fords: none; nothing is opened by the script
Town: one Town Center, the usual villagers, one scout
Near resources: 6 berries for each player, 7 gold for each player, 5 stone for each player, 2 boars for each player
Far resources: 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 gold in each of 3 groups, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
Wild things: 1 barracks for each player; 3 palm trees for each player; 30 palm trees, more on larger maps; 2 wolves for each player; 6 hawks, more on larger maps; 5 dorado, more on larger maps

---

### 36

> **They ask:** A plain in Arabia in the dry season. No ponds, no fish, no fleets, no walls by nature. Forests with room between them, a few palms, hills that decide battles. I want the classic tournament feeling: six to nine gold mines in the field, six to eight of stone, five relics, wolves.

**Vitruvius:** The classic duelling ground, and drier than the wine of Falernum. This is the real map *WiC_Dry_Arabia*, whole and unchanged in its commands. Its file does not name the author. I chose it because it answers your brief; I did not write it.

How I read your brief:

- **What lies everywhere at first:** `base_terrain DIRT`
- **The towns:** `create_player_lands` with `terrain_type DIRT`, `land_percent 25` for all players together
- **The hills:** `create_elevation 7`
- **The woods:** `create_terrain PALM_DESERT`, `create_terrain FOREST`
- **Away from the towns**, on a medium map for four: 6 to 9 gold mines, 6 to 8 stone mines, 5 relics

> *[Map of 15,934 characters, whole in the lesson itself.]*

I have read it, not played it.

---

### 37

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
> A plain in Arabia in the dry season. No ponds, no fish, no fleets, no walls by nature. Forests with room between them, a few palms, hills that decide battles. I want the classic tournament feeling: six to nine gold mines in the field, six to eight of stone, five relics, wolves.

**Vitruvius:** Theme: The dry plain
Players: in a circle
Lands: dirt everywhere; one dirt land of 25 percent for every player
Heights: 20 hills of up to 7 steps, more on larger maps
Forests: palm desert of 12 percent in 10 clumps on dirt, forest of 1 percent in 3 clumps on dirt
Ground: desert of 10 percent in 16 clumps on dirt, dirt 3 of 2 percent in 24 clumps on dirt, grass 3 of 2 percent in 30 clumps on dirt
Roads and fords: none; nothing is opened by the script
Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 10 to 12 tiles from the town
Near resources: 6 berries for each player, 10 to 12 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 2 sheep in each of 2 groups for each player, 14 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town
Far resources: 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 4 stone in each of 2 groups, at least 40 tiles from the towns
Wild things: 2 wolves for each player, 30 to 40 tiles from the town; 2 palm trees for each player, 4 to 5 tiles from the town; 3 palm trees for each player, 6 to 8 tiles from the town; 6 hawks, more on larger maps; 2 wolves in each of 3 groups, more on larger maps, 40 to 120 tiles from the town; 30 palm trees, more on larger maps, at least 8 tiles from the towns

---

### 38

> **They ask:** On the shield of Achilles, Ocean runs around the rim of the whole world. Make me that: one round world with Ocean around it. Flat land, pine woods, towns in a circle, a little gold and stone between them, deer with some luck, five relics.

**Vitruvius:** Vulcan took one night for the original. This has more sheep. This is the real map *Disc_v4*, whole and unchanged in its commands. Its file does not name the author. I chose it because it answers your brief; I did not write it.

How I read your brief:

- **What lies everywhere at first:** `base_terrain WATER`
- **The towns:** `create_player_lands` with `terrain_type GRASS`, `land_percent 100` for all players together
- **The woods:** `create_terrain PINE_FOREST`
- **Away from the towns**, on a medium map for four: 6 to 9 gold mines, 6 to 8 stone mines, 0 to 4 sheep or other herd animals, 0 to 10 deer or the like, 5 relics

> *[Map of 15,981 characters, whole in the lesson itself.]*

I have read it, not played it.

---

### 39

> **They ask:** Pirates! We all live on one green land by the sea, and off its coast there are treasure islands. Thirteen gold mines and a little stone are all there is beyond the towns. So one has to sail, land, dig and defend the diggers. Flat land, forest, five relics.

**Vitruvius:** X marks the spot, and so does the smoke of someone else’s town. This is the real map *TreasureIslands_v4*, whole and unchanged in its commands. Its file does not name the author. I chose it because it answers your brief; I did not write it.

How I read your brief:

- **What lies everywhere at first:** `base_terrain WATER`
- **The towns:** `create_player_lands` with `terrain_type GRASS`, `land_percent 100` for all players together
- **Other land:** `create_land`, 12 blocks of it
- **The woods:** `create_terrain FOREST`
- **Away from the towns**, on a medium map for four: 13 gold mines, 4 stone mines, 5 relics

> *[Map of 15,899 characters, whole in the lesson itself.]*

I have read it, not played it.

---

### 40

> **They ask:** Caesar writes of the Hercynian forest that a man could walk in it for sixty days and not reach its end. That is my map. Grass where we live and trees everywhere else, narrow ways between, a few ponds. Flat. It may take an hour before the armies meet, and that is fine.

**Vitruvius:** Sixty days on foot, says Caesar. Less for a siege onager. This is the real map *Blackforest_v4*, whole and unchanged in its commands. Its file does not name the author. I chose it because it answers your brief; I did not write it.

How I read your brief:

- **What lies everywhere at first:** `base_terrain GRASS`
- **The towns:** `create_player_lands` with `terrain_type GRASS`, `land_percent 30` for all players together
- **The woods:** `create_terrain FOREST`
- **Away from the towns**, on a medium map for four: 6 to 9 gold mines, 6 to 8 stone mines, 0 to 4 sheep or other herd animals, 0 to 10 deer or the like, 5 relics

> *[Map of 15,861 characters, whole in the lesson itself.]*

I have read it, not played it.

---

### 41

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
> Caesar writes of the Hercynian forest that a man could walk in it for sixty days and not reach its end. That is my map. Grass where we live and trees everywhere else, narrow ways between, a few ponds. Flat. It may take an hour before the armies meet, and that is fine.

**Vitruvius:** Theme: The Hercynian forest
Players: in a circle
Lands: grass everywhere; one grass land of 30 percent for every player
Heights: no hills; the ground is flat
Forests: forest of 35 percent in 35 clumps
Ground: med water of 1 percent in 30 clumps on water, deep water of 20 percent in 8 clumps on med water, deep water of 1 percent in 30 clumps on med water, med water of 1 percent in 30 clumps on deep water, grass 3 of 6 percent in 8 clumps
Roads and fords: none; nothing is opened by the script
Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 10 to 12 tiles from the town
Near resources: 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 2 groups of 2 sheep for each player, 14 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 2 boars for each player, 16 to 22 tiles from the town
Far resources: 4 gold for each player, 25 to 35 tiles from the town; 3 gold in each of 3 groups, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns; 5 relics, at least 25 tiles from the towns
Wild things: 2 wolves for each player, 30 to 40 tiles from the town; 3 oak trees for each player, 4 to 6 tiles from the town; 20 oak trees on grass, more on larger maps, at least 10 tiles from the towns; 6 hawks, more on larger maps; 25 shore fish, more on larger maps; 16 snapper, each apart on med water, more on larger maps

---

### 42

> **They ask:** Turn it round: not woods on the grass, but grass in the woods. Forest covers everything, and each of us has cut a clearing for himself. No hills. Whoever wants to meet his neighbour must find the way or cut it. Some gold, some stone, five relics, wolves among the trees.

**Vitruvius:** The forest was here first and it has a long memory. This is the real map *Clearing_v4*, whole and unchanged in its commands. Its file does not name the author. I chose it because it answers your brief; I did not write it.

How I read your brief:

- **What lies everywhere at first:** `base_terrain FOREST`
- **The towns:** `create_player_lands` with `terrain_type GRASS`, `land_percent 65` for all players together
- **The woods:** `create_terrain FOREST`
- **Away from the towns**, on a medium map for four: 6 to 9 gold mines, 6 to 8 stone mines, 0 to 4 sheep or other herd animals, 0 to 10 deer or the like, 5 relics

> *[Map of 15,831 characters, whole in the lesson itself.]*

I have read it, not played it.

---

### 43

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
> Turn it round: not woods on the grass, but grass in the woods. Forest covers everything, and each of us has cut a clearing for himself. No hills. Whoever wants to meet his neighbour must find the way or cut it. Some gold, some stone, five relics, wolves among the trees.

**Vitruvius:** Theme: Clearings
Players: in a circle
Lands: forest everywhere; one grass land of 65 percent for every player
Heights: no hills; the ground is flat
Forests: forest of 9 percent in 11 clumps
Ground: med water of 1 percent in 30 clumps on water, deep water of 20 percent in 10 clumps on med water, deep water of 1 percent in 30 clumps on med water, med water of 1 percent in 30 clumps on deep water, grass 3 of 6 percent in 8 clumps
Roads and fords: none; nothing is opened by the script
Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 10 to 12 tiles from the town
Near resources: 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 2 sheep in each of 2 groups for each player, 14 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 2 boars for each player, 16 to 22 tiles from the town
Far resources: 4 gold for each player, 3 gold in each of 3 groups, 2 groups of 4 stone, 5 relics
Wild things: 2 wolves for each player, 30 to 40 tiles from the town; 3 oak trees for each player, 4 to 6 tiles from the town; 20 oak trees on grass, more on larger maps, at least 10 tiles from the towns; 6 hawks, more on larger maps; 25 shore fish, more on larger maps; 16 snapper, each apart on med water, more on larger maps

---

### 44

> **They ask:** The Teutoburg forest in the year nine. Dense woods, narrow passages, ponds, no open field where a legion could form its lines. Varus is marching and does not suspect anything. The map has to be fair all the same, for we will play it in teams. Five relics and wolves.

**Vitruvius:** Quintili Vare, legiones redde! Perhaps your team does better. This is the real map *EGC_Black_Forest*, whole and unchanged in its commands. Its file does not name the author. I chose it because it answers your brief; I did not write it.

How I read your brief:

- **What lies everywhere at first:** `base_terrain GRASS`
- **The towns:** `create_player_lands` with `terrain_type GRASS`, `land_percent 30` for all players together
- **The woods:** `create_terrain FOREST`
- **Away from the towns**, on a medium map for four: 6 to 9 gold mines, 6 to 8 stone mines, 5 relics

> *[Map of 14,039 characters, whole in the lesson itself.]*

I have read it, not played it.

---

### 45

> **They ask:** One continent with sea around it, quite flat, so that no one can say he lost because of a hill. Rivers with fords are welcome. Exactly six gold mines and six of stone outside the towns, four sheep for the quickest scout, five relics, wolves.

**Vitruvius:** Flat as a table, and the table is laid for everybody. This is the real map *Continent_v4*, whole and unchanged in its commands. Its file does not name the author. I chose it because it answers your brief; I did not write it.

How I read your brief:

- **What lies everywhere at first:** `base_terrain WATER`
- **The towns:** `create_player_lands` with `terrain_type GRASS`, `land_percent 30` for all players together
- **Other land:** `create_land`, one block of it
- **The woods:** `create_terrain FOREST`
- **The ways:** `create_connect_all_lands`
- **Away from the towns**, on a medium map for four: 6 gold mines, 6 stone mines, 4 sheep or other herd animals, 5 relics

> *[Map of 13,246 characters, whole in the lesson itself.]*

I have read it, not played it.

---

### 46

> **They ask:** Plan a random map for Age of Empires II: Definitive Edition. Write no script yet. Give exactly these lines, each saying in plain words what stands there and how much of it. This is a plan for another map, to show the form:
>
> Theme: Two countries divided by a river, with a few fords
> Players: grouped by team, one team on each bank
> Lands: grass everywhere; one land of 45 percent for each player; a ford of shallows as land 11 in the middle
> Heights: six gentle hills that look down on the river, of up to 3 steps
> Forests: woods of 10 percent in 10 clumps on both banks, then small groves by the water
> Ground: patches of dirt where armies have marched, and shallows
> Roads and fords: a road from every town to the others, with shallows where it meets the river
> Town: one Town Center, villagers, a scout and 4 sheep
> Near resources: 6 berries, 7 gold, 5 stone, 2 boars and 3 deer
> Far resources: a rich mine of 10 gold at the ford on land 11, two gold mines for each player on the banks, and 5 relics
> Wild things: fish in the river, a few wolves, hawks and reeds
>
> Now the plan for this wish. Choose everything anew, so that it fits:
> One continent with sea around it, quite flat, so that no one can say he lost because of a hill. Rivers with fords are welcome. Exactly six gold mines and six of stone outside the towns, four sheep for the quickest scout, five relics, wolves.

**Vitruvius:** Theme: The flat continent
Players: in a circle
Lands: water everywhere; one grass land of 30 percent for each player
Heights: no hills; the ground is flat
Forests: forest of 6 percent in 9 clumps on grass, forest of 2 percent in 3 clumps on grass 2
Ground: med water of 20 percent in 12 clumps on water, med water of 1 percent in 30 clumps on water, deep water of 20 percent in 10 clumps on med water, deep water of 1 percent in 30 clumps on med water, med water of 1 percent in 30 clumps on deep water
Roads and fords: a way that joins all lands; on it water becomes shallow, med water becomes shallow, deep water becomes shallow
Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
Near resources: 7 gold for each player, 5 gold for each player, 5 stone for each player, 6 berries for each player, 2 groups of 2 sheep for each player, 4 deer for each player
Far resources: 4 gold for each player; 3 gold on land 30 on grass 2, more on larger maps; 3 stone on land 30 on grass 2, more on larger maps; 5 relics
Wild things: 5 oak trees, each apart on land 30 on grass 2, more on larger maps; 2 wolves for each player; 3 oak trees for each player; 20 oak trees on grass, more on larger maps; 6 hawks, more on larger maps; 25 shore fish, more on larger maps

---

### 47

> **They ask:** Xerxes cut a canal through Athos because he could. I imagine a land made in that spirit: a flat artificial island in the sea, green, neat, with shallow crossings between its parts, and the engineers left a great deal of gold in the middle. Deer and a few sheep for the scouts. Five relics.

**Vitruvius:** Nature had no hand in this, and it shows in the accounts: much gold. This is the real map *Artificial_v4*, whole and unchanged in its commands. Its file does not name the author. I chose it because it answers your brief; I did not write it.

How I read your brief:

- **What lies everywhere at first:** `base_terrain WATER`
- **The towns:** `create_player_lands` with `terrain_type GRASS`, `land_percent 18` for all players together
- **Other land:** `create_land`, one block of it
- **The woods:** `create_terrain FOREST`
- **The ways:** `create_connect_all_lands`
- **Away from the towns**, on a medium map for four: 47 gold mines, 14 stone mines, 4 sheep or other herd animals, 8 deer or the like, 5 relics

> *[Map of 13,092 characters, whole in the lesson itself.]*

I have read it, not played it.

---

### 48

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
> Xerxes cut a canal through Athos because he could. I imagine a land made in that spirit: a flat artificial island in the sea, green, neat, with shallow crossings between its parts, and the engineers left a great deal of gold in the middle. Deer and a few sheep for the scouts. Five relics.

**Vitruvius:** Theme: The island that engineers made
Players: in a circle
Lands: water everywhere; one grass land of 18 percent for each player
Heights: no hills; the ground is flat
Forests: forest of 4 percent in 6 clumps on grass, forest of 11 percent in 8 clumps on grass 2
Ground: med water of 30 percent in 12 clumps on water, med water of 1 percent in 30 clumps on water, deep water of 20 percent in 8 clumps on med water, deep water of 1 percent in 30 clumps on med water, med water of 1 percent in 30 clumps on deep water
Roads and fords: a way that joins all lands; on it water becomes shallow, med water becomes shallow, deep water becomes shallow
Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 10 to 12 tiles from the town
Near resources: 7 gold for each player, 8 to 12 tiles from the town; 5 stone for each player, 10 to 14 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 2 groups of 2 sheep for each player, 14 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 2 boars for each player, 16 to 22 tiles from the town
Far resources: 3 groups of 4 gold on land 230 on grass 2, more on larger maps; 4 stone on land 230 on grass 2, more on larger maps; 2 groups of 3 gold on land 230 on grass 2, more on larger maps; 3 stone on land 230 on grass 2, more on larger maps; 5 relics, at least 25 tiles from the towns
Wild things: 5 oak trees, each apart on land 230 on grass 2, more on larger maps; 1 wolf on land 230 on grass 2, more on larger maps; 2 wolves for each player, 30 to 40 tiles from the town; 3 oak trees for each player, 4 to 6 tiles from the town; 20 oak trees on grass, more on larger maps, at least 10 tiles from the towns; 6 hawks, more on larger maps

---

### 49

> **They ask:** There was a lake in the middle once. It dried up and left green ground with gold in it, while the sea still stands around the outside. Jungle grows where it likes, shallows join some of the lands, and everything is flat. Five relics. Wolves found the place before us.

**Vitruvius:** The fish are gone. The gold, happily, could not swim. This is the real map *Vanishedlake_v4*, whole and unchanged in its commands. Its file does not name the author. I chose it because it answers your brief; I did not write it.

How I read your brief:

- **What lies everywhere at first:** `base_terrain WATER`
- **The towns:** `create_player_lands` with `terrain_type GRASS`, `land_percent 100` for all players together
- **Other land:** `create_land`, one block of it
- **The woods:** `create_terrain JUNGLE`
- **The ways:** `create_connect_teams_lands`
- **Away from the towns**, on a medium map for four: 15 gold mines, 6 stone mines, 5 relics

> *[Map of 12,843 characters, whole in the lesson itself.]*

I have read it, not played it.

---

### 50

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
> There was a lake in the middle once. It dried up and left green ground with gold in it, while the sea still stands around the outside. Jungle grows where it likes, shallows join some of the lands, and everything is flat. Five relics. Wolves found the place before us.

**Vitruvius:** Theme: The lake that vanished
Players: in a circle
Lands: water everywhere; a grass 2 land of 30 percent as land 190
Heights: no hills; the ground is flat
Forests: jungle of 10 percent in 9 clumps on grass, jungle of 2 percent in 3 clumps on grass 2
Ground: med water of 20 percent in 15 clumps on water, med water of 1 percent in 30 clumps on water, deep water of 25 percent in 10 clumps on med water, deep water of 1 percent in 30 clumps on med water, med water of 1 percent in 30 clumps on deep water
Roads and fords: a way that joins the members of each team; on it water becomes shallow, med water becomes shallow, deep water becomes shallow
Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 10 to 12 tiles from the town
Near resources: 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 2 sheep in each of 2 groups for each player, 14 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 2 boars for each player, 16 to 22 tiles from the town
Far resources: 4 gold for each player, 25 to 35 tiles from the town; 3 stone on land 190 on grass 2, more on larger maps; 3 gold in each of 2 groups on land 190 on grass 2, more on larger maps; 5 relics, at least 25 tiles from the towns
Wild things: 5 jungle trees, each apart on land 190 on grass 2, more on larger maps; 2 wolves for each player, 30 to 40 tiles from the town; 3 jungle trees for each player, 4 to 6 tiles from the town; 20 jungle trees on grass, more on larger maps, at least 10 tiles from the towns; 6 hawks, more on larger maps; 25 shore fish, more on larger maps

---

### 51

> **They ask:** Lake Trasimene, where Hannibal caught the legions between the hills and the water. One great lake in the middle, towns around it, pine woods, high hills above the shore. The way along the water should be passable with shallows, so that one can be caught there. Wolves. Five relics.

**Vitruvius:** Flaminius did not send out scouts. Learn from him. This is the real map *Greatlake_v4*, whole and unchanged in its commands. Its file does not name the author. I chose it because it answers your brief; I did not write it.

How I read your brief:

- **What lies everywhere at first:** `base_terrain WATER`
- **The towns:** `create_player_lands` with `terrain_type GRASS`, `land_percent 100` for all players together
- **Other land:** `create_land`, one block of it
- **The hills:** `create_elevation 7`
- **The woods:** `create_terrain PINE_FOREST`
- **The ways:** `create_connect_all_players_land`
- **Away from the towns**, on a medium map for four: 5 relics

> *[Map of 12,779 characters, whole in the lesson itself.]*

I have read it, not played it.

---

### 52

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
> Lake Trasimene, where Hannibal caught the legions between the hills and the water. One great lake in the middle, towns around it, pine woods, high hills above the shore. The way along the water should be passable with shallows, so that one can be caught there. Wolves. Five relics.

**Vitruvius:** Theme: Lake Trasimene
Players: in a circle
Lands: water everywhere; a water land of 30 percent
Heights: 14 hills of up to 7 steps on grass, more on larger maps
Forests: pine forest of 10 percent in 9 clumps
Ground: med water of 30 percent in 12 clumps on water, med water of 1 percent in 30 clumps on water, deep water of 25 percent in 8 clumps on med water, deep water of 1 percent in 30 clumps on med water, med water of 1 percent in 30 clumps on deep water
Roads and fords: a way that joins all players; on it water becomes shallow, med water becomes shallow, deep water becomes shallow
Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
Near resources: 7 gold for each player, 5 stone for each player, 6 berries for each player, 2 groups of 2 sheep for each player, 4 deer for each player, 2 boars for each player
Far resources: 4 gold for each player, 25 to 35 tiles from the town; 5 relics, at least 25 tiles from the towns
Wild things: 2 wolves for each player, 30 to 40 tiles from the town; 3 pine trees for each player, 4 to 6 tiles from the town; 20 pine trees on grass, more on larger maps, at least 10 tiles from the towns; 6 hawks, more on larger maps; 25 shore fish, more on larger maps; 16 snapper, each apart on med water, more on larger maps

---

### 53

> **They ask:** After the flood of Deucalion only some rafts of land are left. Everyone sits on a small one, close to his neighbours, with water in between that can be waded in places, and a strip of shore at two edges of the map. There is almost no room to build, so every tile counts. Twenty gold and twenty stone mines are all that the gods left. Five relics.

**Vitruvius:** Deucalion threw stones behind him and got people. You will have to train yours. This is the real map *WSVG_Raft*, whole and unchanged in its commands. Its file does not name the author. I chose it because it answers your brief; I did not write it.

How I read your brief:

- **What lies everywhere at first:** `base_terrain WATER`
- **The towns:** `create_player_lands` with `terrain_type GRASS`, `land_percent 90` for all players together
- **Other land:** `create_land`, 3 blocks of it
- **The woods:** `create_terrain FOREST`
- **The ways:** `create_connect_all_players_land`
- **Away from the towns**, on a medium map for four: 20 gold mines, 20 stone mines, 5 relics

> *[Map of 12,426 characters, whole in the lesson itself.]*

I have read it, not played it.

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
> After the flood of Deucalion only some rafts of land are left. Everyone sits on a small one, close to his neighbours, with water in between that can be waded in places, and a strip of shore at two edges of the map. There is almost no room to build, so every tile counts. Twenty gold and twenty stone mines are all that the gods left. Five relics.

**Vitruvius:** Theme: Rafts on the flood
Players: in a circle
Lands: water everywhere; one grass land of 90 percent for every player; a grass 3 land of 25 percent; another a grass 3 land of 25 percent; a water land of 3 percent
Heights: no hills; the ground is flat
Forests: forest of 7 percent in 14 clumps, forest of 20 percent in 1 clump on grass 3
Ground: med water of 8 percent in 7 clumps on water
Roads and fords: a way that joins all players; on it water becomes shallow
Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
Near resources: 2 sheep for each player, 4 deer for each player, 1 boar for each player, 7 gold for each player, 5 stone for each player, 6 berries for each player
Far resources: 4 gold for each player, 5 relics
Wild things: 6 dorado, more on larger maps; 6 tuna, more on larger maps; 6 snapper, more on larger maps; 4 marlin 2, more on larger maps; 25 shore fish, more on larger maps; 2 oak trees for each player, 4 to 5 tiles from the town

---

### 55

> **They ask:** The labyrinth of Minos, but made of sand and trees. Beach everywhere, woods in place of stones, winding ways between them, grass where the towns stand and a pool in the middle instead of the Minotaur. No hills, so that one really loses one's way. Five relics.

**Vitruvius:** Bring thread. Ariadne is not included. This is the real map *WSVG_Sand_Maze*, whole and unchanged in its commands. Its file does not name the author. I chose it because it answers your brief; I did not write it.

How I read your brief:

- **What lies everywhere at first:** `base_terrain BEACH`
- **The towns:** `create_player_lands` with `terrain_type GRASS`, `land_percent 100` for all players together
- **Other land:** `create_land`, one block of it
- **The woods:** `create_terrain PINE_FOREST`, `create_terrain FOREST`
- **Away from the towns**, on a medium map for four: 6 to 9 gold mines, 6 to 8 stone mines, 5 relics

> *[Map of 11,556 characters, whole in the lesson itself.]*

I have read it, not played it.

---

### 56

> **They ask:** One land for all, before the gods broke it into continents. Sea at the edges, woods and high hills inside, and all players on the same mass of ground. Leave the open country poor: whatever gold there is should belong to the towns, with five relics as the only prize outside. And wolves.

**Vitruvius:** All the world in one piece. Do not expect it to stay so. This is the real map *Landmass_v4*, whole and unchanged in its commands. Its file does not name the author. I chose it because it answers your brief; I did not write it.

How I read your brief:

- **What lies everywhere at first:** `base_terrain WATER`
- **The towns:** `create_player_lands` with `terrain_type GRASS`, `land_percent 40` for all players together
- **The hills:** `create_elevation 7`
- **The woods:** `create_terrain FOREST`
- **Away from the towns**, on a medium map for four: 5 relics

> *[Map of 11,065 characters, whole in the lesson itself.]*

I have read it, not played it.

---

### 57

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
> One land for all, before the gods broke it into continents. Sea at the edges, woods and high hills inside, and all players on the same mass of ground. Leave the open country poor: whatever gold there is should belong to the towns, with five relics as the only prize outside. And wolves.

**Vitruvius:** Theme: Pangaea
Players: in a circle
Lands: water everywhere; one grass land of 40 percent for each player
Heights: 14 hills of up to 7 steps on grass, more on larger maps
Forests: forest of 8 percent in 8 clumps
Ground: med water of 30 percent in 12 clumps on water, med water of 1 percent in 30 clumps on water, deep water of 25 percent in 10 clumps on med water, deep water of 1 percent in 30 clumps on med water, med water of 1 percent in 30 clumps on deep water
Roads and fords: none; nothing is opened by the script
Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
Near resources: 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 2 sheep in each of 2 groups for each player, 14 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 2 boars for each player, 16 to 22 tiles from the town
Far resources: 4 gold for each player, 25 to 35 tiles from the town; 5 relics, at least 25 tiles from the towns
Wild things: 2 wolves for each player, 30 to 40 tiles from the town; 3 oak trees for each player, 4 to 6 tiles from the town; 20 oak trees on grass, more on larger maps, at least 10 tiles from the towns; 6 hawks, more on larger maps; 25 shore fish, more on larger maps; 16 snapper, each apart on med water, more on larger maps

---

### 58

> **They ask:** Gaugamela: Darius had the plain levelled for his chariots. I want a desert as flat as a threshing floor, palm groves at most, nothing that stops a cavalry charge, and dirt under the towns. Six to nine gold mines in the field, five relics, wolves.

**Vitruvius:** Darius had the ground levelled for him, and it helped the wrong man. This is the real map *CoT_Plains*, whole and unchanged in its commands. Its file does not name the author. I chose it because it answers your brief; I did not write it.

How I read your brief:

- **What lies everywhere at first:** `base_terrain DESERT`
- **The towns:** `create_player_lands` with `terrain_type DIRT`, `land_percent 0` for all players together
- **The woods:** `create_terrain PALM_DESERT`
- **Away from the towns**, on a medium map for four: 6 to 9 gold mines, 6 to 8 stone mines, 5 relics

> *[Map of 10,324 characters, whole in the lesson itself.]*

I have read it, not played it.

---

### 59

> **They ask:** Sand under our towns, palms, and the sea on every side: a paradise. But in the very middle there is a small green place, there is jungle, there are high hills, and there are jaguars. Keep it simple. Five relics are the reason to leave the beach.

**Vitruvius:** Every paradise has a clause in small letters. Here it has spots. This is the real map *ES@ParadiseIsland_v2*, whole and unchanged in its commands. Its file does not name the author. I chose it because it answers your brief; I did not write it.

How I read your brief:

- **What lies everywhere at first:** `base_terrain WATER`
- **The towns:** `create_player_lands` with `terrain_type DESERT`, `land_percent 75` for all players together
- **Other land:** `create_land`, one block of it
- **The hills:** `create_elevation 8`
- **The woods:** `create_terrain PALM_DESERT`, `create_terrain JUNGLE`
- **Away from the towns**, on a medium map for four: 5 relics

> *[Map of 8,441 characters, whole in the lesson itself.]*

I have read it, not played it.

---

### 60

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
> Sand under our towns, palms, and the sea on every side: a paradise. But in the very middle there is a small green place, there is jungle, there are high hills, and there are jaguars. Keep it simple. Five relics are the reason to leave the beach.

**Vitruvius:** Theme: Paradise, with jaguars
Players: in a circle
Lands: water everywhere; a grass 3 land of 2 percent as land 8
Heights: 1 hill of up to 8 steps, more on larger maps; 12 hills of up to 4 steps, more on larger maps
Forests: palm desert of 2 percent in 9 clumps on desert, palm desert of 3.5 percent in 9 clumps on grass 2, jungle of 6 percent in 9 clumps on grass 2
Ground: med water of 12 percent in 20 clumps on water, deep water of 4 percent in 10 clumps on med water
Roads and fords: none; nothing is opened by the script
Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town
Near resources: 2 berries, each apart for each player, 3 to 4 tiles from the town; 6 berries for each player, 9 to 11 tiles from the town; 5 berries in each of 2 groups for each player, 14 to 18 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 2 boars for each player, 14 to 18 tiles from the town
Far resources: 2 relics on grass 2, 4 gold for each player, 3 relics on grass 3
Wild things: 2 jaguars for each player on grass 2; 2 palm trees for each player; 35 shore fish, more on larger maps; 15 tuna on water, more on larger maps; 15 salmon on water, more on larger maps; 10 marlin 1 on med water, more on larger maps

---

### 61

> **They ask:** Arabia for a tournament, and please a short clean script that I can read on my phone. Grass, two sorts of woods, high hills, fifteen gold mines and six stone mines out in the field, five relics, wolves. No sea.

**Vitruvius:** Short, clean and open to attack on all sides. So is Arabia. This is the real map *SYNC_Arabia*, whole and unchanged in its commands. Its file does not name the author. I chose it because it answers your brief; I did not write it.

How I read your brief:

- **What lies everywhere at first:** `base_terrain DIRT`
- **The towns:** `create_player_lands` with `terrain_type DIRT`, `land_percent 25` for all players together
- **The hills:** `create_elevation 7`
- **The woods:** `create_terrain PALM_DESERT`, `create_terrain FOREST`
- **Away from the towns**, on a medium map for four: 15 gold mines, 6 stone mines, 5 relics

> *[Map of 7,994 characters, whole in the lesson itself.]*

I have read it, not played it.

---

### 62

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
> Arabia for a tournament, and please a short clean script that I can read on my phone. Grass, two sorts of woods, high hills, fifteen gold mines and six stone mines out in the field, five relics, wolves. No sea.

**Vitruvius:** Theme: The short way to Arabia
Players: in a circle
Lands: dirt everywhere; one dirt land of 25 percent for each player
Heights: 20 hills of up to 7 steps, more on larger maps
Forests: palm desert of 11 percent in 11 clumps on dirt, forest of 1 percent in 3 clumps on dirt
Ground: desert of 10 percent in 16 clumps on dirt, dirt 3 of 2 percent in 24 clumps on dirt, grass 3 of 2 percent in 30 clumps on dirt, water of 16 tiles in 8 clumps on palm desert
Roads and fords: none; nothing is opened by the script
Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
Near resources: 2 sheep in each of 2 groups for each player, 14 to 26 tiles from the town; 4 deer for each player, 18 to 23 tiles from the town; 1 boar for each player, 16 to 21 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 6 berries for each player, 10 to 13 tiles from the town; 7 gold for each player, 13 to 16 tiles from the town
Far resources: 4 gold for each player, 25 to 30 tiles from the town; 4 stone for each player, 22 to 29 tiles from the town; 3 gold in each of 2 groups, more on larger maps, at least 45 tiles from the towns; 3 stone, more on larger maps, at least 45 tiles from the towns; 5 relics, at least 25 tiles from the towns
Wild things: 2 palm trees for each player, 4 to 5 tiles from the town; 3 palm trees for each player, 6 to 8 tiles from the town; 30 palm trees, more on larger maps, at least 20 tiles from the towns; 2 wolves for each player, 32 to 45 tiles from the town; 2 wolves, each apart, more on larger maps, at least 40 tiles from the towns; 15 shore fish, more on larger maps

---

### 63

> **They ask:** A funny one for friends: a carousel. One patch of dirt in the middle of the water, palms, low hills, and so much gold and stone that money is no question at all: hundreds of mines. We only want to build enormous armies and laugh. Five relics.

**Vitruvius:** Croesus would have asked you to be reasonable. I shall not. This is the real map *WiC_Merry_Go_Round* by The_Prophet, whole and unchanged in its commands. I chose it because it answers your brief; I did not write it.

How I read your brief:

- **What lies everywhere at first:** `base_terrain WATER`
- **The towns:** `create_player_lands` with `terrain_type DIRT`, `land_percent 100` for all players together
- **The hills:** `create_elevation 3`
- **The woods:** `create_terrain PALM_DESERT`
- **Away from the towns**, on a medium map for four: 500 gold mines, 300 stone mines, 5 relics

> *[Map of 7,592 characters, whole in the lesson itself.]*

I have read it, not played it.

---

### 64

> **They ask:** Hannibal in the Alps. Snow everywhere, frozen lakes, pine woods under snow, slopes of six steps, wolves. Stone there is in plenty, gold hardly any: so the relics must pay the soldiers, and I want many of them, more than twenty. The monks will be busy.

**Vitruvius:** Hannibal lost half his men here. He had no monks. This is the real map *MRC_Mountainside v1.4*, whole and unchanged in its commands. Its file does not name the author. I chose it because it answers your brief; I did not write it.

How I read your brief:

- **What lies everywhere at first:** `base_terrain SNOW`
- **The towns:** `create_player_lands` with `terrain_type GRASS_SNOW`, `land_percent 100` for all players together
- **Other land:** `create_land`, 2 blocks of it
- **The hills:** `create_elevation 7`
- **The woods:** `create_terrain SNOW_FOREST`
- **Away from the towns**, on a medium map for four: 55 to 66 stone mines, 28 relics

> *[Map of 7,555 characters, whole in the lesson itself.]*

I have read it, not played it.

---

### 65

> **They ask:** Yucatan before the Spaniards. Jungle, hills of middling height, sea at the edge, and ways between all the towns, for the Maya traded with everyone they fought. Jaguars in place of wolves. Fifteen gold mines and six of stone, five relics.

**Vitruvius:** The losers of the ball game had a bad evening. Play well. This is the real map *SYNC_Yucatan*, whole and unchanged in its commands. Its file does not name the author. I chose it because it answers your brief; I did not write it.

How I read your brief:

- **What lies everywhere at first:** `base_terrain WATER`
- **The towns:** `create_player_lands` with `terrain_type GRASS`, `land_percent 95` for all players together
- **The hills:** `create_elevation 5`
- **The woods:** `create_terrain JUNGLE`
- **The ways:** `create_connect_all_players_land`
- **Away from the towns**, on a medium map for four: 15 gold mines, 6 stone mines, 5 relics

> *[Map of 7,328 characters, whole in the lesson itself.]*

I have read it, not played it.

---

### 66

> **They ask:** The amber of Rome came from the Baltic. One cold sea in the middle, meadows and pine forest around it, hills up to five steps. The Hansa sails across, the knights ride round. Fifteen gold, six stone, five relics, wolves.

**Vitruvius:** Nero sent a knight here for amber. He came back with cartloads. This is the real map *SYNC_Baltic*, whole and unchanged in its commands. Its file does not name the author. I chose it because it answers your brief; I did not write it.

How I read your brief:

- **What lies everywhere at first:** `base_terrain SNOW`
- **The towns:** `create_player_lands` with `terrain_type SNOW`, `land_percent 50` for all players together
- **Other land:** `create_land`, one block of it
- **The hills:** `create_elevation 5`
- **The woods:** `create_terrain SNOW_FOREST`, `create_terrain PINE_FOREST`
- **Away from the towns**, on a medium map for four: 15 gold mines, 6 stone mines, 5 relics

> *[Map of 7,306 characters, whole in the lesson itself.]*

I have read it, not played it.

---

### 67

> **They ask:** A dry land in the form of a cross, like the sign Constantine saw before the Milvian Bridge. The sea lies in all four corners, and whoever holds the middle of the cross holds the arms as well. Palms, dirt, low hills. Fifteen gold mines, six stone, five relics, wolves.

**Vitruvius:** In hoc signo vinces. One of you, at least. This is the real map *SYNC_Cross*, whole and unchanged in its commands. Its file does not name the author. I chose it because it answers your brief; I did not write it.

How I read your brief:

- **What lies everywhere at first:** `base_terrain DIRT`
- **The towns:** `create_player_lands` with `terrain_type DIRT`, `land_percent 100` for all players together
- **Other land:** `create_land`, 4 blocks of it
- **The hills:** `create_elevation 3`
- **The woods:** `create_terrain PALM_DESERT`
- **Away from the towns**, on a medium map for four: 15 gold mines, 6 stone mines, 5 relics

> *[Map of 7,295 characters, whole in the lesson itself.]*

I have read it, not played it.

---

### 68

> **They ask:** An oasis, but in a green land: palm wood in the heart of the map with a lake hidden inside it, and grass all around. We fight on the meadow and get our wood from the middle, where everyone else gets it too. High hills, six gold and six stone in the field, five relics, wolves.

**Vitruvius:** A forest with a secret in it. The secret is wet. This is the real map *SYNC_Oasis*, whole and unchanged in its commands. Its file does not name the author. I chose it because it answers your brief; I did not write it.

How I read your brief:

- **What lies everywhere at first:** `base_terrain DIRT`
- **The towns:** `create_player_lands` with `terrain_type DIRT`, `land_percent 20` for all players together
- **Other land:** `create_land`, 2 blocks of it
- **The hills:** `create_elevation 7`
- **The woods:** `create_terrain PALM_DESERT`, `create_terrain FOREST`
- **Away from the towns**, on a medium map for four: 6 gold mines, 6 stone mines, 5 relics

> *[Map of 7,230 characters, whole in the lesson itself.]*

I have read it, not played it.

---

### 69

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
> An oasis, but in a green land: palm wood in the heart of the map with a lake hidden inside it, and grass all around. We fight on the meadow and get our wood from the middle, where everyone else gets it too. High hills, six gold and six stone in the field, five relics, wolves.

**Vitruvius:** Theme: The green oasis
Players: in a circle
Lands: dirt everywhere; one dirt land of 20 percent for every player
Heights: 15 hills of up to 7 steps on dirt, more on larger maps
Forests: palm desert of 5 percent in 13 clumps on dirt
Ground: med water of 2 percent in 3 clumps on water, deep water of 1 percent in 6 clumps on med water
Roads and fords: none; nothing is opened by the script
Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
Near resources: 2 groups of 2 sheep for each player, 4 deer for each player, 1 boar for each player, another 1 boar for each player, 6 berries for each player, 7 gold for each player
Far resources: 4 gold for each player, 25 to 32 tiles from the town; 4 stone for each player, 22 to 28 tiles from the town; 3 gold, more on larger maps, at least 40 tiles from the towns; 3 stone, more on larger maps, at least 40 tiles from the towns; 5 relics, at least 25 tiles from the towns
Wild things: 2 palm trees for each player, 4 to 5 tiles from the town; 3 palm trees for each player, 6 to 8 tiles from the town; 30 palm trees, more on larger maps, at least 20 tiles from the towns; 2 wolves for each player, 32 to 45 tiles from the town; 6 shore fish, more on larger maps; 6 dorado, more on larger maps

---

### 70

> **They ask:** A great swamp in the jungle. Trajan’s engineers would have laid planks over it; we have to wade. Shallow water in the middle that soldiers can cross, ponds, hardly a hill. Plenty of gold and stone, thirty-two and twenty, jaguars, five relics.

**Vitruvius:** Trajan had engineers for such country. You get wet feet. This is the real map *MRC_Jungle Swamp v3.2*, whole and unchanged in its commands. Its file does not name the author. I chose it because it answers your brief; I did not write it.

How I read your brief:

- **What lies everywhere at first:** `base_terrain GRASS`
- **The towns:** `create_player_lands` with `terrain_type GRASS`, `land_percent 3` for all players together
- **Other land:** `create_land`, one block of it
- **The hills:** `create_elevation 2`
- **The woods:** `create_terrain JUNGLE`
- **Away from the towns**, on a medium map for four: 32 gold mines, 20 stone mines, 5 relics

> *[Map of 6,978 characters, whole in the lesson itself.]*

I have read it, not played it.

---

[Next page](brief_v1_03.md)
