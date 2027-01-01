# For the next class: a place or a battle in plain words, and the plan or the map for it, page 3 of 6

### 71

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
> A great swamp in the jungle. Trajan’s engineers would have laid planks over it; we have to wade. Shallow water in the middle that soldiers can cross, ponds, hardly a hill. Plenty of gold and stone, thirty-two and twenty, jaguars, five relics.

**Vitruvius:** Theme: The swamps of Dacia
Players: in a circle
Lands: grass everywhere; one grass land of 3 percent for every player
Heights: 24 hills of up to 2 steps, more on larger maps
Forests: jungle of 5 percent in 8 clumps on grass, jungle of 8 percent in 150 clumps on grass 2
Ground: shallow of 5 percent in 8 clumps on grass, grass 3 of 5 percent in 12 clumps on grass, dirt of 5 percent in 12 clumps on grass
Roads and fords: none; nothing is opened by the script
Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 turkeys for each player on grass, 9 to 11 tiles from the town
Near resources: 7 gold for each player on grass, 12 to 16 tiles from the town; 5 stone for each player on grass, 12 to 16 tiles from the town; 2 turkeys in each of 2 groups for each player on grass, 14 to 30 tiles from the town; 6 berries for each player on grass, 10 to 12 tiles from the town; 2 boars for each player on grass, 16 to 22 tiles from the town; 4 deer for each player on grass, 18 to 24 tiles from the town
Far resources: 5 relics, at least 25 tiles from the towns
Wild things: 3 jaguars, more with more players; 2 jungle trees for each player; 3 jungle trees for each player; 10 snapper, more on larger maps

---

### 72

> **They ask:** Rome and Carthage: two islands with the sea between them. Allies share a shore and can walk to each other, enemies need ships. Hills and two sorts of wood on the islands. Nothing valuable out there except five relics, for the gold belongs to the home islands.

**Vitruvius:** Delenda est Carthago, but first we need harbours. This is the real map *SYNC_Team_Islands*, whole and unchanged in its commands. Its file does not name the author. I chose it because it answers your brief; I did not write it.

How I read your brief:

- **What lies everywhere at first:** `base_terrain WATER`
- **The towns:** `create_player_lands` with `terrain_type GRASS`, `land_percent 42` for all players together
- **The hills:** `create_elevation 7`
- **The woods:** `create_terrain FOREST`, `create_terrain PINE_FOREST`
- **The ways:** `create_connect_teams_lands`
- **Away from the towns**, on a medium map for four: 5 relics

> *[Map of 6,924 characters, whole in the lesson itself.]*

I have read it, not played it.

---

### 73

> **They ask:** Throw a stone into a pond and look at the rings. I want those rings as land: water and ground in turn, flat, with pine woods, and the towns sitting on dirt. Ten relics instead of five, thirty gold mines, twelve of stone.

**Vitruvius:** A stone was thrown here. Ten relics came up. This is the real map *SY_Ripples* by Carlos Ferdinand, whole and unchanged in its commands. I chose it because it answers your brief; I did not write it.

How I read your brief:

- **What lies everywhere at first:** `base_terrain WATER`
- **The towns:** `create_player_lands` with `terrain_type DIRT3`, `land_percent 100` for all players together
- **The woods:** `create_terrain PINE_FOREST`, `create_terrain FOREST`
- **Away from the towns**, on a medium map for four: 30 gold mines, 12 stone mines, 10 relics

> *[Map of 6,902 characters, whole in the lesson itself.]*

I have read it, not played it.

---

### 74

> **They ask:** The peoples are on the move. Each begins on a small grassy island, and across the shallows and the sea lies one large leafy land with forty gold mines and thirty-two of stone. It should be worth the voyage. Bamboo, low hills, five relics, and no wolves this time, we have had enough of them.

**Vitruvius:** Whole nations are packing. The bamboo was there first. This is the real map *EGC_Migration_Plus* by Biz, whole and unchanged in its commands. I chose it because it answers your brief; I did not write it.

How I read your brief:

- **What lies everywhere at first:** `base_terrain WATER`
- **The towns:** `create_player_lands` with `terrain_type GRASS`, `land_percent 20` for all players together
- **Other land:** `create_land`, one block of it
- **The hills:** `create_elevation 3`
- **The woods:** `create_terrain BAMBOO`
- **The ways:** `create_connect_all_players_land`
- **Away from the towns**, on a medium map for four: 40 gold mines, 32 stone mines, 5 relics

> *[Map of 6,899 characters, whole in the lesson itself.]*

I have read it, not played it.

---

### 75

> **They ask:** Small kings of the sea, each on his flat green island with a wood. Between us some smaller islands for no one in particular, with eight gold and eight stone mines on them altogether. Salt water in between, and five relics.

**Vitruvius:** Every king has his island. The eight gold mines have no king yet. This is the real map *SYNC_Islands*, whole and unchanged in its commands. Its file does not name the author. I chose it because it answers your brief; I did not write it.

How I read your brief:

- **What lies everywhere at first:** `base_terrain WATER`
- **The towns:** `create_player_lands` with `terrain_type GRASS`, `land_percent 34` for all players together
- **Other land:** `create_land`, 5 blocks of it
- **The woods:** `create_terrain FOREST`
- **Away from the towns**, on a medium map for four: 8 gold mines, 8 stone mines, 5 relics

> *[Map of 6,880 characters, whole in the lesson itself.]*

I have read it, not played it.

---

### 76

> **They ask:** Norway in winter: snow, snowy woods, and the sea on two sides of the land. Ships can come closer than one likes. Hills of five steps, wolves, fifteen gold mines, six stone, five relics. Dress warmly.

**Vitruvius:** Tacitus wondered who would come here of his own will. Behold: you. This is the real map *SYNC_Scandinavia*, whole and unchanged in its commands. Its file does not name the author. I chose it because it answers your brief; I did not write it.

How I read your brief:

- **What lies everywhere at first:** `base_terrain SNOW`
- **The towns:** `create_player_lands` with `terrain_type SNOW`, `land_percent 20` for all players together
- **Other land:** `create_land`, 4 blocks of it
- **The hills:** `create_elevation 5`
- **The woods:** `create_terrain SNOW_FOREST`
- **Away from the towns**, on a medium map for four: 15 gold mines, 6 stone mines, 5 relics

> *[Map of 6,797 characters, whole in the lesson itself.]*

I have read it, not played it.

---

### 77

> **They ask:** A country that was rich once and is now all graveyards and ponds. Grass over everything, woods, soft hills. The dead took their wealth with them, so there is a great deal to dig up: seventy-five gold mines, forty-eight of stone, and twenty-two relics. Wolves keep watch.

**Vitruvius:** De mortuis nil nisi bene, and do wipe your shovel. This is the real map *ES@Graveyards_v2*, whole and unchanged in its commands. Its file does not name the author. I chose it because it answers your brief; I did not write it.

How I read your brief:

- **What lies everywhere at first:** `base_terrain GRASS2`
- **The towns:** `create_player_lands` with `terrain_type GRASS2`, `land_percent 100` for all players together
- **Other land:** `create_land`, 4 blocks of it
- **The hills:** `create_elevation 5`
- **The woods:** `create_terrain FOREST`
- **Away from the towns**, on a medium map for four: 75 gold mines, 48 stone mines, 22 relics

> *[Map of 6,594 characters, whole in the lesson itself.]*

I have read it, not played it.

---

### 78

> **They ask:** Hesiod says that in the beginning there was Chaos. I want a pit of it: a crowd of gold mines, over a hundred, stone as well, jungle and palms thrown together, high hills, no water, no order. We fight for the fun of it. Five relics.

**Vitruvius:** In the beginning was Chaos. It had over a hundred gold mines. This is the real map *WSVG_Chaos Pit*, whole and unchanged in its commands. Its file does not name the author. I chose it because it answers your brief; I did not write it.

How I read your brief:

- **What lies everywhere at first:** `base_terrain GRASS2`
- **The towns:** `create_player_lands` with `terrain_type GRASS`, `land_percent 100` for all players together
- **The hills:** `create_elevation 7`
- **The woods:** `create_terrain JUNGLE`, `create_terrain PALM_DESERT`
- **Away from the towns**, on a medium map for four: 104 gold mines, 38 to 57 stone mines, 5 relics

> *[Map of 6,392 characters, whole in the lesson itself.]*

I have read it, not played it.

---

### 79

> **They ask:** Venice and her sisters: cities on islands in a lagoon, with a dry way between some of them. Almost flat ground, some woods, thirty-two gold mines and twenty stone mines to grow rich on, five relics, and wolves, though I do not know how they got there.

**Vitruvius:** The wolves did not come by gondola. This is the real map *MRC_Island Cities v1.1*, whole and unchanged in its commands. Its file does not name the author. I chose it because it answers your brief; I did not write it.

How I read your brief:

- **What lies everywhere at first:** `base_terrain WATER`
- **The towns:** `create_player_lands` with `terrain_type GROUND`, `land_percent 25` for all players together
- **The hills:** `create_elevation 1`
- **The ways:** `create_connect_teams_lands`
- **Away from the towns**, on a medium map for four: 32 gold mines, 20 stone mines, 5 relics

> *[Map of 6,394 characters, whole in the lesson itself.]*

I have read it, not played it.

---

### 80

> **They ask:** The horn of Amalthea has been poured out. A lake in the middle, green land, bamboo and jungle, forty deer running free, thirty-two gold and twenty stone. Nobody shall starve and nothing shall bite. Low hills, five relics.

**Vitruvius:** Eat first. The war will wait until after the venison. This is the real map *MRC_Cornucopia v1.0*, whole and unchanged in its commands. Its file does not name the author. I chose it because it answers your brief; I did not write it.

How I read your brief:

- **What lies everywhere at first:** `base_terrain GRASS`
- **The towns:** `create_player_lands` with `terrain_type GRASS`, `land_percent 1` for all players together
- **Other land:** `create_land`, one block of it
- **The hills:** `create_elevation 2`
- **The woods:** `create_terrain BAMBOO`, `create_terrain JUNGLE`
- **Away from the towns**, on a medium map for four: 32 gold mines, 20 stone mines, 40 deer or the like, 5 relics

> *[Map of 6,209 characters, whole in the lesson itself.]*

I have read it, not played it.

---

### 81

> **They ask:** A field of honour for a deathmatch: green grass, forest and pine, high hills, nothing that bites and nothing that swims. We start rich and want to fight at once. A few gold and stone mines all the same, and five relics.

**Vitruvius:** You start rich. Most of you will not finish so. This is the real map *WiC_DM_GA* by I3LITZKI2IEG, whole and unchanged in its commands. I chose it because it answers your brief; I did not write it.

How I read your brief:

- **What lies everywhere at first:** `base_terrain GRASS`
- **The towns:** `create_player_lands` with `terrain_type GRASS`, `land_percent 25` for all players together
- **The hills:** `create_elevation 7`
- **The woods:** `create_terrain FOREST`, `create_terrain PINE_FOREST`
- **Away from the towns**, on a medium map for four: 6 to 9 gold mines, 6 to 8 stone mines, 5 relics

> *[Map of 6,092 characters, whole in the lesson itself.]*

I have read it, not played it.

---

### 82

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
> A field of honour for a deathmatch: green grass, forest and pine, high hills, nothing that bites and nothing that swims. We start rich and want to fight at once. A few gold and stone mines all the same, and five relics.

**Vitruvius:** Theme: The green field of honour
Players: in a circle
Lands: grass everywhere; one grass land of 25 percent for each player
Heights: 15 hills of up to 7 steps on grass, more on larger maps
Forests: forest of 14 percent in 13 clumps on grass, pine forest of 20 percent in 5 clumps on forest
Ground: grass 3 of 3 percent in 40 clumps on grass, grass 2 of 7 percent in 40 clumps on grass, dirt 3 of 1 percent in 15 clumps on grass, dirt of 1 percent in 20 clumps on grass
Roads and fords: none; nothing is opened by the script
Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town
Near resources: 6 berries for each player, 10 to 12 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town
Far resources: 5 relics, 4 gold for each player, 3 groups of 3 gold, 4 stone in each of 2 groups
Wild things: nothing that needs a word of its own

---

### 83

> **They ask:** Lake Peipus in April 1242, where Alexander Nevsky met the Teutonic knights on the ice. One frozen lake in the middle of the snow that holds an army but offers no cover. Snowy pine woods around it, high hills, wolves. Fifteen gold, six stone, five relics.

**Vitruvius:** The ice will bear you. Whether your enemies will is another matter. This is the real map *SYNC_Ghost_Lake*, whole and unchanged in its commands. Its file does not name the author. I chose it because it answers your brief; I did not write it.

How I read your brief:

- **What lies everywhere at first:** `base_terrain SNOW`
- **The towns:** `create_player_lands` with `terrain_type SNOW`, `land_percent 30` for all players together
- **Other land:** `create_land`, one block of it
- **The hills:** `create_elevation 7`
- **The woods:** `create_terrain SNOW_FOREST`
- **Away from the towns**, on a medium map for four: 15 gold mines, 6 stone mines, 5 relics

> *[Map of 5,844 characters, whole in the lesson itself.]*

I have read it, not played it.

---

### 84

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
> Lake Peipus in April 1242, where Alexander Nevsky met the Teutonic knights on the ice. One frozen lake in the middle of the snow that holds an army but offers no cover. Snowy pine woods around it, high hills, wolves. Fifteen gold, six stone, five relics.

**Vitruvius:** Theme: The frozen lake
Players: in a circle
Lands: snow everywhere; one snow land of 30 percent for each player; a ice land of 60 percent
Heights: 12 hills of up to 7 steps, more on larger maps
Forests: snow forest of 9 percent in 12 clumps on snow
Ground: nothing that needs a word of its own
Roads and fords: none; nothing is opened by the script
Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
Near resources: 2 sheep in each of 2 groups for each player, 4 deer for each player, 1 boar for each player, another 1 boar for each player, 6 berries for each player, 7 gold for each player
Far resources: 4 gold for each player, 27 to 33 tiles from the town; 3 gold in each of 2 groups, more on larger maps, at least 45 tiles from the towns; 3 stone, more on larger maps, at least 45 tiles from the towns; 5 relics on ice, at least 22 tiles from the towns
Wild things: 2 snowpine trees for each player, 4 to 5 tiles from the town; 3 snowpine trees for each player, 6 to 8 tiles from the town; 30 snowpine trees, more on larger maps, at least 8 tiles from the towns; 2 wolves for each player, 32 to 45 tiles from the town; 2 wolves, each apart, more on larger maps, at least 40 tiles from the towns

---

### 85

> **They ask:** Loch Ness: one deep lake in green hills with pine woods, land rising in steps. Saint Columba is said to have met something in the water and sent it away. Make the place rich, thirty-two gold and twenty stone mines, and put five relics there, the saint would like that. Wolves.

**Vitruvius:** Saint Columba told the beast to go back. It is not in the script. This is the real map *EGC_Loch_Ness*, whole and unchanged in its commands. Its file does not name the author. I chose it because it answers your brief; I did not write it.

How I read your brief:

- **What lies everywhere at first:** `base_terrain GRASS3`
- **The towns:** `create_player_lands` with `terrain_type GRASS3`, `land_percent 15` for all players together
- **Other land:** `create_land`, one block of it
- **The hills:** `create_elevation 5`
- **The woods:** `create_terrain PINE_FOREST`
- **Away from the towns**, on a medium map for four: 32 gold mines, 20 stone mines, 5 relics

> *[Map of 5,815 characters, whole in the lesson itself.]*

I have read it, not played it.

---

### 86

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
> Loch Ness: one deep lake in green hills with pine woods, land rising in steps. Saint Columba is said to have met something in the water and sent it away. Make the place rich, thirty-two gold and twenty stone mines, and put five relics there, the saint would like that. Wolves.

**Vitruvius:** Theme: Loch Ness
Players: in a circle
Lands: grass 3 everywhere; one grass 3 land of 15 percent for every player
Heights: 24 hills of up to 5 steps on grass 3, more on larger maps
Forests: pine forest of 15 percent in 45 clumps on grass 3
Ground: dirt 3 of 20 percent in 32 clumps on grass 3
Roads and fords: none; nothing is opened by the script
Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
Near resources: 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 12 to 16 tiles from the town; 2 groups of 2 sheep for each player, 14 to 30 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 2 boars for each player, 16 to 22 tiles from the town; 4 deer for each player, 14 to 23 tiles from the town
Far resources: 5 relics
Wild things: 2 wolves for each player; 2 pine forest trees for each player; 3 pine forest trees for each player; 30 salmon, more on larger maps; 20 shore fish, more on larger maps

---

### 87

> **They ask:** The whole world under a hand’s breadth of water. Everything is shallows that one can wade through, with green ground under the towns, bamboo standing in it, and one deep hole full of dark water in the middle. Hills up to five steps. Five relics. Nobody is safe anywhere.

**Vitruvius:** Everyone can reach everyone, with wet sandals. This is the real map *EGC_Chaos* by Biz, whole and unchanged in its commands. I chose it because it answers your brief; I did not write it.

How I read your brief:

- **What lies everywhere at first:** `base_terrain SHALLOW`
- **The towns:** `create_player_lands` with `terrain_type GRASS`, `land_percent 55` for all players together
- **Other land:** `create_land`, one block of it
- **The hills:** `create_elevation 5`
- **The woods:** `create_terrain BAMBOO`
- **Away from the towns**, on a medium map for four: 5 relics

> *[Map of 5,795 characters, whole in the lesson itself.]*

I have read it, not played it.

---

### 88

> **They ask:** The Welsh marches, where every lord had his castle and a poor opinion of his neighbour. We start with a fortress each. Green land, two kinds of woods, hills of five steps, no water. Fifteen gold, six stone, five relics, wolves.

**Vitruvius:** Good walls make bad neighbours bearable. This is the real map *SYNC_Fortress*, whole and unchanged in its commands. Its file does not name the author. I chose it because it answers your brief; I did not write it.

How I read your brief:

- **What lies everywhere at first:** `base_terrain GRASS2`
- **The towns:** `create_player_lands` with `terrain_type GRASS`, `land_percent 100` for all players together
- **The hills:** `create_elevation 5`
- **The woods:** `create_terrain FOREST`, `create_terrain PALM_DESERT`
- **Away from the towns**, on a medium map for four: 15 gold mines, 6 stone mines, 5 relics

> *[Map of 5,515 characters, whole in the lesson itself.]*

I have read it, not played it.

---

### 89

> **They ask:** One hill in the middle with fifty-six gold mines and ten relics around it, and water between us and that hill. But there are fords, for what would be the use of a golden hill nobody can storm? Forest at home, high ground at the centre of everything.

**Vitruvius:** Everybody can see the hill. That is the trouble with it. This is the real map *SYNC_Golden_Hill*, whole and unchanged in its commands. Its file does not name the author. I chose it because it answers your brief; I did not write it.

How I read your brief:

- **What lies everywhere at first:** `base_terrain WATER`
- **The towns:** `create_player_lands` with `terrain_type GRASS`, `land_percent 100` for all players together
- **Other land:** `create_land`, one block of it
- **The hills:** `create_elevation 7`
- **The woods:** `create_terrain FOREST`
- **The ways:** `create_connect_all_lands`
- **Away from the towns**, on a medium map for four: 56 gold mines, 20 stone mines, 10 relics

> *[Map of 5,399 characters, whole in the lesson itself.]*

I have read it, not played it.

---

### 90

> **They ask:** Allies side by side, and between the teams a raised hump of ground in the desert, like Cemetery Ridge at Gettysburg. Who holds it sees everything and owns most of the eighty gold mines. Green ground at the towns, pine and forest, deer and berries for the hungry. Five relics, wolves.

**Vitruvius:** Get up there before the others do. That is the entire art of war. This is the real map *SYNC_Seize_the_Hump*, whole and unchanged in its commands. Its file does not name the author. I chose it because it answers your brief; I did not write it.

How I read your brief:

- **What lies everywhere at first:** `base_terrain DESERT`
- **The towns:** `create_player_lands` with `terrain_type GRASS`, `land_percent 11` for all players together
- **Other land:** `create_land`, one block of it
- **The hills:** `create_elevation 7`
- **The woods:** `create_terrain FOREST`, `create_terrain PINE_FOREST`
- **Away from the towns**, on a medium map for four: 80 gold mines, 42 stone mines, 48 berry bushes, 24 deer or the like, 5 relics

> *[Map of 4,985 characters, whole in the lesson itself.]*

I have read it, not played it.

---

### 91

> **They ask:** Everybody lives on a houseboat: a little island of his own with some hills. A strip of sea goes round every boat, and beyond it lies one large country with the riches on it: gold, stone, berries and sixty-four sheep. We have to get off the boat at some point. Five relics.

**Vitruvius:** A snug house and a long plank to the shore. This is the real map *SY_Houseboat* by Yo-Dan, whole and unchanged in its commands. I chose it because it answers your brief; I did not write it.

How I read your brief:

- **What lies everywhere at first:** `base_terrain WATER`
- **The towns:** `create_player_lands` with `terrain_type ISLAND`, `number_of_tiles 1` for each player
- **Other land:** `create_land`, one block of it
- **The hills:** `create_elevation 6`
- **The woods:** `create_terrain FOREST`
- **Away from the towns**, on a medium map for four: 68 gold mines, 56 stone mines, 32 berry bushes, 64 sheep or other herd animals, 5 relics

> *[Map of 4,607 characters, whole in the lesson itself.]*

I have read it, not played it.

---

### 92

> **They ask:** Arachne’s web, but of water: shallows everywhere that one can walk through, and the towns on islands of grass caught in it like flies. Jungle, hardly a hill, jaguars. Fifteen gold mines, six stone, five relics. There must be no safe side.

**Vitruvius:** You are the spider or the fly. The jaguars do not care. This is the real map *SYNC_Shallow_Web*, whole and unchanged in its commands. Its file does not name the author. I chose it because it answers your brief; I did not write it.

How I read your brief:

- **What lies everywhere at first:** `base_terrain SHALLOW`
- **The towns:** `create_player_lands`, `land_percent 100` for all players together
- **The hills:** `create_elevation 2`
- **The woods:** `create_terrain JUNGLE`
- **Away from the towns**, on a medium map for four: 15 gold mines, 6 stone mines, 5 relics

> *[Map of 4,558 characters, whole in the lesson itself.]*

I have read it, not played it.

---

### 93

> **They ask:** A valley in the desert, like the Valley of the Nile seen by someone who walked there. Grass where people live, sand between, palm groves, a little water and gentle slopes. Herds, berries and deer wherever there is room. Fifteen gold, six stone, eight relics.

**Vitruvius:** Herodotus called Egypt the gift of the river. Here is a smaller gift. This is the real map *SYNC_Valley*, whole and unchanged in its commands. Its file does not name the author. I chose it because it answers your brief; I did not write it.

How I read your brief:

- **What lies everywhere at first:** `base_terrain DESERT`
- **The towns:** `create_player_lands` with `terrain_type GRASS`, `land_percent 100` for all players together
- **Other land:** `create_land`, one block of it
- **The hills:** `create_elevation 2`
- **The woods:** `create_terrain PALM_DESERT`
- **Away from the towns**, on a medium map for four: 15 gold mines, 6 stone mines, berry bushes wherever there is room, sheep or other herd animals wherever there is room, deer or the like wherever there is room, 8 relics

> *[Map of 4,827 characters, whole in the lesson itself.]*

I have read it, not played it.

---

### 94

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: The Alps as Hannibal met them: one huge range of mountains that rises to the greatest height the game allows, sixteen steps. Forest clings to the slopes, towns stand at fixed places below, five relics for whoever climbs.
>
> Write no script yet. Give the table of contents: 78 numbered lines, in the order of the file. Each names its section, a colon, and what the chapter holds. The names of the map come first, then the sections in the order of the game: PLAYER_SETUP, LAND_GENERATION, ELEVATION_GENERATION, CLIFF_GENERATION, TERRAIN_GENERATION, CONNECTION_GENERATION, OBJECTS_GENERATION. Every player must get a Town Center, villagers and a king for Regicide.

**Vitruvius:** 1. before the first section: 8 names (THEME_COLD, COLLAPSE, NOMAD_UNIT, ENABLE_AVOIDANCE and 4 more)
2. before the first section: 26 names (LUMBERJACK_TERRAIN, BEACH_TERRAIN, SPAWN_FOREST, SPAWN_TERRAIN and 22 more); asks for OVERWRITES, MAP_CONSTANTS
3. before the first section: 145 names (WATER_A, WATER_B, WATER_C, TERRAIN_SHALLOWS and 48 more); asks for THEME_CONSTANTS, THEME_CUSTOM, THEME_EUROPEAN, TWO_A and 13 more
4. before the first section: 152 names (TERRAIN_RESTRICT, TERRAIN_ROAD, S_STRAGGLER, O_STRAGGLER and 24 more); asks for SIX_A, SIX_B, SIX_C, SIX_D and 9 more
5. before the first section: 139 names (NOMAD_SCOUT, WILDLIFE, WATER_A, WATER_B and 24 more); asks for THREE_A, THREE_B, THREE_C, THEME_AFRICAN and 11 more
6. before the first section: 103 names (NERITIC_A, AQUATIC_A, AQUATIC_B, BIRD_A and 23 more); asks for TWO_A, TWO_B, THREE_A, THREE_B and 9 more
7. before the first section: 164 names (ORIGIN_PLACEHOLDER, PLACEHOLDER_TERRAIN, PLACEHOLDER_FOREST, REPLACE_A and 159 more); asks for CUSTOM_CONSTANTS, SECURE_FOREST, TERRAIN_CONSTANTS, WILD_ANIMALS
8. before the first section: 250 names (TREE_OAK, TREE_PALM, TREE_JUNGLE, TREE_BAMBOO and 246 more); asks for RESOURCE_OBJECTS, UNIT_CONSTANTS
9. before the first section: 301 names (BARRACKS, ARCHERY_RANGE, STABLE, SIEGE_WORKSHOP and 297 more); asks for BUILDING_CONSTANTS, DEFENSIVE_STRUCTURES, HOUSE_OBJECTS, DECAYING_OBJECT and 3 more
10. PLAYER_SETUP: 15 names (PRELIMINARIES, EMPIRE_WARS, EW_FEUDAL, FEUDAL_AGE_START and 5 more); 65 changes to the game with `effect_amount`; asks for PRELIMINARIES, LEGACY_CODE, EW_TESTING, EMPIRE_WARS and 9 more
11. PLAYER_SETUP: 17 names (PH_GENERIC_ON, PH_GENERIC_OFF, PH_LAND_ON, PH_LAND_OFF and 13 more); 130 changes to the game with `effect_amount`
12. LAND_GENERATION: 79 names (THIN_MOUNTAIN, MEDIUM_MOUNTAIN_A, MEDIUM_MOUNTAIN_B, LARGE_MOUNTAIN_A and 68 more); 1 other land; asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 3 more
13. LAND_GENERATION: 14 other lands; asks for THIN_MOUNTAIN
14. LAND_GENERATION: 10 other lands; asks for MEDIUM_MOUNTAIN_A
15. LAND_GENERATION: 8 other lands
16. LAND_GENERATION: 10 other lands; asks for MEDIUM_MOUNTAIN_B
17. LAND_GENERATION: 8 other lands (part 2)
18. LAND_GENERATION: 10 other lands; asks for LARGE_MOUNTAIN_A
19. LAND_GENERATION: 10 other lands
20. LAND_GENERATION: 5 other lands
21. LAND_GENERATION: 10 other lands; asks for LARGE_MOUNTAIN_B
22. LAND_GENERATION: 10 other lands (part 2)
23. LAND_GENERATION: 5 other lands (part 2)
24. LAND_GENERATION: 10 other lands; asks for LARGE_MOUNTAIN_C
25. LAND_GENERATION: 10 other lands (part 3)
26. LAND_GENERATION: 5 other lands (part 3)
27. LAND_GENERATION: 10 other lands; asks for ENORMOUS_MOUNTAIN_A
28. LAND_GENERATION: 10 other lands (part 4)
29. LAND_GENERATION: 10 other lands (part 5)
30. LAND_GENERATION: 10 other lands (part 6)
31. LAND_GENERATION: 10 other lands (part 7)
32. LAND_GENERATION: 10 other lands; asks for ENORMOUS_MOUNTAIN_B
33. LAND_GENERATION: 10 other lands (part 8)
34. LAND_GENERATION: 10 other lands (part 9)
35. LAND_GENERATION: 10 other lands (part 10)
36. LAND_GENERATION: 10 other lands (part 11)
37. LAND_GENERATION: 10 other lands; asks for ENORMOUS_MOUNTAIN_C
38. LAND_GENERATION: 10 other lands (part 12)
39. LAND_GENERATION: 10 other lands (part 13)
40. LAND_GENERATION: 10 other lands (part 14)
41. LAND_GENERATION: 10 other lands (part 15)
42. LAND_GENERATION: 10 other lands; asks for ENORMOUS_MOUNTAIN_D
43. LAND_GENERATION: 10 other lands (part 16)
44. LAND_GENERATION: 10 other lands (part 17)
45. LAND_GENERATION: 10 other lands (part 18)
46. LAND_GENERATION: 10 other lands (part 19)
47. LAND_GENERATION: 10 other lands; asks for ENORMOUS_MOUNTAIN_E
48. LAND_GENERATION: 10 other lands (part 20)
49. LAND_GENERATION: 10 other lands (part 21)
50. LAND_GENERATION: 10 other lands (part 22)
51. LAND_GENERATION: 10 other lands (part 23)
52. LAND_GENERATION: 10 other lands; asks for ENORMOUS_MOUNTAIN_F
53. LAND_GENERATION: 10 other lands (part 24)
54. LAND_GENERATION: 10 other lands (part 25)
55. LAND_GENERATION: 10 other lands (part 26)
56. LAND_GENERATION: 10 other lands (part 27)
57. LAND_GENERATION: 43 names (UNEVEN_TEAMS, EVEN_TEAMS, SWITCH_A, SWITCH_B and 8 more); 8 other lands; asks for 2_PLAYER_GAME, 2_TEAM_GAME, 4_PLAYER_GAME, 6_PLAYER_GAME and 23 more
58. ELEVATION_GENERATION: remarks and small settings
59. TERRAIN_GENERATION: 45 names (ONE_GENERATION, TWO_GENERATION, THREE_GENERATION, FOUR_GENERATION and 6 more); 23 patches of ground (SLOPE_TERRAIN, TRANSITION_TERRAIN, PLACEHOLDER_TERRAIN, TRANSITION_PLACEHOLDER, BASE_TERRAIN, REPLACE_A and 8 more); asks for THEME_AMERICAN, THEME_COLD, THEME_AFRICAN, THEME_EASTERN and 32 more
60. TERRAIN_GENERATION: 56 patches of ground (ORIGIN_PLACEHOLDER, PLACEHOLDER_TERRAIN); asks for INVALID_FOREST
61. TERRAIN_GENERATION: 9 patches of ground (SPAWN_FOREST); asks for VALID_FOREST, TEAMS_CONNECTED, DYNAMIC_SIZE, MEDIUM_MAP and 9 more
62. TERRAIN_GENERATION: 54 patches of ground (SPAWN_TERRAIN); asks for DEBUG_MODE, ORIGIN_CONSTANT
63. TERRAIN_GENERATION: 66 patches of ground (SPAWN_TERRAIN, SNOW_STRONG, SNOW, SNOW_LIGHT, BASE_FOREST_VARIATION, SLOPE_FOREST and 4 more); asks for COLLAPSE
64. OBJECTS_GENERATION: remarks and small settings
65. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
66. OBJECTS_GENERATION: 24 objects (PH_GENERIC_OFF); asks for PRELIMINARIES, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 9 more
67. OBJECTS_GENERATION: 47 objects (PH_GENERIC_OFF, EW_REVEALER); asks for EW_DARK
68. OBJECTS_GENERATION: 19 objects (PH_GENERIC_ON, PH_GENERIC_OFF, WALL, CORNER_PIECE, MONASTERY); asks for CENTRALISE_OBJECT, NOMAD_START, EMPIRE_WARS, REGICIDE and 9 more
69. OBJECTS_GENERATION: 1 name (INTROVERTED_RESOURCES); 13 objects (S_STRAGGLER, PH_GENERIC_OFF, SHRUB, GOLD); asks for DEATH_MATCH, INFINITE_RESOURCES, EW_FEUDAL, 1_PLAYER_GAME and 6 more
70. OBJECTS_GENERATION: 12 objects (PH_GENERIC_OFF, STONE, GOLD); asks for CLOSE_PROXIMITY, DEBUG_MODE, EW_FEUDAL, INTROVERTED_RESOURCES
71. OBJECTS_GENERATION: 13 objects (PH_GENERIC_OFF, STONE, GOLD); asks for CLOSE_PROXIMITY, DEBUG_MODE, EW_FEUDAL, INTROVERTED_RESOURCES and 7 more
72. OBJECTS_GENERATION: 4 names (SYMBIOSIS_A, SYMBIOSIS_B, SYMBIOSIS_C, SYMBIOSIS_D); 22 objects (PH_GENERIC_OFF, PH_GENERIC_ON, HERDABLE_A, LUREABLE_A, UNGULATE_B, UNGULATE_A); asks for DEATH_MATCH, INFINITE_RESOURCES, EMPIRE_WARS, DEBUG_MODE and 13 more
73. OBJECTS_GENERATION: 1 name (EXTRA_STUFF); 7 objects (PREDATOR_A, O_STRAGGLER, RELIC, NERITIC_A, TREE_REEDS); asks for DEATH_MATCH, NOMAD_START, EMPIRE_WARS, LEGACY_RELICS and 7 more
74. OBJECTS_GENERATION: 12 names (LM_A, LF_A, LM_B, LF_B and 8 more); 21 objects (LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF, VILLAGER, PH_COMPOSITE_OFF, HOUSE); asks for EXTRA_STUFF, EMPIRE_WARS, CENTRALISE_OBJECT, LM_A and 13 more
75. OBJECTS_GENERATION: 12 objects (FARM, PH_GENERIC_OFF, MILL, VILLAGER, PH_GENERIC_ON); asks for EW_FEUDAL, ENABLE_FORAGERS, ENABLE_HUNTERS, ENABLE_FISHERMEN and 1 more
76. OBJECTS_GENERATION: 9 objects (PH_GENERIC_OFF, MINING_CAMP, VILLAGER, LUMBER_CAMP)
77. OBJECTS_GENERATION: 1 name (AESTHETICS); 15 objects (LUMBER_CAMP, VILLAGER, PH_GENERIC_OFF, HOUSE, BARRACKS, BLACKSMITH and 7 more); asks for AESTHETICS
78. OBJECTS_GENERATION: 2 objects (RELIC); asks for BALANCED_RELICS, 2_PLAYER_GAME, 3_PLAYER_GAME, 4_PLAYER_GAME and 10 more

---

### 95

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: The Syrian desert, where the sand drifts over the roads and nobody finds the same way twice. Towns in a circle, woods close to them, hardly a hill, and just one relic for all of us.
>
> Write no script yet. Give the table of contents: 37 numbered lines, in the order of the file. Each names its section, a colon, and what the chapter holds. The names of the map come first, then the sections in the order of the game: PLAYER_SETUP, LAND_GENERATION, ELEVATION_GENERATION, CLIFF_GENERATION, TERRAIN_GENERATION, CONNECTION_GENERATION, OBJECTS_GENERATION. Every player must get a Town Center, villagers and a king for Regicide.

**Vitruvius:** 1. before the first section: 7 names (THEME_AFRICAN, COLLAPSE, CENTRALISE_SPAWN, RESTRICTED_SPAWN and 3 more)
2. before the first section: 59 names (S_STRAGGLER, O_STRAGGLER, BEACH_TERRAIN, SPAWN_TERRAIN and 55 more); asks for OVERWRITES, MAP_CONSTANTS
3. before the first section: 142 names (WATER_A, WATER_B, WATER_C, TERRAIN_SHALLOWS and 23 more); asks for THEME_CONSTANTS, THEME_CUSTOM, THEME_EUROPEAN, TWO_A and 13 more
4. before the first section: 144 names (PREDATOR_A, PREDATOR_B, NERITIC_A, AQUATIC_A and 24 more); asks for SIX_A, SIX_B, SIX_C, SIX_D and 10 more
5. before the first section: 230 names (UNGULATE_A, UNGULATE_B, LUREABLE_A, LUREABLE_B and 24 more); asks for THREE_A, THREE_B, THREE_C, TWO_A and 12 more
6. before the first section: 165 names (ORIGIN_PLACEHOLDER, PLACEHOLDER_TERRAIN, PLACEHOLDER_FOREST, REPLACE_A and 160 more); asks for CUSTOM_CONSTANTS, SECURE_FOREST, TERRAIN_CONSTANTS, WILD_ANIMALS
7. before the first section: 250 names (TREE_OAK, TREE_PALM, TREE_JUNGLE, TREE_BAMBOO and 246 more); asks for RESOURCE_OBJECTS, UNIT_CONSTANTS
8. before the first section: 302 names (BARRACKS, ARCHERY_RANGE, STABLE, SIEGE_WORKSHOP and 298 more); asks for BUILDING_CONSTANTS, DEFENSIVE_STRUCTURES, HOUSE_OBJECTS, DECAYING_OBJECT and 3 more
9. PLAYER_SETUP: 12 names (PRELIMINARIES, ESCALATION_MODE, EMPIRE_WARS_MODE, FEUDAL_AGE_START and 4 more); 67 changes to the game with `effect_amount`; asks for PRELIMINARIES, LEGACY_CODE, EMPIRE_WARS, EW_TESTING and 8 more
10. PLAYER_SETUP: 17 names (PH_GENERIC_ON, PH_GENERIC_OFF, PH_LAND_ON, PH_LAND_OFF and 13 more); 125 changes to the game with `effect_amount`
11. LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION: the lands of the players; hills; cliffs; asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 13 more
12. TERRAIN_GENERATION: 19 patches of ground (BASE_TERRAIN, PLACEHOLDER_TERRAIN, TRANSITION_TERRAIN); asks for THEME_AMERICAN, THEME_COLD, THEME_AFRICAN, THEME_EASTERN and 4 more
13. TERRAIN_GENERATION: 47 names (INDEPENDENT_FOREST, AVOID_SPAWN_SPECIFIC, ONE_GENERATION, TWO_GENERATION and 8 more); 18 patches of ground (REPLACE_A, REPLACE_B, REPLACE_C, REPLACE_D, REPLACE_E, REPLACE_F and 3 more); asks for TOURNAMENT_VERSION, SECURE_FOREST, 1_PLAYER_GAME, 2_PLAYER_GAME and 25 more
14. TERRAIN_GENERATION: 54 patches of ground (ORIGIN_PLACEHOLDER, PLACEHOLDER_TERRAIN); asks for INVALID_FOREST
15. TERRAIN_GENERATION: 9 patches of ground (SPAWN_FOREST, EXTRA_CLUMP_TERRAIN); asks for VALID_FOREST, TEAMS_CONNECTED, DYNAMIC_SIZE, MEDIUM_MAP and 7 more
16. TERRAIN_GENERATION: 8 patches of ground (EXTRA_CLUMP_TERRAIN, SPAWN_FOREST); asks for ENABLE_EXTRA_CLUMP, AVOID_SPAWN, AVOID_SPAWN_SPECIFIC, ENABLE_AVOIDANCE and 9 more
17. TERRAIN_GENERATION: 51 patches of ground (SPAWN_TERRAIN); asks for DEBUG_MODE, ORIGIN_CONSTANT
18. TERRAIN_GENERATION: 71 patches of ground (SPAWN_TERRAIN, SPAWN_FOREST)
19. TERRAIN_GENERATION: 44 patches of ground (BASE_TERRAIN_VARIATION, PLACEHOLDER_TERRAIN, BASE_TERRAIN, BASE_BLEND_A, BASE_BLEND_B, BASE_BLEND_C and 1 more); asks for COLLAPSE
20. OBJECTS_GENERATION: remarks and small settings
21. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
22. OBJECTS_GENERATION: 28 objects (PH_GENERIC_OFF); asks for PRELIMINARIES, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 6 more
23. OBJECTS_GENERATION: 44 objects (PH_GENERIC_OFF, MOUNTAIN_SAND_A, MOUNTAIN_SAND_B)
24. OBJECTS_GENERATION: 2 names (TOWN_HERDABLE); 17 objects (PH_GENERIC_ON, PH_GENERIC_OFF, ESCALATION_REVEALER, PH_COMPOSITE_OFF, PH_COMPOSITE_ON, WALL); asks for CENTRALISE_OBJECT, NOMAD_START, EMPIRE_WARS_MODE, ESCALATION_MODE and 16 more
25. OBJECTS_GENERATION: 17 objects (PH_COMPOSITE_ON, MONASTERY, PH_COMPOSITE_OFF, PH_GENERIC_ON, PH_GENERIC_OFF, SHRUB and 1 more); asks for CAPTURE_THE_RELIC, CENTRALISE_OBJECT, FAR_MONASTERY, NOMAD_START and 4 more
26. OBJECTS_GENERATION: 12 objects (PH_GENERIC_OFF, STONE, GOLD); asks for DEBUG_MODE, EMPIRE_WARS_MODE
27. OBJECTS_GENERATION: 13 objects (PH_GENERIC_OFF, STONE, GOLD); asks for DEBUG_MODE, EMPIRE_WARS_MODE, SMALL_MAP, MEDIUM_MAP
28. OBJECTS_GENERATION: 1 name (LIMIT_GENERATION); 14 objects (PH_GENERIC_OFF, PH_GENERIC_ON, HERDABLE_A, LUREABLE_A); asks for DEATH_MATCH, INFINITE_RESOURCES, TOWN_HERDABLE, DEBUG_MODE and 7 more
29. OBJECTS_GENERATION: 5 objects (PREDATOR_A, O_STRAGGLER, TREE_DEAD, RELIC); asks for DEATH_MATCH, NOMAD_START, EMPIRE_WARS_MODE, LEGACY_RELICS and 7 more
30. OBJECTS_GENERATION: 9 objects (GOLD, STONE, SHRUB, UNGULATE_B, HERDABLE_B, NERITIC_A and 1 more); asks for INFINITE_RESOURCES, LUDIKRIS_MAP
31. OBJECTS_GENERATION: 13 names (EXTRA_STUFF, LM_A, LF_A, LM_B and 9 more); 21 objects (PH_WATER_ON, TREE_REEDS, LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF); asks for EXTRA_STUFF, EMPIRE_WARS_MODE, CENTRALISE_OBJECT, LM_A and 11 more
32. OBJECTS_GENERATION: 12 objects (PH_GENERIC_OFF, MILL, VILLAGER, FARM, PH_GENERIC_ON); asks for ENABLE_FORAGERS, ENABLE_HUNTERS, ENABLE_FISHERMEN, ENABLE_DOCK
33. OBJECTS_GENERATION: 9 objects (PH_GENERIC_OFF, MINING_CAMP, VILLAGER, LUMBER_CAMP)
34. OBJECTS_GENERATION: 4 names (LM_A, LF_A, LM_B, LF_B); 9 objects (LUMBER_CAMP, VILLAGER, PH_GENERIC_OFF, HOUSE, BARRACKS, BLACKSMITH and 2 more); asks for ESCALATION_MODE, CENTRALISE_OBJECT, LM_A, LF_A
35. OBJECTS_GENERATION: 9 names (LM_C, LF_C, LM_D, LF_D and 5 more); 25 objects (LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF, LUMBER_CAMP, VILLAGER, HOUSE and 3 more); asks for CENTRALISE_OBJECT, LM_B, LF_B, LM_C and 9 more
36. OBJECTS_GENERATION: 2 objects (RELIC); asks for BALANCED_RELICS, LUDIKRIS_MAP, 1_PLAYER_GAME, 2_PLAYER_GAME and 12 more
37. OBJECTS_GENERATION: 1 object (RELIC); asks for 1_PLAYER_GAME, 2_PLAYER_GAME, TINY_MAP, 3_PLAYER_GAME and 10 more

---

### 96

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: The Hellespont: one passage of water through the land, shores on both sides, and everyone wants to control it. Low hills, woods at the towns, crocodiles in the shallows.
>
> Write no script yet. Give the table of contents: 38 numbered lines, in the order of the file. Each names its section, a colon, and what the chapter holds. The names of the map come first, then the sections in the order of the game: PLAYER_SETUP, LAND_GENERATION, ELEVATION_GENERATION, CLIFF_GENERATION, TERRAIN_GENERATION, CONNECTION_GENERATION, OBJECTS_GENERATION. Every player must get a Town Center, villagers and a king for Regicide.

**Vitruvius:** 1. before the first section: 5 names (THEME_EUROPEAN, COLLAPSE, ENABLE_DOCK, DECREASE_HERDABLE and 1 more)
2. before the first section: 61 names (S_STRAGGLER, O_STRAGGLER, BEACH_TERRAIN, SPAWN_TERRAIN and 57 more); asks for OVERWRITES, MAP_CONSTANTS
3. before the first section: 142 names (WATER_A, WATER_B, WATER_C, TERRAIN_SHALLOWS and 23 more); asks for THEME_CONSTANTS, THEME_CUSTOM, THEME_EUROPEAN, TWO_A and 13 more
4. before the first section: 144 names (PREDATOR_A, PREDATOR_B, NERITIC_A, AQUATIC_A and 24 more); asks for SIX_A, SIX_B, SIX_C, SIX_D and 10 more
5. before the first section: 230 names (UNGULATE_A, UNGULATE_B, LUREABLE_A, LUREABLE_B and 24 more); asks for THREE_A, THREE_B, THREE_C, TWO_A and 12 more
6. before the first section: 165 names (ORIGIN_PLACEHOLDER, PLACEHOLDER_TERRAIN, PLACEHOLDER_FOREST, REPLACE_A and 160 more); asks for CUSTOM_CONSTANTS, SECURE_FOREST, TERRAIN_CONSTANTS, WILD_ANIMALS
7. before the first section: 250 names (TREE_OAK, TREE_PALM, TREE_JUNGLE, TREE_BAMBOO and 246 more); asks for RESOURCE_OBJECTS, UNIT_CONSTANTS
8. before the first section: 302 names (BARRACKS, ARCHERY_RANGE, STABLE, SIEGE_WORKSHOP and 298 more); asks for BUILDING_CONSTANTS, DEFENSIVE_STRUCTURES, HOUSE_OBJECTS, DECAYING_OBJECT and 3 more
9. PLAYER_SETUP: 12 names (PRELIMINARIES, ESCALATION_MODE, EMPIRE_WARS_MODE, FEUDAL_AGE_START and 4 more); 67 changes to the game with `effect_amount`; asks for PRELIMINARIES, LEGACY_CODE, EMPIRE_WARS, EW_TESTING and 8 more
10. PLAYER_SETUP: 17 names (PH_GENERIC_ON, PH_GENERIC_OFF, PH_LAND_ON, PH_LAND_OFF and 13 more); 125 changes to the game with `effect_amount`
11. LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION: the lands of the players; 1 other land; hills; cliffs; asks for 2_PLAYER_GAME, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 11 more
12. TERRAIN_GENERATION: 13 patches of ground (WATER_B, WATER_A, MIDDLE_TERRAIN_VARIATION, SPAWN_TERRAIN, PLACEHOLDER_TERRAIN, SHORE_TERRRAIN); asks for THEME_AMERICAN, THEME_COLD, THEME_AFRICAN, THEME_EASTERN and 4 more
13. TERRAIN_GENERATION: 48 names (DYNAMIC_SIZE, ENABLE_AVOIDANCE, AVOID_SPAWN_SPECIFIC, ONE_GENERATION and 9 more); 19 patches of ground (REPLACE_A, REPLACE_B, REPLACE_C, REPLACE_D, REPLACE_E, REPLACE_F and 3 more); asks for TOURNAMENT_VERSION, SECURE_FOREST, 1_PLAYER_GAME, 2_PLAYER_GAME and 25 more
14. TERRAIN_GENERATION: 53 patches of ground (ORIGIN_PLACEHOLDER, PLACEHOLDER_TERRAIN); asks for INVALID_FOREST
15. TERRAIN_GENERATION: 9 patches of ground (SPAWN_FOREST, EXTRA_CLUMP_TERRAIN); asks for VALID_FOREST, TEAMS_CONNECTED, DYNAMIC_SIZE, MEDIUM_MAP and 7 more
16. TERRAIN_GENERATION: 8 patches of ground (EXTRA_CLUMP_TERRAIN, SPAWN_FOREST); asks for ENABLE_EXTRA_CLUMP, AVOID_SPAWN, AVOID_SPAWN_SPECIFIC, ENABLE_AVOIDANCE and 9 more
17. TERRAIN_GENERATION: 51 patches of ground (SPAWN_TERRAIN); asks for DEBUG_MODE, ORIGIN_CONSTANT
18. TERRAIN_GENERATION: 71 patches of ground (SPAWN_TERRAIN, SPAWN_FOREST)
19. TERRAIN_GENERATION: 77 patches of ground (WATER_B, BEACH_TERRAIN, WATER_A, WATER_C, PLACEHOLDER_TERRAIN, TERRAIN_SHALLOWS and 3 more); asks for COLLAPSE
20. OBJECTS_GENERATION: remarks and small settings
21. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
22. OBJECTS_GENERATION: 28 objects (PH_GENERIC_OFF); asks for PRELIMINARIES, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 6 more
23. OBJECTS_GENERATION: 41 objects (PH_GENERIC_OFF, PH_COMPOSITE_OFF)
24. OBJECTS_GENERATION: 2 names (TOWN_HERDABLE); 15 objects (PH_GENERIC_ON, WATCH_TOWER, PH_GENERIC_OFF, ESCALATION_REVEALER, PH_COMPOSITE_OFF, PH_COMPOSITE_ON and 1 more); asks for EMPIRE_WARS_MODE, CENTRALISE_OBJECT, NOMAD_START, ESCALATION_MODE and 15 more
25. OBJECTS_GENERATION: 7 objects (PH_COMPOSITE_ON, PH_COMPOSITE_OFF, MONASTERY); asks for REGICIDE, CENTRALISE_OBJECT, REGICIDE_BUILDING, NOMAD_START and 2 more
26. OBJECTS_GENERATION: 14 objects (S_STRAGGLER, PH_GENERIC_OFF, SHRUB, GOLD); asks for NOMAD_START, DEATH_MATCH, INFINITE_RESOURCES, EMPIRE_WARS_MODE and 1 more
27. OBJECTS_GENERATION: 12 objects (PH_GENERIC_OFF, STONE, GOLD); asks for DEBUG_MODE, EMPIRE_WARS_MODE
28. OBJECTS_GENERATION: 11 objects (PH_GENERIC_OFF, STONE, GOLD); asks for DEBUG_MODE, EMPIRE_WARS_MODE
29. OBJECTS_GENERATION: 1 name (LIMIT_GENERATION); 13 objects (PH_GENERIC_OFF, PH_GENERIC_ON, HERDABLE_A); asks for DEATH_MATCH, INFINITE_RESOURCES, TOWN_HERDABLE, DEBUG_MODE and 13 more
30. OBJECTS_GENERATION: 5 names (SYMBIOSIS_A, SYMBIOSIS_B, SYMBIOSIS_C, SYMBIOSIS_D and 1 more); 16 objects (LUREABLE_A, REVEALER_TEMPORARY, PH_GENERIC_OFF, UNGULATE_B, UNGULATE_A, CROCODILE and 3 more); asks for EMPIRE_WARS_MODE, SAFE_LUREABLE, COMBINE_UNGULATE, SYMBIOSIS_A and 7 more
31. OBJECTS_GENERATION: 13 names (EXTRA_STUFF, LM_A, LF_A, LM_B and 9 more); 23 objects (PH_HYBRID_ON, TREE_REEDS, LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF, FARM); asks for EXTRA_STUFF, EMPIRE_WARS_MODE, CENTRALISE_OBJECT, LM_A and 11 more
32. OBJECTS_GENERATION: 13 objects (PH_GENERIC_OFF, MILL, VILLAGER, PH_GENERIC_ON, MINING_CAMP); asks for ENABLE_FORAGERS, ENABLE_HUNTERS, ENABLE_FISHERMEN, ENABLE_DOCK
33. OBJECTS_GENERATION: 6 objects (LUMBER_CAMP, VILLAGER, PH_GENERIC_OFF)
34. OBJECTS_GENERATION: 4 names (LM_A, LF_A, LM_B, LF_B); 9 objects (LUMBER_CAMP, VILLAGER, PH_GENERIC_OFF, HOUSE, BARRACKS, BLACKSMITH and 2 more); asks for ESCALATION_MODE, CENTRALISE_OBJECT, LM_A, LF_A
35. OBJECTS_GENERATION: 8 names (LM_C, LF_C, LM_D, LF_D and 4 more); 19 objects (LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF, LUMBER_CAMP, VILLAGER, HOUSE); asks for CENTRALISE_OBJECT, LM_B, LF_B, LM_C and 8 more
36. OBJECTS_GENERATION: 1 name (AESTHETICS); 17 objects (BIRD_A, BIRD_B, PH_GENERIC_ON, PH_LAND_ON, TREE_DEAD, PH_HYBRID_ON); asks for AESTHETICS
37. OBJECTS_GENERATION: 2 objects (RELIC); asks for BALANCED_RELICS, LUDIKRIS_MAP, 1_PLAYER_GAME, 2_PLAYER_GAME and 12 more
38. OBJECTS_GENERATION: 1 object (RELIC); asks for 1_PLAYER_GAME, 2_PLAYER_GAME, TINY_MAP, 3_PLAYER_GAME and 10 more

---

### 97

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: The plains of Manchuria in the time of the three kingdoms of Korea: grass, mountain forests, deep water at the coast, tigers and wolves, and the lands of China, Wei and Korea each with its own wood.
>
> Write no script yet. Give the table of contents: 34 numbered lines, in the order of the file. Each names its section, a colon, and what the chapter holds. The names of the map come first, then the sections in the order of the game: PLAYER_SETUP, LAND_GENERATION, ELEVATION_GENERATION, CLIFF_GENERATION, TERRAIN_GENERATION, CONNECTION_GENERATION, OBJECTS_GENERATION. Every player must get a Town Center, villagers and a king for Regicide.

**Vitruvius:** 1. PLAYER_SETUP and ELEVATION_GENERATION and CLIFF_GENERATION: 86 names (STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, BEACH_TERRAIN, MONGOLIA_PLACEHOLDER and 81 more); 24 changes to the game with `effect_amount`; hills; asks for OVERWRITES, MAP_CONSTANTS, CONFINED_SETUP
2. TERRAIN_GENERATION: 59 names (SHALLOW_CLUMPS_ONE, SHALLOW_CLUMPS_TWO, SHALLOW_CLUMPS_THREE, SHALLOW_CLUMPS_FOUR and 10 more); 34 patches of ground (SHALLOWS, WATER_SHALLOW); asks for SHALLOW_CLUMPS_ONE, SHALLOW_CLUMPS_TWO, SHALLOW_CLUMPS_THREE, SHALLOW_CLUMPS_FOUR and 7 more
3. TERRAIN_GENERATION: 65 patches of ground (SHALLOWS, WATER_SHALLOW, CHINA_PLACEHOLDER, XIANGNING_PLACEHOLDER, MONGOLIA_PLACEHOLDER); asks for CONNECTION_B, CONNECTION_C, CONNECTION_D
4. TERRAIN_GENERATION: 64 patches of ground (MONGOLIA_PLACEHOLDER, CHINA_PLACEHOLDER, XIANGNING_PLACEHOLDER)
5. TERRAIN_GENERATION: 64 patches of ground (CHINA_PLACEHOLDER, XIANGNING_PLACEHOLDER, MONGOLIA_PLACEHOLDER)
6. TERRAIN_GENERATION: 63 patches of ground (XIANGNING_PLACEHOLDER, MONGOLIA_PLACEHOLDER, CHINA_PLACEHOLDER, CORNER_TERRAIN)
7. TERRAIN_GENERATION: 59 patches of ground (PLACEHOLDER_TERRAIN_A, DESERT_MOUNTAIN_TERRAIN, CORNER_TERRAIN, CORNER_BLEND, SHALLOWS, WATER_SHALLOW and 4 more)
8. TERRAIN_GENERATION: 60 patches of ground (WALL_BLEND, CHINA_TERRAIN)
9. TERRAIN_GENERATION: 59 patches of ground (CHINA_TERRAIN, MONGOLIA_TERRAIN, KOREA_TERRAIN, SOUTHERN_TERRAIN, WATER_DEEP)
10. TERRAIN_GENERATION: 56 patches of ground (PLACEHOLDER_TERRAIN_A, WATER_MEDIUM, PLACEHOLDER_TERRAIN_B, WATER_SHALLOW, WATER_DEEP, CHINA_FOREST_EDGE and 2 more)
11. TERRAIN_GENERATION: 51 patches of ground (SNOW_STRONG, SNOW, SNOW_LIGHT, DESERT_MOUNTAIN_TERRAIN)
12. TERRAIN_GENERATION: 52 patches of ground (SNOW_STRONG, SNOW, SNOW_LIGHT, PLACEHOLDER_TERRAIN_A, MONGOLIA_TRANSITION, PLACEHOLDER_TERRAIN_B and 2 more)
13. TERRAIN_GENERATION: 53 patches of ground (PLACEHOLDER_TERRAIN_A, KOREA_TRANSITION, PLACEHOLDER_TERRAIN_B, CHINA_TERRAIN, KOREA_TERRAIN, SOUTHERN_TRANSITION)
14. TERRAIN_GENERATION: 56 patches of ground (PLACEHOLDER_TERRAIN_B, SOUTHERN_TRANSITION, CHINA_TERRAIN, SOUTHERN_TERRAIN, PLACEHOLDER_TERRAIN_A, CLIFF_FOREST and 1 more)
15. TERRAIN_GENERATION: 50 patches of ground (CHINA_TERRAIN, MOUNTAIN_FOREST, CLIFF_FOREST, MOUNTAIN_TERRAIN, MOUNTAIN_TERRAIN_BLEND_C, MOUNTAIN_TERRAIN_BLEND_A and 8 more)
16. TERRAIN_GENERATION: 55 patches of ground (KOREA_FOREST_VARIATION, KOREA_FOREST, SOUTHERN_FOREST_EDGE, SOUTHERN_FOREST, SOUTHERN_FOREST_VARIATION, SOUTHERN_BLEND_A and 17 more)
17. TERRAIN_GENERATION: 58 patches of ground (DESERT_MOUNTAIN_TERRAIN, DESERT_MOUNTAIN_TERRAIN_BLEND_C, DESERT_MOUNTAIN_TERRAIN_BLEND_A, DESERT_MOUNTAIN_TERRAIN_BLEND_B, XIANGNING_TERRAIN, PLACEHOLDER_TERRAIN_A and 15 more)
18. OBJECTS_GENERATION: 20 names (BRIDGE_E_TOP, BRIDGE_E_MIDDLE, BRIDGE_E_BOTTOM, BRIDGE_F_TOP and 16 more); 35 objects (FORTIFIED_WALL, ROCK_A, BRIDGE_F_BOTTOM, BRIDGE_F_TOP, BRIDGE_F_MIDDLE, BRIDGE_E_BOTTOM and 10 more); asks for TERRAIN_DEBUGGING, BLOCKADE_ROCK, ENABLE_RANDOM_BRIDGES, PRELIMINARIES
19. OBJECTS_GENERATION: 11 names (FORAGE_BUSH_PRIMARY_DISTANCE, GOLD_PRIMARY_DISTANCE, STONE_PRIMARY_DISTANCE, HERDABLE_DISTANCE and 7 more); 8 objects (TREE_PINE, TREE_MAPLE_AUTUMN, TREE_PEACH_BLOSSOM, TREE_BAMBOO); asks for NOMAD_START, DEATH_MATCH, INFINITE_RESOURCES, EMPIRE_WARS_MODE
20. OBJECTS_GENERATION: 4 objects (FORAGE_BUSH, PLACEHOLDER_GENERIC); asks for INFINITE_RESOURCES
21. OBJECTS_GENERATION: 4 objects (GOLD, PLACEHOLDER_GENERIC)
22. OBJECTS_GENERATION: 4 objects (GOLD, PLACEHOLDER_GENERIC) (part 2)
23. OBJECTS_GENERATION: 4 objects (GOLD, PLACEHOLDER_GENERIC) (part 3)
24. OBJECTS_GENERATION: 4 objects (GOLD, PLACEHOLDER_GENERIC, STONE)
25. OBJECTS_GENERATION: 3 objects (STONE, PLACEHOLDER_GENERIC, WILD_CHICKEN_BLACK)
26. OBJECTS_GENERATION: 3 objects (WILD_CHICKEN_BROWN, WILD_CHICKEN_WHITE, WILD_CHICKEN_BLACK)
27. OBJECTS_GENERATION: 3 objects (WILD_CHICKEN_BROWN, WILD_CHICKEN_WHITE, HERDABLE_B)
28. OBJECTS_GENERATION: 3 objects (HUNTABLE_B)
29. OBJECTS_GENERATION: 3 objects (HUNTABLE_B) (part 2)
30. OBJECTS_GENERATION: 3 objects (HUNTABLE_B) (part 3)
31. OBJECTS_GENERATION: 3 objects (HUNTABLE_B) (part 4)
32. OBJECTS_GENERATION: 2 objects (HUNTABLE_B, LUREABLE_B)
33. OBJECTS_GENERATION: 5 objects (TIGER, WOLF, PREDATOR_A); asks for DEATH_MATCH
34. OBJECTS_GENERATION: 9 names (FRESHWATER_COUNT, FRESHWATER_ZONE_DISTANCE, FRESHWATER_CAA_A, SALTWATER_COUNT and 5 more); 8 objects (TREE_PINE, TREE_MAPLE_AUTUMN, TREE_BAMBOO, TREE_PEACH_BLOSSOM, BUSH_B, PLACEHOLDER_GENERIC and 2 more); asks for DEATH_MATCH, EXTRA_STUFF, EMPIRE_WARS_MODE, ESCALATION_MODE and 1 more

---

[Next page](brief_v1_04.md)
