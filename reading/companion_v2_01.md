# companion_v2, page 1 of 1

### 1

> **They ask:** I want player 1 in the exact center and everyone else left to the script. random_placement keeps drifting them.

**Vitruvius:** On UserPatch and Definitive Edition, direct_placement is what lets you pin a player.

It goes in <PLAYER_SETUP>. Then the land that belongs to that player carries the position:

<PLAYER_SETUP>
direct_placement

<LAND_GENERATION>
create_land {
    terrain_type DESERT
    land_percent 3
    land_position 50 50
    assign_to_player 1
}

On DE, turning this on disables random_placement and grouped_by_team. You can set borders instead of land_position, but if you use it with create_player_lands those lands are thrown down at random, which is almost never what you wanted.

On UserPatch it can sit beside random_placement or grouped_by_team, and it only takes effect through land_position. UserPatch also appends !P to the map name in the objectives window.

Our command table lists it as UP/DE, with no arguments.

---

### 2

> **They ask:** I turned on behavior_version 1 and every land came out smaller. Did I break the script?

**Vitruvius:** Festina lente. Slowly, on this one. You did not break it. You changed the ruler.

behavior_version is Definitive Edition only. It takes a number, 0 to 2. 0 is the old behavior and the default. The command table files it under <PLAYER_SETUP>, though the guide says it may sit anywhere.

<PLAYER_SETUP>
behavior_version 1

Version 1 counts the starting square, the one covered by base_size, inside number_of_tiles and inside land_percent. Before that, the square was extra. So the same 250 tiles is now a smaller land. It also stops land order from changing how the map generates.

To get the old tile count back, add ((base_size * 2) + 1) squared to number_of_tiles. A land_percent under 100 needs a bump as well, and that bump depends on the map size.

Version 2 is said to change how objects are placed on per-player lands. Zetnus writes that he has not seen a difference. I will not invent one.

---

### 3

> **They ask:** nomad_resources gave my Incas the wrong amount of stone, and force_nomad_treaty made enemy town centers easy to find. What are those two actually doing?

**Vitruvius:** nomad_resources adds the cost of a town center. The guide states that cost as 275 wood and 100 stone. In Definitive Edition it adds what that civilization really pays, so Incas receive 85 stone, not 100. It is UP, HD and DE.

force_nomad_treaty is DE only. Fighting is off, and nobody may build within 10 tiles of another player's town-center foundation, until every player has finished a town center or five minutes have passed, whichever comes first.

The edge of that 10-tile circle is drawn on explored ground. That is why a tournament map often leaves the treaty off and bans early villager fighting in the rules instead. The circle is a beacon.

---

### 4

> **They ask:** Cliffs showed up on a map where I only typed the section header to remind myself. How do I control them, or get rid of them?

**Vitruvius:** The header is the command. An empty <CLIFF_GENERATION> generates the default cliffs. If you do not want any, do not write the section at all.

There is no create command in that section. Cliffs stay 22 tiles off the origin of every land, they will not sit on water, and they will not sit on a slope. Under them they paint terrain 16, which looks like ordinary grass. That terrain becomes the map's base terrain before objects are placed, so a connection that should avoid cliffs must avoid the base terrain, not terrain 16.

The count is chosen from min inclusive to max exclusive. min 5 and max 8 means five, six or seven cliffs. If min equals max, you get that many. The count does not grow with the map.

Length is in cliff segments, not tiles, and the minimum must be at least 3 or nothing appears. Length 3 is 12 tiles, 4 is 15, 5 is 18. min and max length are both inclusive.

The color is DE only, cliff_type. Our constant table has CT_GRANITE 0, CT_DESERT 1, CT_SNOW 2, CT_MARBLE 3, CT_LIMESTONE 4, CT_TERRACE 5. The guide's own prose named the first five.

---

### 5

> **They ask:** I want a road between every player, and a shallow between islands. The forest keeps sealing people in.

**Vitruvius:** That is <CONNECTION_GENERATION>. A connection joins the origins of lands. You specify a whole system, not one pair, and they run in the order you write them. If a path cannot be made, that one connection is skipped entirely.

Players to players:

<CONNECTION_GENERATION>
create_connect_all_players_land {
    default_terrain_replacement DIRT
}

Teams only: create_connect_teams_lands. Every land, including neutral ones: create_connect_all_lands. A shallow between islands is replace_terrain WATER SHALLOW inside that last one. All three of those commands exist on every version.

In DE the connections are planned from the terrain as it was before any of them ran, so a later connection cannot see what an earlier one just painted. accumulate_connections, DE only, turns that off. Then you can cut a wide gap through forest and lay a road in the gap:

accumulate_connections
create_connect_all_lands {
    replace_terrain FOREST LEAVES
    terrain_size FOREST 10 0
}
create_connect_all_lands {
    replace_terrain LEAVES ROAD
    terrain_size LEAVES 1 0
}

---

### 6

> **They ask:** My team roads look perfect in the scenario editor and wrong in a real team game. Or the other way around.

**Vitruvius:** The editor is lying about teams, politely.

create_connect_teams_lands joins players who share a team. In the scenario editor everyone is on their own team unless you set it otherwise. A road you only see when you load the map alone may be a road from each player to himself, which is no road.

Set the teams in the diplomacy tab before you judge the script. The same surprise waits in a lobby where the host did not lock teams.

---

### 7

> **They ask:** How do land zones work? I want the lake joined to the forest and not to anybody's start.

**Vitruvius:** By default, each land from create_player_lands has its own zone, numbered player minus 10. Player 1 is zone -9, player 2 is zone -8. Every land you make with create_land shares zone -10, unless you give it a zone of your own.

create_connect_land_zones is Definitive Edition only. It takes two zone numbers, up to 245, and joins every land in the first to every land in the second.

<LAND_GENERATION>
create_land {
    terrain_type FOREST
    land_percent 5
    zone 1
}
create_land {
    terrain_type WATER
    land_percent 5
    zone 50
}
<CONNECTION_GENERATION>
create_connect_land_zones 1 50 {
    default_terrain_replacement ICE
}

Lands that share a zone are also joined to each other.

---

### 8

> **They ask:** I want a winter map. Do I include the seasons file, change the lighting, or both?

**Vitruvius:** They are different tools, and people mix them up because both are called seasons.

The look of the light is color_correction, Definitive Edition only, inside <TERRAIN_GENERATION>. It does nothing if Map Lighting is turned off in the options. Water has its own setting. On UserPatch the old command is weather_type, not this one.

<TERRAIN_GENERATION>
color_correction CC_WINTER

The names and numbers are in knowledge/rms/de_constants.csv. CC_WINTER is 2, CC_DESERT is 4, CC_NIGHT is 5. There are nineteen of them, CC_DEFAULT through CC_DARKNESS.

The ground itself is still your terrains. A winter map that is green grass with blue light is not winter. The usual way to vary the ground is your own label, not a lighting constant:

start_random
    percent_chance 20 #define WINTER
    percent_chance 20 #define AUTUMN
end_random
<LAND_GENERATION>
if WINTER
    base_terrain SNOW
elseif AUTUMN
    base_terrain LEAVES
else
    base_terrain DIRT3
endif

WINTER there is a word you defined. It is not CC_WINTER. SNOW is terrain 32 and LEAVES is terrain 5, from the terrain table.

#include_drs F_seasons.inc borrows the official seasons file if you want its terrains rather than writing your own. That is a third door, not a substitute for the other two.

---

### 9

> **They ask:** The snow looks right and the water still looks like Arabia. What changes the water?

**Vitruvius:** water_definition. Lighting does not touch it.

It is separate from color_correction. The constants are in the same table, WD_DEFAULT 0 through WD_TROPICAL 20. A frozen map wants something like WD_ARCTIC. A swamp wants WD_SWAMP. A night map can still have noon water if you only set the lighting.

I have not copied all twenty-one into this lesson. They are in knowledge/rms/de_constants.csv under the water definitions.

---

### 10

> **They ask:** Can a random map add starting food, or change a house, without a data mod?

**Vitruvius:** Yes, on UserPatch and Definitive Edition. effect_amount takes four arguments. DE accepts a decimal. The command sits in <PLAYER_SETUP>.

Ten thousand extra starting food:

<PLAYER_SETUP>
effect_amount MOD_RESOURCE AMOUNT_STARTING_FOOD ATTR_ADD 10000

Those three names are in our constant table: MOD_RESOURCE is effect 1, AMOUNT_STARTING_FOOD is 91, ATTR_ADD is 1.

A house is four objects, not one. If you change only HOUSE, the feudal, castle and imperial versions stay as they were:

effect_amount SET_ATTRIBUTE HOUSE ATTR_STORAGE_VALUE 10
effect_amount SET_ATTRIBUTE HOUSE_F ATTR_STORAGE_VALUE 15
effect_amount SET_ATTRIBUTE HOUSE_C ATTR_STORAGE_VALUE 20
effect_amount SET_ATTRIBUTE HOUSE_I ATTR_STORAGE_VALUE 25

SET_ATTRIBUTE is 0. ATTR_STORAGE_VALUE is 21. ATTR_HITPOINTS is 0.

Two traps. An object pushed past 32767 hit points is destroyed at once, and a civ bonus or an upgrade can push it over that line after you thought you were safe. Disabling an object does not stick if a tech, an age, or the civilization's tech tree turns it back on. Hidden duplicates of a unit have to be changed one by one.

On vanilla UserPatch the constants must be defined with #const before you use them. DE already knows the common ones.

---

### 11

> **They ask:** I want a pyramid on the map that nobody can convert, and a market that changes hands when an army stands next to it.

**Vitruvius:** Two commands, Definitive Edition only, and they refuse to be used together. Our command table lists them as mutually exclusive.

A decoration that stays Gaia's:

<OBJECTS_GENERATION>
create_object PYRAMID {
    number_of_objects 3
    set_gaia_object_only
    set_gaia_unconvertible
    make_indestructible
}

set_building_capturable is the other one. The building, whether it starts as Gaia's or as a player's, goes to whoever most recently has units nearby. It has no effect on units. A capturable building cannot be deleted. It can still be destroyed, unless you also set make_indestructible.

---

### 12

> **They ask:** How do I drop a lumber camp on the nearest forest and put four villagers on that same spot?

**Vitruvius:** Mark the camp with an actor area, then tell the villagers to stand in it. Both actor_area and actor_area_to_place_in are Definitive Edition only.

<OBJECTS_GENERATION>
create_object LUMBER_CAMP {
    set_place_for_every_player
    max_distance_to_players 67
    place_on_forest_zone
    find_closest
    actor_area 8
    actor_area_radius 4
}
create_object VILLAGER {
    set_place_for_every_player
    number_of_objects 4
    actor_area_to_place_in 8
    place_on_forest_zone
    find_closest
}

The number 8 is yours. It is not a reserved id. Keep few create_object commands between the area and the thing that must use it, when the objects are not tied to a player.

avoid_actor_area takes the same kind of number, and one object may avoid several. avoid_all_actor_areas avoids every one that already exists. A wolf script is the usual place for that.

---

### 13

> **They ask:** I wrote #const NUM 10 and then number_of_objects NUM. On one machine it works. On the old CD it places nothing.

**Vitruvius:** The old parser does not treat a #const as a number. Definitive Edition does. That is the whole split.

On DE this is legal, outside a math expression as well as inside one:

<OBJECTS_GENERATION>
#const NUM 10
create_object HOUSE {
    number_of_objects NUM
}

On The Conquerors and on UserPatch, that second line is not a number. The guide is blunt: it will not work. Store the number where the command expects a number, or use the constant only as an object or a terrain, which is what #const was for.

Other rules, on every version. You cannot point a predefined name at a different id. One id may have several names. The ceiling is 16777216. A constant is read in context: after create_object it is an object, after create_terrain it is a terrain. A constant with no context is read as syntax, which is a good way to lose an afternoon.

Names you define may be any text. The habit is capital letters and underscores. On the CD and on UserPatch the name cannot pass 99 characters.

---

### 14

> **They ask:** My hills never get as tall as I ask, and the forest I wanted at a coordinate will not go there.

**Vitruvius:** A hill only climbs as high as its footprint allows. Asking for 16 on a handful of tiles will not get you 16.

create_elevation takes the maximum height. The range in the guide is 1 to 16, and before Definitive Edition the ceiling is 7. Heights up toward 16 can make a town center's arrows behave oddly. On HD and DE a new hill is measured from a land's base_elevation if one was already applied. On UserPatch the height is absolute, even then.

<ELEVATION_GENERATION>
create_elevation 7 {
    base_terrain GRASS
    number_of_tiles 600
}

number_of_clumps defaults to 1. The tile count is split evenly across the clumps. base_terrain defaults to grass, and you need a separate command for each terrain. Only terrains from <LAND_GENERATION> count. <TERRAIN_GENERATION> has not run yet.

That order is also why a forest cannot be told to sit on a coordinate. Lands, then elevation, then cliffs, then terrain clumps, then connections, then objects. create_terrain paints a clump on a base terrain. It has no position. If you need a forest in a place, make it a land.

---

### 15

> **They ask:** How long has the game been going, from inside an XS script?

**Vitruvius:** xsGetGameTime() returns it in seconds, as an int. No arguments.

It is declared in the prelude shipped with Tools/xs-check-main, which the game includes on its own. The note above the function says "the current game time in seconds." Our functions table agrees: it returns an int and takes nothing.

It does not tell you who is winning. For that the same prelude has xsGetVictoryPlayer, xsGetVictoryCondition and xsGetVictoryTime, each with a twin for the secondary game mode. I have not watched them fire in a match. The declarations are what we have.

---

[Back to the list](README.md)
