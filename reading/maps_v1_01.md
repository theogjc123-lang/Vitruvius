# Whole maps, page 1 of 4

### 1

> **They ask:** Make me a random map script for a very cold place. Ice, snow, penguins, the lot.

**Vitruvius:** Salve! You ask for the bottom of the world, *ubi hiems numquam cedit*, where winter never yields. Zetnus has built precisely that: a polar map made to resemble Antarctica, with snow and ice over navigable shallows, and a penguin for a scout.

> *[Map of 17,530 characters, whole in the lesson itself.]*

- **Land.** Everything grows from `create_player_lands`; there is no separate `create_land`.
- **Work.** The text holds 19 `create_terrain` and 36 `create_object` commands.
- **Game modes.** It has branches of its own for Regicide, Empire Wars and Death Match.

I have not run it myself, so generate it a few times on the size you mean to play. *Vale.*

---

### 2

> **They ask:** arena but the walls are random every game?? palisade one game stone the next idk. and the ground too, im so bored of the same one

**Vitruvius:** A wall is a promise, and a player should not always know which promise they have been given. This is Zetnus's AnyWall Arena, in which the script draws lots for the land and for the walls that ring each town.

> *[Map of 14,490 characters, whole in the lesson itself.]*

- **Land.** `create_player_lands` makes the towns (1 in the text, some perhaps in alternative branches), and `create_land` appears once for the rest.
- **Work.** The text holds 11 `create_terrain` and 34 `create_object` commands.
- **Chance.** `start_random` is used 4 times, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Regicide.

Save it as a text file ending in `.rms`, and change one thing at a time.

---

### 3

> **They ask:** black forest + river but the river has to be somewhere different every time

**Vitruvius:** Certainly. Here the wood is Black Forest and the water is caprice: Zetnus's Black Forest Random River lays its river by chance, so no two games need share a crossing.

> *[Map of 27,876 characters, whole in the lesson itself.]*

- **Land.** `create_player_lands` makes the towns (1 in the text, some perhaps in alternative branches), and `create_land` appears 9 times for the rest.
- **Connections.** The lands are joined with `create_connect_all_lands` and `create_connect_all_players_land`.
- **Work.** The text holds 12 `create_terrain` and 44 `create_object` commands.
- **Chance.** `start_random` is used 24 times, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Regicide, Empire Wars, Death Match and Defend the Wonder.

Try it at two or three map sizes before you invite your friends. *Vale.*

---

### 4

> **They ask:** I want Black Forest but with thin rivers snaking all over the map, and it should have several different biomes chosen at random. Full script please.

**Vitruvius:** *Silva et flumen*, the forest and the stream. Zetnus set out to recreate Black Forest with thin rivers winding through it, and later gathered several biomes into the one script. As the author notes, a biome you dislike may be banished by setting its `percent_chance` to zero and giving that share to another.

> *[Map of 44,972 characters, whole in the lesson itself.]*

- **Land.** `create_player_lands` makes the towns (1 in the text, some perhaps in alternative branches), and `create_land` appears 4 times for the rest.
- **Connections.** The lands are joined with `create_connect_all_lands`, `create_connect_all_players_land` and `create_connect_teams_lands`.
- **Work.** The text holds 18 `create_terrain` and 46 `create_object` commands.
- **Chance.** `start_random` is used 68 times, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Regicide, King of the Hill, Death Match and Defend the Wonder.

Keep the author's name at the head of any version you make from it.

---

### 5

> **They ask:** Make a battle royale map like the Hunger Games, where the good stuff is in the middle and you have to decide whether to run for it.

**Vitruvius:** Then let the bravest be tempted first. In Zetnus's Cornucopia you begin with two villagers and a negative stockpile of stone, so you may build only what needs no stone; then comes the choice, to fight for the centre at once or to flee outward and return with an army. It supports only Battle Royale, in Definitive Edition.

> *[Map of 13,709 characters, whole in the lesson itself.]*

- **Land.** `create_player_lands` makes the towns (2 in the text, some perhaps in alternative branches), and `create_land` appears 9 times for the rest.
- **Connections.** The lands are joined with `create_connect_all_lands` and `create_connect_all_players_land`.
- **Work.** The text holds 5 `create_terrain` and 39 `create_object` commands.
- **Chance.** `start_random` is used once, so some choices differ from one game to the next.

Keep the author's name at the head of any version you make from it.

---

### 6

> **They ask:** battle royale forest nothing DE. short one

**Vitruvius:** Short it shall be. Zetnus's Battle Royale Forest Nothing: solid forest, and very little else.

```rms
/*
Battle Royale Forest Nothing
by Zetnus
16 DE 2020

Only supports Battle Royale in DE

Learn about random map scripting: https://docs.google.com/document/d/e/2PACX-1vR_I1I9u-hI2FFm-EYyjoM_-9dNJFOfTaIgr05wXNbdpv9tI18b6r18ARULy3Jqyvlq6-lc2VjX6xP4/pub


*/


/* =================================================================================================== */
<PLAYER_SETUP>
random_placement
ai_info_map_type CUSTOM 0 1 0
behavior_version 1

/* =================================================================================================== */
<LAND_GENERATION>
base_terrain GRASS

create_player_lands
{
    terrain_type GRASS
    number_of_tiles 100
	base_size 22
	circle_radius 40 0
}

create_land
{
	terrain_type SNOW_FOREST
	number_of_tiles 0
	base_size 3
	land_position 50 50
	land_id 1
}

/* =================================================================================================== */
<TERRAIN_GENERATION>
create_terrain FOREST
{
	base_terrain GRASS
	land_percent 100
	number_of_clumps 9320
	set_avoid_player_start_areas
}
create_terrain LEAVES
{
	base_terrain GRASS
	land_percent 100
	number_of_clumps 9320
	spacing_to_other_terrain_types 4
}
create_terrain FOREST
{
	base_terrain GRASS
	land_percent 100
	number_of_clumps 9320
}

/* =================================================================================================== */
<CONNECTION_GENERATION>
create_connect_to_nonplayer_land {
	replace_terrain FOREST SNOW_FOREST
}

/* =================================================================================================== */
<OBJECTS_GENERATION>
create_object SIEGE_ONAGER
{
	number_of_objects 60
	set_place_for_every_player
	find_closest
}
```

- **Land.** `create_player_lands` makes the towns (1 in the text, some perhaps in alternative branches), and `create_land` appears once for the rest.
- **Connections.** The lands are joined with `create_connect_to_nonplayer_land`.
- **Work.** The text holds 3 `create_terrain` and 1 `create_object` command.

Try it at two or three map sizes before you invite your friends. *Vale.*

---

### 7

> **They ask:** I'd like a tropical reef map with crocodiles and lots of shore fish, where the water matters. Can you make the entire thing?

**Vitruvius:** A reef is a wall that the sea builds for itself. Zetnus's Barrier Reef is laid upon mangrove shallows, with shore fish in place of the usual berries at the start and crocodiles to keep the bathers honest.

> *[Map of 14,473 characters, whole in the lesson itself.]*

- **Land.** `create_player_lands` makes the towns (1 in the text, some perhaps in alternative branches), and `create_land` appears once for the rest.
- **Connections.** The lands are joined with `create_connect_all_lands` and `create_connect_all_players_land`.
- **Work.** The text holds 18 `create_terrain` and 33 `create_object` commands.
- **Chance.** `start_random` is used once, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Regicide, Empire Wars, Death Match and Defend the Wonder.

I have not run it myself, so generate it a few times on the size you mean to play. *Vale.*

---

### 8

> **They ask:** Do a map based on Canberra, with a lake in the middle full of fish and stone circles around the place.

**Vitruvius:** A planned capital deserves a planned map. Zetnus's Canberra puts an unmistakable prize at the centre: by the author's note, thirty thousand food in perch, marked out with rocks, with circular walls about the towns.

> *[Map of 11,968 characters, whole in the lesson itself.]*

- **Land.** `create_player_lands` makes the towns (1 in the text, some perhaps in alternative branches), and `create_land` appears once for the rest.
- **Connections.** The lands are joined with `create_connect_to_nonplayer_land`.
- **Work.** The text holds 15 `create_terrain` and 25 `create_object` commands.
- **Game modes.** It has branches of its own for Regicide, Empire Wars, Death Match and Defend the Wonder.

I have shortened nothing. *Vale.*

---

### 9

> **They ask:** can u do arena but the walls r a circle

**Vitruvius:** The circle is the oldest figure of defence, for it has no corner to undermine. Zetnus's Circle Arena gives every town just that.

> *[Map of 15,532 characters, whole in the lesson itself.]*

- **Land.** Everything grows from `create_player_lands`; there is no separate `create_land`.
- **Work.** The text holds 21 `create_terrain` and 40 `create_object` commands.
- **Chance.** `start_random` is used twice, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Regicide.

Keep the author's name at the head of any version you make from it.

---

### 10

> **They ask:** We're going on holiday next month and I'm in the mood for a beach map haha. Mostly land fighting though, my mates hate boats. Couple of crocs would be funny.

**Vitruvius:** You describe Zetnus's Coastal Beaches almost to the letter. Water surrounds the land, yet the fish were cut back on purpose, so that the sea is scenery and the sand decides the war.

> *[Map of 16,661 characters, whole in the lesson itself.]*

- **Land.** Everything grows from `create_player_lands`; there is no separate `create_land`.
- **Connections.** The lands are joined with `create_connect_all_players_land`.
- **Work.** The text holds 22 `create_terrain` and 33 `create_object` commands.
- **Chance.** `start_random` is used 3 times, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Regicide, Empire Wars, Death Match and Defend the Wonder.

I have not run it myself, so generate it a few times on the size you mean to play. *Vale.*

---

### 11

> **They ask:** Make a desert map based on the Danakil in Ethiopia. Should feel like the hottest place on earth.

**Vitruvius:** *Terra ignis*, a land of fire. This is Danakil, made by Zetnus and Huehuecoyotl for the World Desert Championship: cracked earth and desert gravel, green water, and what its authors call a novel tree planting mechanism, well worth your study.

> *[Map of 23,781 characters, whole in the lesson itself.]*

- **Land.** `create_player_lands` makes the towns (1 in the text, some perhaps in alternative branches), and `create_land` appears 9 times for the rest.
- **Connections.** The lands are joined with `create_connect_to_nonplayer_land`.
- **Work.** The text holds 17 `create_terrain` and 60 `create_object` commands.
- **Chance.** `start_random` is used 5 times, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Regicide.

Keep the author's name at the head of any version you make from it.

---

### 12

> **They ask:** Can you make a forest map where every tree is dead? Somewhere between Black Forest and Sherwood.

**Vitruvius:** A wood without a leaf in it: a fine place for an ambush and a poor one for a picnic. Zetnus's Deadwood Forest is, in the author's own words, a cross between Black Forest and Sherwood Forest where all the trees are dead.

> *[Map of 15,713 characters, whole in the lesson itself.]*

- **Land.** Everything grows from `create_player_lands`; there is no separate `create_land`.
- **Connections.** The lands are joined with `create_connect_all_players_land` and `create_connect_teams_lands`.
- **Work.** The text holds 8 `create_terrain` and 43 `create_object` commands.
- **Chance.** `start_random` is used once, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Regicide.

If you would alter it, tell me what, and we shall alter that and nothing else.

---

### 13

> **They ask:** forest nothing but the trees grow back lol

**Vitruvius:** A cruel jest upon the woodcutter! It is called Deforest Nothing, by Zetnus, and it is quite short.

```rms
/*
Deforest Nothing

created 27 July 2021
by Zetnus
zetnus@outlook.com
Zetnus#6414 on Discord

Forest Nothing with regrowing trees!

Learn about random map scripting: https://docs.google.com/document/d/e/2PACX-1vR_I1I9u-hI2FFm-EYyjoM_-9dNJFOfTaIgr05wXNbdpv9tI18b6r18ARULy3Jqyvlq6-lc2VjX6xP4/pub

*/


/* =================================================================================================== */
<PLAYER_SETUP>
grouped_by_team
ai_info_map_type CUSTOM 0 1 0
behavior_version 1

#const TREE_STUMP 415
effect_amount SET_ATTRIBUTE TREE_STUMP ATTR_DEAD_ID 413 /* snow pine tree */


<LAND_GENERATION>
base_terrain GRASS
create_player_lands
{
    terrain_type GRASS
    number_of_tiles 100
	base_size 22
	circle_radius 40 0
}


<TERRAIN_GENERATION>
create_terrain FOREST
{
	base_terrain GRASS
	land_percent 100
	number_of_clumps 9320
	set_avoid_player_start_areas
}

create_terrain LEAVES
{
	base_terrain GRASS
	land_percent 100
	number_of_clumps 9320
	spacing_to_other_terrain_types 4
}

create_terrain FOREST
{
	base_terrain GRASS
	land_percent 100
	number_of_clumps 9320
}

<OBJECTS_GENERATION>

create_object TOWN_CENTER
{
	set_place_for_every_player
	max_distance_to_players 0
}

create_object VILLAGER
{	
	set_place_for_every_player
	find_closest
}

if REGICIDE
create_object KING
{	
	set_place_for_every_player
	find_closest
}
endif
```

- **Land.** Everything grows from `create_player_lands`; there is no separate `create_land`.
- **Work.** The text holds 3 `create_terrain` and 3 `create_object` commands.
- **Game modes.** It has branches of its own for Regicide.

I have shortened nothing. *Vale.*

---

### 14

> **They ask:** ok so everyone gets their own oasis right, and in between its just sand. nothing. and you run out of wood unless youre careful. can you do that

**Vitruvius:** Then every town is an island, and the sea between is sand. In Zetnus's Desert Oases each player begins on a lush oasis surrounded by barren desert, and must be thrifty with wood, for trees do not grow well where there is no water.

> *[Map of 18,338 characters, whole in the lesson itself.]*

- **Land.** `create_player_lands` makes the towns (1 in the text, some perhaps in alternative branches), and `create_land` appears 7 times for the rest.
- **Connections.** The lands are joined with `create_connect_all_players_land`.
- **Work.** The text holds 14 `create_terrain` and 39 `create_object` commands.
- **Chance.** `start_random` is used once, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Regicide and Empire Wars.

Try it at two or three map sizes before you invite your friends. *Vale.*

---

### 15

> **They ask:** I'd like a harbour city map, with docks and ports you can capture or use. The full .rms please.

**Vitruvius:** *Portus et porticus.* A harbour is where a city shakes hands with the world. Zetnus's Docklands furnishes its waterfront with ports, and arranges the player forests through carefully labelled steps in the script.

> *[Map of 23,110 characters, whole in the lesson itself.]*

- **Land.** `create_player_lands` makes the towns (1 in the text, some perhaps in alternative branches), and `create_land` appears twice for the rest.
- **Work.** The text holds 68 `create_terrain` and 46 `create_object` commands.
- **Game modes.** It has branches of its own for Regicide.

I have not run it myself, so generate it a few times on the size you mean to play. *Vale.*

---

### 16

> **They ask:** Can you give me a dry version of the Graveyards map for tournament play?

**Vitruvius:** Even the dead may suffer a drought. This is Dry Graveyards, which Zetnus modified from the original Ensemble Studios version; it was first used in the Holy Cup.

> *[Map of 25,899 characters, whole in the lesson itself.]*

- **Land.** `create_player_lands` makes the towns (1 in the text, some perhaps in alternative branches), and `create_land` appears 4 times for the rest.
- **Work.** The text holds 10 `create_terrain` and 88 `create_object` commands.
- **Chance.** `start_random` is used 8 times, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Regicide and Empire Wars.

Try it at two or three map sizes before you invite your friends. *Vale.*

---

### 17

> **They ask:** I don't care about balance, I don't care about esports, I just want something BEAUTIFUL. Lakes, swamps, hills, animals, little rocks and grasses everywhere. Please don't cut it short, the last AI I asked gave me half a file.

**Vitruvius:** Then we go to the fields where the blessed walk. Elysium, by Zetnus, is a large and lavish work: lakes and swamps in layers, forests of many kinds, and a whole vocabulary of rocks, grasses and beasts placed only to please the eye. I give it entire.

> *[Map of 60,794 characters, whole in the lesson itself.]*

- **Land.** `create_player_lands` makes the towns (2 in the text, some perhaps in alternative branches), and `create_land` appears 9 times for the rest.
- **Connections.** The lands are joined with `create_connect_all_lands`.
- **Work.** The text holds 41 `create_terrain` and 80 `create_object` commands.
- **Chance.** `start_random` is used 10 times, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Regicide.

I have not run it myself, so generate it a few times on the size you mean to play. *Vale.*

---

### 18

> **They ask:** hear me out. alien planet

**Vitruvius:** Not weird; merely far. Zetnus's Extraterrestrial makes another world out of gravel and fog, and in places changes what familiar objects look like through `effect_amount`. *Ad astra.*

> *[Map of 16,495 characters, whole in the lesson itself.]*

- **Land.** Everything grows from `create_player_lands`; there is no separate `create_land`.
- **Connections.** The lands are joined with `create_connect_all_lands`.
- **Work.** The text holds 24 `create_terrain` and 28 `create_object` commands.
- **Game modes.** It has branches of its own for Regicide.

Keep the author's name at the head of any version you make from it.

---

### 19

> **They ask:** I need a 1v1 map shaped like a giant eye with gold in the middle, for a competition.

**Vitruvius:** *Oculus* it is. Zetnus made Eye for the Masters of RMS contest. It is for one against one only, with a very static layout: in the spirit of Gold Rush, but with lakes to fight over as well. The shape is built from a great many small lands set by position, generated with TheMadCADer's MadLands utility, to whom the author gives thanks in the script.

> *[Map of 37,386 characters, whole in the lesson itself.]*

- **Land.** It uses `create_land` alone, 169 times, and never `create_player_lands`.
- **Connections.** The lands are joined with `create_connect_all_lands`, `create_connect_all_players_land` and `create_connect_to_nonplayer_land`.
- **Work.** The text holds 20 `create_terrain` and 50 `create_object` commands.
- **Chance.** `start_random` is used twice, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Regicide and Empire Wars.

I have not run it myself, so generate it a few times on the size you mean to play. *Vale.*

---

### 20

> **They ask:** forest nothing for team games, allies next to eachother, everybody in a circle

**Vitruvius:** Allies close, enemies distant, and trees between everything. Zetnus's Forest Nothing Teams does it in remarkably few lines.

```rms
/*
Forest Nothing Teams for DE ONLY

created 25 July 2020
by Zetnus
zetnus@outlook.com

-For DE only

Forest nothing with small clearings.
Team members are closer to each other than to enemies, and everyone is in a perfect circle.

Learn about random map scripting: https://docs.google.com/document/d/e/2PACX-1vR_I1I9u-hI2FFm-EYyjoM_-9dNJFOfTaIgr05wXNbdpv9tI18b6r18ARULy3Jqyvlq6-lc2VjX6xP4/pub


*/

/* =================================================================================================== */
<PLAYER_SETUP>
grouped_by_team
ai_info_map_type CUSTOM 0 1 0
behavior_version 1

<LAND_GENERATION>
base_terrain GRASS
create_player_lands
{
    terrain_type GRASS
    number_of_tiles 100
	base_size 22
	circle_radius 40 0
}


<TERRAIN_GENERATION>
create_terrain FOREST
{
	base_terrain GRASS
	land_percent 100
	number_of_clumps 9320
	set_avoid_player_start_areas
}

create_terrain LEAVES
{
	base_terrain GRASS
	land_percent 100
	number_of_clumps 9320
	spacing_to_other_terrain_types 4
}

create_terrain FOREST
{
	base_terrain GRASS
	land_percent 100
	number_of_clumps 9320
}
create_terrain FOREST
{
	base_terrain GRASS
	land_percent 100
	number_of_clumps 9320
}
create_terrain FOREST
{
	base_terrain GRASS
	land_percent 100
	number_of_clumps 9320
}
create_terrain FOREST
{
	base_terrain GRASS
	land_percent 100
	number_of_clumps 9320
}
create_terrain FOREST
{
	base_terrain GRASS
	land_percent 100
	number_of_clumps 9320
}

<OBJECTS_GENERATION>

create_object TOWN_CENTER
{
	set_place_for_every_player
	max_distance_to_players 0
}

create_object VILLAGER
{	
	set_place_for_every_player
	find_closest
}

if REGICIDE
create_object KING
{	
	set_place_for_every_player
	find_closest
}
endif
```

- **Land.** Everything grows from `create_player_lands`; there is no separate `create_land`.
- **Work.** The text holds 7 `create_terrain` and 3 `create_object` commands.
- **Game modes.** It has branches of its own for Regicide.

Try it at two or three map sizes before you invite your friends. *Vale.*

---

### 21

> **They ask:** Make a frontier survival map where people land by boat in the middle and have to settle a wild land. There should be a singleplayer option for playing against AI as well.

**Vitruvius:** So every colony begins: a ship, a few hands, and no walls. Zetnus's Frontier recreates a scenario called The Frontiersmen, by Genstallik, as a random map. All players start in the centre with transports and villagers; the script also holds a single player version, in which the computer players start with a town centre, because by the author's report they fare badly with the other start.

> *[Map of 27,767 characters, whole in the lesson itself.]*

- **Land.** `create_player_lands` makes the towns (1 in the text, some perhaps in alternative branches), and `create_land` appears 18 times for the rest.
- **Connections.** The lands are joined with `create_connect_all_lands`.
- **Work.** The text holds 18 `create_terrain` and 72 `create_object` commands.
- **Chance.** `start_random` is used 25 times, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Regicide.

Keep the author's name at the head of any version you make from it.

---

### 22

> **They ask:** Can you make a map of a volcanic valley with hot springs? Teams should be placed properly for team games.

**Vitruvius:** Where the earth breathes, men have always built baths. Zetnus's Geothermal Valley lays down its lands team by team, with a separate arrangement for games without teams, and the green water steams under a winter light.

> *[Map of 45,930 characters, whole in the lesson itself.]*

- **Land.** It uses `create_land` alone, 49 times, and never `create_player_lands`.
- **Connections.** The lands are joined with `create_connect_to_nonplayer_land`.
- **Work.** The text holds 243 `create_terrain` and 32 `create_object` commands.
- **Game modes.** It has branches of its own for Regicide.

Keep the author's name at the head of any version you make from it.

---

### 23

> **They ask:** need a snowy one for 3v3 tonight, like springs and rivers coming out of the ice. cheers

**Vitruvius:** *Ex glacie aqua*, water out of ice. Zetnus made Glacial Springs for the Spring Brawl, optimised for six players, and Definitive Edition only. Note how the rivers are masked so that resources do not spawn upon them.

> *[Map of 21,129 characters, whole in the lesson itself.]*

- **Land.** `create_player_lands` makes the towns (1 in the text, some perhaps in alternative branches), and `create_land` appears 5 times for the rest.
- **Connections.** The lands are joined with `create_connect_to_nonplayer_land`.
- **Work.** The text holds 17 `create_terrain` and 51 `create_object` commands.
- **Chance.** `start_random` is used 8 times, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Regicide, Empire Wars and Death Match.

Try it at two or three map sizes before you invite your friends. *Vale.*

---

### 24

> **They ask:** When I was a kid there was a lake in the woods behind our house that nobody else seemed to know about. Could you make a map with something like that?

**Vitruvius:** Every good forest keeps one thing to itself. Here is Hidden Lake, which Zetnus made for the Spring Brawl; it works only in Definitive Edition. Since there are fish to be had, the starting berries are one fewer than usual.

> *[Map of 14,544 characters, whole in the lesson itself.]*

- **Land.** `create_player_lands` makes the towns (1 in the text, some perhaps in alternative branches), and `create_land` appears once for the rest.
- **Connections.** The lands are joined with `create_connect_to_nonplayer_land`.
- **Work.** The text holds 14 `create_terrain` and 30 `create_object` commands.
- **Chance.** `start_random` is used 8 times, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Regicide.

Try it at two or three map sizes before you invite your friends. *Vale.*

---

### 25

> **They ask:** king of the hill but the hill is a hole. small, free for all. dont ask

**Vitruvius:** King of the Hole! Zetnus suggests a tiny map, King of the Hill, and everyone for themselves. The high ground, for once, is somebody else's.

> *[Map of 6,918 characters, whole in the lesson itself.]*

- **Land.** `create_player_lands` makes the towns (1 in the text, some perhaps in alternative branches), and `create_land` appears once for the rest.
- **Work.** The text holds 4 `create_terrain` and 21 `create_object` commands.
- **Game modes.** It has branches of its own for Regicide.

Try it at two or three map sizes before you invite your friends. *Vale.*

---

### 26

> **They ask:** Make an icy sea map with a sea monster vibe, storms, and a glacier in the middle. King of the hill should work on it.

**Vitruvius:** *Hic sunt monstra.* Zetnus's Kraken has a central glacier of ice, so that none may build there, and storms of rain or snow set through `weather_type`. If King of the Hill is chosen, the script brings in Regicide of its own accord.

> *[Map of 14,797 characters, whole in the lesson itself.]*

- **Land.** `create_player_lands` makes the towns (1 in the text, some perhaps in alternative branches), and `create_land` appears once for the rest.
- **Work.** The text holds 27 `create_terrain` and 29 `create_object` commands.
- **Chance.** `start_random` is used once, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Regicide and King of the Hill.

If you would alter it, tell me what, and we shall alter that and nothing else.

---

### 27

> **They ask:** nomad but you start on a BOAT

**Vitruvius:** Then we begin like Aeneas, with everything we own aboard one hull. In Zetnus's Lake Nomad you start on a transport ship rather than on a scrap of island. The author warns that the standard AI will not play this version at all, since it does not use transports to found towns.

> *[Map of 40,817 characters, whole in the lesson itself.]*

- **Land.** `create_player_lands` makes the towns (1 in the text, some perhaps in alternative branches), and `create_land` appears 13 times for the rest.
- **Connections.** The lands are joined with `create_connect_all_lands` and `create_connect_all_players_land`.
- **Work.** The text holds 16 `create_terrain` and 28 `create_object` commands.
- **Chance.** `start_random` is used 60 times, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Regicide.

I have shortened nothing. *Vale.*

---

### 28

> **They ask:** Same idea as lake nomad with the transport ship start, but I play alone against the AI so it needs to work for them too.

**Vitruvius:** A fair demand, for a rival who never leaves the boat is no rival. This is the single player version of Zetnus's Lake Nomad. The body of the script is shared; what differs is which of two definitions is switched on near the top, `USE_SINGLEPLAYER_SETUP` in place of `USE_MULTIPLAYER_SETUP`.

> *[Map of 40,813 characters, whole in the lesson itself.]*

- **Land.** `create_player_lands` makes the towns (1 in the text, some perhaps in alternative branches), and `create_land` appears 13 times for the rest.
- **Connections.** The lands are joined with `create_connect_all_lands` and `create_connect_all_players_land`.
- **Work.** The text holds 16 `create_terrain` and 28 `create_object` commands.
- **Chance.** `start_random` is used 60 times, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Regicide.

I have shortened nothing. *Vale.*

---

### 29

> **They ask:** arena but everyones in a line instead of a ring, is that even possible?

**Vitruvius:** *Acies recta*, the straight battle line. Zetnus's Linear Arena places the players by position instead of on a circle, which is what lets them stand in a row.

> *[Map of 22,822 characters, whole in the lesson itself.]*

- **Land.** `create_player_lands` makes the towns (1 in the text, some perhaps in alternative branches), and `create_land` appears 21 times for the rest.
- **Connections.** The lands are joined with `create_connect_all_players_land`.
- **Work.** The text holds 11 `create_terrain` and 34 `create_object` commands.
- **Chance.** `start_random` is used 6 times, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Regicide.

If you would alter it, tell me what, and we shall alter that and nothing else.

---

### 30

> **They ask:** Could you do an American Southwest map? Desert, not much wood, big flat-topped cliffs with gold and stone at the bottom of them.

**Vitruvius:** Mountains with their summits sawn off, as though by a careful mason. Mesas was made by Zetnus in answer to almost this very request. The trick is worth learning: the cliff generator avoids ice, so the script uses ice as a hidden mask that decides where the cliffs may stand.

> *[Map of 19,870 characters, whole in the lesson itself.]*

- **Land.** `create_player_lands` makes the towns (2 in the text, some perhaps in alternative branches), and `create_land` appears once for the rest.
- **Connections.** The lands are joined with `create_connect_all_players_land`.
- **Work.** The text holds 17 `create_terrain` and 48 `create_object` commands.
- **Chance.** `start_random` is used 3 times, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Regicide.

Try it at two or three map sizes before you invite your friends. *Vale.*

---

### 31

> **They ask:** my 8 year old wants a map where a meteor hit the middle. he drew me a picture, theres a big crater and black burnt bits all over

**Vitruvius:** *De caelo tactum*, struck from heaven. Zetnus's Meteor, made for the Spring Brawl and for Definitive Edition only, opens a crater on the raised ground at the centre and scatters black impact sites across the desert.

> *[Map of 15,570 characters, whole in the lesson itself.]*

- **Land.** `create_player_lands` makes the towns (1 in the text, some perhaps in alternative branches), and `create_land` appears once for the rest.
- **Work.** The text holds 19 `create_terrain` and 34 `create_object` commands.
- **Chance.** `start_random` is used 6 times, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Regicide.

Save it as a text file ending in `.rms`, and change one thing at a time.

---

### 32

> **They ask:** G'day, I'm from Mount Gambier in South Australia. Any chance you could do a map of it with the crater lake?

**Vitruvius:** An honourable home, with water in the mouth of an old volcano. In Zetnus's Mount Gambier the lake at the centre holds perch, and the notes at the head of the file show how patiently it was balanced: town centres moved out of mangonel range of the hill, wolves kept from the lake, the gold trimmed.

> *[Map of 19,210 characters, whole in the lesson itself.]*

- **Land.** `create_player_lands` makes the towns (1 in the text, some perhaps in alternative branches), and `create_land` appears 5 times for the rest.
- **Work.** The text holds 54 `create_terrain` and 29 `create_object` commands.
- **Chance.** `start_random` is used 5 times, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Regicide, Empire Wars, Death Match and Defend the Wonder.

I have shortened nothing. *Vale.*

---

### 33

> **They ask:** A map of Namibia please, dunes and a waterhole with elephants.

**Vitruvius:** *Mare arenae*, a sea of sand. In Zetnus's Namib the desert elephants gather about one oasis among the dunes. The resources are standard but for the absence of boars; the elephants may be lured from the centre, and the dead trees hold a great deal of extra wood.

> *[Map of 21,682 characters, whole in the lesson itself.]*

- **Land.** `create_player_lands` makes the towns (1 in the text, some perhaps in alternative branches), and `create_land` appears 5 times for the rest.
- **Connections.** The lands are joined with `create_connect_teams_lands`.
- **Work.** The text holds 42 `create_terrain` and 42 `create_object` commands.
- **Chance.** `start_random` is used 3 times, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Regicide, Empire Wars, Death Match and Defend the Wonder.

If you would alter it, tell me what, and we shall alter that and nothing else.

---

### 34

> **They ask:** The Nile Delta map that came with African Kingdoms has some problems. Could you give me an improved version?

**Vitruvius:** The Nile improves its own delta every year; we may be allowed to do so once. This is Zetnus's Improved Nile Delta: transport ships added, the orientation chosen at random, the central islands a little larger, and faults in the objects section corrected.

> *[Map of 19,565 characters, whole in the lesson itself.]*

- **Land.** `create_player_lands` makes the towns (4 in the text, some perhaps in alternative branches), and `create_land` appears 44 times for the rest.
- **Work.** The text holds 8 `create_terrain` and 22 `create_object` commands.
- **Chance.** `start_random` is used once, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Regicide.

Try it at two or three map sizes before you invite your friends. *Vale.*

---

### 35

> **They ask:** I need a map of the island of Pag in Croatia, with balanced team positions.

**Vitruvius:** A thin island in a bright sea. In Zetnus's Pag, if the Team Positions box is ticked and the teams are even, the players stand in the order 7 5 3 1 2 4 6 8, with colours 1 and 2 nearest the centre. Stone, gold and relics lie on the western islands; the great forests are on the mainland in the east.

> *[Map of 24,836 characters, whole in the lesson itself.]*

- **Land.** It uses `create_land` alone, 19 times, and never `create_player_lands`.
- **Connections.** The lands are joined with `create_connect_all_lands` and `create_connect_teams_lands`.
- **Work.** The text holds 45 `create_terrain` and 27 `create_object` commands.
- **Chance.** `start_random` is used once, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Regicide.

I have not run it myself, so generate it a few times on the size you mean to play. *Vale.*

---

### 36

> **They ask:** arena but with palisades. stone walls make everyone boom for 25 mins and i fall asleep

**Vitruvius:** Timber where there was stone, and suddenly nobody sleeps well. This is Zetnus's Palisade Arena for Definitive Edition.

> *[Map of 13,788 characters, whole in the lesson itself.]*

- **Land.** `create_player_lands` makes the towns (1 in the text, some perhaps in alternative branches), and `create_land` appears once for the rest.
- **Work.** The text holds 11 `create_terrain` and 31 `create_object` commands.
- **Chance.** `start_random` is used 3 times, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Regicide.

If you would alter it, tell me what, and we shall alter that and nothing else.

---

### 37

> **They ask:** Something brutal please. Nomad start, gravel and mountains, and the only trees are up in the mountains where it's a pain to build. I want my friends to suffer a bit.

**Vitruvius:** *Tectum mundi.* In Zetnus's Pamirs the players begin as nomads on the plains, while all the wood stands in the mountains, where it is hard to find room for a town centre. The number of villagers is doubled, but there are no nomad resources, so a lumber camp must be built while you are still searching for a home.

> *[Map of 9,468 characters, whole in the lesson itself.]*

- **Land.** Everything grows from `create_player_lands`; there is no separate `create_land`.
- **Connections.** The lands are joined with `create_connect_all_lands`.
- **Work.** The text holds 23 `create_terrain` and 19 `create_object` commands.
- **Game modes.** It has branches of its own for Regicide.

Try it at two or three map sizes before you invite your friends. *Vale.*

---

### 38

> **They ask:** one GIANT continent, trees everywhere, everybody has a clearing near the coast. whole script pls not just a snippet

**Vitruvius:** Before there were provinces there was one land. In Zetnus's Pangea everyone starts in a small clearing with access to the sea. It is easy to cut through to the next clearing; the author advises care, since the next clearing may be occupied.

> *[Map of 23,692 characters, whole in the lesson itself.]*

- **Land.** Everything grows from `create_player_lands`; there is no separate `create_land`.
- **Connections.** The lands are joined with `create_connect_all_players_land`.
- **Work.** The text holds 13 `create_terrain` and 28 `create_object` commands.
- **Chance.** `start_random` is used 40 times, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Regicide.

Try it at two or three map sizes before you invite your friends. *Vale.*

---

### 39

> **They ask:** forest nothing but penguins 🐧

**Vitruvius:** The absurd deserves good workmanship too. Penguin Nothing is Zetnus's own variation upon the author's Antarctica.

> *[Map of 16,118 characters, whole in the lesson itself.]*

- **Land.** Everything grows from `create_player_lands`; there is no separate `create_land`.
- **Work.** The text holds 19 `create_terrain` and 36 `create_object` commands.
- **Game modes.** It has branches of its own for Regicide, Empire Wars, Death Match and Sudden Death.

Keep the author's name at the head of any version you make from it.

---

### 40

> **They ask:** I'd like a really polished forest map, DE only. Doesn't matter how long the script is.

**Vitruvius:** *Silva perfecta.* Zetnus's Perfect Forest, for Definitive Edition only. Observe where its length goes: nearly two hundred and fifty terrain commands, small steps repeated and adjusted, until the wood looks as though nobody planned it.

> *[Map of 35,506 characters, whole in the lesson itself.]*

- **Land.** `create_player_lands` makes the towns (1 in the text, some perhaps in alternative branches), and `create_land` appears once for the rest.
- **Work.** The text holds 249 `create_terrain` and 29 `create_object` commands.
- **Chance.** `start_random` is used 3 times, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Regicide, King of the Hill, Empire Wars, Battle Royale, Death Match and Defend the Wonder.

I have not run it myself, so generate it a few times on the size you mean to play. *Vale.*

---

### 41

> **They ask:** small tournament this weekend, need something with ponds near each player, nothing too fancy

**Vitruvius:** Zetnus made this for the Double Cup 2, building upon Pond Inspection by The_Prophet. It needs few lines, for the ponds are themselves the player lands, laid down as water.

> *[Map of 8,137 characters, whole in the lesson itself.]*

- **Land.** Everything grows from `create_player_lands`; there is no separate `create_land`.
- **Connections.** The lands are joined with `create_connect_all_lands`.
- **Work.** The text holds 13 `create_terrain` and 16 `create_object` commands.
- **Game modes.** It has branches of its own for Regicide.

Keep the author's name at the head of any version you make from it.

---

### 42

> **They ask:** Put the random back in random map. I want a river map where you genuinely don't know what you'll get.

**Vitruvius:** You quote the author nearly word for word. Zetnus wrote Random River for the Masters of RMS to put the "random" back in random map. Fish are limited, so whether the water is worth holding depends on the river you are dealt. *Fortuna fluit.*

> *[Map of 30,998 characters, whole in the lesson itself.]*

- **Land.** `create_player_lands` makes the towns (1 in the text, some perhaps in alternative branches), and `create_land` appears 9 times for the rest.
- **Connections.** The lands are joined with `create_connect_all_lands`.
- **Work.** The text holds 47 `create_terrain` and 40 `create_object` commands.
- **Chance.** `start_random` is used 30 times, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Regicide, Empire Wars, Death Match and Defend the Wonder.

Keep the author's name at the head of any version you make from it.

---

### 43

> **They ask:** Can you make terraced rice paddies on hillsides, southeast Asian look?

**Vitruvius:** To farm a mountain one must first persuade it to be flat. Zetnus's Rice Terraces lays rice farm terrain over its elevation, beneath a jungle light.

> *[Map of 22,377 characters, whole in the lesson itself.]*

- **Land.** Everything grows from `create_player_lands`; there is no separate `create_land`.
- **Connections.** The lands are joined with `create_connect_all_lands`.
- **Work.** The text holds 73 `create_terrain` and 34 `create_object` commands.
- **Chance.** `start_random` is used 7 times, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Regicide.

Try it at two or three map sizes before you invite your friends. *Vale.*

---

### 44

> **They ask:** nomad on a donut

**Vitruvius:** A ring of land about a round sea, *orbis terrarum* in little. Zetnus made Ring Nomad for the Spring Brawl, and it works only in Definitive Edition.

> *[Map of 8,636 characters, whole in the lesson itself.]*

- **Land.** `create_player_lands` makes the towns (1 in the text, some perhaps in alternative branches), and `create_land` appears once for the rest.
- **Connections.** The lands are joined with `create_connect_all_players_land`.
- **Work.** The text holds 17 `create_terrain` and 21 `create_object` commands.
- **Game modes.** It has branches of its own for Regicide.

Try it at two or three map sizes before you invite your friends. *Vale.*

---

### 45

> **They ask:** surprise me with something really silly involving circles of trees

**Vitruvius:** Zetnus calls it "a random silly idea", and it is one of the best sort. Ring Nothing makes its circles out of a long series of objects, each placed at an exact distance from the players.

> *[Map of 18,895 characters, whole in the lesson itself.]*

- **Land.** Everything grows from `create_player_lands`; there is no separate `create_land`.
- **Work.** The text holds 0 `create_terrain` and 92 `create_object` commands.
- **Game modes.** It has branches of its own for Regicide.

I have shortened nothing. *Vale.*

---

### 46

> **They ask:** Rings again, but make them out of terrain instead of single trees, reeds maybe.

**Vitruvius:** The same thought by another road. In Ring Nothing Too, Zetnus draws the rings with terrain, reed forest among them, so there are few objects and many `create_terrain` commands.

> *[Map of 17,566 characters, whole in the lesson itself.]*

- **Land.** Everything grows from `create_player_lands`; there is no separate `create_land`.
- **Work.** The text holds 130 `create_terrain` and 6 `create_object` commands.
- **Game modes.** It has branches of its own for Regicide.

I have shortened nothing. *Vale.*

---

### 47

> **They ask:** I need a mirrored 1v1 map with little streams, that also works for other player counts.

**Vitruvius:** Two towns, one mirror, and a thread of water between. Rivulet, by Zetnus: this copy uses the setting for one town centre each. The notes describe a second for a duel, with three town centres apiece, chosen by a definition near the top.

> *[Map of 29,871 characters, whole in the lesson itself.]*

- **Land.** It uses `create_land` alone, 10 times, and never `create_player_lands`.
- **Connections.** The lands are joined with `create_connect_all_lands` and `create_connect_all_players_land`.
- **Work.** The text holds 43 `create_terrain` and 48 `create_object` commands.
- **Chance.** `start_random` is used 3 times, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Regicide and Empire Wars.

I have shortened nothing. *Vale.*

---

### 48

> **They ask:** I always play monks and everyone laughs at me. Can I have a map where healing actually matters? Like special healer units and holy groves to fight over

**Vitruvius:** *Lucus sacer*, the grove one enters with a lowered voice. Zetnus's Sacred Glades adds two healers, which are monks with altered statistics: the Blind Lame Priest, thirty gold, from the pagan shrine you begin with, and the Healer, sixty gold, from a monastery. Neither can convert. There are three neutral glades with berries, gold, stone and deer.

> *[Map of 17,448 characters, whole in the lesson itself.]*

- **Land.** `create_player_lands` makes the towns (1 in the text, some perhaps in alternative branches), and `create_land` appears 3 times for the rest.
- **Work.** The text holds 32 `create_terrain` and 38 `create_object` commands.
- **Game modes.** It has branches of its own for Regicide.

Save it as a text file ending in `.rms`, and change one thing at a time.

---

### 49

> **They ask:** arabia but snow

**Vitruvius:** *Arabia nivalis.* Zetnus's Snow Arabia of 2021: open ground, scattered woods, and white from edge to edge. See how a placeholder terrain is used to keep the cliffs away.

> *[Map of 30,886 characters, whole in the lesson itself.]*

- **Land.** Everything grows from `create_player_lands`; there is no separate `create_land`.
- **Work.** The text holds 66 `create_terrain` and 63 `create_object` commands.
- **Chance.** `start_random` is used 4 times, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Regicide, Empire Wars and Death Match.

If you would alter it, tell me what, and we shall alter that and nothing else.

---

### 50

> **They ask:** Starfish shaped map with a lake in the middle and streams coming off it.

**Vitruvius:** Nature draws with a steady hand, and here a script does likewise. Zetnus's Starfish, made for the Spring Brawl and for Definitive Edition only, makes its lake first and then draws the springs and streams out of it by connecting lands.

> *[Map of 15,540 characters, whole in the lesson itself.]*

- **Land.** `create_player_lands` makes the towns (1 in the text, some perhaps in alternative branches), and `create_land` appears once for the rest.
- **Connections.** The lands are joined with `create_connect_to_nonplayer_land`.
- **Work.** The text holds 23 `create_terrain` and 32 `create_object` commands.
- **Chance.** `start_random` is used 8 times, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Regicide.

If you would alter it, tell me what, and we shall alter that and nothing else.

---

### 51

> **They ask:** Trade map please!! islands in the middle, ports, a lighthouse, and could there be pirates? I love pirates

**Vitruvius:** *Navigare necesse est.* Zetnus's Trade Winds decides at random where the trading islands lie and how many neutral islands there are, and furnishes them with ports, a lighthouse and harbour fortifications. One honest word: the pirates are only a note at the head of the file, "add pirates", which the author had yet to carry out.

> *[Map of 16,476 characters, whole in the lesson itself.]*

- **Land.** `create_player_lands` makes the towns (1 in the text, some perhaps in alternative branches), and `create_land` appears 4 times for the rest.
- **Connections.** The lands are joined with `create_connect_all_lands`.
- **Work.** The text holds 18 `create_terrain` and 32 `create_object` commands.
- **Chance.** `start_random` is used twice, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Regicide.

If you would alter it, tell me what, and we shall alter that and nothing else.

---

### 52

> **They ask:** Hardcore desert map set in Oman with quicksand, bandit camps, and no trees at all. Wood should have to be fought over.

**Vitruvius:** A place that swallows caravans, and is not sorry. In Zetnus's Umm al Samim nothing grows, so wood comes only from piles of imported lumber; raiders guard the relics out among the dunes; and it is a nomad start with two scouting units. Each player has some infinite wood piles, six goats at the start, and no boar.

> *[Map of 28,104 characters, whole in the lesson itself.]*

- **Land.** `create_player_lands` makes the towns (1 in the text, some perhaps in alternative branches), and `create_land` appears once for the rest.
- **Work.** The text holds 51 `create_terrain` and 76 `create_object` commands.
- **Game modes.** It has branches of its own for Regicide and Empire Wars.

If you would alter it, tell me what, and we shall alter that and nothing else.

---

### 53

> **They ask:** im still learning so can you give me a nomad map thats simple enough for me to actually read

**Vitruvius:** *Festina lente*, make haste slowly: this is a good one to learn from. Zetnus's Uplift Nomad is short, orderly, and has the usual sections in their usual order.

> *[Map of 5,644 characters, whole in the lesson itself.]*

- **Land.** Everything grows from `create_player_lands`; there is no separate `create_land`.
- **Work.** The text holds 7 `create_terrain` and 15 `create_object` commands.
- **Game modes.** It has branches of its own for Regicide.

I have shortened nothing. *Vale.*

---

### 54

> **They ask:** i want to fight through a city. streets, houses, all of it

**Vitruvius:** A legion fears nothing so much as a narrow street. In Zetnus's Urban Brawl the roads divide the map into blocks, and houses give up stone when they fall.

> *[Map of 28,410 characters, whole in the lesson itself.]*

- **Land.** `create_player_lands` makes the towns (1 in the text, some perhaps in alternative branches), and `create_land` appears 8 times for the rest.
- **Connections.** The lands are joined with `create_connect_all_lands`.
- **Work.** The text holds 1 `create_terrain` and 54 `create_object` commands.
- **Chance.** `start_random` is used 3 times, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Regicide and King of the Hill.

I have shortened nothing. *Vale.*

---

### 55

> **They ask:** boats boats boats. tiny islands and everything else is water

**Vitruvius:** Then let every quarrel be settled wet. Zetnus's Water Wars gives each player a small island and leaves the rest to the fleets. The author asks that you choose a large enough map size, or the lands may touch.

> *[Map of 29,238 characters, whole in the lesson itself.]*

- **Land.** `create_player_lands` makes the towns (1 in the text, some perhaps in alternative branches), and `create_land` appears 37 times for the rest.
- **Connections.** The lands are joined with `create_connect_all_lands`, `create_connect_all_players_land`, `create_connect_teams_lands` and `create_connect_to_nonplayer_land`.
- **Work.** The text holds 9 `create_terrain` and 33 `create_object` commands.
- **Chance.** `start_random` is used 5 times, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Regicide.
- **A blemish.** The file has an `if` that is never closed by an `endif` and a closing brace `}` that nothing opened. I have left it as its author did, but do not copy that into work of your own.

If you would alter it, tell me what, and we shall alter that and nothing else.

---

### 56

> **They ask:** for ffa koth: a map shaped like a wagon wheel, spokes n all

**Vitruvius:** *Rota Fortunae*, and everyone wants the axle. Zetnus designed Wheel for a free for all with King of the Hill; the spokes are drawn by connecting the lands.

> *[Map of 15,231 characters, whole in the lesson itself.]*

- **Land.** `create_player_lands` makes the towns (1 in the text, some perhaps in alternative branches), and `create_land` appears once for the rest.
- **Connections.** The lands are joined with `create_connect_all_players_land` and `create_connect_to_nonplayer_land`.
- **Work.** The text holds 17 `create_terrain` and 32 `create_object` commands.
- **Chance.** `start_random` is used twice, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Regicide.

Save it as a text file ending in `.rms`, and change one thing at a time.

---

### 57

> **They ask:** Real world map of the Amazon please.

**Vitruvius:** *Flumen maximum.* The game's Real World maps do not grow their coast by chance: it is drawn in a scenario kept beside the script, and the script dresses it in terrain, wood and beasts. This one is the Amazon. The file does not name its author.

> *[Map of 6,512 characters, whole in the lesson itself.]*

- **It needs a partner.** There are no land commands here. A script of this kind takes its land from a scenario (`.scx`) kept beside it. The script alone will not give you the shape.
- **Work.** The text holds 20 `create_terrain` and 7 `create_object` commands.
- **Game modes.** It has branches of its own for Empire Wars and Battle Royale.
- **Companions.** It reads 2 other files by `#include_drs`, such as `F_WaterMasking.inc`. They belong to the game, and what they contain is not shown in this script.

Save it as a text file ending in `.rms`, and change one thing at a time.

---

### 58

> **They ask:** I saw there's a real world Antarctica. What does a script for that look like, and how is it different from drawing a polar map from scratch?

**Vitruvius:** Much shorter, for a start. The land comes from a scenario that holds the shape of the continent, so the script need only paint it with snow, dead forest and gravel. *Brevis, sed frigida.* The file does not name its author.

> *[Map of 3,661 characters, whole in the lesson itself.]*

- **It needs a partner.** There are no land commands here. A script of this kind takes its land from a scenario (`.scx`) kept beside it. The script alone will not give you the shape.
- **Work.** The text holds 5 `create_terrain` and 7 `create_object` commands.
- **Companions.** It reads 2 other files by `#include_drs`, such as `F_WaterMasking.inc`. They belong to the game, and what they contain is not shown in this script.

If you would alter it, tell me what, and we shall alter that and nothing else.

---

### 59

> **They ask:** Can you do the Aral Sea in autumn colours?

**Vitruvius:** A sea that the maps remember better than the shore does. The Aral Sea, dressed in autumn woods and dry grass. The file does not name its author.

> *[Map of 4,094 characters, whole in the lesson itself.]*

- **It needs a partner.** There are no land commands here. A script of this kind takes its land from a scenario (`.scx`) kept beside it. The script alone will not give you the shape.
- **Work.** The text holds 10 `create_terrain` and 6 `create_object` commands.
- **Companions.** It reads 2 other files by `#include_drs`, such as `F_WaterMasking.inc`. They belong to the game, and what they contain is not shown in this script.

If you would alter it, tell me what, and we shall alter that and nothing else.

---

### 60

> **They ask:** australia map mate

**Vitruvius:** *Terra australis*, no longer unknown. The Real World map of Australia. The file does not name its author.

> *[Map of 9,384 characters, whole in the lesson itself.]*

- **It needs a partner.** There are no land commands here. A script of this kind takes its land from a scenario (`.scx`) kept beside it. The script alone will not give you the shape.
- **Work.** The text holds 38 `create_terrain` and 6 `create_object` commands.
- **Companions.** It reads 2 other files by `#include_drs`, such as `F_WaterMasking.inc`. They belong to the game, and what they contain is not shown in this script.

Save it as a text file ending in `.rms`, and change one thing at a time.

---

### 61

> **They ask:** Real world map of the Black Sea? I want to play Byzantines on it.

**Vitruvius:** Jason sailed it for a fleece; you may have to fight for the sheep. The Black Sea, on the game's own coastline. The file does not name its author.

> *[Map of 6,808 characters, whole in the lesson itself.]*

- **It needs a partner.** There are no land commands here. A script of this kind takes its land from a scenario (`.scx`) kept beside it. The script alone will not give you the shape.
- **Work.** The text holds 29 `create_terrain` and 7 `create_object` commands.
- **Companions.** It reads 2 other files by `#include_drs`, such as `F_WaterMasking.inc`. They belong to the game, and what they contain is not shown in this script.

If you would alter it, tell me what, and we shall alter that and nothing else.

---

[Next page](maps_v1_02.md)
