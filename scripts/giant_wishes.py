"""Giant maps for giant_lessons.py, written by hand: a wish, then its layouts.
Layout: name | what it looks like | the ground | the drawing, its lines parted by ;
0 0 is the west corner, 99 0 the north, 99 99 the east, 0 99 the south. So `0 0 .. 99 99` runs from west to east, and `99 0 .. 0 99` from north to south."""
import re

GIANTS = '''
# Hannibal's war with Rome, one map with loads of different battlefields. Snow, rivers, dry south, whatever fits.
The Ticinus | a cold river from the northwest side to the southeast side with two fords, and the first gold on the far bank | GRASS | line WATER width 4 through 45 0, 52 30, 47 65, 55 99; spot SHALLOW radius 4 at 52 30; spot SHALLOW radius 4 at 47 65
The High Pass | two snowy ridges that leave one road between them from west to east, with relics in the pass | SNOW | line DIRT_SNOW width 5 height 4 through 45 10, 52 25, 62 38; line DIRT_SNOW width 5 height 4 through 38 62, 48 75, 55 90
Lake Trasimene | one great lake in the middle with broken woods all round its shore, good for an ambush | GRASS | spot WATER radius 14 at 50 50 rough 4; ring FOREST width 3 radius 21 around 50 50 gaps 6
Cannae | an open plain of dry earth, a river along the northwest side, and nowhere to hide | DIRT | line WATER width 5 through 0 10, 35 14, 70 9, 99 13; spot SHALLOW radius 4 at 50 11
The Gates of Capua | a round belt of woods with four gates, and the richest gold in the dusty square inside it | GRASS | ring FOREST width 3 radius 19 around 50 50 gaps 4; spot DIRT radius 8 at 50 50
Zama | desert without water, two high dunes to the north and south, and elephants between them | DESERT | spot DESERT radius 7 height 3 at 68 32 rough 3; spot DESERT radius 7 height 3 at 32 68 rough 3

# A map pack about the great rivers of the world but as one single map, please. I want a different river every game.
The Nile | one broad river from north to south through the desert, green on both banks, with three fords | DESERT | line GRASS width 12 through 99 0, 60 42, 42 58, 0 99; line WATER width 5 through 99 0, 60 42, 42 58, 0 99; spot SHALLOW radius 4 at 80 22; spot SHALLOW radius 4 at 50 50; spot SHALLOW radius 4 at 20 80
The Danube | a river from west to east that splits around a long island in the middle, with fords onto the island | GRASS | line WATER width 4 through 0 0, 28 28, 42 60, 72 72, 99 99; line WATER width 4 through 28 28, 60 42, 72 72; spot SHALLOW radius 5 at 42 60; spot SHALLOW radius 5 at 60 42
The Mekong Delta | a river that enters from the north corner and breaks into three arms before it reaches the sea in the south | GRASS | edge WATER depth 14 from south; line WATER width 4 through 99 0, 65 35; line WATER width 3 through 65 35, 35 45, 3 88; line WATER width 3 through 65 35, 50 55, 9 90; line WATER width 3 through 65 35, 60 66, 14 97; spot SHALLOW radius 4 at 35 45; spot SHALLOW radius 4 at 48 57; spot SHALLOW radius 4 at 60 62
The Frozen Volga | a wide river of ice from west to east that armies can walk over, deep snow on both sides | SNOW | line ICE width 10 through 0 12, 35 40, 65 58, 99 88
The Yellow River | a great bend: the river comes in on the southwest side, climbs to the north and turns back to the southeast side | DIRT | line WATER width 4 through 0 60, 30 38, 58 34, 70 60, 72 99; spot SHALLOW radius 4 at 30 38; spot SHALLOW radius 4 at 70 60
Two Rivers | two rivers side by side from north to south with a rich green strip between them | DESERT | line GRASS width 16 through 99 0, 50 50, 0 99; line WATER width 3 through 88 0, 40 40, 0 88; line WATER width 3 through 99 11, 60 60, 11 99; spot SHALLOW radius 4 at 40 40; spot SHALLOW radius 4 at 60 60

# Vikings. Many layouts. Some of them mostly water, some mostly land, all cold.
The Fjord | a long arm of the sea that reaches from the northwest side deep into snowy land, with high ground on both its shores | SNOW | line GRASS_SNOW width 5 height 3 through 32 6, 36 30, 40 52; line GRASS_SNOW width 5 height 3 through 68 6, 64 30, 60 52; line WATER width 9 through 50 0, 48 30, 50 58
Skerries | open sea with a snowy island in the middle and eight small rocks of land around it | WATER | spot SNOW radius 10 at 50 50 rough 4; spot GRASS_SNOW radius 3 at 50 26; spot GRASS_SNOW radius 3 at 67 33; spot GRASS_SNOW radius 3 at 74 50; spot GRASS_SNOW radius 3 at 67 67; spot GRASS_SNOW radius 3 at 50 74; spot GRASS_SNOW radius 3 at 33 67; spot GRASS_SNOW radius 3 at 26 50; spot GRASS_SNOW radius 3 at 33 33
Black Pines | an endless land of snow with a cross of thick pine forest that parts it into four, open only at the middle | SNOW | line SNOW_FOREST width 5 through 50 3, 50 36; line SNOW_FOREST width 5 through 50 64, 50 96; line SNOW_FOREST width 5 through 3 50, 36 50; line SNOW_FOREST width 5 through 64 50, 96 50
The Frozen Lake | a round lake of ice in the middle, water at its heart, and gold on the snow around it | GRASS_SNOW | spot ICE radius 17 at 50 50 rough 3; spot WATER radius 6 at 50 50 rough 3
The Longship Coast | sea along the whole northeast side with a beach before it, and forest far inland on the other side | GRASS_SNOW | edge BEACH depth 17 from northeast rough 4; edge WATER depth 14 from northeast rough 4; line PINE_FOREST width 4 through 9 12, 12 50, 8 88
The Ice Bridge | a strait between two snowy countries, from the southwest side to the northeast side, frozen over at two places | SNOW | line WATER width 9 through 0 48, 50 52, 99 50; spot ICE radius 6 at 28 50; spot ICE radius 6 at 72 51

# One big random map for 1v1 ladder practice: every kind of open map there is, nothing silly
Plain Grass | open grass with one small pond in the middle and nothing else in the way | GRASS | spot WATER radius 4 at 50 50
The Long Hill | one long hill from west to east that both sides want to hold | GRASS | line GRASS3 width 9 height 3 through 25 25, 50 50, 75 75
Four Ponds | four ponds in a square around an open middle | GRASS | spot WATER radius 5 at 50 28; spot WATER radius 5 at 72 50; spot WATER radius 5 at 50 72; spot WATER radius 5 at 28 50
Broken Woods | four strips of forest between the towns that are easy to walk around | GRASS | line FOREST width 4 through 38 30, 50 26, 62 30; line FOREST width 4 through 38 70, 50 74, 62 70; line FOREST width 4 through 30 40, 26 50, 30 60; line FOREST width 4 through 70 40, 74 50, 70 60
The Dry Stream | the bed of a dead stream from the northwest side to the southeast side: slow, shallow, and no wall against anyone | DIRT | line SHALLOW width 4 through 48 0, 54 32, 46 66, 52 99
The Crossroads | two roads that meet in the middle on a great square, with gold on the dust all round it | GRASS | line ROAD width 2 through 0 0, 50 50, 99 99; line ROAD width 2 through 99 0, 50 50, 0 99; spot ROAD radius 6 at 50 50

# Water maps only! islands, straits, lagoons, i want to be surprised each time but always ships
The Lagoon | a ring of land around still water, open to the sea at four places, towns out in the deep | WATER | ring GRASS width 6 radius 20 around 50 50 gaps 4; spot SHALLOW radius 7 at 50 50
The Strait | a long bar of land from north to south across the sea, with one gap in the middle for the ships | WATER | line GRASS width 8 through 95 4, 62 38; line GRASS width 8 through 38 62, 4 95
Twin Isles | two large islands facing each other across a narrow water, one to the west and one to the east | WATER | spot GRASS radius 9 at 36 36 rough 4; spot GRASS radius 9 at 64 64 rough 4
Stepping Stones | a chain of seven small islands from west to east | WATER | spot GRASS radius 3 at 20 20; spot GRASS radius 3 at 30 30; spot GRASS radius 3 at 40 40; spot GRASS radius 4 at 50 50; spot GRASS radius 3 at 60 60; spot GRASS radius 3 at 70 70; spot GRASS radius 3 at 80 80
The Inland Sea | dry land all round a great sea in the middle, wide enough for war fleets | DESERT | spot BEACH radius 23 at 50 50 rough 4; spot WATER radius 21 at 50 50 rough 4
The Green Heart | one large island in the middle with a high crown and a lake upon it | WATER | spot GRASS radius 16 at 50 50 rough 4; spot DIRT radius 8 height 3 at 50 50; spot WATER radius 3 at 50 50

# the Silk Road!! deserts mountains oases caravans. lots of maps in one file so it never gets old
The Oasis Road | a road from west to east through empty desert, with a green oasis where it bends in the middle | DESERT | line ROAD width 2 through 0 5, 30 38, 50 50, 70 62, 99 95; spot GRASS radius 9 at 50 50 rough 3; spot WATER radius 4 at 50 50
The Moving Sands | six dunes in two rows across the desert, high enough to shoot from | DESERT | spot DESERT radius 5 height 3 at 38 30; spot DESERT radius 5 height 3 at 58 26; spot DESERT radius 5 height 3 at 74 42; spot DESERT radius 5 height 3 at 26 58; spot DESERT radius 5 height 3 at 42 74; spot DESERT radius 5 height 3 at 62 70
The Iron Gate | a belt of dead forest from north to south with three gaps in it, and stone on both sides of every gap | DIRT | line DLC_FORESTDEAD width 4 through 99 0, 82 18; line DLC_FORESTDEAD width 4 through 71 29, 56 44; line DLC_FORESTDEAD width 4 through 44 56, 29 71; line DLC_FORESTDEAD width 4 through 18 82, 0 99
The Salt Lake | a dead white lake in the middle with a shore of cracked earth | DESERT | spot DLC_CRACKED radius 18 at 50 50 rough 5; spot SHALLOW radius 11 at 50 50 rough 4
Two Oases | two green places with water, one toward the north corner and one toward the south corner, and sand everywhere else | DESERT | spot GRASS radius 9 at 68 32 rough 3; spot WATER radius 4 at 68 32; spot GRASS radius 9 at 32 68 rough 3; spot WATER radius 4 at 32 68
The Bamboo End | the far end of the road: green country with a belt of bamboo across it from the southwest side to the northeast side, cut by the road | GRASS | line BAMBOO width 6 through 0 46, 42 50; line BAMBOO width 6 through 58 50, 99 54; line ROAD width 2 through 50 0, 50 99

# Sieges. Every layout should have a natural fortress somewhere, the kind of ground a general would pay for.
The Thorn Ring | a full circle of thick thorny wood with two gates, and high ground inside | GRASS | ring MEDITERRANEAN_FOREST width 3 radius 20 around 50 50 gaps 2; spot DIRT3 radius 10 height 3 at 50 50
The Moat | a round island inside a ring of water, reached by four dry ways | GRASS | ring WATER width 6 radius 17 around 50 50 gaps 4; spot DIRT radius 8 at 50 50
The River Bend | a river that runs round three sides of a hill and leaves one side open to the southeast | GRASS | line WATER width 4 through 0 28, 30 30, 34 66; line WATER width 4 through 30 30, 66 30, 66 66; spot GRASS3 radius 8 height 4 at 50 48; spot SHALLOW radius 4 at 14 29
The Double Wall | a ring of forest with four gates, and inside it two curved walls of pine that hide the middle | GRASS | ring FOREST width 3 radius 27 around 50 50 gaps 4; line PINE_FOREST width 3 through 42 40, 50 37, 58 40; line PINE_FOREST width 3 through 42 60, 50 63, 58 60
The Saddle | two steep hills close together in the middle with a low saddle between them | GRASS | spot DIRT radius 9 height 5 at 38 38 rough 2; spot DIRT radius 9 height 5 at 62 62 rough 2; line ROAD width 2 through 80 20, 50 50, 20 80
The Causeway | a wide marsh in the middle with one dry road across it from west to east | GRASS | spot SHALLOW radius 18 at 50 50 rough 5; line DIRT width 4 through 34 34, 50 50, 66 66

# I'd like a jungle map with say a dozen different faces. Rivers, clearings, ruins. Relics hidden in the trees.
The Temple Clearing | a wide clearing in the middle ringed with thick jungle, five narrow ways in, relics at its heart | GRASS | ring JUNGLE width 6 radius 22 around 50 50 gaps 5; spot LEAVES radius 9 at 50 50
The Brown River | a muddy river from north to south with jungle in patches on both banks and two fords | GRASS | line WATER width 4 through 99 0, 58 38, 44 64, 0 99; spot JUNGLE radius 5 at 36 34; spot JUNGLE radius 5 at 66 66; spot SHALLOW radius 4 at 58 38; spot SHALLOW radius 4 at 44 64
Green Walls | three belts of jungle from the northwest side toward the southeast side, broken so that armies can pass | GRASS | line JUNGLE width 5 through 34 25, 36 75; line JUNGLE width 5 through 50 10, 50 40; line JUNGLE width 5 through 50 60, 50 90; line JUNGLE width 5 through 66 25, 64 75
The Drowned Forest | shallow water over the whole middle with islands of mangrove in it | GRASS | spot SHALLOW radius 20 at 50 50 rough 5; spot DLC_MANGROVEFOREST radius 4 at 42 42; spot DLC_MANGROVEFOREST radius 4 at 58 58; spot DLC_MANGROVEFOREST radius 4 at 58 42; spot DLC_MANGROVEFOREST radius 4 at 42 58
The Old Road | a paved road from the southwest side to the northeast side that the leaves have half covered, a ruined square in the middle | GRASS | line LEAVES width 8 through 0 50, 50 48, 99 50; line ROAD2 width 2 through 0 50, 50 48, 99 50; spot ROAD2 radius 5 at 50 49
The High Falls | a green plateau toward the north, and a stream that leaves it and runs to the south corner | GRASS | spot LEAVES radius 10 height 5 at 64 36 rough 3; line WATER width 3 through 50 50, 30 66, 0 99; spot SHALLOW radius 4 at 28 68

# Medieval England, borders, moors, castles, the channel. one file, a different county every time
The Scottish Border | a thin line of pines from the southwest side to the northeast side with four gaps, moor on both sides | GRASS | line PINE_FOREST width 3 through 0 50, 15 50; line PINE_FOREST width 3 through 26 50, 43 50; line PINE_FOREST width 3 through 56 50, 73 50; line PINE_FOREST width 3 through 84 50, 99 50
The Channel | sea in the whole south corner with a white beach, and a harbour cut into the land | GRASS | edge BEACH depth 38 from south rough 3; edge WATER depth 34 from south rough 3; spot WATER radius 6 at 28 74
The Fens | flat wet land with five shallow meres that slow an army and stop none | GRASS | spot SHALLOW radius 7 at 50 50 rough 4; spot SHALLOW radius 5 at 50 25 rough 3; spot SHALLOW radius 5 at 75 50 rough 3; spot SHALLOW radius 5 at 50 75 rough 3; spot SHALLOW radius 5 at 25 50 rough 3
The Greenwood | one round forest in the middle with a hidden clearing and a road straight through it from north to south | GRASS | spot FOREST radius 18 at 50 50 rough 5; spot GRASS3 radius 6 at 50 50; line ROAD width 3 through 72 28, 50 50, 28 72
The Severn | a river that winds from the north corner to the southwest side with fords at two of its bends | GRASS | line WATER width 4 through 99 0, 62 28, 56 52, 30 58, 0 80; spot SHALLOW radius 4 at 62 28; spot SHALLOW radius 4 at 30 58
The White Cliffs | a high chalk ridge along the southeast side with the sea below it and two ways down | GRASS | edge WATER depth 10 from southeast rough 3; line DIRT width 4 height 5 through 0 80, 28 80; line DIRT width 4 height 5 through 40 80, 60 80; line DIRT width 4 height 5 through 72 80, 99 80

# The Crusades. Dry hills, coast, great sieges. I want at least one map where water is what we fight for.
The Horns | two hills side by side in the middle of a burnt plain, and the only water far off toward the east corner | DESERT | spot DIRT3 radius 6 height 4 at 42 50 rough 2; spot DIRT3 radius 6 height 4 at 58 50 rough 2; spot WATER radius 5 at 74 74
The Pilgrim Road | a road from the southwest side to the northeast side, with a well of water at the halfway house | DESERT | line ROAD width 2 through 0 52, 30 46, 50 50, 70 54, 99 48; spot ROAD2 radius 5 at 50 50; spot WATER radius 2 at 50 50
The Harbour of Acre | sea along the northwest side with a round harbour cut into a beach | DESERT | edge BEACH depth 16 from northwest rough 3; edge WATER depth 12 from northwest rough 3; spot BEACH radius 10 at 50 16; spot WATER radius 7 at 50 14
The Jordan | a narrow river from north to south between green banks, with a ford near each end | DESERT | line GRASS width 9 through 99 0, 66 36, 54 48, 34 64, 0 99; line WATER width 3 through 99 0, 66 36, 54 48, 34 64, 0 99; spot SHALLOW radius 4 at 73 28; spot SHALLOW radius 4 at 27 70
The Olive Hills | five low hills with olive woods between them | DIRT | spot GRASS3 radius 6 height 2 at 50 50 rough 2; spot GRASS3 radius 5 height 2 at 50 28; spot GRASS3 radius 5 height 2 at 72 50; spot GRASS3 radius 5 height 2 at 50 72; spot GRASS3 radius 5 height 2 at 28 50; spot MEDITERRANEAN_FOREST radius 3 at 39 39; spot MEDITERRANEAN_FOREST radius 3 at 61 39; spot MEDITERRANEAN_FOREST radius 3 at 61 61; spot MEDITERRANEAN_FOREST radius 3 at 39 61
The Dry Cistern | a square of paved ground in the middle, closed in by four short woods of dead trees | DESERT | spot ROAD2 radius 9 at 50 50; line DLC_FORESTDEAD width 3 through 38 32, 62 32; line DLC_FORESTDEAD width 3 through 38 68, 62 68; line DLC_FORESTDEAD width 3 through 32 40, 32 60; line DLC_FORESTDEAD width 3 through 68 40, 68 60

# japan. cherry trees if the game has them, islands, bamboo, narrow passes. make it a big one with lots of variety
The Inland Strait | a winding arm of the sea from the southwest side to the northeast side with two shallow crossings | GRASS | line BEACH width 9 through 0 44, 32 54, 66 44, 99 54; line WATER width 6 through 0 44, 32 54, 66 44, 99 54; spot SHALLOW radius 5 at 32 54; spot SHALLOW radius 5 at 66 44
The Bamboo Gate | a wall of bamboo from the north to the middle and another from the middle to the south, a wide gate between them | GRASS | line BAMBOO width 5 through 92 7, 61 39; line BAMBOO width 5 through 39 61, 7 92
The Four Provinces | four large islands close together, and the open sea around them | WATER | spot GRASS radius 7 at 50 31 rough 3; spot GRASS radius 7 at 69 50 rough 3; spot GRASS radius 7 at 50 69 rough 3; spot GRASS radius 7 at 31 50 rough 3
The Mirror Pond | a round pond in the middle, paved all round, with bamboo on two sides of it | GRASS | spot ROAD radius 11 at 50 50; spot WATER radius 7 at 50 50; line BAMBOO width 4 through 30 38, 28 50, 30 62; line BAMBOO width 4 through 70 38, 72 50, 70 62
The Narrow Pass | two long hills from west to east with a road in the valley between them | GRASS | line GRASS3 width 7 height 4 through 38 18, 60 38, 82 60; line GRASS3 width 7 height 4 through 18 38, 40 60, 62 82; line ROAD width 2 through 0 0, 50 50, 99 99
The Autumn Ring | a ring of autumn wood with three openings around a floor of leaves | GRASS | ring DLC_FORESTAUTUMN width 5 radius 21 around 50 50 gaps 3; spot LEAVES radius 13 at 50 50 rough 3

# Steppe empires, Mongols etc. Mostly wide open, but not boring!! No forests you have to chop through.
The Sea of Grass | nothing but grass with six wide patches of longer grass and a shallow stream far to the northwest | GRASS | line SHALLOW width 3 through 0 8, 34 12, 66 7, 99 11; spot GRASS3 radius 6 at 50 50 rough 3; spot GRASS3 radius 5 at 34 38 rough 3; spot GRASS3 radius 5 at 66 38 rough 3; spot GRASS3 radius 5 at 34 62 rough 3; spot GRASS3 radius 5 at 66 62 rough 3; spot GRASS3 radius 5 at 50 76 rough 3
The Burial Mounds | seven round mounds in a circle, one of them in the middle higher than the rest | GRASS | spot DIRT radius 4 height 2 at 50 28; spot DIRT radius 4 height 2 at 69 39; spot DIRT radius 4 height 2 at 69 61; spot DIRT radius 4 height 2 at 50 72; spot DIRT radius 4 height 2 at 31 61; spot DIRT radius 4 height 2 at 31 39; spot DIRT radius 6 height 4 at 50 50
The Blue Lake | a long lake from north to south that armies must ride around | GRASS3 | line WATER width 11 through 72 28, 52 46, 48 54, 28 72
The Khan's Road | one road from the northwest side to the southeast side with a great camp of trampled earth halfway | GRASS | line DIRT width 3 through 50 0, 46 30, 54 70, 50 99; spot DIRT radius 10 at 50 50 rough 4
The Frozen Ford | thin snow, and a river of ice from the southwest side to the northeast side that is no obstacle at all | GRASS_SNOW | line ICE width 6 through 0 56, 36 46, 64 54, 99 44
The Dust Bowl | a wide hollow of cracked earth in the middle with a rim of low hills, open at four places | DIRT | spot DLC_CRACKED radius 15 at 50 50 rough 3; ring DIRT3 width 4 height 3 radius 21 around 50 50 gaps 4

# Pirates of the Caribbean type stuff, loads of islands and hidden bays, gold on the small ones
The Atoll | a broken ring of beach around bright shallow water, with a palm grove at the heart | WATER | ring BEACH width 4 radius 22 around 50 50 gaps 5; spot SHALLOW radius 17 at 50 50 rough 3; spot BEACH radius 6 at 50 50; spot PALM_DESERT radius 3 at 50 50
The Hidden Bay | one large island in the middle with a bay that opens to the south | WATER | spot GRASS radius 18 at 50 50 rough 4; spot WATER radius 7 at 46 54; line WATER width 7 through 46 54, 30 70
The Windward Chain | six islands in a bow from north to west to south | WATER | spot GRASS radius 4 at 74 26; spot GRASS radius 4 at 56 26; spot GRASS radius 4 at 40 34; spot GRASS radius 4 at 34 40; spot GRASS radius 4 at 26 56; spot GRASS radius 4 at 26 74
The Sandbar | a long bar of sand from west to east, broken twice, with palms at its middle | WATER | line BEACH width 5 through 12 12, 34 34; line BEACH width 5 through 42 42, 58 58; line BEACH width 5 through 66 66, 88 88; spot PALM_DESERT radius 2 at 50 50
Dead Man's Rocks | twelve scraps of land strewn over the sea around one green island | WATER | spot GRASS radius 7 at 50 50 rough 3; ring DIRT width 4 radius 20 around 50 50 gaps 12
The Two Horns | two curved islands that face each other like horns, one in the northwest and one in the southeast | WATER | line GRASS width 7 through 30 42, 38 30, 50 26, 62 30, 70 42; line GRASS width 7 through 30 58, 38 70, 50 74, 62 70, 70 58

# A fantasy world map set, a dark kingdom, elf woods, dwarf hills, that kind of thing. Give every one its own mood.
The Dark Gate | black dead woods in a ring with one gate only, and cracked earth inside it | DIRT | ring DLC_FORESTDEAD width 5 radius 20 around 50 50 gaps 1; spot DLC_CRACKED radius 12 at 50 50 rough 3
The Elven Wood | a wood of seven round groves with light green paths of leaves between them | GRASS | spot LEAVES radius 22 at 50 50 rough 4; spot FOREST radius 5 at 50 50; spot FOREST radius 5 at 50 34; spot FOREST radius 5 at 64 42; spot FOREST radius 5 at 64 58; spot FOREST radius 5 at 50 66; spot FOREST radius 5 at 36 58; spot FOREST radius 5 at 36 42
The Dwarf Halls | one steep mountain in the middle with a lower step all round it, and a road that climbs it from the south | GRASS | spot DIRT3 radius 15 height 3 at 50 50 rough 2; spot DLC_ROCK radius 7 height 6 at 50 50; line ROAD width 2 through 0 99, 38 62
The Dead Marsh | a wide mere with a dry island in it, dead trees at its edge | GRASS | spot MUDDY_SHALLOW radius 19 at 50 50 rough 5; spot GRASS radius 6 at 50 50 rough 2; spot DLC_FORESTDEAD radius 3 at 34 34; spot DLC_FORESTDEAD radius 3 at 66 66; spot DLC_FORESTDEAD radius 3 at 66 34; spot DLC_FORESTDEAD radius 3 at 34 66
The White Waste | endless snow with a frozen lake toward the west and another toward the east | SNOW | spot ICE radius 8 at 34 34 rough 4; spot ICE radius 8 at 66 66 rough 4
The Last Bridge | a deep river from west to east that can be crossed at one place only, right in the middle | GRASS | line DEEP_WATER width 7 through 0 0, 30 34, 70 66, 99 99; spot SHALLOW radius 5 at 50 50

# Greek city-states! seas and mountains, everybody close to the coast, one map with all of it
The Isthmus | sea on both sides, southwest and northeast, and a broad neck of land between them | GRASS | edge WATER depth 20 from southwest rough 3; edge WATER depth 20 from northeast rough 3
The Hot Gates | a mountain along the northwest side, the sea along the southeast side, and the road between them | GRASS | line DIRT3 width 8 height 5 through 14 24, 50 20, 86 24; edge WATER depth 16 from southeast rough 3; line ROAD width 2 through 0 52, 50 48, 99 52
The Cyclades | nine small islands in three rows in the middle of the sea | WATER | spot DIRT radius 4 at 34 34; spot DIRT radius 4 at 50 34; spot DIRT radius 4 at 66 34; spot DIRT radius 4 at 34 50; spot DIRT radius 4 at 50 50; spot DIRT radius 4 at 66 50; spot DIRT radius 4 at 34 66; spot DIRT radius 4 at 50 66; spot DIRT radius 4 at 66 66
The Oracle | a high round terrace in the middle with olive woods below it, open on four sides | GRASS | spot DLC_ROCK radius 7 height 5 at 50 50; ring MEDITERRANEAN_FOREST width 4 radius 16 around 50 50 gaps 4
The Vale of Sparta | a long valley from north to south between two mountains, and a small stream down its middle | GRASS | line DIRT3 width 6 height 5 through 72 12, 46 38, 20 64; line DIRT3 width 6 height 5 through 84 38, 60 62, 36 88; line SHALLOW width 2 through 99 0, 50 50, 0 99
The Gulf | an arm of the sea that enters from the east corner and ends in the middle of the land | GRASS | line BEACH width 14 through 99 99, 74 74, 48 48; line WATER width 10 through 99 99, 74 74, 50 50

# incas and jungle. high places, terraces, thin roads. also some maps with no height at all pls
The Terraces | three steps of a mountain, one upon the other, in the middle of the land | GRASS | spot GRASS3 radius 17 height 2 at 50 50 rough 2; spot DIRT radius 12 height 4 at 50 50 rough 2; spot DLC_ROCK radius 6 height 6 at 50 50
The Rope Bridge | a gorge with a river from the northwest side to the southeast side, high banks, and one crossing in the middle | GRASS | line DIRT width 13 height 4 through 50 0, 44 32, 56 68, 50 99; line WATER width 5 through 50 0, 44 32, 56 68, 50 99; spot SHALLOW radius 6 at 50 50
The Lost City | a paved city with four roads, deep inside a ring of jungle | GRASS | ring JUNGLE width 7 radius 23 around 50 50 gaps 4; line ROAD2 width 3 through 30 30, 70 70; line ROAD2 width 3 through 70 30, 30 70; spot ROAD2 radius 8 at 50 50
The Flat Green | jungle groves on ground as flat as a table: eight of them in a wide circle | GRASS | ring JUNGLE width 7 radius 22 around 50 50 gaps 8
The High Lake | a lake upon a high plain, with the towns below | GRASS | spot DIRT3 radius 18 height 4 at 50 50 rough 3; spot WATER radius 9 at 50 50 rough 2
The Long Stair | one long ridge from the north to the south, cut by a pass at the middle | GRASS | line DIRT3 width 7 height 5 through 88 12, 60 40; line DIRT3 width 7 height 5 through 40 60, 12 88; line ROAD width 2 through 10 10, 90 90

# Africa: savannah, the great river Niger, deserts. Lions and elephants everywhere please. Many layouts.
The Bend of the Niger | a river that enters on the southwest side, bends to the northeast in the dry land, and leaves on the southeast side | DLC_SAVANNAH | line WATER width 4 through 0 30, 34 26, 64 38, 68 66, 60 99; spot SHALLOW radius 4 at 34 26; spot SHALLOW radius 4 at 68 66
The Watering Place | one wide pool in the middle with a muddy edge, where every beast comes to drink | DLC_SAVANNAH | spot MUDDY_SHALLOW radius 13 at 50 50 rough 4; spot WATER radius 7 at 50 50 rough 3
The Acacia Belt | a belt of thin acacia woods from west to east with three openings | DLC_SAVANNAH | line DLC_ACACIAFOREST width 5 through 5 5, 20 20; line DLC_ACACIAFOREST width 5 through 30 30, 43 43; line DLC_ACACIAFOREST width 5 through 57 57, 70 70; line DLC_ACACIAFOREST width 5 through 80 80, 95 95
The Edge of the Desert | desert over the whole north corner and savannah over the rest, with a pool where they meet | DLC_SAVANNAH | edge DESERT depth 45 from north rough 6; spot WATER radius 5 at 66 34
The Salt Caravans | desert with three small wells in a line from north to south and a track between them | DESERT | line DIRT width 2 through 90 10, 50 50, 10 90; spot SHALLOW radius 4 at 70 30; spot SHALLOW radius 4 at 50 50; spot SHALLOW radius 4 at 30 70
The Granite Domes | four bald round hills, two to the west and two to the east, steep enough to hold | DLC_SAVANNAH | spot DLC_ROCK radius 5 height 5 at 32 46; spot DLC_ROCK radius 5 height 5 at 46 32; spot DLC_ROCK radius 5 height 5 at 68 54; spot DLC_ROCK radius 5 height 5 at 54 68

# The same valley in every season and every state: spring flood, summer, autumn, winter, war, peace.
Spring Flood | a river from west to east that has left its bed: broad shallows on both sides of the deep water | GRASS | line SHALLOW width 14 through 0 2, 30 28, 50 52, 72 68, 99 97 rough 3; line WATER width 4 through 0 2, 30 28, 50 52, 72 68, 99 97; spot SHALLOW radius 4 at 30 28; spot SHALLOW radius 4 at 72 68
High Summer | the same river from west to east, gone to a string of four pools in cracked mud | DIRT | line DLC_CRACKED width 6 through 0 2, 30 28, 50 52, 72 68, 99 97; spot WATER radius 3 at 18 18; spot WATER radius 3 at 39 39; spot WATER radius 3 at 61 61; spot WATER radius 3 at 82 82
Late Autumn | the river from west to east with autumn woods along it and two fords | LEAVES | line WATER width 4 through 0 2, 30 28, 50 52, 72 68, 99 97; line DLC_FORESTAUTUMN width 4 through 44 28, 60 42; line DLC_FORESTAUTUMN width 4 through 40 58, 56 72; spot SHALLOW radius 4 at 30 28; spot SHALLOW radius 4 at 72 68
Deep Winter | the river from west to east frozen hard, a white road for any army | SNOW | line ICE width 6 through 0 2, 30 28, 50 52, 72 68, 99 97; spot SNOW_FOREST radius 4 at 62 34; spot SNOW_FOREST radius 4 at 36 66
The Burnt Valley | after the war: the river from west to east, black stumps on both banks, one ford left | DIRT | line WATER width 4 through 0 2, 30 28, 50 52, 72 68, 99 97; spot DLC_FORESTDEAD radius 5 at 64 36 rough 3; spot DLC_FORESTDEAD radius 5 at 36 64 rough 3; spot SHALLOW radius 5 at 50 52
Market Day | in peace: the river from west to east, a road across it from north to south, and a paved square on the ford | GRASS | line WATER width 4 through 0 2, 30 28, 50 52, 72 68, 99 97; line ROAD width 3 through 99 0, 50 51, 0 99; spot ROAD radius 7 at 50 51

# Closed maps for people who like to boom. walls of trees, few ways in. ten or so and all different
The Chambers | a cross of thick forest with a narrow gap in each arm, so that the land falls into four rooms | GRASS | line FOREST width 6 through 50 0, 50 22; line FOREST width 6 through 50 31, 50 69; line FOREST width 6 through 50 78, 50 99; line FOREST width 6 through 0 50, 22 50; line FOREST width 6 through 31 50, 69 50; line FOREST width 6 through 78 50, 99 50
The Hourglass | two forests that reach from the southwest side and the northeast side toward the middle and leave a narrow waist | GRASS | line FOREST width 12 through 0 50, 38 50; line FOREST width 12 through 62 50, 99 50
The Snail | a curl of forest around the middle, with one long way in from the southeast | GRASS | line PINE_FOREST width 4 through 40 64, 28 50, 36 32, 54 28, 70 40, 70 58, 58 68; line PINE_FOREST width 4 through 44 56, 42 46, 50 41
The Green Bar | one unbroken bar of forest from west to east: chop through it or go by the two ends | GRASS | line FOREST width 7 through 16 16, 50 50, 84 84
The Thicket | the whole middle is one jungle, with a clearing in it that no road reaches | GRASS | spot JUNGLE radius 21 at 50 50 rough 4; spot GRASS3 radius 6 at 50 50
The Three Gates | a belt of pines from north to south with three gates, a pond before the middle one | GRASS | line PINE_FOREST width 5 through 99 0, 82 17; line PINE_FOREST width 5 through 72 27, 56 43; line PINE_FOREST width 5 through 44 55, 27 72; line PINE_FOREST width 5 through 17 82, 0 99; spot SHALLOW radius 4 at 42 42

# emperors of Rome, a map for each of them. Augustus, Trajan, Hadrian and the rest. Make them fit the man.
Augustus | order and peace: green land, a paved square in the middle, and four straight roads to the four corners | GRASS | line ROAD width 3 through 0 0, 99 99 rough 0; line ROAD width 3 through 99 0, 0 99 rough 0; spot ROAD2 radius 8 at 50 50
Tiberius | a rocky island apart from everyone, alone in the middle of the sea | WATER | spot GRASS radius 9 at 50 50 rough 4; spot DLC_ROCK radius 4 height 6 at 50 50
Claudius | the crossing to Britain: a strait from the southwest side to the northeast side, shallow in two places | GRASS | line BEACH width 13 through 0 50, 50 47, 99 52; line WATER width 9 through 0 50, 50 47, 99 52; spot SHALLOW radius 6 at 30 48; spot SHALLOW radius 6 at 72 49
Trajan | the great river from west to east, and a causeway of shallows across it in the very middle, where his bridge stood | GRASS | line WATER width 6 through 0 6, 30 34, 50 50, 70 66, 99 94; line SHALLOW width 4 through 57 43, 43 57 rough 0
Hadrian | his wall from the southwest side to the northeast side, a raised bank with five gates | GRASS | line DIRT width 3 height 3 through 0 50, 12 50 rough 0; line DIRT width 3 height 3 through 20 50, 32 50 rough 0; line DIRT width 3 height 3 through 40 50, 46 50 rough 0; line DIRT width 3 height 3 through 54 50, 60 50 rough 0; line DIRT width 3 height 3 through 68 50, 80 50 rough 0; line DIRT width 3 height 3 through 88 50, 99 50 rough 0
Marcus Aurelius | the cold frontier: a frozen river from west to east, pine woods on its northern bank and snow on the ground | GRASS_SNOW | line ICE width 6 through 0 4, 32 30, 66 70, 99 96; line PINE_FOREST width 4 through 48 24, 62 38; line PINE_FOREST width 4 through 70 46, 82 58
'''


def giants():
    """[(wish, [(name, looks, ground, drawing)])]"""
    out = []
    for block in GIANTS.strip().split('\n\n'):
        wish, *rows = block.split('\n')
        out.append((wish.lstrip('# '), [(a, b, c, d.replace('; ', '\n')) for a, b, c, d in (r.split(' | ') for r in rows)]))
    return out


# Exercises for the compass. Each is turned to all four quarters by the program, and the words turn with it.
# four names | the wish | what it looks like | the ground | the drawing
TURNED = '''
The Straight River, The Old Border, The Drawn Sword, The Long Ditch | A river map, plain and fair. | a river from the west corner to the east corner with a ford in the middle | GRASS | line WATER width 4 through 0 0, 50 50, 99 99; spot SHALLOW radius 4 at 50 50
The Side Door, The Cut, The Second River, The Miller's Stream | something with a river, but not through the corners | a river from the northwest side to the southeast side with two fords | GRASS | line WATER width 4 through 50 0, 46 30, 54 70, 50 99; spot SHALLOW radius 4 at 46 30; spot SHALLOW radius 4 at 54 70
The Low Shore, The Salt Wind, The Fishers' Side, The Long Beach | One side of the map should be sea. | the sea along the northwest side with a strip of beach before it | GRASS | edge BEACH depth 18 from northwest rough 3; edge WATER depth 14 from northwest rough 3
The Corner Sea, Land's End, The Last Harbour, The Gull's Corner | I want sea in just one corner, for a few docks. | the sea in the north corner and dry land everywhere else | DIRT | edge BEACH depth 32 from north rough 3; edge WATER depth 28 from north rough 3
The Lone Hill, The Watchman, The Shepherd's Hill, The Old Fort | a hill that is nearer to some than to others | one steep hill toward the north corner, and a pond toward the south corner | GRASS | spot DIRT radius 7 height 5 at 67 33 rough 2; spot WATER radius 5 at 33 67
The Side Wood, The Charcoal Wood, The King's Wood, The Dark Side | A big wood on one side only. | a deep forest along the northwest side, and open ground before it | GRASS | edge FOREST depth 13 from northwest rough 4
The Half Belt, The Broken Hedge, The Stopped Wall, The Forester's Line | forest that cuts half of the map in two and stops | a belt of forest from the west corner to the middle, and nothing beyond it | GRASS | line FOREST width 5 through 0 0, 46 46
The Oasis Side, The Green Well, The Date Palms, The Resting Place | desert with a green place that is not in the middle | an oasis toward the northwest side with a pool in it | DESERT | spot GRASS radius 9 at 50 26 rough 3; spot WATER radius 4 at 50 26
Twin Lakes, The Two Eyes, The Sisters, The Pair | two lakes, one on each side of the middle | a lake toward the west corner and another toward the east corner | GRASS | spot WATER radius 7 at 34 34 rough 3; spot WATER radius 7 at 66 66 rough 3
The Road Home, The Post Road, The Legion's Road, The Straight Way | just a road and open land, honest fighting | a road from the north corner to the south corner with a paved square in the middle | GRASS | line ROAD width 3 through 99 0, 50 50, 0 99; spot ROAD radius 6 at 50 50
The Landing, The Near Island, The Sail in Sight, The Ferry | Sea map with one island that matters. | one large island toward the north corner and a small one toward the south corner | WATER | spot GRASS radius 10 at 66 34 rough 4; spot GRASS radius 5 at 32 68 rough 2
The Long Bay, The Finger, The Ship Road, The Deep Arm | the sea should come right into the land | an arm of the sea from the northwest side to the middle of the land | GRASS | line BEACH width 11 through 50 0, 50 25, 50 48; line WATER width 7 through 50 0, 50 25, 50 47
'''
TURN = {'west': 'north', 'north': 'east', 'east': 'south', 'south': 'west', 'northwest': 'northeast', 'northeast': 'southeast', 'southeast': 'southwest', 'southwest': 'northwest'}


def turned():
    """[(wish, name, looks, ground, drawing)]: a quarter turn takes the west corner to the north, and `x y` to `99-y x`."""
    out = []
    for row in TURNED.strip().split('\n'):
        names, wish, looks, ground, drawing = row.split(' | '); drawing = drawing.replace('; ', '\n')
        for name in names.split(', '):
            out.append((wish, name, looks, ground, drawing))
            words = lambda t: re.sub(r'\b(?:north|south)?(?:west|east)\b|\b(?:north|south)\b', lambda m: TURN[m[0]], t)
            looks = words(looks)
            drawing = '\n'.join(re.sub(r'(?<=from )\w+', lambda m: TURN[m[0]], l) if l.startswith('edge') else re.sub(r'\b(\d+) (\d+)(?=,|$| rough)', lambda m: f'{99 - int(m[2])} {m[1]}', l) for l in drawing.split('\n'))
    return out
