# Whole maps, the longest, page 1 of 1

### 1

> **They ask:** whats the most insane map script you know of that still works. like the longest most ridiculous one. bonus points if theres sheep

**Vitruvius:** You ask for a cathedral, and it happens to be full of sheep. This is Sheepfold, the version Zetnus made for the Grand Melee 1. It has well over a thousand lands placed one by one; that is how a script draws an exact shape. Nothing has been left out.

> *[Map of 187,600 characters, whole in the lesson itself.]*

- **Land.** `create_player_lands` makes the towns (1 in the text, some perhaps in alternative branches), and `create_land` appears 1573 times for the rest.
- **Connections.** The lands are joined with `create_connect_all_players_land`.
- **Work.** The text holds 138 `create_terrain` and 84 `create_object` commands.
- **Chance.** `start_random` is used 4 times, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Regicide and Empire Wars.

I have not run it myself, so generate it a few times on the size you mean to play. *Vale.*

---

### 2

> **They ask:** I want a real world map with way more detail than the old ones. Manchuria, Korea, the Mongol steppe, the Wall. Put everything in.

**Vitruvius:** *Nihil omittam*, I shall omit nothing. Manchuria, by Forgotten Empires, shows how far the Real World form has come: where the old ones are a page or two, this one names region after region with placeholder terrains and dresses each apart.

> *[Map of 225,791 characters, whole in the lesson itself.]*

- **It needs a partner.** There are no land commands here. A script of this kind takes its land from a scenario (`.scx`) kept beside it. The script alone will not give you the shape.
- **Work.** The text holds 899 `create_terrain` and 99 `create_object` commands.
- **Chance.** `start_random` is used 15 times, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Death Match.
- **Companions.** It reads 39 other files by `#include_drs`, such as `includes/themes.inc`. They belong to the game, and what they contain is not shown in this script.

I have not run it myself, so generate it a few times on the size you mean to play. *Vale.*

---

### 3

> **They ask:** I want a big detailed map where everyone starts on high ground and has walls, with loads of options like nomad and empire wars supported.

**Vitruvius:** *Acclivitas*, the upward slope; Caesar uses the very word for hills he would rather not have climbed. Acclivity, by Chrazini, is a full-scale modern script in which the settings, the constants and every game mode live in the one file.

> *[Map of 176,497 characters, whole in the lesson itself.]*

- **Land.** `create_player_lands` makes the towns (1 in the text, some perhaps in alternative branches), and `create_land` appears once for the rest.
- **Connections.** The lands are joined with `create_connect_all_lands` and `create_connect_all_players_land`.
- **Work.** The text holds 198 `create_terrain` and 183 `create_object` commands.
- **Chance.** `start_random` is used 12 times, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Regicide, Empire Wars, Death Match and Antiquity Mode.

If you would alter it, tell me what, and we shall alter that and nothing else.

---

### 4

> **They ask:** A map that looks like a war already happened there. Ruined roads, burnt woods, outposts.

**Vitruvius:** *Post bellum.* Aftermath, by Chrazini, lays broken road under your town and sets a ring of outpost sites on raised ground about the middle.

> *[Map of 213,474 characters, whole in the lesson itself.]*

- **Land.** `create_player_lands` makes the towns (2 in the text, some perhaps in alternative branches), and `create_land` appears 38 times for the rest.
- **Connections.** The lands are joined with `create_connect_all_lands`.
- **Work.** The text holds 234 `create_terrain` and 214 `create_object` commands.
- **Chance.** `start_random` is used 13 times, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Regicide, Empire Wars and Death Match.

Save it as a text file ending in `.rms`, and change one thing at a time.

---

### 5

> **They ask:** A huge battle royale map on a frozen lake, with camps to raid.

**Vitruvius:** In 1242 the ice at Lake Peipus was said to have given way beneath the knights; tread lightly. Battle on the Ice is very long, because every camp is placed by hand where the players cannot see it from their start. The file does not name its author.

> *[Map of 145,281 characters, whole in the lesson itself.]*

- **Land.** `create_player_lands` makes the towns (1 in the text, some perhaps in alternative branches), and `create_land` appears 109 times for the rest.
- **Work.** The text holds 72 `create_terrain` and 374 `create_object` commands.
- **Chance.** `start_random` is used 7 times, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Regicide.
- **Companions.** It reads 1 other file by `#include_drs`, `BR_conditions.inc`. It belongs to the game, and what they contain is not shown in this script.

I have not run it myself, so generate it a few times on the size you mean to play. *Vale.*

---

### 6

> **They ask:** Battle royale: the fall of Rome.

**Vitruvius:** You ask a Roman for this? Very well; I shall be brave. Fall of Rome fills its map with camps, each set out of sight of the starting places. Hundreds of objects, and not one omitted. The file does not name its author.

> *[Map of 164,127 characters, whole in the lesson itself.]*

- **Land.** `create_player_lands` makes the towns (1 in the text, some perhaps in alternative branches), and `create_land` appears 108 times for the rest.
- **Work.** The text holds 78 `create_terrain` and 461 `create_object` commands.
- **Chance.** `start_random` is used 7 times, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Regicide.
- **Companions.** It reads 1 other file by `#include_drs`, `BR_conditions.inc`. It belongs to the game, and what they contain is not shown in this script.

I have shortened nothing. *Vale.*

---

### 7

> **They ask:** Civil engineer here. I would like canals. Proper ones, in a proper pattern, evenly spaced. I do not mind how long the script is.

**Vitruvius:** A canal is a river that has learned manners. Canals, by Forgotten Empires, sets down more than two hundred and fifty lands in exact places and then joins the zones between them.

> *[Map of 110,348 characters, whole in the lesson itself.]*

- **Land.** `create_player_lands` makes the towns (1 in the text, some perhaps in alternative branches), and `create_land` appears 261 times for the rest.
- **Connections.** The lands are joined with `create_connect_land_zones`.
- **Work.** The text holds 148 `create_terrain` and 8 `create_object` commands.
- **Chance.** `start_random` is used 3 times, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Death Match.
- **Companions.** It reads 42 other files by `#include_drs`, such as `includes/scaling.inc`. They belong to the game, and what they contain is not shown in this script.

Save it as a text file ending in `.rms`, and change one thing at a time.

---

### 8

> **They ask:** African savannah with cliffs hemming everything in, and support for all the game modes.

**Vitruvius:** Nature's own masonry. Cliffbound by Forgotten Empires puts cracked desert and water at the centre, savannah and acacia round about, and cliffs between.

> *[Map of 181,359 characters, whole in the lesson itself.]*

- **Land.** `create_player_lands` makes the towns (1 in the text, some perhaps in alternative branches), and `create_land` appears once for the rest.
- **Work.** The text holds 78 `create_terrain` and 241 `create_object` commands.
- **Chance.** `start_random` is used 19 times, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Regicide, Empire Wars and Death Match.

I have not run it myself, so generate it a few times on the size you mean to play. *Vale.*

---

### 9

> **They ask:** Desert outside, but green in the middle with springs.

**Vitruvius:** *Fons vitae.* Dunesprings by Forgotten Empires: sand at the rim, grass within, and ponds at the heart. A long script, for it carries the full machinery of the modes with it.

> *[Map of 197,082 characters, whole in the lesson itself.]*

- **Land.** `create_player_lands` makes the towns (1 in the text, some perhaps in alternative branches), and `create_land` appears 13 times for the rest.
- **Work.** The text holds 90 `create_terrain` and 231 `create_object` commands.
- **Chance.** `start_random` is used 19 times, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Regicide, Empire Wars and Death Match.

If you would alter it, tell me what, and we shall alter that and nothing else.

---

### 10

> **They ask:** Jungle map where each player is enclosed, with mangrove corners.

**Vitruvius:** Privacy, until the rams arrive. Enclosed, by Chrazini, shuts its corners behind mangrove swamp and fills the rest with rainforest.

> *[Map of 160,522 characters, whole in the lesson itself.]*

- **Land.** `create_player_lands` makes the towns (1 in the text, some perhaps in alternative branches), and `create_land` appears 5 times for the rest.
- **Connections.** The lands are joined with `create_connect_all_lands`.
- **Work.** The text holds 25 `create_terrain` and 197 `create_object` commands.
- **Chance.** `start_random` is used 16 times, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Regicide, Empire Wars and Death Match.

I have not run it myself, so generate it a few times on the size you mean to play. *Vale.*

---

### 11

> **They ask:** VOLCANO. in the middle. full script

**Vitruvius:** Pliny the Elder sailed toward one; the Younger wrote it down from a safe distance. Take the nephew's part. Eruption, by Chrazini, sets the volcano in the midst upon land raised to heights of twelve and sixteen, with grass and snow among its terrains.

> *[Map of 164,139 characters, whole in the lesson itself.]*

- **Land.** `create_player_lands` makes the towns (1 in the text, some perhaps in alternative branches), and `create_land` appears twice for the rest.
- **Connections.** The lands are joined with `create_connect_all_lands`.
- **Work.** The text holds 25 `create_terrain` and 198 `create_object` commands.
- **Chance.** `start_random` is used 12 times, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Regicide, King of the Hill, Empire Wars, Death Match and Antiquity Mode.

If you would alter it, tell me what, and we shall alter that and nothing else.

---

### 12

> **They ask:** Frozen lake map where the towns are by icy shallows, big modern script.

**Vitruvius:** The fish are fresh, at least. Frigid Lake, by Chrazini, sets shallows at the centre and snow-dressed autumn woods around.

> *[Map of 167,901 characters, whole in the lesson itself.]*

- **Land.** `create_player_lands` makes the towns (1 in the text, some perhaps in alternative branches), and `create_land` appears once for the rest.
- **Connections.** The lands are joined with `create_connect_all_lands`.
- **Work.** The text holds 25 `create_terrain` and 205 `create_object` commands.
- **Chance.** `start_random` is used 12 times, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Regicide, King of the Hill, Empire Wars and Death Match.

Keep the author's name at the head of any version you make from it.

---

### 13

> **They ask:** Savannah towns around the edge, central island, mangroves, dragon trees. Go big.

**Vitruvius:** *Magnum opus* requested, *magnum opus* delivered. Golden Stream by Forgotten Empires, with an island in the middle and mangrove along the water.

> *[Map of 202,976 characters, whole in the lesson itself.]*

- **Land.** `create_player_lands` makes the towns (3 in the text, some perhaps in alternative branches), and `create_land` appears once for the rest.
- **Work.** The text holds 211 `create_terrain` and 222 `create_object` commands.
- **Chance.** `start_random` is used 19 times, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Regicide, Empire Wars and Death Match.

If you would alter it, tell me what, and we shall alter that and nothing else.

---

### 14

> **They ask:** greenland! with the ice floating around

**Vitruvius:** Named by a man selling land. Greenland, by Chrazini: snowy isles in the middle, ice that ships may pass, and dead woods on the shore.

> *[Map of 208,853 characters, whole in the lesson itself.]*

- **Land.** `create_player_lands` makes the towns (1 in the text, some perhaps in alternative branches), and `create_land` appears 19 times for the rest.
- **Connections.** The lands are joined with `create_connect_all_lands`.
- **Work.** The text holds 288 `create_terrain` and 199 `create_object` commands.
- **Chance.** `start_random` is used 12 times, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Regicide, Empire Wars and Death Match.

If you would alter it, tell me what, and we shall alter that and nothing else.

---

### 15

> **They ask:** Sandstorm desert map with a pyramid in the middle.

**Vitruvius:** *Pulvis et umbra sumus*, dust and shadow. Haboob, by Chrazini, sets a Nubian pyramid at the centre upon quicksand, with palms about the towns.

> *[Map of 172,628 characters, whole in the lesson itself.]*

- **Land.** `create_player_lands` makes the towns (2 in the text, some perhaps in alternative branches), and `create_land` appears twice for the rest.
- **Connections.** The lands are joined with `create_connect_all_lands`.
- **Work.** The text holds 32 `create_terrain` and 224 `create_object` commands.
- **Chance.** `start_random` is used 16 times, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Regicide, King of the Hill, Empire Wars and Death Match.

Save it as a text file ending in `.rms`, and change one thing at a time.

---

### 16

> **They ask:** Baobab woodland with a hollow clearing in the centre, desert beyond.

**Vitruvius:** A wood with nothing in the middle but opportunity. Hollow Woodlands by Forgotten Empires.

> *[Map of 174,007 characters, whole in the lesson itself.]*

- **Land.** `create_player_lands` makes the towns (1 in the text, some perhaps in alternative branches), and `create_land` appears once for the rest.
- **Work.** The text holds 47 `create_terrain` and 229 `create_object` commands.
- **Chance.** `start_random` is used 19 times, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Regicide, Empire Wars and Death Match.

Save it as a text file ending in `.rms`, and change one thing at a time.

---

### 17

> **They ask:** whats that thing called when theres a skinny bit of land between two seas. that. i want that

**Vitruvius:** Corinth grew rich on such a strip by charging everybody. Isthmus by Forgotten Empires: sand and beach, with deep water on either hand.

> *[Map of 176,425 characters, whole in the lesson itself.]*

- **Land.** `create_player_lands` makes the towns (2 in the text, some perhaps in alternative branches), and `create_land` appears once for the rest.
- **Work.** The text holds 79 `create_terrain` and 230 `create_object` commands.
- **Chance.** `start_random` is used 23 times, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Regicide, Empire Wars and Death Match.

If you would alter it, tell me what, and we shall alter that and nothing else.

---

### 18

> **They ask:** Limestone hills and rock formations, Mediterranean trees.

**Vitruvius:** Water carves better than any chisel, and sends no bill. Karsts by Forgotten Empires.

> *[Map of 218,329 characters, whole in the lesson itself.]*

- **Land.** `create_player_lands` makes the towns (1 in the text, some perhaps in alternative branches), and `create_land` appears once for the rest.
- **Work.** The text holds 290 `create_terrain` and 226 `create_object` commands.
- **Chance.** `start_random` is used 19 times, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Regicide, Empire Wars and Death Match.
- **A blemish.** The file has one `endif` more than it has `if`. I have left it as its author did, but do not copy that into work of your own.

Keep the author's name at the head of any version you make from it.

---

### 19

> **They ask:** Land Madness, the version that is in DE.

**Vitruvius:** *Insania terrae.* Made by Biz, and modified and maintained by Chrazini. Every town has a ring of its own.

> *[Map of 171,275 characters, whole in the lesson itself.]*

- **Land.** `create_player_lands` makes the towns (1 in the text, some perhaps in alternative branches), and `create_land` appears once for the rest.
- **Connections.** The lands are joined with `create_connect_all_lands`.
- **Work.** The text holds 114 `create_terrain` and 193 `create_object` commands.
- **Chance.** `start_random` is used 16 times, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Regicide, Empire Wars, Death Match and Antiquity Mode.

If you would alter it, tell me what, and we shall alter that and nothing else.

---

### 20

> **They ask:** like highland but backwards? towns up high and a low plain in the middle

**Vitruvius:** *De montibus*, down from the hills. Lowland, by Chrazini, puts every town at the seventh height and the middle at nought.

> *[Map of 159,718 characters, whole in the lesson itself.]*

- **Land.** `create_player_lands` makes the towns (1 in the text, some perhaps in alternative branches), and `create_land` appears once for the rest.
- **Connections.** The lands are joined with `create_connect_all_lands`.
- **Work.** The text holds 18 `create_terrain` and 203 `create_object` commands.
- **Chance.** `start_random` is used 16 times, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Regicide, Empire Wars and Death Match.

I have shortened nothing. *Vale.*

---

### 21

> **They ask:** Each corner has a market you can trade with, and there's a wood in the middle.

**Vitruvius:** *Forum rerum venalium.* Marketplace, by Chrazini, paves its corners with broken road and gives them markets and a pavilion.

> *[Map of 175,653 characters, whole in the lesson itself.]*

- **Land.** `create_player_lands` makes the towns (1 in the text, some perhaps in alternative branches), and `create_land` appears 5 times for the rest.
- **Connections.** The lands are joined with `create_connect_all_lands`.
- **Work.** The text holds 64 `create_terrain` and 215 `create_object` commands.
- **Chance.** `start_random` is used 16 times, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Regicide, King of the Hill, Empire Wars, Death Match and Antiquity Mode.

Keep the author's name at the head of any version you make from it.

---

### 22

> **They ask:** my gf wants to try the game and asked for a "pretty one with flowers and trees". walls would be good so she doesnt die straight away

**Vitruvius:** Pastoral, until somebody trains cavalry. Meadow, by Chrazini, raises its towns to the sixth height above the grass.

> *[Map of 180,306 characters, whole in the lesson itself.]*

- **Land.** `create_player_lands` makes the towns (3 in the text, some perhaps in alternative branches), and `create_land` appears 5 times for the rest.
- **Connections.** The lands are joined with `create_connect_all_lands`.
- **Work.** The text holds 111 `create_terrain` and 215 `create_object` commands.
- **Chance.** `start_random` is used 14 times, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Regicide, King of the Hill, Empire Wars and Death Match.

I have shortened nothing. *Vale.*

---

### 23

> **They ask:** Swamp map with rainforest in the middle and fishing ponds at the towns.

**Vitruvius:** A morass has no walls because it needs none. Morass, by Chrazini.

> *[Map of 156,137 characters, whole in the lesson itself.]*

- **Land.** `create_player_lands` makes the towns (1 in the text, some perhaps in alternative branches), and `create_land` appears once for the rest.
- **Connections.** The lands are joined with `create_connect_all_lands`.
- **Work.** The text holds 44 `create_terrain` and 182 `create_object` commands.
- **Chance.** `start_random` is used 12 times, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Regicide, King of the Hill, Empire Wars and Death Match.

I have not run it myself, so generate it a few times on the size you mean to play. *Vale.*

---

### 24

> **They ask:** I want the biggest, most over-the-top mountain map that exists. Snowy peaks right down the middle. If the script is as long as a novel, good, I'll make a coffee.

**Vitruvius:** Then I shall take you at your word, for this is one of the greatest works in the archive. *Exegi monumentum.* Mountain Range, by Chrazini, sets down over four hundred lands, peak upon peak, at heights from twelve to sixteen. It is given whole.

> *[Map of 484,647 characters, whole in the lesson itself.]*

- **Land.** It uses `create_land` alone, 434 times, and never `create_player_lands`.
- **Work.** The text holds 208 `create_terrain` and 216 `create_object` commands.
- **Chance.** `start_random` is used 452 times, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Regicide, Empire Wars and Death Match.

Keep the author's name at the head of any version you make from it.

---

### 25

> **They ask:** Towns up on giant dunes, resources in the low ground.

**Vitruvius:** The high ground, but it slides. Mountain Dunes by Forgotten Empires raises every town to a base elevation of fourteen and sets a ring of resource lands about the middle.

> *[Map of 186,604 characters, whole in the lesson itself.]*

- **Land.** `create_player_lands` makes the towns (2 in the text, some perhaps in alternative branches), and `create_land` appears 38 times for the rest.
- **Work.** The text holds 56 `create_terrain` and 228 `create_object` commands.
- **Chance.** `start_random` is used 24 times, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Regicide, Empire Wars and Death Match.

I have not run it myself, so generate it a few times on the size you mean to play. *Vale.*

---

### 26

> **They ask:** Cold northern islands, Scottish or Norse, with old huts about.

**Vitruvius:** *Ultima Thule.* Northern Isles, by Chrazini: rocky shores, pine, and one island in the midst of all.

> *[Map of 200,479 characters, whole in the lesson itself.]*

- **Land.** `create_player_lands` makes the towns (1 in the text, some perhaps in alternative branches), and `create_land` appears once for the rest.
- **Connections.** The lands are joined with `create_connect_all_lands`.
- **Work.** The text holds 237 `create_terrain` and 234 `create_object` commands.
- **Chance.** `start_random` is used 17 times, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Regicide, King of the Hill, Empire Wars, Death Match and Antiquity Mode.

I have not run it myself, so generate it a few times on the size you mean to play. *Vale.*

---

### 27

> **They ask:** Ring Fortress, like the Danish trelleborg forts.

**Vitruvius:** An army that builds in perfect circles is an army to be feared. Ring Fortress, by Chrazini; the script even keeps a terrain named for the Trelleborg.

> *[Map of 155,686 characters, whole in the lesson itself.]*

- **Land.** `create_player_lands` makes the towns (2 in the text, some perhaps in alternative branches), and `create_land` appears once for the rest.
- **Connections.** The lands are joined with `create_connect_all_lands`.
- **Work.** The text holds 12 `create_terrain` and 196 `create_object` commands.
- **Chance.** `start_random` is used 12 times, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Regicide, Empire Wars and Death Match.

Keep the author's name at the head of any version you make from it.

---

### 28

> **They ask:** A river divides the players, with huts and transports on the banks.

**Vitruvius:** *Alea iacta est*, once you have crossed it. River Divide by Forgotten Empires.

> *[Map of 182,765 characters, whole in the lesson itself.]*

- **Land.** `create_player_lands` makes the towns (2 in the text, some perhaps in alternative branches), and `create_land` appears once for the rest.
- **Connections.** The lands are joined with `create_connect_to_nonplayer_land`.
- **Work.** The text holds 61 `create_terrain` and 241 `create_object` commands.
- **Chance.** `start_random` is used 19 times, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Regicide, Empire Wars and Death Match.

Save it as a text file ending in `.rms`, and change one thing at a time.

---

### 29

> **They ask:** Fish ponds next to each town, sacred grove in the middle, bamboo.

**Vitruvius:** Leave a coin for the nymph. Sacred Springs, by Chrazini: each town has its fishing water, and autumn trees stand in the middle.

> *[Map of 155,903 characters, whole in the lesson itself.]*

- **Land.** `create_player_lands` makes the towns (3 in the text, some perhaps in alternative branches), and `create_land` appears 9 times for the rest.
- **Connections.** The lands are joined with `create_connect_all_lands`.
- **Work.** The text holds 25 `create_terrain` and 198 `create_object` commands.
- **Chance.** `start_random` is used 13 times, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Regicide, Empire Wars and Death Match.

Keep the author's name at the head of any version you make from it.

---

### 30

> **They ask:** Dragon trees, sand dunes, quicksand separating the towns. Modern script with every mode.

**Vitruvius:** The sand keeps the border here, and is not to be bribed. Sandrift by Forgotten Empires.

> *[Map of 228,699 characters, whole in the lesson itself.]*

- **Land.** Everything grows from `create_player_lands`; there is no separate `create_land`.
- **Work.** The text holds 274 `create_terrain` and 238 `create_object` commands.
- **Chance.** `start_random` is used 19 times, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Regicide, Empire Wars and Death Match.

If you would alter it, tell me what, and we shall alter that and nothing else.

---

### 31

> **They ask:** giant shipwreck in the middle of the map w barrels and stuff washed up. pls and thank you

**Vitruvius:** *Naufragium.* Shipwreck, from Ensemble Studios, reimagined by Forgotten Empires; over a hundred lands draw the round waters about the wreck.

> *[Map of 109,581 characters, whole in the lesson itself.]*

- **Land.** `create_player_lands` makes the towns (1 in the text, some perhaps in alternative branches), and `create_land` appears 134 times for the rest.
- **Work.** The text holds 158 `create_terrain` and 42 `create_object` commands.
- **Chance.** `start_random` is used twice, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Death Match and Antiquity Mode.
- **Companions.** It reads 37 other files by `#include_drs`, such as `includes/scaling.inc`. They belong to the game, and what they contain is not shown in this script.

I have not run it myself, so generate it a few times on the size you mean to play. *Vale.*

---

### 32

> **They ask:** Shallow tropical water between the towns, rainforest, sea walls.

**Vitruvius:** One may wade to war here. Shoals, by Chrazini: great shallows in the midst, mangroves in the water, and rainforest ashore.

> *[Map of 168,391 characters, whole in the lesson itself.]*

- **Land.** `create_player_lands` makes the towns (2 in the text, some perhaps in alternative branches), and `create_land` appears once for the rest.
- **Connections.** The lands are joined with `create_connect_all_players_land` and `create_connect_to_nonplayer_land`.
- **Work.** The text holds 32 `create_terrain` and 222 `create_object` commands.
- **Chance.** `start_random` is used 16 times, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Regicide, Empire Wars and Death Match.

Try it at two or three map sizes before you invite your friends. *Vale.*

---

### 33

> **They ask:** Dry scrub with a salt pan and acacias.

**Vitruvius:** Little to eat and less to drink. Shrubland by Forgotten Empires.

> *[Map of 178,114 characters, whole in the lesson itself.]*

- **Land.** Everything grows from `create_player_lands`; there is no separate `create_land`.
- **Work.** The text holds 66 `create_terrain` and 238 `create_object` commands.
- **Chance.** `start_random` is used 19 times, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Regicide, King of the Hill, Empire Wars and Death Match.

Try it at two or three map sizes before you invite your friends. *Vale.*

---

### 34

> **They ask:** castaway map!! beach, huts, bonfire, boats, you're stranded. and go COMPLETELY overboard with it, i want the longest script you've got

**Vitruvius:** Overboard, for a shipwreck? Very good. *Naufragus sum.* Stranded, by Forgotten Empires, version 2.0, is among the longest scripts in the whole archive, and nearly all of that length is lands: over eighteen hundred, tracing the island's outline point by point. Not one is missing.

> *[Map of 603,226 characters, whole in the lesson itself.]*

- **Land.** `create_player_lands` makes the towns (1 in the text, some perhaps in alternative branches), and `create_land` appears 1889 times for the rest.
- **Work.** The text holds 186 `create_terrain` and 16 `create_object` commands.
- **Game modes.** It has branches of its own for Death Match.
- **Companions.** It reads 42 other files by `#include_drs`, such as `includes/scaling.inc`. They belong to the game, and what they contain is not shown in this script.

I have shortened nothing. *Vale.*

---

### 35

> **They ask:** One sea passage in the middle everyone wants, big modern script.

**Vitruvius:** He who holds the narrows need not chase anybody. The Passage by Forgotten Empires: deep water before each shore, and a beach at the heart.

> *[Map of 228,538 characters, whole in the lesson itself.]*

- **Land.** `create_player_lands` makes the towns (3 in the text, some perhaps in alternative branches), and `create_land` appears once for the rest.
- **Work.** The text holds 301 `create_terrain` and 247 `create_object` commands.
- **Chance.** `start_random` is used 24 times, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Regicide, Empire Wars and Death Match.

Try it at two or three map sizes before you invite your friends. *Vale.*

---

### 36

> **They ask:** a map where u can wade across everything, swampy, bamboo, island in the middle

**Vitruvius:** Shields above the waterline, please. Wade, by Chrazini, lays swamp shallows between the towns and a green island in the middle.

> *[Map of 205,692 characters, whole in the lesson itself.]*

- **Land.** `create_player_lands` makes the towns (3 in the text, some perhaps in alternative branches), and `create_land` appears once for the rest.
- **Connections.** The lands are joined with `create_connect_all_lands`.
- **Work.** The text holds 307 `create_terrain` and 207 `create_object` commands.
- **Chance.** `start_random` is used 14 times, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Regicide, Empire Wars and Death Match.

Save it as a text file ending in `.rms`, and change one thing at a time.

---

[Back to the list](README.md)
