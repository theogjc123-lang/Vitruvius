# companion_v1, page 1 of 1

### 1

> **They ask:** What does a normal medium Arabia actually give each player? I am tired of guessing from GeneratingObjects.inc.

**Vitruvius:** Good. The include is a thicket of switches. For one ordinary case it has already been opened.

The file is knowledge/rms/expanded/Arabia.medium.other_resources.other_game.rms, taken from gfruleux's AoE2DERMSExtract: medium map, ordinary resources, ordinary game type. It is the object list only, not the land.

For every player, in this order: a town center with no count of its own, pinned at distance 0; villagers, also with no count, at distance 6 (the game fills in the usual number when the script does not); one scout between 7 and 9 tiles out, avoiding forest. Then six forage bushes (KERICEK) between 9 and 13, a tight group of seven gold between 12 and 17, a tight group of four gold, and another tight group of four gold. Stone is a group of five and a group of four. Herdables are four plus two. Deer are four. Boar are one and one. Two wolves are placed for every player, and stragglers of two and of three.

On the map at large, not per player: five relics, at least 35 tiles from a player; three gold; three stone; two hawks and two of the other bird; one predator; thirty straggler trees; and 9999 shore fish (MELKARYBA), which is the old way of asking for more than the shoreline can hold.

If your lobby is not medium, or not ordinary resources, or not the ordinary game type, this list is the wrong door. The extract has a folder for each of those.


---

### 2

> **They ask:** Vitruvius, put a square stone wall around every player, about 15 tiles out. Last time the walls had holes and sat in the middle of the map.

**Vitruvius:** Salve. A wall is a promise, and the game keeps it only if you are strict.

Place the town center, or the villagers, before the wall. If you do not, the ring is measured from the middle of the map and comes out crooked.

Then, in <OBJECTS_GENERATION>:

<OBJECTS_GENERATION>
create_object WALL {
    set_place_for_every_player
    min_distance_to_players 15
    max_distance_to_players 15
}

Set both distances to the same number and you get a square. Leave out max_distance_to_players and the wall does not generate at all. You do not need number_of_objects when the wall is for every player. Gates are put on each side for you.

If you let the radius vary, the wall tries to tie itself to forests, and there is a known gap beside gates on the vertical diagonal. Walls ignore terrain_to_place_on. They also misbehave when water cuts the players apart, or when everyone is on one team.

PALISADE_WALL, WALL (also written STONE_WALL) and FORTIFIED_WALL are the three ordinary kinds. The guide names others by id, among them the city wall at 320 and the sea wall at 788. Those are names from Zetnus's guide, not numbers I have measured in a dat.


---

### 3

> **They ask:** Can a random map do arithmetic now, or am I still stuck writing every number by hand?

**Vitruvius:** Since April 2025, and only in Definitive Edition, you may. Earlier versions of the game will not take it.

#const A 2
#const B 3
#const RELICS (A + B)

The rules are stricter than they look. The operators are + - * / and %. They need spaces. The whole sum sits in parentheses, and the number must touch the parenthesis: (A + B) is right, ( A + B) is not seen as a number. There is no precedence and no nesting. The sum is read left to right, so (6 - 3 * 2) is 6, not 0. A constant defined with #const cannot be changed later. rnd(min, max) may be stored with #const, but it may not sit inside the sum. Dividing by zero returns 0. A comment may not sit inside the parentheses. Constants past 16777216 are not stored exactly.

When the result is given to something that wants a whole number, it is rounded once, and 0.5 rounds up.


---

### 4

> **They ask:** I made a regicide map and every player dies the instant the game starts. The resources also look wrong.

**Vitruvius:** Rex ante omnia. The king comes before everything else.

In the main regicide mode, a player with no king is defeated at once. You must create a king for each player. A castle and seven extra villagers are usual, the castle covering the houses those villagers need, but a tower instead of a castle is done, and a nomad regicide may give no building at all.

The starting stock in that mode is 500 wood, 500 food, no gold, and 150 stone. Spies is replaced by treason.

If instead they ticked regicide as the secondary game mode, the stock is whatever the main mode already gave, and both spies and treason are there. Do not "fix" those resources unless you mean to.


---

### 5

> **They ask:** How do I make a nomad map that is not just Arabia with the town center deleted?

**Vitruvius:** Nomad is not a mode the lobby can set. It is any map where the player begins without a town center and must build the first one.

Three things keep it from being cruel.

In <PLAYER_SETUP>, tell the AI what you have done: ai_info_map_type CUSTOM 1 0 0. The 1 is the nomad flag. In Definitive Edition it also avoids an old bug where allied male villagers could not be seen.

Write nomad_resources. That adds the price of a town center, 275 wood and 100 stone, to what they start with. Without it they must raise a lumber camp before they can found a town.

Do not give them a scout, and do not place wolves. Either one ends the game before the first foundation. If you want no villager fighting until every town center exists, add force_nomad_treaty.

The villagers still have to be placed. The town center must not.


---

### 6

> **They ask:** What does Empire Wars hardcode, and what do I still have to build myself?

**Vitruvius:** Less than people hope. Two things are hardcoded. Villagers start harvesting the nearest resource. Huns begin with no houses, and with extra resources to make up for them. That is the whole of it.

A feudal economy of 28 people is your work. The usual start, as Zetnus sets it out, is: one town center; one scout a little further out than on Arabia; 28 villagers in all, or fishing ships in their place on a watery map; two farms by the town center with a villager on each; a mill by the main berries with four villagers; a mining camp by the main gold with four villagers; three lumber camps on the nearest forests with four villagers each; one sheep or cow under the town center and six villagers idle there; a blacksmith; six houses as a rough wall; a barracks; four sheep or three cows nearby. No more herdables, no boar, no stragglers by the town center, and fewer stragglers on the map.

If you only delete the scout and hope, you do not have Empire Wars. You have Arabia with a missing scout.


---

### 7

> **They ask:** Do I have to include random_map.def at the top of every script?

**Vitruvius:** No. Put that advice down.

random_map.def is included by the game in every random map script. What it defines, you may use at once. It lives beside the standard maps: the gamedata_x2 folder in Definitive Edition and in HD, and inside gamedata_x1.drs in The Conquerors and WololoKingdoms.

Anything it does not name, you define yourself with #const before you use it. We still do not have a copy of that file in this repository, so a name you are unsure of should be checked against knowledge/rms/object_constants.csv, not against memory.


---

### 8

> **They ask:** How do I pull in another file, a seasons include or an XS script, without pasting it all?

**Vitruvius:** Two different doors.

Another map file is #include_drs. It works for custom maps in HD and in Definitive Edition. In The Conquerors the built-in maps use it, and a custom map generally cannot. The file must be .rms, .rms2, .inc or .def, and the path is relative to the gamedata folder. A path with spaces may wear quotation marks. #include_drs F_seasons.inc is the usual way to borrow the official seasons.

An XS file is #includeXS, and that command is Definitive Edition only. The path is relative to the xs folder, either the game's or the one in the player profile. Quotation marks are a bug here: do not wrap the path. Unlike an included rms, an included XS file is sent to the other players and to spectators. It is not saved into a recorded game. That last fault is the guide's, and it will bite you if you test from a recording.


---

### 9

> **They ask:** I set sn-enable-full-vision to 1 and the AI is still blind. Is the number wrong?

**Vitruvius:** The number is known, and the game does not care.

In the airef table, sn-enable-full-vision is id 315. It is present in Definitive Edition, and it is marked not effective. The same table's summary is simply "Unknown. This SN is undocumented." Setting it will not open the map.

These are the ten strategic numbers that exist in DE and do nothing there:

1 sn-percent-civilian-builders
2 sn-percent-civilian-gatherers
35 sn-minimum-civilian-explorers
43 sn-minimum-explore-group-size
44 sn-maximum-explore-group-size
62 sn-minimum-boat-explore-group-size
63 sn-maximum-boat-explore-group-size
241 sn-do-not-transport-from-same-zone
313 sn-remove-units-from-control-groups
315 sn-enable-full-vision

A further 144 numbers are not in DE at all. They are listed in knowledge/ai/de_ignored.csv. If a script from Age of Empires 1 leans on them, it is leaning on air.


---

### 10

> **They ask:** I want animals and plants that Arabia never had. Flamingos, an alpaca, a raven, heather, a brazilwood tree. What are they called in a script?

**Vitruvius:** Define nothing for these. The October 2026 halfon table already gives them names, and they are now in knowledge/rms/object_constants.csv. Each is a single source: halfon names it, airef does not, and none of the surveyed scripts uses it. Treat the id as a claim, not as a law, until you have seen the object in game.

FLAMINGO is 2596. CONDOR is 2593. RAVEN is 2578. WILD_ALPACA is 2615. WILD_MONKEY is 2096. PLANT_HEATHER is 2743. TREE_BRAZILWOOD is 2580. TREE_WAX_PALM is 2583. TREE_GREEN_OAK is 2567. TREE_MONKEY_PUZZLE is 2570. ROCK_SNOW is 2734. FLAMING_BIRD is 2742. OYSTERS is 2170.

<OBJECTS_GENERATION>
create_object FLAMINGO {
    number_of_objects 2
    set_gaia_object_only
}

If the game does not know the name, it is not in your build's random_map.def. Then you write #const FLAMINGO 2596 yourself, and you check the id in Advanced Genie Editor before you trust a flock of them.


---

### 11

> **They ask:** create_object ARTIFACT_CLASS gave me nothing like an artifact. What did I call?

**Vitruvius:** You called a class, not a thing.

ARTIFACT_CLASS is 901 in knowledge/rms/object_constants.csv, and its status is class_not_object. The number 901 is a class id. Halfon happens to list a unit, Flag F, at the same number, which is how the two get confused. Do not hand a name ending in _CLASS to create_object.

Class names belong where the script asks for a class, such as an effect_amount. The object you wanted has its own name. Look it up in the same table and use that.


---

### 12

> **They ask:** Battle Royale says the lobby is on high resources, and everyone still starts with no stone. Is my script eating it?

**Vitruvius:** Not yours. The mode does.

Battle Royale is Definitive Edition only, and several things are hardcoded. The map closes in, destroying objects and replacing terrain with a corruption terrain. A Gaia building can change owner to any player who can see it, if the current owner cannot. Players always start with zero stone, whatever the lobby's resource level says. The town center has a button that packs it into a cart.

The official maps of that mode use a trade workshop, id 1647, to feed whoever holds it, and a resource trickle, id 1654. Those two ids are from Zetnus's guide. Camps of Gaia buildings are the point of those maps, and the strong ones are guarded by Gaia units that cannot be converted.

If you need the same disables the official maps use, the guide points at BR_conditions.inc. We do not have that file here.


---

### 13

> **They ask:** How do I open a scenario in Python and hang one empty trigger on it?

**Vitruvius:** With the parser that now sits in Tools/AoE2ScenarioParser-master. This is that copy, not whatever the author has published since. In this tree AoE2DEScenario.LATEST_VERSION is (1, 56).

from AoE2ScenarioParser.scenarios.aoe2_de_scenario import AoE2DEScenario

scenario = AoE2DEScenario.from_file("my_map.aoe2scenario")
scenario.trigger_manager.add_trigger("The gate opens")
scenario.write_to_file("my_map.aoe2scenario")

from_file takes a path, a game version that defaults to "DE", and an optional name. add_trigger needs the name. Leave the rest empty and it uses the editor's defaults: not looping, not an objective, not shown on screen. It returns the trigger, if you want to add conditions after.

I have not run this against a scenario from your install. The library is here. The scenario file is not.


---

### 14

> **They ask:** In an XS script, how does it know which player it is, and how does it speak in the chat?

**Vitruvius:** Both are in the prelude shipped with Tools/xs-check-main, which the game includes for you. You do not include it.

xsGetContextPlayer() returns the current context player, as an int. Many other calls treat a player argument of -1 as "the context player." xsEffectAmount is the exception noted in that same prelude: it takes -2 for that meaning.

xsChatData(message, value) prints message in the chat. If the message contains %d, value is put there. The prelude gives the value a default of -1.

One disappointment, so you do not chase it: xsDumpArrays() is declared in that prelude, and the note above it says it currently does absolutely nothing. xsBreakPoint() is there too, with a note that it used to crash on earlier Definitive Edition builds.

To have the map load your own file, the rms side is #includeXS, which is Definitive Edition only. The path is relative to the xs folder, and you must not wrap it in quotes.


---

[Back to the list](README.md)
