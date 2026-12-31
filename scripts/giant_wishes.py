"""Giant maps for giant_lessons.py, written by hand: a wish, then its layouts.
Layout: name | what it looks like | the ground | the drawing, its lines parted by ;
0 0 is the west corner, 99 0 the north, 99 99 the east, 0 99 the south. So `0 0 .. 99 99` runs from west to east, and `99 0 .. 0 99` from north to south."""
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
The Crossroads | two roads that meet in the middle on a great square, with gold at the meeting | GRASS | line ROAD width 2 through 0 0, 50 50, 99 99; line ROAD width 2 through 99 0, 50 50, 0 99; spot ROAD radius 6 at 50 50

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
'''


def giants():
    """[(wish, [(name, looks, ground, drawing)])]"""
    out = []
    for block in GIANTS.strip().split('\n\n'):
        wish, *rows = block.split('\n')
        out.append((wish.lstrip('# '), [(a, b, c, d.replace('; ', '\n')) for a, b, c, d in (r.split(' | ') for r in rows)]))
    return out
