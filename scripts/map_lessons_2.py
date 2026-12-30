"""Requests and introductions for the maps of the older archive. One per line: file | request | introduction."""
FOLDER = "rms/misc"
LESSONS = """
real_world_amazon.rms | Real world map of the Amazon please. | *Flumen maximum.* The game's Real World maps do not grow their coast by chance: it is drawn in a scenario kept beside the script, and the script dresses it in terrain, wood and beasts. This one is the Amazon.
real_world_antarctica.rms | I saw there's a real world Antarctica. What does a script for that look like, and how is it different from drawing a polar map from scratch? | Much shorter, for a start. The land comes from a scenario that holds the shape of the continent, so the script need only paint it with snow, dead forest and gravel. *Brevis, sed frigida.*
real_world_aralsea.rms | Can you do the Aral Sea in autumn colours? | A sea that the maps remember better than the shore does. The Aral Sea, dressed in autumn woods and dry grass.
real_world_australia.rms | Australia as a real world map, please. | *Terra australis*, no longer unknown. The Real World map of Australia.
real_world_blacksea.rms | Real world map of the Black Sea? I want to play Byzantines on it. | Jason sailed it for a fleece; you may have to fight for the sheep. The Black Sea, on the game's own coastline.
real_world_bohemia.rms | Something in central Europe, inland and forested. Czech lands maybe. | A bowl of hills full of trees. The header names this the Czech Republic and calls it a hidden map; the file is named for Bohemia.
real_world_britain.rms | Britain, as a real world map. | *Britannia*, where Caesar found much rain and little silver. Here is the whole script.
real_world_byzantium.rms | Give me the lands around Constantinople as a map. | The city where two seas argue over one wall. The Real World map of Byzantium.
real_world_caribbean.rms | Caribbean islands map, real geography. | Sun, sugar and gunpowder. The Real World Caribbean, whole.
real_world_caucasus.rms | Mountains between the Black Sea and the Caspian. Can you do that one? | Where Prometheus was chained, and one sees why he complained of the view. The Caucasus.
real_world_china.rms | A real map of China. | A country that required the world's longest wall, and used it. Here is China.
real_world_eastafrica.rms | East Africa, real world style, savannah and heat. | *Ex Africa semper aliquid novi*, says Pliny: out of Africa, always something new. East Africa, with savannah and desert under a desert light.
real_world_france.rms | Can you write me a real world France map? | *Gallia est omnis divisa*, though in how many parts will depend on your lobby. France, in full.
real_world_india.rms | India please, with jungle and predators. | Alexander's men turned back before they reached the best of it. India, and the script gives its predators a modern placement of their own.
real_world_indochina.rms | Indochina real world map with thick jungle. | Green above, green below, and rivers between. Indochina, entire.
real_world_indonesia.rms | Indonesia. Loads of islands and mangroves. | More islands than a senator has creditors. Indonesia, with mangrove forest and white shallows.
real_world_italy.rms | Italy, of course. The real shape of it. | *Italiam! Italiam!* You ask for my own country, and I am too fond of it to trim a line. The Real World map of Italy.
real_world_jutland.rms | Map of the Norse lands, Denmark and around there, snowy. | Longships need short beaches. The file calls it Jutland and its header the Norse Lands: snow, snow-covered pine, and a winter light.
real_world_madagascar.rms | Madagascar map? | An island that keeps its own counsel, and its own animals. Madagascar, complete.
real_world_malacca.rms | The Strait of Malacca, for naval trade games. | Whoever holds a strait holds everybody's purse. Malacca, with bright shallows, beaches and jungle.
real_world_manchuria.rms | I want a real world map with way more detail than the old ones. Manchuria, Korea, the Mongol steppe, the Wall. Put everything in. | *Nihil omittam*, I shall omit nothing. Manchuria, by Forgotten Empires, shows how far the Real World form has come: where the old ones are a page or two, this one names region after region with placeholder terrains and dresses each apart.
real_world_mideast.rms | Middle East, real geography, desert. | Where the first cities were, and therefore the first sieges. The Middle East.
real_world_nippon.rms | Japan real world map please. | Bamboo, pine, and sea on every side. The Real World map of Japan.
real_world_philippines.rms | The Philippines, tropical water and beaches. | A country the sea has not finished cutting out. The Philippines.
real_world_siberia.rms | Siberia! Snow and pines and ice. | You will want a warmer toga. Siberia, in snow, ice and pine.
real_world_spain.rms | Spain as a real world map. | *Hispania*, which gave Rome its silver and, in Trajan, one of its best emperors. The whole of the script follows.
real_world_texas.rms | Do Texas lol | They tell me everything is larger there, so I have not shortened it. Texas, *in toto*.
real_world_westafrica.rms | West Africa for a Malians game. | Gold, salt and a very long road between. West Africa, from the desert to the forests.
real_world_world.rms | The whole world as one map. | *Orbis terrarum*, and all of it contested. The Real World map of the World itself.
special_map_borderstones.rms | One of the special maps, with a border running between the players? | *Terminus*, the god of boundary stones, yielded to nobody, not even Jupiter. This is the special map Border Stones. As with the others of its kind, a scenario supplies the shape and the script supplies the dress.
special_map_canyons.rms | A special map with canyons, desert colours. | The file's own note calls it "Cliffy one". Canyons: cracked earth, savannah and dragon trees.
special_map_enemyarchipelago.rms | Special map script where everyone's on enemy islands. | Neighbours, but not friends. Enemy Archipelago, with its season drawn by lot.
special_map_enemyislands.rms | Can I get the script for Enemy Islands, special map? | Short and sound. Enemy Islands, whole.
special_map_farout.rms | The Far Out special map please, random seasons. | A long march from anywhere, this one. Far Out.
special_map_frontline.rms | I want to see how a special map with a front line is written. | Nearly all of it is paint and planting, for the ground is already drawn in its scenario. Front Line.
special_map_holyline.rms | Special map with relics along a line in the middle? | *Via sacra*, more fought over than walked. Holy Line.
special_map_innercircle.rms | Inner Circle special map script. | The author's note gives it a second name, "Baobab Dive". Inner Circle.
special_map_journeysouth.rms | A special map that goes from snow in the north to warm lands in the south. | *Ad meridiem*, toward the sun. Journey South uses snow, dry grass and earth upon the one map.
special_map_jungleislands.rms | Jungle Islands, the special map. All of it. | Rainforest to the water's edge. Jungle Islands, with nothing removed.
special_map_junglelanes.rms | Special map where the jungle makes lanes. | One path in, one path out, and somebody waiting on it. Jungle Lanes.
special_map_motherland.rms | Motherland special map. | *Patria.* Here it is.
special_map_openplains.rms | Can you show me the Open Plains special map script? | Cavalry country. Open Plains, one of the shortest of its family and so a good one to begin with.
special_map_ringofwater.rms | Special map: a ring of water. | A moat worthy of a giant. Ring of Water.
special_map_snakeforest.rms | A winding forest special map, called Snake Forest I think? | You remember rightly. Snake Forest: it is longer than most special maps, chiefly because it carries many seasons.
special_map_snakepit.rms | Snake Pit special map, full code. | *Latet anguis in herba*, a snake lies hidden in the grass, as Virgil warns. Snake Pit.
special_map_sprawlingstreams.rms | Special map with streams going everywhere, autumn feel. | Water that cannot make up its mind. Sprawling Streams, in dry grass under an autumn light.
special_map_swirlingriver.rms | Swirling River special map. | A river drawn by a potter's wheel. Here is the script entire.
special_map_theeye.rms | The Eye special map, not the Zetnus one, the official special map version. | A sensible distinction, for they are quite different works. In this one the shape comes from a scenario beside the script, which need place no lands at all.
special_map_twinforests.rms | Twin Forests special map. | As Rome has Romulus and Remus, this has its woods. Twin Forests, whole.
special_map_yinyang.rms | Yin Yang map please! | Two halves, each with a seed of the other. A handsome figure, and here is the script.
Acclivity.rms | I want a big detailed map where everyone starts on high ground and has walls, with loads of options like nomad and empire wars supported. | *Acclivitas*, the upward slope; Caesar uses the very word for hills he would rather not have climbed. Acclivity, by Chrazini, is a full-scale modern script in which the settings, the constants and every game mode live in the one file.
AfricanClearing.rms | African map with a clearing and water around it, random seasons. | The header credits Papaya's Bedouins as its inspiration. African Clearing uses nearly two hundred small lands to give the clearing its outline.
Aftermath.rms | A map that looks like a war already happened there. Ruined roads, burnt woods, outposts. | *Post bellum.* Aftermath, by Chrazini, lays broken road under your town and sets a ring of outpost sites on raised ground about the middle.
Alpine_Lakes.rms | Alpine Lakes: cold mountain lakes and pine woods. | Cold, clear, and well stocked. Alpine Lakes gives thought to the lakes beside each player before anything else.
AmazonTunnel.rms | Amazon Tunnel for DE, up to date version please. | A green corridor with a quarrel at each end. This is the 2023 text of The Amazon Tunnel, and it holds a separate setting for a free for all.
Aquarena.rms | Arena, but with water in the middle and sea walls and gates. | *Naumachia!* We used to flood the arena for exactly this. Aquarena, by Capture Age, sets sea walls, gates and towers about its water.
Arabia.rms | Give me the actual modern DE Arabia script, all of it. I want to learn how the pros do it. | An excellent master to copy from. This is Arabia by Forgotten Empires, version 3.1. Study the order of the work: settings, then themes, then lands, then terrain blends laid one upon another, and only then the objects.
Archipelago.rms | Archipelago map, with extra resource islands. | A scattering of islands, some with owners and some with prospects. Archipelago of 2023, with its resource islands made in two sizes, medium and large.
Atacama.rms | A dry map like the Atacama with a wood in the centre. | The driest ground on earth, by reputation. The header credits Mr ED with the original Atacama.
BR_BattleontheIce.rms | A huge battle royale map on a frozen lake, with camps to raid. | In 1242 the ice at Lake Peipus was said to have given way beneath the knights; tread lightly. Battle on the Ice is very long, because every camp is placed by hand where the players cannot see it from their start.
BR_ElDorado.rms | El Dorado battle royale. | Everyone sought it, and nobody brought back the receipt. El Dorado: jungle, shallows and starting heroes.
BR_FallofAxum.rms | Battle royale in ancient Ethiopia, with siege workshops to capture. | *Sic transit gloria.* Fall of Axum, of 2022, scatters camps about the middle land; its own notes mention a cracked siege workshop among them. The header still marks it as work in progress.
BR_FallofRome.rms | Battle royale: the fall of Rome. | You ask a Roman for this? Very well; I shall be brave. Fall of Rome fills its map with camps, each set out of sight of the starting places. Hundreds of objects, and not one omitted.
BR_TheMajapahitEmpire.rms | Battle royale map in medieval Java. | An empire of islands and spice. The Majapahit Empire, with jungle grass, mangrove shallows and beaches.
Baltic.rms | Baltic map, the current version with random seasons. | *Mare Suebicum*, as Tacitus knew it. Baltic, in its updated text, draws its season by lot and may lay ice upon the water.
Bay Battle.rms | Can you make a horseshoe-shaped map with a bay and an island inside it? | A harbour with its arms open and a dagger in the middle. Bay Battle, by Gatsuca: hold the bay and you hold the day. The horseshoe is made from forty lands.
Black_Forest.rms | hey dumbass, build me a map like black forest, the modern one, and dont mess it up | *Porce impudens!* Impudent swine! I shall do as you wish, but only because the forest never did me any harm. Behold *Silva Nigra*, where patience is a weapon; you may find it a novelty. Black Forest by Forgotten Empires, version 2.1, with themes chosen at random and ponds among the trees. It is complete, and it is not messed up.
Blind_Random.rms | How do I make a map that secretly picks one of twenty other maps? | By casting lots. Twenty branches of five in the hundred each, and every one hands the work to another script through `#include_drs`. Note that five times twenty makes exactly one hundred, as it should.
Bog_Islands.rms | Swampy island map, short script. | Dry feet are a luxury. Bog Islands, in few lines: mangrove, shallows and leaves.
Bogland.rms | Modern bog map where the land's half underwater and there are reeds and mangroves. | *Paludes*, the marsh, which has ruined better generals than any enemy. Bogland by Forgotten Empires, version 2.0.
Border Dispute.rms | Two sides, a swampy border in the middle, forests for a frontier. | Most wars begin as a quarrel over a ditch. Border Dispute by Forgotten Empires sets the players about a swamp at the very centre and draws its colours from several themes.
Canals.rms | A map cut up by canals, in a proper pattern. Doesn't matter how long the script needs to be. | A canal is a river that has learned manners. Canals, by Forgotten Empires, sets down more than two hundred and fifty lands in exact places and then joins the zones between them.
Capricious.rms | One of the old Ensemble maps remade for DE, something unpredictable. | The name is the design. Capricious is an Ensemble Studios map of the year 2000, reimagined by Forgotten Empires, with water pressing in from the edges.
Chaos Pit.rms | A map with a big pit in the middle that everyone has to go down into. | *Facilis descensus*, says Virgil: the way down is easy. It is the climbing back. Chaos Pit was made by TheMadCADer and reimagined by Forgotten Empires.
Cliffbound.rms | African savannah with cliffs hemming everything in, and support for all the game modes. | Nature's own masonry. Cliffbound by Forgotten Empires puts cracked desert and water at the centre, savannah and acacia round about, and cliffs between.
Coastal.rms | Coastal, the classic, with more seasons. | The old coast in new clothes. Coastal, with its extra seasons and its later update.
CoastalForest.rms | Coastal Forest for two teams, fighting over gold in the middle. | Its notes say it is best with two teams, because everything turns on the central gold. The coast is drawn by well over a hundred lands.
Continental.rms | Can you show me Continental with the random seasons? | One continent, several climates, one winner. Continental, entire.
Crater.rms | Everyone starts around the edge of a crater and the stuff's in the bottom. | *In medio stat*, in the middle it stands, whatever it may be. Crater, of 2021.
Crater_Lake.rms | oi toga boy, crater lake, chop chop | Toga boy! Men have been fed to lampreys for less. You shall have your map, but I want it known that I am doing it for the lake. Crater Lake makes its inland sea first, and then a spire within it: a tower no mason raised.
Crossroads.rms | Crossroads map with raised ground at the junctions. | Hecate was worshipped where three roads met, and merchants robbed there. Crossroads, of 2021.
Crownwood.rms | Hills all over with woods crowning them. | A wreath for every summit. Crownwood, by Chrazini, plants more than fifty wooded hills as separate lands.
Dingos.rms | Remake of the old Dingos map with the scrubby middle and wild dogs. | The hounds of the south, who bow to nobody. Dingos, from Ensemble Studios in the year 2000, reimagined by Forgotten Empires.
Dorothea Quarry.rms | A flooded quarry in the middle of the map. | Where my stone came from, the water has since moved in. Quarry, by Chrazini: shallows at the heart, with several smaller basins beside them, and autumn woods around.
Dunesprings.rms | Desert outside, but green in the middle with springs. | *Fons vitae.* Dunesprings by Forgotten Empires: sand at the rim, grass within, and ponds at the heart. A long script, for it carries the full machinery of the modes with it.
Enclosed.rms | Jungle map where each player is enclosed, with mangrove corners. | Privacy, until the rams arrive. Enclosed, by Chrazini, shuts its corners behind mangrove swamp and fills the rest with rainforest.
Eruption.rms | Volcano in the middle of the map, please! And nothing left out. | Pliny the Elder sailed toward one; the Younger wrote it down from a safe distance. Take the nephew's part. Eruption, by Chrazini, sets the volcano in the midst upon land raised to heights of twelve and sixteen, with grass and snow among its terrains.
FOREST NOTHING AI.rms | Forest Nothing that the AI can actually play on. | A forest where even the machines may find their way. Gatsuca's version is based on Forest Nothing DE by MerlinMadHat, and made compatible with the AI.
Forest Breach.rms | A map where the forest's thin enough to break through in certain places. | *Per silvas, per hostes*, through woods, through enemies. Forest Breach by Forgotten Empires puts woods in the four corners and a clearing at the centre.
Forest Michi.rms | Michi-style map: a wall of forest between the two teams that you have to cut or blast through. | A wall that grows is still a wall. Forest Michi, by Gatsuca: chop, or blow, your way through the trees to reach your foes.
Forest River.rms | Teams split by rivers and thick forest. | First the axe, then the boat. Forest River, by Gatsuca, divides the teams with both wood and water.
Fortress.rms | Fortress, the latest version. You start with a castle and walls. | *Domus et munitio.* Fortress of 2023, with its season drawn by lot.
FourLakes.rms | Four lakes, players between them. | Four waters and every shore disputed. The header credits MadCADer's Cross for the idea.
FrigidLake.rms | Frozen lake map where the towns are by icy shallows, big modern script. | The fish are fresh, at least. Frigid Lake, by Chrazini, sets shallows at the centre and snow-dressed autumn woods around.
Ghost_Lake.rms | Ghost Lake. | A lake where nothing lives and much is found. Ghost Lake, of 2020, whole.
Glacis.rms | Every town on a defensive slope, like a proper fortress with a glacis. | You know your trade! A glacis denies the enemy both cover and foothold. Glacis, by Chrazini, lays its unbuildable ring of rock beneath a raised town.
Glade.rms | Glade, the DE one. Clearings in deep woods with lots of variety. | *In luco*, within the grove. Glade by Forgotten Empires, version 1.0, builds its outer forest from several layers, so that the edge of the wood never looks cut with a knife.
Gold_Rush.rms | Gold Rush with all the modern updates. | *Auri sacra fames*, the accursed hunger for gold, says Virgil, who never held the middle. Gold Rush in its updated text. A useful note within explains that a terrain of leaves is used to keep lakes away from the players.
GoldenSwamp.rms | Swamp in the middle, king of the hill sort of feel, based on HenkDeSuperNerd's Cup. | The credit is in the header: Golden Swamp was inspired by Henk's Cup. The centre is a broad mangrove shallow.
Golden_Stream.rms | Savannah towns around the edge, central island, mangroves, dragon trees. Go big. | *Magnum opus* requested, *magnum opus* delivered. Golden Stream by Forgotten Empires, with an island in the middle and mangrove along the water.
Graupel.rms | Cold map with ice in the middle and transports, soft snow everywhere. | Graupel is the hail that could not commit. By Forgotten Empires: four frozen waters about the centre, and soft ice beneath the towns.
Graveyards.rms | The old Graveyards map but remade for DE. | *Sit tibi terra levis*, may the earth lie lightly on you. Graveyards, from Ensemble Studios, reimagined by Forgotten Empires, with graves, statues and shrines among the leaves.
Great Plains.rms | Wide open rolling plains, sparse woods, a few ponds. | Room to gallop, and nowhere to hide. Great Plains, by Gatsuca; the author would have you master the veins of resources.
Greenland.rms | Greenland! Snow islands and drifting ice. | Named by a man selling land. Greenland, by Chrazini: snowy isles in the middle, ice that ships may pass, and dead woods on the shore.
Haboob.rms | Sandstorm desert map with a pyramid in the middle. | *Pulvis et umbra sumus*, dust and shadow. Haboob, by Chrazini, sets a Nubian pyramid at the centre upon quicksand, with palms about the towns.
Hengehold.rms | High ground in the centre, towns on slopes, wooded edges. English countryside look. | Someone raised great stones and left no instructions. Hengehold, by Chrazini, lifts its middle to the fourth height and the towns to the second.
Highland.rms | Highland with rivers, random seasons. | Hills, fords, and rain in most of its seasons. Highland, in its updated text.
Hollow_Woodlands.rms | Baobab woodland with a hollow clearing in the centre, desert beyond. | A wood with nothing in the middle but opportunity. Hollow Woodlands by Forgotten Empires.
Islands.rms | The current Islands script, with resource islands. | *Mare nostrum*, or so everyone will say. Islands of 2023, with its extra islands of resources.
Isthmus.rms | A strip of land between two seas. | Corinth grew rich on such a strip by charging everybody. Isthmus by Forgotten Empires: sand and beach, with deep water on either hand.
Karsts.rms | Limestone hills and rock formations, Mediterranean trees. | Water carves better than any chisel, and sends no bill. Karsts by Forgotten Empires.
Kawasan.rms | Waterfall in a bamboo jungle, somewhere in the Philippines. | *Aqua cadens.* Kawasan by Forgotten Empires, version 3.0, steps its ground down from the centre: height four in the middle, three beneath the towns, and nought at the beaches.
Kilimanjaro.rms | Kilimanjaro with snow on top and savannah around it. | Snow beneath the sun: the gods enjoy a contradiction. By Forgotten Empires, version 2.0, its summit stands at a base elevation of ten, and the slopes are built from rings of lands below it.
LandMadness.rms | Land Madness, the version that is in DE. | *Insania terrae.* Made by Biz, and modified and maintained by Chrazini. Every town has a ring of its own.
LandNomad.rms | Nomad without the sea. | No harbour, no dock, no excuses. Land Nomad, of 2022.
Loch Ness.rms | Loch Ness, with the monster in it please. | I have looked into the script on your behalf, and she is there: there is an object named `NESSIE`. By Chrazini, with the long loch drawn from corner to corner by a chain of small lands.
Lowland.rms | Reverse of highland: towns up high, a low plain in between. | *De montibus*, down from the hills. Lowland, by Chrazini, puts every town at the seventh height and the middle at nought.
Mangrove_Jungle.rms | Mangrove Jungle, short version. | Its header gives it a prettier title, The Circle of Greenery. Tigers included.
Marketplace.rms | Each corner has a market you can trade with, and there's a wood in the middle. | *Forum rerum venalium.* Marketplace, by Chrazini, paves its corners with broken road and gives them markets and a pavilion.
Meadow.rms | A pretty meadow map with oaks, but towns still walled and on hills. | Pastoral, until somebody trains cavalry. Meadow, by Chrazini, raises its towns to the sixth height above the grass.
Mediterranean.rms | Mediterranean, classic. | *Mare Nostrum* in the strictest sense. The script is brief and does its work well.
Metropolis.rms | Large bases round an inner sea, the Ensemble map redone. | A city wants a harbour, and here all share one. Metropolis, from Ensemble Studios in 2000, reimagined by Forgotten Empires.
Michi.rms | Michi. The real thing, with the solid wood between the teams. | *Dura lex, sed Michi.* Patience, now. More than three hundred lands are set by position to make one honest wall of trees, and neutral markets are kept visible through the fog.
Migration.rms | Migration map: start on small islands and move to a big one in the middle. | *Omnia mea mecum porto*, I carry all that is mine. Migration of 2023.
Mired.rms | Bamboo swamp with bushy corners. | Boots off, spears up. Mired by Forgotten Empires: a wet green middle, reeds within, and bamboo without.
Moats.rms | Each player's town surrounded by a moat. | *Fossa*, the first thing a legion digs. Moats, from Ensemble Studios in 2000, reimagined by Forgotten Empires.
Mongolia.rms | Mongolia for DE. Steppe, pines, cliffs. | Grass for the horse, and horizon for the rest. Mongolia by Forgotten Empires.
Morass.rms | Swamp map with rainforest in the middle and fishing ponds at the towns. | A morass has no walls because it needs none. Morass, by Chrazini.
Mountain Pass.rms | Mountains with narrow passes through them. | Remember the Caudine Forks, and send scouts. Mountain Pass by Forgotten Empires joins the towns to one another across wooded, snowy heights.
MountainRange.rms | I want the most monumental mountain map possible, a whole range splitting the map with snowy peaks. I don't care if the script is enormous. | Then I shall take you at your word, for this is one of the greatest works in the archive. *Exegi monumentum.* Mountain Range, by Chrazini, sets down over four hundred lands, peak upon peak, at heights from twelve to sixteen. It is given whole.
Mountain_Dunes.rms | Towns up on giant dunes, resources in the low ground. | The high ground, but it slides. Mountain Dunes by Forgotten Empires raises every town to a base elevation of fourteen and sets a ring of resource lands about the middle.
Mountain_Ridge.rms | Mountain ridge map with random seasons. | A spine of stone down the map. Mountain Ridge, of 2020.
Murkwood.rms | A gloomy tangled bamboo forest where you never know where the clearings are. | *Selva oscura*, as a Florentine would later say. Murkwood by Forgotten Empires, on an idea by LaochraGael: its clearings are placed at random positions, so the wood truly must be explored.
Nile Delta.rms | Official Nile Delta with proper team handling. | Egypt, the gift of the river. This text takes pains over the teams: its notes list arrangements such as 5v3, 6v2 and 3v3v2.
Nomad Ruins.rms | Nomad in the ruins of an old city. | *Etiam periere ruinae*, even the ruins have perished; but here some remain. Nomad Ruins, by Gatsuca.
NorthernIsles.rms | Cold northern islands, Scottish or Norse, with old huts about. | *Ultima Thule.* Northern Isles, by Chrazini: rocky shores, pine, and one island in the midst of all.
Oasis.rms | Oasis: a large wood and water in the middle, sand around it. The modern version. | The middle belongs to nobody, which is why everyone is there. Oasis by Forgotten Empires, version 2.0, joins several forest lands about its centre.
Pacific_Islands.rms | Pacific Islands, tropical. | A thousand shores, and not one of them quiet. Pacific Islands, of 2023.
Paradise Island.rms | Paradise island with treasure chests, stone heads and jaguars. | *Et in Arcadia ego.* Paradise Island, from Ensemble Studios, reimagined by Forgotten Empires: a treasure chest, an old stone head, a jaguar, and crocodiles.
Pilgrims.rms | Everyone arrives on one side by ship and settles a new land. | *Per mare ad novas terras.* Pilgrims, from Ensemble Studios in 2000, reimagined by Forgotten Empires, with huts, a bonfire and transport ships at the landing.
Prairie.rms | Prairie with pine woods, the old map redone. | Grass enough to lose an army in. Prairie, from Ensemble Studios, reimagined by Forgotten Empires.
Rampart.rms | Towns linked by paths through hills and pine forest, each one easy to hold. | *Vallum.* We Romans built one every evening. Rampart, by Chrazini, gives every player a land of their own by `assign_to_player`, and lets the hills climb to height ten.
v2.rms | Make me a huge map that generates a different world every time: continents, oceans, islands, biomes by latitude, the whole planet. As sophisticated as you can. | This is the work I would show to anyone who doubts that map-making is architecture. *Orbis terrarum*, made anew each game: Random World, version 2, by HenkDeSuperNerd. Its world is round because its lands are placed so, point by point, and its continents are left to chance within that frame.
Random World_v3.rms | I have Random World v2 by Henk. What does version 3 look like? Give me the entire script. | Version 3 adds colour correction by chance, according to the theme; a 42% chance of a frozen world, with ice outside and frozen crossings; and a chance of a lake near the middle. Its sizes and forests grow a little and its hills shrink. All this the author records at the head of the file.
Random World_v3.2 (frozen).rms | Random World, but always frozen. | *Hiems aeterna.* HenkDeSuperNerd made this very thing: version 3.2, in which the frozen theme has a chance of one hundred in the hundred.
Ravines.rms | Ravines and ibexes, king starts in an outpost sort of thing. | Goats on the heights, and wisdom below. Ravines is brief: the players stand on lands at the seventh height.
RingFortress.rms | Ring Fortress, like the Danish trelleborg forts. | An army that builds in perfect circles is an army to be feared. Ring Fortress, by Chrazini; the script even keeps a terrain named for the Trelleborg.
River_Divide.rms | A river divides the players, with huts and transports on the banks. | *Alea iacta est*, once you have crossed it. River Divide by Forgotten Empires.
Rivers.rms | Rivers with more seasons. | *Panta rhei*, as the Greeks have it. Rivers, in the 2018 text.
Ruin Rumble.rms | Closed map with a ruin in the middle that you plunder. | *Praeda*, the soldier's favourite word. Ruin Rumble, by Gatsuca.
Runestones.rms | Runestones, open map with old stones in the middle. | Letters cut to outlast their readers. Runestones by Forgotten Empires.
SacredSprings.rms | Fish ponds next to each town, sacred grove in the middle, bamboo. | Leave a coin for the nymph. Sacred Springs, by Chrazini: each town has its fishing water, and autumn trees stand in the middle.
Salt_Marsh.rms | Salt Marsh. | Neither land nor sea, and fond of neither. Salt Marsh, with one bonus island and two which its author calls nuisances.
Sandbank.rms | Tropical sandbank with tigers and turtles, short script. | Low ground, high humour. Sandbank: macaws, tigers and turtles among the mangroves.
Sandrift.rms | Dragon trees, sand dunes, quicksand separating the towns. Modern script with every mode. | The sand keeps the border here, and is not to be bribed. Sandrift by Forgotten Empires.
Sardis.rms | Ancient Sardis: burned city, market stalls, fortified walls. | Croesus was rich in it, and Cyrus took it. Sardis, by Capture Age, has burned buildings, market stalls and fortified walls upon a hill of gravel.
Scandanavia.rms | Scandinavia, in snow. | Bring wool. Scandinavia, in the update of 2020; the file name spells it otherwise, and I have left that alone.
Seasons.rms | A map where the whole look changes: could be spring, autumn or winter. | *Tempora mutantur.* Seasons, from Ensemble Studios, reimagined by Forgotten Empires: oak, autumn wood or snow-covered autumn wood, as the lot falls.
SeizeTheMountain.rms | King of the hill on an actual mountain. | *Excelsior!* Seize the Mountain raises its middle land by steps to the seventh height.
Serengeti.rms | Serengeti: savannah, acacias and baobabs. | Its header calls it African Arabia, and that is as good a description as any. Serengeti, whole.
Sherwood Forest.rms | Sherwood Forest, updated. | Every outlaw is an expert in terrain. Sherwood Forest, from Ensemble Studios, reimagined by Forgotten Empires, with clearings among the oaks.
Shipwreck.rms | Island map with a big shipwreck in the centre, barrels washed up, all that. | *Naufragium.* Shipwreck, from Ensemble Studios, reimagined by Forgotten Empires; over a hundred lands draw the round waters about the wreck.
Shoals.rms | Shallow tropical water between the towns, rainforest, sea walls. | One may wade to war here. Shoals, by Chrazini: great shallows in the midst, mangroves in the water, and rainforest ashore.
Shrubland.rms | Dry scrub with a salt pan and acacias. | Little to eat and less to drink. Shrubland by Forgotten Empires.
Siege Breakout.rms | An unbalanced siege map: one or two defenders by a lake, everybody else attacking. | *Obsidio!* Siege Breakout, by Gatsuca, is recommended for three to eight players. Player one defends in games of three to five, and players one and two together in games of six to eight.
Socotra.rms | Socotra with the dragon blood trees. | An island where even the trees bleed red. Socotra, of 2023: its corners are filled by overlapping lands of random size, which is how the outline comes to look natural.
Stonefront.rms | A barrier across the middle and autumn woods. | Stone in front, forest behind. Stonefront, by Chrazini.
Stranded.rms | Castaway map: you're stranded on a desert island ring, transports, huts, bonfire. Go completely overboard with it. | Overboard, for a shipwreck? Very good. *Naufragus sum.* Stranded, by Forgotten Empires, version 2.0, is among the longest scripts in the whole archive, and nearly all of that length is lands: over eighteen hundred, tracing the island's outline point by point. Not one is missing.
Team Glaciers.rms | Team map on glaciers. | Cold ground, warm alliances. Team Glaciers, from Ensemble Studios in 2000, reimagined by Forgotten Empires.
TeamMoats.rms | Moats, but teams share. | One ditch between friends. Team Moats, of 2021.
Team_Islands.rms | Team Islands with random seasons. | An island for each alliance, and the sea for their disagreements. Team Islands, whole.
Thames.rms | A map of the Thames with north and south banks. | We founded Londinium at the best crossing, you will recall. Thames, by Chrazini, gives the north and the south bank different ground.
The_Passage.rms | One sea passage in the middle everyone wants, big modern script. | He who holds the narrows need not chase anybody. The Passage by Forgotten Empires: deep water before each shore, and a beach at the heart.
VolcanicIsland.rms | Volcanic island with little lands all round the coast. | Vulcan keeps a house here. Volcanic Island, of 2021, raises its six central lands and sets sixteen more along the edges.
Vulpine.rms | Foxy little map: pine wood in the middle, special building per player. | *Vulpes pilum mutat, non mores*: the fox changes its fur, not its habits. Vulpine, by Chrazini.
Wade.rms | A map you can wade across, swampy, with a bamboo jungle and an island. | Shields above the waterline, please. Wade, by Chrazini, lays swamp shallows between the towns and a green island in the middle.
Water_Nomad.rms | Water nomad in the tropics. | No town, no road, and wet sandals. Water Nomad, of 2021: a short one.
Wolf_Hill.rms | Wolf Hill. | *Lupus in fabula.* Raised ground in the middle, snow on the low towns, dead and autumn woods, and a snow leopard for company.
Yucatan.rms | Yucatan with jungle, birds and those big stone heads. | A country rich in game and poor in elbow-room. Yucatan by Forgotten Empires, version 2.0.
fortified_clearing.rms | Fortified Clearing. Full file, the steppe yurts and everything. | *Castra in silva*, a camp in the wood. By Forgotten Empires: a hundred lands and more make the round clearing, with yurts, a chapel and pagodas to suit the theme.
nomad.rms | The real modern Nomad script from DE please, uncut. | A few villagers and a horizon. Nomad by Forgotten Empires, version 2.1, complete.
"""
